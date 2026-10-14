param([int[]]$Levels = @(1, 2, 4, 6), [int]$Rounds = 5)
$logdir = "F:\RETROBOXLED.worktrees\dev-deco-widgets\firmware arduino IDE\RecalBox_DMD\tools\serial_logs"
function Read-Log { $f = (Get-ChildItem $logdir | Sort-Object LastWriteTime -Descending | Select-Object -First 1).FullName; for ($i = 0; $i -lt 8; $i++) { try { return @(Get-Content $f -ErrorAction Stop) } catch { Start-Sleep -Milliseconds 300 } }; return @() }
Add-Type -AssemblyName System.Net.Http
$urls = '/load', '/lang', '/lsplaylists', '/lsgifdirs', '/load', '/lang'
foreach ($n in $Levels) {
    $before = (Read-Log).Count; $okc = 0; $koc = 0; $times = @()
    for ($r = 0; $r -lt $Rounds; $r++) {
        $clients = @(); $tasks = @()
        for ($i = 0; $i -lt $n; $i++) {
            $h = New-Object System.Net.Http.HttpClientHandler; $c = New-Object System.Net.Http.HttpClient($h); $c.Timeout = [TimeSpan]::FromSeconds(8)
            $clients += $c; $tasks += $c.GetAsync("http://192.168.0.51" + $urls[$i % $urls.Count], [System.Net.Http.HttpCompletionOption]::ResponseContentRead)
        }
        $sw = [Diagnostics.Stopwatch]::StartNew()
        foreach ($t in $tasks) { try { if ($t.Wait(9000) -and $t.Result.IsSuccessStatusCode) { $okc++ } else { $koc++ } } catch { $koc++ } }
        $times += $sw.ElapsedMilliseconds
        $clients | ForEach-Object { $_.Dispose() }
        Start-Sleep -Milliseconds 1500
    }
    $new = (Read-Log) | Select-Object -Skip $before
    $ab = ($new | Select-String 'sendJsonBounded: abandon').Count
    "parallele=$n : requetes OK=$okc ECHEC=$koc | abandons cote DMD=$ab | duree par vague moy=$([int](($times|Measure-Object -Average).Average)) ms"
}
