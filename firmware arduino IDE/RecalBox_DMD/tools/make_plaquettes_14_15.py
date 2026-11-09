# -*- coding: utf-8 -*-
# make_plaquettes_14_15.py -- plaquettes publicitaires n°14 (widget SCORES + onglet GIF du DMD GIF Creator) et n°15 (Discord <-> DMD : GIF, citations, idees).
# 1920x1080, FR / EN / ES, meme charte que les plaquettes 6 a 13 (fonctions de make_plaquettes_9_10.py). Rendus SIMULES : les tuiles du widget Scores sont des images
# du simulateur tools/sports_test (memes algorithmes que le firmware, donnees d'exemple) ; les maquettes (GIF Creator, Discord) sont dessinees, jamais des captures.
# Usage : python make_plaquettes_14_15.py [14|15] [fr|en|es]     Sortie : promo_assets/marketing/plaquette_{14_scores_gif,15_discord}_<lang>.png
import os
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_plaquettes_9_10 as m  # noqa: E402

F, W, H = m.F, m.W, m.H
ORANGE, CYAN, GREEN, CREAM, DIM, PANEL_LN = m.ORANGE, m.CYAN, m.GREEN, m.CREAM, m.DIM, m.PANEL_LN
RED, AMBER, VIOLET = (255, 80, 80), (255, 185, 60), (170, 130, 255)
BLACK, ARIAL_B, MONO, MONO_B = m.BLACK, m.ARIAL_B, m.MONO, m.MONO_B
GIFS = os.path.join(HERE, "sports_test", "render", "gifs")
OUT = m.OUT

# ------------------------------------------------------------------------------------------------------------------------------ textes
T14 = {
 "fr": dict(
  badge1="NOUVEAUTÉS — WIDGET SCORES · DMD GIF CREATOR", badge2=m.FREE["fr"], title="SCORES & GIF",
  sub="Les scores en direct sur votre DMD — et convertissez n'importe quel GIF existant en 128×32", foot=m.FOOT["fr"],
  a="WIDGET SCORES", a_new="NOUVEAU",
  tiles=["FOOT", "BASKET", "HOCKEY", "FOOTBALL US", "BASEBALL", "RUGBY"], up_t="MATCHS À VENIR — LE BALLON TOURNE", live_t="EN DIRECT",
  a_items=["Matchs en direct, à venir (le ballon tourne) et terminés", "Foot, basket, hockey, football US, baseball, rugby", "Jusqu'à 3 compétitions et 4 équipes favorites", "Sigles usuels (OM, PSG, OL…), fond du terrain propre à chaque sport", "Sans compte ni clé · ESP32 et Raspberry Pi"],
  b="DMD GIF CREATOR — ONGLET GIF", b_new="NOUVEAU",
  b_tabs=["AUTO", "MANUEL", "TEXTSCROLL", "VIDÉO", "GIF"], b_src="GIF EXISTANT (ex. 600×100)", b_start="DÉPART", b_end="ARRIVÉE", b_res="RÉSULTAT 128×32",
  b_opts=[("Défilement intelligent", True), ("Aller-retour", True), ("Cadre manuel départ / arrivée", True)], b_speed="Vitesse", b_btns=["Depuis un lien…", "Exporter"],
  b_items=["Convertit un GIF existant : redimensionné, ou défilant s'il est trop large", "Vitesse du défilement de ×0,5 à ×3, aller-retour possible", "Cadre 128×32 placé à la main : départ et arrivée", "Ouvrez un GIF ou collez un lien, le résultat s'affiche en aperçu LED"],
  steps_a_t="SCORES EN 3 ÉTAPES", steps_a=[("OUVRIR", "Page web du DMD → Widgets → Scores"), ("CHOISIR", "Compétitions, équipes favorites, mode « à la place de » ou « en plus de »"), ("PROFITER", "Les matchs défilent sur l'écran, mis à jour tout seuls")],
  steps_b_t="GIF EN 3 ÉTAPES", steps_b=[("OUVRIR", "Onglet GIF → fichier ou « Depuis un lien… »"), ("RÉGLER", "Auto, défilement intelligent, vitesse, cadre manuel"), ("EXPORTER", "Un GIF 128×32 prêt pour votre DMD")]),
 "en": dict(
  badge1="WHAT'S NEW — SCORES WIDGET · DMD GIF CREATOR", badge2=m.FREE["en"], title="SCORES & GIF",
  sub="Live scores on your DMD — and convert any existing GIF to 128×32", foot=m.FOOT["en"],
  a="SCORES WIDGET", a_new="NEW",
  tiles=["SOCCER", "BASKETBALL", "HOCKEY", "AMERICAN FOOTBALL", "BASEBALL", "RUGBY"], up_t="UPCOMING MATCHES — THE BALL SPINS", live_t="LIVE",
  a_items=["Live, upcoming (the ball spins) and finished matches", "Soccer, basketball, hockey, American football, baseball, rugby", "Up to 3 competitions and 4 favourite teams", "Usual club codes (OM, PSG, OL…), a pitch background for each sport", "No account or key · ESP32 and Raspberry Pi"],
  b="DMD GIF CREATOR — GIF TAB", b_new="NEW",
  b_tabs=["AUTO", "MANUAL", "TEXTSCROLL", "VIDEO", "GIF"], b_src="EXISTING GIF (e.g. 600×100)", b_start="START", b_end="END", b_res="RESULT 128×32",
  b_opts=[("Smart scrolling", True), ("Back and forth", True), ("Manual start / end frame", True)], b_speed="Speed", b_btns=["From a link…", "Export"],
  b_items=["Converts an existing GIF: resized, or scrolling if it is too wide", "Scroll speed from ×0.5 to ×3, back-and-forth option", "A 128×32 frame you place yourself: start and end", "Open a GIF or paste a link, the result shows as an LED preview"],
  steps_a_t="SCORES IN 3 STEPS", steps_a=[("OPEN", "DMD web page → Widgets → Scores"), ("CHOOSE", "Competitions, favourite teams, “instead of” or “in addition to” mode"), ("ENJOY", "Matches cycle on the screen, updated by themselves")],
  steps_b_t="GIF IN 3 STEPS", steps_b=[("OPEN", "GIF tab → a file or “From a link…”"), ("TUNE", "Auto, smart scrolling, speed, manual frame"), ("EXPORT", "A 128×32 GIF ready for your DMD")]),
 "es": dict(
  badge1="NOVEDADES — WIDGET MARCADORES · DMD GIF CREATOR", badge2=m.FREE["es"], title="MARCADORES Y GIF",
  sub="Los marcadores en directo en tu DMD — y convierte cualquier GIF existente a 128×32", foot=m.FOOT["es"],
  a="WIDGET MARCADORES", a_new="NUEVO",
  tiles=["FÚTBOL", "BALONCESTO", "HOCKEY", "FÚTBOL AMERICANO", "BÉISBOL", "RUGBY"], up_t="PRÓXIMOS PARTIDOS — EL BALÓN GIRA", live_t="EN DIRECTO",
  a_items=["Partidos en directo, próximos (el balón gira) y terminados", "Fútbol, baloncesto, hockey, fútbol americano, béisbol, rugby", "Hasta 3 competiciones y 4 equipos favoritos", "Siglas habituales (OM, PSG, OL…), fondo de campo propio de cada deporte", "Sin cuenta ni clave · ESP32 y Raspberry Pi"],
  b="DMD GIF CREATOR — PESTAÑA GIF", b_new="NUEVO",
  b_tabs=["AUTO", "MANUAL", "TEXTSCROLL", "VÍDEO", "GIF"], b_src="GIF EXISTENTE (p. ej. 600×100)", b_start="INICIO", b_end="FIN", b_res="RESULTADO 128×32",
  b_opts=[("Desplazamiento inteligente", True), ("Ida y vuelta", True), ("Marco manual inicio / fin", True)], b_speed="Velocidad", b_btns=["Desde un enlace…", "Exportar"],
  b_items=["Convierte un GIF existente: redimensionado, o con desplazamiento si es demasiado ancho", "Velocidad de desplazamiento de ×0,5 a ×3, ida y vuelta opcional", "Marco 128×32 colocado a mano: inicio y fin", "Abre un GIF o pega un enlace, el resultado se ve en vista previa LED"],
  steps_a_t="MARCADORES EN 3 PASOS", steps_a=[("ABRIR", "Página web del DMD → Widgets → Marcadores"), ("ELEGIR", "Competiciones, equipos favoritos, modo «en lugar de» o «además de»"), ("DISFRUTAR", "Los partidos se alternan en pantalla, actualizados solos")],
  steps_b_t="GIF EN 3 PASOS", steps_b=[("ABRIR", "Pestaña GIF → un archivo o «Desde un enlace…»"), ("AJUSTAR", "Auto, desplazamiento inteligente, velocidad, marco manual"), ("EXPORTAR", "Un GIF 128×32 listo para tu DMD")]),
}

