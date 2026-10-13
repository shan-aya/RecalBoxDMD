# -*- coding: utf-8 -*-
# build_readme_v3.py -- fabrique les BROUILLONS README_v3_draft.md / .fr.md / .es.md : memes fichiers que README*.md, avec
#   - la section « Nouveautes » remplacee par « Nouveautes depuis la v2.0 » + les deux univers qui se melangent,
#   - la section « Fonctionnalites cles » remplacee par un tableau a DEUX COLONNES (playlist de GIF | widgets) + une ligne « pour les deux ».
# Rien n'est ecrase : les README d'origine restent intacts. Illustrations : medias/widgets/ (rendus simules, voir promo_widgets.py).
import os, re, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
V = "3.x"   # a fixer a la publication (firmware public)

def img(lang, name, w=300, alt=""):
    return '<img src="medias/widgets/%s/%s.png" width="%d" alt="%s">' % (lang, name, w, alt) if lang else '<img src="medias/widgets/%s.png" width="%d" alt="%s">' % (name, w, alt)
def amb(name, w=145, alt=""): return '<img src="medias/widgets/amb_%s.png" width="%d" alt="%s">' % (name, w, alt)

T = {
"en": dict(
 news_h="## 🎬 What's new since RawEdition v2.0",
 news=[
  "- 👉 **[Visual overview (interactive page)](https://shan-aya.github.io/RecalBoxDMD/promo/rawedition_infographic_en.html)**",
  "",
  "RawEdition v2.0 was a marquee: a logo or a GIF per game. **It is now two worlds in one panel — and you mix them as you like:**",
  "",
  "- 🎬 **GIF playlist** — your marquees, your 600-GIF attract mode, the in-game overlays (everything you already know).",
  "- 🧩 **Widgets** — a new family of live, animated screens: **clock, date, ephemeris, countdown, ambiances, weather, statistics, quotes & quizzes, and three Recalbox widgets** (challenge, rewards, health), all on a sky that follows the real sun and the weather.",
  "",
  "### 🔀 Mix them at will",
  "",
  "- Each widget is **off**, **in place of the clock**, or **in addition to it**, with its own duration — all set from the *Widgets* web page.",
  "- Widgets appear **every N GIFs** or **every N minutes**, in a fixed or random order; you can even pick how many extras are drawn at random.",
  "- **Widgets-only mode**: no GIF at all — the panel chains your widgets non-stop (a living desk clock). Playlist-only? Just switch every widget off. Anything in between works.",
 ],
 key_h="## Key features",
 col_gif="🎬 GIF playlist &amp; marquee", col_wid="🧩 Widgets &amp; live screens",
 gif=[
  "- ⚡ **raw565 engine** — 5–15 ms per game, 8 KB of RAM, even on a 30,000-game MAME fullset (no freeze, no black screen).",
  "- 🖼️ **Still *and* animated marquees**, per game or per system; fallback images (4 included, or your own).",
  "- 🎯 **Mask system** for huge collections: a cached default image shows while the real one decodes.",
  "- 🧮 **Bigram game cache** — near-instant lookups, no directory listing at run time.",
  "- 📦 **~600 free retro GIFs** and a **Playlist tab** to build your own attract-mode rotations.",
  "- 🏆 **In-game overlays** — Hi-Score, Game Info, RetroAchievements and the Recalbox monthly Challenge, alternating with the marquee while you play.",
  "- 🎨 **The DMD follows your Recalbox theme** — system logos change with the active theme, language and region, on the fly.",
  "- 🕹️ **10 pixel-art clock themes** (Mario, Pac-Man, Tetris, Space Invaders…).",
  "- 🖥️ **One-click PC Toolkit** (FR/EN/ES) builds the whole SD card; **Web Installer** flashes the ESP32 from your browser.",
 ],
 wid_intro="Every screen is drawn on a **sky that follows the real sunrise/sunset of your location and the live weather** (sun, moon, clouds, rain, snow, storm).",
 wid=[
  ("📅 **Date** — a calendar card with the weekday; Sundays and public holidays in colour.", "date"),
  ("🌦️ **Weather** — temperature, min/max arrows, long place names scroll back and forth.", "weather"),
  ("🌅 **Ephemeris** — sunrise, sunset, day length and the **moon phase**.", "ephemeris"),
  ("⏳ **Countdown** — days left before your own events (Christmas, birthdays…).", "countdown"),
  ("📊 **Recalbox stats** — games launched today / in total, most played game and system.", "stats"),
  ("💬 **Quotes &amp; quizzes** — themes of your choice, **illustrated backgrounds** for quizzes, the right answer blinks then stays on screen.", "quote"),
 ],
 amb_line="🌀 **8 ambiances** — plasma, rain, stars, Game of Life, liquid, sand, **sand 2** (two-colour layers) and a **lava lamp**; colours are yours to choose.",
 clk_line="🕰️ **5 new animated clocks** — the time over **Plasma**, **Life**, **Stars**, **Rain** or **Lava**, on top of the 10 pixel-art themes.",
 rb_h="🕹️ **Three Recalbox widgets**, fed by a small script installed on your Recalbox:",
 rb=[("**Challenge** — current challenge, days left, **top 3 with ▲▼ moves**, then your rank and GGs.", "rb_challenge_top"),
     ("**Rewards** — what you can win (avatar, badge, title) and how.", "rb_rewards_1"),
     ("**Health** — temperature, power, clock, network, disk and memory lights + key figures.", "rb_health")],
 both_h="### ✨ New for everything",
 both=[
  "- 🔁 **Several Recalbox, one DMD** — list up to 4 IPs: when the active one is switched off, the DMD **switches by itself** to the next one that answers (or pick a target in the web page). The PC Toolkit accepts several IPs too.",
  "- 🔘 **Physical button** (GPIO 21) — short, double, long and very-long press, each mapped to an action of your choice (next GIF, clock, pause, brightness, info screen, reboot…) from a web page.",
  "- 🎮 **Recalbox native DMD mode & Visual Pinball** — EmulationStation can drive the panel directly; pinball tables show their DMD.",
  "- ⬆️ **Updates from GitHub** straight from the PC Toolkit, and a **safer `config.ini`** (atomic writes, protection against empty-page saves).",
 ],
 note="<sub>Widget pictures are **simulated renders** of the 128×32 panel, drawn with the firmware's own drawing routines.</sub>",
),
"fr": dict(
 news_h="## 🎬 Les nouveautés depuis RawEdition v2.0",
 news=[
  "- 👉 **[Aperçu visuel (page interactive)](https://shan-aya.github.io/RecalBoxDMD/promo/rawedition_infographic_fr.html)**",
  "",
  "RawEdition v2.0 était un marquee : un logo ou un GIF par jeu. **C'est maintenant deux univers sur le même panneau — que vous mélangez à volonté :**",
  "",
  "- 🎬 **Playlist de GIF** — vos marquees, votre mode attract de 600 GIF, les overlays en jeu (tout ce que vous connaissez déjà).",
  "- 🧩 **Widgets** — une nouvelle famille d'écrans vivants et animés : **horloge, date, éphéméride, compte à rebours, ambiances, météo, statistiques, citations et quiz, et trois widgets Recalbox** (challenge, récompenses, santé), tous sur un ciel qui suit le vrai soleil et la météo.",
  "",
  "### 🔀 Mélangez-les à volonté",
  "",
  "- Chaque widget est **désactivé**, **à la place de l'horloge**, ou **en plus d'elle**, avec sa propre durée — le tout depuis la page web *Widgets*.",
  "- Les widgets apparaissent **tous les N GIF** ou **toutes les N minutes**, dans un ordre fixe ou aléatoire ; vous choisissez même combien de widgets « en plus » sont tirés au hasard.",
  "- **Mode widgets seuls** : aucun GIF — le panneau enchaîne vos widgets en continu (une horloge de bureau vivante). Playlist seule ? Désactivez simplement tous les widgets. Tout ce qui est entre les deux fonctionne.",
 ],
 key_h="## Fonctionnalités clés",
 col_gif="🎬 Playlist de GIF &amp; marquee", col_wid="🧩 Widgets &amp; écrans vivants",
 gif=[
  "- ⚡ **Moteur raw565** — 5–15 ms par jeu, 8 Ko de RAM, même sur un fullset MAME de 30 000 jeux (ni gel, ni écran noir).",
  "- 🖼️ **Marquees fixes *et* animés**, par jeu ou par système ; images de repli (4 fournies, ou la vôtre).",
  "- 🎯 **Système de masque** pour les très grosses collections : une image par défaut en cache s'affiche pendant que la vraie se décode.",
  "- 🧮 **Cache bigramme** — recherches quasi instantanées, aucun listage de dossier à l'exécution.",
  "- 📦 **~600 GIF rétro gratuits** et un **onglet Playlist** pour composer vos propres rotations attract.",
  "- 🏆 **Overlays en jeu** — Hi-Score, Infos du jeu, RetroAchievements et Challenge mensuel Recalbox, en alternance avec le marquee pendant la partie.",
  "- 🎨 **Le DMD suit votre thème Recalbox** — les logos de systèmes changent avec le thème, la langue et la région, à la volée.",
  "- 🕹️ **10 thèmes d'horloge pixel-art** (Mario, Pac-Man, Tetris, Space Invaders…).",
  "- 🖥️ **Boîte à outils PC en un clic** (FR/EN/ES) qui construit toute la carte SD ; **Web Installer** pour flasher l'ESP32 depuis le navigateur.",
 ],
 wid_intro="Chaque écran est dessiné sur un **ciel qui suit le vrai lever/coucher du soleil de votre lieu et la météo en direct** (soleil, lune, nuages, pluie, neige, orage).",
 wid=[
  ("📅 **Date** — une carte de calendrier avec le jour de la semaine ; dimanches et jours fériés en couleur.", "date"),
  ("🌦️ **Météo** — température, flèches min/max, les noms de lieu trop longs défilent en va-et-vient.", "weather"),
  ("🌅 **Éphéméride** — lever, coucher, durée du jour et **phase de la lune**.", "ephemeris"),
  ("⏳ **Compte à rebours** — jours restants avant vos événements (Noël, anniversaires…).", "countdown"),
  ("📊 **Stats Recalbox** — parties lancées aujourd'hui / au total, jeu et système les plus joués.", "stats"),
  ("💬 **Citations &amp; quiz** — les thèmes de votre choix, **fonds illustrés** pour les quiz, la bonne réponse clignote puis reste affichée.", "quote"),
 ],
 amb_line="🌀 **8 ambiances** — plasma, pluie, étoiles, jeu de la vie, liquide, sable, **sable 2** (couches de deux couleurs) et **lampe à lave** ; les couleurs sont à vous.",
 clk_line="🕰️ **5 nouvelles horloges animées** — l'heure sur **Plasma**, **Life**, **Stars**, **Rain** ou **Lava**, en plus des 10 thèmes pixel-art.",
 rb_h="🕹️ **Trois widgets Recalbox**, alimentés par un petit script installé sur votre Recalbox :",
 rb=[("**Challenge** — challenge en cours, jours restants, **top 3 avec mouvements ▲▼**, puis votre rang et vos GG.", "rb_challenge_top"),
     ("**Récompenses** — ce que vous pouvez gagner (avatar, badge, titre) et comment.", "rb_rewards_1"),
     ("**Santé** — voyants température, alimentation, horloge, réseau, disque, mémoire + chiffres clés.", "rb_health")],
 both_h="### ✨ Nouveau pour tout le monde",
 both=[
  "- 🔁 **Plusieurs Recalbox, un seul DMD** — listez jusqu'à 4 IP : quand la Recalbox active est éteinte, le DMD **bascule seul** sur la suivante qui répond (ou choisissez une cible dans la page web). La boîte à outils PC accepte aussi plusieurs IP.",
  "- 🔘 **Bouton physique** (GPIO 21) — appui court, double, long et très long, chacun associé à l'action de votre choix (GIF suivant, horloge, pause, luminosité, écran d'infos, redémarrage…) depuis une page web.",
  "- 🎮 **Mode DMD natif Recalbox &amp; Visual Pinball** — EmulationStation peut piloter directement le panneau ; les tables de flipper affichent leur DMD.",
  "- ⬆️ **Mises à jour depuis GitHub** directement dans la boîte à outils PC, et un **`config.ini` plus sûr** (écritures atomiques, protection contre l'enregistrement d'une page vide).",
 ],
 note="<sub>Les images de widgets sont des **rendus simulés** du panneau 128×32, dessinés avec les propres routines de dessin du firmware.</sub>",
),
"es": dict(
 news_h="## 🎬 Novedades desde RawEdition v2.0",
 news=[
  "- 👉 **[Vista general visual (página interactiva)](https://shan-aya.github.io/RecalBoxDMD/promo/rawedition_infographic_es.html)**",
  "",
  "RawEdition v2.0 era un marquee: un logo o un GIF por juego. **Ahora son dos mundos en el mismo panel — y los mezclas a tu gusto:**",
  "",
  "- 🎬 **Lista de GIF** — tus marquees, tu modo attract de 600 GIF, los overlays en juego (todo lo que ya conoces).",
  "- 🧩 **Widgets** — una nueva familia de pantallas vivas y animadas: **reloj, fecha, efemérides, cuenta atrás, ambientes, tiempo, estadísticas, citas y quiz, y tres widgets Recalbox** (desafío, recompensas, salud), todos sobre un cielo que sigue el sol real y el tiempo.",
  "",
  "### 🔀 Mézclalos a tu gusto",
  "",
  "- Cada widget está **desactivado**, **en lugar del reloj** o **además de él**, con su propia duración — todo desde la página web *Widgets*.",
  "- Los widgets aparecen **cada N GIF** o **cada N minutos**, en orden fijo o aleatorio; incluso eliges cuántos widgets «adicionales» se sortean.",
  "- **Modo solo widgets**: ningún GIF — el panel encadena tus widgets sin parar (un reloj de escritorio vivo). ¿Solo lista? Desactiva todos los widgets. Todo lo intermedio funciona.",
 ],
 key_h="## Características clave",
 col_gif="🎬 Lista de GIF y marquee", col_wid="🧩 Widgets y pantallas vivas",
 gif=[
  "- ⚡ **Motor raw565** — 5–15 ms por juego, 8 KB de RAM, incluso con un fullset MAME de 30 000 juegos (sin bloqueos ni pantalla negra).",
  "- 🖼️ **Marquees fijos *y* animados**, por juego o por sistema; imágenes de reserva (4 incluidas, o la tuya).",
  "- 🎯 **Sistema de máscara** para colecciones enormes: una imagen por defecto en caché se muestra mientras se decodifica la real.",
  "- 🧮 **Caché bigrama** — búsquedas casi instantáneas, sin listar carpetas en ejecución.",
  "- 📦 **~600 GIF retro gratis** y una **pestaña Lista** para crear tus propias rotaciones attract.",
  "- 🏆 **Overlays en juego** — Hi-Score, Info del juego, RetroAchievements y el Desafío mensual de Recalbox, alternando con el marquee mientras juegas.",
  "- 🎨 **El DMD sigue tu tema de Recalbox** — los logos de sistemas cambian con el tema, el idioma y la región, al vuelo.",
  "- 🕹️ **10 temas de reloj pixel-art** (Mario, Pac-Man, Tetris, Space Invaders…).",
  "- 🖥️ **Caja de herramientas de PC en un clic** (FR/EN/ES) que construye toda la tarjeta SD; **Web Installer** para flashear el ESP32 desde el navegador.",
 ],
 wid_intro="Cada pantalla se dibuja sobre un **cielo que sigue el amanecer/atardecer real de tu lugar y el tiempo en directo** (sol, luna, nubes, lluvia, nieve, tormenta).",
 wid=[
  ("📅 **Fecha** — una tarjeta de calendario con el día de la semana; domingos y festivos en color.", "date"),
  ("🌦️ **Tiempo** — temperatura, flechas mín/máx, los nombres largos de lugar se desplazan de ida y vuelta.", "weather"),
  ("🌅 **Efemérides** — salida, puesta, duración del día y **fase de la luna**.", "ephemeris"),
  ("⏳ **Cuenta atrás** — días que faltan para tus eventos (Navidad, cumpleaños…).", "countdown"),
  ("📊 **Estadísticas Recalbox** — partidas de hoy / totales, juego y sistema más jugados.", "stats"),
  ("💬 **Citas y quiz** — los temas que elijas, **fondos ilustrados** para los quiz, la respuesta correcta parpadea y se queda en pantalla.", "quote"),
 ],
 amb_line="🌀 **8 ambientes** — plasma, lluvia, estrellas, juego de la vida, líquido, arena, **arena 2** (capas de dos colores) y **lámpara de lava**; los colores los eliges tú.",
 clk_line="🕰️ **5 nuevos relojes animados** — la hora sobre **Plasma**, **Life**, **Stars**, **Rain** o **Lava**, además de los 10 temas pixel-art.",
 rb_h="🕹️ **Tres widgets Recalbox**, alimentados por un pequeño script instalado en tu Recalbox:",
 rb=[("**Desafío** — desafío en curso, días restantes, **top 3 con movimientos ▲▼**, luego tu puesto y tus GG.", "rb_challenge_top"),
     ("**Recompensas** — lo que puedes ganar (avatar, insignia, título) y cómo.", "rb_rewards_1"),
     ("**Salud** — luces de temperatura, alimentación, reloj, red, disco, memoria + cifras clave.", "rb_health")],
 both_h="### ✨ Nuevo para todo",
 both=[
  "- 🔁 **Varias Recalbox, un solo DMD** — lista hasta 4 IP: cuando la Recalbox activa se apaga, el DMD **cambia solo** a la siguiente que responde (o elige un destino en la página web). La caja de herramientas de PC también acepta varias IP.",
  "- 🔘 **Botón físico** (GPIO 21) — pulsación corta, doble, larga y muy larga, cada una asociada a la acción que elijas (GIF siguiente, reloj, pausa, brillo, pantalla de info, reinicio…) desde una página web.",
  "- 🎮 **Modo DMD nativo de Recalbox y Visual Pinball** — EmulationStation puede manejar el panel directamente; las mesas de pinball muestran su DMD.",
  "- ⬆️ **Actualizaciones desde GitHub** directamente en la caja de herramientas de PC, y un **`config.ini` más seguro** (escrituras atómicas, protección contra guardar una página vacía).",
 ],
 note="<sub>Las imágenes de widgets son **renders simulados** del panel 128×32, dibujados con las propias rutinas de dibujo del firmware.</sub>",
),
}

