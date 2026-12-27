#!/usr/bin/env python3
"""Logos de THEME Recalbox -> .raw565 128x32 pour la SD du DMD (+ verification du theme-hub).

Moteur unique (pas de dependance a l'interface) : conversion (SVG/PNG), alias des systemes virtuels, index
_index.bin, suivi _source.json, detection des logos d'un theme (modele du theme.xml puis heuristique), lecture du
catalogue https://gitlab.com/recalbox/themes/theme-hub (nouveaux themes / mises a jour).

Dependances : pillow, numpy, resvg-py (pip install resvg-py pillow numpy). Stdlib pour le reseau et les ZIP.

Usage (ligne de commande) :
    python theme_logos.py check   [--out <dossier _themes>] [--rb <\\\\RECALBOX\\share\\themes>] [--no-hub]
    python theme_logos.py convert <theme-hub | dossier> [--source hub|rb|dir] [--out <dossier _themes>] [--rb ...]
        (<theme-hub> = nom de dossier du hub, ex. bounitos-midnight ; ou chemin d'un dossier de theme)

Sortie : <out>/<nom du theme, 31 car. max>/<systeme>.raw565 (8192 o) + _index.bin + _source.json.
Sur la SD : systems/_defaults/_themes/<nom>/ (le firmware v233 lit ce chemin, voir DECISIONS.md).

safe-modify -- v23 - 2026-12-25 - LOGOS PERDUS DANS LES THEMES AUX NOMBREUX XML (Myst-next-pixel : 97 logos sur 235, alekfull : 117 sur 183, serviettzy-dmd : aucun, midnight 3.3 : 156
sur 285) : la limite de 40 XML etait remplie par les petits fichiers « un par systeme », la vue qui porte le modele de logo n'etait jamais lue. included_xml_files() suit les <include>
depuis theme.xml. Aussi : chemins relatifs au fichier XML (« ./../ »), plusieurs <path> dans une image, « snes-eu » n'est plus pris pour un systeme, un logo entierement noir n'est pas
ecrit. PIPELINE_VERSION inchangee : les autres themes du hub donnent exactement le meme resultat (verifie un par un).
safe-modify -- v1 - 2026-10-03 - creation (prototype valide sur midnight : logos RB1 identiques au prototype).
safe-modify -- v4 - 2026-10-04 - BUG REEL corrige (retour utilisateur : « sur midnight la Super Nintendo reste en version JP sur le DMD, meme en US ou EU ») : en mode variantes, les logos de BASE
etaient convertis avec prefer=() = le chemin NEUTRE du theme, qui n'est pas la variante US (midnight : « snes - whlogo.svg » = la version japonaise), alors que les surcharges etaient calculees contre la base
US (prefer_keys('en_US','us')). Resultat : region US (defaut) = logo japonais pour tout theme dont le chemin neutre differe de sa variante US. La base utilise maintenant prefer_keys('en_US','us') ;
_source.json['prefer'] reste [] (comparaison stable avec la fenetre). PIPELINE_VERSION 3 : tout est a reconvertir / republier.
safe-modify -- v3 - 2026-10-03 - VARIANTES DE LANGUE ET DE REGION A LA VOLEE : convert_theme() ecrit, en plus des logos de BASE (US / anglais), un sous-dossier par variante
<theme>/l_<langue>/ (textes traduits, ex. l_fr) et <theme>/r_<region>/ (consoles regionales, r_eu / r_jp), chacun avec son _index.bin et SEULEMENT les logos qui
different de la base. Le firmware (v238) choisit selon la langue et la region ANNONCEES par la Recalbox (script dmd_udp_resync v8) : plus de choix de langue / region
dans le toolkit. Ordre de recherche : langue, region, base (meme priorite que find_logos). PIPELINE_VERSION 2 (reconversion de tous les themes).
safe-modify -- v2 - 2026-10-03 - THEMES SYSTEME de Recalbox (SYSTEM_THEMES, ici recalbox-next = le theme PAR DEFAUT de Recalbox 10+, absent du theme-hub et du dossier share/themes de la Recalbox) : proposes comme des themes du hub (hub_catalog) mais telecharges depuis l'archive GitLab du depot recalbox/recalbox-themes (dossier du theme seulement, ~26 Mo, mis en cache) et convertis EN LOCAL. Licence CC BY-NC-ND 4.0 : pas de redistribution des logos convertis (ils ne vont donc PAS dans le paquet GitHub du projet).
"""
import argparse
import hashlib
import io
import json
import os
import posixpath
import re
import shutil
import struct
import sys
import threading
import time
import urllib.request
import zipfile

W, H, SS = 128, 32, 8
PIPELINE_VERSION = 21         # a incrementer quand le rendu change (declenche "a reconvertir" dans check) ; v21 : contours FONCES des genres (compilation, board, rythm, platformer...) + logos recalboxtv / online / wheel ; v20 : reduction par AIRE EXACTE (comme EmulationStation en mode DMD natif) a la place de « bords nets » ; v5 : traits sombres fins elargis pour certains logos (GAP_WIDEN) ; v6 : + tons fonces ramenes vers le noir (GAP_CUT) ; v7 : + logos EMBARQUES Recalbox dans les themes systeme (EMBEDDED_LOGOS) ; v8 : logos embarques eclaircis comme les images par defaut (plus de detourage blanc) ; v9 : eclaircissement par defaut des themes = _lighten_v3 (noir colle a une couleur = contour conserve, noir isole = eclairci) ; v10 : contours sombres en gris 46 (OUTLINE_GRAY) et composantes connexes ; v11 : dominance du noir limitee aux logos sans grande zone coloree + logos embarques en _lighten_v3 ; v12 : retouches de lisibilite par logo (exl100, mitchell : texte sombre -> blanc ; scummvm : gris eclaircis) + plaques noires a texte blanc conservees (Midway/Sammy/Dragon/Lynx) + degrade de Dashboard-X preserve ; v13 : une plaque noire doit contenir de la matiere non noire (Acclaim, Raizing embarques) ; v14 : emprise de la plaque, texte blanc sur plaque pleine, points blancs seulement en haute resolution (Raizing PNG) ; v19 : traits fins epaissis avant reduction (thicken_thin_strokes) + logos embarques 11.0-patron-1 (32 systemes de plus) ; v18 : REDUCTION « bords nets » (sharp_downscale) a la place de Kopf : 10 % de demi-LED au lieu de 34 % ; v17 : ATARI ST : traits blancs epaissis (symbole ronge) ; v16 : logos embarques : variantes de REGION (o2em-eu = Videopac G7000...), contour sombre gris 8 des genres charges, ATARI ST sans marque (R), SNK CLASSICS sans blanc dans le A ; v15 : plaque « grande » = pourtour surtout de la matiere (rapport >= 3) au lieu de la quantite de matiere dans la boite (terminal de TEXTUAL ADVENTURE)
# v5 -- logos dont les lettres sont separees par un trait sombre PLUS FIN qu'une LED (police pochoir de « 240p TEST SUITE » : sans ce traitement
# « 2 », « P », « S », « E » deviennent des blocs pleins). Valeur = rayon d'elargissement en FRACTION DE LED (independant de la resolution de la
# source) ; ne s'applique QU'AUX systemes listes ici : un filtre general abimerait les logos a traits fins.
GAP_WIDEN = {"240ptestsuite": 0.13}
# v6 -- ET separations qui ne sont PAS noires : dans « recalbox-next » (PNG de 373 px) et dans les logos bleus (crt-color, galisteo) la separation entre barres
# est un bleu fonce (luminance ~60-80 contre ~140-160 pour les faces) : meme elargie elle reste peu contrastee. (bas, haut) = luminance sous « bas » -> noir,
# au-dessus de « haut » -> inchange, progressif entre les deux. Meme garde-fou que GAP_WIDEN (pas pour les logos a traits lumineux fins).
GAP_CUT = {"240ptestsuite": (70.0, 110.0)}
# v18 (2026-10-05) : le depot GitLab theme-hub n'est plus alimente (Recalbox abandonne GitLab) : catalogue et ZIP des themes sont publies a jour sur
# media.recalbox.com (c'est de la que la Recalbox telecharge ses themes : .installedFrom). Miroir en premier, GitLab (fige) seulement en repli.
HUB_BASE = "https://media.recalbox.com/hub/-/raw/main"
HUB_ZIP_MIRROR = "https://gitlab.com/recalbox/themes/theme-hub/-/raw/main"
DEFAULT_RB_THEMES = r"\\RECALBOX\share\themes"
# themes fournis avec Recalbox (absents du hub) : dossier -> depot GitLab, chemin du theme, licence
SYSTEM_THEMES = {
    "recalbox-next": {"project": "recalbox%2Frecalbox-themes", "path": "themes/recalbox-next",
                      "name": "Recalbox NEXT (theme par defaut)", "license": "CC BY-NC-ND 4.0"},
    "recalbox-240p": {"project": "recalbox%2Frecalbox-themes", "path": "themes/recalbox-240p",
                      "name": "Recalbox 240p", "license": "licence du depot recalbox-themes"},
    # recalbox-next-v9 (ancienne version) : aucun logo de systeme exploitable (structure d'avant la 10), volontairement absent
}
USER_AGENT = "RecalBoxDMD-Toolkit/theme_logos"


# --------------------------------------------------------------------------- noms
def version_newer(new, old):
    """True si la version `new` est strictement plus recente que `old`. Versions pointees (1.4, 2.1, 1.41) comparees numeriquement ; sinon (dates, hash) : simple difference.
    Evite qu'un hub EN RETARD (ex. Dashboard-X 1.4) soit pris pour une mise a jour d'une copie Recalbox plus recente (1.5)."""
    def parse(v):
        m = re.fullmatch(r"\s*(\d+(?:\.\d+)*)\s*", str(v))
        return tuple(int(x) for x in m.group(1).split(".")) if m else None
    a, b = parse(new), parse(old)
    if a is not None and b is not None:
        n = max(len(a), len(b))
        return a + (0,) * (n - len(a)) > b + (0,) * (n - len(b))
    return str(new) != str(old)


def theme_dir_name(folder):
    """Meme assainissement que le firmware (CMD=theme) : [A-Za-z0-9._-], 31 car. max."""
    clean = re.sub(r"[^A-Za-z0-9._-]", "", folder or "")[:31]
    return "" if clean in ("", ".", "..") else clean


def fnv1a32(name):
    """Hash des noms du fichier _index.bin (identique au firmware : FNV-1a 32 bits sur le nom en minuscules)."""
    h = 2166136261
    for b in name.lower().encode("ascii", "replace"):
        h = ((h ^ b) * 16777619) & 0xFFFFFFFF
    return h


# --------------------------------------------------------------------------- rendu
def _imports():
    import numpy as np
    from PIL import Image
    return np, Image


def _render_svg(svg_bytes, height):
    import resvg_py
    np, Image = _imports()
    txt = svg_bytes.decode("utf-8", errors="replace")

    def fix_root(m):
        tag = m.group(0)
        if "viewBox" in tag:   # unites mixtes (ex. height="29.01mm") : on repart du viewBox
            tag = re.sub(r"\s(width|height)=\"[^\"]*\"", "", tag)
        return tag

    txt = re.sub(r"<svg\b[^>]*>", fix_root, txt, count=1)
    png = resvg_py.svg_to_bytes(svg_string=txt, height=height)
    return Image.open(io.BytesIO(bytes(png))).convert("RGBA")


def _lighten_dark_orig(img, thr=0.10, bigfrac=0.18, lift=0.38):
    """Quasi-noir -> blanc (sauf grand aplat clair, ex. cadre blanc 3DO) puis releve les couleurs sombres (teinte gardee). METHODE D'ORIGINE (conservee : logos embarques « orig »)."""
    np, Image = _imports()
    a = np.asarray(img, dtype=np.float32).copy()
    lum = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) / 255.0
    if ((a[..., 3] > 200) & (lum > 0.80)).mean() >= bigfrac:
        return img
    m = (lum < thr) & (a[..., 3] > 0)
    a[m, 0:3] = 255.0
    lum2 = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) / 255.0
    dk = (a[..., 3] > 0) & (lum2 >= thr) & (lum2 < lift)
    f = np.minimum(lift / np.maximum(lum2[dk], 1e-3), 3.0)
    a[dk, 0:3] = np.minimum(a[dk, 0:3] * f[:, None], 255.0)
    return Image.fromarray(a.astype(np.uint8), "RGBA")


# --------------------------------------------------------------------------- v9 : eclaircissement par defaut des themes = FIDELITE d'abord (decision utilisateur 07/10)
# La Recalbox dessine le SVG du theme tel quel. Le quasi-noir est donc traite selon son ROLE : colle a une zone de couleur (contour, ombre, texte pose sur une forme) = CONSERVE ;
# isole (texte ou forme noire seule sur fond transparent, illisible sur une dalle noire) = eclairci (blanc). Un logo dont le quasi-noir DOMINE (>= 45 %) est entierement passe en blanc, comme avant.
def _dilate_square(mask, r):
    """Dilatation d'un masque booleen par un carre de rayon r (separable, numpy seul)."""
    a = mask.copy()
    for k in range(1, r + 1):
        a[k:, :] |= mask[:-k, :]
        a[:-k, :] |= mask[k:, :]
    b = a.copy()
    for k in range(1, r + 1):
        b[:, k:] |= a[:, :-k]
        b[:, :-k] |= a[:, k:]
    return b


OUTLINE_GRAY = 46     # v10 (valeur choisie par l'utilisateur le 07/10 ; 0 = noir pur) : luminance (0-255) donnee aux contours sombres CONSERVES : 0 = noir pur (LED eteinte), ~46-70 = gris sombre visible sur la dalle (idee de l'utilisateur, 07/10)


def _dark_outline(a, mask, gray):
    """Ramene la luminance des pixels de `mask` a `gray` (0-255) en gardant leur teinte (additif) : un contour noir devient gris sombre, visible sur la dalle."""
    if not gray or not mask.any():
        return
    np, _Image = _imports()
    l255 = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
    a[mask, 0:3] = np.clip(a[mask, 0:3] + (gray - l255[mask])[:, None], 0, 255)


def _lighten_v3(img, thr=0.10, bigfrac=0.18, lift=0.38, darkdom=0.45, lit=0.30, reach=0.035, outline_gray=None, dominance=True, litdom=0.45, plates=True, plate_range=(0.14, 0.50), plate_share=0.6):
    np, Image = _imports()
    a = np.asarray(img, dtype=np.float32).copy()
    lum = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) / 255.0
    op = a[..., 3] > 0
    if ((a[..., 3] > 200) & (lum > 0.80)).mean() >= bigfrac:
        return img
    mxc, mnc = a[..., :3].max(axis=2), a[..., :3].min(axis=2)
    chrom_dark = op & (mxc >= 90) & ((mxc - mnc) >= 0.6 * mxc)                 # v12 : bleu / rouge pur sombre (VECTREX) : lum < 0.10 mais c'est de la COULEUR, pas du noir
    nb = (lum < thr) & op & ~chrom_dark
    outline = np.zeros_like(nb)
    if dominance and op.sum() and nb.sum() / op.sum() >= darkdom and (op & (lum >= lit)).sum() / op.sum() < litdom:   # v11 : pas de grande zone claire/coloree (sinon le noir est un contour, ex. multiplayer)
        whiten = nb                                                            # le logo EST sombre : tout passe en blanc
        if plates:                                                             # v12 : une PLAQUE noire n'est pas blanchie : elle porte du texte BLANC (« CLASSICS » Midway/Sammy, « 32 » de Dragon) ou elle est grande dans un logo colore (Dragon, Lynx)
            kept, solid = _black_plates(nb, op & (a[..., 3] > 200) & (lum >= 0.80), op & ((a[..., :3].max(axis=2) - a[..., :3].min(axis=2)) <= 0.20 * np.maximum(a[..., :3].max(axis=2), 1.0)), op.sum(), (op & (lum >= lit)).sum() / max(1, op.sum()), op)
            a[solid, 0:3] = 0.0                                                # vraie plaque = NOIR PUR (LED eteintes, comme l'original), pas le gris 46 reserve aux contours fins
            outline, whiten = kept & ~solid, nb & ~kept
            enclosed = _enclosed_black(nb, op & (lum >= lit))                                 # noir ENFERME dans la couleur (contre-formes du « 3 » de F3, de DRAGON...) : n'est pas du texte isole
            a[enclosed & whiten, 0:3] = 0.0
            whiten = whiten & ~enclosed
    else:
        near = _dilate_square(op & (lum >= lit), max(2, round(reach * a.shape[0])))   # a portee d'une zone claire / coloree
        keep = nb & near                                                       # graines : noir colle a une zone de couleur
        for _i in range(150):                                                  # v10 : croissance GEODESIQUE -> toute la composante noire (un contour epais n'est plus blanchi a l'exterieur)
            grown = _dilate_square(keep, 1) & nb
            if int(grown.sum()) == int(keep.sum()):
                break
            keep = grown
        outline, whiten = keep, nb & ~keep                                     # contour / ombre = conserve ; noir ISOLE = eclairci
    a[whiten, 0:3] = 255.0
    _dark_outline(a, outline, OUTLINE_GRAY if outline_gray is None else outline_gray)
    lum2 = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) / 255.0
    dk = op & ((lum2 >= thr) | chrom_dark) & (lum2 < lift) & ~outline                         # relevement des teintes sombres : IDENTIQUE a la methode d'origine (seul le sort du noir pur change) ; le contour gris choisi n'est pas re-releve
    mxx = a[..., :3].max(axis=2); mnn = a[..., :3].min(axis=2)
    satt = (mxx - mnn) / np.maximum(mxx, 1.0)
    if plates and op.sum() and _is_gradient_plate(dk & (satt >= 0.30), lum2, op.sum(), plate_share):        # v12 : plaque coloree sombre a DEGRADE (Dashboard-X) : remappage MONOTONE (le releve d'origine aplatit tout a `lift` -> degrade perdu)
        newl = plate_range[0] + (lum2[dk] - thr) / (lift - thr) * (plate_range[1] - plate_range[0])
        f = np.minimum(newl / np.maximum(lum2[dk], 1e-3), 3.0)
    else:
        f = np.minimum(lift / np.maximum(lum2[dk], 1e-3), 3.0)
    a[dk, 0:3] = np.minimum(a[dk, 0:3] * f[:, None], 255.0)
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def _is_gradient_plate(m, lum2, n_op, share, min_std=0.04, min_corr=0.90):
    """Plaque coloree sombre a DEGRADE HORIZONTAL (Dashboard-X : correlation luminance/colonne >= 0.97) : couvre >= `share` du logo, assez de dynamique, degrade net."""
    np, _Image = _imports()
    if m.sum() < share * n_op or m.sum() < 50:
        return False
    ys, xs = np.nonzero(m)
    v = lum2[m]
    if float(v.std()) < min_std or float(xs.std()) < 1.0:
        return False
    return abs(float(np.corrcoef(xs, v)[0, 1])) >= min_corr


