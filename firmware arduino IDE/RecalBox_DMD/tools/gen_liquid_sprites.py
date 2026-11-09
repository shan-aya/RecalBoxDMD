# -*- coding: utf-8 -*-
# ============================================
# safe-modify -- Historique des modifications
# ============================================
# Version actuelle : v1
#
# v1 -- 2026-11-09 -- Creation (branche dev/liquid-floaters, firmware v418) : genere les sprites .spr des OBJETS FLOTTANTS du widget Liquide
#                     (sd_card/widgets/liquid/<nom>.spr). Etape 1 : le canard de bain seul.
# ============================================
# Format .spr (lu par lqLoadSpr() dans RecalBox_DMD.ino) : en-tete de 12 octets
#   'L' 'S' version(=1) 0 | sw sh (taille du sprite STOCKE, en texels) | lw lh (taille LOGIQUE a l'ecran, en pixels) | draft% (part immergee) | sub% (visibilite sous la surface) | 0 0
# puis sw*sh*4 octets RGBA (non premultiplie). Le sprite est stocke en DOUBLE resolution (sw = 2*lw) : le firmware le tourne par echantillonnage
# bilineaire (inclinaison de la houle, roulis) ; le lissage donne des bords propres sur la dalle 128x32.
# Usage : python gen_liquid_sprites.py [dossier_de_sortie]   (defaut : ../sd_card/widgets/liquid)
import math, os, struct, sys
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "sd_card", "widgets", "liquid"))
SUPER = 2      # texels par pixel d'ecran
K = 12         # suréchantillonnage du dessin vectoriel (par texel)

YEL, SHADE, HI, ORG, BLK = (255, 215, 0), (238, 178, 0), (255, 252, 200), (255, 120, 0), (0, 0, 0)


def _E(d, b, c, w, h): d.ellipse([b[0] * w, b[1] * h, b[2] * w, b[3] * h], fill=c)
def _P(d, pts, c, w, h): d.polygon([(x * w, y * h) for x, y in pts], fill=c)


def duck(d, w, h):   # canard de bain en plastique (variante C validee en simulation) : grosse tete, bec epais, queue relevee, reflets
    _P(d, [(0.0, 0.30), (0.28, 0.58), (0.08, 0.76)], YEL, w, h)
    _E(d, (0.0, 0.40, 0.86, 1.0), YEL, w, h)
    _E(d, (0.20, 0.50, 0.56, 0.80), SHADE, w, h)
    _E(d, (0.38, 0.0, 0.94, 0.70), YEL, w, h)
    _P(d, [(0.90, 0.32), (1.0, 0.38), (1.0, 0.52), (0.90, 0.54)], ORG, w, h)
    _E(d, (0.66, 0.20, 0.77, 0.34), BLK, w, h)
    _E(d, (0.50, 0.06, 0.64, 0.17), HI, w, h)


# nom : (fonction, largeur logique, ratio largeur/hauteur, draft % (immersion), sub % (visibilite sous la surface))
SPRITES = {"duck": (duck, 14, 1.02, 30, 25, 3)}   # dernier champ : yaw = couple de girouette (x 0,001) ; canard = 3 (ne se retourne que sur un evenement : choc, grosse vague), coque de bateau = 8 (suit les inversions du courant)


def render(fn, lw, ratio):
    lh = max(1, round(lw / ratio)); sw, sh = lw * SUPER, lh * SUPER
    big = Image.new("RGBA", (sw * K, sh * K), (0, 0, 0, 0))
    fn(ImageDraw.Draw(big), sw * K, sh * K)
    a = np.asarray(big, dtype=np.float64)
    al = a[..., 3:4] / 255.0
    pm = np.concatenate([a[..., :3] * al, al], axis=2)                       # premultiplie : evite les franges sombres
    pm = pm.reshape(sh, K, sw, K, 4).mean(axis=(1, 3))                       # moyenne par bloc K x K
    alpha = pm[..., 3]
    rgb = np.where(alpha[..., None] > 1e-6, pm[..., :3] / np.maximum(alpha[..., None], 1e-6), 0.0)
    out = np.concatenate([np.clip(rgb, 0, 255), np.clip(alpha * 255, 0, 255)[..., None]], axis=2)
    return lw, lh, sw, sh, np.rint(out).astype(np.uint8)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, (fn, lw, ratio, draft, sub, yaw) in SPRITES.items():
        lw, lh, sw, sh, px = render(fn, lw, ratio)
        data = struct.pack("<2sBBBBBBBBBB", b"LS", 1, 0, sw, sh, lw, lh, draft, sub, yaw, 0) + px.tobytes()
        assert len(data) == 12 + sw * sh * 4
        with open(os.path.join(OUT, name + ".spr"), "wb") as f: f.write(data)
        print("%s.spr : %dx%d texels (logique %dx%d), %d octets" % (name, sw, sh, lw, lh, len(data)))
