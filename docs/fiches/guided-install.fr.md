# 5. 🧭 Installation guidée — du montage au premier démarrage

[🇬🇧 English](guided-install.md) · **🇫🇷 Français** · [🇪🇸 Español](guided-install.es.md)

> Le guide détaillé, écran par écran, pour préparer son DMD RecalboxDMD sur ESP32 ou Raspberry Pi, avec ou sans Recalbox : montage, programmation, toutes les questions du toolkit, premier démarrage et dépannage. Chaque chapitre dit à qui il s'adresse.

▶️ **Voir la vidéo** : <https://youtu.be/j3GChRgzmEQ>

<a name="ch0"></a>

## 0 · Choisir son parcours

![0 · Choisir son parcours](img/installation-guidee/fr/00_1.png)

**Chapitre 0 · Votre parcours** (Tout le monde)  
Ce guide mène jusqu'à un DMD qui s'allume et affiche quelque chose. Repérez votre cas et ne lisez que ces chapitres :  
• **ESP32 avec Recalbox** : 1, 2, 3, 5, 6, 7, 8, 9, 11, 12, 13, 15, 16  
• **ESP32 sans Recalbox** : 1, 2, 3, 5, 7, 9, 11, 12, 13, 16  
• **Raspberry Pi avec Recalbox** : 1, 4, 5, 6, 8, 10, 11, 12, 14, 15, 16  
• **Raspberry Pi sans Recalbox** : 1, 4, 5, 10, 11, 12, 14, 16  
**ESP32 ou Raspberry Pi ?** Les fonctions sont les mêmes. L'ESP32 coûte moins cher et se monte sans soudure avec la carte DMDos ; le Pi pilote les panneaux à travers une carte fille HUB75.  
Ce qu'il vous faut savoir avant : l'installation sur le PC dure une dizaine de minutes (plus avec beaucoup de jeux) et peut être mise en pause.

<a name="ch1"></a>

## 1.1 · Le matériel côté PC

![1.1 · Le matériel côté PC](img/installation-guidee/fr/01_1.png)

