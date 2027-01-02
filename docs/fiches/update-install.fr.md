# 51. 🔄 Ajouter de nouvelles consoles sans tout réinstaller

[🇬🇧 English](update-install.md) · **🇫🇷 Français** · [🇪🇸 Español](update-install.es.md)

> Vous avez ajouté une console à votre Recalbox ou refait un scrape ? Inutile de tout réinstaller : dans l'onglet **Installation**, cliquez **Mettre à jour mon installation**. La boîte à outils **complète** votre carte SD ou votre Raspberry Pi, sans rien effacer. Essayez d'abord avec **Simulation**.

## 1 · Quand l'utiliser

• Vous avez **ajouté une console** (un nouveau système avec ses jeux) sur la Recalbox.  
• Vous avez **refait un scrape** et voulez de nouvelles images.  
• Votre DMD est **déjà installé** et fonctionne : on ne touche pas à ce qui marche.  
Si le DMD n'est pas encore installé, suivez plutôt la fiche « Installation guidée ».

## 2 · Ce qui est gardé

• Rien n'est effacé.  
• Les fichiers de cache sont **complétés**, jamais refaits de zéro.  
• Les anciens caches sont gardés en `.bak`.  
• Par défaut, aucune image existante n'est modifiée.

## 3 · Ouvrir l'outil

1. Lancez la boîte à outils, onglet **Installation**, et choisissez **Avec une Recalbox** (sans Recalbox, le cadre n'apparaît pas : il n'y a pas de consoles à ajouter).  
2. Dans le cadre **Déjà installé ?**, sous les deux cartes de situation, cliquez sur **Mettre à jour mon installation**.

## 4 · Les quatre étapes

**1. Où est l'installation ?** **Carte microSD / dossier** : choisissez la lettre du lecteur (ou le dossier qui contient `systems`), puis **Lire la cible**. **Raspberry Pi** : indiquez l'adresse du Pi, l'utilisateur et le mot de passe, puis **Lire la cible**.  
  
**2. D'où viennent les ROMs et les scrapes ?** Indiquez le dossier des ROMs de votre Recalbox (celui qui contient les consoles) et sa version. Vous pouvez ajouter **jusqu'à 3 sources**, par exemple deux Recalbox : pour un même jeu, la source **du haut** passe en premier. Cliquez **Lister les consoles**.  
  
**3. Quelles consoles ?** Les consoles **déjà sur la cible** sont en gris ; vous pouvez quand même les cocher pour un nouveau scrape. **Cocher les nouveautés** sélectionne d'un clic ce qui manque. Ctrl ou Maj pour en choisir plusieurs.  
  
**4. Pour une console déjà présente.** **Uniquement les manquants** (par défaut) : on ajoute les images absentes, rien d'autre ne change. **Tout remplacer** : les images de même nom sont remplacées par celles du nouveau scrape ; une carte de texte ne remplace jamais un vrai logo.

## 5 · Essayer sans rien écrire

Cochez **Simulation (ne rien écrire)** puis **Mettre à jour** : la fenêtre liste ce qui serait fait, console par console, et rien n'est copié. Recommandé la première fois.

## 6 · Lancer la mise à jour

1. Décochez la simulation.  
2. Cliquez **Mettre à jour** et lisez le récapitulatif : consoles, politique choisie, cible.  
3. Confirmez. Comptez **plusieurs minutes** : extraction et conversion des images, puis copie et mise à jour des caches.  
4. À la fin, la fenêtre indique combien de consoles sont ajoutées ou mises à jour, et combien n'avaient pas d'images.  
Pour une **nouvelle** console, l'outil complète aussi les images par défaut et les logos de thèmes qui manquent. Il n'écrase jamais ceux qui existent.

## 7 · Après la mise à jour

• **Raspberry Pi** : le service du Pi est relancé automatiquement.  
• **Carte SD** : remettez la carte dans le DMD, puis redémarrez-le.

## 8 · Retirer une console, ou nettoyer les caches

Dans l'onglet **Avancé**, catégorie **Caches de la carte** :  
• **Mode 22 : Retirer une console.** Elle disparaît des caches (mis à jour, jamais refaits) ; si vous le demandez, son dossier d'images est aussi supprimé, et c'est **définitif**. Les autres consoles ne sont pas touchées.  
• **Mode 23 : Nettoyage des caches.** Remet les caches en accord avec ce qui est réellement sur la carte ou le Pi (par exemple après avoir ajouté ou supprimé une console à la main). L'analyse ne modifie rien ; la correction garde les anciens caches en `.bak`.  
Dans les deux cas : choisissez la cible, **Lire la cible** (mode 22) ou **Analyser** (mode 23), et vous pouvez d'abord lancer une **Simulation** (mode 22). Pour **ajouter** une console, utilisez « Mettre à jour mon installation ».

## 9 · En cas de problème

• **« Pas de dossier systems »** : choisissez le lecteur ou le dossier qui contient `systems`.  
• **« Mot de passe refusé par le Pi »** : vérifiez l'utilisateur et le mot de passe du Pi.  
• **« Pi injoignable »** : vérifiez l'adresse du Pi et qu'il est allumé, sur le même réseau que ce PC.  
• **« Console introuvable dans les sources »** : le dossier de ROMs choisi ne contient pas cette console.  
• **« Indiquez au moins un dossier de ROMs valable »** : le dossier doit contenir des consoles avec un `gamelist.xml`. Scrapez d'abord sur la Recalbox.

## Questions fréquentes

**Ça efface mes images ou mes caches ?**

Non. Les caches sont complétés (les anciens gardés en `.bak`) et, par défaut, aucune image existante n'est modifiée.

**Puis-je tout essayer sans risque ?**

Oui : cochez **Simulation (ne rien écrire)**, la fenêtre liste ce qui serait fait sans rien copier.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