T15 = {
 "fr": dict(
  badge1="COMMUNAUTÉ — DISCORD ↔ DMD", badge2=m.FREE["fr"], title="DISCORD ↔ DMD",
  sub="Partagez un GIF, une citation ou une idée : du salon Discord jusqu'à l'écran de votre DMD", foot=m.FOOT["fr"].split(" · ")[0] + " · Projet communautaire, non affilié à Recalbox ni à Discord",
  lanes=[("GIFS", "PARTAGER UN GIF", ORANGE), ("QUOTES", "PARTAGER UNE CITATION", CYAN), ("IDEAS", "PROPOSER UNE IDÉE", GREEN)],
  g=[("SOUMETTRE", "/gif ou le bouton du guide : fichier ou lien, en privé"), ("CONVERTI 128×32", "Le bot convertit avec le moteur du DMD GIF Creator"), ("RELU PAR L'ÉQUIPE", "Original et converti côte à côte : Publier ou Refuser"),
     ("PUBLIÉ", "Forum + collection GitHub, auteur crédité"), ("SUR VOTRE DMD", "Copiez le GIF sur la carte SD : il joue")],
  q=[("SOUMETTRE", "/citation : type, langue, titre, texte ou fichier .txt"), ("VÉRIFIÉ", "Limites du firmware contrôlées, aperçu privé"), ("RELU PAR L'ÉQUIPE", "Validation dans le salon staff, refus avec raison"),
     ("PUBLIÉ", "Forum + dépôt GitHub : thème communautaire"), ("SUR VOTRE DMD", "Toolkit (Mode 15) : carte SD ou Wi-Fi, auteur affiché")],
  i=[("POSTER", "Un post dans le forum des idées, avec ses détails"), ("VOTER", "La communauté vote et discute"), ("STATUT", "À l'étude → Validée : elle entre dans la feuille de route"),
     ("EN COURS", "Développée puis testée sur le matériel"), ("LIVRÉE", "Annoncée avec la version : le nouveau widget est chez vous")],
  mock_ok="Publier", mock_no="Refuser", mock_orig="ORIGINAL", mock_conv="128×32", mock_by="par @pseudo", mock_type="Blague", mock_lang="FR", mock_title="Titre du thème", mock_limit=["≤ 239 caractères", "suite ≤ 79", "nom ≤ 25"],
  st=["À l'étude", "Validée", "En cours", "Livrée"], vote="votes", road="FEUILLE DE ROUTE", ann="ANNONCE", newwidget="NOUVEAU WIDGET",
  cta="Rejoignez le serveur Discord", mock_text="TEXTE (.txt)", bottom="Rien n'est publié sans relecture humaine. Les refus reçoivent toujours une explication."),
 "en": dict(
  badge1="COMMUNITY — DISCORD ↔ DMD", badge2=m.FREE["en"], title="DISCORD ↔ DMD",
  sub="Share a GIF, a quote or an idea: from the Discord channel all the way to your DMD's screen", foot=m.FOOT["en"].split(" · ")[0] + " · Community project, not affiliated with Recalbox or Discord",
  lanes=[("GIFS", "SHARE A GIF", ORANGE), ("QUOTES", "SHARE A QUOTE", CYAN), ("IDEAS", "SUGGEST AN IDEA", GREEN)],
  g=[("SUBMIT", "/gif or the guide's button: a file or a link, privately"), ("CONVERTED 128×32", "The bot converts it with the DMD GIF Creator engine"), ("TEAM REVIEW", "Original and converted side by side: Publish or Decline"),
     ("PUBLISHED", "Forum + GitHub collection, author credited"), ("ON YOUR DMD", "Copy the GIF to the SD card: it plays")],
  q=[("SUBMIT", "/citation: type, language, title, text or a .txt file"), ("CHECKED", "Firmware limits verified, private preview"), ("TEAM REVIEW", "Approval in the staff channel, refusals come with a reason"),
     ("PUBLISHED", "Forum + GitHub repository: community theme"), ("ON YOUR DMD", "Toolkit (Mode 15): SD card or Wi-Fi, author shown")],
  i=[("POST", "A post in the ideas forum, with its details"), ("VOTE", "The community votes and discusses"), ("STATUS", "Under review → Accepted: it joins the roadmap"),
     ("IN PROGRESS", "Built, then tested on the hardware"), ("SHIPPED", "Announced with the release: the new widget is yours")],
  mock_ok="Publish", mock_no="Decline", mock_orig="ORIGINAL", mock_conv="128×32", mock_by="by @nickname", mock_type="Joke", mock_lang="EN", mock_title="Theme title", mock_limit=["≤ 239 characters", "follow-up ≤ 79", "name ≤ 25"],
  st=["Under review", "Accepted", "In progress", "Shipped"], vote="votes", road="ROADMAP", ann="ANNOUNCEMENT", newwidget="NEW WIDGET",
  cta="Join the Discord server", mock_text="TEXT (.txt)", bottom="Nothing is published without human review. Declines always come with an explanation."),
 "es": dict(
  badge1="COMUNIDAD — DISCORD ↔ DMD", badge2=m.FREE["es"], title="DISCORD ↔ DMD",
  sub="Comparte un GIF, una cita o una idea: del canal de Discord hasta la pantalla de tu DMD", foot=m.FOOT["es"].split(" · ")[0] + " · Proyecto comunitario, no afiliado a Recalbox ni a Discord",
  lanes=[("GIFS", "COMPARTIR UN GIF", ORANGE), ("QUOTES", "COMPARTIR UNA CITA", CYAN), ("IDEAS", "PROPONER UNA IDEA", GREEN)],
  g=[("ENVIAR", "/gif o el botón de la guía: archivo o enlace, en privado"), ("CONVERTIDO 128×32", "El bot lo convierte con el motor del DMD GIF Creator"), ("REVISADO POR EL EQUIPO", "Original y convertido juntos: Publicar o Rechazar"),
     ("PUBLICADO", "Foro + colección en GitHub, autor acreditado"), ("EN TU DMD", "Copia el GIF a la tarjeta SD: se reproduce")],
  q=[("ENVIAR", "/citation: tipo, idioma, título, texto o archivo .txt"), ("VERIFICADO", "Límites del firmware comprobados, vista previa privada"), ("REVISADO POR EL EQUIPO", "Aprobación en el canal del staff, rechazo con motivo"),
     ("PUBLICADO", "Foro + repositorio de GitHub: tema comunitario"), ("EN TU DMD", "Toolkit (Modo 15): tarjeta SD o Wi-Fi, autor visible")],
  i=[("PUBLICAR", "Un post en el foro de ideas, con sus detalles"), ("VOTAR", "La comunidad vota y comenta"), ("ESTADO", "En estudio → Validada: entra en la hoja de ruta"),
     ("EN CURSO", "Desarrollada y probada en el hardware"), ("ENTREGADA", "Anunciada con la versión: el nuevo widget ya es tuyo")],
  mock_ok="Publicar", mock_no="Rechazar", mock_orig="ORIGINAL", mock_conv="128×32", mock_by="por @apodo", mock_type="Chiste", mock_lang="ES", mock_title="Título del tema", mock_limit=["≤ 239 caracteres", "continuación ≤ 79", "nombre ≤ 25"],
  st=["En estudio", "Validada", "En curso", "Entregada"], vote="votos", road="HOJA DE RUTA", ann="ANUNCIO", newwidget="NUEVO WIDGET",
  cta="Únete al servidor de Discord", mock_text="TEXTO (.txt)", bottom="Nada se publica sin revisión humana. Los rechazos siempre llevan una explicación."),
}

