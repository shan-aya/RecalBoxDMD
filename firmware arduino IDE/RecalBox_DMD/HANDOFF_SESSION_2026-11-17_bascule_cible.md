# HANDOFF — 2026-11-17 — validation de l'onglet Personnalisation, puis bascule globale ESP32 / Raspberry Pi

## MISE A JOUR 2026-11-18 — PARTIE B FAITE (à lire AVANT le reste de ce fichier)

- **Branche : `master`**, checkout `F:\RETROBOXLED`. Tout est commité, RIEN n'est poussé ni publié. Les anciens « reste = Partie B » / « HEAD 3bda5f46 » plus bas sont PÉRIMÉS.
- **Faits (commits du 2026-11-18, voir `DECISIONS.md`)** : bandeau/pastille de cible sur la ligne des onglets (P1), aide filtrée `[[esp]]/[[pi]]` (P2), présélection automatique + garde-fous (carte insérée prioritaire, sinon Pi joignable ; confirmation / alerte au changement manuel) (P2b), modes 14/16/17 grisés + panneau de copie + onglets Personnalisation/GIFs/Mode 15/Mode 20 sur la cible (P3), menu Outils de la Personnalisation (Remettre en état adaptatif, sauvegarde/restauration zip), sélection multiple (carte texte / Annuler de groupe), ouverture sur « Tous les systèmes », détrompeur au Démarrer (P4), **popup de choix ESP32 / Pi du Mode 1** (affichage « Dossier de travail » sur Main = cosmétique, `target_var` reste esp/pi), onglet Playlist sur la cible, **Pi par Wi-Fi dans l'onglet Playlist** (`tools/pi_playlist.py` + démon **3.92** : `/playlist-get`, `/playlist-write`, `/delete-files`, listes une-par-ligne `sep=nl`), aide Mode 11 (cache + playlist ALL), HELP*.md (3 langues), tests `test_pi_playlist.py` (5) et ajouts à `test_custom_logos.py` (47 OK).
- **Pi de banc 192.168.0.26** : démon **3.92** installé (sauvegardes `/opt/recalboxdmd/bin/dmd_daemon.bak_391_pre_playlist`, `PI_VERSION.bak_391` ; la version affichée par `/load` vient du fichier `/opt/recalboxdmd/PI_VERSION`). Les autres Pi gardent leur démon : la voie Wi-Fi de la Playlist leur dit « démon 3.92 requis ».
- **Reste à faire** : (1) **essais matériels** non faits : Mode 1 complet (popup puis carte ESP32 / assistant Pi), P4 sans Pi (message) et avec la carte de l'autre appareil (confirmations), onglet Personnalisation avec une carte `RBPIDMD` insérée, menu Outils / sauvegarde zip / sélection multiple dans l'interface, onglet Playlist sur une carte du Pi ; (2) **renuméroter** avant publication (build 16297, GUI v162, outil v96, démon 3.92) et publier **sur ordre explicite** (procédure habituelle : push main → workflow → release Pi → release toolkit) ; (3) limites connues : détection de carte seulement au démarrage et au changement manuel de cible ; sélection multiple sans la question `pi_sent`.
- **Piège encodage** : ne jamais relire un source avec `Get-Content -Raw` sans `-Encoding UTF8` puis le réécrire (accents doublement encodés) ; écrire les scripts de modification avec l'outil Write (UTF-8) et les lancer avec `python -X utf8`.

## MISE A JOUR 2026-11-17 (soir) — état réel, à lire AVANT le reste de ce fichier

