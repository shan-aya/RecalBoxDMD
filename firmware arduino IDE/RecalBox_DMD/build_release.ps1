# ============================================
# build_release.ps1 -- Regenere le dossier _release local en une seule
# commande (firmware + PC Toolkit + scripts Recalbox)
# ============================================
# A executer depuis la RACINE du checkout "master" (celui qui a _release/,
# scripts/manual/, tools/dist*) -- PAS depuis un worktree de dev.
#
# Cree/regenere en une seule commande tout ce qui, avant ce script, se
# faisait a la main (session du 13-14/09/2026) :
#   1. Compile le firmware (compile.ps1)
#   2. Copie/renomme les binaires firmware dans DMD_firmware/, zip
#   3. Copie les scripts Recalbox (userscripts/ + dmd_helpers/ +
#      scripts/manual/) dans recalbox_scripts/, zip
#   4. Build le portable .exe (PyInstaller)
#   5. Build l'installeur .exe (Inno Setup)
#   6. Build le .msi (cx_Freeze) -- NON BLOQUANT si echec (probleme connu
#      cx_Freeze 8.7.0/Python 3.14, voir DECISIONS.md du 2026-09-14 :
#      bdist_msi ne produit rien sans lever d'erreur). L'ancien .msi de la
#      release est alors conserve tel quel, avec un avertissement clair.
#   7. Reconstruit le zip source (perimetre identique a
#      tools/RecalBoxDMD_tool_v6243/ publie sur GitHub)
#   8. Genere CHANGELOG_this_release.md (derniere entree "safe-modify" de
#      RecalBox_DMD.ino/RecalBoxDMD_GUI.py/RecalBoxDMD_tool.py -- journal
#      technique interne, distinct du CHANGELOG.md public/traduit)
#   9. Copie tout dans _release/RecalBoxDMD_<FirmwareLabel>_t<ToolkitBuild>/
#
# Ne touche PAS a GitHub (pas de commit/push) -- volontaire : la procedure
# de publication reste un geste separe et deliberement manuel (voir la
# section "Procedure de mise a jour du depot GitHub public" dans
# DECISIONS.md), ce script se limite a preparer les artefacts locaux.
#
# Usage :
#   .\build_release.ps1                        # versions par defaut (v4.x / build toolkit auto)
#   .\build_release.ps1 -ToolkitBuild 7148      # force un numero de build toolkit (sinon auto)
#   .\build_release.ps1 -SkipMsi                # saute carrement l'etape .msi (plus rapide)

param(
    [string]$FirmwareLabel = "v4.x",
    [string]$ToolkitBuild  = "",
    [switch]$SkipMsi
)

$ErrorActionPreference = "Stop"
$root        = $PSScriptRoot
$tools       = Join-Path $root "tools"

function Step($msg) { Write-Host "`n=== $msg ===" -ForegroundColor Cyan }
function Warn($msg) { Write-Host "AVERTISSEMENT: $msg" -ForegroundColor Yellow }

