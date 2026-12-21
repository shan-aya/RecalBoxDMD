# 16. 🎨 Thèmes : envoyer, mettre à jour, supprimer

[🇬🇧 English](themes-page.md) · **🇫🇷 Français** · [🇪🇸 Español](themes-page.es.md)

> La page **Thèmes** du toolkit montre où en est chaque thème de votre Recalbox et vous laisse l'**envoyer** au DMD, le **mettre à jour** ou le **supprimer**, sans ligne de commande. Elle remplace les anciens Modes 12 et 13.

> ℹ️ Les captures de ce guide sont faites **sans carte SD** : les noms de thèmes (« es-theme-exemple-… ») et les tailles sont des **exemples** pour montrer chaque cas. Chez vous, vous verrez vos vrais thèmes.

<a name="ch1"></a>

## 1 · Avant de commencer

- **Toolkit à jour.**
- **Recalbox allumée** sur le même réseau : la page y lit vos thèmes installés.
- **DMD ESP32** : la **carte SD du DMD dans le PC**. **Raspberry Pi** : le Pi allumé et en Wi-Fi (les thèmes partent sans carte).
- Choisissez votre DMD avec **Cible** en haut à droite (repère 1) : « DMD ESP32 (carte microSD) » ou « Raspberry Pi ».
- La page n'a **pas de bouton Démarrer** : elle se remplit **toute seule** à l'ouverture, au changement de cible et quand vous revenez sur l'onglet.

> L'onglet **Personnalisation** de la version stable ne contient que la page **Thèmes**. La version alpha y ajoute d'autres pages (voir « Les canaux stable et alpha »).

<a name="ch2"></a>

## 2 · Ouvrir la page

