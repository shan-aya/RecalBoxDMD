# 15. 🎞️ Playlists : ce que le DMD joue quand rien ne se passe

[🇬🇧 English](playlists.md) · **🇫🇷 Français** · [🇪🇸 Español](playlists.es.md)

> Une **playlist** est la liste des GIF que le DMD joue en veille. Vous pouvez la composer de deux façons : dans le **toolkit PC** (recommandé pour les gros dossiers) ou directement dans la **page web Playlist** du DMD. La page web sert aussi à choisir la playlist active, l'ordre de lecture et les **playlists saisonnières** (Noël, Halloween…).

▶️ **Voir la vidéo** : <https://youtu.be/QEZwH_poia8?t=77>

*Captures de la page web en version **stable**.*

<a name="ch1"></a>

## 1 · La page web « Playlist »

### Playlist par défaut et lecture aléatoire

![Playlist par défaut et lecture aléatoire](img/playlists/fr/pl_defaut.png)

- **Playlist par défaut** : la playlist jouée en temps normal. Choisir une playlist active automatiquement le fond « **Playlist de GIFs** » de la page Widgets (si vous étiez en « Widgets seuls », il repasse en playlist).
- **Lecture aléatoire** : coché, les GIF passent dans un ordre mélangé ; décoché, dans l'ordre de la playlist.

Ces deux réglages sont gardés par le bouton **Enregistrer** en bas de page (§ 4).

### Gestion des playlists : créer, modifier, supprimer

![Gestion des playlists](img/playlists/fr/pl_gestion.png)

**Créer une playlist**

1. Cochez les **dossiers** de la carte SD (`/gifs/`) à inclure ; **Tout sélectionner** / **Rien sélectionner** aident. La liste défile : tous les dossiers n'apparaissent pas d'un coup à l'écran.
2. Tapez un **Nom playlist** (par exemple *MaPlaylist*).
3. **Générer playlist**. Un message indique la progression sur la page **et sur le DMD** ; un bouton permet d'arrêter la génération en cours. Une seule génération peut tourner à la fois.

⚠️ La création n'est performante que sur des dossiers avec **peu de fichiers**. Pour de gros dossiers (Arcade, packs complets), passez par le **toolkit** (§ 2).

**Modifier une playlist existante** : choisissez-la dans la liste « Modifier une playlist existante » : son nom et ses dossiers sont chargés (les dossiers sont cochés). Ajustez les cases puis **Générer playlist** pour la remplacer.

**Supprimer** : choisissez-la dans la liste *Supprimer* puis **Supprimer playlist**. Une confirmation est demandée ; elle est renforcée si c'est la playlist par défaut, ou si une période saisonnière l'utilise (la période serait alors ignorée et le DMD jouerait la playlist par défaut).

### Playlists saisonnières

![Deux périodes saisonnières](img/playlists/fr/pl_periodes.png)

Pour jouer automatiquement une playlist à certaines dates, **chaque année**. Cliquez **+ Ajouter une période** (8 au maximum), puis réglez la ligne :

| Champ | Rôle |
|---|---|
| Fête | **Noël**, **Halloween**, **Nouvel An**, **Saint-Valentin**, **Pâques**, ou **Dates libres**. |
| du … au … | Pré-remplis (en grisé) pour une fête : Halloween 15/10 → 02/11, Noël 10/12 → 26/12, Nouvel An 27/12 → 03/01, Saint-Valentin 07/02 → 14/02, Pâques : la semaine avant jusqu'au lendemain (calculé chaque année). Vous pouvez saisir vos dates au format **JJ/MM** ; en « Dates libres », les deux dates sont obligatoires. Une période peut passer le 31/12. |
| Playlist | Celle jouée pendant la période. |
| Mode | **Exclusive** : remplace la playlist par défaut. **Mixée** : s'ajoute à la playlist par défaut. |
| Supprimer | Retire la période. |

Puis **Enregistrer les périodes**. Le DMD en tient compte **au changement de jour ou au redémarrage**. Dans les listes de playlists, une petite horloge 🕒 marque celles utilisées par une période.

