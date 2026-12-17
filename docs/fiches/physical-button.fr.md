# 22. 🔘 Le bouton physique — câblage, réglages et dépannage

[🇬🇧 English](physical-button.md) · **🇫🇷 Français** · [🇪🇸 Español](physical-button.es.md)

> Un simple bouton poussoir permet de piloter le DMD sans ouvrir la page web : GIF suivant, pause, horloge, luminosité, écran d'information… Il est **facultatif**, et **désactivé** tant que vous ne l'avez pas coché. Valable pour le DMD sur ESP32 et sur Raspberry Pi.

▶️ **Voir la vidéo** : <https://youtu.be/5Sc0ZWX8YEo>

<a name="ch1"></a>

## 1 · Ce qu'il vous faut

- Un **bouton poussoir normalement ouvert** (le contact ne se ferme que quand on appuie). N'importe quel modèle simple convient, y compris un bouton d'arcade.
- **Deux fils**.
- **Rien d'autre** : pas de résistance, pas d'alimentation. La résistance de rappel est déjà dans la carte.

<a name="ch2"></a>

## 2 · Câbler le bouton

![Câblage entre GPIO 21 et GND](img/bouton/fr/01_cablage.png)

1. **Débranchez l'alimentation** du DMD.
2. Reliez une patte du bouton à **GPIO 21**.
3. Reliez l'autre patte à **GND** (la masse). Le sens n'a pas d'importance.
4. Rebranchez.

**Sur Raspberry Pi**, GPIO 21 est la broche physique **40** du connecteur, et une masse se trouve juste à côté, en broche **39**. Selon votre carte fille, ces broches peuvent être reportées ailleurs : suivez son marquage.

⚠️ N'envoyez **aucune tension** sur GPIO 21 (ni 3,3 V, ni 5 V) : le bouton ne fait que relier la broche à la masse.

<a name="ch3"></a>

## 3 · Ouvrir la page « Bouton »

![La page d'accueil du DMD, ligne Bouton](img/bouton/fr/02_menu.png)

1. Sur un téléphone ou un PC du même réseau, ouvrez la **page web du DMD** (son adresse IP dans le navigateur).
2. Choisissez **🔘 Bouton**.

<a name="ch4"></a>

## 4 · Activer le bouton

![La case Activé et le choix de la broche](img/bouton/fr/03_activer.png)

1. Cochez **Activé**. Sans cette case, aucun appui n'est pris en compte.
2. Laissez **Broche (GPIO)** sur **21** si vous avez suivi le câblage ci-dessus. La liste propose aussi **0 (BOOT)**, pour se servir du bouton déjà soudé sur la carte ESP32, et **2**. Sur Raspberry Pi, gardez **21**.
3. Cliquez **💾 Enregistrer**. Si vous avez changé de broche, prenez **Enreg. & Redémarrer**.
4. Cliquez **▶ Reprendre DMD** avant d'essayer le bouton : pendant la configuration, l'affichage est en pause et certaines actions ne réagissent pas.

<a name="ch5"></a>

## 5 · Les quatre gestes

![Durée de chaque geste](img/bouton/fr/04_gestes.png)

| Geste | Comment faire | Action d'origine |
|---|---|---|
| **Court** | un appui bref | GIF suivant |
| **Double** | deux appuis rapprochés | séquence des widgets |
| **Long** | maintenir 1,5 s, puis relâcher | pause / reprise |
| **Très long** | maintenir 10 s, puis relâcher | écran d'information |

- L'action part **au relâchement**, pas pendant que vous maintenez.
- Si un double appui est réglé, l'appui court attend **0,35 s** pour voir si un second arrive. Mettez le double appui sur « Aucune action » pour que l'appui court soit immédiat.
- Les deux durées se règlent en bas de la page : appui long de **500 à 5000 ms**, très long de **3000 à 30000 ms**.

<a name="ch6"></a>

## 6 · Choisir les actions

![Une liste par geste](img/bouton/fr/05_reglages.png)

![Les actions proposées](img/bouton/fr/06_actions.png)

| Action | Ce qu'elle fait |
|---|---|
| Aucune action | le geste est ignoré |
| GIF suivant | passe au GIF d'après dans la playlist |
| Pause / reprise | fige l'affichage sur « PAUSE » ; le même geste reprend |
| Séquence widgets maintenant | lance tout de suite vos widgets, sans attendre leur tour |
| Horloge seule maintenant | affiche l'horloge, même si elle est désactivée |
| Luminosité (cycle 25-100 %) | 25, 50, 75, 100 % puis recommence ; le réglage est **conservé** |
| Écran éteint / allumé | noircit l'écran sans rien arrêter ; **non conservé** après un redémarrage |
| Écran d'information | adresse IP et durée de fonctionnement ; sur ESP32, aussi la version, le signal Wi-Fi et la mémoire libre, sur deux écrans qu'un appui referme |
| Afficher l'URL de config | écrit sur le DMD l'adresse de sa page web |
| Reprendre DMD | sort de la pause ou de l'écran de configuration |
| Diagnostic Wi-Fi / Recalbox | affiche le signal et la liaison avec la Recalbox ; un nouvel appui en sort |

**Si votre Recalbox pilote elle-même l'écran** (mode natif), seules fonctionnent la luminosité, l'écran éteint, l'écran d'information, l'URL de config, le diagnostic et la maintenance.

<a name="ch7"></a>

## 7 · Les actions de maintenance (appui très long)

![Les deux actions de plus](img/bouton/fr/07_maintenance.png)

Seul l'appui très long propose en plus :

- **Mode Wi-Fi de secours (AP)** : le DMD crée son propre réseau Wi-Fi, pour le reconfigurer quand il ne rejoint plus le vôtre.
- **Redémarrer**.

Par sécurité, un redémarrage demandé par le bouton **moins de 5 minutes après l'allumage** ne peut pas tourner en boucle : sur ESP32, le bouton est ignoré au démarrage suivant ; sur Raspberry Pi, ces deux actions sont ignorées pendant les 5 premières minutes.

<a name="ch8"></a>

## 8 · Le bouton BOOT de l'ESP32

![Le bouton BOOT sur la carte](img/bouton/fr/08_boot.png)

La carte ESP32 porte déjà un bouton **BOOT**. Un **appui court** (moins d'une seconde) lance le **diagnostic Wi-Fi / Recalbox**, même si la case Activé n'est pas cochée. Le Raspberry Pi n'en a pas : affectez l'action « diagnostic » à un geste du bouton GPIO 21.

<a name="ch9"></a>

## 9 · Ça ne marche pas ?

### Aucun appui ne réagit

1. La case **Activé** est-elle cochée, et avez-vous **enregistré** ?
2. Avez-vous cliqué **Reprendre DMD** ?
3. La broche choisie correspond-elle à votre câblage ?
4. Le bouton doit être **relâché au moins une seconde** après l'allumage avant d'être pris en compte.
5. Vérifiez les deux fils, et que le bouton est bien *normalement ouvert*.

### Le bouton a fonctionné puis ne répond plus

S'il reste enfoncé nettement plus longtemps qu'un appui très long (bouton coincé, fil qui touche la masse), il est mis de côté. Libérez-le : il revient après une seconde au repos.

### Le DMD réagit tout seul ou redémarre sans raison

C'est en général une broche sans bouton, ou un fil mal fixé. Si aucun bouton n'est branché, **décochez Activé**.

### Le double appui passe pour deux appuis courts

Appuyez plus vite : le second appui doit arriver moins de 0,35 s après le premier.