def _label(mask):
    """Etiquettes de composantes connexes d'un masque booleen (segments par ligne + union-find ; numpy/Python, pas d'OpenCV). 0 = fond."""
    np, _Image = _imports()
    h, w = mask.shape
    lab = np.zeros((h, w), dtype=np.int32)
    parent = [0]

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    prev = []                                    # segments de la ligne precedente : (x0, x1, etiquette)
    for y in range(h):
        d = np.diff(np.concatenate(([0], mask[y].astype(np.int8), [0])))
        starts, ends = np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]
        cur = []
        k = 0
        for x0, x1 in zip(starts.tolist(), ends.tolist()):
            lbl = 0
            while k < len(prev) and prev[k][1] <= x0:
                k += 1
            kk = k
            while kk < len(prev) and prev[kk][0] < x1:
                pl = prev[kk][2]
                if lbl == 0:
                    lbl = pl
                else:
                    ra, rb = find(lbl), find(pl)
                    if ra != rb:
                        parent[rb] = ra
                kk += 1
            if lbl == 0:
                lbl = len(parent)
                parent.append(lbl)
            lab[y, x0:x1] = lbl
            cur.append((x0, x1, lbl))
        prev = cur
    roots = np.array([find(i) for i in range(len(parent))], dtype=np.int32)
    return roots[lab]


def _black_plates(nb, white, achro, n_op, colored_share, op_mask=None, open_frac=0.07, big=0.15, min_colored=0.15, fill=0.7, text_share=0.05, black_share=0.2):
    """Vraies PLAQUES noires du logo, a garder en NOIR PUR : (conserve, plein) ; les deux masques sont identiques.
    Une plaque est une zone EPAISSE (ouverture morphologique : ni lettres noires, ni queue de lettre collee comme le « y » de Sammy) de noir + texte blanc, qui
    - porte du texte blanc epais (pilule « CLASSICS » de Midway/Sammy, « 32 » de Dragon) ou
    - est grande dans un logo colore (Dragon, Lynx),
    et qui est pleine (aire / boite >= `fill`) et surtout noire. Le noir enferme dans sa boite (interieur des lettres de DRAGON 32) la suit."""
    np, _Image = _imports()
    empty = np.zeros_like(nb)
    h, w = nb.shape
    wh = _big_components(white, 0.002)
    R = max(3, round(open_frac * h))
    pw = nb | wh | achro                                              # noir + blanc + tout ce qui est achromatique (pixels d'anti-crenelage entre le noir et le blanc des lettres)
    core = _dilate_square(~_dilate_square(~pw, R), R) & pw             # coeur epais (ouverture) de noir + blanc
    if not core.any():
        return empty, empty
    lab = _label(core)
    ring = _dilate_square(nb, 2) & ~nb                                       # pourtour du noir : matiere (opaque) ou vide (transparent)
    plein = empty.copy()
    for i in range(1, int(lab.max()) + 1):
        m = lab == i
        n = int(m.sum())
        if n == 0:
            continue
        ys, xs = np.nonzero(m)
        box = (ys.max() - ys.min() + 1) * (xs.max() - xs.min() + 1)
        n_black, n_white = int((m & nb).sum()), int((m & white).sum())      # blanc BRUT : les points blancs du hibou BBC sont de la « matiere » blanche sur plaque noire
        if n_black < black_share * n:
            continue
        with_text = n_white >= text_share * n and n_white > 0
        xs0, ys0 = np.arange(w)[None, :], np.arange(h)[:, None]                       # emprise ligne/colonne du coeur (sans marge)
        ra, ca = m.any(axis=1), m.any(axis=0)
        q0, q1 = m.argmax(axis=1), w - 1 - m[:, ::-1].argmax(axis=1)
        k0, k1 = m.argmax(axis=0), h - 1 - m[::-1, :].argmax(axis=0)
        emp = (xs0 >= q0[:, None]) & (xs0 <= q1[:, None]) & ra[:, None] & (ys0 >= k0[None, :]) & (ys0 <= k1[None, :]) & ca[None, :]
        inner = float(((op_mask & ~nb) & emp).sum()) / max(1, int(emp.sum())) if op_mask is not None else 1.0   # matiere NON noire DANS l'emprise : une plaque en porte beaucoup (lettres de DRAGON, LYNX), un gros texte noir (Acclaim, « ing ») presque pas
        if op_mask is not None and colored_share >= min_colored and n_black >= big * n_op:       # plaque = bordee surtout par de la MATIERE (lettres, icones) ; un gros texte noir (Acclaim, « ing ») surtout par du VIDE : rapport mesure >= 6.7 (DRAGON, LYNX, VIC-20, terminal) contre <= 0.5
            sl = (slice(max(0, ys.min() - R), ys.max() + 1 + R), slice(max(0, xs.min() - R), xs.max() + 1 + R))
            edge_mat, edge_void = int((ring & op_mask)[sl].sum()), int((ring & ~op_mask)[sl].sum())
            large = edge_mat >= 3.0 * max(1, edge_void)
        else:
            large = False
        if with_text and (inner < 0.12 or n < 0.6 * box):       # texte blanc SUR une plaque pleine (pilule CLASSICS) ; pas du texte blanc voisin d'un texte noir (RAIZING / « ing »)
            with_text = False
        if not (with_text or large):
            continue
        xs_, ys_ = np.arange(w)[None, :], np.arange(h)[:, None]           # EMPRISE du coeur : pour chaque ligne / colonne, de son premier a son dernier pixel (interstices entre lettres colorees inclus ; « ACORN » a gauche du hibou et la queue du « y » de Sammy hors emprise)
        r_any, c_any = m.any(axis=1), m.any(axis=0)
        r0, r1 = m.argmax(axis=1), w - 1 - m[:, ::-1].argmax(axis=1)
        c0, c1 = m.argmax(axis=0), h - 1 - m[::-1, :].argmax(axis=0)
        span = (xs_ >= r0[:, None] - R) & (xs_ <= r1[:, None] + R) & r_any[:, None] & (ys_ >= c0[None, :] - R) & (ys_ <= c1[None, :] + R) & c_any[None, :]
        plein |= nb & ((span & _dilate_square(m, 3 * R)) | _dilate_square(m, R))      # noir de la plaque (+ coins arrondis rendus par l'ouverture)
    if plein.any():                                                       # poches noires entre les lettres colorees (entre le N et le X de LYNX) : fermeture morphologique de la plaque
        closed = ~_dilate_square(~_dilate_square(plein, 2 * R), 2 * R)
        plein |= nb & closed
        rest = nb & ~plein
        opaque = np.asarray(op_mask) if op_mask is not None else plein
        plein |= _enclosed_black(rest, opaque & ~rest)                     # poche noire bornee par de l'opaque (plaque ou texte colore) dans les 4 directions : grand bloc au milieu de « TEXTUAL ADVENTURE »
    # plaques noires a POINTS blancs (hibou de BBC Micro) : l'ouverture les perfore ; on les trouve par connexite du noir + blanc, sans recouvrir une plaque deja trouvee
    full = nb | white
    lab2 = _label(_dilate_square(full, 2)) if h >= 180 else np.zeros(nb.shape, dtype=np.int32)      # detection de points fiable seulement sur un rendu haute resolution (SVG : 256 px) ; un petit PNG anti-crenele donne des miettes blanches
    for i in range(1, int(lab2.max()) + 1):
        m2 = (lab2 == i) & full
        n2 = int(m2.sum())
        if n2 < 0.05 * n_op:
            continue
        if int((m2 & white).sum()) >= 0.25 * n2 and int((m2 & nb).sum()) >= 0.3 * n2 and colored_share >= min_colored and len(np.unique(_label(m2 & white))) - 1 >= 30:      # et au moins 30 points distincts (hibou BBC : ~80 ; les lettres blanches de RAIZING : moins de 20 meme en petit PNG)      # >= 25 % de blanc : dalle de POINTS (Sammy / Midway : ~13 %, texte seul, non concernes)
            wy, wx = np.nonzero(m2 & white)
            zb = np.zeros_like(nb)
            zb[max(0, wy.min() - R):wy.max() + 1 + R, max(0, wx.min() - R):wx.max() + 1 + R] = True    # le cadre noir du hibou, pas « ACORN » colle a gauche
            plein |= m2 & nb & zb
    return plein, plein


def _enclosed_black(nb, lit):
    """Quasi-noir ENTOURE de couleur dans les 4 directions : le premier pixel non noir rencontre (a gauche, a droite, en haut, en bas) est une zone claire/coloree, jamais du vide.
    Contre-formes et glyphes noirs poses SUR de la couleur (le « 3 » de F3, l'interieur de DRAGON) ; un contour exterieur a toujours du vide d'un cote, un texte noir sur le vide aussi."""
    np, _Image = _imports()
    h, w = nb.shape

    def scan(mask_nb, mask_lit, axis, reverse):
        a_nb = np.moveaxis(mask_nb, axis, 0)
        a_lit = np.moveaxis(mask_lit, axis, 0)
        n = a_nb.shape[0]
        out = np.zeros_like(a_nb)
        nxt = np.zeros(a_nb.shape[1], dtype=bool)                  # etat du premier pixel non noir deja rencontre dans le sens du balayage
        order = range(n - 1, -1, -1) if reverse else range(n)
        for k in order:
            out[k] = np.where(a_nb[k], nxt, False)
            nxt = np.where(a_nb[k], nxt, a_lit[k])
        return np.moveaxis(out, 0, axis)

    ok = np.ones_like(nb)
    for axis in (0, 1):
        for rev in (False, True):
            ok &= scan(nb, lit, axis, rev)
    return nb & ok


def _big_components(mask, min_frac):
    """Parties EPAISSES de `mask` (ouverture morphologique : ecarte halos d'anti-crenelage et pixels isoles) ; vide si elles couvrent moins de `min_frac` de l'image. numpy seul (pas d'OpenCV)."""
    np, _Image = _imports()
    r = max(1, round(0.008 * mask.shape[0]))
    core = ~_dilate_square(~mask, r)                  # erosion
    opened = _dilate_square(core, r) & mask           # puis dilatation
    return opened if opened.sum() >= min_frac * mask.size else np.zeros_like(mask)

_lighten_dark = _lighten_v3          # eclaircissement par defaut des themes (les logos embarques ont leur table EMBEDDED_LIGHTEN)

# --------------------------------------------------------------------------- v12 : retouches de LISIBILITE par logo (valide a l'oeil le 07/10 sur la planche lisib_proposition2)
# Texte noir/gris fonce COLLE a une zone coloree : v3 le prend pour un contour et le garde sombre (Mitchell), ou le garde-fou « grande zone claire » laisse noir sur noir (« exelvision » de EXL100).
def _lighten_textwhite(img, lmax=0.32, smax=0.30):
    """Texte sombre peu sature (noir, gris fonce) -> blanc, puis eclaircissement par defaut (_lighten_v3)."""
    np, Image = _imports()
    a = np.asarray(img, dtype=np.float32).copy()
    rgb = a[..., :3]
    mx = rgb.max(axis=2); mn = rgb.min(axis=2)
    lum = (0.299 * rgb[..., 0] + 0.587 * rgb[..., 1] + 0.114 * rgb[..., 2]) / 255.0
    sat = (mx - mn) / np.maximum(mx, 1.0)
    m = (a[..., 3] > 0) & (lum < lmax) & (sat < smax)
    a[m, 0:3] = 255.0
    return _lighten_v3(Image.fromarray(a.astype(np.uint8), "RGBA"))


def _lighten_graybost(img, lmin=0.10, lmax=0.60, smax=0.25, target=0.78):
    """Gris peu satures (lum 0.10-0.60) eclaircis en gardant leur teinte (le « VM » de ScummVM), puis eclaircissement par defaut ; le noir (< 0.10 : contour) n'est pas touche."""
    np, Image = _imports()
    a = np.asarray(img, dtype=np.float32).copy()
    rgb = a[..., :3]
    mx = rgb.max(axis=2); mn = rgb.min(axis=2)
    lum = (0.299 * rgb[..., 0] + 0.587 * rgb[..., 1] + 0.114 * rgb[..., 2]) / 255.0
    sat = (mx - mn) / np.maximum(mx, 1.0)
    m = (a[..., 3] > 0) & (lum >= lmin) & (lum < lmax) & (sat < smax)
    f = np.minimum(target / np.maximum(lum[m], 1e-3), 4.0)
    a[m, 0:3] = np.minimum(rgb[m] * f[:, None], 255.0)
    return _lighten_v3(Image.fromarray(a.astype(np.uint8), "RGBA"))


def _lighten_f3(img):
    """Taito F3 : contour noir autour du F rouge et du 3 vert -> gris 46 (le rouge pur a une luminance < 0.30 : seuil de « clair » abaisse) ; le texte isole est eclairci."""
    return _lighten_v3(img, plates=False, dominance=False, lit=0.20)


def _remove_small_marks(img, max_frac=0.004):
    """Retire les petites composantes isolees (< max_frac de la surface opaque) : marque (R) de ATARI ST, qui devient un carre lumineux a 32 px de haut."""
    np, Image = _imports()
    a = np.asarray(img).copy()
    op = a[..., 3] > 0
    if not op.any():
        return img
    lab = _label(op)
    cnt = np.bincount(lab[op].ravel())
    tot = int(op.sum())
    for i in range(1, len(cnt)):
        if 0 < cnt[i] < max_frac * tot:
            a[lab == i, 3] = 0
    return Image.fromarray(a, "RGBA")


def _thicken_light(img, frac=0.012):
    """Epaissit les traits BLANCS fins (frac x hauteur, 3 px a 256 px) : sinon la reduction pixel-art ronge les bras fins du symbole Atari (diagonales de 1-2 LED) ; l'ecart entre les barres est conserve (4 px les fusionnaient)."""
    np, Image = _imports()
    a = np.asarray(img).copy()
    lum = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) / 255.0
    light = (a[..., 3] > 128) & (lum > 0.8)
    if not light.any():
        return img
    grown = _dilate_square(light, max(1, round(frac * a.shape[0])))
    add = grown & ~light & ((a[..., 3] < 128) | (lum > 0.8))
    a[add, 0:3] = 255
    a[add, 3] = 255
    return Image.fromarray(a, "RGBA")


