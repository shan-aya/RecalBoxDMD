# 30. 📡 Envoyer du contenu au DMD par Wi-Fi, sans sortir la carte SD

[🇬🇧 English](send-over-wifi.md) · **🇫🇷 Français** · [🇪🇸 Español](send-over-wifi.es.md)

> Beaucoup de choses peuvent partir **par Wi-Fi** depuis le toolkit : GIF, image de secours, animations de démarrage, logos, mise à jour du firmware. Pratique quand le DMD est monté dans son boîtier.

## Ce qui peut partir par Wi-Fi

![Ce qui peut partir par Wi-Fi](img/envoi-wifi/fr/01_playlist.png)

• **GIF** (Raspberry Pi) : toolkit → onglet **Playlist** → **Envoyer au Pi (Wi-Fi)…** envoie vos dossiers de GIF sans sortir la carte. Pour l'ESP32, la page web **Médias** envoie quelques GIF un par un.  
• **Image de secours** : **Mode 10** (ESP32 et Pi).  
• **Animations de démarrage** : **Mode 19** (ESP32 et Pi), vérifiées par taille et empreinte.  
• **Logos réels** : **Mode 20** les envoie directement sur un **Pi** (démon 3.74+).  
• **Thèmes Recalbox** (page Thèmes) : sur un Pi, ils partent par Wi-Fi.  
• **Playlists saisonnières** : enregistrables sur la SD ou envoyées au DMD par Wi-Fi.

## Mettre à jour le firmware sans câble

**ESP32** : toolkit → **Mode 14** (ou le bouton **Mettre à jour** de la page web **Réglages**). Le DMD télécharge la nouvelle version depuis GitHub (~2 minutes, écran éteint un moment, plusieurs redémarrages : **ne coupez pas l'alimentation**). Taille et SHA-256 sont vérifiés ; **retour automatique** à l'ancienne version si la nouvelle ne démarre pas. Après une mise à jour, refaites le **Mode 9** si de nouveaux scripts sont annoncés.  
**Raspberry Pi** : page web **Réglages** → **Mettre à jour maintenant** (~1 minute), ou **Mode 17**.

## Questions fréquentes

**Quelle est la différence avec la copie sur la carte SD ?**

Aucune sur le résultat : le Wi-Fi évite juste de sortir la carte. Pour un très gros volume (un pack de milliers de GIF), la carte reste plus rapide.

**L'envoi ne trouve pas mon DMD**

Vérifiez que le DMD est allumé, sur le même réseau que le PC, et que la **Cible** du toolkit (ESP32 ou Pi) est la bonne. Voir la fiche Wi-Fi.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
