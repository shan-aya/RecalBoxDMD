# 14. 📤 Envoyer ses GIF : la page Médias et le toolkit

[🇬🇧 English](page-medias.md) · **🇫🇷 Français** · [🇪🇸 Español](page-medias.es.md)

> Deux façons de mettre vos GIF sur le DMD : la page web **Médias** pour quelques fichiers depuis un navigateur, le **toolkit** pour les gros volumes. La page Médias sert aussi à **supprimer des dossiers** entiers de la carte SD.

▶️ **Voir la vidéo** : <https://youtu.be/QEZwH_poia8?t=59>

*Captures en version **stable**.*

<a name="ch1"></a>

## 1 · La page Médias

### Bloc « Dossiers (/gifs/) » : supprimer

![Dossiers de /gifs/](img/page-medias/fr/med_dossiers.png)

La liste montre les dossiers présents dans `/gifs/` sur la carte SD du DMD (la liste défile s'il y en a beaucoup).

1. Cochez les dossiers à retirer (**Tout sélectionner** / **Rien sélectionner** aident).
2. **Supprimer la sélection**.

⚠️ La suppression est **définitive**, avec tout le contenu des dossiers. Les playlists qui les utilisaient sont nettoyées en conséquence ; vérifiez ensuite votre playlist par défaut (guide « Playlists »).

### Bloc « Envoi GIF » : ajouter

![Envoi GIF](img/page-medias/fr/med_envoi.png)

1. **Dossier** : choisissez un dossier existant dans la liste, **ou** tapez un nouveau nom dans la case voisine (le dossier est créé automatiquement). Le nom tapé l'emporte sur la liste.
2. **Fichiers .gif** : **Sélect. fichiers**, un ou plusieurs `.gif` (les autres types sont ignorés).
3. **Uploader**.

Avant le premier octet, la page demande au DMD de se **préparer** : si sa mémoire est trop fragmentée, il peut **redémarrer** brièvement. La page attend qu'il revienne et **reprend l'envoi toute seule**, sans que vous ayez à re-sélectionner vos fichiers. Ne rechargez pas la page pendant ce temps.

⚠️ Ce n'est pas fait pour de nombreux fichiers (débit lent, risque d'erreur d'écriture) : **ajout ponctuel de quelques fichiers** seulement.

Bouton du bas : **Reprendre DMD** remet le DMD en lecture normale quand la page l'a mis en mode « configuration » (message affiché, envoi en cours).

### Le format des GIF

Vos GIF doivent être en **128×32** : préparez-les avec **DMD GIF Creator** (voir son guide).

<a name="ch2"></a>

## 2 · Pour beaucoup de fichiers : le toolkit

Toolkit → onglet **Playlist** → **Ajouter un dossier PC…** : le toolkit copie, vérifie, et renomme en cas de doublon au lieu d'écraser. Il convient aux packs entiers (milliers de GIF).

<a name="ch3"></a>

## 3 · Et ensuite ?

Un GIF envoyé ne joue qu'une fois **dans une playlist** : voir le guide « Playlists » (page Playlist → cocher le dossier → **Générer playlist**, ou toolkit). Un dossier créé par l'envoi n'est dans aucune playlist tant que vous ne l'avez pas ajouté.

<a name="ch4"></a>

## 4 · Ça ne marche pas ?

### L'envoi échoue ou le DMD ne répond plus
Réduisez le nombre de fichiers envoyés d'un coup, ou passez par le toolkit. Attendez la fin du redémarrage éventuel avant de recliquer.

### « Aucun fichier » / rien ne part
Seuls les fichiers `.gif` sont envoyés ; vérifiez l'extension, et qu'un dossier est choisi ou tapé.

### Mon GIF s'affiche mal ou pas du tout
Il n'est pas en 128×32 : repassez-le par DMD GIF Creator.

→ Pour aller plus loin : guides « Playlists » et « DMD GIF Creator ».
