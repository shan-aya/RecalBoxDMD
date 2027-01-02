# 34. 📊 Le recensement anonyme des DMD

[🇬🇧 English](recensement.md) · **🇫🇷 Français** · [🇪🇸 Español](recensement.es.md)

> Pour savoir combien de DMD tournent et sur quelles versions, chaque DMD peut envoyer un **signal anonyme** très court. Ce guide dit exactement ce qui part, quand, et comment le couper.

▶️ **Voir la vidéo** : <https://youtu.be/VBJUvlz94pY?t=18>

## 1 · Ce qui est envoyé

Quatre informations, rien d'autre :

| Champ | Contenu |
|---|---|
| `id` | Un **identifiant brouillé** : les 16 premiers octets du résultat d'un calcul d'empreinte (SHA-256) fait sur l'adresse MAC d'usine de la puce. **La MAC elle-même ne sort jamais** et on ne peut pas la retrouver à partir de l'identifiant. |
| `p` | La plateforme : `esp32` ou `pi`. |
| `fw` | Le numéro de version du firmware (ex. 4.45). |
| `ch` | Le canal : stable ou alpha. |

Ce qui **n'est pas** envoyé : votre nom, votre adresse IP (le serveur la voit forcément en recevant, mais elle n'est pas conservée), le nom ou le mot de passe de votre Wi-Fi, vos jeux, vos scores, votre compte Discord.

## 2 · Quand

Le DMD ne se connecte que si **l'une** de ces conditions est vraie :

- la **version ou le canal a changé** depuis le dernier envoi réussi (après une mise à jour par exemple) ;
- le dernier envoi réussi date de **plus de 30 jours**.

Sinon, **aucune connexion n'est faite**.

Autres règles de bon voisinage (ESP32) :

- **Jamais pendant une partie** : l'envoi n'a lieu que pendant la playlist, sur un logo (navigation, économiseur d'écran Recalbox) ou sur écran noir. Jamais non plus pendant l'ouverture de la page de configuration ou un accès à la carte SD.
- Il faut que le **Wi-Fi** et l'**heure** (récupérée sur Internet) soient disponibles. Premier essai peu après le démarrage, puis une vérification par heure.
- S'il manque une condition, nouvel essai 30 secondes plus tard ; si l'envoi **échoue** (pas d'Internet, serveur indisponible), le DMD attend **24 heures** avant de réessayer.
- Le DMD se souvient du dernier envoi réussi (version, canal et date), dans sa mémoire interne, pas sur la carte SD.

Présent sur ESP32 depuis le firmware stable **4.32** ; un DMD plus ancien n'envoie rien (le toolkit peut alors le compter à sa place).

> Le message est envoyé en **HTTP simple** (sans chiffrement), vers un petit service dédié au recensement. Comme il ne contient aucune donnée personnelle, ce choix évite d'alourdir le DMD, dont la mémoire est juste.

## 3 · Le couper

![La ligne anon_stats dans config.ini](img/config-ini/fr/config_wifi_mqtt.png)

Dans `config.ini` sur la carte SD, mettez **`anon_stats=0`** (la ligne est visible en haut de l'image), puis redémarrez le DMD. Plus rien n'est envoyé, aucune connexion n'est tentée. Pour le rétablir : `anon_stats=1` (valeur par défaut). Voir le guide « config.ini » pour modifier le fichier proprement.

Il n'y a **volontairement aucun bouton** pour cela dans la page web : le réglage ne se change que dans le fichier.

## 4 · Est-ce obligatoire ?

Non. Avec `anon_stats=0`, le DMD fonctionne **exactement pareil** : aucune fonction n'en dépend.

## 5 · Et sur le Pi ?

Ce guide décrit le DMD **ESP32** (code du firmware 4.45 relu). Le Pi a son propre config.ini ; son recensement **n'a pas été relu pour ce guide** : ne présumez pas qu'il est identique.
