# 27. 🧪 Canal stable ou alpha : lequel utiliser ?

[🇬🇧 English](alpha-stable.md) · **🇫🇷 Français** · [🇪🇸 Español](alpha-stable.es.md)

> Le projet publie sur **deux canaux** : **stable** (pour tout le monde) et **alpha** (pour les testeurs, avec les nouveautés en avance). Ce guide explique comment les distinguer, comment passer de l'un à l'autre, ce que fait le toolkit quand les canaux ne correspondent pas, et comment devenir testeur.

## 1 · Deux canaux

- **Stable** : versions testées, proposées par défaut. C'est le bon choix si vous n'êtes pas sûr.
- **Alpha** : nouveautés en avance, pour les **testeurs**. Une alpha peut contenir des bugs. **Si vous n'êtes pas testeur, restez sur la stable.**

Le canal concerne **quatre éléments**, qui ont chacun leur numéro : le **firmware du DMD** (ou le démon du Pi), les **scripts de la Recalbox**, le **toolkit PC** et les **pages web** du DMD. Les alertes de mise à jour comparent toujours chaque élément à la dernière version **du canal de votre DMD**.

### Comment savoir où l'on est

- **Page web du DMD** : le titre affiche `STABLE` ou `ALPHA` (en rouge) avec le numéro de version.
- **Toolkit** : sur une version alpha, la fenêtre s'intitule `*** ALPHA ***`, la barre de titre est rouge et le numéro de build porte la mention « ALPHA ». Le toolkit alpha n'existe qu'en version **portable** (sans installateur).

## 2 · Changer le canal du DMD

![Le bloc « Canal du firmware » dans la page Réglages](img/reglages-dmd/fr/reglages_bloc_canal.png)

Page web du DMD → **Réglages** → bloc **Canal du firmware**. **Canal actuel** affiche le canal et la version (ici « STABLE (v4.19) »), et le bouton à droite propose **l'autre** canal (« Passer au canal ALPHA… » depuis la stable, « Passer au canal STABLE… » depuis l'alpha).

Une fenêtre de confirmation vous prévient : le DMD va **télécharger et installer** le firmware du canal choisi (et, sur un Pi, le démon), puis **redémarrer** (environ 1 minute). Attention : **la version du canal choisi peut être plus ancienne que celle installée** (par exemple en revenant de l'alpha vers la stable). Gardez le DMD **alimenté** pendant l'opération.

> Le détail de cette page est dans le guide « Réglages du DMD ».

## 3 · Ce que fait le toolkit

Le toolkit ne vous ouvre aucune fenêtre au lancement. Quand quelque chose **ne correspond pas**, une pastille **⚠ n** apparaît dans le bandeau de la cible ; un clic ouvre le détail. Chaque problème est suivi de sa ligne **→ Solution** et d'un bouton. Avec plusieurs DMD ou Recalbox, l'avis nomme le DMD (ESP32 ou Pi, IP) et la Recalbox concernés.

Les contrôles liés aux canaux :

- **Le DMD annonce un canal différent de celui du toolkit** : une alerte propose de télécharger le toolkit **du canal du DMD**. Le bouton ouvre la page de la dernière version de ce canal.
- **Le canal du DMD ne correspond pas à sa Recalbox** : la compatibilité suit la **version majeure de la Recalbox** : **10 = ligne stable**, **11 = ligne alpha**. Le toolkit vous le dit et propose la solution.
- **Scripts de la Recalbox en retard** : les scripts conseillés suivent le profil de la Recalbox (10 → lot stable, 11 → lot alpha), pas seulement le canal du DMD.
- **Toolkit, firmware, démon Pi ou thèmes de citations plus récents** que ce que vous avez : avis de mise à jour, avec un lien **Notes de version** qui ouvre l'entrée correspondante du journal des changements sur GitHub (une bulle l'affiche au survol).

Les ressources téléchargées par le **Mode 1** (installation) suivent aussi le **canal du DMD visé**.

Dans le toolkit alpha, des fonctions propres à l'alpha sont ajoutées (onglet Personnalisation : **Remplacement de logo** et **Gestion des GIFs des jeux** ; envoi des playlists par Wi-Fi vers un Pi). Les fonctions que votre DMD ne sait pas faire sont **grisées avec la raison** et la mention **[ALPHA]** : cliquez sur le bouton pour savoir pourquoi.

## 4 · Devenir testeur sur le Discord

Dans le salon d'accueil, le bouton **« Rejoindre / quitter les testeurs alpha »** (🧪), ou la commande **`/alpha`**, vous donne le rôle **Tester**. Le même bouton le retire : c'est un interrupteur. Discord ne sait pas quel canal vous utilisez : l'inscription se fait sur simple déclaration.

Le rôle ouvre le **forum privé de support alpha** et le **plan de test** :

- choisissez un test dans **#alpha-tests** (un post par test, avec les étapes et le résultat attendu) ;
- signalez le résultat avec **`/alphatest`** ;
- suivez votre avancement avec **`/alphaprogress`**.

Précisez toujours vos **versions** (Recalbox, firmware, toolkit). Dans le toolkit alpha, **Diagnostic → Discord → Remplir les tests de l'ALPHA** remplit le plan depuis l'outil : le résultat part avec les versions réellement détectées, et un test ne compte pour « prêt pour la stable » que s'il a été fait avec ces versions.

## 5 · Ça ne marche pas ?

### Puis-je mettre l'alpha sur un DMD de tous les jours ?

C'est possible mais déconseillé : une alpha peut avoir des bugs. Si vous n'êtes pas testeur, restez sur la **stable**.

### Le Mode 14 du toolkit est grisé

Il est coupé quand le canal du toolkit et celui du DMD **diffèrent**. Utilisez le toolkit du canal de votre DMD (l'alerte ⚠ vous le propose), ou changez le canal du DMD depuis sa page web.

### J'ai changé de canal et la version a baissé

Normal : la dernière version de la stable peut être plus ancienne que votre alpha. La fenêtre de confirmation vous prévenait.

### Je ne vois pas le forum alpha sur Discord

Vérifiez que vous avez bien le rôle **Tester** (le bouton est un interrupteur : un deuxième clic le retire).
