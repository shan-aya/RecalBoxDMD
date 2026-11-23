# Regles de developpement du toolkit (un seul code, deux profils Recalbox)

> Decidees avec l'utilisateur le 2026-11-23. Ce fichier est la source ; l'entree correspondante de `DECISIONS.md` y renvoie.

## 1. Le modele a DEUX axes (ne plus parler d'« alpha » seul)
| Axe | Decide | Fixe par |
|---|---|---|
| **Profil Recalbox** (`rb10` / `rb11`) | scripts du Mode 9, logos, integrations, canaux de firmware / toolkit acceptes | la CIBLE : version MAJEURE lue en SSH (`recalbox_profile_of`) |
| **Maturite** (valide / experimental) | fonctions visibles | une **ETIQUETTE PAR FONCTION** dans le code (`FEATURE_MATURITY`) : visible dans les builds PRE-RELEASE, masquee dans une release stable. **Pas de case utilisateur.** |

`patron / alpha / beta` n'est qu'un indicateur de maturite, JAMAIS un profil : « 11.0 » (stable) et « 11.0-patron-3.2 » sont le meme profil `rb11`.

## 2. Regles de travail (obligatoires, pour moi comme pour toute session)
1. **Declarer la cible AVANT de coder** : `Scope: common | compat | experimental | promotion | rb10 | rb11`, fichiers / fonctions touches, impact sur l'autre profil. Une ligne `Scope: <zone>` figure dans CHAQUE message de commit.
2. **Un commit = une cible.** Jamais de melange. Modifier du code commun impose `Scope: common` (touche TOUS les profils) et l'avertissement correspondant.
3. **Le code propre a un profil est isole** (fonctions nommees, tables) ; le registre `tools/dev/scopes.json` dit quelle zone est quoi (non liste = `common`).
4. **Une fonction nouvelle declare son prerequis** : soit une CAPACITE annoncee par la cible (cle `/load`, route sondee : le toolkit la grise tout seul), soit, si rien ne la conditionne (fonction du toolkit seul), une etiquette `experimental` dans `FEATURE_MATURITY`. On grise par capacite, jamais d'apres un nom de canal, ET la fonction grisee porte la mention **ALPHA** (bouton `[ALPHA]` + raison : « Fonction ALPHA — il faut un firmware alpha ») pour que l'utilisateur sache qu'elle existe avec un firmware alpha. La capacite se SONDE (cle `/load` ou route) : un numero de version ne suffit pas, il diverge entre canaux.
5. **Le controle d'impact (`python dev/impact_check.py --staged`) et les tests (`python dev/test_compat.py`) passent AVANT chaque commit** ; le hook `commit-msg` refuse un `Scope:` absent ou insuffisant. `SKIP_IMPACT=1` n'est jamais un reflexe.
6. **Les donnees suivent la cible**, pas le canal du build : scripts, ressources de carte SD, charge utile Pi, versions annoncees.

## 2 bis. Promotion d'une FONCTION (etiquette `experimental` -> validee)
Une fonction du toolkit seul se developpe pendant que les cibles vivent en Recalbox 11 (alpha). Pour la promouvoir en stable :
1. La tester en REEL sur la cible STABLE : DMD stable + Recalbox 10.x (le profil `rb10`), pas seulement sur l'alpha.
2. Si elle marche, retirer son etiquette de `FEATURE_MATURITY` (`RecalBoxDMD_tool.py`) : commit `Scope: promotion` (ou `common`) ; le message doit dire ou la validation a ete faite.
3. Le build suivant (release stable) la montre a tous. Une fonction qui depend d'une capacite du firmware n'a PAS besoin d'etiquette (grisage par capacite).

## 3. Promotion d'une Recalbox (la 11 stable, puis les suivantes)
Declencheur : la veille Recalbox leve une alerte prioritaire quand un tag **sans `patron` ni `alpha`** apparait (ex. `11.0`, ou `11.0-rc`).
Liste, dans l'ordre :
1. Fusionner dans le stable les fonctions validees (firmware, demon Pi, scripts, toolkit) ; ressources AVANT binaires.
2. **Basculer les deux tables** de `RecalBoxDMD_tool.py` : `PROFILE_OK_CHANNELS["rb11"] = ("stable", "alpha")` et `PROFILE_SCRIPTS_CHANNEL["rb11"] = "stable"` (le test `test_promotion_bascule_deux_tables` documente l'effet).
3. Garder le support `rb10` tant que des utilisateurs en 10.x existent (scripts figes ou doubles).
4. Tester sur une vraie Recalbox 10.1.x ET 11.0 ; publier ; annonce Discord ; ouvrir le cycle suivant (`11.1-patron-…`).

## 4. Publication
- **Un code, deux voies** : pre-releases (campagnes de test CIBLEES, opt-in, fonctions experimentales nommees) ; releases stables = un build deja eprouve, promu tel quel. Un utilisateur stable ne voit jamais une pre-release.
- Rien n'est publie sans ordre explicite de l'utilisateur.