# 3. 🥧 Le DMD sur Raspberry Pi — installation avec le toolkit

[🇬🇧 English](raspberry-pi.md) · **🇫🇷 Français** · [🇪🇸 Español](raspberry-pi.es.md)

> Le même DMD avec un **Raspberry Pi** à la place de l'ESP32 : mêmes scripts Recalbox, même contenu de carte, mêmes pages web, mêmes widgets et thèmes. Le toolkit prépare **toute la carte SD du Pi** en un clic (**Mode 1**, cible Raspberry Pi).

## Matériel

![Matériel](img/raspberry-pi/fr/01_pi.png)

• **Raspberry Pi 3B ou Pi 4** (validés ; Pi 400/CM4, Pi 2, Zero 2 prévus mais non testés).  
• Une **carte d'interface HUB75** de type RPI2DMD (rpi2dmd.fr, ou MM Workshop « PiDMD »).  
• **2 dalles P5 64×32** en chaîne (128×32).  
• Un bouton physique optionnel entre GPIO 21 et GND.  
Si l'image scintille, réglez `gpio_slowdown` (1 à 4) dans `config.ini` ; le logiciel choisit une valeur selon le modèle.

## Installer

**1.** Toolkit PC → en haut, **Cible : Raspberry Pi**.  
**2.** **Mode 1** : l'assistant part d'une **carte SD vierge** et prépare une carte prête : formatage, Raspberry Pi OS Lite, votre Wi-Fi / utilisateur / SSH, logiciel du DMD et vos logos dans une partition `RBPIDMD`. Windows demande les droits administrateur ; **la carte est effacée** après confirmation.  
**3.** Insérez la carte dans le Pi, alimentez, attendez **2 à 3 minutes** : le DMD affiche **Page de configuration** et son adresse (ou `http://rbpidmd.local/`).  
**4.** Renseignez l'IP de la Recalbox dans les réglages Wi-Fi puis lancez le **Mode 9** : les scripts sont **les mêmes** que pour l'ESP32.  
  
Sans Wi-Fi valide, le Pi ouvre le réseau **RecalBox-DMD-Config** (adresse 192.168.4.1).

## Mettre à jour le Pi

• **Page web du DMD** → **Réglages** : un avis apparaît quand une version est publiée, bouton **Mettre à jour maintenant** (~1 minute, SHA-256 vérifié, **retour automatique** à la version précédente si le démarrage échoue).  
• Ou **Mode 17** du toolkit (installer / mettre à jour sur un Pi déjà démarré).  
Votre `config.ini` et le contenu de la carte ne sont jamais écrasés. Le **Mode 16** prépare seulement une carte (remplace Raspberry Pi Imager).

## Questions fréquentes

**ESP32 ou Raspberry Pi ?**

Mêmes fonctions. L'ESP32 est moins cher et se monte sans soudure avec la carte DMDos (dalles P4) ; le Pi pilote des dalles P5 via une carte HUB75. Dans votre post de support, précisez toujours lequel vous utilisez.

**Le Pi n'a pas de Wi-Fi qui marche, comment le configurer ?**

Connectez un téléphone au réseau **RecalBox-DMD-Config** (192.168.4.1) créé par le Pi et renseignez votre réseau. Mieux : saisissez-le dès le Mode 1.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
