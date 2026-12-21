# 12. 🎞️ Créer un GIF pour le DMD avec DMD GIF Creator

[🇬🇧 English](gif-creator.md) · **🇫🇷 Français** · [🇪🇸 Español](gif-creator.es.md)

> **DMD GIF Creator** (Windows, gratuit, sans installation) transforme images, logos, vidéos et textes en GIF **128×32** lisibles sur le DMD. Il juge lui-même ce qui reste lisible et traite des dossiers entiers.

## Le récupérer

Page **Releases** : https://github.com/shan-aya/DMD_GIF_creator/releases/latest  
Un exécutable autonome : téléchargez, lancez, c'est tout. Notice FR/EN/ES sur la page du projet.

## Onglet AUTO : un logo, six propositions

![Onglet AUTO : un logo, six propositions](img/gif-creator/fr/01_loaded.png)

Chargez une image ou un dossier. Pour chacune, deux rendus 128×32 sont calculés : **Resize** (l'image entière réduite) et **Fill** (l'image plus grande, qui **défile**), notés sur la lisibilité ; le meilleur est affiné et trois variantes artistiques complètent les six propositions.  
**Un logo détaillé gagne presque toujours à défiler (Fill)** plutôt qu'à être écrasé (Resize).

## Profils et résultat

![Profils et résultat](img/gif-creator/fr/02_done.png)

Un **profil** a le dernier mot : *Générique*, *Logos Recalbox (navigation)* (défilement imposé aux logos larges, aller-retour ≤ 30 s, 15 i/s) ou *DMD playlist* (20 i/s). **Traiter tout** écrit les GIF dans un dossier de sortie **différent et vide** ; les sources ne sont jamais modifiées. Les ratés vont dans `_a_revoir`, jamais supprimés.  
Autres onglets : **MANUEL** (retouche pixel par pixel), **VIDEO** (un passage de vidéo en GIF), **TEXTSCROLL** (texte animé).

## Le mettre sur le DMD

• Quelques GIF : page web du DMD → **Médias** (envoi un par un).  
• Beaucoup : toolkit → onglet **Playlist** → **Ajouter un dossier PC…** (voir la fiche Playlists).  
• Pour les marquees de jeux : voir le tutoriel « marquees animés ».  
⚠️ Chaque image pèse ~**8 Ko** sur la SD et sur le heap : un GIF très long ou très fluide a un coût.

## Questions fréquentes

**Mon GIF est moche ou illisible**

Préférez **Fill/scroll** à **Resize** pour un logo détaillé, activez **Pixel-perfect**, et regardez l'aperçu LED (loupe ×8) avant d'exporter.

**Les noms de fichiers changent (`jeu_scroll.gif`)**

Onglet **PARAMÈTRES** : laissez « Ajouter le type d'animation au nom du fichier » **décoché**, sinon le DMD ne retrouve pas les fichiers.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
