# -*- coding: utf-8 -*-
# build_publication_md.py -- prepare les .md (README / CHANGELOG / UPGRADING, EN/FR/ES) de la PROCHAINE PUBLICATION a partir des fichiers PUBLIES de `main` (qui sont en avance sur dev) :
#   python build_publication_md.py            -> ecrit dans ../publication/ (jamais dans main, jamais pousse)
# Contenu ajoute : « nouveautes depuis v2.64 », tableau 2 colonnes (playlist de GIF | widgets), nouvelle section « Widgets, ambiances & nouvelles horloges », cles config.ini,
# pages web Widgets / Citations / Bouton, SD (widgets/quotes), entree CHANGELOG, section UPGRADING. Le numero de version (V) est a fixer a la publication.
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); RB = os.path.join(HERE, ".."); REPO = os.path.abspath(os.path.join(RB, "..", ".."))
OUT = os.path.join(RB, "publication"); os.makedirs(OUT, exist_ok=True)
V = os.environ.get("FW_PUBLIC", "3.28")   # numero public du firmware, a fixer a la publication
DATE = "2026-10-14"
sys.path.insert(0, HERE)
import build_readme_v3 as B   # textes de la page d'accueil (news, colonnes, citations)

def main_file(name): return subprocess.run(["git", "-C", REPO, "show", "main:" + name], capture_output=True, check=True).stdout.decode("utf-8")
def lang_of(name): return "fr" if ".fr." in name else "es" if ".es." in name else "en"

