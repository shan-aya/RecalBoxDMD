# -*- coding: utf-8 -*-
# build_home_v3.py -- BROUILLON de la nouvelle page d'accueil du projet (GitHub Pages, docs/index.html de `main`) :
#   - deux colonnes : « Playlist de GIF » (les sections existantes) | « Widgets » (les nouveautes depuis la v2.0) ;
#   - une section « les deux univers se melangent » et une section « nouveau pour tout le monde » en pleine largeur ;
#   - le reste de la page (overlays, theme Recalbox, mode natif, flippers, OTA, cadre, videos) est conserve tel quel.
# Source : docs/index.html de `main` (passe en argument, defaut : lu par `git show main:docs/index.html`). Sortie : docs/index_v3_draft.html
# Illustrations : docs/media/widgets/ (rendus SIMULES, voir promo_widgets.py ; copiees par ce script depuis ../medias/widgets).
import os, re, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); RB = os.path.join(HERE, "..")
REPO = os.path.abspath(os.path.join(RB, "..", ".."))   # racine du depot (worktree)
OUT = os.path.join(RB, "docs", "index_v3_draft.html")
MED = os.path.join(RB, "docs", "media", "widgets")

src = open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 else subprocess.run(["git", "-C", REPO, "show", "main:docs/index.html"], capture_output=True, check=True).stdout.decode("utf-8")

LANGS = ("fr", "en", "es")
DEP = ["date", "weather", "ephemeris", "countdown", "quote_famous", "qcm_question", "qcm_answer", "rb_challenge_top", "rb_challenge_me", "rb_rewards_1", "rb_health", "wx_clear", "wx_part", "wx_night", "wx_rain", "wx_snow", "wx_storm"]
INDEP = ["amb_plasma", "amb_rain", "amb_stars", "amb_life", "amb_liquid", "amb_sand1", "amb_sand2", "amb_lava", "clk_plasma", "clk_life", "clk_stars", "clk_rain", "clk_lava"]

def img(name, glow="glow-b"):
    if name in INDEP: return '<figure class="shot %s"><img src="media/widgets/%s.png" data-i18n-alt="w.alt" alt="" loading="lazy"></figure>' % (glow, name)
    return '<figure class="shot %s"><img src="media/widgets/fr/%s.png" data-img="%s" data-i18n-alt="w.alt" alt="" loading="lazy"></figure>' % (glow, name, name)
def grid(cls, names, glow): return '<div class="%s">' % cls + "".join(img(n, glow) for n in names) + "</div>"
NEWTAG = '<span class="newtag" data-i18n="new.label">Nouveauté</span>'
def sec(color, key, body, glow=""):
    badge = NEWTAG if key == "all" else ""
    return (('<section class="feat">\n    <span class="eyebrow" style="color:var(%s)" data-i18n="%s.eyebrow"></span>' + badge + '\n    <h2 data-i18n="%s.h2"></h2>\n    <p data-i18n="%s.p"></p>\n    %s\n  </section>') % (color, key, key, key, body))

