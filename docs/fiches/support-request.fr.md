# 45. 🆘 Demande de support depuis le toolkit

[🇬🇧 English](support-request.md) · **🇫🇷 Français** · [🇪🇸 Español](support-request.es.md)

> Depuis l'onglet **Diagnostic** du toolkit, **Demande de support** fait créer votre post de support par le bot, avec vos versions (firmware, toolkit, Recalbox) déjà jointes. Il vous envoie le lien en message privé. **Le post est public** ; le rapport complet (journaux) reste réservé à l'équipe.

▶️ **Voir la vidéo** : <https://youtu.be/VLx3GX1Rp_M?t=138>

## 1 · Appairer le toolkit (une seule fois)

![Le bloc Discord et le bouton Demande de support, en bas de l'onglet Diagnostic](img/demande-support/fr/diag_toolkit.png)

1. Sur Discord, tapez `/dmdlink` : le bot vous donne un **code d'appairage** (visible de vous seul).
2. Toolkit → onglet **Diagnostic** → bloc **Discord** (barre du bas) → collez le code dans **Code d'appairage**. Rien ne part sans votre clic.

Gardez-le pour vous : `/dmdlink reset:True` en génère un nouveau si besoin.

## 2 · Envoyer la demande

1. Toolkit → **Diagnostic** → **Demande de support**.
2. Dans la fenêtre qui s'ouvre, donnez un **titre** (de **8 à 90 caractères**, un compteur s'affiche ; le bouton reste bloqué en dessous de 8) et une **description** de **900 caractères au plus** : ce que vous faisiez, ce qui s'est passé, ce que vous attendiez, depuis quand. N'écrivez aucun mot de passe.
3. La fenêtre rappelle que le post sera **public** (titre, description et versions) et montre en direct **ce qui sera envoyé**, avec les adresses IP, les adresses MAC et le nom du Wi-Fi **retirés**. La pièce jointe est **diagnostic.zip** (rapport + journal série) avec sa taille.
4. **Envoyer** (ou **Annuler**) : le bot crée le post et vous prévient en message privé. Si l'envoi échoue, votre texte est **conservé** dans la fenêtre.

Deux envois doivent être séparés d'au moins **30 secondes**.

> La ligne **« Non détecté : … »** vous dit ce que le toolkit n'a pas pu lire (adresse du DMD vide, DMD injoignable, **Recalbox injoignable : sa version n'est pas lue**). Allumez la Recalbox avant d'envoyer : l'équipe a besoin de sa version.

Les adresses IP, MAC et mots de passe éventuels sont **retirés** du texte avant publication.

## 3 · Votre post de support

- Créé dans **#support-fr** ou **#support-en** selon votre langue, avec des **étiquettes** automatiques (matériel, sujets cités).
- Le message **épinglé 📌** rappelle vos versions détectées.
- Le titre porte une pastille : **🔴** = on attend votre réponse, **🟢** = l'équipe a répondu. Elle change toute seule.
- Un nouvel envoi sur **le même sujet** complète ce post au lieu d'en créer un autre.
- Vous pouvez y répondre, ajouter une photo ou un fichier.

## 4 · Une fois réglé

Tapez **`/solved`** dans le post : il passe en **Solved** et s'archive. Le rapport joint, réservé à l'équipe, est alors **effacé**. Le problème revient ? Répondez dans le post archivé ou demandez sa réouverture.

## 5 · Ça ne marche pas ?

### Mon post est-il public ?

Oui : tout le monde peut le lire et vous aider. Seuls le **rapport complet** et les journaux joints sont réservés à l'équipe, et conservés au plus **90 jours** (effacés dès le « Solved »).

### Le toolkit dit qu'il est « trop ancien pour l'envoi »

Mettez le toolkit à jour (guide « Les canaux stable et alpha » pour le bon canal), puis renvoyez la demande.

### « Code d'appairage invalide »

Le message est « Code d'appairage invalide ». Retapez `/dmdlink` pour revoir votre code (ou `reset:True` pour en créer un nouveau), collez-le dans le bloc **Discord** de l'onglet Diagnostic, sans espace autour.

### Je préfère écrire à la main

Créez un post dans #support-fr ou #support-en avec vos versions et un log (guide « Utiliser /diag »). La demande depuis le toolkit reste plus rapide pour l'équipe.