import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
base = r"F:\RETROBOXLED.worktrees\dev-deco-widgets\firmware arduino IDE\RecalBox_DMD"
sys.path.insert(0, base + r"\tools")
import quote_bg_preview as qb
def load(name):
    raw = np.fromfile(base + r"\sd_card\widgets\quotes\bg\%s.raw565" % name, dtype="<u2").reshape(32, 128).astype(np.uint16)
    return np.stack([((raw >> 11) & 31) << 3, ((raw >> 5) & 63) << 2, (raw & 31) << 3], -1).astype(float)
def render(bg, lines, col, dim, x0=0, x1=128, pitch=7, y0=None):
    s = qb.wp.Screen(); b = bg * dim
    for y in range(32):
        for x in range(128): s.px[y][x] = tuple(int(c) for c in b[y, x])
    n = len(lines); ystart = (32 - n * pitch) // 2 + 5 if y0 is None else y0
    cx = (x0 + x1) // 2
    for i, ln in enumerate(lines):
        w = sum(s.tt_adv(c) for c in ln); xs = cx - w // 2; yb = ystart + i * pitch
        m = qb.wp.Screen()
        for y in range(32):
            for x in range(128): m.px[y][x] = (0, 0, 0)
        m.tt_text(ln, xs, yb, (255, 255, 255))
        pts = [(x, y) for y in range(32) for x in range(128) if m.px[y][x] != (0, 0, 0)]
        for (x, y) in pts:
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1): s.pixel(x + dx, y + dy, (0, 0, 0))
        for (x, y) in pts: s.pixel(x, y, col)
    return s
shots = [("Biscuit chinois (80 %)", "biscuit-chinois", ["UN PETIT PAS AUJOURD'HUI", "VAUT MIEUX QU'UN GRAND", "PROJET DEMAIN."], (255, 205, 60), 0.8, 0, 128),
 ("Citations celebres (80 %)", "citations-celebres", ["LE COEUR A SES RAISONS QUE LA", "RAISON NE CONNAIT POINT.", "- PASCAL"], (255, 215, 90), 0.8, 0, 128),
 ("Blagues (80 %)", "blagues", ["QUE DIT UN ECRAN NOIR", "A UN ECRAN BLEU ?"], (255, 225, 120), 0.8, 0, 128),
 ("Quiz - Qui veut gagner des millions (80 %)", "quiz", ["QUEL JEU D'ARCADE DE 1980 MET EN", "SCENE UN GOBEUR DE PASTILLES ?", "A GALAXIAN  B PAC-MAN  C DIG DUG"], (255, 235, 90), 0.8, 0, 128),
 ("Quiz retrogaming - grille (80 %)", "quiz-retrogaming", ["QUEL JEU D'ARCADE DE 1980 MET EN", "SCENE UN GOBEUR DE PASTILLES ?", "A GALAXIAN  B PAC-MAN  C DIG DUG"], (255, 235, 90), 0.8, 0, 128),
 ("Devinettes - papillote (85 %)", "devinettes", ["QU'EST-CE QUI A DES", "DENTS MAIS NE MORD", "JAMAIS ?"], (251, 3, 150), 0.85, 19, 109)]
sc = 5
try: fnt = ImageFont.truetype("arial.ttf", 18)
except Exception: fnt = ImageFont.load_default()
rows = (len(shots) + 1) // 2
sheet = Image.new("RGB", (2 * (128 * sc + 20) + 20, rows * (32 * sc + 46) + 20), (24, 24, 32)); d = ImageDraw.Draw(sheet)
for k, (n, bgn, lines, col, dim, x0, x1) in enumerate(shots):
    x = 20 + (k % 2) * (128 * sc + 20); y = 20 + (k // 2) * (32 * sc + 46)
    d.text((x, y), n, fill=(255, 209, 70), font=fnt)
    sheet.paste(render(load(bgn), lines, col, dim, x0, x1).image(sc), (x, y + 26))
sheet.save(r"C:\Users\shan_\Downloads\widgets_preview\citations_contour.png"); print("ok")
