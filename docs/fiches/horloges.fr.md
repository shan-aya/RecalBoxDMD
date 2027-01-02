# 19. 🕰️ Horloges : 9 thèmes d'inspiration arcade

[🇬🇧 English](horloges.md) · **🇫🇷 Français** · [🇪🇸 Español](horloges.es.md)

> L'horloge est un **widget** du DMD, avec **9 thèmes** : Tetris, Pac-Man, Space Invaders, Pong, Neon, Plasma, Vie, Étoiles, Pluie. Elle se règle sur deux pages : **Horloge** (fuseau, thème, tirage) et **Couleurs des horloges** (couleurs de chaque thème). Les deux affichent le résultat **en direct sur le DMD** pendant que vous les modifiez.

▶️ **Voir la vidéo** : <https://youtu.be/9WRMJO24yyk?t=19>

*Captures en version **stable**. Les images « DMD » sont des enregistrements du simulateur du firmware : à l'écran réel, l'aspect est le même.*

## 1 · Où se trouve l'horloge

Page web du DMD → **Widgets & Horloge** → ligne **Horloge** → bouton **Réglages horloge**. Sur la ligne Horloge de cette page, vous réglez aussi *quand* elle passe : mode (« à la place de » par défaut), durée (60 s par défaut). Tout cela est expliqué dans le guide « Widgets ».

## 2 · Les 9 thèmes

![Les thèmes d'horloge](img/horloges/fr/dmd_horloges.png)

| Thème | Ce qu'on voit |
|---|---|
| **Tetris** | Une partie de Tetris joue dans un cadre pendant que l'heure s'affiche à côté. |
| **Pac-Man** | Pac-Man mange des pastilles dans un couloir, les fantômes passent ; l'heure est affichée en gros. |
| **Space Invaders** | Les envahisseurs descendent, un canon tire ; les chiffres sont posés entre les abris. |
| **Pong** | Deux raquettes se renvoient la balle autour des chiffres. |
| **Neon** | Chiffres lumineux, 4 **styles** : Neon, Matrix, Fire, Rainbow (§ 3). |
| **Plasma** | Fond plasma coloré animé, chiffres blancs. |
| **Vie** | Fond « jeu de la vie » qui évolue autour des chiffres. |
| **Étoiles** | Ciel étoilé, chiffres jaunes. |
| **Pluie** | Pluie numérique verte (type Matrix) qui coule le long des chiffres. |

## 3 · La page Horloge

![La page Horloge](img/horloges/fr/page_clock.png)

| Réglage | Rôle |
|---|---|
| **Fuseau horaire** | Heure de l'horloge **et de la date**. Liste de 18 fuseaux (France / Espagne / Allemagne / Italie par défaut…). Il se règle aussi sur la page **Lieu** : c'est le même réglage. |
| **Thème** | **Aléatoire** (un thème tiré parmi ceux cochés ci-dessous) ou un thème fixe. L'aperçu est affiché en direct sur le DMD tant que la page est ouverte. |
| **Style Neon** | Seulement pour le thème Neon : Neon, Matrix, Fire ou Rainbow. |
| **Thèmes du tirage** | 9 cases à cocher : les thèmes que le tirage *Aléatoire* peut choisir. Il en faut **au moins un**. |

Boutons du bas :

- **Enregistrer** : garde le thème, le style, le fuseau et le tirage.
- **Retour aux widgets** : revient à la page Widgets & Horloge.
- **Couleurs** : ouvre la page des couleurs (§ 4).
- **Redémarrer** : redémarre le DMD (utile si l'affichage reste figé).
- **Reprendre DMD** : sort du mode configuration et reprend la lecture normale.

## 4 · Les couleurs des horloges

![La page Couleurs des horloges](img/horloges/fr/page_clockcolors.png)

Pour chaque thème qui s'y prête, deux couleurs :

- **Animation** : la couleur du fond animé (plasma, jeu de la vie, étoiles, pluie).
- **Chiffres** : la couleur des chiffres.
- **Neon** n'a que les chiffres ; les deux-points prennent automatiquement la couleur **complémentaire**.

Chaque couleur a une case **Auto** : cochée, le DMD garde les **couleurs d'origine** du thème. Décochez-la pour choisir une couleur avec le sélecteur. Pendant que vous changez les couleurs, le DMD affiche le thème **en direct** ; **Aperçu** force l'affichage du thème de la ligne. **Enregistrer** conserve les couleurs, **Retour à l'horloge** revient à la page Horloge.

Les thèmes Tetris, Pac-Man, Space Invaders et Pong gardent leurs couleurs de jeu d'origine : ils n'ont pas de réglage de couleur.

## 5 · Ça ne marche pas ?

### L'heure est fausse
Corrigez le **fuseau horaire**. L'heure vient du réseau : sans Wi-Fi, elle peut ne pas être à jour.

### Un thème n'apparaît jamais en mode Aléatoire
Il est décoché dans **Thèmes du tirage**.

### Mes couleurs ne sont pas gardées
Il faut cliquer sur **Enregistrer** (page Couleurs), puis revenir à l'horloge. Une case **Auto** cochée ignore la couleur choisie.

### L'horloge ne passe pas assez souvent
Voir le guide « Widgets » : mode, durée, déclencheur du cycle et planification horaire.

→ Pour aller plus loin : guide « Widgets ».
