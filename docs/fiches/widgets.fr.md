# 20. 🧩 Les widgets du DMD : horloge, météo, scores, citations…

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

## Planifier les widgets (heures et jours)

Chaque widget, horloge comprise, peut n'être affiché qu'à certaines heures et certains jours. Il faut le **firmware 4.39** (alpha : 4.46) ou le **démon Pi 4.10** (alpha : 4.11).

1. Sur la page **Widgets & Horloge**, cliquez sur **Planification des widgets**.
2. Cochez **Limiter** pour le widget voulu.
3. Choisissez l'heure de début (**de**), l'heure de fin (**à**) et les jours.
4. Pour une autre plage, avec ses propres jours, cliquez sur **+ Ajouter une plage** (3 au maximum) ; le bouton ✕ retire une plage.
5. Cliquez sur **Enregistrer**.

• Sans la coche, le widget est toujours actif.  
• Plusieurs plages (firmware **4.45**, alpha : 4.52, ou démon Pi **4.19**, alpha : 4.20) : le widget s'affiche dès que l'une d'elles correspond.  
• Une fin avant le début passe minuit : de 22:00 à 06:00, le jour coché est celui du début.  
• Début égal à fin : toute la journée ; avec les 7 jours cochés, cette plage remplace les autres plages du widget.  
• Si tous les widgets sont hors plage, les GIF continuent ; en **widgets seuls**, l'horloge reste affichée.  
• Le bouton **Aperçu** et le bouton physique ignorent les plages, qui ne s'appliquent pas non plus tant que le DMD n'a pas reçu l'heure du réseau.  
• Si vous revenez à une version plus ancienne et y enregistrez des réglages, les plages sont effacées.

## Scores en direct

![Scores en direct](img/widgets/fr/04_sports.png)

Matchs **en direct** (score, minute), **à venir** (le ballon tourne) et **terminés**.

## Questions fréquentes

**Un widget n'apparaît jamais**

Vérifiez qu'il n'est pas **désactivé**, que sa **durée** n'est pas 0, que le **déclencheur** est cohérent, que sa **plage horaire** (**Planification des widgets**) couvre le moment présent, et que ses prérequis sont là (lieu, Internet, Mode 9). Le bouton **Aperçu** le joue tout de suite.

**L'heure est fausse**

Réglez le **fuseau horaire** sur la page **Widgets & Horloge** ; l'heure vient du réseau (NTP), donc du Wi-Fi.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
