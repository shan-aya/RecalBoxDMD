# -*- coding: utf-8 -*-
# ============================================
# safe-modify -- Historique des modifications
# ============================================
# Version actuelle : v2
#
# v2 -- 2026-11-09 -- RENDU VOLUMIQUE (retour utilisateur : « les objets sont en volume, pas en 2D, la rotation ne peut pas donner ce rendu ») : l'objet est un modele 3D (champs de distance :
#                     ellipsoides, spheres, lissage), eclaire (ambiant + diffus + reflet de plastique) et rendu en LANCER DE RAYONS ; on genere une serie de VUES autour de l'axe vertical (plateau tournant)
#                     de -90 a +90 degres par pas de 15 : format .spr version 2 (voir plus bas). Les vues de 90 a 180 degres sont le MIROIR HORIZONTAL des vues de 90 a 0 (objet symetrique) : elles ne sont pas stockees.
# v1 -- 2026-11-09 -- Creation (branche dev/liquid-floaters, firmware v418) : sprites .spr plats (canard de bain, vue de profil seule).
# ============================================
# Format .spr version 2 (lu par lqLoadSpr() dans liquid_floaters.h) : en-tete de 12 octets
#   'L' 'S' version(=2) nv | sw sh (taille d'UNE vue stockee, en texels) | lw lh (taille logique a l'ecran, en pixels) | draft% | sub% | yaw (couple de girouette) | pas (degres entre deux vues)
# puis nv vues de sw*sh*4 octets RGBA (non premultiplie), cap de -90 a +90 degres par pas de `pas` (nv = 180 / pas + 1).
# Cap 0 = l'objet regarde a DROITE de profil ; cap > 0 = le museau se tourne vers le spectateur (on voit le visage) ; cap < 0 = il s'en eloigne (on voit le dos).
# Stocke en double resolution (sw = 2 * lw) : le firmware tourne la vue (houle) par echantillonnage bilineaire.
# Usage : python gen_liquid_sprites.py [dossier_de_sortie] [--sheet planche.png]
import math, os, struct, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
OUT = os.path.abspath(args[0] if args else os.path.join(HERE, "..", "sd_card", "widgets", "liquid"))
SUPER = 2      # texels par pixel d'ecran
K = 6          # sur-echantillonnage du lancer de rayons (par texel)
STEP = 15      # degres entre deux vues


# ---------------------------------------------------------------- champs de distance (SDF) : P = (N, 3)
def sd_ellipsoid(P, c, r):
    q = (P - np.array(c)) / np.array(r)
    return (np.linalg.norm(q, axis=1) - 1.0) * min(r)


def sd_sphere(P, c, r):
    return np.linalg.norm(P - np.array(c), axis=1) - r


def smin(a, b, k):   # union lissee (polynomiale)
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0.0, 1.0)
    return b * (1 - h) + a * h - k * h * (1 - h)


YEL, ORG, BLK = (255, 208, 0), (255, 112, 0), (18, 18, 18)


def duck_scene(q):
    """canard de bain en plastique, repere de l'objet : x = vers l'avant (museau), y = haut, z = lateral. Retourne (distance, indice de matiere)."""
    body = sd_ellipsoid(q, (-0.05, -0.05, 0.0), (0.95, 0.60, 0.72))
    tail = sd_ellipsoid(q, (-0.90, 0.30, 0.0), (0.30, 0.18, 0.22))
    head = sd_sphere(q, (0.50, 0.58, 0.0), 0.48)
    wingL = sd_ellipsoid(q, (-0.05, 0.02, 0.60), (0.46, 0.30, 0.17))
    wingR = sd_ellipsoid(q, (-0.05, 0.02, -0.60), (0.46, 0.30, 0.17))
    yellow = smin(smin(smin(smin(body, tail, 0.25), head, 0.20), wingL, 0.10), wingR, 0.10)
    beak = sd_ellipsoid(q, (0.98, 0.50, 0.0), (0.30, 0.11, 0.25))
    eyeL = sd_sphere(q, (0.80, 0.72, 0.36), 0.085)
    eyeR = sd_sphere(q, (0.80, 0.72, -0.36), 0.085)
    ds = np.stack([yellow, beak, np.minimum(eyeL, eyeR)], axis=1)
    return ds.min(axis=1), ds.argmin(axis=1)


MATS = [YEL, ORG, BLK]
LIGHT = np.array([-0.45, 0.80, 0.55]); LIGHT /= np.linalg.norm(LIGHT)    # lumiere fixe : haut, gauche, devant (dans le repere de l'ecran)
VIEW = np.array([0.0, 0.0, 1.0])
HALF = (LIGHT + VIEW) / np.linalg.norm(LIGHT + VIEW)


def to_object(P, psi):
    c, s = math.cos(psi), math.sin(psi)
    return np.stack([P[:, 0] * c + P[:, 2] * s, P[:, 1], -P[:, 0] * s + P[:, 2] * c], axis=1)


