# capture_serial_window.ps1 -- lecture octet par octet de COM4 (115200), affichage visible + journal horodate dans serial_logs\ (sans menu de choix de port)
param([string]$Port = "COM4", [int]$Baud = 115200)
$dir = Join-Path $PSScriptRoot "serial_logs"; New-Item -ItemType Directory -Force $dir | Out-Null
$out = Join-Path $dir ("dmd_capture_" + (Get-Date -Format "yyyy-MM-dd_HHmmss") + ".txt")
$sp = New-Object System.IO.Ports.SerialPort $Port, $Baud, "None", 8, "One"; $sp.ReadTimeout = 500; $sp.DtrEnable = $false; $sp.RtsEnable = $false
$sp.Open(); Write-Host "=== $Port @ $Baud -- $out ===" -ForegroundColor Cyan
$buf = New-Object System.Collections.Generic.List[byte]
while ($true) {
  try { $b = $sp.ReadByte() } catch [System.TimeoutException] { continue } catch { Start-Sleep -Milliseconds 300; continue }
  if ($b -eq 10) { $line = [Text.Encoding]::UTF8.GetString($buf.ToArray()).TrimEnd("`r"); $buf.Clear(); $stamp = (Get-Date).ToString("HH:mm:ss.fff") + " " + $line; Add-Content -Path $out -Value $stamp -Encoding UTF8; Write-Host $stamp }
  else { [void]$buf.Add([byte]$b) }
}
