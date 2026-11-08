"""Simulation FIDELE du widget Scores (fw 4.10+) : meme maths que spBall / spDrawBg / skySportsFg / SpFlapGfx / spTeamName du .ino.
Sortie : 1 GIF par sport (20 images/s = 1 image toutes les 50 ms comme decoSkyRun), 2 matchs enchaines (un a venir avec le ballon, un en cours)
avec la transition « panneau mecanique ». Usage : python widget_sim.py <dossier_sortie> [stills]
A resynchroniser avec le .ino a chaque changement de rendu (le firmware est la reference)."""
import math, re, sys, os
from PIL import Image

FONT = r"D:\CROQUIS ARDUINO IDE\libraries\Adafruit_GFX_Library\glcdfont.c"
W, H = 128, 32
_d = open(FONT, encoding="utf8", errors="ignore").read()
FB = [int(x, 16) for x in re.findall(r"0x[0-9A-Fa-f]{2}", _d[_d.index("{"):_d.index("};")])]

def lround(v): return int(math.floor(abs(v) + 0.5)) * (1 if v >= 0 else -1)

class Scr:
    def __init__(self):
        self.p = [[(0, 0, 0)] * W for _ in range(H)]; self.tf = None
    def px(self, x, y, c):
        if self.tf is not None:   # SpFlapGfx::drawPixel : on ramene le pixel vers la charniere (y = 16) selon la moitie
            s = self.tf[0] if y < 16 else self.tf[1]
            if s <= 0.01: return
            if s < 0.999: y = 16 + lround((y - 16) * s)
        if 0 <= x < W and 0 <= y < H: self.p[y][x] = c
    def fillRect(self, x, y, w, h, c):
        for j in range(y, y + h):
            for i in range(x, x + w): self.px(i, j, c)
    def vline(self, x, y, h, c):
        for j in range(y, y + h): self.px(x, j, c)
    def rect(self, x, y, w, h, c):
        for i in range(x, x + w): self.px(i, y, c); self.px(i, y + h - 1, c)
        for j in range(y, y + h): self.px(x, j, c); self.px(x + w - 1, j, c)
    def line(self, x0, y0, x1, y1, c):
        dx, dy = abs(x1 - x0), abs(y1 - y0); sx = 1 if x0 < x1 else -1; sy = 1 if y0 < y1 else -1; e = dx - dy
        while True:
            self.px(x0, y0, c)
            if x0 == x1 and y0 == y1: break
            e2 = 2 * e
            if e2 > -dy: e -= dy; x0 += sx
            if e2 < dx: e += dx; y0 += sy
    def circle(self, x0, y0, r, c):
        f = 1 - r; ddx = 1; ddy = -2 * r; x = 0; y = r
        for p in ((x0, y0 + r), (x0, y0 - r), (x0 + r, y0), (x0 - r, y0)): self.px(*p, c)
        while x < y:
            if f >= 0: y -= 1; ddy += 2; f += ddy
            x += 1; ddx += 2; f += ddx
            for a, b in ((x, y), (y, x)):
                for sx in (1, -1):
                    for sy in (1, -1): self.px(x0 + sx * a, y0 + sy * b, c)
    def fillCircle(self, x0, y0, r, c):
        for j in range(-r, r + 1):
            for i in range(-r, r + 1):
                if i * i + j * j <= r * r: self.px(x0 + i, y0 + j, c)
    def text(self, x, y, size, col, t):
        for k, ch in enumerate(t):
            o = ord(ch) * 5
            for cx in range(5):
                bits = FB[o + cx]
                for cy in range(8):
                    if bits >> cy & 1: self.fillRect(x + (k * 6 + cx) * size, y + cy * size, size, size, col)
    def spText(self, x, y, size, col, t):   # contour noir complet
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if dx or dy: self.text(x + dx, y + dy, size, (0, 0, 0), t)
        self.text(x, y, size, col, t)

def spX(c2, ln, size): vis = ln * 6 * size - size; return (c2 - (vis - 1)) // 2

