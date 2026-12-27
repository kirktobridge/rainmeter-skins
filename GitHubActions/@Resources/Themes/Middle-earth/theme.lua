-- d: state, running (count), queued (count)
function ThemeUpdate(d, set)
  local lost = d.state == 'unreachable'
  -- one beacon burns per run in progress; waiting runs smoulder
  for i = 1, 5 do
    set('Beacon' .. i, lost and 0 or i <= d.running and 255 or i <= d.running + d.queued and 90 or 0)
  end
  set('Darkness', lost and 255 or 0)
end
