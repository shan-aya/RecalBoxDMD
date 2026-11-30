# ▶️ Les playlists : choisir, créer, planifier

[🇬🇧 English](playlists.md) · **🇫🇷 Français** · [🇪🇸 Español](playlists.es.md)

> Une **playlist** = les GIF que le DMD joue quand rien ne se passe sur la Recalbox. Vous la composez dans l'onglet **Playlist** du toolkit, puis vous **choisissez celle qui est active** dans la page web du DMD.

## Composer une playlist

![Composer une playlist](img/playlists/fr/01_playlist.png)

Toolkit → onglet **Playlist**, choisissez la carte SD (ESP32) ou le Pi.  
• Cochez un **dossier entier**, ou cliquez son nom pour choisir **fichier par fichier** (survol = aperçu animé).  
• **Ajouter un dossier PC…** importe vos GIF.  
• Tapez un **Nom de la playlist** (nouveau nom = création, nom existant = remplacement) puis **Construire la playlist**.  
Les playlists de **dossiers entiers** sont les plus faciles à tenir : les futurs GIF s'y ajoutent seuls.

## Choisir celle qui joue

![Choisir celle qui joue](img/playlists/fr/02_build.png)

Page web du DMD → **Affichage & Playlists** : **playlist par défaut** + lecture **aléatoire**. Vous pouvez aussi y créer, modifier ou supprimer des playlists à partir des dossiers de la SD (pour de gros dossiers, préférez le toolkit).  
Après un gros ajout ou retrait de GIF : bouton orange **Régénérer le cache des playlists** du toolkit (réécrit `cache_master_gifs.dat`).

## Playlists saisonnières

Toolkit → **Playlists saisonnières…** (ou page web *Playlist*) : planifiez une playlist sur une période qui **se répète chaque année** : une fête du calendrier (Halloween, Noël, Nouvel An, Saint-Valentin, Pâques) ou des dates libres. Mode **exclusive** (remplace la playlist par défaut) ou **mixée** (s'y ajoute). Deux périodes exclusives ne peuvent pas se recouvrir.  
ESP32 : redémarre une fois si la playlist du jour change. Raspberry Pi : change à chaud.

## Questions fréquentes

**Le DMD n'affiche plus rien en veille**

Sa playlist active est vide (par exemple supprimée avec un ancien pack). Reconstruisez-la puis sélectionnez-la dans la page web.

**Des fichiers `_2`, `_3` apparaissent**

Un fichier de même nom mais différent existait : le toolkit renomme au lieu d'écraser en silence.

**Un très gros pack (~11 000 GIF) ?**

Utilisez le toolkit (jamais l'Explorateur) et suivez le tutoriel ULTIMATE : `/tuto`.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
