# 37. 🐢 La page web du DMD est lente ou ne charge pas

[🇬🇧 English](slow-web-config.md) · **🇫🇷 Français** · [🇪🇸 Español](slow-web-config.es.md)

> Le DMD n'est pas un serveur web : il dessine, parle à la Recalbox et sert vos pages **avec les mêmes ressources**. Qu'une page soit lente de temps en temps est **normal**. Le bon réflexe : **ne rien marteler**.

## Les bons réflexes

![Les bons réflexes](img/webconfig-lent/fr/01_page.png)

• **Ne rechargez pas en rafale** : chaque tentative est une nouvelle requête qui entre en concurrence avec ce que fait déjà le DMD.  
• **Un seul onglet, un seul appareil** à la fois sur la page.  
• **Attendez l'erreur de votre navigateur** (délai dépassé, page inaccessible) avant de retenter ; **une** nouvelle tentative suffit en général.  
• Si ça ne charge toujours pas : **redémarrez le DMD** (coupez et rétablissez l'alimentation).

## Pour les gros volumes

La page web convient à quelques réglages et quelques GIF. Pour beaucoup de fichiers, de gros dossiers ou des playlists lourdes, utilisez le **toolkit PC** : il est conçu pour ça, avec reprise et barre de progression.

## Et si c'est le réseau ?

Vérifiez le signal Wi-Fi avec le **diagnostic** (appui court sur BOOT, ou page **Diagnostic**) : un signal faible ou des coupures ralentissent tout. Voir la fiche Wi-Fi. Une brève coupure se rattrape toute seule.

## Questions fréquentes

**Mes réglages ne se sauvegardent pas**

Le DMD n'écrit que si la sauvegarde sur la carte est vérifiée, et refuse des champs Wi-Fi ou playlist vides. Si ça échoue, **réinsérez la carte microSD** (une carte limite empêche l'écriture) et réessayez une fois.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
