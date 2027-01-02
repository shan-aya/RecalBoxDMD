# 🧩 Widgets : horloge, date, météo, scores et plus

[🇬🇧 English](widgets.md) · **🇫🇷 Français** · [🇪🇸 Español](widgets.es.md)

> Entre deux GIF, le DMD peut afficher des **widgets** : horloge, date, éphéméride, compte à rebours, météo, scores en direct, ambiances, citations et infos de votre Recalbox. Tout se règle sur la page web **Widgets & Horloge**. Chaque widget a un bouton **Aperçu** pour le jouer tout de suite sur le DMD. Ce guide passe la page en revue, bloc par bloc, puis détaille les pages qui s'y rattachent (Lieu, Événements, Équipes, Planification).

▶️ **Voir la vidéo** : <https://youtu.be/9WRMJO24yyk?t=40>

*Les captures montrent la version **stable** du firmware. Aucun réglage de cette page n'est réservé à l'alpha.*

## 1 · Le principe : un cycle

![Fond et déclencheur du cycle](img/widgets/fr/widgets_bloc_fond.png)

Le DMD joue vos GIF comme d'habitude. À chaque **déclenchement du cycle**, il joue une séquence de widgets, puis reprend les GIF. Le texte en haut de la page résume la règle :

1. un **créneau principal** : **un seul** widget, choisi parmi ceux réglés « **à la place de** » ;
2. puis les widgets réglés « **en plus de** », les uns après les autres.

**L'horloge est un widget comme les autres** : par défaut elle est « à la place de » avec 60 secondes, donc c'est elle qui tient le créneau principal.

Un jeu lancé, un score ou une alerte de la Recalbox reprennent toujours l'écran : les widgets ne passent jamais devant.

## 2 · Bloc « Fond » et déclencheur

| Réglage | Ce qu'il fait |
|---|---|
| **Fond** | **Playlist de GIFs** : le DMD joue vos GIF et intercale les widgets. **Widgets seuls (sans playlist)** : plus aucun GIF n'est lu, les widgets s'enchaînent en continu (le déclencheur est ignoré). La playlist en cours est mémorisée et se réactive quand vous repassez sur « Playlist de GIFs ». Les jeux, scores et alertes de la Recalbox restent prioritaires. |
| **Déclencheur du cycle** | **Nombre de GIFs** : un cycle de widgets après N GIF. **Temps écoulé** : un cycle toutes les N minutes. |
| **Tous les (GIFs)** | Le N de la ligne précédente, de 1 à 999 (10 par défaut). |

## 3 · Les widgets, ligne par ligne

Chaque ligne a le même schéma : un **mode**, une **durée**, un bouton **Aperçu**, et parfois un bouton qui mène à une page de réglage.

- **Mode** : *Désactivé* (jamais joué), *À la place de* (candidat au créneau principal), *En plus de* (joué à chaque cycle, après le principal).
- **Durée** : en secondes, de 1 à 120 (pour les citations : nombre de citations, de 1 à 10).
- **Aperçu** : joue le widget tout de suite, avec les réglages affichés (même non enregistrés). Il ignore la planification horaire (§ 6).

### Horloge, date, éphéméride, compte à rebours, météo

![Horloge, date, éphéméride, compte à rebours, météo](img/widgets/fr/widgets_bloc_liste1.png)

*Sur cette capture, l'horloge est « à la place de » pour 60 s et les autres widgets « en plus de » : ce n'est qu'un exemple.*

| Widget | Ce qu'il montre | Ce qu'il faut |
|---|---|---|
| **Horloge** | L'heure, avec 9 thèmes d'inspiration arcade. Bouton **Réglages horloge** (§ 4). | L'heure du réseau (Wi-Fi) |
| **Date** | Jour, mois, numéro de semaine, jours fériés français. Le ciel derrière suit le vrai lever et coucher du soleil et la météo. | Heure du réseau ; position pour le ciel |
| **Éphéméride** | Lever et coucher du soleil, durée du jour, phase de la lune. Bouton **Lieu**. | Votre position |
| **Compte à rebours** | Jours restants avant l'événement le plus proche. Bouton **Événements**. | Au moins un événement |
| **Météo** | Température, mini/maxi, ciel (source Open-Meteo). Bouton **Lieu**. | Internet + position |

