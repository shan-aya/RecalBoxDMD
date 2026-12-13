# 6. 💾 Préparer la carte SD avec le Mode 1 du toolkit

[🇬🇧 English](sd-card-mode1.md) · **🇫🇷 Français** · [🇪🇸 Español](sd-card-mode1.es.md)

> Le **Mode 1** (onglet **Installation**) enchaîne tout : il lit vos jeux Recalbox, convertit les logos au format du DMD, construit les index, installe les scripts côté Recalbox et copie le tout sur la **carte SD du DMD**. C'est la première chose à faire, avant même d'allumer le DMD.

## Installer le toolkit

Page **Releases** du projet : https://github.com/shan-aya/RecalBoxDMD/releases  
• **Installateur Windows** (recommandé) : `RecalBoxDMD_Toolkit_Setup.exe`.  
• **Portable** : `RecalBoxDMD_GUI.exe`, un seul fichier, sans installation ni Python.  
Lancez ensuite « RecalBoxDMD Toolkit ».

## Lancer le Mode 1

![Lancer le Mode 1](img/carte-sd-mode1/fr/01_main.png)

**1.** Dans Recalbox, **scrapez** vos jeux (fiche « Scraper ses jeux »).  
**2.** Toolkit → onglet **Installation** : choisissez **Sans** ou **Avec une Recalbox**, puis votre appareil (**DMD ESP32** ou **Raspberry Pi**).  
**3.** Cliquez **Commencer l'installation**.  
**4.** Répondez aux questions dans le panneau : dossier des jeux, systèmes, version de la Recalbox, Wi-Fi, carte microSD…  
**5.** Insérez la carte SD : à la fin, la copie se fait dans le même panneau.  
  
Le Mode 1 enchaîne : extraction gamelist → conversion raw565 → index → images de repli → scripts Recalbox → copie SD.

## Le Wi-Fi se règle ici aussi

L'étape Wi-Fi du Mode 1 **scanne vos réseaux**, teste le mot de passe en vraie connexion depuis le PC et l'écrit dans `config.ini` **avant** que la carte n'aille dans le DMD : le DMD rejoint votre réseau dès son premier démarrage, sans passer par son portail de configuration.

## Ce que contient la carte

Carte en **FAT32** (ESP32) :  
• `config.ini` à la racine  
• `systems/<système>/` : un `.raw565` par jeu (+ `.raw565pack`/`.meta` pour les animés) et `_defaults/` (images de repli)  
• `gifs/` : les playlists d'attente · `playlists/`  
• `games_cache.bin` et `systems_cache.dat` : les index  
Taille : prévoyez de la marge, un logo animé pèse ~8 Ko par image.

## Questions fréquentes

**Aucun lecteur amovible détecté**

Vérifiez que la carte est visible dans l'Explorateur Windows. L'appareil choisi dans le toolkit (ESP32 ou Raspberry Pi) doit correspondre à votre carte.

**Le DMD affiche la mauvaise image (jaquette au lieu du logo)**

Vérifiez la **version Recalbox** choisie et refaites le scrape comme indiqué par « Comment scraper ? ». Le **Mode 8** (onglet Avancé) liste ce qui existe réellement par système et par jeu.

**Affichage lent ou écran noir entre les jeux**

Confirmez que le **Mode 1** est allé au bout. Si la carte est rapide, vous pouvez augmenter le seuil de système lent (onglet Paramètres).

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
