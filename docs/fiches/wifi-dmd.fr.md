# 📶 Connecter le DMD au Wi-Fi, trouver son IP, la fixer

[🇬🇧 English](wifi-dmd.md) · **🇫🇷 Français** · [🇪🇸 Español](wifi-dmd.es.md)

> Trois chemins pour le Wi-Fi : le **Mode 1** du toolkit (le plus fiable), le **portail du DMD** au premier démarrage, ou la **page web** du DMD. Ensuite, donnez-lui une **IP fixe** pour que les scripts Recalbox le retrouvent toujours.

## Régler le Wi-Fi

**① Mode 1 du toolkit (recommandé)** : l'étape Wi-Fi scanne les réseaux, teste le mot de passe et l'écrit sur la carte SD : le DMD se connecte dès le premier démarrage.  
**② Portail du DMD** : sans Wi-Fi valide, il crée son propre réseau **`RecalBox-DMD-Config`** ; connectez-vous-y depuis un téléphone et renseignez votre réseau.  
**③ Page web** : tapez l'IP du DMD (affichée au démarrage) dans un navigateur → page **Wi-Fi & Bluetooth** : scan, mot de passe, IP statique, IP de la Recalbox.

## La page Wi-Fi & Bluetooth

![La page Wi-Fi & Bluetooth](img/wifi-dmd/fr/01_wifi.png)

Scan et choix du réseau, mot de passe, **IP statique** (passerelle, masque, DNS), bascule Bluetooth (utile si votre manette, comme la 8BitDo Pro 3, entre en conflit) et **IP de la Recalbox** pour la liaison UDP.

## IP fixe : UNE méthode, jamais les deux

Les scripts Recalbox joignent le DMD par son IP : si elle change (DHCP), ils s'arrêtent sans bruit. Deux façons de la fixer :  
• **Réservation DHCP** sur votre routeur/box (adresse MAC Wi-Fi du DMD → adresse fixe) : en général la plus simple ;  
• **IP statique** dans le DMD (page web, ou `wifi_static_enabled` / `wifi_static_ip` dans `config.ini`).  
⚠️ Ne cumulez pas les deux : adresses en conflit, panne difficile à diagnostiquer.

## Questions fréquentes

**Le DMD reboucle sur son point d'accès**

Évitez le portail : utilisez l'étape Wi-Fi du **Mode 1**. Sinon vérifiez le mot de passe (une faute de frappe est la cause n°1) et la **carte microSD** : une carte défaillante empêche de sauvegarder le Wi-Fi.

**La page web est lente ou ne charge pas**

Le DMD n'accepte qu'une connexion à la fois : ne rechargez pas en rafale. Attendez l'erreur du navigateur, retentez **une fois**, puis redémarrez le DMD si besoin.

**Comment vérifier le Wi-Fi et la liaison avec la Recalbox ?**

Un **appui court sur le bouton BOOT** de l'ESP32 (ou la page web **Diagnostic**) lance le diagnostic Wi-Fi / Recalbox.

**Une coupure Wi-Fi brève désynchronise l'affichage**

Rien à faire : le firmware se reconnecte et se resynchronise avec la Recalbox en quelques secondes.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