# v3 - 2026-09-23 - safe-modify - Remplace Compress-Archive : sous Windows
# PowerShell 5.1, il ecrit les chemins des sous-dossiers avec des ANTISLASHS
# ("dmd_helpers\x.py", constate dans RB_scripts.zip du build 7651). Sous
# Linux (Recalbox), unzip ne recree alors pas les sous-dossiers : il produit
# des fichiers nommes "dmd_helpers\x.py" a plat. Zippe le CONTENU de
# $SourceDir (comme Compress-Archive -Path "$SourceDir\*") avec des "/".
function New-ZipFromFolder {
    param([string]$SourceDir, [string]$ZipPath)
    Add-Type -AssemblyName System.IO.Compression
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    if (Test-Path $ZipPath) { Remove-Item $ZipPath -Force }
    $base = (Resolve-Path $SourceDir).Path.TrimEnd('\')
    $fs = [IO.File]::Open($ZipPath, [IO.FileMode]::CreateNew)
    $za = New-Object IO.Compression.ZipArchive($fs, [IO.Compression.ZipArchiveMode]::Create)
    try {
        foreach ($f in Get-ChildItem -LiteralPath $base -Recurse -File | Sort-Object FullName) {
            $name = $f.FullName.Substring($base.Length + 1).Replace('\', '/')
            [void][IO.Compression.ZipFileExtensions]::CreateEntryFromFile($za, $f.FullName, $name, [IO.Compression.CompressionLevel]::Optimal)
        }
    } finally {
        $za.Dispose(); $fs.Dispose()
    }
}

# Extrait l'entree de changelog LA PLUS RECENTE de l'en-tete "safe-modify"
# d'un fichier source (convention deja en place dans RecalBox_DMD.ino/
# RecalBoxDMD_GUI.py/RecalBoxDMD_tool.py -- voir la skill safe-modify).
# Format de chaque entree : "// v<N> - <date> - safe-modify - ..." ou
# "# v<N> - <date> - safe-modify - ..." -- le separateur est parfois un
# tiret simple, parfois un tiret cadratin ("—") selon le fichier, d'ou le
# [-—] dans le motif. Chaque entree s'etend jusqu'au debut de la
# suivante (les entrees sont toujours triees de la plus recente a la plus
# ancienne) -- ne depend d'aucun tag/historique git, fonctionne meme entre
# 2 branches sans ancetre commun.
function Get-LatestChangelogEntry {
    param([string]$FilePath, [string]$Label)
    if (-not (Test-Path $FilePath)) { return $null }
    $content = Get-Content $FilePath -Raw -Encoding UTF8
    $pattern = '(?m)^(?://|#)\s*v(\d+)\s*[-—]\s*(\d{4}-\d{2}-\d{2})\s*[-—]\s*safe-modify\s*[-—].*$'
    $ms = [regex]::Matches($content, $pattern)
    if ($ms.Count -eq 0) { return $null }
    $first = $ms[0]
    $endIdx = if ($ms.Count -gt 1) { $ms[1].Index } else { $content.Length }
    $entryText = $content.Substring($first.Index, $endIdx - $first.Index).TrimEnd()
    $lines = ($entryText -split "`r?`n") | ForEach-Object { $_ -replace '^\s*(//|#)\s?', '' }
    [PSCustomObject]@{
        Label   = $Label
        Version = "v$($first.Groups[1].Value)"
        Date    = $first.Groups[2].Value
        Text    = ($lines -join "`n").TrimEnd()
    }
}

# v2 -- safe-modify -- numero de build toolkit AUTO-DERIVE (convention
# confirmee par l'utilisateur le 2026-09-19 : concatenation du numero de
# version interne "v<N>" de RecalBoxDMD_GUI.py suivi de celui de
# RecalBoxDMD_tool.py, ex. GUI v71 + tool v48 = "7148") au lieu d'un
# -ToolkitBuild tape a la main a chaque release (source d'oubli -- c'est
# exactement ce qui avait cause le decalage corrige en v70/v71 de
# RecalBoxDMD_GUI.py, TOOLKIT_RELEASE_VERSION). -ToolkitBuild reste
# disponible pour forcer une valeur explicite si besoin (ex. rebuild d'un
# numero deja publie), sinon deduit ici des 2 fichiers sources.
if ([string]::IsNullOrWhiteSpace($ToolkitBuild)) {
    $guiVer  = Get-LatestChangelogEntry (Join-Path $tools "RecalBoxDMD_GUI.py")  "GUI"
    $toolVer = Get-LatestChangelogEntry (Join-Path $tools "RecalBoxDMD_tool.py") "Tool"
    if (-not $guiVer -or -not $toolVer) {
        throw "Impossible de deduire -ToolkitBuild automatiquement (version 'safe-modify' introuvable dans RecalBoxDMD_GUI.py et/ou RecalBoxDMD_tool.py) -- passe -ToolkitBuild explicitement."
    }
    $ToolkitBuild = "$($guiVer.Version.TrimStart('v'))$($toolVer.Version.TrimStart('v'))"
    Write-Host "ToolkitBuild auto-derive : $ToolkitBuild (GUI $($guiVer.Version) + Tool $($toolVer.Version))" -ForegroundColor Cyan
}
$releaseDir = Join-Path $root "_release\RecalBoxDMD_${FirmwareLabel}_t${ToolkitBuild}"

if (-not (Test-Path (Join-Path $root "compile.ps1"))) {
    throw "compile.ps1 introuvable a la racine ($root) -- ce script doit tourner depuis le checkout master, pas un worktree de dev."
}
New-Item -ItemType Directory -Path $releaseDir -Force | Out-Null

# --- 1) Firmware ---
Step "1/9 Compilation firmware"
# v1 - 2026-09-18 - safe-modify - BUG REEL trouve en test materiel (cycle de
# republication build 6301) : arduino-cli emet une note informative
# ("#pragma message: Compiling for original ESP32...") sur stderr -- sans
# rapport avec un echec de compilation (compile.ps1 seul, sans le
# $ErrorActionPreference="Stop" global de CE script, l'a toujours ignoree
# sans souci sur des dizaines de compilations cette session). Mais SOUS ce
# $ErrorActionPreference="Stop" (tete de ce script), PowerShell remonte
# cette simple note comme une exception terminale (NativeCommandError),
# stoppant le cycle de release AVANT que la compilation elle-meme n'ait
# fini -- confirme : le .bin de sortie datait encore du cycle precedent
# apres cet echec silencieux. Fix : ErrorActionPreference assoupli
# localement le temps de cet appel precis (compile.ps1 ecrit deja son
# propre message d'echec + $LASTEXITCODE fiable en cas de vraie erreur,
# verifie juste apres comme avant).
$prevEAP = $ErrorActionPreference
$ErrorActionPreference = "Continue"
& (Join-Path $root "compile.ps1")
$ErrorActionPreference = $prevEAP
if ($LASTEXITCODE -ne 0) { throw "Echec compilation firmware (voir sortie ci-dessus)." }

Step "2/9 Copie des binaires firmware"
$fwSrc = Join-Path $root "compiled"
$fwDst = Join-Path $releaseDir "DMD_firmware"
# Repart de zero -- evite qu'un ancien nom de fichier (ex. changement de
# FirmwareLabel entre 2 executions) reste indefiniment a cote du nouveau.
if (Test-Path $fwDst) { Remove-Item $fwDst -Recurse -Force }
New-Item -ItemType Directory -Path $fwDst -Force | Out-Null
Copy-Item (Join-Path $fwSrc "RecalBox_DMD.ino.bin")            (Join-Path $fwDst "RecalBoxDMD_app.bin")    -Force
Copy-Item (Join-Path $fwSrc "RecalBox_DMD.ino.merged.bin")     (Join-Path $fwDst "RecalBoxDMD_merged.bin") -Force
Copy-Item (Join-Path $fwSrc "RecalBox_DMD.ino.bootloader.bin") (Join-Path $fwDst "bootloader.bin")  -Force
Copy-Item (Join-Path $fwSrc "RecalBox_DMD.ino.partitions.bin") (Join-Path $fwDst "partitions.bin")  -Force
$bootApp0Dst = Join-Path $fwDst "boot_app0.bin"
if (-not (Test-Path $bootApp0Dst)) {
    $bootApp0Src = Get-ChildItem "$env:LOCALAPPDATA\Arduino15\packages\esp32" -Recurse -Filter "boot_app0.bin" -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($bootApp0Src) { Copy-Item $bootApp0Src.FullName $bootApp0Dst -Force }
    else { Warn "boot_app0.bin introuvable (ni dans la release existante, ni dans le core ESP32 installe) -- a ajouter manuellement." }
}

Step "Zip DMD_firmware.zip"
$fwZip = Join-Path $releaseDir "DMD_firmware.zip"
if (Test-Path $fwZip) { Remove-Item $fwZip -Force }
New-ZipFromFolder $fwDst $fwZip

# --- 2) Scripts Recalbox ---
Step "3/9 Copie des scripts Recalbox"
$scriptsDst = Join-Path $releaseDir "recalbox_scripts"
$helpersDst = Join-Path $scriptsDst "dmd_helpers"
$manualDst  = Join-Path $scriptsDst "manual"
# Repart de zero a chaque fois (au lieu de copier PAR-DESSUS) -- sinon
# d'anciennes versions de scripts (noms perimes d'un rename anterieur,
# fichiers "_disabled_stale_..." etc.) restent indefiniment dans la
# release, exactement le genre de residu deja rencontre plusieurs fois
# cette session (v5438 vs v6243, anciens noms de scripts manuels...).
if (Test-Path $scriptsDst) { Remove-Item $scriptsDst -Recurse -Force }
New-Item -ItemType Directory -Path $scriptsDst, $helpersDst, $manualDst -Force | Out-Null
Get-ChildItem (Join-Path $tools "userscripts") -Filter "*.sh" -File | Copy-Item -Destination $scriptsDst -Force
Get-ChildItem (Join-Path $tools "userscripts\dmd_helpers") -File | Copy-Item -Destination $helpersDst -Force
Get-ChildItem (Join-Path $root "scripts\manual") -File | Copy-Item -Destination $manualDst -Force

Step "Zip RB_scripts.zip"
$rbZip = Join-Path $releaseDir "RB_scripts.zip"
if (Test-Path $rbZip) { Remove-Item $rbZip -Force }
New-ZipFromFolder $scriptsDst $rbZip

# --- 3) PC Toolkit : portable exe (PyInstaller) ---
# v2 -- verifie que TOOLKIT_RELEASE_VERSION (constante affichee dans le
# bandeau de la fenetre, voir son commentaire dans RecalBoxDMD_GUI.py) est
# bien a jour avec le -ToolkitBuild auto-derive ci-dessus (GUI+tool
# concatenes) avant de packager -- sans ca, le bandeau afficherait un
# numero perime des la prochaine release (aucune injection automatique de
# CETTE constante specifiquement, cf. justification dans son commentaire).
# Avertissement seul, non bloquant.
$guiPy = Join-Path $tools "RecalBoxDMD_GUI.py"
$verMatch = Select-String -Path $guiPy -Pattern 'TOOLKIT_RELEASE_VERSION\s*=\s*"([^"]+)"' | Select-Object -First 1
if ($verMatch -and $verMatch.Matches[0].Groups[1].Value -ne $ToolkitBuild) {
    Warn "TOOLKIT_RELEASE_VERSION dans RecalBoxDMD_GUI.py ($($verMatch.Matches[0].Groups[1].Value)) ne correspond pas a -ToolkitBuild ($ToolkitBuild) -- le bandeau de la fenetre affichera un numero perime. Mets a jour la constante avant de publier."
} elseif (-not $verMatch) {
    Warn "TOOLKIT_RELEASE_VERSION introuvable dans RecalBoxDMD_GUI.py -- verification de coherence sautee."
}

Step "4/9 Build du portable .exe (PyInstaller)"
# v1 -- meme fix qu'a l'etape 1/9 (voir son commentaire) : PyInstaller ecrit
# ses logs INFO normaux sur stderr, remontes en exception terminale sous
# $ErrorActionPreference="Stop" -- $LASTEXITCODE reste la seule source de
# verite fiable pour un vrai echec, verifie juste apres comme avant.
Push-Location $tools
try {
    $prevEAP = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    python -m PyInstaller --clean --noconfirm RecalBoxDMD_GUI.spec
    $ErrorActionPreference = $prevEAP
    if ($LASTEXITCODE -ne 0) { throw "Echec PyInstaller (code $LASTEXITCODE)." }
} finally { Pop-Location }

# --- 4) Installeur .exe (Inno Setup) ---
Step "5/9 Build de l'installeur .exe (Inno Setup)"
$iscc = Get-ChildItem "C:\Program Files (x86)\Inno Setup 6\ISCC.exe", "C:\Program Files\Inno Setup 6\ISCC.exe" -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $iscc) { throw "ISCC.exe introuvable -- Inno Setup 6 doit etre installe (https://jrsoftware.org/isinfo.php)." }
Push-Location $tools
try {
    $prevEAP = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    & $iscc.FullName "RecalBoxDMD_Setup.iss"
    $ErrorActionPreference = $prevEAP
    if ($LASTEXITCODE -ne 0) { throw "Echec Inno Setup (code $LASTEXITCODE)." }
} finally { Pop-Location }

# --- 5) .msi (cx_Freeze) -- non bloquant ---
$msiOk = $false
if (-not $SkipMsi) {
    Step "6/9 Build du .msi (cx_Freeze) -- non bloquant si echec"
    Push-Location $tools
    try {
        python setup_msi.py bdist_msi
        $msiPath = Join-Path $tools "dist_msi\RecalBoxDMD Toolkit-1.0.0-win64.msi"
        if ($LASTEXITCODE -eq 0 -and (Test-Path $msiPath) -and ((Get-Item $msiPath).LastWriteTime -gt (Get-Date).AddMinutes(-10))) {
            $msiOk = $true
        } else {
            Warn "Le build .msi n'a rien produit de recent (probleme connu cx_Freeze 8.7.0/Python 3.14, voir DECISIONS.md 2026-09-14). L'ancien .msi de la release, s'il existe, est conserve tel quel."
        }
    } finally { Pop-Location }
} else {
    Step "6/9 .msi saute (-SkipMsi)"
}

# --- 6) Zip source (meme perimetre que tools/RecalBoxDMD_tool_v6243/ publie sur GitHub) ---
Step "7/9 Construction du zip source"
$stageDir = Join-Path $env:TEMP "rbdmd_source_stage_$([guid]::NewGuid().ToString('N'))"
New-Item -ItemType Directory -Path $stageDir -Force | Out-Null
try {
    foreach ($f in @("HELP.md","HELP.fr.md","HELP.es.md","RecalBoxDMD_GUI.py","RecalBoxDMD_md_renderer.py","RecalBoxDMD_prefs.py","RecalBoxDMD_themes.py","RecalBoxDMD_tool.py","install_and_run.bat","run_gui.py","theme_logos.py","RecalBoxDMD_theme_logos_gui.py","text_card.py","RecalBoxDMD_pi.py","RecalBoxDMD_pi_gui.py","RecalBoxDMD_diag.py","RecalBoxDMD_diag_gui.py","RecalBoxDMD_diag_report.py","custom_logos.py","RecalBoxDMD_custom_logos_gui.py","pi_logos.py","pi_playlist.py","dgc_mark.py","game_gifs.py","game_gifs_store.py","gifmatch.py","RecalBoxDMD_game_gifs_gui.py")) {   # 2026-11-15 : + game_gifs.py, gifmatch.py, RecalBoxDMD_game_gifs_gui.py (Mode 21 GIFs du jeu) ; 2026-11-02 : + dgc_mark.py (filigrane DGC) ; 2026-10-31 : + les 3 modules de l'onglet Diagnostic   # v5 (2026-10-20) : + text_card.py, RecalBoxDMD_pi.py, RecalBoxDMD_pi_gui.py (Raspberry Pi, cartes texte) ; v4 (2026-10-03) : + theme_logos.py et la fenetre des themes (Mode 12), sinon l archive source ne les contenait pas
        $src = Join-Path $tools $f
        if (Test-Path $src) { Copy-Item $src (Join-Path $stageDir $f) -Force }
        else { Warn "$f absent de tools/, ignore dans le zip source." }
    }
    Copy-Item (Join-Path $tools "assets") (Join-Path $stageDir "assets") -Recurse -Force
    Copy-Item (Join-Path $tools "themes") (Join-Path $stageDir "themes") -Recurse -Force
    if (Test-Path (Join-Path $tools "extra_embedded_logos")) { Copy-Item (Join-Path $tools "extra_embedded_logos") (Join-Path $stageDir "extra_embedded_logos") -Recurse -Force }   # v21 : logos recalboxtv / online / wheel (absents de l archive Recalbox 11.0-patron-1)
    Get-ChildItem $stageDir -Recurse -Filter "__pycache__" -Directory | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
    $sourceZip = Join-Path $env:TEMP "RecalBoxDMD_Toolkit_${ToolkitBuild}_Source.zip"
    if (Test-Path $sourceZip) { Remove-Item $sourceZip -Force }
    New-ZipFromFolder $stageDir $sourceZip
} finally {
    Remove-Item $stageDir -Recurse -Force -ErrorAction SilentlyContinue
}

# --- 7) Changelog de cette release ---
Step "8/9 Generation du changelog"
$entries = @(
    Get-LatestChangelogEntry (Join-Path $root "RecalBox_DMD.ino")         "Firmware (RecalBox_DMD.ino)"
    Get-LatestChangelogEntry (Join-Path $tools "RecalBoxDMD_GUI.py")      "PC Toolkit - interface (RecalBoxDMD_GUI.py)"
    Get-LatestChangelogEntry (Join-Path $tools "RecalBoxDMD_tool.py")     "PC Toolkit - coeur (RecalBoxDMD_tool.py)"
) | Where-Object { $_ }
$changelogPath = Join-Path $releaseDir "CHANGELOG_this_release.md"
$lines = New-Object System.Collections.Generic.List[string]
$lines.Add("# Changelog -- RecalBoxDMD ${FirmwareLabel} / toolkit build ${ToolkitBuild}")
$lines.Add("")
$lines.Add("Genere automatiquement le $(Get-Date -Format 'yyyy-MM-dd HH:mm') par build_release.ps1 -- extrait de la derniere entree de l'en-tete `"safe-modify`" de chaque fichier source. Journal technique interne (pas le CHANGELOG.md public/traduit) -- destine a savoir rapidement ce qui a change dans CE build precis.")
$lines.Add("")
if ($entries.Count -eq 0) {
    $lines.Add("(Aucune entree de changelog trouvee -- verifier que RecalBox_DMD.ino/RecalBoxDMD_GUI.py/RecalBoxDMD_tool.py suivent toujours la convention safe-modify.)")
} else {
    foreach ($e in $entries) {
        $lines.Add("## $($e.Label) -- $($e.Version) ($($e.Date))")
        $lines.Add("")
        $lines.Add($e.Text)
        $lines.Add("")
    }
}
[System.IO.File]::WriteAllLines($changelogPath, $lines.ToArray(), (New-Object System.Text.UTF8Encoding($false)))
Write-Host "Changelog ecrit : $changelogPath"

# --- 8) Assemblage final dans Windows_Tools/ ---
Step "9/9 Copie des outils Windows dans la release"
$wtDst = Join-Path $releaseDir "Windows_Tools"
New-Item -ItemType Directory -Path $wtDst -Force | Out-Null
# Retire les artefacts VERSIONNES d'un run precedent avec un autre
# -ToolkitBuild (ex. RecalBoxDMD_Toolkit_6243_Portable.exe qui trainerait a cote
# d'un nouveau RecalBoxDMD_Toolkit_6300_Portable.exe ; noms harmonises : RecalBoxDMD_Toolkit_<build>_Setup.exe / _Portable.exe / _Source.zip, les anciens noms RecalBoxDMD-<build>-portable.exe / -source.zip sont aussi nettoyes) -- ne touche pas aux fichiers
# non versionnes de ce dossier (ex. RecalBoxDMD_prefs.json), qui ne sont
# pas regeneres par ce script et doivent survivre au nettoyage.
Get-ChildItem (Join-Path $wtDst "*") -File -Include "RecalBoxDMD_Toolkit_*_Portable.exe", "RecalBoxDMD_Toolkit_*_Setup.exe", "RecalBoxDMD_Toolkit_*_Source.zip", "RecalBoxDMD-*-portable.exe", "RecalBoxDMD-*-source.zip", "RecalBoxDMD Toolkit-*-win64.msi" | Remove-Item -Force
Copy-Item (Join-Path $tools "dist\RecalBoxDMD_GUI.exe")                        (Join-Path $wtDst "RecalBoxDMD_Toolkit_${ToolkitBuild}_Portable.exe") -Force
Copy-Item (Join-Path $tools "dist_installer\RecalBoxDMD_Toolkit_Setup.exe")    (Join-Path $wtDst "RecalBoxDMD_Toolkit_${ToolkitBuild}_Setup.exe") -Force
Copy-Item $sourceZip                                                          (Join-Path $wtDst "RecalBoxDMD_Toolkit_${ToolkitBuild}_Source.zip")        -Force
Remove-Item $sourceZip -Force -ErrorAction SilentlyContinue
if ($msiOk) {
    Copy-Item (Join-Path $tools "dist_msi\RecalBoxDMD Toolkit-1.0.0-win64.msi") (Join-Path $wtDst "RecalBoxDMD Toolkit-${ToolkitBuild}-win64.msi") -Force
}

Step "Termine"
Write-Host "Release regeneree dans : $releaseDir" -ForegroundColor Green
Get-ChildItem $releaseDir -Recurse -File | Select-Object @{n='Fichier';e={$_.FullName.Substring($releaseDir.Length+1)}}, @{n='Taille';e={"{0:N1} MB" -f ($_.Length/1MB)}}, LastWriteTime | Format-Table -AutoSize
if (-not $msiOk -and -not $SkipMsi) {
    Write-Host "Rappel : le .msi n'a PAS ete regenere ce coup-ci (voir avertissement plus haut) -- celui deja present dans la release, s'il existe, date d'avant." -ForegroundColor Yellow
}
Write-Host "`nProchaine etape (manuelle, volontairement) : mettre a jour le depot GitHub public si besoin -- voir la procedure dans DECISIONS.md." -ForegroundColor Cyan