LED_GRID = (10, 10, 10)


def led_tile(img, scale):
    """Image 128x32 -> rendu point par point (grille sombre entre les LED)."""
    big = img.convert("RGB").resize((img.width * scale, img.height * scale), Image.NEAREST)
    if scale < 3:
        return big
    d = ImageDraw.Draw(big)
    for x in range(0, big.width, scale):
        d.line([(x, 0), (x, big.height)], fill=LED_GRID)
    for y in range(0, big.height, scale):
        d.line([(0, y), (big.width, y)], fill=LED_GRID)
    return big


def _bright(fr):
    return sum(1 for p in fr.getdata() if min(p) > 170)


def sim_frame(name, idx):
    """Image 128x32 numero idx de la simulation, REFUSEE si c'est une image de transition du panneau mecanique : une image complete garde le meme nombre de pixels
    clairs que ses deux voisines (le ballon qui tourne varie tres peu), une image en cours de pliage / depliage non."""
    im = Image.open(os.path.join(GIFS, "widget_%s.gif" % name))
    fr = []
    for i in (idx - 1, idx, idx + 1):
        im.seek(i)
        fr.append(im.convert("RGB").resize((128, 32), Image.NEAREST))
    c = [_bright(f) for f in fr]
    if c[1] < 30 or abs(c[1] - c[0]) > 0.05 * c[1] or abs(c[1] - c[2]) > 0.05 * c[1]:
        raise SystemExit("image %d de widget_%s : transition du panneau mecanique (pixels clairs %s) -> choisir une image complete" % (idx, name, c))
    return fr[1]


