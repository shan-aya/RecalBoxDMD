# -*- coding: utf-8 -*-
# make_plaquette_13.py -- plaquette publicitaire n°13 : DIAGNOSTIC (page du DMD + onglet du toolkit) et PLAYLISTS SAISONNIERES (firmware 4.01 / demon Pi 3.77 / toolkit).
# 1920x1080, FR / EN / ES, meme charte que les plaquettes 6 a 12 (fonctions de make_plaquettes_9_10.py). Tous les rendus sont SIMULES (valeurs d'exemple, aucune capture
# de reseau reel : une capture montrerait SSID, adresse MAC du point d'acces et IP locales). Le visuel « panneau diagnostic » vient de promo_assets/diag_panel_<lang>.png
# (deja publie dans medias/marketing). Les fenetres des fetes sont CALCULEES avec boot_seasons.h / playlist_seasons.h portes en Python (RecalBoxDMD_tool.season_*), jamais dessinees a la main.
# Usage : python make_plaquette_13.py [fr|en|es]     Sortie : promo_assets/marketing/plaquette_13_diag_saisons_<lang>.png   (copie a faire dans publication/medias/marketing/ a la publication)
import datetime
import os
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_plaquettes_9_10 as m  # noqa: E402
import RecalBoxDMD_tool as tool  # noqa: E402

F, W, H = m.F, m.W, m.H
ORANGE, CYAN, GREEN, CREAM, DIM, PANEL_LN = m.ORANGE, m.CYAN, m.GREEN, m.CREAM, m.DIM, m.PANEL_LN
RED, AMBER = (255, 80, 80), (255, 185, 60)
BLACK, ARIAL_B, MONO, MONO_B = m.BLACK, m.ARIAL_B, m.MONO, m.MONO_B
FW_VERSION, PI_VERSION = "4.01", "3.77"

MONTH_COL = {"halloween": (255, 120, 30), "noel": (220, 60, 60), "nouvelan": (70, 160, 255), "valentin": (255, 105, 180), "paques": (200, 230, 90)}
SUMMER = (60, 210, 150)

