# 33. 📄 config.ini : les réglages sur la carte SD

[🇬🇧 English](config-ini.md) · **🇫🇷 Français** · [🇪🇸 Español](config-ini.es.md)

> Tous les réglages du DMD sont rangés dans un seul fichier texte, **`config.ini`**, à la racine de la carte microSD. Il est commenté ligne par ligne. Ce guide en explique la structure, chaque groupe de réglages, ce qu'il faut modifier à la main et ce qu'il faut laisser tranquille. (Valable pour le firmware ESP32 stable 4.45 ; sur le Pi, voir la fin du guide.)

▶️ **Voir la vidéo** : <https://youtu.be/VBJUvlz94pY?t=110>

> La plupart des réglages se changent bien plus simplement depuis la page web du DMD (guides « Réglages », « Page Wi-Fi », « Widgets »…). Le fichier sert surtout à **dépanner**, à **copier une configuration** d'un DMD à l'autre, et à quelques réglages qui n'ont pas de case dans la page web.

## 1 · Le modifier à la main

1. Éteignez le DMD, retirez la carte microSD, mettez-la dans le PC.
2. Ouvrez `config.ini` avec le Bloc-notes (pas avec Word).
3. Modifiez la valeur voulue, enregistrez.
4. Remettez la carte et allumez. **Un changement fait à la main n'est lu qu'au démarrage** : si vous le faites DMD allumé (par le Wi-Fi par exemple), redémarrez-le ensuite.

Les règles du fichier :

