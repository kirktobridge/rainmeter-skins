#!/bin/bash
# Prints NAS stats as key|value lines for the ArdaNAS Rainmeter skin.
# Read-only, takes no input, and needs no root access.
# Meant to be the forced command of a dedicated SSH key (see README).
export PATH=/usr/sbin:/usr/bin:/sbin:/bin LC_ALL=C

read -r _ u n s i w q sq st _ < /proc/stat
echo "cpu|$((u+n+s+i+w+q+sq+st))|$((i+w))"
read -r up _ < /proc/uptime; echo "up|${up%.*}"
read -r l1 l5 l15 _ < /proc/loadavg; echo "load|$l1|$l5|$l15"
awk '/^MemTotal/{t=$2}/^MemAvailable/{a=$2}END{print "mem|"t"|"a}' /proc/meminfo
[ -r /proc/spl/kstat/zfs/arcstats ] && awk '$1=="size"{print "arc|"$3}' /proc/spl/kstat/zfs/arcstats

for h in /sys/class/hwmon/*; do
  [ -r "$h/name" ] && [ -r "$h/temp1_input" ] || continue
  t=$(cat "$h/temp1_input" 2>/dev/null) || continue
  case "$(cat "$h/name")" in
    coretemp|k10temp|zenpower) echo "ctemp|$t";;
    drivetemp) b=$(ls "$h/device/block" | head -n1)
               echo "disk|$b|$(cat "/sys/block/$b/queue/rotational")|$t";;
    nvme) b=$(basename "$(readlink -f "$h/device")"); echo "disk|$b|0|$t";;
  esac
done

command -v zpool >/dev/null && zpool list -Hp -o name,size,alloc,health |
  awk -F'\t' '{print "pool|"$1"|"$2"|"$3"|"$4}'

i=$(ip route show default | awk '{for(k=1;k<NF;k++) if($k=="dev"){print $(k+1); exit}}')
rx=$(cat "/sys/class/net/$i/statistics/rx_bytes" 2>/dev/null)
tx=$(cat "/sys/class/net/$i/statistics/tx_bytes" 2>/dev/null)
echo "net|${rx:-0}|${tx:-0}"
# Optional: GitHub backup age (seconds since the last good run, -1 = never), size and last result
backup_status=/mnt/tank/github-backup/status/status.txt
if [ -r "$backup_status" ]; then
  awk -F= -v now="$(date +%s)" '{v[$1]=$2} END{l=v["last_success"]+0; print "backup|"(l>0?now-l:-1)"|"(v["bytes"]+0)"|"(v["result"]=="ok"?"ok":"fail")}' "$backup_status"
fi
# Optional, TrueNAS only: jobs you set up that are running, or finished in the last minute
PATH=/usr/sbin:/usr/bin:/sbin:/bin timeout 6 python3 - 2>/dev/null <<'PY'
import re, subprocess, time
def row(state, name, secs=0):
    name = re.sub(r"[^A-Za-z0-9 ._%-]", "", name.split(":")[0]).strip()[:40]
    if name: print(f"job|{state}|{name}|{max(0, int(secs))}")
pool = None
for line in subprocess.run(["zpool", "status"], capture_output=True, text=True).stdout.splitlines():
    if line.strip().startswith("pool:"): pool, scrub = line.split()[1], False
    elif "scrub in progress" in line: scrub = True
    elif pool not in (None, "boot-pool") and scrub and "% done" in line:
        row("run", f"{pool} scrub {float(re.search(r'([0-9.]+)% done', line)[1]):.0f}%")
from truenas_api_client import Client
KINDS = {"cronjob.run": "cronjob", "replication.run": "replication", "cloudsync.sync": "cloudsync",
         "cloud_backup.sync": "cloud_backup", "rsynctask.run": "rsynctask"}
with Client() as c:
    seen, now = set(), time.time()
    for j in sorted(c.call("core.get_jobs", [["method", "in", list(KINDS)]]), key=lambda j: -j["id"]):
        key = (j["method"], str(j["arguments"][:1]))
        live = j["state"] in ("RUNNING", "WAITING")
        end = j["time_finished"]
        if key in seen or not live and not (end and now - end.timestamp() < 60): continue
        seen.add(key)
        t = c.call(KINDS[j["method"]] + ".query", [["id", "=", j["arguments"][0]]])
        if not t: continue
        name = t[0].get("description") or t[0].get("name") or t[0].get("desc") or j["method"]
        since = j["time_started"] if live else end
        row("run" if live else "ok" if j["state"] == "SUCCESS" else "fail", name, now - since.timestamp() if since else 0)
PY

echo "end"
