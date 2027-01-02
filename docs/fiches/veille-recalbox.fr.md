# 24. 😴 Veille de la Recalbox : que montre le DMD ?

[🇬🇧 English](veille-recalbox.md) · **🇫🇷 Français** · [🇪🇸 Español](veille-recalbox.es.md)

> Quand votre Recalbox passe en **veille** (l'économiseur d'écran), elle peut lancer des **démos de jeux** ou lire des **clips vidéo de jeux**. Ce guide explique ce que le DMD affiche pendant ces veilles, comment le choisir, et comment ajouter des **GIFs du jeu** pendant les démos.

▶️ **Voir la vidéo** : <https://youtu.be/FzdHW02J6tI?t=74>

## 1 · Avant de commencer

- Les scripts Recalbox doivent être installés et à jour (**Mode 9** de l'outil PC). C'est eux qui préviennent le DMD que la Recalbox s'endort, se réveille, ou lance un jeu de démonstration.
- Le **type de veille** (démo de jeux, clips vidéo, etc.) et le **délai avant la veille** se règlent **sur la Recalbox elle-même**, pas sur le DMD. Le DMD ne choisit pas la veille : il s'adapte à celle que vous avez choisie. Le chemin est détaillé juste en dessous.
- Le réglage du DMD se trouve sur la page web **Affichage**, dans le bloc **Veille Recalbox**.

## 2 · Où régler la veille sur la Recalbox ?

Sur la Recalbox, avec votre manette (ou la manette virtuelle de l'interface web de la Recalbox) :

1. Appuyez sur **START** pour ouvrir le **Menu principal**.

   ![Le menu principal de la Recalbox](img/veille-recalbox/fr/rb_menu_principal.png)

2. Choisissez **OPTIONS DE L'INTERFACE**.

   ![Le menu Options de l'interface](img/veille-recalbox/fr/rb_menu_interface.png)

3. Choisissez **ÉCONOMISEUR D'ÉCRAN**. Trois réglages s'affichent :

   ![L'écran Économiseur d'écran](img/veille-recalbox/fr/rb_menu_economiseur.png)

   - **MISE EN VEILLE APRÈS** : le délai d'inactivité avant que la veille démarre (10 minutes sur la capture).
   - **COMPORTEMENT DE L'ÉCRAN** : le **type de veille** (sur la capture : clips de jeux et vidéo). C'est ce réglage qui détermine ce que le DMD va suivre.
   - **SYSTÈMES À AFFICHER DANS** : la sélection des systèmes concernés (181 sur 196 sélectionnés sur la capture).

4. Appuyez sur **START** pour fermer le menu.

> Ces captures ont été prises sur une Recalbox 11 (build « patron »). Les intitulés peuvent varier légèrement d'une version à l'autre.

## 3 · Que se passe-t-il pour chaque type de veille ?

| Veille de la Recalbox | Ce que fait le DMD |
|---|---|
| **Démo de jeux** (la Recalbox lance des jeux au hasard) | Il affiche le **logo (marquee) du jeu lancé**, et change à chaque nouveau jeu. En option *(alpha seulement)*, il y ajoute **un GIF du jeu**. |
| **Clips vidéo de jeux** (la Recalbox lit des extraits vidéo) | Il affiche le **logo du jeu du clip en cours**. |
| **Autres veilles** (logos qui rebondissent, écran noir…) | Il **reste sur sa playlist**, avec les widgets et l'horloge selon vos réglages. |

À la **sortie de veille**, le DMD revient à l'affichage de navigation.

## 4 · Le bloc « Veille Recalbox » de la page Affichage

![Le bloc Veille Recalbox](img/veille-recalbox/fr/affichage_veille_bloc.png)

Ouvrez la page web du DMD, onglet **Affichage**, et descendez jusqu'au bloc **Veille Recalbox**. Le texte d'introduction du bloc résume la règle : **coché**, le logo du jeu affiché en veille est suivi ; **décoché**, c'est la playlist avec les widgets et l'horloge, comme pendant les autres veilles.

Passez la souris (ou touchez) sur chaque bouton **?** pour lire sa bulle d'aide. Voici les trois bulles de ce bloc.

### Démo de jeux

![Bulle d'aide Démo de jeux](img/veille-recalbox/fr/affichage_aide_demo_follow.png)

Sur la version **stable**, la ligne n'a qu'**une case : Logo**. Sur la version **alpha**, elle en a **deux** : **Logo** et **GIFs**.

- **Logo coché (par défaut)** : quand la Recalbox est en veille « démo de jeux », le DMD affiche le **logo (marquee) du jeu lancé en démo**, et **change à chaque nouveau jeu**.
- **Logo décoché** : le DMD **reste sur la playlist** (avec widgets et horloge selon vos réglages), comme pendant les autres veilles, **sans suivre** les jeux de la démo.

### Démo de jeux : la case « GIFs » (🧪 ALPHA seulement)

> 🧪 Cette case **n'existe pas dans la version stable**. Elle n'apparaît qu'en canal **ALPHA**.

![Bulle d'aide GIFs en démo (alpha)](img/veille-recalbox/fr/affichage_aide_demo_gifs_alpha.png)

Cette case est **à droite** de la case Logo, avec son propre **?**.

- **Cochée** : après le logo du jeu, le DMD joue **un GIF dont le nom correspond au titre du jeu**, puis **revient au logo**, en boucle.
- **Décochée (par défaut)** : le logo seul.

À savoir :

- Le nombre est **fixe : 1 GIF** par passage. Il n'y a aucun réglage de nombre en démo.
- La case **Logo doit être cochée** : les GIFs s'ajoutent au logo, ils ne le remplacent pas.
- Les GIFs sont cherchés dans le dossier **`/gifs`** de la carte SD (nom du GIF = titre exact du jeu), et dans **`/gifs_jeux`** si vous l'utilisez : voir le guide « Écrans en jeu », bloc « GIFs du jeu ».
- Les **clips vidéo n'ont pas cette option** : ils sont trop courts.

### Clips vidéo de jeux

![Bulle d'aide Clips vidéo](img/veille-recalbox/fr/affichage_aide_clip_follow.png)

- **Coché (par défaut)** : quand la Recalbox est en veille « clips vidéo de jeux » (extraits vidéo pré-enregistrés), le DMD affiche le **logo (marquee) du jeu du clip en cours**.
- **Décoché** : le DMD reste sur la playlist (avec widgets et horloge selon vos réglages), comme pendant les autres veilles.

## 5 · Enregistrer

Cliquez **💾 Enregistrer** en bas de la page. Le DMD envoie aussitôt ses réglages à la Recalbox : **pas de redémarrage nécessaire**. Les boutons **Enreg. & Redémarrer**, **Redémarrer** et **Reprendre DMD** sont expliqués dans le guide « Écrans en jeu » (section « Les quatre boutons du bas »).

> Après un enregistrement, la page **recopie son message sur l'écran du DMD** (« Enregistrement… ») : le DMD passe alors en mode « pause / configuration » et peut rester figé sur ce message. Cliquez **▶ Reprendre DMD** pour qu'il reprenne son affichage normal.

## 6 · Quelques cas typiques

- **Je veux un DMD « vivant » pendant la veille** : laissez **Démo de jeux : Logo** coché (et, en version alpha, cochez aussi **GIFs** si vous avez des GIFs nommés comme vos jeux).
- **Je préfère l'horloge et mes widgets la nuit** : décochez **Démo de jeux** et **Clips vidéo de jeux**. Le DMD joue alors sa playlist, ses widgets et son horloge, y compris selon les **périodes d'activation** de chaque widget (voir le guide « Widgets »).
- **La veille de ma Recalbox est un écran noir** : rien à régler ici, le DMD reste sur la playlist.

## 7 · Ça ne marche pas ?

### Le DMD ne suit pas la veille

1. Vérifiez la **case correspondante** dans le bloc Veille Recalbox, puis cliquez **Enregistrer**.
2. Vérifiez que le **type de veille** de la Recalbox est bien celui que vous attendez (démo ou clips). Le DMD ne peut pas suivre une démo si la Recalbox est en écran noir.
3. Les **scripts du Mode 9** sont-ils à jour ? Un bandeau orange en haut des pages web le signale. Lancez le Mode 9 de l'outil PC, puis **redémarrez la Recalbox**.
4. Le **mode Recalbox natif** est-il activé sur la page Réglages ? Dans ce mode, le DMD n'exécute plus aucune de ses fonctions.

### Le DMD reste sur le message « Enregistrement… »

C'est le mode « pause / configuration » : cliquez **▶ Reprendre DMD** sur la page web.

### Pas de GIF en démo (alpha seulement)

Êtes-vous bien en canal **ALPHA** ? La case **GIFs** est-elle cochée ? La case **Logo** aussi ? Le GIF porte-t-il **exactement le titre du jeu** ? Sans GIF correspondant, seul le logo s'affiche.
