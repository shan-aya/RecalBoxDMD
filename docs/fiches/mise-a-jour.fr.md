# 29. ⬆️ Mettre à jour le firmware du DMD (sans câble)

[🇬🇧 English](mise-a-jour.md) · **🇫🇷 Français** · [🇪🇸 Español](mise-a-jour.es.md)

> Le câble USB ne sert qu'au **premier** flash (et en dernier recours). Ensuite, le DMD se met à jour **tout seul par Wi-Fi** : il télécharge lui-même la nouvelle version depuis GitHub. Vous pouvez le lancer depuis la **page web du DMD** ou depuis le **toolkit PC**. Dans tous les cas : **ne coupez jamais l'alimentation** pendant l'opération.

▶️ **Voir la vidéo** : <https://youtu.be/VBJUvlz94pY?t=46>

*Captures faites avec le toolkit **253130 (stable)** et un DMD ESP32 réel en firmware stable 4.45.*

## 1 · Ce que fait la mise à jour

1. Le DMD interroge GitHub et trouve la dernière version **de son canal** (stable ou alpha).
2. Il la **télécharge**, puis vérifie sa **taille** et son **empreinte SHA-256**.
3. Il l'installe dans un **second emplacement** de sa mémoire et redémarre dessus.
4. **Si la nouvelle version ne démarre pas, il revient tout seul à l'ancienne.**

Vos réglages et le contenu de la carte microSD sont conservés. La mise à jour dure environ **2 minutes** : l'**écran s'éteint un moment** et le DMD **redémarre plusieurs fois**. C'est normal.

## 2 · Depuis la page web du DMD

Page web du DMD → **Réglages**. Sous le titre, la ligne « **Firmware vX.XX** » donne la version installée. Quand une version plus récente est disponible **dans votre canal**, un bloc « **⬆ Nouvelle version disponible** » apparaît avec **Mettre à jour maintenant (Wi-Fi)**. Pendant la mise à jour, la page affiche « ÉCRAN DU DMD ÉTEINT – NE PAS DÉBRANCHER », puis « Mis à jour en vX » et se recharge. Si elle échoue, la page affiche « Échec de la mise à jour » et **le DMD garde son ancien firmware**. Sans réponse du DMD **après 6 minutes**, la page vous demande de vérifier l'alimentation et le Wi-Fi.

Le bloc **Canal du firmware**, sur la même page, permet de passer de la **stable** à l'**alpha** et inversement (le DMD télécharge alors le firmware de l'autre canal, ce qui peut être une version **plus ancienne**). Tout est détaillé dans le guide « Page Réglages ».

![Le bloc Canal du firmware](img/reglages-dmd/fr/reglages_bloc_canal.png)

## 3 · Depuis le toolkit : le Mode 14 (ESP32)

Dans le toolkit : onglet **Avancé** → carte **14 · Firmware du DMD (Wi-Fi)**. La page décrit l'outil et sa marche à suivre :

![Le Mode 14 dans le toolkit](img/mise-a-jour/fr/mise-a-jour_mode14_page.png)

1. Le DMD doit être **allumé** et sur le **même réseau** que le PC.
2. Cliquez sur le gros bouton vert : la fenêtre **cherche le DMD** sur le réseau et **compare sa version à la dernière publiée**.
3. Si une nouvelle version existe, **Mettre à jour maintenant** devient actif (environ 2 minutes, écran éteint un moment).

Le Mode 14 est une **action autonome** : aucun dossier de ROMs, aucun pipeline. Il ne concerne que l'**ESP32** (avec la cible Raspberry Pi, la carte disparaît de l'accueil et l'aide du toolkit le dit grisé).

### Ce que la fenêtre peut vous répondre

Voici le résultat réel obtenu avec un DMD déjà à jour : le bouton **Mettre à jour maintenant** reste **grisé**.

![Résultat du Mode 14 : DMD à jour](img/mise-a-jour/fr/mise-a-jour_mode14_resultat.png)

