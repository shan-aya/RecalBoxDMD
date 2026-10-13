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
