# 42. 🖼️ Le DMD affiche des images fixes alors que j'ai des animations

[🇬🇧 English](still-images.md) · **🇫🇷 Français** · [🇪🇸 Español](still-images.es.md)

> Vous avez copié des `.raw565pack` (marquees animés) sur la carte, mais le DMD continue d'afficher l'image fixe. Presque toujours : l'**index n'a pas été reconstruit**, les fichiers sont **mal rangés**, ou le DMD n'a pas **redémarré**.

## Les 3 causes habituelles

![Les 3 causes habituelles](img/images-fixes/fr/01_mode6.png)

**1.** **`games_cache.bin` non reconstruit ni copié** : toolkit → **Avancé** → **MODE 6** (dossier « systems » = celui de la carte), puis copiez le nouveau `games_cache.bin` **à la racine** de la carte. N'utilisez pas « Démarrer la copie » de cette fenêtre : elle copierait tout le dossier de travail.  
**2.** **Fichiers mal rangés** : les packs doivent être dans `systems\<système>\<Lettre>\` avec leur `.meta`.  
**3.** **DMD non redémarré** après la copie : éteignez-le et rallumez-le.

## Vérifier le Mode 6

![Vérifier le Mode 6](img/images-fixes/fr/02_mode6_done.png)

Le Mode 6 se termine par un message de fin dans les logs ; si vous ne le voyez pas, relancez-le.

## Autres symptômes

• **Le Mode 4 liste `A`, `B`, `C` comme des systèmes** : vous avez choisi `neogeo` au lieu de son dossier **parent**.  
• **Fichiers renommés `jeu_scroll.gif`** : dans DMD GIF Creator, onglet **PARAMÈTRES**, décochez « Ajouter le type d'animation au nom du fichier », puis refaites la conversion.  
• **Retirer l'animation d'un jeu** : supprimez son `.raw565pack` **et** son `.meta`, puis refaites le Mode 6.  
• Un logo fixe produit un pack de **8 192 octets**, inutile : supprimez-le (avec son `.meta`).

## Questions fréquentes

**Tout le tutoriel complet ?**

Voir le fil **Marquees animés — DMD GIF Creator + Toolkit** du forum, ou la commande `/tuto`.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
