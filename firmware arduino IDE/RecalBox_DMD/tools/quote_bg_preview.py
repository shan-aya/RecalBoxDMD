# -*- coding: utf-8 -*-
# quote_bg_preview.py -- apercu hors ligne de FONDS raw565 pour le widget Citations (128 x 32), texte TomThumb dore par-dessus.
import math, os, random, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import widget_preview as wp
from PIL import Image, ImageDraw, ImageFont
W, H = wp.W, wp.H
rnd = np.random.RandomState(5)
def clip(a): return np.clip(a, 0, 255)
def noise(sc): return rnd.randint(-sc, sc + 1, (H, W, 1))
yy, xx = np.mgrid[0:H, 0:W].astype(float)

def bg_biscuit():   # papier de biscuit chinois : fond chaud, filet rouge, coins dores, lanternes lointaines
    img = np.zeros((H, W, 3)); img[...] = (96, 74, 46); img += noise(4)
    for x0 in (10, 118):   # lanternes tres discretes
        for dy in range(-5, 6):
            w = int(4 * math.sqrt(max(0, 1 - (dy / 5.5) ** 2))); img[16 + dy, max(0, x0 - w):x0 + w + 1] = (120, 36, 30)
    img[1, 2:W - 2] = (150, 36, 32); img[H - 2, 2:W - 2] = (150, 36, 32); img[2:H - 2, 1] = (150, 36, 32); img[2:H - 2, W - 2] = (150, 36, 32)
    for (cx, cy) in ((1, 1), (W - 2, 1), (1, H - 2), (W - 2, H - 2)): img[cy, cx] = (210, 170, 40)
    return clip(img)
def bg_parchemin():   # parchemin : vignette, bords brunis, double filet
    d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    k = np.clip(1.15 - 0.55 * d ** 2, 0.35, 1.0)[..., None]
    img = np.array((104, 78, 44)) * k + noise(5)
    img[0:1, :] *= 0.5; img[H - 1:H, :] *= 0.5; img[:, 0:1] *= 0.5; img[:, W - 1:W] *= 0.5
    img[2, 4:W - 4] = (70, 48, 26); img[H - 3, 4:W - 4] = (70, 48, 26); img[4:H - 4, 2] = (70, 48, 26); img[4:H - 4, W - 3] = (70, 48, 26)
    for (cx, cy) in ((4, 4), (W - 5, 4), (4, H - 5), (W - 5, H - 5)): img[cy - 1:cy + 2, cx - 1:cx + 2] = (70, 48, 26)
    return clip(img)
def bg_arcade():   # quiz retrogaming : grille perspective neon + lignes de balayage + etoiles pixel
    img = np.zeros((H, W, 3)); g = np.linspace(0, 1, H)[:, None, None]; img[...] = (6, 4, 30) * (1 - g) + (28, 6, 52) * g
    for i in range(14): img[rnd.randint(0, 12), rnd.randint(0, W)] = (120, 120, 190)
    hz = 15
    for k in range(1, 9):   # lignes horizontales (de plus en plus espacees)
        y = int(hz + (k / 8.0) ** 2 * (H - 1 - hz)); img[min(y, H - 1), :] = (150, 30, 170)
    for k in range(-12, 13):   # lignes de fuite
        for y in range(hz, H):
            x = int(W / 2 + k * 10 * (y - hz + 1) / (H - hz)); 
            if 0 <= x < W: img[y, x] = (0, 160, 190)
    img[::2] *= 0.82   # scanlines
    return clip(img)
def bg_rideau():   # blagues : rideau de theatre rouge, pli, frange doree, halo central
    fold = 0.55 + 0.45 * np.sin(xx * 0.55)
    base = np.stack([150 * fold, 20 * fold, 30 * fold], axis=-1) * 0.55
    halo = np.exp(-(((xx - W / 2) / 38) ** 2 + ((yy - H / 2) / 14) ** 2))[..., None]
    img = base + halo * np.array((70, 45, 25)); img[0:2, :] = (150, 110, 20); img[H - 2:H, :] = (120, 88, 16)
    for x in range(0, W, 4): img[2, x] = (190, 140, 30)
    return clip(img + noise(3))
def bg_devinette():   # devinettes : nuit sarcelle et points d'interrogation tres discrets
    g = np.linspace(0, 1, H)[:, None, None]; img = np.zeros((H, W, 3)); img[...] = np.array((6, 30, 44)) * (1 - g) + np.array((10, 52, 66)) * g
    s = wp.Screen()
    for (x, y, sz) in ((6, 4, 3), (104, 6, 3), (50, 20, 2), (80, 18, 2), (28, 22, 1)): s.text("?", x, y, sz, (0, 0, 0))
    for y in range(H):
        for x in range(W):
            if s.px[y][x] != (0, 0, 0): img[y, x] = np.array((20, 78, 96))
    return clip(img + noise(2))