- **Branche : `master`**, checkout `F:\RETROBOXLED`. HEAD = `18e620cf` (fusion de `dev/pi-fat-utf8` = juste son handoff). Rien n'est poussé ni publié. Les anciens « HEAD 3bda5f46 » et « modifications non commitées » ci-dessous sont PÉRIMÉS : tout est commité.
- **Fait depuis** : validation de l'onglet Personnalisation terminée sur ESP32 (appliquer / afficher / annuler, `I:`) et sur Pi (batterie réelle : 25 vérifications, 0 échec) ; build local **16297** installé (`D:\_build_local_16297\`, GUI v162 / outil v96), non publié ; correctif « 2 systèmes seulement sur le Pi » (`pi_logos.KNOWN_SYSTEMS`) et progression du chargement ; **Partie A faite** (`_refresh_gif_cache_after_copy`, commit 5a320723, test `tools/test_gif_cache_after_copy.py`) — reste : mention dans l'aide du Mode 11 (3 langues, texte d'aide introuvable par grep simple) et essai réel d'une copie Mode 11 sur la carte ESP32 ; le « retry » de copie ne recalcule pas le cache (pas de dossier de travail).
- **Reste = Partie B (bandeau global ESP32 / Pi, phases P1→P4)**, confiée à une AUTRE session. Partir de `master` 18e620cf ; une phase validée avant la suivante.
- Worktrees avancés à 18e620cf : `dev/pi-fat-utf8`, `dev/toolkit-game-gifs`, `dev/toolkit-theme-notice`, `dev/toolkit-pi-wifi`, `dev/game-gifs-mixed`. `main` / `dev/theme-system-check` = lignée séparée (fusion = procédure de publication, sur ordre).
- Recalbox de banc 192.168.0.35 : `emulationstation.debuglogs` mis à 0 (lag) ; ne JAMAIS enchaîner `S31emulationstation restart` puis `start` (2 instances). Voir DECISIONS.md.

## Où reprendre (à lire en premier) — version d'origine, partiellement périmée

- **Branche : `master`**, checkout `F:\RETROBOXLED` (PAS un worktree). HEAD = `3bda5f46`. Rien n'est poussé ni publié (« on publiera plus tard » : d'autres branches à fusionner avant, voir plus bas).
- **Modifications NON commitées** (à relire puis commiter si l'utilisateur dit « commit ») : `DECISIONS.md` (entrée « Aide des modes 2 / 11 / 12 / 13 / 18 ») et `tools/RecalBoxDMD_GUI.py` (textes d'aide uniquement : blocs « Envoi direct au Raspberry Pi » des Modes 2, 11, 13 + repère « à choisir à gauche, sous la liste des modes » dans 12 et 18, en fr/en/es).
- **Ordre décidé par l'utilisateur** : 1) terminer la validation de l'onglet Personnalisation ; 2) ensuite seulement la partie A (cache GIF) puis la bascule globale (plan ci-dessous). Le plan a été validé sur le principe (réponses : nommer **par appareil**, **griser** les modes non concernés) mais PAS lancé.
- Lancer le toolkit : `Start-Process "C:\Users\shan_\AppData\Local\Python\pythoncore-3.14-64\pythonw.exe" -ArgumentList RecalBoxDMD_GUI.py -WorkingDirectory "F:\RETROBOXLED\firmware arduino IDE\RecalBox_DMD\tools"` (le Python 3.14 de `Program Files` n'a pas `markdown` : plante). Arrêter l'ancien par PID exact (titre « RecalBoxDMD Toolkit »), jamais par filtre large.

## Commits de cette session (tous « non publiés »)

- `6f62ac22` cible SD/Pi comme l'onglet GIFs de jeux (radios + champ + Parcourir + Détecter), survol coloré, faux « Carte texte » (vérifié sur le fichier réel : `looks_like_card`), faux « Noir » (`DARK_DIM_SHARE`), source « Carte SD / Pi : dossier gifs » lue sur le Pi (`/gg-ls`), GIF animés dans l'aperçu, choix « tout le GIF » ou **une image** au curseur sans popup.
- `d9c5f55c` bouton **« Annuler » intelligent** (choix en attente → précédent 1 niveau → original → retirer) à la place de « Réinitialiser à l'original » (`_cancel_mode`, `custom_logos.undo_previous`).
- `3bda5f46` « Existant » correct après un GIF sur le Pi (`push_store(mirror=)` retire le .raw565 fixe du miroir), « Existant » animé, **ROM de même nom** (3DO Shock Wave ×2 : `[nom du ROM]` dans la liste + question « appliquer aussi aux autres ROM ? »).
- Avant : `1e1f8901` (fusion `dev/toolkit-theme-notice`, GUI v161 / outil v96), `5d7bde78` (envoi Wi-Fi des modes « SD » vers le Pi, `dev/toolkit-pi-wifi`, démon 3.84).

## Validation de l'onglet Personnalisation — état

**Testé et OK (utilisateur, Pi de banc 192.168.0.26, démon 3.90)** : onglet affiché ; radio Pi + Détecter ; GIF du Pi choisi dans « Choisir un remplaçant » ; GIF validé sur Shock Wave (le Pi l'affiche, **après** application aux DEUX ROM de même nom) ; états corrigés (Alone in the Dark en OK, Striker non noir).

**Reste à valider** (liste de la session) :
- [ ] Annuler dans les 4 cas (choix, précédent, original, retirer) sur le Pi, puis sur ESP32.
- [ ] Une seule image d'un GIF (curseur) appliquée sur le Pi ; extrait début/fin (source « Fichier »).
- [ ] Retrait sur le Pi : l'original revient, `systems_cache.dat` remis.
- [ ] Image fixe : changement visible sans redémarrer le démon ; même empreinte = rien renvoyé ; fixe qui remplace une animation supprime l'animation.
- [ ] Rendu sur la vraie dalle du Pi + lag à l'œil ; noms accentués (Pi monté `iocharset=ascii`).
- [ ] Question « appliquer aux autres ROM de même nom » (dialogue réel) ; libellés `[ROM]` de la liste.
- [ ] **ESP32 (carte SD)** : aucune carte DMD dans le PC pour l'instant (H: I: L: M: vides). Image fixe + redémarrage du DMD ; animation dans système `p` (type → `B`) et `g` ; GIF > 600 images ; survie à un re-scrape (Mode 1) ; retrait ; instantané `custom/games.json`. Décider si une animation doit masquer le .raw565 fixe voisin sur ESP32 (règle firmware : le fixe gagne).
- [ ] Cas limites : `_defaults`, daphne/singe, `.raw565` + `.raw565pack` ensemble, animation d'origine > 150 images (non restaurable), 2 DMD sur une Recalbox.
- [ ] Mode 12 (cible Pi) n'écrase pas les logos perso ; GIFs de jeu (`/gifs_jeux`) cohabitent avec les logos perso.
- [ ] Non vérifié : thème sombre (bleu de survol, bloc « GIF animé »), GIF > 1000 images (aperçu), survol rapide de plusieurs GIF du Pi.

## Plan différé (à lancer APRÈS la validation ci-dessus)

Plan complet : `C:\Users\shan_\.claude\plans\magical-yawning-ocean.md` (copie fidèle ci-dessous, au cas où ce fichier a disparu).

### Partie A — cache et playlist des GIFs après copie SD (Mode 11, ESP32) — petite, indépendante
- Constat : `playlists/cache_master_gifs.dat` n'est PAS inerte (le firmware le lit pour générer ses playlists ; un dossier est « en cache » dès qu'une ligne `/gifs/<dossier>/` y figure). Le **Mode 11 ne le régénère pas** (seul le Mode 1, GUI ~l.12700). Le **Pi n'a pas de cache maître** (relit les dossiers, `webmedia.cpp` l.3). Le **Mode 13 (thèmes) n'est pas concerné** (Pi : `POST /reels-refresh` déjà fait).
- À faire : hook après la copie vers la SD, à côté de `_apply_custom_logos_after_copy(dst_drive, work_dir)` (GUI ~l.3628, appels ~l.15496 et ~l.15644) : si `work_dir/gifs/` a des dossiers et cible ESP32 → `toolkit.regenerate_playlist_gifs_cache(Path(dst_drive))` (scan de la **SD** : anciens + nouveaux GIFs) ; si `<SD>/playlists/ALL.txt` existe → `toolkit.create_all_gifs_playlist(Path(dst_drive), "ALL")`. Non bloquant. **Ne JAMAIS régénérer dans le dossier de travail** puis copier : le cache écraserait la liste des GIFs perso de la SD. Mettre à jour l'aide du Mode 11 (3 langues). Test sur SD factice (ancien cache + GIF perso).

### Partie B — bascule globale ESP32 / Raspberry Pi avec bandeau coloré (verdict : oui, par phases)
- **Existant** : `self.target_var` ("esp"|"pi") (GUI ~l.7028), radios seulement dans la colonne gauche de l'onglet **Main**, pref `mode1_target`, `tkmod.set_sd_target()` (outil ~l.8658 : filtre les lecteurs RECALBOXDMD / RBPIDMD), badge dans la barre de titre ; `_target_is_pi()` lu à 11 endroits. → la cause du « on ne comprend pas comment faire » : le sélecteur n'est pas visible dans l'onglet Avancé.
- **Incohérences à résorber** : Mode 20 envoie au Pi automatiquement sans regarder la cible ; Mode 15 a ses radios SD/Wi-Fi ; Playlist / GIFs de jeux / Personnalisation ont leur sélecteur ; Mode 12 auto-détecte.
- **Pas symétrique** : le Pi a un chemin carte (Mode 16, Mode 1 → partition média, Mode 17 SSH) et l'ESP32 a du Wi-Fi (Modes 10, 14, 15, 19). Répartition : *les deux* 1, 2, 10, 11, 12, 13, 15, 18, 19, 20 · *indépendants* 3, 4, 5, 8, 9 · *cartes ESP32* 6, 7 · *Pi seulement* 16, 17 · *ESP32 OTA* 14.
- **Décisions déjà prises par l'utilisateur** : nommer **par appareil** (« CIBLE : DMD ESP32 — carte SD » ambre / « CIBLE : RASPBERRY PI — Wi-Fi » vert framboise) ; **griser avec info-bulle** les modes non concernés (16/17 en cible ESP32, 14 en cible Pi), ne pas les masquer.
- **Conception** : source unique `target_var` + callback `_on_target_change` étendu ; **bandeau global** au-dessus de `nb_top` (`_build_top_tabs`, GUI ~l.4100), couleurs fixes hors découpage des thèmes (comme `AVAIL_BG` / `_no_bg_slice` de la Personnalisation), ~26 px : **vérifier la hauteur** de l'onglet Personnalisation (612 px requis) ; aide filtrée par marqueurs `[[esp]]…[[/esp]]` / `[[pi]]…[[/pi]]` + `help_for(mode)` (les blocs « Envoi direct… » perdent l'étape « choisissez la cible ») ; libellé du panneau de copie selon la cible ; onglets Playlist / GIFs / Personnalisation et Mode 15 prennent la cible globale par défaut ; Mode 20 utilise `_target_is_pi()` (à confirmer) ; détrompeur au « Démarrer » (carte d'étiquette de l'autre appareil → proposer de basculer ; cible Pi sans Pi joignable → message + repli carte).
- **Phases** (une validée avant la suivante) : **P1** bandeau + radios déplacées, aucun texte changé (3 langues, thèmes clair/sombre, hauteur) → **P2** marqueurs d'aide Modes 1, 2, 11, 12, 13, 18, 20 → **P3** grisage, panneau de copie, défauts des onglets, Modes 15 / 20 → **P4** détrompeur.
- **Volume** : ~235 « SD » et ~107 « Raspberry » dans `RecalBoxDMD_GUI.py` (3 langues), surtout l'aide (`UI_TRANSLATIONS`, ~l.6930-7000).
- **Risques** : GUI de ~16 000 lignes ; thèmes à image de fond ; sémantique « Pi = partition média » (Mode 1) vs « Pi = Wi-Fi » à bien nommer.