La durée d'origine de chaque widget est un bon point de départ ; **RAZ durées des widgets** (§ 5) la restaure.

![DMD : la date](img/widgets/fr/dmd_date.png)
![DMD : l'éphéméride](img/widgets/fr/dmd_ephemeride.png)
![DMD : le compte à rebours](img/widgets/fr/dmd_compte.png)
![DMD : la météo](img/widgets/fr/dmd_meteo.png)

### Scores en direct et ambiance

![Scores en direct et ambiance](img/widgets/fr/widgets_bloc_liste2.png)

- **Scores en direct** : scores de vos équipes favorites ou de votre sélection nationale, en cours, terminés ou à venir. Bouton **Équipes** (§ 4). Il faut Internet.
- **Ambiance** : animation décorative. À droite du bouton Aperçu, un menu choisit le **style** : *Aléatoire*, *Plasma*, *Pluie*, *Étoiles*, *Vie* (jeu de la vie), *Liquide*, *Sable*, *Sable 2 (strates)*, *Lava lamp*. L'aperçu utilise le style affiché. La case **Objet flottant** concerne le style Liquide : un objet flotte à la surface.

![Les 8 ambiances](img/widgets/fr/dmd_ambiances.png)

### Citations et widgets Recalbox

![Citations et widgets Recalbox](img/widgets/fr/widgets_bloc_liste3.png)

- **Citations** : une citation ou une devinette par passage, en défilement vertical, tirée d'un thème (fichier texte). La « durée » est ici un **nombre de citations** (1 par défaut). Le bouton **Citations** ouvre la page de gestion ; le petit menu « 6 thèmes » liste les thèmes à cocher pour le tirage. Détails dans le guide « Citations ».
- **Recalbox : challenge** : jours restants, classement (top 3 et mouvements), votre rang et vos GG. Données envoyées par la Recalbox.
- **Recalbox : récompenses** : récompenses à gagner dans le challenge en cours (icône, nom, condition).
- **Recalbox : santé** : voyants température, alimentation, horloge, réseau, disque, mémoire et chiffres clés de la Recalbox.

Les trois widgets Recalbox demandent les **scripts du Mode 9** installés sur la Recalbox. Sans données reçues, ils sont sautés sans bruit.

![DMD : le challenge](img/widgets/fr/dmd_challenge.png)
![DMD : les récompenses](img/widgets/fr/dmd_recompenses.png)
![DMD : la santé Recalbox](img/widgets/fr/dmd_sante.png)
![DMD : une citation](img/citations/fr/dmd_citation.png)
![DMD : un quiz](img/citations/fr/dmd_quiz.png)
![DMD : les scores](img/widgets/fr/dmd_scores.png)

## 4 · Les pages rattachées

### Réglages horloge

Bouton **Réglages horloge** → page **Horloge**. Voir le guide « Horloges » : fuseau horaire, thème, style Neon, thèmes du tirage, couleurs.

### Lieu

![La page Lieu](img/widgets/fr/page_place.png)

*Le lieu affiché (Paris) est un exemple.*

Ouverte par les boutons **Lieu** de l'éphéméride et de la météo. On y règle :

- **Rechercher** : tapez une ville ou un code postal. La recherche est faite par **votre navigateur** (Internet) ; le DMD n'en a pas besoin pour cette étape. Choisissez le résultat.
- **Nom affiché**, **Latitude**, **Longitude** : modifiables à la main. Le DMD ne conserve que ces trois valeurs.
- **Fuseau horaire** : le même que celui de la page Horloge.

### Événements

![La page Événements](img/widgets/fr/page_events.png)

Alimente le **compte à rebours** : jusqu'à **10 événements**.

- Un menu de dates prédéfinies (jours fériés FR/EN/ES) + **Ajouter** crée la ligne en un clic.
- Chaque événement a un **nom** (au-delà de 14 caractères, il défile), une **date**, **Actif** et **Chaque année**.
- Le DMD affiche l'événement actif le plus proche : « J-12 », « DEMAIN » ou « AUJOURD'HUI ».

### Équipes (scores en direct)

![La page Équipes](img/widgets/fr/page_sports.png)

- Jusqu'à **3 compétitions** parmi une liste de 16.
- Jusqu'à **4 équipes favorites**, désignées par leur abréviation de 2 à 5 lettres.
- Option **Afficher aussi les prochains matchs**.
- Pendant un match, les données ESPN sont rafraîchies chaque minute.
- Boutons **Enregistrer**, **Aperçu**, **Retour**, **Reprendre DMD**.

## 5 · Planification, ordre et récapitulatif

![Planification et RAZ](img/widgets/fr/widgets_bloc_planif.png)

- **Planification des widgets** : page qui limite chaque widget à certains jours et heures (voir § 6).
- **RAZ durées des widgets** : remet les durées d'origine. Rien n'est gardé tant que vous n'avez pas cliqué sur **Enregistrer**.

![Créneau principal et éléments en plus](img/widgets/fr/widgets_bloc_creneau.png)

- **Créneau principal** : *Aléatoire* (un des widgets « à la place de » au hasard) ou *Dans l'ordre (tourniquet)* (chacun son tour).
- **Éléments « en plus de »** : *Tous, dans l'ordre*, ou *Aléatoire* avec un nombre (1 à 10) d'éléments tirés à chaque cycle parmi ceux réglés « en plus de ».

![Récapitulatif du cycle](img/widgets/fr/widgets_bloc_cycle.png)

Le bloc **Cycle** se met à jour en direct : « tous les 10 GIFs », le créneau principal, puis « 3 au hasard parmi Date + Compte à rebours + … ». Relisez-le avant d'enregistrer : c'est exactement ce que fera le DMD.

Boutons du bas : **Enregistrer** (garde les réglages) et **Reprendre DMD** (voir ci-dessous).

> **Reprendre DMD** : quand la page affiche un message sur le DMD ou joue un aperçu, le DMD est en mode « configuration ». Ce bouton le remet en lecture normale.

## 6 · Planification : quand afficher chaque widget

![La page Planification](img/widgets/fr/planif_page.png)

![Limiter un widget à des plages](img/widgets/fr/planif_limiter.png)

*Exemple : l'horloge n'est affichée que de 8 h à 12 h du lundi au vendredi, et de 18 h à 22 h le week-end.*

Chaque widget a une case **Limiter**. Cochée, elle ouvre jusqu'à **3 plages horaires**, chacune avec les jours de la semaine (Lu à Di).

- Une plage peut **passer minuit** (ex. 22:00 → 02:00).
- Début = fin : la plage couvre **toute la journée**.
- Hors de toutes ses plages, le widget est sauté. Si **tous** les widgets sont hors plage, les GIF continuent seuls.
- Un widget désactivé est suivi de « (désactivé) » dans la liste.
- Le bouton **Aperçu** et le bouton physique du DMD **ignorent** les plages.
- Les heures suivent le fuseau horaire de la page Horloge.

## 7 · Ça ne marche pas ?

### Un widget n'apparaît jamais

Vérifiez dans l'ordre : son **mode** n'est pas Désactivé ; sa **durée** est valide ; il n'est pas **limité** par la planification ; ses prérequis sont là (lieu, Internet, scripts du Mode 9). Si le créneau principal est tiré au hasard, un widget « à la place de » peut mettre plusieurs cycles à sortir. **Aperçu** le joue tout de suite.

### L'heure est fausse

Réglez le **fuseau horaire** sur la page Horloge (ou Lieu) : l'heure vient du réseau.

### Rien ne change sur le DMD après un réglage

Cliquez sur **Enregistrer**. Un aperçu ou un message affiché met le DMD en mode configuration : **Reprendre DMD** pour revenir à la lecture normale.

### La météo ou les scores restent vides

Ils demandent Internet depuis le DMD. Vérifiez le Wi-Fi (guide Wi-Fi) puis **Aperçu**.

→ Pour aller plus loin : guides « Horloges », « Citations », « Luminosité » (planificateur de luminosité) et « Scripts Recalbox » (Mode 9).

