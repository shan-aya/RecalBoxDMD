# 28. ⚙ La page Réglages du DMD : tout ce qu'elle contient

[🇬🇧 English](reglages-dmd.md) · **🇫🇷 Français** · [🇪🇸 Español](reglages-dmd.es.md)

> La page **Réglages** regroupe ce qui concerne le DMD lui-même : sa **version** et son **canal** de firmware, ses **couleurs**, sa **luminosité** (avec un planificateur horaire), son **démarrage** et ses **modes spéciaux** (Pinball, alertes RetroAchievements, mode Recalbox natif). Ce guide fait le tour de la page de haut en bas, sans rien laisser de côté.

<a name="ch1"></a>

## 1 · Ouvrir la page

Dans un navigateur, tapez l'**adresse IP du DMD** (elle s'affiche au démarrage du DMD, sauf si le « démarrage silencieux » est coché, et dans la liste de votre box). Cliquez sur l'onglet **⚙ Réglages**.

![La page Réglages entière](img/reglages-dmd/fr/reglages_page.png)

La page s'ouvre sur la même interface que toutes les autres pages de configuration (voir la section 2), puis ses quatre blocs : **Canal du firmware**, **Affichage**, **Démarrage et modes**, **Mode Recalbox natif**. Les boutons du bas sont expliqués en section 8.

<a name="ch2"></a>

## 2 · Ce qui est commun à toutes les pages

### La barre du haut

- **Aide** (lien en haut à droite) : ouvre une fenêtre d'accueil qui résume l'interface. Fermez-la avec la croix **×**.

  ![La fenêtre d'aide](img/reglages-dmd/fr/aide_modale.png)

  Elle rappelle que le DMD fonctionne sans rien régler (widgets et horloge aléatoire par défaut), que la page reste accessible à tout moment en tapant l'IP du DMD, et ce que fait chaque page : **Médias** (ajouter des GIFs), **Widgets** (horloge, date, météo…), **Réglages**, **Affichage** (hi-score, infos), **Playlist**, **Wi-Fi** (IP de la Recalbox, jusqu'à 4, et réseau).

- **FR / EN / ES** : la langue de l'interface. Le choix est mémorisé.

### Les bandeaux orange

Trois bandeaux peuvent apparaître en haut des pages.

- **« Dernier toolkit PC publié : build … »** : le DMD vous indique la dernière version publiée de l'**outil PC** (le toolkit). C'est une information : mettez-le à jour seulement si le vôtre est plus ancien. Boutons **Notes de version** et **Télécharger le toolkit**. La croix **✕** le masque.
- **« Mise à jour des scripts Recalbox disponible : lot N (lot M installé · Recalbox …) »** : les **scripts** qui tournent sur votre Recalbox sont plus anciens que ceux livrés avec la dernière version. Procédure : télécharger le toolkit, lancer le **Mode 9**, puis **redémarrer la Recalbox** (voir le guide « Scripts Recalbox »). Un petit badge **« ⬆ Mise à jour »** s'affiche aussi à côté de l'onglet **Réglages** pour vous y envoyer.
- Sur la page Réglages elle-même, le même avertissement apparaît sous la version du firmware : « **Scripts Recalbox à mettre à jour** : lancez l'application RecalBoxDMD_toolkit sur PC et faites un Mode 9, puis redémarrez la Recalbox. » avec les liens **Télécharger RecalBoxDMD_toolkit** et **Notes de version**.

<a name="ch3"></a>

## 3 · La version du firmware et les mises à jour

Sous le titre, la ligne **« Firmware v4.19 »** donne la version installée.

Quand une version plus récente est disponible **dans votre canal**, un bloc apparaît :

- **« ⬆ Nouvelle version disponible : vX »**
- **Mettre à jour maintenant (Wi-Fi)** : le DMD télécharge et installe lui-même la nouvelle version. **Environ 2 minutes.** Pendant ce temps, l'**écran du DMD est éteint** et la page affiche « ÉCRAN DU DMD ÉTEINT – NE PAS DÉBRANCHER ». **Ne coupez surtout pas l'alimentation.** À la fin, la page annonce « Mis à jour en vX » et se recharge.
- **ou par USB (Web Installer)** : l'autre méthode, depuis le PC, si la mise à jour par Wi-Fi échoue.