# ------------------------------------------------------------------ README : bloc « Widgets, ambiances & nouvelles horloges »
W = {
"en": dict(
 toc="Widgets, ambiances & new clocks", anchor="widgets-ambiances--new-clocks", h="## Widgets, ambiances & new clocks",
 body="""Since firmware **%(v)s** the panel is two worlds in one: the **GIF playlist** you know, and **widgets** — live, animated screens drawn on a **sky that follows the real sunrise/sunset of your location and the live weather**. You mix them from the **Widgets** web page (`/config/widgets`).

### Mixing the two
- Each widget is **off**, **in place of the clock** (it takes turns with the clock in the main slot) or **in addition to the clock** (played after it), with its own duration in seconds.
- **Trigger**: every **N GIFs** or every **N minutes**. Main slot: **round-robin** or **random**. Extras: **all** or **N picked at random**.
- **Background**: *playlist of GIFs* or **widgets only** (no GIF is read: the widgets chain non-stop). A game, a web page or a command takes the screen back at any moment.
- Every widget has a **Preview** button that plays it right now on the panel; launching another preview interrupts the current one.

### The widgets
| Widget | What it shows | Needs |
|---|---|---|
| 🕰️ **Clock** | the 10 pixel-art themes + **5 new animated clocks** (Plasma, Life, Stars, Rain, Lava), colours adjustable | — |
| 📅 **Date** | a calendar card with the weekday; Sundays and public holidays in colour | time (NTP) |
| 🌅 **Ephemeris** | sunrise, sunset, day length, **moon phase** | location |
| ⏳ **Countdown** | days left before your events (*Events* button; yearly or one-off) | time |
| 🌀 **Ambiance** | 8 animations (below), 2 colours to choose where it makes sense | — |
| 🌦️ **Weather** | temperature, ▲▼ min/max, condition; long place names scroll back and forth | location + Internet (open-meteo.com, refreshed every 30 min) |
| 💬 **Quotes & quizzes** | themes of quotes, jokes, riddles and **3-choice quizzes**, with illustrated backgrounds | — |
| 🏆 **Recalbox: challenge** | current challenge, days left, **top 3 with ▲▼ moves**, your rank and GGs | Recalbox script |
| 🎁 **Recalbox: rewards** | what you can win (avatar, badge, title) and how | Recalbox script |
| 🩺 **Recalbox: health** | temperature, power, clock, network, disk and memory lights + key figures | Recalbox script |

**Sky**: the background of the date, weather, ephemeris and countdown widgets follows the **real sunrise and sunset** of your location (page *Location*) and the live weather: animated sun, moon and stars, clouds, rain, snow, storm. The three Recalbox widgets use an **illustration** as background instead.

### 8 ambiances
Plasma · rain · stars · Game of Life · liquid (waves that sway) · sand · **sand 2** (layers of two colours that flow like in water) · **lava lamp** (wax that melts, rises, stretches, pinches off and merges). Colours are adjustable for plasma, rain, stars, life, liquid, sand 2 and the lava lamp (oil / wax).

### 5 new animated clocks
The time in big digits over **Plasma**, **Life**, **Stars**, **Rain** (green) or **Lava** — they join the 10 pixel-art themes in the *Clock* page and in the random draw.

### Quotes & quizzes in detail
A **theme = one text file, one quote per line**. Four line formats:

| Line | What the panel shows |
|---|---|
| `Fortune text` | the text, centred and wrapped |
| `Text \\| Author` | the quote, then the author |
| `Question ? \\| Answer` | a riddle or joke: the answer is revealed after a pause |
| `Question ? \\| A / B / C \\| 3` | a **3-choice quiz**: choices in red / white / green, a countdown bar with the seconds, then the right answer blinks and **stays on screen** |

- **Built-in themes** per language (fortune cookies, famous quotes, retro-gaming quiz; jokes in French) — the *Restore* button brings them back.
- **Create your own**: on the *Widgets → Quotes* page write a theme, edit or delete one, or **import a `.txt` file** (64 KB max per theme, accents converted automatically); or drop `.txt` files into `/widgets/quotes/<lang>/` on the SD card.
- **Illustrated backgrounds**: a 128×32 raw565 picture named like the theme (`/widgets/quotes/bg/<theme>.raw565`, 8,192 bytes) becomes its background; an optional `<theme>.col` sets text colours, shadow/outline, brightness and the text window. The built-in ones are **embedded in the firmware** and written to the SD card if missing.
- The widget's **duration is a number of quotes** played in a row.

### Recalbox widgets (challenge, rewards, health)
A tiny script on the Recalbox reads its own files (current challenge, standing, moves, `[Health]` log lines, temperature, memory, disk) and sends a compact summary to the DMD by UDP (`CMD=rbw`) **every 2 minutes**. Install it with the Recalbox scripts (**Mode 9** of the PC Toolkit): `dmd_rbwidgets[watch](permanent).sh` + `dmd_helpers/dmd_rbwidgets.py`. Until data has arrived the widgets are skipped silently. Default durations: challenge 15 s, **rewards 30 s** (8 s minimum per reward, long texts scroll), health 15 s.

### Several Recalbox, one DMD
List up to **4 Recalbox IPs** (Wi-Fi page: comma-separated field, or `recalbox_ips=` in `config.ini`) and choose **Target = Automatic** or a fixed one. The DMD stays on the Recalbox that answers; when it stops answering (switched off), it **probes the others and switches by itself** to the first that replies — no reconfiguration, no reboot. Packets from the other listed Recalbox are ignored so two consoles never mix. The PC Toolkit (Modes 1 and 9, also the reboot offer) accepts several IPs too.

### Physical button
Wire a push-button between **GPIO 21 and GND** (internal pull-up). The **Button** page assigns an action to each gesture: **short**, **double**, **long** (~1.5 s) and **very long** (~5 s) press — next GIF, pause/resume, clock now, brightness, screen off, info screen, show the config URL, reboot… Maintenance actions are only offered on the very long press.

### Safer configuration
`config.ini` is now written **atomically** (complete file in `config.tmp`, then swapped; a power cut leaves the previous file intact and is repaired at the next boot), a save is **refused** when a page sends empty Wi-Fi/playlist fields, Wi-Fi settings are only applied by a loaded *Wi-Fi* page, and the save is **verified** before answering *OK*.

<p align="center">%(imgs)s</p>
""",
 cfg_lines="""recalbox_ip=192.168.1.104     # the ACTIVE Recalbox (chosen by the DMD among recalbox_ips)
recalbox_ips=192.168.1.104,192.168.1.105   # up to 4 Recalbox; the DMD switches to the first that answers
recalbox_target=0             # 0 = automatic, 1..4 = force this Recalbox""",
 cfg_extra="""
# Physical button (page /config/button)
[BUTTON]
BTN_ENABLED=1                 # GPIO 21 to GND
BTN_ACT_SHORT=11              # action ids: see the Button page
BTN_ACT_DOUBLE=6
BTN_ACT_LONG=2
BTN_ACT_VLONG=10

# Widgets (page /config/widgets) -- WIDGET_MODE_n: 0=off 1=in place of the clock 2=in addition ; WIDGET_DUR_n in seconds
[WIDGETS]
WIDGET_BG=0                   # 0 = GIF playlist, 1 = widgets only
WIDGET_TRIGGER=0              # 0 = every N GIFs, 1 = every N minutes
WIDGET_AMB=8                  # ambiance style (1 plasma ... 8 lava lamp)
WIDGET_LAT=43.3852
WIDGET_LON=5.7081
WIDGET_PLACE=Home
WIDGET_MODE_8=2               # 8 challenge, 9 rewards, 10 health (Recalbox)
WIDGET_DUR_9=30""",
 web="""**✨ Widgets & Clock** — the mix (per-widget state and duration, trigger, order, background), ambiance style and colours, quote theme, sky location, countdown events, **Preview** of each widget on the panel.

**💬 Quotes** — create, edit, import or delete quote/quiz themes (one per language).

**🔘 Button** — the action of each gesture of the physical button.

**📶 Wi-Fi** — the *Recalbox IP* field now takes **several IPs** (comma-separated) and a **Target Recalbox** selector (*Automatic* or 1–4); the active Recalbox is shown.
""",
 sd="""├── widgets/
│   └── quotes/
│       ├── <fr|en|es>/<theme>.txt       ← quote / quiz themes (one quote per line)
│       └── bg/<theme>.raw565 (+ .col)   ← illustrated backgrounds (quotes + Recalbox widgets)""",
 plaq="plaquette_8_widgets_en.png", plaq_alt="Announcement: widgets, ambiances and new clocks"),
"fr": dict(
 toc="Widgets, ambiances et nouvelles horloges", anchor="widgets-ambiances-et-nouvelles-horloges", h="## Widgets, ambiances et nouvelles horloges",
 body="""Depuis le firmware **%(v)s**, le panneau est deux mondes en un : la **playlist de GIF** que vous connaissez, et des **widgets** — des écrans vivants et animés, dessinés sur un **ciel qui suit le vrai lever/coucher du soleil de votre lieu et la météo en direct**. Vous les mélangez depuis la page web **Widgets** (`/config/widgets`).

### Mélanger les deux
- Chaque widget est **désactivé**, **à la place de l'horloge** (il alterne avec elle dans le créneau principal) ou **en plus de l'horloge** (joué après elle), avec sa durée en secondes.
- **Déclencheur** : tous les **N GIF** ou toutes les **N minutes**. Créneau principal : **tourniquet** ou **aléatoire**. Extras : **tous** ou **N tirés au hasard**.
- **Fond** : *playlist de GIF* ou **widgets seuls** (aucun GIF lu : les widgets s'enchaînent en continu). Un jeu, une page web ou une commande reprend l'écran à tout moment.
- Chaque widget a un bouton **Aperçu** qui le joue tout de suite sur le panneau ; lancer un autre aperçu interrompt le courant.

### Les widgets
| Widget | Ce qu'il montre | Nécessite |
|---|---|---|
| 🕰️ **Horloge** | les 10 thèmes pixel-art + **5 nouvelles horloges animées** (Plasma, Life, Stars, Rain, Lava), couleurs réglables | — |
| 📅 **Date** | une carte de calendrier avec le jour de la semaine ; dimanches et jours fériés en couleur | heure (NTP) |
| 🌅 **Éphéméride** | lever, coucher, durée du jour, **phase de la lune** | lieu |
| ⏳ **Compte à rebours** | jours restants avant vos événements (bouton *Événements* ; annuel ou unique) | heure |
| 🌀 **Ambiance** | 8 animations (ci-dessous), 2 couleurs au choix quand c'est pertinent | — |
| 🌦️ **Météo** | température, ▲▼ min/max, conditions ; les noms de lieu trop longs défilent en va-et-vient | lieu + Internet (open-meteo.com, rafraîchie toutes les 30 min) |
| 💬 **Citations et quiz** | thèmes de citations, blagues, devinettes et **quiz à 3 choix**, avec fonds illustrés | — |
| 🏆 **Recalbox : challenge** | challenge en cours, jours restants, **top 3 avec mouvements ▲▼**, votre rang et vos GG | script Recalbox |
| 🎁 **Recalbox : récompenses** | ce que vous pouvez gagner (avatar, badge, titre) et comment | script Recalbox |
| 🩺 **Recalbox : santé** | voyants température, alimentation, horloge, réseau, disque, mémoire + chiffres clés | script Recalbox |

**Ciel** : le fond des widgets date, météo, éphéméride et compte à rebours suit le **vrai lever et coucher du soleil** de votre lieu (page *Lieu*) et la météo en direct : soleil animé, lune et étoiles, nuages, pluie, neige, orage. Les trois widgets Recalbox ont à la place une **illustration** en fond.

### 8 ambiances
Plasma · pluie · étoiles · jeu de la vie · liquide (vagues qui se balancent) · sable · **sable 2** (couches de deux couleurs qui s'écoulent comme dans l'eau) · **lampe à lave** (cire qui fond, monte, s'étire, se pince et fusionne). Les couleurs se règlent pour plasma, pluie, étoiles, vie, liquide, sable 2 et la lampe à lave (huile / cire).

### 5 nouvelles horloges animées
L'heure en grand sur **Plasma**, **Life**, **Stars**, **Rain** (vert) ou **Lava** — elles rejoignent les 10 thèmes pixel-art dans la page *Horloge* et dans le tirage aléatoire.

### Citations et quiz en détail
Un **thème = un fichier texte, une citation par ligne**. Quatre formats de ligne :

| Ligne | Ce que montre le panneau |
|---|---|
| `Texte du biscuit` | le texte, centré et à la ligne |
| `Texte \\| Auteur` | la citation, puis l'auteur |
| `Question ? \\| Réponse` | une devinette ou une blague : la réponse est révélée après une pause |
| `Question ? \\| A / B / C \\| 3` | un **quiz à 3 choix** : choix en rouge / blanc / vert, une barre de décompte avec les secondes, puis la bonne réponse clignote et **reste affichée** |

- **Thèmes intégrés** par langue (biscuits chinois, citations célèbres, quiz rétro-gaming ; blagues en français) — le bouton *Restaurer* les remet.
- **Créez les vôtres** : dans la page *Widgets → Citations*, écrivez un thème, modifiez ou supprimez-en un, ou **importez un fichier `.txt`** (64 Ko max par thème, accents convertis automatiquement) ; ou déposez des `.txt` dans `/widgets/quotes/<langue>/` sur la carte SD.
- **Fonds illustrés** : une image 128×32 raw565 nommée comme le thème (`/widgets/quotes/bg/<thème>.raw565`, 8 192 octets) devient son fond ; un fichier optionnel `<thème>.col` règle les couleurs du texte, l'ombre ou le contour, la luminosité et la zone de texte. Ceux d'origine sont **embarqués dans le firmware** et écrits sur la SD s'ils manquent.
- La **durée du widget est un nombre de citations** jouées d'affilée.

### Widgets Recalbox (challenge, récompenses, santé)
Un petit script sur la Recalbox lit ses propres fichiers (challenge en cours, classement, mouvements, lignes `[Health]` du journal, température, mémoire, disque) et envoie un résumé compact au DMD en UDP (`CMD=rbw`) **toutes les 2 minutes**. Il s'installe avec les scripts Recalbox (**Mode 9** de la boîte à outils PC) : `dmd_rbwidgets[watch](permanent).sh` + `dmd_helpers/dmd_rbwidgets.py`. Tant que les données ne sont pas arrivées, les widgets sont sautés sans bruit. Durées par défaut : challenge 15 s, **récompenses 30 s** (8 s minimum par récompense, les textes longs défilent), santé 15 s.

### Plusieurs Recalbox, un seul DMD
Listez jusqu'à **4 IP de Recalbox** (page Wi-Fi : champ séparé par des virgules, ou `recalbox_ips=` dans `config.ini`) et choisissez **Cible = Automatique** ou une Recalbox imposée. Le DMD reste sur la Recalbox qui répond ; quand elle ne répond plus (éteinte), il **sonde les autres et bascule seul** sur la première qui répond — sans reconfiguration ni redémarrage. Les paquets de l'autre Recalbox listée sont ignorés pour que deux consoles ne se mélangent jamais. La boîte à outils PC (Modes 1 et 9, y compris la proposition de redémarrage) accepte aussi plusieurs IP.

### Bouton physique
Câblez un bouton poussoir entre **GPIO 21 et GND** (pull-up interne). La page **Bouton** associe une action à chaque geste : appui **court**, **double**, **long** (~1,5 s) et **très long** (~5 s) — GIF suivant, pause/reprise, horloge tout de suite, luminosité, écran éteint, écran d'infos, afficher l'URL de config, redémarrer… Les actions de maintenance ne sont proposées que sur l'appui très long.

### Configuration plus sûre
`config.ini` est maintenant écrit **de façon atomique** (fichier complet dans `config.tmp`, puis échange ; une coupure d'alimentation laisse l'ancien fichier intact et se répare au démarrage suivant), une sauvegarde est **refusée** si une page envoie des champs Wi-Fi/playlist vides, les réglages Wi-Fi ne sont appliqués que par une page *Wi-Fi* chargée, et la sauvegarde est **vérifiée** avant de répondre *OK*.

<p align="center">%(imgs)s</p>
""",
 cfg_lines="""recalbox_ip=192.168.1.104     # la Recalbox ACTIVE (choisie par le DMD parmi recalbox_ips)
recalbox_ips=192.168.1.104,192.168.1.105   # jusqu'à 4 Recalbox ; le DMD bascule sur la première qui répond
recalbox_target=0             # 0 = automatique, 1..4 = impose cette Recalbox""",
 cfg_extra="""
# Bouton physique (page /config/button)
[BUTTON]
BTN_ENABLED=1                 # GPIO 21 vers GND
BTN_ACT_SHORT=11              # numéros d'action : voir la page Bouton
BTN_ACT_DOUBLE=6
BTN_ACT_LONG=2
BTN_ACT_VLONG=10

# Widgets (page /config/widgets) -- WIDGET_MODE_n : 0=off 1=à la place de l'horloge 2=en plus ; WIDGET_DUR_n en secondes
[WIDGETS]
WIDGET_BG=0                   # 0 = playlist de GIF, 1 = widgets seuls
WIDGET_TRIGGER=0              # 0 = tous les N GIF, 1 = toutes les N minutes
WIDGET_AMB=8                  # style d'ambiance (1 plasma ... 8 lampe à lave)
WIDGET_LAT=43.3852
WIDGET_LON=5.7081
WIDGET_PLACE=Maison
WIDGET_MODE_8=2               # 8 challenge, 9 récompenses, 10 santé (Recalbox)
WIDGET_DUR_9=30""",
 web="""**✨ Widgets et Horloge** — le mélange (état et durée de chaque widget, déclencheur, ordre, fond), style et couleurs d'ambiance, thème de citations, lieu du ciel, événements du compte à rebours, **Aperçu** de chaque widget sur le panneau.

**💬 Citations** — créer, modifier, importer ou supprimer les thèmes de citations/quiz (un jeu par langue).

**🔘 Bouton** — l'action de chaque geste du bouton physique.

**📶 Wi-Fi** — le champ *IP Recalbox* accepte désormais **plusieurs IP** (séparées par des virgules) et un sélecteur **Recalbox cible** (*Automatique* ou 1–4) ; la Recalbox active est affichée.
""",
 sd="""├── widgets/
│   └── quotes/
│       ├── <fr|en|es>/<thème>.txt       ← thèmes de citations / quiz (une citation par ligne)
│       └── bg/<thème>.raw565 (+ .col)   ← fonds illustrés (citations + widgets Recalbox)""",
 plaq="plaquette_8_widgets_fr.png", plaq_alt="Annonce : widgets, ambiances et nouvelles horloges"),
"es": dict(
 toc="Widgets, ambientes y nuevos relojes", anchor="widgets-ambientes-y-nuevos-relojes", h="## Widgets, ambientes y nuevos relojes",
 body="""Desde el firmware **%(v)s**, el panel son dos mundos en uno: la **lista de GIF** que ya conoces y los **widgets** — pantallas vivas y animadas, dibujadas sobre un **cielo que sigue el amanecer/atardecer real de tu lugar y el tiempo en directo**. Los mezclas desde la página web **Widgets** (`/config/widgets`).

### Mezclar los dos
- Cada widget está **desactivado**, **en lugar del reloj** (se turna con él en la franja principal) o **además del reloj** (se reproduce después), con su duración en segundos.
- **Disparador**: cada **N GIF** o cada **N minutos**. Franja principal: **rotación** o **aleatorio**. Extras: **todos** o **N al azar**.
- **Fondo**: *lista de GIF* o **solo widgets** (no se lee ningún GIF: los widgets se encadenan sin parar). Un juego, una página web o un comando recupera la pantalla en cualquier momento.
- Cada widget tiene un botón **Vista previa** que lo reproduce ya en el panel; lanzar otra vista previa interrumpe la actual.

### Los widgets
| Widget | Lo que muestra | Necesita |
|---|---|---|
| 🕰️ **Reloj** | los 10 temas pixel-art + **5 nuevos relojes animados** (Plasma, Life, Stars, Rain, Lava), colores ajustables | — |
| 📅 **Fecha** | una tarjeta de calendario con el día de la semana; domingos y festivos en color | hora (NTP) |
| 🌅 **Efemérides** | salida, puesta, duración del día, **fase de la luna** | lugar |
| ⏳ **Cuenta atrás** | días que faltan para tus eventos (botón *Eventos*; anual o único) | hora |
| 🌀 **Ambiente** | 8 animaciones (abajo), 2 colores a elegir cuando tiene sentido | — |
| 🌦️ **Tiempo** | temperatura, ▲▼ mín/máx, condiciones; los nombres largos de lugar se desplazan de ida y vuelta | lugar + Internet (open-meteo.com, cada 30 min) |
| 💬 **Citas y quiz** | temas de citas, chistes, adivinanzas y **quiz de 3 opciones**, con fondos ilustrados | — |
| 🏆 **Recalbox: desafío** | desafío en curso, días restantes, **top 3 con movimientos ▲▼**, tu puesto y tus GG | script Recalbox |
| 🎁 **Recalbox: recompensas** | lo que puedes ganar (avatar, insignia, título) y cómo | script Recalbox |
| 🩺 **Recalbox: salud** | luces de temperatura, alimentación, reloj, red, disco, memoria + cifras clave | script Recalbox |

**Cielo**: el fondo de los widgets fecha, tiempo, efemérides y cuenta atrás sigue el **amanecer y atardecer reales** de tu lugar (página *Lugar*) y el tiempo en directo: sol animado, luna y estrellas, nubes, lluvia, nieve, tormenta. Los tres widgets Recalbox llevan en su lugar una **ilustración** de fondo.

### 8 ambientes
Plasma · lluvia · estrellas · juego de la vida · líquido (olas que se mecen) · arena · **arena 2** (capas de dos colores que fluyen como en el agua) · **lámpara de lava** (cera que se funde, sube, se estira, se pellizca y se fusiona). Los colores se ajustan para plasma, lluvia, estrellas, vida, líquido, arena 2 y lámpara de lava (aceite / cera).

### 5 nuevos relojes animados
La hora en grande sobre **Plasma**, **Life**, **Stars**, **Rain** (verde) o **Lava** — se suman a los 10 temas pixel-art en la página *Reloj* y en el sorteo aleatorio.

### Citas y quiz en detalle
Un **tema = un archivo de texto, una cita por línea**. Cuatro formatos de línea:

| Línea | Lo que muestra el panel |
|---|---|
| `Texto de la galleta` | el texto, centrado y ajustado |
| `Texto \\| Autor` | la cita, luego el autor |
| `Pregunta ? \\| Respuesta` | una adivinanza o un chiste: la respuesta se revela tras una pausa |
| `Pregunta ? \\| A / B / C \\| 3` | un **quiz de 3 opciones**: opciones en rojo / blanco / verde, una barra de cuenta atrás con los segundos, y la respuesta correcta parpadea y **se queda en pantalla** |

- **Temas integrados** por idioma (galletas de la fortuna, citas célebres, quiz retro-gaming; chistes en francés) — el botón *Restaurar* los recupera.
- **Crea los tuyos**: en la página *Widgets → Citas*, escribe un tema, edita o borra uno, o **importa un archivo `.txt`** (64 KB máx. por tema, acentos convertidos solos); o copia `.txt` en `/widgets/quotes/<idioma>/` de la tarjeta SD.
- **Fondos ilustrados**: una imagen 128×32 raw565 con el nombre del tema (`/widgets/quotes/bg/<tema>.raw565`, 8 192 bytes) pasa a ser su fondo; un archivo opcional `<tema>.col` ajusta los colores del texto, la sombra o el contorno, el brillo y la zona de texto. Los de origen están **integrados en el firmware** y se escriben en la SD si faltan.
- La **duración del widget es un número de citas** seguidas.

### Widgets Recalbox (desafío, recompensas, salud)
Un pequeño script en la Recalbox lee sus propios archivos (desafío en curso, clasificación, movimientos, líneas `[Health]` del registro, temperatura, memoria, disco) y envía un resumen compacto al DMD por UDP (`CMD=rbw`) **cada 2 minutos**. Se instala con los scripts de Recalbox (**Modo 9** de la caja de herramientas de PC): `dmd_rbwidgets[watch](permanent).sh` + `dmd_helpers/dmd_rbwidgets.py`. Mientras no lleguen datos, los widgets se omiten sin ruido. Duraciones por defecto: desafío 15 s, **recompensas 30 s** (8 s mínimo por recompensa, los textos largos se desplazan), salud 15 s.

### Varias Recalbox, un solo DMD
Lista hasta **4 IP de Recalbox** (página Wi-Fi: campo separado por comas, o `recalbox_ips=` en `config.ini`) y elige **Destino = Automático** o una Recalbox fija. El DMD se queda en la Recalbox que responde; cuando deja de responder (apagada), **sondea las demás y cambia solo** a la primera que responde — sin reconfigurar ni reiniciar. Los paquetes de la otra Recalbox de la lista se ignoran para que dos consolas no se mezclen. La caja de herramientas de PC (Modos 1 y 9, incluida la oferta de reinicio) también acepta varias IP.

### Botón físico
Cablea un pulsador entre **GPIO 21 y GND** (pull-up interno). La página **Botón** asigna una acción a cada gesto: pulsación **corta**, **doble**, **larga** (~1,5 s) y **muy larga** (~5 s) — GIF siguiente, pausa/reanudar, reloj ahora, brillo, pantalla apagada, pantalla de info, mostrar la URL de config, reiniciar… Las acciones de mantenimiento solo se ofrecen en la pulsación muy larga.

### Configuración más segura
`config.ini` se escribe ahora de forma **atómica** (archivo completo en `config.tmp`, luego intercambio; un corte de corriente deja intacto el archivo anterior y se repara en el siguiente arranque), se **rechaza** un guardado si una página envía campos Wi-Fi/lista vacíos, los ajustes Wi-Fi solo los aplica una página *Wi-Fi* cargada, y el guardado se **verifica** antes de responder *OK*.

<p align="center">%(imgs)s</p>
""",
 cfg_lines="""recalbox_ip=192.168.1.104     # la Recalbox ACTIVA (elegida por el DMD entre recalbox_ips)
recalbox_ips=192.168.1.104,192.168.1.105   # hasta 4 Recalbox; el DMD cambia a la primera que responde
recalbox_target=0             # 0 = automático, 1..4 = fuerza esta Recalbox""",
 cfg_extra="""
# Botón físico (página /config/button)
[BUTTON]
BTN_ENABLED=1                 # GPIO 21 a GND
BTN_ACT_SHORT=11              # números de acción: ver la página Botón
BTN_ACT_DOUBLE=6
BTN_ACT_LONG=2
BTN_ACT_VLONG=10

# Widgets (página /config/widgets) -- WIDGET_MODE_n: 0=off 1=en lugar del reloj 2=además ; WIDGET_DUR_n en segundos
[WIDGETS]
WIDGET_BG=0                   # 0 = lista de GIF, 1 = solo widgets
WIDGET_TRIGGER=0              # 0 = cada N GIF, 1 = cada N minutos
WIDGET_AMB=8                  # estilo de ambiente (1 plasma ... 8 lámpara de lava)
WIDGET_LAT=43.3852
WIDGET_LON=5.7081
WIDGET_PLACE=Casa
WIDGET_MODE_8=2               # 8 desafío, 9 recompensas, 10 salud (Recalbox)
WIDGET_DUR_9=30""",
 web="""**✨ Widgets y Reloj** — la mezcla (estado y duración de cada widget, disparador, orden, fondo), estilo y colores de ambiente, tema de citas, lugar del cielo, eventos de la cuenta atrás, **Vista previa** de cada widget en el panel.

**💬 Citas** — crear, editar, importar o borrar los temas de citas/quiz (uno por idioma).

**🔘 Botón** — la acción de cada gesto del botón físico.

**📶 Wi-Fi** — el campo *IP de Recalbox* acepta ahora **varias IP** (separadas por comas) y un selector de **Recalbox destino** (*Automático* o 1–4); se muestra la Recalbox activa.
""",
 sd="""├── widgets/
│   └── quotes/
│       ├── <fr|en|es>/<tema>.txt        ← temas de citas / quiz (una cita por línea)
│       └── bg/<tema>.raw565 (+ .col)    ← fondos ilustrados (citas + widgets Recalbox)""",
 plaq="plaquette_8_widgets_es.png", plaq_alt="Anuncio: widgets, ambientes y nuevos relojes"),
}

