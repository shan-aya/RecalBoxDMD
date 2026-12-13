# 1. 🔧 Premier montage — panneaux, carte DMDos, ESP32 et alimentation

[🇬🇧 English](first-assembly.md) · **🇫🇷 Français** · [🇪🇸 Español](first-assembly.es.md)

> Assembler le DMD prend environ **5 minutes, sans soudure**, avec un simple tournevis. Cette fiche liste le matériel, les 4 étapes et les pièges d'alimentation. Le montage physique est celui du site **dmdos.net** ; seul le **firmware** vient de RecalboxDMD.

## Le matériel

• **ESP32 DevKit V1 USB-C** (38 broches), ~5 €.  
• **2 panneaux LED HUB75 RGB P4, 64×32, 256×128 mm**, assemblés côte à côte → **128×32**, ~15-25 € pièce.  
• **Carte DMDos Board V3** (recommandée : lecteur SD intégré, aucune soudure), ~15 €.  
• **Carte microSD** de marque (voir plus bas).  
• **Alimentation 5 V, 4 A ou plus**, ~10 €.  
• Vis M3 (non fournies) et un tournevis.

## 1️⃣ Assembler les deux panneaux

![1️⃣ Assembler les deux panneaux](img/premier-montage/fr/01.png)

Utilisez les pièces de jonction fournies avec la carte DMDos. Les vis ne sont pas incluses : n'importe quelle vis M3 convient.

## 2️⃣ Positionner la carte DMDos

![2️⃣ Positionner la carte DMDos](img/premier-montage/fr/02.png)

Gardez l'orientation des composants arrière identique des deux côtés. Les deux connecteurs se ressemblent : l'un est **entrée**, l'autre **sortie**. La carte ne fonctionne que sur l'**entrée**.

## 3️⃣ Câbler l'alimentation

![3️⃣ Câbler l'alimentation](img/premier-montage/fr/03.png)

Fils rouge/noir de chaque panneau sur les bornes de la carte, **rouge↔rouge, noir↔noir** selon la sérigraphie. Reliez ensuite les deux panneaux avec la nappe fournie.

## 4️⃣ Carte SD, ESP32, alimentation

![4️⃣ Carte SD, ESP32, alimentation](img/premier-montage/fr/04.png)

Insérez la carte SD préparée avec le toolkit, branchez par-dessus l'ESP32 **déjà flashé**, puis alimentez par son port USB-C.  
  
⚠️ **Ne flashez pas le firmware DMDos** : seuls le matériel et le guide de montage sont réutilisés. Guide illustré : https://www.dmdos.net/#montaje

## Alimentation et carte SD : les deux pièges

• Le DMD tire **tout** son courant du port/câble USB. Une image claire allume beaucoup plus de LED qu'une sombre : sur un câble fin ou un port faible, l'animation **gèle**, l'affichage se **corrompt** ou le port COM disparaît du PC. Ce n'est **pas** un bug du firmware : reflasher ne change rien.  
  Dans l'ordre : câble USB **court et de bonne qualité** → **hub alimenté** ou chargeur 5 V → **baisser la luminosité** dans la page web.  
• Une **microSD** douteuse ou sans marque est la cause n°1 de symptômes étranges (retour sur l'écran de config Wi-Fi, réglages non sauvegardés, image figée). Prenez une carte de marque, récente. Au moindre doute : éteindre, retirer, remettre fermement la carte.

## Questions fréquentes

**La dalle reste noire ou brouillée**

Vérifiez l'alimentation (5 V, assez d'ampères), la nappe entre les panneaux, le sens entrée/sortie de la carte DMDos et que `config.ini` est à la racine de la SD. Postez une photo et le log de démarrage dans #support-fr.

**Faut-il souder ?**

Non, avec la carte DMDos Board V3 : tout se visse ou s'enfiche.

**Panneaux P4 ou P5 ?**

Montage ESP32 : 2 panneaux **P4 64×32**. Les **P5 64×32** concernent le portage Raspberry Pi (voir la fiche Raspberry Pi).

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
