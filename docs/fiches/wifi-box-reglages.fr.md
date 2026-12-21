# 38. 📡 Réglages Wi-Fi de la box : ce que le DMD supporte, options à désactiver

[🇬🇧 English](wifi-box-reglages.md) · **🇫🇷 Français** · [🇪🇸 Español](wifi-box-reglages.es.md)

> Le DMD (ESP32) est un petit appareil : **une seule antenne, Wi-Fi 2,4 GHz uniquement, 802.11 b/g/n**. Dans la grande majorité des cas, les réglages par défaut de la box conviennent. Ce guide sert si la **page web charge mal alors que le signal et le ping sont bons**. Les options avancées sont des **pistes à essayer une par une**, pas des causes confirmées.

## 1 · Ce que le DMD accepte

![La page Wi-Fi du DMD (valeurs d'exemple)](img/wifi-dmd/fr/wifi_page.png)

- **Bande 2,4 GHz uniquement** (pas de 5 GHz, pas de Wi-Fi 6).
- **WPA2-PSK (AES)**. Un réseau **WPA2/WPA3 mixte** convient (le DMD se connecte en WPA2). **WPA3 seul** : non testé.
- **Refusés** : réseau ouvert, WEP, WPA (TKIP) seul, WPA2-Entreprise, portail captif.
- Le DMD choisit le point d'accès au **meilleur signal** parmi ceux qui portent son nom de réseau.

## 2 · Réglages de base de la box (2,4 GHz)

- **Séparez le 2,4 GHz et le 5 GHz** (deux noms de réseau) et connectez le DMD sur le 2,4 GHz.
- **Largeur de bande : 20 MHz** (pas 40 MHz).
- **Canal fixe et peu encombré** (1, 6 ou 11 ne se chevauchent pas ; un autre canal propre convient aussi). Évitez un canal secondaire.
- **Mode 802.11n activé** ; désactivez le Wi-Fi 6 sur le 2,4 GHz si la box le propose.
- Si doute : **WPA2 (AES) seul**.
- Pas d'**isolation des clients** ; si vous filtrez par adresse MAC, autorisez le DMD.
- Donnez-lui une **IP fixe** (guide « Wi-Fi »).

## 3 · Options avancées à désactiver, une par une

Sur une **Freebox** : *Paramètres de la Freebox → Wi-Fi → carte 2,4 GHz → Modifier → paramètres avancés*. Sur une autre box, cherchez ces noms dans la configuration avancée du Wi-Fi. À n'essayer **que si la page web charge mal**.

1. **shortgi20 / shortgi40** (intervalle de garde court) : **décochez**. C'est la piste principale, en cours de vérification.
2. **tx_stbc / rx_stbc** : décochez ou mettez à 0 si la première piste n'a rien changé.
3. **greenfield, ldpc** : laissez **décochés**.
4. **smps, delayed_ba, psmp, lsig_txop_prot, max_amsdu_7935** : inutile d'y toucher.

## 4 · Comment tester sans se perdre

1. **Un seul réglage à la fois**, puis **redémarrez le DMD**.
2. **Un seul onglet** : tapez `http://` + l'IP du DMD + `/config/widgets`.
3. **Chargez 20 fois** (en attendant à chaque fois) et notez **combien s'affichent du premier coup**. Comparez avant et après.
4. Si rien ne change, **remettez la valeur d'origine** et passez au suivant.
5. **Donnez le résultat** dans le salon support : c'est ce qui confirme ou non ces pistes.

## 5 · Tester sans la box : le point d'accès de secours

Le DMD peut créer son propre Wi-Fi **`RecalBox-DMD-Config`** pendant **3 minutes** (durée relue dans le firmware 4.45). Sous **Recalbox 10**, lancez le script manuel **DMD WiFi Recovery** (Menu principal → Paramètres avancés → Scripts utilisateurs). Connectez un téléphone à ce Wi-Fi, puis ouvrez `http://192.168.4.1/config/widgets`. Le DMD revient seul sur votre Wi-Fi au bout de 3 minutes. Si les pages passent bien ici mais pas via la box, le problème vient de la box.

## 6 · Questions fréquentes

### Quel canal Wi-Fi choisir ?

Un canal **fixe et peu encombré**. Dans les essais réalisés à ce jour, **changer de canal n'a pas résolu** une page qui chargeait mal.

### Le ping est bon mais la page reste bleue

Le ping n'utilise que de très petits paquets ; une page web en demande beaucoup plus. Un seul onglet, pas de rechargement en rafale (guide « La page web est lente »), puis les pistes ci-dessus une par une.