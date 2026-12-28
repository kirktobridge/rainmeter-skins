# GitHubActions

A themable [Rainmeter](https://www.rainmeter.net/) skin that shows the GitHub Actions runs in progress across all the
repositories you can reach. With nothing running, it shows how the last run ended.

![The Middle-earth theme at dawn, day, dusk and night, with previewed runs](docs/hours.png)

In the **Middle-earth** theme a rider of Rohan sets out from Edoras for each run, and crosses the plain as it
progresses. Waiting runs are riders standing ready.
**Slate** is the plain theme.

## Requirements

- Windows 10 or 11 with Rainmeter 4.5 or later
- The [GitHub CLI](https://cli.github.com/), signed in on Windows (a login inside WSL doesn't count)

## Setup

1. Install the GitHub CLI and sign in:

   ```powershell
   winget install GitHub.cli
   gh auth login
   ```

2. Copy this `GitHubActions` folder into your Rainmeter `Skins` folder, choose *Refresh all* in Rainmeter and load it.

Click a run to open it on GitHub. Right-click the skin to check now, switch themes or preview each state.

## Time of day

The Middle-earth scenery follows the sun: dawn, day, dusk and night, fading from one to the next. Set `Zip` in
`GitHubActions.ini` to your US ZIP code and refresh the skin. Sunrise and sunset are worked out on your PC, with nothing sent
anywhere. Without a ZIP code it assumes 6:30 and 19:00. Outside the US, add your own line to `@Resources/zips.lua`
(for example `000=51.5,-0.1`) and use that number plus two digits, such as `00000`.

To keep one time of day, right-click the skin and choose it under *Time*. Slate looks the same all day.

## Good to know

- `gh` looks after the login; the skin never sees it and only reads from GitHub.
- It checks every 30 seconds (`Poll` in `GitHubActions.ini`), with one request per repository that has workflows. If
  you have many, raise `Poll` to stay within GitHub's hourly request limit.
- Bars are estimates, based on how long the workflow's recent successful runs took.
- Up to five runs are shown.
- The list of repositories is kept for 30 minutes. If a new one is missing, delete
  `%TEMP%\GitHubActions-repos.txt`.

## Licence

See the [main README](../README.md#licence).
