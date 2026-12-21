# 31. 🧰 L'onglet Avancé du toolkit : retrouver et lancer un outil

[🇬🇧 English](advanced-tab.md) · **🇫🇷 Français** · [🇪🇸 Español](advanced-tab.es.md)

> L'onglet **Avancé** range tous les outils à la carte du toolkit : télécharger du contenu, préparer les images, créer les caches, installer les scripts, mettre à jour le DMD, préparer un Raspberry Pi. Ce guide fait le tour de l'accueil, puis de **chaque outil (mode)** avec sa page. Pour une première installation, le **Mode 1** (onglet Installation) fait tout seul l'essentiel : l'onglet Avancé sert à **refaire une seule partie du travail**.

*Captures faites avec le toolkit **253130 (stable)**. Les adresses, réseaux et dossiers visibles sont fictifs.*

## 1 · La cible : ESP32 ou Raspberry Pi

À droite de la rangée d'onglets, une **pastille colorée** indique l'appareil visé : **ambre = DMD ESP32** (carte microSD), **vert = Raspberry Pi**. Vous pouvez la changer à tout moment. Elle décide :

- quels outils sont **affichés** : un outil qui ne concerne que l'autre appareil est masqué (le **14** est réservé à l'ESP32, les **16** et **17** au Pi) ;
- ce que disent les textes d'aide de chaque mode ;
- la destination par défaut de certains outils (carte SD du PC, ou envoi par Wi-Fi vers le Pi).

