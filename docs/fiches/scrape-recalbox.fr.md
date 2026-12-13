# 4. 🔎 Scraper ses jeux sur Recalbox pour le DMD

[🇬🇧 English](scrape-recalbox.md) · **🇫🇷 Français** · [🇪🇸 Español](scrape-recalbox.es.md)

> Le DMD affiche le **logo** de chaque jeu : il faut que Recalbox l'ait téléchargé (« scrapé ») **dans le bon champ** avant de lancer le **Mode 1** du toolkit. Le bon réglage dépend de ce que propose votre menu **SCRAPEUR**.

## 1. Quel réglage pour vous ?

![1. Quel réglage pour vous ?](img/scraper-recalbox/fr/00_acces.png)

Ouvrez dans Recalbox le menu (**START**) puis **SCRAPEUR**, et regardez les options :  
  
• Vous avez **SELECT LOGO TYPE** (Recalbox 10.1 et plus) → section 2, profil toolkit **11.x-10.x**.  
• Vous n'avez **pas** ce champ (Recalbox 9.x, mais aussi 10.0.x) → section 3, profil **9.x**.  
• Vos logos sont déjà dans le champ **image** → section 4, profil **legacy**.  
  
Le numéro de version est écrit en bas du menu.

## 2. Avec « SELECT LOGO TYPE » (profil 11.x-10.x)

![2. Avec « SELECT LOGO TYPE » (profil 11.x-10.x)](img/scraper-recalbox/fr/v10_logo.png)

Réglez **SELECT LOGO TYPE** sur **CLEAR** (encadré rouge).  
Ne touchez pas à « Sélectionnez le type d'image » (pointillés) pour cela : il sert au visuel principal, pas au logo.  
  
Les logos vont dans `media/wheels/` de chaque système (balise `<logo>` du `gamelist.xml`).

## 3. Sans ce champ (profil 9.x)

![3. Sans ce champ (profil 9.x)](img/scraper-recalbox/fr/v9_marquee.png)

Réglez **Sélectionnez le type de vignette** sur **MARQUEE** (encadré rouge), et non le « type d'image » (pointillés).  
  
Les logos vont dans `media/thumbnails/` (balise `<thumbnail>`).

## 4. Logos dans le champ image (profil legacy)

![4. Logos dans le champ image (profil legacy)](img/scraper-recalbox/fr/v9_image_type.png)

**Sélectionnez le type d'image** réglé sur **LOGO DÉTOURÉ** ou **MARQUEE** : dossier `media/images/`, balise `<image>`.  
À n'utiliser que si c'est vraiment là que sont vos logos ; sinon préférez le profil **9.x**.

## 5. Lancer, puis passer au toolkit

![5. Lancer, puis passer au toolkit](img/scraper-recalbox/fr/05_lancer.png)

**1.** Dans **SYSTÈMES**, choisissez les systèmes à scraper.  
**2.** Si ces jeux ont déjà été scrapés avec un autre réglage, vérifiez le **FILTRE** : « uniquement non scrapés » les ignorerait.  
**3.** **SCRAPER MAINTENANT** → **LANCER**, et attendez la fin.  
**4.** Toolkit → onglet **Installation** → **Commencer l'installation** : choisissez le **même profil** de version Recalbox et votre dossier de jeux.  
  
Le bouton **« Comment scraper ? »** du toolkit montre ces captures. **Nettoyer les dossiers avant scrape** efface les anciennes images du profil choisi (ni les ROMs, ni les `gamelist.xml`) : c'est irréversible.

## Questions fréquentes

**Le DMD affiche une jaquette ou une capture au lieu du logo**

Le profil choisi dans le toolkit ne correspond pas au champ scrapé. Reprenez la section 1, puis relancez le **Mode 1**.

**Le toolkit dit « presque aucun logo trouvé »**

Soit le sélecteur de version est mal positionné, soit les logos n'ont pas encore été scrapés. Si vous continuez quand même, les jeux sans logo reçoivent une carte texte avec leur nom.

**Comment vérifier ce qui a été scrapé ?**

Le **Mode 8** (onglet Avancé) liste ce qui existe réellement par système et par jeu.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
