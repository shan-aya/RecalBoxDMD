# 12. 🖼️ DMD GIF Creator : fabriquer ses GIF 128×32

[🇬🇧 English](gif-creator.md) · **🇫🇷 Français** · [🇪🇸 Español](gif-creator.es.md)

> **DMD GIF Creator** (Windows, gratuit, sans installation) transforme images, logos, vidéos, GIF existants et textes en GIF **128×32** lisibles sur le DMD. Il note lui-même la lisibilité de chaque résultat et traite des dossiers entiers. Ce guide fait le tour des **8 onglets**. La notice complète (FR/EN/ES) est dans le dépôt du projet.

▶️ **Voir la vidéo** : <https://youtu.be/QEZwH_poia8?t=28>

*Captures faites avec la version **3.2.8** (fenêtre en thème sombre, interface en français), avec des logos d'exemple fabriqués pour l'occasion. Une exception : la fenêtre « Revoir » (§ 3) n'a pas pu être recapturée, elle est décrite d'après la notice.*

En bas à gauche de la fenêtre, sous le bouton **Quitter**, vous trouvez le logo de l'auteur, un lien **☕ Payez-moi un café** et un lien **Rejoindre le Discord**. En bas, une **barre d'état** (« Prêt », « 2 images | 0 manuelles »…) et une **barre de progression** pendant les traitements.

<a name="ch1"></a>

## 1 · Le récupérer

Page **Releases** du projet : <https://github.com/shan-aya/DMD_GIF_creator/releases/latest>. C'est un exécutable autonome : téléchargez, lancez, c'est tout.

⚠️ L'exécutable n'est **pas signé** : au premier lancement, Windows SmartScreen peut afficher « Windows a protégé votre ordinateur » : **Informations complémentaires** puis **Exécuter quand même**. Pendant un gros lot, l'application lance plusieurs copies d'elle-même et écrit beaucoup de fichiers ; un antivirus anti-rançongiciel peut s'en émouvoir à tort (faux positif) : restaurez depuis la quarantaine et ajoutez l'application aux exclusions.

Les onglets : **AUTO · MANUEL · VIDEO · GIF · TEXTSCROLL · PARAMÈTRES · DEBUG · AIDE**. Survoler un réglage peu évident affiche une infobulle ; l'onglet AIDE contient la notice complète.

<a name="ch2"></a>

## 2 · Onglet AUTO : une image, six propositions

