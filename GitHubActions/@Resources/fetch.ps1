# Lists workflow runs in every repository you can reach, using the GitHub CLI (gh),
# which looks after its own login. Read-only.
# Prints:  run|<status>|<conclusion>|<repo>|<workflow>|<branch>|<start>|<updated>|<usual seconds>|<url>
#          ...then  end|<time now>   (or  err|<reason>).  Times are Unix seconds.
param([string]$Gh)
$cache = Join-Path $env:TEMP 'GitHubActions-repos.txt'
if (-not $Gh) {
    # Looked up by path too, because Rainmeter keeps its old PATH until it is restarted
    $Gh = @((Get-Command gh.exe -ErrorAction SilentlyContinue).Source,
            "$env:ProgramFiles\GitHub CLI\gh.exe",
            "$env:LOCALAPPDATA\Microsoft\WinGet\Links\gh.exe") |
        Where-Object { $_ -and (Test-Path $_) } | Select-Object -First 1
}
if (-not $Gh) { 'err|GitHub CLI (gh) not installed'; exit }
function Stop-OnAuth { if ($LASTEXITCODE -eq 4) { 'err|Not signed in: run gh auth login'; exit } }
function Get-Epoch($s) { [DateTimeOffset]::Parse($s, [Globalization.CultureInfo]::InvariantCulture).ToUnixTimeSeconds() }
# Keep only plain characters that Rainmeter will not try to interpret
function Get-Plain($s) { $s -replace '[^A-Za-z0-9 ._/()+:,&-]', '' }

# Repositories that have workflows; looked up again every 30 minutes
$repos = @()
if ((Test-Path $cache) -and (Get-Item $cache).LastWriteTime -gt (Get-Date).AddMinutes(-30)) { $repos = @(Get-Content $cache) }
if (-not $repos) {
    $all = @(& $Gh api --paginate 'user/repos?per_page=100' --jq '.[]|select(.archived|not)|.full_name' 2>$null)
    $code = $LASTEXITCODE
    Stop-OnAuth
    if ($code -ne 0) { 'err|GitHub did not answer'; exit }
    $repos = @($all | Where-Object { [int](& $Gh api "repos/$_/actions/workflows?per_page=1" --jq '.total_count' 2>$null | Select-Object -First 1) -gt 0 })
    if ($repos) { $repos | Set-Content $cache -Encoding ASCII }
}

$jq = '.workflow_runs[]|[.status,(.conclusion//\"-\"),(.workflow_id|tostring),(.name//\"-\"),(.head_branch//\"-\"),.run_started_at,.updated_at,.html_url]|@tsv'
$ok = 0
foreach ($repo in $repos) {
    $lines = @(& $Gh api "repos/$repo/actions/runs?per_page=20" --jq $jq 2>$null)
    $code = $LASTEXITCODE
    Stop-OnAuth
    if ($code -ne 0) { continue }
    $ok++
    $runs = @(foreach ($line in $lines) {
        $f = $line -split "`t"
        if ($f.Count -ge 8) {
            $start = Get-Epoch $f[5]; $end = Get-Epoch $f[6]
            # GitHub can touch a run months later; such an end time says nothing about its length
            $timed = $end - $start -lt 86400
            if (-not $timed) { $end = $start }
            [pscustomobject]@{ Status = $f[0]; Result = $f[1]; Id = $f[2]; Name = $f[3]; Branch = $f[4]
                Start = $start; End = $end; Timed = $timed; Url = $f[7] }
        }
    })
    $active = @($runs | Where-Object { $_.Status -ne 'completed' })
    $last = @($runs | Where-Object { $_.Status -eq 'completed' } | Sort-Object End -Descending | Select-Object -First 1)
    foreach ($r in $active + $last) {
        # Usual length: the median of this workflow's recent successful runs
        $past = @($runs | Where-Object { $_.Id -eq $r.Id -and $_.Result -eq 'success' -and $_.Timed } | ForEach-Object { $_.End - $_.Start } | Sort-Object)
        $usual = if ($past) { $past[[math]::Floor($past.Count / 2)] } else { 0 }
        'run|{0}|{1}|{2}|{3}|{4}|{5}|{6}|{7}|{8}' -f $r.Status, $r.Result, (Get-Plain ($repo -replace '^.*/', '')),
            (Get-Plain $r.Name), (Get-Plain $r.Branch), $r.Start, $r.End, $usual, $r.Url
    }
}
if ($repos -and $ok -eq 0) { 'err|GitHub did not answer'; exit }
"end|$([DateTimeOffset]::UtcNow.ToUnixTimeSeconds())"
