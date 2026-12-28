local prev, fails = nil, 0
local cpuNow, lastRaw = 0, ''
local jobs = {}                -- each is {state = 'run', 'ok' or 'fail', name = ...}

local function set(k, v) SKIN:Bang('!SetVariable', k, tostring(v)) end

local function rate(b)
  if b >= 1e6 then return string.format('%.1f MB/s', b / 1e6) end
  return string.format('%.0f KB/s', b / 1e3)
end

local function level(v, warn, crit)
  if v >= crit then return '#Bad#' elseif v >= warn then return '#Warn#' end
  return '#Good#'
end

-- "8:40 PM" today, then "tomorrow 3:00 AM", "Sun 12:00 AM", and "Jan 24" beyond a week
local function clock(at)
  local t, now = os.date('*t', at), os.date('*t')
  local days = math.floor((os.time({ year = t.year, month = t.month, day = t.day, hour = 12 })
      - os.time({ year = now.year, month = now.month, day = now.day, hour = 12 })) / 86400 + 0.5)
  if days > 6 then return os.date('%b ', at) .. t.day end
  local time = string.format('%d:%02d %s', (t.hour + 11) % 12 + 1, t.min, t.hour < 12 and 'AM' or 'PM')
  return (days == 1 and 'tomorrow ' or days > 1 and os.date('%a ', at) or '') .. time
end

local function redraw()
  SKIN:Bang('!UpdateMeasure', 'MeasureCpu')
  SKIN:Bang('!UpdateMeter', '*')
  SKIN:Bang('!Redraw')
end

-- Themes supply the wording (StatusOk, StatusWarn...) and may define ThemeUpdate in theme.lua
local names = { ok = 'StatusOk', warn = 'StatusWarn', bad = 'StatusBad', unreachable = 'StatusUnreachable' }
local colors = { ok = '#Good#', warn = '#Warn#', bad = '#Bad#', unreachable = '#Bad#' }
local function show(state, detail, uptime)
  set('StatusDetail', detail or '')
  set('Status', (SKIN:GetVariable(names[state]):gsub('{detail}', function() return detail or '' end)))
  set('StatusColor', colors[state])
  if ThemeUpdate then ThemeUpdate({ state = state, uptime = uptime or 0, cpu = cpuNow, jobs = jobs }, set) end
end

function Initialize()
  ThemeUpdate = nil
  local path = SKIN:GetVariable('@') .. 'Themes\\' .. SKIN:GetVariable('Theme') .. '\\theme.lua'
  local f = io.open(path)
  if f then f:close(); dofile(path) end
end
function Update() return fails end

-- Called by MeasureFetch when a poll finishes
function Parse()
  -- Keep only plain characters, so nothing the NAS sends can act as Rainmeter syntax
  lastRaw = (SKIN:GetMeasure('MeasureFetch'):GetStringValue() or ''):gsub('[^%w%.%-_:%%|\r\n ]', '')
  Process(lastRaw)
end

-- Right-click previews: runs altered readings through the real logic until the next poll
function Preview(kind)
  if kind == 'unreachable' then fails = 1; Process(''); return end
  if lastRaw == '' then return end
  local raw = lastRaw
  if kind == 'warn' then raw = raw:gsub('(disk|%w+|%d|)%d+', '%151000', 1)
  elseif kind == 'backup' then raw = raw:gsub('backup|%-?%d+', 'backup|259200', 1)
  elseif kind == 'jobs' then raw = 'job|run|Nightly backup|35\njob|run|Tank scrub 45%|0\n' .. raw
  elseif kind == 'bad' then raw = raw:gsub('|ONLINE', '|DEGRADED', 1) end
  Process(raw, kind == 'busy' and 82 or nil)
end

