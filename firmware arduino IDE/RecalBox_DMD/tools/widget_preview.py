# -*- coding: utf-8 -*-
# widget_preview.py -- apercu HORS LIGNE des widgets du DMD (128 x 32) : reproduit les appels de dessin du firmware
# (police 5x7 d'Adafruit_GFX, TomThumb, cercles, lignes) pour retravailler les widgets sans flasher.
# Usage : python widget_preview.py [dossier_sortie]   (ecrit widgets_sheet.png + un PNG par widget)
import math, os, re, sys
from PIL import Image, ImageDraw, ImageFont

GFX = r"D:\CROQUIS ARDUINO IDE\libraries\Adafruit_GFX_Library"
W, H = 128, 32

def load_glcd():
    t = open(os.path.join(GFX, "glcdfont.c"), encoding="utf-8", errors="ignore").read()
    body = t[t.index("{"):t.rindex("}")]
    nums = [int(x, 16) for x in re.findall(r"0x([0-9A-Fa-f]{2})", body)]
    return [nums[i * 5:(i + 1) * 5] for i in range(256)]

def load_tomthumb():
    t = open(os.path.join(GFX, "Fonts", "TomThumb.h"), encoding="utf-8", errors="ignore").read()
    t = re.sub(r"/\*.*?\*/", "", t, flags=re.S)   # commentaires (contiennent des 0x.. parasites)
    bm = re.search(r"TomThumbBitmaps\[\]\s*PROGMEM\s*=\s*\{(.*?)\};", t, re.S).group(1)
    bitmaps = [int(x, 16) for x in re.findall(r"0x([0-9A-Fa-f]{2})", bm)]
    gl = re.search(r"TomThumbGlyphs\[\]\s*PROGMEM\s*=\s*\{(.*?)\};", t, re.S).group(1)
    glyphs = [tuple(int(v) for v in g.split(",")) for g in re.findall(r"\{\s*([-\d,\s]+?)\s*\}", gl)]
    first = int(re.search(r"0x([0-9A-Fa-f]+),\s*0x([0-9A-Fa-f]+),\s*\d+\s*\}", t).group(1), 16)
    return bitmaps, glyphs, first

GLCD = load_glcd()
TT_BM, TT_GL, TT_FIRST = load_tomthumb()

class Screen:
    def __init__(self):
        self.px = [[(0, 0, 0)] * W for _ in range(H)]
        self.size = 1; self.cx = 0; self.cy = 0; self.col = (255, 255, 255)
    def pixel(self, x, y, c):
        if 0 <= x < W and 0 <= y < H: self.px[y][x] = c
    def rect(self, x, y, w, h, c):
        for j in range(h):
            for i in range(w): self.pixel(x + i, y + j, c)
    def hline(self, x, y, w, c): self.rect(x, y, w, 1, c)
    def line(self, x0, y0, x1, y1, c):
        dx, dy = abs(x1 - x0), -abs(y1 - y0); sx = 1 if x0 < x1 else -1; sy = 1 if y0 < y1 else -1; err = dx + dy
        while True:
            self.pixel(x0, y0, c)
            if x0 == x1 and y0 == y1: break
            e2 = 2 * err
            if e2 >= dy: err += dy; x0 += sx
            if e2 <= dx: err += dx; y0 += sy
    def fcircle(self, cx, cy, r, c):
        for y in range(-r, r + 1):
            for x in range(-r, r + 1):
                if x * x + y * y <= r * r + r * 0.5: self.pixel(cx + x, cy + y, c)
    def circle(self, cx, cy, r, c):
        for a in range(0, 360, 5): self.pixel(cx + int(round(r * math.cos(math.radians(a)))), cy + int(round(r * math.sin(math.radians(a)))), c)
    def text(self, s, x=None, y=None, size=None, col=None):
        if x is not None: self.cx = x
        if y is not None: self.cy = y
        if size: self.size = size
        if col: self.col = col
        for ch in s:
            o = ord(ch) if ord(ch) < 256 else 63
            for i in range(5):
                for j in range(8):
                    if GLCD[o][i] >> j & 1: self.rect(self.cx + i * self.size, self.cy + j * self.size, self.size, self.size, self.col)
            self.cx += 6 * self.size
    def tt_adv(self, ch):
        o = ord(ch) - TT_FIRST
        return TT_GL[o][3] if 0 <= o < len(TT_GL) else 4
    def tt_text(self, s, x, ybase, col):   # police TomThumb : (x, ybase) = ligne de base
        for ch in s:
            o = ord(ch) - TT_FIRST
            if 0 <= o < len(TT_GL):
                off, w, h, adv, xo, yo = TT_GL[o]
                bit = 0
                for yy in range(h):
                    for xx in range(w):
                        b = TT_BM[off + (bit >> 3)] if off + (bit >> 3) < len(TT_BM) else 0
                        if b & (0x80 >> (bit & 7)): self.pixel(x + xo + xx, ybase + yo + yy, col)
                        bit += 1
                x += adv
    def image(self, scale=6):
        im = Image.new("RGB", (W * scale, H * scale), (0, 0, 0)); d = ImageDraw.Draw(im)
        for y in range(H):
            for x in range(W):
                c = self.px[y][x]
                if c != (0, 0, 0): d.rectangle([x * scale + 1, y * scale + 1, x * scale + scale - 1, y * scale + scale - 1], fill=c)
                else: d.rectangle([x * scale + 2, y * scale + 2, x * scale + 3, y * scale + 3], fill=(14, 14, 14))
        return im

