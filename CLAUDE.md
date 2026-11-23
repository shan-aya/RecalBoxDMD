# RecalboxDMD — regles pour Claude Code

Langue : francais. Sois factuel et concis ; signale les erreurs (les tiennes comme celles des autres).

## Avant de coder
1. Lis `firmware arduino IDE/RecalBox_DMD/tools/dev/DEV_RULES.md` (modele a deux axes : profil Recalbox auto-detecte x maturite) et `DECISIONS.md` pour toute decision transversale.
2. Declare la CIBLE du changement (`Scope: common | compat | experimental | promotion | rb10 | rb11`) et les fichiers / fonctions touches, AVANT de modifier. Un commit = une cible ; du code commun impose `Scope: common` et un avertissement explicite.
3. Une fonction nouvelle declare son prerequis : une capacite annoncee par la cible (grisage automatique) ou, si rien ne la conditionne, une etiquette `experimental` dans `FEATURE_MATURITY` (visible en pre-release seulement ; la retirer = promotion, apres validation reelle sur DMD stable + Recalbox 10).

## Avant de commiter
- `python dev/test_compat.py` (depuis `tools/`, Python du build : `%LOCALAPPDATA%\Python\bin\python.exe`) et `python dev/impact_check.py --staged`.
- Message de commit : une ligne `Scope: <zone>` + `Co-Authored-By`. Le hook `commit-msg` refuse sinon.

## Limites strictes
- **Jamais de publication** (git push vers main / alpha, release GitHub, flash du firmware d'un utilisateur) sans ordre explicite. Prevenir avant tout flash / redemarrage du DMD.
- **Jamais de mot de passe saisi par Claude** (SSH, comptes) : donner la commande a l'utilisateur.
- Les worktrees d'autres sessions ne se suppriment pas ; `F:\RETROBOXLED` (master) est la copie personnelle de l'utilisateur.
- Les donnees suivent la CIBLE (scripts, ressources SD, charge utile Pi), pas le canal du build.

## Pratique
- Python des tests / de l'app : `%LOCALAPPDATA%\Python\bin\python.exe` (le Python systeme n'a ni paramiko ni markdown). Les prints du toolkit sont redirigees vers son journal : utiliser `sys.__stdout__` dans les bancs.
- Fins de ligne : CRLF partout, LF pour les scripts `sh` (`.editorconfig`, `.gitattributes`).
- Espace de travail et worktrees : `tools/dev/WORKSPACE.md`.