# ---------- blocs HTML nouveaux ----------
MIX = sec("--led-green", "mix", '<div class="chips"><span class="chip" data-i18n="mix.c1"></span><span class="chip" data-i18n="mix.c2"></span><span class="chip" data-i18n="mix.c3"></span><span class="chip" data-i18n="mix.c4"></span></div>')
COL_WID = "\n".join([
  sec("--led-blue", "w1", grid("grid1", ["date", "weather", "ephemeris", "countdown"], "glow-b") + '<p class="cap" data-i18n="w1.cap"></p>'),
  sec("--amber", "w2", grid("grid2", ["wx_clear", "wx_part", "wx_night", "wx_rain", "wx_snow", "wx_storm"], "glow-a")),
  sec("--led-green", "w3", grid("grid1", ["qcm_question", "qcm_answer", "quote_famous"], "glow-g") + '<div class="chips"><span class="chip" data-i18n="w3.c1"></span><span class="chip" data-i18n="w3.c2"></span><span class="chip" data-i18n="w3.c3"></span><span class="chip" data-i18n="w3.c4"></span></div><p class="cap" data-i18n="w3.p2"></p>'),
  sec("--led-red", "w4", grid("grid2", ["amb_plasma", "amb_rain", "amb_stars", "amb_life", "amb_liquid", "amb_sand1", "amb_sand2", "amb_lava"], "glow-r")),
  sec("--led-green", "w6", grid("grid1", ["rb_challenge_top", "rb_challenge_me", "rb_rewards_1", "rb_health"], "glow-g")),
])
W5 = sec("--led-blue", "w5", grid("grid2", ["clk_plasma", "clk_life", "clk_stars", "clk_rain", "clk_lava"], "glow-b"))
ALL = sec("--amber", "all", '<ul class="bul"><li data-i18n="all.l1"></li><li data-i18n="all.l2"></li><li data-i18n="all.l3"></li><li data-i18n="all.l4"></li></ul>')

