# Asks the installed Claude Code program for plan usage. "/usage" is answered by the
# program itself (no tokens spent), and it looks after its own login.
# Prints:  limit|<name>|<percent>|<reset time>   ...then  end   (or  err|<reason>)
$exe = Get-ChildItem "$env:USERPROFILE\.vscode\extensions\anthropic.claude-code-*\resources\native-binary\claude.exe" -ErrorAction SilentlyContinue |
    Sort-Object { if ($_.FullName -match 'claude-code-(\d+\.\d+\.\d+)') { [version]$Matches[1] } else { [version]'0.0.0' } } |
    Select-Object -Last 1 -ExpandProperty FullName
if (-not $exe) { $exe = (Get-Command claude.exe -ErrorAction SilentlyContinue).Source }
if (-not $exe) { 'err|Claude Code not found'; exit }

Set-Location $env:TEMP
# Haiku, no tools and a 1 cent cap are only a safety net, in case a future version
# ever treats "/usage" as a normal message.
$out = $null | & $exe -p '/usage' --safe-mode --no-session-persistence --model haiku --tools '""' --max-budget-usd 0.01
$found = $false
foreach ($line in $out) {
    if ($line -match '^\s*(Current [^:]+):\s*(\d+)(?:\.\d+)?% used(.*)$') {
        $name = $Matches[1]; $pct = $Matches[2]; $rest = $Matches[3]
        $reset = ''
        if ($rest -match 'resets\s+([^(]+)') { $reset = $Matches[1].Trim() }
        "limit|$name|$pct|$reset"
        $found = $true
    }
}
if ($found) { 'end' } else { 'err|No data (signed in?)' }
