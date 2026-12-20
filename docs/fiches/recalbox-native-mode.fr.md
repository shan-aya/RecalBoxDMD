# 9. 🖥️ Scripts ou mode natif Recalbox : lequel choisir ?

[🇬🇧 English](recalbox-native-mode.md) · **🇫🇷 Français** · [🇪🇸 Español](recalbox-native-mode.es.md)

> Il y a deux façons de relier la Recalbox au DMD. Avec les **scripts**, le DMD garde ses fonctions et la Recalbox lui dit ce qui se passe. Avec le **mode natif**, la Recalbox dessine elle-même l'écran et le DMD ne fait plus qu'afficher. **En cas de doute, gardez les scripts.**

> Le mode natif est une **option**, proposée pour rester compatible avec la façon dont Recalbox gère elle-même un DMD.

▶️ **Voir la vidéo** : <https://youtu.be/wmyB_MD8Rkc?t=564>

<a name="ch1"></a>

## 1 · Comparer

| | Scripts (Mode 9) | Mode natif |
|---|---|---|
| Qui dessine l'écran | le DMD | la Recalbox (EmulationStation) |
| Recalbox | versions prises en charge par le toolkit | Recalbox 11 |
| Playlist, horloge, widgets | oui | non |
| Hi-scores | ceux du DMD | ceux que publie la Recalbox |
| Succès RetroAchievements | ceux du DMD | ceux que gère la Recalbox |
| Infos du jeu du DMD | oui | non |
| Page web, Wi-Fi, mise à jour | oui | oui |
| À installer sur la Recalbox | les scripts | rien, un réglage |

<a name="ch2"></a>

## 2 · Activer le mode natif

![La section Mode Recalbox natif](img/recalbox-natif/fr/natif.png)

1. Donnez une **adresse fixe** au DMD (fiche Wi-Fi).
2. Page web du DMD → **⚙ Réglages** → cochez **Mode Recalbox natif** et confirmez.
3. Cliquez **Enreg. & Redémarrer**.
4. Sur la Recalbox 11 : **Menu principal** (Start) → **Paramètres avancés** → **Options DMD**. Laissez **Marquee DMD** sur ON et saisissez l'adresse du DMD dans **Adresse WiFi du ZeDMD**.

![Le menu Options DMD de Recalbox 11](img/recalbox-natif/fr/rb_options_dmd.png)

Les cases Pinball et Alertes RetroAchievements sont grisées : elles gardent leur valeur.

<a name="ch3"></a>

## 3 · Ce qui change

- Les **hi-scores** et les **succès** restent affichés : c'est la Recalbox qui les publie et les gère.
- Le bouton physique ne garde que la luminosité, l'écran éteint, l'écran d'information, l'URL de config, le diagnostic et la maintenance.
- Les commandes des scripts sont ignorées.

<a name="ch4"></a>

## 4 · Revenir aux scripts

1. Page web → **Réglages** → décochez **Mode Recalbox natif**.
2. **Enreg. & Redémarrer**.

Vos réglages (horloge, luminosité, playlist) sont retrouvés.

<a name="ch5"></a>

## 5 · 🥧 Sur un Raspberry Pi

Vous avez un ESP32 ? Passez à la partie suivante.

- Le mode natif fonctionne aussi : même case dans **Réglages**, même menu sur la Recalbox.
- Le Pi réaffiche la dernière image reçue à son démarrage.

<a name="ch6"></a>

## 6 · Ça ne marche pas ?

### L'écran reste vide

1. L'adresse saisie sur la Recalbox est-elle celle du DMD, et n'a-t-elle pas changé ?
2. Le DMD a-t-il bien redémarré après avoir coché la case ?

### Mise à jour impossible (`echec:heure`)

Seulement avec un firmware 3.84 ou plus ancien : décochez le mode natif, redémarrez, mettez à jour, puis recochez.
