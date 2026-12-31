# Changelog

> 🧪 **Branche alpha** — cette page est partagée avec la documentation stable et peut décrire des fonctions encore en test. Le plan de test alpha est dans le [README](README.fr.md).

Historique de **RecalBoxDMD — RawEdition v3.x**, couvrant à la fois le **firmware ESP32** (y compris sa page de configuration web) et la **boîte à outils PC**, depuis le tout premier commit jusqu'à aujourd'hui. Les entrées sont groupées par date ; chaque puce est étiquetée avec la partie du projet qu'elle concerne.

[🇬🇧 English](CHANGELOG.md) · 🇫🇷 **Français** · [🇪🇸 Español](CHANGELOG.es.md)

Ceci est un résumé sélectionné de l'historique interne des versions du projet (185+ révisions firmware, 64+ révisions config web, 43+ révisions boîte à outils, 62+ révisions GUI) — regroupé par jalons réellement pertinents pour un utilisateur, pas un déversement brut de chaque micro-correctif.

---

## 2026-12-31 — Scripts Recalbox lot 35 : hi-scores de Gradius, Nemesis et Raphero

- Les scores de Gradius, Nemesis et Rapheroa n'apparaissaient jamais sur le DMD : ils s'affichent maintenant.
- Pour en profiter, réinstalle les scripts Recalbox (Mode 9 de la boîte à outils) puis redémarre la Recalbox.

## 2026-12-31 — Scripts Recalbox lot 33 : 17 tables de hi-score en plus

- 17 jeux MAME de plus affichent maintenant leur table de scores d'origine au lieu du tableau factice, tant qu'aucun score n'a été enregistré sur ta Recalbox.
- Pour en profiter, réinstalle les scripts Recalbox (Mode 9 de la boîte à outils) puis redémarre la Recalbox.

## 2026-12-30 — Scripts Recalbox lot 31 : hi-scores à zéro

- Un jeu dont l'émulateur a enregistré une table vide n'affiche plus des lignes « ? 0 » : la table d'origine prend sa place quand elle est connue, sinon le tableau factice.
- Pour en profiter, réinstalle les scripts Recalbox (Mode 9 de la boîte à outils) puis redémarre la Recalbox.

## 2026-12-30 — Scripts Recalbox lot 29 : 88 tables de hi-score en plus

- 88 jeux MAME affichent maintenant leur table de scores d'origine au lieu du tableau factice, tant qu'aucun score n'a été enregistré sur ta Recalbox.
- Pour en profiter, réinstalle les scripts Recalbox (Mode 9 de la boîte à outils) puis redémarre la Recalbox.

## 2026-12-30 — Boîte à outils 253161 (alpha)

- Installation (Mode 1) sur ESP32 : les pages de l'interface web, les fonds des widgets et les objets flottants sont désormais copiés sur la carte microSD. Sans cela, un DMD au Wi-Fi faible affichait « Pages de l'interface absentes de la carte SD ».

## 2026-12-30 — Scripts Recalbox lot 27 : hi-score, noms et rangs

- Initiales des hi-scores lisibles sur les jeux qui les enregistrent sous forme compactée (Marble Madness, Road Runner, Gauntlet, Hot Chase, Solar Quest…).
- Centipede, Millipede, Cloak & Dagger, Punch-Out!! et Super Punch-Out!! : les scores enregistrés portent leur vrai rang au lieu d'être affichés à partir du 1er.
- Pour en profiter, réinstalle les scripts Recalbox (Mode 9 de la boîte à outils) puis redémarre la Recalbox.

## 2026-12-28 — Boîte à outils 253157 (alpha)

- Même contenu que la 253155, renumérotée pour que l'alpha reste au-dessus de la stable 253156.

## 2026-12-28 — Firmware 4.62 (alpha) : point d'accès aussi après un redémarrage demandé

- Mot de passe Wi-Fi refusé : le point d'accès s'ouvre aussi après un redémarrage demandé (page web, outil), et plus seulement après un débranchement.
- Il ne se rouvre pas après le redémarrage qui termine les 3 minutes sans saisie, ni après un plantage, ni quand le réseau est absent.

## 2026-12-27 — Boîte à outils 253155 (alpha) : mise à jour en échec sur des noms de jeux accentués

- « Mettre à jour mon installation » (et l'outil de cache) ne s'arrête plus sur « consoles non concernées modifiées : caches restaurés » quand le cache contient déjà des noms qui ne diffèrent que par la casse d'une lettre accentuée.

## 2026-12-27 — Firmware 4.61 (alpha) : point d'accès quand le mot de passe Wi-Fi est refusé

- Un DMD déjà configuré dont le mot de passe Wi-Fi est refusé (changé ou mal tapé) rouvre son point d'accès pendant 3 minutes : l'écran et la page l'expliquent, et le mot de passe peut être retapé depuis un téléphone.
- Sans saisie au bout de 3 minutes, le DMD redémarre et joue sa playlist comme avant. Aucun point d'accès si le réseau est absent.
- Un réseau visible qui refuse le DMD pour une autre raison (filtrage des appareils, par exemple) est annoncé de la même façon.

## 2026-12-27 — Boîte à outils 253154 (alpha) : mise à jour d'un Pi dont le contenu est sur sa propre partition

- « Mettre à jour mon installation », l'outil de cache, la vérification de la carte du Pi et le Mode 17 lisent le dossier de contenu configuré sur le Pi (/media/dmd par exemple) au lieu de supposer /opt/recalboxdmd/sd (erreur « pas de dossier systems »).

## 2026-12-27 — Boîte à outils 253153 (alpha) : seuls les logos importés partent au Pi

- Après un import de dossier, un paquet partagé, des cartes texte ou une sauvegarde restaurée, seuls les logos qui viennent d'être écrits partent au Pi (toute la liste était contrôlée un par un). « Renvoyer au Pi » dans le menu Outils vérifie toujours tout.

## 2026-12-27 — Firmware 4.60 (alpha) : le mot de passe Wi-Fi n'est plus renvoyé

- La page web de configuration ne renvoie plus le mot de passe Wi-Fi au navigateur.
- Champ vide et même réseau : le mot de passe est conservé. Champ vide et autre réseau : réseau ouvert.

## 2026-12-27 — Boîte à outils 253152 (alpha) : un seul envoi au Pi à la fois

- Personnalisation : deux envois ne peuvent plus tourner en même temps ; un envoi demandé pendant un autre (second import de dossier, par exemple) attend puis part tout seul.
- L'envoi automatique après un import affiche maintenant sa progression et le bouton « Arrêter l'envoi ».
- Pendant un envoi, les contrôles et le chargement des logos en arrière-plan sur le Pi sont suspendus.

## 2026-12-27 — Raspberry Pi 4.26 (alpha) : plantage pendant l'envoi de logos

- Le programme du Pi pouvait planter (SEGV) et redémarrer pendant l'envoi de nombreux logos : corrigé (cache des dossiers partagé sans protection entre requêtes simultanées).
- La page de configuration Wi-Fi ne renvoie plus le mot de passe ; champ vide = mot de passe conservé pour le même réseau.

## 2026-12-27 — Boîte à outils 253151 (alpha)

- Même contenu que la 253149, renumérotée au-dessus de la stable 253150.

## 2026-12-27 — Boîte à outils 253149 (alpha) : le firmware se flashe depuis le toolkit

- Installation ESP32 : le flash du firmware par câble USB est la première étape, puis un écran demande de mettre la carte microSD dans le PC (le câble USB ne transfère aucun fichier).
- Firmware trop ancien pour le Wi-Fi et avis de mise à jour : le bouton flashe par USB au lieu de renvoyer au Web Installer.
- Onglet Personnalisation : les bandeaux s'empilent au lieu de se remplacer.

## 2026-12-27 — Boîte à outils 253148 (alpha)

- Même contenu que la 253146, renumérotée au-dessus de la stable 253147.

## 2026-12-27 — Boîte à outils 253146 (alpha) : logos invisibles après un gros envoi au Pi

- Après l'envoi de nombreux logos, le Pi refusait la demande d'ajout à son index (requête de plus de 8 Ko) : les logos restaient invisibles sur le DMD. La demande est maintenant découpée.

## 2026-12-27 — Boîte à outils 253145 (alpha) : logos absents de l'index du Pi

- Onglet Personnalisation, cible Raspberry Pi : un bandeau signale les logos présents sur le Pi mais absents de son index (le DMD affiche alors l'image par défaut), avec « Compléter l'index » par Wi-Fi ou « Lancer le Mode 6 » sur sa carte.
- L'index du Pi est complété par paquets : au-delà de 5 000 jeux envoyés d'un coup, les suivants étaient ignorés.

## 2026-12-27 — Boîte à outils 253143 (alpha) : envoi des logos au Raspberry Pi

- Le bouton « Envoyer au Pi » du bandeau n'envoie plus que les logos signalés du système affiché. Avant, il proposait tous les systèmes d'un coup.
- L'envoi affiche sa progression et peut être arrêté. Une coupure réseau ne fait plus perdre tout le lot : le logo est réessayé, et l'avancement est enregistré en cours de route.

## 2026-12-27 — Scripts lot 25 (alpha) : des hi-scores d’arcade en plus

- Scripts Recalbox : R-Type, Airwolf, Sky Wolf, Slap Fight, Alcon et ESP Ra.De. affichent de nouveau le hi-score lu dans leur fichier de scores (MAME et FBNeo).
- Vasara 2 : les scores étaient dix fois trop grands, c’est corrigé.

## 2026-12-27 — Scripts lot 23 (alpha) : meilleurs hi-scores d'arcade

- Scripts Recalbox : beaucoup de hi-scores étaient faux sur le DMD, par exemple dix fois trop petits, ou un nombre géant sur 1943. Ils sont corrigés pour les jeux MAME et FBNeo lus depuis leur fichier de scores.
- Quelques jeux dont le format n'est pas encore lisible (R-Type, Airwolf, Slap Fight…) n'affichent plus de score tiré de ce fichier, plutôt qu'un score faux.
- Pour en profiter : relancez le **Mode 9** de la boîte à outils.

## 2026-12-25 — Boîte à outils 253142 (alpha) : remplacement de logo corrigé

- Onglet Personnalisation : le logo remplaçant que vous choisissez reste affiché, et le bouton « Valider » reste disponible. Avant, un rafraîchissement de la liste pouvait l'effacer.
- Raspberry Pi : un remplacement enregistré sur le PC mais absent du Pi est signalé « ⚠ pas sur le Pi ». Un bouton « Envoyer au Pi » envoie ceux qui manquent.

## 2026-12-25 — Boîte à outils 253140 (alpha) : Modes 6 et 7 lancés seuls

- Les Modes 6 (index des jeux) et 7 (index des systèmes) ne s'arrêtent plus sur l'erreur « FileNotFoundError » quand on les lance directement, par exemple sur une carte SD déjà préparée.

## 2026-12-25 — Boîte à outils 253138 (alpha) : logos retrouvés dans certains thèmes

- La conversion d'un thème Recalbox ne perd plus de logos quand le thème est fait de très nombreux fichiers (Myst-next-pixel, alekfull, Midnight 3.3, par exemple).
- Les logos de Myst-next-pixel et d'alekfull sont complétés, et le thème Arcade de Nuno Costa est ajouté. Ces logos sont déjà disponibles dans la page Thèmes, même avec la version précédente.

## 2026-12-24 — Firmware 4.59, démon Pi 4.24, boîte à outils 253136 et scripts lot 21 (alpha) : un DMD pour une Recalbox 10 et une Recalbox 11

- Firmware et démon Pi : le thème par défaut de Recalbox n'a pas les mêmes logos en version 10 et en version 11 (« Favoris », par exemple). Le DMD affiche maintenant ceux de la Recalbox active, et change tout seul quand vous passez de l'une à l'autre. Avec une seule Recalbox, rien ne change.
- Pour en profiter : mettez à jour le DMD, relancez le **Mode 9** (scripts lot 21), puis mettez à jour le thème par défaut dans la page Thèmes de la boîte à outils.
- Firmware : l'indexation au démarrage (quand `systems_cache.dat` est absent) n'est plus limitée à 1,5 s par console. Cette limite, ajoutée en 4.57, pouvait classer « lentes » des consoles qui ne le sont pas. La protection contre les redémarrages en boucle reste.
- Boîte à outils : **Mettre à jour mon installation** complète une carte SD, un dossier ou un Raspberry Pi existant sans rien effacer. On peut donner plusieurs dossiers de ROMs, le premier de la liste étant prioritaire.
- Boîte à outils : **Mode 22** (ajouter, mettre à jour ou retirer une console) et **Mode 23** (nettoyage des caches), sans refaire toute la carte.
- Boîte à outils : correction, un téléchargement de thème arrêté en cours de route n'est plus noté « à jour ». Il est repris au lancement suivant.

## 2026-12-24 — Firmware 4.57 (alpha) : correctif de la boucle de redémarrages à « Indexation… »

- Correction : sans `systems_cache.dat` sur la SD, le DMD recalcule l'index des consoles au démarrage. Sur de gros dossiers (mame, fbneo, dos…), ce parcours ne rendait jamais la main assez souvent et le chien de garde redémarrait le DMD en boucle sur « Indexation… » (puis « SD ERROR »). Le parcours rend maintenant la main à chaque fichier et est limité à 1,5 s par console (au-delà, la console est marquée « lente »). Le DMD finit son indexation puis crée `systems_cache.dat`. Ce défaut existait déjà dans les versions précédentes.
- Correction : le compteur de sécurité des réglages de dalle (`panel_*`) est remis à zéro dès que l'écran a dessiné son premier écran. Un redémarrage dû à autre chose ne supprime plus les lignes `panel_*` de `config.ini`.

## 2026-12-23 — Firmware 4.55 et démon Pi 4.22 (alpha) : QR codes de première configuration et réglages de dalle LED

- Première configuration par QR code : en mode point d'accès (`RecalBox-DMD-Config`), le DMD affiche un QR code Wi-Fi (à scanner pour s'y connecter), puis, dès qu'un téléphone est connecté, un QR code de la page de réglage (`http://192.168.4.1`) avec un bandeau « MAINTENANT ! » clignotant. Wi-Fi rejoint et `first_boot=1` : il affiche le QR code de l'adresse de sa propre page. La luminosité monte à 70 % au moins pendant un QR code, puis revient. Pas de portail captif.
- Enregistrer un Wi-Fi depuis la page du point d'accès met fin au mode de secours forcé (le DMD ne revient plus sur le point d'accès).
- Les commentaires de config.ini sont désormais écrits en français, anglais et espagnol à chaque enregistrement depuis la page web (ESP32).
- Réglages de dalle LED (ESP32) : pour les dalles dont l'image est étirée, mélangée ou rayée alors que les couleurs sont bonnes, nouvelles lignes `panel_*` dans config.ini (`panel_clkphase`, `panel_scan`, `panel_driver`, `panel_line_decoder`, `panel_i2s_mhz`) et `panel_test=1` pour un motif de test de 12 secondes au démarrage. Cas confirmé : des dalles P2.5 64x32 anciennes corrigées par `panel_clkphase=1` seul ; changer un seul réglage à la fois. Après 3 démarrages ratés d'affilée, le DMD revient au réglage standard.
- Raspberry Pi : les mêmes écrans de QR code (détection du téléphone par `iw`).

## 2026-12-20 — Scripts Recalbox lot 19 (alpha) : fin de la fausse alerte « lot 18 disponible »

- Une Recalbox 11 reçoit ses scripts par le Mode 9 depuis la branche alpha, alors que la page web d'un DMD stable attend le lot stable : l'alerte « lot 18 disponible (lot 17 installé) » ne pouvait donc jamais disparaître. Le numéro de lot alpha repasse au-dessus du stable (règle alpha > stable) : 19. Aucun script ne change.
- Pour mettre à jour : relance le **Mode 9** de la boîte à outils.

## 2026-12-19 — Firmware 4.52 et démon Pi 4.20 (alpha) : jusqu'à 3 plages horaires par widget

- Page « Planification des widgets » : chaque widget peut désormais avoir jusqu'à 3 plages horaires, avec des jours propres à chacune (bouton « + Ajouter une plage », ✕ pour en retirer une). Le widget s'affiche si l'une des plages correspond. Les plages d'avant ne changent pas.
- Une plage « toute la journée » (début égal à fin, 7 jours) remplace les autres plages du widget.
- Dans config.ini, les plages d'un widget sont séparées par des virgules : `WIDGET_WIN_1=08:00-12:00/12345,18:00-22:00/67`.

## 2026-12-17 — Firmware 4.51 et démon Pi 4.18 (alpha) : lecture aléatoire sans répétition, ciel météo plus lisible

- Playlist en lecture aléatoire : chaque GIF passe une fois avant qu'un GIF revienne, même après avoir éteint le DMD. Changer de playlist recommence un cycle. Un GIF interrompu (navigation, jeu lancé) compte comme joué.
- Widgets sur fond de ciel : nuages bien plus visibles, de jour comme de nuit ; croissant de lune plus grand, désormais visible aussi par temps couvert.

## 2026-12-17 — Firmware 4.49 et démon Pi 4.16 (alpha) : ligne d'état des alertes de succès à sa place

- Page Réglages : la ligne qui dit si EmulationStation a été vu est maintenant sous la case des alertes RetroAchievements, dans « Démarrage et modes » (elle était dans « Affichage »).

## 2026-12-17 — Firmware 4.48 et démon Pi 4.14 (alpha) : image qui restait après « RecalBox connectée »

- Après l'écran « RecalBox connectée », l'image de secours restait affichée jusqu'à la navigation suivante. Le DMD redemande désormais son état à la Recalbox et l'affiche.

## 2026-12-17 — Scripts Recalbox lot 17 (alpha) : alertes de succès complètes sur l'ESP32

- EmulationStation envoie l'image de son alerte juste avant l'ouverture de la fenêtre, et l'ESP32 pouvait afficher une alerte vide ou incomplète. La Recalbox garde maintenant une copie de cette image et la renvoie, complète, une fois la fenêtre ouverte. Rien à régler.
- Pour mettre à jour : relance le **Mode 9** de la boîte à outils, puis redémarre la Recalbox. Testé avec des images d'alerte simulées, pas encore avec un vrai succès.

## 2026-12-17 — Firmware 4.47 et démon Pi 4.12 (alpha) : RetroAchievements avec alertes d'EmulationStation

- Si l'option « succès avec alertes d'EmulationStation » est cochée mais qu'EmulationStation n'a jamais contacté le DMD (ZeDMD WiFi non réglé sur la Recalbox), les succès s'affichent désormais en texte au lieu de rien, et la page Réglages indique dans quel cas tu es. Après un redémarrage du DMD seul, redémarre aussi la Recalbox.
- Démon Pi : l'image d'alerte qu'EmulationStation envoie juste avant l'ouverture de l'alerte n'est plus perdue (l'alerte pouvait apparaître vide ou incomplète). L'ESP32 n'a pas encore ce correctif.

## 2026-12-16 — Scripts Recalbox lot 16 : les succès RetroAchievements reviennent sur le DMD

- **Aucun succès ne s'affichait en jeu** (ni en texte, ni avec les alertes d'EmulationStation) quand RetroArch n'écrivait pas de journal, ce qui est le réglage d'origine de Recalbox. `dmd_achievement` active désormais lui-même cette journalisation, seulement si les succès en jeu sont cochés sur le DMD ; l'original est gardé dans `retroarchcustom.cfg.dmdbak`. Pris en compte au lancement de jeu suivant.
- Mise à jour : relancez le **Mode 9** de la boîte à outils, puis redémarrez la Recalbox.

## 2026-12-16 — Toolkit 253132 (alpha) : import d'un dossier de logos (wheels)

- **Remplacement de logo, import d'un dossier** : les fichiers de wheels nommés `Nom_de_la_rom_<empreinte>.png` sont maintenant reconnus, même sans parenthèses ni virgules.
- Les fichiers qui ne peuvent pas être attribués automatiquement sont listés dans une nouvelle fenêtre : aperçu, jeux proposés et recherche limitée au système choisi. Les fichiers sans aucune proposition sont listés à part. Rien n'est écrit avant le clic sur « Importer ».

## 2026-12-14 — Toolkit 253131 (alpha) : écran de fin d'installation corrigé

- Fin de l'installation guidée : le bouton « Terminer (copier plus tard) » était coupé ; les trois boutons tiennent maintenant (libellés longs sur deux lignes), et le récapitulatif passe sur deux colonnes quand la hauteur manque.
- La mention « (ignoré) » des étapes sautées s'affiche aussi en anglais et en espagnol.

## 2026-12-13 — Firmware 4.46 et démon Pi 4.11 (alpha) : planification des widgets

- **Planification des widgets** (page Widgets) : chaque widget peut n'être joué qu'à certaines heures et certains jours de la semaine.
- Page Widgets : bouton « Planification des widgets » au-dessus de « RAZ durées des widgets », avec une ligne d'explication pour chacun.
- Firmware ESP32 : un réglage fait pendant la lecture des GIFs (luminosité au bouton, thème, langue…) n'est plus perdu au redémarrage.
- Firmware ESP32 : quand la Recalbox ne répond plus, les widgets seuls et l'horloge ne restent plus bloqués.

## 2026-12-09 — Toolkit 253129 (alpha) : cartes aux couleurs du thème validées

- Les cartes « nom du jeu » aux couleurs du thème actif passent en version validée (elles sont aussi dans la stable 253128). Aucune autre modification ; ce numéro garde l'alpha au-dessus de la stable.

## 2026-12-08 — Toolkit 253127 (alpha) : recensement anonyme des anciens DMD

- Quand la boîte à outils trouve sur le réseau un DMD dont le firmware ne se signale pas encore lui-même (firmware antérieur à 4.33 / 4.42, démon Pi antérieur à 3.97 / 4.08), elle envoie à sa place sa version et sa branche, de façon anonyme. Rien n'est envoyé si le DMD le fait déjà. Détails et désactivation : [README](https://github.com/shan-aya/RecalBoxDMD/blob/main/README.fr.md#-recensement-anonyme-des-dmd).

## 2026-12-08 — Démon Pi 4.08 (alpha) : recensement anonyme des DMD, aperçu de la luminosité

- Même fonction que le firmware ESP32 4.42 : le Raspberry Pi se signale de façon anonyme (empreinte de la carte, version, branche) au démarrage qui suit une mise à jour, puis au plus une fois tous les 30 jours. Désactivation : `anon_stats=0` dans `config.ini`.
- Nouveau : pendant le réglage de la luminosité (page Réglages), le DMD joue l'animation de démarrage pour juger le rendu ; retour à l'écran de configuration à l'enregistrement, au changement de page ou après 30 s sans mouvement.

## 2026-12-08 — Firmware 4.42 (alpha) : recensement anonyme des DMD, aperçu de la luminosité

