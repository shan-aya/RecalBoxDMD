"""Prototype (PAS encore dans le firmware) : ballon anime au centre du widget Scores, dessine par calcul (0 octet de RAM, pas d'image).
Sphere eclairee + motif tournant autour de l'axe vertical (foot, basket, baseball), palet qui bascule (hockey), ballons ovales (NFL, rugby).
Sortie : planche PNG, 6 sports x 4 phases de rotation.  Usage : python ball_sim.py [sortie.png]"""
import math, sys
from PIL import Image
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from render_sim import Scr, spDrawBg, W, H

CX, CY, R = 64, 16, 13
PHI = (1 + 5 ** 0.5) / 2
ICO = []
for a in (-1, 1):
    for b in (-PHI, PHI):
        ICO += [(0, a, b), (a, b, 0), (b, 0, a)]
ICO = [tuple(c / math.sqrt(1 + PHI * PHI) for c in v) for v in ICO]

def shade(c, k): return tuple(min(255, int(v * k)) for v in c)

def sphere(g, kind, ang, dim):
    tilt = 0.35   # inclinaison de l'axe (sinon on ne voit que des meridiens)
    ca, sa, ct, st = math.cos(ang), math.sin(ang), math.cos(tilt), math.sin(tilt)
    for py in range(-R, R + 1):
        for px in range(-R, R + 1):
            nx, ny = px / (R + 0.5), py / (R + 0.5)
            r2 = nx * nx + ny * ny
            if r2 > 1: continue
            nz = math.sqrt(1 - r2)
            # inclinaison puis rotation autour de l'axe vertical
            y1 = ny * ct - nz * st; z1 = ny * st + nz * ct
            x2 = nx * ca + z1 * sa; z2 = -nx * sa + z1 * ca; y2 = y1
            light = 0.55 + 0.45 * max(0.0, (-nx * 0.4 - ny * 0.5 + nz * 0.77))   # lumiere en haut a gauche
            if kind == 0:   # foot : pentagones noirs sur blanc
                black = any(x2 * v[0] + y2 * v[1] + z2 * v[2] > 0.84 for v in ICO)
                base = (25, 25, 30) if black else (240, 240, 240)
            elif kind == 1:   # basket : orange + coutures noires
                seam = abs(x2) < 0.10 or abs(y2) < 0.10 or abs(abs(x2) - 0.72) < 0.09
                base = (30, 18, 10) if seam else (225, 105, 30)
            else:   # baseball : blanc + coutures rouges
                s = abs(abs(x2) - (0.52 + 0.30 * math.cos(y2 * 2.2))) < 0.09 and int((y2 + 1) * 5) % 2 == 0
                base = (200, 30, 30) if s else (240, 240, 235)
            g.px(CX + px, CY + py, shade(base, light * dim))

def puck(g, ang, dim):   # palet : disque qui bascule (ellipse dont la hauteur varie), epaisseur visible
    ry = 3 + int(8 * abs(math.sin(ang)))
    rx = 15
    for dy in range(-ry - 3, ry + 4):
        for dx in range(-rx, rx + 1):
            e = (dx / rx) ** 2 + (dy / max(ry, 1)) ** 2
            if e <= 1: g.px(CX + dx, CY + dy, shade((70, 72, 85), dim))                     # face
            elif (dx / rx) ** 2 + ((dy - 3) / max(ry, 1)) ** 2 <= 1: g.px(CX + dx, CY + dy, shade((25, 25, 32), dim))   # tranche
    for dx in range(-rx + 3, rx - 2):
        pass

def oval(g, kind, ang, dim):   # ballon ovale : NFL (marron, lacets, bandes) / rugby (beige, coutures)
    rx, ry = (16, 9) if kind == 3 else (16, 10)
    ca, sa = math.cos(ang), math.sin(ang)
    for dy in range(-ry, ry + 1):
        for dx in range(-rx, rx + 1):
            if (dx / rx) ** 2 + (dy / ry) ** 2 > 1: continue
            light = 0.6 + 0.4 * max(0.0, -dy / ry * 0.7 + 0.5)
            col = (140, 72, 28) if kind == 3 else (225, 215, 190)
            g.px(CX + dx, CY + dy, shade(col, light * dim))
    for dx in range(-rx + 2, rx - 1):
        env = math.sqrt(max(0.0, 1 - (dx / rx) ** 2))
        if kind == 3:
            if ca > 0.05:   # lacets visibles quand ils font face
                y = int(round(ry * env * sa))
                if abs(dx) <= 5: g.px(CX + dx, CY + y, shade((240, 240, 240), dim))
            if abs(dx) in (9, 10):   # bandes blanches
                for yy in range(-int(ry * env * 0.9), int(ry * env * 0.9) + 1): g.px(CX + dx, CY + yy, shade((235, 235, 235), dim * 0.9))
        else:
            for k in range(4):
                a2 = ang + k * math.pi / 2
                if math.cos(a2) > 0.1: g.px(CX + dx, CY + int(round(ry * env * math.sin(a2))), shade((90, 70, 50), dim))

def draw_ball(g, kind, ang, dim=0.55):
    if kind in (0, 1, 4): sphere(g, {0: 0, 1: 1, 4: 2}[kind], ang, dim)
    elif kind == 2: puck(g, ang, dim)
    else: oval(g, kind, ang, dim)

def render(sp, lg, h, a, hs, sa, top, ang):
    import render_sim as rs
    g = Scr(); spDrawBg(g, sp); draw_ball(g, sp, ang)
    white, yel, red = (235, 235, 245), (255, 240, 120), (255, 80, 80)
    tx = (128 - len(top) * 6) // 2
    g.spText(tx, 2, 1, red, top); g.spText(1, 2, 1, (255, 210, 80), lg)
    for ab, cx in ((h, 21), (a, 107)): g.spText(cx - len(ab) * 6, 12, 2, white, ab)
    sb = "%d-%d" % (hs, sa)
    if len(sb) * 12 <= 46: g.skyText(64 - len(sb) * 6, 12, 2, yel, sb)
    else: g.skyText(64 - len(sb) * 3, 16, 1, yel, sb)
    g.spText(125 - 18, 2, 1, (170, 170, 190), "1/3")
    return g

CASES = [(0, "CDM", "FRA", "ESP", 2, 1, "67'"), (1, "NBA", "LAL", "BOS", 108, 102, "4TH 3:12"), (2, "NHL", "NSH", "STL", 2, 3, "END OF 2ND"),
         (3, "NFL", "KC", "SF", 24, 17, "Q3 8:41"), (4, "MLB", "NYY", "LAD", 4, 2, "TOP 7TH"), (5, "RUG", "FRA", "IRL", 21, 17, "2ND 63'")]
# attention : l'indice de sport du firmware est 0 foot, 1 basket, 2 hockey, 3 NFL, 4 baseball, 5 rugby

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "ball_sim.png"
    S, gap = 4, 8
    phases = [0.0, 0.6, 1.2, 1.9]
    sheet = Image.new("RGB", (len(phases) * (W * S + gap) + gap, len(CASES) * (H * S + gap) + gap), (20, 20, 24))
    for r, c in enumerate(CASES):
        for k, ph in enumerate(phases):
            g = render(*c, ang=ph)
            im = Image.new("RGB", (W * S, H * S))
            for y in range(H):
                for x in range(W):
                    col = g.p[y][x]
                    for dy in range(S - 1):
                        for dx in range(S - 1): im.putpixel((x * S + dx, y * S + dy), col)
            sheet.paste(im, (gap + k * (W * S + gap), gap + r * (H * S + gap)))
    sheet.save(out); print("ecrit", out, sheet.size)
