# 35. 🔌 Sous le capot : les liaisons UDP et ZeDMD-WiFi

[🇬🇧 English](udp-zedmd.md) · **🇫🇷 Français** · [🇪🇸 Español](udp-zedmd.es.md)

> Fiche **technique** pour comprendre (et dépanner) la communication entre la Recalbox et le DMD. Il y a **deux liaisons** distinctes : les **scripts RecalboxDMD** (petits messages texte en UDP, port **5005**) et le flux **ZeDMD-WiFi** (images en UDP, port **3333**), utilisé par le **mode natif** et les **tables Visual Pinball**.

## Deux liaisons, deux usages

![Deux liaisons, deux usages](img/udp-zedmd/fr/01_links.png)

**① Scripts → DMD (UDP 5005).** Les scripts installés sur la Recalbox (Mode 9) envoient des **messages texte** : `CMD=<nom> ARG=<reste>`. Le DMD cherche lui-même l'image sur sa carte SD. UDP est « envoie et oublie » : pas de connexion à maintenir.  
**② EmulationStation / Visual Pinball → DMD (ZeDMD-WiFi).** Le client fait d'abord un **`GET /handshake`** HTTP sur le DMD : la réponse annonce la taille (128×32) et le **port UDP** à utiliser (3333 par défaut). Il envoie ensuite les **images déjà rendues** en UDP. Le DMD se présente donc comme un ZeDMD sans fil.

## Les messages des scripts

![Les messages des scripts](img/udp-zedmd/fr/02_messages.png)

Exemples : `CMD=game ARG=mame/kof98` (afficher le marquee de ce jeu), `CMD=system`, `CMD=ingame ARG=1`. Le DMD **ne répond pas** à ces ordres ; en revanche il envoie lui-même un **`PING` toutes les 15 s** (et un message de bienvenue à son démarrage) et le démon `dmd_udp_resync.py` de la Recalbox répond **`PONG`** et lui **rejoue le dernier état connu**. C'est ce qui resynchronise le DMD après une coupure Wi-Fi ou un redémarrage.

## Le flux ZeDMD-WiFi

• Il n'est **actif que si** *Mode Pinball (VPX)* ou *mode Recalbox natif* est coché dans **Réglages** ; le récepteur UDP ne s'ouvre **qu'au démarrage** : **redémarrez** le DMD après avoir coché.  
• Côté Recalbox, l'adresse du DMD est celle de l'option ZeDMD (`dmd.zedmd.wifi`, ou `ZeDMDWiFiAddr` dans le `.ini` de Visual Pinball) : donnez au DMD une **IP fixe**.  
• Les noms `.local` (mDNS) **ne sont pas résolus** sur la Recalbox : utilisez l'**adresse IP**.  
• Dans nos essais, ce flux passe par le **Wi-Fi** ; le ZeDMD en **USB** n'a pas été utilisable avec un ESP32 classique.

## Vérifier que ça passe

• **Même réseau** : Recalbox et DMD dans le même sous-réseau ; un pare-feu ou un « isolement des clients Wi-Fi » sur la box bloque l'UDP.  
• **Scripts (5005)** : la page **Réglages** affiche l'âge du dernier message de la Recalbox ; le **diagnostic** (BOOT court, ou page Diagnostic) mesure perte et latence du PING/PONG.  
• **ZeDMD (3333)** : `vpinball.log` doit contenir `ZeDMD WiFi enabled, connected to <IP>` ; depuis un PC, `http://<IP du DMD>/handshake` doit répondre.  
• Journal série (USB) : toolkit → **Diagnostic** → **USB (série)**.

## Questions fréquentes

**Peut-on utiliser les deux liaisons en même temps ?**

Oui : les scripts (5005) restent utiles à côté du flux ZeDMD (3333). En **mode natif**, les commandes d'affichage des scripts sont **ignorées** pour que seul EmulationStation pilote l'écran ; les scripts servent toujours aux alertes et à la resynchronisation.

**Les ports sont-ils modifiables ?**

Le port des scripts (**5005**) est fixe : il doit rester identique côté firmware et côté scripts. Pour ZeDMD, le port réellement utilisé est celui **annoncé par le DMD** dans la réponse `/handshake` (3333 par défaut).

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
