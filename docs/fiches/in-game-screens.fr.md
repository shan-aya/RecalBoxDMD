# 23. 🏆 Les écrans en jeu : hi-score, infos jeu, succès, Challenge RB

[🇬🇧 English](in-game-screens.md) · **🇫🇷 Français** · [🇪🇸 Español](in-game-screens.es.md)

> Pendant qu'un jeu tourne, le DMD alterne le marquee avec jusqu'à **quatre écrans** : **Hi-Score**, **Infos jeu**, **RetroAchievements** et **Challenge RB**. Ils sont **non bloquants** et reviennent au marquee tout seuls. Installez les scripts (Mode 9), puis choisissez les écrans voulus sur la page web **Affichage**.

## Choisir ce qui s'affiche

Page web du DMD → **Affichage** → **Hi-score / Infos / RetroAchievements** : cochez **Hi-score**, **Infos jeu**, **Description** et **RetroAchievements**.  
Hi-score et infos peuvent aussi s'afficher **pendant la navigation** dans les listes (colonne **Navigation**), après un délai d'immobilité. Des curseurs règlent la fréquence de répétition.

## 🏆 Hi-Score (MAME / FBNeo)

![🏆 Hi-Score (MAME / FBNeo)](img/ecrans-en-jeu/fr/01_hiscore.png)

Le DMD lit **le fichier de score de l'émulateur lui-même** (`.hi`) grâce à un manifeste communautaire issu de **hi2txt-xml** (4 087 jeux). Pas de lecture de la mémoire, pas de recette par jeu.  
**Si un jeu n'est pas couvert, ou si son fichier est absent, rien n'est affiché : jamais un score erroné.**

## ℹ️ Infos jeu

![ℹ️ Infos jeu](img/ecrans-en-jeu/fr/02_infos.png)

Description, genre, développeur et année, tirés de votre **`gamelist.xml`** (donc du scrape).

## 🎖️ RetroAchievements

![🎖️ RetroAchievements](img/ecrans-en-jeu/fr/03_achievement.png)

S'affiche dès qu'un **succès est débloqué**. L'option **alertes RetroAchievements** se règle dans la page web du DMD → **Réglages**.

## 📅 Challenge RB

![📅 Challenge RB](img/ecrans-en-jeu/fr/04_challenge.png)

Le **classement officiel du Challenge mensuel Recalbox**, lu depuis le partage de votre Recalbox. Le widget Recalbox **challenge** montre aussi le top 3, votre rang et vos GG (voir la fiche Widgets).

## Questions fréquentes

**Je n'ai pas d'écran hi-score pour mon jeu**

Le jeu n'est peut-être pas couvert par le manifeste, ou son fichier `.hi` n'existe pas encore (il n'est écrit qu'après une partie). Vérifiez aussi que les scripts du **Mode 9** sont installés et à jour.

**Ça marche en veille ou en démo ?**

Non : ces écrans ne s'affichent que pendant un jeu qui tourne réellement, jamais en veille ni en playlist.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
