# -*- coding: utf-8 -*-
# promo_widgets.py -- rendus LED SIMULES (128x32) des widgets du firmware 3.x pour le README et la plaquette n°7 : memes appels de dessin que le firmware
# (police 5x7, ciel, ombres), jamais une photo. Usage : python promo_widgets.py [dossier_sortie]  (defaut : ../medias/widgets)
import math, os, random, struct, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import widget_preview as wp
from widget_preview import Screen, sky, shadow, YEL, CYAN, WHITE, W, H

SC = 6   # echelle des PNG (768 x 192)

def tri(s, x, y, up, col):
    def fill(pts, c):
        ys = [p[1] for p in pts]
        for yy in range(min(ys), max(ys) + 1):
            xs = []
            for i in range(3):
                (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % 3]
                if y0 == y1: continue
                if min(y0, y1) <= yy <= max(y0, y1): xs.append(x0 + (yy - y0) * (x1 - x0) / (y1 - y0))
            if xs:
                for xx in range(int(math.floor(min(xs))), int(math.ceil(max(xs))) + 1): s.pixel(xx, yy, c)
    if up: fill([(x + 4, y + 1), (x + 1, y + 7), (x + 7, y + 7)], (0, 0, 0)); fill([(x + 3, y), (x, y + 6), (x + 6, y + 6)], col)
    else:  fill([(x + 1, y + 1), (x + 7, y + 1), (x + 4, y + 7)], (0, 0, 0)); fill([(x, y), (x + 6, y), (x + 3, y + 6)], col)

def tr(lang, fr, en, es): return {"fr": fr, "en": en, "es": es}[lang]

# ---------- Recalbox : challenge (page classement / page position), recompenses, sante ----------
def rb_challenge(lang, page, hour=15.0):
    s = Screen(); sky(s, hour, 0, 7)
    name = "JOE MAC RETURNS"; shadow(s, name, 3, 1, 1, (240, 240, 245))
    d = "3" + tr(lang, "J", "D", "J"); shadow(s, d, 125 - len(d) * 6, 1, 1, (190, 215, 255))
    if page == 0:
        top = [("LEBIGDADDY", 1699589, 1), ("VGRDAFTPUNK", 1545978, -1), ("DAGA", 1429450, 0)]
        med = [(255, 255, 0), (200, 200, 215), (205, 127, 50)]
        for i, (n, sc, mv) in enumerate(top):
            y = 9 + i * 8
            shadow(s, str(i + 1), 3, y, 1, med[i]); shadow(s, n[:10], 11, y, 1, (255, 255, 255))
            t = str(sc); shadow(s, t, 114 - len(t) * 6, y, 1, (140, 240, 255))
            if mv > 0: tri(s, 117, y - 1, True, (0, 230, 100))
            elif mv < 0: tri(s, 117, y - 1, False, (255, 70, 70))
            else: s.hline(118, y + 3, 5, (170, 170, 170))
    else:
        shadow(s, "#12", 4, 11, 3, (255, 255, 0)); shadow(s, "GG", 74, 11, 1, (190, 215, 255)); shadow(s, "5", 74, 20, 2, (0, 230, 100))
    return s

def medal(s, kind, bob=0):
    if kind == "BADGE":
        tri_pts = lambda p, c: [s.line(p[0][0], p[0][1], p[1][0], p[1][1], c)]
        for yy in range(20 + bob, 31):
            for xx in range(8 + (yy - 20) // 9, 16 - (yy - 20) // 3): s.pixel(xx, yy, (200, 40, 40))
            for xx in range(13 + (yy - 20) // 3, 20): s.pixel(xx, yy, (200, 40, 40))
        s.fcircle(14, 16 + bob, 8, (255, 255, 0)); s.fcircle(14, 16 + bob, 5, (255, 150, 0))
        for dx, dy in ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)): s.pixel(14 + dx, 16 + bob + dy, (255, 255, 255))
    elif kind == "AVATAR":
        s.fcircle(14, 37 + bob, 12, (60, 120, 255)); s.fcircle(14, 16 + bob, 6, (255, 210, 160))
    else:
        s.rect(5, 10 + bob, 18, 12, (150, 70, 220))
        for k in range(8): s.hline(5 + k, 22 + bob + k, 18 - 2 * k, (150, 70, 220))
        for dx, dy in ((0, 0), (-1, 1), (0, 1), (1, 1), (0, 2), (-2, 3), (2, 3)): s.pixel(14 + dx, 14 + bob + dy, (255, 255, 0))

