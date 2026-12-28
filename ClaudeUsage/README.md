# ClaudeUsage

A themable [Rainmeter](https://www.rainmeter.net/) skin that shows how much of your Claude plan's session and weekly
limits you have used, and when each one resets. The marker on each bar shows how much of the period has passed.

![The Middle-earth theme at dawn, day, dusk and night, with previewed numbers](docs/hours.png)

In the **Middle-earth** theme a wizard stands in Lothlórien. His staff fades and the lamps in the trees go out as the
session is used up, and a Balrog appears from 90%.
**Slate** is the plain theme.

## Requirements

- Windows 10 or 11 with Rainmeter 4.5 or later
- Claude Code, signed in with a Claude plan. The skin uses the copy inside the VS Code extension, or `claude.exe` if
  it is on your PATH.

## Setup

Copy this `ClaudeUsage` folder into your Rainmeter `Skins` folder, choose *Refresh all* in Rainmeter and load it.

Right-click the skin to check now, switch themes or preview each state. Double-click it to open your usage page.

## Time of day

The Middle-earth scenery follows the sun: dawn, day, dusk and night, fading from one to the next. Set `Zip` in
`ClaudeUsage.ini` to your US ZIP code and refresh the skin. Sunrise and sunset are worked out on your PC, with nothing sent
anywhere. Without a ZIP code it assumes 6:30 and 19:00. Outside the US, add your own line to `@Resources/zips.lua`
(for example `000=51.5,-0.1`) and use that number plus two digits, such as `00000`.

To keep one time of day, right-click the skin and choose it under *Time*. Slate looks the same all day.

## How it works

Every 5 minutes (`Poll` in `ClaudeUsage.ini`) `@Resources/fetch.ps1` runs Claude Code's own `/usage` command, which
the program answers itself without spending tokens. The skin never reads your login. As a safety net, the command is
limited to the Haiku model, no tools and a budget of 1 cent.

## Troubleshooting

- **"No data (signed in?)":** open Claude Code and check that you are signed in. If you are, a new version may have
  changed the wording of `/usage`, which `fetch.ps1` reads.
- **"Claude Code not found":** install the VS Code extension, or put `claude.exe` on your PATH and restart Rainmeter.

## Licence

See the [main README](../README.md#licence).
