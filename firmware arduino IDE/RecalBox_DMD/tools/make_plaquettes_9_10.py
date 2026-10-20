# -*- coding: utf-8 -*-
# make_plaquettes_9_10.py -- plaquettes publicitaires n°9 (nouveautes firmware ESP32 + toolkit + GIF Creator, SANS le Raspberry Pi) et n°10 (version Raspberry Pi +
# toolkit adapte). 1920x1080, FR / EN / ES, meme charte que les plaquettes 6 a 8. Tous les rendus d'ecran sont SIMULES avec les memes algorithmes que le firmware /
# le toolkit (cartes texte : text_card.py ; logos : _fit_logo_rgb ; messages : memes regles que le firmware v357), jamais des photos.
# Usage : python make_plaquettes_9_10.py [9|10]      Sortie : promo_assets/marketing/plaquette_{9_nouveautes,10_raspberry}_<lang>.png
# (copie a faire dans publication/medias/marketing/ a la publication)
import glob, os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
OUT = os.path.join(HERE, "promo_assets", "marketing")
FONTS = r"C:\Windows\Fonts"
def F(name, size): return ImageFont.truetype(os.path.join(FONTS, name), size)
MONO_B, MONO, BLACK, ARIAL_B, ARIAL_BI = "consolab.ttf", "consola.ttf", "ariblk.ttf", "arialbd.ttf", "arialbi.ttf"
ORANGE, CYAN, GREEN, CREAM, DIM = (255, 100, 30), (0, 220, 255), (150, 255, 60), (245, 225, 200), (160, 130, 110)
PANEL, PANEL_LN = (36, 19, 11), (110, 55, 30)
W, H = 1920, 1080
FW_VERSION = "3.57"      # a ajuster a la publication

# ------------------------------------------------------------------------------------------------------------------------------ rendus simules
def _tools():
    import RecalBoxDMD_tool as tool
    tool.PIL_AVAILABLE = True
    import text_card
    return tool, text_card

def load_logo(pattern):
    for p in glob.glob(pattern):
        try:
            return Image.open(p).convert("RGBA")
        except Exception:
            pass
    return None

