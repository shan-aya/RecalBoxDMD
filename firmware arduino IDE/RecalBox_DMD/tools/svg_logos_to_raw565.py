"""Convertit des logos SVG (logos systeme Recalbox ou theme) en .raw565 128x32 pour la SD du DMD.

Usage : python svg_logos_to_raw565.py <dossier_svg> <dossier_raw565_actuels_pour_comparaison> <dossier_sortie>
Dependances : resvg-py, pillow, numpy (pip install resvg-py pillow numpy).

Pipeline (v1, 2026-10-02) : rendu vectoriel x8 -> rognage des marges -> noir/quasi-noir => blanc (sauf grand aplat clair,
ex. 3DO) -> relevement de la luminosite des couleurs sombres -> ajustement proportionnel centre sur 128x32 avec filtre BOX
(moyenne de surface, choix utilisateur) -> RGB565 little-endian. Sources : logos Recalbox
(gitlab.com/recalbox/recalbox, board/recalbox/fsoverlay/recalbox/system/resources/logos). Voir DECISIONS.md.
"""
import io, os, struct, sys, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import resvg_py

W, H, SS = 128, 32, 8

def render(svg_path, height):
    import re
    txt = open(svg_path, encoding="utf-8", errors="replace").read()
    def fix_root(m):
        tag = m.group(0)
        if "viewBox" in tag:   # unites mixtes (ex. height="29.01mm") : on repart du viewBox
            tag = re.sub(r"\s(width|height)=\"[^\"]*\"", "", tag)
        return tag
    txt = re.sub(r"<svg\b[^>]*>", fix_root, txt, count=1)
    b = resvg_py.svg_to_bytes(svg_string=txt, height=height)
    return Image.open(io.BytesIO(bytes(b))).convert("RGBA")

def lighten_dark(img, thr=0.10, bigfrac=0.18):
    a = np.asarray(img, dtype=np.float32).copy()
    lum = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) / 255.0
    opaque_light = (a[..., 3] > 200) & (lum > 0.80)
    if opaque_light.mean() >= bigfrac:      # grand aplat clair (ex. cadre blanc 3DO) : le noir est le texte, on le garde
        return img, False
    m = (lum < thr) & (a[..., 3] > 0)
    a[m, 0:3] = 255.0
    # relevement des couleurs sombres (bleu marine, violet...) : luminance mini LIFT, teinte conservee
    LIFT = 0.38
    lum2 = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) / 255.0
    dk = (a[..., 3] > 0) & (lum2 >= thr) & (lum2 < LIFT)
    f = np.minimum(LIFT / np.maximum(lum2[dk], 1e-3), 3.0)
    a[dk, 0:3] = np.minimum(a[dk, 0:3] * f[:, None], 255.0)
    return Image.fromarray(a.astype(np.uint8), "RGBA"), bool(m.any() or dk.any())

def convert(svg_path):
    big = render(svg_path, H * SS)
    bb = big.split()[3].point(lambda v: 255 if v > 8 else 0).getbbox()
    if bb: big = big.crop(bb)
    big, fixed = lighten_dark(big)
    bg = Image.new("RGBA", big.size, (0, 0, 0, 255)); bg.alpha_composite(big)
    rgb = bg.convert("RGB")
    sc = min(W / rgb.width, H / rgb.height)
    nw, nh = max(1, round(rgb.width * sc)), max(1, round(rgb.height * sc))
    small = rgb.resize((nw, nh), Image.BOX)   # B : moyenne de surface (choix utilisateur 2026-10-02)
    canvas = Image.new("RGB", (W, H), (0, 0, 0)); canvas.paste(small, ((W - nw) // 2, (H - nh) // 2))
    return canvas, fixed

def q565(img):
    a = np.asarray(img, dtype=np.uint16)
    v = ((a[..., 0] & 0xF8) << 8) | ((a[..., 1] & 0xFC) << 3) | (a[..., 2] >> 3)
    return v.astype("<u2")

def from565(v):
    r, g, b = (v >> 11) & 31, (v >> 5) & 63, v & 31
    return Image.fromarray(np.stack([r * 255 // 31, g * 255 // 63, b * 255 // 31], -1).astype(np.uint8))

def load_old(p):
    return np.frombuffer(open(p, "rb").read(), dtype="<u2").reshape(H, W)

def lit(v): return int((v != 0).sum())

def main(svgdir, rawdir, outdir):
    os.makedirs(outdir, exist_ok=True)
    rows = []
    for p in sorted(glob.glob(svgdir + "\\*.svg")):
        n = os.path.splitext(os.path.basename(p))[0]
        try:
            img, fixed = convert(p)
        except Exception as e:
            print("ECHEC", n, e); continue
        new = q565(img); new.tofile(f"{outdir}\\{n}.raw565")
        oldp = f"{rawdir}\\{n}.raw565"
        old = load_old(oldp) if os.path.exists(oldp) else None
        rows.append((n, old, new, fixed))
    # statistiques
    miss = [r[0] for r in rows if r[1] is None]
    print("convertis:", len(rows), "| sans equivalent actuel:", len(miss), miss[:10])
    out = []
    for n, old, new, fixed in rows:
        if old is None: continue
        lo, ln = lit(old), lit(new)
        out.append((n, lo, ln, ln / max(lo, 1), fixed))
    out.sort(key=lambda t: t[3])
    print("--- ecarts de surface allumee (nouveau/actuel) les plus bas puis les plus hauts")
    for n, lo, ln, r, f in out[:12] + out[-8:]:
        print(f"{n:34s} actuel={lo:5d} nouveau={ln:5d} ratio={r:4.2f} sombres_corriges={f}")
    import json
    json.dump([r[0] for r in rows], open(outdir + "\\_names.json", "w"))

if __name__ == "__main__":
    main(*sys.argv[1:4])
