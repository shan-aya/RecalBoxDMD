# worktree_status.ps1 -- etat de TOUS les worktrees du depot (a lancer au debut de chaque session de travail).
# Colonnes : branche, retard / avance sur la base, modifs (fichiers suivis modifies), non suivis, dernier commit, statut.
#   FUSIONNEE = aucun commit propre : tout est deja dans la base -> le worktree peut etre retire (git worktree remove <dossier>)
#   ACTIVE    = commits propres non fusionnes : a terminer, ou a abandonner s'il s'agit d'un spike
#   SALE      = fichiers modifies ou non suivis : a regarder AVANT de retirer le worktree
# Usage : powershell -File worktree_status.ps1 [-Base master]
param([string]$Base = "master")
$repo = (git -C $PSScriptRoot rev-parse --show-toplevel 2>$null)
if (-not $repo) { throw "pas dans un depot Git" }
$out = @(); $cur = @{}
foreach ($line in (git -C $repo worktree list --porcelain)) {
    if ($line -match '^worktree (.+)$') { $cur = @{ path = $Matches[1].Trim() }; $out += , $cur }
    elseif ($line -match '^branch refs/heads/(.+)$') { $cur.branch = $Matches[1] }
    elseif ($line -match '^detached') { $cur.branch = '(detache)' }
}
$rows = foreach ($w in $out) {
    if ($w.path -like 'C:/*') { continue }                       # worktrees de bisection temporaires
    $b = if ($w.branch) { $w.branch } else { '?' }
    $behind = '?'; $ahead = '?'
    if ($b -ne '(detache)' -and $b -ne '?') {
        $lr = (git -C $w.path rev-list --left-right --count "$Base...$b" 2>$null) -split "\s+"
        if ($lr.Count -ge 2) { $behind = [int]$lr[0]; $ahead = [int]$lr[1] }
    }
    $st = @(git -C $w.path status --porcelain 2>$null)
    $mod = @($st | Where-Object { $_ -notmatch '^\?\?' }).Count
    $unt = @($st | Where-Object { $_ -match '^\?\?' }).Count
    $status = if ($b -eq $Base) { 'BASE' } elseif ($mod -gt 0 -or $unt -gt 0) { 'SALE' } elseif ($ahead -is [int] -and $ahead -eq 0) { 'FUSIONNEE' } else { 'ACTIVE' }
    [pscustomobject]@{ branche = $b; retard = $behind; avance = $ahead; modifs = $mod; non_suivis = $unt; dernier_commit = (git -C $w.path log -1 --format="%cs" 2>$null); statut = $status }
}
"worktrees : $(@($rows).Count)   base : $Base   (retard = commits de la base absents de la branche ; avance = commits propres)"
$rows | Sort-Object @{ e = { switch ($_.statut) { 'BASE' { 0 } 'ACTIVE' { 1 } 'SALE' { 2 } default { 3 } } } }, @{ e = { if ($_.retard -is [int]) { $_.retard } else { -1 } }; Descending = $true } | Format-Table branche, retard, avance, modifs, non_suivis, dernier_commit, statut -AutoSize | Out-String -Width 160
$f = @($rows | Where-Object statut -eq 'FUSIONNEE').Count
if ($f) { "-> $f worktree(s) FUSIONNE(S) : a retirer avec  git worktree remove <dossier>  puis  git branch -d <branche>" }
$late = @($rows | Where-Object { $_.statut -eq 'ACTIVE' -and $_.retard -is [int] -and $_.retard -gt 20 }).Count
if ($late) { "-> $late branche(s) ACTIVE(S) a plus de 20 commits de retard : git merge $Base dans la branche avant de continuer" }