def _lighten_nomarks(img):
    """ATARI ST : sans marque (R), traits blancs epaissis (symbole Atari « ronge » sinon)."""
    return _lighten_v3(_thicken_light(_remove_small_marks(img)))


def _lighten_allgray(img):
    """Tout le quasi-noir devient le gris de contour (jamais blanchi) : SNK CLASSICS = pastille noire dont les lettres sont des TROUS transparents ; la contre-forme du A (ilot noir) ne doit pas passer en blanc."""
    return _lighten_v3(img, reach=0.5)


def _lighten_darkplate(img):
    """Pastille dont le noir est un peu plus clair que le seuil (Data East Classics : #1d1d1b, luminance 0.11 > 0.10) : sans ce seuil elle etait relevee en gris clair."""
    return _lighten_v3(img, thr=0.14)


def _lighten_darkoutline(img, gray=8, dark_lum=0.40, near_px=8, factor=0.06):
    """Genres a texte colore tres charge (PLATFORMER, BOARD GAME, COMPILATION, RHYTHM & MUSIC...) : contour presque noir (gris 8) -> les lettres se detachent mieux que sur le gris 46.
    v20 (retour utilisateur du 11/10 : contours trop clairs, lettres peu lisibles) : le contour de ces logos n'est pas noir mais bleu / violet / brun FONCE ; _lighten_v3 relevait ces teintes
    sombres (lift) jusqu'a la luminosite des lettres. Tout pixel sombre (luminance < dark_lum) a moins de near_px pixels d'une matiere claire (> 0,50) est ramene a `factor` de sa valeur."""
    np, Image = _imports()
    from PIL import ImageFilter
    out = _lighten_v3(img, outline_gray=gray)
    o = np.asarray(out, dtype=np.float32).copy()
    src = np.asarray(img, dtype=np.float32)
    op = src[..., 3] > 128
    lum = (0.299 * src[..., 0] + 0.587 * src[..., 1] + 0.114 * src[..., 2]) / 255.0
    bright = op & (lum > 0.50)
    near = np.asarray(Image.fromarray((bright * 255).astype(np.uint8), "L").filter(ImageFilter.MaxFilter(2 * near_px + 1))) > 0
    dark = op & (lum < dark_lum) & near
    o[dark, 0:3] = o[dark, 0:3] * factor
    return Image.fromarray(np.clip(o, 0, 255).astype(np.uint8), out.mode)


def _lighten_noplate(img):
    """Sans la regle des plaques noires (PSIKYO : lettres noires a reflets blancs, plus lisibles blanchies)."""
    return _lighten_v3(img, plates=False)


LIGHTEN_OVERRIDE = {"exl100": _lighten_textwhite, "arcade-manufacturer-mitchell": _lighten_textwhite, "scummvm": _lighten_graybost, "arcade-manufacturer-psikyo": _lighten_noplate, "arcade-manufacturer-taito-f3": _lighten_f3}


def _lighten_for(sid):
    """Eclaircissement propre a ce systeme (LIGHTEN_OVERRIDE) ou None = defaut ; « auto-<x> » suit « <x> »."""
    s = str(sid or "").lower()
    return LIGHTEN_OVERRIDE.get(s) or (LIGHTEN_OVERRIDE.get(s[5:]) if s.startswith("auto-") else None)


# --------------------------------------------------------------------------- v8 : eclaircissements « logos embarques » (ceux des images par defaut validees le 05-07/10)
# Le quasi-noir -> blanc d'origine (_lighten_dark) rend BLANC un simple contour sombre autour de lettres colorees (detourage blanc de tous les genres). _lighten_v2 ne le fait que
# si le quasi-noir DOMINE le logo (>= 45 %) ; quelques logos ont leur traitement propre. Utilises pour les logos embarques de Recalbox (EMBEDDED_LIGHTEN) ; les autres themes gardent _lighten_dark.
def _lighten_v2(img, thr=0.10, bigfrac=0.18, lift=0.38, darkdom=0.45, outline_gray=None):
    np, Image = _imports()
    a = np.asarray(img, dtype=np.float32).copy()
    lum = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) / 255.0
    op = a[..., 3] > 0
    if ((a[..., 3] > 200) & (lum > 0.80)).mean() >= bigfrac:
        return img
    near_black = (lum < thr) & op
    if op.sum() and near_black.sum() / op.sum() >= darkdom:           # le logo EST sombre : on le passe en blanc
        a[near_black, 0:3] = 255.0
    else:
        _dark_outline(a, near_black, OUTLINE_GRAY if outline_gray is None else outline_gray)      # v10 : le noir conserve (contour) peut devenir un gris sombre visible
    lum2 = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) / 255.0
    dk = op & (lum2 >= 0.14) & (lum2 < lift) & ~near_black             # releve seulement les teintes sombres (pas le liseré noir, ni le gris de contour choisi)
    f = np.minimum(lift / np.maximum(lum2[dk], 1e-3), 3.0)
    a[dk, 0:3] = np.minimum(a[dk, 0:3] * f[:, None], 255.0)
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def _lighten_none(img):
    return img


def _lighten_terminal(img, black=0.16, gmin=0.20, target=215.0):
    """Ecran de terminal (plaque quasi noire + texte vert, genre-adventuretext) : plaque noire, vert eclairci (meme teinte)."""
    np, Image = _imports()
    a = np.asarray(img, dtype=np.float32).copy()
    lum = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) / 255.0
    green = (a[..., 1] > a[..., 0] + 25) & (a[..., 1] > a[..., 2] + 25) & (lum >= gmin) & (a[..., 3] > 0)
    a[green, 0:3] = np.minimum(a[green, 0:3] * (target / np.maximum(a[green, 1], 1.0))[:, None], 255.0)
    plaque = (lum < black) & (a[..., 3] > 0) & ~green
    a[plaque, 0:3] = 0.0
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def _lighten_boost(img, lim=0.30, target=0.85, cap=6.0):
    """Texte tres sombre sur dalle noire (genre-strategyautobattler) : eclairci fortement en gardant la teinte."""
    np, Image = _imports()
    a = np.asarray(img, dtype=np.float32).copy()
    lum = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) / 255.0
    dk = (a[..., 3] > 0) & (lum < lim)
    f = np.minimum(target / np.maximum(lum[dk], 1e-3), cap)
    a[dk, 0:3] = np.minimum(a[dk, 0:3] * f[:, None], 255.0)
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def _lighten_sim(img, icon_frac=0.19, target=0.50, cap=4.0):
    """genre-simulation : couleurs d'origine (marine + rouge) eclaircies (teinte gardee), liseré exterieur sombre et icone inchanges. Sans OpenCV (filtres PIL)."""
    np, Image = _imports()
    from PIL import ImageFilter
    a = np.asarray(img, dtype=np.float32).copy()
    lum = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) / 255.0
    mask = Image.fromarray(((a[..., 3] > 60) * 255).astype(np.uint8), "L")
    solid = mask.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))        # fermeture 9x9 : comble les trous entre les chemins du logo de base
    m = np.asarray(solid.filter(ImageFilter.MinFilter(5))) > 0                              # erosion 5x5
    m[:, :int(icon_frac * a.shape[1])] = False
    f = np.clip(target / np.maximum(lum[m], 0.02), 1.0, cap)
    a[m, 0:3] = np.minimum(a[m, 0:3] * f[:, None] + 18, 255)
    return Image.fromarray(a.astype(np.uint8), "RGBA")


# logos embarques dont le traitement n'est pas _lighten_v2 (valide a l'oeil sur les images par defaut, 05-07/10) :
#   terminal = _lighten_terminal, boost = _lighten_boost, sim = _lighten_sim, orig = _lighten_dark d'origine (texte noir sur noir), none = aucun (lastplayed : coupure seule)
EMBEDDED_LIGHTEN = {"arcade-manufacturer-data\u00a0east": "darkplate", "atarist": "nomarks", "arcade-manufacturer-snk": "allgray", "genre-actionplatformer": "darkoutline", "genre-actionplatformshooter": "darkoutline", "genre-actionrythm": "darkoutline", "genre-board": "darkoutline", "genre-compilation": "darkoutline", "genre-adventuretext": "terminal", "genre-strategyautobattler": "boost", "genre-simulation": "sim", "genre-digitalcard": "orig", "lastplayed": "none"}


def _embedded_lighten(sid):
    if sid not in EMBEDDED_LIGHTEN and _lighten_for(sid):
        return _lighten_for(sid)
    k = EMBEDDED_LIGHTEN.get(sid, "v3")
    return {"v2": _lighten_v2, "v3": _lighten_v3, "nomarks": _lighten_nomarks, "allgray": _lighten_allgray, "darkoutline": _lighten_darkoutline, "darkplate": _lighten_darkplate, "terminal": _lighten_terminal, "boost": _lighten_boost, "sim": _lighten_sim, "none": _lighten_none, "orig": _lighten_dark_orig}[k]


# --------------------------------------------------------------------------- v4 : reduction « 1 pixel = 1 LED » (pixel-art a partir du vectoriel)
# Content-Adaptive Image Downscaling (Kopf, Shamir, Peers, SIGGRAPH Asia 2013) : chaque LED de sortie est un noyau (position, covariance, couleur, tolerance de couleur)
# ajuste par EM sur l'image haute resolution ; les contours restent nets et connectes (l'article cite explicitement le pixel-art a partir de graphiques vectoriels).
# Implementation personnelle d'apres leur pseudo-code (document supplementaire) : numpy seul, float32, calculs limites aux noyaux dont la fenetre contient du logo.
KOPF_R = 4          # pixels d'entree par LED de sortie (pair)
KOPF_ITERS = 8
KOPF_SIGMA = 0.02   # tolerance de couleur initiale (ecart-type, Lab normalise [0,1]) : petit = contours francs
_KOPF_CONST = {}


def _kopf_consts():
    import numpy as np
    if not _KOPF_CONST:
        _KOPF_CONST["M"] = np.array([[0.4124564, 0.3575761, 0.1804375], [0.2126729, 0.7151522, 0.0721750], [0.0193339, 0.1191920, 0.9503041]], np.float32)
        _KOPF_CONST["W"] = np.array([0.95047, 1.0, 1.08883], np.float32)
        _KOPF_CONST["Minv"] = np.linalg.inv(_KOPF_CONST["M"]).astype(np.float32)
    return _KOPF_CONST["M"], _KOPF_CONST["W"], _KOPF_CONST["Minv"]


def _rgb_to_lab01(rgb):
    import numpy as np
    M, WH, _ = _kopf_consts()
    c = rgb.astype(np.float32) / 255.0
    lin = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    xyz = (lin @ M.T) / WH
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16.0 / 116.0)
    L = 116.0 * f[..., 1] - 16.0; a = 500.0 * (f[..., 0] - f[..., 1]); b = 200.0 * (f[..., 1] - f[..., 2])
    return np.stack([L / 100.0, (a + 128.0) / 255.0, (b + 128.0) / 255.0], -1).astype(np.float32)


def _lab01_to_rgb(lab01):
    import numpy as np
    M, WH, Minv = _kopf_consts()
    L = lab01[..., 0] * 100.0; a = lab01[..., 1] * 255.0 - 128.0; b = lab01[..., 2] * 255.0 - 128.0
    fy = (L + 16.0) / 116.0; fx = fy + a / 500.0; fz = fy - b / 200.0
    f = np.stack([fx, fy, fz], -1)
    xyz = np.where(f ** 3 > 0.008856, f ** 3, (f - 16.0 / 116.0) / 7.787) * WH
    lin = np.clip(xyz @ Minv.T, 0.0, 1.0)
    c = np.where(lin <= 0.0031308, lin * 12.92, 1.055 * lin ** (1 / 2.4) - 0.055)
    return np.clip(c * 255.0 + 0.5, 0, 255).astype(np.uint8)


def kopf_downscale(rgb, wo, ho, iters=KOPF_ITERS, sigma0=KOPF_SIGMA, var_lo=0.05, var_hi=0.10, grow=1.1, s_thr=0.2, dark=6):
    """RGB uint8 de taille EXACTE (ho*r, wo*r), r entier pair, fond noir -> RGB uint8 (ho, wo)."""
    import numpy as np
    from numpy.lib.stride_tricks import as_strided
    hi_, wi_ = rgb.shape[:2]
    r = hi_ // ho
    if wi_ != wo * r or hi_ != ho * r or r % 2:
        raise ValueError("kopf_downscale : taille d'entree = (ho*r, wo*r), r entier pair")
    C = _rgb_to_lab01(rgb)
    win = 4 * r; off = r // 2 - 2 * r; pad = 2 * r
    Cp = np.pad(C, ((pad, pad), (pad, pad), (0, 0)), mode="edge")
    s0, s1, s2 = Cp.strides
    Cw_all = as_strided(Cp[pad + off:, pad + off:], shape=(ho, wo, win, win, 3), strides=(r * s0, r * s1, s0, s1, s2))
    bright = (rgb.max(axis=2) > dark)
    cell = bright.reshape(ho, r, wo, r).any(axis=(1, 3))
    act = cell.copy()
    for dy in (-2, -1, 0, 1, 2):
        for dx in (-2, -1, 0, 1, 2):
            sh = np.zeros_like(cell)
            ys0, ys1 = max(0, dy), ho + min(0, dy); xs0, xs1 = max(0, dx), wo + min(0, dx)
            sh[ys0:ys1, xs0:xs1] = cell[ys0 - dy:ys1 - dy, xs0 - dx:xs1 - dx]
            act |= sh
    ay, ax = np.nonzero(act); K = len(ay)
    out_lab = np.zeros((ho, wo, 3), np.float32); out_lab[..., 1] = 128.0 / 255.0; out_lab[..., 2] = 128.0 / 255.0        # noir
    if K == 0:
        return _lab01_to_rgb(out_lab)
    Cw = np.ascontiguousarray(Cw_all[ay, ax])
    xin = ax[:, None] * r + off + np.arange(win); yin = ay[:, None] * r + off + np.arange(win)
    vx = (xin >= 0) & (xin < wi_); vy = (yin >= 0) & (yin < hi_)
    valid = vy[:, :, None] & vx[:, None, :]
    flat = np.where(valid, np.clip(yin, 0, hi_ - 1)[:, :, None] * wi_ + np.clip(xin, 0, wi_ - 1)[:, None, :], hi_ * wi_)
    PX = ((xin + 0.5) / r).astype(np.float32); PY = ((yin + 0.5) / r).astype(np.float32)
    home = np.stack([ax + 0.5, ay + 0.5], -1).astype(np.float32)
    mu = home.copy(); sxx = np.full(K, var_hi, np.float32); syy = sxx.copy(); sxy = np.zeros(K, np.float32)
    nu = np.full((K, 3), 0.5, np.float32); sig = np.full((ho, wo), sigma0, np.float32)
    full_mu = np.stack(np.meshgrid(np.arange(wo) + 0.5, np.arange(ho) + 0.5), -1).astype(np.float32)
    for _it in range(iters):
        det = sxx * syy - sxy ** 2
        iA = syy / det; iB = -sxy / det; iC = sxx / det
        dx = PX - mu[:, 0, None]; dy = PY - mu[:, 1, None]
        quad = iA[:, None, None] * dx[:, None, :] ** 2 + 2 * iB[:, None, None] * dx[:, None, :] * dy[:, :, None] + iC[:, None, None] * dy[:, :, None] ** 2
        sg = sig[ay, ax]
        col = ((Cw - nu[:, None, None, :]) ** 2).sum(-1) / (2.0 * sg[:, None, None] ** 2)
        logw = np.where(valid, -0.5 * quad - col, -np.inf)
        logw -= logw.max(axis=(1, 2), keepdims=True)
        w = np.exp(logw); w /= np.maximum(w.sum(axis=(1, 2), keepdims=True), 1e-30)
        tot = np.bincount(flat.ravel(), weights=w.ravel(), minlength=hi_ * wi_ + 1)
        g = (w / np.maximum(tot[flat], 1e-30).astype(np.float32)).astype(np.float32)
        g = np.where(valid, g, 0.0)
        ws = np.maximum(g.sum(axis=(1, 2)), 1e-12)
        ddx = PX - mu[:, 0, None]; ddy = PY - mu[:, 1, None]
        nsxx = (g * ddx[:, None, :] ** 2).sum(axis=(1, 2)) / ws
        nsyy = (g * ddy[:, :, None] ** 2).sum(axis=(1, 2)) / ws
        nsxy = (g * ddx[:, None, :] * ddy[:, :, None]).sum(axis=(1, 2)) / ws
        nmu = np.stack([(g * PX[:, None, :]).sum(axis=(1, 2)) / ws, (g * PY[:, :, None]).sum(axis=(1, 2)) / ws], -1)
        nu = ((g[..., None] * Cw).sum(axis=(1, 2)) / ws[:, None]).astype(np.float32)
        sxx, syy, sxy, mu = nsxx, nsyy, nsxy, nmu
        fm = full_mu.copy(); fm[ay, ax] = mu
        pm = np.pad(fm, ((1, 1), (1, 1), (0, 0)), mode="edge")
        nb = (pm[:-2, 1:-1] + pm[2:, 1:-1] + pm[1:-1, :-2] + pm[1:-1, 2:]) / 4.0
        mu = np.clip(0.5 * mu + 0.5 * nb[ay, ax], home - 0.25, home + 0.25)
        tr = (sxx + syy) / 2; dd = np.sqrt(np.maximum(((sxx - syy) / 2) ** 2 + sxy ** 2, 0))
        e1 = np.clip(tr + dd, var_lo, var_hi); e2 = np.clip(tr - dd, var_lo, var_hi)
        th = 0.5 * np.arctan2(2 * sxy, sxx - syy); c_, s_ = np.cos(th), np.sin(th)
        sxx = e1 * c_ ** 2 + e2 * s_ ** 2; syy = e1 * s_ ** 2 + e2 * c_ ** 2; sxy = (e1 - e2) * c_ * s_
        ddx = PX - mu[:, 0, None]; ddy = PY - mu[:, 1, None]
        for oy in (-1, 0, 1):
            for ox in (-1, 0, 1):
                if oy == 0 and ox == 0:
                    continue
                s = (g * np.maximum(0.0, ddx[:, None, :] * ox + ddy[:, :, None] * oy) ** 2).sum(axis=(1, 2))
                bad = s > s_thr
                if not bad.any():
                    continue
                np.multiply.at(sig, (ay[bad], ax[bad]), np.float32(grow))
                ny, nx = ay[bad] + oy, ax[bad] + ox
                okk = (ny >= 0) & (ny < ho) & (nx >= 0) & (nx < wo)
                np.multiply.at(sig, (ny[okk], nx[okk]), np.float32(grow))
    out_lab[ay, ax] = nu
    return _lab01_to_rgb(out_lab)


