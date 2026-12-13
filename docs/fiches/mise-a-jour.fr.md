# 27. ⬆️ Mettre à jour le firmware du DMD (sans câble)

[🇬🇧 English](mise-a-jour.md) · **🇫🇷 Français** · [🇪🇸 Español](mise-a-jour.es.md)

> Le câble USB ne sert qu'au **premier** flash. Ensuite les mises à jour passent par le **Wi-Fi** : depuis la page web du DMD ou depuis le toolkit.

## Depuis la page web (ESP32)

![Depuis la page web (ESP32)](img/mise-a-jour/fr/01_fw.png)

Page web du DMD → **Réglages** → section **Firmware** : quand une version est publiée, cliquez **Mettre à jour**.  
Comptez environ **2 minutes** : écran éteint un moment, plusieurs redémarrages. **Ne coupez pas l'alimentation.** La taille et l'empreinte SHA-256 sont vérifiées, et l'ancienne version revient toute seule si la nouvelle ne démarre pas.

## Depuis le toolkit ou sur Raspberry Pi

**ESP32** : toolkit → onglet **Avancé** → **Mode 14**. Il est désactivé si le canal du toolkit (stable ou alpha) diffère de celui du DMD : prenez le toolkit du canal du DMD.  
**Raspberry Pi** : page web → **Réglages** → **Mettre à jour maintenant** (~1 minute), ou **Mode 17** du toolkit.

## Après la mise à jour

Vos réglages et le contenu de la carte microSD sont conservés. Si la page web annonce de **nouveaux scripts Recalbox**, relancez le **Mode 9** (ou le Mode 1).

## Questions fréquentes

**La mise à jour échoue**

Vérifiez le Wi-Fi et l'accès à Internet du DMD. En **mode Recalbox natif** avec un firmware 3.84 ou plus ancien (`echec:heure`) : décochez le mode natif, mettez à jour, recochez-le. En dernier recours, reflashez en USB.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
