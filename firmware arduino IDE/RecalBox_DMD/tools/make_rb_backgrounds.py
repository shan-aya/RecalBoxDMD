# -*- coding: utf-8 -*-
# make_rb_backgrounds.py -- fonds d'image (128x32, raw565) des 3 widgets Recalbox a partir des illustrations de tools/assets/rb_widget_art/ :
#   challenge  <- arcade (piece + fente rouge)       -> /widgets/quotes/bg/rb-challenge.raw565
#   rewards    <- foule qui pousse la piece geante   -> /widgets/quotes/bg/rb-rewards.raw565
#   health     <- tournevis + cable USB              -> /widgets/quotes/bg/rb-health.raw565
# Usage : python make_rb_backgrounds.py   (ecrit aussi des apercus PNG assombris a 45 % avec le texte des widgets dans ../medias/widgets/rb_bg_preview.png)
import os, struct, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ART = os.path.join(HERE, "assets", "rb_widget_art")
OUT = os.path.join(HERE, "..", "sd_card", "widgets", "quotes", "bg")
W, H = 128, 32
def crop4(im, y0):   # bande 4:1 pleine largeur a partir de y0
    h = im.width // 4; return im.crop((0, y0, im.width, y0 + h))
def to565(im):
    px = im.convert("RGB").load(); out = bytearray()
    for y in range(H):
        for x in range(W):
            r, g, b = px[x, y]; out += struct.pack("<H", ((r >> 3) << 11) | ((g >> 2) << 5) | (b >> 3))
    return bytes(out)
def build():
    os.makedirs(OUT, exist_ok=True)
    arc = Image.open(os.path.join(ART, "arcade.png")).convert("RGB")
    crowd = Image.open(os.path.join(ART, "coin_hill.png")).convert("RGB")
    tool = Image.open(os.path.join(ART, "usb_screwdriver.webp")).convert("RGBA")
    a = crop4(arc, int(os.environ.get("ARC_Y", 58))).resize((W, H), Image.LANCZOS)
    c = crop4(crowd, int(os.environ.get("CROWD_Y", 62))).resize((W, H), Image.LANCZOS)
    # outil : redresse (rotation) puis centre sur fond sombre degrade
    t = tool.rotate(-float(os.environ.get("TOOL_ANGLE", 19)), expand=True, resample=Image.BICUBIC)
    bb = t.getbbox(); t = t.crop(bb)
    sc = W / t.width; t = t.resize((W, max(1, int(t.height * sc))), Image.LANCZOS)   # remplit la largeur ; hauteur excedentaire rognee au centre
    if t.height > H: yy = (t.height - H) // 2; t = t.crop((0, yy, W, yy + H))
    base = Image.new("RGB", (W, H))
    bp = base.load()
    for y in range(H):
        for x in range(W): bp[x, y] = (10 + y // 3, 14 + y // 3, 30 + y // 2)
    base.paste(t, ((W - t.width) // 2, (H - t.height) // 2), t)
    res = {"rb-challenge": a, "rb-rewards": c, "rb-health": base}
    for n, im in res.items(): open(os.path.join(OUT, n + ".raw565"), "wb").write(to565(im))
    return res
if __name__ == "__main__":
    res = build()
    sys.path.insert(0, HERE)
    import promo_widgets as pw
    def dim(im, k=0.45): return im.point(lambda v: int(v * k))
    scr = {}
    for n, im in res.items(): scr[n] = im
    def bgfn(name):
        def f(s, hour, cls, fr=7):
            px = scr[name].convert("RGB").load()
            for y in range(H):
                for x in range(W): r, g, b = px[x, y]; s.px[y][x] = (int(r * .55), int(g * .55), int(b * .55))
        return f
    shots = []
    pw.sky = bgfn("rb-challenge"); shots.append(pw.rb_challenge("fr", 0).image(6)); shots.append(pw.rb_challenge("fr", 1).image(6))
    pw.sky = bgfn("rb-rewards"); shots.append(pw.rb_rewards("fr", 1).image(6)); shots.append(pw.rb_rewards("fr", 2).image(6))
    pw.sky = bgfn("rb-health"); shots.append(pw.rb_health("fr").image(6))
    raw = [dim(res[n].resize((768, 192), Image.NEAREST), 1.0) for n in ("rb-challenge", "rb-rewards", "rb-health")]
    sheet = Image.new("RGB", (2 * 788 + 20, 4 * 212 + 20), (24, 24, 32))
    for i, im in enumerate(shots): sheet.paste(im, (20 + (i % 2) * 788, 20 + (i // 2) * 212))
    for i, im in enumerate(raw): sheet.paste(im, (20 + ((i + 5) % 2) * 788, 20 + ((i + 5) // 2) * 212))
    p = os.path.join(HERE, "..", "medias", "widgets", "rb_bg_preview.png"); sheet.save(p); print("ok", p)