function Process(out, fakeCpu)
  local rows, disks, pools = {}, {}, {}
  jobs = {}
  local plan = {}
  for line in out:gmatch('[^\r\n]+') do
    local f = {}
    for p in line:gmatch('[^|]+') do f[#f + 1] = p end
    if f[1] == 'disk' then disks[#disks + 1] = f
    elseif f[1] == 'pool' then pools[#pools + 1] = f
    elseif f[1] == 'next' and f[3] and tonumber(f[2]) then plan[#plan + 1] = { at = tonumber(f[2]), name = f[3] }
    elseif f[1] == 'job' and f[3] then jobs[#jobs + 1] = { state = f[2], name = f[3] }
    elseif f[1] then rows[f[1]] = f end
  end

  if not rows['end'] then
    fails = fails + 1
    if fails >= 2 then          -- ignore a single dropped poll
      set('Dim', '90')
      set('Uptime', '--')
      show('unreachable')
      prev = nil
      redraw()
    end
    return
  end
  fails = 0
  set('Dim', '255')

  -- CPU and network are counters, so show the average since the last poll
  local up = tonumber(rows.up[2])
  local now = { t = up, total = tonumber(rows.cpu[2]), idle = tonumber(rows.cpu[3]),
                rx = tonumber(rows.net[2]), tx = tonumber(rows.net[3]) }
  if prev and now.t > prev.t and now.total > prev.total then
    local cpu = 100 * (1 - (now.idle - prev.idle) / (now.total - prev.total))
    cpuNow = math.max(0, math.min(100, cpu))
    local dt = now.t - prev.t
    set('NetDown', rate(math.max(0, now.rx - prev.rx) / dt))
    set('NetUp', rate(math.max(0, now.tx - prev.tx) / dt))
  end
  prev = now
  local realCpu = cpuNow
  if fakeCpu then cpuNow = fakeCpu end
  set('Cpu', string.format('%.0f', cpuNow))
  set('CpuColor', level(cpuNow, 70, 90))

  local d, h, m = math.floor(up / 86400), math.floor(up / 3600) % 24, math.floor(up / 60) % 60
  set('Uptime', d > 0 and string.format('%dd %dh %dm', d, h, m) or string.format('%dh %dm', h, m))
  set('Load', rows.load[2])

  local total, avail = tonumber(rows.mem[2]), tonumber(rows.mem[3])
  local ram = 100 * (total - avail) / total
  set('Ram', string.format('%.0f', ram))
  set('RamColor', level(ram, 85, 95))
  set('RamText', string.format('%.1f / %.1f GB  (%.1f ZFS cache)',
      (total - avail) / 1048576, total / 1048576, (rows.arc and tonumber(rows.arc[2]) or 0) / 1073741824))

  local worst = 0                -- 0 ok, 1 warning, 2 bad
  local why
  local function note(v, warn, crit, text)
    local s = v >= crit and 2 or v >= warn and 1 or 0
    if s > worst then worst, why = s, text end
  end

  if rows.ctemp then
    local t = tonumber(rows.ctemp[2]) / 1000
    set('CpuTemp', string.format('%.0f', t))
    set('CpuTempColor', level(t, 70, 85))
    note(t, 70, 85, string.format('CPU at %.0f\176C', t))
  end

  table.sort(disks, function(a, b) return a[2] < b[2] end)
  for i = 1, 3 do
    local k = disks[i]
    if k then
      local t = tonumber(k[4]) / 1000
      set('Disk' .. i, k[2] .. (k[3] == '1' and ' HDD' or ' SSD'))
      set('DiskTemp' .. i, string.format('%.0f', t))
      set('DiskColor' .. i, level(t, 48, 55))
      note(t, 48, 55, string.format('%s at %.0f\176C', k[2], t))
    else
      set('Disk' .. i, '')
      set('DiskTemp' .. i, '--')
      set('DiskColor' .. i, '#Muted#')
    end
  end

  -- Optional: age in seconds of the last good backup (-1 = never), its size, and the last result
  local b = rows.backup
  local age = b and tonumber(b[2])
  if age then
    local ago = age < 0 and 'none yet' or age < 3600 and 'just now'
        or age < 172800 and string.format('%dh ago', math.floor(age / 3600))
        or string.format('%dd ago', math.floor(age / 86400))
    local bytes = tonumber(b[3]) or 0
    local size = bytes >= 1e9 and string.format('%.1f GB', bytes / 1e9) or string.format('%.0f MB', bytes / 1e6)
    local s = age >= 172800 and 2 or (age < 0 or b[4] ~= 'ok') and 1 or 0
    set('BackupText', 'GitHub backup ' .. ago .. (age >= 0 and ', ' .. size or ''))
    set('BackupColor', s == 0 and '#Muted#' or level(s, 1, 2))
    note(s, 1, 2, s == 2 and 'GitHub backup ' .. ago or age < 0 and 'no GitHub backup yet' or 'GitHub backup failed')
  else
    set('BackupText', '')
  end

  -- Running jobs, or if there are none, those that finished in the last minute
  local running, finished = {}, {}
  for _, j in ipairs(jobs) do
    if j.state == 'run' then running[#running + 1] = j.name
    else finished[#finished + 1] = j.name .. (j.state == 'ok' and ' done' or ' failed') end
  end
  set('JobText', #running > 0 and table.concat(running, ', ') or #finished > 0 and table.concat(finished, ', ') or 'none running')

  -- The next four scheduled jobs, soonest first
  local rowsShown = 4
  for i = 1, rowsShown do
    local p, name, when = plan[i], '', ''
    if i == rowsShown and #plan > rowsShown then name = string.format('and %d more', #plan - rowsShown + 1)
    elseif p then name, when = p.name, clock(p.at)
    elseif i == 1 then name = 'Nothing scheduled' end
    set('Next' .. i, name)
    set('NextTime' .. i, when)
  end

  local degraded, found
  for _, p in ipairs(pools) do
    if p[5] ~= 'ONLINE' then degraded = p[2] .. ' ' .. p[5] end
    if p[2] == SKIN:GetVariable('Pool') then
      found = true
      local pct = 100 * tonumber(p[4]) / tonumber(p[3])
      set('PoolPct', string.format('%.0f', pct))
      set('PoolColor', level(pct, 80, 90))
      set('PoolText', string.format('%.2f / %.2f TB', p[4] / 1e12, p[3] / 1e12))
      note(pct, 80, 90, string.format('%s %.0f%% full', p[2], pct))
    end
  end
  if not found then degraded = SKIN:GetVariable('Pool') .. ' MISSING' end

  if degraded then show('bad', degraded:upper(), up)
  else show(worst == 2 and 'bad' or worst == 1 and 'warn' or 'ok', why, up) end
  cpuNow = realCpu
  redraw()
end