![La page Thèmes (thèmes d'exemple)](img/themes/fr/themes_page.png)

Toolkit → **Personnalisation** → **Thèmes**.

1. **Cible** : carte SD du DMD ESP32 ou Raspberry Pi. La pastille est orange pour l'ESP32, verte pour le Pi.
2. **Recalbox** : l'adresse de la Recalbox lue (changez-la dans la liste si besoin), et le bouton **Recherche de la Recalbox et du hub…** qui la cherche sur le réseau. Une fois trouvée, une pastille indique son adresse.
3. Les **boutons d'action** (section 4).
4. La **liste** de vos thèmes : nom, **état** et **détail**. Les lignes sont triées : mises à jour d'abord, puis « à envoyer », puis le reste.
5. La **barre de progression** et la **barre d'état** tout en bas.

Sur l'image, deux lignes sont sélectionnées (bleu foncé) : un clic sélectionne un thème, **Ctrl** ou **Maj** en sélectionne plusieurs.

<a name="ch3"></a>

## 3 · Comprendre les états

La couleur de la ligne résume l'état :

- 🟢 **Sur le DMD et la Recalbox** : tout est bon. Le détail donne la version et la place prise.
- 🔵 **À envoyer** : installé sur la Recalbox, pas encore sur le DMD. Le détail dit comment il sera préparé :
  - **téléchargement rapide** : les logos sont déjà prêts sur GitHub ;
  - **conversion sur votre PC (≈ 30 s)** : le toolkit les fabrique ;
  - **thème par défaut (GitHub)** : le thème par défaut de Recalbox, téléchargé.
- 🟠 **Mise à jour disponible** : la copie du DMD est plus ancienne (même détail : téléchargement ou conversion).
- 🟤 **À mettre à jour sur la Recalbox** : c'est la **Recalbox elle-même** qui a une version plus ancienne que la dernière publiée. Le détail dit « v1.0 → v1.1 : via le gestionnaire de thèmes de la Recalbox » : mettez-le à jour dans la Recalbox d'abord. Ces thèmes ne sont **pas** touchés par « Mettre à jour les périmés ».
- 🟣 **Sur le DMD seulement** : le thème n'est installé sur aucune de vos Recalbox ; vous pouvez le **supprimer** pour libérer de la place (la taille est indiquée).
- 🔵 **Sur le DMD · autre Recalbox** : il est installé sur une autre Recalbox de votre liste que celle sélectionnée.
- **Pas de logos** : ce thème n'a aucun logo de système exploitable (rien à envoyer).
- **Erreur** : la lecture ou la conversion a échoué.
- **Cible absente** : carte SD non détectée ou Pi injoignable.

![Sans carte SD : message et boutons grisés](img/themes/fr/themes_cible_absente.png)

Quand la cible manque, un bandeau rose l'explique (ici : « Aucune carte SD du DMD ESP32 détectée : insérez-la dans le PC, puis cliquez sur Actualiser ») et les boutons d'envoi sont **grisés** : l'état sur le DMD est alors inconnu. Pour un Pi, le message est « Le Raspberry Pi ne répond pas (…). Vérifiez qu'il est allumé et en Wi-Fi, puis cliquez sur Actualiser ».

<a name="ch4"></a>

## 4 · Les boutons

- **Mettre à jour les périmés (n)** : met à jour d'un coup tous les thèmes en 🟠 ; **n** est leur nombre (ici 1).
- **Envoyer la sélection au DMD** : sélectionnez un ou plusieurs thèmes, puis ce bouton. Sur carte SD, **éjectez la carte avant de la retirer**.
- **Actualiser** : relit la Recalbox et la cible. À utiliser après avoir inséré la carte ou allumé le Pi.
- **Aperçu** : une **planche de contrôle** des logos du thème choisi.
- **Supprimer du DMD** : après confirmation, qui liste les thèmes, la **place libérée** et des avertissements :
  - si le thème est encore sur la Recalbox, vous pourrez le renvoyer plus tard ;
  - s'il n'est **plus** installé sur la Recalbox, la suppression est **définitive** ;
  - si le thème par défaut de Recalbox fait partie de la sélection, le DMD retombe sur ses images par défaut ;
  - si une Recalbox de votre liste ne répond pas, le message vous demande de vérifier avant de supprimer.
- **Détails techniques ▸** : affiche des colonnes en plus : **Hub** (catalogue officiel en ligne), **Recalbox**, **SD**, et **Langues | zones**.

Le thème **par défaut** de Recalbox peut afficher un bandeau d'avertissement quand il a été mis à jour (nouveaux logos et nouveaux systèmes) : cliquez **Mettre à jour les périmés** pour le retélécharger.

<a name="ch5"></a>

## 5 · Langue et région : rien à choisir

Toutes les variantes sont installées sur le DMD. Il prend celles des réglages de votre Recalbox et suit si vous les changez. Recalbox 10 et 11 ont chacune leur jeu de logos : le toolkit choisit le bon d'après le **profil** de la Recalbox (voir « Réglages du toolkit »).

<a name="ch6"></a>

## 6 · Ça ne marche pas ?

### Tous mes thèmes passent en « Mise à jour disponible »

C'est normal après une nouvelle version du paquet de logos : cliquez **Mettre à jour les périmés** une fois.

### La liste est vide

Regardez le bandeau rose : carte SD absente ou Pi injoignable (**Actualiser** après correction). Vérifiez aussi que la **Recalbox** est allumée : sans elle, la page ne trouve pas vos thèmes installés (le bouton **Recherche de la Recalbox et du hub…** la cherche).

### Le DMD n'affiche pas les logos de mon thème

Regardez l'état : **À envoyer** → envoyez-le. **Cible absente** → branchez la carte (ou allumez le Pi) puis **Actualiser**. Le DMD n'affiche que le thème **actif dans Recalbox**.

### Un thème est « À mettre à jour sur la Recalbox »

Ce n'est pas le DMD qui est en retard : mettez le thème à jour avec le gestionnaire de thèmes de la Recalbox, puis **Actualiser**.

### Ma carte SD est pleine

Supprimez d'abord les thèmes 🟣 (**Sur le DMD seulement**).

### Un message parle de dépendances manquantes (resvg-py)

La conversion de logos a besoin du module **resvg-py** (le message donne la commande à lancer) : `pip install resvg-py numpy pillow`.
