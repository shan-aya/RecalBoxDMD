# 10. ☀️ Luminosité, planning et ordre des couleurs

[🇬🇧 English](luminosite.md) · **🇫🇷 Français** · [🇪🇸 Español](luminosite.es.md)

> Réglez la force de l'affichage, éteignez l'écran la nuit et corrigez des couleurs inversées. Tout part de la page **⚙ Réglages** du DMD.

▶️ **Voir la vidéo** : <https://youtu.be/UekQZk1Md3M?t=468>

<a name="ch1"></a>

## 1 · Régler la luminosité

![La page Réglages](img/luminosite/fr/reglages.png)

1. Page web → **⚙ Réglages** → curseur **Luminosité (%)** : l'effet se voit aussitôt sur le DMD.
2. Cliquez **Enregistrer**.

Commencez autour de 35 à 50 % : c'est lisible, et l'alimentation force moins.

<a name="ch2"></a>

## 2 · Programmer des plages horaires

![La page Planificateur](img/luminosite/fr/planning.png)

1. **Réglages** → cochez **Planificateur de luminosité** → **Configurer**.
2. **+ Ajouter une plage** : une heure et un pourcentage.
3. **Enregistrer**.

- Chaque plage dure jusqu'à la suivante ; la dernière court jusqu'à la première du lendemain.
- **0 %** éteint l'écran.
- 24 plages au maximum.
- L'heure suit le fuseau réglé pour l'horloge.
- Un réglage à la main reste valable jusqu'à la plage suivante.

Exemple : 09:00 → 60 %, 20:00 → 30 %, 23:30 → 0 %.

<a name="ch3"></a>

## 3 · Changer la luminosité sans la page web

- **Bouton physique** : l'action « Luminosité » passe par 25, 50, 75 et 100 %.
- **Depuis la Recalbox** : les scripts manuels « DMD Luminosite +10% » et « -10% » : ils trouvent le DMD tout seuls.

<a name="ch4"></a>

## 4 · Couleurs inversées

![Le menu Ordre des couleurs](img/luminosite/fr/couleurs.png)

Si le rouge sort en vert ou en bleu :

1. **Réglages** → **Ordre des couleurs**.
2. Choisissez un ordre : le DMD affiche **R, G, B** en grand pendant 30 secondes.
3. Gardez l'ordre où **R est rouge, G vert, B bleu**.
4. **Appliquer et redémarrer**.

<a name="ch5"></a>

## 5 · 🥧 Sur un Raspberry Pi

Vous avez un ESP32 ? Passez à la partie suivante.

- Les réglages et le planificateur sont les mêmes.
- Changer l'ordre des couleurs relance le logiciel du DMD, pas tout le Pi.
- Si l'image scintille, ajoutez `gpio_slowdown=` (de 1 à 4) dans `config.ini`.

<a name="ch6"></a>

## 6 · Ça ne marche pas ?

### L'affichage gèle ou le DMD redémarre sur les images claires

C'est en général l'alimentation : baissez la luminosité, ou prenez une alimentation 5 V plus forte et un câble court.

### La luminosité change toute seule

Le planificateur est coché : vérifiez ses plages.
