# GitHubActions

A themable [Rainmeter](https://www.rainmeter.net/) skin that shows the GitHub Actions runs in progress across all the
repositories you can reach. With nothing running, it shows how the last run ended.

In the **Middle-earth** theme one beacon of Gondor burns for each run in progress, and waiting runs smoulder.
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