### Menu Outils de la Personnalisation : « Appliquer tout à la SD » vs « Envoyer au Pi (Wi-Fi) » (demande utilisateur du 2026-11-17, à traiter en P3)
- **Constat (code)** : `_on_apply_all` (`RecalBoxDMD_custom_logos_gui.py` ~l.1636) réécrit TOUTES les personnalisations dans le dossier cible via `cl.apply_on_drive` (compte écrits / inchangés / orphelins / erreurs, sans confirmation), puis, si le Pi est la source, appelle `_pi_after_write()` ; `_on_send_pi` (~l.1678) cherche le Pi, demande confirmation et envoie le magasin par `pil.push_store` (empreintes comparées) sans toucher aux fichiers locaux. En cible Pi les deux finissent par le même `push_store` ; en cible ESP32 seul « Appliquer tout » a un effet (réécriture sur la carte).
- **Décision** : une seule entrée de menu qui s'adapte à la cible (comme le bouton « Annuler » : libellé et effet selon la situation) ; ESP32 → réécriture sur la carte, Pi → renvoi par Wi-Fi.
- **À CLARIFIER dans le libellé ET l'aide** : cette action est une **REMISE EN ÉTAT** — à lancer après une mise à jour, un scrape ou un nouveau Mode 1 qui a écrasé les logos (la réapplication est déjà automatique après chaque copie vers la SD, `_apply_custom_logos_after_copy`, mais pas après un scrape/maj fait ailleurs ni après une panne réseau vers le Pi). Exemple de libellé : « Remettre en état mes logos (après scrape / maj / Mode 1) », avec une info-bulle qui dit ce qui est réécrit et sur quelle cible, et un résumé dans la barre de statut (X réécrits, Y déjà à jour).