- Une ligne qui commence par `#` est un commentaire, ignoré.
- `1` = activé, `0` = désactivé.
- Une ligne = `nom=valeur`, sans espace autour du `=`.
- **N'utilisez ni `#` ni `;` dans une valeur**, mot de passe Wi-Fi compris : tout ce qui suit serait ignoré.
- Le fichier est en texte simple, sans accents dans les commentaires (c'est voulu).

![Début du config.ini : l'en-tête, la langue, la luminosité](img/config-ini/fr/config_entete.png)

L'en-tête que vous voyez ici est celui que le DMD écrit lui-même. Il rappelle les règles ci-dessus.

## 2 · Ce que fait la page web au fichier

À chaque sauvegarde depuis la page web, le fichier est **réécrit en entier** :

- les **valeurs sont conservées** ;
- vos **commentaires sont remplacés** par ceux du DMD ;
- les **lignes que la page ne connaît pas sont supprimées**.

Conséquence : si vous ajoutez à la main une ligne personnelle, elle disparaîtra à la prochaine sauvegarde web. Les réglages « d'usage » (par exemple `recalbox_ip`, `mqtt_event_topic`) sont, eux, connus et conservés.

Certains réglages (les réglages « ciblés », comme le choix d'une playlist ou d'un thème d'horloge faits depuis l'écran ou le toolkit) ne réécrivent **que leur ligne** : le reste du fichier et ses commentaires restent intacts.

## 3 · Les réglages, groupe par groupe

Les groupes sont dans cet ordre dans le fichier. Les réglages **« à la main »** sont ceux que vous pouvez changer. Ceux marqués **« mémoire automatique »** sont écrits par le DMD pour se souvenir de quelque chose : **ne les modifiez pas**.

### Info, langue, luminosité

| Clé | Valeurs | Rôle |
|---|---|---|
| `info` | 0 / 1 | Affiche les informations du jeu à l'écran. |
| `language` | `fr`, `en`, `es` | Langue de la page web et des textes du DMD. |
| `brightness` | 0 à 100 | Luminosité en pour cent. Appliquée dès le démarrage, avant l'animation de lancement (corrigé dans la 4.33). |

### Fonctions Recalbox (ce qui s'affiche pendant les jeux et la navigation)

Chaque fonction a deux interrupteurs : **`_ingame`** (pendant une partie) et **`_browse`** (pendant que vous parcourez la liste des jeux).

| Clés | Rôle |
|---|---|
| `feat_hiscore_ingame` / `feat_hiscore_browse` | Meilleurs scores. |
| `feat_info_ingame` / `feat_info_browse` | Fiche du jeu (nom, système, année…). |
| `feat_description_ingame` / `feat_description_browse` | Texte de description du jeu. |
| `feat_ra_ingame` / `feat_ra_browse` | RetroAchievements (succès). |
| `feat_ra_window` | Alertes RetroAchievements (réglage de la page Réglages, bloc « Démarrage et modes »). |
| `feat_vpinball_dmd` | Mode Pinball (VPX) : l'écran suit le DMD du flipper. |

Cadence de l'alternance des écrans :

| Clé | Valeurs | Rôle |
|---|---|---|
| `feat_repeat_cycles` | 0 à 20 | Combien de fois les écrans de jeu se répètent pendant une partie. |
| `feat_repeat_browse_cycles` | 0 à 20 | Idem pendant la navigation. |
| `feat_dwell_seconds` | 3 à 30 | Durée d'affichage de chaque écran, en secondes. |

### Suivre la Recalbox

| Clé | Rôle |
|---|---|
| `feat_demo_follow` | Le DMD suit le mode démo / économiseur de la Recalbox (bloc « Suivre la Recalbox » de la page web). |
| `feat_clip_follow` | Il suit les clips vidéo de la Recalbox. |
| `feat_theme_follow` | Il suit le thème de la Recalbox. |
| `feat_lang_priority` | Donne la priorité à la langue de la Recalbox sur `language`. |
| `recalbox_native_mode` | Mode Recalbox natif (réglage de la page Réglages ; voir le guide « Mode Recalbox natif »). Redémarrage nécessaire. |

### Logos de systèmes

| Clé | Rôle |
|---|---|
| `feat_reels_mode` | Mode d'affichage des logos de systèmes (voir le guide « Logos de systèmes »). |
| `reels_auto_new` | Ajoute automatiquement les nouveaux jeux de logos. |
| `reels_themes` | Jeux de logos actifs. |
| `reels_seen` | **Mémoire automatique** : jeux de logos déjà vus. |

### Playlist

| Clé | Rôle |
|---|---|
| `playlist` | Playlist choisie. |
| `random` | Lecture aléatoire (voir le guide « Playlists »). |
| `playlist_last` | **Mémoire automatique** : dernière playlist jouée. |

### Wi-Fi, IP fixe

![Anonymat, Wi-Fi, IP fixe, MQTT (valeurs d'illustration)](img/config-ini/fr/config_wifi_mqtt.png)

| Clé | Rôle |
|---|---|
| `wifi_enabled` | 1 = le Wi-Fi est actif. |
| `wifi_ssid` | Nom de votre réseau. |
| `wifi_password` | Mot de passe, **en clair**. |
| `wifi_static_enabled` | 1 = IP fixe, 0 = adresse donnée par la box (DHCP). |
| `wifi_static_ip`, `wifi_gateway`, `wifi_subnet`, `wifi_dns1`, `wifi_dns2` | Adresse fixe, passerelle, masque, DNS. Lus seulement si l'IP fixe est active. |
| `bluetooth_enabled`, `bluetooth_name` | Bluetooth et son nom. |

> ⚠️ Les valeurs de l'image (MonReseau, 192.168.1.50…) sont des exemples. Les vôtres sont celles de votre réseau.

### Liaison avec la Recalbox (MQTT)

| Clé | Rôle |
|---|---|
| `recalbox_ip` | Adresse de la Recalbox principale. |
| `recalbox_ips` | Liste des Recalbox connues (plusieurs, séparées par des virgules ; voir « Plusieurs Recalbox »). |
| `recalbox_target` | Numéro (à partir de 0) de la Recalbox suivie dans cette liste. |
| `mqtt_event_topic` | Sujet MQTT écouté. **Pas de champ dans la page web** : on ne le change qu'ici, et presque jamais. |

### Horloge `[CLOCK]`

| Clé | Rôle |
|---|---|
| `CLOCK_ENABLED` | Horloge active. |
| `CLOCK_THEME` | `-1` = au hasard ; sinon 0 Tetris, 1 Pac-Man, 2 Space Invaders, 3 Pong, 4 Néon, 5 Plasma, 6 Life, 7 Étoiles, 8 Pluie. |
| `CLOCK_THEMES_MASK` | Quels thèmes entrent dans le tirage au hasard (511 = les 9). |
| `CLOCK_NEON_STYLE` | Variante du thème Néon, 0 à 3. |
| `CLOCK_INTERVAL` / `CLOCK_INTERVAL_MIN` | Fréquence d'apparition de l'horloge (voir le guide « Horloges »). |
| `CLOCK_DURATION` | Durée d'affichage de l'horloge. |
| `CLOCK_COLOR` | Couleur `#RRGGBB`, ou vide pour la couleur du thème. |
| `CLOCK_ANIM_0` à `4`, `CLOCK_DIGIT_0` à `4` | Animations et chiffres des thèmes qui en proposent. |
| `TZ` | Fuseau horaire au format POSIX (ex. `CET-1CEST,M3.5.0,M10.5.0/3` pour la France). |
| `CLOCK_SCHEMA` | **À ne pas toucher** (version du format). |

### Bouton physique `[BUTTON]`

`BTN_ENABLED`, `BTN_PIN` (broche), `BTN_ACT_SHORT` / `DOUBLE` / `LONG` / `VLONG` (action d'un appui court, double, long, très long), `BTN_LONG_MS` et `BTN_VLONG_MS` (durées en millisecondes). Voir le guide « Luminosité, planning et ordre des couleurs » pour l'usage du bouton.

### Programmation de la luminosité

`BRIGHT_SCHED_ON` (1 = actif) et `BRIGHT_SCHED` (les plages horaires et leur luminosité).

### Widgets `[WIDGETS]`

| Clé | Rôle |
|---|---|
| `WIDGET_MODE_i` | Pour chaque widget *i* : 0 éteint, 1 remplace l'horloge, 2 en plus de l'horloge. |
| `WIDGET_DUR_i` | Durée du widget *i*. |
| `WIDGET_WIN_i` | Périodes d'activation : jusqu'à 3 plages `hh:mm-hh:mm` et les jours (1 = lundi à 7 = dimanche). |
| `WIDGET_BG` | 0 = les widgets s'intercalent dans la playlist ; 1 = widgets seuls. |
| `WIDGET_TRIGGER`, `WIDGET_MAIN_ORDER`, `WIDGET_ADD_MODE`, `WIDGET_ADD_COUNT` | Quand et dans quel ordre ils apparaissent. |
| `WIDGET_LAT`, `WIDGET_LON`, `WIDGET_PLACE` | Lieu de la météo. |
| `WIDGET_SPORTS_LEAGUES` (3 max), `WIDGET_SPORTS_TEAMS` (4 max), `WIDGET_SPORTS_NEXT` | Scores en direct. |
| `WIDGET_AMB`, `WIDGET_AMBC_n_a/b`, `WIDGET_LIQ_OBJ`, `WIDGET_LAVA_OIL/WAX` | Ambiance et lampe à lave. |
| `WIDGET_EV_n` | Évènement du compte à rebours : `nom|date|annuel|actif`. |
| `WIDGET_QTHEME` | Thème des citations. |

Numéros des widgets : 0 horloge, 1 date, 2 éphéméride, 3 compte à rebours, 4 ambiance, 5 météo, 7 citations, 8 challenge, 9 récompenses, 10 santé, 11 scores en direct (le 6 est réservé).

### Playlists saisonnières

Une ligne par fête, au format : `fete=…|start=MMJJ|end=MMJJ|playlist=…|mode=…` (début et fin de la période, playlist à jouer). Elles se règlent depuis la page web ou le toolkit.

### Recensement anonyme

| Clé | Rôle |
|---|---|
| `anon_stats` | 1 (défaut) : envoi du signal anonyme ; 0 : rien n'est envoyé. Voir le guide « Recensement anonyme ». |

### Mémoire automatique (ne pas modifier)

Ces lignes servent au DMD à se souvenir de son état : `theme_last`, `lang_last`, `region_last`, `last_date`, `rgb_order`, `boot_anim_ver`, `boot_ver_<fête>`, `boot_anim_try`, `boot_anim_tryfw`, `boot_anim_tryday`, `ota_last`.

### La dernière ligne : `first_boot`

`first_boot` est toujours **la dernière ligne** du fichier. Elle sert de repère : tant que le fichier n'est pas complet, le DMD ne le considère pas comme valide. Ne la déplacez pas.

## 4 · Comment le DMD protège ce fichier

- **Écriture sûre** : le fichier est d'abord écrit sous un nom temporaire, puis remplace l'ancien. Une coupure de courant en plein enregistrement ne le laisse pas à moitié écrit.
- **Copie de secours** : une copie `config.bak` est faite sur la carte (une fois par démarrage, uniquement si un Wi-Fi est renseigné). Si `config.ini` manque ou est quasi vide (moins de 100 octets) au démarrage, le DMD **restaure** la copie.
- **Pas de recréation par défaut** : tant que `config.bak` existe, un `config.ini` absent n'est pas recréé « à neuf ».
- **Réglages ciblés** : un réglage isolé ne réécrit que sa ligne, commentaires conservés.

## 5 · Ça ne marche pas ?

### Ma modification n'est pas prise en compte

Redémarrez le DMD : le fichier n'est lu qu'au démarrage. Vérifiez aussi qu'il n'y a ni `#` ni `;` dans la valeur, et que la ligne est bien `nom=valeur` sans espace.

### Mes lignes ajoutées ont disparu

Normal : une sauvegarde depuis la page web a réécrit le fichier (voir §2).

### Puis-je partager mon config.ini ?

**Pas tel quel** : il contient votre nom de Wi-Fi et votre **mot de passe en clair**. Effacez `wifi_ssid`, `wifi_password` (et vos adresses IP) avant de l'envoyer sur Discord ou à l'assistance.

### Le Pi a-t-il un config.ini ?

Oui, le Pi a son propre `config.ini`, de même esprit mais **dans le dossier du programme du DMD sur le Pi**, pas sur une carte microSD de l'écran. Le plus simple pour le modifier est la page web du DMD ou le toolkit.
