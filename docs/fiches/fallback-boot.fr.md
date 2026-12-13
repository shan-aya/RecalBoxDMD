# 18. 🖼️ Image de secours et animations de démarrage

[🇬🇧 English](fallback-boot.md) · **🇫🇷 Français** · [🇪🇸 Español](fallback-boot.es.md)

> Deux petits plaisirs de personnalisation : l'**image de secours** affichée quand aucune image ne correspond au jeu, et l'**animation de démarrage** (avec des versions de fête).

## L'image de secours (Mode 10)

![L'image de secours (Mode 10)](img/secours-boot/fr/01_default.png)

Quand rien ne correspond à un jeu (ni image, ni carte texte), le DMD affiche l'image de secours. **4 sont fournies** (Recalbox, JAMMA, RGB Dual, RGB Dual 2), ou **importez la vôtre** (redimensionnée automatiquement en 128×32).  
Toolkit → **Avancé** → **Mode 10** : choisissez ou réinitialisez l'image ; elle est **envoyée au DMD par Wi-Fi** (ESP32 et Pi), sans sortir la carte SD. Elle se choisit aussi au Mode 1.

## Les autres images fournies

![Les autres images fournies](img/secours-boot/fr/02_jamma.png)

Exemple : le thème **JAMMA**.

## L'animation de démarrage (Mode 19)

Au démarrage, le DMD joue l'animation **Shan_ayA**, et sa **version de fête** autour d'**Halloween, Noël, Nouvel An, Saint-Valentin et Pâques**. Sur le Pi, les six fichiers (`gifs/_boot/`) arrivent avec la mise à jour du démon. Sur ESP32, ou pour les renvoyer : toolkit → **Mode 19** les envoie par Wi-Fi, vérifiés (taille et empreinte).

## Questions fréquentes

**Je veux un démarrage silencieux**

Page web du DMD → **Réglages** → démarrage **silencieux** ou normal.

**L'image de secours apparaît pour tous mes jeux**

Les images des jeux ne sont pas sur la carte : refaites le **Mode 1** (ou vérifiez avec le **Mode 8**), et voyez la fiche **Logos de systèmes**.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
