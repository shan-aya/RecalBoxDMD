# 42. 🆘 Demande de support depuis le toolkit

[🇬🇧 English](support-request.md) · **🇫🇷 Français** · [🇪🇸 Español](support-request.es.md)

> Un problème ? Depuis l'onglet **Diagnostic** du toolkit, cliquez sur **Demande de support** : le bot **crée votre post de support** sur ce serveur avec vos versions (firmware, toolkit, Recalbox) déjà jointes, puis vous envoie le lien en message privé. **Le post est public** ; le rapport complet (journaux) reste réservé à l'équipe.

## 1. Appairer le toolkit (une seule fois)

**1.** Sur Discord, tapez `/dmdlink` : le bot vous donne un **code d'appairage** (visible de vous seul).  
**2.** Toolkit → onglet **Diagnostic** → bloc **Discord** → collez le code.  
Gardez-le pour vous : `/dmdlink reset:True` en génère un nouveau si besoin.

## 2. Envoyer la demande

**1.** Toolkit → **Diagnostic** → **Demande de support**.  
**2.** Donnez un **titre** court (ex. « Écran noir après mise à jour ») et décrivez le problème : ce que vous faisiez, ce que vous attendiez, ce qui arrive.  
**3.** Cliquez **Envoyer** : cela vaut accord, le bot crée le post **sans rien redemander** et vous prévient en message privé. Le toolkit joint seul vos versions et, si vous l'avez capturé, votre journal série.  
Les adresses IP/MAC et mots de passe éventuels sont **retirés** du texte avant publication.

## 3. Votre post de support

• Il est créé dans **#support-fr** ou **#support-en** selon votre langue, avec des **étiquettes** automatiques (matériel ESP32 / Raspberry Pi, sujets cités).  
• Le message **épinglé 📌** rappelle vos versions détectées (firmware, toolkit, Recalbox) : l'équipe les retrouve d'un clic.  
• Le titre porte une pastille : **🔴** = on attend votre réponse, **🟢** = l'équipe a répondu. Elle change toute seule.  
• Un nouvel envoi sur **le même sujet** complète ce post au lieu d'en créer un autre (et remet l'épingle à jour).  
• Vous pouvez y répondre, ajouter une photo ou un fichier.

## 4. Une fois réglé

Tapez **`/solved`** dans le post : il passe en **Solved** et s'archive. Le rapport joint, réservé à l'équipe, est alors **effacé**. Le problème revient ? Répondez dans le post archivé ou demandez sa réouverture à l'équipe.

## Questions fréquentes

**Mon post est-il public ?**

Oui : tout le monde peut le lire et vous aider. Seuls le **rapport complet** et les journaux joints sont réservés à l'équipe, et conservés au plus **90 jours** (effacés dès le « Solved »).

**Le bouton dit « réservé à l'équipe » et aucun post n'apparaît**

Votre toolkit est trop ancien : les versions **245123 et antérieures** n'envoient qu'un rapport privé. Mettez-le à jour puis renvoyez la demande.

**« Code d'appairage invalide » ou rien ne se passe**

Retapez `/dmdlink` pour revoir votre code (ou `reset:True` pour en créer un nouveau), collez-le dans le bloc **Discord** de l'onglet Diagnostic, sans espace autour.

**Je préfère écrire à la main, sans toolkit**

Possible : créez un post dans #support-fr / #support-en en indiquant vos versions (firmware, toolkit, Recalbox) et joignez un log (fiche « Utiliser /diag »). Mais la demande depuis le toolkit est plus rapide pour l'équipe : tout est déjà joint.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
