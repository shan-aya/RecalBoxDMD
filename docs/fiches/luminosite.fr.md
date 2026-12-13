# 11. 💡 Luminosité, planning et ordre des couleurs

[🇬🇧 English](luminosite.md) · **🇫🇷 Français** · [🇪🇸 Español](luminosite.es.md)

> Réglez la force de l'affichage, programmez des plages horaires et corrigez des couleurs inversées : tout se trouve dans **Réglages** sur la page web.

## La luminosité

![La luminosité](img/luminosite/fr/01_reglages.png)

Page web → **Réglages** → **Luminosité (%)** : l'aperçu est appliqué en direct sur le DMD.  
Depuis la Recalbox, les scripts manuels **DMD Luminosite +10%** et **-10%** (installés par le Mode 9) font de même.

## Le planificateur

**Réglages** → cochez **Planificateur** → **Configurer** → **+ Ajouter une plage**.  
Chaque plage vaut de son heure jusqu'à la suivante ; **0 %** éteint l'écran ; 24 plages au maximum. L'heure suit le fuseau réglé pour l'horloge. Un réglage manuel reste valable jusqu'à la plage suivante.

## L'ordre des couleurs

Si le rouge sort en vert ou en bleu, changez l'ordre dans **Réglages** (RGB, RBG, GRB, GBR, BRG, BGR). Le DMD affiche alors **R, G, B** en grand pendant 30 secondes : gardez l'ordre où R est rouge, G vert et B bleu, puis **Appliquer et redémarrer**.

## Questions fréquentes

**L'affichage gèle sur les images claires**

C'est en général l'alimentation : baissez la luminosité, ou utilisez une alimentation 5 V plus forte et un câble court.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
