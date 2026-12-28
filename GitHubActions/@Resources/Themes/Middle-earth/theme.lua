-- d: state, running, queued, runs (one per row: going, and pct if its usual length is known)
local LEFT, RIGHT, GAP = 86, 264, 22
function ThemeUpdate(d, set)
  local lost = d.state == 'unreachable'
  set('Storm', lost and 255 or 0)
  set('Fallen', d.state == 'failed' and 255 or 0)
  -- a rider sets out from Edoras for each run, and crosses the plain as it progresses
  local line = {}
  for i = 1, 5 do
    local r = d.runs[i]
    set('Rider' .. i, (r and not lost) and 255 or 0)
    set('Pose' .. i, (r and not r.going) and 'wait' or 'ride')
    if r then line[#line + 1] = { i = i, x = r.going and 60 + r.pct * 2.1 or -1 } end
  end
  -- riders who are still waiting stand by the gate, behind the others
  table.sort(line, function(a, b) if a.x ~= b.x then return a.x < b.x end return a.i > b.i end)
  local x = d.running == 0 and 112 - 26 or LEFT - GAP
  for _, r in ipairs(line) do
    x = r.x < 0 and x + (d.running == 0 and 26 or GAP) or math.max(r.x, x + GAP)
    r.x = x
  end
  local most = RIGHT
  for n = #line, 1, -1 do
    line[n].x = math.min(line[n].x, most)
    most = line[n].x - GAP
    set('RiderX' .. line[n].i, math.floor(line[n].x + 0.5))
  end
end
