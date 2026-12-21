# 🗺️ Parcours B : relier et régler son DMD

[🇬🇧 English](parcours-etape3.md) · **🇫🇷 Français** · [🇪🇸 Español](parcours-etape3.es.md)

> Votre DMD est monté et sa carte est prête ? Voici le **circuit complet en 5 étapes**, dans l'ordre, pour le relier à votre réseau puis à votre Recalbox et le régler. Chaque étape a sa fiche détaillée ; la vidéo de 11 minutes les parcourt toutes.

## Les 5 étapes

**1. Le Wi-Fi** (tout le monde) : relier le DMD à votre réseau, trouver son IP et la fixer.  
[Fiche 7](https://discord.com/channels/1566550819065561199/1575399691859001409) · [guide](https://shan-aya.github.io/RecalBoxDMD/fiches/wifi-dmd.fr.html) · [vidéo 0:24](https://youtu.be/UekQZk1Md3M?t=24)  
  
**2. Les scripts Recalbox** (avec Recalbox) : faire raconter au DMD ce qui se passe sur la Recalbox : jeu choisi, jeu lancé, veille.  
[Fiche 8](https://discord.com/channels/1566550819065561199/1575399676256198683) · [guide](https://shan-aya.github.io/RecalBoxDMD/fiches/recalbox-scripts.fr.html) · [vidéo 3:55](https://youtu.be/UekQZk1Md3M?t=235)  
  
**3. La page web du DMD** (tout le monde) : régler le DMD depuis un navigateur, page par page.  
[Fiche 9](https://discord.com/channels/1566550819065561199/1581387391585878100) · [guide](https://shan-aya.github.io/RecalBoxDMD/fiches/page-web.fr.html) · [vidéo 6:00](https://youtu.be/UekQZk1Md3M?t=360)  
  
**4. Luminosité et couleurs** (tout le monde) : force de l'affichage, extinction la nuit, ordre des couleurs.  
[Fiche 10](https://discord.com/channels/1566550819065561199/1581387361328037955) · [guide](https://shan-aya.github.io/RecalBoxDMD/fiches/luminosite.fr.html) · [vidéo 7:48](https://youtu.be/UekQZk1Md3M?t=468)  
  
**5. Le mode natif** (avec Recalbox, en option) : laisser la Recalbox dessiner l'écran. En cas de doute, gardez les scripts.  
[Fiche 11](https://discord.com/channels/1566550819065561199/1575399655989182468) · [guide](https://shan-aya.github.io/RecalBoxDMD/fiches/recalbox-native-mode.fr.html) · [vidéo 9:24](https://youtu.be/UekQZk1Md3M?t=564)

## Qui fait quoi

• **ESP32 avec Recalbox** : les 5 étapes. Le mode natif est facultatif.  
• **ESP32 sans Recalbox** : étapes 1, 3 et 4.  
• **Raspberry Pi** : le Wi-Fi se choisit quand le toolkit écrit la carte ; ensuite, mêmes étapes selon que vous avez une Recalbox ou non.  
  
Chaque chapitre de la vidéo indique à qui il s'adresse : sautez ceux qui ne vous concernent pas. Pas encore monté ni flashé ? Commencez par les fiches 1 à 6.

## Questions fréquentes

**Par où commencer ?**

Par l'étape 1, le Wi-Fi : sans réseau, le DMD ne peut ni s'ouvrir dans un navigateur ni recevoir ce que fait la Recalbox.

**Scripts ou mode natif ?**

En cas de doute, gardez les scripts (étape 2). Le mode natif (étape 5) est une option : la Recalbox dessine l'écran, le DMD ne fait qu'afficher.

**Quelle version de la vidéo regarder ?**

Celle de votre langue : les liens de chaque étape ci-dessus pointent déjà vers le bon horodatage.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
