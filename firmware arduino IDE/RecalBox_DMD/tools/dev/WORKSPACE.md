# Espace de travail RecalboxDMD (worktrees, outils, extensions)

> Mis en place le 2026-11-23 avec l'utilisateur. Regles de code : `DEV_RULES.md` (meme dossier).

## Roles des worktrees (`F:\RETROBOXLED.worktrees\`)
| Worktree | Branche | Role |
|---|---|---|
| `F:\RETROBOXLED` | `master` | copie de travail PERSONNELLE de l'utilisateur (modifs non commitees) : ne jamais y toucher sans demande |
| `main-publication` / `alpha-publication` | `dev/main-publication` / `dev/alpha-publication` | preparation de ce qui part sur GitHub `main` (stable) / `alpha` ; **publication uniquement sur ordre explicite** |
| `toolkit-unified` | `dev/toolkit-unified` | **LE toolkit** (code unique, profils Recalbox auto-detectes, fonctions experimentales sous drapeau) : source de verite a partir de maintenant |
| `toolkit-alpha-174`, `toolkit-alpha-build` | `dev/toolkit-alpha-164100`, `dev/toolkit-stable-174` | anciennes lignees alpha / stable du toolkit, conservees jusqu'a la 1re publication du toolkit unifie, puis a archiver |
| `rgb-order`, `stable-421` | `dev/rgb-order`, `dev/stable-421` | lignes du FIRMWARE ESP32 + demon Pi (alpha / stable) |
| `dev-*`, `tmp-*` | `dev/<sujet>`, `tmp/<sujet>` | un sujet = une branche = un worktree ; a supprimer une fois fusionne |

## Conventions
- Un worktree par sujet, nomme `<sujet>` sous `F:\RETROBOXLED.worktrees\` (jamais sur `C:\` : les anciens `C:\vbisect_*` sont a supprimer).
- Branches `dev/<sujet>` ; un commit = une cible (`Scope:` dans le message, voir `DEV_RULES.md`).
- Les modifications de code commun sont a faire UNE fois dans `toolkit-unified` ; plus de report entre lignees pour le toolkit.
- Une autre session peut reutiliser un worktree : ne pas supprimer sans verifier (`worktree_report.ps1`).

## Outils (dossier `tools/dev/`)
| Outil | Usage |
|---|---|
| `python dev/test_compat.py` | tests hors ligne de la couche de compatibilite (a lancer avant chaque commit) |
| `python dev/impact_check.py --staged` | zones touchees par le commit ; refus si `Scope:` absent ou insuffisant (hook `commit-msg`, actif via `core.hooksPath`) |
| `powershell -File dev/worktree_report.ps1` | etat de tous les worktrees (ACTIF / FUSIONNE / TEMPORAIRE), lecture seule |
| `SKIP_IMPACT=1` | contourne le hook : exceptionnel, jamais un reflexe |

## VS Code
Extensions recommandees (`.vscode/extensions.json`) : Claude Code, Python + Pylance, C/C++, PowerShell, **GitLens** (vue Worktrees), **EditorConfig** (fins de ligne uniformes : CRLF partout sauf les scripts `sh`), **Error Lens**, GitHub Actions, markdownlint.
Ouvrir `RecalboxDMD.code-workspace` (dans `F:\RETROBOXLED.worktrees\`) pour voir les worktrees principaux d'un coup.

## Claude Code
- `CLAUDE.md` (racine du worktree) : regles de travail chargees a chaque session ; la memoire du projet complete (feedback, decisions, etat).
- Avant tout changement de code : declarer la cible (profil / zone), lancer les tests, commiter avec `Scope:`.
- Skill `safe-modify` (sauvegarde + en-tete de version) pour les fichiers sources du toolkit.