def c565(r, g, b): return (r, g, b)
YEL = (255, 255, 0); CYAN = (0, 255, 255); WHITE = (255, 255, 255); GREEN = (0, 255, 0)

# ---- Date ----
def w_date():
    s = Screen(); wd, d, mo = "VEN", "13", "OCT"
    w1 = (3 + 1 + len(d) + 1 + 3) * 12; x = (128 - w1) // 2
    s.text(wd + " ", x, 1, 2, YEL); s.text(d + " ", None, None, 2, WHITE); s.text(mo, None, None, 2, CYAN)
    line = "S42 - 2026"; s.text(line, (128 - len(line) * 6) // 2, 22, 1, (200, 200, 200))
    return s
def w_date_hol():
    s = w_date(); s.rect(0, 22, 128, 8, (0, 0, 0)); h = "FETE NATIONALE"; s.text(h, (128 - len(h) * 6) // 2, 22, 1, GREEN); return s

# ---- Ephemeride ----
def moon(s, cx, cy, rad, age, south=False):
    SYN = 29.530588853; th = 2 * math.pi * age / SYN; waxing = age < SYN / 2
    lit = (255, 240, 180); dark = (30, 30, 40)
    for dy in range(-rad, rad + 1):
        w = int(math.sqrt(rad * rad - dy * dy) + 0.5); t = int(w * math.cos(th) + (0.5 if math.cos(th) >= 0 else -0.5))
        for dx in range(-w, w + 1):
            on = (dx >= t) if waxing else (dx <= -t)
            if south: on = (dx <= -t) if waxing else (dx >= t)
            s.pixel(cx + dx, cy + dy, lit if on else dark)
def w_ephem():
    s = Screen(); moon(s, 15, 16, 13, 10.0)
    s.text("PARIS", 34, 0, 1, (150, 150, 150)); s.text("LEVER 08:05", 34, 8, 1, YEL); s.text("COUCHER 18:55", 34, 16, 1, (255, 140, 0)); s.text("10H50 LUNE 62%", 34, 24, 1, CYAN); return s

# ---- Compte a rebours ----
def w_count(days=73):
    s = Screen(); s.text("NOEL", 0, 0, 1, (210, 210, 210)); s.text("25/12", 128 - 30, 0, 1, (120, 120, 120))
    if days <= 1:
        w = "AUJOURD'HUI" if days == 0 else "DEMAIN"; x = (128 - len(w) * 12) // 2; s.text(w, x, 13, 2, (0, 255, 120) if days == 0 else YEL)
    else:
        nb = str(days); lb = "JOURS"; wn = len(nb) * 18; wl = len(lb) * 12; total = wn + 6 + wl; x0 = (128 - total) // 2
        s.text(nb, x0, 10, 3, YEL); s.text(lb, x0 + wn + 6, 16, 2, CYAN)
    return s

# ---- Meteo ----
def cloud(s, cx, cy, col):
    s.fcircle(cx - 7, cy + 3, 5, col); s.fcircle(cx, cy - 1, 7, col); s.fcircle(cx + 8, cy + 3, 5, col); s.rect(cx - 7, cy + 3, 16, 6, col)
def wx_icon(s, cls, day=True):
    cx, cy = 18, 15; lg = (190, 190, 205); dg = (105, 105, 120); blue = (70, 130, 255)
    def sun(x, y, r):
        s.fcircle(x, y, r, YEL)
        for a in range(8):
            an = a * math.pi / 4; s.line(x + int(round((r + 2) * math.cos(an))), y + int(round((r + 2) * math.sin(an))), x + int(round((r + 5) * math.cos(an))), y + int(round((r + 5) * math.sin(an))), YEL)
    def moon_(x, y): s.fcircle(x, y, 8, (255, 240, 180)); s.fcircle(x + 4, y - 3, 7, (0, 0, 0))
    if cls == 0: sun(cx, cy, 7) if day else moon_(cx, cy)
    elif cls == 1: (sun(cx - 5, cy - 4, 5) if day else moon_(cx - 5, cy - 4)); cloud(s, cx + 3, cy + 3, lg)
    elif cls == 2: cloud(s, cx - 3, cy - 5, dg); cloud(s, cx + 2, cy + 2, lg)
    elif cls in (4, 5, 7):
        cloud(s, cx, cy - 4, dg)
        for i in range(5): y = cy + 6 + (i * 5) % 16; x = cx - 10 + i * 5 + (y - cy) // 6; s.line(x, y, x - 1, y + 3, blue)
    elif cls == 6:
        cloud(s, cx, cy - 4, lg)
        for i in range(6): y = cy + 6 + (i * 4) % 17; x = cx - 11 + i * 4; s.pixel(x, y, WHITE); s.pixel(x + 1, y, WHITE); s.pixel(x, y + 1, WHITE)
    else:
        cloud(s, cx, cy - 4, dg); s.line(cx + 1, cy + 5, cx - 3, cy + 11, YEL); s.line(cx - 3, cy + 11, cx + 2, cy + 11, YEL); s.line(cx + 2, cy + 11, cx - 2, cy + 17, YEL)
def w_weather(cls, label, tmin, tmax, t, day=True):
    s = Screen(); wx_icon(s, cls, day); s.text("PARIS", 38, 0, 1, (150, 150, 150))
    s.text(str(t), 38, 9, 2, YEL); dx = s.cx; s.circle(dx + 3, 11, 2, YEL); s.text("C", dx + 8, 9, 2, YEL)
    s.text("%s %d/%d" % (label, tmin, tmax), 38, 25, 1, CYAN); return s

# ---- Stats ----
def w_stats():
    s = Screen(); s.text("AUJOURD'HUI : 12", 0, 0, 1, YEL); s.text("TOTAL : 1843", 0, 8, 1, CYAN)
    s.text("JEU: SONIC THE HE x34", 0, 16, 1, WHITE); s.text("SYS: MEGADRIVE x120", 0, 24, 1, (0, 220, 90)); return s

# ---- Citation (TomThumb, or, centre) ----
def w_quote():
    s = Screen(); lines = ["UN PETIT PAS AUJOURD'HUI", "VAUT MIEUX QU'UN GRAND", "PROJET DEMAIN."]
    for i, ln in enumerate(lines):
        wpx = sum(s.tt_adv(c) for c in ln); s.tt_text(ln, (128 - wpx) // 2, 9 + i * 7 + 0, (255, 200, 0))
    return s

SHOTS = [("Date", w_date()), ("Date (jour ferie)", w_date_hol()), ("Ephemeride", w_ephem()), ("Compte a rebours (jours)", w_count(73)), ("Compte a rebours (jour J)", w_count(0)),
         ("Meteo - clair", w_weather(0, "CLAIR", 9, 21, 18)), ("Meteo - nuageux", w_weather(2, "COUVERT", 11, 16, 14)), ("Meteo - pluie", w_weather(5, "PLUIE", 8, 13, 10)),
         ("Meteo - orage", w_weather(8, "ORAGE", 14, 22, 19)), ("Meteo - neige", w_weather(6, "NEIGE", -3, 1, -1)), ("Statistiques", w_stats()), ("Citation", w_quote())]


# ---- Date : variantes proposees (retravail 1/6) ----
def date_A():   # carte calendrier + jour de la semaine
    s = Screen(); GREY = (200, 200, 205); RED = (220, 40, 40)
    s.rect(2, 3, 30, 27, (24, 24, 30)); s.rect(2, 3, 30, 9, RED)
    for x in (8, 25): s.rect(x, 1, 2, 5, GREY)
    s.text("OCT", 2 + (30 - 18) // 2, 4, 1, WHITE)
    s.text("13", 2 + (30 - 24) // 2, 14, 2, YEL)
    s.text("VEN", 40, 2, 3, CYAN); s.text("S42 - 2026", 40, 24, 1, (200, 200, 200)); return s
def date_B():   # gros jour a gauche, jour / mois empiles
    s = Screen(); s.text("13", 4, 2, 4, WHITE)
    s.text("VEN", 62, 2, 2, YEL); s.text("OCT", 62, 18, 2, CYAN)
    s.text("2026", 100, 2, 1, (150, 150, 150)); s.text("S42", 100, 14, 1, (150, 150, 150)); return s
def date_C():   # texte d'origine + barre de semaine (jour courant allume)
    s = Screen(); wd, d, mo = "VEN", "13", "OCT"; w1 = (3 + 1 + len(d) + 1 + 3) * 12; x = (128 - w1) // 2
    s.text(wd + " ", x, 0, 2, YEL); s.text(d + " ", None, None, 2, WHITE); s.text(mo, None, None, 2, CYAN)
    today = 4   # vendredi (lundi = 0)
    for i in range(7):
        col = YEL if i == today else ((0, 110, 120) if i < today else (40, 40, 48)); s.rect(2 + i * 18, 19, 16, 3, col)
    ln = "S42 - 2026"; s.text(ln, (128 - len(ln) * 6) // 2, 24, 1, (200, 200, 200)); return s
SHOTS = [("Date A : carte calendrier", date_A()), ("Date B : gros jour", date_B()), ("Date C : barre de semaine", date_C()), ("Date actuelle", w_date())]

# ---- Fond « ciel » commun (moment de la journee + meteo) : retravail 1/6 ----
def lerp(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))
KEYS = [(0.0, (5, 8, 30), (14, 20, 50)), (4.5, (5, 8, 30), (14, 20, 50)), (6.5, (40, 50, 110), (230, 120, 70)), (9.0, (50, 120, 220), (140, 200, 250)),
        (14.0, (30, 110, 230), (120, 190, 245)), (18.0, (30, 110, 230), (120, 190, 245)), (19.8, (50, 40, 110), (240, 110, 60)), (21.5, (5, 8, 30), (14, 20, 50)), (24.0, (5, 8, 30), (14, 20, 50))]
def sky_cols(h):
    for i in range(len(KEYS) - 1):
        a, b = KEYS[i], KEYS[i + 1]
        if a[0] <= h <= b[0]:
            t = (h - a[0]) / (b[0] - a[0]); return lerp(a[1], b[1], t), lerp(a[2], b[2], t)
    return KEYS[0][1], KEYS[0][2]
def sky(s, hour, cls, f=7, dim=0.55):
    top, bot = sky_cols(hour)
    grey = (95, 100, 115)
    k = {0: 0.0, 1: 0.2, 2: 0.55, 3: 0.5, 4: 0.55, 5: 0.65, 6: 0.55, 7: 0.65, 8: 0.8}[cls]
    top = lerp(top, grey, k); bot = lerp(bot, grey, k * 0.8)
    if cls == 8: top = lerp(top, (10, 10, 24), 0.5); bot = lerp(bot, (30, 30, 50), 0.4)
    flash = (cls == 8 and f % 60 < 3)
    for y in range(H):
        c = lerp(top, bot, y / (H - 1)); c = tuple(int(v * dim) for v in c)
        if flash: c = lerp(c, (200, 200, 255), 0.28)
        for x in range(W): s.px[y][x] = c
    night = hour < 5.5 or hour >= 21
    day = not night
    if cls in (0, 1) and night:
        for i in range(16):
            if (f // 5 + i * 3) % 7 < 5: s.pixel((i * 53 + 7) % 126 + 1, (i * 29 + 3) % 18 + 1, (190, 190, 220) if i & 1 else (110, 110, 150))
    if cls in (0, 1):   # astre
        if day:
            u = max(0.0, min(1.0, (hour - 6) / 15.0)); x = int(8 + u * 112); y = int(24 - 20 * math.sin(math.pi * u))
            s.fcircle(x, y, 6, (70, 62, 18)); s.fcircle(x, y, 3, (200, 180, 60))
        else:
            u = ((hour + 3) % 24) / 8.5; x = int(10 + u * 108); y = int(20 - 14 * math.sin(math.pi * u))
            s.fcircle(x, y, 4, (190, 186, 155)); s.fcircle(x + 2, y - 2, 3, tuple(int(v * 0.55) for v in sky_cols(hour)[0]))
    cl_day = (170, 175, 190); cl_night = (60, 65, 85); ccol = tuple(int(v * 0.75) for v in (cl_night if night else cl_day))
    if cls >= 2 and cls != 3 or cls == 1:
        dark = cls in (4, 5, 7, 8); n = 2 if cls == 1 else 5
        for i in range(n):
            x = int(((i * 61 + f * (0.35 + 0.1 * i)) % 190) - 30); y = 1 + (i * 7) % 9
            col = tuple(int(v * 0.6) for v in ccol) if dark else ccol
            cloudg(s, x, y, col)
    if cls == 3:
        for i in range(6):
            off = int(8 * math.sin(f * 0.05 + i)); y = 3 + i * 5
            for x in range(0, W, 1):
                if (x + off) % 40 < 28: s.px[y][x] = lerp(s.px[y][x], (190, 190, 200), 0.35)
    if cls in (4, 5, 7, 8):
        n = {4: 14, 5: 28, 7: 22, 8: 34}[cls]; sp = {4: 1, 5: 3, 7: 2, 8: 3}[cls]
        for i in range(n):
            x = (i * 37 + (f * sp) // 3) % 128; y = (f * sp + i * 11) % 44 - 8
            if cls == 4: s.pixel(x, y, (110, 150, 240))
            else: s.line(x, y, x - 1, y + 3, (110, 150, 255))
    if cls == 6:
        for i in range(40):
            x = int((i * 31 + 4 * math.sin(f * 0.08 + i)) % 128); y = (f // 2 + i * 7) % 40 - 6
            s.pixel(x, y, (235, 235, 245))
    if cls == 8 and flash:
        s.line(60, 0, 55, 9, (255, 255, 120)); s.line(55, 9, 61, 9, (255, 255, 120)); s.line(61, 9, 54, 20, (255, 255, 120))
def cloudg(s, x, y, col):
    s.fcircle(x + 4, y + 5, 4, col); s.fcircle(x + 11, y + 3, 5, col); s.fcircle(x + 19, y + 5, 4, col); s.rect(x + 4, y + 5, 16, 4, col)
def shadow(s, txt, x, y, size, col):
    s.text(txt, x + 1, y + 1, size, (0, 0, 0)); s.text(txt, x, y, size, col)
def shadow_degree(s, x, y, col): s.circle(x + 1, y + 1, 2, (0, 0, 0)); s.circle(x, y, 2, col)
def weather_sky(cls, label, tmin, tmax, t, hour, f=7):
    s = Screen(); sky(s, hour, cls, f)
    shadow(s, "PARIS", 3, 1, 1, (235, 235, 245))
    shadow(s, label, 125 - len(label) * 6, 1, 1, (255, 255, 255))
    tx = str(t); shadow(s, tx, 3, 11, 3, (255, 240, 120)); dx = 3 + len(tx) * 18 + 2
    shadow_degree(s, dx + 1, 13, (255, 240, 120)); shadow(s, "C", dx + 6, 11, 2, (255, 240, 120))
    mm = "%d/%d" % (tmin, tmax); shadow(s, mm, 125 - len(mm) * 12, 17, 2, (140, 240, 255)); return s
def date_card(wd, d, mo, week_year, hol=None, col_day=(0, 0, 0), band=(210, 35, 35), hour=15.0, cls=0):
    s = Screen(); sky(s, hour, cls)
    s.rect(2, 2, 32, 28, (245, 245, 240)); s.rect(2, 2, 32, 9, band)
    for x in (9, 26): s.rect(x, 0, 2, 3, (230, 230, 235))
    s.text(mo, 2 + (32 - len(mo) * 6) // 2, 3, 1, WHITE)
    s.text(d, 2 + (32 - len(d) * 12) // 2, 13, 2, col_day)
    shadow(s, wd, 42, 2, 3, (255, 255, 255))
    if hol: shadow(s, hol, 42, 24, 1, (120, 255, 150))
    else: shadow(s, week_year, 42, 24, 1, (230, 230, 240))
    return s
SHOTS = [("Date : jour normal", date_card("VEN", "13", "OCT", "S42 - 2026", col_day=(0, 0, 0))),
         ("Date : dimanche", date_card("DIM", "15", "OCT", "S42 - 2026", col_day=(215, 30, 30), band=(210, 35, 35))),
         ("Date : jour ferie (nuit, pluie)", date_card("JEU", "11", "NOV", "", "ARMISTICE", col_day=(0, 150, 60), band=(0, 150, 60), hour=22.5, cls=5)),
         ("Meteo : matin, clair", weather_sky(0, "CLAIR", 9, 21, 18, 8.0)), ("Meteo : apres-midi, eclaircies", weather_sky(1, "ECLAIRCIES", 11, 19, 17, 15.0)),
         ("Meteo : nuit, clair", weather_sky(0, "CLAIR", 4, 12, 6, 23.0)), ("Meteo : couvert", weather_sky(2, "COUVERT", 11, 16, 14, 14.0)),
         ("Meteo : pluie", weather_sky(5, "PLUIE", 8, 13, 10, 11.0)), ("Meteo : orage (eclair)", weather_sky(8, "ORAGE", 14, 22, 19, 17.0, f=1)),
         ("Meteo : neige, soir", weather_sky(6, "NEIGE", -3, 1, -1, 19.8)), ("Meteo : brume, aube", weather_sky(3, "BRUME", 5, 12, 7, 6.8)), ("Meteo : soleil couchant", weather_sky(0, "CLAIR", 12, 20, 15, 19.3))]
if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    try: fnt = ImageFont.truetype("arial.ttf", 18)
    except Exception: fnt = ImageFont.load_default()
    sc = 5; cw, ch = W * sc, H * sc; cols = 2; rows = (len(SHOTS) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (cw + 20) + 20, rows * (ch + 46) + 20), (24, 24, 32)); d = ImageDraw.Draw(sheet)
    for i, (name, scr) in enumerate(SHOTS):
        im = scr.image(sc); im.save(os.path.join(out, "widget_%02d.png" % i))
        x = 20 + (i % cols) * (cw + 20); y = 20 + (i // cols) * (ch + 46)
        d.text((x, y), name, fill=(255, 209, 70), font=fnt); sheet.paste(im, (x, y + 26))
    sheet.save(os.path.join(out, "widgets_sheet.png")); print("ok", len(SHOTS))