QUOTES = {
 "en": {
  "h": "### 💬 The Quotes widget in detail",
  "lines": [
   "**A theme = one text file, one quote per line.** Four line formats, all in the same file:",
   "",
   "| Line | What the panel shows |",
   "|---|---|",
   "| `Fortune text` | the text, centred and wrapped |",
   "| `Text \\| Author` | the quote, then the author |",
   "| `Question ? \\| Answer` | a riddle or joke: the answer is revealed after a pause |",
   "| `Question ? \\| A / B / C \\| 3` | a **multiple-choice quiz**: 3 choices (red / white / green), a countdown bar with the seconds, then the right answer blinks and **stays on screen** |",
   "",
   "- 📚 **Built-in themes** per language — fortune cookies, famous quotes and a retro-gaming quiz (plus jokes in French); *Restore* brings them back at any time.",
   "- ✍️ **Create your own**: in the *Widgets → Quotes* web page, write a new theme, edit or delete one, or **import a `.txt` file** (up to 64 KB per theme; accents are converted automatically, the font has none). You can also drop `.txt` files into `/widgets/quotes/<lang>/` on the SD card. Themes are listed per language and you pick which ones play.",
   "- 🖼️ **Illustrated backgrounds**: any 128×32 picture in raw565 format named like the theme (`/widgets/quotes/bg/<theme>.raw565`, 8,192 bytes) becomes its background; an optional `<theme>.col` file sets the text colours, shadow or outline, brightness and the usable text window. Built-in names (quiz, jokes, riddles, famous quotes, fortune cookie) pick a matching background automatically.",
   "- 🔢 The widget **duration is a number of quotes** played in a row."
  ],
  "pics": [
   "qcm_question",
   "qcm_answer",
   "quote_famous"
  ]
 },
 "fr": {
  "h": "### 💬 Le widget Citations en détail",
  "lines": [
   "**Un thème = un fichier texte, une citation par ligne.** Quatre formats de ligne, dans le même fichier :",
   "",
   "| Ligne | Ce que montre le panneau |",
   "|---|---|",
   "| `Texte du biscuit` | le texte, centré et à la ligne |",
   "| `Texte \\| Auteur` | la citation, puis l'auteur |",
   "| `Question ? \\| Réponse` | une devinette ou une blague : la réponse est révélée après une pause |",
   "| `Question ? \\| A / B / C \\| 3` | un **quiz à choix multiples** : 3 choix (rouge / blanc / vert), une barre de décompte avec les secondes, puis la bonne réponse clignote et **reste affichée** |",
   "",
   "- 📚 **Thèmes intégrés** par langue — biscuits chinois, citations célèbres et quiz rétro-gaming (et des blagues en français) ; *Restaurer* les remet quand vous voulez.",
   "- ✍️ **Créez les vôtres** : dans la page web *Widgets → Citations*, écrivez un nouveau thème, modifiez ou supprimez-en un, ou **importez un fichier `.txt`** (64 Ko max par thème ; les accents sont convertis automatiquement, la police n'en a pas). Vous pouvez aussi déposer des `.txt` dans `/widgets/quotes/<langue>/` sur la carte SD. Les thèmes sont listés par langue et vous choisissez ceux qui passent.",
   "- 🖼️ **Fonds illustrés** : toute image 128×32 au format raw565 nommée comme le thème (`/widgets/quotes/bg/<thème>.raw565`, 8 192 octets) devient son fond ; un fichier optionnel `<thème>.col` règle les couleurs du texte, l'ombre ou le contour, la luminosité et la zone de texte utile. Les noms intégrés (quiz, blagues, devinettes, citations célèbres, biscuit chinois) choisissent automatiquement un fond adapté.",
   "- 🔢 La **durée du widget est un nombre de citations** jouées d'affilée."
  ],
  "pics": [
   "qcm_question",
   "qcm_answer",
   "quote_famous"
  ]
 },
 "es": {
  "h": "### 💬 El widget de Citas en detalle",
  "lines": [
   "**Un tema = un archivo de texto, una cita por línea.** Cuatro formatos de línea, en el mismo archivo:",
   "",
   "| Línea | Lo que muestra el panel |",
   "|---|---|",
   "| `Texto de la galleta` | el texto, centrado y ajustado |",
   "| `Texto \\| Autor` | la cita, luego el autor |",
   "| `Pregunta ? \\| Respuesta` | una adivinanza o un chiste: la respuesta se revela tras una pausa |",
   "| `Pregunta ? \\| A / B / C \\| 3` | un **quiz de opción múltiple**: 3 opciones (rojo / blanco / verde), una barra de cuenta atrás con los segundos, y la respuesta correcta parpadea y **se queda en pantalla** |",
   "",
   "- 📚 **Temas integrados** por idioma — galletas de la fortuna, citas célebres y un quiz retro-gaming (y chistes en francés); *Restaurar* los recupera cuando quieras.",
   "- ✍️ **Crea los tuyos**: en la página web *Widgets → Citas*, escribe un tema nuevo, edita o borra uno, o **importa un archivo `.txt`** (64 KB máx. por tema; los acentos se convierten solos, la fuente no los tiene). También puedes copiar `.txt` en `/widgets/quotes/<idioma>/` de la tarjeta SD. Los temas se listan por idioma y eliges los que se reproducen.",
   "- 🖼️ **Fondos ilustrados**: cualquier imagen 128×32 en formato raw565 con el nombre del tema (`/widgets/quotes/bg/<tema>.raw565`, 8 192 bytes) pasa a ser su fondo; un archivo opcional `<tema>.col` ajusta los colores del texto, la sombra o el contorno, el brillo y la zona útil de texto. Los nombres integrados (quiz, chistes, adivinanzas, citas célebres, galleta) eligen un fondo adecuado automáticamente.",
   "- 🔢 La **duración del widget es un número de citas** seguidas."
  ],
  "pics": [
   "qcm_question",
   "qcm_answer",
   "quote_famous"
  ]
 }
}