def old_fit(img):    # ancien rendu : LANCZOS fractionnaire sur fond noir
    w, h = img.size; r = min(128 / w, 32 / h); nw, nh = int(w * r), int(h * r)
    rs = img.resize((nw, nh), Image.LANCZOS); cv = Image.new("RGBA", (128, 32), (0, 0, 0, 255)); cv.paste(rs, ((128 - nw) // 2, (32 - nh) // 2), rs); return cv.convert("RGB")

def compare_logos():
    """3 logos reels : (original haute definition, pixel-perfect AVANT, pixel-perfect APRES = repli BOX a l'echelle exacte). Generes avec le moteur de DMD GIF Creator
    (dmd_engine.adaptive_resize, pp_max_shrink 0 ou 0,03) et conserves dans promo_assets/logos_demo : le generateur ne depend ni du partage ni du depot GIF Creator."""
    base = os.path.join(HERE, "promo_assets", "logos_demo"); out = []
    for k in ("Real_Ghostbusters", "R_Type_Delta", "Track_And_Field"):
        orig = Image.open(os.path.join(base, k + "_original.png")).convert("RGBA")
        bg = Image.new("RGB", orig.size, (0, 0, 0)); bg.paste(orig, (0, 0), orig)
        r = min(128 / orig.width, 32 / orig.height); sm = bg.resize((max(1, int(orig.width * r)), max(1, int(orig.height * r))), Image.LANCZOS)
        ref = Image.new("RGB", (128, 32), (0, 0, 0)); ref.paste(sm, ((128 - sm.width) // 2, (32 - sm.height) // 2))
        out.append((ref, Image.open(os.path.join(base, k + "_avant.png")).convert("RGB"), Image.open(os.path.join(base, k + "_apres.png")).convert("RGB")))
    return out

def cards():
    _, tc = _tools()
    names = ["Pirates! Gold (1993)", "Bubble Bobble (1986)", "Chaos Engine, The (1993)", "Space Invaders Part II", "Millionaire : The Stock Market Simulation (1991)", "Ghouls 'n Ghosts"]
    return [tc.render_card(n) for n in names]

MSG = {   # memes textes que le firmware v357 / le demon Pi
    "connected": {"fr": ("RecalBox :)", "connectee"), "en": ("RecalBox :)", "connected"), "es": ("RecalBox :)", "conectada")},
    "offline": {"fr": ("RecalBox :/", "hors ligne"), "en": ("RecalBox :/", "offline"), "es": ("RecalBox :/", "offline")},
    "nowifi": {"fr": ("Pas de wifi", "ni Recalbox"), "en": ("No wifi", "No Recalbox"), "es": ("Sin wifi", "ni Recalbox")},
}
MCOL = {"connected": (0, 255, 0), "offline": (255, 140, 0), "nowifi": (255, 0, 0)}

def overlay(key, lang):
    _, tc = _tools(); font = tc._FONT
    base = Image.open(os.path.join(HERE, "assets", "default_images", "default_jamma.png")).convert("RGBA")
    tool, _ = _tools(); img = tool._fit_logo_rgb(base).point(lambda v: int(v * 0.30)); px = img.load()
    def ch(x, y, c, col):
        g = font[(ord(c) if ord(c) < 256 else 63) * 5:][:5]
        for cx in range(5):
            for cy in range(7):
                if g[cx] >> cy & 1:
                    for dx in range(2):
                        for dy in range(2):
                            X, Y = x + cx * 2 + dx, y + cy * 2 + dy
                            if 0 <= X < 128 and 0 <= Y < 32: px[X, Y] = col
    for i, s in enumerate(MSG[key][lang]):
        x = max(0, (128 - (len(s) * 11 - 1)) // 2); y = 1 + i * 16
        for k, c in enumerate(s):
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    if dx or dy: ch(x + k * 11 + dx, y + dy, c, (0, 0, 0))
        for k, c in enumerate(s): ch(x + k * 11, y, c, MCOL[key])
    return img

def led(img, scale): return img.resize((img.width * scale, img.height * scale), Image.NEAREST)

# ------------------------------------------------------------------------------------------------------------------------------ dessin commun
def led_text(text, size_dots_h, pitch, color, font_name=BLACK):
    f = F(font_name, size_dots_h)
    tmp = Image.new("L", (4000, size_dots_h * 2), 0); d = ImageDraw.Draw(tmp); d.text((4, 0), text, font=f, fill=255)
    bb = tmp.getbbox(); tmp = tmp.crop(bb)
    w, h = tmp.size; img = Image.new("RGBA", (w * pitch, h * pitch), (0, 0, 0, 0)); dd = ImageDraw.Draw(img); px = tmp.load()
    for y in range(h):
        for x in range(w):
            v = px[x, y]
            if v > 110: dd.ellipse([x * pitch, y * pitch, x * pitch + pitch - 1, y * pitch + pitch - 1], fill=color + (255,))
            elif v > 30: dd.ellipse([x * pitch + 2, y * pitch + 2, x * pitch + pitch - 3, y * pitch + pitch - 3], fill=color + (110,))
    return img

def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def text_block(d, x, y, w, text, font, fill, lead):
    for ln in wrap(d, text, font, w):
        d.text((x, y), ln, font=font, fill=fill); y += lead
    return y

def canvas(T):
    bg = Image.new("RGB", (W, H), (22, 10, 6)); px = ImageDraw.Draw(bg)
    for y in range(H): px.line([(0, y), (W, y)], fill=(22 + int(14 * (1 - abs(y - 300) / 800)), 10, 6))
    d = ImageDraw.Draw(bg)
    d.rectangle([20, 20, W - 20, H - 20], outline=ORANGE, width=4)
    bw = int(d.textlength(T["badge1"], font=F(MONO_B, 26))) + 50
    d.polygon([(110, 78), (110 + bw, 62), (112 + bw, 120), (112, 134)], fill=CYAN); d.text((135, 80), T["badge1"], font=F(MONO_B, 26), fill=(10, 20, 40))
    d.polygon([(1290, 58), (1810, 70), (1808, 112), (1288, 100)], fill=GREEN); d.text((1312, 66), T["badge2"], font=F(MONO_B, 24), fill=(20, 40, 10))
    d.rectangle([120, 118, 1800, 214], fill=(16, 10, 10), outline=(70, 50, 40), width=3)
    for dots in (24, 22, 20, 18):
        ledimg = led_text(T["title"], dots, 5, ORANGE)
        if ledimg.height <= 90: break
    if ledimg.width > 1640: ledimg = ledimg.resize((1640, ledimg.height))
    bg.paste(ledimg, (120 + (1680 - ledimg.width) // 2, 118 + (96 - ledimg.height) // 2), ledimg)
    d.text((W // 2, 244), T["sub"], font=F(ARIAL_BI, 33), fill=(255, 255, 255), anchor="mm")
    return bg, d

def panel(d, x, y, w, h, title, color=CYAN):
    d.rectangle([x, y, x + w, y + h], fill=PANEL, outline=PANEL_LN, width=2)
    d.text((x + 14, y + 8), title, font=F(BLACK, 19), fill=color)

def small_box(d, x, y, w, h, head, body, hcol=CYAN, bsize=15):
    d.rectangle([x, y, x + w, y + h], fill=(38, 20, 12), outline=PANEL_LN, width=2)
    d.text((x + 12, y + 6), head, font=F(BLACK, 17), fill=hcol)
    text_block(d, x + 12, y + 29, w - 24, body, F(ARIAL_B, bsize), CREAM, bsize + 3)

def footer(d, T):
    d.text((W // 2, 1021), "shan-aya.github.io/RecalBoxDMD", font=F(MONO_B, 26), fill=(255, 180, 90), anchor="mm")
    d.text((W // 2, 1048), T["foot"], font=F(MONO, 13), fill=DIM, anchor="mm")

# ------------------------------------------------------------------------------------------------------------------------------ textes
FOOT = {"fr": "Rendus simulés du panneau 128×32 avec les algorithmes du firmware et du toolkit · Projet communautaire, non affilié à Recalbox",
        "en": "Simulated renders of the 128×32 panel using the firmware's and toolkit's own algorithms · Community project, not affiliated with Recalbox",
        "es": "Renders simulados del panel 128×32 con los algoritmos del firmware y del toolkit · Proyecto comunitario, no afiliado a Recalbox"}
FREE = {"fr": "GRATUIT · PROJET COMMUNAUTAIRE", "en": "FREE · COMMUNITY PROJECT", "es": "GRATIS · PROYECTO COMUNITARIO"}

T9 = {
 "fr": dict(
  badge1="NOUVEAUTÉS — FIRMWARE %s · TOOLKIT · GIF CREATOR" % FW_VERSION, title="CHAQUE JEU A SON LOGO",
  sub="Scrapes réparés, un cadre texte pour chaque jeu sans logo, des outils plus robustes",
  p1="GIF CREATOR : LOGOS PLEIN CADRE · BIENTÔT", p1_orig="ORIGINAL", p1_old="AVANT", p1_new="MAINTENANT", p1_txt="Le pixel-perfect ne rapetisse plus les logos : ils occupent toute la hauteur (ex. 100×25 → 128×32). Luminosité fidèle à l'original (±1 %).",
  p2="UN CADRE TEXTE POUR LES JEUX SANS LOGO", p2_txt="~25 % des logos manquent après un scrape complet : chaque jeu garde son nom à l'écran. Non-jeux (BIOS…) exclus.",
  p3="SCRAPES ILLISIBLES RÉPARÉS",
  p3_items=[("PNG REFUSÉ À TORT", "Contrôle d'intégrité faux sur un bloc annexe : image récupérée."),
            ("TEXTE D'ERREUR DEVANT L'IMAGE", "Message du serveur de scrape collé avant le PNG : nettoyé, image récupérée."),
            ("VIDÉO OU ERREUR SEULE", "Le journal dit clairement pourquoi : à re-scraper côté Recalbox.")],
  p4="FIRMWARE %s" % FW_VERSION, p4_items=["Planificateur de luminosité : 24 plages, une par heure", "Compte à rebours : 10 événements, noms longs défilants, case « Actif »", "Pastille « Mise à jour » et notes de version dans la barre des pages", "Accueil : « Enregistrer et redémarrer » et « Reprendre DMD »", "Aperçu météo et éphéméride fidèles au lieu choisi"],
  p4_lbl=["CONNECTÉE", "HORS LIGNE", "PAS DE WIFI"], p4_sched="LUMINOSITÉ SUR 24 H",
  p5="TOOLKIT", p5_items=["Le bouton Stop arrête vraiment la copie vers la carte", "Une popup claire en cas d'erreur grave (disque plein…)", "Plus de fenêtre « ne répond pas » pendant la détection des thèmes",
                          "Citations préparées dans le dossier de travail, sans confirmation superflue"],
  p6="DMD GIF CREATOR 3.2", p6_boxes=[("VIDÉO → GIF 7× PLUS VITE", "Rendu multi-cœurs, vidéos longues découpées, alertes mémoire."),
                                       ("GÉNÉRATION EN FLUX", "Plus d'image pleine résolution gardée en mémoire ; pixel-perfect sans liseré noir."),
                                       ("REVOIR : CORRIGER", "Corrections proposées et édition directement dans la fenêtre Revoir."),
                                       ("LOT RÉACTIF", "Bouton Interrompre immédiat, progression lisible, lot protégé.")],
  foot=FOOT["fr"], badge2=FREE["fr"]),
 "en": dict(
  badge1="WHAT'S NEW — FIRMWARE %s · TOOLKIT · GIF CREATOR" % FW_VERSION, title="EVERY GAME GETS ITS LOGO",
  sub="Repaired scrapes, a text frame for every game without a logo, more robust tools",
  p1="GIF CREATOR: FULL-FRAME LOGOS · SOON", p1_orig="ORIGINAL", p1_old="BEFORE", p1_new="NOW", p1_txt="Pixel-perfect no longer shrinks logos: they use the full height (e.g. 100×25 → 128×32). Brightness faithful to the original (±1 %).",
  p2="A TEXT FRAME FOR GAMES WITHOUT A LOGO", p2_txt="~25 % of logos are missing after a full scrape: every game keeps its name on screen. Non-games (BIOS…) excluded.",
  p3="UNREADABLE SCRAPES REPAIRED",
  p3_items=[("PNG WRONGLY REJECTED", "Bad integrity check on an ancillary block: image recovered."),
            ("ERROR TEXT IN FRONT OF THE IMAGE", "Scrape server message glued before the PNG: cleaned, image recovered."),
            ("VIDEO OR ERROR ONLY", "The log says clearly why: to be re-scraped on the Recalbox side.")],
  p4="FIRMWARE %s" % FW_VERSION, p4_items=["Brightness scheduler: 24 slots, one per hour", "Countdown: 10 events, long names scroll, “Active” checkbox", "“Update” badge and release notes in the page bar", "Home page: “Save and restart” and “Resume DMD”", "Weather and ephemeris preview true to the chosen location"],
  p4_lbl=["CONNECTED", "OFFLINE", "NO WIFI"], p4_sched="BRIGHTNESS OVER 24 H",
  p5="TOOLKIT", p5_items=["The Stop button really stops the copy to the card", "A clear popup on serious errors (disk full…)", "No more “not responding” window during theme detection",
                          "Quotes prepared in the working folder, no needless confirmation"],
  p6="DMD GIF CREATOR 3.2", p6_boxes=[("VIDEO → GIF 7× FASTER", "Multi-core rendering, long videos split, memory alerts."),
                                       ("STREAMED GENERATION", "No full-resolution frame kept in memory; pixel-perfect without black edge."),
                                       ("REVIEW: FIX", "Suggested fixes and editing right in the Review window."),
                                       ("RESPONSIVE BATCH", "Instant Interrupt button, readable progress, protected batch.")],
  foot=FOOT["en"], badge2=FREE["en"]),
 "es": dict(
  badge1="NOVEDADES — FIRMWARE %s · TOOLKIT · GIF CREATOR" % FW_VERSION, title="CADA JUEGO TIENE SU LOGO",
  sub="Scrapes reparados, un marco de texto para cada juego sin logo, herramientas más robustas",
  p1="GIF CREATOR: LOGOS A MARCO COMPLETO · PRONTO", p1_orig="ORIGINAL", p1_old="ANTES", p1_new="AHORA", p1_txt="El pixel-perfect ya no encoge los logos: ocupan toda la altura (p. ej. 100×25 → 128×32). Brillo fiel al original (±1 %).",
  p2="UN MARCO DE TEXTO PARA LOS JUEGOS SIN LOGO", p2_txt="~25 % de los logos faltan tras un scrape completo: cada juego conserva su nombre en pantalla. Sin los no-juegos (BIOS…).",
  p3="SCRAPES ILEGIBLES REPARADOS",
  p3_items=[("PNG RECHAZADO SIN MOTIVO", "Control de integridad erróneo en un bloque auxiliar: imagen recuperada."),
            ("TEXTO DE ERROR ANTES DE LA IMAGEN", "Mensaje del servidor de scrape pegado antes del PNG: limpiado, imagen recuperada."),
            ("VÍDEO O SOLO ERROR", "El registro explica claramente el motivo: a volver a scrapear en la Recalbox.")],
  p4="FIRMWARE %s" % FW_VERSION, p4_items=["Programador de brillo: 24 franjas, una por hora", "Cuenta atrás: 10 eventos, nombres largos con desplazamiento, casilla «Activo»", "Distintivo «Actualización» y notas de versión en la barra de páginas", "Inicio: «Guardar y reiniciar» y «Reanudar DMD»", "Vista previa del tiempo y efemérides fiel al lugar elegido"],
  p4_lbl=["CONECTADA", "SIN CONEXIÓN", "SIN WIFI"], p4_sched="BRILLO EN 24 H",
  p5="TOOLKIT", p5_items=["El botón Stop detiene de verdad la copia a la tarjeta", "Un aviso claro ante errores graves (disco lleno…)", "Se acabó la ventana «no responde» al detectar los temas",
                          "Citas preparadas en la carpeta de trabajo, sin confirmaciones de más"],
  p6="DMD GIF CREATOR 3.2", p6_boxes=[("VÍDEO → GIF 7× MÁS RÁPIDO", "Render multinúcleo, vídeos largos divididos, avisos de memoria."),
                                       ("GENERACIÓN EN FLUJO", "Sin imagen a resolución completa en memoria; pixel-perfect sin borde negro."),
                                       ("REVISAR: CORREGIR", "Correcciones propuestas y edición en la ventana Revisar."),
                                       ("LOTE REACTIVO", "Botón Interrumpir inmediato, progreso legible, lote protegido.")],
  foot=FOOT["es"], badge2=FREE["es"]),
}

def bullets(d, x, y, w, items, size=17, lead=None, dot=GREEN):
    lead = lead or size + 8
    for it in items:
        d.ellipse([x, y + 5, x + 9, y + 14], fill=dot)
        lines = wrap(d, it, F(ARIAL_B, size), w - 22)
        for k, ln in enumerate(lines):
            d.text((x + 20, y), ln, font=F(ARIAL_B, size), fill=CREAM); y += lead - 4 if k < len(lines) - 1 else lead
    return y

def sched_graph(d, bg, x, y, w, h, T):
    d.text((x, y - 4), T["p4_sched"], font=F(MONO_B, 13), fill=GREEN)
    vals = [4, 4, 4, 4, 4, 8, 20, 45, 70, 90, 100, 100, 100, 100, 95, 90, 85, 80, 70, 55, 40, 25, 12, 6]
    bw = (w - 10) / 24.0; base = y + h
    for i, v in enumerate(vals):
        bh = int((h - 26) * v / 100.0); bx = int(x + 5 + i * bw)
        col = (255, int(120 + 1.2 * v), 40 + v // 2) if v > 30 else (110, 90, 70)
        d.rectangle([bx, base - bh, bx + int(bw) - 3, base], fill=col)
    d.line([(x, base + 1), (x + w, base + 1)], fill=PANEL_LN)
    for hh in (0, 6, 12, 18, 24):
        d.text((x + 5 + hh * bw, base + 4), "%02dh" % hh, font=F(MONO, 12), fill=DIM)

def build9(lang):
    T = T9[lang]; bg, d = canvas(T)
    top = 278; ph = 306; pw = 576; gx = 24; x0 = (W - (3 * pw + 2 * gx)) // 2; full = 3 * pw + 2 * gx
    # P1 : GIF Creator - logos plein cadre (original / avant / maintenant)
    px_ = x0; panel(d, px_, top, pw, ph, T["p1"])
    comp = compare_logos(); cw, chh = 176, 44
    for j, lab in enumerate((T["p1_orig"], T["p1_old"], T["p1_new"])):
        d.text((px_ + 14 + j * (cw + 8), top + 34), lab, font=F(MONO_B, 13), fill=(DIM, DIM, GREEN)[j])
    for i, trio in enumerate(comp[:3]):
        yy = top + 52 + i * (chh + 8)
        for j, im in enumerate(trio):
            bg.paste(im.resize((cw, chh), Image.LANCZOS if j == 0 else Image.NEAREST), (px_ + 14 + j * (cw + 8), yy))
    text_block(d, px_ + 14, top + 52 + 3 * (chh + 8) + 2, pw - 28, T["p1_txt"], F(ARIAL_B, 15), CREAM, 18)
    # P2 : cadres texte
    px_ = x0 + pw + gx; panel(d, px_, top, pw, ph, T["p2"], color=GREEN)
    cs = cards(); cw2, ch2 = 270, 62
    for i, c in enumerate(cs):
        cx = px_ + 14 + (i % 2) * (cw2 + 12); cy = top + 40 + (i // 2) * (ch2 + 6)
        bg.paste(c.resize((cw2, ch2), Image.NEAREST), (cx, cy))
    text_block(d, px_ + 14, top + 40 + 3 * (ch2 + 6) + 4, pw - 28, T["p2_txt"], F(ARIAL_B, 15), CREAM, 18)
    # P3 : scrapes reparés
    px_ = x0 + 2 * (pw + gx); panel(d, px_, top, pw, ph, T["p3"], color=ORANGE)
    icons = [("PNG", GREEN), ("<br>", ORANGE), ("MP4", (255, 80, 80))]
    for i, (h, tx) in enumerate(T["p3_items"]):
        yy = top + 40 + i * 86
        d.rectangle([px_ + 14, yy, px_ + pw - 14, yy + 78], fill=(46, 24, 14), outline=PANEL_LN, width=1)
        d.rounded_rectangle([px_ + 24, yy + 12, px_ + 104, yy + 66], radius=8, fill=(16, 10, 10), outline=icons[i][1], width=2)
        d.text((px_ + 64, yy + 39), icons[i][0], font=F(MONO_B, 24), fill=icons[i][1], anchor="mm")
        d.text((px_ + 118, yy + 7), h, font=F(BLACK, 15), fill=CYAN)
        text_block(d, px_ + 118, yy + 29, pw - 190, tx, F(ARIAL_B, 15), CREAM, 18)
        ok = i < 2
        d.ellipse([px_ + pw - 56, yy + 26, px_ + pw - 28, yy + 54], outline=GREEN if ok else CYAN, width=2)
        d.text((px_ + pw - 42, yy + 40), "OK" if ok else "i", font=F(MONO_B, 12 if ok else 16), fill=GREEN if ok else CYAN, anchor="mm")
    # Rangee 2 : firmware (gauche) + toolkit (droite)
    y2 = top + ph + 14; h2 = 272; wl = 960; wr = full - wl - gx
    panel(d, x0, y2, wl, h2, T["p4"])
    sched_graph(d, bg, x0 + 18, y2 + 62, 470, 188, T)
    bullets(d, x0 + 18 + 470 + 34, y2 + 46, wl - 470 - 18 - 34 - 18, T["p4_items"], size=16, lead=24)
    panel(d, x0 + wl + gx, y2, wr, h2, T["p5"])
    bullets(d, x0 + wl + gx + 16, y2 + 44, wr - 34, T["p5_items"], size=17, lead=44)
    # Rangee 3 : GIF Creator
    y3 = y2 + h2 + 8; nb = len(T["p6_boxes"]); bw = (full - (nb - 1) * 14) // nb
    d.text((x0, y3), T["p6"], font=F(BLACK, 18), fill=CYAN)
    for i, (h, tx) in enumerate(T["p6_boxes"]):
        small_box(d, x0 + i * (bw + 14), y3 + 24, bw, 82, h, tx, bsize=14)
    footer(d, T)
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "plaquette_9_nouveautes_%s.png" % lang); bg.save(path); print("ok", path)


T10 = {
 "fr": dict(
  badge1="NOUVEAU — VERSION RASPBERRY PI + TOOLKIT ADAPTÉ", badge2=FREE["fr"], title="LE DMD SUR RASPBERRY PI",
  sub="Une seule carte SD, préparée en une fois : vous l'insérez, vous allumez, c'est prêt",
  steps=[("1  UNE CARTE VIERGE", "Mode 1 dédié au Raspberry Pi : toutes les questions d'abord (carte, Wi-Fi, Recalbox, thèmes), puis le toolkit travaille seul."),
         ("2  TOUT EN UNE FOIS", "Système Raspberry Pi OS, logiciel DMD, logos et médias : tout est écrit sur la carte d'un seul coup. Aucune manipulation de la SD entre-temps."),
         ("3  INSÉRER, ALLUMER", "Premier démarrage automatique (~5 min) : le Pi installe tout seul son logiciel puis affiche sa page de configuration.")],
  card="UNE CARTE, TROIS PARTITIONS", parts=["DÉMARRAGE", "MÉDIAS — lisible sous Windows", "SYSTÈME"], part_sz=["0,5 Go", "FAT32 ≤ 30 Go · exFAT au-delà", "Linux"],
  card_txt="Une carte de 32 Go laisse ~23 Go aux médias. Plus de Raspberry Pi Imager : le toolkit prépare tout.",
  hw="MATÉRIEL", hw_txt="Raspberry Pi 3B + carte d'interface P5 + 2 panneaux 64×32 : 128×32 comme le DMD ESP32.",
  up="MISES À JOUR PAR LE RÉSEAU (OTA)", up_items=[("LOGICIEL : MODE 17", "Mise à jour du démon par Wi-Fi ou câble (SSH), sans retirer la carte. Vos médias restent intacts."),
                                                    ("PAGE WEB DU DMD", "Réglages, widgets, planificateur de luminosité : « Enregistrer et redémarrer » relance le démon."),
                                                    ("RÉPARER SANS TOUT PERDRE", "Mode 16 : option « Conserver la partition média » pour refaire le système uniquement.")],
  set="RÉGLAGES SAISIS UNE SEULE FOIS", set_items=["Nom du Pi, mot de passe, pays", "Wi-Fi 2,4 GHz : liste des réseaux détectés", "Recalbox détectées sur le réseau (jusqu'à 4, bascule automatique)"],
  same="MÊMES FONCTIONS QUE LE DMD ESP32", same_boxes=[("MÊMES SCRIPTS", "Aucun changement côté Recalbox."), ("WIDGETS & HORLOGES", "Météo, date, quiz, 15 horloges."),
                                                      ("MODE NATIF & PINBALL", "ZeDMD Wi-Fi : ES et Visual Pinball."), ("PAGE WEB", "Les mêmes pages de réglages."), ("BOUTON & LUMINOSITÉ", "Bouton GPIO, 24 plages horaires.")],
  foot=FOOT["fr"]),
 "en": dict(
  badge1="NEW — RASPBERRY PI VERSION + MATCHING TOOLKIT", badge2=FREE["en"], title="THE DMD ON RASPBERRY PI",
  sub="One single SD card, prepared in one go: insert it, power on, you're done",
  steps=[("1  A BLANK CARD", "Raspberry Pi dedicated Mode 1: all the questions first (card, Wi-Fi, Recalbox, themes), then the toolkit works alone."),
         ("2  ALL IN ONE GO", "Raspberry Pi OS, DMD software, logos and media: everything is written to the card in one pass. No SD card juggling in between."),
         ("3  INSERT, POWER ON", "Automatic first boot (~5 min): the Pi installs its own software then shows its configuration page.")],
  card="ONE CARD, THREE PARTITIONS", parts=["BOOT", "MEDIA — readable from Windows", "SYSTEM"], part_sz=["0.5 GB", "FAT32 ≤ 30 GB · exFAT beyond", "Linux"],
  card_txt="A 32 GB card leaves ~23 GB for media. No more Raspberry Pi Imager: the toolkit prepares everything.",
  hw="HARDWARE", hw_txt="Raspberry Pi 3B + P5 interface board + two 64×32 panels: 128×32 like the ESP32 DMD.",
  up="UPDATES OVER THE NETWORK (OTA)", up_items=[("SOFTWARE: MODE 17", "Daemon update over Wi-Fi or cable (SSH), without removing the card. Your media stay intact."),
                                                  ("THE DMD WEB PAGE", "Settings, widgets, brightness scheduler: “Save and restart” relaunches the daemon."),
                                                  ("REPAIR WITHOUT LOSING ANYTHING", "Mode 16: “Keep the media partition” option rebuilds the system only.")],
  set="SETTINGS ENTERED ONLY ONCE", set_items=["Pi name, password, country", "2.4 GHz Wi-Fi: list of detected networks", "Recalbox found on the network (up to 4, automatic switch)"],
  same="SAME FEATURES AS THE ESP32 DMD", same_boxes=[("SAME SCRIPTS", "Nothing to change on the Recalbox."), ("WIDGETS & CLOCKS", "Weather, date, quiz, 15 clocks."),
                                                    ("NATIVE MODE & PINBALL", "ZeDMD Wi-Fi: ES and Visual Pinball."), ("WEB PAGE", "The same settings pages."), ("BUTTON & BRIGHTNESS", "GPIO button, 24 time slots.")],
  foot=FOOT["en"]),
 "es": dict(
  badge1="NUEVO — VERSIÓN RASPBERRY PI + TOOLKIT ADAPTADO", badge2=FREE["es"], title="EL DMD EN RASPBERRY PI",
  sub="Una sola tarjeta SD, preparada de una vez: la insertas, enciendes y listo",
  steps=[("1  UNA TARJETA VACÍA", "Modo 1 dedicado a la Raspberry Pi: primero todas las preguntas (tarjeta, Wi-Fi, Recalbox, temas) y luego el toolkit trabaja solo."),
         ("2  TODO DE UNA VEZ", "Raspberry Pi OS, software DMD, logos y medios: todo se escribe en la tarjeta de una sola vez. Sin manipular la SD entretanto."),
         ("3  INSERTAR, ENCENDER", "Primer arranque automático (~5 min): la Pi instala sola su software y muestra su página de configuración.")],
  card="UNA TARJETA, TRES PARTICIONES", parts=["ARRANQUE", "MEDIOS — legible desde Windows", "SISTEMA"], part_sz=["0,5 GB", "FAT32 ≤ 30 GB · exFAT por encima", "Linux"],
  card_txt="Una tarjeta de 32 GB deja ~23 GB para los medios. Se acabó Raspberry Pi Imager: el toolkit lo prepara todo.",
  hw="MATERIAL", hw_txt="Raspberry Pi 3B + placa de interfaz P5 + 2 paneles 64×32: 128×32 como el DMD ESP32.",
  up="ACTUALIZACIONES POR RED (OTA)", up_items=[("SOFTWARE: MODO 17", "Actualización del demonio por Wi-Fi o cable (SSH), sin quitar la tarjeta. Tus medios siguen intactos."),
                                                 ("PÁGINA WEB DEL DMD", "Ajustes, widgets, programador de brillo: «Guardar y reiniciar» relanza el demonio."),
                                                 ("REPARAR SIN PERDER NADA", "Modo 16: opción «Conservar la partición de medios» para rehacer solo el sistema.")],
  set="AJUSTES, UNA SOLA VEZ", set_items=["Nombre de la Pi, contraseña, país", "Wi-Fi 2,4 GHz: lista de redes detectadas", "Recalbox detectadas en la red (hasta 4, cambio automático)"],
  same="LAS MISMAS FUNCIONES QUE EL DMD ESP32", same_boxes=[("LOS MISMOS SCRIPTS", "Nada que cambiar en la Recalbox."), ("WIDGETS Y RELOJES", "Tiempo, fecha, quiz, 15 relojes."),
                                                           ("MODO NATIVO Y PINBALL", "ZeDMD Wi-Fi: ES y Visual Pinball."), ("PÁGINA WEB", "Las mismas páginas de ajustes."), ("BOTÓN Y BRILLO", "Botón GPIO, 24 franjas horarias.")],
  foot=FOOT["es"]),
}

def draw_sd(d, x, y, s=1.0, label="RBPIDMD"):
    w, h = int(70 * s), int(92 * s)
    d.polygon([(x, y + 14 * s), (x + 14 * s, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=(30, 60, 150), outline=CYAN)
    for i in range(5): d.rectangle([x + (8 + i * 11) * s, y + 4 * s, x + (14 + i * 11) * s, y + 20 * s], fill=(230, 190, 60))
    d.rectangle([x + 8 * s, y + 40 * s, x + w - 8 * s, y + 70 * s], fill=(235, 235, 240)); d.text((x + w / 2, y + 55 * s), label, font=F(MONO_B, max(9, int(11 * s))), fill=(20, 40, 90), anchor="mm")

def draw_gear(d, cx, cy, r, col):
    import math
    for k in range(8):
        a = k * math.pi / 4
        d.polygon([(cx + (r - 2) * math.cos(a - 0.2), cy + (r - 2) * math.sin(a - 0.2)), (cx + (r + 9) * math.cos(a - 0.12), cy + (r + 9) * math.sin(a - 0.12)),
                   (cx + (r + 9) * math.cos(a + 0.12), cy + (r + 9) * math.sin(a + 0.12)), (cx + (r - 2) * math.cos(a + 0.2), cy + (r - 2) * math.sin(a + 0.2))], fill=col)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col); d.ellipse([cx - r // 2, cy - r // 2, cx + r // 2, cy + r // 2], fill=(46, 24, 14))

def draw_pi(d, x, y, s=1.0):
    d.rounded_rectangle([x, y, x + 150 * s, y + 96 * s], radius=int(6 * s), fill=(20, 110, 60), outline=(120, 220, 150), width=2)
    d.rectangle([x + 52 * s, y + 30 * s, x + 96 * s, y + 66 * s], fill=(190, 190, 195)); d.rectangle([x + 104 * s, y + 38 * s, x + 128 * s, y + 58 * s], fill=(60, 60, 70))
    for i in range(20): d.rectangle([x + (12 + i * 6) * s, y + 4 * s, x + (14 + i * 6) * s, y + 12 * s], fill=(230, 190, 60))
    d.rectangle([x + 150 * s - 4, y + 18 * s, x + 150 * s + 8 * s, y + 34 * s], fill=(190, 190, 195))
    d.text((x + 75 * s, y + 82 * s), "Raspberry Pi 3B", font=F(MONO_B, max(9, int(11 * s))), fill=(230, 245, 235), anchor="mm")

def build10(lang):
    T = T10[lang]; bg, d = canvas(T)
    top = 278; full = 1776; x0 = (W - full) // 2; gx = 24; pw = (full - 2 * gx) // 3
    # --- 3 etapes
    sh = 168
    for i, (h, tx) in enumerate(T["steps"]):
        sx = x0 + i * (pw + gx)
        d.rectangle([sx, top, sx + pw, top + sh], fill=PANEL, outline=PANEL_LN, width=2)
        d.text((sx + 14, top + 10), h, font=F(BLACK, 22), fill=CYAN)
        if i == 0: draw_sd(d, sx + 20, top + 52, 1.05)
        elif i == 1:
            draw_sd(d, sx + 14, top + 62, 0.8); draw_gear(d, sx + 120, top + 100, 22, ORANGE)
            d.polygon([(sx + 150, top + 94), (sx + 178, top + 94), (sx + 178, top + 84), (sx + 200, top + 100), (sx + 178, top + 116), (sx + 178, top + 106), (sx + 150, top + 106)], fill=GREEN)
        else: draw_pi(d, sx + 14, top + 62, 0.95)
        text_block(d, sx + 220 if i != 1 else sx + 214, top + 56, pw - (234 if i != 1 else 228), tx, F(ARIAL_B, 16), CREAM, 21)
    # --- carte a 3 partitions (a l'echelle d'une 64 Go) + materiel
    y2 = top + sh + 14; h2 = 188; wl = 1060
    panel(d, x0, y2, wl, h2, T["card"], color=GREEN)
    bx, by, bw_, bh = x0 + 16, y2 + 40, wl - 32, 54
    segs = [(0.10, CYAN, T["parts"][0], T["part_sz"][0]), (0.64, GREEN, T["parts"][1], T["part_sz"][1]), (0.26, ORANGE, T["parts"][2], T["part_sz"][2])]
    cx_ = bx
    for frac, col, lab, sz in segs:
        wseg = int(bw_ * frac)
        d.rectangle([cx_, by, cx_ + wseg - 3, by + bh], fill=col)
        d.text((cx_ + wseg // 2, by + 18), lab, font=F(BLACK, 15 if wseg > 140 else 12), fill=(15, 12, 8), anchor="mm")
        d.text((cx_ + wseg // 2, by + 38), sz, font=F(MONO_B, 13 if wseg > 140 else 11), fill=(15, 12, 8), anchor="mm")
        cx_ += wseg
    text_block(d, bx, by + bh + 12, bw_, T["card_txt"], F(ARIAL_B, 16), CREAM, 20)
    hx = x0 + wl + gx; hw_ = full - wl - gx
    panel(d, hx, y2, hw_, h2, T["hw"], color=ORANGE)
    draw_pi(d, hx + 16, y2 + 42, 0.78)
    d.line([(hx + 134, y2 + 66), (hx + 168, y2 + 66)], fill=(190, 190, 195), width=4)
    tool, _ = _tools()
    logo = tool._fit_logo_rgb(Image.open(os.path.join(HERE, "assets", "default_images", "default_RB.png")).convert("RGBA"))
    pw2 = 2 * 128 // 2 * 1
    for k in range(2):
        px0 = hx + 176 + k * 132
        tile = logo.crop((k * 64, 0, k * 64 + 64, 32)).resize((128, 64), Image.NEAREST)
        d.rectangle([px0 - 3, y2 + 38, px0 + 130, y2 + 106], fill=(60, 60, 66)); bg.paste(tile, (px0, y2 + 40))
    text_block(d, hx + 16, y2 + 126, hw_ - 32, T["hw_txt"], F(ARIAL_B, 15), CREAM, 19)
    # --- mises a jour (OTA) + reglages
    y3 = y2 + h2 + 14; h3 = 196; wu = 1060
    panel(d, x0, y3, wu, h3, T["up"], color=CYAN)
    iw = (wu - 32 - 2 * 12) // 3
    for i, (h, tx) in enumerate(T["up_items"]):
        ix = x0 + 16 + i * (iw + 12)
        d.rectangle([ix, y3 + 40, ix + iw, y3 + h3 - 14], fill=(46, 24, 14), outline=PANEL_LN, width=1)
        d.text((ix + 12, y3 + 50), h, font=F(BLACK, 16), fill=GREEN)
        text_block(d, ix + 12, y3 + 76, iw - 24, tx, F(ARIAL_B, 17), CREAM, 22)
    sx = x0 + wu + gx; sw = full - wu - gx
    panel(d, sx, y3, sw, h3, T["set"], color=ORANGE)
    bullets(d, sx + 16, y3 + 48, sw - 34, T["set_items"], size=17, lead=46)
    # --- memes fonctions
    y4 = y3 + h3 + 8
    d.text((x0, y4), T["same"], font=F(BLACK, 18), fill=CYAN)
    nb = len(T["same_boxes"]); bw = (full - (nb - 1) * 14) // nb
    for i, (h, tx) in enumerate(T["same_boxes"]):
        small_box(d, x0 + i * (bw + 14), y4 + 26, bw, 80, h, tx, bsize=15)
    footer(d, T)
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "plaquette_10_raspberry_%s.png" % lang); bg.save(path); print("ok", path)

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "9"
    langs = sys.argv[2].split(",") if len(sys.argv) > 2 else ["fr", "en", "es"]
    for l in langs:
        if which == "9": build9(l)
        elif which == "10": build10(l)