Au lancement, la cible est présélectionnée : une carte du DMD insérée dans le PC a la priorité, sinon un Pi joignable sur le réseau, sinon la dernière cible utilisée. Lancer un des modes 2, 3, 11, 18 ou 20 vérifie que la cible colle à ce qui est branché (carte de l'autre appareil insérée, Pi injoignable) et propose de corriger.

À côté de la pastille, un petit badge **⚠ n** apparaît seulement quand quelque chose ne correspond vraiment pas (une version de firmware, de scripts Recalbox ou de toolkit en retard, par exemple). Un clic ouvre le détail, avec pour chaque problème une ligne **→ Solution** et son bouton. Il n'y a plus de fenêtre d'alerte au lancement.

## 2 · L'accueil : les outils par intention

![L'accueil de l'onglet Avancé, début de page](img/onglet-avance/fr/avance_tuiles_haut.png)

Les outils sont des **cartes**, regroupées par intention, de haut en bas :

| Groupe | Outils |
|---|---|
| **Récupérer du contenu** (depuis GitHub, sans rien préparer) | 2 `_defaults` · 15 Thèmes de citations · 11 Pack 600 GIFs · 20 Logos réels (consoles) |
| **Préparer mes images de jeux** (à partir de mes gamelist ou de mes fichiers) | 3 Extraction (gamelist) · 8 Images manquantes · 18 Cartes texte seules · 4 PNG/GIF → raw565 · 5 128×32 · 10 Image de secours |
| **Caches de la carte** | 6 `games_cache.bin` · 7 `systems_cache.dat` |
| **Recalbox · scripts et hi-scores** | 9 Installer les scripts Recalbox |
| **Mon DMD en Wi-Fi** (mises à jour sans sortir la carte) | 14 Firmware du DMD (ESP32 seulement) · 19 Animations de démarrage |

![L'accueil de l'onglet Avancé, bas de page](img/onglet-avance/fr/avance_tuiles_bas.png)

Chaque carte porte son **numéro**, son titre, **une phrase** qui dit ce que fait l'outil, et des **pastilles bleues** qui disent ce dont il a besoin : *Internet*, *Wi-Fi*, *Carte SD*, *Dossier ROMs* ou *Réseau*. La pastille **DMD ESP32 seulement** signale un outil réservé à cet appareil.

### Avec la cible Raspberry Pi

![L'accueil avec la cible Raspberry Pi](img/onglet-avance/fr/avance_tuiles_pi.png)

Pour un Pi, les cartes réservées à l'ESP32 disparaissent et les **modes 16 et 17** (groupe *Raspberry Pi*) apparaissent. Le filtre *Wi-Fi* devient **Ethernet / Wi-Fi** : un Pi se retrouve aussi bien en câble qu'en Wi-Fi, et un Pi branché des deux façons n'est compté qu'une fois.

## 3 · Chercher, filtrer, revenir

- Le champ de recherche (la loupe) trouve un outil par **un mot** (*cache*, *logo*, *wifi*…) ou par son **numéro** (*14*).
- Les boutons **Internet · Wi-Fi · Carte SD · Dossier ROMs** ne gardent que les outils dont vous avez ce qu'il faut sous la main.
- **Voir aussi l'autre cible** montre les outils de l'autre appareil (ceux qui sont masqués).
- Les outils déjà utilisés reviennent en haut, dans *Récemment utilisés*.
- Cliquer une carte ouvre **la page de l'outil**. Elle montre à gauche **seulement les outils du même groupe** et le bouton **‹ Tous les outils** pour revenir à l'accueil.

## 4 · Récupérer du contenu depuis GitHub

### Mode 2 · `_defaults`

![Mode 2](img/onglet-avance/fr/avance_mode2.png)

Télécharge **uniquement** les images du dossier `systems/_defaults` (images système/genre et image de secours) depuis GitHub. Il ne fait aucune extraction ni conversion de vos images, et ne demande **aucun dossier de ROMs**.

La page se lit ainsi : (1) cliquez directement sur **▸ Télécharger les images par défaut** ; (2) choisissez la langue des images système/genres (EN/FR/ES, avec aperçu comparatif) ; les genres pas encore traduits dans la langue choisie restent en anglais ; (3) la galerie d'image de secours s'ouvre **systématiquement** : choisissez-en une, ou fermez sans choisir pour revenir au visuel par défaut du projet. Pour un Raspberry Pi, l'envoi direct par Wi-Fi existe : choisissez la cible Raspberry Pi dans la pastille.

### Mode 11 · Pack 600 GIFs

![Mode 11](img/onglet-avance/fr/avance_mode11.png)

Télécharge **uniquement** le pack gratuit de 600 GIF (thèmes variés) dans le dossier `gifs/`. Indépendant du Mode 2. Il ne demande aucun dossier de ROMs. Après la copie sur la carte microSD du DMD, le cache des GIFs et la playlist sont recalculés automatiquement : les nouveaux GIF apparaissent sans autre manipulation. La page cite aussi le pack plus complet de la communauté (~11 000 animations pixel-perfect pour DMD) sur le forum Neo-Arcadia. Pour un Pi, l'envoi direct par Wi-Fi existe.

### Mode 15 · Thèmes de citations

![Mode 15](img/onglet-avance/fr/avance_mode15.png)

Installe les thèmes du widget **Citations** (citations célèbres, biscuit chinois, blagues, devinettes, quiz rétrogaming ; en français, anglais et espagnol), publiés sur GitHub. La fenêtre indique pour chaque thème s'il est à installer ou à jour ; **vos propres fichiers ne sont jamais supprimés**. Les thèmes **proposés par la communauté du Discord** (validés par l'équipe) figurent dans la même fenêtre. Action autonome : ni dossier de ROMs, ni pipeline. Le bouton vert ouvre la fenêtre de choix.

### Mode 20 · Logos réels (consoles)

![Mode 20](img/onglet-avance/fr/avance_mode20.png)

Télécharge **uniquement** le dossier des logos réels des consoles (logos officiels « monde » + variantes USA / Europe / Japon) dans le dossier de travail, **sans toucher au reste de la carte** : vous copiez ensuite le dossier sur la carte microSD. Avec un Raspberry Pi joignable, les logos lui sont **envoyés directement par Wi-Fi**. Ils ne sont **affichés** que si l'option *Logos réels des consoles* est cochée dans la page web du DMD (page Affichage).

## 5 · Préparer mes images de jeux

Les modes 3, 4, 5, 8 et 18 partagent la même mise en page : à gauche la **détection des systèmes** (liste « *Systèmes à traiter (clic pour sélectionner)* »), au centre la description du mode, à droite ses options, en bas le **bouton de choix de dossier**, **DÉMARRER** et **QUITTER**. Sous la description, **▸ Marche à suivre** déplie les étapes.

### Mode 3 · Extraction (gamelist)

![Mode 3](img/onglet-avance/fr/avance_mode3.png)

Récupère **seulement** les images présentes dans votre dossier de ROMs, en se basant sur le fichier `gamelist.xml`. Choisissez d'abord la **Version Recalbox** (11.x–10.1, 9.x ou legacy) : elle détermine quelle balise du `gamelist.xml` est utilisée (marquee/logo). **Comment scraper ?** explique quoi cocher dans l'onglet Scraper de la Recalbox, et **Nettoyer les dossiers avant scrape** prépare vos dossiers avant un nouveau scrape.

![Mode 3, marche à suivre dépliée](img/onglet-avance/fr/avance_mode3_marche.png)

Marche à suivre : **Choisir dossier ROMs** → **Détection des systèmes (gamelist.xml)** → sélectionnez les systèmes à traiter → **Démarrer**.

### Mode 8 · Images manquantes

![Mode 8](img/onglet-avance/fr/avance_mode8.png)

Parcourt les `gamelist.xml` du dossier ROMs et **liste les jeux sans image** avec le chemin attendu selon le profil Recalbox choisi. Trois boutons s'enchaînent : **Démarrer la vérification** (qui écrit le rapport), **Ouvrir le rapport**, puis une comparaison avec la carte SD (« Détecter les images manquantes sur la SD ») et **Ouvrir le rapport final**. Ces deux derniers restent grisés tant que l'étape d'avant n'est pas faite ; la carte SD n'est donc pas indispensable pour le premier rapport.

![Mode 8, marche à suivre dépliée](img/onglet-avance/fr/avance_mode8_marche.png)

### Mode 18 · Cartes texte seules

![Mode 18](img/onglet-avance/fr/avance_mode18.png)

Régénère **uniquement** les cartes texte (le nom du jeu) des jeux dont l'image est manquante, avec la liste du Mode 8, puis les écrit directement en `.raw565` dans le dossier de sortie. Les cartes déjà présentes sont remplacées, les non-jeux exclus, rien d'autre n'est touché.

![Mode 18, marche à suivre dépliée](img/onglet-avance/fr/avance_mode18_marche.png)

Pour la cible Raspberry Pi, les cartes régénérées sont envoyées par Wi-Fi au Pi (démon 3.75 ou plus), sans passer par sa carte microSD.

### Mode 4 · PNG/GIF → raw565

![Mode 4](img/onglet-avance/fr/avance_mode4.png)

Convertit les **PNG en raw565** et les **GIF en raw565pack** (accompagnés de métadonnées) : c'est le format que lit le DMD. Cette conversion ne concerne que ces formats.

![Mode 4, marche à suivre dépliée](img/onglet-avance/fr/avance_mode4_marche.png)

Marche à suivre : **Choisir dossier IMAGES** → **Sélection des dossiers images** → cochez ceux à convertir → **Démarrer** (un dossier de sortie vous est demandé).

### Mode 5 · 128×32

![Mode 5](img/onglet-avance/fr/avance_mode5.png)

Redimensionne seulement les images PNG et raw565 en **128×32 pixels**, la taille de l'écran. Même marche à suivre que le Mode 4.

![Mode 5, marche à suivre dépliée](img/onglet-avance/fr/avance_mode5_marche.png)

### Mode 10 · Image de secours

![Mode 10](img/onglet-avance/fr/avance_mode10.png)

L'image de secours (`default.raw565`) s'affiche quand **aucune image spécifique** n'existe pour un jeu ou un système. La page s'ouvre directement sur une **galerie** : *Visuel par défaut du projet*, `default_jamma`, `default_rgbdual` et `default_rgbdual2`, chacun avec son bouton **Choisir**. **Importer mon image** prend une image de votre PC (elle est redimensionnée), et **Envoyer l'image choisie au DMD (Wi-Fi)** la pousse directement sur le DMD, sans sortir la carte. Action autonome et immédiate, sans dossier de ROMs ni pipeline. L'envoi par Wi-Fi demande un firmware ESP32 3.95 ou plus, ou un démon Pi 3.69 ou plus.

## 6 · Les caches de la carte

### Mode 6 · `games_cache.bin`

![Mode 6](img/onglet-avance/fr/avance_mode6.png)

Reconstruit le fichier `games_cache.bin`, qui correspond au cache des jeux. Exécutez d'abord le **Mode 3** (extraction gamelist) **ou** choisissez directement le dossier `systems` d'une carte microSD déjà préparée, puis cliquez sur **Générer games_cache.bin**.

### Mode 7 · `systems_cache.dat`

![Mode 7](img/onglet-avance/fr/avance_mode7.png)

Reconstruit `systems_cache.dat`, l'index des systèmes. Exécutez d'abord le **Mode 2** (téléchargement de `_defaults`) **ou** choisissez directement un dossier `systems` contenant `_defaults` d'une carte déjà préparée, puis cliquez sur **Générer systems_cache.dat**. Le dossier choisi doit être celui qui **contient** `_defaults`.

## 7 · Recalbox : scripts et hi-scores

### Mode 9 · Installer les scripts Recalbox

![Mode 9](img/onglet-avance/fr/avance_mode9.png)

Installe ou met à jour les scripts Recalbox du DMD et copie les hi-scores (`.hi`) manquants. **Un `.hi` déjà présent n'est jamais écrasé.** L'installation se fait directement, par le réseau (partage ou SSH), sans passer par le pipeline.

La page demande l'**adresse de la Recalbox** (IP ou nom ; **plusieurs adresses séparées par une virgule** sont acceptées). Une case indique **« Recalbox détectée automatiquement »** et l'adresse trouvée. **Installer / Mettre à jour** lance l'installation.

![Mode 9, marche à suivre dépliée](img/onglet-avance/fr/avance_mode9_marche.png)

Marche à suivre : **vérifiez** l'IP ou le nom de la Recalbox, puis **Installer / Mettre à jour** ; **redémarrez la Recalbox** : les scripts ne sont pris en compte qu'au démarrage.

## 8 · Mon DMD en Wi-Fi

### Mode 14 · Firmware du DMD (ESP32)

![Mode 14](img/onglet-avance/fr/avance_mode14.png)

Met à jour le DMD **par Wi-Fi**, directement depuis GitHub : le DMD télécharge lui-même la dernière version publiée (taille et SHA-256 vérifiés) et redémarre dessus. Action autonome, sans dossier ROMs ni pipeline. Marche à suivre : le DMD doit être allumé et sur le même réseau que ce PC ; cliquez sur **Démarrer** : la fenêtre cherche le DMD et compare sa version à la dernière publiée ; sur **« Mettre à jour maintenant »** (environ 2 minutes), l'écran du DMD s'éteint un moment et il redémarre plusieurs fois, **sans couper l'alimentation**. Pour un DMD en firmware 2.43 ou antérieur, une réinstallation USB unique avec le Web Installer est d'abord nécessaire.

### Mode 19 · Animations de démarrage (Wi-Fi)

![Mode 19](img/onglet-avance/fr/avance_mode19.png)

Envoie par Wi-Fi au DMD l'animation Shan_ayA par défaut et les cinq animations de fête (Halloween, Noël, Nouvel An, Saint-Valentin, Pâques), téléchargées depuis GitHub, avec **vérification de chaque fichier**. Ceux que le DMD possède déjà ne sont pas renvoyés. Le DMD joue celle qui correspond à la date ; **Redémarrer le DMD** permet de la voir tout de suite. Marche à suivre : le DMD allumé sur le même réseau que le PC ; **Démarrer** ; **Envoyer les animations**. Elle marche pour un ESP32 (firmware 3.62 ou plus) comme pour un Raspberry Pi.

## 9 · Raspberry Pi (cible Pi seulement)

### Mode 16 · Préparer une carte pour le Raspberry Pi

![Mode 16](img/onglet-avance/fr/avance_mode16.png)

Prépare une carte microSD **complète** pour un Raspberry Pi, **à la place de Raspberry Pi Imager** : système (Raspberry Pi OS Lite téléchargé et vérifié), Wi-Fi, utilisateur, SSH, logiciel du DMD, et une partition média (étiquette `RECALBOXDMD`) lisible sous Windows pour le contenu du DMD. Marche à suivre : insérez la carte (16 Go minimum, 32 Go conseillés) et choisissez-la dans la fenêtre ; saisissez nom, utilisateur, mot de passe et Wi-Fi ; **Démarrer**, puis acceptez l'autorisation administrateur de Windows ; remplissez le contenu de la carte avec le **Mode 1** (cible Raspberry Pi) ; mettez la carte dans le Pi et alimentez-le : il s'installe tout seul (environ 3 à 4 minutes). ⚠️ **Tout le contenu de la carte est effacé** après confirmation. Les mots de passe ne sont jamais enregistrés par le toolkit.

### Mode 17 · Installer sur le Pi

![Mode 17](img/onglet-avance/fr/avance_mode17.png)

Installe ou met à jour le logiciel du DMD sur un Pi **déjà démarré** (SSH), et copie le contenu de la carte du DMD vers lui (copie incrémentale ; la configuration du Pi n'est jamais écrasée). Marche à suivre : le Pi allumé et sur le même réseau que le PC ; **Démarrer** ; ouvrez ensuite la page de configuration indiquée.

## 10 · Pendant un traitement

Lancer un outil ne vous envoie plus sur l'onglet Logs. Tant que le traitement tourne, seuls **votre page et l'onglet Logs** sont accessibles (changer d'onglet en plein travail pouvait figer l'application). Si une **alerte ou une erreur** arrive, l'onglet **Logs clignote** jusqu'à ce que vous l'ouvriez. Sous la page, la barre de **Progression** montre l'étape en cours, avec **Pause / Reprise**, **Passe** (saute l'étape en cours) et **Stop**.

## 11 · Ça ne marche pas ?

### Je ne trouve plus un outil
Tapez son nom ou son **numéro** dans la recherche. S'il manque, il concerne **l'autre appareil** : **Voir aussi l'autre cible**, ou changez de cible dans la pastille en haut à droite.

### Je ne peux pas changer d'onglet
Un traitement est en cours : seuls votre page et l'onglet **Logs** sont accessibles. Utilisez *Pause* ou *Stop* sous la barre de progression si besoin.

### Le bouton DÉMARRER est grisé
Un prérequis manque : sur les modes 3, 4, 5, 6, 7, 8 et 18, il faut d'abord **choisir le dossier** demandé en bas de la page (ROMs, images ou `systems`).

### Mon Pi est en Ethernet
Rien à changer. S'il ne répond pas, vérifiez qu'il est allumé et sur le même réseau que le PC.

→ Pour aller plus loin : guides « Installation guidée » (Mode 1), « Playlists », « Logos des systèmes », « Image de secours et animations de démarrage », « Installer les scripts Recalbox ».