def render_view(scene, psi, lw, lh, cx, cy, ppu):
    """une vue : lw x lh pixels logiques, SUPER texels par pixel, K x K rayons par texel. (cx, cy) = point de l'objet au centre de l'image, ppu = pixels par unite."""
    sw, sh = lw * SUPER, lh * SUPER
    W, H = sw * K, sh * K
    xs = cx + ((np.arange(W) + 0.5) / (SUPER * K) - lw / 2.0) / ppu
    ys = cy - ((np.arange(H) + 0.5) / (SUPER * K) - lh / 2.0) / ppu
    X, Y = np.meshgrid(xs, ys)
    P = np.stack([X.ravel(), Y.ravel(), np.full(X.size, 3.0)], axis=1)
    alive = np.ones(len(P), bool); hit = np.zeros(len(P), bool)
    for _ in range(90):
        idx = np.where(alive)[0]
        if idx.size == 0: break
        d, _m = scene(to_object(P[idx], psi))
        P[idx, 2] -= d
        h = d < 0.0015
        hit[idx[h]] = True
        alive[idx[h]] = False
        alive[idx[(P[idx, 2] < -3.0) & ~h]] = False
    col = np.zeros((len(P), 3)); H_idx = np.where(hit)[0]
    if H_idx.size:
        Ph = P[H_idx]; e = 0.004
        def dist(Q): return scene(to_object(Q, psi))[0]
        n = np.stack([dist(Ph + [e, 0, 0]) - dist(Ph - [e, 0, 0]), dist(Ph + [0, e, 0]) - dist(Ph - [0, e, 0]), dist(Ph + [0, 0, e]) - dist(Ph - [0, 0, e])], axis=1)
        n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
        mat = scene(to_object(Ph, psi))[1]
        base = np.array(MATS, float)[mat]
        diff = np.clip(n @ LIGHT, 0, 1)
        spec = np.clip(n @ HALF, 0, 1) ** 28
        shade = 0.42 + 0.68 * diff
        c = base * shade[:, None] + 255.0 * (0.55 * spec)[:, None] * (mat != 2)[:, None] + 255.0 * (0.9 * spec)[:, None] * (mat == 2)[:, None]
        col[H_idx] = np.clip(c, 0, 255)
    cov = hit.reshape(sh, K, sw, K).astype(float)
    colb = col.reshape(sh, K, sw, K, 3)
    a = cov.mean(axis=(1, 3))
    pre = (colb * cov[..., None]).mean(axis=(1, 3))
    rgb = np.where(a[..., None] > 1e-6, pre / np.maximum(a[..., None], 1e-6), 0.0)
    return np.rint(np.concatenate([np.clip(rgb, 0, 255), (a * 255)[..., None]], axis=2)).astype(np.uint8)


# nom : (scene, lw, lh, cx, cy, ppu, draft%, sub%, yaw)
SPRITES = {"duck": (duck_scene, 14, 11, 0.065, 0.19, 5.6, 30, 25, 3)}


def build(name):
    scene, lw, lh, cx, cy, ppu, draft, sub, yaw = SPRITES[name]
    angles = list(range(-90, 91, STEP))
    views = [render_view(scene, math.radians(a), lw, lh, cx, cy, ppu) for a in angles]
    sw, sh = lw * SUPER, lh * SUPER
    data = struct.pack("<2sBBBBBBBBBB", b"LS", 2, len(views), sw, sh, lw, lh, draft, sub, yaw, STEP) + b"".join(v.tobytes() for v in views)
    assert len(data) == 12 + len(views) * sw * sh * 4
    return data, views, angles, (lw, lh)


def sheet(views, angles, size, path, bg=(6, 8, 20)):
    lw, lh = size; k = 8
    n = len(views)
    S = Image.new("RGB", (n * (lw * k + 8) + 8, 2 * (lh * k + 8) + 8), (24, 24, 28))
    for i, (v, a) in enumerate(zip(views, angles)):
        im = Image.fromarray(v, "RGBA")
        for row, (scale, label) in enumerate(((SUPER, "2x"), (1, "1x"))):
            tile = Image.new("RGBA", im.size, bg + (255,)); tile.alpha_composite(im)
            t = tile.convert("RGB")
            if row == 1: t = t.resize((lw, lh), Image.BOX)
            t = t.resize((lw * k, lh * k), Image.NEAREST)
            S.paste(t, (8 + i * (lw * k + 8), 8 + row * (lh * k + 8)))
    S.save(path)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name in SPRITES:
        data, views, angles, size = build(name)
        with open(os.path.join(OUT, name + ".spr"), "wb") as f: f.write(data)
        print("%s.spr : %d vues (%d a %d deg, pas %d), %d octets" % (name, len(views), angles[0], angles[-1], STEP, len(data)))
        for a in sys.argv[1:]:
            if a.startswith("--sheet="): sheet(views, angles, size, a[8:])
