# 🧪 Plan de test alpha

Signalez chaque résultat avec **`/alphatest`** sur Discord (voir le [README](README.fr.md)). ⚠️ = précaution.

## T01 · Ordre des couleurs de la dalle et aperçu en direct (ESP32)  —  *ESP32*

**Étapes**

1. Page web du DMD → **Réglages** → *Ordre des couleurs*.
2. Choisir un ordre dans le menu : **le DMD affiche R, G, B en gros, chacune dans sa couleur** (30 secondes au plus, sans redémarrage). Avec le bon ordre pour votre dalle, R est rouge, G vert et B bleu ; essayez un autre ordre et regardez les lettres changer de couleur.
3. Choisir l'ordre où chaque lettre a sa couleur → *Appliquer et redémarrer*.
4. Regarder le titre au démarrage / un logo : les couleurs doivent être justes. Redémarrer encore une fois.

**Attendu** : L'aperçu apparaît à chaque choix sans redémarrer le DMD et s'arrête après 30 secondes, au choix suivant ou à la fermeture de la page ; après application, le DMD redémarre, les couleurs sont justes et l'ordre choisi est conservé après un nouveau redémarrage.

## T02 · Ordre des couleurs de la dalle et aperçu en direct (Raspberry Pi)  —  *Raspberry Pi*

**Étapes**

1. Page web du Pi → **Réglages** → *Ordre des couleurs*.
2. Choisir un ordre dans le menu : **le DMD affiche R, G, B en gros, chacune dans sa couleur** (30 secondes au plus, sans redémarrer le service). Le bon ordre est celui où R est rouge, G vert et B bleu.
3. Le choisir → appliquer (le service redémarre), puis vérifier les couleurs sur la dalle.

**Attendu** : L'aperçu apparaît à chaque choix ; après application, la dalle revient avec les bonnes couleurs ; le réglage survit à un redémarrage du Pi.

## T03 · Mise en page de la page Réglages  —  *ESP32 / Pi / Toolkit*

**Étapes**

1. Ouvrir les **Réglages** sur l'ESP32 et sur le Pi (téléphone et PC).
2. Vérifier les sections : *Canal du firmware*, *Affichage* (ordre des couleurs au-dessus de la luminosité), *Démarrage et modes*.
3. Vérifier que les trois boutons (changer de canal / appliquer et redémarrer / configurer) ont la même taille et sont alignés.
4. Changer la langue de la page FR / EN / ES.

**Attendu** : Même aspect sur les deux appareils, aucun chevauchement, textes traduits, commandes utilisables sur téléphone.

## T04 · Changement de canal alpha ↔ stable (ESP32)  —  *ESP32*

**Attendre au moins 60 secondes de fonctionnement normal entre deux changements.**

**Étapes**

1. **Réglages** → *Passer au canal STABLE…* → confirmer.
2. Attendre environ 1,5 minute (téléchargement, redémarrages).
3. Vérifier le titre sur la dalle (`STABLE`) et la version sur la page.
4. Attendre 60 s, puis repasser en ALPHA.

**Attendu** : Les deux changements réussissent, les pages web reviennent toutes seules, le Wi-Fi et les réglages sont conservés.

## T05 · Changement de canal alpha ↔ stable (Raspberry Pi)  —  *Raspberry Pi*

**Étapes**

1. **Réglages** du Pi → *Passer au canal STABLE…* → confirmer.
2. Attendre le redémarrage du service ; vérifier le titre `Pi STABLE` et la version.
3. Repasser en ALPHA.

**Attendu** : Le démon du canal choisi est installé à chaque fois ; le Pi ne change jamais de canal tout seul.

## T06 · Les avis de mise à jour restent dans le canal alpha  —  *ESP32 / Pi / Toolkit*

**Étapes**

1. Ouvrir les pages web (ESP32, Pi) et la boîte à outils.
2. Lire les bandeaux de mise à jour (firmware, Pi, toolkit).
3. Suivre les liens.

**Attendu** : Les bandeaux ne citent que des versions alpha (pré-releases) ; jamais un numéro ou un téléchargement stable.

## T07 · Les pages web reviennent après une mise à jour du firmware  —  *ESP32*

**Étapes**

1. Mettre à jour le firmware par Wi-Fi (page web ou Mode 14 du toolkit).
2. Attendre 1 à 2 minutes sans rien toucher.
3. Recharger la page web.

