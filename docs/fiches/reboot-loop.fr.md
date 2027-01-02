# 41. 🔄 Le DMD redémarre en boucle ou tout seul

[🇬🇧 English](reboot-loop.md) · **🇫🇷 Français** · [🇪🇸 Español](reboot-loop.es.md)

> Un redémarrage a une **cause**, et le journal la dit : chute de tension (brownout), gel du firmware, ou redémarrage logiciel normal. Capturez un journal **depuis le démarrage**, puis lisez la cause avec le tableau ci-dessous ou avec `/diag`.

▶️ **Voir la vidéo** : <https://youtu.be/VLx3GX1Rp_M?t=117>

## 1 · Lire la cause

![Les causes de redémarrage](img/reboots-boucle/fr/01_causes.png)

Dans le journal, la ligne `rst:0x… (CAUSE)` donne la raison du dernier démarrage. Les causes que `/diag` reconnaît :

- 🔴 **BROWNOUT_RESET** (et **RTCWDT_BROWN_OUT_RESET**) : la tension d'alimentation a chuté. Alimentation 5 V solide (assez d'ampères), câbles courts et épais : voir le guide « Rien ne s'affiche ».
- 🔴 **TASK_WDT**, **INT_WDT**, **TG0WDT_SYS_RESET**, **TG1WDT_SYS_RESET**, **RTCWDT_RTC_RESET**, **RTCWDT_SYS_RESET** : le firmware s'est **figé** (watchdog). Joignez le journal **complet** à un post : il contient un **SHA ELF** que le développeur utilise pour retrouver la ligne fautive.
- 🔴 **PANIC_RESET** : crash (panic), puis redémarrage automatique. Même consigne.
- 🟠 **SW_CPU_RESET ×4 ou plus** dans le même journal : quelque chose relance le DMD en boucle. Et un **SW_CPU_RESET juste après un crash** est classé 🔴.
- 🟢 **POWERON_RESET** (mise sous tension, normal après un débranchement), **DEEPSLEEP_RESET**, et un **SW_CPU_RESET** ou **SW_RESET isolé** (enregistrement de réglages, mise à jour OTA, bouton) sont **normaux**.

## 2 · Capturer le journal depuis le démarrage

1. Toolkit → onglet **Diagnostic** → **Source : USB (série)** → choisissez le **port** → **Connecter** (115200 bauds). La carte n'est **pas** redémarrée par la connexion.
2. Cliquez **Redémarrer la carte** : la capture montre la bannière de démarrage (version du firmware et cause du reset). Avec un autre moniteur série, l'ouverture du port redémarre souvent le DMD toute seule.
3. Reproduisez le problème (laissez tourner jusqu'au prochain redémarrage), puis **Exporter (.zip)**.
4. Dans le zip, **`serial_log.txt`** est le journal complet : envoyez-le avec `/diag` (guide « Utiliser /diag »).

> Pour un DMD qui **redémarre en boucle**, laissez la capture tourner assez longtemps pour contenir plusieurs redémarrages : `/diag` compte les causes.

## 3 · Les autres coupables

- **Mémoire basse** (grosse playlist, beaucoup de widgets actifs) : `/diag` signale « Marge faible » ou « Critique ». Réduisez le nombre de widgets ou de GIF très lourds, ou relancez le DMD.
- **Bouton GPIO 21** : des actions réglées sans bouton branché peuvent donner des **appuis fantômes** (guide « Bouton physique »).
- **Carte microSD** défaillante : réinsérez-la, essayez une autre (guide « Rien ne s'affiche »).
- **Alimentation USB d'un PC** : sur certains ports, le DMD à **pleine luminosité** gèle ou perd son Wi-Fi alors qu'il fonctionne bien à luminosité réduite.

## 4 · Un seul redémarrage après un réglage ?

Ce n'est pas grave : enregistrer certains réglages, une mise à jour OTA ou le bouton redémarrent le DMD volontairement (**SW_CPU_RESET** isolé).
