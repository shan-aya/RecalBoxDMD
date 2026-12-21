# 31. 🧰 L'onglet Avancé du toolkit : retrouver et lancer un outil

[🇬🇧 English](advanced-tab.md) · **🇫🇷 Français** · [🇪🇸 Español](advanced-tab.es.md)

> L'onglet **Avancé** regroupe tous les outils à la carte du toolkit (télécharger du contenu, préparer les images, créer les caches, installer les scripts, mettre à jour le DMD, préparer un Raspberry Pi…). Il est refait : **plus besoin d'ouvrir des menus pour trouver quelque chose**. Une page d'accueil montre les outils **par intention**, avec une **recherche** et des **filtres** ; un clic ouvre l'outil **dans la même page**, sans fenêtre qui s'ouvre à côté.
> 
> *Disponible dans le toolkit 240119 (stable) et dans l'alpha 240120.*

## 1 · L'accueil : les outils par intention

![1 · L'accueil : les outils par intention](img/onglet-avance/fr/01_accueil.png)

Les outils sont rangés en **six groupes** : *Récupérer du contenu* (images par défaut, thèmes de citations, pack de 600 GIF, logos réels), *Préparer mes images de jeux* (extraction, images manquantes, cartes texte, conversions, image de secours), *Caches de la carte*, *Recalbox* (scripts et hi-scores), *Mon DMD en Wi-Fi* (mise à jour, animations de démarrage) et *Raspberry Pi* (carte et installation).  
Chaque carte dit **en une phrase ce que fait l'outil** et ce dont il a besoin (Internet, Wi-Fi, carte SD, dossier ROMs). Seuls les outils de **votre appareil** (ESP32 ou Raspberry Pi) sont affichés ; *Voir aussi l'autre cible* montre le reste.

## 2 · Chercher et filtrer

Le champ de recherche (la loupe) trouve un outil par un mot (*cache*, *logo*, *wifi*…) ou par son **numéro** (*14*). Les boutons **Internet / Wi-Fi / Carte SD / Dossier ROMs** ne gardent que les outils dont vous avez ce qu'il faut sous la main. Les outils que vous avez **déjà utilisés** reviennent en haut, dans *Récemment utilisés*. La molette fait défiler toute la page.

## 3 · Un outil = une page

Cliquez une carte : la page de l'outil s'ouvre, avec **à gauche seulement les outils du même groupe** (pour passer de l'un à l'autre) et le bouton *‹ Tous les outils* pour revenir à l'accueil. Les outils sans réglage ont **un seul gros bouton vert** (*Télécharger les images par défaut*, *Mettre à jour le firmware du DMD*…).  
Les outils qui ouvraient une fenêtre à part se font maintenant **dans la page** : mise à jour du firmware (14), envoi des animations de démarrage (19), thèmes de citations (15), image de secours (10, avec ses aperçus en deux colonnes), préparation et installation du Raspberry Pi (16, 17).

## 4 · Pendant un traitement

Lancer un outil **ne vous envoie plus sur l'onglet Logs** : vous restez sur votre page. Tant que le traitement tourne, seuls **votre page et l'onglet Logs** sont accessibles (changer d'onglet en plein travail pouvait figer l'application). Si une **alerte ou une erreur** arrive pendant que vous êtes ailleurs, l'onglet **Logs clignote** (« ⚠ Logs ⚠ ») jusqu'à ce que vous l'ouvriez.

## 5 · Raspberry Pi : Ethernet ou Wi-Fi

Avec un **Raspberry Pi**, les outils réseau (envoi de GIF, d'images, de thèmes, de logos, mise à jour…) marchent **aussi bien en Ethernet qu'en Wi-Fi** : le toolkit retrouve le Pi tout seul par son adresse, sans rien à régler. Un Pi branché des deux façons n'est compté qu'une fois.

## Questions fréquentes

**Je ne trouve plus un outil**

Tapez son nom ou son **numéro** dans la recherche. S'il manque, c'est qu'il concerne **l'autre appareil** : cliquez *Voir aussi l'autre cible*, ou changez de cible en haut à droite (ESP32 / Raspberry Pi).

**Je ne peux pas changer d'onglet**

Un traitement est en cours : seuls votre page et l'onglet **Logs** sont accessibles jusqu'à sa fin. Utilisez *Pause* / *Stop* sous la barre de progression si besoin.

**L'onglet Logs clignote**

Une **alerte ou une erreur** a été écrite dans le journal. Ouvrez l'onglet Logs pour la lire : le clignotement s'arrête.

**Mon Pi est en Ethernet : qu'est-ce que je dois changer ?**

Rien. Les outils retrouvent le Pi tout seuls, par câble ou par Wi-Fi. S'il ne répond pas, vérifiez qu'il est allumé et sur le même réseau que le PC.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
