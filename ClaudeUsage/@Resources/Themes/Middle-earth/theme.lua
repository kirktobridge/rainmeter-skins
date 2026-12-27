-- d: state, session (percent), worst (percent)
function ThemeUpdate(d, set)
  local lost = d.state == 'unreachable'
  -- the staff fades as the session is used up; flame rises as any limit gets close
  set('Staff', (lost or d.state == 'connecting') and 0 or math.floor(math.max(0, 100 - d.session) * 2.55))
  set('Ember', d.state == 'warn' and 255 or 0)
  set('Balrog', (d.state == 'bad' or d.state == 'full') and 255 or 0)
  set('Darkness', lost and 255 or 0)
end
