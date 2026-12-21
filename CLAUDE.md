# RecalBoxDMD

Marquee LED (DMD) pour Recalbox : firmware ESP32 (Arduino C++), outils PC Python, scripts côté Recalbox.

Répondre en **français** (tutoiement).

## Arborescence utile

Tout est sous `firmware arduino IDE/RecalBox_DMD/` :

- `RecalBox_DMD.ino`, `web_config.h`, `clock_themes.h` : firmware
- `web_config_html_gz.h` : **généré** depuis `web_config.h`, ne jamais l'éditer à la main
- `compile.ps1` : compilation
- `tools/` : GUI et outil PC (`RecalBoxDMD_tool.py`), générateurs, outils highscore ; `tools/userscripts/` : scripts côté Recalbox
- `DECISIONS.md`, `HANDOFF_SESSION_*.md` : historique des choix, à consulter avant d'échafauder une nouvelle théorie de bug

Le `RecalBox_DMD.ino` et le `web_config.h` à la racine du dépôt ne sont pas le firmware.

## Compilation

- Toujours compiler avec `compile.ps1` (jamais `arduino-cli` seul) : il régénère le gzip de la page web, sinon le firmware sert silencieusement l'ancienne version.
- Une compilation réussie ne prouve rien, surtout pour le WiFi/réseau : exiger un test sur le matériel réel et dire clairement ce qui n'a pas été testé.

## Modifications

- Utiliser la skill `safe-modify` pour toute modification.
- Ne jamais copier ou réécrire un fichier firmware complet (dev → réel ou autre) : `git diff` d'abord, puis `Edit` ciblé fonction par fonction, avec un `old_string` vérifié dans le fichier réel. Des chantiers non commités peuvent n'exister que d'un côté, même à numéro de version identique. Un hook bloque `Write` sur ces fichiers.
- D'autres sessions peuvent travailler sur les mêmes fichiers : relire avant d'écraser.
- Ne pas enchaîner plusieurs versions de correctifs sans que l'utilisateur ait testé.
- Pour une logique à plusieurs contraintes, résumer le comportement visé et obtenir confirmation avant de coder.
- Thèmes horloge : fidélité à l'arcade d'origine ; demander une référence visuelle plutôt que deviner.

## Risques à annoncer AVANT d'implémenter

- **Heap** : la marge en jeu est d'environ 4 à 6 Ko. Signaler tout ajout qui consomme du heap ; une boucle longue doit rendre la main (`yield`).
- **Scripts Recalbox** : lancer `python3`/sous-processus sur un événement EmulationStation rapide (`gamelistbrowsing`) peut bloquer la navigation.

## Releases GitHub

- Le badge « Latest » appartient au toolkit (`RecalBoxDMD_tool_v...`). Une release Pi (`pi-v...`) se publie toujours avec `--latest=false`, jamais sans.
- `gh release list` avant toute création/édition, et contrôle juste après. Le hook `.claude/hooks/guard_gh_release.py` bloque les cas connus.

## Git

- Worktrees dans `F:\RETROBOXLED.worktrees\<nom>` (avec des tirets), jamais dans `.claude/worktrees` ; déplacer avec `git worktree move`.
- Ne jamais utiliser `git stash` sans nom : la pile est partagée entre worktrees.
