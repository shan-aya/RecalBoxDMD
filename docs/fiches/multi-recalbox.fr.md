# 26. 🔀 Plusieurs Recalbox, plusieurs DMD

[🇬🇧 English](multi-recalbox.md) · **🇫🇷 Français** · [🇪🇸 Español](multi-recalbox.es.md)

> Un seul DMD peut connaître **jusqu'à 4 Recalbox** et basculer tout seul sur celle qui répond ; plusieurs DMD peuvent suivre la **même** Recalbox, par exemple un ESP32 et un Raspberry Pi en même temps. Tout se règle sur la page web **Wi-Fi**, bloc **MQTT/UDP**.

▶️ **Voir la vidéo** : <https://youtu.be/FzdHW02J6tI?t=116>

*Captures en version **stable**. Les adresses sont des valeurs factices.*

## 1 · Plusieurs Recalbox, un seul DMD

![Le bloc MQTT/UDP avec deux Recalbox](img/multi-recalbox/fr/multi_bloc_mqtt.png)

1. Page web du DMD → **Wi-Fi** → bloc **MQTT/UDP**.
2. **IP Recalbox** : saisissez les adresses, **séparées par des virgules** (le DMD accepte aussi le point-virgule ou l'espace). **4 adresses au maximum** ; les doublons sont ignorés. En fichier, c'est la ligne `recalbox_ips=` de `config.ini`.
3. **Recalbox cible** : choisissez le comportement (voir ci-dessous).
4. **Enregistrer**.

### Les deux façons de choisir

| Recalbox cible | Comportement |
|---|---|
| **Automatique (première joignable)** | Le DMD reste sur la Recalbox **active**. Si elle ne répond plus (silence confirmé sur **deux contrôles de suite**, soit quelques dizaines de secondes), il **sonde les autres** adresses de la liste et **bascule seul** sur la première qui répond. Aucun redémarrage ni reconfiguration. |
| **1, 2, 3 ou 4** | Le DMD suit **uniquement** la Recalbox correspondante (n° dans l'ordre de la liste). **Pas de bascule automatique** : si elle s'éteint, le DMD revient à sa playlist. |

Sous la liste, « **Recalbox active : …** » indique l'adresse actuellement suivie.

Seule la Recalbox **active** commande le DMD : les paquets des autres Recalbox listées sont **ignorés**, pour ne jamais mélanger deux consoles. La bascule ne réécrit rien sur la carte SD (pas de risque de fichier tronqué en cas de coupure).

Le toolkit (Modes 1 et 9) accepte aussi plusieurs adresses.

## 2 · Plusieurs DMD, une même Recalbox

Chaque DMD qui s'annonce à une Recalbox est alimenté par elle (marquee, scores, succès, widgets). Un **ESP32 et un Raspberry Pi** peuvent donc afficher la même Recalbox en même temps, même avec une seule adresse.

Le choix reste dans la page web de **chaque** DMD : avec 2 Recalbox et 2 DMD, chacun suit la sienne (réglez « IP Recalbox » ou « Recalbox cible » sur chaque DMD). Un DMD qui se tait depuis **2 minutes** n'est plus alimenté.

Cela demande les scripts Recalbox de la version 10 ou plus récente (**Mode 9**).

## 3 · Ce que ça change ailleurs

- **Scripts** : installez le **Mode 9** sur **chaque** Recalbox (le toolkit accepte plusieurs adresses).
- **Mode Pinball** : le script `dmd_vpx_config` de chaque Recalbox règle l'IP du DMD qui lui répond.
- **Page Diagnostic** : mesure la liaison avec la Recalbox active (champ « Recalbox testée »).

## 4 · Ça ne marche pas ?

### Faut-il refaire quelque chose quand une Recalbox s'éteint ?
Non, en mode **Automatique** : le DMD bascule seul sur une autre Recalbox listée, ou revient à sa playlist. Avec une cible **imposée** (1 à 4), il revient à sa playlist.

### Le DMD ne bascule pas sur la deuxième Recalbox
Vérifiez : **Recalbox cible = Automatique** ; la deuxième adresse est bien dans la liste ; la deuxième Recalbox est allumée et ses scripts du **Mode 9** sont installés (sans eux, elle ne répond pas au contrôle du DMD).

### Mon DMD affiche l'autre Recalbox
Une cible imposée est restée réglée, ou la première Recalbox est éteinte : en Automatique, il suit celle qui répond. Réglez « Recalbox cible » sur le bon numéro.

### Les scripts doivent-ils être installés sur chaque Recalbox ?
Oui : lancez le **Mode 9** pour chacune.

→ Pour aller plus loin : guides « Page Wi-Fi » et « Page Diagnostic ».
