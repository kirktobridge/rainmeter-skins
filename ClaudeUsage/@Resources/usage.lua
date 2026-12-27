local MAX = 4
local rows, lastOk, failed = {}, nil, nil
local lastAsk = 0   -- re-check at most once a minute after a reset
local months = { Jan=1, Feb=2, Mar=3, Apr=4, May=5, Jun=6, Jul=7, Aug=8, Sep=9, Oct=10, Nov=11, Dec=12 }

-- Themes supply the wording and may define ThemeUpdate in theme.lua
local names = { connecting = 'StatusConnecting', ok = 'StatusOk', warn = 'StatusWarn', bad = 'StatusBad',
                full = 'StatusFull', unreachable = 'StatusUnreachable' }
local colors = { connecting = '#Muted#', ok = '#Good#', warn = '#Warn#', bad = '#Bad#', full = '#Bad#', unreachable = '#Bad#' }

local function set(k, v) SKIN:Bang('!SetVariable', k, tostring(v)) end

-- "Dec 23, 6pm", "Dec 23, 6:30pm" or just "6:30pm", in local time
local function parseReset(s)
  local h, rest = s:match('(%d+)([:%d]*)%s*[ap]m')
  if not h then return nil end
  local min = tonumber(rest:match(':(%d+)') or 0)
  h = tonumber(h) % 12
  if s:match('pm') then h = h + 12 end
  local now = os.time()
  local t = os.date('*t', now)
  local mon, day = s:match('(%a%a%a)%a* (%d+)')
  if mon and months[mon] then
    local r = os.time({ year = t.year, month = months[mon], day = tonumber(day), hour = h, min = min, sec = 0 })
    if r < now - 180 * 86400 then   -- a January reset seen in December
      r = os.time({ year = t.year + 1, month = months[mon], day = tonumber(day), hour = h, min = min, sec = 0 })
    end
    return r
  end
  local r = os.time({ year = t.year, month = t.month, day = t.day, hour = h, min = min, sec = 0 })
  if r < now then r = r + 86400 end
  return r
end

local function span(s)
  local d, h, m = math.floor(s / 86400), math.floor(s % 86400 / 3600), math.floor(s % 3600 / 60)
  if d > 0 then return d .. 'd ' .. h .. 'h' end
  if h > 0 then return h .. 'h ' .. m .. 'm' end
  return math.max(1, m) .. 'm'
end

local function label(name)
  if name == 'Current session' then return 'Session (5 hours)' end
  local model = name:match('^Current week %((.+)%)$')
  if model then return 'Week, ' .. model end
  return (name:gsub('^Current ', ''))
end

local function draw()
  local now = os.time()
  local worst, session = 0, 0
  local n = math.max(1, math.min(#rows, MAX))
  for i = 1, MAX do
    local r = rows[i]
    if r then
      local pct, note, elapsed = r.pct, r.pct == 0 and 'Not started' or '', -1
      if r.reset and r.reset > now then
        local left = r.reset - now
        note = 'Resets in ' .. span(left) .. os.date(left > 86400 and '  (%a %I:%M %p)' or '  (%I:%M %p)', r.reset):gsub('([%( ])0', '%1')
        elapsed = math.max(0, math.min(100, 100 * (1 - left / r.length)))
      elseif r.reset then
        note = 'Just reset, checking...'
        pct = 0
        if now - lastAsk >= 60 then lastAsk = now; SKIN:Bang('!CommandMeasure', 'MeasureFetch', 'Run') end
      end
      worst = math.max(worst, pct)
      if r.name:match('session') then session = pct end
      set('Name' .. i, label(r.name))
      set('Pct' .. i, pct)
      set('Note' .. i, note)
      set('Mark' .. i, elapsed)
      set('Color' .. i, pct >= 90 and '#Bad#' or pct >= 75 and '#Warn#' or '#Good#')
    end
    SKIN:Bang((r or i == 1) and '!ShowMeterGroup' or '!HideMeterGroup', 'Row' .. i)
  end
  set('Rows', n)
  local old = lastOk and now - lastOk or 0
  local corner = SKIN:GetVariable('Theme') == 'Slate'
  if failed then set('Checked', failed); set('CheckedColor', '#Bad#')
  elseif lastOk then
    local ago = old < 60 and 'just now' or span(old) .. ' ago'
    set('Checked', corner and ago or 'Checked ' .. ago); set('CheckedColor', '#Muted#')
  end
  local state = failed and 'unreachable' or #rows == 0 and 'connecting' or worst >= 100 and 'full'
    or worst >= 90 and 'bad' or worst >= 75 and 'warn' or 'ok'
  set('Status', SKIN:GetVariable(names[state]) or '')
  set('StatusColor', colors[state])
  if ThemeUpdate then ThemeUpdate({ state = state, session = session, worst = worst }, set) end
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
function Update() draw(); return #rows end

-- Called by MeasureFetch when a check finishes
function Parse() Process(SKIN:GetMeasure('MeasureFetch'):GetStringValue() or '') end

function Process(out)
  local new, done = {}, false
  for line in out:gmatch('[^\r\n]+') do
    local name, pct, reset = line:match('^limit|([^|]+)|(%d+)|(.*)$')
    if name then
      new[#new + 1] = { name = name, pct = tonumber(pct), reset = parseReset(reset),
                        length = name:match('week') and 7 * 86400 or 5 * 3600 }
    elseif line:match('^end') then done = true end
  end
  if done then rows, lastOk, failed = new, os.time(), nil
  else failed = out:match('err|([^\r\n]+)') or 'No answer' end
  draw()
end

-- Right-click previews: made-up numbers until the next check
function Preview(kind)
  if kind == 'unreachable' then Process('err|No data (signed in?)'); return end
  local n = os.time()
  failed, lastOk = nil, n
  rows = { { name = 'Current session', pct = ({ warn = 78, bad = 93, full = 100 })[kind], reset = n + 4000, length = 18000 },
           { name = 'Current week (all models)', pct = 41, reset = n + 200000, length = 604800 } }
  if kind == 'bad' then rows[3] = { name = 'Current week (Opus)', pct = 22, reset = n + 200000, length = 604800 } end
  draw()
end