# ------------------------------------------------------------------ CHANGELOG / UPGRADING
CH = {
"en": ("## %s — Firmware v%s: widgets, ambiances, new clocks, several Recalbox, physical button" % (DATE, V), """
**Added**
- **Widgets** (page *Widgets*): date, ephemeris, countdown, weather, ambiance (8 styles), quotes & quizzes and three Recalbox widgets (challenge, rewards, health), mixed with the GIF playlist — *off / in place of the clock / in addition*, trigger every N GIFs or N minutes, or **widgets only** (no GIF). A **Preview** button plays any widget at once.
- **Sky** that follows the real sunrise/sunset of your location and the live weather behind the date, weather, ephemeris and countdown widgets.
- **5 new animated clocks**: Plasma, Life, Stars, Rain, Lava.
- **Quotes & quizzes**: 4 line formats incl. a 3-choice quiz (countdown, right answer stays on screen), create / edit / import / delete themes from the web page, illustrated backgrounds (embedded in the firmware, written to the SD card if missing).
- **Recalbox widgets** fed by `dmd_rbwidgets` (Recalbox script, UDP `CMD=rbw` every 2 min), each with an illustrated background; rewards stay 8 s per page, default durations 15 / **30** / 15 s.
- **Several Recalbox, one DMD**: up to 4 IPs (`recalbox_ips`, `recalbox_target`), automatic switch to the first that answers, packets from the other listed Recalbox ignored; PC Toolkit Modes 1 and 9 take several IPs.
- **Physical button** (GPIO 21): short / double / long / very-long press, each mapped to an action from the *Button* page.

**Changed**
- Web pages are sent with a bounded stall delay (2 s) instead of freezing the main loop for up to 19 s on a slow client.
- The *Statistics* widget was removed.

**Fixed**
- **`config.ini` reliability**: atomic writes with boot-time repair; saves verified before answering *OK*; empty Wi-Fi / playlist fields refused; Wi-Fi settings applied only by a loaded *Wi-Fi* page (stale browser drafts could switch Wi-Fi and the static IP off); **widgets-only mode, trigger, order and extras count were never written** to `config.ini` and came back to defaults at each reboot.
- Sky widgets skipped with « sky impossible (heap) » after a save: the allocation now retries with thinner bands.
"""),
"fr": ("## %s — Firmware v%s : widgets, ambiances, nouvelles horloges, plusieurs Recalbox, bouton physique" % (DATE, V), """
**Ajouté**
- **Widgets** (page *Widgets*) : date, éphéméride, compte à rebours, météo, ambiance (8 styles), citations et quiz, et trois widgets Recalbox (challenge, récompenses, santé), mélangés à la playlist de GIF — *désactivé / à la place de l'horloge / en plus*, déclencheur tous les N GIF ou N minutes, ou **widgets seuls** (aucun GIF). Un bouton **Aperçu** joue n'importe quel widget tout de suite.
- **Ciel** qui suit le vrai lever/coucher du soleil de votre lieu et la météo en direct derrière les widgets date, météo, éphéméride et compte à rebours.
- **5 nouvelles horloges animées** : Plasma, Life, Stars, Rain, Lava.
- **Citations et quiz** : 4 formats de ligne dont un quiz à 3 choix (décompte, bonne réponse qui reste affichée), création / modification / import / suppression des thèmes depuis la page web, fonds illustrés (embarqués dans le firmware, écrits sur la SD s'ils manquent).
- **Widgets Recalbox** alimentés par `dmd_rbwidgets` (script Recalbox, UDP `CMD=rbw` toutes les 2 min), chacun avec un fond illustré ; récompenses 8 s par page, durées par défaut 15 / **30** / 15 s.
- **Plusieurs Recalbox, un seul DMD** : jusqu'à 4 IP (`recalbox_ips`, `recalbox_target`), bascule automatique sur la première qui répond, paquets de l'autre Recalbox listée ignorés ; Modes 1 et 9 de la boîte à outils PC acceptent plusieurs IP.
- **Bouton physique** (GPIO 21) : appui court / double / long / très long, chacun lié à une action depuis la page *Bouton*.

**Modifié**
- Les pages web sont envoyées avec un délai d'absence de progrès borné (2 s) au lieu de figer la boucle principale jusqu'à 19 s sur un client lent.
- Le widget *Statistiques* est retiré.

**Corrigé**
- **Fiabilité de `config.ini`** : écritures atomiques avec réparation au démarrage ; sauvegardes vérifiées avant de répondre *OK* ; champs Wi-Fi / playlist vides refusés ; réglages Wi-Fi appliqués seulement par une page *Wi-Fi* chargée (des brouillons périmés du navigateur pouvaient couper le Wi-Fi et l'IP fixe) ; **le mode widgets seuls, le déclencheur, l'ordre et le nombre d'extras n'étaient jamais écrits** dans `config.ini` et revenaient aux valeurs par défaut à chaque redémarrage.
- Widgets à ciel sautés (« ciel impossible (tas) ») après une sauvegarde : l'allocation retente avec des bandes plus fines.
"""),
"es": ("## %s — Firmware v%s: widgets, ambientes, nuevos relojes, varias Recalbox, botón físico" % (DATE, V), """
**Añadido**
- **Widgets** (página *Widgets*): fecha, efemérides, cuenta atrás, tiempo, ambiente (8 estilos), citas y quiz, y tres widgets Recalbox (desafío, recompensas, salud), mezclados con la lista de GIF — *desactivado / en lugar del reloj / además*, disparador cada N GIF o N minutos, o **solo widgets** (ningún GIF). Un botón **Vista previa** reproduce cualquier widget al instante.
- **Cielo** que sigue el amanecer/atardecer real de tu lugar y el tiempo en directo tras los widgets fecha, tiempo, efemérides y cuenta atrás.
- **5 nuevos relojes animados**: Plasma, Life, Stars, Rain, Lava.
- **Citas y quiz**: 4 formatos de línea incluido un quiz de 3 opciones (cuenta atrás, la respuesta correcta se queda en pantalla), crear / editar / importar / borrar temas desde la web, fondos ilustrados (integrados en el firmware, escritos en la SD si faltan).
- **Widgets Recalbox** alimentados por `dmd_rbwidgets` (script de Recalbox, UDP `CMD=rbw` cada 2 min), cada uno con un fondo ilustrado; recompensas 8 s por página, duraciones por defecto 15 / **30** / 15 s.
- **Varias Recalbox, un solo DMD**: hasta 4 IP (`recalbox_ips`, `recalbox_target`), cambio automático a la primera que responde, paquetes de la otra Recalbox de la lista ignorados; los Modos 1 y 9 de la caja de herramientas aceptan varias IP.
- **Botón físico** (GPIO 21): pulsación corta / doble / larga / muy larga, cada una ligada a una acción desde la página *Botón*.

**Cambiado**
- Las páginas web se envían con un retraso sin progreso acotado (2 s) en lugar de congelar el bucle principal hasta 19 s con un cliente lento.
- Se eliminó el widget *Estadísticas*.

**Corregido**
- **Fiabilidad de `config.ini`**: escrituras atómicas con reparación al arrancar; guardados verificados antes de responder *OK*; campos Wi-Fi / lista vacíos rechazados; ajustes Wi-Fi aplicados solo por una página *Wi-Fi* cargada (borradores caducados del navegador podían apagar el Wi-Fi y la IP fija); **el modo solo widgets, el disparador, el orden y el número de extras nunca se escribían** en `config.ini` y volvían a los valores por defecto en cada reinicio.
- Widgets con cielo omitidos («cielo imposible (heap)») tras un guardado: la asignación reintenta con bandas más finas.
"""),
}
UP = {
"en": ("## Moving to firmware v%s (widgets)" % V, """
1. **Flash the new firmware** (Web Installer, or **Mode 14** / the *Update now* button if you already run 2.44 or later). Your `config.ini` and SD card are kept; the new keys (`recalbox_ips`, `[BUTTON]`, `[WIDGETS]`) are created on the first save.
2. **Widgets need nothing else** — open the *Widgets* page, switch the ones you want on, set your **location** (*Location* button) for the sky, ephemeris and weather, then use **Preview**.
3. **Recalbox widgets** (challenge, rewards, health): re-run **Mode 9** of the PC Toolkit so that `dmd_rbwidgets` is installed on your Recalbox (and restart it when offered). Data appears within 2 minutes.
4. **Quote & Recalbox-widget backgrounds** are written to the SD card by the firmware on first use if missing; your own files are never overwritten.
5. **Several Recalbox**: on the *Wi-Fi* page enter all the IPs separated by commas and keep *Target = Automatic*; run Mode 9 once per Recalbox (the Toolkit accepts the list).
6. Optional **physical button**: wire it between GPIO 21 and GND, then pick the actions on the *Button* page.
7. If you noticed that **widgets-only mode or the trigger forgot their value after a reboot**, that was a bug fixed in this version: set them once more and save.
"""),
"fr": ("## Passer au firmware v%s (widgets)" % V, """
1. **Flashez le nouveau firmware** (Web Installer, ou **Mode 14** / bouton *Mettre à jour (Wi-Fi)* si vous êtes déjà en 2.44 ou plus). Votre `config.ini` et la carte SD sont conservés ; les nouvelles clés (`recalbox_ips`, `[BUTTON]`, `[WIDGETS]`) sont créées au premier enregistrement.
2. **Les widgets n'exigent rien d'autre** — ouvrez la page *Widgets*, activez ceux que vous voulez, renseignez votre **lieu** (bouton *Lieu*) pour le ciel, l'éphéméride et la météo, puis utilisez **Aperçu**.
3. **Widgets Recalbox** (challenge, récompenses, santé) : relancez le **Mode 9** de la boîte à outils PC pour que `dmd_rbwidgets` soit installé sur votre Recalbox (et redémarrez-la quand c'est proposé). Les données apparaissent en moins de 2 minutes.
4. **Les fonds des citations et des widgets Recalbox** sont écrits sur la carte SD par le firmware à la première utilisation s'ils manquent ; vos propres fichiers ne sont jamais écrasés.
5. **Plusieurs Recalbox** : sur la page *Wi-Fi*, saisissez toutes les IP séparées par des virgules et gardez *Cible = Automatique* ; lancez le Mode 9 une fois par Recalbox (la boîte à outils accepte la liste).
6. **Bouton physique** (facultatif) : câblez-le entre GPIO 21 et GND, puis choisissez les actions dans la page *Bouton*.
7. Si vous aviez remarqué que le **mode widgets seuls ou le déclencheur oubliaient leur valeur après un redémarrage**, c'était un bug corrigé dans cette version : réglez-les une dernière fois et enregistrez.
"""),
"es": ("## Pasar al firmware v%s (widgets)" % V, """
1. **Flashea el nuevo firmware** (Web Installer, o **Modo 14** / botón *Actualizar (Wi-Fi)* si ya tienes 2.44 o superior). Tu `config.ini` y la tarjeta SD se conservan; las claves nuevas (`recalbox_ips`, `[BUTTON]`, `[WIDGETS]`) se crean al primer guardado.
2. **Los widgets no necesitan nada más** — abre la página *Widgets*, activa los que quieras, indica tu **lugar** (botón *Lugar*) para el cielo, las efemérides y el tiempo, y usa **Vista previa**.
3. **Widgets Recalbox** (desafío, recompensas, salud): vuelve a ejecutar el **Modo 9** de la caja de herramientas de PC para que `dmd_rbwidgets` quede instalado en tu Recalbox (y reiníciala cuando se ofrezca). Los datos aparecen en menos de 2 minutos.
4. **Los fondos de las citas y de los widgets Recalbox** los escribe el firmware en la tarjeta SD al primer uso si faltan; tus propios archivos nunca se sobrescriben.
5. **Varias Recalbox**: en la página *Wi-Fi* introduce todas las IP separadas por comas y deja *Destino = Automático*; ejecuta el Modo 9 una vez por Recalbox (la caja de herramientas acepta la lista).
6. **Botón físico** (opcional): cablealo entre GPIO 21 y GND y elige las acciones en la página *Botón*.
7. Si notaste que el **modo solo widgets o el disparador olvidaban su valor tras reiniciar**, era un error corregido en esta versión: ajústalos una vez más y guarda.
"""),
}

