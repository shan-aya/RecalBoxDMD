# 39. 📡 Réglages Wi-Fi de la box : ce que le DMD supporte, options à désactiver

[🇬🇧 English](wifi-box-reglages.md) · **🇫🇷 Français** · [🇪🇸 Español](wifi-box-reglages.es.md)

> Le DMD (ESP32) est un petit appareil : **une seule antenne, Wi-Fi 2,4 GHz uniquement, 802.11 b/g/n**. Dans la grande majorité des cas, les réglages par défaut de la box conviennent. Cette fiche sert si la **page web du DMD charge mal alors que le signal et le ping sont bons**. Les options avancées ci-dessous sont des **pistes à essayer une par une**, pas des causes confirmées.

## Ce que le DMD accepte

• **Bande 2,4 GHz uniquement** (pas de 5 GHz, pas de Wi-Fi 6).  
• **Sécurité acceptée : WPA2-PSK (AES)**. Un réseau **WPA2/WPA3 mixte** convient (le DMD se connecte en WPA2). **WPA3 seul** : non testé.  
• **Refusés** : réseau ouvert, WEP, WPA (TKIP) seul, WPA2-Entreprise, portail captif.  
• Le DMD choisit le point d'accès au **meilleur signal** parmi ceux qui portent son nom de réseau.

## Réglages de base de la box (bande 2,4 GHz)

• **Séparez le 2,4 GHz et le 5 GHz** (deux noms de réseau) et connectez le DMD sur le 2,4 GHz.  
• **Largeur de bande : 20 MHz** (pas 40 MHz).  
• **Canal fixe et peu encombré** (1, 6 ou 11 sont les canaux qui ne se chevauchent pas ; un autre canal propre convient aussi). Évitez un canal secondaire.  
• **Mode 802.11n activé** ; désactivez le Wi-Fi 6 sur le 2,4 GHz si la box le propose.  
• Si doute sur la sécurité : **WPA2 (AES) seul**.  
• Pas d'**isolation des clients** ; si vous filtrez par adresse MAC, autorisez le DMD.  
• Donnez-lui une **IP fixe** (voir la fiche Wi-Fi).

## Options avancées à désactiver, une par une

Où les trouver sur une **Freebox** : *Paramètres de la Freebox → Wi-Fi → carte 2,4 GHz → Modifier → paramètres avancés*. Sur une autre box, cherchez ces noms dans la configuration avancée du Wi-Fi.  
**À n'essayer que si la page web charge mal** : le DMD fonctionne très bien avec les valeurs par défaut dans la plupart des installations.  
① **shortgi20 / shortgi40** (intervalle de garde court) : **décochez**. C'est la piste principale, en cours de vérification.  
② **tx_stbc / rx_stbc** (codage multi-antennes) : décochez ou mettez à 0 si le ① n'a rien changé.  
③ **greenfield, ldpc** : laissez **décochés**.  
④ **smps, delayed_ba, psmp, lsig_txop_prot, max_amsdu_7935** : inutile d'y toucher (sans effet attendu sur un appareil à une antenne).

## Comment tester sans se perdre

1. **Un seul réglage à la fois**, puis **redémarrez le DMD** pour qu'il se reconnecte.  
2. **Un seul onglet** : tapez `http://` + l'IP du DMD + `/config/widgets`.  
3. **Chargez 20 fois** (en attendant à chaque fois) et notez **combien s'affichent du premier coup**. Comparez avant/après.  
4. Si rien ne change, **remettez la valeur d'origine** et passez au suivant.  
5. **Dites-nous le résultat** dans le salon support : c'est ce qui permet de confirmer ou non ces pistes.

## Questions fréquentes

**Le ping et le signal sont bons mais la page web reste bleue ou tourne dans le vide**

Le ping n'utilise que de très petits paquets ; une page web en demande beaucoup plus. Un seul onglet, ne rechargez pas en rafale (voir la fiche sur la page web lente), puis essayez les options de cette fiche une par une, en commençant par **shortgi**. Pour savoir si la cause est le DMD ou la box, essayez le **point d'accès de secours** du DMD (question suivante).

**Comment tester sans la box (point d'accès de secours) ?**

Le DMD peut créer son propre Wi-Fi **`RecalBox-DMD-Config`** pendant 3 minutes. Sous **Recalbox 10**, lancez le script manuel **WiFi Recovery DMD**. Sous Recalbox 9 (pas de menu de scripts), envoyez l'ordre depuis le PC : dans PowerShell, `$u = New-Object System.Net.Sockets.UdpClient; $b=[Text.Encoding]::ASCII.GetBytes("CMD=wifi_recovery"); $u.Send($b,$b.Length,"IP_DU_DMD",5005)`. Connectez un téléphone à ce Wi-Fi puis ouvrez `http://192.168.4.1/config/widgets`. Le DMD revient seul sur votre Wi-Fi au bout de 3 minutes. Si les pages passent bien ici mais pas via la box, le problème vient des réglages ou du Wi-Fi de la box.

**Quel canal Wi-Fi choisir ?**

Un canal **fixe et peu encombré** : 1, 6 ou 11 sont les standards, mais un autre canal propre convient aussi (par exemple le 9 si c'est le moins encombré chez vous). Dans les essais réalisés à ce jour, **changer de canal n'a pas résolu** une page qui chargeait mal.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
