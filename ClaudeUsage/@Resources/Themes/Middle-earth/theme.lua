-- d: state, session (percent), worst (percent)
function ThemeUpdate(d, set)
  local lost = d.state == 'unreachable'
  -- the staff fades and the lamps go out as the session is used up; flame rises as any limit gets close
  local lamps = (lost or d.state == 'connecting') and 0 or math.floor(8 * (100 - d.session) / 100 + 0.5)
  set('Lamps', math.max(1, lamps))
  set('LampsOn', lamps > 0 and 255 or 0)
  set('Staff', (lost or d.state == 'connecting') and 0 or math.floor(math.max(0, 100 - d.session) * 2.55))
  set('Ember', (d.state == 'warn' or d.state == 'bad' or d.state == 'full') and 255 or 0)
  set('Balrog', (d.state == 'bad' or d.state == 'full') and 255 or 0)
  set('Darkness', lost and 255 or 0)
end