![Deux périodes exclusives qui se recouvrent](img/playlists/fr/pl_conflit.png)

**Recouvrements** : deux périodes **exclusives** qui se recouvrent sont **refusées** (message rouge, le bouton Enregistrer les périodes est bloqué). Un recouvrement avec une période **mixée** n'est qu'un avertissement orange : l'exclusive l'emporte.

<a name="ch2"></a>

## 2 · Composer une playlist dans le toolkit

> ℹ️ Les dossiers et fichiers des captures (arcade, demos, noel, mes_gifs…) sont des **exemples**.

![L'onglet Playlist avec une sélection d'exemple](img/playlists/fr/toolkit_playlist.png)

L'onglet **Playlist** se lit ainsi :

1. **Cible** (en haut à droite) : la **carte microSD du DMD** (ESP32) ou le **Raspberry Pi**. La zone **Carte microSD** liste les lecteurs détectés (ici « E:\ [DMD] 14,8 Go ») ; **Rafraîchir** relance la détection. Le texte à droite rappelle le mode d'emploi.
2. **Dossiers (gifs/)** : les dossiers de la carte, avec leur nombre de GIF. **Tout** / **Rien** cochent ou décochent tout.
   - **Cochez un dossier** pour prendre tous ses GIF (ici *noel*).
   - **Cliquez son nom** pour voir ses fichiers à droite et les cocher **un par un** : le nom du dossier est alors **souligné**, et le survol d'un fichier donne un **aperçu animé**. Si vous n'en cochez que certains, la ligne du dossier devient **orange** : c'est une sélection **partielle** (ici *mes_gifs*, 4 GIF sur 12).
3. **Fichiers (cochez ceux à inclure)** : les GIF du dossier ouvert, avec leurs propres **Tout** / **Rien**.
4. **Nom de la playlist (existante ou nouvelle)** : un nouveau nom crée la playlist, un nom existant la **remplace**. Choisir un nom dans la liste **recharge** cette playlist : ses dossiers entiers et ses fichiers sont recochés, et vous pouvez les modifier puis la reconstruire. Une petite horloge 🕒 devant un nom signale une playlist utilisée par une période saisonnière. Si **un seul** dossier est coché, son nom est proposé automatiquement ; cliquez dans le champ pour le remplacer par le vôtre. (Ici deux dossiers sont cochés : le champ reste vide.)
5. **Construire la playlist** (bouton vert) : enregistre la sélection sous ce nom, **directement sur la cible**.

Autres boutons :

- **Supprimer** (à droite du nom) : supprime la **playlist** choisie (les GIF ne sont pas touchés), après confirmation. Si une période saisonnière l'utilise, un avertissement supplémentaire apparaît avant la confirmation. Sur un Pi joint par Wi-Fi, la playlist est aussi supprimée sur le Pi.
- **Ajouter un dossier PC** : importe un ou plusieurs dossiers de GIF de votre ordinateur sur la cible. Décochez les fichiers dont vous ne voulez pas avant de valider.
- **Supprimer** (sous la liste des dossiers) : efface les **dossiers et fichiers cochés** de la carte. **C'est définitif** : une confirmation est demandée, et les playlists qui les utilisaient sont mises à jour.
- **Régénérer le cache playlist** (bouton orange) : reconstruit `cache_master_gifs.dat`, l'index que le DMD lit pour retrouver ses GIF. À utiliser **après un gros ajout ou retrait de GIF**.
- **Playlists saisonnières** (bouton violet) : ouvre la fenêtre des périodes (ci-dessous).
- **Progression** (en bas) : la barre et les boutons **Pause**, **Reprise**, **Stop** suivent les opérations longues (copie, construction).

Les playlists de **dossiers entiers** sont les plus faciles à tenir : les futurs GIF qui arrivent dans ces dossiers s'y ajoutent tout seuls.

Sans carte détectée, la liste reste vide :

![Aucune carte lue : la liste est vide](img/playlists/fr/toolkit_playlist_vide.png)

