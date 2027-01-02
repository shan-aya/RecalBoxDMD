# 30. 📡 Envoyer du contenu au DMD par Wi-Fi, sans sortir la carte SD

[🇬🇧 English](send-over-wifi.md) · **🇫🇷 Français** · [🇪🇸 Español](send-over-wifi.es.md)

> Plusieurs outils du toolkit peuvent **envoyer leur contenu au DMD par Wi-Fi**, sans sortir la carte microSD : image de secours, animations de démarrage, logos, mise à jour du firmware… Mais **tout n'est pas possible partout** : cela dépend de l'appareil (ESP32 ou Raspberry Pi), de la **version du firmware ou du démon** du DMD et, pour une fonction, du **canal alpha**. Ce guide dit, outil par outil, ce qui part par Wi-Fi et ce qu'il faut.

▶️ **Voir la vidéo** : <https://youtu.be/VBJUvlz94pY?t=74>

*Captures faites avec le toolkit **253130 (stable)**. Les versions citées viennent de l'aide du toolkit et de ses messages ; la **cible** (pastille ambre ESP32 / verte Raspberry Pi) doit être la bonne.*

## 1 · Le tableau d'ensemble

| Je veux envoyer… | Outil | ESP32 | Raspberry Pi |
|---|---|---|---|
| L'**image de secours** | Mode 10 | ✅ firmware 3.95 ou plus | ✅ démon 3.69 ou plus |
| Les **animations de démarrage** | Mode 19 | ✅ firmware 3.62 ou plus (celles de fête : 3.67) | ✅ démon 3.62 ou plus |
| Les **logos réels** des consoles | Mode 20 | ❌ copie sur la carte | ✅ démon 3.74 ou plus |
| Les **cartes texte** (jeux sans image) | Mode 18 | ❌ copie sur la carte | ✅ démon 3.75 ou plus |
| Les **images par défaut** (`_defaults`) | Mode 2 | ❌ copie sur la carte | ✅ envoi direct |
| Le **pack de 600 GIF** | Mode 11 | ❌ copie sur la carte | ✅ envoi direct |
| Les **thèmes de citations** | Mode 15 | ✅ un thème à la fois, avec vérification | ✅ |
| Le **firmware** du DMD | Mode 14 / page web | ✅ firmware 2.44 ou plus | via le **Mode 17** (voir § 5) |
| Les **périodes saisonnières** | Playlist → *Playlists saisonnières* | ✅ | ✅ |
| Des **GIF** (playlist) | Playlist / page web *Médias* | page web *Médias* (quelques GIF) | ⚠️ **alpha seulement** (voir § 3) |

Dans tous les cas, **le résultat est le même** que par la carte : le Wi-Fi évite juste de la sortir du DMD. Pour un très gros volume (un pack de milliers de GIF), la carte microSD reste plus rapide.

## 2 · Les outils de l'onglet Avancé

Chacun se lance depuis l'onglet **Avancé** (guide « L'onglet Avancé »), dans la page de l'outil :

![Mode 10 : image de secours, avec envoi Wi-Fi](img/onglet-avance/fr/avance_mode10.png)

- **Mode 10 · image de secours** : choisissez dans la galerie (ou **Importer mon image**), puis **Envoyer l'image choisie au DMD (Wi-Fi)**. L'image est redimensionnée à 128×32 par le toolkit.
- **Mode 19 · animations de démarrage** : envoie l'animation Shan_ayA par défaut et les cinq de fête (Halloween, Noël, Nouvel An, Saint-Valentin, Pâques) téléchargées depuis GitHub. **Chaque fichier est vérifié** (taille et empreinte) ; ceux que le DMD possède déjà ne sont pas renvoyés. **Redémarrer le DMD** permet de voir l'animation tout de suite.

![Mode 19](img/onglet-avance/fr/avance_mode19.png)

- **Mode 20 · logos réels** : sur un **Pi joignable**, les logos lui sont envoyés directement ; sur un **ESP32**, le toolkit prépare le dossier et vous le copiez sur la carte. Ils ne sont **affichés** que si l'option *Logos réels des consoles* est cochée dans la page web du DMD (page Affichage).
- **Mode 18 · cartes texte** : sur la cible **Raspberry Pi**, les cartes régénérées sont envoyées par Wi-Fi (démon 3.75 ou plus), sans passer par sa carte microSD.
- **Modes 2 et 11** : sur la cible **Raspberry Pi**, le résultat est envoyé directement ; sur ESP32, il est copié sur la carte.
- **Mode 15 · thèmes de citations** : dans la fenêtre, choisissez la **destination** (carte SD ou DMD par Wi-Fi). Sur un ESP32, l'envoi se fait **un thème à la fois**, avec vérification.

