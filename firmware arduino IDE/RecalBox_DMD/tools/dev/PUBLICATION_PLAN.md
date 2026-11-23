# Plan de publication du toolkit unifié — deux pistes (2026-11-23)

Statut : **plan validé le 2026-11-23 (deux pistes ; builds alpha 197112 et stable 197111), rien n'est publié.** Chaque étape qui publie (push `main` / `alpha`, `gh release`) attend un ordre explicite.

## 1. Un seul exécutable, ou deux ?

Aujourd'hui : **un seul code, deux exécutables.** Le code de `dev/toolkit-unified` s'adapte tout seul à la cible (profil de la Recalbox, canal du firmware du DMD, fonctions grisées ou masquées). Mais la constante `BUILD_CHANNEL` (« stable » ou « alpha ») est verrouillée au build : elle décide **quel flux de mises à jour du toolkit** l'utilisateur reçoit (releases normales ou pré-releases).

Recommandation : **garder les deux pistes de publication**, construites depuis le même code. Un exécutable unique donnerait à tous les utilisateurs de stable chaque mise à jour alpha, c'est exactement le problème que tu avais relevé (« beaucoup de maj du toolkit côté alpha qui impactent les utilisateurs de stable »).

| | Piste stable | Piste alpha |
|---|---|---|
| Branche de publication | `main` | `alpha` |
| `BUILD_CHANNEL` | `stable` | `alpha` |
| Release GitHub | normale, `--latest` | `--prerelease` |
| Reçoit les annonces de | releases normales | pré-releases seulement |
| Fonctions expérimentales (onglet Personnalisation…) | masquées | visibles |
| Comportement face à un DMD / une Recalbox | identique : suit la cible (profil de version majeure) | identique |

La seule différence entre les deux exécutables est donc le flux de mises à jour et la visibilité des fonctions étiquetées « expérimentales ». Quand une fonction est promue (étiquette retirée, commit `Scope: promotion`), elle apparaît dans la piste stable au build suivant.

Si tu préfères vraiment un exécutable unique, il suffit de supprimer le verrou et de lire un seul flux ; je le déconseille pour la raison ci-dessus.

## 2. Les liens vers le toolkit dans les firmwares : faut-il les changer ?

**Non, rien à modifier**, à condition de garder la règle « une release par build, tag `RecalBoxDMD_tool_v<build>` ».

