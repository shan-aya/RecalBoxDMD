# 36. 🌑 Rien ne s'affiche : l'arbre de décision

[🇬🇧 English](black-screen.md) · **🇫🇷 Français** · [🇪🇸 Español](black-screen.es.md)

> Dalle noire, brouillée ou figée ? Suivez ces vérifications **dans l'ordre** : de la plus fréquente (alimentation) à la plus rare. À chaque étape, si le problème disparaît, arrêtez-vous là.

## 1️⃣ L'alimentation (cause n°1)

![1️⃣ L'alimentation (cause n°1)](img/ecran-noir/fr/01_cablage.png)

Le DMD tire **tout** son courant du câble USB. Une image claire allume plus de LED : sur un câble fin ou un port faible, l'affichage **gèle**, se **corrompt**, ou le port COM disparaît du PC.  
• Alimentation **5 V, 4 A ou plus**.  
• Câble USB **court et épais**.  
• Essayez un **hub alimenté** ou un chargeur 5 V.  
• **Baissez la luminosité** dans la page web.  
**Reflasher ne change rien** : c'est le budget de puissance de l'USB.

## 2️⃣ Le montage

![2️⃣ Le montage](img/ecran-noir/fr/02_final.png)

• La **nappe** entre les deux panneaux est bien enfichée.  
• La carte DMDos est sur le connecteur **entrée** (pas sortie).  
• Fils d'alimentation **rouge↔rouge, noir↔noir**.  
• L'ESP32 est bien enfiché sur la carte.

## 3️⃣ La carte microSD

`config.ini` doit être **à la racine** d'une carte **FAT32** de marque. Une carte douteuse cause des symptômes étranges : retour à l'écran de config Wi-Fi, réglages non sauvegardés, image figée. **Éteignez, retirez et remettez fermement** la carte ; au besoin essayez une autre carte.

## 4️⃣ Le firmware et le port COM

Pas de port COM sur le PC ? Changez de câble (**données**, pas charge seule) et installez le pilote **CP2102** ou **CH340/CH341**. Pour (re)flasher : fiche « Flasher le firmware ». Pour voir ce que fait la carte, capturez son journal série : toolkit → **Diagnostic** → **USB (série)**.

## Questions fréquentes

**Toujours rien après tout ça**

Ouvrez un post dans #support-fr avec une **photo** du montage, les **versions**, la **carte** (ESP32 / Pi) et le **log de démarrage** (fiche « Comment capturer un log »).

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
