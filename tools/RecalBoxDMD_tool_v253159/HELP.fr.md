# 🎮 Boîte à outils PC RecalBoxDMD — Aide

🇫🇷 **Français** · 🇬🇧 English (`HELP.md`) · 🇪🇸 Español (`HELP.es.md`) — la langue de cette page suit la langue choisie dans l'onglet **Paramètres**.

> Ceci est le **manuel d'utilisation de la boîte à outils PC** (l'application Windows que vous utilisez en ce moment). Pour le projet lui-même — firmware, page de configuration web, support Visual Pinball, matériel — voir la [page du projet sur GitHub](https://github.com/shan-aya/RecalBoxDMD) et sa [FAQ](https://github.com/shan-aya/RecalBoxDMD/blob/main/FAQ.fr.md).

---

## 📋 Sommaire

1. [Ce que fait la boîte à outils](#1-ce-que-fait-la-boîte-à-outils)
2. [Avant de commencer](#2-avant-de-commencer)
3. [La fenêtre en un coup d'œil](#3-la-fenêtre-en-un-coup-dœil)
4. [Première utilisation — la méthode simple (Mode 1)](#4-première-utilisation--la-méthode-simple-mode-1)
5. [Le Mode 1 en détail](#5-le-mode-1-en-détail)
6. [L'onglet Avancé — Modes 2 à 23](#6-longlet-avancé--modes-2-à-23)
7. [L'onglet Playlist](#7-longlet-playlist)
8. [Les onglets Paramètres, Logs et Aide](#8-les-onglets-paramètres-logs-et-aide)
9. [Scripts Recalbox (Mode 9)](#9-scripts-recalbox-mode-9)
10. [Après la copie — premier démarrage du DMD](#10-après-la-copie--premier-démarrage-du-dmd)
11. [Dépannage](#11-dépannage)

---

## 1. Ce que fait la boîte à outils

Le DMD est un panneau LED 128 × 32 piloté par un ESP32. Il lit ses images sur une carte microSD, dans un format compact qui ne demande aucun décodage sur le panneau. La boîte à outils **construit cette carte SD pour vous** :

- elle lit les fichiers `gamelist.xml` de votre Recalbox et récupère l'image **marquee / logo** de chaque jeu (celle que vous avez scrapée) ;
- elle convertit tout au format du panneau (`.raw565` pour les images fixes, `.raw565pack` + `.meta` pour les GIFs) et construit les deux fichiers d'index du firmware (`games_cache.bin`, `systems_cache.dat`) ;
- elle télécharge les images par défaut (logos des systèmes, genres, image de secours) et, si vous le souhaitez, le pack gratuit d'environ 600 GIFs pour les playlists de veille ;
- elle peut régler le WiFi du DMD, installer les **scripts Recalbox** qui relient le jeu que vous lancez au panneau, et tout copier sur la carte SD.

Vous n'avez **pas** besoin de connaître les formats de fichiers : le **Mode 1** automatique fait tout et vous pose quelques questions en chemin.

---

## 2. Avant de commencer

- **Windows 10 ou 11.** La boîte à outils existe en version portable ou installée ; les deux fonctionnent pareil.
- **Une carte microSD d'au moins 8 Go, formatée en FAT32** (la boîte à outils vérifie les deux et refuse le reste).
- **Votre dossier de ROMs Recalbox**, accessible depuis ce PC — un partage réseau (`\\RECALBOX\share\roms`, ou votre NAS) ou une copie sur un disque. Les systèmes doivent avoir été **scrapés** pour que chaque jeu ait une image marquee/logo (voir [Scraping](#scraping--récupérer-les-images-marquee)).
- **Votre Recalbox allumée et sur le même réseau** si vous voulez que la boîte à outils installe les scripts à votre place (sinon vous pouvez les copier à la main, voir le [Mode 9](#9-scripts-recalbox-mode-9)).
- **Le nom et le mot de passe de votre WiFi** — un réseau **2,4 GHz** ; l'ESP32 ne sait pas utiliser le 5 GHz.

### Scraping — récupérer les images marquee

La boîte à outils lit l'image déclarée dans chaque `gamelist.xml`. L'endroit où Recalbox la range dépend de votre version — choisissez le profil correspondant dans **Version Recalbox** (onglet Main ou Paramètres), et utilisez le bouton **Comment scraper ?** pour voir les captures exactes du menu :

| Profil | Réglage du scraper Recalbox | Dossier / balise lus |
|---|---|---|
| **11.x-10.1** (recommandé, Recalbox **10.1 et plus**) | champ **SÉLECTIONNEZ LE TYPE DE LOGO** = **CLEAR** | `media/wheels/`, balise `<logo>` |
| **9.x** (et Recalbox 10.0.x) | type de vignette = **MARQUEE** | `media/thumbnails/`, balise `<thumbnail>` |
| **legacy** | type d'image = **LOGO DÉTOURÉ** (Clear Logo) ou **MARQUEE** | `media/images/`, balise `<image>` |

Le bouton **Nettoyer les dossiers avant scrape** supprime les images déjà scrapées des systèmes sélectionnés (uniquement ces images — jamais les ROMs ni les `gamelist.xml`), utile avant de re-scraper avec un autre réglage. Il demande confirmation.

---

## 3. La fenêtre en un coup d'œil

La fenêtre comporte **huit onglets** :

| Onglet | À quoi il sert |
|---|---|
| **Installation** | Le **Mode 1** guidé : une page d'accueil (avec ou sans Recalbox, DMD ESP32 ou Raspberry Pi, ce qu'il faut avoir sous la main), puis le **guide** pas à pas. Le formulaire d'origine (dossier de ROMs, systèmes, version Recalbox) reste dessous. |
| **Playlist** | Construire vos propres playlists de veille à partir des GIFs de la carte SD ou de dossiers de GIFs de votre PC. |
| **Personnalisation** | La page **Thèmes** : les logos des thèmes de votre Recalbox sur le DMD (voir le chapitre 6). |
| **Avancé** | Les modes 2 à 23 séparément, regroupés par thème (téléchargements GitHub, gamelist, outils d'images, caches, scripts, thèmes Recalbox). |
| **Logs** | Toute la sortie texte de ce que fait la boîte à outils, avec un filtre de niveau. |
| **Paramètres** | Langue (français / anglais / espagnol), thème de couleurs, profil de version Recalbox, seuil flag L (systèmes lents). |
| **Aide** | Cette page. |
| **Diagnostic** | Mesure la qualité de la liaison Wi-Fi avec le DMD (ESP32 ou Raspberry Pi), **teste les vraies pages web du DMD**, moniteur série USB et rapport à envoyer en cas de problème (voir le chapitre 8). |

<!--ALPHA-->
> **Version ALPHA** : l'onglet **Personnalisation** ajoute deux pages, **Remplacement de logo** et **Gestion des GIFs des jeux** (voir le chapitre 7), et l'onglet **Diagnostic** ajoute le bouton **Remplir les tests de l'ALPHA** (voir le chapitre 8).
<!--/ALPHA-->

En bas, le panneau **Progression** montre l'étape en cours avec quatre boutons : **Pause / Reprise**, **Passe** (saute l'étape en cours) et **Stop**. Le numéro dans la barre de titre est le **numéro de build** de votre boîte à outils — indiquez-le quand vous demandez de l'aide.

Un dossier de travail temporaire (`sd_card`) sert à tout préparer avant la copie sur la carte SD. Quand vous quittez, la boîte à outils propose de le supprimer (cochez *Conserver le dossier temporaire* pour le garder).

### La cible : DMD ESP32 ou Raspberry Pi

Une **pastille colorée**, à droite de la rangée d'onglets, indique l'appareil visé : **ambre = DMD ESP32** (carte SD), **vert = Raspberry Pi**.

- Sur l'onglet **Main**, elle affiche **Dossier de travail (sans carte)** en gris : c'est seulement un affichage. Le **Mode 1** vous demande l'appareil dans une fenêtre d'alerte quand vous appuyez sur DÉMARRER (une fois le dossier ROMs choisi).
- Ailleurs, la pastille propose ESP32 et Raspberry Pi. Au lancement, elle est **présélectionnée** : une carte insérée dans le PC a la priorité (`RECALBOXDMD` → ESP32, `RBPIDMD` → Pi), sinon un Pi joignable sur le réseau, sinon la dernière cible. Vous pouvez la changer à tout moment : Pi alors qu'une carte de l'ESP32 est insérée → confirmation ; ESP32 sans carte → alerte.
- La cible règle le texte de l'aide des modes, le titre du panneau de copie et la source par défaut des pages Personnalisation et GIFs, et **grise** ce qui ne concerne pas l'appareil (modes 16 et 17 pour le Pi, mode 14 pour l'ESP32 : survolez-les pour savoir pourquoi).
- Au DÉMARRER des modes 2, 3, 11, 18 et 20, la boîte à outils vérifie que la cible colle à ce qui est branché (carte de l'autre appareil insérée, ou Pi injoignable) et propose de corriger.

---

## 4. Première utilisation — la méthode simple (Mode 1)

**DMD ESP32 : le firmware d'abord.** L'installation commence par le **firmware** : branchez le DMD au PC avec un câble USB **de données**, puis **Installer le firmware** (ou **Passer** s'il est déjà installé). La première fois, la boîte à outils télécharge l'outil de flash officiel d'Espressif (environ 61 Mo). Ensuite **le câble USB ne sert plus** : débranchez le DMD, retirez sa carte microSD et mettez-la dans le PC. Les images, les réglages et les GIF passent uniquement par cette carte. Les mises à jour suivantes se font par Wi-Fi (Mode 14) ; le câble ne ressert que pour un firmware trop ancien ou un DMD qui ne démarre plus. Le Raspberry Pi n'est pas concerné.

1. Ouvrez l'onglet **Installation**. La page d'accueil vous pose deux questions :
   - **Votre situation** — deux cartes : **Avec une Recalbox** (le DMD affiche aussi les logos et les infos de votre Recalbox) ou **Sans Recalbox** (GIF, horloge et widgets, de façon autonome) ;
   - **Votre appareil** — **DMD ESP32** (une carte microSD que vous glisserez dans le DMD) ou **Raspberry Pi** (une carte préparée pour le Pi). C'est le seul aiguillage : la pastille de cible suit votre choix.
2. La page montre ce que fait l'installation (étapes et durées, environ 10 minutes au total) et **vérifie toute seule, en arrière-plan**, ce qu'il faut avoir sous la main : Recalbox trouvée sur le réseau, carte microSD du DMD ou du Pi détectée dans ce PC. **Vérifier à nouveau** relance ces contrôles ; rien n'est obligatoire (*Vous pouvez commencer quand même : le guide vous aidera*). **Détails techniques** donne la version détaillée.
3. **Commencer l'installation** ouvre le **guide** : une carte pose les questions une à une (*Question i sur n*), puis le même panneau déroule l'installation étape par étape (coches, durée écoulée et restante, tâches en parallèle). Le journal technique est derrière **Voir le détail technique**. Si les ROMs sont sur un NAS qui demande un identifiant, une boîte **Identifiants NAS** apparaît : saisissez l'utilisateur et le mot de passe.
4. À la fin, l'écran **Terminé** résume ce qui a été fait et répond à **Et maintenant ?** : pour un DMD ESP32, **Copier sur la carte microSD** (en remplaçant ou en gardant les fichiers déjà présents) se fait directement dans ce panneau, puis mettez la carte dans le DMD et allumez-le (voir [Premier démarrage](#10-après-la-copie--premier-démarrage-du-dmd)) ; pour un Raspberry Pi, la carte est déjà écrite : insérez-la dans le Pi et branchez-le (il finit de s'installer seul en 3 à 4 minutes).

---

## 5. Le Mode 1 en détail

### Les questions posées par le guide

Le guide pose d'abord les questions de base : **Vos jeux** (le dossier de ROMs), **Systèmes à traiter** (cliquez pour choisir, ou **Tout sélectionner** ; sans sélection, le guide vous le dit), **Version de la Recalbox** (profil de scraping, voir [Scraping](#scraping--récupérer-les-images-marquee)), **Votre appareil** et **Langue de la description**. Avec l'option **Sans Recalbox**, ces questions disparaissent. Viennent ensuite, dans cet ordre :

1. **WiFi du DMD (facultatif)** — choisissez le réseau **2,4 GHz**, saisissez le mot de passe et appuyez sur **Vérifier** : le PC se connecte brièvement à ce réseau pour prouver que le mot de passe est bon. *Ignorer (configurer plus tard)* est possible : le DMD proposera alors son propre point d'accès au premier démarrage.
   - **Définir aussi une IP fixe pour le DMD (avancé)** — uniquement si votre box/routeur ne donne *pas* déjà une adresse fixe au DMD. Utilisez **une seule** des deux méthodes (une réservation sur le routeur, **ou** cette IP fixe), jamais les deux. Les champs sont pré-remplis d'après le réseau de votre PC, à titre indicatif : vérifiez-les.
2. **Recalbox** — la boîte à outils cherche votre Recalbox sur le réseau et affiche son **adresse IP** pour confirmation (important si plusieurs Recalbox sont allumées). *Non* / rien trouvé → saisissez son IP ou son nom à la main ; si elle est injoignable, vous pouvez **ressaisir l'IP** ou choisir **Mode 9 plus tard**.
   - **Plusieurs Recalbox (facultatif)** — une fois la Recalbox confirmée (ou saisie à la main), une seconde fenêtre propose d'**ajouter d'autres Recalbox** : saisissez leurs adresses IP **séparées par des virgules** (4 au maximum au total), ou laissez vide s'il n'y en a pas. Le DMD **bascule seul** sur celle qui est allumée quand l'active s'éteint ; les scripts sont installés sur chacune et la liste est écrite dans le `config.ini` du DMD (`recalbox_ips`). Dans la saisie manuelle, vous pouvez aussi mettre plusieurs adresses d'un coup.
3. **Image de secours** — l'image affichée sur le panneau quand un jeu n'en a pas. Oui → choisissez une des propositions ou importez la vôtre (elle est redimensionnée automatiquement). Non → garde l'actuelle.
4. **Images système** — plus rien à choisir : les versions anglaise, française et espagnole sont toutes installées, et le DMD affiche celle de la langue de votre Recalbox (même si vous la changez plus tard).
5. **Thèmes Recalbox** — *Activer le suivi des thèmes Recalbox ?* Non : aucun thème n'est installé et l'option est désactivée dans le DMD. Oui : la boîte à outils liste les thèmes installés sur votre Recalbox, les compare à ceux de GitHub et les présente avec des cases à cocher (ceux de votre Recalbox sont pré-cochés) — **seuls les thèmes cochés sont copiés**. Un thème déjà **à jour sur la carte SD** n'est pas coché. Si la Recalbox est injoignable, vous obtenez la liste de tous les thèmes disponibles, sans rien de coché ; les thèmes de votre Recalbox que GitHub ne propose pas se convertissent ensuite avec le [Mode 12](#6-longlet-avancé--modes-2-à-23).
6. **Carte SD** — choisissez le lecteur (**Actualiser** s'il n'apparaît pas). FAT32 et 8 Go minimum.
7. **Thèmes de citations** — *Installer maintenant les thèmes de citations du DMD ?* Une fenêtre présente un aperçu de chaque thème (citations célèbres, biscuit chinois, blagues, devinettes, quiz). Oui → une fenêtre s'ouvre (thèmes officiels **et** thèmes proposés par la communauté du Discord, avec leur nombre d'entrées et leur auteur) sur la carte SD que vous venez de choisir (voir plus bas) ; Non → rien n'est installé et vous pourrez lancer le Mode 15 plus tard.
8. **Pack de GIFs gratuit** — télécharge les ~600 GIFs (arcade, consoles, ordinateurs, flipper, Halloween, Noël, …) depuis GitHub pour les playlists de veille. Le téléchargement démarre tout de suite en arrière-plan.
9. **GIFs personnalisés** — *Oui* vous emmène dans l'onglet **Playlist** en mode temporaire : **Ajouter un dossier PC…**, **Copier la sélection**, éventuellement **Construire la playlist**, puis appuyez sur le bouton orange clignotant **Continuer** pour reprendre.
10. **Playlists** — le guide propose de construire une playlist avec vos dossiers de GIF ; son nom reprend celui du dossier coché.

### Ce que fait ensuite le pipeline automatique

1. **Prépare** le dossier de travail et écrit la langue et l'indicateur de « premier démarrage » dans le `config.ini` du DMD.
2. **Installe les scripts Recalbox** (voir [Mode 9](#9-scripts-recalbox-mode-9)) — d'abord une copie locale dans `recalbox_userscripts`, puis sur la Recalbox elle-même si elle a été confirmée. L'IP de la Recalbox est écrite dans le `config.ini` pour que la page web du DMD soit pré-remplie. Il copie ensuite les fichiers de hi-score (voir [Mode 9](#9-scripts-recalbox-mode-9)).
3. **Extrait** l'image marquee de chaque jeu depuis les `gamelist.xml` (la liste des images manquantes est enregistrée dans `images_manquantes.txt`).
4. **Convertit** au format brut 128 × 32, puis supprime les `.png`/`.gif` d'origine qui ont été convertis.
5. **Construit `games_cache.bin`**, télécharge les images **`_defaults`** (dans les trois langues, plus l'image de secours), les **logos de thèmes** cochés, le **pack de GIFs** et les **playlists** (une playlist par défaut plus `ALL.txt`), puis construit **`systems_cache.dat`**. Il copie aussi les **animations de démarrage** (celle par défaut Shan_ayA et les cinq de fête — Halloween, Noël, Nouvel An, Saint-Valentin, Pâques — dans `gifs/_boot/`) : le DMD joue celle qui correspond à la date, et un DMD relié au WiFi les télécharge de toute façon lui-même.
6. **Copie sur la carte SD.** Si des fichiers existent déjà, on vous demande de les *écraser* ou de les *ignorer* ; une copie interrompue peut être **reprise** la fois suivante.

Selon la taille de votre collection, cela va de quelques minutes à un long moment (un set MAME de 30 000 jeux est le cas lent). Vous pouvez **mettre en pause**, **passer** une étape ou **arrêter** à tout moment.

---

## 6. L'onglet Avancé — Modes 2 à 23

La colonne de gauche regroupe les modes en six catégories dépliables ; le centre montre les options du mode choisi ; **Détails du mode selectionné** l'explique. Servez-vous-en pour refaire une seule partie du travail.

| Catégorie | Mode | Ce qu'il fait |
|---|---|---|
| **DOWNLOAD FROM GITHUB** | **2 — `_defaults`** | Extrait les marquees *et* télécharge les images par défaut (`systems/_defaults`) depuis GitHub. Demande s'il faut écraser les fichiers existants. |
| | **15 — Thèmes de citations** | Télécharge les thèmes de citations prêts à l'emploi (citations célèbres, biscuit chinois, blagues, devinettes, quiz rétrogaming ; français, anglais, espagnol) directement sur la carte SD du DMD (voir plus bas). Les thèmes **proposés par la communauté du Discord** (validés par l'équipe, publiés sur GitHub) figurent dans la **même fenêtre**, sous les thèmes officiels, avec leur **nombre d'entrées** et leur **auteur**. Destination au choix : la carte SD, ou le DMD **par Wi-Fi** (Raspberry Pi ; ESP32 un thème à la fois, avec vérification). Le DMD lit 24 thèmes par langue au plus. |
| | **11 — Pack 600 GIFs** | Télécharge le pack de GIFs gratuit dans `gifs/`. |
| | **20 — Logos réels (consoles)** | Télécharge uniquement le dossier des logos réels des consoles depuis GitHub dans le dossier de travail (copie vers la carte SD ensuite). Avec un Raspberry Pi joignable (démon 3.74 ou plus), les logos lui sont envoyés par Wi-Fi : rien à copier. |
| **GAMELIST.XML** | **3 — Extraction** | Extrait seulement les images marquee depuis les `gamelist.xml` (choix du dossier de ROMs et des systèmes). |
| | **8 — Images manquantes** | Vérifie quels jeux n'ont **aucune** image et écrit un rapport (`mode8_report_*.txt`) ; un second bouton compare ce rapport au dossier de travail et à la carte SD (`mode8_final_report_*.csv/.txt`). |
| | **18 — Cartes texte seules** | Régénère **uniquement** les cartes texte (nom du jeu) des jeux sans image — la liste du Mode 8 plus les jeux dont la balise logo est vide — directement en `.raw565` dans le dossier de sortie. Les cartes déjà présentes sont remplacées, les non-jeux exclus, rien d'autre n'est touché. **Couleurs du thème (ALPHA)** : les cartes sont écrites aux couleurs Recalbox de chaque système ; avec un DMD en firmware 4.40 ou plus (Raspberry Pi 4.06 ou plus) elles prennent les couleurs du thème Recalbox actif. Les cartes déjà présentes ne changent qu'après régénération (recopiez-les en **écrasant** les fichiers de la carte). Les couleurs des thèmes déjà installés sur le DMD sont écrites au passage : à la copie vers la carte, sur la carte insérée dans le PC, ou par Wi-Fi sur un Raspberry Pi. |
| **IMAGES TOOLS** | **4 — PNG/GIF → raw565** | Convertit les PNG (→ `.raw565`) et GIF (→ `.raw565pack` + `.meta`) d'un dossier de votre choix. |
| | **5 — 128×32** | Redimensionne/convertit seulement les images en 128 × 32. |
| | **10 — Image de secours** | Choisit (ou réinitialise) l'image affichée quand rien d'autre ne correspond. |
| **CACHES** | **6 — `games_cache.bin`** | Reconstruit l'index des jeux depuis le dossier `systems`. |
| | **7 — `systems_cache.dat`** | Reconstruit l'index des systèmes (demande le dossier `systems` qui contient `_defaults`). |
| **SCRIPTS RECALBOX** | **9 — Installer les scripts** | Installe / met à jour les scripts Recalbox (voir plus bas). |

Chaque mode a son propre bouton **Choisir le dossier …** et son propre bouton **DÉMARRER**. Les modes 3, 4, 5, 6 et 7 travaillent sur le dossier de travail courant sauf si vous les dirigez ailleurs.

**Thèmes Recalbox (page Thèmes).** Le DMD peut afficher les logos système du thème que vous utilisez dans Recalbox (firmware 2.33 ou plus récent). La page **Thèmes** de l\'onglet *Personnalisation* : elle compare GitHub, les thèmes installés sur votre Recalbox et le contenu de la **carte SD du DMD** (la référence), signale les thèmes plus anciens que GitHub ou jamais convertis, et permet de les mettre à jour (**Mettre à jour les périmés**) ou de convertir ceux que GitHub ne propose pas (**Convertir la sélection**). Un thème déjà à jour sur la carte SD n'est jamais retéléchargé ni réécrit. **Pour mettre un thème à jour, la boîte à outils télécharge les logos tout prêts du paquet GitHub** quand il a la même version que le thème installé sur votre Recalbox (quelques secondes) ; elle **convertit depuis votre Recalbox** seulement si la version diffère, si le thème n'est pas dans le paquet ou si ses logos ont été modifiés (votre Recalbox reste la référence). Une barre de progression montre l'avancement, et chaque thème passe à *À jour* dans la liste dès qu'il est terminé. Chaque thème est d'abord **préparé dans le dossier de travail de la boîte à outils, puis copié sur la carte SD** : si la copie est interrompue (carte retirée, erreur d'écriture, plantage), rien n'est perdu — le bouton **Copier vers la SD (n)**, grisé quand rien n'attend, reprend là où elle s'est arrêtée, et la carte n'affiche jamais un thème à moitié écrit comme à jour. La colonne *Langues | zones* liste toutes les langues et zones proposées par le thème (base anglais / US comprise). **Les thèmes propres à Recalbox** (le thème par défaut **recalbox-next**, ainsi que **recalbox-240p**) sont aussi dans le paquet GitHub, et le Mode 1 et la page Thèmes les listent (« thème fourni avec Recalbox ») ; quand le paquet ne peut pas servir, ils sont téléchargés depuis GitLab et convertis sur votre PC pour votre usage personnel (leur licence interdit de redistribuer les logos convertis). Si vous n'avez jamais changé de thème dans Recalbox, le thème par défaut est pré-coché. **Langue et région sont automatiques** : chaque thème est installé avec toutes ses variantes (langues des textes, régions des consoles) et le DMD prend celles de votre Recalbox (réglage *Langue* et réglage *Région* du thème) — changez-les dans la Recalbox et le DMD suit en quelques secondes, sans rien réinstaller. Cela demande le firmware 2.38 et le script Recalbox `dmd_udp_resync` v8 (Mode 9). Les logos sont réduits comme le fait Recalbox 11 pour son propre DMD (aire exacte : lettres non déformées, niveaux de gris conservés) ; la boîte à outils fournit aussi les logos *recalboxtv*, *online* et *wheel* de la Recalbox 11.0-patron-1.1.

**Mise à jour du firmware par Wi-Fi (Mode 14).** À partir du firmware 2.44, le DMD se met à jour tout seul depuis GitHub : le **Mode 14** (catégorie « FIRMWARE DU DMD ») cherche le DMD sur le réseau, compare sa version à la dernière publiée et, sur « Mettre à jour maintenant », lui demande de télécharger la nouvelle version (environ 2 minutes ; l'écran s'éteint un moment et le DMD redémarre plusieurs fois, sans couper l'alimentation). Le DMD vérifie la taille et l'empreinte SHA-256 du fichier avant de l'installer, et revient seul à l'ancienne version si la nouvelle ne démarre pas. La même mise à jour est proposée par le bouton « Mettre à jour maintenant (Wi-Fi) » de la page web du DMD. **Une seule réinstallation par USB (Web Installer) est nécessaire pour passer à la 2.44**, car elle change la répartition de la mémoire du DMD ; ensuite plus de câble. Après une mise à jour du firmware, faites aussi un Mode 9 si de nouveaux scripts Recalbox sont annoncés.

**Mettre à jour mon installation (onglet Installation).** Le cadre sous le bouton vert complète une carte SD, un dossier ou un Raspberry Pi **déjà installé**, sans rien effacer : choisissez les consoles, puis *uniquement les manquants* ou *tout remplacer*. Une simulation montre ce qui sera copié. Vous pouvez donner **plusieurs dossiers de ROMs** ; si un jeu existe dans plusieurs, l'image du **premier dossier de la liste** est gardée. Le Mode 1 pose la même question.

**Une console à la fois (Modes 22 et 23, catégorie « CACHES »).** Le **Mode 22** ajoute, met à jour ou retire une console sans refaire toute la carte : les fichiers `systems_cache.dat` et `games_cache.bin` sont mis à jour, jamais recréés de zéro. Le **Mode 23** vérifie et nettoie ces fichiers. Les anciens caches sont gardés en `.bak`.

**Recalbox 10 et 11 sur le même DMD.** Le thème par défaut de Recalbox n'a pas les mêmes logos en version 10 et en version 11 (*Favoris*, par exemple). La boîte à outils installe les deux, dans `recalbox-next` et `recalbox-next__rb10`, et le DMD choisit selon la Recalbox active. Il faut un firmware **4.51** (stable) ou **4.59** (alpha), ou un démon Raspberry Pi **4.23** (stable) ou **4.24** (alpha), et des scripts Recalbox à jour (**Mode 9**).

**Animations de démarrage (Mode 19).** Le DMD joue une animation de démarrage (logo Shan_ayA) et sa version de fête autour d'Halloween, Noël, Nouvel An, Saint-Valentin et Pâques. Le **Mode 19** (catégorie « FIRMWARE DU DMD ») cherche le DMD sur le réseau (ESP32 en firmware 3.62 ou plus, ou Raspberry Pi), télécharge depuis GitHub l'animation par défaut et les cinq de fête, les envoie par Wi-Fi et vérifie chaque fichier (taille et empreinte) ; ceux que le DMD possède déjà ne sont pas renvoyés. Le bouton « Redémarrer le DMD » permet de la voir tout de suite. Les animations de fête demandent un firmware ESP32 3.67 ou plus (Raspberry Pi 3.62 ou plus). Le Mode 1 les copie aussi sur une carte SD d'ESP32 ; un Raspberry Pi les reçoit avec la mise à jour de son logiciel.

**DMD sur Raspberry Pi (Modes 16 et 17).** Le DMD existe aussi sur un Raspberry Pi 3B avec deux dalles P5 (mêmes scripts Recalbox, même contenu de carte SD). Le **Mode 16** (catégorie « RASPBERRY PI ») remplace Raspberry Pi Imager : il télécharge Raspberry Pi OS Lite 32 bits (Bookworm) et vérifie son empreinte SHA-256, l'écrit sur la carte que vous choisissez, y met votre Wi-Fi, votre utilisateur et SSH, et y dépose le logiciel du DMD avec un `config.ini` en *premier démarrage*. Windows demande une autorisation administrateur (le disque est écrit en accès direct) ; seuls les supports amovibles USB / SD de 7 à 260 Go sont proposés, le contenu de la carte est effacé après confirmation, puis relu et vérifié. Insérez ensuite la carte dans le Pi, alimentez-le, attendez 2 à 3 minutes, puis lancez le **Mode 17** : il trouve le Pi sur le réseau (nom `rbpidmd.local`, sinon balayage), installe ou met à jour le logiciel (service démarré au boot) et copie le contenu de la carte SD du DMD (copie incrémentale ; la configuration du Pi n'est jamais écrasée). Au premier démarrage, le DMD affiche *Page de configuration* et son adresse ; il y reste jusqu'à une sauvegarde conforme. Sans Wi-Fi valide, le Pi ouvre le réseau **RecalBox-DMD-Config** (adresse 192.168.4.1) pour le configurer depuis un téléphone ; le même mode de secours se lance avec la commande `wifi_recovery` des scripts Recalbox ou le bouton physique. Les mots de passe ne sont jamais enregistrés par la boîte à outils. Le logiciel du DMD pour le Pi est **téléchargé depuis GitHub** (dernière version publiée, empreinte SHA-256 vérifiée) à l'ouverture des fenêtres Pi ; sans réseau, la copie déjà présente sur le PC est utilisée. **Noms de fichiers accentués** : sur un Pi dont la partition média est montée en mode ASCII, le **Mode 17** la passe tout seul en UTF-8 et l'indique dans son journal (le DMD s'éteint une dizaine de secondes, `/etc/fstab` est sauvegardé, rien n'est modifié ni supprimé), pour que les logos dont le nom contient un accent ou un espace insécable soient retrouvés. Pour un Pi, le **Mode 1** enchaîne tout (carte vierge → carte prête à insérer) ; sur une carte déjà utilisée, il écrit la table de partitions en dernier, pour que Windows ne monte pas la carte pendant l'écriture.

**Thèmes de citations (Mode 15).** Le widget *Citations* lit ses thèmes sur la carte SD (`widgets/quotes/<langue>/`). Le **Mode 15** télécharge depuis GitHub 15 thèmes prêts à l'emploi de 50 entrées — citations célèbres, biscuit chinois, blagues, devinettes et quiz rétrogaming, chacun en français, anglais et espagnol. La fenêtre les liste par langue avec leur état sur la carte SD : *à installer*, *à jour*, *mise à jour disponible* ou *modifié par vous* (jamais pré-coché). Cochez ceux que vous voulez puis **Installer la sélection** : chaque fichier est vérifié avant d'être écrit, un fichier que vous avez modifié est d'abord copié dans `widgets/quotes/_backup/<date>/`, et rien n'est jamais supprimé — vos propres thèmes ne sont pas touchés. Le DMD utilise les nouveaux thèmes tout de suite, sans redémarrage. La boîte à outils vous prévient aussi, une seule fois au lancement, quand une nouvelle révision du paquet est publiée. À la fin, une fenêtre résume ce qui a été copié (thèmes, dossier de la carte SD, échecs, sauvegardes). **Survolez** les Modes 2, 11, 13 et 15 du menu *Download from GitHub* pour voir un **aperçu** (logos de systèmes, images de GIFs du pack, logo Super Nintendo de chaque thème, thèmes de citations).

**Avis de compatibilité et de mise à jour.** La boîte à outils n'ouvre plus de fenêtre au lancement : une **pastille ⚠ n** apparaît dans le bandeau de cible seulement quand quelque chose ne correspond vraiment pas, et un clic ouvre le détail. Avec plusieurs DMD ou plusieurs Recalbox, chaque avis nomme le DMD (ESP32 / Pi, IP) et la Recalbox concernés, et chaque problème est suivi de sa propre ligne **→ Solution** et de son bouton. Les contrôles couvrent un toolkit, un firmware, un démon Pi, des scripts Recalbox ou des thèmes de citations plus récents, un DMD dont le canal (stable / alpha) ne correspond pas à sa Recalbox (la compatibilité suit la version majeure de la Recalbox : 10 = ligne stable, 11 = ligne alpha) et des scripts en retard. Chaque avis comporte un lien **Notes de version** qui ouvre sa propre entrée du changelog sur GitHub ; en le survolant, une bulle l'affiche. Les pages web du DMD affichent les mêmes liens. **Les fonctions que votre DMD ne sait pas faire** sont grisées avec la raison et la mention **[ALPHA]** : cliquez sur le bouton pour savoir pourquoi.

**Seuil flag L (systèmes lents)** (onglet Paramètres) : les systèmes qui ont plus de fichiers convertis que ce nombre sont marqués *lents* ; le panneau affiche alors une image par défaut pendant que la vraie se charge. Augmentez-le si votre carte SD est rapide, baissez-le si elle est lente.

---

## 7. L'onglet Playlist

Une **playlist** est la liste des GIFs que le DMD joue quand rien ne se passe sur la Recalbox (veille / mode attraction).

- **Carte SD** — choisissez le lecteur (🔄 *Actualiser*). L'onglet montre les dossiers `gifs/` et leurs fichiers.
- **Cochez un dossier entier** pour prendre tous ses GIFs, ou **cliquez sur son nom** pour cocher les fichiers un par un (survol d'un fichier = aperçu animé). Une ligne **orange** indique une sélection partielle ; le dossier affiché est souligné.
- **Ajouter un dossier PC…** importe un ou plusieurs dossiers de GIFs de votre ordinateur (plusieurs à la fois possible). Décochez les fichiers dont vous ne voulez pas, puis **Copier la sélection**.
- **Écriture automatique** — en cible **ESP32** ou **Raspberry Pi**, l'onglet agit directement : construire, supprimer, ajouter un dossier PC… s'écrivent tout de suite sur la carte choisie. Pour le Pi, une **carte `RBPIDMD` insérée** dans le PC est utilisée en priorité ; sinon, si le Pi répond sur le réseau, l'onglet travaille **par Wi-Fi** (la liste affiche « Raspberry Pi … (Wi-Fi) » ; démon **3.92 ou plus**). Par Wi-Fi, les noms envoyés sont convertis en ASCII (é devient e). Le dossier technique `_boot` (animations de démarrage) est masqué.
- **Supprimer** retire les dossiers/fichiers cochés (définitif, avec confirmation ; les playlists qui les utilisaient sont mises à jour).
- **Nom de la playlist** + **Construire la playlist** enregistre votre sélection sous ce nom (existant ou nouveau).
- **Régénérer le cache playlist** (bouton orange) reconstruit `cache_master_gifs.dat`, un récapitulatif de tous les GIFs de la carte (usage interne). Inutile pour un Raspberry Pi, qui relit ses dossiers directement : le bouton est alors grisé.

C'est dans la page web du DMD (page Playlist) que l'on choisit **quelle** playlist est active.

---

### Personnalisation

L'onglet **Personnalisation** contient la page **Thèmes** (logos des thèmes de votre Recalbox : voir *Thèmes Recalbox* au chapitre 6).

<!--ALPHA-->
### Personnalisation — Gestion des GIFs des jeux

L'onglet **Personnalisation** contient, dans cette version ALPHA, deux pages de plus que **Thèmes** : **Remplacement de logo** et **Gestion des GIFs des jeux**. La seconde choisit les GIFs que le DMD joue pendant une partie (et en veille démo) pour **le jeu en cours** : choisissez la **source** (carte SD du DMD ou Raspberry Pi en Wi-Fi), un système (ou **Tous**), puis un jeu. La zone à cases à cocher montre les GIFs du jeu : ceux déjà copiés dans le dossier **/gifs_jeux** (cochés), ceux de la carte / du Pi, puis les candidats approximatifs.

- **Remplacement de logo** — la liste des jeux accepte la **sélection multiple** (Ctrl ou Maj + clic) : **Carte texte** et **Annuler (N)** s'appliquent alors à tout le groupe. L'onglet s'ouvre sur **Tous les systèmes**. Menu **Outils** : **Remettre en état mes logos** (réécrit vos personnalisations sur la carte, ou les renvoie au Pi par Wi-Fi ; si la carte et le PC n'en ont plus aucune, propose votre dernière sauvegarde), **Sauvegarder toutes mes personnalisations (zip)** et **Restaurer depuis une sauvegarde (zip)**.
  Pour importer un **dossier d'images** (un système à la fois, pas « Tous les systèmes »), chaque image doit porter le nom de la ROM ou du jeu ; les fichiers de wheels terminés par une empreinte (`Nom_de_la_rom_e5e457eebf83da.png`) sont aussi reconnus, même sans parenthèses ni virgules. Les fichiers restés sans jeu sont ensuite proposés à l'association à la main, avec des propositions et une recherche limitée au système choisi.

- **Importer un GIF** : prend une image ou un GIF de votre PC, le convertit en 128×32 (aperçu LED en boucle) et le range dans le dossier pour ce jeu.
- **Ajout auto** : copie d'un coup tous les GIFs dont le nom correspond **sûrement** au titre d'un jeu. **Exclusions** : GIFs à ne jamais jouer pour un jeu. **Tout supprimer** : vide le dossier (retour au mode auto).
- **Copier / Retirer / Renommer / Exclure** agissent sur les GIFs cochés. Les originaux de /gifs ne sont jamais modifiés.
- **Recréer l'instantané** : la liste des jeux vient de l'*instantané* du dernier Mode 1 (`custom/games.json` sur la carte ou sur le Pi). S'il est absent, le toolkit propose de le recréer **sans refaire de Mode 1** : il vous demande de choisir (ou confirmer) le **dossier ROMs** de la Recalbox, lit ses `gamelist.xml`, puis écrit l'instantané sur la carte SD ou l'envoie au Pi en Wi-Fi (démon Pi 4.01 ou plus ; avec un démon plus ancien, branchez la carte au PC et recréez-le là). Le même bouton force une recréation à tout moment. Les cartes texte marquées par un vrai Mode 1 ne peuvent pas être retrouvées ainsi.

**Trois modes de lecture sur le DMD**, selon le contenu de /gifs_jeux :

- **Auto** — pas de dossier, ou dossier sans GIF : le DMD cherche dans /gifs les GIFs dont le nom est **exactement** le titre du jeu.
- **Exclusif** — le dossier contient au moins un GIF (case décochée) : le DMD ne lit **que** le dossier ; un jeu absent du dossier n'a aucun GIF.
- **Mixte** — case **« Mode mixte »** cochée dans la configuration web du DMD (page *Affichage* > *GIFs du jeu*, avec son « ? ») : un jeu qui a des GIFs dans le dossier ne lit **que ceux-là** ; un jeu qui n'en a aucun dans le dossier retombe sur la recherche automatique dans /gifs.

Le réglage « mixte » est dans le DMD (ou le Pi), pas dans la boîte à outils : la page n'affiche que le contenu du dossier. Le bouton **? Aide** de la page rappelle ces trois modes.
<!--/ALPHA-->

## 8. Les onglets Paramètres, Logs et Aide

- **Paramètres** — *Langue* (Français / English / Español, s'applique à toute l'application), *Thème* (couleurs de la fenêtre), *Version Recalbox* (le profil de scraping, partagé avec l'onglet Main) et le *Seuil flag L (systèmes lents)*. Vos choix sont mémorisés.
- **Logs** — tout ce que la boîte à outils écrit pendant son travail. Le filtre **Niveau** affiche *Tout*, *Alertes+Erreurs* ou *Erreurs* seulement. En cas de problème, c'est le premier endroit à regarder, et ce qu'il faut copier pour signaler un souci.
- **Aide** — ce manuel. **Ouvrir dans le navigateur** l'affiche dans votre navigateur web.
- **Diagnostic** (dernier onglet) — mesure en continu la liaison avec le DMD : **signal**, **latence** et **perte de paquets** (trois cartes colorées selon la qualité), deux courbes avec leur historique coloré, les valeurs courantes et les statistiques. Il intègre aussi un **moniteur série USB** (l'ouverture du port ne redémarre pas la carte) et un bouton d'**export .zip** (rapport du PC, ports USB, informations du DMD sans mots de passe, journal série, mesures en CSV) à joindre à une demande de support. La mesure s'arrête quand vous quittez l'onglet.

  Le **rapport** (copie, page HTML ou export .zip) commence par une **analyse** (points d'attention) et ne se limite pas aux mesures Wi-Fi : au moment de sa création il **charge en entier les vraies pages web du DMD** (accueil, `cfg.js`, *basic*, *widgets*, réglages) et dit pour chacune si elle est complète ou **coupée en route** — le symptôme d'une page de configuration qui reste bleue ou vide. Il contrôle aussi le **paquet de pages** du DMD, compare le **ping de petits et de gros paquets** (un Wi-Fi qui perd les grosses trames coupe les pages alors que le ping ordinaire est bon), signale une IP attribuée par **DHCP** (elle peut changer à chaque redémarrage) et, si le moniteur série est ouvert, résume les lignes `[WEB]` du journal (blocages d'émission, pages abandonnées, plus gros bloc mémoire libre). Pendant ce test le DMD est brièvement mis en pause (*WEB DMD CONFIG*) puis remis en marche tout seul. Un journal pris par USB donne un signal plus fort qu'en usage normal : le câble rapproche le DMD du PC (souvent de la box).

  Le bloc **Discord** envoie une **Demande de support** : après un aperçu de ce qui part et un clic sur *Envoyer*, le bot crée votre post **public** dans le forum de support du serveur Discord du projet (votre message et vos versions) et vous en envoie le lien en message privé ; le rapport et le journal série (adresses IP, adresses MAC et nom du Wi-Fi retirés) sont lisibles par l'équipe de support seulement. Le code d'appairage est la commande `/dmdlink` du serveur ; rien ne part sans votre clic.

<!--ALPHA-->
### Ce que la version ALPHA ajoute

- **Repérage** : titre de fenêtre `*** ALPHA ***`, barre de titre rouge, « ALPHA » dans le numéro de build. La pré-release n'existe qu'en version **portable**.
- **Canal alpha** : les alertes (firmware, démon Pi, scripts Recalbox, boîte à outils) suivent le canal alpha. Si le DMD annonce un autre canal que cette boîte à outils, une alerte propose de télécharger la boîte à outils de son canal, et le **Mode 14** (mise à jour Wi-Fi) n'est coupé que dans ce cas. Les ressources du Mode 1 suivent le canal du DMD visé, et le profil de thèmes par défaut est celui de la Recalbox 11.
- **Personnalisation** : les pages **Remplacement de logo** et **Gestion des GIFs des jeux** (chapitre 7).
- **Diagnostic → Discord** : **Remplir les tests de l'ALPHA** ouvre le plan de tests du Discord, à remplir depuis la boîte à outils : le résultat part avec les versions détectées, et un test compte pour « prêt pour la stable » seulement quand il a été fait avec ces versions réelles.
<!--/ALPHA-->

---

## 9. Scripts Recalbox (Mode 9)

Le DMD n'affiche que ce que la Recalbox lui dit. Le lien est un ensemble de petits **scripts** que Recalbox exécute à ses évènements (jeu sélectionné, jeu lancé, jeu terminé, économiseur d'écran…). **Le Mode 1 les installe pour vous** ; le **Mode 9** les installe ou les **met à jour** à tout moment (faites-le après chaque mise à jour de la boîte à outils).

**Comment :** onglet *Avancé* → *SCRIPTS RECALBOX* → **Mode 9**, saisissez l'**IP ou le nom réseau** de la Recalbox, appuyez sur **Installer / Mettre à jour**. La boîte à outils copie les fichiers dans le dossier `share/userscripts` de la Recalbox — par le partage réseau, ou automatiquement en SSH si le partage est bloqué.

Le champ d'adresse accepte **plusieurs Recalbox séparées par des virgules** (par exemple `192.168.0.35, 192.168.0.49`) : les scripts sont installés sur **chacune** (une Recalbox éteinte est signalée sans bloquer les autres) et la proposition de redémarrage s'applique à toutes.

**Ce qui est installé**

- **Scripts d'évènements** (se lancent tout seuls) : le pont *marquee*, le script *hi-score / infos jeu / Challenge RB*, le script *RetroAchievements*, et `dmd_vpx_config`, qui règle les paramètres DMD de Visual Pinball **uniquement si** l'option **Mode Pinball (VPX)** est cochée sur la page web du DMD. Leurs fichiers d'aide vont dans `dmd_helpers/`.
- **Widgets Recalbox** (se lancent tout seuls) : `dmd_rbwidgets[watch](permanent).sh` et `dmd_helpers/dmd_rbwidgets.py` envoient toutes les 2 minutes au DMD un résumé du **challenge en cours**, des **récompenses à gagner** et de la **santé** de la Recalbox (température, alimentation, horloge, réseau, disque, mémoire) ; les trois widgets Recalbox de la page web *Widgets* du DMD les affichent. Tant que rien n'est arrivé, ces widgets sont simplement sautés.
- **Scripts manuels** (dans le menu Recalbox **Scripts utilisateur**) : *DMD Config Web*, *DMD Luminosité +10 % / −10 %*, *DMD Reboot* et *DMD WiFi Recovery*.
- **Fichiers de hi-score (`.hi`)** : le Mode 1 et le Mode 9 copient aussi environ 3000 fichiers de hi-score (FBNeo et MAME 0.278) dans le dossier `share/saves` de la Recalbox, pour que le DMD ait des scores à afficher pour des jeux auxquels vous n'avez pas encore joué. **Un `.hi` déjà présent sur votre Recalbox n'est jamais écrasé** — seuls les manquants sont ajoutés. Le journal se termine par une ligne du type *N .hi copiés, M déjà présents*. Les tables de hi-score (JSON) voyagent avec les scripts, dans `dmd_helpers/`.

**Plusieurs DMD sur une même Recalbox** (par exemple un ESP32 et un Raspberry Pi) : chaque DMD qui s'annonce à la Recalbox est alimenté par ses scripts (marquee, scores, succès, widgets), même avec une seule adresse. Chaque DMD choisit sa Recalbox dans sa propre page web (liste d'adresses Recalbox et cible) ; avec 2 Recalbox et 2 DMD, chacun suit la sienne. Un DMD muet depuis 2 minutes n'est plus alimenté. Cette fonction demande les scripts de la version 10 : relancez simplement le Mode 9.

> **Redémarrez EmulationStation** (ou la Recalbox) après l'installation, sinon le menu **Scripts utilisateur** reste grisé : Recalbox ne cherche les scripts qu'à son démarrage.

**Si la Recalbox est injoignable** (éteinte, mauvaise IP…), la boîte à outils garde une version prête à copier dans le dossier `recalbox_userscripts` du dossier de travail : copiez son contenu vous-même dans `share/userscripts` de votre Recalbox.

---

## 10. Après la copie — premier démarrage du DMD

1. Mettez la carte dans le DMD et allumez-le. Il affiche son titre (`RawEdition v…`) puis le panneau lance la playlist de veille.
2. Si vous avez saisi le WiFi dans le Mode 1, le DMD rejoint votre réseau tout seul. Sinon il ouvre son propre point d'accès WiFi : connectez-vous-y et suivez la page (choix du réseau et IP de la Recalbox).
3. Ouvrez la **page de configuration web** du DMD (son IP s'affiche sur le panneau) pour régler la luminosité, la playlist, l'horloge et le lien avec la Recalbox. La page du projet explique chaque option.
   - **Widgets et Horloge** : widgets (date, météo, éphéméride, compte à rebours, ambiances, citations et quiz, widgets Recalbox), leur mélange avec la playlist de GIF et le mode **widgets seuls** — chaque widget a un bouton **Aperçu**. Renseignez votre **lieu** pour le ciel, l'éphéméride et la météo.
   - **Citations** (créer ou importer vos thèmes), **Bouton** (actions du bouton physique sur GPIO 21) et **Wi-Fi** (plusieurs IP de Recalbox + cible).
4. Lancez un jeu sur la Recalbox : le panneau doit passer sur le marquee de ce jeu.

---

## 11. Dépannage

| Problème | Que faire |
|---|---|
| **La carte SD n'est pas listée / refusée** | Elle doit être en **FAT32** et faire **≥ 8 Go**. Cliquez sur **Actualiser**. Reformatez en FAT32 si besoin (une carte de 64 Go ou plus doit être formatée avec un outil FAT32). |
| **« Aucun système détecté »** | Le dossier de ROMs est mauvais (choisissez celui qui contient les dossiers de systèmes) ou les dossiers d'images sont absents. Pour un NAS, saisissez **utilisateur / mot de passe NAS** puis recliquez sur *Détecter les systèmes*. |
| **Beaucoup de jeux sans image** | Le profil de scraping ne correspond pas à la façon dont vous avez scrapé (voir [Scraping](#scraping--récupérer-les-images-marquee)) — changez la **Version Recalbox** et utilisez **Comment scraper ?**. Le Mode 8 liste les manquantes. |
| **« Recalbox injoignable »** | Vérifiez qu'elle est allumée et sur le même réseau, ainsi que son IP. Réessayez avec l'IP, ou terminez puis utilisez le **Mode 9** plus tard, ou copiez `recalbox_userscripts` à la main. Sans les scripts, le DMD n'affiche que la playlist et l'horloge. |
| **Le menu Scripts utilisateur est grisé** | Redémarrez EmulationStation (ou la Recalbox) — voir [Mode 9](#9-scripts-recalbox-mode-9). |
| **Le DMD ne se connecte pas au WiFi** | Utilisez un réseau **2,4 GHz** et vérifiez le mot de passe (le Mode 1 peut le vérifier). Si vous avez défini une IP fixe, assurez-vous que le routeur n'en réserve pas une aussi (une seule méthode). |
| **Le DMD n'affiche rien quand un jeu démarre** | Scripts absents ou anciens → relancez le **Mode 9**, puis redémarrez EmulationStation. Vérifiez l'IP de la Recalbox dans la page web du DMD. |
| **La fenêtre est coupée / texte trop petit (écran haute densité)** | L'interface suit la mise à l'échelle de Windows ; déconnectez-vous puis reconnectez-vous après avoir changé l'échelle. Le numéro de build dans la barre de titre nous aide à reproduire un problème. |
| **Une copie sur la carte SD s'est arrêtée** | Relancez la copie du Mode 1 : la boîte à outils propose de **reprendre** là où elle s'est arrêtée. |
| **La page de configuration du DMD reste bleue ou vide** | Tapez en entier `http://` suivi de l'IP **affichée sur le DMD** (avec un fournisseur DHCP elle peut changer d'un redémarrage à l'autre : ne passez pas par un ancien favori), avec un seul onglet, puis F5. Si ça recommence, onglet **Diagnostic → Rapport** : la section *Pages web du DMD* dit quelle page est coupée, l'état du paquet de pages, si le Wi-Fi perd les gros paquets, si la coupure est intermittente (chaque page est chargée 5 fois, et 2 pages en même temps comme un navigateur), et la section *Réseau du PC* (sous-réseau, VPN, proxy, pare-feu). Réservez l'IP du DMD sur la box. |

**Toujours bloqué ?** Copiez le contenu de l'onglet **Logs** et le numéro de build de la barre de titre, et ouvrez un ticket sur la [page GitHub](https://github.com/shan-aya/RecalBoxDMD) — ou lisez d'abord la [FAQ](https://github.com/shan-aya/RecalBoxDMD/blob/main/FAQ.fr.md) (alimentation USB, qualité de la carte SD, boucles WiFi, IP fixe…).