def compose(bg, lines, col=(255, 200, 0)):
    s = wp.Screen()
    for y in range(H):
        for x in range(W): s.px[y][x] = tuple(int(v) for v in bg[y, x])
    for i, ln in enumerate(lines):
        wpx = sum(s.tt_adv(c) for c in ln); xx0 = (128 - wpx) // 2; yb = 9 + i * 7
        s.tt_text(ln, xx0 + 1, yb + 1, (0, 0, 0)); s.tt_text(ln, xx0, yb, col)
    return s
SH = [("Biscuit chinois : papier", bg_biscuit(), ["UN PETIT PAS AUJOURD'HUI", "VAUT MIEUX QU'UN GRAND", "PROJET DEMAIN."], (255, 205, 60)),
      ("Citations celebres : parchemin", bg_parchemin(), ["LE COEUR A SES RAISONS QUE LA", "RAISON NE CONNAIT POINT.", "- PASCAL"], (255, 215, 90)),
      ("Quiz retrogaming : grille arcade", bg_arcade(), ["QUEL JEU D'ARCADE DE 1980 MET EN", "SCENE UN GOBEUR DE PASTILLES ?", "A GALAXIAN  B PAC-MAN  C DIG DUG"], (255, 235, 90)),
      ("Blagues : rideau de theatre", bg_rideau(), ["QUE DIT UN ECRAN NOIR", "A UN ECRAN BLEU ?"], (255, 225, 120)),
      ("Devinettes : nuit et points d'interrogation", bg_devinette(), ["QU'EST-CE QUI A DES DENTS", "MAIS NE MORD JAMAIS ?"], (255, 215, 80))]

def bg_millions(frame=True):   # quiz « Qui veut gagner des millions » (style) : bleu nuit, projecteurs en eventail, cadres hexagonaux or / bleu
    img = np.zeros((H, W, 3))
    d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H * 0.9) / (H * 1.3)) ** 2)
    base = np.clip(1.0 - d * 0.9, 0.05, 1.0)[..., None]
    img[...] = np.array((8, 14, 70)) * base + np.array((2, 4, 22))
    ang = np.arctan2(yy - H * 1.6, xx - W / 2)   # faisceaux lumineux
    ray = (0.5 + 0.5 * np.sin(ang * 34))[..., None] ** 3
    img += ray * np.array((14, 30, 90)) * base
    if frame:
        def hexa(x0, x1, y0, y1, col, fill):
            h = (y1 - y0) / 2.0; cy = (y0 + y1) / 2.0
            for y in range(y0, y1 + 1):
                inset = int(round(abs(y - cy) / h * 4)) if h > 0 else 0
                xa, xb = x0 + 4 - inset, x1 - 4 + inset
                if y in (y0, y1): img[y, xa:xb + 1] = col
                else: img[y, xa:xb + 1] = fill; img[y, xa] = col; img[y, xb] = col
        hexa(3, 124, 2, 29, (200, 160, 40), (6, 10, 52))   # cadre principal or
        hexa(6, 121, 4, 27, (60, 90, 190), (8, 14, 66))    # filet bleu interieur
    return clip(img + noise(2))
SH = [("Quiz : fond projecteurs (sans cadre)", bg_millions(False), ["QUEL JEU D'ARCADE DE 1980 MET EN", "SCENE UN GOBEUR DE PASTILLES ?", "A GALAXIAN  B PAC-MAN  C DIG DUG"], (255, 235, 90)),
      ("Quiz : cadre hexagonal or / bleu", bg_millions(True), ["QUEL JEU D'ARCADE DE 1980 MET EN", "SCENE UN GOBEUR DE PASTILLES ?", "A GALAXIAN  B PAC-MAN  C DIG DUG"], (255, 235, 90)),
      ("Quiz : grille arcade (precedent)", bg_arcade(), ["QUEL JEU D'ARCADE DE 1980 MET EN", "SCENE UN GOBEUR DE PASTILLES ?", "A GALAXIAN  B PAC-MAN  C DIG DUG"], (255, 235, 90))]
if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."; os.makedirs(out, exist_ok=True)
    try: fnt = ImageFont.truetype("arial.ttf", 18)
    except Exception: fnt = ImageFont.load_default()
    sc = 5; cw, ch = W * sc, H * sc; cols = 2; rows = (len(SH) + 1) // 2
    sheet = Image.new("RGB", (cols * (cw + 20) + 20, rows * (ch + 46) + 20), (24, 24, 32)); d = ImageDraw.Draw(sheet)
    for i, (name, bg, lines, col) in enumerate(SH):
        im = compose(bg, lines, col).image(sc); x = 20 + (i % cols) * (cw + 20); y = 20 + (i // cols) * (ch + 46)
        d.text((x, y), name, fill=(255, 209, 70), font=fnt); sheet.paste(im, (x, y + 26))
    sheet.save(os.path.join(out, "quote_bg_sheet.png")); print("ok")
