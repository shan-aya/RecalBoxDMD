# 22. 🔘 Le bouton physique (GPIO 21) et ses gestes

[🇬🇧 English](physical-button.md) · **🇫🇷 Français** · [🇪🇸 Español](physical-button.es.md)

> Un simple bouton entre **GPIO 21 et GND** (résistance de rappel interne, rien d'autre à ajouter) permet de piloter le DMD : GIF suivant, pause, horloge tout de suite, luminosité… Chaque **geste** reçoit l'action de votre choix.

## Le câblage

![Le câblage](img/bouton/fr/01_wiring.png)

Un bouton poussoir **normalement ouvert** entre la broche **GPIO 21** et **GND**. Même branchement sur **ESP32** et sur **Raspberry Pi**. La résistance de rappel est interne : n'ajoutez ni résistance ni tension.

## Les gestes et les actions

Page web du DMD → **Bouton** (`/config/button`) : cochez d'abord **Activé**, puis une action par geste.  
• **Court** · **Double** · **Long** (1,5 s) · **Très long** (10 s). Les deux durées se règlent en bas de la page.  
• **11 actions** pour chaque geste : aucune action, GIF suivant, pause/reprise, séquence widgets maintenant, luminosité (cycle 25-100 %), écran éteint/allumé, écran d'information (IP, version, Wi-Fi), afficher l'URL de config, reprendre DMD, horloge seule maintenant, **diagnostic Wi-Fi / Recalbox**.  
• Le **très long** en ajoute **2 de maintenance** : mode Wi-Fi de secours (AP) et redémarrer.  
Si un double appui est réglé, l'appui court attend 0,35 s avant de partir.

## Et le bouton BOOT de l'ESP32 ?

C'est un autre bouton, déjà présent sur la carte : un **appui court** lance le **diagnostic Wi-Fi / Recalbox** (voir la fiche Wi-Fi). Le Pi n'en a pas : utilisez l'action « diagnostic » du bouton GPIO 21.

## Questions fréquentes

**Le DMD réagit tout seul / redémarre sans raison**

Si des actions sont réglées sur le bouton **alors qu'aucun bouton n'est branché**, la broche flottante peut produire des **appuis fantômes**. Débranchez l'usage du bouton (actions à « aucune ») ou branchez réellement un bouton, et vérifiez la version du firmware.

**Quel bouton choisir ?**

Tout bouton poussoir simple, normalement ouvert, convient (fils sur GPIO 21 et GND).

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