> Les écritures (construire, supprimer, ajouter un dossier PC) se font **tout de suite** sur la cible : il n'y a pas d'étape « enregistrer » séparée. Éjectez la carte avant de la retirer.

### Playlists saisonnières dans le toolkit

![La fenêtre Playlists saisonnières](img/playlists/fr/saisonnieres.png)

Mêmes règles que la page web (fête ou dates libres, exclusive ou mixée, recouvrements, 8 périodes au maximum). Les boutons du bas :

- **+ Ajouter une période** ;
- **Enregistrer sur la carte microSD** (vert) : écrit les périodes sur la carte du DMD ;
- **Envoyer au DMD (Wi-Fi)** (orange) : les envoie par le réseau ;
- **Lire depuis le DMD** : relit les périodes déjà enregistrées ;
- **Fermer**.

Le texte de la fenêtre précise que le DMD en tient compte **à partir du firmware 4.01**, au changement de jour ou au redémarrage ; un cadran 🕒 dans la liste des playlists marque celles utilisées par une période.

<a name="ch3"></a>

## 3 · Sur un Raspberry Pi

Choisissez **Raspberry Pi** dans **Cible**. L'onglet est le même, avec deux différences :

- **Régénérer le cache playlist** est **grisé** : le Pi relit directement ses dossiers.
- Le dossier technique `_boot` (animations de démarrage) est masqué.

**Comment l'écriture arrive sur le Pi :**

- Si une **carte `RBPIDMD`** est insérée dans le PC, elle est utilisée en priorité.
- Sinon, si le Pi répond sur le réseau, l'onglet peut travailler **par Wi-Fi**. La liste affiche alors « Raspberry Pi … (Wi-Fi) ». **Cette fonction est ALPHA** : elle demande le démon du Pi en version **3.92 ou plus**, et les noms envoyés sont convertis en ASCII (é devient e).
- Avec un Pi sur le démon **stable**, la liste affiche « Fonction ALPHA — Pi trouvé (…) : démon… » et la liste reste vide : utilisez la carte `RBPIDMD` dans le PC.

![Pi stable : la fonction Wi-Fi de l'onglet est ALPHA (adresse masquée)](img/playlists/fr/toolkit_playlist_pi.png)

Côté fonctionnement, sur ESP32 le DMD redémarre une fois si la playlist du jour change ; sur Raspberry Pi, elle change à chaud.
<a name="ch4"></a>

## 4 · Les boutons du bas de page

| Bouton | Effet |
|---|---|
| **Enregistrer** | Garde la playlist par défaut et la lecture aléatoire. |
| **Enreg. & Redémarrer** | Enregistre puis redémarre le DMD. |
| **Redémarrer** | Redémarre le DMD sans rien enregistrer. |
| **Reprendre DMD** | Quand la page affiche un message sur le DMD (génération, aperçu), le DMD est en mode « configuration » : ce bouton le remet en lecture normale. |

![Les 4 boutons](img/playlists/fr/pl_boutons.png)

<a name="ch5"></a>

## 5 · Ça ne marche pas ?

### Le DMD n'affiche plus rien en veille
Sa playlist active est vide (par exemple supprimée avec un ancien pack). Reconstruisez-la, puis sélectionnez-la dans la page web.

### La génération est très lente ou échoue sur un gros dossier
Normal : la page web n'est pas faite pour ça. Utilisez le toolkit.

### Des fichiers `_2`, `_3` apparaissent
Un fichier de même nom mais différent existait : le toolkit renomme au lieu d'écraser en silence.

### Ma playlist saisonnière ne se déclenche pas
Elle n'est prise en compte qu'au **changement de jour** ou au **redémarrage** ; vérifiez les dates (JJ/MM), que la période est **enregistrée**, et qu'aucune autre exclusive ne la double.

### Un très gros pack (environ 11 000 GIF)
Utilisez le toolkit, jamais l'Explorateur, et suivez le tutoriel ULTIMATE (`/tuto` sur Discord).

→ Pour aller plus loin : guides « Page Médias » (envoyer des GIF), « DMD GIF Creator » (les préparer), « Widgets » (le fond « Playlist de GIFs »).