- Le DMD se signale de façon anonyme (empreinte de la carte, version, branche) au démarrage qui suit une mise à jour, puis au plus une fois tous les 30 jours ; jamais pendant une partie, sans effet sur l'affichage. Désactivation : `anon_stats=0` dans `config.ini` (conservé par la page web).
- Nouveau : pendant le réglage de la luminosité (page Réglages), le DMD joue l'animation de démarrage pour juger le rendu ; retour à l'écran de configuration à l'enregistrement, au changement de page ou après 30 s sans mouvement.
- Correctif : la luminosité enregistrée est appliquée dès le démarrage (avant, le DMD restait à environ 47 % jusqu'au premier réglage).

## 2026-12-07 — Toolkit 253125 (alpha) : cartes texte aux couleurs Recalbox, prêtes à suivre le thème

- **Cartes « nom du jeu »** écrites aux couleurs Recalbox de leur système, avec un repère invisible que le firmware 4.40 / démon Pi 4.06 utilise pour les recolorer selon le thème actif. Un firmware plus ancien les affiche telles quelles.
- **Couleurs des thèmes** : l'installation ou la conversion des thèmes, et le Mode 18, écrivent un petit `_colors.txt` par thème sur la carte. Les cartes existantes ne changent qu'après régénération (Mode 18).
- **Les thèmes déjà installés** sur le DMD reçoivent aussi leurs couleurs : à la copie vers la carte, sur la carte insérée dans le PC en fin de Mode 18, ou par Wi-Fi sur un Raspberry Pi.

## 2026-12-07 — Démon Pi 4.06 (alpha) : les cartes « nom du jeu » prennent les couleurs du thème actif

- Même comportement que le firmware ESP32 4.40 : les cartes texte sont colorées à l'affichage selon le thème Recalbox actif.

## 2026-12-07 — Firmware 4.40 (alpha) : les cartes « nom du jeu » prennent les couleurs du thème actif

- **Cartes texte** (le nom du jeu affiché quand un jeu n'a pas de logo) : le DMD les colore maintenant à l'affichage selon le thème Recalbox actif, et suit un changement de thème sans rien régénérer. `recalbox-next` utilise la couleur Recalbox de chaque système ; les autres thèmes la couleur dominante de leur logo de système (gris si ce logo est monochrome). Il faut des cartes et des couleurs de thème écrites par le toolkit 253125 ou plus ; les cartes existantes et les vrais logos s'affichent comme avant.

## 2026-12-07 — Démon Pi 4.05 (alpha) : config.ini créé avec un en-tête explicatif

- **config.ini** : quand le démon crée lui-même le fichier (carte neuve), il commence par un en-tête de commentaires (rôle du fichier, `#` = commentaire, `1` activé / `0` désactivé, ne pas utiliser `#` ni `;` dans une valeur). Le fichier d'amorçage du premier démarrage porte le même en-tête. Un fichier existant n'est pas modifié ; aucune clé ni valeur ne change.

## 2026-12-07 — Toolkit 253124 (alpha) : config.ini écrit avec un en-tête explicatif au Mode 1

- **Mode 1** : le fichier `config.ini` préparé sur la carte SD commence maintenant par un en-tête de commentaires (rôle du fichier, `#` = commentaire, `1` activé / `0` désactivé, ne pas utiliser `#` ni `;` dans une valeur). Aucune clé ni valeur ne change. Même texte que la page web du firmware 4.31 / 4.39 et que la graine du Pi.

## 2026-12-07 — Firmware 4.39 (alpha) : config.ini lisible à la main, et clés perdues à l'enregistrement retrouvées

- **Fichier config.ini commenté** : l'enregistrement depuis la page web écrit maintenant des lignes de commentaire (`#`) devant chaque groupe de réglages, avec un en-tête, la liste des thèmes d'horloge et la table des numéros de widgets. Aucune clé ni valeur ne change ; le fichier lu au démarrage est identique. Attention : un enregistrement web remplace les commentaires ajoutés à la main, et `#` / `;` restent interdits dans une valeur.
- **Clés conservées** : l'enregistrement web effaçait `rgb_order` (ordre des couleurs de la dalle) et l'état des animations de démarrage (`boot_anim_ver`, `boot_ver_<fête>`, `boot_anim_try*`). Elles sont maintenant réécrites, donc plus de nouvelle écriture inutile au démarrage suivant.

## 2026-12-06 — Démon Pi 4.04 (alpha) : la page Réglages ne renvoie plus le DMD en playlist après l'enregistrement

- **Page Réglages** : « Enregistrer » reprenait le DMD 3 secondes plus tard (il quittait le mode configuration et affichait la playlist ou « Recalbox connectée »). Il reste maintenant en mode configuration comme sur les autres pages ; reprise par « Reprendre DMD », fermeture de la page ou 3 minutes sans activité.

## 2026-12-06 — Firmware 4.38 (alpha) : la page Réglages ne renvoie plus le DMD en playlist après l'enregistrement

- **Page Réglages** : « Enregistrer » sur la page Réglages (accueil) reprenait le DMD 3 secondes plus tard : il quittait le mode configuration, affichait « Recalbox connectée » puis la playlist (même Recalbox en veille). Il reste maintenant en mode configuration comme sur les autres pages ; reprise par « Reprendre DMD », fermeture de la page ou 3 minutes sans activité.

## 2026-12-05 — Toolkit 253123 (alpha) : correctif d'une erreur à l'ouverture

- **Correctif** : à l'ouverture, surtout au premier lancement de la version installée, l'onglet Logs pouvait afficher « RuntimeError: main thread is not in main loop » et la présélection de la cible (ESP32 ou Raspberry Pi) ne s'appliquait pas. Les tâches de fond attendent maintenant que la fenêtre soit prête.

## 2026-12-05 — Toolkit 252123 (alpha) : demande de support plus simple, vie privée renforcée, onglet Diagnostic réorganisé

- **Vie privée (mise à jour recommandée).** L'envoi à l'équipe depuis l'onglet Diagnostic ne transmet plus la ville, les coordonnées, les événements, le nom Bluetooth, les noms de réseaux Wi-Fi ni les identifiants de proxy que le DMD pouvait renvoyer. L'export `.zip` local, que vous partagez vous-même, n'est pas concerné : relisez-le avant de le transmettre.
- **Demande de support** (ex « Demande d'aide ») : nouvelle fenêtre avec un titre, une description et un aperçu de ce qui part. Cliquer sur *Envoyer* suffit : le bot crée votre post **public** sur le Discord du projet (votre message et vos versions) et vous envoie son lien en message privé. Le rapport détaillé reste réservé à l'équipe, et il est effacé quand le post est résolu.
- Le bouton « Détection des versions » est retiré : les versions sont jointes à la demande.
- **Onglet Diagnostic** : un seul bouton pour démarrer / arrêter la mesure (l'arrêt rend la main au DMD, « Reprendre DMD » disparaît), « Chercher » devient « Détecter », « Afficher rapport » avec deux boutons HTML / TXT, « Copier (bloc-notes) » et bouton de support en couleur.
- **Correctif** : fermer la boîte à outils pendant une mesure Wi-Fi rend bien la main au DMD.
- Les « ... » ont été retirés des boutons dans toute la boîte à outils.
- **Tests alpha** : le bouton **Remplir les tests de l'ALPHA** ouvre le plan de tests (fenêtre aux couleurs du thème).

## 2026-12-04 — Toolkit 244123 (alpha) : logos retrouvés après un gamelist réécrit, contrôle de la version Recalbox plus fiable, diagnostic réseau

Même code que le build stable 244122.

- **Logos retrouvés par leur nom** dans `media/wheels` quand un gamelist a perdu ses `<logo>` (Modes 1 et 18 ; candidat unique seulement, sinon carte texte).
- **Contrôle de la version Recalbox** : plus de proposition « legacy » quand `<image>` n'est pas un logo ; message « gamelist réécrit » ; recommandation fiable seulement après un scrape complet.
- **Aide au scrape** : SELECT LOGO TYPE à partir de Recalbox 10.1 ; profil affiché « 11.x-10.1 ».
- **Rapport de diagnostic** : version de la Recalbox ; compteurs d'envois web abandonnés (ESP32 4.29 / 4.37, Pi 3.91 / 4.03).
- **Alerte de mise à jour** : une publication du démon Pi ne la masque plus.

## 2026-12-04 — Démon Pi 4.03 (alpha) : réglages et playlists mieux protégés, diagnostic des pages web

- **Réglages (config.ini)** : le fichier est maintenant forcé sur la carte avant de remplacer l'ancien (une coupure de courant juste après un réglage pouvait laisser un config.ini vide). Si l'écriture échoue, le réglage n'est plus appliqué en mémoire (avant : le nouveau réglage était actif alors que le fichier gardait l'ancien).
- **Supprimer un dossier ou des GIF** (page Médias, boîte à outils) : les playlists concernées sont réécrites dans un fichier temporaire puis remplacées ; si l'écriture échoue, la playlist reste intacte (avant : elle pouvait être tronquée).
- **Diagnostic** : `/diag-data` compte les envois de pages abandonnés (blocage, connexion perdue) avec les trois derniers cas, comme le firmware ESP32 4.29 / 4.37 ; le rapport de diagnostic de la boîte à outils les affichera dans une prochaine version. Les pages restent compressées (gzip / brotli).
- Testé sur un Raspberry Pi 3B : pages compressées identiques, envoi bloqué volontairement (compteur + journal, pages normales ensuite), suppression d'un dossier de test, écriture de config.ini. Non testé : une vraie coupure de courant.

## 2026-12-04 — Firmware 4.37 (alpha) : pages web qui ne répondaient plus, réglages et playlists mieux protégés

- **Pages de configuration bloquées** (fond bleu, chargement sans fin) alors que le Wi-Fi était bon : le DMD gardait trop longtemps les connexions des pages déjà envoyées et finissait par manquer de mémoire réseau. Il les ferme maintenant proprement, accepte moins de connexions en attente quand la mémoire baisse, et libère un tampon d'image de 8 Ko quand la page de configuration est ouverte.
- **config.ini** : si la mémoire manquait au moment d'enregistrer un réglage (thème, langue, région…), le fichier pouvait être réécrit presque vide. Le garde-fou de la 4.23 empêchait la perte du fichier, mais le réglage n'était pas enregistré. Le contenu est maintenant reconstruit sans copie intermédiaire ; en cas d'échec rien n'est écrit et le réglage est retenté au changement suivant.
- **Supprimer un dossier de GIF** (page Médias) ne fait plus redémarrer le DMD ; ses lignes sont retirées des playlists et aussi du cache interne des GIF (un dossier recréé sous le même nom est donc relu), et une playlist n'est jamais tronquée si l'écriture échoue. **Créer une playlist** avec des dossiers déjà connus ne peut plus faire redémarrer le DMD.
- **Diagnostic** : `/diag-data` compte les envois de pages abandonnés (blocage, connexion perdue, lecture de la carte SD) avec les trois derniers cas ; le rapport de diagnostic du toolkit les affichera dans une prochaine version.

## 2026-11-30 — Toolkit 240120 (alpha) : onglet Avancé refait, plus de basculement forcé sur Logs, Raspberry Pi en Ethernet

Même code que le build stable 240119.

- **Onglet Avancé refait.** Une page d'accueil montre tous les outils **par intention** (récupérer du contenu, préparer mes images, caches, Recalbox, mon DMD en Wi-Fi, Raspberry Pi), avec une **recherche** (mot ou numéro), des **filtres** (Internet, Wi-Fi, carte SD, dossier ROMs) et les outils récemment utilisés. Seuls les outils de votre appareil (ESP32 ou Raspberry Pi) sont affichés. L'image du thème reste fixe quand on fait défiler.
- **Un outil = une page**, avec à gauche seulement les outils du même groupe. Les outils qui ouvraient une fenêtre à part se font **dans la page** : image de secours (10, aperçus en deux colonnes), mise à jour du firmware (14), thèmes de citations (15), préparation et installation du Raspberry Pi (16, 17), animations de démarrage (19).
- **Modes 3 et 18 : contrôle de la version Recalbox** sur un échantillon de jeux (comme le Mode 1), avec une alerte claire si le sélecteur semble mal positionné.
- **Plus de bascule forcée sur Logs.** Lancer un outil vous laisse sur votre page ; pendant le traitement seuls votre page et Logs sont accessibles (changer d'onglet en plein travail pouvait figer l'application) ; l'onglet **Logs clignote** quand une alerte ou une erreur arrive.
- **Raspberry Pi en Ethernet** : les outils réseau retrouvent le Pi par son adresse, câble ou Wi-Fi ; un Pi branché des deux façons n'est compté qu'une fois ; les messages parlent d'« envoi réseau ».
- Accueil de l'onglet Installation : l'image du thème est visible entre les cadres.
- Testé : tests automatiques de l'application réelle (accueil, outils intégrés, verrou d'onglets, Pi en Ethernet) ; en réel sur un Raspberry Pi en Ethernet : modes 14 (état à jour), 19 (animations déjà à jour) et 11 (600 GIF envoyés, 600/600). Pas encore testé sur une Recalbox 10 stable ni le Mode 1 complet sur Pi avec ce build.

## 2026-11-29 — Démon Pi 4.02 (alpha) : un Pi en Ethernet n'est plus forcé de saisir un réseau Wi-Fi

- **Corrigé (signalé par un utilisateur) : Pi branché en Ethernet, configuration web qui exige un SSID + mot de passe et ne permet rien d'autre.** Tant que le point d'accès de configuration était actif, la page d'accueil était toujours la page Wi-Fi, qui refuse de continuer sans nom de réseau. Désormais, quand la route par défaut du Pi passe par une interface filaire, la page d'accueil est le menu normal. La page Wi-Fi gagne aussi un lien **« Câble Ethernet branché ? Continuer sans Wi-Fi »**, et l'avertissement « Wi-Fi non renseigné » des pages de configuration ne s'affiche plus en Ethernet.
- **Testé** sur un Raspberry Pi 3B : détection de la route filaire (simulée par une route de test sur une interface `eth9` factice, retirée ensuite) et page d'accueil normale en Wi-Fi. **Non testé** : le vrai point d'accès de configuration avec un vrai câble (il couperait le Wi-Fi du Pi de test). Le démon du canal stable est inchangé.

## 2026-11-29 — Boîte à outils 238119 (alpha) : installation guidée du Mode 1, accueil refait, copie sur la carte dans le panneau, hi-scores MAME par version de cœur

Même code que le build stable 238118.

- **Installation guidée (Mode 1).** Une page d'accueil (« Sans Recalbox » / « Avec une Recalbox », choix du DMD ESP32 ou du Raspberry Pi, ce que fait l'installation, ce qu'il faut avoir sous la main) puis un panneau qui pose toutes les questions et montre l'avancement étape par étape : dossier des jeux, systèmes et version Recalbox, réglages du Pi, thèmes, citations, GIF perso et playlists, carte microSD. Les formulaires s'affichent dans le panneau (plus de fenêtres séparées), boutons toujours visibles en bas.
- **Copie sur la carte microSD dans le panneau (ESP32).** Copier en remplaçant ou en gardant les fichiers existants, progression, résultat ; « Terminer » revient à l'accueil au lieu de renvoyer à l'ancien formulaire technique. La carte qui a servi à un Raspberry Pi est maintenant proposée (elle est reformatée si besoin).
- **GIF perso et playlists dans le panneau** : ajout d'un dossier du PC, puis playlists (le nom du dossier coché est proposé) à partir de vos dossiers et de ceux du pack de 600 GIF.
- « Carte microSD » partout (ESP32 comme Pi). La Recalbox est aussi trouvée par les adresses annoncées par le DMD (Recalbox renommée).
- **Hi-scores MAME par version de cœur** (Recalbox 10 et 11) : les `.hi` sont installés dans `saves/mame/<version>/hiscore`, sans jamais écraser un `.hi` existant.
- Corrigé : lecture du journal du processus d'écriture de la carte du Pi, qui pouvait déclarer un échec pendant que la carte s'écrivait.
- Testé en réel : les quatre parcours (Avec / Sans Recalbox × ESP32 / Raspberry Pi) avec une Recalbox 11, un NAS et une carte jetable.

## 2026-11-28 — Boîte à outils 218118 (pré-release alpha) : hi-scores MAME installés dans les bons dossiers sur Recalbox 10 et 11

- **Les hi-scores suivent la version du cœur MAME.** Sur Recalbox 11, les deux cœurs MAME gardent leurs scores dans `saves/mame/<version>/hiscore` (`mame_old` = `mame0278`, `mame_latest` = `mame0287`), comme le dicte le correctif MAME de Recalbox ; Recalbox 10 utilise `mame0NNN`. La boîte à outils installe maintenant les `.hi` dans le cœur de `recalbox.conf`, dans les deux versions de Recalbox 11 et dans tout dossier `mame0NNN` déjà présent, sans jamais écraser un `.hi` existant.
- **Le pack de hi-scores suit le canal** de la Recalbox visée (branche alpha pour l'alpha, `main` en repli) au lieu de toujours prendre `main`.
- Côté Recalbox (scripts de la branche alpha) : le lecteur de hi-scores comprend les mêmes noms et, quand les deux cœurs ont le fichier, prend le plus récemment écrit.
- Contient tout le build 218117. Numéro de build : 218118.
- **Non testé** avec un vrai score écrit par chaque cœur MAME (le dossier est déduit du code source de Recalbox et d'un jeu lancé sur une Recalbox 11 dont les scores n'avaient pas changé).

## 2026-11-28 — Boîte à outils 218117 (pré-release alpha) : le journal de session n'est plus supprimé en fin de Mode 1

- **Le journal de session survit au Mode 1.** Il était écrit dans le dossier de travail, dont le dossier `logs/` est supprimé par le Mode 1 avant la copie : le journal de la session en cours disparaissait et son écriture s'arrêtait à ce moment-là. Il est maintenant écrit dans `%LOCALAPPDATA%\RecalBoxDMD\logs` (les 20 derniers sont conservés), et le bouton « Ouvrir le fichier de log » ouvre cet emplacement.
- Inclut tout le build 217117. Numéro de build : 218117.
- **Non testé** sur un Mode 1 réel complet (seulement une simulation du nettoyage, de l'élagage et les suites de tests existantes).

## 2026-11-28 — Boîte à outils 217117 (pré-release alpha) : corrections du Mode 1 pour la cible Raspberry Pi, logos connus conservés, bon lien de téléchargement alpha

- **Mode 1 : la page des playlists de GIF perso s'ouvre maintenant après la popup « marche à suivre ».** Quand le téléchargement du pack de GIF était lancé pendant les questions, il verrouillait les onglets et vous renvoyait sur Logs : la page playlist n'apparaissait jamais. Ce téléchargement est désormais une tâche de fond discrète : il ne verrouille plus les onglets, ne bascule plus sur Logs et ne vous ramène plus à l'onglet de départ. Les boutons de la page playlist répondent encore « traitement en cours » tant que le téléchargement tourne (ils travaillent sur le même dossier `gifs/`).
- **Mode 1 : le journal est sur « Tout » et les étapes longues disent « veuillez patienter ».** Le niveau par défaut « Alertes+Erreurs » donnait l'impression que plus rien ne se passait entre l'écriture des scripts et l'écriture de la carte. Le Mode 1 affiche maintenant tout (votre niveau est restitué ensuite, sauf si vous l'avez changé) et chaque étape longue (extraction des images, conversion, cache, images par défaut, logos de thèmes, écriture de la carte du Raspberry Pi) est annoncée dans le journal et dans la barre de progression.
- **Mode 1 : la fenêtre des citations se ferme seule après une installation réussie.** Elle restait ouverte et réaffichait la même liste, ce qui ressemblait à une nouvelle question. En cas d'échec, elle reste ouverte pour lire le message.
- **Cible Raspberry Pi : plus de panneau « Copier sur la carte SD » une fois la carte écrite.** La carte et son contenu sont déjà écrits par le Mode 1 lui-même.
- **Mode 1 : un logo connu n'est jamais remplacé par une carte texte.** La sortie précédente est conservée de côté jusqu'à la fin de la nouvelle extraction. Si le `gamelist.xml` de la Recalbox n'a plus de logo pour un jeu (scrape partiel ou dégradé — cas réel : 4 `<logo>` pour 15 707 jeux mame) mais que la sortie précédente avait son vrai logo, ce logo est conservé au lieu d'une carte texte. Un logo présent dans le `gamelist.xml` l'emporte toujours ; les anciennes cartes texte ne sont pas réutilisées comme logos quand l'instantané de la liste des jeux les signale.
- **Le bouton « Télécharger la boîte à outils du canal du DMD » ouvre la bonne page.** Pour le canal alpha, il ouvre la dernière **pré-release** alpha de la boîte à outils, et non la page générique des releases, qui pouvait afficher une release stable en premier.
- Inclut tout le contenu du build 214115. Numéro de build : 217117.
- **Non testé sur matériel :** l'enchaînement complet du Mode 1 sur un Raspberry Pi avec ces changements ; seuls des tests synthétiques (mémoire des logos, liens de canal) et les suites de tests existantes ont été lancés. Le canal stable est inchangé pour l'instant.

## 2026-11-28 — Démon Pi 4.01 (alpha) : le toolkit peut envoyer l'instantané du Mode 1 en Wi-Fi

- **`/custom/games.json` peut maintenant être écrit en Wi-Fi** (`/gg-put`, 16 Mo au plus, vide refusé ; aucun autre nouveau chemin). Le toolkit 214115 s'en sert pour son bouton **« Recréer l'instantané »** (page GIFs de jeu) : quand l'instantané du dernier Mode 1 est absent du Pi, le toolkit le reconstruit depuis le dossier ROMs de la Recalbox et l'envoie, sans refaire de Mode 1.
- **Testé** sur un Raspberry Pi 3B : écriture puis relecture identiques, un chemin non listé est refusé, et le parcours complet du bouton (instantané supprimé, recréé, envoyé, liste rechargée). **Non testé** : le refus d'un fichier vide sur le Pi ; le démon du canal stable est inchangé.

## 2026-11-28 — Boîte à outils 214115 (pré-release alpha) : GIFs de jeu — recréer l'instantané du Mode 1 sans refaire de Mode 1

- **Bug corrigé (signalé par un testeur) : « instantané du Mode 1 absent » dans la page GIFs de jeu, même après un Mode 1 refait.** Quand la copie du Mode 6 vers la carte avait des fichiers en échec (ou passait par la reprise), la liste des jeux (`custom/games.json`) n'était jamais écrite sur la carte. Elle l'est maintenant même si des fichiers ont échoué.
- **Nouveau bouton « Recréer l'instantané »** (page GIFs de jeu) : reconstruit la liste à partir des `gamelist.xml` du dossier ROMs de la Recalbox, **sans refaire de Mode 1**. Le dossier ROMs est toujours demandé (ou confirmé). Il est écrit sur la carte SD, ou envoyé au Pi en Wi-Fi (démon Pi 4.01 ou plus). Il se lance aussi **automatiquement, avec un message d'information**, quand l'instantané est absent. Les cartes texte marquées par un vrai Mode 1 ne peuvent pas être retrouvées ainsi.
- La vue « Tous » affiche la date du dernier Mode 1, et les boutons de la page suivent maintenant le thème.
- Numéro de build : 214115. Non testé : carte avec des cartes texte marquées par un vrai Mode 1 ; le canal stable est inchangé.

## 2026-11-25 — Boîte à outils 213115 (pré-release alpha) : fenêtre Tests alpha, envoi lent rendu clair

- **Fenêtre « Tests alpha » (toolkit alpha seulement) : quand l'envoi est lent, c'est maintenant clair.** Pendant l'envoi d'un résultat, les boutons Envoyer et Annuler sont grisés, le test est marqué ⏳, un chrono affiche « Envoi en cours… n s » et un second clic sur le même test est refusé (plus de double envoi). Si l'envoi échoue, tout est libéré et le test reste à faire.
- Numéro de build : 213115 ; le même code est publié sur le canal stable sous le numéro 213114.

## 2026-11-25 — Boîte à outils 212115 (pré-release alpha) : la fenêtre Tests alpha montre ce qui est fait et ce qui reste

- **Fenêtre « Tests alpha » (toolkit alpha seulement) : vous voyez ce que vous avez déjà fait et ce qu'il reste à faire.** Une icône par test (✅ ❌ 🟠 ➖ fait, ⚪ à faire, ⚠ fait sur d'anciennes versions : à refaire), un compteur (« 12/19 faits »), un filtre (Tous / Reste à faire / Faits) et un bouton **Annuler mon résultat**. Renvoyer le même résultat pour les mêmes versions est refusé ; côté Discord, un résultat renvoyé met à jour la carte précédente au lieu d'en ajouter une nouvelle.
- La note de détection indique maintenant « Recalbox injoignable (éteinte ?) » au lieu de « version illisible » quand la Recalbox ne répond pas sur le réseau.
- Numéro de build : 212115 ; le même code est publié sur le canal stable sous le numéro 212114.

## 2026-11-25 — Boîte à outils 211115 (pré-release alpha) : fenêtre Tests alpha avec l'aperçu intégré

- **Fenêtre « Tests alpha » (toolkit alpha seulement) : l'aperçu de ce qui sera envoyé est maintenant dans la fenêtre.** Les versions sont détectées à l'ouverture, vous voyez le message exact (test, résultat, commentaire, versions détectées) se mettre à jour pendant que vous remplissez, et **Envoyer** vaut consentement : un clic et une fenêtre en moins. Le code d'appairage se saisit dans la même fenêtre et le résultat de l'envoi s'y affiche.
- Numéro de build : 211115 ; le même code est publié sur le canal stable sous le numéro 211114.

## 2026-11-25 — Boîte à outils 210115 (pré-release alpha) : fenêtre Tests alpha améliorée

- **Fenêtre « Tests alpha » (toolkit alpha seulement), améliorée :** fenêtre plus large aux titres lisibles, liste groupée par zone (ESP32 / Raspberry Pi / Toolkit / Général) avec tri (zone, numéro, titre), boutons de résultat qui ne sont plus précochés à l'ouverture (bug corrigé), et fenêtre qui reste ouverte après l'envoi pour enchaîner les tests.
- Numéro de build : 210115 ; le même code est publié sur le canal stable sous le numéro 210114.

## 2026-11-25 — Boîte à outils 209115 (pré-release alpha) : le plan de tests alpha dans le toolkit

- **Nouveau — fenêtre « Tests alpha » (toolkit alpha seulement).** Dans l'onglet Diagnostic, bloc Discord, le nouveau bouton **Tests alpha…** ouvre le plan de tests alpha du serveur Discord : étapes et résultat attendu dans votre langue, puis OK / KO / partiel et un commentaire (obligatoire si KO ou partiel). Le résultat part avec les versions réellement détectées par le toolkit : le test compte donc pour « Prêt stable ». Il faut votre code d'appairage (`/dmdlink` sur le serveur Discord).
- Numéro de build : 209115 ; le même code est publié sur le canal stable sous le numéro 209114.

## 2026-11-25 — Boîte à outils 208115 (pré-release alpha) : le thème par défaut suit la Recalbox visée

- **Correctif : le thème par défaut (recalbox-next) vient de la Recalbox que vous visez, et non plus d'un réglage unique.** Le Mode 1, la page Thèmes et l'avis de démarrage « thème mis à jour » lisent la version de chaque Recalbox visée et utilisent son jeu de logos (Recalbox 10 ou 11). Avant, une carte destinée à une Recalbox 10 pouvait recevoir le thème par défaut de la Recalbox 11 (mauvais logo des favoris) quand une autre Recalbox était mémorisée dans les réglages. Si deux Recalbox de versions différentes partagent un DMD, le toolkit pose la question « Recalbox 10.x ou Recalbox 11 » et mémorise votre choix.
- Aussi : le bouton « Gestion des GIFs » suit la langue.
- Numéro de build : 208115 ; le même code est publié sur le canal stable sous le numéro 208114.

## 2026-11-25 — Boîte à outils 207115 (pré-release alpha) : page Thèmes, envoi vers Discord, logos de thèmes par profil Recalbox

- **Nouveau — bloc « Discord » de l'onglet Diagnostic.** Deux boutons : **Détection des versions…** (tests alpha : les versions que vous utilisez réellement — toolkit, firmware du DMD ou démon du Pi, canal, scripts et version de Recalbox — pré-remplissent les formulaires de test et prouvent ce qui a été testé) et **Demande d'aide…** (rapport + journal série analysés par le bot de support). Un aperçu montre exactement ce qui quitte votre PC ; adresses IP, adresses MAC et nom du Wi-Fi sont retirés ; rien ne part sans votre clic. Votre code d'appairage s'obtient avec `/dmdlink` sur le serveur Discord.
- **Nouvelle page « Thèmes » (onglet Personnalisation, visible aussi en stable)** : elle remplace les Modes 12 et 13 du menu Avancé. Pour le DMD cible (carte SD ou Raspberry Pi), elle liste chaque thème avec son état (sur le DMD et la Recalbox, seulement sur l'un des deux, périmé, jamais converti, cible absente) et sa taille, les installe ou les met à jour, et permet de **supprimer un thème du DMD** (après confirmation) pour libérer de la place. Plusieurs Recalbox pour un même DMD se traitent en une seule opération, et le Mode 1 propose les mêmes thèmes pour préparer une carte.
- **Paquet de logos de thèmes par profil Recalbox** : Recalbox 10 et Recalbox 11 (patron / alpha / 11.0 stable) ont chacune leurs logos pour les thèmes qui diffèrent.
- Un avis (badge ⚠ à côté du sélecteur de cible, clignotant tant qu'il n'est pas lu) signale qu'un thème installé sur votre Recalbox est plus récent que celui du DMD.
- Corrections : onglet Avancé repéré par sa référence et non par son rang (régression en stable) ; le bouton « Gestion des GIFs » suit maintenant la langue.
- Numéro de build : 207115 ; le même code est publié sur le canal stable sous le numéro 207114.

## 2026-11-24 — Boîte à outils 200112 (pré-release alpha) : aide intégrée mise à jour

- **L'aide intégrée (onglet Aide) décrit maintenant** les avis de compatibilité (pastille ⚠ dans le bandeau de cible, chaque avis nommant son DMD et sa Recalbox, problème suivi de sa solution), les fonctions grisées avec la mention **[ALPHA]**, le **Mode 17** qui passe tout seul la partition média du Raspberry Pi en UTF-8 (noms de fichiers accentués) et le **Mode 1** qui écrit la table de partitions en dernier sur une carte déjà utilisée.
- Aucun changement de comportement par rapport au build 199112.
- Numéro de build : 200112 ; le même code est publié sur le canal stable sous le numéro 200111.

## 2026-11-24 — Démon Pi 4.00 (alpha) : aperçu de l'ordre des couleurs sur le DMD

- **Aperçu de l'ordre des couleurs** : dans la section *Affichage* de la page Réglages, choisir un ordre dans le menu *Ordre des couleurs* affiche maintenant **R**, **G** et **B** en gros sur le DMD, chacune dans sa couleur telle que la donnerait cet ordre (rouge, vert, bleu). Si une lettre s'affiche dans la mauvaise couleur sur votre dalle, cet ordre n'est pas le bon. L'aperçu dure 30 secondes au plus et s'arrête quand vous choisissez un autre ordre ou fermez la page ; *Appliquer* fonctionne comme avant (le service redémarre). Même comportement que le firmware ESP32 4.36.
- **Testé** : les aperçus s'exécutent sur un Raspberry Pi 3B sans redémarrer le service. **Pas encore vérifié** sur une dalle câblée avec un autre ordre de couleurs (test alpha T02).

## 2026-11-24 — Démon Pi 3.99 (alpha) : noms de fichiers accentués, notes de version et lien du toolkit dans les pages web

- **Noms de fichiers accentués** : la partition média du Pi était montée en mode ASCII, donc les logos dont le nom contient un accent ou un espace insécable (par exemple certains flippers vpinball) n'étaient jamais retrouvés. Une **carte neuve** (Mode 1) est maintenant montée en UTF-8. Sur une **carte existante**, rien ne change tout seul : la page Réglages affiche une annonce avec un bouton **OK** qui lance le passage, et le **Mode 17** du toolkit le fait automatiquement en l'indiquant dans son journal (le DMD s'éteint une dizaine de secondes ; `/etc/fstab` est sauvegardé, aucun fichier n'est modifié ni supprimé). Le Pi annonce `utf8_names` au toolkit, qui envoie alors les noms accentués.
- **Pages web (depuis la 3.97)** : chaque avis de mise à jour ouvre sa propre entrée de notes de version, le lien du toolkit pointe vers la release exacte, et l'avis nomme la Recalbox active.
- **Testé** : premier démarrage d'une carte neuve préparée par le Mode 1 (partition média en UTF-8, logos accentués envoyés et relus), page Réglages dans un navigateur (annonce, OK, passage effectué). **Non testé** : la fenêtre du Mode 17 elle-même (seulement son code avec une réponse simulée), une vraie mise à jour OTA vers cette version. Demande un toolkit plus récent que le 198112 pour le Mode 17 et les correctifs d'écriture de carte du Mode 1.

## 2026-11-24 — Firmware 4.36 (alpha) : aperçu de l'ordre des couleurs sur le DMD, notes de version précises dans les pages web

- **Aperçu de l'ordre des couleurs** : dans la section *Affichage* de la page Réglages, choisir un ordre dans le menu *Ordre des couleurs* affiche maintenant les lettres **R**, **G** et **B** en gros sur le DMD, chacune dans sa couleur telle que la donnerait cet ordre (rouge, vert, bleu). Si une lettre s'affiche dans la mauvaise couleur sur votre dalle, cet ordre n'est pas le bon. L'aperçu dure 30 secondes au plus et s'arrête quand vous choisissez un autre ordre ou fermez la page ; *Appliquer et redémarrer* fonctionne comme avant.
- **Également inclus (versions 4.34 / 4.35, jamais publiées)** : chaque avis de mise à jour ouvre sa propre entrée de notes de version, le lien du toolkit pointe vers la release exacte, et l'avis des scripts nomme la Recalbox concernée.

## 2026-11-24 — Boîte à outils 199112 (pré-release alpha) : passage automatique aux noms accentués sur le Raspberry Pi, écriture de carte plus sûre

- **Le Mode 17 passe tout seul la partition média du Pi en UTF-8** : quand elle est montée en mode ASCII, l'installation la passe en UTF-8 et l'indique dans son journal (le DMD s'éteint une dizaine de secondes ; `/etc/fstab` est sauvegardé, aucun fichier n'est modifié ni supprimé). Le succès n'est annoncé qu'après relecture de l'état : plus de faux succès.
- **Écriture d'une carte Raspberry Pi avec le Mode 1 sur une carte déjà utilisée** : la table de partitions est maintenant écrite **en dernier**. Avant, Windows montait les volumes de la carte pendant l'écriture brute et l'écriture échouait (« Bad file descriptor », « vérification de bootfs échouée »). Les volumes que Windows remonte sont verrouillés, et une partition média que vous choisissez de conserver n'est pas touchée.
- **Noms de fichiers accentués** (depuis la 198112) : envoyés à un Pi dont le démon annonce la prise en charge de l'UTF-8.
- **À savoir** : le démon du Pi correspondant (3.99, alpha) n'est **pas encore publié** ; d'ici là, le Mode 17 ne change rien sur un Pi avec le démon actuel. **Non testé** : la fenêtre du Mode 17 elle-même, l'avis de mise à jour 3.98, la conservation de la partition média sur une carte dont la partition système a été agrandie, une vraie mise à jour OTA.
- Numéro de build : cette alpha porte le **199112** ; le même code sera publié en version stable (199111).

## 2026-11-23 — Boîte à outils 198112 (pré-release alpha) : bouton [ALPHA] cliquable, noms de fichiers accentués pour le Raspberry Pi (côté boîte à outils)

- **Page Gestion des GIFs** : le bouton grisé **[ALPHA]** devient un bouton normal. Cliquez dessus pour savoir pourquoi la fonction n'est pas disponible sur votre cible (elle demande un firmware alpha) ; plus de texte rouge permanent, qui était coupé dans le bandeau.
- **Noms de fichiers accentués sur le Raspberry Pi (côté boîte à outils)** : la partition média du Pi est montée en mode ASCII, donc les logos dont le nom contient un accent ou un espace insécable (par exemple certains flippers vpinball) ne s'affichaient pas. La boîte à outils envoie désormais ces noms à un Pi dont le démon annonce la prise en charge de l'UTF-8, et le **Mode 17 propose** (jamais d'office) de passer la partition média du Pi en UTF-8 (le DMD s'éteint une dizaine de secondes ; `/etc/fstab` est sauvegardé, aucun fichier n'est modifié ni supprimé).
- **À savoir** : le démon du Pi correspondant n'est **pas encore publié** (une prochaine pré-release alpha). D'ici là, la boîte à outils ne change rien pour un Pi sur le démon actuel : le Mode 17 ne propose rien et les noms restent en ASCII. Vérifié sur un Pi de banc avec le nouveau démon ; **non testé** : une carte neuve préparée par le Mode 16, la question du Mode 17 dans la vraie fenêtre, les cartes exFAT, une vraie mise à jour OTA.
- Numéro de build : cette alpha porte le **198112** ; le même code sera publié plus tard en version stable avec un numéro inférieur.

## 2026-11-23 — Boîte à outils 197112 (pré-release alpha) : avis de compatibilité plus intelligents, un seul code pour stable et alpha

- **Les avis annoncent leur cible** : avec plusieurs DMD ou plusieurs Recalbox, chaque avis dit de quel DMD (ESP32 / Pi, IP) et de quelle Recalbox il s'agit. Chaque problème est suivi de sa ligne **→ Solution** et de son bouton.
- **Discret par défaut** : plus de fenêtre au démarrage. Un badge **⚠ n** apparaît dans le bandeau de cible seulement quand un vrai décalage existe ; un clic ouvre le détail.
- **La compatibilité suit la version majeure de la Recalbox** (10 = ligne stable, 11 = ligne alpha), pas les mots « patron / alpha ». Les avis de mise à jour comparent chaque DMD à la version publiée de **son propre canal**.
- **Les données suivent la cible** : le Mode 9 lit la version de la Recalbox en SSH avant d'installer, prend les scripts sur la branche du canal **de cette Recalbox** et prévient avant tout retour en arrière ; le Mode 1 copie les images et le paquet de pages web du canal **du DMD visé**.
- **Les fonctions que votre DMD ne sait pas faire sont grisées** avec la raison et la mention **[ALPHA]** (page Gestion des GIFs, playlists par Wi-Fi d'un Pi) ; la capacité est sondée sur l'appareil, pas déduite d'un numéro de version.
- **Maturité par fonction** : l'onglet *Personnalisation* est visible dans les builds alpha et masqué dans les builds stables (l'ancienne case « expérimental » disparaît).
- **Corrections** : les scripts du Mode 9 étaient toujours pris sur la branche stable ; le Mode 14 proposait à un Pi la version du firmware ESP32 ; un Raspberry Pi à jour pouvait se voir dire qu'il était en retard ; une Recalbox stable se voyait dire que ses scripts étaient en retard (10 contre 11) ; un utilisateur sans DMD sur le réseau avait un badge d'alerte permanent.
- **Un lien « Notes de version » par composant** (boîte à outils, firmware, démon Pi, scripts) : chacun ouvre sa propre entrée de ce journal.
- **Numérotation** : le même code est publié deux fois, **197112** (alpha, cette pré-release) et **197111** (stable) ; un build alpha garde toujours un numéro supérieur au stable.
- Vérifié par 1 258 contrôles automatiques et un banc réel (ESP32 stable, Raspberry Pi alpha, Recalbox 10.1.1 et 11.0-patron-3.2).

## 2026-11-22 — Firmware 4.33 (alpha) : un changement de Wi-Fi relance le téléchargement des pages

- **Réglages Wi-Fi** : enregistrer un nouveau réglage Wi-Fi (page Réseau ou page d'accueil en mode point d'accès) remet à zéro le compteur d'essais quotidiens du téléchargement des pages web (2 essais par jour). Un téléchargement qui avait échoué à cause d'un mauvais Wi-Fi n'est plus bloqué jusqu'au lendemain une fois le réseau corrigé. Rien d'autre ne change.

## 2026-11-22 — Firmware 4.32 (alpha) : installation du paquet de pages plus fiable

- **Mise à jour Wi-Fi et paquet de pages** : une brève panne réseau pendant que le DMD télécharge ses pages web (liaison coupée en cours de transfert, handshake TLS raté, erreur serveur, octets altérés) n'interrompt plus la session : le fichier, l'index du paquet et le manifeste sont redemandés jusqu'à 3 fois (pause de 2 s puis 4 s) au lieu d'attendre le démarrage suivant. Un paquet non publié (404) ou un manifeste invalide échoue toujours immédiatement.
- Mesuré sur un réseau sain : 15 téléchargements isolés sur 15 et 6 mises à jour complètes sur 6 — ce correctif ne change rien quand le réseau va bien ; il ne sert qu'aux micro-coupures. Rien d'autre ne change.

## 2026-11-22 — Démon Pi 3.96 (alpha) : chaque canal ne voit que ses releases

- **Bouton de mise à jour / `dmd_update.py`** : un Pi sur le canal alpha ne retient plus que les pré-releases alpha, et un Pi stable que les releases normales, quels que soient les numéros. Avant, un Pi alpha pouvait choisir une release stable de numéro plus élevé et changer de canal sans prévenir.
- Le bouton *Passer au canal…* de la page Réglages fonctionne toujours dans les deux sens. Rien d'autre ne change.

## 2026-11-22 — Boîte à outils 177102 (pré-release alpha) : formatage FAT32, chaque canal ne voit que ses releases

- **Popup Carte SD (Mode 1)** : nouveau bouton **Formater en FAT32** pour les cartes de toute taille (processus administrateur, garde-fous : lecteurs amovibles seulement, jamais le disque système, double confirmation).
- **Chaque canal ne voit que ses releases** : l'annonce de mise à jour de la boîte à outils alpha ne retient que les pré-releases (jamais une release stable, même de numéro plus élevé), et la charge utile du Raspberry Pi qu'elle installe suit le canal du build (alpha = pré-releases, stable = releases normales).
- Règle de numérotation : un build alpha porte toujours un numéro supérieur au dernier stable (celui-ci : 177102 > 176102).

## 2026-11-21 — Firmware 4.31 et démon Pi 3.95 (alpha) : page Réglages harmonisée, config.ini plus sûr

- **Page Réglages** (ESP32 et Raspberry Pi, même page) : les cadres *Canal du firmware* et *Ordre des couleurs* ont désormais le même aspect que les autres sections ; **Ordre des couleurs** est au-dessus de *Luminosité* ; une nouvelle section **Démarrage et modes** regroupe *Démarrage silencieux*, *Mode Pinball* et *Alertes RetroAchievements* ; les boutons *Passer au canal*, *Appliquer et redémarrer* et *Configurer* ont la même taille et sont alignés.
- **`config.ini` plus sûr** (firmware du DMD) : le fichier de réglages est protég contre un effacement par une écriture ratée (Wi-Fi perdu, DMD bloqué en mode AP), avec une copie de secours (`config.bak`) et une restauration automatique au démarrage si le fichier manque ou est tronqué.
- **Bandeau de mise à jour** : l'information « nouvelle version » mise en cache est désormais mémorisée par canal : changer de canal n'affiche plus la version de l'autre canal.
- Rien d'autre ne change (petite version de correction sur la base alpha 4.29 / 3.94).

## 2026-11-18 — ALPHA — Firmware 4.29, démon Pi 3.94, boîte à outils 164100 : GIFs du jeu et personnalisation des logos

- **Ordre des couleurs de la dalle** (firmware 4.29, démon Pi 3.94) : certaines dalles ont leurs canaux R/V/B inversés (le rouge s'affiche en bleu ou en vert). La page Réglages propose désormais **Ordre des couleurs de la dalle** avec six ordres (RGB, RBG, GRB, GBR, BRG, BGR) ; le DMD redémarre pour l'appliquer. Choisissez l'ordre qui affiche les bonnes couleurs (le titre de démarrage montre des lettres rouge / bleu / vert). Défaut RGB = comportement inchangé.
- **Canaux stable / alpha** (firmware 4.28, démon Pi 3.93, boîte à outils 164100) : le canal est verrouillé par le build — le titre sur la dalle affiche `ALPHA v4.28` (en rouge) ou `STABLE v4.28`, et les alertes de mise à jour ne concernent que votre canal. La page Réglages permet de **changer de canal** (elle télécharge et installe le firmware / le démon de l'autre canal, puis redémarre) ; la boîte à outils lit le canal du DMD, signale un écart avec le sien et propose le bon téléchargement. Cette version alpha s'adresse aux testeurs de la Recalbox alpha.
- **GIFs du jeu pendant la partie** (firmware 4.21 à 4.27, démon Pi 3.83 à 3.90) : nouvelle option « GIFs du jeu en partie » (page web *Basic*, désactivée par défaut). Après les autres écrans, le DMD lit 1 à 5 GIFs du jeu en cours puis revient au logo ; en veille démo des jeux, 1 GIF à chaque passage sans aucun réglage. Seules les correspondances sûres sont lues (mots entiers du titre), dossier dédié `/gifs_jeux` (exclusif s'il contient un GIF, vide = mode auto), mode mixte facultatif et exclusions par jeu. **Relancez une fois le Mode 9** de la boîte à outils (scripts Recalbox).
- **Lot de scripts Recalbox n°11** (à installer avec le Mode 9 de la boîte à outils, puis redémarrer la Recalbox) : nécessaire aux GIFs du jeu. `dmd_score` v55 ajoute le panneau « gifs » à la rotation (commande `CMD=gamegif` : 1 à 5 GIFs en partie, 1 en démo, jamais en navigation) et attend la fin de lecture annoncée par le DMD (`GGDONE`) ; `dmd_game_info` fournit le titre du jeu, `dmd_udp_resync` lit les messages plus longs du DMD (256 -> 1024 octets) et `dmd_rbwidgets` accepte des noms et des conditions de récompenses plus longs (23 / 62 caractères). Sans ce lot, le DMD fonctionne mais la Recalbox ne déclenche pas les GIFs du jeu.
- **Personnalisation des logos** (boîte à outils 164100, onglet *Personnalisation*) : remplacez le logo de n'importe quel jeu — image, GIF animé (ou une seule image du GIF) ou carte texte avec le nom du jeu — sur la carte SD ou sur le Raspberry Pi en Wi-Fi. Sélection multiple (une carte texte ou un « Annuler » pour tout un groupe), annulation vers la version précédente puis le logo d'origine, *Outils › Remettre en état mes logos* après un nouveau scrape ou le Mode 1, sauvegarde et restauration complètes en zip.
- **Cible ESP32 / Raspberry Pi** (boîte à outils) : une pastille colorée sur la ligne des onglets indique l'appareil visé, présélectionné automatiquement (une carte insérée est prioritaire, sinon un Pi joignable sur le réseau), avec confirmation si vous changez à l'encontre de ce qui est branché ; les modes qui ne concernent pas l'appareil sont grisés ; le Mode 1 demande l'appareil quand vous appuyez sur DÉMARRER ; l'aide des modes suit la cible.
- **Onglet Playlist** : écriture directe sur la carte de l'ESP32 ou du Pi ; **par Wi-Fi pour un Pi sans carte** (démon Pi 3.92 : `/playlist-get`, `/playlist-write`, `/delete-files`), playlists saisonnières comprises. Le bouton « Envoyer au Pi » disparaît, le dossier technique `_boot` est masqué.
- **Firmware 4.27** : garde-fou contre un `config.ini` réécrit trop court (tous les réglages avaient été perdus une fois après un prepare-upload).
- **Démon Pi 3.92** : les GIFs du jeu du firmware (3.83 à 3.90), `GET /logos-list` (3.91) et les routes de playlist ci-dessus (3.92).
- **Correctifs de la boîte à outils (164100)** : après une copie Wi-Fi directe vers le Pi, une vraie confirmation de réussite (plus de panneau de copie vers la SD pour une carte absente du PC ; les noms refusés par le démon sont ignorés au lieu d'un faux rapport de copie incomplète). Les Modes 12 et 13 n'écrasent plus le thème Recalbox par défaut (à jour avec la Recalbox alpha) par une ancienne conversion du hub public, et les fichiers périmés sont retirés quand un thème est retéléchargé. Le set par défaut `_defaults` suit les logos embarqués de la Recalbox alpha, et la vérification interne des thèmes le compare aussi.

## 2026-11-15 — Firmware 4.20, démon Pi 3.82, boîte à outils 15994 : plusieurs DMD sur une même Recalbox

- **Plusieurs DMD sur une même Recalbox** (scripts Recalbox version 10) : tout DMD qui s'annonce à une Recalbox est alimenté par ses scripts (marquee, scores, succès, widgets), et non plus seulement le dernier arrivé — un ESP32 et un Raspberry Pi suivent désormais la même Recalbox ensemble, même avec une seule adresse. Le choix reste dans la page web de chaque DMD ; 2 Recalbox + 2 DMD restent possibles. **Relancez le Mode 9** pour installer les scripts.
- **Widget Liquide** : un objet flotte dans le bac — canard (cire), Benchy (sirop), ballon de plage (miel), Poké Ball (mercure), requin (eau et huile). Flottaison propre à chaque liquide, cap avec inertie, roulis. Réglage « Objet flottant » dans la page Widgets (« sans » = comme avant) ; les sprites sont sur la carte SD et se téléchargent à la mise à jour. ESP32 et Pi.
- **Widget Récompenses Recalbox** : un texte trop long fait l'aller-retour pendant toute la page (jamais coupé en plein défilement). **Horloges** : plus d'annonce du nom du thème.
- **Widgets sans données** : l'écran d'information dure 3 secondes au lieu de la durée programmée du widget.
- **Mise à jour par Wi-Fi plus fiable (firmware 4.19)** : un fichier perdu à l'écriture sur la carte SD est redemandé jusqu'à 3 fois (0 échec sur 61 téléchargements, contre environ 20 % auparavant).
- **Démon Pi 3.82** : mêmes widgets et horloges que le firmware 4.20 (objets flottants, aller-retour, écran de 3 s) ; il lit aussi les animations `.raw565pack` en navigation et expose une route de lecture seule `GET /games-snapshot`.
- **Boîte à outils 15994** : l'onglet **Diagnostic** est refait (cartes signal / latence / perte, deux courbes lisibles, historique coloré) ; l'aide intégrée décrit désormais les sept onglets ; le **Mode 1** copie aussi les sprites des objets flottants sur la carte SD.

## 2026-11-08 — Firmware 4.16, démon Pi 3.80, boîte à outils 15093 : widget Scores, flash libérée

- **Widget Scores (ESP32 4.16 et Pi 3.80)** : les matchs **en direct** (score, minute), **à venir** (le ballon, le palet… tourne au centre) et **terminés** défilent sur l'écran, pour le **foot, le basket, le hockey, le football US, le baseball et le rugby**. Jusqu'à **3 compétitions** et **4 équipes favorites** (page web « Scores »), sigles usuels (OM, PSG, OL…), fond de terrain propre à chaque sport, sans compte ni clé. Un écran « pas de données » remplace l'écran noir quand un widget dépend d'une donnée indisponible.
- **Horloges : 15 thèmes ramenés à 9** (Tetris, Pac-Man, Invaders, Pong, Néon en 4 styles, Plasma, Vie, Étoiles, Pluie). Vos réglages sont migrés automatiquement vers le thème le plus proche.
- **Flash libérée (firmware 4.16)** : les 12 fonds d'image des widgets et les pages de l'interface web sont désormais sur la **carte SD**. La mise à jour par Wi-Fi les télécharge toute seule (en HTTPS, vérifiés par SHA-256) ; si une page manque, le DMD affiche une page de secours avec un lien « Réessayer ». La carte SD reste indispensable, comme avant.
- **Page Widgets** : un 2e enregistrement dans le même onglet ne remet plus les réglages précédents (l'horloge se réactivait).
- **Boîte à outils 15093** : le **Mode 1** copie aussi sur la carte SD les fonds d'image et le paquet de pages du firmware ≥ 4.05.

## 2026-11-07 — Firmware 4.03, démon Pi 3.79, boîte à outils 14992 : quiz en mise en page fixe

- **Quiz (QCM) sur l'ESP32 4.03 et le Pi 3.79** : la barre de décompte (2 px) ne bouge plus quelle que soit la longueur de la question ; la **question s'affiche en doré** (moins fatigant à lire), centrée au-dessus ; les **réponses** sont centrées en dessous et passent sur **2 lignes** si besoin, y compris sous une question de 3 lignes (avant elles étaient coupées) ; le chiffre du décompte est aligné sur la barre.
- **Boîte à outils 14992** : une question de quiz dont une réponse serait encore coupée (plus de 2 lignes) est retirée à l'installation, comme une question de plus de 3 lignes. Le bot Discord la refuse à la soumission.

## 2026-11-06 — Firmware 4.02, démon Pi 3.78, boîte à outils 14891 : thèmes de citations de la communauté

- **Mode 15 de la boîte à outils** : une seule fenêtre pour les thèmes **officiels** et les thèmes **proposés par la communauté du Discord** (validés par l'équipe, publiés sur GitHub), avec leur **nombre d'entrées** et leur **auteur** ; carte SD ou **Wi-Fi** (Pi, ESP32 un thème à la fois). L'ESP32 est mis en pause pendant l'envoi puis repris.
- **Quiz** : une question de plus de **3 lignes d'écran** ne peut pas s'afficher en QCM ; la boîte à outils retire ces lignes à l'installation au lieu de refuser le thème.
- **Page web du DMD (ESP32 4.02 et Pi 3.78)** : la liste des thèmes de citations indique le nombre d'entrées et l'auteur des thèmes de la communauté (« par Pseudo »).

## 2026-11-02 (2) — Boîte à outils 14790 : filigrane invisible « DGC »

**Boîte à outils PC build 14790** (firmware 4.01 et démon Pi 3.77 inchangés)
- **Filigrane invisible « DGC »** dans les visuels `.raw565` et `.raw565pack` que la boîte à outils écrit (logos, cartes texte, logos de thèmes) : une marque imperceptible (bit de poids faible du vert de quelques pixels clairs, ±4/255, jamais un noir) qui permet de savoir qu'un fichier vient de nos outils. Le serveur Discord y réagit. C'est un indice, pas une preuve : la marque disparaît si le fichier est recoloré ou ré-encodé. Aucun changement visible, la taille des fichiers est identique.

## 2026-11-02 — Boîte à outils 14789 : lien vers le Discord

**Boîte à outils PC build 14789** (firmware 4.01 et démon Pi 3.77 inchangés)
- **Serveur Discord d'aide** (français / anglais) : un lien « Rejoindre le Discord » apparaît en bas de la fenêtre, à côté du lien café (https://discord.gg/CYAyGJSvp4). On y trouve le support, le partage de GIF et de logos, les idées avec leur statut et les annonces de versions.

## 2026-11-01 — Playlists saisonnières · onglet Diagnostic : firmware v4.01, démon Pi v3.77, boîte à outils build 14689

**Firmware v4.01 · Démon Raspberry Pi v3.77 · Boîte à outils PC build 14689**
- **Nouveau : playlists saisonnières.** Planifiez une playlist sur une période qui se répète chaque année : une fête du calendrier (Halloween, Noël, Nouvel An, Saint-Valentin, Pâques — calculée) ou des dates libres. **Exclusive** (remplace la playlist par défaut) ou **mixée** (s'y ajoute). Deux périodes exclusives qui se recouvrent sont **refusées** ; avec une période mixée, c'est un avertissement. Jusqu'à 8 périodes, stockées dans `/playlists/seasons.ini`.
- **Où la régler :** section « Playlists saisonnières » de la page web *Playlist* du DMD, et bouton **Playlists saisonnières…** de l'onglet Playlist de la boîte à outils (enregistrement sur la carte SD, envoi par Wi-Fi, lecture depuis le DMD) — pour l'ESP32 **et** le Pi.
- **Comportement :** l'ESP32 choisit la playlist au démarrage et, au changement de jour, redémarre une seule fois si le choix change ; le Pi change de playlist **sans redémarrer**. Une playlist saisonnière absente de la carte est ignorée (retour à la playlist par défaut).
- **Correction (firmware, présente avant la v4.01) : la date n'était pas conservée après « Enregistrer et redémarrer ».** L'enregistrement depuis les pages web effaçait la dernière date connue de `config.ini` ; le démarrage suivant n'avait donc aucune date avant la synchronisation de l'heure, et l'**animation de démarrage saisonnière** était ignorée. Corrigé.
- **Rappel — onglet « Diagnostic » de la boîte à outils** (build 14588) : mesures Wi-Fi identiques à la page web du DMD, moniteur série USB, rapport d'assistance avec analyse automatique ; voir [Diagnostic Wi-Fi / Recalbox](https://github.com/shan-aya/RecalBoxDMD/blob/main/README.fr.md#-diagnostic-wi-fi--recalbox).

## 2026-11-01 — Lot de scripts Recalbox n°9 : le DMD ne reste plus figé sur le jeu après le bouton d'alimentation du Pi 5

**Lot de scripts Recalbox n°9** (aucun changement de firmware, de démon Pi ni de boîte à outils)
- **Correction (Recalbox 11 sur Raspberry Pi 5) :** un appui sur le bouton d'alimentation du Pi 5 pendant un jeu quitte le jeu, mais Recalbox termine alors tous les processus lancés par EmulationStation — dont le script qui alimente le DMD. Le DMD restait sur le logo du jeu et ne suivait plus la liste des jeux (il ne revenait qu'après un redémarrage d'EmulationStation). Le script se détache désormais d'EmulationStation, se reconnecte tout seul et remet le DMD en navigation (`ingame 0` puis `default`) s'il doit un jour s'arrêter. Testé sur une Recalbox RGB Dual 2 (Recalbox 11.0-patron-1.7) avec un appui court ; un appui long éteint la machine (comportement normal de Recalbox). Pas encore testé à froid ni sur Recalbox 10.x.
- **Pour l'appliquer :** réinstallez les scripts depuis la boîte à outils (Mode 9 ou bouton d'installation), puis **redémarrez la Recalbox** — l'ancien script continue de tourner jusque-là.

## 2026-10-31 — Firmware v4.00 : correction d'un débordement mémoire du thème d'horloge Lava · onglet et script « Diagnostic »

**Firmware v4.00 · Démon Raspberry Pi v3.76 · Boîte à outils PC build 14588 · Lot de scripts Recalbox n°8**
- **Correction (firmware, présent depuis la v3.82) : débordement mémoire du thème d'horloge Lava.** Pendant que l'horloge Lava était affichée, le DMD écrivait 240 octets au-delà d'un de ses tampons de travail et écrasait des variables voisines (état de la mise à jour, état du secours Wi-Fi…). Symptômes constatés sur un vrai DMD : redémarrages (watchdog) quelques secondes à quelques minutes après l'apparition de l'horloge, compte à rebours « Secours WiFi » dessiné par-dessus un GIF sans raison, et probablement une mise à jour qui revenait à la version précédente. Reproduit en 3.99 et disparu en 4.00. **En attendant la mise à jour : décochez le thème Lava dans la page Horloge.**
- **Nouveau : script Recalbox « DMD Diagnostic »** (lot de scripts n°8). Il lance l'écran de diagnostic Wi-Fi / Recalbox sur le DMD (signal, latence et pertes vers cette Recalbox) et l'arrête quand on le relance, ou tout seul au bout de 5 minutes. ESP32 (firmware 4.00) et Raspberry Pi (démon 3.76 ; sur le Pi, toute instruction d'affichage de la Recalbox met aussi fin au diagnostic). Le démon 3.76 n'ajoute que cette commande.
- **Nouveau : onglet « Diagnostic » dans la boîte à outils.** Mesures Wi-Fi identiques à la page web de diagnostic du DMD (ESP32 et Pi), moniteur série USB (l'ouverture du port ne redémarre pas la carte), suivi Wi-Fi des événements pour un DMD sans câble (redémarrages et leur cause, pertes de liaison, déconnexions Wi-Fi) et rapport exportable : un **.zip** contenant un rapport HTML qui commence par ce qui demande attention, une version texte, le journal série, les mesures et la configuration du DMD (mots de passe masqués).

## 2026-10-29 — Firmware v3.99 : les écrans de mise à jour dans votre langue

**Firmware v3.99** (démon Raspberry Pi 3.75 et boîte à outils 14286 inchangés)
- **Les messages affichés pendant la mise à jour du DMD (OTA) ne sont plus toujours en français.** « MISE A JOUR », « Connexion... » et le résultat affiché après le redémarrage (« MISE A JOUR KO », « MANIFESTE », « COUPURE »...) suivent maintenant la langue choisie (`language`) : français, anglais ou espagnol. Idem pour les écrans « Mode natif » et « Connexion... » du démarrage en mode Recalbox natif / pinball.
- Quand la mise à jour est lancée depuis la page de configuration, la page envoie sa propre langue : cela fonctionne même si la boîte à outils n'a jamais écrit `language=` dans `config.ini`.
- Signalé par un testeur dont toute l'installation était en anglais. Pas encore testé sur une dalle en anglais / espagnol.

## 2026-10-29 — Boîte à outils 14286 : le Mode 3 ne crée plus de cartes texte

**Boîte à outils PC build 14286** (firmware 3.98 et démon Pi 3.74 inchangés)
- **Mode 3 sans cartes texte.** Le Mode 3 extrait les images brutes du `gamelist.xml` pour DMD GIF Creator ; les cartes texte générées pour les jeux sans image étaient converties comme de vraies images, avec un résultat catastrophique. Les jeux sans image sont de nouveau listés dans `images_manquantes.txt`. Les autres modes gardent les cartes texte (Mode 18 pour les régénérer seules). Un dossier déjà extrait garde ses cartes : le supprimer ou relancer le Mode 3 dans un dossier vide.
- **Logos réels** : le logo `dice` est retiré du jeu (il affichait ATARI CLASSICS ; DICE est un émulateur, pas une console). 136 logos de base.

## 2026-10-29 — Démon Raspberry Pi v3.75 : les logos de jeux se lisent, s'écrivent et se suppriment par Wi-Fi

**Démon Raspberry Pi v3.75**
- **Nouvelles routes pour remplacer le logo d'un jeu sans sortir la carte SD** (pour l'onglet Personnalisation de la boîte à outils, à venir) : `POST /upload?kind=logo` (écriture), `GET /logo-info` et `GET /logo` (lecture : existence, empreinte, octets), `POST /logo-delete` (suppression) et `POST /logos-refresh` (fin d'un lot).
- **Le Pi complète lui-même `games_cache.bin`** pour qu'un logo ajouté à un jeu qui n'en avait pas s'affiche vraiment (sans cela le Pi affiche l'image par défaut). Sécurité : la réécriture est refusée si elle ne redonne pas, octet pour octet, le fichier actuel. L'écran est redessiné quand le jeu affiché est concerné.
- **Messages traduits (français / anglais / espagnol)** : les écrans du DMD (redémarrage, mise à jour, bouton, mode diagnostic), les erreurs du serveur web et les raisons d'échec de la mise à jour OTA suivent maintenant la langue choisie (`language`). Pages web du Pi : clé espagnole manquante ajoutée, titre de la page Widgets traduit (« Widgets & Clock » / « Widgets y Reloj »).
- Aucun changement visible tant que la boîte à outils ne s'en sert pas. Noms de systèmes et de jeux strictement contrôlés (ASCII, jamais de chemin), 8192 octets exactement, fichier temporaire puis renommage. Testé sur un Raspberry Pi 3B ; l'ESP32 n'est pas concerné.

## 2026-10-28 (2) — Démon Raspberry Pi v3.74 et boîte à outils 14184 : les logos réels s'envoient au Pi par Wi-Fi

**Démon Raspberry Pi v3.74 · Boîte à outils PC build 14184**
- **Mode 20 : envoi des logos réels au Raspberry Pi par Wi-Fi.** Après le téléchargement, si un Pi (démon 3.74 ou plus) répond sur le réseau, la boîte à outils lui envoie directement le dossier `logos-reels` (167 fichiers, environ 4 s) : plus besoin de sortir sa carte SD. Le démon recharge les index et redessine tout de suite le logo à l'écran. Aucun Pi trouvé : un message, et la copie sur la carte SD comme avant (l'ESP32 reste en copie sur carte SD).
- **Démon Pi** : nouveau type d'envoi `POST /upload?kind=reels&dir=base|r_us|r_eu|r_jp` (noms, dossiers et tailles contrôlés ; fichier temporaire puis renommage, jamais de logo tronqué) et `POST /reels-refresh`. Un démon plus ancien est refusé par la boîte à outils (il rangerait les fichiers comme des GIF).
- Testé sur un Raspberry Pi 3B : 167 fichiers envoyés, SHA-256 identiques à la source.

## 2026-10-28 — Firmware v3.98, démon Raspberry Pi v3.73 et boîte à outils 14083 : logos réels des consoles

**Firmware v3.98 · Démon Raspberry Pi v3.73 · Boîte à outils PC build 14083 (Mode 20)**
- **Logos réels des consoles** : nouvelle option *Logos réels des consoles* dans la page Affichage (*Désactivé / Tous les thèmes / Seulement les thèmes cochés*). Le DMD affiche alors le vrai logo de chaque console (137 systèmes, variantes USA / Europe / Japon choisies par la région annoncée par la Recalbox, base = logo « monde ») **avant** les logos de région et de base du thème ; la variante de langue du thème garde la priorité et les logos absents du set gardent le logo du thème. Fonctionne même si le dossier du thème n'est pas sur la SD.
- **La liste à cocher se construit toute seule** : thèmes installés sur la SD (`GET /reels_installed`) + thèmes déjà annoncés par la Recalbox (`reels_seen` dans `config.ini`, 24 au plus) + option pour cocher automatiquement les nouveaux thèmes — rien à maintenir quand de nouveaux thèmes sortent.
- **Même comportement sur le Raspberry Pi** (démon) : mêmes clés `config.ini`, même ordre, même page, même route. Vérifié sur un vrai Raspberry Pi 3B (démon compilé sur le Pi, journal du démon) : il choisit le bon fichier (base, puis `r_jp/` quand la Recalbox annonce la région Japon), redessine tout de suite le logo à l'écran quand la région change, et coche d'office le thème annoncé.
- **Vérifié sur le DMD (ESP32) contre une Recalbox** : changer la région du thème dans Recalbox change le logo réel affiché sur le DMD.
- **Écran de configuration (ESP32) corrigé** : le message de fond (l'adresse de la page) n'était jamais renseigné, donc « Enregistrement… » laissait la ligne 2 vide une fois expiré ; l'adresse revient maintenant au bout de 5 s.
- **Mode 20 de la boîte à outils — Logos réels** (*Download from GitHub*) : ne télécharge que le dossier `logos-reels`, pour le mettre à jour seul ; les Modes 1 et 13 le listent pré-coché tant qu'il manque ou est périmé sur la SD. Colonne gauche de l'onglet Avancé resserrée (516 → 491 px) pour tenir avec un cinquième mode.
- **Paquet** : `logos-reels` (137 logos de base + `r_us` / `r_eu` / `r_jp`) est un thème *extra* du paquet (`EXTRA_THEMES` dans `build_theme_package.py` v10) : le workflow du lundi ne le supprime jamais. Logos issus de ScreenScraper (CC BY-NC-SA 4.0), voir le `LISEZMOI.txt` du dossier.
- **Plaquette n° 12** (FR/EN/ES).
- **Remerciements** : **Mighty Jim** pour son soutien (« un café est un café ! ») et **Beavisx** pour l'idée des logos réalistes, et merci pour le café saveur érable 🇨🇦.

## 2026-10-27 (2) — Firmware v3.97, démon Raspberry Pi v3.72 et boîte à outils 13982 : chaque DMD annonce son matériel, avis de mise à jour adaptés au Pi

**Firmware v3.97 · Démon Raspberry Pi v3.72 · Boîte à outils PC build 13982**
- **Chaque DMD annonce son matériel** (champ `platform` de `/load` : `esp32` ou `rpi`). Les pages web et la boîte à outils s'en servent pour comparer un Raspberry Pi à la version publiée **du démon Pi** (clé `pi` du manifeste) et un ESP32 à celle du **firmware** : un Pi n'est plus invité à installer le firmware ESP32.
- **Boîte à outils : avis du Pi** — un DMD Raspberry Pi en retard se voit proposer la mise à jour du démon (page Réglages du DMD ou Mode 17), pas le Web Installer ni le Mode 14.
- **Boîte à outils : l'avis des scripts Recalbox revient à chaque lancement** tant que le lot annoncé par le DMD est plus ancien que celui du dépôt, en nommant le DMD concerné (il n'était affiché qu'une fois par version publiée).

## 2026-10-27 — Scripts Recalbox n° 7 (logos daphne/Singe), démon Raspberry Pi 3.71

**Scripts Recalbox** (numéro d'ensemble 6 → 7, installation par le Mode 9)
- **Correctif : les logos de jeu du système `daphne` (Singe inclus) n'apparaissaient pas en navigation**, seulement une fois le jeu lancé. Sur ce système chaque jeu est un dossier `<jeu>.daphne`, que le script `marquee` (v44) prenait pour un sous-dossier de navigation et auquel il répondait par le logo du système.

**Démon Raspberry Pi 3.71** (pages web uniquement, même binaire que la 3.70)
- **Correctif : la page Réglages proposait à un Pi le firmware ESP32 (3.96)** — elle compare désormais le Pi à la version `pi` du manifeste, comme la pastille de la page d'accueil.

## 2026-10-26 (4) — Documentation : section Diagnostic du README, tutoriel du pack ULTIMATE, plaquette n°11, remerciements

**Documentation** (aucun changement de firmware, de démon ni de boîte à outils)
- **README (FR/EN/ES) : nouvelle section « Diagnostic Wi-Fi / Recalbox »** — lancement (BOOT, action 12, page web), ce qui est mesuré, lecture des 4 pages de la dalle et de la page web, constats typiques, Raspberry Pi. Le tableau des pages de la configuration web gagne la page **Diagnostic**, celui des modes de la boîte à outils le **Mode 19** et l'envoi de l'image de secours par Wi-Fi (**Mode 10**) ; la rubrique Playlist décrit l'envoi de dossiers de GIF au Pi par Wi-Fi, la popup de fin de suppression et le journal.
- **Nouvelle section « Tutoriels pas à pas »** : marquees animés et **installation du pack ULTIMATE GIFS DLC** (~11 000 GIF d'eLLuiGi / RpiTeaM), en FR/EN/ES avec captures réelles : [docs/tutorials/ultimate-gif-pack.fr.md](docs/tutorials/ultimate-gif-pack.fr.md).
- **Plaquette n°11** (FR/EN/ES) : les nouveautés des dernières versions (`medias/marketing/plaquette_11_nouveautes_*.png`).
- **Remerciements** : **Mighty Jim** pour son aide au débogage de l'outil de diagnostic ; **Dodoche3826** pour son soutien (« merci pour le bol de café ^^ »).

## 2026-10-26 (3) — Firmware v3.96, démon Raspberry Pi v3.70 et boîte à outils PC build 13881 : image de secours par Wi-Fi, préférences enregistrées dans la version installée, détection du DMD renforcée

**Firmware v3.96 · Démon Raspberry Pi v3.70 · Boîte à outils PC build 13881**
- **Image de secours par Wi-Fi** (ESP32 et Raspberry Pi) : dans la galerie « Image de secours » de la boîte à outils, le nouveau bouton **« Envoyer l'image choisie au DMD (Wi-Fi) »** remplace `default.raw565` directement sur le DMD, sans sortir la carte SD. Le DMD écrit un fichier temporaire, vérifie qu'il fait exactement 8192 octets, puis remplace l'ancienne image ; un envoi interrompu ou de mauvaise taille laisse l'ancienne image intacte. Un firmware / démon trop ancien est détecté et rien n'est envoyé.
- **Version installée (Setup)** : le Setup installe dans « Program Files », où un utilisateur normal ne peut pas écrire ; le fichier de préférences n'y était jamais créé, donc la langue, le thème, l'adresse de la Recalbox, celle du DMD et l'image de secours n'étaient pas retenus d'un lancement à l'autre. Les préférences sont maintenant écrites dans `%APPDATA%\RecalBoxDMD` quand le dossier de l'exe n'est pas modifiable ; la version portable garde son fichier à côté de l'exe. L'image de secours choisie dans la galerie est aussi retenue au redémarrage de l'exe portable (les images importées sont conservées dans `%APPDATA%\RecalBoxDMD\default_images`).
- **« DMD : non trouvé » au lancement** : la recherche essaie aussi le nom `dmd-marquee.local` et balaie **toutes** les cartes réseau actives (VPN, WSL, Hyper-V ou plusieurs cartes ne cachent plus le réseau du DMD), avec des délais plus longs et une seconde passe ; le journal explique ce qui a été essayé. Nouveau champ **« Adresse du DMD (IP ou nom) »** dans l'onglet Paramètres, utilisé en premier.

## 2026-10-26 (2) — Firmware v3.96, démon Raspberry Pi v3.70 : mode diagnostic Wi-Fi / Recalbox

**Firmware v3.96 · Démon Raspberry Pi v3.70**
- **Nouveau mode diagnostic** pour vérifier le signal Wi-Fi et la liaison avec la Recalbox, lançable de trois façons : la nouvelle **action 12 de la page Bouton** (« Diagnostic Wi-Fi / Recalbox »), un **appui court sur le bouton BOOT de l'ESP32** (sans même avoir le bouton physique), ou la nouvelle **page Diagnostic** de la configuration web (aussi dans le menu d'accueil). Il tourne en boucle jusqu'à un nouvel appui.
- **Ce qu'il mesure**, une fois par seconde sur une fenêtre glissante des 20 derniers tests : force du signal (dBm) et qualité, canal, point d'accès (BSSID), puis un PING vers la Recalbox avec **perte, latence min / moyenne / max et gigue**, l'âge du dernier paquet, les coupures UDP et, sur l'ESP32, les **reconnexions Wi-Fi avec la raison de la dernière déconnexion** et l'historique des 8 dernières connexions (quel point d'accès le DMD a rejoint, et quand). La dalle affiche 4 pages de 4 s ; la page web affiche les valeurs, deux courbes et un **guide « Comment lire ces valeurs »** (seuils, causes, que faire), et peut générer un **rapport texte** à copier ou télécharger pour un message d'assistance.
- **Sortie du mode** : nouvel appui, page quittée, changement d'onglet ou navigateur fermé (et, par sécurité, 8 s sans signe de vie de la page).
- **Corrigé (ESP32)** : le DMD rejoignait le **premier** point d'accès qui répondait au lieu du **plus fort**. Avec un réseau maillé ou un répéteur, il pouvait s'accrocher à un point d'accès lointain (−75 dBm au lieu de −52 dBm) puis ne plus rien recevoir tout en affichant « connecté ». Il scanne désormais tous les canaux et choisit le meilleur signal (le scan ajoute un court délai à chaque connexion).
- **Corrigé (ESP32)** : **« Reprendre DMD »** après un démarrage en mode configuration (premier démarrage, ou `first_boot=1`) laissait un **écran noir** : l'index de la playlist n'était jamais chargé. Il est maintenant chargé à la reprise.
- **Raspberry Pi** : même mode diagnostic (action 12 de la page Bouton et même page web). Pas de bouton BOOT sur le Pi ; l'historique des reconnexions Wi-Fi n'existe que **pendant un diagnostic** ; en Ethernet, la dalle affiche « ETHERNET / PAS DE WIFI ».

## 2026-10-26 — Boîte à outils PC build 13579 : image de secours retenue, contrôle de la suppression dans l'onglet Playlist

**Boîte à outils PC build 13579**
- **Image de secours** : l'image choisie dans la galerie (par exemple `default_rgbdual2`) n'était pas retenue au lancement suivant de la version portable, et l'ancien logo Recalbox et fantômes revenait. Le choix est maintenant retrouvé à chaque lancement, les images importées sont conservées dans `%APPDATA%\RecalBoxDMD\default_images` et listées dans la galerie, et si l'image enregistrée a disparu le journal l'indique et le visuel par défaut est appliqué.
- **Onglet Playlist** : après « Supprimer », une fenêtre « Suppression terminée » affiche le résultat vérifié sur la carte ; chaque action de l'onglet est écrite dans le journal ; la suppression retire aussi les lignes correspondantes de `cache_master_gifs.dat`.

## 2026-10-25 (3) — Firmware v3.89, démon Raspberry Pi v3.67 : libellés de la section « Veille Recalbox » précisés ; tutoriel des marquees animés

**Firmware v3.89 · Démon Raspberry Pi v3.67**
- **Section « Veille Recalbox » (page Affichage)** : les libellés précisent désormais que, **case décochée, le DMD affiche la playlist avec les widgets et l'horloge selon vos réglages** (au lieu de « playlist simple »), pour la démo de jeux comme pour les clips vidéo ; case cochée (par défaut) : le marquee du jeu en cours. Aucun changement de comportement. ESP32 et Raspberry Pi.
- **Nouveau tutoriel** (FR/EN/ES, avec captures) : créer des marquees animés avec DMD GIF Creator (mode AUTO) et la boîte à outils, carte SD prête avec des `.raw565pack` : [docs/tutorials/animated-marquees.fr.md](docs/tutorials/animated-marquees.fr.md).

## 2026-10-25 (2) — Firmware v3.88, démon Raspberry Pi v3.66 et boîte à outils 13377 : le DMD reprend seul quand la page de configuration est fermée, envoi de dossiers de GIF au Pi

**Firmware v3.88 · Démon Raspberry Pi v3.66 · Boîte à outils PC build 13377**
- **Le DMD ne reste plus en mode configuration quand on ferme la page** (croix, fermeture du navigateur, plantage). La page prévient le DMD qu'elle part et il reprend 10 s plus tard ; un rafraîchissement (F5) ou le passage à une autre page de configuration annule cette reprise. Si le navigateur plante ou si le Wi-Fi coupe, le DMD reprend après 3 min sans signe de vie. Pas de reprise automatique pendant le premier démarrage, sur l'écran du point d'accès Wi-Fi ni pendant une génération de playlist ; les messages du toolkit et les envois de fichiers comptent comme de l'activité. Même comportement sur ESP32 et sur Raspberry Pi.
- **Boîte à outils, onglet Playlist : bouton « Envoyer au Pi (Wi-Fi)… »** (Raspberry Pi uniquement). Envoie des dossiers de GIF de l'ordinateur dans `gifs/` du Pi par Wi-Fi, sans sortir sa carte : même choix de dossiers que « Ajouter un dossier PC… », confirmation, progression et résumé. Un DMD ESP32 est refusé (copie sur sa carte SD). La carte du Pi n'accepte que l'ASCII : les accents des noms de dossiers et de fichiers sont convertis (é devient e) et le résumé les signale.

## 2026-10-25 — Firmware v3.87, démon Raspberry Pi v3.65 et boîte à outils 13277 : lien de téléchargement dans les avis de mise à jour

**Firmware v3.87 · Démon Raspberry Pi v3.65 · Boîte à outils PC build 13277**
- **Page web du DMD (ESP32 et Pi)** : les avis « scripts Recalbox » et « toolkit PC » ont maintenant un lien **« Télécharger le toolkit »** à côté de « Notes de version » (page de la dernière release), traduit comme le reste du bandeau.
- **Boîte à outils** : l'avis de nouvelle version affiche aussi **« Télécharger la dernière version »**, à côté de « Notes de version » et « GitHub ».

## 2026-10-24 (3) — Firmware v3.86, démon Raspberry Pi v3.64 et boîte à outils 13177 : mode Recalbox natif, Visual Pinball sur le Pi

**Firmware v3.86 · Démon Raspberry Pi v3.64 · Boîte à outils PC build 13177**
- **Mode Recalbox natif : retour à la playlist quand la Recalbox s'éteint ou ne répond plus.** Avant, l'écran restait sur la dernière image d'EmulationStation. Le DMD (ESP32 et Pi) rend maintenant l'écran à la playlist quand la Recalbox est éteinte (quelques secondes) ou ne répond plus à deux PING de suite (environ 30 s), et reprend le flux d'EmulationStation dès qu'il revient.
- **Mode natif (firmware) : l'animation de démarrage de fête se joue enfin.** La date n'était jamais mémorisée dans ce mode, donc aucune fête n'était détectée ; elle l'est maintenant (synchronisation de l'heure silencieuse). L'animation de fête joue dès le démarrage suivant celui qui a mémorisé la date.
- **Visual Pinball sur le Pi (mode normal et mode natif) : les tables s'affichent.** Deux causes côté Recalbox, corrigées par le script `dmd_vpx_config` v4 (installé par le Mode 9) : l'adresse du DMD dans la configuration de VPX pouvait être périmée, et Recalbox effaçait l'option du plugin DMD à chaque lancement de table. Le script prend l'adresse de l'option ZeDMD de Recalbox (ou du DMD qui répond) et remet l'option « DMD externe » sur ZeDMD avant chaque lancement ; il ne touche à rien si vous avez choisi un autre afficheur. Le script `marquee` v55 prévient le DMD à l'extinction.
- **Boîte à outils : lien « GitHub »** à côté de « Notes de version » dans l'avis de mise à jour.
- **À savoir — mise à jour en mode Recalbox natif.** Avec un firmware 3.84 ou plus ancien, la mise à jour depuis la page web échoue en mode natif (`echec:heure` : l'heure n'est pas synchronisée). Décochez *mode Recalbox natif*, **Enregistrer & Redémarrer**, lancez la mise à jour, puis recochez-le. Depuis la 3.85 (donc la 3.86), la mise à jour fonctionne directement.

## 2026-10-24 (2) — Boîte à outils PC build 13077 : textes traduits

**Boîte à outils PC build 13077**
- **Trois textes encore écrits en français sont maintenant traduits** (français, anglais, espagnol) : le dialogue de nouvel essai après un échec de copie sur la carte SD, le message d'erreur d'ouverture de l'aide et le titre d'erreur de la fenêtre des thèmes. Aucun autre changement par rapport au build 12977.

## 2026-10-24 — Firmware v3.83 et démon Raspberry Pi v3.63 : fuseau horaire dans « Réglages horloge », avis de mise à jour traduit, animations protégées

**Firmware v3.83 · Démon Raspberry Pi v3.63**
- **Fuseau horaire dans les réglages de l'horloge.** La page Horloge (ouverte par le bouton **« Réglages horloge »** de la page Widgets, anciennement « Choix d'horloge ») propose maintenant le fuseau horaire en première ligne ; c'est le même réglage que celui de la page Lieu.
- **Avis de mise à jour traduit.** Le bandeau qui annonce une nouvelle version (firmware, scripts, boîte à outils) restait dans la langue du chargement de la page, souvent le français : il suit maintenant le sélecteur de langue.
- **Animations de démarrage protégées.** Le dossier `gifs/_boot` est masqué de la liste des dossiers, la page web ne peut plus le supprimer, et seuls les six fichiers d'animation connus peuvent y être envoyés (Mode 19 de la boîte à outils). Les prochaines versions téléchargent leurs animations depuis le dossier `boot_anim/` du dépôt GitHub (`binaries/` reste réservé au firmware).

## 2026-10-23 (2) — Boîte à outils PC build 12977 : Mode 19, animations de démarrage par Wi-Fi

**Boîte à outils PC build 12977**
- **Nouveau Mode 19 — Animations de démarrage (Wi-Fi)** (catégorie « FIRMWARE DU DMD ») : envoie par Wi-Fi au DMD, **ESP32 ou Raspberry Pi**, l'animation par défaut Shan_ayA et les cinq animations de fête, téléchargées depuis GitHub. Chaque fichier est vérifié (taille et empreinte) après l'envoi ; ceux que le DMD possède déjà ne sont pas renvoyés ; un bouton redémarre le DMD pour voir l'animation. Les animations de fête demandent un firmware ESP32 3.67 ou plus (Raspberry Pi 3.62 ou plus).
- Les animations ont maintenant leur propre dossier `boot_anim/` sur GitHub (`binaries/` reste réservé au firmware ; l'ancienne copie est conservée pour les firmwares 3.63 à 3.82). Aide mise à jour. Aucun autre changement par rapport au build 12876.

## 2026-10-23 — Firmware v3.82 et démon Raspberry Pi v3.62 : liquide en bac, Sable 2, lava lamp, démarrage et alertes sur le Pi

**Firmware v3.82** (de la v3.68 à la v3.82)
- **Liquide dans un bac.** Le liquide est maintenant posé dans un bac (sol et deux parois, de la largeur de la dalle) sur une barre triangulaire au centre bas : le bac **bascule** à l'inclinaison maximale du liquide, avec une durée de phase tirée au démarrage (5 à 10 s) et une **vitesse tirée à chaque bascule** (angle maximal atteint puis pause, ou bascule interrompue avant). Les vagues frappent les parois et projettent des **éclaboussures** (jusqu'à 48 gouttes, d'autant plus nombreuses et vives que le front est rapide) pour les liquides fluides ; les liquides épais (sirop, cire, miel) **adhèrent** aux parois (ménisque, film qui s'écoule lentement).
- **Sable 2 refait** (comme une vraie machine à sable). Réserve hors écran, strates fines à quatre tons, une couleur lourde qui tombe en amas et une légère qui dérive en nuage (poids propre à chaque couleur et à chaque brèche), courant latéral propre à chaque brèche, brèches à durée de vie aléatoire (jusqu'à 6 en même temps), glissement des strates quand une couche lourde se pose sur une légère ; la dalle se remplit à environ 80 %.
- **Lava lamp à point chaud.** La chaleur part d'un point chaud au centre du fond et diffuse vers les bords : le centre s'anime d'abord, puis l'activité gagne les côtés, avec un halo de chaleur dans l'huile.

**Démon Raspberry Pi v3.62**
- **Mêmes ambiances que le DMD ESP32** : Sable 2, liquide en bac, lava lamp à point chaud (code identique, repris automatiquement du firmware).
- **Animation de démarrage et saisons.** Le Pi joue la même animation Shan_ayA que le DMD, et sa version de fête (Halloween, Noël, Nouvel An, Saint-Valentin, Pâques) selon la date. Elle est livrée avec la mise à jour du démon : rien à télécharger ni à régler. Routes `GET /boot-anim` et `GET /boot-season`, et envoi possible par le Mode 19.
- **Alertes d'état identiques au DMD** : « ni wifi / ni recalbox » (plus de réseau) et « RecalBox hors ligne » (deux PING sans réponse de suite), 5 s clignotantes puis reprise de la playlist ; « RecalBox connectée » sans smiley, centrée sur l'encre des lettres.

## 2026-10-22 (4) — Boîte à outils PC build 12876 : animations de démarrage dans le Mode 1

**Boîte à outils PC build 12876**
- **Le Mode 1 copie les animations de démarrage** sur la carte SD (`gifs/_boot/`) : celle par défaut Shan_ayA et les cinq de fête (Halloween, Noël, Nouvel An, Saint-Valentin, Pâques), téléchargées depuis GitHub et vérifiées (taille et empreinte) après la copie. Au mieux : si GitHub est inaccessible, le pipeline continue et le DMD les télécharge lui-même (firmware v3.67). Pas pour une carte de Raspberry Pi. Aucun autre changement par rapport au build 12775.

## 2026-10-22 (3) — Firmware v3.67 : animations de démarrage saisonnières

**Firmware v3.67**
- **Animations de démarrage saisonnières.** Autour de chaque fête, le DMD joue une version thématique de l'animation de démarrage Shan_ayA (nouvelles couleurs, décors, et une pupille en forme de cœur pour la Saint-Valentin), puis revient au logo par défaut. **Halloween** (15 oct. – 2 nov. : orange, pupille en fente, chauves-souris), **Noël** (10 – 26 déc. : rouge, neige), **Nouvel An** (27 déc. – 3 janv. : or, confettis et étoiles), **Saint-Valentin** (7 – 14 févr. : rose, cœurs) et **Pâques** (de 7 jours avant au lendemain du dimanche de Pâques, calculé chaque année : œufs). Les fenêtres entourent la date, ce n'est pas seulement le jour même.
- **Rien à régler.** Le DMD mémorise la date à chaque synchronisation de l'heure (il n'a pas d'horloge à l'allumage) et télécharge lui-même les fichiers saisonniers, en une fois, à partir de 21 jours avant une fête (2 essais par jour, silencieux si GitHub est inaccessible). Si un fichier manque, l'animation par défaut est jouée. L'animation ne se joue qu'à l'allumage : un DMD allumé en continu change au redémarrage suivant. Le Mode 1 de la boîte à outils PC copie aussi les fichiers saisonniers sur une carte SD neuve.
- **Page web.** Nouvelles routes de diagnostic : `GET /boot-season?d=AAAAMMJJ` (quelle animation serait jouée à cette date) et `GET /boot-anim?s=<fête>`.
## 2026-10-22 (2) — Firmware v3.66 : un redémarrage n'annule plus la mise à jour

**Firmware v3.66**
- **Corrigé — une mise à jour OTA annulée par un redémarrage.** Après une mise à jour, la nouvelle version restait « à vérifier » pendant 60 secondes, et tout redémarrage dans ce délai (bouton « Enreg. & Redémarrer » de la page web, appui sur le bouton, commande de la Recalbox) ramenait l'ancienne version. Un redémarrage **volontaire** valide maintenant la nouvelle version dès que le DMD fonctionne depuis au moins 20 secondes. Les vrais plantages au démarrage restent protégés : le retour automatique à l'ancienne version est conservé.
- **Résultat de la mise à jour honnête.** Si une ancienne version est en service alors que la dernière mise à jour annonçait une version plus récente, la page affiche désormais un échec explicite (« version plus ancienne en service ») au lieu d'un faux « réussi ». Ce second point ne joue qu'à partir d'un DMD déjà en 3.66.

## 2026-10-22 — Firmware v3.65 : animation de démarrage et messages d'état

**Firmware v3.65**
- **Animation de démarrage.** À l'allumage, le panneau joue une courte animation du **logo Shan_ayA** (le pseudo tourne autour de l'œil, la pupille le suit) ; le titre s'affiche par-dessus pendant 2,5 s, puis l'animation continue 2 s avant la suite normale du démarrage. Rien à installer à la main : au premier démarrage de ce firmware, si un WiFi est configuré, le DMD **télécharge lui-même l'animation** depuis GitHub (quelques secondes, panneau éteint ; contrôle SHA-256 et taille exacte ; 2 essais au plus). Le Mode 1 de la boîte à outils PC la copie aussi sur une carte SD neuve (`gifs/_boot/`). Sans le fichier, le titre classique s'affiche exactement comme avant.
- **Messages d'état.** Les smileys de « Recalbox connectée » et « hors ligne » disparaissent ; l'alerte « Pas de wifi / ni Recalbox » devient **« ni wifi / ni recalbox »** ; les lignes sont centrées sur les lettres elles-mêmes (un décalage de 2 pixels sur « ni wifi » disparaît).
- **Fiabilité.** Un envoi par la page web signale maintenant une erreur quand la carte SD interrompt une écriture, au lieu de répondre « OK » avec un fichier tronqué ; nouvelle route `GET /boot-anim` qui renvoie la taille et l'empreinte de l'animation.

## 2026-10-21 (3) — Boîte à outils PC build 12775 : logo Shan_ayA et lien de soutien

**Boîte à outils PC build 12775**
- Le texte « GUI - Shan_ayA 2026 » en bas de la fenêtre est remplacé par le lien **☕ Payez-moi un café** (bulle au survol, ouvre la page Buy Me a Coffee ; FR/EN/ES) et le **logo Shan_ayA** s'affiche à droite, par-dessus le fond du thème. Aucun autre changement par rapport au build 12675.

## 2026-10-21 (3) — Firmware v3.60 et démon Raspberry Pi v3.61 : pages web

**Firmware v3.60 · Démon Raspberry Pi v3.61**
- **Pages web.** Le bandeau d'avis (toolkit, firmware, scripts) commence désormais sous le sélecteur de langue et le lien Aide, qui en masquaient la fin sur écran étroit ; le soulignement du lien « Payez-moi un café » est plus aéré. Aucun changement de logique (le binaire du démon est identique à la 3.60).

## 2026-10-21 (2) — Démon Raspberry Pi v3.60 : bouton absent, pied de page

**Raspberry Pi**
- **Bouton absent ou faux appui.** Même correction que le firmware 3.59 : l'appui très long ne part qu'au relâchement, et les actions « redémarrer » et « secours Wi-Fi » venues du bouton sont ignorées dans les 5 minutes qui suivent le démarrage du démon.
- **Pages web.** Nouvelle image d'accueil, et mention « © Shan_ayA 2026 » avec un lien « Payez-moi un café » en bas de chaque page.
- Les sources du dossier `raspberry-pi/` correspondent exactement à cette version (elles incluent aussi la mise à jour depuis la page web, ajoutée en 3.59).

## 2026-10-21 — Firmware v3.59 : un bouton absent ne peut plus faire redémarrer le DMD

**Firmware v3.59**
- **Corrigé — redémarrages en boucle sur un DMD sans bouton physique.** Une carte SD copiée d'un DMD *avec* bouton (option activée, appui très long = redémarrer) dans un DMD *sans* bouton bouclait au redémarrage : la broche du bouton, flottante, passe à l'état bas pendant l'écran « RecalBox connectée ». L'appui très long ne part plus qu'au **relâchement**, l'état d'appui est remis à zéro quand la broche est bloquée, et un **coupe-boucle** ignore le bouton pour tout le démarrage qui suit un redémarrage déclenché par le bouton moins de 5 minutes après le boot. Une mise à jour OTA n'est plus annulée par ce faux appui.
- **Pages web.** Nouvelle image d'accueil, et mention « © Shan_ayA 2026 » avec un lien « Payez-moi un café » en bas de chaque page (sous l'image d'intro sur l'accueil).
## 2026-10-20 (2) — Démon Raspberry Pi v3.59 : mise à jour depuis la page web

**Raspberry Pi**
- **Mise à jour du démon depuis la page web** (page *Réglages*) : avis quand une version plus récente est publiée (release `pi-v…`), bouton **Mettre à jour maintenant** ; téléchargement depuis GitHub, empreinte SHA-256 vérifiée, installation, redémarrage du service, **retour automatique à la version précédente** si le démarrage échoue. `config.ini` et le contenu de la carte ne sont jamais touchés. Un Pi en 3.58 passe une première fois en 3.59 par le Mode 17.
## 2026-10-20 — Version Raspberry Pi (démon pi-v3.58)

**Raspberry Pi**
- **Le DMD sur Raspberry Pi 3B** (validé) avec deux dalles P5 : même protocole, mêmes scripts Recalbox, même carte SD, mêmes pages web, widgets, thèmes de logos, horloge, scores, mode Pinball et mode natif Recalbox que l'ESP32. Démon C++ sous **GPL-2.0+** (lié à rpi-rgb-led-matrix), sources dans `raspberry-pi/`, binaire et charge utile dans la release `pi-v3.58`. Pi 4 / 400 / CM4 / Pi 2 : réglage automatique de `gpio_slowdown` selon le modèle, **non testé**. Voir [RASPBERRY-PI.fr.md](RASPBERRY-PI.fr.md).

**Boîte à outils PC build 12675**
- **Cible Raspberry Pi** : **Mode 1** tout-en-un depuis une carte vierge, **Mode 16** (préparer la carte, remplace Raspberry Pi Imager), **Mode 17** (installer / mettre à jour). Le logiciel du Pi est téléchargé depuis GitHub (SHA-256 vérifié).
- **Mode 18 — Cartes texte seules** : régénère uniquement les cartes texte des jeux sans image. Les jeux sans logo reçoivent une carte texte (style sobre sur fond sombre) ; les non-jeux sont exclus.
- **Conversion fidèle à l'original** : pixel-perfect, avec repli à l'échelle exacte quand le diviseur entier rapetisse le logo de plus de 3 %. Les scrapes illisibles sont réparés ou signalés.
- Profil Recalbox **« 11.x-10.x »** (ex « 10.x »). Alerte avant conversion : la description affichée sur le DMD est dans la langue du scrape Recalbox. Boutons **Rafraîchir** pour la détection des cartes SD, panneau de copie SD qui n'est plus rogné, Stop de la copie, popup d'erreur grave.

## 2026-10-20 — Firmware v3.58 : messages en surimpression plus grands et de même taille, « RecalBox connectée » clignote

**Firmware v3.58**
- **Messages en surimpression.** Tous les messages dessinés par-dessus l'image (RecalBox connectée, hors ligne, pas de Wi-Fi, alertes RetroAchievements…) ont maintenant la même taille en français, anglais et espagnol, aussi grands que la dalle le permet (réduits seulement si une langue déborderait).
- **« RecalBox connectée ».** Le message reste 5 secondes sur l'image par défaut en **clignotant**, puis le logo reste seul.
- **Réglages par défaut.** Le **mode Pinball (VPX)** et les **alertes RetroAchievements** sont cochés par défaut, comme sur la version Raspberry Pi (un `config.ini` sans la clé = actif ; `feat_vpinball_dmd=0` / `feat_ra_window=0` les désactive).
## 2026-10-18 (2) — Firmware v3.56 : pastille « Mise à jour » sur le bouton Réglages

**Firmware v3.56**
- **Pastille « ⬆ Mise à jour ».** Quand un firmware ou un lot de scripts Recalbox plus récent est publié, une pastille orange s'affiche maintenant sur le bouton **Réglages** de la page d'accueil et sur le lien Réglages du menu de chaque page (en français, anglais ou espagnol), en plus de la barre d'avis. La barre garde sa vérification toutes les 5 minutes de la v3.55.
## 2026-10-18 — Firmware v3.55 : les avis de mise à jour apparaissent tout de suite sur toutes les pages

**Firmware v3.55**
- **Corrigé — pas d'alerte de mise à jour sur la page d'accueil.** La barre d'avis affichée sur toutes les pages (firmware, scripts Recalbox, toolkit PC plus récent) ne relisait la version publiée que toutes les 6 heures : un nouveau firmware était annoncé sur la page *Réglages* (qui vérifie à chaque fois) mais pas sur les autres. La barre revérifie maintenant toutes les 5 minutes.
## 2026-10-17 (2) — Firmware v3.54 et boîte à outils PC build 12572 : les avis de mise à jour ne demandent plus de Mode 9

**Firmware v3.54**
- L'avis de mise à jour du firmware (page *Réglages*) ne demande plus de lancer un **Mode 9** après chaque mise à jour — les scripts Recalbox ne changent pas à chaque firmware. La consigne Mode 9 n'apparaît plus que dans l'avis **scripts Recalbox**, affiché quand un nouveau lot de scripts est publié. Cet avis est désormais indépendant de l'avis firmware (il était masqué tant qu'un firmware plus récent était annoncé).

**Boîte à outils PC build 12572**
- Même changement dans la fenêtre d'avis du toolkit : la phrase « faites aussi un Mode 9 » n'est plus ajoutée à chaque avis firmware ; seul l'avis scripts la porte.
## 2026-10-17 — Firmware v3.53 et boîte à outils PC build 12472 : 10 événements de compte à rebours, avis de mise à jour avec notes de version

**Firmware v3.53**
- **Compte à rebours : 10 événements** (au lieu de 5), chacun avec une case **Actif** pour le mettre en veille sans l'effacer, et des noms jusqu'à 40 caractères : un nom de plus de 14 caractères défile désormais dans le widget. Une ligne incomplète (nom sans date, date sans nom, année hors 2000–2100) déclenche une alerte au lieu d'être ignorée en silence.
- **Corrigé — le fond ne suivait pas la playlist.** Choisir une playlist pouvait laisser le fond sur *Widgets seuls* quand une page *Widgets* restait ouverte dans un autre onglet (elle effaçait le choix). Une page n'écrit plus que ce qu'elle a elle-même modifié.
- **Corrigé — même température pour tous les lieux dans l'aperçu météo.** Les valeurs météo gardées n'étaient pas liées à leur lieu, et l'aperçu utilisait le lieu enregistré au lieu de celui saisi dans la page *Lieu*. Les deux sont corrigés.
- **Accueil et Réglages.** Une page d'accueil ouverte en tapant l'adresse met maintenant le DMD en mode configuration (la requête spéculative du navigateur était ignorée et l'appel qui suivait utilisait la mauvaise méthode). L'accueil reçoit *Enreg. & Redémarrer* et *Reprendre DMD* ; les Réglages reçoivent *Reprendre DMD*.
- **Avis de mise à jour.** Les avis firmware et scripts ont un lien **Notes de version** ; en le survolant, une bulle affiche les dernières entrées du changelog. Les pages web affichent aussi un avis (à fermer) quand un toolkit PC plus récent est publié.

**Boîte à outils PC build 12472**
- Tous les avis de mise à jour (toolkit, firmware, scripts Recalbox, thèmes de citations) passent maintenant par une seule fenêtre à boutons nommés, avec un lien **Notes de version** et les dernières entrées du changelog dans une bulle au survol. Aide intégrée mise à jour.
## 2026-10-15 — Firmware v3.52 et boîte à outils PC build 12372 : installation neuve, widgets par défaut, playlist ⇄ fond

**Firmware v3.52**
- **Installation neuve corrigée.** Un `config.ini` absent est maintenant créé (la page AP annonçait « OK » et bouclait sans rien écrire) ; une erreur claire s'affiche si la carte SD est absente ou protégée ; la liste des réseaux Wi-Fi n'est plus vide au premier appui.
- **Premier démarrage.** La configuration web est toujours imposée. Réglages proposés quand ni playlist ni widget n'est défini : **widgets seuls + horloge aléatoire** (durées : horloge 60 s, date 10, éphéméride 15, compte à rebours 10, météo 15).
- **Règle de démarrage.** Après le premier démarrage, la configuration web n'est imposée que s'il n'y a rien à afficher : *widgets seuls* sans widget, ou *playlist de GIFs* sans playlist. L'IP Recalbox n'est plus exigée.
- **Playlist ⇄ fond.** Choisir une playlist passe le fond sur *Playlist de GIFs* ; choisir *Widgets seuls* désélectionne la playlist (mémorisée) ; repasser en playlist la réactive (le DMD redémarre pour la charger). *Widgets seuls* est refusé si aucun widget n'est sélectionné.
- **Les sous-menus gardent vos réglages.** Lieu, événements, couleurs d'horloge et widgets conservent les modifications non enregistrées ; **un seul Enregistrer, de n'importe quelle page, enregistre tout**.
- L'aperçu météo / éphéméride sans lieu propose d'en choisir un ; cliquer sur une couleur désactive *Auto* ; l'aperçu de luminosité ne modifie plus le réglage enregistré ; la page Wi-Fi indique *MQTT/UDP* ; la fenêtre d'aide de première connexion est réécrite.

**Boîte à outils PC build 12372**
- **Aperçus au survol** dans le menu *Download from GitHub* (Modes 2, 11, 13, 15) ; le **Mode 15 indique** ce qu'il a copié ; le bouton **Quitter** ne sort plus de la zone d'affichage dans l'onglet Avancé ; aide intégrée à jour.

## 2026-10-15 — Boîte à outils PC, build 12072 : thèmes de citations (Mode 15), plusieurs Recalbox, nouveaux noms de fichiers

- **Mode 15 — thèmes de citations prêts à l'emploi** (français, anglais, espagnol) : 15 thèmes de 50 entrées publiés sur GitHub, listés avec leur état sur votre carte SD (à installer / à jour / mise à jour disponible / modifié par vous), installés à la demande avec vérification de la somme de contrôle ; un fichier modifié est sauvegardé avant d'être remplacé et rien n'est supprimé. Le **Mode 1** le propose avec un aperçu de chaque thème ; la boîte à outils annonce au lancement les nouvelles révisions du paquet.
- Les Modes 1 et 9 acceptent **plusieurs Recalbox** (jusqu'à 4) pour la bascule automatique du firmware 3.x.
- Aide intégrée mise à jour (Modes 1 et 15, FR/EN/ES) ; les fenêtres du Mode 14 et du choix de mise à jour étaient illisibles en thème sombre (corrigé).
- Fichiers de release renommés `RecalBoxDMD_Toolkit_<build>_Setup.exe` / `_Portable.exe` / `_Source.zip` ; les binaires du firmware sont publiés sans version dans leur nom (`binaries/RecalBoxDMD_app.bin`, `RecalBoxDMD_merged.bin`).

## 2026-10-15 — Firmware v3.50 : widgets, ambiances, nouvelles horloges, plusieurs Recalbox, page Réglages, bouton physique

**Ajouté**
- **Widgets** (page *Widgets*) : date, éphéméride, compte à rebours, météo, ambiance (8 styles), citations et quiz, et trois widgets Recalbox (challenge, récompenses, santé), mélangés à la playlist de GIF — *désactivé / à la place de l'horloge / en plus*, déclencheur tous les N GIF ou N minutes, ou **widgets seuls** (aucun GIF). Un bouton **Aperçu** joue n'importe quel widget tout de suite.
- **Ciel** qui suit le vrai lever/coucher du soleil de votre lieu et la météo en direct derrière les widgets date, météo, éphéméride et compte à rebours.
- **5 nouvelles horloges animées** : Plasma, Life, Stars, Rain, Lava.
- **Citations et quiz** : 4 formats de ligne dont un quiz à 3 choix (décompte, bonne réponse qui reste affichée), création / modification / import / suppression des thèmes depuis la page web, fonds illustrés (embarqués dans le firmware, écrits sur la SD s'ils manquent).
- **Widgets Recalbox** alimentés par `dmd_rbwidgets` (script Recalbox, UDP `CMD=rbw` toutes les 2 min), chacun avec un fond illustré ; récompenses 8 s par page, durées par défaut 15 / **30** / 15 s.
- **Plusieurs Recalbox, un seul DMD** : jusqu'à 4 IP (`recalbox_ips`, `recalbox_target`), bascule automatique sur la première qui répond, paquets de l'autre Recalbox listée ignorés ; Modes 1 et 9 de la boîte à outils PC acceptent plusieurs IP.
- **Bouton physique** (GPIO 21) : appui court / double / long / très long, chacun lié à une action depuis la page *Bouton*.
- **Page ⚙ Réglages** (juste après *Accueil* dans le menu) : luminosité, démarrage silencieux, mode Pinball, alertes RetroAchievements, mode Recalbox natif et version du firmware avec son bouton *Mettre à jour* (OTA), sortis de la page d'accueil — qui devient un **menu seul**.
- **Bandeau de mise à jour en haut de chaque page** : un firmware plus récent (lien vers *Réglages*) et / ou un **lot de scripts Recalbox** plus récent (lien vers la boîte à outils PC, qui les installe : Mode 9) sont annoncés quelle que soit la page ouverte. Vérifié par votre navigateur — le DMD n'a besoin d'aucun accès Internet — au plus toutes les 6 heures.
- **Quiz** : une réponse longue passe désormais sur **2 lignes** au lieu d'être coupée.
- **Thèmes de citations prêts à l'emploi** (**Mode 15** de la boîte à outils) : 15 thèmes de 50 entrées — citations célèbres, biscuit chinois, blagues, devinettes, quiz rétrogaming — en **français, anglais et espagnol**, publiés sur GitHub (`widgets/quotes/`). Le Mode 15 les liste avec leur état sur votre carte SD (à installer / à jour / mise à jour disponible / modifié par vous), installe ceux que vous cochez (somme de contrôle vérifiée, un fichier que vous avez modifié est sauvegardé avant d'être remplacé, rien n'est jamais supprimé), et la boîte à outils prévient au lancement quand une nouvelle révision est publiée. Le **Mode 1** le propose aussi, avec un aperçu de chaque thème.

**Modifié**
- Les pages web sont envoyées avec un délai d'absence de progrès borné (2 s) au lieu de figer la boucle principale jusqu'à 19 s sur un client lent.
- Le widget *Statistiques* est retiré.
- Les pages web partagent leur style, l'aide, les traductions et une file d'attente des requêtes via deux fichiers mis en cache (`/cfg.css`, `/cfg.js`) : pages plus légères de 20 à 60 % et le navigateur interroge le DMD **une requête à la fois**.
- Une page web demandée pendant un widget ou l'horloge **les arrête d'abord et libère leur mémoire, puis est servie** — le mode web config décharge ce qu'il peut avant d'ouvrir une page.
- Les listes de dossiers et de playlists se chargent **environ 16 fois plus vite** (noms lus directement dans le répertoire de la SD).
- Le raccourci *Continuer* de la page d'accueil est supprimé.

**Corrigé**
- **Fiabilité de `config.ini`** : écritures atomiques avec réparation au démarrage ; sauvegardes vérifiées avant de répondre *OK* ; champs Wi-Fi / playlist vides refusés ; réglages Wi-Fi appliqués seulement par une page *Wi-Fi* chargée (des brouillons périmés du navigateur pouvaient couper le Wi-Fi et l'IP fixe) ; **le mode widgets seuls, le déclencheur, l'ordre et le nombre d'extras n'étaient jamais écrits** dans `config.ini` et revenaient aux valeurs par défaut à chaque redémarrage.
- Widgets à ciel sautés (« ciel impossible (tas) ») après une sauvegarde : l'allocation retente avec des bandes plus fines.
- **« Impossible de charger la configuration » et enregistrements qui n'aboutissaient pas** : la mémoire statique avait dépassé un seuil (≈ 90 Ko) avec les ambiances liquide / sable, après quoi le serveur web ne pouvait plus émettre. Les tampons des widgets ne sont plus alloués que pendant l'affichage d'un widget (mémoire statique 98 → 88 Ko) et libérés à l'ouverture de la config web.
- **Gel du Wi-Fi lors d'une rafale de chargements de pages** (une page était servie depuis un widget en cours avec trop peu de mémoire libre).
- La pile de la tâche principale passe à 12 Ko (8 Ko débordaient pendant les widgets), et les connexions inactives du navigateur sont abandonnées après 0,6 s au lieu de 5 s.

## 2026-10-12 — Firmware v2.64 : choix des thèmes d'horloge du tirage aléatoire

- **Horloge : thèmes admis au tirage.** Quand le thème est *Aléatoire*, la page Horloge affiche 10 cases à cocher (une par thème) : l'horloge ne tire que parmi les thèmes cochés (au moins un). Un thème fixe reste inchangé ; par défaut tous les thèmes sont admis.
- **Pas deux fois le même thème d'affilée.** Le tirage mémorise désormais le dernier thème d'une apparition de l'horloge à la suivante (la règle ne jouait pas entre deux apparitions successives).

## 2026-10-11 (2) — Firmware v2.61 : mode Recalbox natif, Visual Pinball via ZeDMD WiFi (lot de scripts 5)

- **Mode Recalbox natif** (nouvelle case dans la page web du panneau, section propre sous *Affichage*). Recalbox 11 sait piloter un DMD lui-même : cochez la case et le panneau se comporte comme un **ZeDMD WiFi** — Recalbox décide de tout ce qui s'affiche (marquee du système et du jeu, tables Visual Pinball et, dans l'alpha Patreon de Recalbox 11, hi-scores et RetroAchievements). Décochez : toutes les fonctions du firmware reviennent exactement comme vous les aviez réglées (playlist de veille, horloge, fiches infos, RB Challenge, commandes des scripts). Renseignez l'adresse du DMD dans les réglages DMD de Recalbox (*ZeDMD WiFi*).
- **Visual Pinball sur le DMD en mode natif.** La configuration de Visual Pinball de Recalbox ne transmet pas l'adresse du ZeDMD WiFi à l'émulateur ; le script `dmd_vpx_config` (v3, **lot de scripts 5 — lancez une fois le Mode 9 de la boîte à outils**) recopie désormais le réglage `dmd.zedmd.wifi` de Recalbox quand *external DMD : zedmd* est choisi dans les options de Visual Pinball de Recalbox. Mesuré : environ 100 images par seconde depuis une table.
- **Dernière image conservée.** En mode natif, le panneau réaffiche au redémarrage la dernière image vue pendant la navigation (elle n'est pas sauvegardée pendant une partie).
- **Corrections trouvées en test sur matériel :** la réception du flux ZeDMD pouvait se figer (remplacée par un socket classique : le passage marquee ↔ table est immédiat) ; le panneau n'entre plus en mode configuration quand le navigateur ne fait que *précharger* l'adresse que vous tapez ; la page Wi-Fi remplit l'IP fixe, la passerelle, le masque et les DNS depuis la connexion actuelle et refuse une IP fixe incomplète (elle provoquait *IP CFG ERR* au redémarrage) ; la page web affiche de nouveau son message sur le panneau et restaure l'image ensuite.
- Aussi dans cette version : l'option expérimentale *Alertes RetroAchievements d'ES* (mode normal, désactivée par défaut).

## 2026-10-11 — Boîte à outils PC, build 11469 : compatibilité Recalbox 11, logos plus nets et plus fidèles

- **Logos réduits comme le fait Recalbox 11 sur son propre DMD (rendu 21).** Recalbox 11 sait piloter un DMD nativement : EmulationStation rastérise chaque logo directement à la taille de l'écran, avec un anti-aliasing exact. La boîte à outils réduit maintenant les logos de la même façon (aire exacte) au lieu de forcer chaque LED à tout ou rien : les lettres ne sont plus déformées, les petits textes et les détails gardent leurs niveaux de gris. Tout le paquet de logos (11 thèmes) et les images par défaut ont été reconstruits.
- **Contours sombres restés sombres.** Dans *Multi-game compilation*, *Board game*, *Rhythm & music*, *Platformer* et *Platform shooter*, le contour est bleu foncé, violet ou brun, pas noir ; il était éclairci jusqu'à ressembler aux lettres. Il reste maintenant presque noir, les lettres se détachent.
- **Trois logos qui manquaient.** *recalboxtv*, *online* (Recalbox Online) et *wheel* (volant), présents dans la Recalbox 11.0-patron-1.1 mais pas dans l'archive de la 11.0-patron-1, font maintenant partie de la boîte à outils et du paquet (aussi en images par défaut).

## 2026-10-11 — Boîte à outils PC, build 11369 : texte fin lisible, logos Recalbox 11, repli GitLab

- **Les traits fins ne sont plus coupés en tirets (rendu 19).** Les traits plus fins qu'environ une demi-LED (texte fin comme *TECHNOLOGIES*, *MULTIPLE ARCADE MACHINE EMULATOR*, *PlayStation Portable*, contours comme l'ellipse de PC Engine) sont légèrement épaissis avant la réduction. Mesuré sur 311 logos : **88 LED isolées allumées en trop avant, 16 maintenant**. Les gros traits et les aplats ne sont pas touchés.
- **Logos de Recalbox 11.0-patron-1.** Les logos intégrés à Recalbox viennent maintenant de la 11.0-patron-1 : **32 nouveaux systèmes** (Sega Model 1 / 2, Namco System 22, Hyper Neo Geo 64, Jaguar CD, N-Gage, Game.com, Archimedes, FM Towns…), logos existants inchangés. Les images par défaut les incluent.
- **Repli GitLab.** GitLab répond depuis le 10/10 à la demande de version des thèmes propres à Recalbox par une page de protection anti-robot (HTTP 403) ; la boîte à outils lit maintenant la version sur la branche principale, donc *recalbox-next* et *recalbox-240p* restent listés dans le Mode 12 même sans cache local.

## 2026-10-09 — Boîte à outils PC, build 11269 : copie sur la carte SD plus sûre, colonne *Langues | zones* plus claire

- **Copie sur la carte SD avec reprise.** Dans le Mode 12, chaque thème est maintenant **préparé dans le dossier de travail de la boîte à outils, puis copié sur la carte SD**. Si la copie est interrompue (carte retirée, erreur d'écriture, plantage), rien n'est perdu : le bouton **Copier vers la SD (n)** — grisé quand rien n'attend — reprend là où elle s'est arrêtée, et la carte n'affiche jamais un thème à moitié écrit comme à jour (le marqueur de version est écrit en dernier, l'ancien retiré avant). Les thèmes préparés lors d'une session précédente sont listés à l'ouverture de la fenêtre.
- **Colonne Langues | zones** (anciennement *Variantes*) : elle liste **toutes** les langues et zones proposées par un thème, base anglais / US comprise (par exemple *en, fr | us, eu, jp*).
- Docs : la page d'accueil et le README présentent maintenant les **mises à jour du firmware par Wi-Fi** (plus de câble USB depuis le firmware 2.44 : page web de configuration, téléphone compris, et Mode 14 de la boîte à outils).
- **Corrections de logos (rendu 16)** : **Data East Classics** manquait dans les images par défaut (il existe sous un nom avec une espace insécable, celui qu'envoie Recalbox) — ajouté ; le contour sombre des genres chargés (*Platformer*, *Platform Shooter*, *Board Game*, *Multi-game Compilation*) est maintenant presque noir pour que les lettres ressortent ; *SNK Classics* n'a plus de point blanc dans le A ; *Atari ST* perd la marque ® qui apparaissait comme un carré lumineux ; **Philips Videopac G7000** — la variante européenne de l'Odyssey 2 est maintenant trouvée (le thème l'écrivait sous un autre nom que celui qu'envoie Recalbox), et les autres logos de région intégrés à Recalbox (par exemple *Genesis* pour les États-Unis) sont installés aussi.
- **Logos plus nets (rendu 18)** : la réduction vers 128×32 a été refaite. Mesuré sur 74 logos, **34 % des LED de bord étaient à moitié allumées** (trait flou) avec la méthode précédente ; elles ne sont plus que **10 %**, sans changer la quantité de matière allumée (1,02 × la moyenne simple) et en **conservant les traits très fins** au lieu de les perdre. Chaque LED prend la couleur de la matière allumée de son bloc, et seules les LED de bord d'une forme pleine sont tranchées (allumée ou éteinte). En prime, la conversion d'un thème est environ **10 fois plus rapide** (un thème entier en quelques secondes) et le symbole Atari garde ses bras fins. Les images par défaut et le paquet de 11 thèmes ont été régénérés.

## 2026-10-08 — Boîte à outils PC, builds 10768 → 11169 : logos du DMD plus proches de ce qu'affiche la Recalbox, Mode 12 plus rapide

- **Thèmes propres à Recalbox** (*recalbox-next*, le thème par défaut, et *recalbox-240p*) : la boîte à outils convertit aussi les logos **intégrés à Recalbox** (genres, Favoris, Dernier joué, Ports…) avec leurs variantes françaises. Les logos de genre suivent la langue de votre Recalbox (*Multijoueur* au lieu de *Multiplayer*) et les logos propres à une région (Super Nintendo EU / JP / US) suivent votre région. Les deux thèmes sont dans le paquet GitHub, qui contient maintenant **11 thèmes**.
- **Logos plus nets et plus lisibles** : réduction « pixel art » (Kopf et al. 2013) au lieu d'une simple moyenne ; « 240p TEST SUITE » lisible ; variantes du Theme Studio (`<path.fr>`, `<path.EU>`) détectées. Une **plaque** sombre derrière du texte blanc reste noire (Dragon 32, Lynx, *CLASSICS* de Midway / Sammy, VIC-20, Textual Adventure, hibou de BBC Micro) ; un **contour** sombre reste un gris foncé visible au lieu de devenir un halo blanc ; le **dégradé de Dashboard-X** est de retour ; les bleus purs restent bleus (Vectrex, lutro, SAM Coupé) ; retouches pour EXL100, Mitchell et ScummVM.
- **Le rendu ayant changé (rendu 15), les thèmes déjà convertis apparaissent *à mettre à jour* dans le Mode 12** — un seul *Mettre à jour les périmés* suffit.
- **Mode 12 (build 11169)** : un thème dont la version est celle du paquet GitHub se met à jour en **téléchargeant les logos tout prêts** (quelques secondes) au lieu de le convertir (plusieurs minutes) ; il convertit depuis votre Recalbox seulement si la version diffère, si le thème n'est pas dans le paquet ou si ses logos ont été modifiés. Une **barre de progression** montre l'avancement, chaque thème passe à *À JOUR* dès qu'il est terminé, et le message de vérification de la carte SD précise que les thèmes installés sur la Recalbox sont comparés à la Recalbox (la référence).
- **Modes 12 / 13** : le thème actif de votre Recalbox est proposé en premier ; une seule question à la fois ; vérification plus rapide. Le **Mode 9** propose de redémarrer la Recalbox une fois les scripts installés ; la fausse alerte *scripts à mettre à jour* est corrigée (`dmd_udp_resync` v13 — réinstallez les scripts avec le Mode 9).
- Détail du comportement du Mode 12 : onglet Aide (*Thèmes Recalbox*).

## 2026-10-05 (2) — Firmware v2.47 : nouvelle option « Langue prioritaire » pour le suivi du thème

- **Nouveau** : page de configuration web, section « Thème Recalbox » : une nouvelle case **Langue prioritaire (thème sans variante)**, **décochée par défaut** (rien ne change). Cochée, si le thème n'a pas de variante pour la langue de la Recalbox (par exemple Midnight en espagnol), le DMD préfère l'image par défaut traduite (française ou espagnole, installée par le Mode 2 de la boîte à outils) au logo de base du thème, souvent en anglais. Le DMD peut alors différer de l'écran de la Recalbox. Une variante de langue fournie par le thème reste toujours prioritaire. Elle s'applique au prochain changement de système.
- Mise à jour depuis la page de configuration web (bouton **Mettre à jour maintenant (Wi-Fi)**) ou la boîte à outils PC (**Mode 14**). Rien à réinstaller sur la carte SD.

## 2026-10-05 (1) — Firmware v2.46 : le DMD affiche ce que la Recalbox affiche

- **Changement** : l'ordre de choix des logos redevient celui de l'écran de la Recalbox. Pour un système, le DMD utilise, dans cet ordre : le logo du thème pour votre **langue**, puis pour votre **région**, puis le **logo de base** du thème. L'image par défaut traduite (français, espagnol) n'est utilisée que si le thème n'a **aucun logo** pour ce système. Cela annule la v2.45, qui plaçait l'image par défaut traduite avant les logos de base du thème et pouvait rendre le DMD différent de l'écran de la Recalbox.
- Conséquence : avec un thème sans variante pour votre langue, le DMD affiche le même logo (souvent en anglais) que l'écran de la Recalbox. Les auteurs de thèmes peuvent ajouter des variantes de langue (`path.fr`, `path.es`, `path.en`) et les deux écrans suivent.
- Mise à jour depuis la page de configuration web (bouton **Mettre à jour maintenant (Wi-Fi)**) ou la boîte à outils PC (**Mode 14**). Rien à réinstaller sur la carte SD. Les images par défaut de `systems/_defaults/es` et `fr` ont aussi été refaites (nouveaux logos, plus de fautes de texte) : lancez le **Mode 2** pour les actualiser.

## 2026-10-04 (9) — Firmware v2.45 : les images Favoris / Dernier joué / genres traduites passent avant celles, en anglais, du thème

- **Correction** : avec une langue de Recalbox qui a des images par défaut traduites (français, espagnol) et un thème qui fournit ses propres logos *Favoris*, *Dernier joué* ou de genres **sans variante pour cette langue** (par exemple Midnight en espagnol : il n'existe qu'une variante française), le DMD affichait le logo anglais du thème alors que l'image traduite était sur la carte SD. L'image traduite est maintenant utilisée ; les consoles gardent le logo du thème, et une variante de langue fournie par le thème reste prioritaire (Midnight en français est inchangé pour Favoris et Dernier joué).
- Mise à jour depuis la page de configuration web (bouton **Mettre à jour maintenant (Wi-Fi)**) ou la boîte à outils PC (**Mode 14**). Rien à réinstaller sur la carte SD.

## 2026-10-04 (8) — Firmware v2.44 et boîte à outils PC build 10567 : mise à jour du DMD par Wi-Fi

- **Nouveau** : le DMD se met désormais à jour tout seul depuis GitHub. L'avis « nouvelle version disponible » de sa page web propose un bouton **Mettre à jour maintenant (Wi-Fi)**, et la boîte à outils PC un nouveau **Mode 14 — Firmware du DMD (Wi-Fi)**, qui trouve le DMD, compare les versions et lance la mise à jour. Le DMD télécharge lui-même le firmware (environ 2 minutes, écran éteint pendant ce temps, plusieurs redémarrages), vérifie sa taille et son SHA-256 avant de l'installer et revient seul à l'ancien firmware si le téléchargement échoue ou si le nouveau ne démarre pas.
- **Une réinstallation USB est nécessaire pour passer à la 2.44** (Web Installer) : la répartition de la mémoire flash a changé (deux emplacements de firmware au lieu d'un). Votre `config.ini` et la carte SD ne sont pas touchés ; ensuite, plus de câble. Voir [Mise à jour](UPGRADING.fr.md). Compilation personnelle : schéma de partition **Minimal SPIFFS (1.9MB APP with OTA/190KB SPIFFS)**.
- **Retiré** : le port série Bluetooth classique (désactivé par défaut, ~660 Ko de flash et ~40 Ko de RAM). Le DMD dispose maintenant d'environ 58–72 Ko de mémoire libre en fonctionnement normal au lieu de 12–24 Ko.

## 2026-10-04 (7) — Firmware v2.43 : les logos de thème Recalbox suivent aussi sur les systèmes de genre

- **Correctif** : sur Recalbox 10.1, les systèmes de genre (Sports, Stratégie, Plateforme action…) et des systèmes virtuels comme *Derniers joués* gardaient les images par défaut du DMD même avec un thème sélectionné. EmulationStation les annonce sous le nom `genre-<nom>` mais cherche leur logo de thème sous `auto-<nom>`. Le DMD essaie maintenant `auto-<nom>` quand le thème n'a pas de logo sous le nom annoncé (variantes de langue et de région comprises). Rien à réinstaller : les paquets de thèmes contiennent déjà ces logos (Midnight fournit par exemple `auto-sports`, `auto-strategy`…).
- Mise à jour depuis la page de configuration web (avis « nouvelle version disponible ») ou l'installeur web.

## 2026-10-04 (6) — Firmware v2.42, script v11 : la vérification de mise à jour couvre aussi les scripts Recalbox

- **Nouveau** : la page web du DMD et la boîte à outils PC (build `10466`, au démarrage) vous préviennent aussi quand les **scripts Recalbox** ne sont pas à jour, et vous disent quoi faire : **lancez la boîte à outils PC et faites un Mode 9, puis redémarrez la Recalbox**. L'avis de nouveau firmware le rappelle aussi.
- Comment : les scripts (`dmd_udp_resync` v11, à réinstaller avec le **Mode 9**) annoncent leur numéro au DMD, qui l'affiche sur sa page web et le donne à la boîte à outils en Wi-Fi. Rien n'est lu sur la Recalbox elle-même. Les scripts antérieurs à la v11 n'annoncent rien : le DMD les reconnaît une fois la Recalbox allumée depuis une minute et demie.
- Mettez à jour le firmware depuis la page de configuration web ou l'installeur web, puis faites un **Mode 9** une fois.

## 2026-10-04 (5) — Firmware v2.41 et script v10 : « Reprendre DMD » affiche l'état courant de la Recalbox

- **Correctif** (script `dmd_udp_resync` v10 — à réinstaller avec le **Mode 9**, puis redémarrer la Recalbox) : après **Reprendre DMD**, le DMD pouvait rester sur un écran vide tant que vous ne bougiez pas dans la Recalbox. Quand la Recalbox affichait un **système** (et non un jeu), elle répondait « playlist ». Elle envoie maintenant le système courant : son logo s'affiche tout de suite.
- **Firmware** (v2.41) : fermer ou quitter la configuration web ne force plus l'écran de configuration une fois le DMD repris ; un aperçu d'horloge lancé après la reprise ne reste plus figé à l'écran.
- Mise à jour depuis la page de configuration web (avis « nouvelle version disponible ») ou l'installeur web.

## 2026-10-04 (4) — Firmware v2.40 : la configuration web garde vos modifications d'une page à l'autre

- **Correctif** : dans la configuration web du DMD, un réglage modifié sur une page (par exemple le **mode Pinball** sur l'accueil) était perdu si l'on appuyait sur Enregistrer depuis une autre page. Désormais les modifications faites sur n'importe quelle page sont conservées pendant que vous naviguez, et **un seul Enregistrer / Enreg. & Redémarrer (depuis n'importe quelle page) les enregistre toutes**.
- Quand vous quittez avec **Reprendre DMD** ou **Redémarrer** alors que des modifications ne sont pas enregistrées, une boîte de dialogue vous le signale et propose **Enregistrer** / **Quitter quand même** (ou Annuler). Rien d'autre ne vous interrompt : passer d'une page à l'autre reste libre.
- Mise à jour depuis la page de configuration web (avis « nouvelle version disponible ») ou l'installeur web.

## 2026-10-04 (3) — Firmware v2.39 et script v9 : le changement de thème dans Recalbox arrive bien au DMD

- **Correctif** (script `dmd_udp_resync` v9 — à réinstaller avec le **Mode 9**, puis redémarrer la Recalbox) : changer de thème dans Recalbox pouvait laisser le DMD sur les logos de l'ancien thème. Les deux messages (langue/région, puis thème) partaient dans la même milliseconde et le DMD n'en gardait qu'un.
- **Firmware** (v2.39) : les messages de thème et de langue/région sont maintenant appliqués dès leur arrivée (plus aucun ne peut se perdre) ; le **dernier thème, la dernière langue et la dernière région sont mémorisés**, donc après un démarrage à froid le DMD affiche tout de suite les bons logos au lieu des logos par défaut ; le logo à l'écran est **redessiné immédiatement** quand on change de thème, de langue ou de région.
- Mettez à jour le firmware du DMD depuis la page de configuration web (avis « nouvelle version disponible ») ou l'installeur web.

## 2026-10-04 (2) — Boîte à outils PC build 10365 : logos de consoles par défaut (US) corrigés

- **Correctif** : avec les variantes de langue / région, les **logos de base** d'un thème étaient pris sur le chemin *neutre* du thème au lieu de sa variante **US**. Sur les thèmes où les deux diffèrent (par exemple **Midnight** : le logo neutre de la Super Nintendo est le *Super Famicom* japonais), le DMD affichait le logo japonais pour la région US par défaut. Corrigé dans le paquet (**10 thèmes reconstruits**, quelques logos de consoles changent par thème) et dans les conversions propres de la boîte à outils (Mode 12).
- **Pour en profiter** : réinstallez / mettez à jour vos thèmes une fois de plus (le Mode 12 les signale comme périmés ; ou Mode 1 / 13).
- **Rappel** : après le **Mode 9** (scripts Recalbox), **redémarrez la Recalbox** — les anciens scripts continuent de tourner en mémoire jusque-là, donc le DMD ne suivrait pas la langue et la région de la Recalbox.

## 2026-10-04 — Firmware v2.38 et boîte à outils PC build 10364 : la langue et la région suivent votre Recalbox, à la volée

- **Firmware** (v2.38) + **script Recalbox `dmd_udp_resync` v8** (à réinstaller avec le **Mode 9**) : le DMD prend maintenant la **langue** et la **région du thème** de votre Recalbox. La **région** choisit les logos de consoles (*Super Famicom* / *Super Nintendo*, *Mega Drive* / *Genesis*…), la **langue** choisit les textes traduits (*Favoris* / *Favorites*…). Changez l'une ou l'autre dans la Recalbox et le DMD suit en quelques secondes — sans réinstaller, sans redémarrer. Fonctionne aussi pour les images par défaut (anglais, français, espagnol) quand aucun thème n'est actif.
- **Boîte à outils PC** (build `10364`) : **plus rien à choisir** — la question de langue des Modes 1, 2 et 13 et les listes langue / région du Mode 12 disparaissent. La boîte à outils installe la base anglais / US plus **toutes les variantes** (thèmes : sous-dossiers `l_<langue>/` et `r_<région>/` ; images par défaut : `_defaults/fr/` et `_defaults/es/`), quelques centaines de Ko de plus par thème.
- **Paquet de thèmes** reconstruit dans le nouveau format (10 thèmes). **Une réinstallation est nécessaire une fois** pour obtenir les variantes : Mode 1, 12 ou 13 pour les thèmes, Mode 1 ou 2 pour les images par défaut. D'ici là, tout continue de fonctionner avec les logos anglais / US. Les anciennes boîtes à outils n'installent que les logos US de base.
- Pourquoi : la région du thème est un réglage propre à la Recalbox (US par défaut, indépendant de la langue), alors que l'ancien paquet liait la langue à la région — neuf logos de consoles de `recalbox-next` différaient de ce que montrait la Recalbox.

## 2026-10-03 (7) — Boîte à outils PC build 10263 : panneau de copie vers la SD corrigé après le Mode 13, colonne SD dans le Mode 12

- **Correctif** : après le **Mode 13** (et les Modes 2 et 11) lancé depuis l'onglet Avancé, le **panneau « copier sur la carte SD »** était masqué juste après la fin du téléchargement. Il reste maintenant visible : vous pouvez copier les fichiers sur la carte SD tout de suite.
- **Mode 12** (Gestion des thèmes Recalbox) : une nouvelle colonne **SD**, à côté de *Recalbox*, indique si chaque thème est déjà sur la carte SD du DMD (✓ présent, — absent, ? si la carte n'est pas détectée).

## 2026-10-03 (6) — Le thème par défaut de Recalbox (recalbox-next) fonctionne : boîte à outils PC build 10163 + script Recalbox v7

- **Script Recalbox `dmd_udp_resync.py` v7** (à réinstaller avec le **Mode 9**) : si vous n'avez jamais changé de thème dans Recalbox, le script annonce maintenant le thème par défaut de Recalbox, **`recalbox-next`**. Avant, il annonçait « aucun thème » dans ce cas : la plupart des utilisateurs ne voyaient donc jamais les logos de thème.
- **Paquet de logos** : **`recalbox-next`** (thème par défaut) et **`recalbox-240p`** rejoignent le paquet, qui compte maintenant **10 thèmes**. Ils sont redistribués avec l'accord de Recalbox (voir `NOTICE.txt` dans le paquet). Installez-les avec les Modes 1, 12 ou 13 (ils y sont listés ; le thème par défaut est pré-coché quand c'est celui de votre Recalbox).
- **Boîte à outils PC** (build `10163`) : sait aussi télécharger et convertir directement depuis GitLab les thèmes livrés avec Recalbox quand ils ne sont pas dans le paquet (solution de repli pour d'éventuels futurs thèmes) ; l'onglet Aide l'explique.
- Rien à flasher : le firmware est inchangé (v2.37).

## 2026-10-03 (5) — Boîte à outils PC build 10062 : l'avis de mise à jour compare avec le firmware flashé dans votre DMD

- **Boîte à outils PC** (build `10062`) : quelques secondes après l'ouverture, la boîte à outils lit la **version du firmware de votre DMD par le Wi-Fi** (elle retrouve le DMD sur votre réseau toute seule — pas besoin d'USB) et vous prévient si un firmware plus récent est publié, une fois par version publiée. Le DMD doit avoir le firmware **2.37 ou plus récent** pour annoncer sa version ; un firmware plus ancien est reconnu comme « antérieur à la v2.37 ». DMD éteint ou sur un autre réseau : l'avis reste informatif, comme avant. Elle ménage le DMD (une seule requête au démarrage, son adresse est mémorisée). Pour désactiver les vérifications : `"update_check": false` dans `RecalBoxDMD_prefs.json`.
- **Site web** : une pastille verte **« Nouveauté »** signale désormais la dernière fonctionnalité sur la page d'accueil (thèmes Recalbox).

## 2026-10-03 (4) — Firmware v2.37 et boîte à outils PC build 9961 : vous êtes prévenu quand une nouvelle version sort

- **Firmware** (v2.37) : la page d'accueil de la configuration web affiche maintenant la **version du firmware** et, quand une version plus récente est publiée, un avis **« Nouvelle version disponible »** avec un lien vers le Web Installer. La vérification est faite par **votre navigateur** (le DMD n'a besoin d'aucun accès Internet et n'utilise pas de mémoire en plus) ; hors ligne, rien ne s'affiche.
- **Boîte à outils PC** (build `9961`) : quelques secondes après l'ouverture, la boîte à outils consulte la dernière version publiée de la boîte à outils et du firmware. Si une boîte à outils plus récente existe, une fenêtre propose d'ouvrir la page de téléchargement (une seule fois par version). L'avis firmware est informatif : la boîte à outils ne peut pas savoir quelle version est flashée dans votre DMD, regardez la version sur la page web du DMD. Pour désactiver la vérification : `"update_check": false` dans `RecalBoxDMD_prefs.json`.
- **Web Installer** : la page affiche maintenant la version qu'elle va installer, et ce numéro est mis à jour automatiquement à partir du fichier du firmware lui-même (le firmware porte son propre numéro de version).
- **Rester informé** : sur GitHub, *Watch → Custom → Releases* (ou le flux des releases).

## 2026-10-03 (3) — Boîte à outils PC build 9860 : choisir les thèmes Recalbox à installer

- **Boîte à outils PC** (build `9860`) : vous décidez quels thèmes Recalbox vont sur le DMD.
  - Le **Mode 1** demande maintenant s'il faut activer le suivi des thèmes Recalbox (la nouvelle option du firmware 2.35), puis liste les thèmes installés sur votre Recalbox à côté de ceux disponibles sur GitHub, avec des cases à cocher : **seuls les thèmes cochés sont copiés**. Un thème déjà **à jour sur la carte SD** n'est ni téléchargé ni réécrit. Recalbox injoignable ? Vous obtenez la liste complète des thèmes disponibles.
  - **Nouveau Mode 13 — Thèmes Recalbox** (catégorie *DOWNLOAD FROM GITHUB*) : télécharge les thèmes que vous choisissez dans le dossier de travail, avec les mêmes questions qu'au Mode 1.
  - **Nouveau Mode 12 — Gestion des thèmes** (catégorie à part, lancé avec DÉMARRER) : compare GitHub, les thèmes installés sur votre Recalbox et la **carte SD du DMD**, signale les thèmes périmés ou jamais convertis, les met à jour et convertit ceux que GitHub ne propose pas. La liste se remplit toute seule à l'ouverture, avec un bouton *Actualiser*.
  - Le panneau de copie sur la carte SD présélectionne désormais le lecteur nommé **RECALBOXDMD** ; son bouton *Démarrer la copie* reste visible après le Mode 13 ; le menu Avancé est plus compact (le bouton Quitter était coupé). L'onglet Aide documente les nouveaux modes.
- **Pour avoir toute la fonction** : firmware **2.35** (case pour activer ou non les logos de thèmes) + cette boîte à outils. Le paquet de 8 thèmes est tenu à jour depuis le hub de thèmes Recalbox par une vérification hebdomadaire automatique sur GitHub.

## 2026-10-03 (2) — Firmware v2.35 : une case pour les logos des thèmes Recalbox

- **Firmware** (v2.34 et v2.35) : nouvelle section **« Thème Recalbox »** sur la page web (*Affichage & Playlists*) avec une case **« Suivre le thème Recalbox »**, cochée par défaut (même comportement qu'en v2.33). Décochée, le DMD affiche toujours les logos par défaut. Le thème annoncé par la Recalbox est mémorisé : recocher la case l'applique aussitôt. Le réglage est enregistré dans `config.ini` (`feat_theme_follow=`).
- **Correction** : quand le thème change **pendant qu'une animation tourne**, l'index des logos du thème (`_index.bin`) est maintenant chargé (il était ignoré faute d'un bloc de mémoire libre assez grand, et un logo absent du thème mettait environ 1 seconde à retomber sur le logo par défaut).
- **Rien à changer côté Recalbox** : le `dmd_udp_resync.py` v6 de la v2.33 est toujours le bon. L'installation des paquets de thèmes par la boîte à outils PC arrivera avec sa prochaine version.

## 2026-10-03 — Firmware v2.33 : logos des thèmes Recalbox sur le DMD

- **Firmware** (v2.33) : le DMD peut désormais afficher les **logos système du thème sélectionné dans Recalbox** (Midnight, Recalbox Next, Dashboard-X...) à la place des logos par défaut. Les scripts Recalbox envoient le nom du thème ; le firmware cherche `/systems/_defaults/_themes/<thème>/<système>.raw565` sur la carte SD et, si le logo n'y est pas, retombe sur le logo par défaut. Un petit fichier `_index.bin` par thème évite les recherches lentes sur les logos absents. Pas de dossier de thème sur la SD = rien ne change.
- **Scripts Recalbox** : `dmd_udp_resync.py` v6 (dans `tools/recalbox_scripts/dmd_helpers/`) envoie le thème au DMD au démarrage, au changement de thème et après chaque redémarrage du DMD. **Mettez ce script à jour sur votre Recalbox** pour que la fonction marche.
- **Carte SD** : les logos par défaut de `carte SD/systems/_defaults/` ont été régénérés à partir des logos vectoriels (SVG) de Recalbox, et un **paquet de logos de thèmes** (8 thèmes, variantes anglais/français/espagnol) est disponible dans `carte SD/systems/_defaults/_themes/` : copiez les thèmes que vous utilisez au même endroit sur votre carte SD. L'installation de ce paquet par la boîte à outils (Mode 1) et la fenêtre de mise à jour arriveront avec la prochaine version de la boîte à outils PC.

## 2026-09-30 — Outil PC : carte SD reconnue par Windows mais absente de l'outil

- **Outil PC** (build `8056`) : correction de la détection de la carte SD (Modes 1, 6 et 8). Certaines cartes vues par Windows comme un lecteur amovible FAT32 normal étaient **absentes de la liste sans aucun message** : l'outil demandait la liste des lecteurs à PowerShell, et toute erreur de lecture (caractère accentué dans le nom du volume, démarrage lent de PowerShell, erreur WMI) donnait une liste vide en silence. La sortie est désormais lue en UTF-8, l'attente est plus longue, et si PowerShell échoue quand même l'outil **interroge directement Windows** (appel Win32 natif) au lieu d'abandonner.
- **Si votre carte manque encore** : cliquez sur *Rafraîchir* dans la fenêtre des lecteurs, puis signalez la lettre, le système de fichiers et la taille affichés par Windows.

## 2026-09-27 — Firmware v2.32 : plus de redémarrage en boucle au démarrage avec une très longue playlist

- **Firmware** (v2.32) : correction d'un **redémarrage en boucle dès le démarrage** quand la playlist choisie est très longue (plusieurs dizaines de milliers de lignes). La reconstruction du cache de la playlist occupait le processeur assez longtemps pour déclencher le chien de garde de l'ESP32, qui redémarrait le DMD avant que le cache soit enregistré — et chaque redémarrage recommençait. La reconstruction laisse maintenant le système respirer régulièrement : testé avec une playlist de 23 842 lignes, le cache est construit une fois (une cinquantaine de secondes, sablier à l'écran) puis réutilisé instantanément aux démarrages suivants.
- **Si votre DMD est bloqué dans cette boucle** : flashez la v2.32 avec le Web Installer, ou en attendant, mettez la carte SD dans un PC et faites pointer `playlist=` dans `config.ini` vers une playlist plus courte.

## 2026-09-26 (2) — Scripts Recalbox : deux copies du même script pouvaient tourner en même temps

- **Scripts Recalbox** (`dmd_helpers/singleton_lock.sh`, partagé par `marquee`, `dmd_score` et `dmd_achievement`) : correction d'une course rare dans le verrou « une seule copie à la fois ». Pendant une rafale d'événements EmulationStation (les scripts sont relancés à chaque événement), une nouvelle copie pouvait prendre le verrou d'une copie qui venait de démarrer, et **les deux continuaient de tourner** — affichages en double ou dans le désordre sur le DMD. Mesuré sur une Recalbox Raspberry Pi très chargée : 1 rafale sur 40 avant, 0 après. La vérification est aussi plus légère (plus aucun processus lancé à chaque relance par EmulationStation).
- **Pour mettre à jour** : lancez le Mode 9 du Toolkit PC (installe les scripts depuis GitHub), puis redémarrez la Recalbox.

## 2026-09-26 — Toolkit PC : images de jeux animées de retour en navigation rapide, Mode 4 sur un dossier à plat

- **Toolkit PC** (build `8055`) : **correction d'une régression du build 8053** — le cache des systèmes marquait tous les systèmes « image fixe », si bien que le DMD n'essayait plus jamais l'image animée (`.raw565pack`) d'un jeu en navigation rapide. Le type de chaque système (fixe, animé ou les deux) est de nouveau déduit de ses **images de jeux**, sous-dossiers compris ; les images pas encore converties comptent comme ce qu'elles deviendront (`.png` = fixe, `.gif` = animée), le Mode 7 fonctionne donc toujours juste après un Mode 3. L'entrée du 2026-09-24 ci-dessous était fausse sur ce point : le type ne vient pas de `systems/_defaults/`.
- **Toolkit PC** : le **Mode 4** convertit maintenant les images posées directement dans le dossier choisi (sans sous-dossier de système) — il annonçait jusqu'ici « 0 PNG, 0 GIF » sans erreur. Elles sont écrites dans `systems/<nom du dossier>/`.

## 2026-09-24 — Toolkit PC : cache des systèmes corrigé, dossiers par défaut des Modes 2/3/6/7/11

- **Toolkit PC** (build `8053`) : correction du **Mode 7** qui annonçait « 0 système trouvé » sur un dossier dont les images de jeux ne sont pas encore converties (par exemple juste après un Mode 3). Le type de chaque système (image fixe, animation ou les deux) est maintenant lu dans son image par défaut de `systems/_defaults/`, exactement comme le fait le firmware du DMD — il était jusqu'ici déduit à tort des images de jeux du dossier du système. Vaut aussi pour le Mode 1. Le cache des systèmes ne liste plus que les dossiers de systèmes réellement présents (plus `default`), jamais plus que ce que le DMD peut garder.
- **Toolkit PC** : le drapeau « lent » du cache des systèmes compte aussi les images pas encore converties (un `.png` compte comme son futur `.raw565`, un `.gif` comme son futur `.raw565pack` + `.meta`) : un gros dossier comme `mame/S` est bien marqué lent même avant la conversion.
- **Toolkit PC** : les Modes 2, 3 et 11 ouvrent le dossier de travail à la fin ; les Modes 6 et 7 pointent par défaut sur le dossier `systems` du dossier de travail s'il existe (un dossier choisi à la main est conservé).

## 2026-09-23 (2) — Toolkit PC : affichage du Mode 9 corrigé, nettoyage des scripts

- **Toolkit PC** (build `7951`) : les boutons Pause / Reprise / Passe / Stop du cadre Progression ne disparaissent plus en bas de la fenêtre pendant le Mode 9 (ils étaient repoussés quand le texte de résultat apparaissait). Le cadre Progression garde toujours sa place, le résultat du Mode 9 a une hauteur fixe et la description du Mode 9 est plus courte (elle mentionne maintenant la copie des `.hi`).
- **Toolkit PC** : après l'installation des scripts, le message demande de **redémarrer la Recalbox** — redémarrer seulement EmulationStation laisse tourner les anciens scripts.
- **Scripts Recalbox** (`dmd_score` v54, `dmd_achievement` v8) : restes de code MQTT retirés (le DMD n'utilise plus MQTT) ; le journal du pont RetroAchievements s'appelle maintenant `dmd_achievement.log`. Aucun changement de comportement. Réinstallez avec le Mode 9, puis redémarrez la Recalbox.

## 2026-09-23 — Hi-scores indépendants de la version de MAME, tables vérifiées MAME corrigées

- **Scripts Recalbox** (`dmd_hiscore_verified.py` v2) : correction des tables de hi-score vérifiées à la main **qui ne s'affichaient jamais pour les jeux MAME** — la recherche utilisait le nom du système (`mame`) alors que les clés de la table portent la version de MAME (`mame0278_…`). Environ 2270 jeux MAME affichent maintenant leur table quand aucun vrai `.hi` n'existe. Réinstallez les scripts avec le Mode 9.
- **Scripts Recalbox** (`dmd_hiscore_generic.py` v6) : le dossier de hi-score MAME n'est plus écrit en dur — le script utilise le cœur MAME réellement utilisé par Recalbox (`mame.core` dans `recalbox.conf`, sinon le dossier où MAME a écrit en dernier). Un futur cœur MAME ne demande aucune mise à jour du script.
- **Toolkit PC** (build `7651`) : les `.hi` MAME sont copiés dans le dossier du cœur MAME utilisé sur la Recalbox (même règle), au lieu d'un dossier `mame0278` fixe. Un `.hi` existant n'est toujours jamais écrasé.
- **Données** : dans [`tools/hiscore_recalbox/`](tools/hiscore_recalbox/), les fichiers MAME passent dans `hi/mame/hiscore/` (sans version) et un nouveau `hiscore_hi_pack_v2.zip` est utilisé par le Toolkit ; l'ancien zip reste pour le build 7550.

## 2026-09-22 — Le Toolkit PC copie les fichiers de hi-score, nouveau dossier de données hi-score

- **Toolkit PC** (build `7550`) : **le Mode 1 et le Mode 9 copient maintenant aussi les fichiers de hi-score (`.hi`)** — environ 3000 fichiers pour FBNeo et MAME 0.278 — dans `/recalbox/share/saves` sur la Recalbox, pour que le DMD ait des scores à afficher pour des jeux jamais joués. **Un `.hi` déjà présent sur la Recalbox n'est jamais écrasé** ; seuls les manquants sont ajoutés. Par le partage réseau, avec SSH en repli. Les tables de hi-score (JSON) étaient déjà installées avec les scripts.
- **Toolkit PC** : l'onglet Aide mentionne maintenant la copie des `.hi` (3 langues).
- **Docs / données** : nouveau dossier [`tools/hiscore_recalbox/`](tools/hiscore_recalbox/) — 3161 fichiers `.hi` (FBNeo 2491, MAME 0.278 670), les deux fichiers JSON de hi-score, un manifeste de sommes de contrôle et un README, prêts à être transmis à l'équipe Recalbox. La table de hi-score `verified_default_scores.json` est mise à jour (3941 entrées : 2277 mame0278 + 1664 fbneo) ; réinstallez les scripts avec le Mode 9 pour l'obtenir.

## 2026-09-20 (2) — Mode Visual Pinball (VPX) sans redémarrage, nouvelle page d'accueil web config, options de veille Recalbox

- **Firmware** : nouveau **Mode Pinball (VPX)** — une table Visual Pinball lancée depuis Recalbox s'affiche en direct sur le DMD (protocole ZeDMD-WiFi, plugin DMDUtil côté Recalbox). **Aucun redémarrage du DMD** : il bascule sur place au lancement de la table et revient à la normale à la fin de la partie (ou environ 5 s après la dernière image). Pendant la table, la playlist et les écrans Recalbox (« RecalBox connectée »…) sont suspendus pour ne rien dessiner par-dessus. Désactivé par défaut ; la luminosité est restaurée à la sortie. Testé pour l'instant uniquement sur des tables 128×32.
- **Firmware** : pour lui faire de la place, le budget mémoire a été retravaillé — un décompresseur zlib minimal intégré (uniquement en pile) remplace le précédent, plus lourd, les tampons ne sont alloués que si le mode est activé, et l'index système/jeux en mémoire est redimensionné (300 → 160 entrées ; une ligne de log le signale si une très grosse collection atteint la limite). La mémoire libre gagne environ 12 Ko.
- **Config web** : le menu principal (page d'accueil) s'ouvre désormais sur le cadre **Affichage** — luminosité, démarrage silencieux et interrupteur **Mode Pinball (VPX)**. Son bouton Enregistrer affiche une confirmation sur la ligne 2 du DMD. La page Affichage conserve les options des écrans superposés en jeu.
- **Firmware** : le titre de démarrage du DMD affiche désormais la **vraie version du firmware** (ex. `RawEdition v2.31`) au lieu d'un `v2.0` figé ; le badge du README et le Web Installer affichent le même numéro.
- **Firmware + script Recalbox** : l'option Mode Pinball **autorise** désormais un nouveau script Recalbox, `dmd_vpx_config`, à vérifier et écrire les réglages Visual Pinball dont le DMD a besoin (DMDUtil / ZeDMD WiFi, AlphaDMD) dans `VPinballX-configgen.ini` à chaque démarrage de la Recalbox et après chaque partie — jamais pendant qu'une table tourne, et sans jamais écraser une IP que vous avez saisie. Décochée, le script ne fait rien. Un avertissement dans la bulle d'aide de l'option (config web) le précise. Nécessite de réinstaller les scripts avec le Mode 9.
- **Firmware** : corrige le mode Pinball sur les tables colorisées (Serum) — les grosses mises à jour de couleur étaient en partie perdues, d'où des fonds dessinés les uns sur les autres et des textes absents. L'émetteur coupe un message sur deux paquets UDP quand il dépasse 1400 octets ; le DMD recolle désormais ces messages au lieu de les jeter. Les tables colorisées (Diner…) s'affichent correctement.
- **Firmware** : corrige l'absence des overlays hi-score / infos jeu / description quand le DMD est allumé *avant* la Recalbox (seul un redémarrage du DMD y remédiait) — le DMD renvoie désormais ses réglages à la Recalbox à la première réponse après son démarrage ou après une coupure.
- **Docs** : les tables anciennes à afficheur à segments (alphanumérique) demandent d'activer le plugin VPX **AlphaDMD** côté Recalbox — voir le README (section Pinball). Testé sur 8 tables : 6 fonctionnent ; deux (Black Hole, Farfalla) ont une disposition d'afficheur que ce plugin ne gère pas.
- **Firmware** : corrige l'écran *RecalBox connectée* qui s'affichait alors que la Recalbox était éteinte (puis remplacé par *RecalBox hors ligne*) après « Reprendre DMD », le bouton Enregistrer de la page d'accueil ou la sortie du mode Pinball — il n'apparaît désormais qu'une fois la Recalbox réellement joignable.
- **Config web** : un bouton **Accueil** figure désormais en premier dans le bandeau de menu de toutes les pages de configuration (Affichage, Playlist, Wi-Fi & BT, Horloge, Médias).
- **Config web** : nouvelle section **Veille Recalbox** — pendant les économiseurs d'écran « démos de jeux » / « clips vidéo de jeux », choisissez entre suivre le logo du jeu (comme avant, par défaut) ou la playlist simple, comme les autres veilles.
- **Scripts Recalbox** (`marquee` v54, `dmd_score` v53) : les options de veille ci-dessus, et une sortie immédiate du Mode Pinball à la fin d'une partie. Réinstallez les scripts avec le Mode 9 pour en bénéficier.
- **Docs** : le README (3 langues) documente le Mode Pinball, la page d'accueil et les nouvelles clés `config.ini` (`feat_vpinball_dmd`, `feat_demo_follow`, `feat_clip_follow`).
- **Toolkit PC** (build `7449`) : l'onglet Aide est maintenant un vrai manuel d'utilisation (premier lancement, Mode 1 pas a pas, chaque mode de l'onglet Avance, onglet Playlist, scripts Recalbox dont `dmd_vpx_config`, depannage) au lieu d'une copie du README ; plus de mentions de MQTT.

## 2026-09-20 — IP du DMD découverte automatiquement, Toolkit PC adapté au DPI Windows, image shuffle installée, renommage d'étiquette SD rétabli

- **Scripts Recalbox** : corrige le DMD qui restait bloqué sur sa playlist de veille pendant une partie — les scripts avaient l'adresse IP du DMD codée en dur (`192.168.0.51`) et parlaient donc dans le vide sur tout réseau où le DMD avait une autre adresse. Ils utilisent désormais l'adresse depuis laquelle le DMD s'annonce réellement (repli sur l'ancienne valeur tant qu'aucune n'a été vue). Fait suite à un retour réel d'un testeur.
- **Firmware** : le renommage d'étiquette de la carte SD est de nouveau actif — il était resté désactivé depuis une session de diagnostic.
- **Toolkit PC** : toute l'interface suit maintenant la mise à l'échelle d'affichage de Windows (125 %, 150 %...) et pas seulement les polices — à 125 % sur un écran 4K, le bas de la fenêtre (la section Progression) était coupé. Pris en compte à la prochaine ouverture de session si l'échelle vient d'être changée.
- **Toolkit PC** : le numéro de build est maintenant affiché dans le bandeau de la fenêtre (actuellement `7349`), pour savoir facilement quelle version quelqu'un utilise.
- **Toolkit PC** : le Mode 9 rappelle désormais de redémarrer EmulationStation après l'installation des scripts utilisateur — le menu *Scripts utilisateur* reste grisé tant qu'EmulationStation n'a pas relu ses scripts au démarrage.
- **Toolkit PC** : la création de carte SD installe aussi l'image de brouillage CRT du mode shuffle (`_shuffle.raw565pack` + `_shuffle.meta`) ; auparavant ces deux fichiers étaient ignorés et le DMD affichait un écran vide en mode shuffle. Si ta SD a été créée avec un build antérieur, copie ces deux fichiers depuis `carte SD/systems/_defaults/` vers `systems/_defaults/` sur la carte.
## 2026-09-14 — MQTT entièrement retiré, crash watchdog corrigé, IP fixe optionnelle, page FAQ

- **Firmware** : le sous-système MQTT (code de connexion/tâche, ~800 lignes) est désormais entièrement retiré des sources — pas seulement désactivé par défaut comme la veille. Si tu avais branché quelque chose sur les anciens topics MQTT du DMD, voir [UPGRADING.md](UPGRADING.fr.md) pour ce que ça implique.
- **Firmware** : corrige un écran « RecalBox connectée » affiché à tort même quand la Recalbox est éteinte — il se déclenchait auparavant au simple ENVOI d'un message UDP, sans confirmation qu'il avait bien été reçu ; attend désormais une vraie réponse avant de s'afficher.
- **Firmware** : corrige un vrai crash — une simple visite normale de la page de configuration web pouvait occasionnellement déclencher le watchdog matériel de l'ESP32 et forcer un redémarrage (`WebServer::_parseRequest()` pouvait attendre activement jusqu'à 5 secondes sans jamais rendre la main, tout près de la limite des 5 secondes du watchdog de la plateforme elle-même). Corrigé et confirmé sur matériel réel : 300 requêtes rapprochées reproduisant exactement le déclencheur d'origine, aucun échec.
- **PC Toolkit** : l'étape de configuration WiFi du Mode 1 peut désormais aussi définir une IP fixe sur le DMD (optionnel, décoché par défaut) — inclut un avertissement explicite contre la configuration simultanée d'une réservation DHCP côté routeur ET d'une IP statique côté DMD (peut causer de vrais problèmes de connexion), et pré-remplit les champs réseau à partir de la configuration de ce PC pour réduire le risque de faute de frappe.
- **PC Toolkit** : corrige une fausse erreur « impossible de joindre la Recalbox » dans le Mode 1 malgré une IP correcte — le test de joignabilité ne faisait qu'une connexion TCP brute au port SMB, que certaines règles pare-feu/antivirus bloquent pour un processus non reconnu, alors que l'Explorateur Windows accède normalement au même partage via son propre client SMB ; l'outil retente désormais un vrai accès au partage (le même mécanisme que l'Explorateur) avant d'abandonner.
- **PC Toolkit** : tentative de correctif pour la disparition du bas de l'interface (la section Progression) sur les écrans haute résolution (signalé par un testeur sur un écran 4K à 125 % de mise à l'échelle) — des retours ultérieurs ont montré que ça ne couvrait pas tous les cas ; un correctif complémentaire est en cours.
- **Docs** : nouvelle page dédiée [FAQ et dépannage](FAQ.fr.md) — sensibilité à l'alimentation USB (luminosité vs appel de courant), remarques sur la révision du chip ESP32, qualité de la carte microSD, boucles de configuration WiFi, conseils pour l'IP fixe, et plus — reliée depuis la section Dépannage du README.

## 2026-09-13 — MQTT → UDP : fusion de `dev/dmd-udp-transport` sur master

- **Firmware** : la liaison temps réel entre Recalbox et le DMD passe de **MQTT à UDP** — l'ancien transport se heurtait à un mur au niveau de la plateforme, dans la pile TCP/IP de l'ESP32 (un `TCP_SND_BUF` fixe d'environ 5,7 Ko, figé dans le core Arduino précompilé, sans levier applicatif possible) qui pouvait bloquer un `SUBSCRIBE` MQTT plusieurs secondes après une reconnexion ; l'UDP n'a pas cette poignée de main à bloquer. Le support MQTT était encore présent dans le firmware à ce moment-là, désactivé par défaut, comme filet de repli — entièrement retiré le lendemain, voir ci-dessus.
- **Firmware** : chasse de plusieurs mois à un gel de réception UDP sévère historiquement signalé (12 à 90s+) — jamais reproduit après une campagne d'instrumentation intensive (sonde active de gel, mesure du pire cas par appel, trafic réel soutenu), bien qu'une dizaine de bugs réels sans rapport aient été trouvés et corrigés au passage (ci-dessous). Conclusion actuelle : les signalements initiaux étaient très probablement un effet de bord bénin d'un seuil de détection trop agressif face à une perte de paquet UDP ordinaire, pas un véritable gel de réception — détaillé dans `DECISIONS.md`.
- **Firmware** : corrige une fausse alerte "Recalbox hors ligne" déclenchée par la perte d'un seul paquet UDP (normal, attendu en UDP) — exige désormais deux pertes consécutives avant d'alerter.
- **Firmware** : corrige la resynchronisation après reconnexion qui pouvait rester bloquée sur le mode d'affichage de repli en cache (`MODE_PNG`) au lieu de rattraper l'état réel de Recalbox.
- **Firmware** : corrige "Reprendre DMD" (page de config web) qui forçait systématiquement la playlist d'attente quoi que fasse Recalbox (en jeu, démo, gameclip...) — une vérification obsolète datant de l'ère MQTT rendait la bonne branche inatteignable depuis la bascule UDP ; resynchronise désormais l'état réel, comme le fait une reconnexion.
- **Firmware** : réduit le nombre d'ouvertures SD par changement de jeu (jusqu'à 6 auparavant, 1 seule désormais dans le meilleur des cas) en mémorisant laquelle des deux conventions de nommage de dossiers la carte SD utilise, au lieu de tester les deux à chaque fois — réduit aussi l'exposition à un rare crash d'allocation mémoire dans le pilote de système de fichiers SD ; une nouvelle tentative automatique a été ajoutée pour la variante rattrapable de ce même crash.
- **Scripts Recalbox** : corrige un processus zombie du round-robin hi-score qui pouvait survivre à un réveil de l'écran de veille et continuer à afficher un vieux score par-dessus le marquee indéfiniment.
- **Scripts Recalbox** : corrige le mode `gameclip`/démo qui affichait la playlist générique au lieu du marquee du jeu du clip (reliquat d'un contournement de l'ère MQTT qui l'avait trop largement désactivé).
- **Docs** : l'ancien master est archivé sous `archive/mqtt-pre-udp-transport-final` — dernier état du projet avant cette bascule de transport, conservé pour pouvoir revenir en arrière.
- **Image de marque** : l'édition firmware du projet est renommée **Raw565 Edition → RawEdition v2.0** (le format pixel `raw565` lui-même, et tout ce qui repose dessus, ne change pas — seuls le nom produit/le badge de version changent).

## 2026-09-06 — Fusion de `dev/core-reassignment` sur master : écrans superposés en jeu, Challenge RB, onglet Playlist

La plus grosse fusion de l'histoire du projet — plusieurs mois de travail sur une branche séparée, réconciliés avec tout ce qui était sorti sur master entretemps, puis testés point par point (chaque conflit résolu et retesté individuellement) avant d'atterrir ici. Tu utilises déjà une version antérieure ? Voir **[UPGRADING.fr.md](UPGRADING.fr.md)**.

- **Firmware** : nouveau **système d'écrans superposés en jeu** — pendant qu'un jeu tourne réellement, le panneau peut alterner automatiquement le marquee avec le vrai **Hi-Score MAME/FBNeo** (manifeste communautaire, ~2 758 jeux, décodé depuis le fichier de score sauvegardé par l'émulateur lui-même, aucune lecture RAM en direct), les **Infos jeu** (description/genre/développeur/année depuis `gamelist.xml`), les **RetroAchievements** débloqués, et le classement mensuel du **Challenge** officiel de Recalbox. Entièrement passif côté DMD — toute la logique de timing vit dans les scripts côté Recalbox, le firmware se contente d'afficher ce qu'on lui envoie et revient tout seul au marquee sur son propre minuteur local, pour qu'un script lent ou en échec ne puisse jamais bloquer le panneau. Voir la [section dédiée du README](https://github.com/shan-aya/RecalBoxDMD/blob/main/README.fr.md#écrans-superposés-en-jeu--hi-score-infos-jeu-succès--challenge-rb).
- **Boîte à outils PC** : le **Mode 9** (et l'installation automatique intégrée au Mode 1) installe désormais aussi les scripts Hi-Score/Infos jeu/Succès/Challenge (`dmd_helpers/`) et nettoie les anciens noms de scripts d'une installation précédente — auparavant, seule l'étape de mise en scène séparée du Mode 1 le gérait, pas le Mode 9 lui-même.
- **Boîte à outils PC** : le flag « lent » du système de masque (**« L »**, déclenche l'écran d'attente sur les grosses collections) est désormais calculé **par sous-dossier alphabétique (« bucket »)** au lieu de par système entier — un système avec un gros sous-dossier et plusieurs petits ne pénalise plus inutilement les petits. Le seuil par défaut de l'onglet Paramètres suit (5 000 → 800, à nouveau pertinent maintenant qu'il s'applique par bucket).
- **Boîte à outils PC** : **onglet Playlist** — créez vos propres rotations en mode attente en combinant le pack de 600 GIFs et vos propres GIFs (glissez un dossier PC) ; possible désormais aussi **en plein Mode 1**, avant même la copie du dossier de travail sur la carte SD, et plus seulement après coup depuis une carte insérée.
- **Boîte à outils PC** : la langue de l'interface par défaut est désormais celle du **système Windows** au premier lancement (au lieu de toujours l'anglais) — un choix explicite dans l'onglet Paramètres reste toujours prioritaire ensuite.
- **Boîte à outils PC** : plusieurs correctifs trouvés en testant la fusion en direct — un cadre « copie SD » resté affiché pouvait pousser la barre de Progression hors de la fenêtre fixe sur certains modes de l'onglet Avancé, le tirage aléatoire de thème pouvait tomber sur le thème « default » tout nu, et fermer l'appli en pleine ajout de GIFs perso (étape playlist du Mode 1) reprend désormais le pipeline au lieu de quitter.
- **Firmware / MQTT** : les 12 topics séparés `marquee/cmd/*` ont été fusionnés en un seul topic `marquee/cmd` (payload compact `CMD=/ARG=`) — réduit le nombre de souscriptions MQTT par (re)connexion de 12 à 2, limitant l'exposition à une condition rare de la pile WiFi de l'ESP32 où une souscription pouvait silencieusement ne jamais quitter l'appareil.

## 2026-08-19 — Détection des lecteurs amovibles & positionnement des popups

- **Boîte à outils PC** : correction de la détection de carte SD qui échouait silencieusement sur les builds récentes de Windows 11 — la liste des lecteurs reposait entièrement sur `wmic.exe`, retiré par défaut par Microsoft sur les versions récentes de Windows 11 ; un utilisateur voyait sa carte SD dans l'Explorateur Windows mais elle n'apparaissait jamais dans l'outil (Mode 1/6/8), sans aucun message d'erreur. La détection passe désormais par `Get-CimInstance` (PowerShell), avec l'ancien appel `wmic` conservé uniquement en dernier recours pour les environnements inhabituels.
- **Boîte à outils PC** : correction de plusieurs popups (fin de copie, sélection du lecteur carte SD, confirmation de fermeture) qui apparaissaient hors écran ou hors de la fenêtre principale, surtout sur les configurations multi-écrans. Double cause : la fenêtre principale n'avait jamais de position explicite au lancement (désormais centrée explicitement sur l'écran primaire au démarrage), et les builds `.exe`/`.msi` compilées n'avaient pas de manifeste Windows déclarant la conscience DPI — présent nativement en lançant depuis les sources Python, mais absent par défaut des sorties PyInstaller/cx_Freeze, ce qui pouvait fausser les coordonnées de fenêtre rapportées par Windows. Le centrage des popups se confine désormais aussi au vrai moniteur que Windows rapporte pour la fenêtre principale, plutôt qu'à la taille d'écran primaire uniquement connue de Tk.

## 2026-08-16 — Images systèmes/genres multilingues (FR/ES)

- **Boîte à outils PC** : le pack de secours `systems/_defaults` (badges de genre, pseudo-systèmes comme Favoris/Derniers Jeux Joués/Portages/Tous Jeux) est désormais disponible en **français et espagnol**, 60/60 chacun — icône conservée pixel pour pixel (vectorisée, pas juste agrandie), seul le texte a été re-rendu et traduit. Les genres pas encore traduits basculent simplement en anglais, jamais d'absence.
- **Boîte à outils PC** : nouveau sélecteur de **langue des images système** (EN/FR/ES, avec aperçu comparatif côte à côte) dans le Mode 1 (pipeline auto) et le Mode 2 (onglet Avancé, téléchargement `_defaults` seul) — `download_defaults()` récupère toujours d'abord le jeu anglais de base (repli garanti), puis surcharge avec les fichiers traduits de la langue choisie.
- **Boîte à outils PC** : le Mode 2 propose désormais systématiquement la galerie d'image de secours (fermer sans choisir revient au visuel par défaut du projet) au lieu d'une question oui/non conditionnée à "pas déjà défini" ; les popups de confirmation après sélection ont aussi été retirées (le choix est déjà visible/appliqué immédiatement).
- **Boîte à outils PC** : correction d'un vrai bug de lenteur dans `_parallel_download_batch()` — `urlretrieve()` n'avait aucun timeout, une seule connexion figée dans le pool de 16 threads pouvait bloquer son slot indéfiniment ; un timeout socket borné est maintenant posé le temps du lot.
- **Assets firmware** : 15 logos systèmes/genres ajoutés à `_defaults` — 10 manquants par rapport au jeu de logos officiel Recalbox, plus 5 ajouts très récents de la branche alpha de Recalbox (Cassette Vision, EXL 100, ST-V, Vircon32, et le nouveau pseudo-système **Challenges**).

## 2026-08-13 — Préparation de la publication

- **Docs** : réécriture complète du README en anglais/français/espagnol — captures d'écran, vraies images de l'appareil, référence des modes, guide matériel.
- **Firmware** : [installateur Web](https://shan-aya.github.io/RecalBoxDMD/) — flashez l'ESP32 directement depuis Chrome/Edge, sans Arduino IDE.
- **Boîte à outils PC** : installateur Windows (`.exe` via Inno Setup) et `.msi` (via cx_Freeze), plus un `install_and_run.bat` en un clic pour lancer depuis les sources.

## 2026-08-11 — Aperçus en direct, pack de GIFs, et accordéon de l'onglet Avancé

- **Firmware / Config web** : choisir un thème horloge ou déplacer le curseur de luminosité sur la page de config web **s'affiche instantanément sur le panneau physique**, avant même d'enregistrer.
- **Firmware** : correction du bug « Reprendre DMD » ignoré pendant qu'un aperçu de thème horloge tournait encore ; journalisation diagnostique de la raison du dernier reset au démarrage.
- **Boîte à outils PC** : les 8 radios à plat de l'onglet Avancé réorganisées en **5 catégories repliables** (téléchargements GitHub / Gamelist / Images / Caches / Scripts) ; **Mode 10** (définir/générer l'image de secours globale) et **Mode 11** (téléchargement en un clic du pack ~600 GIFs) ajoutés ; le seuil « L » des systèmes lents devient une valeur réglable dans l'onglet Paramètres au lieu d'une constante codée en dur.

## 2026-08-09 – 2026-08-10 — Passe de stabilité sur matériel réel

- **Firmware** : plusieurs correctifs trouvés uniquement via des tests directs sur matériel, autour du masque des systèmes lents et de la recherche rapide de jeu.
- **Boîte à outils PC** : le travail sur le seuil du flag « L » a commencé ici (voir ci-dessus), motivé par des différences réelles de vitesse de carte SD signalées par les utilisateurs.

## 2026-08-06 – 2026-08-07 — Stabilité du tas mémoire (heap)

- **Firmware** : deux correctifs indépendants de fragmentation du tas (une étape dédiée de génération de playlist, désactivation de la reconnexion WiFi automatique) — aucun incident ensuite lors de tests intensifs réels, y compris une coupure/redémarrage du routeur en cours d'utilisation.

## 2026-08-05 — Fusion `dev/tous-txt-filter`

- **Boîte à outils PC** : outillage playlist et base du système de banque de GIFs GitHub fusionnés dans la branche principale.

## 2026-08-03 — Refonte du flux de premier démarrage

- **Firmware / Config web** : la page de configuration premier démarrage / point d'accès WiFi largement retravaillée suite à des tests réels de premier lancement.
- **Boîte à outils PC** : mises à jour correspondantes du sélecteur d'image de secours et des popups autour des messages de premier lancement/redémarrage.

## 2026-08-01 – 2026-08-02 — La refonte `cache_master_gifs`

- **Firmware + Config web + Boîte à outils PC** : refonte en trois parties du pipeline de playlists GIF autour de `cache_master_gifs.dat`, un index maître de tous les GIFs déjà présents sur la carte SD — accélère la navigation dans les dossiers de la page web Médias et la construction de playlists dans l'onglet Playlist de la boîte à outils, et a rendu les envois en gros volume depuis la page web bien plus fiables (ajustement de taille de buffer, sérialisation des envois pour éviter `ERR_INVALID_CHUNKED_ENCODING`).

## 2026-07-26 – 2026-07-29 — Passe de débogage sur matériel réel

- **Firmware** : investigations sur l'usage du tas mémoire et la connexion MQTT en conditions réelles ; plusieurs régressions trouvées et corrigées de cette façon.
- **Boîte à outils PC** : le Mode 9 (installer les scripts Recalbox) fiabilisé après le diagnostic d'un vrai cas d'échec SMB/connexion invité sur une Recalbox réelle.

## 2026-07-22 – 2026-07-23 — Pipeline du Mode 1 & détection réseau

- **Boîte à outils PC** : `detect_recalbox_share()` (détection NetBIOS automatique de `\\RECALBOX\share`) et `resolve_recalbox_ip()` ; le flux d'installation des scripts Recalbox entièrement retravaillé après des tests réels.

## 2026-07-20 – 2026-07-21 — Audit de traduction & installateur de scripts

- **Boîte à outils PC** : audit complet de traduction FR/EN/ES avec parité stricte des clés entre les trois langues ; **Mode 9** livré — installe les scripts utilisateur Recalbox (pont marquee, récupération WiFi, synchro config web) directement via le partage réseau de la Recalbox, remplaçant une approche FTP antérieure que la Recalbox cible ne supportait en réalité pas.

## 2026-07-14 — 10e thème horloge

- **Firmware** : « Level 1-1 » — une recréation défilante du premier niveau de Super Mario Bros — ajouté comme 10e thème horloge.

## 2026-07-13 — Interface trilingue

- **Firmware + Config web + Boîte à outils PC** : français/anglais/espagnol ajoutés partout — la page de config web du DMD et la boîte à outils Windows partagent la même langue, poussée automatiquement au DMD au tout début du Mode 1.

## 2026-07-11 — Images de secours & prise en compte de la version Recalbox

- **Boîte à outils PC** : sélecteur d'image de secours personnalisée (choisir ce qui s'affiche quand rien d'autre ne correspond) ; le **sélecteur « Version Recalbox »** (10.x / 9.x / legacy) est introduit, pour que l'outil lise la bonne balise `gamelist.xml` (`<logo>`/`<thumbnail>`/`<image>`) et le bon dossier média selon votre configuration.

## 2026-07-10 — L'interface graphique arrive

- **Boîte à outils PC** : `RecalBoxDMD_GUI.py` v1 — une interface Tkinter enveloppant l'outil console ; copie SD reprenable après interruption ; affinement constant de la mise en page/UX les jours suivants (onglet Avancé, panneau de progression, popup d'exploration de la carte SD).

## 2026-07-08 — La boîte à outils PC est née

- **Boîte à outils PC** : version de base de `RecalBoxDMD_tool.py` (console) — extraction `gamelist.xml`, conversion PNG→raw565/GIF→raw565pack, construction du cache. Le Mode 8 (vérification images manquantes) livré dès le premier jour.

## 2026-07-02 — La page de configuration web est née

- **Firmware / Config web** : première version de la page de config dans le navigateur — FR/EN/ES avec détection automatique de la langue du navigateur, infobulles sur chaque champ, upload/upload multiple/suppression de GIFs, régénération automatique des playlists, et le DMD qui se met en pause avec un message de statut pendant les opérations SD. Une série dense de correctifs de fiabilité le même jour a suivi : évitement des timeouts watchdog dans les longues boucles SD, contournements `mkdir`/`rmdir` pour les particularités FAT32 en lecture seule, message de statut flottant persistant.

## 2026-07-01 — Les thèmes horloge arrivent

- **Firmware** : intégration de `retro_clock` — 9 thèmes horloge pixel-art (Super Mario, Tetris, Pac-Man, Space Invaders, Pong, Neon, Matrix, Fire, Rainbow), remplaçant l'ancien rendu de chiffres brut.

## 2026-06-11 – 2026-06-29 — Premiers durcissements

- **Firmware** : optimisations du rendu raw565/raw565pack ; sous-dossiers alphabétiques `A..Z/#` ajoutés spécifiquement pour contourner les ralentissements FAT32 au-delà d'environ 800 fichiers par dossier ; première horloge multi-style avec luminosité configurable ; un bug de gel de playlist corrigé.

## 2026-06-10 — Naissance du projet : le fork Raw565

- **Firmware** : fork de [RetroBoxLED de Jamyz](https://github.com/Jamyz/RetroBoxLED). Le pipeline original de décodage PNG/GIF est remplacé par un format maison **raw565**/**raw565pack**, un **cache de jeux indexé par bigrammes** (`games_cache.bin`), et le **masque « L »** des systèmes lents — la fondation qui permet à un fullset MAME de 30 000 jeux de s'afficher en quelques millisecondes, sans écran noir entre deux jeux.

---

*Les dates proviennent des en-têtes de version conservés en haut de chaque fichier source (`RecalBox_DMD.ino`, `web_config.h`, `RecalBoxDMD_tool.py`, `RecalBoxDMD_GUI.py`) — la convention de changelog interne du projet, condensée ici pour la lisibilité.*
