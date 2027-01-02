# 32. ⚙️ Toolkit : l'onglet Paramètres

[🇬🇧 English](reglages-toolkit.md) · **🇫🇷 Français** · [🇪🇸 Español](reglages-toolkit.es.md)

> L'onglet **Paramètres** du toolkit PC regroupe cinq réglages qui se font **une fois pour toutes** : la langue, l'apparence, la version de votre Recalbox, le seuil des systèmes « lents » et l'adresse du DMD. Ce guide les passe en revue, puis dit où regarder quand quelque chose ne va pas (onglets **Logs** et **Aide**). Les réglages du **DMD lui-même** se font dans sa page web (voir le guide « Page Réglages »).

▶️ **Voir la vidéo** : <https://youtu.be/VBJUvlz94pY?t=89>

*Captures faites avec le toolkit **253130 (stable)**.*

## 1 · L'onglet Paramètres

![L'onglet Paramètres](img/reglages-toolkit/fr/reglages_toolkit.png)

Vos choix sont **mémorisés** dans un fichier de préférences : à côté de l'application si elle peut y écrire (version portable), sinon dans le dossier `%APPDATA%\RecalBoxDMD`. Ils sont donc retrouvés à chaque lancement.

### Langue

**Français, English ou Español.** Le changement est **immédiat** : les noms d'onglets, les boutons, les textes et le lien café/Discord passent dans la nouvelle langue sans redémarrer. L'onglet **Aide** suit aussi cette langue. Les rapports de diagnostic et certains fichiers que l'outil écrit pour vous restent dans leur langue d'origine.

### Thème

Le thème est l'**apparence de la fenêtre** : couleurs et image de fond. Le choix **Aléatoire** (par défaut) en tire un au hasard, ce qui explique que le décor change d'un lancement à l'autre. Les autres choix portent le nom d'une console : `atari2600`, `default`, `dreamcast`, `gameboy`, `megadrive`, `n64`, `neogeo`, `playstation` et `snes`. Le changement s'applique tout de suite à toutes les pages. Un thème ne change que l'aspect : aucun outil ne fonctionne différemment.

### Version Recalbox (scrape marquee/logo)

C'est le **profil de lecture de vos logos**. Les versions de Recalbox ne rangent pas la marquee au même endroit : le toolkit doit savoir où chercher dans le `gamelist.xml` et dans les dossiers de médias. Trois profils :

| Profil | Balise lue dans le gamelist | Dossier d'images | À utiliser avec |
|---|---|---|---|
| **11.x-10.1** | `logo` | `media/wheels/` (PNG) | Recalbox 11 et Recalbox 10.1 |
| **9.x** | `thumbnail` | `media/thumbnails/` (PNG, GIF) | Recalbox 9 (à scraper dans le champ « vignette ») |
| **legacy** | `image` | `media/images/` (PNG, GIF) | anciennes versions |

Ce réglage est **le même** que la question « Version Recalbox » des modes 1, 3, 8 et 18 : le modifier ici le modifie partout. Si vous hésitez sur ce qu'il faut cocher dans le scraper de votre Recalbox, le bouton **Comment scraper ?** de ces modes l'explique avec des captures.

### Seuil flag L (systèmes lents)

Quand le toolkit fabrique l'index des systèmes (`systems_cache.dat`), il marque d'un **flag L** (« lent ») une partie d'un système dès qu'elle contient **plus de fichiers convertis** que ce nombre (le décompte se fait **par tranche alphabétique** des jeux du système, pas sur le système entier). Le DMD affiche alors une **image d'attente** pendant que la vraie image se charge. Valeur par défaut **800**, réglable de **100 à 50 000** par pas de 100.

- **Augmentez-le** si votre carte microSD est rapide : moins de systèmes seront marqués lents.
- **Réduisez-le** si elle est lente.

La valeur est enregistrée quand vous validez (Entrée) ou quittez le champ. Elle est prise en compte la **prochaine fois que vous reconstruisez** l'index (modes 1 et 7), pas sur une carte déjà préparée.

### Adresse du DMD (IP ou nom)

Le toolkit cherche tout seul votre DMD sur le réseau. Ce champ est **à renseigner seulement s'il ne le trouve pas** (réseau particulier, plusieurs DMD, nom qui ne se résout pas). **Laissez vide pour la détection automatique.** Une adresse saisie ici est **prioritaire** sur la détection. Le toolkit retire pour vous un éventuel `http://` au début et les `/` à la fin. Elle sert aux outils qui parlent au DMD par le réseau : diagnostic, mise à jour du firmware, animations de démarrage, envoi de l'image de secours, onglets Playlist et Personnalisation avec un Raspberry Pi…

⚠️ Une adresse **fixe** saisie ici devient fausse si le DMD change d'adresse (DHCP). Si le toolkit « ne trouve plus » un DMD qui marche, **videz ce champ** pour rendre la main à la détection.

## 2 · Où regarder quand quelque chose ne va pas

### L'onglet Logs

Tout ce que le toolkit écrit pendant son travail s'y trouve. Le filtre **Niveau** affiche **Tout**, **Alertes + Erreurs** ou **Erreurs** seulement. C'est le premier endroit à regarder en cas de problème, et ce qu'il faut copier pour signaler un souci. Les boutons **Copier** et **Exporter** servent à le sortir, **↑ Début** et **↓ Fin** à naviguer dans un long journal. Pendant un traitement, cet onglet **clignote** si une alerte ou une erreur arrive.

### L'onglet Aide

La notice du toolkit (`HELP`), dans la langue choisie ci-dessus. **Ouvrir dans le navigateur** l'affiche en grand, avec son sommaire cliquable.

### Le numéro de build

Il est dans la **barre de titre** de la fenêtre (par exemple *build 253130*). Indiquez-le toujours quand vous demandez de l'aide : il dit quelle version du toolkit vous utilisez.

## 3 · Ça ne marche pas ?

### Le toolkit ne trouve pas mon DMD

Vérifiez qu'il est **allumé** et sur le **même réseau** que le PC, puis saisissez son adresse IP dans **Adresse du DMD**. Si vous aviez déjà saisi une adresse, vérifiez qu'elle est encore la bonne (ou videz le champ).

### Mes logos ne sont pas trouvés (« images manquantes »)

Vérifiez le profil **Version Recalbox** : un mauvais profil fait chercher les logos au mauvais endroit. 11 et 10.1 → *11.x-10.1* ; 9 → *9.x*.

### La fenêtre a changé de langue ou d'aspect toute seule

Normal avec le thème **Aléatoire** : choisissez un thème fixe dans la liste. Pour la langue, c'est la dernière que vous avez choisie ici qui est mémorisée.

### Je veux repartir de zéro

Fermez le toolkit et supprimez le fichier de préférences (à côté de l'application, ou dans `%APPDATA%\RecalBoxDMD`) : il sera recréé avec les valeurs par défaut au prochain lancement.

→ Pour aller plus loin : guides « L'onglet Avancé », « Page Diagnostic », « Page Réglages » (réglages du DMD).