# ---------- textes ----------
TXT = {
"fr": {
 "tag": "Un cadre lumineux autonome qui anime votre intérieur — des GIFs rétro en rotation, des widgets vivants (météo, date, citations, ambiances…), une horloge qui change d'habillage. Connectez-le en WiFi à n'importe quelle Recalbox et il devient aussi son marquee numérique.",
 "col.gif": "🎬 Playlist de GIF", "col.wid": "🧩 Widgets &amp; écrans vivants", "w.alt": "Rendu simulé du panneau LED 128×32.",
 "mix.eyebrow": "Deux univers, un panneau", "mix.h2": "Playlist de GIF + widgets : mélangez-les à volonté",
 "mix.p": "Le panneau sait jouer vos GIFs <strong>et</strong> afficher des écrans vivants — et vous décidez du dosage, depuis la page web : chaque widget est désactivé, <strong>à la place de l'horloge</strong> ou <strong>en plus d'elle</strong>, avec sa propre durée ; ils passent tous les N GIFs ou toutes les N minutes, dans l'ordre ou au hasard.",
 "mix.c1": "Playlist seule", "mix.c2": "Widgets entre les GIFs", "mix.c3": "Widgets seuls, sans GIF", "mix.c4": "Tout ce qui est entre les deux",
 "w1.eyebrow": "Widgets", "w1.h2": "Date, météo, éphéméride, compte à rebours",
 "w1.p": "Une carte de calendrier (dimanches et fériés en couleur), la météo avec flèches min/max, lever/coucher du soleil et phase de la lune, les jours qui restent avant vos événements. Tout est posé sur un ciel vivant.",
 "w1.cap": "Rendus simulés du panneau 128×32",
 "w2.eyebrow": "Météo", "w2.h2": "Un ciel qui suit le temps et l'heure",
 "w2.p": "Le fond suit le <strong>vrai lever et coucher du soleil</strong> de votre lieu et la météo en direct : soleil animé, lune et étoiles, nuages, pluie, neige, orage.",
 "w3.eyebrow": "Citations &amp; quiz", "w3.h2": "Lire, rire, apprendre — et créer vos propres thèmes",
 "w3.p": "Un thème = un fichier texte, une citation par ligne. Quatre formats : texte seul, « texte | auteur », « question ? | réponse » (devinette, blague) et le <strong>quiz à 3 choix</strong> (décompte, bonne réponse qui clignote puis reste). <strong>Créez, modifiez ou importez vos thèmes</strong> depuis la page web, ajoutez un fond illustré par thème, et choisissez ceux qui passent.",
 "w3.c1": "Biscuits chinois", "w3.c2": "Citations célèbres", "w3.c3": "Quiz rétro-gaming", "w3.c4": "Blagues &amp; devinettes",
 "w4.eyebrow": "Ambiances", "w4.h2": "8 ambiances, aux couleurs de votre choix",
 "w4.p": "Plasma, pluie, étoiles, jeu de la vie, liquide, sable, sable 2 (couches de deux couleurs) et lampe à lave : du mouvement à l'état pur, pendant la durée que vous fixez.",
 "w5.eyebrow": "Nouvelles horloges", "w5.h2": "5 horloges animées",
 "w5.p": "L'heure en grand sur Plasma, Life, Stars, Rain ou Lava — en plus des 10 habillages pixel-art.",
 "w6.eyebrow": "Recalbox", "w6.h2": "Trois widgets alimentés par votre Recalbox",
 "w6.p": "<strong>Challenge</strong> en cours (jours restants, top 3 avec ▲▼, votre rang et vos GG), <strong>récompenses</strong> à gagner, et la <strong>santé</strong> de la machine (température, alimentation, horloge, réseau, disque, mémoire). Un petit script installé sur la Recalbox suffit.",
 "all.eyebrow": "Nouveau pour tout le monde", "all.h2": "Plusieurs Recalbox, un bouton, des mises à jour sûres",
 "all.p": "En plus des widgets :",
 "all.l1": "🔁 <strong>Plusieurs Recalbox, un seul DMD</strong> — listez jusqu'à 4 IP : quand la Recalbox active est éteinte, le DMD bascule seul sur la suivante qui répond.",
 "all.l2": "🔘 <strong>Bouton physique</strong> (GPIO 21) — appui court, double, long, très long : chacun lié à l'action de votre choix.",
 "all.l3": "⬆️ <strong>Mises à jour depuis GitHub</strong> directement dans la boîte à outils PC.",
 "all.l4": "🛡️ <strong>Configuration plus sûre</strong> — écritures atomiques de la carte SD, protection contre l'enregistrement d'une page vide."},
"en": {
 "tag": "A standalone glowing frame that brings your room to life — retro GIFs in rotation, live widgets (weather, date, quotes, ambiences…), a clock that changes outfits. Connect it over WiFi to any Recalbox and it also becomes its digital marquee.",
 "col.gif": "🎬 GIF playlist", "col.wid": "🧩 Widgets &amp; live screens", "w.alt": "Simulated render of the 128×32 LED panel.",
 "mix.eyebrow": "Two worlds, one panel", "mix.h2": "GIF playlist + widgets: mix them as you like",
 "mix.p": "The panel plays your GIFs <strong>and</strong> shows live screens — and you set the blend from the web page: each widget is off, <strong>in place of the clock</strong> or <strong>on top of it</strong>, with its own duration; they appear every N GIFs or every N minutes, in order or at random.",
 "mix.c1": "Playlist only", "mix.c2": "Widgets between GIFs", "mix.c3": "Widgets only, no GIF", "mix.c4": "Anything in between",
 "w1.eyebrow": "Widgets", "w1.h2": "Date, weather, ephemeris, countdown",
 "w1.p": "A calendar card (Sundays and holidays in colour), the weather with min/max arrows, sunrise/sunset and moon phase, the days left before your events. Everything sits on a living sky.",
 "w1.cap": "Simulated renders of the 128×32 panel",
 "w2.eyebrow": "Weather", "w2.h2": "A sky that follows the weather and the time",
 "w2.p": "The background follows the <strong>real sunrise and sunset</strong> of your location and the live weather: animated sun, moon and stars, clouds, rain, snow, storm.",
 "w3.eyebrow": "Quotes &amp; quizzes", "w3.h2": "Read, laugh, learn — and create your own themes",
 "w3.p": "A theme = a text file, one quote per line. Four formats: plain text, “text | author”, “question ? | answer” (riddle, joke) and the <strong>3-choice quiz</strong> (countdown, right answer blinks then stays). <strong>Create, edit or import your own themes</strong> from the web page, add an illustrated background per theme, and choose which ones play.",
 "w3.c1": "Fortune cookies", "w3.c2": "Famous quotes", "w3.c3": "Retro-gaming quiz", "w3.c4": "Jokes &amp; riddles",
 "w4.eyebrow": "Ambiences", "w4.h2": "8 ambiences, in the colours you choose",
 "w4.p": "Plasma, rain, stars, Game of Life, liquid, sand, sand 2 (two-colour layers) and lava lamp: pure motion, for as long as you decide.",
 "w5.eyebrow": "New clocks", "w5.h2": "5 animated clocks",
 "w5.p": "The time in big digits over Plasma, Life, Stars, Rain or Lava — on top of the 10 pixel-art themes.",
 "w6.eyebrow": "Recalbox", "w6.h2": "Three widgets fed by your Recalbox",
 "w6.p": "The current <strong>challenge</strong> (days left, top 3 with ▲▼, your rank and GGs), <strong>rewards</strong> to win, and the machine's <strong>health</strong> (temperature, power, clock, network, disk, memory). A small script on the Recalbox is all it takes.",
 "all.eyebrow": "New for everything", "all.h2": "Several Recalbox, a button, safer updates",
 "all.p": "On top of widgets:",
 "all.l1": "🔁 <strong>Several Recalbox, one DMD</strong> — list up to 4 IPs: when the active Recalbox is off, the DMD switches by itself to the next one that answers.",
 "all.l2": "🔘 <strong>Physical button</strong> (GPIO 21) — short, double, long, very long press: each tied to the action you choose.",
 "all.l3": "⬆️ <strong>Updates from GitHub</strong> straight from the PC Toolkit.",
 "all.l4": "🛡️ <strong>Safer configuration</strong> — atomic SD-card writes, protection against saving an empty page."},
"es": {
 "tag": "Un marco luminoso autónomo que da vida a tu casa — GIFs retro en rotación, widgets vivos (tiempo, fecha, citas, ambientes…), un reloj que cambia de aspecto. Conéctalo por WiFi a cualquier Recalbox y también se convierte en su marquesina digital.",
 "col.gif": "🎬 Lista de GIF", "col.wid": "🧩 Widgets y pantallas vivas", "w.alt": "Render simulado del panel LED 128×32.",
 "mix.eyebrow": "Dos mundos, un panel", "mix.h2": "Lista de GIF + widgets: mézclalos a tu gusto",
 "mix.p": "El panel reproduce tus GIFs <strong>y</strong> muestra pantallas vivas — y tú decides la mezcla desde la página web: cada widget está desactivado, <strong>en lugar del reloj</strong> o <strong>además de él</strong>, con su propia duración; aparecen cada N GIF o cada N minutos, en orden o al azar.",
 "mix.c1": "Solo lista", "mix.c2": "Widgets entre GIFs", "mix.c3": "Solo widgets, sin GIF", "mix.c4": "Todo lo intermedio",
 "w1.eyebrow": "Widgets", "w1.h2": "Fecha, tiempo, efemérides, cuenta atrás",
 "w1.p": "Una tarjeta de calendario (domingos y festivos en color), el tiempo con flechas mín/máx, salida y puesta del sol y fase de la luna, los días que faltan para tus eventos. Todo sobre un cielo vivo.",
 "w1.cap": "Renders simulados del panel 128×32",
 "w2.eyebrow": "Tiempo", "w2.h2": "Un cielo que sigue el tiempo y la hora",
 "w2.p": "El fondo sigue el <strong>amanecer y atardecer reales</strong> de tu lugar y el tiempo en directo: sol animado, luna y estrellas, nubes, lluvia, nieve, tormenta.",
 "w3.eyebrow": "Citas y quiz", "w3.h2": "Leer, reír, aprender — y crear tus propios temas",
 "w3.p": "Un tema = un archivo de texto, una cita por línea. Cuatro formatos: texto solo, «texto | autor», «pregunta ? | respuesta» (adivinanza, chiste) y el <strong>quiz de 3 opciones</strong> (cuenta atrás, la respuesta correcta parpadea y se queda). <strong>Crea, edita o importa tus temas</strong> desde la página web, añade un fondo ilustrado por tema y elige cuáles se reproducen.",
 "w3.c1": "Galletas de la fortuna", "w3.c2": "Citas célebres", "w3.c3": "Quiz retro-gaming", "w3.c4": "Chistes y adivinanzas",
 "w4.eyebrow": "Ambientes", "w4.h2": "8 ambientes, con los colores que elijas",
 "w4.p": "Plasma, lluvia, estrellas, juego de la vida, líquido, arena, arena 2 (capas de dos colores) y lámpara de lava: movimiento puro, el tiempo que decidas.",
 "w5.eyebrow": "Nuevos relojes", "w5.h2": "5 relojes animados",
 "w5.p": "La hora en grande sobre Plasma, Life, Stars, Rain o Lava — además de los 10 temas pixel-art.",
 "w6.eyebrow": "Recalbox", "w6.h2": "Tres widgets alimentados por tu Recalbox",
 "w6.p": "El <strong>desafío</strong> en curso (días restantes, top 3 con ▲▼, tu puesto y tus GG), las <strong>recompensas</strong> por ganar y la <strong>salud</strong> de la máquina (temperatura, alimentación, reloj, red, disco, memoria). Basta un pequeño script en la Recalbox.",
 "all.eyebrow": "Nuevo para todo", "all.h2": "Varias Recalbox, un botón, actualizaciones seguras",
 "all.p": "Además de los widgets:",
 "all.l1": "🔁 <strong>Varias Recalbox, un solo DMD</strong> — lista hasta 4 IP: cuando la Recalbox activa se apaga, el DMD cambia solo a la siguiente que responde.",
 "all.l2": "🔘 <strong>Botón físico</strong> (GPIO 21) — pulsación corta, doble, larga, muy larga: cada una ligada a la acción que elijas.",
 "all.l3": "⬆️ <strong>Actualizaciones desde GitHub</strong> directamente en la caja de herramientas de PC.",
 "all.l4": "🛡️ <strong>Configuración más segura</strong> — escrituras atómicas de la tarjeta SD, protección contra guardar una página vacía."},
}