Si la mise à jour échoue, la page affiche « Échec de la mise à jour » et **le DMD garde son ancien firmware** : il n'y a rien à réparer. Si le DMD ne répond plus **après 6 minutes**, la page vous demande de vérifier l'alimentation et le Wi-Fi avant de réessayer. Si le DMD est déjà à jour : « Le DMD est déjà à jour. »

<a name="ch4"></a>

## 4 · 🔄 Le bloc « Canal du firmware »

![Le bloc Canal du firmware](img/reglages-dmd/fr/reglages_bloc_canal.png)

Le DMD existe en deux **canaux** :

- **STABLE** : la version éprouvée, à utiliser au quotidien.
- **ALPHA** : la version d'essai, qui contient les nouvelles fonctions **avant** tout le monde, avec plus de risques.

**Canal actuel** affiche le canal et la version, par exemple « STABLE (v4.19) ». Le bouton à droite propose de **passer à l'autre canal** (« Passer au canal ALPHA… » depuis le stable, « Passer au canal STABLE… » depuis l'alpha).

Quand vous cliquez, une **fenêtre de confirmation** vous prévient : le DMD va télécharger et installer le firmware du canal choisi, puis redémarrer (**environ 1 minute**), et **la version du canal choisi peut être plus ancienne que celle installée**. Exemple vu en vrai : de l'alpha 4.20 vers la stable 4.19. Si vous confirmez, le DMD s'éteint un moment puis redémarre sur l'autre canal.

> Vos réglages (Wi-Fi, luminosité, cases cochées) ont été **conservés** lors d'un passage de l'alpha à la stable, constaté sur un DMD réel. Certaines fonctions n'existent qu'en alpha (par exemple le bloc « GIFs du jeu » de la page Affichage) : en repassant en stable, elles disparaissent de la page.

<a name="ch5"></a>

## 5 · 💡 Le bloc « Affichage »

![Le bloc Affichage de la page Réglages](img/reglages-dmd/fr/reglages_bloc_affichage.png)

### Ordre des couleurs

Si les couleurs sont **inversées** (le rouge s'affiche en bleu ou en vert, par exemple), changez l'ordre des couleurs de la matrice LED.

1. Ouvrez la liste **Ordre des couleurs** : **RGB, RBG, GRB, GBR, BRG, BGR**.
2. Choisissez un ordre : le DMD affiche aussitôt les lettres **R, G, B en gros pendant 30 secondes**. **Chaque lettre doit avoir sa couleur** : R rouge, G vert, B bleu. Le DMD **ne redémarre pas** à ce stade.
3. Si les couleurs sont justes, cliquez **Appliquer et redémarrer**. Une confirmation est demandée, le DMD redémarre avec ce nouvel ordre, et la page se recharge.

Si les lettres sont fausses, essayez un autre ordre. Rien n'est enregistré tant que vous n'avez pas cliqué **Appliquer et redémarrer**.

### Luminosité (%)

Le curseur va de **0 à 100**. **L'effet est visible aussitôt sur le DMD** (« 💡 Aperçu appliqué en direct sur l'écran DMD ») : déplacez le curseur et regardez l'écran. Cliquez **💾 Enregistrer** en bas pour garder la valeur.

> Conseil : commencez entre 35 et 50 %. C'est lisible, et l'alimentation force moins. Un DMD alimenté par le port USB d'un PC supporte mal 100 % (gels, page web muette).

### Planificateur de luminosité

La case **Planificateur de luminosité** active le programme horaire. Le bouton **Configurer** ouvre la page du planificateur.

![Le planificateur de luminosité, avec trois plages](img/reglages-dmd/fr/luminosite_plages.png)

Sur cette page :

- **+ Ajouter une plage** crée une ligne : une **heure** (champ hh:mm avec horloge) et un **curseur de 0 à 100 %**. Le pourcentage s'affiche à droite ; à 0 %, il affiche **« éteint »** (l'écran est éteint).
- La croix **✕** supprime une plage.
- **Chaque plage s'applique à partir de son heure, jusqu'à la suivante.** La **dernière court jusqu'à la première du lendemain.**
- **24 plages au maximum**. Deux plages ne peuvent pas avoir la **même heure** (un message vous prévient).
- L'heure est celle du **fuseau réglé dans Horloge** (page Widgets & Horloge).
- Un **réglage manuel** de la luminosité (curseur de la page Réglages, bouton physique, scripts) **reste valable jusqu'à la plage suivante**.
- Sans aucune plage : « la luminosité reste celle de la page Réglages ».
- **💾 Enregistrer** garde les plages. **← Réglages** revient à la page précédente. **▶ Reprendre DMD** relance l'affichage normal.