def block_quotes(lang):
    Q = QUOTES[lang]
    return "\n".join([Q["h"], ""] + Q["lines"] + ["", "<p>" + " ".join('<img src="medias/widgets/%s/%s.png" width="300" alt="%s">' % (lang, n, n) for n in Q["pics"]) + "</p>", ""])

def block_news(L, lang):
    return "\n".join([L["news_h"], ""] + L["news"] + ["", "---", ""])

def block_key(L, lang):
    o = [L["key_h"], "", '<table>', '<tr><th width="42%%" align="left">%s</th><th width="58%%" align="left">%s</th></tr>' % (L["col_gif"], L["col_wid"]), '<tr><td valign="top">', ""]
    o += L["gif"] + ["", '</td><td valign="top">', "", L["wid_intro"], ""]
    # petite grille d'images + legende
    for txt, name in L["wid"]:
        o.append("- " + txt)
    o += ["", '<p>' + " ".join(img(lang, n, 215, n) for _, n in L["wid"]) + '</p>', "", "- " + L["amb_line"], "",
          '<p>' + " ".join(amb(n, 105, n) for n in ("plasma", "rain", "stars", "life", "liquid", "sand1", "sand2", "lava")) + '</p>', "",
          "- " + L["clk_line"], "",
          '<p>' + " ".join('<img src="medias/widgets/clk_%s.png" width="105" alt="%s">' % (n, n) for n in ("plasma", "life", "stars", "rain", "lava")) + '</p>', "", L["rb_h"], ""]
    for txt, name in L["rb"]:
        o.append("  - " + txt)
    o += ["", '<p>' + img(lang, "rb_challenge_top", 215, "challenge") + " " + img(lang, "rb_challenge_me", 215, "rank") + " " + img(lang, "rb_rewards_1", 215, "rewards") + " " + img(lang, "rb_health", 215, "health") + '</p>', "", '</td></tr>', '</table>', ""]
    o += [block_quotes(lang), L["both_h"], ""] + L["both"] + ["", L["note"], ""]
    return "\n".join(o)

