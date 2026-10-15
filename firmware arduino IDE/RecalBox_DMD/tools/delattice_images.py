# -*- coding: utf-8 -*-
"""Retire le « trammage » (reseau de lignes sombres entre les LED) des images de rendu simule du panneau 128x32.

Probleme : ces rendus simulent des LED rondes separees par des interstices sombres (pas de 6 px pour 768x192, ~3,09 px pour les 396x108).
Affichees REDUITES par le navigateur (largeur CSS ~ 300-500 px), les interstices forment un reseau de lignes irregulieres (moire).

  - 768x192 (pas entier de 6 px, ex. docs/media/widgets, publication/medias/widgets) : chaque cellule 6x6 est remplacee par la
    couleur MOYENNE de son centre (4x4) -> pixels pleins, sans interstice ; la reduction du navigateur reste propre.
  - autres tailles (ex. 396x108 : docs/media/native, docs/media/themes, pas non entier, cadre autour du panneau) : flou gaussien
    leger (sigma ~ pas / 2,5) puis leger renforcement : le reseau disparait, l'image reste nette.

Usage : python tools/delattice_images.py <dossier> [<dossier> ...]   (modifie les .png en place ; idempotent : une image deja
traitee est reconnue et ignoree grace a un marqueur dans ses metadonnees PNG « delattice=1 »).
"""
import sys
from pathlib import Path
from PIL import Image, ImageFilter
from PIL.PngImagePlugin import PngInfo

MARK = "delattice"


def flatten_cells(im, pitch=6):
    w, h = im.size
    out = Image.new("RGB", (w, h))
    px, op = im.load(), out.load()
    for cy in range(h // pitch):
        for cx in range(w // pitch):
            x0, y0 = cx * pitch, cy * pitch
            r = g = b = n = 0
            for y in range(y0 + 1, y0 + pitch - 1):
                for x in range(x0 + 1, x0 + pitch - 1):
                    p = px[x, y]; r += p[0]; g += p[1]; b += p[2]; n += 1
            c = (r // n, g // n, b // n)
            for y in range(y0, y0 + pitch):
                for x in range(x0, x0 + pitch):
                    op[x, y] = c
    return out


def smooth(im, pitch):
    sigma = max(0.8, pitch / 2.5)
    return im.filter(ImageFilter.GaussianBlur(sigma)).filter(ImageFilter.UnsharpMask(radius=sigma * 2, percent=60, threshold=2))


def process(path):
    im = Image.open(path)
    if im.info.get(MARK) == "1":
        return "deja traite"
    rgb = im.convert("RGB")
    if rgb.size == (768, 192):
        out = flatten_cells(rgb, 6); how = "cellules 6x6 aplaties"
    else:
        out = smooth(rgb, rgb.size[0] / 128.0); how = "flou gaussien leger"
    meta = PngInfo(); meta.add_text(MARK, "1")
    out.save(path, "PNG", pnginfo=meta, optimize=True)
    return how


if __name__ == "__main__":
    n = 0
    for d in sys.argv[1:]:
        for p in sorted(Path(d).rglob("*.png")):
            print(p, "->", process(p)); n += 1
    print(n, "image(s)")
