# 23. 🏆 Écrans en jeu : hi-score, infos, description, succès, GIFs du jeu et challenge

[🇬🇧 English](in-game-screens.md) · **🇫🇷 Français** · [🇪🇸 Español](in-game-screens.es.md)

> Pendant qu'un jeu tourne, ou quand vous parcourez vos listes de jeux, le DMD peut alterner le **marquee** (le logo du jeu) avec des **panneaux** : **Hi-score**, **Infos jeu**, **Description**, et en plus, à part, les **succès RetroAchievements** et le **Challenge**. Une option supplémentaire, les **GIFs du jeu**, n'existe pour l'instant que dans la version **ALPHA** du firmware. Tout se règle sur la page **Affichage** du DMD. Ce guide passe chaque réglage en revue.

▶️ **Voir la vidéo** : <https://youtu.be/FzdHW02J6tI?t=23>

## 1 · Avant de commencer

- Les scripts Recalbox doivent être installés **et à jour** (**Mode 9** de l'outil PC, voir le guide « Scripts Recalbox »). C'est **la Recalbox qui décide quand envoyer** un panneau : sans les scripts, les cases ne servent à rien.
- Le DMD doit connaître l'adresse de la Recalbox (page **Wi-Fi**, champ « IP de la Recalbox »). Quand vous enregistrez la page Affichage, le DMD **transmet aussitôt ses réglages** à la Recalbox. Il les renvoie aussi à chaque message de présence. Aucun redémarrage n'est nécessaire.
- Seuls **trois types de contextes** existent : **En jeu** (une partie est lancée), **Navigation** (vous parcourez une liste de jeux), et **veille** (démo ou clips, voir le guide « Veille de la Recalbox »).

## 2 · Comment fonctionne la rotation

Le DMD ne montre pas tous les panneaux en même temps. Il suit toujours le même cycle :

1. Le **marquee du jeu** reste affiché.
2. Au bout du délai réglé (voir « Répétition »), le **premier panneau** s'affiche, joue, puis le marquee revient.
3. Le délai s'écoule de nouveau, puis le **panneau suivant** s'affiche, et ainsi de suite en boucle tant que le jeu reste lancé ou sélectionné.

**L'ordre est fixe** : Hi-score → Description → Infos jeu → GIFs du jeu *(alpha seulement, et seulement en jeu, jamais en navigation)*.

Trois règles à connaître :

- **Un panneau sans contenu est sauté.** Si un jeu n'a pas de description dans votre `gamelist.xml`, le panneau Description n'apparaît pas pour lui, et il ne « prend » pas un tour de rotation pour rien.
- **Un seul panneau à la fois, jamais en même temps que la playlist.** Ces panneaux ne s'affichent que pendant un jeu (ou la navigation), jamais pendant la playlist ni les widgets.
- **Le marquee revient toujours** tout seul entre deux panneaux.

![Le premier bloc de la page Affichage](img/ecrans-en-jeu/fr/affichage_hiscore_bloc.png)

*Les cases cochées sont les réglages du DMD utilisé pour la capture : les vôtres peuvent différer.*

## 3 · Ligne par ligne : le bloc « Hi-score / Infos / RetroAchievements »

Chaque ligne a un bouton **?** : en le survolant (ou en le touchant sur téléphone), une bulle explique la fonction. Voici ce que dit chacune, et ce qu'il faut en retenir.

### Les quatre cases à deux colonnes

Pour **Hi-score**, **Infos jeu**, **Description** et **RetroAchievements**, la ligne a deux cases : **En jeu** et **Navigation**. Cochez le contexte où vous voulez voir ce panneau.

| Ligne | En jeu | Navigation |
|---|---|---|
| Hi-score | oui | oui |
| Infos jeu | oui | oui |
| Description | oui | oui |
| RetroAchievements | oui | **grisée** : pas encore disponible |

La case **Navigation** de RetroAchievements est volontairement **grisée** : afficher, pour un jeu simplement survolé dans la liste, le nombre de succès obtenus sur le total n'est pas encore réalisé.

### 🏆 Hi-score

![Bulle d'aide Hi-score](img/ecrans-en-jeu/fr/affichage_aide_hiscore.png)

Affiche le **meilleur score enregistré** pour le jeu : un classement de plusieurs rangs, avec le titre **HI-SCORE**, le rang, les initiales et le score. Le **rang 1 est affiché plus gros**.

**Important : ce n'est pas votre score en direct.** C'est le classement **enregistré** pour ce jeu, jamais le score de la partie en train de se jouer.

D'où vient le classement ? Le DMD cherche en **trois niveaux**, dans cet ordre, et s'arrête au premier qui répond :

1. **Le vrai fichier de scores de l'émulateur** (fichier `.hi`), lu et décodé grâce à un manifeste d'environ **3 100 jeux d'arcade** (FBNeo et MAME). C'est le cas idéal : ce sont **vos** vrais scores, mis à jour à chaque partie.
2. **Une table de scores vérifiée à la main**, pour les jeux dont l'émulateur n'écrit jamais de fichier de scores. Ces valeurs ont été lues directement sur l'écran du jeu. Elles sont **fixes** : ce sont les scores d'usine, pas les vôtres.
3. **Un tableau de repli** : pour un jeu d'arcade (FBNeo ou MAME) qui n'a ni fichier ni table, le DMD affiche un classement factice (**ShaN 2026 / RecalBox 2026**), pour que le panneau existe quand même. **Ce ne sont pas de vrais scores.** Dès que le jeu obtient un vrai fichier de scores ou une table vérifiée, ce repli disparaît tout seul.

Les **consoles** (NES, Mega Drive…) n'ont pas d'équivalent : **aucun panneau Hi-score** n'est affiché pour elles.

![Le panneau Hi-score sur le DMD](img/ecrans-en-jeu/fr/01_hiscore.png)

### ℹ️ Infos jeu

![Bulle d'aide Infos jeu](img/ecrans-en-jeu/fr/affichage_aide_info.png)

Affiche **développeur, éditeur, année, nombre de joueurs et note** du jeu (le **genre** fait aussi partie des informations lues), tels qu'ils figurent dans votre base Recalbox (`gamelist.xml`, donc remplis par le **scrap**). Seuls les champs **renseignés** sont lus ; si le jeu n'en a aucun, le panneau est sauté. La note est convertie en note sur 5, et l'année est l'année seule. Exemple d'affichage donné par la bulle :

```
Développeur : Capcom
Éditeur : Capcom
Année : 1990
Joueurs : 1-2
Note : 4/5
```

![Le panneau Infos jeu sur le DMD](img/ecrans-en-jeu/fr/02_infos.png)

### 📖 Description

![Bulle d'aide Description](img/ecrans-en-jeu/fr/affichage_aide_description.png)

Affiche le **résumé du jeu** (le synopsis du scrap), en **défilement vertical**, mot entier à chaque ligne. Il est affiché **tel quel, dans la seule langue que vous avez scrapée** : le DMD ne le traduit pas. Les accents sont remplacés par la lettre simple (le DMD n'affiche pas les caractères accentués). Un résumé trop long est **coupé à environ 450 caractères**, à la fin d'un mot, et terminé par « ... ». Sans description dans la base, ce panneau est sauté.

### 🎖️ RetroAchievements

![Bulle d'aide RetroAchievements](img/ecrans-en-jeu/fr/affichage_aide_ra.png)

Affiche le **nom du succès** au moment précis où vous le débloquez, en cours de partie. Ce panneau n'entre pas dans la rotation : il **s'affiche dès l'événement**, puis le marquee revient. Il faut un compte RetroAchievements configuré sur la Recalbox.

![Un succès RetroAchievements sur le DMD](img/ecrans-en-jeu/fr/03_achievement.png)

Pour reproduire l'**alerte exacte dessinée par EmulationStation** (l'image du succès avec son titre), un réglage expérimental existe sur la page **Réglages** : « Alertes RetroAchievements d'ES ». Voir le guide « Réglages » et la section 8 ci-dessous.

## 4 · Les trois curseurs de rythme

![Les trois curseurs du bloc Hi-score](img/ecrans-en-jeu/fr/affichage_hiscore_bloc.png)

### Répétition en jeu

![Bulle d'aide Répétition en jeu](img/ecrans-en-jeu/fr/affichage_aide_repeat.png)

Curseur de **0 à 10**. Il règle **combien de temps le marquee reste affiché entre deux panneaux**, en « cycles » de marquee (un cycle ≈ **7 secondes**).

- **3** (par défaut) : « toutes les 3 cycles » = environ **21 secondes** de marquee avant chaque panneau.
- **1** : un panneau toutes les 7 secondes environ (rotation très rapide).
- **10** : environ 70 secondes de marquee avant chaque panneau.
- **0** : **aucune rotation de panneaux** en jeu. Seul le marquee reste affiché. Exception *(alpha seulement)* : si les **GIFs en cours de jeu** sont activés (voir section 5), ils continuent de tourner seuls.

Le réglage est exprimé en cycles et non en secondes pour ne **jamais chevaucher** deux affichages.

### Répétition en navigation

![Bulle d'aide Répétition en navigation](img/ecrans-en-jeu/fr/affichage_aide_repeat_browse.png)

Même principe, mais pour la **navigation dans les listes** de jeux. C'est un **réglage indépendant**, avec sa propre valeur, de 0 à 10. Il faut choisir une valeur différente de celle du jeu si vous voulez un rythme plus rapide en parcourant la liste.

### Délai d'immobilité (navigation)

![Bulle d'aide Délai d'immobilité](img/ecrans-en-jeu/fr/affichage_aide_dwell.png)

Curseur de **3 à 20 secondes** (5 par défaut). C'est le temps à **rester immobile sur un jeu** dans la liste avant que les panneaux hi-score / infos / description commencent à s'afficher. Le minimum de **3 secondes** est imposé pour qu'un panneau ne se déclenche **jamais pendant un défilement normal** : tant que vous faites défiler les jeux, seul le marquee s'affiche.

## 5 · 🎞 Le bloc « GIFs du jeu » (🧪 ALPHA seulement)

> 🧪 **Cette fonction n'existe pas encore dans la version STABLE du firmware.** Sur la version stable, la page Affichage n'a pas ce bloc. Vous ne le voyez qu'en canal **ALPHA** (page **Réglages** → Canal du firmware). Les images de cette section sont prises sur une version alpha.

![Le bloc GIFs du jeu (alpha)](img/ecrans-en-jeu/fr/affichage_gifs_bloc_alpha.png)

Ce bloc ajoute des **GIFs animés liés au jeu** à la rotation. Après les autres écrans (logo, hi-score, infos…), le DMD joue le nombre de GIFs choisi, puis revient au logo.

### GIFs en cours de jeu

![Bulle d'aide GIFs en cours de jeu (alpha)](img/ecrans-en-jeu/fr/affichage_aide_gg_play_alpha.png)

- **Coché** : pendant une partie, le DMD joue des GIFs du jeu. Fonctionne **même quand la répétition en jeu est à 0** (la rotation ne contient alors que les GIFs). **En veille « démo de jeux », un seul GIF est joué à chaque passage.**
- **Décoché (par défaut)** : aucun GIF du jeu.

Où le DMD trouve-t-il ces GIFs ? Il **cherche automatiquement dans le dossier `/gifs`** de la carte SD les GIFs dont le **nom est exactement le titre du jeu**. C'est la raison pour laquelle un GIF mal nommé n'est jamais trouvé.

### Mode mixte

![Bulle d'aide Mode mixte (alpha)](img/ecrans-en-jeu/fr/affichage_aide_gg_mixed_alpha.png)

C'est ici qu'intervient un second dossier, **`/gifs_jeux`**, que vous alimentez vous-même.

- **Décoché (par défaut), mode « exclusif »** : si `/gifs_jeux` contient **au moins un GIF**, le DMD **ne lit que ce dossier**. Un jeu qui n'y a aucun GIF n'a **pas de GIF du tout**. Sans dossier, ou dossier vide : recherche automatique dans `/gifs`.
- **Coché, mode mixte** : un jeu qui a des GIFs dans `/gifs_jeux` ne lit **que ceux-là**. Un jeu qui n'en a **aucun** dans ce dossier **retombe sur la recherche automatique** dans `/gifs`. Sans effet si `/gifs_jeux` est vide ou absent.

### GIFs par passage

Curseur de **1 à 5**. À chaque passage dans la rotation, le DMD joue **autant de GIFs** avant de revenir au logo.

> Pour **corriger une mauvaise détection** (un jeu qui prend le mauvais GIF), le texte de la page renvoie vers l'**outil PC, onglet de personnalisation** (voir le guide « Créer ses GIFs » et le guide « Logos personnalisés »).

## 6 · 📅 Le Challenge Recalbox

Le **Challenge** est un cas à part, qui **remplace** la rotation normale :

- **Vous lancez un jeu depuis le menu « Challenges » d'EmulationStation** (une vraie session de challenge) : pendant la partie, le DMD n'affiche **que le tableau du challenge** (le classement du mois) avec le marquee. Hi-score, infos et description sont **suspendus**.
- **Vous parcourez le système « challenges »** : même chose, le tableau du challenge s'affiche pour chaque jeu.
- **Le même jeu lancé normalement** (depuis sa liste habituelle, favoris compris) : **comportement normal**, jamais le tableau du challenge.

Le classement vient du partage de votre Recalbox.

![Le tableau du challenge sur le DMD](img/ecrans-en-jeu/fr/04_challenge.png)

Pour voir le challenge **en dehors d'une partie**, utilisez le widget **Recalbox : challenge** (voir le guide « Widgets »).

## 7 · Les quatre boutons du bas

![Les boutons Enregistrer, Enreg. & Redémarrer, Redémarrer, Reprendre DMD](img/ecrans-en-jeu/fr/affichage_theme_bloc.png)

Ces boutons sont les mêmes sur toutes les pages de réglages :

- **💾 Enregistrer** : écrit vos réglages dans le fichier `config.ini` de la carte SD, et les envoie à la Recalbox. **Pas de redémarrage nécessaire** pour les cases de cette page.
- **🔄 Enreg. & Redémarrer** : enregistre puis redémarre le DMD. À utiliser pour les réglages qui demandent un redémarrage (pas ceux de cette page).
- **🔄 Redémarrer** : redémarre le DMD **sans rien enregistrer**.
- **▶ Reprendre DMD** : quand vous enregistrez (ou qu'un message s'affiche sur la page), la page **recopie ce message sur l'écran du DMD** et le met en mode « pause / configuration » : l'affichage normal s'interrompt. Ce bouton **relance l'affichage normal**.

## 8 · Réglages voisins sur la page Réglages

Deux options de la page **Réglages** concernent directement ces écrans :

- **Alertes RetroAchievements d'ES (expérimental)** : affiche sur le DMD **l'alerte de succès dessinée par EmulationStation lui-même**. Il faut, côté Recalbox, régler `dmd.zedmd.wifi` sur l'**adresse IP du DMD**, puis redémarrer le DMD et la Recalbox. Tant qu'EmulationStation ne s'est pas connecté au DMD, le succès s'affiche **en texte**. Pendant **Pinball**, seulement en partie VPinball. Si ES n'est pas vu, la page affiche l'avertissement « ES non vu : succès en texte (ZeDMD WiFi ?) ».
- **Mode Recalbox natif** : le DMD n'exécute **plus aucune** de ces fonctions (ni hi-score, ni infos, ni succès) et devient un simple afficheur piloté par la Recalbox. Voir le guide « Mode Recalbox natif ».

## 9 · Ça ne marche pas ?

### Aucun panneau n'apparaît du tout

1. Les **scripts Recalbox** sont-ils à jour ? Un bandeau orange en haut de la page web l'annonce (« Mise à jour des scripts Recalbox disponible »). Lancez le **Mode 9** de l'outil PC, puis **redémarrez la Recalbox**.
2. La case du panneau est-elle cochée **pour le bon contexte** (En jeu ≠ Navigation) ?
3. **Répétition** à 0 : plus de rotation, voir plus haut.
4. Le **mode Recalbox natif** est-il activé sur la page Réglages ?

### Pas de panneau Hi-score pour mon jeu

C'est une console, ou le jeu est inconnu : seuls les jeux **d'arcade** (FBNeo, MAME) ont un panneau hi-score. Pour un jeu d'arcade inconnu, vous voyez le tableau de repli **ShaN / RecalBox 2026**, voir plus haut.

### Le score affiché n'est pas celui de ma partie

C'est normal : c'est le classement **enregistré**, pas le score en direct. Il se met à jour quand l'émulateur écrit son fichier de scores, en général à la fin de la partie.

### Pas de description, ou en mauvaise langue

La description vient de votre `gamelist.xml` : relancez un **scrap** dans la langue voulue (voir le guide « Scraper sa Recalbox »). Le DMD n'en change pas la langue.

### Le panneau met très longtemps à arriver

C'est le réglage de **répétition** (3 par défaut ≈ 21 s). Baissez-le sur la page Affichage. En navigation, c'est aussi le **délai d'immobilité** (5 s par défaut).

### Pas d'écran en veille ni en démo

Ces panneaux ne tournent que **pendant un jeu lancé ou en navigation**. Pour la veille, voir le guide « Veille de la Recalbox ».

## 10 · Pour aller plus loin

- Les logos de systèmes et le thème : guide « Logos des systèmes » et guide « Thèmes ».
- Créer vos GIFs de jeux : guide « Créer ses GIFs ».
- Scripts et mises à jour Recalbox : guide « Scripts Recalbox ».
