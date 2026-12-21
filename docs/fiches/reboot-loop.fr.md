# 41. 🔄 Le DMD redémarre en boucle ou tout seul

[🇬🇧 English](reboot-loop.md) · **🇫🇷 Français** · [🇪🇸 Español](reboot-loop.es.md)

> Un redémarrage a une **cause**, et le log la dit : brownout (alimentation), gel du firmware, ou redémarrage logiciel normal. Capturez un log **depuis le démarrage**, puis lisez la cause avec le tableau ci-dessous ou avec `/diag`.

## Lire la cause

![Lire la cause](img/reboots-boucle/fr/01_causes.png)

Dans le log, la ligne `rst:0x… (CAUSE)` donne la raison du dernier démarrage :  
🔴 **BROWNOUT** : la tension a chuté → alimentation, voir la fiche « Rien ne s'affiche ».  
🔴 **TASK_WDT / INT_WDT / PANIC** : le firmware s'est figé ou a planté → joignez le **log complet** à un post (il contient un **SHA ELF** que le développeur utilise pour retrouver la ligne fautive).  
🟠 **SW_CPU_RESET ×4 ou plus** : quelque chose le relance en boucle.  
🟢 **POWERON_RESET** et un **SW_CPU_RESET isolé** (enregistrement de réglages, mise à jour OTA, bouton) sont **normaux**.

## Capturer le log depuis le démarrage

Toolkit → onglet **Diagnostic** → **USB (série)** → **Connecter** (115200 bauds), puis **Redémarrer la carte** : la capture montre alors la bannière de démarrage (version du firmware et cause du reset). Avec un autre moniteur série, l'ouverture du port redémarre souvent le DMD toute seule. Reproduisez le problème, arrêtez, enregistrez le `.txt` (bouton **TXT** → **Copier**), puis `/diag` (fiche « Utiliser /diag »).

## Les autres coupables

• **Mémoire basse** (grosse playlist, beaucoup de widgets actifs) : `/diag` signale « Marge faible » ou « Critique ». Réduisez le nombre de widgets ou de GIF très lourds.  
• **Bouton GPIO 21** : des actions réglées sans bouton branché peuvent donner des **appuis fantômes** (voir la fiche Bouton).  
• **Carte microSD** défaillante : réinsérez-la, essayez une autre.

## Questions fréquentes

**Un seul redémarrage après un réglage, est-ce grave ?**

Non : enregistrer certains réglages, une mise à jour OTA ou le bouton redémarrent le DMD volontairement.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