# --------------------------------------------------------------------------- v18 : reduction « bords nets » (remplace Kopf et al. par defaut)
# Constat (08/10) : sur 74 logos, 34 % des LED de bord etaient a moitie allumees avec Kopf (29 % avec la moyenne BOX) : traits flous, halos de couleur. Ici : prefiltrage LANCZOS a 8 x 8
# pixels par LED, puis pour chaque LED -> couleur de la matiere allumee du bloc (pas de melange avec le noir) x COURBE de couverture (smoothstep lo..hi) : les LED de bord d'un corps
# plein sont tranchees (allumee ou eteinte), tandis que les traits FINS (aucune voisine « solide ») gardent leur couverture (x boost) au lieu de disparaitre.
# Mesure (74 logos) : 10 % de demi-LED (Kopf : 34 %, BOX : 29 %), matiere allumee 1,02 x BOX (Kopf : 1,03), environ 10 fois plus rapide que Kopf (conversion complete d'un logo : 590 -> 57 ms, mesure du 08/10). Voir DECISIONS.md.
SHARP_LO, SHARP_HI = 0.45, 0.55
SHARP_PROTECT, SHARP_BOOST, SHARP_THR = 0.7, 2.0, 28.0      # reglages retenus apres essais (08/10) : protect/boost plus forts = petits textes CONTINUS (MAME, NEO-GEO...), sans epaissir les gros traits
REDUCER = "area"          # "area" (v20, aire exacte comme ES) | "sharp" (v18/v19) | "kopf"


THIN_OPEN, THIN_GROW = 0.40, 0.25      # v19 : rayons (en LED) de detection / d'epaississement des traits plus fins qu'environ une demi-LED ; 0 = desactive


FAST_RANK = True   # v21 (2026-10-20) : Min/MaxFilter de Pillow (rankfilter, O(k^2), ne libere pas le GIL) remplaces par une fenetre separable numpy, RESULTAT IDENTIQUE (verifie) : ~6x plus rapide


def _win_extreme(a, k, use_max):
    """Equivalent exact de ImageFilter.MinFilter(k) / MaxFilter(k) (k impair, fenetre carree) sur un tableau uint8 (H, W) ou (H, W, C). Aux bords Pillow tronque la
    fenetre (min / max des voisins existants) : on rembourre avec la valeur neutre (255 pour min, 0 pour max)."""
    np, _ = _imports()
    r = k // 2
    if r == 0:
        return a.copy()
    h, w = a.shape[:2]
    f = np.maximum if use_max else np.minimum
    pad = [(r, r), (r, r)] + [(0, 0)] * (a.ndim - 2)
    p = np.pad(a, pad, mode="constant", constant_values=0 if use_max else 255)
    t = p[:h]
    for d in range(1, 2 * r + 1):
        t = f(t, p[d:h + d])
    u = t[:, :w]
    for d in range(1, 2 * r + 1):
        u = f(u, t[:, d:w + d])
    return u

def thicken_thin_strokes(rgb, nw, open_r=THIN_OPEN, grow_r=THIN_GROW, thr=40):
    """Epaissit AVANT la reduction les traits plus fins qu'environ une demi-LED (texte fin « TECHNOLOGIES », contours d'un trait, branches du symbole Atari) : ils sont sinon
    coupes en tirets ou en points isoles. Detection : matiere allumee qui disparait a une ouverture morphologique de rayon open_r LED ; ces pixels sont dilates de grow_r LED
    (couleur = max du voisinage du trait). Les traits de plus d'une demi-LED et les aplats ne sont PAS touches. Essais du 10/10-11/10 : detection .40 ; epaississement .35 fusionnait les details des logos « trait » (trackball), .25 = compromis (texte fin lisible, details conserves) ; .50 fusionne les chiffres de MZ-700."""
    np, Image = _imports()
    from PIL import ImageFilter
    if not open_r or not grow_r:
        return rgb
    led = rgb.width / float(nw)
    ro = max(1, int(round(open_r * led)))
    rg = max(1, int(round(grow_r * led)))
    a = np.asarray(rgb)
    mask = a.max(axis=2) >= thr
    if not mask.any():
        return rgb
    if FAST_RANK:
        m8 = (mask * 255).astype(np.uint8)
        opened = _win_extreme(_win_extreme(m8, 2 * ro + 1, False), 2 * ro + 1, True) > 0
        thin = mask & ~opened
        if not thin.any():
            return rgb
        tm = _win_extreme((thin * 255).astype(np.uint8), 2 * rg + 1, True) > 0
        grow = tm & ~mask
        src = _win_extreme(np.where(thin[..., None], a, 0).astype(np.uint8), 2 * rg + 1, True)
    else:
        m = Image.fromarray((mask * 255).astype(np.uint8), "L")
        opened = np.asarray(m.filter(ImageFilter.MinFilter(2 * ro + 1)).filter(ImageFilter.MaxFilter(2 * ro + 1))) > 0
        thin = mask & ~opened
        if not thin.any():
            return rgb
        tm = np.asarray(Image.fromarray((thin * 255).astype(np.uint8), "L").filter(ImageFilter.MaxFilter(2 * rg + 1))) > 0
        grow = tm & ~mask
        src = np.asarray(Image.fromarray(np.where(thin[..., None], a, 0).astype(np.uint8), "RGB").filter(ImageFilter.MaxFilter(2 * rg + 1)))
    out = a.copy()
    out[grow] = src[grow]
    return Image.fromarray(out, "RGB")


def sharp_downscale(rgb, nw, nh, lo=SHARP_LO, hi=SHARP_HI, thr=SHARP_THR, protect=SHARP_PROTECT, boost=SHARP_BOOST, r=8):
    """Image PIL RGB (fond noir) -> image PIL RGB (nw, nh) : voir le commentaire ci-dessus."""
    np, Image = _imports()
    rgb = thicken_thin_strokes(rgb, nw)
    a = np.asarray(rgb.resize((nw * r, nh * r), Image.LANCZOS)).astype(np.float32)
    b = a.reshape(nh, r, nw, r, 3).transpose(0, 2, 1, 3, 4).reshape(nh, nw, r * r, 3)
    on = b.max(axis=3) > thr
    cov = on.mean(axis=2)
    cnt = np.maximum(on.sum(axis=2), 1)
    col = (b * on[..., None]).sum(axis=2) / cnt[..., None]
    p = np.pad(cov, 1, mode="edge")
    near = np.max(np.stack([p[i:i + nh, j:j + nw] for i in range(3) for j in range(3)]), axis=0)
    t = np.clip((cov - lo) / (hi - lo), 0.0, 1.0)
    cut = t * t * (3 - 2 * t)
    scale = np.where(near < protect, np.minimum(1.0, cov * boost), cut)
    return Image.fromarray(np.clip(col * scale[..., None] + 0.5, 0, 255).astype(np.uint8), "RGB")


def area_downscale(rgb, nw, nh):
    """v20 (2026-10-11) : reduction par AIRE EXACTE (moyenne des pixels de chaque LED, sans seuil) apres epaississement des traits fins. C'est ce que fait EmulationStation en mode DMD natif
    (nanosvg rastérise a la taille de la dalle, anti-aliasing par couverture) : constat utilisateur sur la dalle = plus beau et plus detaille que le rendu « bords nets » (v18/v19), qui
    deformait certaines lettres en forcant chaque LED a tout ou rien. Les LED de bord gardent leur niveau de gris (le firmware applique la courbe CIE 1931)."""
    np, Image = _imports()
    return thicken_thin_strokes(rgb, nw).resize((nw, nh), Image.BOX)


