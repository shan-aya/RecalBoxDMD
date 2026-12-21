# 18. 🌟 Image de secours et animation de démarrage

[🇬🇧 English](fallback-boot.md) · **🇫🇷 Français** · [🇪🇸 Español](fallback-boot.es.md)

> Deux plaisirs de personnalisation, tous deux envoyés par le **toolkit** : l'**image de secours** (Mode 10), affichée quand rien ne correspond au jeu, et l'**animation de démarrage** (Mode 19), avec des versions de fête.

<a name="ch1"></a>

## 1 · L'image de secours (Mode 10)

![L'image de secours par défaut](img/secours-boot/fr/secours_defaut.png)

### Quand s'affiche-t-elle ?

Quand le DMD n'a **rien** à montrer pour un jeu : ni image du jeu, ni carte texte. C'est le dernier recours de la chaîne d'affichage (voir le guide « Logos de systèmes »). Elle est stockée sur le DMD dans `systems/_defaults/default.raw565` (8 192 octets, image 128×32).

**Quatre images sont fournies** : Recalbox, JAMMA, RGB Dual, RGB Dual 2. Vous pouvez aussi **importer la vôtre** (PNG ou autre) : elle est **redimensionnée automatiquement en 128×32**.

![Le Mode 10](img/secours-boot/fr/mode10.png)

### Mode 10, pas à pas

1. Toolkit → **Avancé** → **Mode 10 · Image de secours**.
2. **Choisir** l'une des quatre images, ou **Importer mon image**. Une réinitialisation est possible.
3. Deux façons de l'appliquer :
   - **Envoyer l'image choisie au DMD (Wi-Fi)** : elle part **sans sortir la carte SD**, sur ESP32 (firmware 3.95 ou plus) et sur Raspberry Pi (3.69 ou plus). Sur un firmware plus ancien, le toolkit répond « non pris en charge » sans rien envoyer. Le DMD écrit un fichier temporaire, vérifie qu'il fait bien 8 192 octets, puis remplace `default.raw565` ;
   - ou **écrire sur la carte SD** du DMD (carte dans le PC).

Elle se choisit aussi dans l'**installation** (Mode 1, question « Image de secours » : *Non* garde l'actuelle). Elle est toujours remplacée par votre dernier choix, même quand le reste des images par défaut n'est pas retéléchargé.

![Exemple : l'image JAMMA](img/secours-boot/fr/secours_jamma.png)

<a name="ch2"></a>

## 2 · L'animation de démarrage (Mode 19)

Au démarrage, le DMD joue l'animation **Shan_ayA**, et sa **version de fête** pendant une fenêtre autour de chaque fête :

| Fête | Fenêtre |
|---|---|
| Halloween | 15/10 → 02/11 |
| Noël | 10/12 → 26/12 |
| Nouvel An | 27/12 → 03/01 |
| Saint-Valentin | 07/02 → 14/02 |
| Pâques | la semaine avant le dimanche de Pâques → le lendemain (calculé chaque année) |

Hors fenêtre, ou si le fichier de la fête est absent ou invalide, c'est l'animation **par défaut**. Les fichiers sont des `boot_<nom>.raw565pack` dans `gifs/_boot/` (l'animation normale s'appelle `boot_anim.raw565pack`).

### Les installer

- **Raspberry Pi** : les six fichiers arrivent avec la mise à jour du démon.
- **ESP32**, ou pour les renvoyer : toolkit → **Avancé** → **Mode 19** → **Envoyer les animations de démarrage** (le DMD doit être allumé sur le même réseau). Chaque fichier est **vérifié** (taille et empreinte) après l'envoi ; ceux que le DMD a déjà ne sont pas renvoyés.
- Le DMD peut aussi récupérer lui-même un fichier de fête manquant lors d'une **mise à jour**, au plus tôt **21 jours avant** la fenêtre de la fête.

<a name="ch3"></a>

## 3 · Ça ne marche pas ?

### Je veux un démarrage silencieux
Page web du DMD → **Réglages** → **Démarrage silencieux** (guide « Réglages du DMD »).

### L'image de secours apparaît pour tous mes jeux
Les images des jeux ne sont pas sur la carte : refaites le **Mode 1**, ou vérifiez avec le **Mode 8** (voir le guide « Logos de systèmes »).

### Mon image de secours personnalisée a disparu
Un Mode 1 ou Mode 2 a pu remettre une image par défaut : rechoisissez-la au Mode 10.

### La version de fête ne se joue pas
Vérifiez la date (fenêtres ci-dessus) et que le **Mode 19** a bien envoyé le fichier ; sans lui, l'animation par défaut joue.

→ Pour aller plus loin : guides « Logos de systèmes », « Réglages du DMD ».
