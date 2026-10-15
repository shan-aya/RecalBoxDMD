# -*- coding: utf-8 -*-
"""Plaquette n°5 « Montez votre panneau » en anglais et en espagnol, a partir de la version francaise (reference).

La version FR est l'image d'origine (tools/promo_assets/marketing/plaquette_5_materiel_montage.png, non modifiee). Pour EN / ES : chaque zone de
texte est effacee (interpolation des fonds, quasi unis) puis re-ecrite ; icones, cartes, panneau « resultat » et cadre sont conserves tels quels.
Sorties : tools/promo_assets/marketing/plaquette_5_materiel_montage_en.png / _es.png  (copiees dans publication/medias/marketing/ et docs/media/).
Usage : python tools/make_plaquette_5.py
"""
import os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
from make_plaquette_7 import led_text, F, MONO_B, MONO, BLACK, ARIAL_B, ARIAL_BI, ORANGE, CYAN, GREEN

HERE = os.path.dirname(os.path.abspath(__file__))
OUTD = os.path.join(HERE, "promo_assets", "marketing")
SRC = os.path.join(OUTD, "plaquette_5_materiel_montage.png")
ARIAL = "arial.ttf"
CREAM_T, NAME_C, PRICE_C = (217, 173, 136), (255, 242, 224), (10, 229, 255)

TXT = {
 "en": dict(
   badge1="DMD HARDWARE — NO SOLDERING", title="BUILD YOUR PANEL", sub="5 MINUTES FLAT, EVEN FOR BEGINNERS",
   liste="— PARTS LIST —",
   cards=[("ESP32 DEVKIT V1", "USB-C, 38 pins", "~€5"), ("2× P4 PANELS", "HUB75 64×32 → 128×32", "~€15-25 each"), ("DMDOS BOARD V3", "+ microSD reader", "~€15"), ("5V 4A+ PSU", "Depends on panel size", "~€10")],
   montage="— ASSEMBLY IN 4 STEPS —",
   steps=[("JOIN", "Connector + M3 screws"), ("POSITION", "DMDos, input connector"), ("WIRE", "Red / black, before the ESP32"), ("PLUG IN", "SD + ESP32 + USB-C")],
   badge3d="3D CASE AVAILABLE", result="— THE RESULT —", caption="2 x HUB75 64x32 assembled = 4096 addressable LEDs",
   badge50="~€50 ALL INCLUDED", foot="RecalBoxDMD — hardware compatible with DMDos Board (Mortaca) — HUB75 P4 panels"),
 "es": dict(
   badge1="HARDWARE DMD — SIN SOLDAR", title="MONTA TU PANEL", sub="5 MINUTOS, INCLUSO PARA PRINCIPIANTES",
   liste="— LISTA DE PIEZAS —",
   cards=[("ESP32 DEVKIT V1", "USB-C, 38 pines", "~5 €"), ("2× PANELES P4", "HUB75 64×32 → 128×32", "~15-25 €/panel"), ("DMDOS BOARD V3", "+ lector microSD", "~15 €"), ("FUENTE 5V 4A+", "Según tamaño del panel", "~10 €")],
   montage="— MONTAJE EN 4 PASOS —",
   steps=[("UNIR", "Unión + tornillos M3"), ("COLOCAR", "DMDos, conector de entrada"), ("CABLEAR", "Rojo / negro, antes del ESP32"), ("CONECTAR", "SD + ESP32 + USB-C")],
   badge3d="CAJA 3D DISPONIBLE", result="— EL RESULTADO —", caption="2 x HUB75 64x32 ensamblados = 4096 LEDs direccionables",
   badge50="~50 € TODO INCLUIDO", foot="RecalBoxDMD — hardware compatible con DMDos Board (Mortaca) — paneles HUB75 P4"),
}


