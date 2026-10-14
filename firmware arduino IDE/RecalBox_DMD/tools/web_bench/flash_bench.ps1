param([string]$Tag = "cur", [int]$Rounds = 6)
$sp = "C:\Users\shan_\AppData\Local\Temp\claude\f--RETROBOXLED-worktrees-dev-core-reassignment\918f0c74-70e2-4275-9ba9-5195f180bc88\scratchpad"
$res = "F:\RETROBOXLED.worktrees\dev-deco-widgets\_page_review\flashbench_$Tag.txt"
function L($m) { $s = "$(Get-Date -Format HH:mm:ss) $m"; Add-Content $res $s; Write-Host $s }
Remove-Item $res -EA SilentlyContinue
$bin = "F:\RETROBOXLED.worktrees\dev-deco-widgets\firmware arduino IDE\RecalBox_DMD\compiled\RecalBox_DMD.ino.bin"
Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Where-Object { $_.CommandLine -match 'capture_serial_window' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -EA SilentlyContinue }
Start-Sleep 3
$ok = $false
foreach ($try in 1..3) {
    $o = & esptool --port COM4 --baud 115200 write-flash 0x10000 $bin 2>&1 | Out-String
    if ($o -match 'Hash of data verified') { $ok = $true; L "flash OK (essai $try)"; break } else { L "flash essai $try echec"; Start-Sleep 4 }
}
if (-not $ok) { L "ECHEC flash"; exit 2 }
Start-Process powershell -ArgumentList '-NoExit', '-ExecutionPolicy', 'Bypass', '-File', '"F:\RETROBOXLED.worktrees\dev-deco-widgets\firmware arduino IDE\RecalBox_DMD\tools\capture_serial_window.ps1"', '-Port', 'COM4' | Out-Null
Start-Sleep 40
try { $j = (Invoke-WebRequest 'http://192.168.0.51/load' -UseBasicParsing -TimeoutSec 10).Content | ConvertFrom-Json; L "DMD : fw=$($j.fw_version)" } catch { L "DMD /load ECHEC apres flash" }
L "banc parallele..."
$b = & "$sp\parallel_test.ps1" -Levels 1, 4, 6 -Rounds $Rounds 2>&1 | Out-String
$b -split "`n" | Where-Object { $_ -match 'parallele=' } | ForEach-Object { L $_.Trim() }
L "FIN"
