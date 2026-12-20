# 10. 🌐 La page web du DMD : le tour du propriétaire

[🇬🇧 English](page-web.md) · **🇫🇷 Français** · [🇪🇸 Español](page-web.es.md)

> Le DMD se règle depuis un navigateur, sur téléphone ou PC, sans rien installer. Tapez son **adresse IP** (affichée au démarrage). La page existe en français, anglais et espagnol (liste en haut à droite). Ce guide fait le tour des huit pages, une par une.

▶️ **Voir la vidéo** : <https://youtu.be/UekQZk1Md3M?t=360>

<a name="ch1"></a>

## 1 · L'accueil

![L'accueil de la page web](img/page-web/fr/accueil.png)

| Page | Ce qu'on y règle | Détail |
|---|---|---|
| ⚙ Réglages | version et canal du firmware, couleurs, luminosité, démarrage, pinball, mode natif | chapitre 5 |
| 💡 Affichage | hi-score, infos jeu, succès, veille, thème Recalbox | chapitre 6 |
| 💿 Playlist | playlist par défaut, lecture aléatoire, création, saisons | chapitre 7 |
| 📶 Wi-Fi | réseau, adresse fixe, adresses des Recalbox | chapitre 8 |
| ✨ Widgets & Horloge | horloge, météo, scores, citations | chapitre 9 |
| 💿 Médias | dossiers de GIF et envoi de fichiers | chapitre 10 |
| 🔘 Bouton | actions du bouton physique | chapitre 11 |
| 🩺 Diagnostic | qualité du Wi-Fi et de la liaison | chapitre 12 |

Une barre de boutons en haut de chaque page permet de passer de l'une à l'autre.

<a name="ch2"></a>

## 2 · Pendant que vous réglez

L'écran du DMD passe en **mode configuration** : la playlist s'arrête. Certains réglages ont un aperçu en direct (luminosité, couleurs, horloge).

<a name="ch3"></a>

## 3 · Enregistrer

| Bouton | Effet |
|---|---|
| **Enregistrer** | garde les réglages |
| **Enreg. & Redémarrer** | garde et redémarre, pour ce qui ne s'applique qu'au démarrage |
| **Redémarrer** | redémarre |
| **▶ Reprendre DMD** | quitte la configuration et relance l'affichage |

Les modifications faites sur plusieurs pages restent en attente et partent **ensemble** au premier **Enregistrer**. Si vous cliquez **Reprendre DMD** sans avoir enregistré, une boîte vous propose d'enregistrer, de quitter quand même ou d'annuler.

<a name="ch4"></a>

## 4 · Les bons réflexes

- **Un seul onglet** à la fois : le DMD ne sert qu'une connexion.
- Pas de rechargements en rafale.
- Page lente : attendez, puis réessayez une fois.

<a name="ch5"></a>

## 5 · Réglages

![La page Réglages](img/page-web/fr/reglages.png)

- **Canal du firmware** : la version installée, et un bouton pour passer de la version **stable** à la version **alpha** (et inversement). Le DMD télécharge le firmware de l'autre canal, puis redémarre.
- **Affichage** : l'**ordre des couleurs** (voir la fiche luminosité et couleurs), la **luminosité** avec aperçu en direct sur le DMD, et le **planificateur de luminosité** (case à cocher, puis **Configurer**).
- **Démarrage et modes** : **démarrage silencieux** (le DMD n'affiche pas son adresse au démarrage), **mode Pinball (VPX)**, et **alertes RetroAchievements d'ES** (expérimental).
- **Mode Recalbox natif** : la case qui bascule du fonctionnement par scripts au mode natif (voir la fiche « Scripts ou mode natif »).

En haut de la page, un encart signale aussi une nouvelle version du firmware et propose de l'installer par le Wi-Fi.

Détails : [Luminosité, planning et ordre des couleurs](luminosite.fr.md) · [Scripts ou mode natif](recalbox-native-mode.fr.md).

<a name="ch6"></a>

## 6 · Affichage

![La page Affichage](img/page-web/fr/affichage.png)

- **Hi-score / Infos / RetroAchievements** : pour chaque contenu (hi-score, infos du jeu, description, succès), deux cases : **En jeu** et **Navigation** (quand vous parcourez les jeux). C'est la Recalbox qui décide quand envoyer : ces cases ne font qu'**autoriser** ou non chaque type de contenu. Trois curseurs règlent la **répétition en jeu**, la **répétition en navigation** (« toutes les 3 cycles » par exemple) et le **délai d'immobilité** avant l'affichage quand on s'arrête sur un jeu.
- **Veille Recalbox** : ce que montre le DMD pendant les veilles « jeu » de la Recalbox. Coché (**Démo de jeux**, **Clips vidéo de jeux**), le logo du jeu affiché en veille est suivi. Décoché, le DMD joue sa playlist et ses widgets ou son horloge.
- **Thème Recalbox** : **Suivre le thème Recalbox** (le DMD affiche les logos système du thème choisi dans la Recalbox, s'ils sont sur la carte SD ; décoché, ce sont toujours les logos par défaut), **Langue prioritaire** pour un thème sans variante, et **Logos réels des consoles** (choix des thèmes à utiliser).

<a name="ch7"></a>

## 7 · Playlist

![La page Playlist](img/page-web/fr/playlist.png)

- **Playlist par défaut** et **Lecture aléatoire**. Choisir une playlist active automatiquement le fond « Playlist de GIFs » de la page Widgets.
- **Gestion des playlists** : cochez des dossiers de GIF, donnez un **nom**, puis **Générer playlist**. Vous pouvez aussi **modifier** une playlist existante ou la **supprimer**. La création est faite pour des dossiers qui contiennent peu de fichiers ; pour de gros dossiers, passez par le toolkit sur le PC.
- **Playlists saisonnières** : une playlist liée à une période qui se répète chaque année (fêtes du calendrier ou dates libres). **Exclusive**, elle remplace la playlist par défaut ; **mixée**, elle s'y ajoute. **+ Ajouter une période**, puis **Enregistrer les périodes**.

<a name="ch8"></a>

## 8 · Wi-Fi

La page Wi-Fi sert à choisir le réseau, fixer une adresse et indiquer les adresses des Recalbox. Elle est décrite en détail dans [Connecter le DMD au Wi-Fi](wifi-dmd.fr.md), qui montre aussi la capture de la page.

<a name="ch9"></a>

## 9 · Widgets & Horloge

![La page Widgets & Horloge](img/page-web/fr/widgets.png)

Le DMD joue une **séquence** à chaque déclenchement du cycle : un **créneau principal** (un seul élément parmi ceux réglés « à la place de »), puis les éléments réglés « en plus de ». L'horloge est un widget comme les autres.

- **Fond** : la playlist de GIF, ou les widgets seuls (aucun GIF n'est alors lu).
- **Déclencheur du cycle** : tous les N GIF, ou toutes les N minutes.
- **Les widgets** : horloge, date, éphéméride, compte à rebours, météo, scores en direct, ambiance (animations décoratives), citations, et trois widgets alimentés par la Recalbox : challenge, récompenses et santé. Chacun a un mode (désactivé, « à la place de », « en plus de »), une durée, un bouton **Aperçu** sur le DMD et, selon le widget, un bouton de réglages (**Réglages horloge**, **Lieu**, **Événements**, **Équipes**, **Citations**).
- **Planification des widgets** : choisir les jours et les heures d'affichage de chaque widget. **RAZ durées des widgets** remet les durées d'origine.
- En bas, un résumé du **cycle** montre ce qui sera joué.

Les widgets ont chacun leur fiche dédiée.

<a name="ch10"></a>

## 10 · Médias

![La page Médias](img/page-web/fr/media.png)

- **Dossiers (/gifs/)** : la liste des dossiers de GIF de la carte SD. Cochez-en pour les **supprimer**.
- **Envoi GIF** : envoyer des fichiers `.gif` depuis le navigateur dans un dossier existant, ou dans un nouveau dossier dont vous tapez le nom. C'est fait pour quelques fichiers : pour beaucoup de fichiers, le débit est lent et il y a un risque d'erreur d'écriture, passez par le toolkit.

<a name="ch11"></a>

## 11 · Bouton

![La page Bouton](img/page-web/fr/bouton.png)

Pour activer le **bouton physique** : case **Activé**, **broche (GPIO)** (21 par défaut), puis l'action de chaque geste (**appui court**, **double appui**, **appui long**, **appui très long**) et les seuils en millisecondes (1500 et 10000 par défaut). Un changement de broche demande un redémarrage. Tout le câblage et les actions sont dans [Le bouton physique](physical-button.fr.md).

<a name="ch12"></a>

## 12 · Diagnostic

La page **Diagnostic** donne la qualité du Wi-Fi (signal), de la liaison avec la Recalbox (adresse, pertes, latence, gigue) et l'état du système, avec un **rapport** à générer, copier ou télécharger pour demander de l'aide. Elle est décrite avec sa capture dans [Connecter le DMD au Wi-Fi](wifi-dmd.fr.md), chapitre « Vérifier la liaison ».

<a name="ch13"></a>

## 13 · 🥧 Sur un Raspberry Pi

Vous avez un ESP32 ? Passez à la partie suivante.

- Ce sont les mêmes pages.
- La mise à jour se fait depuis **Réglages** → **Mettre à jour maintenant** (environ 1 minute, retour automatique à l'ancienne version si le démarrage échoue).

<a name="ch14"></a>

## 14 · Ça ne marche pas ?

### Le DMD n'affiche plus rien

C'est le mode configuration : cliquez **▶ Reprendre DMD**.

### La page ne s'ouvre pas

Vérifiez que vous êtes sur le même réseau que le DMD, et que son adresse n'a pas changé.
