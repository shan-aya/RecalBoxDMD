# 19. 🧩 Les widgets du DMD : horloge, météo, scores, citations…

[🇬🇧 English](widgets.md) · **🇫🇷 Français** · [🇪🇸 Español](widgets.es.md)

> Entre deux GIF, le DMD peut afficher des **widgets** : horloge, date, météo, scores en direct, citations, ambiances, widgets Recalbox. Tout se règle sur la page web **Widgets & Horloge** (`/config/widgets`), avec un bouton **Aperçu** pour jouer un widget tout de suite.

## Comment ça marche

![Comment ça marche](img/widgets/fr/01_date.png)

Chaque widget est **désactivé**, **à la place de l'horloge** (il alterne avec elle) ou **en plus** (joué après), avec sa **durée** en secondes. **Déclencheur** : tous les N GIF ou toutes les N minutes. **Fond** : playlist de GIF ou **widgets seuls**. Un jeu qui démarre reprend l'écran à tout moment.

## Les widgets disponibles

![Les widgets disponibles](img/widgets/fr/02_weather.png)

🕰️ **Horloge** : 9 thèmes (Tetris, Pac-Man, Invaders, Pong, Néon, Plasma, Vie, Étoiles, Pluie).  
📅 **Date** · 🌅 **Éphéméride** (lever/coucher, lune) · ⏳ **Compte à rebours** (10 événements max).  
🌦️ **Météo** : température, min/max, conditions (open-meteo.com).  
⚽ **Scores en direct** : foot, basket, hockey, NFL, baseball, rugby, via ESPN, sans clé.  
🌀 **Ambiance** : plasma, pluie, étoiles, vie, liquide, sable, sable 2, lampe à lave.  
💬 **Citations et quiz** (voir la fiche dédiée).  
🏆🎁🩺 **Recalbox** : challenge, récompenses, santé (Mode 9 requis).

## Ce qu'il faut pour chacun

![Ce qu'il faut pour chacun](img/widgets/fr/03_health.png)

• **Date, compte à rebours** : l'heure (NTP, donc du Wi-Fi).  
• **Éphéméride, météo, ciel** : votre **lieu** (page **Lieu**) ; la météo demande Internet.  
• **Scores** : Internet (ESPN) ; jusqu'à 3 compétitions et 4 équipes favorites.  
• **Widgets Recalbox** : les scripts du Mode 9 ; sans données reçues, ils sont sautés sans bruit.  
Le **ciel** derrière date/météo suit le vrai lever/coucher du soleil et la météo.

## Scores en direct

![Scores en direct](img/widgets/fr/04_sports.png)

Matchs **en direct** (score, minute), **à venir** (le ballon tourne) et **terminés**.

## Questions fréquentes

**Un widget n'apparaît jamais**

Vérifiez qu'il n'est pas **désactivé**, que sa **durée** n'est pas 0, que le **déclencheur** est cohérent, et que ses prérequis sont là (lieu, Internet, Mode 9). Le bouton **Aperçu** le joue tout de suite.

**L'heure est fausse**

Réglez le **fuseau horaire** sur la page **Widgets & Horloge** ; l'heure vient du réseau (NTP), donc du Wi-Fi.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
