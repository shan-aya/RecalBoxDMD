# Workflow de développement — branches, worktrees, VS Code, Claude Code

À lire avec `DECISIONS.md` (décisions techniques). Ici : **comment on organise le travail** pour que les idées menées en parallèle ne se télescopent pas.

## Le problème qu'on résout
Plusieurs idées avancent en même temps, chacune dans son worktree. Quand l'une est terminée et fusionnée, les autres prennent du retard (au 29/10/2026 : 26 branches à plus de 100 commits de retard, 45 worktrees dont 28 déjà fusionnés). Et deux lignées existent : `master` (source locale) et `main` (copie publique GitHub, sans ancêtre commun) — un développement parti de `main` doit être recopié à la main dans `master`.

## Règles
1. **Une seule base : `master`.** Toute branche part de `master` à jour. `main` n'est **jamais** une base de développement : on y publie par script depuis `master` (voir « Publication »).
2. **Deux types de branches.**
   - `feature/<sujet>` (ou `dev/<sujet>`) : **courte** (quelques jours), destinée à être fusionnée dans `master`.
   - `spike/<sujet>` : évaluer la **faisabilité** d'une idée. Jamais fusionnée telle quelle. Si l'idée marche : on la **réécrit proprement** sur une branche `feature/` partie de `master` frais (cherry-pick si utile). Dans tous les cas, la conclusion va dans `DECISIONS.md`.
3. **Au début de chaque session** : `tools\worktree_status.ps1`, puis `git merge master` dans la branche de travail. Un retard qu'on laisse grossir devient un conflit énorme ; un petit merge quotidien ne coûte rien.
4. **Fusionner tôt.** Une fonction qui n'est pas prête peut entrer dans `master` **désactivée** derrière une option `feat_*` (c'est déjà la pratique du firmware) : la branche ne vit pas des semaines.
5. **3 à 4 worktrees actifs au maximum.** Quand une branche est fusionnée : `git worktree remove <dossier>` puis `git branch -d <branche>`.
6. **Pas de travail non commité qui traîne** : un worktree « SALE » dans le tableau de statut se règle dans la journée (commit, ou `git stash push -u -m "<étiquette>"` avec une étiquette unique — jamais `git stash` nu : la pile est partagée entre worktrees).

## Rituel de session
```powershell
powershell -File "firmware arduino IDE\RecalBox_DMD\tools\worktree_status.ps1"    # où en est-on ?
git -C <worktree> merge master                                                      # se remettre à niveau
```
Nouvelle idée : `git worktree add ..\RETROBOXLED.worktrees\<sujet> -b feature/<sujet> master` (ou `spike/<sujet>`).

## Publication (master → main → GitHub)
Rien n'est publié **sans ordre explicite**. Ordre : build/sources depuis `master` → script de préparation (`pub_prep_*`) → relire `git diff --cached --stat` → push `main` → attendre le workflow « Sync » → release (Pi, puis toolkit) → vérifier empreintes, manifeste et Pages.
- **Tests externes** : pré-release GitHub (jamais dans le dépôt : un exe de 75 Mo y reste pour toujours). Une pré-release n'est jamais proposée aux mises à jour du toolkit ni du Pi.
- **OTA ESP32** : lit `manifest.json` + `binaries/` sur `main` : ne se teste qu'à la publication (ou en USB). **OTA Pi** : variable `DMD_UPDATE_API` pour un essai local.

## Claude Code
- **Une session = un worktree = une branche = une tâche.** Pas de session qui jongle entre deux worktrees.
- Le handoff (avant `/clear`) **nomme la branche et le dossier** (sinon la session suivante repart sur le mauvais).
- Les décisions qui comptent au-delà d'une session vont dans `DECISIONS.md` (versionné avec le code, visible sur toutes les branches) ; la mémoire de Claude est, elle, propre à chaque worktree.
- Plusieurs sessions en parallèle : chacune dans son worktree, jamais deux sur le même dossier.

## VS Code
- Ouvrir `RecalBoxDMD.code-workspace` (racine de `master`) : `master` + **un** worktree actif ; changer le chemin du 2ᵉ dossier quand on change de tâche.
- Les worktrees apparaissent comme dépôts séparés dans « Contrôle de code source » ; l'extension *Git Graph* montre d'un coup d'œil le retard des branches.

## Garde-fous
- Jamais de `push --force` sur `main`. Réécriture d'historique (`git filter-repo`) : sur un clone miroir, après sauvegarde (`git bundle`), et jamais sur `main` sans raison de poids.
- Avant de supprimer un worktree : le statut doit être `FUSIONNEE`. Branche `dev/*` supprimée = `git branch -d` (refuse si non fusionnée), pas `-D`.