![L'onglet AUTO](img/gif-creator/fr/gc_auto.png)

C'est l'onglet pour traiter beaucoup d'images vite. Sur la capture, deux logos d'exemple sont chargés et le premier est sélectionné : à gauche la **liste des images** et le cadre **Informations Image** (nom, format, dimensions, mode, poids) ; à droite l'**image originale** avec la décision de l'application (« ✓ Optimisé retenu (score 3,46), base Fill (scrolling) : logo large → Fill imposé »), l'**aperçu DMD principal** en LED rondes, et les **six propositions** avec leur note. Avant tout chargement, ces zones restent noires avec « En attente… » et « Glisser-déposer un dossier ou des images ici ».

### Les réglages globaux (bandeau du haut)

| Réglage | Rôle |
|---|---|
| **FPS** | Images par seconde (1 à 60). |
| **Durée (s)** | Durée cible de l'animation. |
| **Vitesse scroll** | Vitesse de défilement (0,1 à 10). |
| **Contraste / Saturation** | Appliqués avec une protection qui évite de « cramer » en blanc les pixels déjà clairs. |
| **Couleurs GIF** | Palette finale : 8 à 256 couleurs. |
| **Mode DMD / Forcer pixel-perfect** | Alignement exact sur la grille de LED et aperçu en LED rondes. **Une seule case partagée** par les onglets AUTO, MANUEL, VIDEO et TEXTSCROLL. |
| **Profil** | Voir ci-dessous. |

Modifier un réglage relance l'analyse de l'image sélectionnée.

### Les profils

Un **profil** regroupe ces réglages et trois options. Trois sont fournis :

| Profil | Pour quoi | Réglages |
|---|---|---|
| **Générique** | Tout usage | Pas de règle de défilement, pas de plafond, inversion des logos sombres active, 10 i/s. |
| **Logos Recalbox (navigation)** | Logos affichés pendant la navigation | Défilement imposé dès 2:1, aller-retour de 30 s au plus, 15 i/s. |
| **DMD playlist** | GIF joués en playlist | Défilement imposé dès 2:1, pas de plafond, 20 i/s. |

Les trois options, modifiables à la main :

- **Défilement imposé dès (L/H)** : un logo au moins N fois plus large que haut défile (**Fill**) au lieu d'être écrasé (**Resize**). Rien n'est rogné.
- **Inverser les logos sombres** : un logo sombre sur fond transparent est invisible sur un DMD noir ; l'application essaie sa version inversée et ne la garde que si elle gagne nettement. L'inversion change aussi les couleurs (un contour orange devient bleu).
- **Plafond aller-retour (s)** : au-delà, le défilement est accéléré (rien n'est rogné).

Boutons : **➕** crée un profil, **✏** ouvre le profil, **💾** l'enregistre, **🗑** supprime un profil perso ou remet un profil fourni à ses valeurs d'origine.

### Charger les images

- **📁** un dossier entier (toujours scanné récursivement), **🖼️** des fichiers, ou **glisser-déposer** dans la fenêtre.
- Formats : **PNG, JPG, BMP, GIF et raw565**. Les ajouts s'additionnent et sont dédoublonnés.
- **✓ / ✗ / ⇄** : tout sélectionner / désélectionner / inverser ; **🗑 Vider** ; **🔓 Réautoriser** remet en jeu une image déjà exportée. Clic droit ou **Suppr** retire une image de la liste.
- Cliquer une image lance son analyse. Des dizaines de milliers d'images se chargent en quelques secondes.

### Les six propositions

Pour chaque image, six rendus sont calculés :

1. **Resize** : l'image entière, réduite.
2. **Fill (scrolling)** : l'image plus grande, qui **défile**.
3. **Optimisé** : le meilleur des deux au score, avec nettoyage et pixel-perfect gardés s'ils améliorent le rendu. **C'est celle retenue par défaut pour un lot.**
4. à 6. **Artistique** : un effet (fondu, vague, glitch…) par-dessus la 3. **🔄 Nouvelle proposition** en tire un autre.

Cliquer une vignette la choisit. **🔒 Verrouiller pour le batch** (propositions 1 à 3) impose cette proposition à **toutes** les images du lot ; une seule à la fois. L'**aperçu DMD** montre ce que verra la dalle ; la **loupe** et le curseur **💡 Luminosité LED** apparaissent au survol quand le mode pixel-perfect est coché.

**Un logo détaillé gagne presque toujours à défiler (Fill)** plutôt qu'à être écrasé.

### Traiter un lot

- **🚀 Traiter tout** ou **✅ Traiter sélection** ; **⛔ Interrompre** arrête.
- Choisissez un dossier de sortie **différent et vide** : vos sources ne sont **jamais modifiées**. L'arborescence des sources est reproduite.
- Les images sont traitées **en parallèle** (jusqu'à 12 à la fois) en priorité basse : le PC reste utilisable.

<a name="ch3"></a>

## 3 · Le score qualité et la fenêtre « Revoir »

Chaque GIF reçoit une note de **0 à 100** (pixels allumés, contraste, occupation de l'écran, nombre d'images, durée) avec ses **raisons** (« écran presque vide », « contraste faible »…) :

| Note | Score |
|---|---|
| Excellent | 86 à 100 |
| Bon | 71 à 85 |
| Acceptable | 51 à 70 |
| Faible | 31 à 50 |
| Mauvais | 0 à 30 |

C'est une **aide à la relecture**, pas une décision : le score ne mesure pas la luminosité, jugez à l'œil. À la fin d'un lot, le bouton **🔍 Revoir** (ou la proposition en fin de lot) ouvre la fenêtre de relecture. Son infobulle dit : liste des GIF du dernier lot, **triés du plus faible au meilleur score**, avec aperçu LED ; un bouton **Autre dossier…** permet d'en relire un autre ; les GIF faibles peuvent être **déplacés (jamais supprimés)** vers le seul dossier `_a_revoir`. Sans lot traité, le bouton n'ouvre rien. Voici la fenêtre (capture de la version 3.2.2, mise en page identique selon la notice) :

![La fenêtre Revoir](img/gif-creator/fr/gc_review.png)

- La liste va du **plus faible au meilleur**. Cliquer une ligne montre le GIF en rendu LED et l'**image source** sur damier gris.
- **Seuil** (30 par défaut) + **Déplacer ≤ seuil vers _a_revoir** : les GIF faibles sont **déplacés, jamais supprimés** (dans `_a_revoir` du dossier de sortie).
- **🪄 Proposer des corrections ≤ seuil** : pour chaque GIF faible, l'application essaie des corrections de l'**image source** (vide retiré, sombres éclaircis, gamma/niveaux, inversion) et refait le GIF. La colonne **Correction** annonce le gain (🪄 +40). **✓ Garder cette version** remplace le GIF (l'original va dans `_a_revoir/_avant_correction`) ; **✗ Refuser** ne change rien. Une proposition doit gagner au moins 10 points.
- **✎ Éditer dans MANUEL** : retoucher à la main avec les réglages du lot.

Les scores sont enregistrés dans `dmd_scores.json` du dossier de sortie.

<a name="ch4"></a>

## 4 · Onglet MANUEL : tout régler soi-même

![L'onglet MANUEL](img/gif-creator/fr/gc_manual.png)

Aucun automatisme : vous choisissez chaque effet. Barre d'outils : **Charger**, **Crop 128×32** (un cadre 4:1 au pixel près), **Zone** (limiter les effets à une partie), **Annuler / Rétablir** (historique complet), **Exporter GIF**, **Multi-images** et **Morphing** (fondu entre plusieurs images).

- **4 curseurs temps réel** : Luminosité, Contraste, Saturation, Netteté (sans protection anti-écrêtage : à fort contraste, on peut « cramer » le blanc, c'est voulu).
- **Filtres** : flou, contours, relief, inverser, miroirs, rotation 90°, N&B, postériser, solariser, égaliser, auto-contraste. **Zoom −/+/100 %** agrandit le logo sur la dalle.
- **Dessin** : **Remplissage** (pot de peinture) et **Gomme magique**, avec une **Tolérance** de couleur.
- **Animation** : 18 types (défilement, fondus, zoom, vague, rebond, spirale, glitch…), direction, FPS, vitesse, durée, **boucle** (normal, ping-pong, infini) et **contrôles avancés** (easing, délai de début, inversion, rebond aux bords, opacité).
- **Prévisualiser** régénère l'aperçu.

<a name="ch5"></a>

## 5 · Onglet VIDEO : un passage de vidéo en GIF

![L'onglet VIDEO](img/gif-creator/fr/gc_video.png)

Accepte MP4, MOV, AVI, MKV, WEBM… (glisser-déposer possible).

1. **📹 Charger Vidéo**. Pour une vidéo très lourde, une fenêtre propose de **couper** le passage voulu ; une alerte prévient si la sélection dépasse 60 % de la mémoire libre du PC.
2. **Sélection** : sur la frise de vignettes, la **poignée verte** (début) et la **rouge** (fin) délimitent le passage ; la **ligne cyan** est le temps de cadrage (pour regarder un instant sans changer la sélection).
3. **Zone d'intérêt**, trois modes : **🎯 Suivi automatique** (vous dessinez un rectangle sur le sujet, il est suivi), **🪄 Cadrage auto (zoom)** (un seul cadrage), **✋ Manuel** (points dans le temps, avec zone et zoom ; **➕ Point ici**, **🔍 Zoom ici**).
4. Réglez FPS, durée, couleurs et **🪄 Qualité automatique** (ajuste contraste, saturation, luminosité d'après quelques images).
5. **🎬 Générer Aperçu**, puis **💾 Exporter GIF**. Le **poids estimé** s'affiche en direct.

<a name="ch6"></a>

## 6 · Onglet GIF : convertir un GIF existant

![L'onglet GIF](img/gif-creator/fr/gc_gif.png)

La capture montre un GIF d'exemple (320×180, 24 images) avec **Cadrage : Remplir (recadrer)**, **scroll intelligent**, **aller-retour** et **cadre 128×32 manuel** (Départ / Arrivée).

C'est **le même moteur que le bot Discord** (`/gif`). Ouvrez un GIF (bouton, glisser-déposer, ou **Depuis un lien…** pour une adresse http/https de 25 Mo au plus) : une ligne dit s'il est **à convertir** (avec les raisons) ou **déjà au bon format**.

- **Mode automatique** (par défaut) : l'application choisit réglages et cadrage, compare l'image entière avec bandes noires à un **scroll plein écran**, et garde le scroll s'il gagne d'au moins 5 points.
- **Décoché** : réglages manuels (contraste, saturation, luminosité, seuil de noir, nettoyage, couleurs, pixel perfect).
- **Cadrage** : Automatique, **Suivre le sujet**, **Bandes noires**, **Remplir (recadrer)** avec **scroll intelligent**, **Aller-retour**, vitesse ×0,5 à ×3, et **cadre 128×32 manuel** (cadre vert Départ, orange Arrivée).
- **Exporter le GIF DMD…** (`nom_dmd.gif`) ou **la variante bandes noires** (`nom_dmd_bandes.gif`).
- Limites : 25 Mo, 600 images, 4096×4096 px.

<a name="ch7"></a>

## 7 · Onglet TEXTSCROLL : du texte animé

![L'onglet TEXTSCROLL](img/gif-creator/fr/gc_textscroll.png)

Sur la capture : texte « BIENVENUE SUR MON DMD », Arial 20, animation **scroll_horizontal**, 10 i/s, 4,5 s, soit « 312 frames » et un poids estimé affiché sous l'aperçu (**Animation : 312 frames @ 10 FPS · Durée 4,5 s · Taille estimée 3744 Ko**).

Tapez le texte (plusieurs lignes possibles), choisissez la police (taille 8 à 48, gras, italique, couleur), un **effet** (3d, fire, snow, ice, metal, neon, graffiti, pixel_art, outline, shadow), un **effet couleur** (rainbow, matrix, fire, gradient, avec l'effet « normal ») et une **animation** (défilement horizontal ou vertical, vague, starwars, rebond, machine à écrire, explosion, pluie matrix, spirale, glitch, fondu, fixe). **Auto-ajuster** allonge la durée pour les textes de plus de 50 caractères. **🎬 Générer Preview**, puis **💾 Exporter GIF**.

<a name="ch8"></a>

## 8 · PARAMÈTRES, DEBUG, AIDE

![L'onglet PARAMÈTRES](img/gif-creator/fr/gc_parametres.png)

- **PARAMÈTRES** : langue (FR/EN/ES, redémarrage nécessaire), thème sombre ou clair, couleurs GIF par défaut, **cœurs pour le traitement par lot** (Auto = cœurs − 2, 12 au plus), cache IA, journaux, et la case « **Ajouter le type d'animation au nom du fichier** ». ⚠️ Laissez-la **décochée** : sinon les fichiers deviennent `jeu_scroll.gif` et le DMD ne les retrouve plus.
- **Filigrane** : tout en bas de la page PARAMÈTRES (sous « Logs », hors de la capture), le cadre **Filigrane DGC** explique que les GIF créés portent une marque invisible (aucun pixel visible modifié ; indice, pas preuve : elle disparaît si le GIF est recoloré ou ré-encodé). **🔍 Vérifier un GIF…** cherche cette marque dans un GIF ou un fichier raw565.
- **Vider cache** : efface le cache de l'analyse IA (la case **Activer cache IA** l'accélère quand on relance la même image). **Exporter logs** enregistre le journal dans un fichier ; **Sauvegarder logs automatiquement** active l'enregistrement sans passer par le bouton.
- **Cœurs pour le traitement par lot** : la page indique le nombre de cœurs logiques du PC (20 sur la capture, « Auto (12) ») et rappelle que le lot tourne en priorité basse.

![L'onglet DEBUG](img/gif-creator/fr/gc_debug.png)

- **DEBUG** : le journal d'activité en direct. **Effacer logs** vide l'écran, **Auto-scroll** suit les nouvelles lignes, **Filtrer** garde un niveau (ALL, INFO, WARNING, ERROR). La capture montre, après un texte animé, les lignes « Texte animé : scroll_horizontal, 312 frames ». Utile pour un rapport de bug.

![L'onglet AIDE](img/gif-creator/fr/gc_aide.png)

- **AIDE** : la notice dans votre langue (`lisezmoi.md`) avec un sommaire cliquable (vue d'ensemble, un chapitre par onglet, notion transversale « Mode DMD / Forcer pixel-perfect »). **Ouvrir dans le navigateur** l'affiche en grand. La notice intégrée rappelle elle-même que ses propres images viennent de versions plus anciennes : fiez-vous à ce guide pour l'aspect actuel.

<a name="ch9"></a>

## 9 · Le mettre sur le DMD

- Quelques GIF : page web du DMD → **Médias** (guide « Envoyer ses GIF »).
- Beaucoup : toolkit → onglet **Playlist** → **Ajouter un dossier PC…** (guide « Playlists »).
- Pour les marquees de jeux : tutoriel « marquees animés ».
- Pour partager : guide « Partager un GIF » (Discord).

⚠️ Chaque image pèse environ **8 Ko** sur la carte SD et sur le heap du DMD : un GIF très long ou très fluide a un coût. Un logo qui défile allume plus de LED : sur une dalle alimentée par un simple port USB, une image très lumineuse peut provoquer des redémarrages.

<a name="ch10"></a>

## 10 · Ça ne marche pas ?

### Mon GIF est moche ou illisible
Préférez **Fill / scroll** à **Resize** pour un logo détaillé, cochez **Pixel-perfect**, regardez l'aperçu LED, et passez par **Revoir** pour les corrections automatiques.

### Mon logo noir est invisible
Activez **Inverser les logos sombres** (profil) ou utilisez les corrections de **Revoir** (« sombres éclaircis »).

### Les noms de fichiers changent (`jeu_scroll.gif`)
Onglet **PARAMÈTRES** : décochez « Ajouter le type d'animation au nom du fichier ».

### L'antivirus bloque l'application pendant un lot
Faux positif connu (voir § 1).

→ Pour aller plus loin : guides « Envoyer ses GIF », « Playlists », « Partager un GIF ».
