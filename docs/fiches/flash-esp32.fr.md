# 2. ⚡ Flasher le firmware sur l'ESP32 (installateur web)

[🇬🇧 English](flash-esp32.md) · **🇫🇷 Français** · [🇪🇸 Español](flash-esp32.es.md)

> Le plus simple : l'**installateur web**, en une minute, depuis Chrome ou Edge. Pas d'Arduino IDE, rien à installer. À faire **une seule fois**, ensuite les mises à jour se font en OTA (voir « Comment mettre à jour le firmware »).

## Option A — installateur web (recommandé)

![Option A — installateur web (recommandé)](img/flash-esp32/fr/01_installer.png)

**1.** Ouvrez https://shan-aya.github.io/RecalBoxDMD/ avec **Chrome ou Edge** (pas Firefox).  
**2.** Branchez l'ESP32 au PC en USB (câble **données**, pas un câble de charge seul).  
**3.** Cliquez le bouton bleu **« Installer le firmware pour ESP32 »** (le bouton Pi est pour le Raspberry Pi) : la page de l'installateur web s'ouvre.  
**4.** Cliquez **« ⚡ Installer RecalBoxDMD »**, puis choisissez le port COM.  
**5.** Cochez **« Erase device »** pour une première installation, ou si l'ESP32 vient d'un autre firmware (par ex. DMDos).  
**6.** Attendez la fin (~1 minute), puis débranchez.  
  
Le dernier firmware précompilé est flashé tel quel depuis le dépôt.

## Autres méthodes

• **esptool** (ligne de commande) : `esptool.py --chip esp32 --port COM3 write_flash 0x0 RecalBox_DMD.ino.merged.bin` (image fusionnée, dossier `binaries/` du dépôt).  
• **Arduino IDE** (compiler soi-même) : carte **ESP32 Dev Module**, flash **4 Mo**, schéma de partition **Huge APP**. Réservé à ceux qui veulent modifier le code.

## Et après ?

Montez l'ESP32 flashé sur la carte DMDos avec la carte SD préparée par le **Mode 1** du toolkit (voir la fiche carte SD), puis alimentez : le premier démarrage vous guide pour le Wi-Fi.  
La ligne `Chip is ESP32-D0WD-V3 (revision vX.X)` affichée pendant le flash donne la révision de la puce ; certaines révisions sont plus sensibles aux alimentations limites.

## Questions fréquentes

**Aucun port COM n'apparaît**

Essayez un autre câble (câble **données**), puis installez le pilote USB de la puce : **CP2102** (Silicon Labs) ou **CH340/CH341** selon votre carte.

**Le bouton Installer ne fait rien**

Utilisez Chrome ou Edge (le navigateur doit gérer le port série) et fermez tout programme qui occupe déjà le port COM (moniteur série, toolkit).

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
