# 9. 🎮 Scripts ou mode natif Recalbox 11 : lequel choisir ?

[🇬🇧 English](recalbox-native-mode.md) · **🇫🇷 Français** · [🇪🇸 Español](recalbox-native-mode.es.md)

> Deux façons de relier Recalbox au DMD. Avec les **scripts** (Mode 9), nos scripts pilotent l'affichage : logos, hi-scores, succès. Avec le **mode natif** (Recalbox 11), c'est **EmulationStation** qui pilote le panneau, que le DMD voit comme un **ZeDMD-WiFi**.

## Comparer

![Comparer](img/recalbox-natif/fr/01_natif.png)

**Scripts (Mode 9)** : fonctionne avec les Recalbox prises en charge par le toolkit ; le DMD joue les logos, les widgets, les écrans en jeu (hi-score, infos jeu, succès, Challenge RB).  
**Mode natif** : **Recalbox 11** uniquement ; EmulationStation envoie directement les images au DMD. Si la Recalbox s'éteint ou ne répond plus, le DMD **revient seul à sa playlist**.  
  
Si vous hésitez : restez sur les **scripts**, c'est le chemin le plus complet.

## Activer le mode natif

**1.** Page web du DMD → **Réglages** → cochez **mode Recalbox natif** → **Enregistrer & Redémarrer**.  
**2.** Côté Recalbox 11, dans le menu DMD d'EmulationStation, activez l'écran DMD et indiquez l'**IP du DMD** comme adresse Wi-Fi (le DMD parle ZeDMD-WiFi, UDP port 3333). Donnez une **IP fixe** au DMD (fiche Wi-Fi).  
**3.** Les réglages (horloge, luminosité, playlist) sont conservés si vous revenez au mode scripts : décochez et redémarrez.

## Questions fréquentes

**La mise à jour du firmware échoue en mode natif (`echec:heure`)**

Concerne les firmwares **3.84 et plus anciens** : l'heure n'est pas synchronisée dans ce mode. Décochez le mode natif, **Enregistrer & Redémarrer**, lancez la mise à jour, puis recochez-le. Depuis la 3.85, rien à faire.

**Et avec Recalbox 10 ?**

Le mode natif demande une Recalbox dont EmulationStation sait piloter un DMD (Recalbox 11). Sur Recalbox 10, utilisez les **scripts** (Mode 9).

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
