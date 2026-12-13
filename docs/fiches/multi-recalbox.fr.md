# 26. 🔁 Plusieurs Recalbox, plusieurs DMD

[🇬🇧 English](multi-recalbox.md) · **🇫🇷 Français** · [🇪🇸 Español](multi-recalbox.es.md)

> Un seul DMD peut suivre **jusqu'à 4 Recalbox** (il bascule tout seul sur celle qui répond), et plusieurs DMD peuvent suivre la **même** Recalbox (un ESP32 et un Raspberry Pi en même temps, par exemple).

## Plusieurs Recalbox, un seul DMD

![Plusieurs Recalbox, un seul DMD](img/multi-recalbox/fr/01_multi.png)

Page web du DMD → **Wi-Fi** : listez jusqu'à **4 IP** de Recalbox, séparées par des virgules (ou `recalbox_ips=` dans `config.ini`), puis choisissez **Cible = Automatique** ou une Recalbox imposée (1 à 4).  
Le DMD reste sur celle qui répond ; quand elle s'éteint, il **sonde les autres et bascule seul**, sans reconfiguration ni redémarrage. Les paquets de l'autre Recalbox listée sont ignorés pour ne jamais mélanger deux consoles. Le toolkit (Modes 1 et 9) accepte aussi plusieurs IP.

## Plusieurs DMD, une même Recalbox

Chaque DMD qui s'annonce à une Recalbox est alimenté par elle (marquee, scores, succès, widgets) : un **ESP32 et un Raspberry Pi** peuvent donc afficher la même Recalbox en même temps, même avec une seule adresse. Le choix reste dans la page web de **chaque** DMD : avec 2 Recalbox et 2 DMD, chacun suit la sienne. Un DMD qui se tait depuis **2 minutes** n'est plus alimenté.  
Nécessite les scripts Recalbox de la version 10 (**Mode 9**).

## Questions fréquentes

**Faut-il refaire quelque chose quand une Recalbox s'éteint ?**

Non en mode **Automatique** : le DMD bascule seul sur une autre Recalbox listée, ou revient à sa playlist.

**Les scripts doivent-ils être installés sur chaque Recalbox ?**

Oui : lancez le **Mode 9** pour chacune (le toolkit accepte plusieurs IP).

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
