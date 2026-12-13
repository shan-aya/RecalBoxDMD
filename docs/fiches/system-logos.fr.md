# 16. 🕹️ Les logos de systèmes : thème Recalbox, vrais logos, cartes texte

[🇬🇧 English](system-logos.md) · **🇫🇷 Français** · [🇪🇸 Español](system-logos.es.md)

> Quand vous parcourez vos jeux, le DMD affiche un logo. D'où vient-il, et comment le changer ? Trois sources : le **thème Recalbox actif**, les **vrais logos des consoles**, et une **carte texte** quand un jeu n'a pas d'image.

## Le thème Recalbox suivi à la volée

![Le thème Recalbox suivi à la volée](img/logos-systemes/fr/01_themes.png)

Le DMD affiche les **logos du thème actif de votre Recalbox**, dans la **langue et la région** de votre Recalbox ; si vous les changez, il suit en quelques secondes (firmware ≥ 2.38, scripts du Mode 9 à jour). Réglage : page web **Affichage** → **Thème Recalbox** → *Suivre le thème Recalbox* (décoché : logos par défaut). Envoi et mise à jour des thèmes : voir la fiche **Thèmes**.

## Les vrais logos des consoles (Mode 20)

![Les vrais logos des consoles (Mode 20)](img/logos-systemes/fr/02_reels.png)

À la place des logos dessinés par le thème, le DMD peut afficher les **vrais logos de marque** : **137 systèmes**, avec des variantes **USA / Europe / Japon** choisies selon la **région réglée dans votre Recalbox**.  
**1.** Toolkit → **Mode 20** (ou cochez-le au Mode 1 / 13) : télécharge le dossier `logos-reels`. Sur un **Raspberry Pi**, il part directement par Wi-Fi.  
**2.** Page web du DMD → **Affichage** → *Logos réels des consoles* : **Tous les thèmes** ou **Seulement les thèmes cochés**.  
Les logos absents du set (genres, favoris…) gardent celui du thème.

## Un jeu sans image

Le DMD affiche une **carte texte** avec le nom du jeu (**Mode 18** les régénère seules), sinon une **image de secours** (voir la fiche Image de secours).

## Questions fréquentes

**Le DMD affiche la jaquette au lieu du logo**

Mauvais **profil de scrape** : choisissez la bonne version Recalbox dans le toolkit et refaites le scrape (type de logo **CLEAR** sur Recalbox 10/11). Le **Mode 8** liste ce qui existe vraiment.

**Le logo n'est pas dans la bonne langue ou région**

Le DMD suit ceux de **votre Recalbox** : changez-les dans Recalbox, il suit tout seul. Si rien ne bouge, refaites le **Mode 9** (script `dmd_udp_resync`).

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
