# AgenticOS auto-sync (lokale vault <-> GitHub), elk half uur via de taak "AgenticOS GitHub Sync".
# 1. eigen wijzigingen committen  2. binnenhalen met merge (geen rebase: 250 commits herschrijven botst elke keer)
# 3. pushen. Elke stap meldt ok of fout in sync.log; nooit een stille fout (de oude versie pushte alleen
# en zweeg toen GitHub weigerde, van 29-09 tot 08-12-2026). Wist niets, forceert niets.
$ErrorActionPreference = "Continue"
$Repo = $PSScriptRoot
if (-not $Repo) { $Repo = Split-Path -Parent $MyInvocation.MyCommand.Path }
Set-Location $Repo
$log = Join-Path $Repo "sync-$env:COMPUTERNAME.log"   # eigen log per pc (niet in git): twee pc's in één log botst bij elke sync
function Log($m) { "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')  $m" | Add-Content -Path $log -Encoding utf8 }
$git = @('-c', 'user.name=Nathan', '-c', 'user.email=nathan@charut.be')

if (Test-Path (Join-Path $Repo ".git\MERGE_HEAD")) { Log "FOUT: een samenvoeging staat nog open; los die eerst op"; exit 1 }

git add -A 2>&1 | Out-Null
if (git status --porcelain) {
    git @git commit -q -m ("auto-sync: " + (Get-Date -Format "yyyy-MM-dd HH:mm")) 2>&1 | Out-Null
    if ($LASTEXITCODE -ne 0) { Log "FOUT: commit mislukt"; exit 1 }
}

$uit = git @git pull --no-rebase --no-edit origin main 2>&1
if ($LASTEXITCODE -ne 0) {
    git merge --abort 2>$null
    Log ("FOUT: binnenhalen botst, niets verloren, push overgeslagen: " + (($uit | Select-String 'CONFLICT') -join '; '))
    exit 1
}

$uit = git push origin main 2>&1
if ($LASTEXITCODE -eq 0) { Log "ok: gesynct ($(git rev-parse --short HEAD))" }
else { Log ("FOUT: push geweigerd: " + (($uit | Select-Object -Last 2) -join ' ')); exit 1 }
