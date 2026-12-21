# 37. 🐢 La page web du DMD est lente ou ne charge pas

[🇬🇧 English](slow-web-config.md) · **🇫🇷 Français** · [🇪🇸 Español](slow-web-config.es.md)

> Le DMD n'est pas un serveur web : il dessine, parle à la Recalbox et sert vos pages **avec les mêmes ressources**. Qu'une page soit lente de temps en temps est **normal**. Le bon réflexe : **ne rien marteler**.

## 1 · Les bons réflexes

![La page web](img/webconfig-lent/fr/01_page.png)

- **Ne rechargez pas en rafale** : chaque tentative est une nouvelle requête qui entre en concurrence avec ce que fait déjà le DMD.
- **Un seul onglet, un seul appareil** à la fois sur la page. Le serveur du DMD ne gère qu'**une connexion à la fois** : c'est aussi la raison pour laquelle le toolkit ne lance qu'**une seule mesure** à la fois (onglet Diagnostic) ; fermez-la avant d'ouvrir la page web.
- **Attendez l'erreur de votre navigateur** (délai dépassé, page inaccessible) avant de retenter ; **une** nouvelle tentative suffit en général.
- Si ça ne charge toujours pas : **redémarrez le DMD** (coupez et rétablissez l'alimentation).

## 2 · Pour les gros volumes

La page web convient à quelques réglages et quelques GIF. Pour beaucoup de fichiers, de gros dossiers ou des playlists lourdes, utilisez le **toolkit PC** : il est conçu pour ça, avec reprise et barre de progression.

## 3 · Et si c'est le réseau ?

Vérifiez le signal Wi-Fi avec le **diagnostic** (appui court sur BOOT, ou page **Diagnostic**) : un signal faible ou des coupures ralentissent tout (guide « Wi-Fi »). Une brève coupure se rattrape toute seule. Si le signal est bon mais que la page charge mal, voir le guide « Réglages de la box ».

## 4 · Mes réglages ne se sauvegardent pas

Le DMD **refuse** d'enregistrer dans deux cas :

- **Page mal chargée** : si les champs **Wi-Fi** ou **playlist** arrivent vides alors qu'une valeur est configurée, il répond « la page n'a pas chargé la configuration (champs vides) – rien enregistré, rechargez la page ». C'est une protection : une page lente ou interrompue pourrait sinon **effacer votre Wi-Fi**. **Rechargez la page, attendez qu'elle soit complète**, puis enregistrez.
- **Fond « Widgets seuls » sans aucun widget actif** : activez au moins un widget (l'horloge compte) ou choisissez le fond « Playlist de GIFs ».

Si l'enregistrement échoue pour une autre raison, **réinsérez la carte microSD** et réessayez **une** fois (voir « Rien ne s'affiche »).