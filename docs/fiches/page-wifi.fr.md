# 39. 📶 La page Wi-Fi du DMD, champ par champ

[🇬🇧 English](page-wifi.md) · **🇫🇷 Français** · [🇪🇸 Español](page-wifi.es.md)

> La page **Wi-Fi** de la page web règle la connexion du DMD à votre box et **l'adresse de la ou des Recalbox** qu'il doit suivre. Ce guide détaille chaque champ. Pour *connecter* un DMD neuf, ou le réseau de secours, voir le guide « Connecter le DMD au Wi-Fi ».

*Captures en version **stable**. Les adresses et le mot de passe visibles sont des valeurs factices : les vôtres seront différentes.*

<a name="ch1"></a>

## 1 · Le bloc Wi-Fi

![Le bloc Wi-Fi, IP statique cochée](img/page-wifi/fr/wifi_bloc_wifi.png)

| Champ | Rôle |
|---|---|
| **Activé** | Wi-Fi allumé ou éteint. À laisser **coché** : décoché, le DMD n'a plus de réseau (plus de page web, plus de Recalbox). |
| **Réseau** | Liste des réseaux **2,4 GHz** vus par le DMD (l'ESP32 n'utilise que le 2,4 GHz). La liste se remplit après un scan de quelques secondes ; « Sélectionnez » = aucun choix. |
| **Mot de passe** | Celui de la box. Ressaisissez-le si vous changez de réseau. |
| **IP statique** | Case **décochée par défaut** : le DMD reçoit son adresse de la box (DHCP). |
| **IP fixe / Passerelle / Masque / DNS 1 / DNS 2** | Visibles quand IP statique est cochée. Typiquement : une adresse libre de votre réseau, la passerelle = l'adresse de la box, masque `255.255.255.0`, DNS = la box. DNS 2 est facultatif. |

⚠️ **Ne cochez pas IP statique** si votre box réserve déjà une adresse fixe au DMD (réservation DHCP) : le DHCP normal suffit. Une IP, passerelle ou masque faux peut rendre le DMD **injoignable** ; dans ce cas, le **mode Wi-Fi de secours** (réseau *RecalBox-DMD-Config*, bouton physique ou script) permet de reconfigurer.

Choisissez **une seule** méthode pour garder la même adresse : réservation DHCP **ou** IP statique, pas les deux.

<a name="ch2"></a>

## 2 · Le bloc MQTT/UDP : où est la Recalbox

![Le bloc MQTT/UDP](img/page-wifi/fr/wifi_bloc_mqtt.png)

C'est par là que le DMD reçoit ce que fait la Recalbox (jeu lancé, scores, alertes).

- **IP Recalbox (une ou plusieurs, séparées par des virgules)** : l'adresse de votre Recalbox, par exemple `192.168.1.20`. Vous pouvez en indiquer **jusqu'à 4** (plusieurs Recalbox pour un même DMD). Laissé vide, le champ se remplit tout seul si la Recalbox répond au nom « recalbox » sur votre réseau.
- **Recalbox cible** : *Automatique (première joignable)* ou le numéro 1 à 4 de l'adresse que **ce** DMD doit suivre. Sous la liste, « **Recalbox active : …** » indique l'adresse actuellement suivie.

Un cas typique pour « Recalbox cible » : deux Recalbox sur le réseau et deux DMD, chacun attaché à sa Recalbox (voir le guide « Plusieurs Recalbox »).

<a name="ch3"></a>

## 3 · Les boutons

![Les quatre boutons](img/page-wifi/fr/wifi_boutons.png)

- **Enregistrer** : garde les réglages. Un changement de réseau ou d'IP ne s'applique qu'au **redémarrage**.
- **Enreg. & Redémarrer** : le plus utile ici : enregistre, redémarre, le DMD se reconnecte avec les nouveaux réglages.
- **Redémarrer** : redémarre sans enregistrer.
- **Reprendre DMD** : sort du mode « configuration » (voir le guide « Page web »).

Après un redémarrage, patientez quelques secondes : le DMD affiche **WIFI OK** puis son adresse. Si l'adresse a changé (passage en IP statique), rouvrez la page à cette nouvelle adresse.

<a name="ch4"></a>

## 4 · Ça ne marche pas ?

### Après l'enregistrement, la page ne répond plus
Normal si l'adresse a changé. Cherchez la nouvelle (affichée par le DMD, ou liste de la box). Si le DMD reste injoignable après une IP statique, relancez le **mode Wi-Fi de secours** et reprenez avec le DHCP.

### « Recalbox active » reste vide ou n'est pas la bonne
Vérifiez l'adresse saisie, que la Recalbox est allumée et que les scripts du **Mode 9** sont installés ; testez avec la page **Diagnostic** (guide suivant).

### Mon réseau n'apparaît pas dans la liste
Il est en 5 GHz uniquement : activez le 2,4 GHz sur la box.

→ Pour aller plus loin : guides « Connecter le DMD au Wi-Fi », « Page Diagnostic », « Plusieurs Recalbox ».