Exemple de la capture : **09:00 → 60 %**, **20:00 → 30 %**, **23:30 → éteint**.

> Le planificateur ne fonctionne que si la case **Planificateur de luminosité** est **cochée sur la page Réglages** (et enregistrée). Le message de la page planificateur parle de cocher « Activer » : c'est cette case.

Pour changer la luminosité **sans la page web** (bouton physique, scripts depuis la Recalbox), voir le guide « Luminosité, planning et ordre des couleurs ».

<a name="ch6"></a>

## 6 · 🚀 Le bloc « Démarrage et modes »

![Le bloc Démarrage et modes](img/reglages-dmd/fr/reglages_bloc_demarrage.png)

Chaque ligne a un bouton **?** : passez la souris dessus (ou touchez-le sur téléphone) pour lire la bulle d'aide.

### Démarrage silencieux

![Bulle d'aide Démarrage silencieux](img/reglages-dmd/fr/reglages_aide_silent_boot.png)

- **Coché** : au démarrage, le DMD affiche **seulement le titre/logo**, sans détails techniques.
- **Décoché (par défaut)** : il affiche aussi l'**adresse IP détectée**, la synchronisation de l'heure, etc. C'est **utile pour diagnostiquer un problème de connexion** au démarrage.

Si vous avez du mal à retrouver l'adresse du DMD, décochez-le : c'est l'adresse à taper dans le navigateur.

### Mode Pinball (VPX)

![Bulle d'aide Mode Pinball](img/reglages-dmd/fr/reglages_aide_vpinball.png)

- **Coché** : le DMD affiche **en direct l'écran DMD des tables Visual Pinball (VPX)** lancées depuis la Recalbox, comme un ZeDMD-WiFi.
- Côté Recalbox, il faut déclarer le DMD : **plugin DMDUtil, `ZeDMDWiFiAddr` = adresse IP de ce DMD**.
- **Aucun redémarrage du DMD au lancement d'une table** : l'image de la table s'affiche directement. À la fin de la partie (ou environ **5 secondes** après l'arrêt de l'image), le DMD **reprend tout seul** son fonctionnement normal. Pendant la table, la playlist et les écrans Recalbox sont suspendus.
- **Décoché** : aucun changement de comportement.
- **Effet au prochain redémarrage du DMD** : utilisez **Enreg. & Redémarrer**.

⚠️ **Attention, lisez ceci** : cocher cette option **autorise un script de la Recalbox à modifier automatiquement le fichier de configuration de Visual Pinball** (`VPinballX-configgen.ini` : plugins DMDUtil/ZeDMD WiFi et AlphaDMD), au démarrage de la Recalbox et après chaque partie. **Décochée, le script est inactif et aucun fichier de la Recalbox n'est touché.** Voir le guide « Pinball (VPX) ».

### Alertes RetroAchievements d'ES (expérimental)

![Bulle d'aide Alertes RetroAchievements d'ES](img/reglages-dmd/fr/reglages_aide_ra_window.png)

Affiche sur le DMD **l'alerte de succès dessinée par EmulationStation lui-même**, à la place de la simple ligne de texte du DMD.

1. Côté Recalbox, réglez **`dmd.zedmd.wifi` = adresse IP de ce DMD**.
2. **Redémarrez le DMD, puis la Recalbox.**

Sous la case, un **voyant d'état** vous renseigne :

- **« ✅ ES connecté »** : EmulationStation est vu par le DMD, l'alerte graphique s'affiche.
- **« ⚠️ ES non vu : succès en texte (ZeDMD WiFi ?) »** : EmulationStation ne s'est **pas encore connecté**. En attendant, le succès s'affiche **en texte**. Vérifiez le réglage `dmd.zedmd.wifi`.

Pendant Pinball, l'alerte n'apparaît que lors d'une partie **VPinball**. La fonction est **expérimentale**.

<a name="ch7"></a>

## 7 · 🖥 Le bloc « Mode Recalbox natif »

![Le bloc Mode Recalbox natif](img/reglages-dmd/fr/reglages_bloc_natif.png)

![Bulle d'aide Mode Recalbox natif](img/reglages-dmd/fr/reglages_aide_native.png)

- **Coché** : le DMD n'exécute **plus aucune** de ses fonctions (playlist, hi-scores, infos, RetroAchievements, horloge, scripts) et devient un **simple afficheur piloté par la Recalbox** elle-même (EmulationStation et libdmdutil, protocole ZeDMD-WiFi). **Seuls la page web, le Wi-Fi et la mise à jour restent actifs.**
- Quand vous cochez la case, une **fenêtre de confirmation** vous rappelle tout ce qui est désactivé et qu'un redémarrage est nécessaire. Vous pouvez refuser.
- **Un redémarrage est nécessaire** pour appliquer (bouton **Enreg. & Redémarrer**).
- **Pour revenir au mode normal** : décochez la case, enregistrez et redémarrez.

Voir le guide « Mode Recalbox natif » pour savoir quand l'utiliser.

<a name="ch8"></a>

## 8 · Les boutons du bas

- **💾 Enregistrer** : enregistre les réglages de la page (luminosité, planificateur, démarrage silencieux, Pinball, RetroAchievements, mode natif). Un message **« Enregistré »** s'affiche. Certains réglages s'appliquent **tout de suite**, d'autres **au prochain redémarrage** (Pinball, mode natif).
- **🔄 Enreg. & Redémarrer** : enregistre, puis redémarre le DMD. À utiliser pour **Pinball** et pour le **mode Recalbox natif**.
- **▶ Reprendre DMD** : après un enregistrement, la page **recopie son message sur l'écran du DMD** et le met en mode « pause / configuration ». Ce bouton le fait **reprendre son affichage normal**.

L'**ordre des couleurs** et le **changement de canal** ont leur propre bouton : ils ne passent pas par **Enregistrer**.

<a name="ch9"></a>

## 9 · Un bloc réservé au Raspberry Pi

Sur la version **Raspberry Pi** du DMD, un bloc supplémentaire peut apparaître : **« Noms de fichiers : accents et espaces »**. Il signale que la **partition média** est en mode ASCII : les logos dont le nom contient un accent ou un espace insécable (certaines tables Pinball, par exemple) ne s'affichent pas. Le bouton **OK** passe la partition en **UTF-8** : l'écran s'éteint une dizaine de secondes, le fichier `/etc/fstab` est **sauvegardé**, **aucun fichier n'est modifié ni supprimé**. En cas d'échec, le montage d'origine est conservé. Il n'apparaît que sur la version Raspberry Pi.

<a name="ch10"></a>

## 10 · Ça ne marche pas ?

### Les couleurs sont fausses

Voir la section 5, « Ordre des couleurs ». Choisissez l'ordre où R est rouge, G vert, B bleu, puis **Appliquer et redémarrer**.

### L'écran gèle ou la page web ne répond plus

Un DMD alimenté par un port USB de PC à **100 %** de luminosité souffre : baissez la luminosité à 35–50 %, ou utilisez une alimentation 5 V plus forte.

### La luminosité change toute seule

Le **planificateur** est coché : ouvrez **Configurer** et vérifiez les plages.

### Je n'arrive plus à retrouver l'adresse du DMD

Décochez le **démarrage silencieux** (section 6), redémarrez : l'adresse s'affiche au démarrage. Voir aussi le guide « Wi-Fi du DMD ».

### Le DMD est resté sur un message après un enregistrement

C'est le mode « pause / configuration » : cliquez **▶ Reprendre DMD**.

### La mise à jour Wi-Fi échoue

Le DMD garde son ancien firmware. Réessayez, en vérifiant le Wi-Fi, ou passez par l'USB (**Web Installer**).

### Après un changement de canal, une fonction a disparu

Elle n'existe que dans l'autre canal (c'est le cas des fonctions « alpha »). Repassez dans le canal qui la contient, ou attendez qu'elle arrive en stable.

<a name="ch11"></a>

## 11 · Pour aller plus loin

- Ordre des couleurs, planning, bouton physique : guide « Luminosité, planning et ordre des couleurs ».
- Choisir entre stable et alpha : guide « Canaux stable et alpha ».
- Fonctions du mode natif : guide « Mode Recalbox natif ».
- Planifier l'affichage des **widgets** par plages horaires : guide « Widgets ».