T13 = {
 "fr": dict(
  badge1="NOUVEAUTÉS — FIRMWARE %s · PI %s · TOOLKIT" % (FW_VERSION, PI_VERSION), badge2="GRATUIT · PROJET COMMUNAUTAIRE", title="DIAGNOSTIC & SAISONS",
  sub="Le moniteur série USB et la mesure Wi-Fi dans le toolkit — et des playlists qui suivent les fêtes de l'année", foot=m.FOOT["fr"].replace("Rendus simulés du panneau 128×32 avec les algorithmes du firmware et du toolkit", "Rendus simulés, valeurs d'exemple"),
  a1="MONITEUR SÉRIE USB", a1_new="NOUVEAU", a1_items=["Le journal du DMD en direct, sans PuTTY ni autre logiciel", "Ouvrir le port ne redémarre PAS la carte", "Filtre de lignes, Redémarrer la carte, Effacer", "Aussi par Wi-Fi : suivi des événements"], ser=dict(src="Source :", usb="USB (série)", wifi="Wi-Fi (événements)", port="Port :", baud="Débit :", btns=["Connecter", "Redémarrer la carte", "Effacer"], mask="Masquer les lignes contenant :"),
  a2="DIAGNOSTIC DANS LE TOOLKIT", a2_cells=[("Signal", "-52 dBm", GREEN), ("Qualité", "Excellent", GREEN), ("Perte", "0 % (0/20)", GREEN), ("Latence moy.", "6 ms", GREEN),
                                            ("Gigue", "3 ms", GREEN), ("Reconnexions", "0", GREEN), ("Mémoire libre", "54 Ko", AMBER), ("En marche", "8 h 31", GREEN)],
  a2_btns=["Rapport (navigateur)", "Aperçu texte", "Copier le rapport", "Exporter (.zip)"], a2_graph="Signal (dBm)",
  a2_items=["Mêmes mesures que l'écran et la page web du DMD, maintenant dans le toolkit", "ESP32 et Raspberry Pi", "Rapport d'assistance avec ANALYSE automatique des points d'attention"],
  b1="PLAYLISTS SAISONNIÈRES", b1_sub="une période qui se répète chaque année",
  months=["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"], fetes={"halloween": "Halloween", "noel": "Noël", "nouvelan": "Nouvel An", "valentin": "St-Valentin", "paques": "Pâques"},
  summer="Été (dates libres)",
  b2="PÉRIODES", b2_cols=["Fête", "du", "au", "Playlist", "Mode"], mode_excl="Exclusive", mode_mix="Mixée",
  alert_block="Recouvre la période 3 : deux périodes exclusives ne peuvent pas se recouvrir.", alert_warn="Recouvre la période 1 (autorisé : l'une est mixée).",
  boxes=[("EXCLUSIVE OU MIXÉE", "Exclusive : remplace la playlist par défaut. Mixée : s'y ajoute."), ("CHAQUE ANNÉE", "Fêtes du calendrier (Pâques calculé) ou dates libres, y compris à cheval sur le 31/12."),
         ("CHEVAUCHEMENTS", "Bloquante entre deux exclusives, simple avertissement si l'une est mixée."), ("PARTOUT", "Page web du DMD, onglet Playlist du toolkit, Raspberry Pi.")],
  steps_t="EN 3 ÉTAPES", steps=[("OUVRIR", "Onglet Playlist du toolkit → « Playlists saisonnières… » (ou la page web du DMD)"), ("PLANIFIER", "Choisissez la fête ou les dates, la playlist, exclusive ou mixée"),
                               ("ENREGISTRER", "Sur la carte SD ou par Wi-Fi : le DMD suit les saisons tout seul")]),
 "en": dict(
  badge1="WHAT'S NEW — FIRMWARE %s · PI %s · TOOLKIT" % (FW_VERSION, PI_VERSION), badge2="FREE · COMMUNITY PROJECT", title="DIAGNOSTICS & SEASONS",
  sub="The USB serial monitor and Wi-Fi measurement in the toolkit — and playlists that follow the holidays of the year", foot=m.FOOT["en"].replace("Simulated renders of the 128×32 panel using the firmware's and toolkit's own algorithms", "Simulated renders, example values"),
  a1="USB SERIAL MONITOR", a1_new="NEW", a1_items=["The DMD's live log, no PuTTY or other software needed", "Opening the port does NOT restart the board", "Line filter, Restart the board, Clear", "Also over Wi-Fi: event tracking"], ser=dict(src="Source:", usb="USB (serial)", wifi="Wi-Fi (events)", port="Port:", baud="Baud:", btns=["Connect", "Restart the board", "Clear"], mask="Hide lines containing:"),
  a2="DIAGNOSTICS IN THE TOOLKIT", a2_cells=[("Signal", "-52 dBm", GREEN), ("Quality", "Excellent", GREEN), ("Loss", "0 % (0/20)", GREEN), ("Avg latency", "6 ms", GREEN),
                                            ("Jitter", "3 ms", GREEN), ("Reconnections", "0", GREEN), ("Free memory", "54 KB", AMBER), ("Uptime", "8 h 31", GREEN)],
  a2_btns=["Report (browser)", "Text preview", "Copy report", "Export (.zip)"], a2_graph="Signal (dBm)",
  a2_items=["Same measurements as the DMD's screen and web page, now in the toolkit", "ESP32 and Raspberry Pi", "Support report with AUTOMATIC analysis of the points to watch"],
  b1="SEASONAL PLAYLISTS", b1_sub="a period that repeats every year",
  months=["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"], fetes={"halloween": "Halloween", "noel": "Christmas", "nouvelan": "New Year", "valentin": "Valentine's", "paques": "Easter"},
  summer="Summer (custom dates)",
  b2="PERIODS", b2_cols=["Holiday", "from", "to", "Playlist", "Mode"], mode_excl="Exclusive", mode_mix="Mixed",
  alert_block="Overlaps period 3: two exclusive periods cannot overlap.", alert_warn="Overlaps period 1 (allowed: one is mixed).",
  boxes=[("EXCLUSIVE OR MIXED", "Exclusive: replaces the default playlist. Mixed: is added to it."), ("EVERY YEAR", "Calendar holidays (Easter computed) or custom dates, even across 31/12."),
         ("OVERLAP ALERT", "Blocking between two exclusive periods, a simple warning if one is mixed."), ("EVERYWHERE", "DMD web page, the toolkit's Playlist tab, Raspberry Pi.")],
  steps_t="IN 3 STEPS", steps=[("OPEN", "Toolkit Playlist tab → “Seasonal playlists…” (or the DMD web page)"), ("SCHEDULE", "Pick the holiday or the dates, the playlist, exclusive or mixed"),
                               ("SAVE", "To the SD card or over Wi-Fi: the DMD follows the seasons by itself")]),
 "es": dict(
  badge1="NOVEDADES — FIRMWARE %s · PI %s · TOOLKIT" % (FW_VERSION, PI_VERSION), badge2="GRATIS · PROYECTO COMUNITARIO", title="DIAGNÓSTICO Y TEMPORADAS",
  sub="El monitor serie USB y la medida Wi-Fi en el toolkit — y listas que siguen las fiestas del año", foot=m.FOOT["es"].replace("Renders simulados del panel 128×32 con los algoritmos del firmware y del toolkit", "Renders simulados, valores de ejemplo"),
  a1="MONITOR SERIE USB", a1_new="NUEVO", a1_items=["El registro del DMD en directo, sin PuTTY ni otro programa", "Abrir el puerto NO reinicia la placa", "Filtro de líneas, Reiniciar la placa, Borrar", "También por Wi-Fi: seguimiento de eventos"], ser=dict(src="Fuente:", usb="USB (serie)", wifi="Wi-Fi (eventos)", port="Puerto:", baud="Baudios:", btns=["Conectar", "Reiniciar la placa", "Borrar"], mask="Ocultar líneas que contengan:"),
  a2="DIAGNÓSTICO EN EL TOOLKIT", a2_cells=[("Señal", "-52 dBm", GREEN), ("Calidad", "Excelente", GREEN), ("Pérdida", "0 % (0/20)", GREEN), ("Latencia media", "6 ms", GREEN),
                                           ("Jitter", "3 ms", GREEN), ("Reconexiones", "0", GREEN), ("Memoria libre", "54 KB", AMBER), ("En marcha", "8 h 31", GREEN)],
  a2_btns=["Informe (navegador)", "Vista de texto", "Copiar informe", "Exportar (.zip)"], a2_graph="Señal (dBm)",
  a2_items=["Las mismas medidas que la pantalla y la página web del DMD, ahora en el toolkit", "ESP32 y Raspberry Pi", "Informe de soporte con ANÁLISIS automático de los puntos a vigilar"],
  b1="LISTAS DE TEMPORADA", b1_sub="un período que se repite cada año",
  months=["E", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"], fetes={"halloween": "Halloween", "noel": "Navidad", "nouvelan": "Año Nuevo", "valentin": "San Valentín", "paques": "Pascua"},
  summer="Verano (fechas libres)",
  b2="PERÍODOS", b2_cols=["Fiesta", "del", "al", "Lista", "Modo"], mode_excl="Exclusiva", mode_mix="Mixta",
  alert_block="Se solapa con el período 3: dos períodos exclusivos no pueden solaparse.", alert_warn="Se solapa con el período 1 (permitido: uno es mixto).",
  boxes=[("EXCLUSIVA O MIXTA", "Exclusiva: sustituye a la lista predeterminada. Mixta: se añade a ella."), ("CADA AÑO", "Fiestas del calendario (Pascua calculada) o fechas libres, incluso a caballo del 31/12."),
         ("SOLAPAMIENTOS", "Bloqueante entre dos exclusivas, solo un aviso si una es mixta."), ("EN TODAS PARTES", "Página web del DMD, pestaña Playlist del toolkit, Raspberry Pi.")],
  steps_t="EN 3 PASOS", steps=[("ABRIR", "Pestaña Playlist del toolkit → «Listas de temporada…» (o la página web del DMD)"), ("PROGRAMAR", "Elige la fiesta o las fechas, la lista, exclusiva o mixta"),
                              ("GUARDAR", "En la tarjeta SD o por Wi-Fi: el DMD sigue las estaciones solo")]),
}


def day_of_year(y, md):
    return (datetime.date(y, md // 100, md % 100) - datetime.date(y, 1, 1)).days


def fete_spans(year):
    """Fenetres (jours depuis le 1er janvier de `year`, jour de fin inclus) de chaque fete, calculees avec les memes fonctions que le toolkit / le firmware ;
    une fenetre a cheval sur le 31/12 est coupee en deux segments."""
    base = tool._season_days(year, 1, 1)
    out = {}
    for name in tool.SEASON_FETES:
        st, en = tool._season_span({"fete": name, "start": 0, "end": 0}, year)
        segs = []
        for a, b in ((st - base, en - base), (st - base - 365, en - base - 365)):   # annee courante / fenetre commencee l'annee precedente
            lo, hi = max(a, 0), min(b, 364)
            if lo <= hi:
                segs.append((lo, hi))
        out[name] = segs
    return out


def draw_timeline(bg, d, x, y, w, h, T):
    """Frise de l'annee : mois, fenetres des fetes, plage libre d'ete ; ligne « aujourd'hui »."""
    year = 2027
    span = fete_spans(year)
    left, right = x + 14, x + w - 14
    bar_y, bar_h = y + 78, 38
    scale = (right - left) / 365.0
    d.rectangle([left, bar_y, right, bar_y + bar_h], fill=(22, 12, 8), outline=PANEL_LN)
    for mth in range(12):
        s = day_of_year(year, (mth + 1) * 100 + 1)
        e = day_of_year(year, (mth + 2) * 100 + 1) if mth < 11 else 365
        mx = left + s * scale
        d.line([(mx, bar_y), (mx, bar_y + bar_h + 6)], fill=PANEL_LN)
        d.text((left + (s + e) / 2 * scale, bar_y + bar_h + 16), T["months"][mth], font=F(MONO_B, 15), fill=DIM, anchor="mm")
    # plage libre d'ete (01/07 -> 31/08) : bande basse, mixee
    s, e = day_of_year(year, 701), day_of_year(year, 831)
    d.rectangle([left + s * scale, bar_y + bar_h + 30, left + (e + 1) * scale, bar_y + bar_h + 44], fill=SUMMER)
    d.text((left + (s + e) / 2 * scale, bar_y + bar_h + 58), T["summer"], font=F(ARIAL_B, 14), fill=SUMMER, anchor="mm")
    placed = []
    for name, segs in span.items():
        col = MONTH_COL[name]
        for lo, hi in segs:
            d.rectangle([left + lo * scale, bar_y + 2, left + (hi + 1) * scale, bar_y + bar_h - 2], fill=col)
        lo, hi = max(segs, key=lambda s_: s_[1] - s_[0])
        cx = left + (lo + hi + 1) / 2 * scale
        if name == "nouvelan":
            cx = left + 6 * scale                               # petit segment de janvier : etiquette au-dessus, a gauche
        lab = T["fetes"][name]
        tw = d.textlength(lab, font=F(ARIAL_B, 15))
        # etiquettes au-dessus de la barre, decalees pour ne pas se chevaucher
        lx = min(max(cx, left + tw / 2), right - tw / 2)
        row = 0
        while any(abs(lx - px) < (tw + ptw) / 2 + 8 and row == pr for px, ptw, pr in placed):
            row += 1
        placed.append((lx, tw, row))
        ly = y + 58 - row * 20
        d.text((lx, ly), lab, font=F(ARIAL_B, 15), fill=col, anchor="mm")
        d.line([(cx, ly + 9), (cx, bar_y + 2)], fill=col, width=1)


def draw_rules(bg, d, x, y, w, T):
    cols = [(0, 170), (170, 80), (250, 80), (330, 190), (520, 130)]
    d.rectangle([x, y, x + w, y + 22], fill=(60, 30, 18))
    for (cx, cw), lab in zip(cols, T["b2_cols"]):
        d.text((x + 12 + cx, y + 11), lab.upper(), font=F(MONO_B, 13), fill=CYAN, anchor="lm")
    rows = [("halloween", "15/10", "02/11", "Halloween", T["mode_excl"], ORANGE),
            ("noel", "10/12", "26/12", "Noel", T["mode_excl"], RED),
            ("", "01/07", "31/08", "Ete", T["mode_mix"], SUMMER)]
    rr = y + 26
    for fete, a, b, pl, mode, col in rows:
        d.rectangle([x, rr, x + w, rr + 30], fill=(38, 20, 12), outline=PANEL_LN)
        d.rectangle([x + 6, rr + 8, x + 16, rr + 22], fill=col)
        name = T["fetes"][fete] if fete else {"fr": "Dates libres", "en": "Custom dates", "es": "Fechas libres"}[T["lang"]]
        for (cx, cw), txt in zip(cols, (name, a, b, pl + ".txt", mode)):
            d.text((x + 12 + cx + (14 if cx == 0 else 0), rr + 15), txt, font=F(ARIAL_B, 15), fill=CREAM, anchor="lm")
        rr += 34
    return rr


def alert_line(d, x, y, w, text, color, kind):
    d.rectangle([x, y, x + w, y + 28], fill=(34, 16, 12), outline=color)
    if kind == "block":
        d.ellipse([x + 8, y + 6, x + 24, y + 22], fill=color)
        d.rectangle([x + 12, y + 13, x + 20, y + 15], fill=(255, 255, 255))
    else:
        d.polygon([(x + 16, y + 5), (x + 26, y + 23), (x + 6, y + 23)], fill=color)
        d.text((x + 16, y + 18), "!", font=F(BLACK, 13), fill=(30, 15, 5), anchor="mm")
    d.text((x + 36, y + 14), text, font=F(ARIAL_B, 15), fill=color, anchor="lm")


def draw_tab_mock(bg, d, x, y, w, h, T):
    """Onglet Diagnostic du toolkit (simule) : grille de mesures, courbe, boutons du rapport."""
    d.rectangle([x, y, x + w, y + 24], fill=(70, 70, 76))
    for i, lab in enumerate(["Main", "Playlist", {"fr": "Avancé", "en": "Advanced", "es": "Avanzado"}[T["lang"]], "Logs", "Diagnostic"]):
        on = lab == "Diagnostic"
        tw = 86 if lab != "Diagnostic" else 104
        d.rectangle([x + 6 + i * 92, y + 3, x + 6 + i * 92 + tw, y + 24], fill=(30, 30, 34) if on else (100, 100, 108))
        d.text((x + 6 + i * 92 + tw / 2, y + 14), lab, font=F(ARIAL_B, 13), fill=(255, 255, 255) if on else (220, 220, 225), anchor="mm")
    d.rectangle([x, y + 24, x + w, y + h], fill=(30, 30, 34), outline=(70, 70, 76))
    cw, ch_ = (w - 28) // 4, 44
    for i, (lab, val, col) in enumerate(T["a2_cells"]):
        cx, cy = x + 14 + (i % 4) * cw, y + 36 + (i // 4) * ch_
        d.text((cx, cy), lab, font=F(ARIAL_B, 13), fill=(170, 170, 176))
        d.text((cx, cy + 18), val, font=F(BLACK, 19), fill=col)
    gy = y + 36 + 2 * ch_ + 4
    d.rectangle([x + 14, gy, x + w - 14, gy + 44], fill=(20, 26, 52), outline=(50, 60, 100))
    pts = [(x + 14 + i * (w - 28) / 59.0, gy + 22 + 9 * __import__("math").sin(i / 4.0) + (i % 7) * 0.8) for i in range(60)]
    d.line(pts, fill=(110, 170, 255), width=2)
    d.text((x + 20, gy + 4), T["a2_graph"], font=F(MONO, 11), fill=(130, 150, 200))
    by = gy + 54
    bx = x + 14
    for lab in T["a2_btns"]:
        tw = int(d.textlength(lab, font=F(ARIAL_B, 13))) + 22
        d.rectangle([bx, by, bx + tw, by + 28], fill=(48, 48, 54), outline=(120, 120, 130))
        d.text((bx + tw / 2, by + 14), lab, font=F(ARIAL_B, 13), fill=(235, 235, 240), anchor="mm")
        bx += tw + 8


def box(d, x, y, w, h, head, body, hcol):
    d.rectangle([x, y, x + w, y + h], fill=(38, 20, 12), outline=PANEL_LN, width=2)
    d.text((x + 12, y + 7), head, font=F(BLACK, 15), fill=hcol)
    m.text_block(d, x + 12, y + 30, w - 24, body, F(ARIAL_B, 14), CREAM, 17)


SERIAL_LINES = [   # lignes REELLES du journal serie du firmware (memes formats), valeurs d'exemple
    ("14:07:02.118", "[BOOT] firmware RawEdition v4.01", (170, 230, 170)),
    ("14:07:04.931", "[WIFI] connected: 192.168.1.50 rssi=-52 ch=6", (170, 230, 170)),
    ("14:07:10.402", "[CLOCK] NTP sync OK", (170, 230, 170)),
    ("14:07:10.417", "[SEASON] playlist saisonniere exclusive Halloween.txt", (255, 190, 90)),
    ("14:07:16.060", "[PLAYLIST] cached idx ok gifCount=20", (170, 230, 170)),
    ("14:07:23.775", "[UDPCHK] pong recu, latence=6ms", (170, 230, 170)),
    ("14:07:31.204", "[UDP] 192.168.1.40 -> CMD=game ARG=atari2600/Pitfall", (150, 200, 255)),
    ("14:07:31.231", "[LATENCY] game recv->dispatch=27ms", (150, 200, 255)),
]


def draw_serial(bg, d, x, y, w, h, T):
    """Console serie du toolkit (simulee) : source, port, debit, boutons, filtre, journal."""
    S = T["ser"]
    d.rectangle([x, y, x + w, y + h], fill=(30, 30, 34), outline=(70, 70, 76))
    d.text((x + 10, y + 8), S["src"], font=F(ARIAL_B, 13), fill=(200, 200, 205))
    for i, (lab, on) in enumerate(((S["usb"], True), (S["wifi"], False))):
        cx = x + 10 + int(d.textlength(S["src"], font=F(ARIAL_B, 13))) + 12 + i * 150
        d.ellipse([cx, y + 9, cx + 13, y + 22], outline=(200, 200, 205), width=2)
        if on:
            d.ellipse([cx + 3, y + 12, cx + 10, y + 19], fill=(255, 200, 40))
        d.text((cx + 20, y + 8), lab, font=F(ARIAL_B, 13), fill=(235, 235, 240))
    d.text((x + 10, y + 34), S["port"], font=F(ARIAL_B, 13), fill=(200, 200, 205))
    px0 = x + 10 + int(d.textlength(S["port"], font=F(ARIAL_B, 13))) + 8
    d.rectangle([px0, y + 31, px0 + 250, y + 52], fill=(245, 245, 245))
    d.text((px0 + 6, y + 41), "COM4 — Silicon Labs CP210x (ESP32)", font=F(ARIAL_B, 12), fill=(30, 30, 30), anchor="lm")
    bx = px0 + 262
    d.text((bx, y + 34), S["baud"], font=F(ARIAL_B, 13), fill=(200, 200, 205))
    bx += int(d.textlength(S["baud"], font=F(ARIAL_B, 13))) + 6
    d.rectangle([bx, y + 31, bx + 70, y + 52], fill=(245, 245, 245))
    d.text((bx + 6, y + 41), "115200", font=F(ARIAL_B, 12), fill=(30, 30, 30), anchor="lm")
    by = y + 62
    bx = x + 10
    for lab in S["btns"]:
        tw = int(d.textlength(lab, font=F(ARIAL_B, 13))) + 22
        d.rectangle([bx, by, bx + tw, by + 26], fill=(48, 48, 54), outline=(120, 120, 130))
        d.text((bx + tw / 2, by + 13), lab, font=F(ARIAL_B, 13), fill=(235, 235, 240), anchor="mm")
        bx += tw + 8
    my = y + 94
    d.text((x + 10, my + 11), S["mask"], font=F(ARIAL_B, 12), fill=(170, 170, 176), anchor="lm")
    fx = x + 10 + int(d.textlength(S["mask"], font=F(ARIAL_B, 12))) + 8
    d.rectangle([fx, my, fx + 100, my + 22], fill=(245, 245, 245))
    d.text((fx + 6, my + 11), "LOOPDIAG", font=F(ARIAL_B, 12), fill=(30, 30, 30), anchor="lm")
    ly = y + 124
    d.rectangle([x + 10, ly, x + w - 10, y + h - 10], fill=(8, 10, 8), outline=(60, 60, 64))
    for i, (ts, txt, col) in enumerate(SERIAL_LINES):
        yy = ly + 8 + i * 17
        if yy + 14 > y + h - 12:
            break
        d.text((x + 18, yy), ts, font=F(MONO, 12), fill=(110, 120, 110))
        d.text((x + 18 + 96, yy), txt, font=F(MONO, 12), fill=col)


def build(lang):
    T = dict(T13[lang]); T["lang"] = lang
    bg, d = m.canvas(T)
    lx, lw, rx, rw = 60, 900, 990, 870
    top = 282
    # ---------------------------------------------------------------- colonne gauche : DIAGNOSTIC
    m.panel(d, lx, top, lw, 300, T["a1"], color=GREEN)
    d.text((lx + 16 + d.textlength(T["a1"], font=F(BLACK, 19)) + 12, top + 9), T["a1_new"], font=F(MONO_B, 15), fill=(20, 40, 10))
    nx = lx + 16 + int(d.textlength(T["a1"], font=F(BLACK, 19))) + 8
    d.rectangle([nx, top + 6, nx + int(d.textlength(T["a1_new"], font=F(MONO_B, 15))) + 18, top + 28], fill=GREEN)
    d.text((nx + 9, top + 9), T["a1_new"], font=F(MONO_B, 15), fill=(20, 40, 10))
    draw_serial(bg, d, lx + 14, top + 36, 560, 252, T)
    m.bullets(d, lx + 14 + 560 + 18, top + 46, lw - 560 - 14 - 18 - 14, T["a1_items"], size=16, lead=24)
    y2 = top + 300 + 10
    m.panel(d, lx, y2, lw, 258, T["a2"], color=CYAN)
    draw_tab_mock(bg, d, lx + 14, y2 + 34, 540, 214, T)
    m.bullets(d, lx + 14 + 540 + 20, y2 + 44, lw - 540 - 14 - 20 - 14, T["a2_items"], size=17, lead=26)
    # ---------------------------------------------------------------- colonne droite : SAISONS
    m.panel(d, rx, top, rw, 196, T["b1"], color=ORANGE)
    d.text((rx + 16 + d.textlength(T["b1"], font=F(BLACK, 19)) + 14, top + 11), "— " + T["b1_sub"], font=F(ARIAL_B, 15), fill=DIM)
    draw_timeline(bg, d, rx, top + 8, rw, 180, T)
    m.panel(d, rx, top + 206, rw, 232, T["b2"], color=CYAN)
    rr = draw_rules(bg, d, rx + 14, top + 238, rw - 28, T)
    alert_line(d, rx + 14, rr + 2, rw - 28, T["alert_block"], RED, "block")
    alert_line(d, rx + 14, rr + 34, rw - 28, T["alert_warn"], AMBER, "warn")
    bw_, bh_ = (rw - 3 * 10) // 4, 118
    for i, (head, body) in enumerate(T["boxes"]):
        box(d, rx + i * (bw_ + 10), top + 448, bw_, bh_, head, body, (GREEN, CYAN, ORANGE, GREEN)[i])
    # ---------------------------------------------------------------- etapes
    sy = 872
    d.text((W // 2, sy), "—  %s  —" % T["steps_t"], font=F(BLACK, 22), fill=(200, 160, 120), anchor="mm")
    sw_ = (W - 120 - 2 * 20) // 3
    for i, (head, body) in enumerate(T["steps"]):
        sx = 60 + i * (sw_ + 20)
        d.rectangle([sx, sy + 20, sx + sw_, sy + 112], fill=(34, 18, 11), outline=PANEL_LN, width=2)
        d.ellipse([sx + 14, sy + 44, sx + 62, sy + 92], fill=ORANGE)
        d.text((sx + 38, sy + 68), str(i + 1), font=F(BLACK, 28), fill=(20, 10, 5), anchor="mm")
        d.text((sx + 76, sy + 32), head, font=F(BLACK, 20), fill=CYAN)
        m.text_block(d, sx + 76, sy + 58, sw_ - 90, body, F(ARIAL_B, 15), CREAM, 19)
    m.footer(d, T)
    out = os.path.join(m.OUT, "plaquette_13_diag_saisons_%s.png" % lang)
    os.makedirs(m.OUT, exist_ok=True)
    bg.save(out, optimize=True)
    return out


if __name__ == "__main__":
    for lg in (sys.argv[1:] or ["fr", "en", "es"]):
        print(build(lg))