# --- 3.50 : themes de citations telechargeables (Mode 15) + ou acheter (France / Espagne) ---
_SHOP_FR = "<a href='https://benfactory.fr/produit/dmdos/' target='_blank' rel='noopener'>Benfactory.fr</a>"
_SHOP_ES = "<a href='https://www.mortaca.com/' target='_blank' rel='noopener'>Mortaca Store</a>"
_DMDOS = "<a href='https://www.dmdos.net/' target='_blank' rel='noopener'>dmdos.net</a>"
def _flag(c, n): return "<img class='flag' src='media/flags/%s.png' width='22' height='15' alt='%s'> " % (c, n)
TXT["fr"]["w3.p2"] = "<strong>15 thèmes prêts à installer</strong> (citations célèbres, biscuits chinois, blagues, devinettes, quiz) en français, anglais et espagnol, avec le <strong>Mode 15</strong> de la boîte à outils."
TXT["en"]["w3.p2"] = "<strong>15 ready-made themes</strong> (famous quotes, fortune cookies, jokes, riddles, quiz) in French, English and Spanish, installed with the toolkit's <strong>Mode 15</strong>."
TXT["es"]["w3.p2"] = "<strong>15 temas listos para instalar</strong> (citas célebres, galletas de la fortuna, chistes, adivinanzas, quiz) en francés, inglés y español, con el <strong>Modo 15</strong> de la caja de herramientas."
TXT["fr"]["s6.shops"] = "🛒 <strong>Où acheter la carte DMDos</strong><br>" + _flag("fr", "France") + "<strong>France</strong> : " + _SHOP_FR + " — carte fille DMDos + ESP32, code promo <strong>retrobat10</strong> (−10 %)<br>" + _flag("es", "Espagne") + "<strong>Espagne</strong> : " + _SHOP_ES + " — guide et actualités : " + _DMDOS
TXT["en"]["s6.shops"] = "🛒 <strong>Where to buy the DMDos board</strong><br>" + _flag("fr", "France") + "<strong>France</strong>: " + _SHOP_FR + " — DMDos daughter board + ESP32, promo code <strong>retrobat10</strong> (−10%)<br>" + _flag("es", "Spain") + "<strong>Spain</strong>: " + _SHOP_ES + " — guide and news: " + _DMDOS
TXT["es"]["s6.shops"] = "🛒 <strong>Dónde comprar la placa DMDos</strong><br>" + _flag("es", "España") + "<strong>España</strong>: " + _SHOP_ES + " — guía y novedades: " + _DMDOS + "<br>" + _flag("fr", "Francia") + "<strong>Francia</strong>: " + _SHOP_FR + " — placa DMDos + ESP32, código promocional <strong>retrobat10</strong> (−10 %)"