def readme(name):
    lang = lang_of(name); L = B.T[lang]; w = W[lang]
    s = main_file(name).replace("\r\n", "\n")
    lines = s.split("\n")
    k = [i for i, l in enumerate(lines) if l.startswith("## ")]
    iw = next(i for i in k if lines[i].startswith("## 🎬")); iw_end = next(i for i in k if i > iw)
    ik = next(i for i in k if re.match(r"## (Key features|Fonctionnalités clés|Características clave)", lines[i])); ik_end = next(i for i in k if i > ik)
    # lignes d'images (plaquettes) conservees apres les fonctionnalites cles
    keep = [l for l in lines[ik:ik_end] if l.startswith("<p align=\"center\"><img src=\"medias/marketing/")]
    imgs = " ".join('<img src="medias/widgets/%s/%s.png" width="150" alt="%s">' % (lang, n, n) for n in ("date", "weather", "ephemeris", "rb_challenge_top", "rb_rewards_1", "rb_health", "qcm_question"))
    news = B.block_news(L, lang)
    news = news.replace(L["news_h"], L["news_h"].replace("v2.0", "v2.64"))
    key_txt = B.block_key(L, lang); qh = B.QUOTES[lang]["h"]; i0 = key_txt.index(qh); i1 = key_txt.index(L["both_h"]); key = (key_txt[:i0] + key_txt[i1:]).split("\n")   # le detail des citations est dans la section dediee
    new_plaq = '<p align="center"><img src="medias/marketing/%s" alt="%s" width="720"></p>' % (w["plaq"], w["plaq_alt"])
    out = lines[:iw] + news.split("\n") + lines[iw_end:ik] + key + keep + [new_plaq, "", "---", ""] + lines[ik_end:]
    t = "\n".join(out)
    t = re.sub(r"firmware-v2\.64-blueviolet", "firmware-v%s-blueviolet" % V, t, 1); t = t.replace('alt="Firmware: v2.64"', 'alt="Firmware: v%s"' % V, 1)
    # nouvelle section avant « 600-GIF pack »
    m = re.search(r"^## (The 600-GIF pack|Le pack de 600 GIFs|El pack de 600 GIFs)", t, re.M)
    if not m: m = re.search(r"^## .*600", t, re.M)
    sec = w["h"] + "\n\n" + (w["body"] % {"v": V, "imgs": imgs}).replace("\\\\|", "\\|") + "\n---\n\n"
    t = t[:m.start()] + sec + t[m.start():]
    # sommaire : entree + renumerotation
    toc_i = [i for i, l in enumerate(t.split("\n")) if re.match(r"^\d+\. \[", l)]
    tl = t.split("\n")
    idx8 = next(i for i in toc_i if re.search(r"600", tl[i]))   # avant « 600 GIFs »
    tl.insert(idx8, "0. [%s](#%s)" % (w["toc"], w["anchor"]))
    n = 1
    for i, l in enumerate(tl):
        if re.match(r"^\d+\. \[", l): tl[i] = re.sub(r"^\d+\.", "%d." % n, l); n += 1
    t = "\n".join(tl)
    # config.ini
    t = re.sub(r"^recalbox_ip=.*$", w["cfg_lines"], t, 1, re.M)
    t = t.replace("TZ=CET-1CEST,M3.5.0,M10.5.0/3\n```", "TZ=CET-1CEST,M3.5.0,M10.5.0/3\n" + w["cfg_extra"] + "\n```", 1)
    # pages web
    m = re.search(r"^\*\*💿 .*$", t, re.M)
    if m: t = t[:m.start()] + w["web"] + "\n" + t[m.start():]
    # SD
    t = t.replace("├── playlists/", w["sd"] + "\n├── playlists/", 1)
    return t

def prepend(name, entry, marker_re):
    s = main_file(name).replace("\r\n", "\n"); h, body = entry
    m = re.search(marker_re, s, re.M)
    return s[:m.start()] + h + "\n" + body + "\n" + s[m.start():]

def main():
    for n in ("README.md", "README.fr.md", "README.es.md"):
        open(os.path.join(OUT, n), "w", encoding="utf-8", newline="\n").write(readme(n)); print("ok", n)
    for n in ("CHANGELOG.md", "CHANGELOG.fr.md", "CHANGELOG.es.md"):
        open(os.path.join(OUT, n), "w", encoding="utf-8", newline="\n").write(prepend(n, CH[lang_of(n)], r"^## 20\d\d-")); print("ok", n)
    for n in ("UPGRADING.md", "UPGRADING.fr.md", "UPGRADING.es.md"):
        s = main_file(n).replace("\r\n", "\n"); h, body = UP[lang_of(n)]
        m = re.search(r"^## ", s, re.M)
        open(os.path.join(OUT, n), "w", encoding="utf-8", newline="\n").write(s[:m.start()] + h + "\n" + body + "\n" + s[m.start():]); print("ok", n)

if __name__ == "__main__":
    main()