def wipe(im, box, margin=3):
    """Efface une zone en interpolant ligne par ligne entre les pixels juste a gauche et juste a droite (fonds quasi unis)."""
    x0, y0, x1, y1 = box
    px = im.load()
    for y in range(y0, y1 + 1):
        a, b = px[x0 - margin, y], px[x1 + margin, y]
        for x in range(x0, x1 + 1):
            t = (x - x0) / max(1, x1 - x0)
            px[x, y] = tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def spaced(d, cx, cy, text, font, fill, spacing=0, stroke=0, stroke_fill=None):
    ws = [d.textlength(c, font=font) for c in text]
    total = sum(ws) + spacing * (len(text) - 1)
    x = cx - total / 2
    for c, w in zip(text, ws):
        d.text((x, cy), c, font=font, fill=fill, anchor="lm", stroke_width=stroke, stroke_fill=stroke_fill)
        x += w + spacing


def fit_font(name, size, text, maxw, d):
    while size > 8 and d.textlength(text, font=F(name, size)) > maxw:
        size -= 1
    return F(name, size)


def repaint_badge(im, box, text, text_color, font_name, size, keep_left=0):
    """Re-ecrit le texte d'une pastille inclinee : masque de la couleur de la pastille -> fermeture (efface l'ancien texte) -> texte tourne."""
    x0, y0, x1, y1 = box
    reg = im.crop(box); px = reg.load(); w, h = reg.size
    # couleur de pastille = couleur saturee la plus frequente
    cnt = {}
    for y in range(h):
        for x in range(w):
            p = px[x, y]
            if max(p) - min(p) > 120: cnt[p] = cnt.get(p, 0) + 1
    col = max(cnt, key=cnt.get)
    mask = Image.new("L", (w, h), 0); mp = mask.load()
    for y in range(h):
        for x in range(w):
            p = px[x, y]
            if sum(abs(p[i] - col[i]) for i in range(3)) < 90: mp[x, y] = 255
    # contour = ENVELOPPE CONVEXE des pixels de la pastille (les trous du texte sont a l'interieur) ; on ne garde que les pixels vraiment
    # de la couleur de la pastille (le bruit isole est ecarte par une ouverture)
    core = mask.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(5))
    pts_all = [(x, y) for y in range(h) for x in range(w) if core.getpixel((x, y))]
    def cross(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    P = sorted(set(pts_all)); lo, up = [], []
    for q in P:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], q) <= 0: lo.pop()
        lo.append(q)
    for q in reversed(P):
        while len(up) >= 2 and cross(up[-2], up[-1], q) <= 0: up.pop()
        up.append(q)
    hull = lo[:-1] + up[:-1]
    closed = Image.new("L", (w, h), 0); ImageDraw.Draw(closed).polygon(hull, fill=255)
    # angle : pente du bord superieur de la pastille
    pts = []
    for x in range(w // 6, w - w // 6, 4):
        col_px = [closed.getpixel((x, y)) for y in range(h)]
        if 255 in col_px: pts.append((x, col_px.index(255)))
    n = len(pts); mx = sum(p[0] for p in pts) / n; my = sum(p[1] for p in pts) / n
    slope = sum((p[0] - mx) * (p[1] - my) for p in pts) / sum((p[0] - mx) ** 2 for p in pts)
    ang = math.degrees(math.atan(slope))
    keep = reg.crop((0, 0, keep_left, h)) if keep_left else None
    reg.paste(Image.new("RGB", (w, h), col), (0, 0), closed)
    if keep is not None: reg.paste(keep, (0, 0))
    # texte (couche horizontale) -> rotation -> collage au centre de la pastille
    bb = closed.getbbox(); cx, cy = (bb[0] + bb[2]) / 2 + keep_left / 4, (bb[1] + bb[3]) / 2
    tmp = Image.new("RGBA", (w * 2, h * 2), (0, 0, 0, 0)); td = ImageDraw.Draw(tmp)
    avail = (bb[2] - bb[0]) - keep_left - 36
    font = fit_font(font_name, size, text, avail, td)
    td.text((w, h), text, font=font, fill=text_color + (255,), anchor="mm")
    tmp = tmp.rotate(-ang, resample=Image.BICUBIC, center=(w, h))
    reg.paste(tmp, (int(cx - w), int(cy - h)), tmp)
    im.paste(reg, (x0, y0))


def led_title(im, text, box):
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(im)
    d.rectangle([x0, y0, x1, y1], fill=(14, 9, 9), outline=(70, 50, 40), width=3)
    for yy in range(y0 + 8, y1 - 6, 8):
        for xx in range(x0 + 8, x1 - 6, 8): d.ellipse([xx, yy, xx + 3, yy + 3], fill=(34, 24, 20))
    led = led_text(text, 15, 8, ORANGE)
    maxw = x1 - x0 - 40
    if led.width > maxw: led = led.resize((maxw, led.height))
    im.paste(led, (x0 + (x1 - x0 - led.width) // 2, y0 + (y1 - y0 - led.height) // 2), led)


def build(lang):
    T = TXT[lang]
    im = Image.open(SRC).convert("RGB"); d = ImageDraw.Draw(im)
    # pastilles (avant tout autre effacement)
    repaint_badge(im, (110, 70, 585, 170), T["badge1"], (10, 20, 40), MONO_B, 24)
    repaint_badge(im, (130, 1065, 410, 1165), T["badge3d"], (10, 20, 40), ARIAL_B, 22, keep_left=58)
    repaint_badge(im, (1460, 1455, 1775, 1560), T["badge50"], (20, 40, 10), ARIAL_B, 24, keep_left=58)
    # titre LED
    led_title(im, T["title"], (120, 172, 1388, 318))
    # sous-titre
    wipe(im, (505, 336, 1400, 392))
    d = ImageDraw.Draw(im)
    f = fit_font(ARIAL_BI, 34, T["sub"], 860, d)
    cx = 950; cy = 363
    for dx, dy in ((3, 3), (2, 2)): d.text((cx + dx, cy + dy), T["sub"], font=f, fill=(0, 0, 0), anchor="mm")
    d.text((cx, cy), T["sub"], font=f, fill=(235, 235, 240), anchor="mm", stroke_width=2, stroke_fill=(40, 40, 48))
    # titres de section
    for box, key in (((700, 480, 1200, 520), "liste"), ((700, 840, 1200, 892), "montage"), ((780, 1104, 1120, 1142), "result")):
        wipe(im, box); d = ImageDraw.Draw(im)
        cy = (box[1] + box[3]) // 2 + (2 if key != "montage" else 0)
        spaced(d, 950, cy if key != "montage" else 866, T[key], F(ARIAL_B, 31), (217, 173, 136), spacing=3)
    # cartes pieces
    for k, (name, sub, price) in enumerate(T["cards"]):
        cx = 320 + 420 * k
        for box in ((cx - 190, 664, cx + 190, 692), (cx - 190, 697, cx + 190, 719), (cx - 190, 726, cx + 190, 748)): wipe(im, box)
        d = ImageDraw.Draw(im)
        d.text((cx, 678), name, font=fit_font(ARIAL_B, 18, name, 360, d), fill=NAME_C, anchor="mm")
        d.text((cx, 708), sub, font=fit_font(ARIAL, 15, sub, 360, d), fill=CREAM_T, anchor="mm")
        d.text((cx, 737), price, font=fit_font(MONO_B, 14, price, 360, d), fill=PRICE_C, anchor="mm")
    # etapes
    for k, (name, sub) in enumerate(T["steps"]):
        cx = 320 + 420 * k
        for box in ((cx - 190, 958, cx + 190, 988), (cx - 190, 989, cx + 190, 1014)): wipe(im, box)
        d = ImageDraw.Draw(im)
        d.text((cx, 973), name, font=fit_font(ARIAL_B, 18, name, 360, d), fill=PRICE_C, anchor="mm")
        d.text((cx, 1000), sub, font=fit_font(ARIAL, 15, sub, 360, d), fill=CREAM_T, anchor="mm")
    # legende et pied de page
    for box, text, fname, size, col, cy in (((600, 1480, 1300, 1502), T["caption"], MONO, 13, (114, 96, 78), 1491), ((480, 1612, 1420, 1640), T["foot"], MONO, 14, (217, 173, 136), 1626)):
        wipe(im, box); d = ImageDraw.Draw(im)
        d.text((950, cy), text, font=fit_font(fname, size, text, box[2] - box[0] - 20, d), fill=col, anchor="mm")
    out = os.path.join(OUTD, "plaquette_5_materiel_montage_%s.png" % lang)
    im.save(out, optimize=True); print("ok", out)


if __name__ == "__main__":
    for l in ("en", "es"): build(l)
