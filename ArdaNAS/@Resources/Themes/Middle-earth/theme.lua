-- Uptime becomes Frodo's road: he left Hobbiton on 23 September and reached
-- Mount Doom on 25 March, 184 days in the Shire calendar. Days are from Appendix B.
local QUEST = 184
local road = {
  {0, 'Setting out from Hobbiton'}, {2, 'At Crickhollow'}, {3, 'In the house of Tom Bombadil'},
  {5, 'Lost on the Barrow-downs'}, {6, 'At the Prancing Pony in Bree'},
  {7, 'Into the wild with Strider'}, {13, 'Attacked on Weathertop'},
  {14, 'Fleeing to the Ford'}, {27, 'Resting in Rivendell'}, {92, 'South from Rivendell'},
  {112, 'In the dark of Moria'}, {114, 'Mourning in Lorien'}, {145, 'Down the Great River'},
  {155, 'The Fellowship is broken'}, {156, 'Lost in the Emyn Muil'}, {160, 'Crossing the Dead Marshes'},
  {164, 'Before the Black Gate'}, {166, 'With Faramir in Ithilien'}, {169, 'Climbing past Minas Morgul'},
  {171, "In Shelob's lair"}, {173, 'The Tower of Cirith Ungol'}, {175, 'Crossing Mordor'},
  {184, 'The Ring is destroyed!'}, {185, 'The King has returned'},
}

function ThemeUpdate(d, set)
  set('FirstBeacon', (d.state == 'warn' or d.state == 'bad') and 255 or 0)
  set('OtherBeacons', d.state == 'bad' and 255 or 0)
  set('Darkness', d.state == 'unreachable' and 255 or 0)
  if d.state == 'unreachable' then
    set('Quest', 'The way is shut')
    set('QuestColor', '#Text#')
    set('Writing', 0)
    return
  end
  -- the fire-writing on the Ring brightens as the CPU heats up
  set('Writing', math.floor(math.min(255, 25 + d.cpu * 3)))
  local day = math.floor(d.uptime / 86400)
  local place
  for _, p in ipairs(road) do if day >= p[1] then place = p[2] end end
  set('Quest', 'Day ' .. day .. ': ' .. place)
  set('QuestColor', '#Text#')
  -- while your jobs run, their errand takes the place of the day's journey
  local run, done, failed = {}, {}, {}
  for _, j in ipairs(d.jobs) do
    local t = j.state == 'run' and run or j.state == 'ok' and done or failed
    t[#t + 1] = j.name
  end
  local function errand(words, t, color)
    set('Quest', words .. table.concat(t, ', '))
    set('QuestColor', color)
  end
  if #run > 0 then errand('Errand afoot: ', run, '#Gold#')
  elseif #failed > 0 then errand('Errand failed: ', failed, '#Bad#')
  elseif #done > 0 then errand('Errand done: ', done, '#Good#') end
  set('Road', string.format('%.4f', math.min(1, d.uptime / 86400 / QUEST)))
end