def _fit_pixel_art(rgb, nw, nh):
    """Image RGB (fond noir) -> (nh, nw) RGB par noyaux adaptatifs ; repli sur la moyenne exacte (BOX) si l'image est trop petite ou en cas d'erreur."""
    np, Image = _imports()
    try:
        if nw >= 2 and nh >= 2 and (rgb.width > nw or rgb.height > nh):
            if REDUCER == "area":
                return area_downscale(rgb, nw, nh)
            if REDUCER == "sharp":
                return sharp_downscale(rgb, nw, nh)
            big = np.asarray(rgb.resize((nw * KOPF_R, nh * KOPF_R), Image.LANCZOS))
            return Image.fromarray(kopf_downscale(big, nw, nh), "RGB")
        if rgb.width <= nw and rgb.height <= nh:      # source plus petite que la dalle (pixel-art) : facteur ENTIER, reproduction exacte des pixels (regle de DMD GIF Creator)
            k = max(1, min(nw // rgb.width, nh // rgb.height))
            return rgb.resize((rgb.width * k, rgb.height * k), Image.NEAREST)
    except Exception:
        pass
    return rgb.resize((nw, nh), Image.BOX)


GAP_WIDEN_MAX_THIN = 0.03     # part maximale de traits lumineux plus fins qu'une LED pour autoriser l'elargissement des traits sombres


def _thin_light_fraction(big, led_px, rled=0.5):
    """Part (0..1) de la matiere lumineuse qui disparait a une ouverture morphologique de rayon `rled` LED = traits lumineux plus fins qu'environ 1 LED."""
    np, Image = _imports()
    from PIL import ImageFilter
    a = np.asarray(big.convert("RGBA")).astype(float)
    y = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) * (a[..., 3] / 255.0)
    m = Image.fromarray(((y > 60) * 255).astype(np.uint8), "L")
    r = max(1, round(rled * led_px))
    op = m.filter(ImageFilter.MinFilter(2 * r + 1)).filter(ImageFilter.MaxFilter(2 * r + 1))
    tot = int((np.asarray(m) > 0).sum())
    return 1.0 - int((np.asarray(op) > 0).sum()) / max(1, tot)


def _widen_for(sid):
    """Fraction de LED d'elargissement des traits sombres pour ce systeme (0 = aucun) ; « auto-<x> » suit « <x> »."""
    s = str(sid or "").lower()
    return GAP_WIDEN.get(s) or (GAP_WIDEN.get(s[5:], 0.0) if s.startswith("auto-") else 0.0)


def _cut_for(sid):
    """(bas, haut) de la coupe des tons fonces pour ce systeme, ou None ; « auto-<x> » suit « <x> »."""
    s = str(sid or "").lower()
    return GAP_CUT.get(s) or (GAP_CUT.get(s[5:]) if s.startswith("auto-") else None)


def _cut_dark_tones(big, lo, hi):
    """v6 : luminance < lo -> noir, > hi -> inchange, lissage entre les deux (la transparence est conservee)."""
    np, Image = _imports()
    a = np.asarray(big.convert("RGBA")).astype(float)
    rgb = a[..., :3]
    y = 0.299 * rgb[..., 0] + 0.587 * rgb[..., 1] + 0.114 * rgb[..., 2]
    k = np.clip((y - lo) / (hi - lo), 0, 1)
    k = k * k * (3 - 2 * k)
    a[..., :3] = rgb * k[..., None]
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def _widen_dark_lines(big, k):
    """v5 : elargit de k px (a la resolution de `big`) les traits SOMBRES fins : filtre « minimum » sur l'image posee sur noir (les traits fonces
    gagnent 2k px, les aplats lumineux perdent k px a chaque bord) et sur la transparence (un trou transparent s'elargit de meme)."""
    _np, Image = _imports()
    from PIL import ImageFilter
    a0 = big.split()[3]
    bg = Image.new("RGBA", big.size, (0, 0, 0, 255))
    bg.alpha_composite(big)
    out = bg.convert("RGB").filter(ImageFilter.MinFilter(2 * k + 1)).convert("RGBA")
    out.putalpha(a0.filter(ImageFilter.MinFilter(2 * k + 1)))
    return out


def _fit(big, widen=0.0, cut=None, lighten=None):
    """RGBA grande taille -> canvas RGB 128x32 (rognage des marges, ajustement proportionnel centre, filtre BOX).
    widen = fraction de LED (voir GAP_WIDEN) : elargissement des traits sombres fins, applique apres le rognage.
    cut = (bas, haut) (voir GAP_CUT) : tons fonces ramenes vers le noir, meme garde-fou que widen.
    lighten = fonction d'eclaircissement (defaut : _lighten_dark d'origine ; logos embarques : voir _embedded_lighten)."""
    np, Image = _imports()
    bb = big.split()[3].point(lambda v: 255 if v > 8 else 0).getbbox()
    if bb:
        big = big.crop(bb)
    do_cut = None
    if (widen and widen > 0) or cut:
        sc0 = min(W / big.width, H / big.height)
        # garde-fou : un logo qui contient deja des traits LUMINEUX fins (texte leger de Midnight, Dashboard-X) les perdrait avec ce filtre -> pas d'elargissement
        # (mesure du 07/10 : 0,00 pour les logos a grosses barres, 0,06 a 0,09 pour Midnight / Dashboard-X ; seuil 0,03)
        if _thin_light_fraction(big, 1.0 / sc0) <= GAP_WIDEN_MAX_THIN:
            if widen and widen > 0:
                big = _widen_dark_lines(big, max(1, round(widen / sc0)))
            do_cut = cut
    big = (lighten or _lighten_dark)(big)
    if cut and len(cut) > 2 and cut[2]:
        do_cut = cut        # (bas, haut, True) = coupure FORCEE, sans garde-fou (logo valide a l'oeil, ex. lastplayed embarque)
    if do_cut:      # APRES _lighten_dark : sinon le quasi-noir obtenu est remonte en clair (« quasi-noir -> blanc » de la conversion d'origine)
        big = _cut_dark_tones(big, do_cut[0], do_cut[1])        # do_cut[2] eventuel = drapeau « force », ignore ici
    bg = Image.new("RGBA", big.size, (0, 0, 0, 255))
    bg.alpha_composite(big)
    rgb = bg.convert("RGB")
    sc = min(W / rgb.width, H / rgb.height)
    nw, nh = max(1, round(rgb.width * sc)), max(1, round(rgb.height * sc))
    small = _fit_pixel_art(rgb, nw, nh)         # v4 : « 1 pixel = 1 LED » (avant : moyenne BOX = LED a demi allumees)
    nw, nh = small.size
    canvas = Image.new("RGB", (W, H), (0, 0, 0))
    canvas.paste(small, ((W - nw) // 2, (H - nh) // 2))
    return canvas


def convert_bytes(data, is_svg, widen=0.0, cut=None, lighten=None):
    """Octets d'un logo (SVG ou PNG) -> 8192 octets RGB565 little-endian. widen / cut / lighten : voir GAP_WIDEN, GAP_CUT, _fit."""
    np, Image = _imports()
    if is_svg:
        big = _render_svg(data, H * SS)
    else:
        big = Image.open(io.BytesIO(data)).convert("RGBA")
    a = np.asarray(_fit(big, widen, cut, lighten), dtype=np.uint16)
    v = ((a[..., 0] & 0xF8) << 8) | ((a[..., 1] & 0xFC) << 3) | (a[..., 2] >> 3)
    out = v.astype("<u2").tobytes()
    try:
        import dgc_mark                      # filigrane invisible DGC (voir dgc_mark.py)
        return dgc_mark.mark_raw565(out)
    except Exception:  # noqa: BLE001
        return out


# --------------------------------------------------------------------------- apercu
PREVIEW_SYSTEMS = ["snes", "megadrive", "mame", "fbneo", "neogeo", "psx", "n64", "dreamcast", "arcade",
                   "lastplayed", "favorites", "atari2600", "amiga600", "gba", "pcengine", "mastersystem"]


def raw565_to_image(data):
    """8192 octets RGB565 little-endian (ou chemin) -> image PIL RGB 128x32."""
    np, Image = _imports()
    if isinstance(data, (str, os.PathLike)):
        with open(data, "rb") as f:
            data = f.read()
    v = np.frombuffer(data, dtype="<u2").reshape(H, W)
    r, g, b = (v >> 11) & 31, (v >> 5) & 63, v & 31
    return Image.fromarray(np.stack([r * 255 // 31, g * 255 // 63, b * 255 // 31], -1).astype(np.uint8))


def preview_sheet(theme_dir, default_dir, names=None, scale=3):
    """Planche comparative : logo par defaut (gauche) / logo du theme (droite), pour les systemes presents dans le theme.
    Retourne (image PIL, liste des systemes montres)."""
    np, Image = _imports()
    from PIL import ImageDraw
    names = [n for n in (names or PREVIEW_SYSTEMS) if os.path.exists(os.path.join(theme_dir, n + ".raw565"))]
    if not names:   # aucun des systemes habituels : les premiers du theme
        names = sorted(os.path.splitext(f)[0] for f in os.listdir(theme_dir) if f.endswith(".raw565"))[:12]
    cw, row = W * scale + 10, H * scale + 6
    sheet = Image.new("RGB", (cw * 2 + 4, 18 + row * max(1, len(names))), (45, 45, 45))
    d = ImageDraw.Draw(sheet)
    d.text((6, 3), "defaut", fill=(255, 220, 90))
    d.text((cw + 6, 3), "theme", fill=(255, 220, 90))
    for i, n in enumerate(names):
        y = 18 + i * row
        dp = os.path.join(default_dir, n + ".raw565")
        if os.path.exists(dp):
            sheet.paste(raw565_to_image(dp).resize((W * scale, H * scale), Image.NEAREST), (4, y))
        sheet.paste(raw565_to_image(os.path.join(theme_dir, n + ".raw565")).resize((W * scale, H * scale), Image.NEAREST), (cw + 4, y))
        d.text((8, y + 1), n, fill=(120, 255, 120))
    return sheet, names

# --------------------------------------------------------------------------- sources (dossier / ZIP)
class DirSource:
    kind = "dir"

    def __init__(self, root):
        self.root = root

    def files(self):
        # v5 : liste memorisee (un parcours complet d'un theme sur le partage reseau coute plusieurs secondes et find_logos / _xml_logo_templates /
        # detect_variants le refaisaient 2 a 10 fois sur la meme instance)
        cached = getattr(self, "_files_cache", None)
        if cached is not None:
            return list(cached)
        # v5 : meme ordre que os.walk (fichiers d'un dossier, puis ses sous-dossiers) ; les tailles viennent de l'enumeration du dossier
        # (DirEntry.stat() : aucun aller-retour reseau en plus) -- le tri des XML en demandait une par fichier (6188 stat = 7 s sur un theme).
        out, sizes = [], {}

        def walk(abs_dir, rel_dir):
            try:
                with os.scandir(abs_dir) as it:
                    entries = list(it)
            except OSError:
                return
            dirs = []
            for e in entries:
                try:
                    is_dir = e.is_dir(follow_symlinks=False)
                except OSError:
                    is_dir = False
                if is_dir:
                    dirs.append(e)
                    continue
                rel = (rel_dir + "/" + e.name) if rel_dir else e.name
                out.append(rel)
                try:
                    sizes[rel] = e.stat().st_size
                except OSError:
                    pass
            for e in dirs:
                walk(e.path, (rel_dir + "/" + e.name) if rel_dir else e.name)

        walk(self.root, "")
        self._files_cache, self._sizes = out, sizes
        return list(out)

    def read(self, rel):
        with open(os.path.join(self.root, rel), "rb") as f:
            return f.read()

    def size(self, rel):
        s = getattr(self, "_sizes", None)
        if s is not None and rel in s:
            return s[rel]
        try:
            return os.path.getsize(os.path.join(self.root, rel))
        except OSError:
            return 0


class RangeFile(io.RawIOBase):
    """Fichier distant en lecture seule via requetes HTTP Range (blocs mis en cache) : permet a zipfile de lire l'index
    d'un ZIP de plusieurs centaines de Mo et seulement les entrees voulues, sans tout telecharger."""

    def __init__(self, urls, block=512 * 1024, max_blocks=64):
        super().__init__()
        self.urls = [urls] if isinstance(urls, str) else list(urls)
        self.url = None
        self.block, self.max_blocks = block, max_blocks
        self.cache, self.order = {}, []
        self.pos = 0
        self.fetched = 0
        self.requests = 0
        err = None
        for u in self.urls:        # 1er miroir qui repond (taille via Content-Range)
            try:
                req = urllib.request.Request(u, headers={"Range": "bytes=-1", "User-Agent": USER_AGENT})
                with urllib.request.urlopen(req, timeout=30) as r:
                    cr = r.headers.get("Content-Range", "")
                    self.size = int(cr.rsplit("/", 1)[1]) if "/" in cr else int(r.headers.get("Content-Length", 0))
                    self.url = u
                    break
            except Exception as e:
                err = e
        if not self.url:
            raise RuntimeError(f"archive inaccessible : {err}")

    def readable(self):
        return True

    def seekable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, offset, whence=0):
        self.pos = offset if whence == 0 else self.pos + offset if whence == 1 else self.size + offset
        self.pos = max(0, min(self.pos, self.size))
        return self.pos

    def _block(self, i):
        if i in self.cache:
            return self.cache[i]
        start = i * self.block
        end = min(start + self.block, self.size) - 1
        req = urllib.request.Request(self.url, headers={"Range": f"bytes={start}-{end}", "User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
        self.requests += 1
        self.fetched += len(data)
        self.cache[i] = data
        self.order.append(i)
        if len(self.order) > self.max_blocks:
            self.cache.pop(self.order.pop(0), None)
        return data

    def read(self, n=-1):
        if n is None or n < 0:
            n = self.size - self.pos
        n = min(n, self.size - self.pos)
        out = []
        while n > 0:
            i, off = divmod(self.pos, self.block)
            chunk = self._block(i)[off: off + n]
            if not chunk:
                break
            out.append(chunk)
            self.pos += len(chunk)
            n -= len(chunk)
        return b"".join(out)

    def readinto(self, b):
        data = self.read(len(b))
        b[: len(data)] = data
        return len(data)


class ZipSource:
    kind = "zip"

    def __init__(self, path):
        """`path` : chemin d'un ZIP local ou objet fichier (ex. RangeFile pour un ZIP distant)."""
        self.zf = zipfile.ZipFile(path)
        names = [n for n in self.zf.namelist() if not n.endswith("/")]
        # un dossier racine unique contenant theme.xml : on le traite comme la racine du theme
        self.prefix = ""
        cands = [n for n in names if n.lower().endswith("theme.xml")]
        if cands:
            best = min(cands, key=lambda n: n.count("/"))
            self.prefix = best[: -len("theme.xml")]
        self._names = names

    def files(self):
        return [n[len(self.prefix):] for n in self._names if n.startswith(self.prefix)]

    def read(self, rel):
        return self.zf.read(self.prefix + rel)

    def size(self, rel):
        try:
            return self.zf.getinfo(self.prefix + rel).file_size
        except KeyError:
            return 0


# --------------------------------------------------------------------------- detection des logos
IMG_EXT = (".svg", ".png")
# noms qui ne sont pas des systemes (images de manettes, copies...) meme s'ils tombent dans le modele de chemin
_NOISE = re.compile(r"[()\s@]|_(controller|console|consolegame|game|bg|background)$", re.I)   # v18 : « @ » exclu (Dashboard-X 1.5 : genre-x@fr.svg = variante de langue que la Recalbox 10.1.1 n'utilise pas, pas un systeme)
# suffixes de decoration courants autour du nom de systeme dans les themes
_STRIP = [r"\s*-\s*whlogo$", r"[-_ ]?logo$", r"^logo[-_ ]?"]


def known_systems_from_dir(path):
    """Noms de systemes connus = noms des .raw565 par defaut (sd_card/systems/_defaults)."""
    out = set()
    if path and os.path.isdir(path):
        for n in os.listdir(path):
            if n.lower().endswith(".raw565"):
                out.add(os.path.splitext(n)[0].lower())
    return out


def _aspect(src, rel):
    """Rapport largeur/hauteur d'une image du theme (SVG : viewBox ; PNG : taille), None si illisible."""
    try:
        data = src.read(rel)
        if rel.lower().endswith(".svg"):
            head = data[:2048].decode("utf-8", errors="replace")
            m = re.search(r"viewBox=\"\s*[-\d.]+[ ,]+[-\d.]+[ ,]+([\d.]+)[ ,]+([\d.]+)\s*\"", head)
            if m and float(m.group(2)) > 0:
                return float(m.group(1)) / float(m.group(2))
            w = re.search(r"\swidth=\"([\d.]+)", head)
            h = re.search(r"\sheight=\"([\d.]+)", head)
            return float(w.group(1)) / float(h.group(1)) if w and h and float(h.group(1)) > 0 else None
        _np, Image = _imports()
        with Image.open(io.BytesIO(data)) as im:
            return im.width / im.height if im.height else None
    except Exception:
        return None


def _looks_like_logos(src, files, sample=12, min_ratio=1.6):
    """Un dossier de logos de systeme contient des images LARGES (mediane largeur/hauteur >= 1,6)."""
    if len(files) < 25:
        return True   # pas assez pour juger ; le recouvrement des noms tranchera
    step = max(1, len(files) // sample)
    ratios = sorted(r for r in (_aspect(src, f) for f in files[::step][:sample]) if r)
    return bool(ratios) and ratios[len(ratios) // 2] >= min_ratio


XML_BUDGET = 4 * 1024 * 1024   # octets de XML lus au plus par theme (les gros ZIP du hub sont lus a distance)
XML_MAX_FILES = 40             # et 40 fichiers au plus : des centaines de petits XML disperses dans un ZIP distant = trop de requetes


XML_MAX_INCLUDED = 200         # en plus : fichiers COMMUNS atteints en suivant les <include> depuis theme.xml


def included_xml_files(src):
    """XML communs a tous les systemes atteints depuis theme.xml par les <include>, vues de la liste des systemes en premier.
    Une variable d'option (${...}) vaut « n'importe quel nom » ; un include qui depend du systeme ou de la langue est ignore
    (des centaines de petits fichiers sans modele de logo : ce sont eux qui remplissaient la limite XML_MAX_FILES)."""
    files = {f.lower(): f for f in src.files() if f.lower().endswith(".xml")}
    todo, seen = [files["theme.xml"]] if "theme.xml" in files else [], []
    while todo and len(seen) < XML_MAX_INCLUDED:
        f = todo.pop(0)
        if f in seen:
            continue
        seen.append(f)
        if src.size(f) > XML_BUDGET:
            continue
        try:
            xml = src.read(f).decode("utf-8", errors="replace")
        except Exception:
            continue
        for inc in re.findall(r"<include\b[^>]*?(?:\bpath=\"([^\"]+)\"[^>]*/?>|>\s*([^<]+?)\s*</include>)", xml, re.I):
            for rel in _resolve_theme_path(inc[0] or inc[1], f):
                if re.search(r"\$\{?(system|language|country|region)", rel, re.I):
                    continue
                rx = re.compile("[^/]+".join(re.escape(x) for x in re.split(r"\$\{[^}]*\}|\$\w+", rel)) + "$", re.I)
                todo += [g for g in files.values() if rx.match(g) and g not in seen]
    return sorted(seen, key=lambda f: (f.lower() != "theme.xml", "system" not in f.lower().rsplit("/", 1)[0]))


def _resolve_theme_path(p, xml_file):
    """Chemins possibles (relatifs a la racine du theme) d'un chemin ecrit dans `xml_file` : depuis la racine (comportement historique), puis,
    comme EmulationStation, depuis le dossier du fichier XML (theme Myst-next-pixel). Un chemin qui remonte au-dessus du theme est ramene a sa racine."""
    p = p.strip()
    rooted = re.match(r"^\$\{root\}/", p)
    rel = p[rooted.end():] if rooted else p
    cands = [rel] if rooted or "/" not in xml_file else [rel, xml_file.rsplit("/", 1)[0] + "/" + rel]
    out = []
    for c in cands:
        c = re.sub(r"^(\.\./)+", "", posixpath.normpath(c))   # « ${root}/../_inc/... » (alekfull) : faute de l'auteur, le fichier est dans le theme
        if c not in out:
            out.append(c)
    return out


def _xml_logo_templates(src):
    """Modeles de chemin des images `name="logo"` contenant $system, dans theme.xml PUIS les autres XML du theme (budget
    XML_BUDGET). Trois syntaxes de variantes sont reconnues : attributs `path.EU` / `path.fr` dans la balise, balises
    separees `<image name="logo" region="eu" path="...">` (ou lang=/language=), chemin en element enfant `<path>`.
    Retourne (modeles de base, {cle de variante: [modeles]}). Attributs `path` dupliques tolere (regex)."""
    xml_files = [f for f in src.files() if f.lower().endswith(".xml")]
    if not xml_files:
        return [], {}
    xml_files.sort(key=lambda f: (f.lower() != "theme.xml", f.count("/") > 0, src.size(f), f))
    xml_files = xml_files[:XML_MAX_FILES]   # theme.xml, puis les XML de la racine (theme-crt.xml...), puis les plus petits
    # vues communes d'abord, dans l'ordre des <include> : le premier choix d'une option est celui que Recalbox affiche par defaut
    shared = included_xml_files(src)
    xml_files = shared + [f for f in xml_files if f not in shared]

    def compile_tpl(p):
        rx = re.escape(p).replace(re.escape("$system"), r"(?P<sid>[^/]+?)")
        try:
            return re.compile("^" + rx + "$", re.I)
        except re.error:
            return None

    has_system = re.compile(r"\$system(?!\w)")
    base, variants, budget = [], {}, XML_BUDGET
    for f in xml_files:
        sz = src.size(f)
        if sz > budget:
            continue
        try:
            xml = src.read(f).decode("utf-8", errors="replace")
        except Exception:
            continue
        budget -= sz
        for m in re.finditer(r"<image\b(?P<attrs>[^>]*?)(?:/>|>(?P<body>.*?)</image>)", xml, flags=re.S | re.I):
            attrs = m.group("attrs")
            if not re.search(r"\bname=\"logo\"", attrs, re.I):
                continue
            pairs = re.findall(r"([\w.]+)=\"([^\"]*)\"", attrs)
            key = next((v.lower() for k, v in pairs if k.lower() in ("region", "lang", "language")), None)
            paths = [(None, v) for k, v in pairs if k == "path"]                       # attribut path (peut etre duplique)
            paths += [(k[5:].lower(), v) for k, v in pairs if k.lower().startswith("path.")]   # path.EU / path.fr
            body = m.group("body") or ""
            paths += [(None, c) for c in re.findall(r"<path>\s*([^<]*?)\s*</path>", body, re.I)]   # plusieurs <path> possibles (alekfull : .svg puis .png)
            # v5 : variantes en ELEMENTS ENFANTS, forme que ecrit le Theme Studio (theme-studio.recalbox.com) : <path.fr>...</path.fr>, <path.EU>...</path.EU>
            # (le suffixe est la langue ou la region ; un « if="..." » eventuel est ignore)
            for cm in re.finditer(r"<path\.(?P<v>\w+)(?:\s[^>]*)?>\s*(?P<p>[^<]*?)\s*</path\.\w+>", body, re.I):
                paths.append((cm.group("v").lower(), cm.group("p")))
            for vkey, p in paths:
                if not has_system.search(p):
                    continue
                k2 = vkey or key
                dest = variants.setdefault(k2, []) if k2 else base
                for rel in _resolve_theme_path(p, f):
                    rx = compile_tpl(rel)
                    if rx and rx not in dest:
                        dest.append(rx)
    return base, variants

def prefer_keys(language, region="us"):
    """Ordre de preference des variantes d'un logo : [langue_PAYS, langue, region] (ex. fr_FR + us -> ['fr_fr', 'fr', 'us']).
    SOURCE = ES de la Recalbox STABLE (gitlab.com/recalbox/recalbox, projects/frontend/es-core/src/themes/ThemeData.cpp) :
    un element de theme est retenu s'il est neutre ou s'il correspond a la LANGUE de `system.language` (code 2 lettres ou
    langue+pays) ou a la REGION `emulationstation.theme.region` (jp / eu, sinon US) -- la region est un reglage a part,
    PAS deduite de la langue, defaut us (recalbox.conf : RecalboxConf.h sThemeRegion = "us"). Confirme sur une Recalbox de
    test (midnight, en_US et fr_FR : `-fr` pour les systemes virtuels, `-us` pour les consoles). L'ordre de priorite quand
    plusieurs variantes correspondent n'est pas lu dans le code (hypothese : langue avant region)."""
    m = re.match(r"^([a-z]{2})_([A-Z]{2})$", language or "")
    if not m:
        return []
    region = (region or "us").lower()
    region = region if region in ("us", "eu", "jp") else "us"
    return [f"{m.group(1)}_{m.group(2)}".lower(), m.group(1), region]

def find_logos(src, known=None, prefer=()):
    """Retourne ({systeme: chemin relatif}, methode). Methode 'modele' (theme.xml) ou 'heuristique' (dossier).
    `prefer` = cles de variantes (langue/region) : le logo de BASE reprend la variante que le theme definit pour elle
    (ES a pris 'megadrive - whlogo-us.svg' pour une Recalbox en en_US)."""
    files = [f for f in src.files() if f.lower().endswith(IMG_EXT)]
    found = {}
    base_tpl, var_tpl = _xml_logo_templates(src)
    for rx in base_tpl:
        for f in files:
            m = rx.match(f)
            if m:
                sid = m.group("sid").lower()
                if sid not in found or (f.lower().endswith(".svg") and not found[sid].lower().endswith(".svg")):
                    found[sid] = f
    found = {k: v for k, v in found.items() if not _NOISE.search(k) and k != "default"}
    # « $system-wheels.png » reconnait aussi « snes-eu-wheels.png » : c'est la variante eu de snes, pas un systeme « snes-eu »
    for sid, f in list(found.items()):
        if any(m and m.group("sid").lower() != sid for rxs in var_tpl.values() for m in (rx.match(f) for rx in rxs)):
            del found[sid]
    if len(found) >= 20:
        chosen = {}   # systeme -> (rang de preference, fichier) ; rang le plus bas = prefere
        for rank, key in enumerate(prefer):
            for rx in var_tpl.get(key, []):
                for f in files:
                    m = rx.match(f)
                    if m:
                        sid = m.group("sid").lower()
                        if sid not in chosen or rank < chosen[sid][0]:
                            chosen[sid] = (rank, f)
        used = 0
        for sid, (_rank, f) in chosen.items():
            if found.get(sid) != f:
                found[sid] = f
                used += 1
        return found, "modele" + (f"+variantes({','.join(prefer)}:{used})" if used else "")
    if not known:
        return found, "modele" if found else "aucune"
    # heuristique : le dossier dont les noms recouvrent le plus les systemes connus ET dont les images ressemblent a des
    # logos (larges ; les vignettes carrees d'un theme ne sont pas des logos)
    best, best_score = {}, 0
    by_dir = {}
    for f in files:
        by_dir.setdefault(f.rsplit("/", 1)[0] if "/" in f else "", []).append(f)
    for d, fl in by_dir.items():
        if not _looks_like_logos(src, fl):
            continue
        cur = {}
        for f in fl:
            stem = os.path.splitext(f.rsplit("/", 1)[-1])[0].lower()
            cands = [stem] + [re.sub(p, "", stem) for p in _STRIP]
            for c in cands:
                if c in known:
                    if c not in cur or (f.lower().endswith(".svg") and not cur[c].lower().endswith(".svg")):
                        cur[c] = f
                    break
        if len(cur) > best_score:
            best, best_score = cur, len(cur)
    # motif "un dossier par systeme" : <systeme>/<nom commun>.svg|png (ex. Mukashi : logo.svg ; Haigenco : system.png).
    # Le nom du systeme est celui du dossier ; on retient le nom de fichier commun couvrant le plus de systemes, a condition
    # que les images soient larges (logos) ; 'logo' est prefere.
    groups = {}
    for f in files:
        if "/" not in f:
            continue
        sid = f.rsplit("/", 2)[-2].lower()
        if sid not in known:
            continue
        stem = os.path.splitext(f.rsplit("/", 1)[-1])[0].lower()
        cur = groups.setdefault(stem, {})
        if sid not in cur or (f.lower().endswith(".svg") and not cur[sid].lower().endswith(".svg")):
            cur[sid] = f
    per_system, per_stem, per_score = {}, "", 0
    for stem, cur in groups.items():
        if len(cur) >= 25 and _looks_like_logos(src, list(cur.values())):
            score = len(cur) + (1000 if stem == "logo" else 0)
            if score > per_score:
                per_system, per_stem, per_score = cur, stem, score
    if len(per_system) >= 25 and len(per_system) > best_score:
        return per_system, f"dossier-par-systeme({per_stem})"
    if best_score >= 25:
        return best, "heuristique"
    return found, "modele" if found else "aucune"


# --------------------------------------------------------------------------- conversion d'un theme
def detect_variants(src, known=None):
    """Variantes proposees par un theme, parmi celles que le toolkit sait choisir : {"lang": ["fr", "es"], "region": ["eu", "jp"]}.
    lang = textes des logos (Favoris, Dernier joue...) qui different de la base en_US/us ; region = logos de consoles (eu/jp) qui different de us."""
    base = find_logos(src, known, prefer_keys("en_US", "us"))[0]
    out = {"lang": [], "region": []}
    for code, lang in (("fr", "fr_FR"), ("es", "es_ES")):
        if find_logos(src, known, prefer_keys(lang, "us"))[0] != base:
            out["lang"].append(code)
    for reg in ("eu", "jp"):
        if find_logos(src, known, prefer_keys("en_US", reg))[0] != base:
            out["region"].append(reg)
    return out

REGION_CODES = ("eu", "jp")          # regions proposees par les themes en plus de la base (us)


def overlay_dirs(src, known=None):
    """Variantes d'un theme sous forme de surcharges : {"l_fr": {systeme: fichier}, "r_eu": {...}} -- SEULEMENT les logos qui different de
    la base (US / anglais). l_<langue> : langues trouvees dans le theme (attributs path.fr / path.fr_FR...), r_<region> : eu / jp.
    La base est celle de prefer_keys("en_US", "us") ; une variante est calculee seule (langue sans region, region sans langue)."""
    base = find_logos(src, known, prefer_keys("en_US", "us"))[0]
    keys = set(_xml_logo_templates(src)[1])
    langs = {}
    for k in keys:
        if k in ("us",) + REGION_CODES:
            continue
        if re.fullmatch(r"[a-z]{2}", k):
            langs.setdefault(k, k.upper())
        elif re.fullmatch(r"[a-z]{2}_[a-z]{2}", k):
            langs.setdefault(k[:2], k[3:].upper())
    out = {}
    for lang, cc in sorted(langs.items()):
        if lang == "en":
            continue
        cur = find_logos(src, known, prefer_keys(f"{lang}_{cc}", "us"))[0]
        diff = {sid: f for sid, f in cur.items() if base.get(sid) != f}
        if diff:
            out[f"l_{lang}"] = diff
    for reg in REGION_CODES:
        cur = find_logos(src, known, prefer_keys("en_US", reg))[0]
        diff = {sid: f for sid, f in cur.items() if base.get(sid) != f}
        if diff:
            out[f"r_{reg}"] = diff
    return out


def write_overlay(src, diff, base_ids, out_dir):
    """Ecrit une surcharge (logos qui different + alias 'auto-X' -> 'X' comme la base) et son _index.bin. Retourne les noms de fichiers .raw565."""
    os.makedirs(out_dir, exist_ok=True)
    written = []
    for sid, rel in sorted(diff.items()):
        data = convert_bytes(src.read(rel), rel.lower().endswith(".svg"), _widen_for(sid), _cut_for(sid), _lighten_for(sid))
        names = [sid]
        if sid.startswith("auto-") and len(sid) > 5 and sid[5:] not in base_ids:
            names.append(sid[5:])
        for n in names:
            with open(os.path.join(out_dir, n + ".raw565"), "wb") as f:
                f.write(data)
            written.append(n + ".raw565")
    write_index(out_dir)
    return sorted(written)


# v16 : avancement d'une conversion de theme. _PROG = {"cb": fonction(fraction 0..1, libelle) ou None, "lo"/"hi": tranche de la phase en cours, "max": derniere fraction annoncee (monotone)}.
_PROG = {"cb": None, "lo": 0.0, "hi": 1.0, "label": "", "max": 0.0}
_PROG_LOCK = threading.Lock()


def _prog_phase(lo, hi, label=""):
    """Ouvre une phase : les avancements suivants sont ramenes a [lo, hi]."""
    _PROG.update(lo=lo, hi=hi, label=label)
    _prog_emit(0.0)


def _prog_emit(frac):
    cb = _PROG["cb"]
    if cb is None:
        return
    with _PROG_LOCK:
        f = _PROG["lo"] + (_PROG["hi"] - _PROG["lo"]) * max(0.0, min(1.0, frac))
        f = max(f, _PROG["max"])        # jamais de recul
        _PROG["max"] = f
    try:
        cb(f, _PROG["label"])
    except Exception:
        pass


def _convert_many(jobs, workers=None):
    """[(octets, est_svg), ...] -> [raw565 ou Exception, ...] dans le meme ordre ; fils d'execution (v4 : la reduction pixel-art est plus lourde que l'ancienne moyenne)."""
    from concurrent.futures import ThreadPoolExecutor
    total = max(1, len(jobs))
    done = [0]

    def one(j):
        try:
            r = convert_bytes(j[0], j[1], j[2] if len(j) > 2 else 0.0, j[3] if len(j) > 3 else None, j[4] if len(j) > 4 else None)
        except Exception as e:
            r = e
        done[0] += 1
        _prog_emit(done[0] / total)
        return r
    n = workers or max(1, min(6, (os.cpu_count() or 2) - 1))
    if n <= 1 or len(jobs) < 4:
        return [one(j) for j in jobs]
    with ThreadPoolExecutor(max_workers=n) as ex:
        return list(ex.map(one, jobs))


def convert_theme(src, out_dir, known=None, log=print, hub_info=None, source_label="dir", prefer=(), variants=True, embedded=False, progress=None):
    """Convertit les logos de `src` dans out_dir. Retourne le dict _source.json ecrit.
    embedded=True (themes SYSTEME de Recalbox) : ajoute les logos EMBARQUES de la Recalbox (${system.logo}) -- voir EMBEDDED_LOGOS.
    variants=True (defaut) : en plus de la base US / anglais, ecrit les surcharges l_<langue>/ et r_<region>/ (voir overlay_dirs) -- ignore si `prefer` est donne."""
    # v4 : en mode variantes (aucune preference imposee), la BASE est la variante US / anglais -- pas le chemin neutre du theme (qui peut etre la version japonaise)
    _PROG.update(cb=progress, lo=0.0, hi=1.0, label="", max=0.0)      # progress(fraction 0..1, libelle de phase)
    try:
        return _convert_theme(src, out_dir, known, log, hub_info, source_label, prefer, variants, embedded)
    finally:
        _PROG["cb"] = None


def _convert_theme(src, out_dir, known, log, hub_info, source_label, prefer, variants, embedded):
    base_prefer = tuple(prefer) if prefer else (prefer_keys("en_US", "us") if variants else ())
    _prog_phase(0.0, 0.10, "lecture")
    logos, method = find_logos(src, known, base_prefer)
    if not logos:
        raise RuntimeError("aucun logo de systeme detecte dans ce theme")
    os.makedirs(out_dir, exist_ok=True)
    made, errors = {}, []
    items = sorted(logos.items())
    raws = {}
    for k, (sid, rel) in enumerate(items):      # lecture sequentielle (la source peut etre un ZIP distant lu par morceaux)
        try:
            raws[sid] = src.read(rel)
        except Exception as e:
            errors.append((sid, str(e)[:80]))
        if k % 8 == 0:
            _prog_emit((k + 1) / max(1, len(items)))
    _prog_phase(0.10, 0.45, "conversion")
    for sid, res in zip([s for s, _ in items if s in raws], _convert_many([(raws[s], logos[s].lower().endswith(".svg"), _widen_for(s), _cut_for(s), _lighten_for(s)) for s, _ in items if s in raws])):
        if not isinstance(res, Exception) and not any(res):
            res = ValueError("logo entierement noir : non livre, le DMD garde son logo par defaut")
        if isinstance(res, Exception):      # un logo defectueux ne bloque pas le theme
            errors.append((sid, str(res)[:80]))
            continue
        with open(os.path.join(out_dir, sid + ".raw565"), "wb") as f:
            f.write(res)
        made[sid] = logos[sid]
    # alias : 'auto-X' (systemes virtuels nommes par le theme) -> 'X' (SystemId envoye par ES), sans ecraser un vrai 'X'
    alias = []
    for sid in list(made):
        if sid.startswith("auto-") and len(sid) > 5 and sid[5:] not in made:
            a = sid[5:]
            with open(os.path.join(out_dir, sid + ".raw565"), "rb") as f, open(os.path.join(out_dir, a + ".raw565"), "wb") as g:
                g.write(f.read())
            alias.append(a)
    n_idx = write_index(out_dir)
    overlays = {}
    if os.path.isdir(out_dir):
        for d in os.listdir(out_dir):      # anciennes surcharges : retirees (une reconversion remplace tout)
            if re.fullmatch(r"[lr]_[a-z]{2}", d) and os.path.isdir(os.path.join(out_dir, d)):
                shutil.rmtree(os.path.join(out_dir, d), ignore_errors=True)
    if variants and not prefer:
        try:
            _prog_phase(0.45, 0.60 if embedded else 0.95, "variantes")
            ov = overlay_dirs(src, known)
            for q, (code, diff) in enumerate(ov.items()):
                overlays[code] = write_overlay(src, diff, set(logos), os.path.join(out_dir, code))
                _prog_emit((q + 1) / max(1, len(ov)))
        except Exception as e:
            log(f"variantes de langue/region non ecrites : {type(e).__name__}: {e}")
    emb_info = None
    if embedded:       # v7 : theme systeme Recalbox -> ajoute les logos embarques (voir EMBEDDED_LOGOS)
        try:
            _prog_phase(0.60, 0.97, "logos embarques")
            emb_info = apply_embedded_logos(out_dir, log=log)
            n_idx = write_index(out_dir)
            errors += emb_info["errors"]
            log(f"logos embarques Recalbox {emb_info['ref']} : {emb_info['base']} en base, variantes de langue : {emb_info['lang'] or 'aucune'}")
        except Exception as e:
            log(f"logos embarques Recalbox non ajoutes : {type(e).__name__}: {e}")
    _prog_phase(0.97, 1.0, "finalisation")
    sig = logo_signature(logos, src)
    info = {
        "pipeline": PIPELINE_VERSION,
        "source": source_label,
        "method": method,
        "prefer": list(prefer),
        "logo_count": len(made),
        "alias_count": len(alias),
        "index_count": n_idx,
        "errors": errors[:20],
        "overlays": {k: len(v) for k, v in overlays.items()},
        "signature": sig,
        "converted": time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    try:   # v2 : variantes langue/region proposees par le theme (colonne "Variantes" de la fenetre du toolkit)
        info["variants"] = detect_variants(src, known)
    except Exception:
        pass
    if emb_info:
        info["embedded"] = {"ref": emb_info["ref"], "base": emb_info["base"], "lang": emb_info["lang"]}
        info["overlays"].update({f"l_{k}": v for k, v in emb_info["lang"].items()})
        for k in emb_info.get("region", {}):        # v16 : le nombre de logos d'une region = ce que contient reellement le dossier (theme + embarques)
            rd = os.path.join(out_dir, f"r_{k}")
            info["overlays"][f"r_{k}"] = len([f for f in os.listdir(rd) if f.endswith(".raw565")]) if os.path.isdir(rd) else 0
        v = info.setdefault("variants", {"lang": [], "region": []})
        v["lang"] = sorted(set(v.get("lang", [])) | set(emb_info["lang"]))
    if hub_info:
        info.update(hub_info)
    with open(os.path.join(out_dir, "_source.json"), "w", encoding="utf-8") as f:
        json.dump(info, f, indent=2, ensure_ascii=False)
    log(f"{len(made)} logos ({method}) + {len(alias)} alias, index {n_idx}, {len(errors)} echec(s)"
        + ("" if not overlays else " ; variantes : " + ", ".join(f"{k}={len(v)}" for k, v in sorted(overlays.items()))))
    return info


def write_index(out_dir):
    stems = [os.path.splitext(n)[0] for n in os.listdir(out_dir) if n.lower().endswith(".raw565")]
    hashes = sorted({fnv1a32(s) for s in stems})
    with open(os.path.join(out_dir, "_index.bin"), "wb") as f:
        f.write(b"".join(struct.pack("<I", h) for h in hashes))
    return len(hashes)


# --------------------------------------------------------------------------- logos EMBARQUES dans Recalbox (${system.logo})
# v7 -- les themes systeme de Recalbox (recalbox-next, recalbox-240p) declarent path="${system.logo}" EN PREMIER : la Recalbox affiche alors le logo EMBARQUE dans son
# systeme (/recalbox/system/resources/logos : 279 SVG, variantes de langue = 7 « -fr », aucune « -es »), et ne se rabat sur le PNG du theme que s'il n'existe pas.
# Ces logos ne sont pas dans l'archive du theme : sans eux le DMD retombait sur l'image par defaut traduite (« Multijoueur » sur le DMD, « Multiplayer » sur l'ecran).
# Source = depot GitLab Recalbox, version STABLE (10.1.1 ; identique a master au 07/10/2026). Accord de Recalbox pour cet usage (logos reduits a 128x32).
EMBEDDED_LOGOS = {"project": "recalbox%2Frecalbox", "path": "board/recalbox/fsoverlay/recalbox/system/resources/logos", "ref": "11.0-patron-1"}
EMBEDDED_LANGS = ("fr", "es", "de", "it", "pt")      # suffixes « -xx » reconnus comme variantes de langue


def embedded_logos_download(cache_dir=None, log=print):
    """Archive GitLab du dossier des logos embarques (cache embedded_logos__<ref>.zip, ~9 Mo). Retourne le chemin local."""
    s = EMBEDDED_LOGOS
    cache_dir = cache_dir or default_cache_dir()
    os.makedirs(cache_dir, exist_ok=True)
    dst = os.path.join(cache_dir, f"embedded_logos__{s['ref']}.zip")
    if os.path.exists(dst) and os.path.getsize(dst) > 1 << 20:
        return dst
    url = f"https://gitlab.com/api/v4/projects/{s['project']}/repository/archive.zip?path={urllib.request.quote(s['path'], safe='')}&sha={s['ref']}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    tmp = dst + ".part"
    with urllib.request.urlopen(req, timeout=120) as r, open(tmp, "wb") as f:
        shutil.copyfileobj(r, f)
    os.replace(tmp, dst)
    log(f"logos embarques Recalbox {s['ref']} telecharges ({os.path.getsize(dst) / 1e6:.0f} Mo)")
    return dst


def load_embedded_logos(cache_dir=None, log=print):
    """-> (base {id: octets SVG}, variantes {langue: {id: octets SVG}}) depuis l'archive des logos embarques."""
    base, var = {}, {}
    local = os.environ.get("RBDMD_EMBEDDED_LOGOS_DIR")      # copie lue sur une Recalbox ALPHA (tools/theme_package/check_recalbox_system_theme.py) : plus recente que l'archive publique
    if local and os.path.isdir(local):
        for f in sorted(os.listdir(local)):
            name, ext = os.path.splitext(f)
            if ext.lower() != ".svg":
                continue
            mm = re.fullmatch(r"(.+)-(" + "|".join(EMBEDDED_LANGS) + ")", name, re.I)
            data = open(os.path.join(local, f), "rb").read()
            if mm:
                var.setdefault(mm.group(2).lower(), {})[mm.group(1)] = data
            else:
                base[name] = data
        log(f"logos embarques lus depuis {local} : {len(base)} en base")
        return base, var
    with zipfile.ZipFile(embedded_logos_download(cache_dir, log)) as z:
        for n in z.namelist():
            m = re.search(r"/logos/([^/]+)\.svg$", n, re.I)
            if not m:
                continue
            name = m.group(1)
            mm = re.fullmatch(r"(.+)-(" + "|".join(EMBEDDED_LANGS) + ")", name, re.I)
            if mm:
                var.setdefault(mm.group(2).lower(), {})[mm.group(1)] = z.read(n)
            else:
                base[name] = z.read(n)
    return base, var


EMBEDDED_CUT = {"lastplayed": (70.0, 110.0, True)}    # logos 3D embarques dont l'extrusion fonce fondait les lettres (lastplayed, base ET -fr) : meme traitement que l'image par defaut validee le 07/10 ; ne vaut QUE pour les logos embarques (pas pour le « lastplayed » d'un autre theme)


def _write_logo_set(out_dir, items, cuts=None, lighten_for=None):
    """Convertit {id: octets SVG} en <id>.raw565 dans out_dir (fils d'execution) ; retourne (nombre ecrit, erreurs).
    lighten_for(id) = fonction d'eclaircissement du logo (None = _lighten_dark d'origine)."""
    os.makedirs(out_dir, exist_ok=True)
    ids = sorted(items)
    res = _convert_many([(items[i], True, _widen_for(i), (cuts or {}).get(i) or _cut_for(i), lighten_for(i) if lighten_for else None) for i in ids])
    n, errs = 0, []
    for i, r in zip(ids, res):
        if isinstance(r, Exception):
            errs.append((i, str(r)[:80]))
            continue
        with open(os.path.join(out_dir, i + ".raw565"), "wb") as f:
            f.write(r)
        n += 1
    return n, errs


EXTRA_EMBEDDED_DIR = os.path.join(getattr(sys, "_MEIPASS", None) or os.path.dirname(os.path.abspath(__file__)), "extra_embedded_logos")   # exe PyInstaller : dossier embarque (datas du .spec)


def load_extra_embedded():
    """v20 : logos presents dans /recalbox/system/resources/logos d'une Recalbox 11.0-patron-1.1 mais ABSENTS de l'archive 11.0-patron-1 (recalboxtv.png, online.png, wheel*.svg) ;
    dossier extra_embedded_logos/ a cote de ce module (outil du mainteneur : absent de l'exe, ignore sans erreur). -> (svg_base, svg_variantes, png_base)."""
    base, var, png = {}, {}, {}
    src = os.environ.get("RBDMD_EMBEDDED_LOGOS_DIR")      # dossier lu sur la Recalbox : contient deja tout (svg + png) -> remplace le dossier « extra »
    src = src if (src and os.path.isdir(src)) else EXTRA_EMBEDDED_DIR
    if os.path.isdir(src):
        for f in sorted(os.listdir(src)):
            name, ext = os.path.splitext(f)
            data = open(os.path.join(src, f), "rb").read()
            if ext.lower() == ".png":
                png[name] = data
            elif ext.lower() == ".svg":
                mm = re.fullmatch(r"(.+)-(" + "|".join(EMBEDDED_LANGS) + ")", name, re.I)
                if mm:
                    var.setdefault(mm.group(2).lower(), {})[mm.group(1)] = data
                else:
                    base[name] = data
    return base, var, png


def apply_embedded_logos(out_dir, cache_dir=None, log=print):
    """Ajoute au theme converti (out_dir) les logos embarques : base (ils PRIMENT sur le PNG du theme, comme sur la Recalbox) et surcharges l_<langue>/.
    Retourne {"ref", "base", "lang": {langue: nombre}, "errors"}."""
    base, var = load_embedded_logos(cache_dir, log)
    xb, xv, xp = load_extra_embedded()
    for k, v in xb.items():
        base.setdefault(k, v)
    for lg, items in xv.items():
        for k, v in items.items():
            var.setdefault(lg, {}).setdefault(k, v)
    n, errs = _write_logo_set(out_dir, base, EMBEDDED_CUT, _embedded_lighten)
    for pid, pdata in xp.items():       # logos PNG (recalboxtv, online)
        if pid in base:
            continue
        try:
            raw = convert_bytes(pdata, False, _widen_for(pid), EMBEDDED_CUT.get(pid) or _cut_for(pid), _embedded_lighten(pid))
            with open(os.path.join(out_dir, pid + ".raw565"), "wb") as f:
                f.write(raw)
            n += 1
        except Exception as e:
            errs.append((pid, str(e)[:80]))
    write_index(out_dir)
    langs = {}
    for lang, items in sorted(var.items()):
        ldir = os.path.join(out_dir, f"l_{lang}")
        k, e = _write_logo_set(ldir, items, EMBEDDED_CUT, _embedded_lighten)
        write_index(ldir)
        langs[lang] = k
        errs += e
    # v16 : variantes de REGION embarquees (<id>-eu / -jp / -us, ex. o2em-eu = « Philips Videopac G7000 ») -> surcharges r_<region>/<id> : l'identifiant ENVOYE PAR ES est <id> (o2em) ;
    # la surcharge du theme est parfois ecrite sous un autre nom (odyssey2) que le DMD ne demande jamais.
    regions = {}
    for rid in sorted(base):
        mm = re.fullmatch(r"(.+)-(eu|jp|us)", rid, re.I)
        if mm and mm.group(1) in base:
            regions.setdefault(mm.group(2).lower(), {})[mm.group(1)] = base[rid]
    for reg, items in sorted(regions.items()):
        rdir = os.path.join(out_dir, f"r_{reg}")
        k, e = _write_logo_set(rdir, items, EMBEDDED_CUT, _embedded_lighten)
        write_index(rdir)
        regions[reg] = k
        errs += e
    return {"ref": EMBEDDED_LOGOS["ref"], "base": n, "lang": langs, "region": regions, "errors": errs[:20]}


def logo_signature(logos, src):
    """Empreinte du contenu des logos (noms + contenu) : detecte une mise a jour du theme sans reconvertir."""
    h = hashlib.sha1()
    for sid, rel in sorted(logos.items()):
        h.update(sid.encode())
        try:
            h.update(hashlib.sha1(src.read(rel)).digest())
        except Exception:
            pass
    return h.hexdigest()


# --------------------------------------------------------------------------- theme-hub
def _http_get(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def _hub_json(rel, log=print):
    """JSON du hub : miroir media.recalbox.com d'abord, GitLab (fige) en repli."""
    last = None
    for base in (HUB_BASE, HUB_ZIP_MIRROR):
        try:
            return json.loads(_http_get(f"{base}/{rel}").decode("utf-8-sig"))
        except Exception as e:
            last = e
            log(f"hub {base.split('/')[2]} : {rel} injoignable ({str(e)[:60]})")
    raise last


def hub_catalog(log=print):
    """[{folder, active, name, version, zips:[...], error?}] depuis list.json + descriptor.json de chaque theme."""
    out = []
    lst = _hub_json("list.json", log)
    for t in lst.get("themes", []):
        row = {"folder": t.get("folder", ""), "active": bool(t.get("active", True))}
        try:
            d = _hub_json(f"{row['folder']}/descriptor.json", log)
            row.update(name=d.get("name", row["folder"]), version=d.get("version"),
                       zips=[f.get("file") for f in d.get("files", []) if f.get("file")])
        except Exception as e:
            row["error"] = str(e)[:80]
        out.append(row)
    out.extend(system_catalog(log))
    return out


def _gitlab_head(project):
    """(date, id) du dernier commit de la branche principale, via branches/master : ce point d'acces n'est PAS derriere le defi anti-robot Cloudflare qui bloque
    repository/commits depuis le 10/10/2026 (HTTP 403 « Just a moment... »), alors que l'archive zip, le projet, les branches et l'arbre repondent."""
    for br in ("master", "main"):
        try:
            d = json.loads(_http_get(f"https://gitlab.com/api/v4/projects/{project}/repository/branches/{br}").decode("utf-8"))
            c = d["commit"]
            return str(c.get("committed_date") or c.get("created_at"))[:10], c["id"]
        except Exception:
            continue
    raise RuntimeError("branches/master et branches/main injoignables")


def system_catalog(log=print):
    """Themes fournis avec Recalbox, presentes comme des lignes du hub : {folder, active, name, version, zips, system, license, ref}.
    version = date + debut du dernier commit touchant le dossier du theme (change quand le theme change).
    v17 : si repository/commits est refuse (defi Cloudflare), repli 1) sur le dernier commit de la BRANCHE (meme valeur tant que le theme est le dernier a avoir change ; sinon une
    simple re-telechargement) puis 2) sur la copie deja en cache."""
    out = []
    for folder, s in SYSTEM_THEMES.items():
        try:
            c = json.loads(_http_get(f"https://gitlab.com/api/v4/projects/{s['project']}/repository/commits?path={s['path']}&per_page=1").decode("utf-8"))[0]
            out.append({"folder": folder, "active": True, "name": s["name"], "version": f"{str(c['committed_date'])[:10]}-{c['id'][:7]}",
                        "zips": [f"{folder}.zip"], "system": True, "license": s["license"], "ref": c["id"]})
            continue
        except Exception as e:
            err = e
        try:
            date, cid = _gitlab_head(s["project"])
            out.append({"folder": folder, "active": True, "name": s["name"], "version": f"{date}-{cid[:7]}",
                        "zips": [f"{folder}.zip"], "system": True, "license": s["license"], "ref": cid})
            log(f"theme systeme {folder} : liste des commits refusee ({str(err)[:40]}), version lue sur la branche principale")
            continue
        except Exception:
            pass
        # dernier recours : copie DEJA TELECHARGEE (cache)
        import glob as _glob
        cached = sorted(_glob.glob(os.path.join(default_cache_dir(), f"{folder}__*.zip")), key=os.path.getmtime)
        if cached and os.path.getsize(cached[-1]) > 1 << 20:
            ver = os.path.basename(cached[-1])[len(folder) + 2:-4]
            out.append({"folder": folder, "active": True, "name": s["name"], "version": ver, "zips": [f"{folder}.zip"], "system": True,
                        "license": s["license"], "ref": ver.rsplit("-", 1)[-1]})
            log(f"theme systeme {folder} : GitLab injoignable ({str(err)[:50]}), copie en cache utilisee (v{ver})")
        else:
            log(f"theme systeme {folder} injoignable : {str(err)[:80]}")
    return out


def system_download(h, cache_dir, log=print):
    """Archive GitLab du dossier d'un theme systeme (cache <dossier>__<version>.zip). Retourne le chemin local."""
    s = SYSTEM_THEMES[h["folder"]]
    os.makedirs(cache_dir, exist_ok=True)
    dst = os.path.join(cache_dir, f"{h['folder']}__{h['version']}.zip")
    if os.path.exists(dst) and os.path.getsize(dst) > 1 << 20:
        log("theme systeme deja en cache")
        return dst
    url = f"https://gitlab.com/api/v4/projects/{s['project']}/repository/archive.zip?path={s['path']}&sha={h['ref']}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    tmp = dst + ".part"
    got = 0
    with urllib.request.urlopen(req, timeout=120) as r, open(tmp, "wb") as f:
        while True:
            chunk = r.read(1 << 20)
            if not chunk:
                break
            f.write(chunk)
            got += len(chunk)
    os.replace(tmp, dst)
    log(f"theme systeme telecharge ({got / 1e6:.0f} Mo)")
    return dst


def open_hub_source(h, cache_dir=None, log=print):
    """Source de conversion d'une ligne du catalogue : (ZipSource, RangeFile|None). Theme du hub = ZIP distant lu par morceaux ;
    theme systeme = archive GitLab complete du dossier du theme (pas de lecture partielle possible)."""
    if h.get("system"):
        return ZipSource(system_download(h, cache_dir or default_cache_dir(), log)), None
    rf = RangeFile(hub_zip_urls(h["folder"], h["zips"][0]))
    return ZipSource(rf), rf


def hub_zip_urls(folder, zipname):
    """Adresses du ZIP d'un theme du hub : GitLab d'abord, miroir media.recalbox.com en secours."""
    q = urllib.request.quote(zipname)
    return [f"{HUB_BASE}/{folder}/{q}", f"{HUB_ZIP_MIRROR}/{folder}/{q}"]


def hub_download(folder, zipname, cache_dir, log=print):
    """Telecharge le ZIP du hub (cache, reprise non geree). Retourne le chemin local."""
    os.makedirs(cache_dir, exist_ok=True)
    dst = os.path.join(cache_dir, f"{folder}__{zipname}")
    url = f"{HUB_BASE}/{folder}/{urllib.request.quote(zipname)}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=60) as r:
        total = int(r.headers.get("Content-Length") or 0)
        if os.path.exists(dst) and total and os.path.getsize(dst) == total:
            log(f"ZIP deja en cache ({total/1e6:.0f} Mo)")
            return dst
        tmp = dst + ".part"
        got, last = 0, 0
        with open(tmp, "wb") as f:
            while True:
                chunk = r.read(1 << 20)
                if not chunk:
                    break
                f.write(chunk)
                got += len(chunk)
                if got - last >= 20 << 20:
                    last = got
                    log(f"  telecharge {got/1e6:.0f}/{total/1e6:.0f} Mo")
    os.replace(tmp, dst)
    return dst


def default_cache_dir():
    base = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
    return os.path.join(base, "RecalBoxDMD", "theme_cache")


def _read_source_json(out_root, folder):
    p = os.path.join(out_root, theme_dir_name(folder), "_source.json")
    try:
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def read_rb_setting(rb_themes, key, default):
    """Reglage de recalbox.conf lu a cote du dossier des themes (<share>/system/recalbox.conf) ; `default` si absent."""
    try:
        conf = os.path.join(os.path.dirname(os.path.normpath(rb_themes)), "system", "recalbox.conf")
        with open(conf, encoding="utf-8", errors="replace") as f:
            for line in f:
                line = line.strip()
                if line.startswith(key + "="):
                    return line.split("=", 1)[1].strip() or default
    except Exception:
        pass
    return default


def read_rb_language(rb_themes):
    """system.language de la Recalbox (ex. en_US) ; en_US par defaut."""
    return read_rb_setting(rb_themes, "system.language", "en_US")


def read_rb_region(rb_themes):
    """emulationstation.theme.region de la Recalbox (us / eu / jp) ; us par defaut (valeur par defaut d ES)."""
    return read_rb_setting(rb_themes, "emulationstation.theme.region", "us")


def theme_xml_version(theme_dir):
    """Version declaree par <theme ... version="x.y"> dans theme.xml (None si illisible)."""
    try:
        with open(os.path.join(theme_dir, "theme.xml"), encoding="utf-8", errors="replace") as f:
            m = re.search(r'<theme\b[^>]*\bversion="([^"]+)"', f.read(4096))
        return m.group(1).strip() if m else None
    except OSError:
        return None


def hub_latest_versions(log=print):
    """{dossier: derniere version publiee} des themes du hub PUBLIC (list.json + descriptor.json ; themes patron et themes systeme exclus). {} si le hub est injoignable.
    Sert a signaler un theme installe sur la Recalbox plus ancien que la derniere version publiee (voir rb_outdated)."""
    try:
        lst = _hub_json("list.json", log)
    except Exception:
        return {}
    folders = [t.get("folder", "") for t in lst.get("themes", []) if t.get("active", True) and t.get("folder")]

    def _one(f):
        try:
            return f, _hub_json(f"{f}/descriptor.json", lambda *a: None).get("version")
        except Exception:
            return f, None

    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=4) as ex:
        return {f: v for f, v in ex.map(_one, folders) if v is not None}


def rb_installed_from(rb_themes, name):
    """URL de telechargement (.installedFrom, ecrite par le gestionnaire de themes de la Recalbox) du theme installe ; None pour une copie manuelle."""
    try:
        with open(os.path.join(rb_themes, name, ".installedFrom"), encoding="utf-8", errors="replace") as f:
            return f.read().strip() or None
    except OSError:
        return None


def rb_outdated(rb_themes, names, latest):
    """LECTURE SEULE : {theme: (version installee, derniere version publiee)} pour les themes INSTALLES sur la Recalbox dont la derniere version publiee est PLUS RECENTE.
    latest = {dossier: version} (hub public, + themes patron fournis par l'appelant). Un theme sans version connue d'un cote ou de l'autre n'est pas signale."""
    out = {}
    for n in names:
        lat = latest.get(n)
        inst = theme_xml_version(os.path.join(rb_themes, n))
        if lat is not None and inst and version_newer(lat, inst):
            out[n] = (inst, lat)
    return out


def same_version(a, b):
    """Meme version de theme (insensible a un « v » initial et a un « 1.50 » / « 1.5 »)."""
    def norm(x):
        s = str(x if x is not None else "").strip().lstrip("vV")
        try:
            return str(float(s))
        except ValueError:
            return s
    return bool(str(a or "").strip()) and norm(a) == norm(b)


def _has_converted_logos(out_root, folder):
    """True si le dossier du theme contient des logos .raw565 (meme sans _source.json : copie manuelle)."""
    try:
        return any(n.endswith(".raw565") for n in os.listdir(os.path.join(out_root, theme_dir_name(folder))))
    except OSError:
        return False


def check_status(out_root, rb_themes=None, use_hub=True, known=None, log=print, prefer=(), progress=None, latest_extra=None, package=None):
    """Etat de chaque theme : NOUVEAU (jamais converti), MAJ (version du hub / logos du theme installe / rendu), A JOUR.
    progress(fait, total, nom_du_theme) : appele (depuis un fil d'execution) a chaque theme de la Recalbox analyse (lecture reseau lente : affichage de l'avancement).
    package = manifeste du paquet GitHub (facultatif) : un theme installe a la MEME version que le paquet (meme pipeline, theme non ignore) et jamais converti ici depuis la Recalbox / le hub n'a pas
    besoin de l'analyse de ses logos (c'est le paquet qui sera utilise) : seule sa version (theme.xml) est lue -> verification en quelques secondes au lieu d'une minute.
    latest_extra = {dossier: derniere version} de themes absents du hub public (themes PATRON, interroges PAR la Recalbox : voir RecalBoxDMD_tool.rb_patron_latest_versions).
    Un theme installe dont la derniere version publiee est plus recente que la copie de la Recalbox est signale « a mettre a jour sur la Recalbox » (le Mode 12 ne met pas
    a jour le theme lui-meme : c'est le gestionnaire de themes de la Recalbox)."""
    rows = []
    hub = []
    if use_hub:
        try:
            hub = hub_catalog(log)
        except Exception as e:
            log(f"theme-hub injoignable : {e}")
    seen = set()
    for h in hub:
        if not h.get("active", True):
            continue
        seen.add(h["folder"])
        local = _read_source_json(out_root, h["folder"])
        st, why = "NOUVEAU", "jamais converti"
        if local:
            if local.get("pipeline", 0) < PIPELINE_VERSION:
                st, why = "MAJ", f"rendu v{local.get('pipeline')} -> v{PIPELINE_VERSION}"
            elif local.get("source") in ("hub", "package") and local.get("hub_version") is not None and version_newer(h.get("version"), local.get("hub_version")):
                st, why = "MAJ", f"hub {local.get('hub_version')} -> {h.get('version')}"
            else:
                if local.get("source") == "hub" and prefer and local.get("prefer") and list(local["prefer"]) != list(prefer):
                    st, why = "MAJ", f"langue/region des logos {local.get('prefer')} -> {list(prefer)}"
                else:
                    st, why = "A JOUR", f"converti {local.get('converted')} (source {local.get('source')})"
        if not local and _has_converted_logos(out_root, h["folder"]):
            st, why = "MAJ", "version inconnue (copie manuelle)"
        rows.append((h["folder"], st, why, h.get("version"), "hub"))
    # themes installes sur la Recalbox (copie utilisee par ES) : comparaison de l'empreinte des logos
    if rb_themes and os.path.isdir(rb_themes):
        names = [n for n in sorted(os.listdir(rb_themes))
                 if os.path.isdir(os.path.join(rb_themes, n)) and os.path.exists(os.path.join(rb_themes, n, "theme.xml"))]

        def _scan(name):
            """Analyse d'un theme installe (parcours + lecture des logos sur le partage reseau) : (logos, empreinte, erreur)."""
            try:
                src = DirSource(os.path.join(rb_themes, name))
                # meme base que convert_theme (variantes : BASE = US / anglais) -- sinon un theme a variantes (Midnight) differait de sa propre conversion
                # et restait « logos modifies sur la Recalbox » a chaque verification (constate au test du 06/10)
                logos, _m = find_logos(src, known, tuple(prefer) if prefer else prefer_keys("en_US", "us"))
                return logos, (logo_signature(logos, src) if logos else None), None, theme_xml_version(os.path.join(rb_themes, name))
            except Exception as e:
                return None, None, e, None

        # v5 : themes analyses en parallele (l'attente est reseau : ~38 s en sequence pour 11 themes, dont ~17 s pour un seul)
        from concurrent.futures import ThreadPoolExecutor, as_completed
        pkg_themes = (package or {}).get("themes", {})
        try:
            pkg_pipe = int((package or {}).get("pipeline") or 0)
        except (TypeError, ValueError):
            pkg_pipe = 0
        pkg_skipped = set(((package or {}).get("skipped") or {}).keys())

        def _fast(name):
            """Version installee (theme.xml) si le paquet GitHub est EQUIVALENT et que l'analyse des logos est inutile, sinon None."""
            if not package or pkg_pipe < PIPELINE_VERSION:
                return None
            d = theme_dir_name(name)
            entry = pkg_themes.get(d)
            if not entry or d in pkg_skipped:
                return None
            local = _read_source_json(out_root, name)
            if local and local.get("source") != "package":       # converti depuis la Recalbox / le hub : sa signature doit etre comparee a la copie installee
                return None
            ver = theme_xml_version(os.path.join(rb_themes, name))
            return ver if (ver and same_version(entry.get("version"), ver)) else None

        scanned, done = {}, 0
        for n in names:
            v = _fast(n)
            if v is not None:
                scanned[n] = (True, None, None, v)       # (logos non analyses, pas de signature, pas d'erreur, version installee)
                done += 1
                if progress:
                    try:
                        progress(done, len(names), n)
                    except Exception:
                        pass
        with ThreadPoolExecutor(max_workers=4) as ex:
            futs = {ex.submit(_scan, n): n for n in names if n not in scanned}
            for fu in as_completed(futs):
                scanned[futs[fu]] = fu.result()
                done += 1
                if progress:
                    try:
                        progress(done, len(names), futs[fu])
                    except Exception:
                        pass
        latest = {h["folder"]: h.get("version") for h in hub if h.get("active", True) and not h.get("system") and h.get("version") is not None} if use_hub else {}
        latest.update(latest_extra or {})
        outdated = rb_outdated(rb_themes, names, latest)
        for name in names:
            local = _read_source_json(out_root, name)
            logos, sig, err, rbver = scanned[name]
            if err is not None:
                rows.append((name, "ERREUR", str(err)[:60], None, "rb"))
                continue
            if not logos:
                rows.append((name, "SANS LOGOS", "aucun logo de systeme detecte", None, "rb"))
            elif not local and _has_converted_logos(out_root, name):
                rows.append((name, "MAJ", "version inconnue (copie manuelle)", rbver, "rb"))
            elif not local:
                rows.append((name, "NOUVEAU", "installe sur la Recalbox, jamais converti", rbver, "rb"))
            elif local.get("pipeline", 0) < PIPELINE_VERSION:
                rows.append((name, "MAJ", f"rendu v{local.get('pipeline')} -> v{PIPELINE_VERSION}", rbver, "rb"))
            elif local.get("source") == "package":
                # v18 : la Recalbox est la REFERENCE (le hub / le paquet GitHub peuvent etre en retard : ex. Dashboard-X 1.4 publie, 1.5 installee) ;
                # v16 : le paquet est construit DEPUIS les copies de la Recalbox : une copie du paquet de MEME VERSION que le theme installe est equivalente (sans empreinte,
                # on ne peut pas voir une retouche manuelle des logos de la Recalbox sans changement de version : cas accepte)
                if same_version(local.get("hub_version"), rbver):
                    rows.append((name, "A JOUR", f"installé depuis le paquet GitHub (v{rbver}, identique à la Recalbox)", rbver, "rb"))
                else:
                    rows.append((name, "MAJ", "installé depuis le paquet GitHub : la Recalbox est la référence", rbver, "rb"))
            elif list(local.get("prefer", [])) != list(prefer):
                rows.append((name, "MAJ", f"langue/region des logos {local.get('prefer')} -> {list(prefer)}", rbver, "rb"))
            elif local.get("signature") != sig and local.get("source") == "rb":
                rows.append((name, "MAJ", "logos modifies sur la Recalbox depuis la conversion", rbver, "rb"))
            elif local.get("source") == "hub" and local.get("signature") != sig:
                rows.append((name, "MAJ", "converti depuis le hub : la Recalbox a d'autres logos (la Recalbox est la référence)", rbver, "rb"))
            else:
                rows.append((name, "A JOUR", f"converti {local.get('converted')} (source {local.get('source')})", rbver, "rb"))
        for i, r in enumerate(rows):       # theme installe PLUS ANCIEN que la derniere version publiee : a mettre a jour d'abord sur la Recalbox
            if r[4] == "rb" and r[0] in outdated and r[1] in ("A JOUR", "NOUVEAU", "MAJ", "DIFFERENT"):
                inst, lat = outdated[r[0]]
                rows[i] = (r[0], "MAJ" if r[1] == "A JOUR" else r[1], f"à mettre à jour sur la Recalbox (gestionnaire de thèmes) : v{inst} -> v{lat}", r[3], "rb")
    return rows


# --------------------------------------------------------------------------- ligne de commande
def _cli():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("check", "convert"):
        p = sub.add_parser(name)
        p.add_argument("--out", default=os.path.join("sd_card", "systems", "_defaults", "_themes"))
        p.add_argument("--rb", default=DEFAULT_RB_THEMES)
        p.add_argument("--known", default=os.path.join("sd_card", "systems", "_defaults"),
                       help="dossier des logos par defaut (noms de systemes connus)")
        p.add_argument("--lang", default=None, help="langue de la Recalbox (ex. en_US) ; defaut : lue dans recalbox.conf")
        p.add_argument("--region", default=None, help="region des themes us/eu/jp ; defaut : lue dans recalbox.conf (emulationstation.theme.region), sinon us")
        if name == "check":
            p.add_argument("--no-hub", action="store_true")
        else:
            p.add_argument("theme")
            p.add_argument("--source", choices=("auto", "hub", "rb", "dir"), default="auto")
            p.add_argument("--cache", default=default_cache_dir())
            p.add_argument("--full-download", action="store_true",
                           help="telecharge le ZIP du hub en entier au lieu de ne lire que les logos (Range)")
    a = ap.parse_args()
    known = known_systems_from_dir(a.known)
    prefer = prefer_keys(a.lang or read_rb_language(a.rb), a.region or read_rb_region(a.rb))
    if a.cmd == "check":
        for folder, st, why, ver, src in check_status(a.out, a.rb, not a.no_hub, known, prefer=prefer):
            print(f"{st:10s} {folder:34s} [{src}] {why}")
        return 0
    # convert
    theme = a.theme
    is_path = os.path.isdir(theme)
    folder = os.path.basename(os.path.normpath(theme)) if is_path else theme
    out_dir = os.path.join(a.out, theme_dir_name(folder))
    rb_dir = os.path.join(a.rb, folder)
    source = a.source
    if source == "auto":   # reference = theme-hub (stable/public) ; copie de la Recalbox seulement si le theme n y est pas
        if is_path:
            source = "dir"
        else:
            try:
                in_hub = any(h["folder"] == folder and h.get("zips") for h in hub_catalog())
            except Exception:
                in_hub = False
            source = "hub" if in_hub else ("rb" if os.path.isdir(rb_dir) else "hub")
    hub_info = None
    if source == "dir":
        src = DirSource(theme if is_path else rb_dir)
    elif source == "rb":
        src = DirSource(rb_dir)
    else:
        cat = {h["folder"]: h for h in hub_catalog()}
        h = cat.get(folder)
        if not h or not h.get("zips"):
            print(f"theme '{folder}' absent du hub"); return 2
        hub_info = {"hub_version": h.get("version"), "zip": h["zips"][0]}
        rf = None
        if h.get("system"):
            if h.get("license"):
                print(f"licence {h['license']} : conversion locale uniquement, ne pas redistribuer les logos convertis")
            src, rf = open_hub_source(h, a.cache)
        elif a.full_download:
            src = ZipSource(hub_download(folder, h["zips"][0], a.cache))
        else:   # lecture partielle : seuls l'index du ZIP et les logos sont telecharges
            src, rf = open_hub_source(h, a.cache)
    convert_theme(src, out_dir, known, hub_info=hub_info, source_label=source, prefer=prefer)
    if source == "hub" and rf is not None:
        print(f"telecharge : {rf.fetched / 1e6:.1f} Mo sur {rf.size / 1e6:.0f} Mo ({rf.requests} requetes)")
    print("->", out_dir)
    return 0


if __name__ == "__main__":
    sys.exit(_cli())