**Attendu** : Les pages reviennent toutes seules. Si la page de secours s'affiche, signalez la ligne de cause (capture d'écran).

## T08 · Les réglages survivent aux redémarrages  —  *ESP32*

**Étapes**

1. Modifier quelques réglages (luminosité, langue, un widget) et enregistrer.
2. Redémarrer le DMD trois fois (bouton / alimentation).
3. Vérifier les réglages et qu'il rejoint bien votre Wi-Fi.

**Attendu** : Tout est conservé ; le DMD ne retombe jamais sur son propre point d'accès (mode AP).

## T09 · Changer de réseau Wi-Fi  —  *ESP32*

**Étapes**

1. Page **Réseau** → choisir ou ressaisir votre Wi-Fi → enregistrer.
2. Attendre la reconnexion.
3. Recharger la page Réglages.

**Attendu** : Le DMD se reconnecte et les pages se chargent ; rien d'autre n'est perdu.

## T10 · GIF du jeu pendant la partie  —  *ESP32 / Pi / Toolkit*

**Étapes**

1. Page web *Basic* → activer *GIF du jeu pendant la partie*.
2. Relancer le **Mode 9** (scripts Recalbox) du toolkit une fois.
3. Lancer des jeux dont un GIF porte le même nom (à placer dans `/gifs_jeux` sur la carte SD, ou laisser le mode auto).
4. Observer : 1 à 5 GIF, puis le logo ; laisser un jeu en mode démo.

**Attendu** : Seules les correspondances sûres sont jouées (jamais le mauvais jeu) ; 1 GIF par passage en démo ; un fichier d'exclusions exclut bien.

## T11 · Personnalisation des logos  —  *Toolkit*

**Étapes**

