# 36. 🌑 Rien ne s'affiche : l'arbre de décision

[🇬🇧 English](black-screen.md) · **🇫🇷 Français** · [🇪🇸 Español](black-screen.es.md)

> Suivez ces vérifications **dans l'ordre**, de la plus rapide (30 secondes, sans rien démonter) à la plus rare. À chaque étape, si le problème disparaît, arrêtez-vous là. Les étapes 1 et 2 écartent les « fausses pannes » : un DMD qui fonctionne parfaitement mais qui est réglé, ou mis en pause, de façon à ne rien montrer.

▶️ **Voir la vidéo** : <https://youtu.be/VLx3GX1Rp_M?t=19>

## 1 · Le DMD est-il vivant ?

Ouvrez la **page web du DMD** (`http://` suivi de son adresse, voir le guide « La page Wi-Fi du DMD ») ou ouvrez le toolkit : onglet **Diagnostic**, qui cherche le DMD.

- **La page s'ouvre, ou le toolkit détecte le DMD** : le DMD tourne, c'est un problème d'**affichage ou de réglage** → étape 2.
- **Rien ne répond** : alimentation, montage ou carte microSD → étapes 3 à 5.

> Un DMD **gelé** (image figée, page web qui ne répond plus) est aussi, le plus souvent, un problème d'alimentation : voir l'étape 3.

## 2 · Les réglages qui éteignent l'écran sans rien casser

Le DMD répond mais l'écran est noir ? Vérifiez dans cet ordre :

1. **Le mode « pause / configuration »** : après un enregistrement depuis la page web, la page recopie son message sur le DMD et le met en pause ; il peut rester figé sur ce message ou noir. Cliquez **▶ Reprendre DMD** (page Réglages, Playlist, Diagnostic…). C'est la cause la plus fréquente.
2. **La luminosité** : le curseur de la page Réglages est-il à **0 %** ? Et le **planificateur de luminosité** (case cochée dans Réglages) a-t-il une plage à **« éteint »** (0 %) qui couvre l'heure actuelle ? Ouvrez **Configurer** et vérifiez les plages (exemple : 23:30 → éteint). Voir le guide « La page Réglages du DMD ».
3. **Une mise à jour Wi-Fi en cours** : pendant **environ 2 minutes**, l'écran est éteint et la page affiche « ÉCRAN DU DMD ÉTEINT – NE PAS DÉBRANCHER ». **Ne coupez pas l'alimentation.** Voir « Mettre à jour le DMD par Wi-Fi ».
4. **Une playlist vide** : si le DMD n'affiche rien en veille, sa playlist active est peut-être vide (supprimée ou jamais construite). Reconstruisez-la (guide « Playlists »), puis choisissez-la dans la page web.
5. **Une veille de Recalbox en écran noir** : le DMD **reste alors sur sa playlist** (voir « Veille de la Recalbox »). S'il est noir aussi, retour aux points 1 à 4.

## 3 · L'alimentation (cause n°1 des vraies pannes)

![Le câblage](img/ecran-noir/fr/01_cablage.png)

Le DMD tire **tout** son courant du câble USB. Une image claire allume plus de LED : sur un câble fin ou un port faible, l'affichage **gèle**, se **corrompt**, la **page web ne répond plus** ou le port COM **disparaît** du PC. Sur un port USB de PC, c'est typique : **à pleine luminosité** les gels et les silences réseau apparaissent, alors que le même DMD à environ **35 %** fonctionne normalement.

- Alimentation **5 V, 4 A ou plus**.
- Câble USB **court et épais**.
- Essayez un **hub alimenté** ou un chargeur 5 V.
- **Baissez la luminosité** dans la page web (ou dans le fichier `config.ini`, ligne `brightness=`, valeur de 0 à 100).

**Reflasher ne change rien** : c'est le budget de puissance de l'USB.

## 4 · Le montage

![Le montage final](img/ecran-noir/fr/02_final.png)

- La **nappe** entre les deux panneaux est bien enfichée.
- La carte DMDos est sur le connecteur **entrée** (pas sortie).
- Fils d'alimentation **rouge sur rouge, noir sur noir**.
- L'ESP32 est bien enfiché sur la carte.

Si l'image s'affiche mais avec des **couleurs inversées** (rouge à la place du bleu…), ce n'est pas une panne : réglez l'**ordre des couleurs** dans la page Réglages.

## 5 · La carte microSD

`config.ini` doit être **à la racine** d'une carte **FAT32** de marque. Une carte douteuse cause des symptômes étranges : retour à l'écran de config Wi-Fi, réglages non sauvegardés, image figée. **Éteignez, retirez et remettez fermement** la carte ; au besoin essayez une autre carte.

Sans image sur la carte, le DMD affiche son **image de secours** (voir « Image de secours et animation de démarrage »). Un **écran totalement noir** n'est donc pas un simple manque d'image : c'est plutôt l'alimentation, le montage ou un réglage d'extinction.

> Un `config.ini` abîmé est restauré à partir de sa copie `config.bak` au démarrage (voir le guide « config.ini »). Si vous modifiez ce fichier à la main, redémarrez le DMD ensuite.

## 6 · Le firmware et le port COM

Pas de port COM sur le PC ? Changez de câble (**données**, pas charge seule) et installez le pilote **CP2102** ou **CH340/CH341**. Pour (re)flasher : voir le guide « Flasher le firmware ».

Pour voir ce que fait la carte, lisez son **journal série** : toolkit → **Diagnostic** → **USB (série)** (le port s'ouvre **sans redémarrer** la carte) ; ou capturez-le dans un fichier (guide « Capturer un log »).

## 7 · Toujours rien ?

Ouvrez un post dans #support-fr avec une **photo** du montage, les **versions**, la **carte** (ESP32 ou Pi) et le **log de démarrage** (guide « Demande de support »). Précisez ce que vous avez déjà essayé parmi les étapes ci-dessus.
