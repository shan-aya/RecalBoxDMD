# worktree_report.ps1 -- etat de TOUS les worktrees du depot (lecture seule, ne supprime RIEN).
# Usage : powershell -File worktree_report.ps1 [-Repo F:\RETROBOXLED]
# Classe : ACTIF (modifications non commitees OU commits non fusionnes) / FUSIONNE (propre, tout est dans main, alpha ou master : candidat au nettoyage, A VALIDER) / TEMPORAIRE (detache).
param([string]$Repo = (Split-Path (git rev-parse --git-common-dir) -Parent))
$targets = @("main", "alpha", "master") | ? { git -C $Repo rev-parse --verify --quiet $_ }
$rows = @(); $cur = @{}
foreach ($l in (git -C $Repo worktree list --porcelain) + "") {
    if ($l -like "worktree *") { $cur = @{ path = $l.Substring(9) } }
    elseif ($l -like "branch *") { $cur.branch = $l.Substring(7).Replace("refs/heads/", "") }
    elseif ($l -eq "detached") { $cur.branch = "(detache)" }
    elseif ($l -eq "" -and $cur.path) {
        $p = $cur.path; $dirty = 0; $unmerged = -1; $date = ""
        if (Test-Path $p) {
            $dirty = (git -C $p status --porcelain 2>$null | ? { $_ -notmatch "^\?\? " } | Measure-Object).Count
            $untracked = (git -C $p status --porcelain 2>$null | ? { $_ -match "^\?\? " } | Measure-Object).Count
            $date = git -C $p log -1 --format=%cs 2>$null
            if ($cur.branch -and $cur.branch -ne "(detache)") {
                $unmerged = 999999
                foreach ($t in $targets) { $n = [int](git -C $Repo rev-list --count "$t..$($cur.branch)" 2>$null); if ($n -lt $unmerged) { $unmerged = $n } }
            }
        }
        $cls = if ($cur.branch -eq "(detache)") { "TEMPORAIRE" } elseif ($dirty -gt 0 -or $unmerged -gt 0) { "ACTIF" } else { "FUSIONNE" }
        $rows += [pscustomobject]@{ Classe = $cls; Branche = $cur.branch; Modifs = $dirty; NonFusionnes = $unmerged; Dernier = $date; Chemin = $p }
        $cur = @{}
    }
}
$rows | Sort-Object Classe, Branche | Format-Table -AutoSize
"Total : $($rows.Count) worktrees ; ACTIF=$(($rows|?{$_.Classe -eq 'ACTIF'}).Count) FUSIONNE=$(($rows|?{$_.Classe -eq 'FUSIONNE'}).Count) TEMPORAIRE=$(($rows|?{$_.Classe -eq 'TEMPORAIRE'}).Count)"