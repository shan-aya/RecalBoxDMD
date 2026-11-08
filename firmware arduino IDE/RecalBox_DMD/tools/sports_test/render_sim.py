"""Simulation de rendu du widget Scores (fw 406) : reproduit spDrawBg() + la mise en page de skySportsFg() du .ino
(police 5x7 d'Adafruit_GFX lue dans glcdfont.c, ombre noire +1/+1 comme skyText). Sortie : planche PNG (dalle 128x32 agrandie).
Usage : python render_sim.py [sortie.png]   -- a garder synchronise avec spDrawBg / skySportsFg du .ino."""
import re, sys
from PIL import Image

FONT = r"D:\CROQUIS ARDUINO IDE\libraries\Adafruit_GFX_Library\glcdfont.c"
W, H = 128, 32
data = open(FONT, encoding="utf8", errors="ignore").read()
data = data[data.index("{"):data.index("};")]
FB = [int(x, 16) for x in re.findall(r"0x[0-9A-Fa-f]{2}", data)]

def c565(r, g, b): return (r, g, b)   # RGB 8 bits (le DMD quantifie en 565, ecart invisible ici)
def dim(r, g, b): return (r * 50 // 100, g * 50 // 100, b * 50 // 100)   # v407 : fond assombri de moitie (comme spDrawBg)

class Scr:
    def __init__(self): self.p = [[(0, 0, 0)] * W for _ in range(H)]
    def px(self, x, y, c):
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
    def circle(self, x0, y0, r, c):   # milieu (comme Adafruit_GFX::drawCircle)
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
                    if bits >> cy & 1:
                        self.fillRect(x + (k * 6 + cx) * size, y + cy * size, size, size, col)
    def spText(self, x, y, size, col, t):   # contour noir complet (v408)
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if dx or dy: self.text(x + dx, y + dy, size, (0, 0, 0), t)
        self.text(x, y, size, col, t)
    def skyText(self, x, y, size, col, t):
        self.text(x + 1, y + 1, size, (0, 0, 0), t); self.text(x, y, size, col, t)

def spDrawBg(g, k):
    C = lambda r, gr, b: (r * 40 // 100, gr * 40 // 100, b * 40 // 100)   # remplissage assombri (v408)
    L = lambda r, gr, b: (r, gr, b)                                          # marquages a pleine luminosite
    if k == 1:
        g.fillRect(0, 0, 128, 32, C(130, 68, 22))
        for x in range(0, 128, 8): g.vline(x, 0, 32, C(100, 50, 15))
        l = L(235, 150, 75); g.rect(1, 1, 126, 30, l); g.vline(64, 1, 9, l); g.vline(64, 28, 3, l)
        g.rect(1, 8, 22, 16, l); g.rect(105, 8, 22, 16, l); g.circle(23, 16, 6, l); g.circle(105, 16, 6, l)
    elif k == 2:
        g.fillRect(0, 0, 128, 32, C(70, 110, 150)); red = L(230, 40, 40); blu = L(70, 120, 240)
        g.vline(63, 0, 10, red); g.vline(64, 0, 10, red); g.vline(63, 28, 4, red); g.vline(64, 28, 4, red)
        for x in (38, 39, 88, 89): g.vline(x, 0, 32, blu)
        g.rect(0, 0, 128, 32, L(150, 190, 230)); g.circle(18, 16, 5, red); g.circle(110, 16, 5, red)
    elif k == 3:
        g.fillRect(0, 0, 128, 32, C(30, 140, 50)); l = L(210, 235, 210)
        for x in range(10, 120, 12): g.vline(x, 0, 32, C(90, 190, 100))
        g.vline(10, 0, 32, l); g.vline(118, 0, 32, l); g.vline(64, 0, 10, l); g.vline(64, 28, 4, l)
        for x in range(22, 118, 12):
            for y in (1, 30, 11, 20): g.px(x, y, l)
    elif k == 4:
        g.fillRect(0, 0, 128, 32, C(35, 150, 55)); d = L(215, 160, 90)
        g.line(64, 1, 91, 16, d); g.line(91, 16, 64, 30, d); g.line(64, 30, 37, 16, d); g.line(37, 16, 64, 1, d)
        g.fillRect(62, 28, 4, 3, L(240, 240, 240))
    else:
        g.fillRect(0, 0, 128, 32, C(30, 150, 55))
        for x in range(0, 128, 16): g.fillRect(x, 0, 8, 32, C(20, 125, 45))
        l = L(225, 245, 225); g.vline(64, 0, 10, l); g.vline(64, 28, 4, l); g.rect(0, 0, 128, 32, l)
        if k == 5:
            g.vline(12, 0, 32, l); g.vline(115, 0, 32, l); g.vline(24, 0, 32, C(150, 200, 150)); g.vline(103, 0, 32, C(150, 200, 150))
        else:
            g.rect(0, 7, 18, 18, l); g.rect(110, 7, 18, 18, l); g.rect(0, 12, 7, 8, l); g.rect(121, 12, 7, 8, l); g.circle(64, 16, 15, C(150, 215, 150))
def render(sp, lg, h, a, hs, sa, st, top, idx=1, n=3, frame=0):
    g = Scr(); spDrawBg(g, sp)
    white, yel, grey, red = (235, 235, 245), (255, 240, 120), (170, 170, 190), (255, 80, 80)
    topCol = red if st == 1 else grey if st == 2 else (140, 240, 255)
    tx = (128 - len(top) * 6) // 2
    g.spText(tx, 2, 1, topCol, top)
    if lg: g.spText(1, 2, 1, (255, 210, 80), lg)
    if st == 1 and (frame // 8) & 1: g.fillCircle(tx - 6, 5, 2, (0, 0, 0)); g.fillCircle(tx - 7, 4, 2, red)
    def team(ab, cx):
        L = len(ab)
        if L <= 3: g.spText(cx - L * 6, 12, 2, white, ab)
        else: g.spText(cx - L * 3, 16, 1, white, ab)
    team(h, 21); team(a, 107)
    if st == 0: sb, scol = "VS", grey
    else: sb, scol = "%d-%d" % (hs, sa), (yel if st == 1 else white)
    sl = len(sb)
    if sl * 12 <= 46: g.spText(64 - sl * 6, 12, 2, scol, sb)
    else: g.spText(64 - sl * 3, 16, 1, scol, sb)
    if n > 1:
        nb = "%d/%d" % (idx, n); g.spText(125 - len(nb) * 6, 2, 1, grey, nb)
    return g

CASES = [  # sp, lg, home, away, hs, sa, st, top
    (0, "CDM", "FRA", "ESP", 2, 1, 1, "67'"), (0, "L1", "PSG", "OM", 0, 0, 0, "DEMAIN 21:00"), (0, "PL", "ARS", "CHE", 3, 3, 2, "TERMINE"),
    (1, "NBA", "LAL", "BOS", 108, 102, 1, "4TH 3:12"), (1, "NBA", "MIA", "GS", 98, 101, 2, "TERMINE"),
    (2, "NHL", "NSH", "STL", 2, 3, 1, "END OF 2ND"), (2, "NHL", "BOS", "MTL", 0, 0, 0, "01:30"),
    (3, "NFL", "KC", "SF", 24, 17, 1, "Q3 8:41"), (3, "NFL", "DAL", "PHI", 20, 27, 2, "TERMINE"),
    (4, "MLB", "NYY", "LAD", 4, 2, 1, "TOP 7TH"), (4, "MLB", "BOS", "CHC", 0, 0, 0, "DEMAIN 19:10"),
    (5, "RUG", "FRA", "IRL", 21, 17, 1, "2ND 63'"), (5, "RUG", "ENG", "WAL", 0, 0, 0, "15/11 17:45"),
]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "sports_render.png"
    S, gap, cols = 6, 14, 2
    rows = (len(CASES) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (W * S + gap) + gap, rows * (H * S + gap) + gap), (20, 20, 24))
    for i, c in enumerate(CASES):
        g = render(*c)
        im = Image.new("RGB", (W * S, H * S), (0, 0, 0))
        for y in range(H):
            for x in range(W):
                col = g.p[y][x]
                for dy in range(S - 1):
                    for dx in range(S - 1): im.putpixel((x * S + dx, y * S + dy), col)   # espace entre les LED
        sheet.paste(im, (gap + (i % cols) * (W * S + gap), gap + (i // cols) * (H * S + gap)))
    sheet.save(out); print("ecrit", out, sheet.size)
