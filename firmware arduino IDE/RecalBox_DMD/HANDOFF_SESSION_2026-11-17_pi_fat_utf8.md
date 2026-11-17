# HANDOFF — 2026-11-17 — Pi : partition média montée en `iocharset=ascii` (noms non ASCII introuvables)

## Où reprendre (à lire en premier)

- **Branche : `dev/pi-fat-utf8`**, **worktree : `F:\RETROBOXLED.worktrees\dev-pi-fat-utf8`**, créée depuis `master` @ `5bf1e635`. **Travailler UNIQUEMENT dans ce worktree** (pas dans `F:\RETROBOXLED`, qui reste sur `master`). Ce handoff est versionné ici avec le code.
- Aucune modification système du Pi n'a été faite pour ce sujet. **Toute modification de la configuration système du Pi (fstab, remontage, redémarrage du service ou du Pi) exige l'accord explicite de l'utilisateur, annoncé avant** (règle : prévenir avant de flasher / redémarrer le DMD ; l'écran du DMD Pi s'éteint pendant l'arrêt du service).
- Registre : lire `DECISIONS.md` (entrée « Espace insécable : piste « harmoniser les stems » VÉRIFIÉE… » du 2026-11-17) et l'**alimenter** à chaque décision.
- Autres handoffs liés : `HANDOFF_SESSION_2026-11-17_bascule_cible.md` (bascule globale ESP32/Pi, autre sujet).

## Problème (vérifié le 2026-11-17 sur le Pi de banc 192.168.0.26)