Les modes 10, 14, 15, 19 et 20 sont des **actions autonomes** : ni dossier de ROMs ni pipeline, une seule page avec un bouton vert.

## 3 · Les GIF de la playlist

![Onglet Playlist avec la cible Raspberry Pi : message sur les playlists par Wi-Fi](img/envoi-wifi/fr/envoi-wifi_playlist_pi_alpha.png)

Dans l'onglet **Playlist**, pour un **Raspberry Pi**, le toolkit utilise en priorité une **carte `RBPIDMD` insérée** dans le PC. Sans carte, il cherche le Pi sur le réseau et travaille **par Wi-Fi** : la liste de gauche affiche alors « Raspberry Pi … (Wi-Fi) » et construire, supprimer ou ajouter un dossier s'écrit **directement** sur le Pi (il n'y a plus de bouton « Envoyer » à part).

⚠️ **Ce mode Wi-Fi est une fonction alpha.** Il demande un démon **alpha 3.92 ou plus** : le toolkit **sonde** le Pi (route `/playlist-get`) et, si elle manque, affiche à la place du lecteur le message **« Fonction ALPHA — Pi trouvé : démon … ; les playlists par Wi-Fi demandent un démon ALPHA 3.92 ou plus »** (c'est ce que montre la capture avec un Pi en stable 4.19). Dans ce cas, utilisez la **carte `RBPIDMD`** insérée dans le PC.

Pour un **ESP32**, l'onglet Playlist travaille sur la **carte insérée** dans le PC ; il n'envoie pas par Wi-Fi. Pour quelques GIF seulement, la **page web du DMD → Médias** les envoie un par un (guide « Page Médias »).

### Les playlists saisonnières

![La fenêtre des playlists saisonnières](img/envoi-wifi/fr/envoi-wifi_saisonnieres.png)

Le bouton violet **Playlists saisonnières** ouvre la planification des périodes de l'année (fêtes ou dates libres). Les boutons du bas : **+ Ajouter une période**, **Enregistrer sur la carte microSD**, **Envoyer au DMD (Wi-Fi)**, **Lire depuis le DMD** (pour reprendre ce que le DMD a déjà) et **Fermer**. Les périodes sont prises en compte par le DMD à partir du **firmware 4.01**.

## 4 · Les thèmes Recalbox (page Thèmes)

L'onglet **Personnalisation → Thèmes** travaille avec l'appareil de la cible : avec un Pi, si celui-ci ne répond pas, la page affiche « *Le Raspberry Pi ne répond pas (?). Vérifiez qu'il est allumé et en Wi-Fi, puis cliquez sur Actualiser.* » ; avec un ESP32, elle lit la **carte microSD insérée** dans le PC et dit « *Aucune carte SD du DMD ESP32 détectée* » s'il n'y en a pas.

## 5 · Mettre à jour le firmware sans câble

Voir le guide « Mettre à jour le DMD par Wi-Fi ». En résumé : **Mode 14** (ESP32 seulement) ou bouton « Mettre à jour maintenant (Wi-Fi) » de la page web ; pour un Pi, le **Mode 17** installe ou met à jour son logiciel (par SSH). **Ne coupez jamais l'alimentation** pendant l'opération.

## 6 · Ça ne marche pas ?

### L'envoi ne trouve pas mon DMD
Vérifiez que le DMD est **allumé**, sur le **même réseau** que le PC, et que la **cible** du toolkit (ESP32 ou Pi) est la bonne. Si le toolkit ne le trouve pas tout seul, saisissez son adresse dans **Paramètres → Adresse du DMD** (guide « Les réglages du toolkit »). Voir aussi le guide « Page Wi-Fi ».

### Le bouton est grisé, ou un message parle de « Fonction ALPHA »
Votre DMD ne sait pas faire cette action avec sa version actuelle. Le toolkit **grise** la fonction et en donne la raison (version minimale, ou alpha). Mettez le DMD à jour (guide « Mettre à jour le DMD par Wi-Fi ») ou utilisez la carte microSD.

### L'envoi s'interrompt ou le DMD redémarre
Ne coupez pas l'alimentation. Une page web qui se bloque pendant un envoi peut venir d'un Wi-Fi faible : lancez le **Diagnostic** (guide « Page Diagnostic ») et regardez le signal et la perte de paquets.

### Mon Pi est en Ethernet
Rien à changer : le toolkit retrouve un Pi aussi bien en câble qu'en Wi-Fi.

→ Pour aller plus loin : guides « L'onglet Avancé », « Playlists », « Page Médias », « Image de secours et animations de démarrage ».
