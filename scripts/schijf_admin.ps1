# Schijfruimte, deel dat admin-rechten vraagt. Schrijft alles naar C:\Users\natha\AgenticOS\schijf-admin-log.txt
#
#   Standaard (veilig): meten (schaduwkopieen, componentopslag, onleesbare mappen), twee nul-bestanden in C:\,
#                       DISM StartComponentCleanup, Docker-schijf (docker_data.vhdx) comprimeren.
#   -Instellingen     : daarbovenop hibernate uit (powercfg /h off, 13,7 GB).
#   De pagefile wordt NIET aangeraakt (gecorrigeerd 09-10-2026): de commit-lading was 60,7 van 66,2 GB; vast op 24 GB
#   had de limiet op 55,8 GB gebracht, onder het gebruik. De eerdere meting (pagefile-piek 11,7 GB) was de verkeerde maat.
#
# Terugdraaien:  powercfg /h on
# Herstelpunten/schaduwkopieen worden alleen GEMETEN, nooit verwijderd.
param([switch]$Instellingen)
$ErrorActionPreference = 'Continue'
$log = 'C:\Users\natha\AgenticOS\schijf-admin-log.txt'
function L($t) { $s = "{0} {1}" -f (Get-Date -Format 'HH:mm:ss'), $t; Add-Content -Path $log -Value $s; Write-Host $s }
function Vrij() { [math]::Round((Get-PSDrive C).Free / 1e9, 2) }
Set-Content -Path $log -Value ''
$admin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
L "start; admin=$admin; instellingen=$Instellingen; vrij=$(Vrij) GB"
if (-not $admin) { L 'GEEN admin-rechten: stop'; exit 1 }
$v0 = Vrij

L '--- schaduwkopieen: hoeveel ruimte (alleen meten) ---'
vssadmin list shadowstorage 2>&1 | ForEach-Object { if ($_.Trim()) { L $_.Trim() } }
vssadmin list shadows 2>&1 | Select-String 'creation time|Creation Time' | Select-Object -First 15 | ForEach-Object { L $_.Line.Trim() }

L '--- mappen die zonder admin onleesbaar waren (alleen meten) ---'
foreach ($p in 'C:\Program Files\WindowsApps', 'C:\Recovery', 'C:\ProgramData\Packages', 'C:\Users\roelc', 'C:\System Volume Information') {
    try {
        $s = (Get-ChildItem -LiteralPath $p -Recurse -Force -File -ErrorAction SilentlyContinue | Measure-Object Length -Sum).Sum
        L ("{0}: {1:N2} GB" -f $p, ($s / 1e9))
    } catch { L "$p : $($_.Exception.Message)" }
}

L '--- componentopslag (WinSxS) analyse ---'
dism /online /Cleanup-Image /AnalyzeComponentStore 2>&1 | Select-String 'Size|Reclaimable|Recommended|Date of Last' | ForEach-Object { L $_.Line.Trim() }

L '--- twee nul-bestanden in C:\ (1 GiB elk, 0 niet-nul bytes, gemeten) ---'
foreach ($f in 'C:\rtr1FAE.tmp', 'C:\rtrD91B.tmp') {
    if (Test-Path -LiteralPath $f) {
        try { Remove-Item -LiteralPath $f -Force -ErrorAction Stop; L "weg: $f" } catch { L "FOUT $f : $($_.Exception.Message)" }
    }
}

L '--- DISM StartComponentCleanup (zonder /ResetBase: updates blijven terug te draaien) ---'
dism /online /Cleanup-Image /StartComponentCleanup 2>&1 | Select-Object -Last 4 | ForEach-Object { if ($_.Trim()) { L $_.Trim() } }

L '--- Docker-schijf comprimeren (Docker en WSL gestopt) ---'
$vh = 'C:\Users\natha\AppData\Local\Docker\wsl\disk\docker_data.vhdx'
if (Test-Path -LiteralPath $vh) {
    wsl --shutdown 2>&1 | Out-Null
    Start-Sleep -Seconds 5
    $voor = (Get-Item -LiteralPath $vh).Length
    $dp = "select vdisk file=`"$vh`"`r`nattach vdisk readonly`r`ncompact vdisk`r`ndetach vdisk`r`nexit`r`n"
    $tmp = Join-Path $env:TEMP 'compact_docker.txt'
    Set-Content -Path $tmp -Value $dp -Encoding ascii
    diskpart /s $tmp 2>&1 | ForEach-Object { if ($_.Trim()) { L $_.Trim() } }
    $na = (Get-Item -LiteralPath $vh).Length
    L ("docker_data.vhdx: {0:N2} GB -> {1:N2} GB" -f ($voor / 1e9), ($na / 1e9))
} else { L 'docker_data.vhdx niet gevonden' }

if ($Instellingen) {
    L '--- hibernate uit ---'
    powercfg /h off 2>&1 | ForEach-Object { if ($_.Trim()) { L $_.Trim() } }
    L 'pagefile blijft ONGEMOEID: de commit-lading is te hoog om hem te verkleinen (zie hieronder)'
} else {
    L 'instellingen (hibernate) NIET uitgevoerd: draai met -Instellingen als Nathan dat wil'
}
$os = Get-CimInstance Win32_OperatingSystem
$limiet = $os.TotalVirtualMemorySize / 1MB; $gebruikt = ($os.TotalVirtualMemorySize - $os.FreeVirtualMemory) / 1MB
L ("commit-lading: {0:N1} GB van limiet {1:N1} GB ({2:N0}%). Verklein de pagefile NIET zolang dit boven ~60% staat" -f $gebruikt, $limiet, (100 * $gebruikt / $limiet))

L ("klaar; vrij {0} GB -> {1} GB (+{2})" -f $v0, (Vrij), [math]::Round((Vrij) - $v0, 2))
L 'KLAAR'