CSS = """
  /* ---- v3 : deux colonnes (playlist de GIF | widgets) ---- */
  .page{max-width:1180px;}
  .narrow{max-width:640px;margin:0 auto;}
  .duo{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:start;margin:8px 0 12px;}
  .col{background:var(--panel-alt);border:1px solid var(--line);border-radius:14px;padding:4px 22px 22px;}
  .col .feat{padding-top:18px;}
  .coltitle{margin:20px 0 0;font-size:22px;letter-spacing:.02em;color:var(--led-white);}
  .col-gif .coltitle{color:var(--led-blue);} .col-wid .coltitle{color:var(--amber);}
  .grid1{display:grid;grid-template-columns:1fr;gap:10px;margin-top:14px;} .grid1 .shot{margin-top:0;} .grid1 .shot img{image-rendering:auto;}
  .grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:14px;}
  .grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:14px;}
  .grid3 .shot,.grid4 .shot{margin-top:0;} .grid2 .shot img,.grid3 .shot img,.grid4 .shot img{image-rendering:auto;}
  .bul{margin:10px 0 0;padding-left:18px;line-height:1.55;color:var(--led-white);} .bul li{margin:8px 0;}
  .wide-sec{max-width:760px;margin:0 auto;}
  .shops{margin:18px auto 0;max-width:760px;text-align:center;line-height:1.9;} .shops .flag{vertical-align:-2px;border-radius:2px;margin-right:4px;image-rendering:auto;} .shops a{color:var(--led-blue);}
  @media (max-width:900px){ .duo{grid-template-columns:1fr;} .grid4{grid-template-columns:repeat(2,1fr);} }
  @media (max-width:520px){ .grid3{grid-template-columns:repeat(2,1fr);} }
"""

