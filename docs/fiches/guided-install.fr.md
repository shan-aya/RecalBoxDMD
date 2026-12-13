# 5. 🧭 Installation guidée du toolkit (Mode 1)

[🇬🇧 English](guided-install.md) · **🇫🇷 Français** · [🇪🇸 Español](guided-install.es.md)

> L'onglet **Installation** du toolkit vous guide de bout en bout : une page d'accueil, puis un panneau qui pose toutes les questions et montre l'avancement étape par étape, jusqu'à la **carte microSD prête** pour le DMD. Tout se passe dans le même panneau, sans fenêtres qui s'ouvrent à côté.
> 
> *Disponible dans le toolkit 238118 (stable) et dans l'alpha 238119.*

## 1 · L'accueil : votre situation et votre appareil

![1 · L'accueil : votre situation et votre appareil](img/installation-guidee/fr/01_accueil.png)

**Étape 1** : *Sans Recalbox* (le DMD affiche des GIF, une horloge et des widgets, de manière autonome) ou *Avec une Recalbox* (il affiche la même chose, mais connecté à votre Recalbox il montre aussi ses logos et ses infos).  
**Étape 2** : *DMD ESP32* (carte microSD à glisser dans le DMD) ou *Raspberry Pi* (carte microSD préparée pour le Pi).  
**Étape 3** : le toolkit cherche votre Recalbox tout seul (même renommée) et rappelle ce qu'il faut avoir sous la main : une **carte microSD de 8 Go ou plus** pour l'ESP32 (le toolkit sait la formater en FAT32).  
Puis **Commencer l'installation**. Durée totale : environ 10 minutes, mise en pause possible.

## 2 · Les questions, dans le panneau

![2 · Les questions, dans le panneau](img/installation-guidee/fr/02_questions.png)

À gauche, la liste des étapes avec ce que vous avez déjà répondu. À droite, la question en cours : **dossier des jeux**, **systèmes à traiter**, version de la Recalbox, langue de la description, Wi-Fi du DMD (ESP32), votre Recalbox, image de secours, thèmes, carte microSD, citations, pack de GIF, GIF perso, playlists.  
Les **boutons restent toujours visibles en bas** ; les longues listes (systèmes, thèmes, lecteurs…) défilent seules. Pour un Raspberry Pi, les réglages du Pi sont demandés ici aussi.

## 3 · Citations, GIF perso et playlists

![3 · Citations, GIF perso et playlists](img/installation-guidee/fr/03_citations.png)

Les **thèmes de citations** (citations célèbres, blagues, devinettes, quiz…) s'affichent avec un **aperçu** avant que vous choisissiez. Vous pouvez aussi ajouter vos **propres GIF** (un dossier du PC), puis construire vos **playlists** à partir de vos dossiers et de ceux du pack de 600 GIF : le nom du dossier coché est proposé.

## 4 · L'avancement

![4 · L'avancement](img/installation-guidee/fr/04_avancement.png)

Chaque étape s'affiche avec sa progression : préparation, scripts installés sur votre Recalbox, **lecture de la liste de vos jeux** (la plus longue quand vos jeux sont sur un NAS), conversion des images, index, images par défaut, logos des thèmes, animations de démarrage, pack de GIF, préparation de la copie.  
Vous pouvez **réduire la fenêtre** ; fermer l'application interromprait l'installation. Pause, reprise et stop sont disponibles.

## 5 · La carte microSD est prête

![5 · La carte microSD est prête](img/installation-guidee/fr/05_carte_prete.png)

**ESP32** : à la fin, la copie sur la carte se fait **dans le panneau** : *Copier (remplacer les fichiers existants)*, *Copier (garder les fichiers existants)* ou *plus tard*. Une carte qui a déjà servi à un Raspberry Pi est proposée aussi (elle est reformatée si besoin). Quand c'est fini : *Terminer* vous ramène à l'accueil. Mettez la carte dans le DMD et allumez-le.  
**Raspberry Pi** : le toolkit écrit la carte lui-même (une demande d'administrateur Windows apparaît).

## Questions fréquentes

**Le toolkit ne trouve pas ma Recalbox**

Elle doit être allumée et sur le même réseau que le PC. Cliquez *Vérifier à nouveau* sur l'accueil. Si elle est introuvable, le panneau vous laisse saisir son adresse IP à la main.

**Ma carte microSD n'apparaît pas dans la liste**

Insérez-la puis cliquez *Rafraîchir*. Pour l'ESP32 comme pour le Pi, comptez au moins 8 Go. Une carte neuve ou déjà utilisée pour un Pi est acceptée ; le bouton *Formater en FAT32* est proposé si besoin.

**Je veux arrêter ou mettre en pause**

Utilisez *Pause* / *Stop* sous la barre de progression, ou *Annuler l'installation* pendant les questions. Ne fermez pas la fenêtre pendant le traitement.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
