# ArdaNAS

A themable [Rainmeter](https://www.rainmeter.net/) skin that shows live stats from a TrueNAS SCALE server:
status, uptime, CPU, RAM, pool usage, network and temperatures.

![The Middle-earth theme: healthy, warning, pool degraded and unreachable](docs/middle-earth.png)

In the **Middle-earth** theme the landscape is the status light. All is quiet when the NAS is healthy, one beacon
burns for a warning, all three are lit when something is badly wrong, and the Eye appears when the NAS can't be
reached. Uptime follows Frodo's road: each day up is a day of the 184-day journey from Hobbiton to Mount Doom.
The writing on the Ring glows with CPU load.

The scenery also follows the time of day:

![The Middle-earth theme at dawn, day, dusk and night](docs/hours.png)

**Slate** is the plain theme:

<img src="docs/slate.png" width="280" alt="The Slate theme">

## Requirements

- Windows 10 or 11 with Rainmeter 4.5 or later, and the built-in OpenSSH client
- A NAS with SSH turned on. Built for and tested on TrueNAS SCALE 25.10 with an Intel CPU and SATA drives.
  AMD and NVMe temperatures are supported in the script but untested. Other Linux servers with ZFS may work.

## Setup

Use a NAS account that has a home folder and is allowed to log in over SSH. It doesn't need admin rights.
In PowerShell, from this folder, with `user@nas-address` replaced by yours:

1. **Connect once** and check that the fingerprint is really your NAS before you accept it. The skin refuses hosts
   Windows doesn't know.

   ```powershell
   ssh user@nas-address
   ```

2. **Make a key just for the skin.** Leave the passphrase empty, because the skin runs unattended.

   ```powershell
   ssh-keygen -t ed25519 -C rainmeter-stats -f "$env:USERPROFILE\.ssh\nas_rainmeter"
   ```

3. **Copy the stats script to the NAS and authorise the key for that script only.**

   ```powershell
   scp server/nas-stats.sh user@nas-address:nas-stats.sh
   $pub = Get-Content "$env:USERPROFILE\.ssh\nas_rainmeter.pub"
   "restrict,command=`"bash ~/nas-stats.sh`" $pub" | ssh user@nas-address "umask 077; mkdir -p ~/.ssh; (echo; tr -d '\r') >> ~/.ssh/authorized_keys"
   ```

4. **Test it.** This should print a list of stats ending in `end`:

   ```powershell
   ssh -i "$env:USERPROFILE\.ssh\nas_rainmeter" -o IdentitiesOnly=yes user@nas-address
   ```

5. **Install the skin.** Copy this `ArdaNAS` folder into your Rainmeter `Skins` folder, set `Host`, `WebUI` and
   `Pool` at the top of `ArdaNAS.ini`, then choose *Refresh all* in Rainmeter and load it.

Right-click the skin to switch themes or preview each state. Double-click it to open the NAS web page.

## Security

- The key is limited by `restrict,command=...`: it can only run the stats script. It can't open a shell, copy files
  or forward ports. The script is read-only, takes no input and needs no root access.
- The private key has no passphrase, so anyone who copies it can read these stats. Keep it out of synced folders.
- To revoke access, delete the `rainmeter-stats` line from `~/.ssh/authorized_keys` on the NAS.
- Themes can include Lua code that runs on your PC. Only install themes you trust.
- Each refresh (every 15 seconds by default) is a new SSH login in the NAS's logs. Raise `Poll` for fewer.

## Troubleshooting

- **Unreachable, but the NAS is up:** run the test in step 4. On TrueNAS, editing the user in the web page may
  rewrite `authorized_keys` and drop the key; if so, repeat step 3.
- **"... MISSING":** `Pool` must match your pool's name exactly.
- Up to three drives are shown.

## Backup line (optional)

The skin can show the age and size of a nightly backup, amber if the last run failed and red after 2 days without a
good one. Point `backup_status` in `server/nas-stats.sh` at a file your backup job writes, holding `last_success=`
(Unix time), `result=` (`ok` or `fail`) and `bytes=`. Without that file the line stays hidden.

## Running and scheduled jobs (TrueNAS only)

The skin shows your cron, replication, cloud sync, rsync and scrub jobs while they run, and for a minute after they
finish, so quick ones aren't missed. Jobs are named by their description, up to the first colon. TrueNAS only lists
other users' jobs to accounts with admin rights, so with a plain account only scrubs show. Snapshots are instant and
aren't listed.

It also lists the next four things scheduled, soonest first, in your PC's time zone. Snapshot tasks due at the same time
are counted together. A scrub shows the date it will really run, since TrueNAS skips it if the last one was too recent.

## Time of day

The Middle-earth scenery follows the sun: dawn, day, dusk and night, fading from one to the next. Set `Zip` in
`ArdaNAS.ini` to your US ZIP code and refresh the skin. Sunrise and sunset are worked out on your PC, with nothing sent
anywhere. Without a ZIP code it assumes 6:30 and 19:00. Outside the US, add your own line to `@Resources/zips.lua`
(for example `000=51.5,-0.1`) and use that number plus two digits, such as `00000`.

To keep one time of day, right-click the skin and choose it under *Time*. Slate looks the same all day.

## Making a theme

Each folder in `@Resources/Themes` is a theme: `theme.inc` holds the colours, wording and layout, and an
optional `theme.lua` can define `ThemeUpdate(d, set)` for custom behaviour. Copy one, then add it to the menu at the
top of `ArdaNAS.ini`. `make-art.py` in the Middle-earth folder
regenerates its artwork.

## Licence

See the [main README](../README.md#licence).
