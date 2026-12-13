# 31. 📄 config.ini : les réglages sur la carte SD

[🇬🇧 English](config-ini.md) · **🇫🇷 Français** · [🇪🇸 Español](config-ini.es.md)

> Tous les réglages du DMD sont dans un fichier texte, **`config.ini`**, à la racine de la carte microSD. Il est lisible et commenté (firmware 4.31 et plus).

## Le modifier à la main

Éteignez le DMD, mettez la carte dans le PC, ouvrez `config.ini` avec le Bloc-notes, puis remettez la carte et allumez.  
• Une ligne qui commence par `#` est un commentaire.  
• `1` = activé, `0` = désactivé.  
• N'utilisez ni `#` ni `;` dans une valeur, mot de passe Wi-Fi compris : la suite serait ignorée.

## La page web réécrit le fichier

À chaque sauvegarde depuis la page web, le fichier est **réécrit** : les valeurs sont conservées, mais vos commentaires sont remplacés et les lignes que la page ne connaît pas sont supprimées.

## Questions fréquentes

**Puis-je partager mon config.ini ?**

Pas tel quel : il contient vos identifiants Wi-Fi. Effacez-les avant de l'envoyer.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
