# 44. 🩺 Utiliser /diag : faire analyser un log

[🇬🇧 English](using-diag.md) · **🇫🇷 Français** · [🇪🇸 Español](using-diag.es.md)

> Tapez `/diag` et joignez votre **journal série** : le bot l'**analyse tout de suite** et classe ce qu'il trouve : 🔴 grave, 🟠 à surveiller, 🟢 normal, ℹ️ information. Rien n'est **stocké** : le fichier est lu en mémoire puis oublié, et les adresses IP et MAC ne sont jamais recopiées dans la réponse.

▶️ **Voir la vidéo** : <https://youtu.be/VLx3GX1Rp_M?t=138>

## 1 · Faire une analyse

1. Capturez le journal (guide « Capturer le journal du DMD ») : toolkit → **Diagnostic** → **USB (série)** → **Connecter**, puis **Redémarrer la carte** si le problème a lieu au démarrage.
2. Reproduisez le problème, puis **Exporter (.zip)** et ouvrez le zip : le fichier à envoyer est **`serial_log.txt`** (le **journal complet**). Les boutons TXT et Copier donnent le *rapport*, pas ce journal.
3. Sur Discord : `/diag` + ce fichier (**8 Mo au plus**). Par défaut la réponse n'est **visible que par vous** ; l'option **public** la rend visible de tous, par exemple dans un post de support.
4. Joignez ensuite le même fichier à votre post de support.

## 2 · Ce que /diag regarde et comment il le dit

| Ce qu'il cherche | Résultat |
|---|---|
| **Version du firmware** (bannière de démarrage) | 🟢 si à jour, 🟠 si une version plus récente est publiée (« mettez à jour d'abord »). **Sans bannière** (capture commencée après le démarrage) : il vous demande de redémarrer le DMD pendant la capture. |
| **Plantage** (Guru Meditation, abort, Backtrace, watchdog de tâche, mémoire corrompue…) | 🔴 avec le **SHA ELF** (l'empreinte du firmware que le développeur utilise pour retrouver la ligne fautive) : joignez le journal **complet**. |
| **Cause de chaque redémarrage** (`rst:0x… (CAUSE)`) | Voir le guide « Redémarrages en boucle ». |
| **Mémoire** | 🟢 correcte ; 🟠 **Marge faible** si le minimum libre passe sous 40 Ko ou le plus gros bloc sous 20 Ko ; 🔴 **Critique** sous 25 Ko libres ou 12 Ko de bloc : plantages probables (grosse playlist, trop de widgets ?). |
| **Wi-Fi** : déconnexions | La raison la plus fréquente est traduite : mot de passe faux ou signal faible (15, 202, 204), réseau introuvable (201), perte du signal de la box (200), routeur qui ferme la liaison (8, normal si la box redémarre). |
| **Wi-Fi** : signal | 🟠 si le signal descend à **−78 dBm ou moins** : rapprochez le DMD ou la box. |
| **Mise à jour OTA** | 🔴 si le serveur répond autre chose que HTTP 200 : vérifiez l'accès Internet du DMD. |
| **Carte SD** | 🟠 si des messages signalent une carte absente ou illisible : réinsérez-la ou reformatez-la en FAT32. |
| **Lignes d'erreur système** `E (…)` | 🟠 avec le nombre de lignes et la première. |

Si rien n'est anormal : « Rien d'anormal dans ce log ». Si le problème persiste, décrivez ce que vous voyez et quand.

## 3 · Le diagnostic sur la dalle

![Le diagnostic sur la dalle](img/diag-log/fr/01_panel.png)

Sans PC : un **appui court sur le bouton BOOT** de l'ESP32 (ou la page web **Diagnostic**) lance un diagnostic qui mesure le **signal Wi-Fi**, la **perte**, la **latence** et la **gigue** vers la Recalbox, et l'affiche sur 4 pages de la dalle. Sur le Pi : action « diagnostic » du bouton GPIO 21, ou page **Diagnostic**. Voir le guide « La page Diagnostic ».

## 4 · Questions fréquentes

### Le bot dit « Nothing abnormal » mais j'ai un problème

Le log ne contenait peut-être pas le moment du problème. Capturez de nouveau **jusqu'à ce qu'il se produise**, et décrivez ce que vous voyez et quand dans votre post. Vérifiez aussi que vous avez envoyé `serial_log.txt` et non le rapport.

### Le bot dit « Pas de bannière de démarrage »

Votre capture a commencé après le démarrage. Cliquez **Redémarrer la carte** pendant la capture.

### Le bot garde-t-il mon log ?

Non : lu en mémoire puis oublié. Ne publiez jamais un mot de passe Wi-Fi ni un jeton ; le toolkit masque les mots de passe dans le zip, mais relisez avant d'envoyer.
