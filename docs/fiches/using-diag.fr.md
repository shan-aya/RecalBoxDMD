# 41. 🩺 Utiliser /diag : faire analyser un log

[🇬🇧 English](using-diag.md) · **🇫🇷 Français** · [🇪🇸 Español](using-diag.es.md)

> Tapez `/diag` et joignez votre log série : le bot **l'analyse tout de suite** et classe ce qu'il trouve (🔴 grave, 🟠 à surveiller, 🟢 normal). Rien n'est **stocké** : le fichier est lu en mémoire puis oublié, et les adresses IP/MAC ne sont jamais recopiées.

## Faire une analyse

**1.** Capturez un log : toolkit → onglet **Diagnostic** → **USB (série)** → **Connecter**, puis **Redémarrer la carte** pour voir la version et la cause du dernier reset (ou un moniteur série à **115200 bauds**).  
**2.** Reproduisez le problème, puis bouton **TXT** → **Copier** et enregistrez en `.txt` (8 Mo maximum).  
**3.** Sur Discord : `/diag` + le fichier. Puis joignez le même fichier à votre post de support.

## Ce que /diag regarde

• **Version du firmware** comparée à la dernière publiée.  
• **Plantages** (Guru Meditation, watchdog…) avec le SHA ELF.  
• **Cause de chaque redémarrage** (brownout, watchdog, logiciel…).  
• **Mémoire** : minimum libre et plus gros bloc (seuils indicatifs).  
• **Wi-Fi** : motifs de déconnexion (mauvais mot de passe, réseau introuvable, signal perdu) et signal faible (≤ −78 dBm).  
• **Mise à jour OTA** : réponse HTTP du serveur.  
• **Carte SD** : messages d'absence ou d'illisibilité.

## Le diagnostic sur la dalle

![Le diagnostic sur la dalle](img/diag-log/fr/01_panel.png)

Sans PC : un **appui court sur le bouton BOOT** de l'ESP32 (ou la page web **Diagnostic**) lance un diagnostic qui mesure le **signal Wi-Fi**, la **perte**, la **latence** et la **gigue** vers la Recalbox, et l'affiche sur 4 pages de la dalle. Sur le Pi : action « diagnostic » du bouton GPIO 21 ou page **Diagnostic**.

## Questions fréquentes

**Le bot dit « Nothing abnormal » mais j'ai un problème**

Le log ne contenait peut-être pas le moment du problème. Capturez de nouveau **jusqu'à ce qu'il se produise**, et décrivez ce que vous voyez et quand dans votre post.

**Est-ce que le bot garde mon log ?**

Non : lu en mémoire puis oublié. Pensez tout de même à ne jamais publier de mot de passe Wi-Fi ni de jeton.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
