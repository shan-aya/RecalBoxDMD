# 17. 🕹️ Logos de systèmes : d'où vient le logo affiché

[🇬🇧 English](system-logos.md) · **🇫🇷 Français** · [🇪🇸 Español](system-logos.es.md)

> En parcourant vos jeux, le DMD affiche un logo. Trois sources : le **thème Recalbox actif**, les **vrais logos des consoles**, et une **carte texte** quand un jeu n'a pas d'image. Tout se règle dans le bloc **Thème Recalbox** de la page web **Affichage** ; les logos eux-mêmes sont envoyés par le **toolkit**.

*Captures en version **stable**.*

<a name="ch1"></a>

## 1 · Le bloc « Thème Recalbox » de la page Affichage

![Le bloc Thème Recalbox](img/logos-systemes/fr/affichage_theme_bloc.png)

Page web du DMD → **Affichage** → bloc **🎨 Thème Recalbox**. Trois réglages, chacun avec une bulle « ? » (survolez-la pour la lire) :

### Suivre le thème Recalbox (coché par défaut)

![Bulle : suivre le thème](img/logos-systemes/fr/affichage_aide_theme_follow.png)

- **Coché** : quand la Recalbox annonce son thème, le DMD affiche les logos système de ce thème **présents sur la carte SD** (dossier `systems/_defaults/_themes`). Un logo absent retombe sur le logo par défaut.
- **Décoché** : le DMD ignore le thème et affiche toujours les logos par défaut. Le thème annoncé par la Recalbox est **conservé** et s'applique dès que vous recochez la case.

Il suit aussi la **langue et la région** de votre Recalbox ; si vous les changez, le DMD suit en quelques secondes (scripts à jour).

### Langue prioritaire (thème sans variante) : décoché par défaut

![Bulle : langue prioritaire](img/logos-systemes/fr/affichage_aide_lang_priority.png)

Elle ne joue que pour un thème qui n'a **pas de variante** dans la langue de votre Recalbox.

- **Décoché** : le DMD fait comme la Recalbox : logo du thème pour votre langue, puis pour votre région, puis logo de base du thème (souvent en anglais). L'image par défaut traduite ne sert que si le thème n'a **aucun** logo pour ce système.
- **Coché** : le DMD préfère l'**image par défaut traduite** (dossier `systems/_defaults/fr` ou `es`, installé par le **Mode 2** du toolkit) au logo de base du thème. Le DMD peut alors **différer de l'écran de la Recalbox**.

Une variante de langue fournie par le thème reste **toujours prioritaire**. Le réglage s'applique au prochain changement de système.

### Logos réels des consoles

![Bulle : logos réels](img/logos-systemes/fr/affichage_aide_reels.png)

Menu à trois valeurs : **Désactivé**, **Tous les thèmes**, **Seulement les thèmes cochés**. Il remplace les logos de région et de base du thème par les **vrais logos des consoles** (§ 3).

![Le mode « Seulement les thèmes cochés »](img/logos-systemes/fr/affichage_theme_reels_sel.png)

En mode **Seulement les thèmes cochés**, deux éléments apparaissent :

- **Cocher automatiquement les nouveaux thèmes** : tout nouveau thème que la Recalbox annonce est coché pour vous.
- La liste **Thèmes concernés** : les thèmes installés sur la carte SD **ou déjà annoncés par la Recalbox**. Cochez ceux qui doivent recevoir les vrais logos. Si aucun thème n'est connu, un message vous demande de sélectionner un thème dans Recalbox.

Terminez par **Enregistrer** (en bas de page).

<a name="ch2"></a>

## 2 · Le thème Recalbox, suivi à la volée

![Le thème Recalbox sur le DMD](img/logos-systemes/fr/logos_themes.png)

Le DMD affiche les logos du **thème actif de votre Recalbox**, dans sa **langue et sa région**. Pour que le DMD ait ces logos, il faut les **envoyer** depuis le toolkit : page **Thèmes** (guide « Thèmes »). Sans cela, un logo absent retombe sur le logo par défaut.

<a name="ch3"></a>

## 3 · Les vrais logos des consoles

![Logos thème et logos réels](img/logos-systemes/fr/logos_reels.png)

À la place des logos dessinés par le thème, le DMD peut afficher les **vrais logos de marque** : un grand nombre de systèmes (le nombre exact n'a pas été recompté), avec des variantes **USA / Europe / Japon** choisies selon la **région réglée dans votre Recalbox**. La variante de langue du thème garde la priorité.

![Le Mode 20 du toolkit](img/logos-systemes/fr/mode20.png)

1. Toolkit → **Avancé** → **Mode 20 — Logos réels (consoles)** (catégorie « Récupérer du contenu »). Cliquez **Télécharger les logos réels** : il n'y a **rien à choisir** (pas de dossier de ROMs ni de systèmes). Le mode télécharge **uniquement** le dossier `logos-reels` depuis GitHub, sans toucher au reste de la carte :
   - **DMD ESP32** : les fichiers arrivent dans le dossier de travail (`systems/_defaults/_themes/logos-reels`) ; copiez-le ensuite sur la carte microSD avec le panneau habituel.
   - **Raspberry Pi** (démon **3.74 ou plus**) : s'il répond sur le réseau, les fichiers lui sont envoyés **directement par Wi-Fi**, sans carte microSD.
   - Le **firmware 3.98 ou plus** utilise ces logos quand l'option est activée dans la page Affichage. Le Mode 20 peut aussi être coché dans le Mode 1.
2. Page web → **Affichage** → *Logos réels des consoles* : **Tous les thèmes** ou **Seulement les thèmes cochés**.

Les logos absents du set (genres, favoris…) gardent celui du thème.

<a name="ch4"></a>

## 4 · Un jeu sans image

Le DMD affiche une **carte texte** avec le nom du jeu (le **Mode 18** les régénère seules). À défaut, c'est l'**image de secours** : voir son guide.

<a name="ch5"></a>

## 5 · Ça ne marche pas ?

### Le DMD affiche la jaquette au lieu du logo
Mauvais **profil de scrape** : choisissez la bonne version Recalbox dans le toolkit et refaites le scrape (type de logo **CLEAR** sur Recalbox 10/11). Le **Mode 8** liste ce qui existe vraiment.

### Le logo n'est pas dans la bonne langue ou région
Le DMD suit ceux de **votre Recalbox** : changez-les dans Recalbox. Si rien ne bouge, refaites le **Mode 9** (script `dmd_udp_resync`). Si votre thème n'a pas de variante pour votre langue, essayez **Langue prioritaire** (§ 1).

### Le DMD n'affiche pas les logos de mon thème
Le thème n'a pas été envoyé au DMD (guide « Thèmes »), ou **Suivre le thème Recalbox** est décoché.

### Les vrais logos ne s'affichent pas
Le **Mode 20** n'a pas été lancé, le menu est sur **Désactivé**, ou le thème n'est pas coché en mode « Seulement les thèmes cochés ».

→ Pour aller plus loin : guides « Thèmes » et « Image de secours ».