- Les pages web des firmwares 4.27 (stable) et 4.35 (alpha), ainsi que le démon Pi, construisent le lien avec `releases/tag/RecalBoxDMD_tool_v<n>`, où `<n>` est la clé `toolkit` du manifeste **de leur canal** (`cfgTk`, v430).
- Cette clé est tenue à jour par le workflow `sync-installer-version.yml` : stable = dernière release normale ; alpha = plus grand numéro parmi les pré-releases. Une release du toolkit unifié met donc le lien à jour toute seule, sur chaque canal.
- Repli sans clé : `releases/latest` = la release stable. Les anciens firmwares publiés pointent là et continuent de fonctionner. Seul défaut connu : un utilisateur d'un ancien firmware alpha arrive sur la release stable ; il disparaît avec le firmware alpha 4.35.
- Autres adresses (manifestes, pages d'installation `install/` et `install-alpha/`, API des releases) : inchangées, elles sont déjà par canal.
- Les badges du toolkit dans les trois README restent à mettre à jour à la main, comme avant.

## 3. Numérotation des builds

Règle actuelle : build = version GUI + version outil (ex. GUI v177 + outil v102 = 177102 ; stable : 176102).

Contrainte à respecter : le workflow avertit si un build **alpha** n'est pas supérieur au stable, parce que d'anciens clients (toolkit alpha 164100, démon Pi 3.94 / 3.95) prennent le plus grand numéro de **toutes** les releases.

Décision (2026-11-23) :
- le build **alpha** garde la numérotation normale (GUI v197 + outil v112 = **197112**) ;
- le build **stable** du même code prend le numéro **inférieur** voisin, avec l'écart porté sur la partie outil, par exemple **197111** pour la piste stable, de sorte que alpha ≥ stable en permanence.
  Conséquence : le numéro du build stable n'est plus déduit des versions GUI + outil ; `build_release.ps1` reçoit le numéro explicitement pour cette piste.

## 4. Étapes de publication

0. **Prérequis (décisions)** : numérotation (§3) ; dérogation de l'ancienne règle « une release stable ne se construit pas depuis ce checkout » dans `build_release.ps1` ; abandon des anciennes lignées `toolkit-alpha-*` une fois la piste validée.
1. **Porte de qualité** : `python dev/matrix/run_all.py` (0 écart), `dev/test_compat.py`, rapport `CAMPAIGN_REPORT.md` à jour, `TOOLKIT_RELEASE_VERSION` du GUI = numéro du build, aide `HELP*.md` à jour avant le build.
2. **Adapter le build** (`build_release.ps1`, UTF-8 avec BOM) :
   - ajouter le paramètre de piste, un paramètre de numéro de build explicite (obligatoire pour la piste stable) et écrire `BUILD_CHANNEL` dans la **copie** de build (pas dans les sources de dev) ;
   - compléter la liste de fichiers de l'archive source, codée en dur : modules apparus depuis (`pi_logos.py`, `pi_playlist.py`, `custom_logos.py` et sa fenêtre, `RecalBoxDMD_diag*.py`, `game_gifs*.py`, `gifmatch.py`, `text_card.py`, `dgc_mark.py`, `theme_logos.py`…) ;
   - produire `RecalBoxDMD_Toolkit_<build>_Setup.exe`, `_Portable.exe`, `_Source.zip`.
3. **Auto-test de l'exe** : `RECALBOXDMD_SELFTEST=<fichier>` (imports, rendu SVG), plus un contrôle ajouté : le canal affiché par l'exe = la piste construite, et la visibilité de `custom_logos_tab` (masqué en stable, visible en alpha). Lancer l'exe avec un `APPDATA` isolé pour ne pas écrire dans tes préférences.
4. **Piste alpha d'abord** (campagne ciblée avec les bêta-testeurs) :
   - dossier `tools/RecalBoxDMD_tool_v197112/` sur la branche `alpha` (depuis le `_Source.zip`), badges README ×3, CHANGELOG ×3 (UTF-8) ;
   - le workflow « Lock the channel » valide `BUILD_CHANNEL = "alpha"` (aucun changement de workflow nécessaire, la structure `tools/RecalBoxDMD_tool_v*/RecalBoxDMD_tool.py` est conservée) ;
   - `gh release create RecalBoxDMD_tool_v197112 --target alpha --prerelease` avec **le Portable et le Source.zip seulement, sans le Setup** (le Setup stable et alpha partagent identifiant, nom et dossier : un Setup alpha écraserait le toolkit stable installé ; comme pour 177102), titre « tool v197112 ALPHA pre-release (portable) using with recalboxDMD v4.xx » et une phrase dans les notes : la version portable ne remplace pas le toolkit stable installé ; puis téléchargement et relance du portable pour comparer le SHA-256 ;
   - le workflow met à jour la clé `toolkit` du manifeste alpha, donc les liens des pages web.
5. **Validation réelle** par les testeurs alpha (au moins : un DMD stable + une Recalbox 10, un DMD alpha + une Recalbox 11, les modes 9 / 14 / 17 / 1 sur de vraies mises à jour quand une version publiée dépasse celle du banc).
6. **Piste stable** : même procédure avec `--target main`, release **normale** `--latest`, dossier `tools/RecalBoxDMD_tool_v197111/`, `BUILD_CHANNEL = "stable"`. Ne publier que si l'étape 5 est conclue.
7. **Firmwares ensuite** (sur ordre) : stable 4.27 / Pi 3.87 et alpha 4.35 / Pi 3.98 : les pages web et le bandeau d'alerte ne sont livrés qu'avec eux. Publier le toolkit **avant**, pour que le lien des pages cible une release qui existe.
8. **Après publication** : entrée dans `DECISIONS.md`, ancien dossier `tools/RecalBoxDMD_tool_v<ancien>` déplacé vers `history/`, nettoyage des worktrees fusionnés (liste de `worktree_report.ps1`).

> Piste stable : les trois fichiers (Setup, Portable, Source.zip) sont publiés. Un installateur alpha séparé (identifiant, nom et dossier propres dans `RecalBoxDMD_Setup.iss`) n'est pas prévu ; à ajouter seulement sur demande.

## 5. Reprise sur incident

- Release défectueuse : la supprimer (ou la repasser en brouillon) ; `releases/latest` retombe sur la précédente côté stable, la clé `toolkit` du manifeste se corrige au prochain passage du workflow (ou à la main, une ligne).
- Aucune étape ne touche aux DMD ni aux Recalbox des utilisateurs : le toolkit n'agit que quand l'utilisateur lance un mode.
- Ne jamais publier la piste stable avant que l'alpha soit validée : un build stable déclaré « latest » est offert immédiatement à tous les utilisateurs stable.

## 6. Reste à faire avant la première publication

- Décisions : prises (deux pistes, 197112 / 197111).
- Développement : paramètre de piste de `build_release.ps1`, liste de fichiers, contrôles de l'auto-test (§4, étapes 2-3).
- Non couvert par la campagne : exécutables empaquetés, autres onglets de l'interface, mises à jour réelles des modes 14 et 17.

## 7. Etat de l'outillage de build (2026-11-23)

- `build_release.ps1 -Channel alpha|stable` est fait et teste en reel : alpha 197112 (auto) et stable 197111 (explicite, refuse si >= au numero alpha derive) construits depuis le meme code, sans .msi ni firmware (`-ToolkitOnly -SkipMsi`).
- Canal et numero affiche sont ecrits dans les sources le temps du build seulement et restaures octet pour octet ; l'exe est auto-teste (modules, canal, numero, visibilite de l'onglet Personnalisation : masque en stable, visible en alpha) avant copie ; SHA-256 affiches a la fin.
- `fat32_format.py` manquait a l'archive source : ajoute. Reste a faire : etapes 4 a 8 du plan (publication, sur ordre).
