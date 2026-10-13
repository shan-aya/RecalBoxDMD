import sys, os
import numpy as np
from PIL import Image
base = r"F:\RETROBOXLED.worktrees\dev-deco-widgets\firmware arduino IDE\RecalBox_DMD"
sys.path.insert(0, base + r"\tools")
import quote_bg_preview as qb
raw = np.fromfile(base + r"\sd_card\widgets\quotes\bg\devinettes.raw565", dtype="<u2").reshape(32, 128).astype(np.uint16)
r = ((raw >> 11) & 31) << 3; g = ((raw >> 5) & 63) << 2; b = (raw & 31) << 3
img = np.stack([r, g, b], -1).astype(float)
yel = (img[..., 0] > 200) & (img[..., 1] > 200) & (img[..., 2] < 60)
cols = np.where(yel.sum(axis=0) >= 28)[0]
x0, x1 = int(cols.min()), int(cols.max()) + 1
print("zone jaune : x0=%d x1=%d (largeur %d)" % (x0, x1, x1 - x0))
open(base + r"\sd_card\widgets\quotes\bg\devinettes.col", "w").write("FB0396 FB0396 000000 50 %d %d" % (x0 + 1, x1 - 1))
dim = 0.5; bgd = img * dim
lines = ["QU'EST-CE QUI A DES", "DENTS MAIS NE MORD", "JAMAIS ?"]
def render(style):
    s = qb.wp.Screen()
    for y in range(32):
        for x in range(128): s.px[y][x] = tuple(int(c) for c in bgd[y, x])
    cx = (x0 + x1) // 2
    for i, ln in enumerate(lines):
        w = sum(s.tt_adv(c) for c in ln); xs = cx - w // 2; yb = 9 + i * 8
        mask = qb.wp.Screen()
        for y in range(32):
            for x in range(128): mask.px[y][x] = (0, 0, 0)
        mask.tt_text(ln, xs, yb, (255, 255, 255))
        pts = [(x, y) for y in range(32) for x in range(128) if mask.px[y][x] != (0, 0, 0)]
        if style in ("outline", "stripes"):
            for (x, y) in pts:
                for dx in (-1, 0, 1):
                    for dy in (-1, 0, 1): s.pixel(x + dx, y + dy, (0, 0, 0))
        for (x, y) in pts:
            if style == "stripes": s.pixel(x, y, (251, 3, 150) if (x % 2 == 0) else (255, 255, 255))
            elif style == "stripes3": s.pixel(x, y, (251, 3, 150) if (x % 3 != 1) else (255, 255, 255))
            else: s.pixel(x, y, (251, 3, 150))
    return s
sc = 5
from PIL import ImageDraw, ImageFont
try: fnt = ImageFont.truetype("arial.ttf", 18)
except Exception: fnt = ImageFont.load_default()
names = [("Actuel : rose sans contour (fenetre jaune)", "plain"), ("A : rose + contour noir", "outline"), ("B : rayures rose / blanc + contour noir", "stripes")]
sheet = Image.new("RGB", (128 * sc + 40, (32 * sc + 46) * len(names) + 20), (24, 24, 32)); d = ImageDraw.Draw(sheet)
for k, (n, st) in enumerate(names):
    y = 20 + k * (32 * sc + 46); d.text((20, y), n, fill=(255, 209, 70), font=fnt); sheet.paste(render(st).image(sc), (20, y + 26))
sheet.save(r"C:\Users\shan_\Downloads\widgets_preview\carambar_src\devinettes_contours.png"); print("ok")