def build(src, dst, lang):
    L = T[lang]
    lines = open(os.path.join(D, src), encoding="utf-8").read().split("\n")
    def find(pref, start=0):
        for i in range(start, len(lines)):
            if lines[i].startswith(pref): return i
        raise SystemExit("introuvable: " + pref)
    a = find("## 🎬"); b = find("## ", a + 1)            # nouveautes : [a, b[
    c = find("## ", find("## ", b + 1) if False else 0)
    # sections : trouver « Key features » (3e section niveau 2 apres le sommaire)
    k = [i for i, l in enumerate(lines) if l.startswith("## ")]
    keyi = k[3]   # 0 nouveautes, 1 what is this, 2 sommaire, 3 key features
    keyend = k[4]
    head = lines[:a]; mid = lines[b:keyi]; tail = lines[keyend:]
    head = [re.sub(r"RawEdition(%20| )v2\.0", lambda m: "RawEdition" + m.group(1) + "v" + V, l) for l in head]
    out = head + block_news(L, lang).split("\n") + mid + block_key(L, lang).split("\n") + ["---", ""] + tail
    open(os.path.join(D, dst), "w", encoding="utf-8", newline="\n").write("\n".join(out))
    print("ok", dst, len(out), "lignes")

if __name__ == "__main__":
    build("README.md", "README_v3_draft.md", "en")
    build("README.fr.md", "README_v3_draft.fr.md", "fr")
    build("README.es.md", "README_v3_draft.es.md", "es")
