local MAX = 5
local active, last, checked, failed = {}, nil, false, nil

-- Themes supply the wording and may define ThemeUpdate in theme.lua
local names = { connecting = 'StatusConnecting', idle = 'StatusIdle', queued = 'StatusQueued', running = 'StatusRunning',
                failed = 'StatusFailed', unreachable = 'StatusUnreachable' }
local colors = { connecting = '#Muted#', idle = '#Muted#', queued = '#Warn#', running = '#Good#', failed = '#Bad#', unreachable = '#Bad#' }
local waiting = { queued = 'queued', requested = 'queued', pending = 'pending', waiting = 'needs approval' }
local results = { success = 'passed', failure = 'failed', cancelled = 'cancelled', skipped = 'skipped',
                  timed_out = 'timed out', startup_failure = 'failed to start', action_required = 'needs approval' }
local broken = { failure = true, timed_out = true, startup_failure = true }

local function set(k, v) SKIN:Bang('!SetVariable', k, tostring(v)) end

local function short(s, n) return #s > n and s:sub(1, n - 3) .. '...' or s end

local function clock(s)
  s = math.max(0, s)
  local h, m = math.floor(s / 3600), math.floor(s % 3600 / 60)
  if h > 0 then return string.format('%d:%02d:%02d', h, m, s % 60) end
  return string.format('%d:%02d', m, s % 60)
end

local function span(s)
  local d, h, m = math.floor(s / 86400), math.floor(s / 3600), math.floor(s / 60)
  if d > 0 then return d .. 'd' end
  if h > 0 then return h .. 'h' end
  return math.max(1, m) .. 'm'
end

local function row(i, name, time, note, left, pct, color, url)
  set('Name' .. i, short(name, 28)); set('Time' .. i, time); set('Note' .. i, note); set('Left' .. i, left)
  set('Pct' .. i, pct); set('Color' .. i, color); set('Url' .. i, url)
end

local function draw()
  local now, running, queued, runs = os.time(), 0, 0, {}
  for _, r in ipairs(active) do
    if r.status == 'in_progress' then running = running + 1 else queued = queued + 1 end
  end
  local n = math.max(1, math.min(#active, MAX))
  for i = 1, MAX do
    local r = active[i]
    if r then
      local what = short(r.workflow .. ' on ' .. r.branch, 32)
      if r.status == 'in_progress' then
        local t, left, pct = now - r.start, '', 0
        if r.usual > 0 then
          -- the end is only a guess, so the bar never quite fills
          pct = math.max(0, math.min(97, 100 * t / r.usual))
          left = t < r.usual and 'about ' .. (r.usual - t < 60 and '1m' or math.ceil((r.usual - t) / 60) .. 'm') .. ' left' or 'over usual'
        end
        row(i, r.repo, clock(t), what, left, pct, '#Good#', r.url)
        runs[i] = { going = true, pct = pct }
      else
        row(i, r.repo, waiting[r.status] or r.status, what, '', 0, '#Warn#', r.url)
        runs[i] = { going = false, pct = 0 }
      end
    end
    SKIN:Bang((r or i == 1) and '!ShowMeterGroup' or '!HideMeterGroup', 'Row' .. i)
  end
  if #active == 0 then
    if last then
      row(1, last.repo, span(now - last.finish) .. ' ago',
        'Last run: ' .. short(last.workflow, 20) .. ' ' .. (results[last.result] or last.result), '', 0, '#Muted#', last.url)
    elseif checked then row(1, 'No runs yet', '', '', '', 0, '#Muted#', 'https://github.com')
    elseif failed then row(1, 'No data yet', '', '', '', 0, '#Muted#', 'https://github.com') end
    SKIN:Bang('!HideMeter', 'Row1Bar')
  end
  set('Rows', n)
  local state = failed and 'unreachable' or not checked and 'connecting' or running > 0 and 'running' or queued > 0 and 'queued'
    or last and broken[last.result] and 'failed' or 'idle'
  if failed then set('Summary', failed)
  elseif checked then
    local s = {}
    if running > 0 then s[#s + 1] = running .. ' running' end
    if queued > 0 then s[#s + 1] = queued .. ' waiting' end
    if #active > MAX then s[#s + 1] = 'showing ' .. MAX end
    set('Summary', #s > 0 and table.concat(s, ', ') or 'Nothing running')
  end
  set('SummaryColor', failed and '#Bad#' or '#Muted#')
  set('Status', SKIN:GetVariable(names[state]) or '')
  set('StatusColor', colors[state])
  if ThemeUpdate then ThemeUpdate({ state = state, running = running, queued = queued, runs = runs }, set) end
  set('Dim', failed and 110 or 255)
  SKIN:Bang('!UpdateMeter', '*')
  SKIN:Bang('!Redraw')
end

function Initialize()
  ThemeUpdate = nil
  local path = SKIN:GetVariable('@') .. 'Themes\\' .. SKIN:GetVariable('Theme') .. '\\theme.lua'
  local f = io.open(path)
  if f then f:close(); dofile(path) end
end
function Update() draw(); return #active end

-- Called by MeasureFetch when a check finishes
function Parse() Process(SKIN:GetMeasure('MeasureFetch'):GetStringValue() or '') end

function Process(out)
  local new, newest, done = {}, nil, false
  for line in out:gmatch('[^\r\n]+') do
    local st, res, repo, wf, br, a, b, u, url = line:match('^run|([^|]*)|([^|]*)|([^|]*)|([^|]*)|([^|]*)|(%d+)|(%d+)|(%d+)|(https://github%.com/[%w%-%._/]+)$')
    if st then
      local r = { status = st, result = res, repo = repo, workflow = wf, branch = br, start = tonumber(a), finish = tonumber(b), usual = tonumber(u), url = url }
      if st ~= 'completed' then new[#new + 1] = r
      elseif not newest or r.finish > newest.finish then newest = r end
    elseif line:match('^end|') then done = true end
  end
  if done then
    -- running first, then waiting; newest first within each
    table.sort(new, function(x, y)
      local p, q = x.status == 'in_progress', y.status == 'in_progress'
      if p ~= q then return p end
      if x.start ~= y.start then return x.start > y.start end
      return x.url > y.url
    end)
    active, last, checked, failed = new, newest, true, nil
  else failed = out:match('err|([^\r\n]+)') or 'No answer' end
  draw()
end

-- Right-click previews: made-up runs until the next check
function Preview(kind)
  if kind == 'unreachable' then Process('err|GitHub did not answer'); return end
  local n = os.time()
  local function run(st, res, repo, wf, ago, usual)
    return table.concat({ 'run', st, res, repo, wf, 'main', n - ago, n - 600, usual, 'https://github.com/features/actions' }, '|') .. '\n'
  end
  local out = run('completed', kind == 'failed' and 'failure' or 'success', 'example-app', 'CI', 900, 200)
  if kind == 'one' or kind == 'many' then out = out .. run('in_progress', '-', 'example-app', 'CI', 95, 240) end
  if kind == 'many' then
    out = out .. run('in_progress', '-', 'example-site', 'Deploy pages', 130, 150) .. run('in_progress', '-', 'example-tools', 'Nightly build', 700, 600)
              .. run('queued', '-', 'example-app', 'Release', 5, 0)
  end
  Process(out .. 'end|' .. n)
end
