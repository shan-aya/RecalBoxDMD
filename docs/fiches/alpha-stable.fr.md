# 🧪 Canal stable ou alpha : lequel utiliser ?

[🇬🇧 English](alpha-stable.md) · **🇫🇷 Français** · [🇪🇸 Español](alpha-stable.es.md)

> Le projet publie sur **deux canaux** : **stable** (pour tout le monde) et **alpha** (pour les testeurs, avec les nouveautés en avance et les versions Recalbox alpha). Les utilisateurs de la stable ne doivent **pas** installer l'alpha.

## Deux canaux

![Deux canaux](img/canaux-alpha/fr/01_canaux.png)

• **Stable** : versions testées, proposées par défaut. C'est le bon choix si vous n'êtes pas sûr.  
• **Alpha** : nouveautés en avance, pour les **testeurs** qui veulent aider. Le titre du DMD affiche `ALPHA` (en rouge) ou `STABLE` avec le numéro de version. Une alpha peut contenir des bugs.  
Les alertes de mise à jour du toolkit et de la page web suivent **le canal de votre DMD**.

## Changer de canal

Page web du DMD → **Réglages** → section **Canal** : choisir un canal **télécharge et installe** le firmware (et, sur un Pi, le démon) de ce canal. Le toolkit lit le canal du DMD, vous prévient en cas d'écart et télécharge le toolkit correspondant. **Pour revenir à la stable**, repassez par la même section. Gardez le DMD **alimenté** pendant l'opération.

## Devenir testeur sur le Discord

Dans le salon d'accueil, le bouton **Tester** (ou la commande `/alpha`) donne le rôle **Tester** : il ouvre le **forum privé de support alpha** et le **plan de test**. Choisissez des tests dans **#alpha-tests**, signalez le résultat avec **`/alphatest`** (avancement : `/alphaprogress`). Précisez toujours vos versions (Recalbox, firmware, toolkit).

## Questions fréquentes

**Puis-je mettre l'alpha sur un DMD que j'utilise au quotidien ?**

C'est possible mais déconseillé : une alpha peut avoir des bugs. Si vous n'êtes pas testeur, restez sur la **stable**.

**La mise à jour Wi-Fi du toolkit (Mode 14) est grisée**

Le Mode 14 est coupé quand le canal du toolkit et celui du DMD **diffèrent**. Mettez-les sur le même canal (Paramètres du toolkit) ou changez le canal du DMD depuis sa page web.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