1. Toolkit → onglet *Personnalisation* → choisir un jeu.
2. Remplacer son logo par une image, puis par un GIF animé, puis par une carte texte.
3. Utiliser *Annuler* (version précédente, puis l'original), *Remettre en état*, et la sauvegarde / restauration zip.
4. Recommencer sur la carte SD et sur un Raspberry Pi en Wi-Fi si vous en avez un.

**Attendu** : Le logo change sur le DMD, chaque annulation rend ce qu'il faut, rien n'est perdu.

## T12 · Pastille de cible et Playlist en Wi-Fi  —  *Toolkit*

**Étapes**

1. Ouvrir le toolkit avec une carte insérée, puis avec un Pi sur le réseau.
2. Vérifier la pastille de cible (ESP32 / Pi) et les modes grisés.
3. Onglet *Playlist* : écrire sur la carte, puis en Wi-Fi vers un Pi sans carte (playlists saisonnières aussi).

**Attendu** : La bonne cible est présélectionnée, les modes inapplicables sont grisés, les playlists arrivent sur l'appareil.

## T13 · Onglet Installation (Mode 1, guidé)  —  *Toolkit*

**Étapes**

1. Toolkit → onglet *Installation* : la **page d'accueil** montre deux cartes, *Avec une Recalbox* et *Sans Recalbox*, le choix du DMD (**ESP32** ou **Raspberry Pi**) et ce qu'il faut avoir sous la main. Vérifier que la Recalbox est trouvée (même renommée).
2. Choisir un parcours et démarrer : le panneau pose toutes les questions **dans le panneau** (plus de fenêtre séparée, boutons toujours visibles en bas) : dossier des jeux, systèmes et version Recalbox, réglages du Pi (Pi seulement), thèmes, citations, GIF perso et playlists, carte microSD.
3. Lire le conseil de taille de la carte microSD (8 Go minimum pour l'ESP32), puis laisser l'installation se dérouler : les étapes et leur avancement s'affichent une à une.
4. ESP32 : à la fin, copier sur la carte microSD **dans le panneau** (remplacer / garder les fichiers existants / plus tard), puis *Terminer*. Pi : laisser écrire la carte (demande administrateur).
5. Recommencer avec l'autre choix de DMD (ESP32 / Pi) et, si possible, avec *Sans Recalbox*.

**Attendu** : La Recalbox est détectée ; aucune question n'ouvre de fenêtre séparée ; les listes défilent seules et les boutons restent visibles ; Suivant / Continuer refusent un dossier ROMs invalide ; la copie sur la carte se termine dans le panneau et *Terminer* ramène à l'accueil (jamais à l'ancien formulaire technique).

## T14 · Formater une carte SD en FAT32  —  *Toolkit*

**⚠️ Cela EFFACE la carte. Utilisez une carte de rechange, jamais une carte utile.**

**Étapes**

1. Insérer une carte de rechange (idéalement de plus de 32 Go).
2. Toolkit → Mode 1 → fenêtre Carte SD → *Formater en FAT32…*.
3. Accepter la demande administrateur et les deux confirmations qui nomment le lecteur.
4. Mettre la carte dans le DMD et vérifier qu'il démarre.

**Attendu** : Seules les cartes amovibles sont proposées ; la carte est formatée en FAT32 et fonctionne dans le DMD.

## T15 · Avis de compatibilité (pastille ⚠) dans le toolkit  —  *Toolkit*

**Étapes**

1. Mettre un DMD en canal STABLE (T04).
2. Ouvrir le toolkit alpha avec ce DMD joignable.
3. Regarder le bandeau de cible : une **pastille ⚠** apparaît (pas de fenêtre au démarrage). Cliquer dessus.

**Attendu** : La pastille n'apparaît que pour un vrai décalage. Le détail nomme le DMD et la Recalbox concernés ; chaque problème est suivi de sa propre ligne **→ Solution** et de son bouton.

## T16 · Le bouton de mise à jour du Pi reste en alpha  —  *Raspberry Pi*

**Étapes**

1. Sur la page web du Pi (alpha), utiliser le bouton de mise à jour quand un nouveau démon alpha est annoncé.
2. Vérifier la version et le titre ensuite.

**Attendu** : Le Pi reste en alpha (`Pi ALPHA`), n'installe jamais un démon stable.

## T17 · Thèmes Recalbox (Modes 12 / 13)  —  *Toolkit*

**Étapes**

1. Lancer le Mode 12 ou 13 sur une Recalbox alpha.
2. Vérifier que les logos du thème Recalbox par défaut ne sont pas écrasés par une ancienne conversion.
3. Retélécharger un thème : les fichiers périmés doivent disparaître.

**Attendu** : Le thème par défaut reste à jour avec la Recalbox alpha ; aucun reste périmé.

## T18 · Noms de fichiers accentués (partition média en UTF-8)  —  *Raspberry Pi*

**Étapes**

1. Sur un Pi dont la partition média est encore montée en ASCII (carte faite avant le démon 3.88), ouvrir **Réglages** : une annonce avec un bouton **OK** apparaît.
2. Appuyer sur **OK** : le DMD s'éteint une dizaine de secondes, puis revient.
3. Mettre dans les logos du Pi un logo dont le nom de fichier a un accent ou un espace insécable (par exemple un flipper Visual Pinball) et vérifier que le DMD l'affiche.
4. Autre possibilité : laisser le **Mode 17** du toolkit le faire : il passe la partition tout seul et l'indique dans son journal.

**Attendu** : Après le passage, les noms accentués sont retrouvés ; `/etc/fstab` est sauvegardé et aucun fichier n'est modifié ni supprimé. Une carte neuve est déjà montée en UTF-8 (rien à changer).

## T19 · Mode 17 et Mode 1 sur une carte Raspberry Pi  —  *Toolkit*

**Utiliser une carte de rechange : le Mode 1 l'efface (sauf si vous conservez la partition média).**

**Étapes**

1. Mode 1 (cible Raspberry Pi) sur une carte **déjà utilisée** : l'écriture doit aller au bout et la vérification réussir (pas de « Bad file descriptor »).
2. Sur un Pi en ASCII, lancer le **Mode 17** : le journal annonce le passage en UTF-8 et se termine par un message de réussite.
3. Relancer le Mode 17 : plus rien à faire, aucune erreur.

**Attendu** : La carte est écrite et vérifiée ; la partition média finit en UTF-8 et le reste ; le toolkit n'annonce jamais un succès qui n'a pas eu lieu.

## T20 · GIFs de jeu : bouton « Recréer l'instantané »  —  *Toolkit*

**Sur la carte SD ou le Pi, la recréation ne réécrit que `custom/games.json` ; aucun autre fichier n'est touché.**

**Étapes**

1. Ouvrir la page **GIFs de jeu** (onglet Personnalisation) sur une carte ou un Pi **sans instantané** (ou après un Mode 1 qui affichait « instantané absent ») : un message d'information annonce la recréation automatique.
2. Quand c'est demandé, **confirmer ou choisir le dossier ROMs de la Recalbox** (celui qui contient les `gamelist.xml` des systèmes) : l'instantané est recréé, la liste des systèmes et des jeux apparaît et la date du dernier Mode 1 s'affiche dans la vue « Tous ».
3. Avec un **Pi** comme source (démon 4.01 ou plus), vérifier que l'instantané est envoyé en Wi-Fi (message de réussite). Cliquer ensuite à la main sur **Recréer l'instantané** : le dossier ROMs est redemandé, sans erreur.
4. Vérifier que les boutons de la page suivent le thème du toolkit (clair et sombre).

**Attendu** : L'instantané est recréé sans refaire de Mode 1, depuis le dossier ROMs choisi ; aucune erreur, aucun autre fichier modifié. Les cartes texte marquées par un vrai Mode 1 ne sont pas retrouvées (normal).

## T21 · Onglet Avancé (accueil, outils dans la page, verrou d'onglets)  —  *Toolkit*

**Le Mode 11 envoie 600 GIF au DMD / à la carte.**

**Étapes**

1. Onglet *Avancé* : accueil par intention (6 groupes). Essayer la recherche (*cache*, *14*), les filtres, la cible ESP32 / Pi et la molette : le fond ne doit pas bouger.
2. Ouvrir une carte : seuls les outils du même groupe à gauche, *‹ Tous les outils* pour revenir. **Mode 10** : la galerie s'ouvre tout de suite ; choisir une image, puis *Importer mon image…*.
3. Lancer le **Mode 11** (600 GIF) : on reste sur la page (pas de saut vers Logs) ; un autre onglet est refusé, seul Logs s'ouvre ; une alerte ou une erreur fait clignoter Logs.
4. Outils **dans la page** (sans fenêtre) : 14, 15, 19, 16 / 17. Pi en **Ethernet** (et Wi-Fi) : trouvé, compté une fois.
5. Modes 3 / 18 avec une mauvaise version Recalbox : une alerte claire.

**Attendu** : Les cartes suivent recherche, filtres et cible ; fond immobile ; tout s'ouvre dans la page ; jamais de bascule sur Logs ; autres onglets verrouillés pendant un traitement ; Logs clignote ; Pi compté une fois.

## T22 · Mode 1 : contrôle de version, logos par nom  —  *Toolkit*

**Le Mode 1 réécrit les logos de la carte du DMD / du Pi ; les gamelists de la Recalbox sont seulement lus.**

**Étapes**

1. Onglet Installation → Mode 1 avec votre **vraie** version de Recalbox dans le sélecteur : aucune alerte (ou seulement un conseil « scrapez d'abord » si peu de jeux sont scrapés).
2. Recommencer avec une **mauvaise** version (par exemple 9.x sur un scrape 10.1) : une alerte propose la bonne version ; *Oui* la change et continue.
3. Si vous en avez un : gamelist réécrit par une Recalbox plus ancienne (Recalbox 9.x qui partage le dossier ROMs) — balises `<logo>` disparues mais `media/wheels` toujours rempli. Le toolkit explique que le gamelist a été réécrit, garde 11.x-10.1 et ne propose jamais *legacy*.
4. Après le Mode 1, chercher dans Logs les lignes « logo retrouvé par son nom » et vérifier quelques-uns de ces logos sur le DMD.

**Attendu** : Bonne version : silence. Mauvaise version : la bonne est proposée. Gamelist réécrit : logos pris dans media/wheels par leur nom (seulement si le nom est unique, sinon carte texte), jamais le logo d'un autre jeu.

## T23 · Pages web réactives, suppression de dossier GIF  —  *ESP32 / Pi / Toolkit*

**Ne supprimez qu'un dossier de test créé pour ce test.**

**Étapes**

1. Ouvrir la page web du DMD et passer vite d'une page à l'autre pendant quelques minutes (Réglages, Médias, Playlists, retour, rechargement) : aucune page bloquée sur fond bleu ni chargement sans fin.
2. Changer quelques réglages (thème, langue, région), redémarrer : chaque réglage est conservé.
3. Page Médias : créer un dossier de test avec quelques GIF, l'ajouter à une playlist, puis **supprimer le dossier** : pas de redémarrage, la playlist perd seulement ces lignes et continue de jouer.
4. Toolkit → rapport de *Diagnostic* : la partie « envois de pages abandonnés » apparaît (zéro ou quelques interruptions, c'est normal).

**Attendu** : Les pages répondent toujours ; les réglages survivent aux redémarrages ; supprimer un dossier ne redémarre jamais le DMD et ne vide jamais une playlist ; le rapport de diagnostic montre les compteurs d'envoi.

## T24 · config.ini commenté (lisible à la main)  —  *ESP32 / Pi / Toolkit*

**Copiez config.ini en lieu sûr avant de le modifier à la main.**

**Étapes**

1. Page web du DMD → changer un réglage (par exemple la luminosité) et appuyer sur **Enregistrer** sur une page qui a un bouton Enregistrer. Attendre la confirmation.
2. Sortir la carte SD et ouvrir `config.ini` dans un éditeur de texte (Bloc-notes) : il commence par un en-tête (lignes qui débutent par `#`), puis chaque groupe de réglages a un court titre ; les thèmes d'horloge et les numéros de widgets sont listés. Les lignes `clé=valeur` sont toujours là.
3. Modifier une valeur à la main (par exemple `brightness=30`), garder les lignes `#`, remettre la carte et redémarrer le DMD : la nouvelle valeur est utilisée. Ne mettez ni `#` ni `;` dans une valeur (un mot de passe Wi-Fi qui en contient est coupé).
4. Appuyer de nouveau sur **Enregistrer** sur la page web : vos propres commentaires sont remplacés par ceux du firmware (normal), vos valeurs sont conservées. Vérifier que la ligne `rgb_order=` (et `boot_anim_ver=` si vous avez une animation de démarrage) est toujours dans le fichier après l'enregistrement.
5. Si vous le pouvez : **Mode 1** du toolkit sur une carte SD neuve → le `config.ini` qu'il prépare commence par le même en-tête.

**Attendu** : config.ini est lisible et expliqué par des commentaires ; chaque valeur et le comportement du DMD sont inchangés ; une modification à la main est prise en compte après un redémarrage ; un enregistrement web conserve vos valeurs et la ligne `rgb_order=` ; le Mode 1 écrit l'en-tête.

## T25 · Cartes texte aux couleurs du thème actif  —  *ESP32 / Pi / Toolkit*

**Étapes**

1. Il faut le firmware ESP32 4.40 (ou le démon Pi 4.06) et le toolkit 253125.
2. Il faut au moins deux thèmes sur le DMD, dont `recalbox-next` (des thèmes déjà installés conviennent). Lancer le **Mode 18** (cartes texte seules). ESP32 : copier sur la carte en **écrasant** les fichiers ; Raspberry Pi : le toolkit envoie tout par Wi-Fi.
3. Dans Recalbox, choisir un jeu sans logo : le DMD affiche son nom.
4. Changer de thème Recalbox et revenir sur ce jeu : la carte prend la couleur du nouveau thème, sans redémarrage ni régénération (elle peut rester identique si les deux thèmes donnent une couleur proche à ce système ; essayer un autre système).
5. Choisir un jeu qui a un vrai logo : le logo est inchangé.

**Attendu** : Les cartes texte restent lisibles et suivent le thème ; les vrais logos et vos propres images ne sont jamais recolorés ; ni redémarrage ni écran noir.

## T26 · Aperçu de la luminosité et luminosité au démarrage  —  *ESP32 / Pi / Toolkit*

**Étapes**

1. Il faut le firmware ESP32 4.42 (ou le démon Pi 4.08).
2. Ouvrir la page web du DMD, page Réglages, et bouger le curseur Luminosité : le DMD joue l'animation de démarrage à la luminosité choisie.
3. Cliquer sur Enregistrer : le DMD revient à l'écran de configuration et garde la valeur enregistrée.
4. Bouger à nouveau le curseur, puis ouvrir une autre page de la configuration web : l'animation s'arrête.
5. Bouger à nouveau le curseur puis ne plus y toucher : l'animation s'arrête au bout d'environ 30 secondes.
6. ESP32 seulement : régler une luminosité basse (par exemple 10 %), enregistrer, puis redémarrer le DMD : le logo de démarrage et l'écran sont tout de suite à cette luminosité.

**Attendu** : L'animation n'apparaît que pendant le réglage et rend toujours l'écran ; la luminosité enregistrée s'applique dès le démarrage ; ni redémarrage ni écran noir.

## T27 · Planification des widgets  —  *ESP32*

**Étapes**

1. Il faut le firmware 4.46 (ou le démon Pi 4.11).
2. Page web du DMD → **Widgets** → *Planification des widgets*.
3. Donner à un widget une plage horaire qui **ne contient pas** l'heure actuelle, puis enregistrer.
4. Observer un tour complet des widgets, puis modifier la plage pour qu'elle contienne l'heure actuelle.

**Attendu** : Hors de sa plage le widget n'est jamais affiché ; dans la plage, il revient. Le réglage survit à un redémarrage.

## T28 · RetroAchievements et retard d'affichage (Raspberry Pi)  —  *Raspberry Pi*

**Étapes**

1. Il faut le démon Pi 4.12, les scripts Recalbox du lot **17** (**Mode 9** du toolkit, puis redémarrer la Recalbox) et un compte RetroAchievements réglé dans Recalbox.
2. Recalbox : mettre l'adresse du DMD dans **ZeDMD WiFi**, puis redémarrer la Recalbox (aussi après un redémarrage du DMD seul). Page web du DMD → **Réglages** : cocher les succès en partie **avec alertes d'EmulationStation** ; sous la case il doit être écrit qu'EmulationStation est connecté.
3. Lancer un jeu qui a des succès et en débloquer un (le premier niveau d'un jeu jamais joué est le plus simple). Regarder le DMD.
4. **Retard** : compter les secondes entre le message du succès sur la télé et l'alerte sur le DMD. Le faire pour **2 ou 3 succès**, dont un après 10 minutes de jeu.
5. Décocher l'option des alertes (garder les succès en partie), débloquer un autre succès : il doit s'afficher en **texte**.

**Attendu** : Chaque succès s'affiche **en entier** (badge et texte, jamais vide ni coupé), environ **2 secondes** au plus après le message sur la télé, puis l'écran revient au jeu. Dans le compte rendu, indiquez le retard en secondes ; au-delà de 3 secondes, précisez s'il disparaît après un redémarrage du DMD et joignez un journal `/diag`.

## T29 · RetroAchievements et retard d'affichage (ESP32)  —  *ESP32*

**Étapes**

1. Il faut le firmware ESP32 4.47, les scripts Recalbox du lot **17** (**Mode 9** du toolkit, puis redémarrer la Recalbox) et un compte RetroAchievements réglé dans Recalbox.
2. Recalbox : mettre l'adresse du DMD dans **ZeDMD WiFi**, puis redémarrer la Recalbox (aussi après un redémarrage du DMD seul). Page web du DMD → **Réglages** : cocher les succès en partie **avec alertes d'EmulationStation** ; sous la case il doit être écrit qu'EmulationStation est connecté.
3. Lancer un jeu qui a des succès et en débloquer un (le premier niveau d'un jeu jamais joué est le plus simple). Regarder le DMD.
4. **Retard** : compter les secondes entre le message du succès sur la télé et l'alerte sur le DMD. Le faire pour **2 ou 3 succès**, dont un après 10 minutes de jeu.
5. Décocher l'option des alertes (garder les succès en partie), débloquer un autre succès : il doit s'afficher en **texte**.

**Attendu** : Chaque succès s'affiche **en entier** (badge et texte, jamais vide ni coupé), environ **2 secondes** au plus après le message sur la télé, puis l'écran revient au jeu. Dans le compte rendu, indiquez le retard en secondes ; au-delà de 3 secondes, précisez s'il disparaît après un redémarrage du DMD et joignez un journal `/diag`.

## T30 · Plusieurs plages horaires par widget  —  *ESP32 / Pi / Toolkit*

**Étapes**

1. Il faut le firmware ESP32 4.52 ou le démon Pi 4.20.
2. Page web du DMD → **Widgets** → *Planification des widgets*. Cocher *Limiter* sur un widget, puis appuyer **deux fois** sur **+ Ajouter une plage** : le bouton disparaît à 3 plages (maximum).
3. Donner aux 3 plages des heures et des jours différents : une qui **contient l'heure actuelle**, deux qui ne la contiennent pas. Enregistrer.
4. Observer un tour complet des widgets : le widget doit s'afficher. Puis modifier la plage qui correspondait pour qu'**aucune** ne contienne l'heure actuelle : le widget ne doit plus s'afficher.
5. Retirer une plage avec le bouton ✕, enregistrer, recharger la page : les plages restantes sont toujours là. Redémarrer le DMD : elles y sont encore.

**Attendu** : Le widget s'affiche dès que **l'une** de ses plages contient l'heure actuelle, et jamais sinon. 3 plages au plus. Les plages survivent à l'enregistrement, au rechargement de la page et à un redémarrage.