- La partition média du Pi (`/media/dmd`, `/dev/mmcblk0p3`, vfat) est montée avec **`iocharset=ascii`** (défaut du noyau). `findmnt` : `rw,noatime,fmask=0000,dmask=0000,allow_utime=0022,codepage=437,iocharset=ascii,shortname=mixed,errors=remount-ro`. La ligne fstab (`rpi_daemon/deploy/install.sh:104`) n'indique aucun `iocharset` : `defaults,noatime,nofail,umask=000,x-systemd.device-timeout=10`.
- Conséquence 1 : un fichier dont le nom Windows contient un caractère non ASCII (espace insécable U+00A0 des ROM vpinball : `Checkpoint (Data East 1991).vpx` ; accents) s'affiche `Checkpoint?(DataEast1991).raw565` et **une recherche par le nom en octets UTF-8 est INTROUVABLE** (`[ -e "$D/Checkpoint\xc2\xa0(DataEast1991).raw565" ]`). Le démon cherche exactement ainsi (`fs_.exists`, `engine.cpp` `drawRaw565`) : **le logo de ces jeux n'est jamais affiché sur le Pi** (image par défaut), quel que soit le fichier. L'ESP32 (FatFs, noms longs Unicode) n'a pas ce problème.
- Conséquence 2 : on ne peut pas ÉCRIRE ces noms : `tools/RecalBoxDMD_tool.py` `pi_ascii_name` (~l.6137) existe pour cela (« Invalid argument » dès qu'un nom contient un accent, constaté le 25/10) ; le démon refuse tout octet ≥ 127 et `? \ / : * " < > |` dans les noms de logos (`logoNameOk`, `rpi_daemon/src/web/webmedia.cpp` ~l.62-75, commentaire l.61 « la FAT du Pi est montée en iocharset=ascii ») ; le toolkit reflète la même règle (`pi_logos.name_ok`) et classe ces jeux dans `skipped_name` (test utilisateur : 9 jeux vpinball « non envoyés »).
- **Les scripts Recalbox et le toolkit concordent déjà** : `marquee.sh` (`sed 's/ //g'`) et `sanitize_filename` retirent seulement l'espace ASCII → **ne PAS modifier les stems** (ce serait diverger du nom que le script envoie au DMD).
- Essais faits : un remontage à chaud `sudo mount -o remount,iocharset=utf8 /media/dmd` est **ignoré** (les options restent `iocharset=ascii`) → il faut démonter/remonter (arrêt du service du démon) ou redémarrer. Essai sur image FAT jetable impossible : `mkfs.vfat` (paquet `dosfstools`) absent du Pi.

## Correction envisagée (à valider avec l'utilisateur AVANT d'agir)

1. **Montage** : ajouter `iocharset=utf8` (à confirmer : sur le noyau du Pi, `iocharset=utf8` ± `utf8=1`) à la ligne fstab de la partition média :
   - nouvelles cartes : `rpi_daemon/deploy/install.sh` (ligne 104) et la création de carte du Mode 16 (`tools/RecalBoxDMD_pi.py` ~l.465 : « l'entrée 3 (media) est ajoutée… ») ;
   - Pi existants : procédure manuelle ou via le Mode 17 (SSH) à décider ; `rpi_daemon/deploy/check_media.sh` (ExecStartPre du service) peut vérifier/avertir.
2. **Démon** : `logoNameOk` / `logoAnimNameOk` acceptent les octets UTF-8 valides (≥ 0x80) tout en gardant l'interdiction des caractères FAT (`\ / : * ? " < > |`), contrôles (≤ 0x20), `.`/`_` en tête, longueur ; mêmes règles pour `kind=logo`, `/logo-info`, `/logo`, `/logo-delete`, `/logos-refresh`, `/logos-list` (déjà prête : renvoie les noms tels quels, `jsonEsc` à vérifier avec l'UTF-8). Annoncer la capacité (ex. champ dans `/load`) pour que le toolkit sache si l'envoi de noms non ASCII est permis. Version : renuméroter (master = 3.91).
3. **Toolkit** : `pi_logos.name_ok` conditionnel à la capacité du démon ; `pi_ascii_name` (GIF) à reconsidérer ; garder la règle stricte pour un démon plus ancien ; mettre à jour les tests (`test_pi_logos.py`, faux démon) ; retirer/adapter le cas `skipped_name`.
4. **Fichiers existants** : les logos déjà sur le Pi sous un nom « ? » ont été écrits par Windows (nom long UTF-16 contenant U+00A0) : avec `iocharset=utf8` ils redeviennent accessibles par leur vrai nom ; **à vérifier** (et vérifier ce que fait le Mode 17 / la copie SSH pour les noms non ASCII).

## Plan d'investigation proposé (dans l'ordre, un point validé avant le suivant)

1. **Test sans risque sur une image jetable** : installer `dosfstools` sur le Pi (`sudo apt install dosfstools`, nécessite Internet sur le Pi : **demander**) OU créer l'image FAT depuis le PC ; puis `mount -o loop,iocharset=utf8|ascii` : créer `Checkpoint\xc2\xa0(X).raw565` et `Pok\xc3\xa9mon.raw565` sous utf8, remonter en ascii et en utf8, tester `ls` + `[ -e ]` + création sous chaque jeu de caractères. Script de départ : `/tmp/fattest.sh` (voir ci-dessous).
2. Lire le démon : où le chemin du logo est construit à partir du nom reçu (`engine.cpp`, `media/gamescache.cpp`, index `games_cache.bin`/bigrammes pour les accents), et comment `marquee.sh` transmet le nom (encodage URL / MQTT).
3. Si l'essai 1 confirme : essai réel sur le Pi de banc **avec accord** : sauvegarder `/etc/fstab`, ajouter l'option, arrêter le service, démonter, remonter (ou redémarrer le Pi), relancer le service, tester `[ -e ]` sur `Checkpoint?`, retester l'affichage réel d'un jeu vpinball et d'un jeu accentué. **Retour arrière** : restaurer la copie de `/etc/fstab`, remonter, redémarrer le service.
4. Démon (point 2) puis toolkit (point 3), avec tests ; compiler sur le Pi (voir ci-dessous) ; installer **avec accord** ; mesurer.
5. Mode 16 / `install.sh` (nouvelles cartes), documentation (`DECISIONS.md`, aide du Mode 16/17).

## Accès / procédures du Pi de banc

- SSH : `ssh -i $env:USERPROFILE\.ssh\id_dmdpi pi@192.168.0.26` ; `sudo` sans mot de passe ; service `recalboxdmd` ; binaire `/opt/recalboxdmd/bin/dmd_daemon` (3.91, sauvegarde `dmd_daemon.bak_390_pre_logoslist`).
- **Les commandes ssh longues avec guillemets cassent sous PowerShell 5.1** : écrire un script `.sh` en **LF** (`[IO.File]::WriteAllText(..., UTF8Encoding($false))` après `-replace "`r`n","`n"`), `scp` vers le Pi, puis `ssh ... "bash /tmp/script.sh"`.
- Sources/compilation sur le Pi : `~/dmd/rpi_daemon` (identique à master @ 5bf1e635 + 3.91, sauvegardes `webmedia.cpp.bak_390`, `PI_VERSION.bak_390`). Compiler : `cd ~/dmd/rpi_daemon/build && cmake .. -DRGBMATRIX_DIR=/opt/rpi-rgb-led-matrix && nice -n 10 make -j3` (incrémental ~10 min ; un `webmedia.cpp` modifié suffit). Copier les sources du worktree **normalisées en LF** (`.replace(b"\r\n", b"\n")`) puis `diff` avant de compiler. Installation : sauvegarder le binaire, `sudo systemctl stop recalboxdmd`, copier, `start`, `sleep`, `systemctl is-active`.
- Ne pas redémarrer le Pi lui-même ni la Recalbox sans l'accord de l'utilisateur ; regrouper les changements en un seul arrêt.
- Script de test du montage (lecture seule sur la vraie partition) : `findmnt -no OPTIONS /media/dmd | tr ',' '\n' | grep -E 'iocharset|utf8'` ; recherche `NB=$(printf 'Checkpoint\xc2\xa0(DataEast1991).raw565'); [ -e "/media/dmd/systems/vpinball/C/$NB" ] && echo TROUVE || echo INTROUVABLE`.
- Script d'essai sur image jetable (à adapter une fois `mkfs.vfat` disponible) :
  `truncate -s 8M /tmp/t.img; mkfs.vfat /tmp/t.img; mount -o loop,codepage=437,iocharset=utf8 /tmp/t.img /tmp/m; : > "/tmp/m/Check\xc2\xa0(X).raw565"; umount; mount -o loop,codepage=437,iocharset=ascii …; ls; [ -e … ]; umount; …utf8 …`.

## Pièges et rappels

- Le toolkit s'exécute avec `C:\Users\shan_\AppData\Local\Python\pythoncore-3.14-64\pythonw.exe` (le Python de Program Files n'a pas `markdown`). Tests : `python tools\test_pi_logos.py` (28 OK, 1 sauté), `tools\test_custom_logos.py` (43 OK). Variable `RBDMD_MIRROR_DIR` pour isoler le miroir dans les essais (sinon `tools/pi_mirror/<ip>` du worktree).
- **Mode 1 écrit aussi sur la carte du Pi** (partition média) : un changement de `iocharset` touche les cartes déjà préparées par le Mode 16 ; ne pas casser le montage (`nofail`, `x-systemd.device-timeout=10`, identification par PARTUUID dans `install.sh`).
- Compatibilité : un toolkit récent avec un démon < nouvelle version doit garder la règle ASCII ; un ancien toolkit avec un démon récent ne doit rien casser.
- Commits : message dans un fichier UTF-8 **sans BOM** (`git commit -F`), trailer `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>`. Publication seulement sur ordre explicite (renuméroter démon / GUI / outil avec les autres branches en attente).