## Pièges rencontrés (à ne pas refaire)

- **Mode 2 ne fait AUCUNE extraction de jeux** (il télécharge seulement `systems/_defaults`) : un envoi de « logos de jeux extraits » avait été ajouté puis retiré. Les logos de jeux = Modes 1 / 3 / 18 (carte SD ou Mode 17). Le démon Pi n'accepte un logo que pour un système qu'il **connaît** (`ERR: systeme inconnu`).
- **ROM de même nom** : le DMD/Pi affichent le logo du **ROM lancé** (stem du nom de fichier) ; deux lignes « Shock Wave » = deux entrées indépendantes.
- **Miroir du Pi** (`%APPDATA%\RecalBoxDMD\pi_mirror\<ip>`) : image locale du Pi lue comme une carte SD ; `sync_system` retire ce que le Pi n'a plus (le Pi fait foi) ; le démon supprime le .raw565 fixe quand il reçoit une animation → le miroir doit faire pareil (`mirror=`).
- **Tests Tk** : vraie boucle `mainloop` (les threads postent par `root.after`) ; isoler `APPDATA` et les prefs (sinon on pollue le vrai store `%APPDATA%\RecalBoxDMD\custom\logos.json`).
- **PowerShell 5.1** : `git commit -F -` avec here-string ne marche pas → écrire le message dans un fichier UTF-8 **sans BOM** (`[IO.File]::WriteAllText(..., UTF8Encoding($false))`) ; sortie Python accentuée : lancer SANS `-I` avec `PYTHONIOENCODING=utf-8` ; `Edit` préserve le CRLF, un remplacement texte brut non.
- **Pi de banc** : démon 3.90 (construit depuis les sources 3.88/3.89 + routes `/defaults-*`) ; routes Mode 12 `/defaults-list|file|delete` + `kind=defaults` ; test réel du démon : voir `DECISIONS.md` « Envoi Wi-Fi des modes « SD » vers un Raspberry Pi ».
- **Publication** (sur ordre explicite uniquement) : renuméroter les versions (démon 3.84 vs 3.88–3.90 des autres branches, GUI v160/v161, outil v95/v96) ; branches non fusionnées : `dev/toolkit-game-gifs` (conflits d'en-têtes attendus), `dev/theme-system-check` (historique très différent). Ordre habituel : push main → attendre le workflow → release Pi → release toolkit.

## Fichiers clés

`tools/RecalBoxDMD_custom_logos_gui.py` (onglet Personnalisation, fenêtres de choix), `tools/custom_logos.py` (logique sans Tk), `tools/pi_logos.py` (envoi / miroir Pi), `tools/RecalBoxDMD_GUI.py` (cible globale, aide, copie SD), `tools/RecalBoxDMD_tool.py` (caches GIF, `set_sd_target`), tests `test_custom_logos.py` (43 OK), `test_pi_logos.py` (27 OK, 1 sauté), `test_pi_defaults.py`. Décisions détaillées : `DECISIONS.md` (entrées du 2026-11-16 / 17).
