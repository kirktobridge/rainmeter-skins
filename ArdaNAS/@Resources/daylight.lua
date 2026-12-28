-- Works out the time of day from the sun and picks the scene to show. No internet needed.
-- Settings, in the skin's .ini: Zip (a US ZIP code) and TimeOfDay (Auto, Dawn, Day, Dusk or Night).
-- Sets SceneA, SceneB and Blend (how far A has faded into B, 0-255), and Light (0 at night, 255 by day).
-- The same file is used by every skin in this repository.
local lat, lon
local light = { night = 0, dusk = 0, dawn = 1, day = 1 }

function Initialize()
  lat, lon = nil, nil
  local zip = SKIN:GetVariable('Zip', ''):match('^%s*(%d%d%d)%d%d')
  if not zip then return end
  local best = ''
  -- a few ZIP ranges have no area of their own, so take the closest one below
  for z, a, b in dofile(SKIN:GetVariable('@') .. 'zips.lua'):gmatch('(%d%d%d)=(%-?[%d.]+),(%-?[%d.]+)') do
    if z <= zip and z > best then best, lat, lon = z, tonumber(a), tonumber(b) end
  end
end

-- Minutes after local midnight of solar noon, and half the length of the day (NOAA's short formula)
function Sun(now)
  if not lat then return 12 * 60 + 45, 6.25 * 60 end   -- no ZIP: sunrise 6:30, sunset 19:00
  local u = os.date('!*t', now)
  u.isdst = os.date('*t', now).isdst
  local offset = (now - os.time(u)) / 60
  local g = 2 * math.pi / 365 * (os.date('*t', now).yday - 1)
  local eq = 229.18 * (0.000075 + 0.001868 * math.cos(g) - 0.032077 * math.sin(g) - 0.014615 * math.cos(2 * g) - 0.040849 * math.sin(2 * g))
  local decl = 0.006918 - 0.399912 * math.cos(g) + 0.070257 * math.sin(g) - 0.006758 * math.cos(2 * g)
    + 0.000907 * math.sin(2 * g) - 0.002697 * math.cos(3 * g) + 0.00148 * math.sin(3 * g)
  local r = math.rad(lat)
  local c = math.cos(math.rad(90.833)) / (math.cos(r) * math.cos(decl)) - math.tan(r) * math.tan(decl)
  return 720 - 4 * lon - eq + offset, 4 * math.deg(math.acos(math.max(-1, math.min(1, c))))
end

-- Two scenes and how far the first has faded into the second (0 to 1)
function Scene(now)
  local t = os.date('*t', now)
  local noon, half = Sun(now)
  local x = (t.hour * 60 + t.min + t.sec / 60 - noon + 720) % 1440 - 720   -- minutes from solar noon
  local up = half - math.abs(x)                                           -- minutes the sun has been up, or has left
  local edge, dark, low = 'dawn', -75, -20
  if x > 0 then edge, low = 'dusk', -25 end
  if up <= dark then return 'night', 'night', 0 end
  if up < low then return 'night', edge, (up - dark) / (low - dark) end
  if up <= 30 then return edge, edge, 0 end
  if up < 90 then return edge, 'day', (up - 30) / 60 end
  return 'day', 'day', 0
end

function Update()
  local a, b, f
  local pin = SKIN:GetVariable('TimeOfDay', 'Auto'):lower()
  if light[pin] then a, b, f = pin, pin, 0 else a, b, f = Scene(os.time()) end
  local function set(k, v) SKIN:Bang('!SetVariable', k, tostring(v)) end
  set('SceneA', a); set('SceneB', b)
  set('Blend', math.floor(f * 255))
  set('Light', math.floor((light[a] * (1 - f) + light[b] * f) * 255))
  return f
end
