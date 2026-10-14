param([int]$Passes = 3, [string]$Browser = "chrome")
$exe = if ($Browser -eq "chrome") { "C:\Program Files\Google\Chrome\Application\chrome.exe" } else { "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" }
$prof = "F:\RETROBOXLED.worktrees\dev-deco-widgets\_page_review\_prof_$Browser"
$logdir = "F:\RETROBOXLED.worktrees\dev-deco-widgets\firmware arduino IDE\RecalBox_DMD\tools\serial_logs"
function Read-Log { $f = (Get-ChildItem $logdir | Sort-Object LastWriteTime -Descending | Select-Object -First 1).FullName; for ($i = 0; $i -lt 8; $i++) { try { return @(Get-Content $f -ErrorAction Stop) } catch { Start-Sleep -Milliseconds 300 } }; return @() }
$before = (Read-Log).Count
$pages = 'config/basic','config/playlist','config/network','config/widgets','config/media','config/button','config/clock','config/place','config/events','config/quotes','config/clockcolors',''
$res = @(); $err = 0; $tot = 0
for ($k = 0; $k -lt $Passes; $k++) {
    foreach ($pg in $pages) {
        $url = "http://192.168.0.51/$pg"
        $out = "$env:TEMP\dom_$Browser.txt"; Remove-Item $out -EA SilentlyContinue
        $p = Start-Process $exe -ArgumentList "--headless=new", "--disable-gpu", "--user-data-dir=$prof", "--virtual-time-budget=40000", "--dump-dom", $url -PassThru -WindowStyle Hidden -RedirectStandardOutput $out
        if (-not $p.WaitForExit(45000)) { $p.Kill() }
        Start-Sleep -Milliseconds 2500
        $dom = if (Test-Path $out) { Get-Content $out -Raw -Encoding UTF8 } else { "" }
        $tot++
        $ov = [regex]::Match($dom, '<div id="pageLoadingOverlay"[^>]*>').Value; $bad = ($dom -match 'id="msg"[^>]*display:\s*block') -or ($ov -eq "" -or $ov -notmatch 'display:\s*none')
        if ($bad) { $err++ }
        $res += [pscustomobject]@{ pass = $k + 1; page = "/$pg"; erreur_page = $bad; dom = $dom.Length }
    }
}
$after = Read-Log
$new = $after[$before..($after.Count - 1)]
$ok = ($new | Select-String '\[WEB\] load:').Count
$stall = ($new | Select-String 'tcpSendAll stall').Count
$rst = ($new | Select-String 'tcpSendAll erreur').Count
$abj = ($new | Select-String 'sendJsonBounded: abandon').Count
$abp = ($new | Select-String 'sendGzipHtml: (en-tete non|bloc bloque)').Count
"== $Browser : $tot chargements de page, $err avec message d'erreur dans la page"
"== cote DMD : /load traites=$ok ; envois JSON abandonnes=$abj ; pages abandonnees=$abp ; stalls EAGAIN=$stall ; resets errno=$rst"
$res | Where-Object erreur_page | Format-Table -AutoSize | Out-String