| Message | Ce que cela veut dire | Que faire |
|---|---|---|
| « Recherche du DMD sur le réseau et de la dernière version publiée… » | Vérification en cours. | Patienter. |
| « DMD introuvable sur le réseau. » | Le toolkit ne trouve pas le DMD. | Vérifier qu'il est allumé et sur le même réseau, puis relancer. Au besoin, saisir son adresse dans **Paramètres → Adresse du DMD**. |
| « DMD … trouvé (firmware …), mais la dernière version publiée est introuvable (PC hors ligne ?) » | Le PC n'accède pas à GitHub. | Vérifier la connexion Internet **du PC**. |
| « Aucune version plus récente n'est publiée (dernière : …) : rien à faire. » | Le DMD est à jour. | Rien. |
| « La version … est publiée. La mise à jour dure environ 2 minutes… » | Une mise à jour est disponible. | **Mettre à jour maintenant**. |
| « Le canal de ce DMD (stable / alpha) diffère de celui de cette boîte à outils : la mise à jour par Wi-Fi est désactivée. » | Un toolkit **stable** face à un DMD **alpha** (ou l'inverse). | Utiliser le toolkit **du canal du DMD**, ou changer de canal depuis la page Réglages du DMD. |
| « Cette version ne peut pas se mettre à jour par Wi-Fi (sa mémoire n'a pas d'emplacement de mise à jour) » | Firmware **2.43 ou antérieur**. | **Une seule** réinstallation par USB avec le **Web Installer** (bouton **Ouvrir le Web Installer**) ; ensuite, plus de câble. |
| « Le DMD … n'a pas accepté la demande » | Il ne répond pas, ou son firmware est trop ancien. | Vérifier son alimentation et son Wi-Fi, puis relancer. |

### Pendant la mise à jour

La fenêtre affiche « Mise à jour en cours… » avec le temps écoulé, et une alerte **« ÉCRAN DU DMD ÉTEINT — NE PAS DÉBRANCHER »**. À la fin, elle annonce « Mise à jour terminée : le DMD est maintenant en firmware … ». Si elle ne reçoit plus de réponse **après 6 minutes**, elle vous demande de vérifier l'alimentation et le Wi-Fi. En cas d'échec : « Le DMD a gardé son ancien firmware ».

## 4 · Raspberry Pi

Le Mode 14 est **grisé** avec la cible Raspberry Pi. Pour un Pi :

- **Page web** → **Réglages** : l'ancienne version de ce guide indiquait le même bloc « Nouvelle version disponible » que pour l'ESP32 (environ 1 minute) ; **je ne l'ai pas revérifié sur un Pi**.
- **Mode 17 du toolkit** (« Installer sur le Pi ») : installe ou met à jour le logiciel du DMD sur un Pi **déjà démarré**, en SSH, et copie le contenu de la carte du DMD. La configuration du Pi n'est jamais écrasée.

## 5 · Après la mise à jour

- Vos réglages et la carte microSD sont conservés.
- Si la page web ou le toolkit annonce de **nouveaux scripts Recalbox**, relancez le **Mode 9** de l'onglet Avancé (ou le Mode 1), puis **redémarrez la Recalbox** : les scripts ne sont pris en compte qu'au démarrage.
- Un **badge ⚠** près de la pastille de cible du toolkit signale un firmware, des scripts ou un toolkit en retard ; un clic en donne le détail et la solution.

## 6 · Ça ne marche pas ?

### La mise à jour échoue
Vérifiez le **Wi-Fi du DMD** et son **accès à Internet** (c'est lui qui télécharge). Le DMD **garde son ancien firmware** : il n'y a rien à réparer. Réessayez ; en dernier recours, reflashez en **USB** avec le Web Installer.

### Le Mode 14 est grisé, ou parle de canal
Votre toolkit et votre DMD ne sont pas dans le même canal (stable/alpha), ou la cible est Raspberry Pi. Prenez le toolkit du canal du DMD (guide « Les canaux stable et alpha »).

### Le DMD ne répond plus après la mise à jour
Attendez **6 minutes** sans rien débrancher : il redémarre plusieurs fois. Au-delà, vérifiez l'alimentation et le Wi-Fi.

### En mode Recalbox natif, la mise à jour échoue (firmware 3.84 ou plus ancien)
Décochez le mode natif dans la page Réglages, mettez à jour, puis recochez-le. En dernier recours, reflashez en USB.

→ Pour aller plus loin : guides « Page Réglages », « Les canaux stable et alpha », « L'onglet Avancé », « Tout envoyer par Wi-Fi ».