**Chapitre 1 · Avant de commencer** (Tout le monde)  
• Un **PC sous Windows**.  
• Un **lecteur de cartes**.  
• Une **carte microSD de marque** : **8 Go ou plus** pour le DMD ESP32, **16 Go ou plus** pour un Raspberry Pi. Une carte sans marque est la première cause de symptômes étranges (réglages perdus, image figée, retour à l'écran Wi-Fi).  
• Pour le DMD ESP32 : un câble USB de **données** pour la programmation.  
La carte se prépare entièrement sur le PC, sans le DMD.

## 1.2 · Si vous avez une Recalbox

![1.2 · Si vous avez une Recalbox](img/installation-guidee/fr/01_2.png)

Avant de lancer le toolkit, vérifiez trois choses :  
**1.** La Recalbox fonctionne et ses jeux sont **scrapés**, avec leurs **logos** (voir la fiche « Scraper ses jeux » si ce n'est pas le cas).  
**2.** Elle est **allumée**.  
**3.** Elle est sur le **même réseau** que le PC.  
Un jeu sans logo recevra une simple carte avec son nom.

## 1.3 · Télécharger le toolkit

![1.3 · Télécharger le toolkit](img/installation-guidee/fr/01_3.png)

**1.** Ouvrez la page des versions : https://github.com/shan-aya/RecalBoxDMD/releases/latest  
**2.** Prenez la dernière version **stable**, pas une pré-version ALPHA.  
**3.** Choisissez l'**installateur Windows** (`…_Setup.exe`, recommandé) ou la version **portable** (un seul fichier, sans installation).  
**4.** Lancez « RecalBoxDMD Toolkit ».

<a name="ch2"></a>

## 2.1 · Le matériel du DMD ESP32

![2.1 · Le matériel du DMD ESP32](img/installation-guidee/fr/02_1.png)

**Chapitre 2 · Monter le DMD ESP32** (DMD ESP32)  
*DMD ESP32 seulement. Déjà monté, ou Raspberry Pi : passez au chapitre 3 ou 4.*  
• **2 panneaux LED HUB75 64×32**, dans la taille qui convient à votre meuble  
• **1 carte DMDos Board V3** (lecteur de carte microSD intégré)  
• **1 ESP32**  
• **1 alimentation 5 V, 4 A ou plus**  
• **1 tournevis** et des **vis M3** (souvent non fournies)  
Aucune soudure. Comptez environ cinq minutes de montage.

## 2.2 · Étape 1 : assembler les panneaux

![2.2 · Étape 1 : assembler les panneaux](img/installation-guidee/fr/02_2.png)

Posez les deux panneaux **sur leur face**, côte à côte, sur une surface qui ne raye pas. Assemblez-les avec les **pièces de jonction** fournies avec la carte DMDos, sans forcer sur les vis.  
Regardez le dos : les inscriptions et les composants doivent être orientés **de la même façon** sur les deux panneaux.

## 2.3 · Étape 2 : relier les panneaux

![2.3 · Étape 2 : relier les panneaux](img/installation-guidee/fr/02_3.png)

Branchez la **nappe** de la **sortie** du premier panneau vers l'**entrée** du second.  
Enfoncez chaque connecteur à fond : une nappe mal enfichée donne une moitié d'écran noire ou brouillée.

## 2.4 · Étape 3 : poser la carte DMDos

![2.4 · Étape 3 : poser la carte DMDos](img/installation-guidee/fr/02_4.png)

La carte se place sur le connecteur d'**entrée** du premier panneau.  
⚠️ Les deux connecteurs se ressemblent, mais la carte ne fonctionne **que sur l'entrée**. Si rien ne s'affiche à la fin, c'est la première chose à vérifier.

## 2.5 · Étape 4 : câbler l'alimentation

![2.5 · Étape 4 : câbler l'alimentation](img/installation-guidee/fr/02_5.png)

Vissez les fils d'alimentation des **deux** panneaux sur le bornier de la carte :  
• fil **rouge** sur **+5 V** (RED)  
• fil **noir** sur la **masse** (BLACK, GND)  
Tirez doucement sur chaque fil pour vérifier qu'il tient. Ne branchez pas encore : la carte microSD et l'ESP32 viennent au chapitre 13.  
Images du montage : tutoriel de Jamyz Gaming, https://youtu.be/xF8O88XXSwU

<a name="ch3"></a>

## 3.1 · Ouvrir l'installateur web

![3.1 · Ouvrir l'installateur web](img/installation-guidee/fr/03_1.png)

**Chapitre 3 · Programmer l'ESP32** (DMD ESP32)  
*DMD ESP32 seulement. Déjà programmé : chapitre suivant.* À faire **une seule fois** : les mises à jour se font ensuite sans câble.  
**1.** Branchez l'ESP32 au PC avec un câble USB de **données** (un câble de charge seul ne montre aucun port).  
**2.** Fermez les programmes qui utilisent le port série (moniteur série, toolkit).  
**3.** Ouvrez avec **Chrome ou Edge** (pas Firefox) : https://shan-aya.github.io/RecalBoxDMD/install/

## 3.2 · Programmer la carte

![3.2 · Programmer la carte](img/installation-guidee/fr/03_2.png)

**1.** Cliquez sur **Installer RecalBoxDMD**.  
**2.** Dans la fenêtre du navigateur, choisissez le **port COM** de l'ESP32 (débranchez et rebranchez pour repérer lequel apparaît).  
**3.** Cochez **Erase device** pour une première installation, ou si la carte avait un autre firmware.  
**4.** Attendez la fin, environ une minute, sans débrancher.  
**5.** Débranchez l'ESP32.

## 3.3 · Aucun port COM ?

![3.3 · Aucun port COM ?](img/installation-guidee/fr/03_3.png)

Dans l'ordre :  
**1.** Essayez un autre câble (**données**).  
**2.** Essayez un autre port USB du PC.  
**3.** Installez le pilote USB de votre carte : **CP2102** ou **CH340/CH341** (liens en bas de la page de l'installateur).  
**4.** Débranchez, rebranchez, rechargez la page.  
⚠️ Ne chargez pas le firmware DMDos : seuls son matériel et sa carte servent ici.

<a name="ch4"></a>

## 4.1 · Le matériel du DMD Raspberry Pi

![4.1 · Le matériel du DMD Raspberry Pi](img/installation-guidee/fr/04_1.png)

**Chapitre 4 · Monter le DMD Raspberry Pi** (Raspberry Pi)  
*Raspberry Pi seulement.*  
• **Raspberry Pi 3B ou 4**  
• **1 carte fille HUB75** de type RPI2DMD (ou MM Workshop « PiDMD »)  
• **2 panneaux LED HUB75 64×32**, dans la taille qui convient à votre meuble, leurs **nappes** et leur **alimentation**  
La carte microSD sera préparée au chapitre 10 : ne mettez rien dessus à l'avance.

## 4.2 · Étape 1 : enficher la carte fille

![4.2 · Étape 1 : enficher la carte fille](img/installation-guidee/fr/04_2.png)

Pi **débranché**, enfichez la carte fille sur les broches (GPIO), bien alignée et à fond. Un décalage d'une rangée empêche tout affichage.  
Photo : carte de MM Workshop ; d'autres modèles existent.

## 4.3 · Étape 2 : brancher les nappes

![4.3 · Étape 2 : brancher les nappes](img/installation-guidee/fr/04_3.png)

Au dos de chaque panneau, les **flèches** donnent le sens.  
**1.** Une nappe va de la carte fille vers l'**entrée** du premier panneau.  
**2.** Une seconde nappe va de la **sortie** du premier vers l'**entrée** du suivant.

## 4.4 · Étape 3 : alimentation et bouton

![4.4 · Étape 3 : alimentation et bouton](img/installation-guidee/fr/04_4.png)

Alimentez les panneaux et le Pi en suivant la **notice du vendeur** de votre carte fille.  
Un **bouton** est possible entre la broche **GPIO 21** et la masse : il n'est pas obligatoire.  
Ne mettez pas sous tension avant d'avoir la carte microSD (chapitre 10).  
Photos : boutique RPI2DMD.

<a name="ch5"></a>

## 5.1 · Vos deux choix

![5.1 · Vos deux choix](img/installation-guidee/fr/05_1.png)

**Chapitre 5 · L'accueil : deux choix** (Tout le monde)  
Ouvrez le toolkit, onglet **Installation**.  
**Étape 1, votre situation**  
• *Sans Recalbox* : le DMD affiche des GIF, une horloge et des widgets, de façon autonome.  
• *Avec une Recalbox* : la même chose, plus les logos et les infos de vos jeux.  
**Étape 2, votre appareil** : *DMD ESP32* ou *Raspberry Pi*. Ce choix décide de la carte préparée : vérifiez-le.

## 5.2 · Vérifier, puis commencer

![5.2 · Vérifier, puis commencer](img/installation-guidee/fr/05_2.png)

**Étape 3** : le toolkit cherche votre Recalbox tout seul et rappelle quoi avoir sous la main. Un voyant vert « Recalbox trouvée » : c'est bon. Sinon, allumez-la et cliquez **Vérifier à nouveau**.  
L'encadré de gauche annonce les grandes étapes et leur durée (environ 10 minutes au total).  
**Étape 4** : cliquez **Commencer l'installation**. Le guide pose ses questions une par une (la liste est à gauche), puis travaille seul. **Annuler l'installation** reste possible pendant les questions.

<a name="ch6"></a>

## 6.1 · Dossier des jeux et systèmes

![6.1 · Dossier des jeux et systèmes](img/installation-guidee/fr/06_1.png)

**Chapitre 6 · Vos jeux** (Avec Recalbox)  
*Avec Recalbox seulement.*  
**Dossier des jeux** : indiquez le dossier **ROMS** de votre Recalbox, sur le réseau (partage) ou sur un disque, avec **Parcourir**, puis **Suivant**.  
**Systèmes à traiter** : tout est coché d'office. Décochez ceux dont vous n'avez pas besoin (**Tout cocher / Tout décocher** aident) : l'installation sera plus courte. Puis **Suivant**.  
Si la liste est vide, le dossier choisi n'est pas le bon : remontez ou descendez d'un niveau.

## 6.2 · La version de votre Recalbox

![6.2 · La version de votre Recalbox](img/installation-guidee/fr/06_2.png)

C'est la question **la plus importante** : elle dit au toolkit où chercher les logos.  
• Gardez la proposition si vous hésitez, le toolkit la vérifie juste après.  
• **Comment scraper ?** montre les réglages à faire dans Recalbox.  
• ⚠️ **Nettoyer les dossiers avant scrape** efface les anciennes images du profil choisi (pas les jeux). C'est **irréversible** : n'y touchez que si vous allez refaire le scrape.  
Puis **Continuer**.

## 6.3 · Recalbox 10.1 et plus : champ « logo »

![6.3 · Recalbox 10.1 et plus : champ « logo »](img/installation-guidee/fr/06_3.png)

Dans Recalbox, menu **SCRAPEUR**, réglez **SELECT LOGO TYPE** sur **CLEAR**, puis lancez le scrape.  
Si vos jeux avaient déjà été scrapés autrement, vérifiez le **filtre** : « uniquement non scrapés » les ignorerait.

## 6.4 · Versions plus anciennes : « marquee »

![6.4 · Versions plus anciennes : « marquee »](img/installation-guidee/fr/06_4.png)

Sans le champ « SELECT LOGO TYPE » (Recalbox 9.x, et aussi 10.0.x), réglez **Sélectionnez le type de vignette** sur **MARQUEE**, et non le « type d'image ».  
Choisissez ensuite le profil correspondant dans le toolkit.

## 6.5 · Le contrôle des logos

![6.5 · Le contrôle des logos](img/installation-guidee/fr/06_5.png)

Le toolkit vérifie votre choix sur un échantillon de jeux. S'il trouve peu de logos, il affiche les comptes et propose la version qui convient mieux.  
⚠️ Cet avis n'est fiable qu'après un **scrape complet**, avec les mêmes réglages partout. Si seuls quelques systèmes ont été scrapés, refaites le scrape avant d'accepter.

## 6.6 · La langue des descriptions

![6.6 · La langue des descriptions](img/installation-guidee/fr/06_6.png)

La description d'un jeu s'affiche dans la **langue utilisée pour le scrape** : elle n'est jamais traduite.  
Si c'est la bonne, répondez **Oui**. Sinon, refaites d'abord le scrape dans Recalbox avec la bonne langue, puis revenez.

<a name="ch7"></a>

## 7.1 · Choisir et tester le réseau

![7.1 · Choisir et tester le réseau](img/installation-guidee/fr/07_1.png)

**Chapitre 7 · Le Wi-Fi du DMD ESP32** (DMD ESP32)  
*DMD ESP32 seulement (sur Raspberry Pi, le Wi-Fi se règle au chapitre 10).*  
**1.** Choisissez votre réseau **2,4 GHz** dans la liste (le 5 GHz ne fonctionne pas). **Actualiser** relance la recherche.  
**2.** Tapez le mot de passe (l'œil permet de le relire).  
**3.** Cliquez **Vérifier** : le PC s'y connecte un court instant pour le tester.  
**4.** **Continuer** devient actif quand le test réussit.  
**Ignorer** est possible : le DMD créera son propre réseau **RecalBox-DMD-Config** au premier démarrage, à régler depuis un téléphone.

## 7.2 · Une adresse qui ne change pas

![7.2 · Une adresse qui ne change pas](img/installation-guidee/fr/07_2.png)

Les scripts de la Recalbox joignent le DMD par son adresse : si elle change, plus rien ne s'affiche, sans message d'erreur.  
Choisissez **une seule** méthode :  
• **Réservation d'adresse sur votre box** : le plus simple.  
• **Adresse fixe** dans le toolkit : cochez la case, puis remplissez les champs.  
⚠️ Jamais les deux : cela crée des conflits difficiles à diagnostiquer.

<a name="ch8"></a>

## 8.1 · La Recalbox détectée

![8.1 · La Recalbox détectée](img/installation-guidee/fr/08_1.png)

**Chapitre 8 · La Recalbox et son habillage** (Avec Recalbox)  
*Avec Recalbox seulement.*  
Le toolkit affiche l'adresse trouvée. Vérifiez que c'est **la bonne** (surtout si plusieurs Recalbox sont allumées), puis **Oui** pour y installer les scripts.

## 8.2 · D'autres Recalbox

![8.2 · D'autres Recalbox](img/installation-guidee/fr/08_2.png)

Vous en avez plusieurs ? Saisissez leurs adresses **séparées par des virgules**, sinon laissez vide.  
Le DMD basculera seul sur celle qui est allumée.

## 8.3 · Recalbox injoignable

![8.3 · Recalbox injoignable](img/installation-guidee/fr/08_3.png)

**1.** Vérifiez qu'elle est allumée et sur le même réseau.  
**2.** Cliquez **Ressaisir l'IP** et tapez son adresse (elle s'affiche dans les réglages réseau de la Recalbox).  
**3.** Toujours rien : **Mode 9 plus tard**, et continuez. Vous installerez les scripts ensuite depuis l'onglet **Avancé**, ou en les copiant dans `share/userscripts`.  
⚠️ Sans les scripts, le DMD ne montre que la playlist et l'horloge.

## 8.4 · L'image de secours

![8.4 · L'image de secours](img/installation-guidee/fr/08_4.png)

C'est l'image affichée quand un jeu ou un système n'a rien à montrer.  
• **Non** : le visuel du projet est utilisé.  
• **Oui** : choisissez une proposition, ou **Importer mon image** (redimensionnée automatiquement en 128×32).  
Modifiable plus tard depuis l'onglet **Avancé**. Les images de systèmes sont installées en trois langues et suivent celle de la Recalbox.

## 8.5 · Les thèmes

![8.5 · Les thèmes](img/installation-guidee/fr/08_5.png)

Le DMD peut montrer les **logos de consoles du thème** que vous utilisez dans Recalbox.  
• **Oui** : cochez ensuite les thèmes à installer (celui que vous utilisez au minimum).  
• **Non** : les logos par défaut sont gardés ; modifiable plus tard dans la page web du DMD.

<a name="ch9"></a>

## 9 · Choisir et formater la carte

![9 · Choisir et formater la carte](img/installation-guidee/fr/09_1.png)

**Chapitre 9 · La carte du DMD ESP32** (DMD ESP32)  
*DMD ESP32 seulement.*  
**1.** Insérez la carte dans le PC, cliquez **Rafraîchir**.  
**2.** Sélectionnez-la : vérifiez la **lettre** et la **taille**.  
**3.** Carte neuve, en exFAT ou de plus de 32 Go : **Formater en FAT32**.  
⚠️ Formater **efface tout** : vérifiez deux fois la lettre du lecteur.  
**4.** **OK**.  
La carte n'apparaît pas ? Réinsérez-la, rafraîchissez, essayez un autre lecteur, vérifiez qu'elle est visible dans l'Explorateur Windows.

<a name="ch10"></a>

## 10.1 · La carte à écrire

![10.1 · La carte à écrire](img/installation-guidee/fr/10_1.png)

**Chapitre 10 · La carte du Raspberry Pi** (Raspberry Pi)  
*Raspberry Pi seulement.*  
Insérez une carte de **16 Go au moins** et choisissez-la dans « Carte microSD à écrire ».  
⚠️ Elle sera **entièrement effacée** : vérifiez que c'est la bonne.  
**Image du système** : laissez *Automatique*, le système Raspberry Pi OS Lite est téléchargé et vérifié tout seul.

## 10.2 · Les réglages du Pi

![10.2 · Les réglages du Pi](img/installation-guidee/fr/10_2.png)

**Nom du Pi** : `rbpidmd` convient.  
**Utilisateur** et **mot de passe** (six caractères au moins), à confirmer. Notez-les.  
**Wi-Fi** : **Rechercher**, choisissez votre réseau, tapez son mot de passe. Avec un câble Ethernet, **laissez vide**.  
**Pays Wi-Fi** : le vôtre.  
**IP de la Recalbox** : **Détecter**, ou saisissez-la (jusqu'à 4, séparées par des virgules). Sans Recalbox, laissez vide.

## 10.3 · L'écriture

![10.3 · L'écriture](img/installation-guidee/fr/10_3.png)

Windows demande une **autorisation d'administrateur** pour écrire la carte : acceptez.  
Laissez l'écriture aller au bout sans retirer la carte.

<a name="ch11"></a>

## 11.1 · Les citations

![11.1 · Les citations](img/installation-guidee/fr/11_1.png)

**Chapitre 11 · Citations, animations et playlists** (Tout le monde)  
Citations célèbres, blagues, devinettes, quiz : le DMD les fait défiler quand rien ne se passe.  
**Oui** : cochez les thèmes qui vous plaisent (l'aperçu montre le rendu). **Non** : vous pourrez les ajouter plus tard.

## 11.2 · Le pack de 600 animations

![11.2 · Le pack de 600 animations](img/installation-guidee/fr/11_2.png)

Un pack **gratuit** de 600 GIF aux thèmes variés. **Oui** lance le téléchargement tout de suite, en arrière-plan, pendant que vous répondez à la suite.  
La question suivante propose d'ajouter **vos propres GIF** (un dossier du PC) : **Oui** ou **Plus tard**.

## 11.3 · Les playlists

![11.3 · Les playlists](img/installation-guidee/fr/11_3.png)

La playlist **ALL** (tous les GIF) existe déjà : cette étape est **facultative**.  
Pour en créer une : donnez un **nom**, cochez des dossiers, puis **Créer la playlist**. Sinon **Plus tard** : l'onglet **Playlist** reste disponible.  
La playlist active se choisit ensuite dans la page web du DMD.

<a name="ch12"></a>

## 12.1 · Suivre l'avancement

![12.1 · Suivre l'avancement](img/installation-guidee/fr/12_1.png)

**Chapitre 12 · Le toolkit travaille** (Tout le monde)  
Les questions sont finies. À gauche la liste des étapes, à droite celle en cours.  
Vous pouvez **réduire** la fenêtre, **mais ne la fermez pas** : cela interromprait l'installation.  
**Pause**, **Reprise** et **Stop** sont en bas ; **Voir le détail technique** montre ce qui se passe.  
La lecture de la liste de vos jeux est l'étape la plus longue quand ils sont sur un NAS.

## 12.2 · Sans Recalbox : plus court

![12.2 · Sans Recalbox : plus court](img/installation-guidee/fr/12_2.png)

Sans Recalbox, il n'y a ni scripts ni logos à convertir : quelques étapes seulement (dossier de travail, animations de démarrage, pack de GIF, copie).

<a name="ch13"></a>

## 13.1 · Copier sur la carte

![13.1 · Copier sur la carte](img/installation-guidee/fr/13_1.png)

**Chapitre 13 · Copie et premier démarrage : ESP32** (DMD ESP32)  
*DMD ESP32 seulement.* Vérifiez que la carte choisie est toujours dans le PC.  
• **Copier (remplacer les fichiers existants)** : carte neuve ou mise à jour.  
• **Copier (garder les fichiers existants)** : seuls les nouveaux sont ajoutés.  
• **Terminer (copier plus tard)** : le dossier préparé reste sur le PC.  
Ne retirez pas la carte pendant la copie. Si elle échoue : renfoncez la carte, puis **Réessayer**.

## 13.2 · Finir le montage

![13.2 · Finir le montage](img/installation-guidee/fr/13_2.png)

**1.** Éjectez la carte depuis Windows.  
**2.** Glissez-la dans le lecteur de la carte DMDos.  
**3.** Enfichez l'ESP32 par-dessus, dans le bon sens, sans broche décalée.  
**4.** Alimentez par son **port USB-C** avec un câble **court et solide**, sur un chargeur ou un hub alimenté.  
Une alimentation faible fige ou brouille l'affichage : reflasher n'y change rien. Vous pouvez aussi baisser la luminosité dans la page web.

## 13.3 · Premier démarrage

![13.3 · Premier démarrage](img/installation-guidee/fr/13_3.png)

Le DMD joue son **animation de démarrage** (nom et version du firmware), puis sa playlist.  
**Wi-Fi non réglé ?** Il ouvre le réseau **RecalBox-DMD-Config** : connectez-y un téléphone et suivez la page (adresse 192.168.4.1).  
**Écran noir ?** Alimentation, puis carte DMDos sur l'**entrée**, puis nappe, puis carte microSD bien enfoncée.

<a name="ch14"></a>

## 14.1 · Insérer la carte et démarrer

![14.1 · Insérer la carte et démarrer](img/installation-guidee/fr/14_1.png)

**Chapitre 14 · Premier démarrage : Raspberry Pi** (Raspberry Pi)  
*Raspberry Pi seulement.* La carte est déjà écrite, **rien à copier**.  
Insérez-la dans le Pi, puis branchez-le. Il finit de s'installer seul, en **trois à quatre minutes** : ne le débranchez pas.

## 14.2 · La page de configuration

Le DMD affiche ensuite l'**adresse de sa page de configuration** (ou essayez http://rbpidmd.local/). Ouvrez-la sur votre PC ou votre téléphone et enregistrez vos réglages.  
**Pas de Wi-Fi valide ?** Le Pi ouvre le réseau **RecalBox-DMD-Config** : rejoignez-le depuis un téléphone (192.168.4.1).  
**L'image scintille ?** Réglez `gpio_slowdown` (1 à 4) dans `config.ini`.

<a name="ch15"></a>

## 15.1 · Le test

![15.1 · Le test](img/installation-guidee/fr/15_1.png)

**Chapitre 15 · Le test avec la Recalbox** (Avec Recalbox)  
*Avec Recalbox.* Allumez la Recalbox et le DMD, puis parcourez une liste de jeux : le **logo du jeu sélectionné** doit apparaître sur le DMD.  
**Rien ne change ?** Vérifiez, dans l'ordre : scripts installés (**Mode 9**), adresse de la Recalbox saisie dans le DMD, adresse du DMD inchangée.

## 15.2 · Une jaquette à la place du logo ?

![15.2 · Une jaquette à la place du logo ?](img/installation-guidee/fr/15_2.png)

La version de Recalbox choisie ne correspond pas à votre scrape.  
Le **Mode 8** (onglet **Avancé**) liste ce qui existe réellement pour chaque système et chaque jeu. Corrigez le réglage, puis relancez l'installation.

<a name="ch16"></a>

## 16 · Demander de l'aide

![16 · Demander de l'aide](img/installation-guidee/fr/16_1.png)

**Chapitre 16 · Besoin d'aide** (Tout le monde)  
Onglet **Diagnostic** du toolkit :  
**1.** Sur le Discord du projet (https://discord.gg/CYAyGJSvp4), tapez `/dmdlink` pour obtenir un **code d'appairage**.  
**2.** Saisissez-le, puis **Demande de support**. Rien ne part sans votre clic et les mots de passe sont masqués.  
**Exporter (.zip)** permet aussi de joindre le rapport vous-même à un message.  
Indiquez toujours votre appareil (ESP32 ou Raspberry Pi) et joignez une photo du montage.

## Questions fréquentes

**Le toolkit ne trouve pas ma Recalbox**

Elle doit être allumée et sur le même réseau que le PC. Cliquez *Vérifier à nouveau* sur l'accueil. Si elle est introuvable, le panneau vous laisse saisir son adresse IP à la main.

**Ma carte microSD n'apparaît pas dans la liste**

Insérez-la puis cliquez *Rafraîchir*. Pour l'ESP32 comme pour le Pi, comptez au moins 8 Go. Une carte neuve ou déjà utilisée pour un Pi est acceptée ; le bouton *Formater en FAT32* est proposé si besoin.

**Je dois recommencer : est-ce risqué ?**

Non. Relancez l'installation ; choisissez *Copier (garder les fichiers existants)* pour ne pas écraser ce qui est déjà sur la carte.

**Je veux arrêter ou mettre en pause**

*Pause* / *Stop* en bas de la fenêtre, ou *Annuler l'installation* pendant les questions. Ne fermez pas la fenêtre pendant le traitement.

**Rien ne marche après une mise à jour**

Les scripts de la Recalbox sont peut-être trop anciens : relancez le **Mode 9** (onglet Avancé).

**Des jeux n'ont pas de logo**

Scrapez-les dans Recalbox avec le bon réglage (chapitre 6), puis relancez l'installation.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