JS_IMG = """
    document.querySelectorAll("img[data-img]").forEach(function(el){ el.setAttribute("src", "media/widgets/" + lang + "/" + el.getAttribute("data-img") + ".png"); });
    document.querySelectorAll("img[data-hw]").forEach(function(el){ el.setAttribute("src", lang === "fr" ? "media/hardware.png" : "media/hardware_" + lang + ".png"); });"""

def build():
    s = src.replace('<span class="newtag" data-i18n="new.label">Nouveauté</span>', "")   # l'ancien badge (Recalbox 11, publication precedente) est retire
    # 1. CSS
    s = s.replace("</style>", CSS + "</style>", 1)
    # 2. blocs : hero + divider1 dans .narrow ; duo ; reste dans .narrow
    h0 = s.index('  <header class="hero">')
    d1 = s.index('  <div class="divider" data-i18n="divider1">')
    f0 = s.index('  <section class="feat">', d1)
    d2 = s.index('  <div class="divider pivot" data-i18n="divider2">')
    ft_end = s.index("</footer>") + len("</footer>")
    hero_block = s[h0:f0]
    gif_block = s[f0:d2]
    gif_block = gif_block + '  ' + W5 + '\n\n'   # les nouvelles horloges terminent la colonne de gauche ; a partir du marquee numerique : une seule colonne, centree
    rest_block = s[d2:ft_end]
    new = ('  <div class="narrow">\n' + hero_block + '  </div>\n\n  <div class="wide-sec">\n  ' + MIX + '\n  </div>\n\n'
           '  <div class="duo">\n    <div class="col col-gif">\n      <h3 class="coltitle" data-i18n="col.gif">🎬 Playlist de GIF</h3>\n' + gif_block + '    </div>\n'
           '    <div class="col col-wid">\n      <h3 class="coltitle"><span data-i18n="col.wid">🧩 Widgets &amp; écrans vivants</span>' + NEWTAG + '</h3>\n  ' + COL_WID + '\n    </div>\n  </div>\n\n'
           '  <div class="wide-sec">\n  ' + ALL + '\n  </div>\n\n  <div class="narrow">\n' + rest_block + '\n  </div>')
    s = s[:h0] + new + s[ft_end:]
    # 3. traductions : tag + nouvelles cles apres la ligne "brand" de chaque langue
    lines = s.split("\n"); out = []; li = 0
    for ln in lines:
        m = re.match(r'^(\s*)"brand": ', ln)
        if m and li < 3:
            lang = LANGS[li]; li += 1; out.append(ln)
            ind = m.group(1)
            for k, v in TXT[lang].items():
                if k == "tag": continue
                out.append('%s"%s": "%s",' % (ind, k, v.replace('\\', '\\\\').replace('"', '\\"')))
            continue
        out.append(ln)
    s = "\n".join(out)
    # tag (hero) : remplace la valeur existante de chaque langue, dans l'ordre fr, en, es
    idx = [m for m in re.finditer(r'^(\s*)"tag": "(.*)",\s*$', s, re.M)]
    assert len(idx) == 3, len(idx)
    for m, lang in reversed(list(zip(idx, LANGS))):
        v = TXT[lang]["tag"].replace('\\', '\\\\').replace('"', '\\"')
        s = s[:m.start()] + '%s"tag": "%s",' % (m.group(1), v) + s[m.end():]
    # 4. images dependantes de la langue
    s = s.replace('    document.querySelectorAll(".langswitch button").forEach(function(b){\n      b.setAttribute("aria-pressed"', JS_IMG.lstrip("\n") + '\n    document.querySelectorAll(".langswitch button").forEach(function(b){\n      b.setAttribute("aria-pressed"', 1)
    assert "img[data-img]" in s
    s, nshop = re.subn(r'(<figure class="shot glow-w">\s*<img src="media/hardware\.png")', r'<p class="shops" data-i18n="s6.shops"></p>\n    \1', s, count=1)   # liens d'achat AU-DESSUS du cadre materiel
    assert nshop == 1, "bloc materiel introuvable"
    s = s.replace('<img src="media/hardware.png"', '<img src="media/hardware.png" data-hw="1"', 1)
    s = re.sub(r"<!-- NOUVEAUTE : un seul badge .*?-->", "<!-- NOUVEAUTE : badges « newtag » sur les sections de la derniere publication (colonne Widgets, Nouveau pour tout le monde). A la prochaine publication : les SUPPRIMER et les recopier sur la nouvelle section. -->", s, flags=re.S)
    s = s.replace("/* Pastille « Nouveauté » : UNE SEULE sur toute la page (voir le commentaire dans le HTML) */", "/* Pastille « Nouveauté » : uniquement sur les sections de la derniere publication (voir le commentaire dans le HTML) */")
    s = s.replace("<title>", "<title>", 1)
    open(OUT, "w", encoding="utf-8", newline="\n").write(s)
    # 5. images
    os.makedirs(MED, exist_ok=True)
    srcm = os.path.join(RB, "medias", "widgets")
    for n in INDEP: shutil.copy(os.path.join(srcm, n + ".png"), MED)
    for lang in LANGS:
        os.makedirs(os.path.join(MED, lang), exist_ok=True)
        for n in DEP: shutil.copy(os.path.join(srcm, lang, n + ".png"), os.path.join(MED, lang))
    print("ok", OUT, len(s))

build()