def C(r, g, b): return (r * 40 // 100, g * 40 // 100, b * 40 // 100)
def L(r, g, b): return (r, g, b)

def spDrawBg(g, k):
    if k == 1:
        g.fillRect(0, 0, 128, 32, C(130, 68, 22))
        for x in range(0, 128, 8): g.vline(x, 0, 32, C(100, 50, 15))
        l = L(235, 150, 75); g.rect(1, 1, 126, 30, l)
        for x in (63, 64): g.vline(x, 1, 9, l); g.vline(x, 28, 3, l)
        g.rect(1, 8, 22, 16, l); g.rect(105, 8, 22, 16, l); g.circle(23, 16, 6, l); g.circle(105, 16, 6, l)
    elif k == 2:
        g.fillRect(0, 0, 128, 32, C(70, 110, 150)); red = L(230, 40, 40); blu = L(70, 120, 240)
        for x in (63, 64): g.vline(x, 0, 10, red); g.vline(x, 28, 4, red)
        for x in (38, 39, 88, 89): g.vline(x, 0, 32, blu)
        g.rect(0, 0, 128, 32, L(150, 190, 230)); g.circle(18, 16, 5, red); g.circle(110, 16, 5, red)
    elif k == 3:
        g.fillRect(0, 0, 128, 32, C(30, 140, 50)); l = L(210, 235, 210)
        for j in range(1, 5): g.vline(63 - 12 * j, 0, 32, C(90, 190, 100)); g.vline(64 + 12 * j, 0, 32, C(90, 190, 100))
        g.vline(15, 0, 32, l); g.vline(112, 0, 32, l)
        for x in (63, 64): g.vline(x, 0, 10, l); g.vline(x, 28, 4, l)
        for j in range(4):
            for yy in (1, 11, 20, 30): g.px(57 - 12 * j, yy, l); g.px(70 + 12 * j, yy, l)
    elif k == 4:
        g.fillRect(0, 0, 128, 32, C(35, 150, 55)); d = L(215, 160, 90)
        g.line(64, 1, 91, 16, d); g.line(91, 16, 64, 30, d); g.line(63, 30, 36, 16, d); g.line(36, 16, 63, 1, d)
        g.fillRect(62, 28, 4, 3, L(240, 240, 240))
    else:
        g.fillRect(0, 0, 128, 32, C(30, 150, 55))
        for x in range(0, 128, 16): g.fillRect(x, 0, 8, 32, C(20, 125, 45))
        l = L(225, 245, 225)
        for x in (63, 64): g.vline(x, 0, 10, l); g.vline(x, 28, 4, l)
        g.rect(0, 0, 128, 32, l)
        if k == 5:
            g.vline(12, 0, 32, l); g.vline(115, 0, 32, l); g.vline(24, 0, 32, C(150, 200, 150)); g.vline(103, 0, 32, C(150, 200, 150))
        else:
            g.rect(0, 7, 18, 18, l); g.rect(110, 7, 18, 18, l); g.rect(0, 12, 7, 8, l); g.rect(121, 12, 7, 8, l); g.circle(64, 16, 15, C(150, 215, 150))

# ---- ballon ----
PHI = (1 + 5 ** 0.5) / 2
ICO = []
for a in (-1, 1):
    for b in (-PHI, PHI): ICO += [(0, a, b), (a, b, 0), (b, 0, a)]
ICO = [tuple(c / math.sqrt(1 + PHI * PHI) for c in v) for v in ICO]
BCX, BCY = 64, 19   # centre du ballon : colonne 64 (milieu reel 64,0 en continu) et bande des noms / scores (lignes 12..26)

def SH(c, k): return tuple(min(255, int(v * k)) for v in c)

BASKET_MODEL = 2

def basket_seam(x2, y1, z2):
    w = 0.065
    if BASKET_MODEL == 1:   # meridien + equateur + deux cercles de latitude
        return abs(x2) < w or abs(y1) < w or abs(abs(y1) - 0.60) < 0.05
    # modele 2 : meridien + equateur + deux courbes laterales « ( ) » qui se rapprochent du centre aux poles
    return abs(x2) < w or abs(y1) < w or abs(abs(x2) - (0.72 - 0.35 * y1 * y1)) < 0.05
def sphere(g, sp, f, cx=64):
    ang = f * 0.13; ca, sa = math.cos(ang), math.sin(ang)
    ct, st = 0.9394, 0.3429
    for py in range(-9, 9):
        for px in range(-9, 9):
            nx, ny = (px + 0.5) / 9, (py + 0.5) / 9; r2 = nx * nx + ny * ny
            if r2 > 1: continue
            nz = math.sqrt(1 - r2)
            y1 = ny * ct - nz * st; z1 = ny * st + nz * ct
            x2 = nx * ca + z1 * sa; z2 = -nx * sa + z1 * ca
            lt = -nx * 0.4 - ny * 0.5 + nz * 0.77; lt = 0.6 + 0.4 * max(lt, 0)
            if sp == 0:
                blk = any(x2 * v[0] + y1 * v[1] + z2 * v[2] > 0.93 for v in ICO)
                c = SH((25, 25, 30) if blk else (245, 245, 245), lt)
            elif sp == 1:
                c = SH((30, 16, 8) if (basket_seam(x2, y1, z2) or r2 > 0.74) else (230, 110, 30), lt)
            else:
                s = abs(abs(x2) - (0.52 + 0.30 * math.cos(y1 * 2.2))) < 0.09 and int((y1 + 1) * 5) % 2 == 0
                c = SH((210, 30, 30) if s else (245, 245, 240), lt)
            g.px(cx + px, BCY + py, c)

def ball(g, sp, f, cx=64):
    ang = f * 0.13; ca, sa = math.cos(ang), math.sin(ang)
    if sp in (0, 1, 4): sphere(g, sp, f, cx); return
    if sp == 2:
        ry = 2 + int(6 * abs(sa))
        for dy in range(-ry - 3, ry + 4):
            for dx in range(-11, 11):
                ex = (dx + 0.5) / 11; e1 = ex * ex + ((dy + 0.5) / ry) ** 2; e2 = ex * ex + ((dy - 2.0) / ry) ** 2
                if e1 <= 1: g.px(cx + dx, BCY + dy - 1, SH((150, 155, 175), 1.0) if e1 > 0.72 else SH((75, 78, 92), 1.0))
                elif e2 <= 1: g.px(cx + dx, BCY + dy - 1, (25, 25, 32))
        return
    rx, ry = 11, (6 if sp == 3 else 7)
    for dy in range(-ry, ry):
        for dx in range(-rx, rx):
            ex, ey = (dx + 0.5) / rx, (dy + 0.5) / ry
            if ex * ex + ey * ey > 1: continue
            lt = -ey * 0.7 + 0.5; lt = 0.6 + 0.4 * max(lt, 0)
            g.px(cx + dx, BCY + dy, SH((150, 75, 30) if sp == 3 else (230, 220, 195), lt))
    for dx in range(-rx + 2, rx - 2):
        ex = (dx + 0.5) / rx; env = math.sqrt(max(0.0, 1 - ex * ex))
        if sp == 3:
            if ca > 0.05 and abs(dx) <= 4: g.px(cx + dx, BCY + lround(ry * env * sa), (240, 240, 240))
            if 6 <= abs(dx + 1) <= 7:
                for yy in range(-int(ry * env * 0.9), int(ry * env * 0.9) + 1): g.px(cx + dx, BCY + yy, SH((235, 235, 235), 0.9))
        else:
            for k in range(4):
                a2 = ang + k * 1.5708
                if math.cos(a2) > 0.1: g.px(cx + dx, BCY + lround(ry * env * math.sin(a2)), (90, 70, 50))

def spTeamName(g, nm, c2, col):
    ln = len(nm)
    if ln <= 3: g.spText(spX(c2, ln, 2), 12, 2, col, nm); return
    if ln <= 7: g.spText(spX(c2, ln, 1), 16, 1, col, nm); return
    a = b = ""
    if " " in nm:
        i = nm.index(" "); a = nm[:i][:7]; b = nm[i + 1:][:7]
    else: a = nm[:7]
    if not b: g.spText(spX(c2, len(a), 1), 16, 1, col, a); return
    g.spText(spX(c2, len(a), 1), 12, 1, col, a); g.spText(spX(c2, len(b), 1), 21, 1, col, b)

def foreground(sp, lg, h, a, hs, sa, st, top, f, n, idx, names=None):
    g = Scr(); spDrawBg(g, sp)
    sT = sB = 1.0
    cl = lambda v: 0.0 if v < 0 else (1.0 if v > 1 else v)
    if n > 1:
        p = f % 100
        if p >= 88: sT = cl(1 - (p - 88) / 6); sB = cl(1 - (p - 91) / 6)
        elif p < 13: sT = cl((p - 3) / 6); sB = cl((p - 6) / 6)
    g.tf = (sT, sB)
    white, yel, grey, red = (235, 235, 245), (255, 240, 120), (170, 170, 190), (255, 80, 80)
    topCol = red if st == 1 else grey if st == 2 else (140, 240, 255)
    tx = spX(127, len(top), 1)
    g.spText(tx, 2, 1, topCol, top); g.spText(1, 2, 1, (255, 210, 80), lg)
    if st == 1 and (f // 8) & 1: g.fillCircle(tx - 6, 5, 2, (0, 0, 0)); g.fillCircle(tx - 7, 4, 2, red)
    if names:
        spTeamName(g, names[0], 41, white); spTeamName(g, names[1], 213, white)
    else:
        for ab, c2 in ((h, 41), (a, 213)):
            ln = len(ab)
            if ln <= 3: g.spText(spX(c2, ln, 2), 12, 2, white, ab)
            else: g.spText(spX(c2, ln, 1), 16, 1, white, ab)
    if st == 0: ball(g, sp, f)
    else:
        sb = "%d-%d" % (hs, sa); scol = yel if st == 1 else white; sl = len(sb)
        if sl * 12 <= 46: g.spText(spX(127, sl, 2), 12, 2, scol, sb)
        else: g.spText(spX(127, sl, 1), 16, 1, scol, sb)
    if n > 1:
        nb = "%d/%d" % (idx + 1, n); g.spText(127 - len(nb) * 6, 2, 1, grey, nb)
    return g

# 2 matchs par sport : (sp, lg, home, away, hs, sa, st, top, noms ou None)
SPORTS = {
    "foot":     [(0, "L1", "PSG", "MAR", 0, 0, 0, "DEMAIN 21:00", ("PSG", "OM")), (0, "LDC", "MCI", "RMA", 2, 1, 1, "67'", None)],
    "basket":   [(1, "NBA", "LAL", "BOS", 0, 0, 0, "02:30", None), (1, "NBA", "MIA", "GS", 108, 102, 1, "4TH 3:12", None)],
    "hockey":   [(2, "NHL", "DAL", "SJ", 0, 0, 0, "01:30", None), (2, "NHL", "NSH", "STL", 2, 3, 1, "END OF 2ND", None)],
    "nfl":      [(3, "NFL", "DAL", "PHI", 0, 0, 0, "DEMAIN 19:00", None), (3, "NFL", "KC", "SF", 24, 17, 1, "Q3 8:41", None)],
    "baseball": [(4, "MLB", "BOS", "CHC", 0, 0, 0, "01:10", None), (4, "MLB", "NYY", "LAD", 4, 2, 1, "TOP 7TH", None)],
    "rugby":    [(5, "RUG", "ENG", "WAL", 0, 0, 0, "15/11 17:45", None), (5, "RUG", "FRA", "IRE", 21, 17, 1, "2ND 63'", None)],
}

def to_img(g, S=5):
    im = Image.new("RGB", (W * S, H * S), (6, 6, 8)); px = im.load()
    for y in range(H):
        for x in range(W):
            c = g.p[y][x]
            for dy in range(S - 1):
                for dx in range(S - 1): px[x * S + dx, y * S + dy] = c
    return im

def nodata(title, m1, m2, sp, f):
    """ecran « pas de donnees » (fw 414) : sp = indice de sport (fond + ballon a gauche) ou None (ciel sombre)."""
    g = Scr()
    if sp is None:
        for y in range(32):
            for x in range(128): g.p[y][x] = (10, 18 + y, 52 + y)
    else:
        spDrawBg(g, sp); ball(g, sp, f, 24)
    c2 = 171 if sp is not None else 127
    g.spText(spX(127, len(title), 1), 2, 1, (255, 210, 80), title)
    if m1: g.spText(spX(c2, len(m1), 1), 13 if m2 else 16, 1, (235, 235, 245), m1)
    if m2: g.spText(spX(c2, len(m2), 1), 22, 1, (170, 170, 190), m2)
    return g

def sport_frames(ms, nframes):
    out = []
    n = len(ms)
    for f in range(nframes):
        idx = (f // 100) % n; m = ms[idx]
        g = foreground(m[0], m[1], m[2], m[3], m[4], m[5], m[6], m[7], f, n, idx, m[8])
        out.append(to_img(g))
    return out

if __name__ == "__main__":
    outd = sys.argv[1]; os.makedirs(outd, exist_ok=True)
    if len(sys.argv) > 2 and sys.argv[2] == "stills":   # planche de ballons de basket (comparaison avec l'image de reference)
        for model in (1, 2):
            BASKET_MODEL = model
            imgs = []
            for f in (0, 12, 24, 36, 48, 60, 72, 84):
                g = Scr(); g.fillRect(0, 0, 128, 32, (10, 10, 12)); sphere(g, 1, f); imgs.append(to_img(g, 6).crop((300, 40, 468, 190)))
            sheet = Image.new("RGB", (len(imgs) * 170, 152), (0, 0, 0))
            for i, im in enumerate(imgs): sheet.paste(im, (i * 170, 0))
            sheet.save(os.path.join(outd, "basket_model%d.png" % model))
        sys.exit(0)
    for name, ms in SPORTS.items():
        fr = sport_frames(ms, 100 * len(ms))
        pal = [im.convert("P", palette=Image.ADAPTIVE, colors=48) for im in fr]
        pal[0].save(os.path.join(outd, "widget_%s.gif" % name), save_all=True, append_images=pal[1:], duration=50, loop=0, optimize=False, disposal=1)
        print("ecrit", name, len(fr), "images")