def rb_rewards(lang, idx, hour=15.0):
    items = [("AVATAR", "CRO MAGNON", tr(lang, "PARTICIPER AU CHALLENGE", "JOIN THE CHALLENGE", "PARTICIPAR EN EL DESAFIO")),
             ("BADGE", "BONE AND CLUB", tr(lang, "TERMINER LE JEU", "FINISH THE GAME", "TERMINAR EL JUEGO")),
             ("TITLE", "CLAN CHIEF", tr(lang, "FINIR DANS LE TOP 3", "FINISH IN THE TOP 3", "ACABAR EN EL TOP 3"))]
    k, n, c = items[idx]
    s = Screen(); sky(s, hour, 0, 7)
    shadow(s, tr(lang, "A GAGNER", "TO WIN", "A GANAR"), 3, 1, 1, (255, 255, 0)); t = "%d/3" % (idx + 1); shadow(s, t, 125 - len(t) * 6, 1, 1, (190, 215, 255))
    medal(s, k)
    shadow(s, n[:15], 32, 11, 1, (255, 255, 0)); shadow(s, c[:15], 32, 21, 1, (140, 240, 255))
    return s

def rb_health(lang, hour=15.0, warn=None):
    s = Screen(); sky(s, hour, 0, 7)
    lab = ["TEMP", tr(lang, "ALIM", "PWR", "ALIM"), tr(lang, "HORL", "CLK", "RELO"), tr(lang, "RES", "NET", "RED"), "DISK", "MEM"]
    for i in range(6):
        cx, cy = 3 + (i % 3) * 42, 2 + (i // 3) * 10
        col = (255, 170, 0) if warn == i else (0, 220, 80)
        s.fcircle(cx + 4, cy + 4, 4, (0, 0, 0)); s.fcircle(cx + 3, cy + 3, 3, col)
        shadow(s, lab[i], cx + 10, cy, 1, (255, 255, 255))
    shadow(s, "41C", 3, 24, 1, (140, 240, 255)); shadow(s, "RAM 20%", 38, 24, 1, (140, 240, 255)); shadow(s, "SD 2%", 86, 24, 1, (140, 240, 255))
    return s

# ---------- widgets existants, version ciel ----------
def w_countdown(lang, hour=15.0):
    s = Screen(); sky(s, hour, 0, 7)
    shadow(s, tr(lang, "NOEL", "CHRISTMAS", "NAVIDAD"), 3, 1, 1, (240, 240, 245)); shadow(s, "25/12", 95, 1, 1, (190, 190, 205))
    lb = tr(lang, "JOURS", "DAYS", "DIAS"); x0 = (128 - (36 + 6 + len(lb) * 12)) // 2
    shadow(s, "73", x0, 10, 3, (255, 255, 0)); shadow(s, lb, x0 + 36 + 6, 16, 2, (190, 255, 255)); return s
def w_ephem(lang, hour=15.0):
    s = Screen(); sky(s, hour, 0, 7); wp.moon(s, 15, 16, 13, 10.0)
    shadow(s, "PARIS", 36, 1, 1, (235, 235, 245))
    tri(s, 36, 10, True, (255, 255, 0)); shadow(s, tr(lang, "LEVER", "SUNRISE", "SALIDA") + " 08:05", 46, 9, 1, (255, 255, 0))
    tri(s, 36, 18, False, (255, 150, 40)); shadow(s, tr(lang, "COUCHER", "SUNSET", "OCASO") + " 18:55", 46, 17, 1, (255, 150, 40))
    shadow(s, "10H50  " + tr(lang, "LUNE", "MOON", "LUNA") + " 62%", 36, 25, 1, (140, 240, 255)); return s
def w_stats(lang, hour=15.0):
    s = Screen(); sky(s, hour, 0, 7)
    shadow(s, tr(lang, "AUJOURD'HUI", "TODAY", "HOY") + " : 12", 3, 1, 1, (255, 255, 0)); shadow(s, "TOTAL : 1843", 3, 9, 1, (140, 240, 255))
    shadow(s, tr(lang, "JEU", "GAME", "JUEGO") + ": SONIC x34", 3, 17, 1, (255, 255, 255)); shadow(s, "SYS: MEGADRIVE x120", 3, 25, 1, (0, 230, 100)); return s
def w_date(lang, hour=15.0):
    return wp.date_card(tr(lang, "VEN", "FRI", "VIE"), "13", tr(lang, "OCT", "OCT", "OCT"), "S42 - 2026", col_day=(0, 0, 0), hour=hour)
def w_weather(lang, hour=15.0, cls=1, t=17, tmin=11, tmax=19):
    lab = {0: tr(lang, "CLAIR", "CLEAR", "DESPEJADO"), 1: tr(lang, "ECLAIRCIES", "PARTLY CLOUDY", "NUBOSO"), 2: tr(lang, "COUVERT", "OVERCAST", "CUBIERTO"),
           5: tr(lang, "PLUIE", "RAIN", "LLUVIA"), 6: tr(lang, "NEIGE", "SNOW", "NIEVE"), 8: tr(lang, "ORAGE", "STORM", "TORMENTA")}[cls]
    return wp.weather_sky(cls, lab[:13], tmin, tmax, t, hour, f=(1 if cls == 8 else 7))

# ---------- citations avec fond (raw565) ----------
def w_quote(lang, bgfile):
    s = Screen()
    try:
        data = open(bgfile, "rb").read()
        for y in range(H):
            for x in range(W):
                v = struct.unpack_from("<H", data, (y * W + x) * 2)[0]
                r, g, b = (v >> 11) & 31, (v >> 5) & 63, v & 31; s.px[y][x] = (int(r * 255 / 31 * 0.8), int(g * 255 / 63 * 0.8), int(b * 255 / 31 * 0.8))
    except Exception: pass
    lines = tr(lang, ["QUI VEUT GAGNER", "DES MILLIONS ?"], ["WHO WANTS TO BE", "A MILLIONAIRE ?"], ["QUIEN QUIERE SER", "MILLONARIO ?"])
    for i, ln in enumerate(lines):
        wpx = sum(s.tt_adv(c) for c in ln); x0 = (128 - wpx) // 2; yb = 14 + i * 8
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx or dy: s.tt_text(ln, x0 + dx, yb + dy, (0, 0, 0))
        s.tt_text(ln, x0, yb, (255, 220, 0))
    return s

# ---------- ambiances (rendus d'ambiance simplifies) ----------
def amb_plasma(t=3.0):
    s = Screen()
    for y in range(H):
        for x in range(W):
            v = math.sin(x / 9.0 + t) + math.sin(y / 5.0 + t * 1.3) + math.sin((x + y) / 11.0 - t) + math.sin(math.hypot(x - 64, y - 16) / 7.0)
            a = (v + 4) / 8; s.px[y][x] = (int(255 * (0.5 + 0.5 * math.sin(6.28 * a))), int(255 * (0.5 + 0.5 * math.sin(6.28 * a + 2.1))), int(255 * (0.5 + 0.5 * math.sin(6.28 * a + 4.2))))
    return s
def amb_lava():
    s = Screen(); blobs = [(30, 20, 7), (36, 11, 5), (70, 24, 9), (78, 9, 6), (104, 17, 6), (96, 6, 4)]
    for y in range(H):
        for x in range(W):
            f = sum(r * r / ((x - bx) ** 2 + (y - by) ** 2 + 1) for bx, by, r in blobs)
            base = (30, 4, 20)
            if f > 1.0: k = min(1.0, (f - 1.0) / 1.5); s.px[y][x] = (int(255 * (0.8 + 0.2 * k)), int(60 + 160 * k), int(20 + 40 * k))
            else: s.px[y][x] = (int(base[0] + 25 * f), base[1], int(base[2] + 15 * f))
    return s
def amb_liquid():
    s = Screen()
    for y in range(H):
        for x in range(W):
            surf = 14 + 5 * math.sin(x / 11.0 + 0.8) + 2 * math.sin(x / 4.0)
            if y > surf: d = (y - surf) / 18.0; s.px[y][x] = (int(10 + 20 * (1 - d)), int(70 + 90 * (1 - d)), int(170 + 70 * (1 - d)))
            elif y > surf - 1: s.px[y][x] = (190, 230, 255)
            else: s.px[y][x] = (6, 10, 28)
    return s
def amb_sand():
    random.seed(4); s = Screen(); c1, c2 = (240, 200, 70), (200, 60, 50)
    for x in range(W):
        h = 21 + int(5 * math.sin(x / 13.0) + 2 * math.sin(x / 3.1 + 1.0)); split = h + 5 + int(2 * math.sin(x / 5.0))
        for y in range(H):
            if y >= h:
                base = c1 if y < split else c2; j = random.randint(-18, 18); s.px[y][x] = tuple(max(0, min(255, v + j)) for v in base)
            else: s.px[y][x] = (8, 8, 20)
    return s


def amb_rain(green=False):
    random.seed(7); s = Screen(); s.rect(0, 0, W, H, (4, 8, 22) if not green else (0, 6, 0))
    for x in range(W):
        head = random.randint(-4, 36); ln = random.randint(6, 14)
        for k in range(ln):
            y = head - k
            if 0 <= y < H:
                a = 1.0 - k / ln
                s.px[y][x] = (int(60 * a) if not green else 0, int((255 if k == 0 else 170) * a) if green else int(140 * a + 30), int(255 * a) if not green else 0) if not green else (0, int(255 * a), int(40 * a))
    return s
def amb_stars():
    random.seed(11); s = Screen(); s.rect(0, 0, W, H, (2, 3, 12))
    for _ in range(190):
        x = random.uniform(-64, 64); y = random.uniform(-16, 16); z = random.uniform(0.6, 10)
        px, py = 64 + int(x / z * 8), 16 + int(y / z * 8)
        b = max(40, int(255 * (1 - z / 10)))
        if 0 <= px < W and 0 <= py < H:
            s.px[py][px] = (b, b, min(255, b + 20))
            if z < 3 and 0 <= px - 1 < W: s.px[py][px - 1] = (b // 2, b // 2, b // 2 + 10)
    return s
def amb_life(gens=40):
    random.seed(5); g = [[1 if random.random() < 0.28 else 0 for _ in range(W)] for _ in range(H)]
    for _ in range(gens):
        n = [[0] * W for _ in range(H)]
        for y in range(H):
            for x in range(W):
                c = sum(g[(y + dy) % H][(x + dx) % W] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dx or dy)
                n[y][x] = 1 if (c == 3 or (g[y][x] and c == 2)) else 0
        g = n
    s = Screen(); s.rect(0, 0, W, H, (0, 0, 0))
    for y in range(H):
        for x in range(W):
            if g[y][x]: s.px[y][x] = (60, 255, 90)
    return s
def amb_sand1():
    random.seed(3); s = Screen(); s.rect(0, 0, W, H, (8, 8, 20))
    for x in range(W):
        h = 22 + int(4 * math.sin(x / 9.0) + 2 * math.sin(x / 2.6))
        for y in range(h, H): j = random.randint(-14, 14); s.px[y][x] = (min(255, 215 + j), min(255, 175 + j), max(0, 90 + j))
    for _ in range(26):
        x = random.randint(0, W - 1); y = random.randint(0, 17); s.px[y][x] = (240, 200, 110)
    return s
def clock_over(s, text="21:45", digit=(255, 255, 255)):
    lx = [6, 30, 54, 78, 102]; mask = set()
    for ci, ch in enumerate(text):
        o = ord(ch)
        for col in range(5):
            for row in range(7):
                if wp.GLCD[o][col] >> row & 1:
                    for dy in range(4):
                        for dx in range(4): mask.add((lx[ci] + col * 4 + dx, 2 + row * 4 + dy))
    outl = set((x + dx, y + dy) for x, y in mask for dx in (-1, 0, 1) for dy in (-1, 0, 1))
    for (x, y) in outl:
        if (x, y) not in mask and 0 <= x < W and 0 <= y < H: s.px[y][x] = (0, 0, 0)
    for (x, y) in mask:
        if 0 <= x < W and 0 <= y < H: s.px[y][x] = digit
    return s
def _bg(s, bgfile, dim=0.8):
    try:
        data = open(bgfile, "rb").read()
        for y in range(H):
            for x in range(W):
                v = struct.unpack_from("<H", data, (y * W + x) * 2)[0]
                r, g, b = (v >> 11) & 31, (v >> 5) & 63, v & 31; s.px[y][x] = (int(r * 255 / 31 * dim), int(g * 255 / 63 * dim), int(b * 255 / 31 * dim))
    except Exception: pass
def _tt_outline(s, ln, x0, yb, col):
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            if dx or dy: s.tt_text(ln, x0 + dx, yb + dy, (0, 0, 0))
    s.tt_text(ln, x0, yb, col)
def w_qcm(lang, reveal, bgfile):
    s = Screen(); _bg(s, bgfile)
    q = tr(lang, ["QUELLE SOCIETE A CREE", "PAC-MAN ?"], ["WHICH COMPANY MADE", "PAC-MAN ?"], ["QUE EMPRESA CREO", "PAC-MAN ?"])
    ch = ["ATARI", "SEGA", "NAMCO"]; cc = [(255, 50, 50), (255, 255, 255), (0, 230, 70)]
    for i, ln in enumerate(q):
        wpx = sum(s.tt_adv(c) for c in ln); _tt_outline(s, ln, (128 - wpx) // 2, i * 6 + 5, (255, 255, 255))
    cy = len(q) * 6 + 3; zw = 128 // 3
    for k, c in enumerate(ch):
        wpx = sum(s.tt_adv(ch_) for ch_ in c); x = k * zw + (zw - wpx) // 2
        if not reveal: _tt_outline(s, c, x, cy + 5, cc[k])
        elif k == 2:
            _tt_outline(s, c, x, cy + 5, (0, 230, 70)); s.hline(x, cy + 7, wpx, (0, 230, 70))
        else: _tt_outline(s, c, x, cy + 5, (55, 55, 55))
    if not reveal:
        s.rect(0, 28, 70, 3, (0, 110, 255)); s.tt_text("5", 122, 31, (255, 200, 0))
    return s
def w_famous(lang, bgfile):
    s = Screen(); _bg(s, bgfile)
    q = tr(lang, ["JE PENSE, DONC JE SUIS."], ["I THINK, THEREFORE I AM."], ["PIENSO, LUEGO EXISTO."]); au = tr(lang, "DESCARTES", "DESCARTES", "DESCARTES")
    for i, ln in enumerate(q):
        wpx = sum(s.tt_adv(c) for c in ln); _tt_outline(s, ln, (128 - wpx) // 2, 13 + i * 6, (255, 220, 0))
    wpx = sum(s.tt_adv(c) for c in au); _tt_outline(s, au, (128 - wpx) // 2, 24, (190, 215, 255))
    return s

def save(s, path): s.image(SC).save(path)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "medias", "widgets")
    os.makedirs(out, exist_ok=True)
    bg = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sd_card", "widgets", "quotes", "bg", "quiz.raw565")
    for lang in ("fr", "en", "es"):
        d = os.path.join(out, lang); os.makedirs(d, exist_ok=True)
        save(w_date(lang), os.path.join(d, "date.png")); save(w_weather(lang), os.path.join(d, "weather.png")); save(w_ephem(lang), os.path.join(d, "ephemeris.png"))
        save(w_countdown(lang), os.path.join(d, "countdown.png")); save(w_stats(lang), os.path.join(d, "stats.png")); save(w_quote(lang, bg), os.path.join(d, "quote.png"))
        save(rb_challenge(lang, 0), os.path.join(d, "rb_challenge_top.png")); save(rb_challenge(lang, 1), os.path.join(d, "rb_challenge_me.png"))
        for i in range(3): save(rb_rewards(lang, i), os.path.join(d, "rb_rewards_%d.png" % i))
        save(rb_health(lang), os.path.join(d, "rb_health.png"))
        bgd = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sd_card", "widgets", "quotes", "bg")
        save(w_qcm(lang, False, os.path.join(bgd, "quiz-retrogaming.raw565")), os.path.join(d, "qcm_question.png")); save(w_qcm(lang, True, os.path.join(bgd, "quiz-retrogaming.raw565")), os.path.join(d, "qcm_answer.png")); save(w_famous(lang, os.path.join(bgd, "citations-celebres.raw565")), os.path.join(d, "quote_famous.png"))
    save(amb_plasma(), os.path.join(out, "amb_plasma.png")); save(amb_lava(), os.path.join(out, "amb_lava.png")); save(amb_liquid(), os.path.join(out, "amb_liquid.png")); save(amb_sand(), os.path.join(out, "amb_sand.png"))
    save(amb_rain(), os.path.join(out, "amb_rain.png")); save(amb_stars(), os.path.join(out, "amb_stars.png")); save(amb_life(), os.path.join(out, "amb_life.png")); save(amb_sand1(), os.path.join(out, "amb_sand1.png")); save(amb_sand(), os.path.join(out, "amb_sand2.png"))
    save(clock_over(amb_plasma()), os.path.join(out, "clk_plasma.png")); save(clock_over(amb_life()), os.path.join(out, "clk_life.png")); save(clock_over(amb_stars()), os.path.join(out, "clk_stars.png")); save(clock_over(amb_rain(True)), os.path.join(out, "clk_rain.png")); save(clock_over(amb_lava()), os.path.join(out, "clk_lava.png"))
    for lang in ("fr", "en", "es"):
        d = os.path.join(out, lang)
        for nm, (hr, cl, tt, a, b) in {"wx_clear": (11.0, 0, 21, 12, 23), "wx_part": (15.0, 1, 17, 11, 19), "wx_night": (22.5, 0, 6, 4, 12), "wx_rain": (11.0, 5, 10, 8, 13), "wx_snow": (19.8, 6, -1, -3, 1), "wx_storm": (17.0, 8, 19, 14, 22)}.items():
            save(w_weather(lang, hr, cl, tt, a, b), os.path.join(d, nm + ".png"))
    print("ok ->", out)