def chip(d, x, y, text, col, fg=(20, 20, 20), size=13):
    tw = int(d.textlength(text, font=F(ARIAL_B, size))) + 18
    d.rounded_rectangle([x, y, x + tw, y + size + 12], radius=9, fill=col)
    d.text((x + tw / 2, y + (size + 12) / 2), text, font=F(ARIAL_B, size), fill=fg, anchor="mm")
    return tw


def banner_image():
    """Grande banniere d'exemple (1200x200), dessinee : ciel degrade, silhouettes, texte."""
    im = Image.new("RGB", (1200, 200))
    px = ImageDraw.Draw(im)
    for y in range(200):
        k = y / 199.0
        px.line([(0, y), (1200, y)], fill=(int(40 + 215 * k), int(20 + 80 * k), int(90 - 60 * k)))
    d = ImageDraw.Draw(im)
    for i, x in enumerate(range(0, 1200, 60)):
        h = 40 + (i * 37) % 70
        d.rectangle([x, 200 - h, x + 44, 200], fill=(20, 10, 30))
    d.text((600, 92), "RETRO ARCADE", font=F(BLACK, 96), fill=(255, 235, 120), anchor="mm")
    d.ellipse([1020, 24, 1100, 104], fill=(255, 240, 200))
    return im


# ------------------------------------------------------------------------------------------------------------------------------ plaquette 14
def build14(lang):
    T = T14[lang]
    bg, d = m.canvas(T)
    lx, lw, rx, rw, top = 60, 900, 990, 870, 282
    ph = 548
    # ---- A : widget Scores
    m.panel(d, lx, top, lw, ph, T["a"], color=GREEN)
    nx = lx + 14 + int(d.textlength(T["a"], font=F(BLACK, 19))) + 12
    nw = int(d.textlength(T["a_new"], font=F(MONO_B, 15))) + 18
    d.rectangle([nx, top + 6, nx + nw, top + 28], fill=GREEN)
    d.text((nx + 9, top + 9), T["a_new"], font=F(MONO_B, 15), fill=(20, 40, 10))
    # images COMPLETES de la simulation (jamais une image de transition du panneau mecanique), verifiees par sim_frame : 6 matchs a venir (ballon / palet qui tourne) + 1 serie de scores en direct
    upcoming = [("foot", 20), ("basket", 21), ("hockey", 9), ("nfl", 21), ("baseball", 22), ("rugby", 21)]
    live = [("foot", 101, 0), ("basket", 103, 1), ("hockey", 57, 2), ("rugby", 100, 5)]      # (simulation, image, indice du libelle de sport)
    tw, th = 128 * 2, 32 * 2
    ux = lx + 14
    d.text((ux, top + 36), T["up_t"], font=F(MONO_B, 14), fill=CYAN)
    for k, (name, idx) in enumerate(upcoming):
        cx = ux + (k % 2) * (tw + 12)
        cy = top + 58 + (k // 2) * (4 * (th + 26) // 3)      # 3 rangees reparties sur la meme hauteur que les 4 tuiles « en direct »
        d.text((cx, cy), T["tiles"][k], font=F(MONO_B, 12), fill=AMBER)
        bg.paste(led_tile(sim_frame(name, idx), 2), (cx, cy + 16))
        d.rectangle([cx - 1, cy + 15, cx + tw, cy + 16 + th], outline=PANEL_LN)
    vx = ux + 2 * (tw + 12) + 26
    d.text((vx, top + 36), T["live_t"], font=F(MONO_B, 14), fill=RED)
    d.ellipse([vx - 18, top + 38, vx - 6, top + 50], fill=RED)
    for k, (name, idx, ti) in enumerate(live):
        cy = top + 58 + k * (th + 26)
        d.text((vx, cy), T["tiles"][ti], font=F(MONO_B, 12), fill=AMBER)
        bg.paste(led_tile(sim_frame(name, idx), 2), (vx, cy + 16))
        d.rectangle([vx - 1, cy + 15, vx + tw, cy + 16 + th], outline=PANEL_LN)
    by = top + 58 + 4 * (th + 26) + 6
    m.bullets(d, lx + 16, by, lw - 32, T["a_items"], size=15, lead=24)
    # ---- B : onglet GIF
    m.panel(d, rx, top, rw, ph, T["b"], color=CYAN)
    nx = rx + 14 + int(d.textlength(T["b"], font=F(BLACK, 19))) + 12
    nw = int(d.textlength(T["b_new"], font=F(MONO_B, 15))) + 18
    d.rectangle([nx, top + 6, nx + nw, top + 28], fill=GREEN)
    d.text((nx + 9, top + 9), T["b_new"], font=F(MONO_B, 15), fill=(20, 40, 10))
    wx, wy, ww = rx + 14, top + 38, rw - 28
    d.rectangle([wx, wy, wx + ww, wy + 26], fill=(70, 70, 76))
    for i, lab in enumerate(T["b_tabs"]):
        on = lab == "GIF"
        d.rectangle([wx + 6 + i * 104, wy + 3, wx + 6 + i * 104 + 98, wy + 26], fill=(30, 30, 34) if on else (100, 100, 108))
        d.text((wx + 6 + i * 104 + 49, wy + 15), lab, font=F(ARIAL_B, 13), fill=(255, 255, 255) if on else (220, 220, 225), anchor="mm")
    d.rectangle([wx, wy + 26, wx + ww, wy + 384], fill=(30, 30, 34), outline=(70, 70, 76))
    d.text((wx + 12, wy + 36), T["b_src"], font=F(MONO_B, 12), fill=(170, 170, 176))
    ban = banner_image()
    bw, bh = 520, 87
    bg.paste(ban.resize((bw, bh), Image.LANCZOS), (wx + 12, wy + 56))
    fw = int(bw * 800 / 1200)                      # cadre 4:1 = 800 px sur 1200
    for off, col, lab in ((0, (255, 80, 80), T["b_start"]), (bw - fw, (80, 255, 120), T["b_end"])):
        d.rectangle([wx + 12 + off, wy + 56, wx + 12 + off + fw, wy + 56 + bh], outline=col, width=2)
        d.text((wx + 16 + off if off == 0 else wx + 12 + off + fw - 4, wy + 56 + bh + 12), lab, font=F(MONO_B, 12), fill=col, anchor="lm" if off == 0 else "rm")
    d.line([(wx + 12 + fw // 2, wy + 56 + bh - 8), (wx + 12 + bw - fw // 2, wy + 56 + bh - 8)], fill=(255, 255, 255), width=2)
    d.polygon([(wx + 12 + bw - fw // 2, wy + 56 + bh - 8), (wx + 12 + bw - fw // 2 - 10, wy + 56 + bh - 14), (wx + 12 + bw - fw // 2 - 10, wy + 56 + bh - 2)], fill=(255, 255, 255))
    # resultat LED
    d.text((wx + 12, wy + 178), T["b_res"], font=F(MONO_B, 12), fill=(170, 170, 176))
    crop = ban.crop((0, 0, 800, 200)).resize((128, 32), Image.LANCZOS)
    res = led_tile(crop, 4)
    bg.paste(res, (wx + 12, wy + 196))
    # options
    ox = wx + 12 + res.width + 22
    oy = wy + 190
    for lab, on in T["b_opts"]:
        d.rectangle([ox, oy, ox + 16, oy + 16], fill=(245, 245, 245), outline=(120, 120, 130))
        if on:
            d.line([(ox + 3, oy + 8), (ox + 7, oy + 13), (ox + 14, oy + 3)], fill=(20, 120, 40), width=3)
        d.text((ox + 26, oy + 8), lab, font=F(ARIAL_B, 14), fill=(235, 235, 240), anchor="lm")
        oy += 26
    d.text((ox, oy + 6), T["b_speed"], font=F(ARIAL_B, 14), fill=(200, 200, 205), anchor="lm")
    sx = ox + 90
    d.rectangle([sx, oy + 4, sx + 160, oy + 8], fill=(90, 90, 98))
    d.ellipse([sx + 78, oy - 1, sx + 92, oy + 13], fill=CYAN)
    d.text((sx + 170, oy + 6), "×1.5" if lang == "en" else "×1,5", font=F(MONO_B, 14), fill=CYAN, anchor="lm")
    bx = wx + 12
    by2 = wy + 196 + res.height + 14
    for lab in T["b_btns"]:
        tw2 = int(d.textlength(lab, font=F(ARIAL_B, 14))) + 26
        d.rectangle([bx, by2, bx + tw2, by2 + 30], fill=(48, 48, 54), outline=(120, 120, 130))
        d.text((bx + tw2 / 2, by2 + 15), lab, font=F(ARIAL_B, 14), fill=(235, 235, 240), anchor="mm")
        bx += tw2 + 10
    m.bullets(d, rx + 16, wy + 394, rw - 32, T["b_items"], size=15, lead=24)
    # puces de droite sous la fenetre : on les place dans la zone libre a droite du resultat
    # ---- bas : etapes
    sy = top + ph + 14
    for gx, gw, ttl, steps, col in ((lx, lw, T["steps_a_t"], T["steps_a"], GREEN), (rx, rw, T["steps_b_t"], T["steps_b"], CYAN)):
        d.text((gx + gw / 2, sy + 10), "— " + ttl + " —", font=F(BLACK, 22), fill=(210, 190, 160), anchor="mm")
        cw = (gw - 20) // 3
        for k, (h1, body) in enumerate(steps):
            x0 = gx + k * (cw + 10)
            d.rectangle([x0, sy + 30, x0 + cw, sy + 148], fill=(38, 20, 12), outline=PANEL_LN, width=2)
            d.ellipse([x0 + 10, sy + 40, x0 + 46, sy + 76], fill=ORANGE)
            d.text((x0 + 28, sy + 58), str(k + 1), font=F(BLACK, 22), fill=(40, 15, 5), anchor="mm")
            d.text((x0 + 56, sy + 44), h1, font=F(BLACK, 17), fill=col)
            m.text_block(d, x0 + 12, sy + 84, cw - 24, body, F(ARIAL_B, 14), CREAM, 18)
    m.footer(d, T)
    return bg


# ------------------------------------------------------------------------------------------------------------------------------ plaquette 15
CARD_W, CARD_H = 330, 186
SLATE, SLATE2 = (43, 45, 49), (30, 31, 34)


def mini_slash(d, x, y, w, cmd, btn):
    d.rounded_rectangle([x, y, x + w, y + 34], radius=6, fill=SLATE2, outline=(80, 82, 88))
    d.text((x + 12, y + 17), cmd, font=F(MONO_B, 16), fill=(235, 235, 240), anchor="lm")
    chip(d, x + w - 100, y + 6, btn, (88, 101, 242), (255, 255, 255), 12)


def mini_led(bg, x, y, img, scale=2):
    t = led_tile(img, scale)
    bg.paste(t, (x, y))
    return t.size


def mini_review(bg, d, x, y, w, T, thumbs):
    d.rounded_rectangle([x, y, x + w, y + 92], radius=6, fill=SLATE, outline=(80, 82, 88))
    d.text((x + 10, y + 8), T["mock_orig"], font=F(MONO_B, 11), fill=(170, 170, 176))
    d.text((x + w // 2 + 4, y + 8), T["mock_conv"], font=F(MONO_B, 11), fill=GREEN)
    for k, im in enumerate(thumbs):
        im2 = im.resize((w // 2 - 18, (w // 2 - 18) // 4), Image.LANCZOS)
        bg.paste(im2, (x + 10 + k * (w // 2), y + 24))
    chip(d, x + 10, y + 62, T["mock_ok"], (60, 190, 90), (10, 30, 10), 12)
    chip(d, x + 100, y + 62, T["mock_no"], (200, 70, 70), (255, 255, 255), 12)


def card(bg, d, x, y, n, ttl, body, col, visual):
    d.rectangle([x, y, x + CARD_W, y + CARD_H], fill=(38, 20, 12), outline=PANEL_LN, width=2)
    d.ellipse([x + 10, y + 8, x + 42, y + 40], fill=col)
    d.text((x + 26, y + 24), str(n), font=F(BLACK, 20), fill=(30, 12, 4), anchor="mm")
    d.text((x + 52, y + 12), ttl, font=F(BLACK, 15), fill=col)
    m.text_block(d, x + 12, y + 46, CARD_W - 24, body, F(ARIAL_B, 13), CREAM, 16)
    visual(bg, d, x + 12, y + 88, CARD_W - 24)


def arrow(d, x, y, col):
    d.polygon([(x, y - 12), (x + 20, y), (x, y + 12)], fill=col)


def build15(lang):
    T = T15[lang]
    bg, d = m.canvas(T)
    banner = banner_image().resize((300, 50), Image.LANCZOS)
    led_gif = banner_image().crop((0, 0, 800, 200)).resize((128, 32), Image.LANCZOS)
    quote_led = Image.new("RGB", (128, 32), (0, 0, 0))
    qd = ImageDraw.Draw(quote_led)
    qd.text((64, 10), "INSERT COIN", font=F("consolab.ttf", 14), fill=(255, 200, 40), anchor="mm")
    qd.text((64, 25), "— @" + {"fr": "pseudo", "en": "nickname", "es": "apodo"}[lang], font=F("consola.ttf", 9), fill=(150, 200, 255), anchor="mm")
    new_led = Image.new("RGB", (128, 32), (0, 0, 0))
    nd = ImageDraw.Draw(new_led)
    nd.text((64, 16), T["newwidget"], font=F("consolab.ttf", 15), fill=(150, 255, 60), anchor="mm")
    sd_col = (60, 130, 210)

    def v_slash(cmd, btn):
        return lambda bg_, d_, x, y, w: mini_slash(d_, x, y + 10, w, cmd, btn)

    def v_conv(bg_, d_, x, y, w):
        bg_.paste(banner.resize((130, 22)), (x + 2, y + 30)); arrow(d_, x + 144, y + 41, ORANGE)
        bg_.paste(led_gif.resize((128, 32)), (x + 172, y + 26))

    def v_review(bg_, d_, x, y, w):
        mini_review(bg_, d_, x, y, w, T, [banner_image().resize((300, 50)), banner_image().crop((0, 0, 800, 200)).resize((300, 75))])

    def v_review_quote(bg_, d_, x, y, w):
        # relecture d'un theme de citations : le texte soumis (fichier .txt) a gauche, son rendu LED a droite -- pas de GIF ici
        d_.rounded_rectangle([x, y, x + w, y + 92], radius=6, fill=SLATE, outline=(80, 82, 88))
        d_.text((x + 10, y + 8), T["mock_text"], font=F(MONO_B, 11), fill=(170, 170, 176))
        d_.text((x + w // 2 + 4, y + 8), T["mock_conv"], font=F(MONO_B, 11), fill=GREEN)
        for k, ln in enumerate(["Insert coin", "| to continue"]):
            d_.text((x + 10, y + 26 + k * 15), ln, font=F(MONO, 12), fill=CREAM)
        bg_.paste(quote_led.resize((w // 2 - 18, (w // 2 - 18) // 4), Image.LANCZOS), (x + 10 + w // 2, y + 24))
        chip(d_, x + 10, y + 62, T["mock_ok"], (60, 190, 90), (10, 30, 10), 12)
        chip(d_, x + 100, y + 62, T["mock_no"], (200, 70, 70), (255, 255, 255), 12)

    def v_forum(tag, tcol):
        def f(bg_, d_, x, y, w):
            d_.rounded_rectangle([x, y + 6, x + w, y + 86], radius=6, fill=SLATE, outline=(80, 82, 88))
            d_.text((x + 10, y + 14), T["mock_title"], font=F(ARIAL_B, 14), fill=(240, 240, 245))
            cx = x + 10
            cx += chip(d_, cx, y + 38, tag, tcol, (20, 20, 20), 11) + 6
            chip(d_, cx, y + 38, T["mock_lang"], (120, 124, 132), (255, 255, 255), 11)
            d_.text((x + 10, y + 66), T["mock_by"], font=F(MONO, 12), fill=(170, 170, 176))
        return f

    def v_sd(bg_, d_, x, y, w):
        d_.rounded_rectangle([x + 20, y + 8, x + 80, y + 78], radius=5, fill=sd_col, outline=(200, 220, 255), width=2)
        d_.polygon([(x + 62, y + 8), (x + 80, y + 26), (x + 80, y + 8)], fill=(22, 12, 8))
        for k in range(4):
            d_.rectangle([x + 30 + k * 9, y + 14, x + 34 + k * 9, y + 26], fill=(220, 235, 255))
        d_.text((x + 50, y + 56), "SD", font=F(BLACK, 16), fill=(240, 248, 255), anchor="mm")
        arrow(d_, x + 100, y + 44, ORANGE)
        bg_.paste(led_gif.resize((128, 32)), (x + 134, y + 28))

    def v_modal(bg_, d_, x, y, w):
        d_.rounded_rectangle([x, y, x + w, y + 90], radius=6, fill=SLATE, outline=(80, 82, 88))
        cx = x + 10
        cx += chip(d_, cx, y + 8, T["mock_type"], CYAN, (10, 30, 40), 12) + 6
        chip(d_, cx, y + 8, T["mock_lang"], (120, 124, 132), (255, 255, 255), 12)
        d_.rectangle([x + 10, y + 36, x + w - 10, y + 54], fill=SLATE2); d_.text((x + 16, y + 45), T["mock_title"], font=F(ARIAL_B, 12), fill=(170, 170, 176), anchor="lm")
        d_.rectangle([x + 10, y + 60, x + w - 10, y + 80], fill=SLATE2); d_.text((x + 16, y + 70), "…", font=F(ARIAL_B, 12), fill=(170, 170, 176), anchor="lm")

    def v_checks(bg_, d_, x, y, w):
        for k, t in enumerate(T["mock_limit"]):
            yy = y + 8 + k * 22
            d_.line([(x + 6, yy + 9), (x + 11, yy + 14), (x + 20, yy + 3)], fill=GREEN, width=3)
            d_.text((x + 30, yy), t, font=F(ARIAL_B, 14), fill=CREAM)
        bg_.paste(quote_led.resize((128, 32)), (x + w - 134, y + 22))

    def v_quote_dmd(bg_, d_, x, y, w):
        t = led_tile(quote_led, 2)
        bg_.paste(t, (x + (w - t.width) // 2, y + 4))
        d_.text((x + w // 2, y + 4 + t.height + 12), "Mode 15 · SD / Wi-Fi", font=F(MONO_B, 12), fill=AMBER, anchor="mm")

    def v_post(bg_, d_, x, y, w):
        d_.rounded_rectangle([x, y + 4, x + w, y + 86], radius=6, fill=SLATE, outline=(80, 82, 88))
        d_.text((x + 10, y + 12), {"fr": "Widget : …", "en": "Widget: …", "es": "Widget: …"}[lang], font=F(ARIAL_B, 14), fill=(240, 240, 245))
        chip(d_, x + 10, y + 40, T["st"][0], AMBER, (30, 20, 5), 11)
        d_.text((x + w - 12, y + 66), "▲ 42 " + T["vote"], font=F(MONO_B, 13), fill=GREEN, anchor="rm")

    def v_vote(bg_, d_, x, y, w):
        for k, (lab, val) in enumerate((("▲", 42), ("▲", 17), ("▲", 5))):
            yy = y + 8 + k * 28
            d_.rectangle([x + 6, yy, x + 6 + 14 + val * 5, yy + 18], fill=(60, 150, 70))
            d_.text((x + 12 + 14 + val * 5 + 8, yy + 9), str(val), font=F(MONO_B, 13), fill=CREAM, anchor="lm")

    def v_status(bg_, d_, x, y, w):
        cols = [AMBER, CYAN, ORANGE, GREEN]
        for k, lab in enumerate(T["st"]):
            yy = y + 4 + k * 22
            d_.ellipse([x + 8, yy + 3, x + 20, yy + 15], fill=cols[k] if k <= 1 else (70, 60, 55))
            d_.text((x + 30, yy + 9), lab, font=F(ARIAL_B, 14), fill=cols[k] if k <= 1 else (150, 135, 120), anchor="lm")
        d_.text((x + w - 8, y + 30), T["road"], font=F(MONO_B, 12), fill=CYAN, anchor="rm")

    def v_wip(bg_, d_, x, y, w):
        for k in range(6):
            d_.rectangle([x + 10 + k * 44, y + 20, x + 10 + k * 44 + 36, y + 56], fill=ORANGE if k < 4 else (70, 40, 25), outline=PANEL_LN)
        d_.text((x + w // 2, y + 76), T["st"][2], font=F(BLACK, 16), fill=ORANGE, anchor="mm")

    def v_ship(bg_, d_, x, y, w):
        t = led_tile(new_led, 2)
        bg_.paste(t, (x + (w - t.width) // 2, y + 4))
        d_.text((x + w // 2, y + 4 + t.height + 12), T["ann"], font=F(MONO_B, 12), fill=GREEN, anchor="mm")

    visuals = [
        [v_slash("/gif", T["mock_ok"][:0] or {"fr": "Soumettre", "en": "Submit", "es": "Enviar"}[lang]), v_conv, v_review, v_forum({"fr": "Thème", "en": "Theme", "es": "Tema"}[lang], ORANGE), v_sd],
        [v_slash("/citation", {"fr": "Soumettre", "en": "Submit", "es": "Enviar"}[lang]), v_checks, v_review_quote, v_forum(T["mock_type"], CYAN), v_quote_dmd],
        [v_post, v_vote, v_status, v_wip, v_ship],
    ]
    steps = [T["g"], T["q"], T["i"]]
    top, gap = 268, 8
    colx = [44 + k * (CARD_W + 34) for k in range(5)]
    for li, (key, lab, col) in enumerate(T["lanes"]):
        ly = top + li * (CARD_H + 30 + gap)
        d.text((44, ly), lab, font=F(BLACK, 19), fill=col)
        d.line([(44 + int(d.textlength(lab, font=F(BLACK, 19))) + 12, ly + 12), (W - 44, ly + 12)], fill=col, width=1)
        for k in range(5):
            ttl, body = steps[li][k]
            card(bg, d, colx[k], ly + 26, k + 1, ttl, body, col, visuals[li][k])
            if k < 4:
                arrow(d, colx[k] + CARD_W + 6, ly + 26 + CARD_H // 2, col)
    d.text((W // 2, 962), T["bottom"], font=F(ARIAL_B, 19), fill=(255, 255, 255), anchor="mm")
    # invitation PERMANENTE du serveur (ids.json du bot) : QR code + lien court
    import segno
    url = "https://discord.gg/CYAyGJSvp4"
    qr = segno.make(url, error="l")
    mod = 4
    qs = (qr.symbol_size(border=0)[0]) * mod
    qb = 8                                                        # zone de silence (2 modules)
    box = qs + 2 * qb
    qx, qy = 1860 - box, 1050 - box
    d.rectangle([qx, qy, qx + box, qy + box], fill=(255, 255, 255))
    for ry, row in enumerate(qr.matrix):
        for rx_, v in enumerate(row):
            if v:
                d.rectangle([qx + qb + rx_ * mod, qy + qb + ry * mod, qx + qb + (rx_ + 1) * mod - 1, qy + qb + (ry + 1) * mod - 1], fill=(0, 0, 0))
    d.text((qx - 16, qy + box // 2 - 22), T["cta"], font=F(ARIAL_B, 18), fill=AMBER, anchor="rm")
    d.text((qx - 16, qy + box // 2 + 4), "discord.gg/CYAyGJSvp4", font=F(MONO_B, 22), fill=CYAN, anchor="rm")
    m.footer(d, T)
    return bg


def main():
    which = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] in ("14", "15") else None
    langs = [sys.argv[2]] if len(sys.argv) > 2 else ["fr", "en", "es"]
    os.makedirs(OUT, exist_ok=True)
    for lang in langs:
        if which in (None, "14"):
            p = os.path.join(OUT, "plaquette_14_scores_gif_%s.png" % lang); build14(lang).save(p); print(p)
        if which in (None, "15"):
            p = os.path.join(OUT, "plaquette_15_discord_%s.png" % lang); build15(lang).save(p); print(p)


if __name__ == "__main__":
    main()
