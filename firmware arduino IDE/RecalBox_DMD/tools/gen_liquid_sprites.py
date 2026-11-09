# -*- coding: utf-8 -*-
# ============================================
# safe-modify -- Historique des modifications
# ============================================
# Version actuelle : v4
#
# v4 -- 2026-11-09 -- .spr VERSION 3 (en-tete de 16 octets : + plunge% et emerge%, bornes d'enfournement / d'emergence PROPRES A CHAQUE OBJET : le canard supporte 50 %, la coque du Benchy 6 %, l'eau passait par-dessus)
#                     et CANARD AGRANDI (14x11 -> 18x13) et plus detaille (retour utilisateur : yeux plus gros, bec plus net, queue relevee et pointue, ailes repliees sur les flancs en relief et plus foncees).
#
# v3 -- 2026-11-09 -- Generateur multi-objets : chaque objet porte ses matieres (couleur + brillance) ; le canard est INCHANGE (valide sur la dalle) ; ajout du BENCHY (coque rouge effilee vers l'etrave,
#                     cabine blanche, toit rouge, cheminee a bout noir, hublots) avec un couple de girouette plus fort (yaw 8 : il suit les inversions du courant).
# v2 -- 2026-11-09 -- RENDU VOLUMIQUE (retour utilisateur : « les objets sont en volume, pas en 2D, la rotation ne peut pas donner ce rendu ») : l'objet est un modele 3D (champs de distance :
#                     ellipsoides, spheres, lissage), eclaire (ambiant + diffus + reflet de plastique) et rendu en LANCER DE RAYONS ; on genere une serie de VUES autour de l'axe vertical (plateau tournant)
#                     de -90 a +90 degres par pas de 15 : format .spr version 2 (voir plus bas). Les vues de 90 a 180 degres sont le MIROIR HORIZONTAL des vues de 90 a 0 (objet symetrique) : elles ne sont pas stockees.
# v1 -- 2026-11-09 -- Creation (branche dev/liquid-floaters, firmware v418) : sprites .spr plats (canard de bain, vue de profil seule).
# ============================================
# Format .spr version 3 (lu par lqLoadSpr() dans liquid_floaters.h) : en-tete de 16 octets
#   'L' 'S' version(=3) nv | sw sh (taille d'UNE vue stockee, en texels) | lw lh (taille logique a l'ecran, en pixels) | draft% | sub% | yaw (couple de girouette) | pas (degres entre deux vues)
#   | plunge% (enfournement max, % de la hauteur) | emerge% (emergence max) | drapeaux (bit 0 = l'objet ROULE : une seule vue, tournee par le firmware) | 0
# puis nv vues de sw*sh*4 octets RGBA (non premultiplie), cap de -90 a +90 degres par pas de `pas` (nv = 180 / pas + 1).
# Cap 0 = l'objet regarde a DROITE de profil ; cap > 0 = le museau se tourne vers le spectateur (on voit le visage) ; cap < 0 = il s'en eloigne (on voit le dos).
# Stocke en double resolution (sw = 2 * lw) : le firmware tourne la vue (houle) par echantillonnage bilineaire.
# Usage : python gen_liquid_sprites.py [dossier_de_sortie] [--only=nom] [--sheet=planche.png]
import math, os, struct, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
OUT = os.path.abspath(args[0] if args else os.path.join(HERE, "..", "sd_card", "widgets", "liquid"))
ONLY = next((a[7:] for a in sys.argv[1:] if a.startswith("--only=")), None)
SUPER = 2      # texels par pixel d'ecran
K = 6          # sur-echantillonnage du lancer de rayons (par texel)
STEP = 15      # degres entre deux vues


# ---------------------------------------------------------------- champs de distance (SDF) : P = (N, 3)
def sd_ellipsoid(P, c, r):
    q = (P - np.array(c)) / np.array(r)
    return (np.linalg.norm(q, axis=1) - 1.0) * min(r)


def sd_sphere(P, c, r):
    return np.linalg.norm(P - np.array(c), axis=1) - r


def sd_box(P, c, h, r=0.0):   # boite aux aretes arrondies (demi-dimensions h, rayon r)
    q = np.abs(P - np.array(c)) - (np.array(h) - r)
    return np.linalg.norm(np.maximum(q, 0.0), axis=1) + np.minimum(q.max(axis=1), 0.0) - r


def sd_cyl_y(P, c, r, hh):   # cylindre d'axe vertical
    dx = np.hypot(P[:, 0] - c[0], P[:, 2] - c[2]) - r
    dy = np.abs(P[:, 1] - c[1]) - hh
    return np.minimum(np.maximum(dx, dy), 0.0) + np.hypot(np.maximum(dx, 0.0), np.maximum(dy, 0.0))


def sd_ellipsoid_rz(P, c, r, phi_deg):   # ellipsoide dont le grand axe (x) est incline de phi autour de l'axe z (phi < 0 : l'arriere monte)
    p = P - np.array(c); a = math.radians(phi_deg); ca, sa = math.cos(a), math.sin(a)
    q = np.stack([p[:, 0] * ca + p[:, 1] * sa, -p[:, 0] * sa + p[:, 1] * ca, p[:, 2]], axis=1) / np.array(r)
    return (np.linalg.norm(q, axis=1) - 1.0) * min(r)


def smin(a, b, k):   # union lissee (polynomiale)
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0.0, 1.0)
    return b * (1 - h) + a * h - k * h * (1 - h)


def union(parts, ids):   # union dure de plusieurs parties : (distance, indice de matiere)
    ds = np.stack(parts, axis=1)
    return ds.min(axis=1), np.array(ids)[ds.argmin(axis=1)]


# ---------------------------------------------------------------- canard de bain (VALIDE sur la dalle : ne pas modifier)
YEL, ORG, BLK = (255, 208, 0), (255, 112, 0), (18, 18, 18)


def duck_scene(q):
    """canard de bain en plastique, repere de l'objet : x = vers l'avant (museau), y = haut, z = lateral. Retourne (distance, indice de matiere)."""
    body = sd_ellipsoid(q, (-0.05, -0.05, 0.0), (0.95, 0.60, 0.72))
    tail = sd_ellipsoid_rz(q, (-0.92, 0.36, 0.0), (0.36, 0.17, 0.20), -28.0)           # queue relevee et pointue
    head = sd_sphere(q, (0.50, 0.58, 0.0), 0.48)
    yellow = smin(smin(body, tail, 0.22), head, 0.20)
    wingL = sd_ellipsoid_rz(q, (-0.12, 0.05, 0.52), (0.52, 0.30, 0.30), -12.0)         # AILES REPLIEES sur les flancs : en relief, teinte plus foncee, pointe vers l'arriere
    wingR = sd_ellipsoid_rz(q, (-0.12, 0.05, -0.52), (0.52, 0.30, 0.30), -12.0)
    beak = sd_ellipsoid(q, (1.00, 0.50, 0.0), (0.34, 0.12, 0.27))                     # bec plus grand et plus net
    eyeL = sd_sphere(q, (0.79, 0.73, 0.34), 0.10)                                      # yeux plus gros
    eyeR = sd_sphere(q, (0.79, 0.73, -0.34), 0.10)
    ds = np.stack([yellow, beak, np.minimum(eyeL, eyeR), np.minimum(wingL, wingR)], axis=1)
    return ds.min(axis=1), ds.argmin(axis=1)


DUCK_MATS = [(YEL, 0.55), (ORG, 0.55), (BLK, 0.9), ((236, 168, 0), 0.50)]   # (couleur, intensite du reflet) : jaune, bec, yeux, ailes (jaune plus fonce)


# ---------------------------------------------------------------- Benchy (le bateau d'essai des imprimantes 3D)
def benchy_scene(q):
    """coque effilee vers l'etrave (+x) avec etrave relevee, cabine, toit, cheminee, hublots. Retourne (distance, indice de matiere)."""
    x, y, z = q[:, 0], q[:, 1], q[:, 2]
    t = np.clip((x - 0.25) / 1.0, 0.0, 1.0)
    taper = np.maximum(np.sqrt(np.maximum(1.0 - t ** 1.6, 0.0)), 0.10)        # largeur relative de la coque (1 a l'arriere, ~0 a l'etrave)
    qh = np.stack([x, y - 0.16 * t ** 2, z / taper], axis=1)                  # etrave relevee
    hull = sd_box(qh, (0.0, -0.06, 0.0), (1.25, 0.28, 0.50), 0.14) * 0.55
    cabin = sd_box(q, (-0.30, 0.46, 0.0), (0.46, 0.28, 0.36), 0.05)
    roof = sd_box(q, (-0.30, 0.78, 0.0), (0.56, 0.05, 0.44), 0.03)
    chim = sd_cyl_y(q, (-0.62, 1.00, 0.0), 0.12, 0.24)
    chimtop = sd_cyl_y(q, (-0.62, 1.22, 0.0), 0.13, 0.045)
    winL = sd_box(q, (-0.30, 0.50, 0.36), (0.17, 0.09, 0.03))
    winR = sd_box(q, (-0.30, 0.50, -0.36), (0.17, 0.09, 0.03))
    winF = sd_box(q, (0.16, 0.50, 0.0), (0.03, 0.09, 0.20))
    return union([hull, cabin, roof, chim, chimtop, winL, winR, winF], [0, 1, 0, 0, 2, 3, 3, 3])


BENCHY_MATS = [((205, 32, 32), 0.45), ((238, 238, 238), 0.50), ((20, 20, 20), 0.40), ((28, 58, 130), 0.90)]


# ---------------------------------------------------------------- requin (il NAGE seul, quasi toujours sous la surface : aileron + bout de queue dehors, corps vu par transparence)
def sd_polygon_xy(px, py, V):   # distance signee a un polygone 2D (formule d'I. Quilez), vectorisee
    n = len(V)
    d = (px - V[0][0]) ** 2 + (py - V[0][1]) ** 2
    s = np.ones_like(px)
    j = n - 1
    for i in range(n):
        ex, ey = V[j][0] - V[i][0], V[j][1] - V[i][1]
        wx, wy = px - V[i][0], py - V[i][1]
        t = np.clip((wx * ex + wy * ey) / (ex * ex + ey * ey), 0.0, 1.0)
        bx, by = wx - ex * t, wy - ey * t
        d = np.minimum(d, bx * bx + by * by)
        c1 = py >= V[i][1]; c2 = py < V[j][1]; c3 = ex * wy > ey * wx
        s = np.where((c1 & c2 & c3) | (~c1 & ~c2 & ~c3), -s, s)
        j = i
    return s * np.sqrt(d)


def sd_fin(q, V, half_t, r=0.02):   # nageoire : polygone dans le plan (x, y) extrude en z, aretes arrondies
    d2 = sd_polygon_xy(q[:, 0], q[:, 1], V)
    dz = np.abs(q[:, 2]) - half_t
    return np.minimum(np.maximum(d2, dz), 0.0) + np.hypot(np.maximum(d2, 0.0), np.maximum(dz, 0.0)) - r


def sd_fin_h(q, V, y0, droop, half_t, r=0.02):
    """nageoire HORIZONTALE (pectorale) : polygone dans le plan (x, |z|) extrude en y, symetrique de part et d'autre du corps, avec un DIEDRE NEGATIF (le bout est plus bas que la racine : droop). De face elle s'ouvre
    comme une aile ; de profil c'est un fin triangle balaye sous le corps (retour utilisateur : « de face les pectorales sont bizarres, comme si elles etaient de profil » : l'ancien ellipsoide incline dans le plan vertical)."""
    x, y, z = q[:, 0], q[:, 1], np.abs(q[:, 2])
    d2 = sd_polygon_xy(x, z, V)
    yy = y - y0 + droop * (z - V[0][1])
    dy = np.abs(yy) - half_t
    return np.minimum(np.maximum(d2, dy), 0.0) + np.hypot(np.maximum(d2, 0.0), np.maximum(dy, 0.0)) - r


def shark_scene(q):
    """requin blanc (v2, retour utilisateur « on dirait une sardine ») : corps plus massif, grand aileron dorsal TRIANGULAIRE penche vers l'arriere, queue en CROISSANT a lobe superieur long, pectorales balayees,
    branchies et ligne de la machoire ; dos gris chaud brunatre, ventre creme (contraste avec l'eau cyan / bleue)."""
    x, y, z = q[:, 0], q[:, 1], q[:, 2]
    body = sd_ellipsoid(q, (0.10, 0.0, 0.0), (1.00, 0.34, 0.38))
    nose = sd_ellipsoid(q, (1.02, -0.03, 0.0), (0.50, 0.19, 0.20))
    ped = sd_ellipsoid(q, (-0.95, 0.02, 0.0), (0.42, 0.14, 0.15))
    fus = smin(smin(body, nose, 0.22), ped, 0.22)
    dfin = sd_fin(q, [(0.42, 0.20), (-0.06, 1.00), (-0.34, 0.22)], 0.045)                      # aileron dorsal : grand triangle penche vers l'arriere
    pect = sd_fin_h(q, [(0.62, 0.22), (0.10, 0.22), (-0.14, 0.96)], -0.20, 0.38, 0.04)                 # pectorales : triangle balaye dans le plan horizontal, dièdre negatif (les deux cotes d'un coup)
    pectL = pect; pectR = pect
    tail = sd_fin(q, [(-1.08, 0.13), (-1.86, 0.78), (-1.48, 0.0), (-1.70, -0.48), (-1.08, -0.11)], 0.04)   # queue en croissant : lobe superieur plus long
    eyes = np.minimum(sd_sphere(q, (0.92, 0.07, 0.19), 0.06), sd_sphere(q, (0.92, 0.07, -0.19), 0.06))
    ds = np.stack([fus, dfin, pectL, pectR, tail, eyes], axis=1)
    arg = ds.argmin(axis=1)
    fus_idx = np.where(y > 0.03, 0, 1)                                                          # dos / ventre (contre-ombrage)
    gill = np.zeros(len(x), bool)
    for xi in (0.50, 0.58, 0.66):
        gill |= (np.abs(x - xi) < 0.011) & (np.abs(y) < 0.18) & (np.abs(z) > 0.18)             # 3 fentes branchiales sur le flanc
    mouth = (x > 0.74) & (np.abs(y + 0.095) < 0.014) & (np.abs(z) > 0.05)                      # ligne de la machoire
    fus_idx = np.where(gill | mouth, 4, fus_idx)
    lut = np.array([2, 2, 2, 2, 3])                                                             # aileron, pectorales, queue : gris des nageoires ; yeux : noirs
    idx = np.where(arg == 0, fus_idx, lut[np.clip(arg - 1, 0, 4)])
    return ds.min(axis=1), idx


SHARK_MATS = [((106, 100, 98), 0.25), ((240, 236, 226), 0.30), ((122, 118, 120), 0.30), ((10, 10, 12), 0.80), ((52, 48, 50), 0.15)]   # dos gris chaud, ventre creme, nageoires (plus claires : visibles sur le fond noir), yeux, details sombres


# ---------------------------------------------------------------- ballon de plage (il ROULE : une seule vue, le firmware la fait tourner ; drapeau « roule » dans l'en-tete)
def beach_scene(q):
    """sphere a 6 panneaux de couleur le long des meridiens, calottes blanches aux poles, fines coutures ; axe des poles incline de 28 degres vers le spectateur."""
    r = np.linalg.norm(q, axis=1)
    d = r - 1.0
    g = math.radians(20.0); cg, sg = math.cos(g), math.sin(g)             # axe des poles incline de 20 degres dans le plan de l'ecran (comme pose de travers)
    a = math.radians(14.0); ca, sa = math.cos(a), math.sin(a)             # et de 14 degres vers le spectateur : petites calottes, panneaux en bandes
    x = q[:, 0] * cg - q[:, 1] * sg; y = q[:, 0] * sg + q[:, 1] * cg; z = q[:, 2]
    yp = y * ca - z * sa; zp = y * sa + z * ca
    t = (np.arctan2(zp, x) + math.pi) / (2 * math.pi) * 6.0
    sector = np.floor(t).astype(int) % 6
    frac = t % 1.0
    idx = sector.copy()
    cap = np.abs(yp) / np.maximum(r, 1e-9) > 0.955
    idx[(frac < 0.035) | (frac > 0.965)] = 7
    idx[cap] = 6
    return d, idx


BEACH_MATS = [((225, 40, 40), 0.35), ((245, 245, 245), 0.40), ((40, 110, 230), 0.35), ((255, 205, 0), 0.35), ((245, 245, 245), 0.40), ((40, 170, 70), 0.35), ((250, 250, 250), 0.40), ((40, 40, 55), 0.20)]


# ---------------------------------------------------------------- Poke Ball (elle ROULE : une seule vue ; le bouton est tourne vers le spectateur)
def poke_scene(q):
    """sphere : calotte rouge en haut, blanche en bas, bande noire a l'equateur, bouton (blanc cercle de noir) au centre de la face avant."""
    r = np.maximum(np.linalg.norm(q, axis=1), 1e-9)
    d = r - 1.0
    y = q[:, 1] / r; z = q[:, 2] / r
    ang = np.arccos(np.clip(z, -1.0, 1.0))                       # angle depuis l'axe du regard : le bouton est le disque de 0,36 rad autour de la face avant
    idx = np.where(y > 0.0, 0, 1)
    idx[np.abs(y) < 0.075] = 2                                    # bande noire
    idx[ang < 0.36] = 2                                           # cercle noir du bouton
    idx[ang < 0.25] = 3                                           # centre blanc du bouton
    return d, idx


POKE_MATS = [((228, 38, 38), 0.45), ((246, 246, 246), 0.50), ((24, 24, 28), 0.30), ((252, 252, 252), 0.60)]


# ---------------------------------------------------------------- rendu
LIGHT = np.array([-0.45, 0.80, 0.55]); LIGHT /= np.linalg.norm(LIGHT)    # lumiere fixe : haut, gauche, devant (dans le repere de l'ecran)
VIEW = np.array([0.0, 0.0, 1.0])
HALF = (LIGHT + VIEW) / np.linalg.norm(LIGHT + VIEW)


def to_object(P, psi):
    c, s = math.cos(psi), math.sin(psi)
    return np.stack([P[:, 0] * c + P[:, 2] * s, P[:, 1], -P[:, 0] * s + P[:, 2] * c], axis=1)


def rotz(P, th):   # rotation de l'espace autour de l'axe du regard (z) d'un angle th (sens trigonometrique vu du spectateur)
    c, s = math.cos(th), math.sin(th)
    return np.stack([P[:, 0] * c - P[:, 1] * s, P[:, 0] * s + P[:, 1] * c, P[:, 2]], axis=1)


def render_view(scene, mats, psi, lw, lh, cx, cy, ppu, safety=1.0, ambient=0.42, roll=False, pose=0.0):
    """une vue : lw x lh pixels logiques, SUPER texels par pixel, K x K rayons par texel. (cx, cy) = point de l'objet au centre de l'image, ppu = pixels par unite."""
    sw, sh = lw * SUPER, lh * SUPER
    W, H = sw * K, sh * K
    xs = cx + ((np.arange(W) + 0.5) / (SUPER * K) - lw / 2.0) / ppu
    ys = cy - ((np.arange(H) + 0.5) / (SUPER * K) - lh / 2.0) / ppu
    X, Y = np.meshgrid(xs, ys)
    P = np.stack([X.ravel(), Y.ravel(), np.full(X.size, 3.0)], axis=1)
    if roll:   # objet qui ROULE : psi = angle de roulis (horaire vu du spectateur) autour de l'axe du regard ; `pose` = orientation de l'objet au repos (cap) ; l'ECLAIRAGE reste fixe : seul le motif tourne
        to_obj = lambda Q: to_object(rotz(Q, psi), pose)
    else:
        to_obj = lambda Q: to_object(Q, psi)
    alive = np.ones(len(P), bool); hit = np.zeros(len(P), bool)
    for _ in range(90 if safety >= 1.0 else 140):   # 90 pas pour le canard (rendu valide sur la dalle : ne pas changer) ; plus pour les formes a distance approchee (Benchy)
        idx = np.where(alive)[0]
        if idx.size == 0: break
        d, _m = scene(to_obj(P[idx]))
        P[idx, 2] -= d * safety
        h = d < 0.0015
        hit[idx[h]] = True
        alive[idx[h]] = False
        alive[idx[(P[idx, 2] < -3.0) & ~h]] = False
    col = np.zeros((len(P), 3)); H_idx = np.where(hit)[0]
    if H_idx.size:
        Ph = P[H_idx]; e = 0.004
        def dist(Q): return scene(to_obj(Q))[0]
        n = np.stack([dist(Ph + [e, 0, 0]) - dist(Ph - [e, 0, 0]), dist(Ph + [0, e, 0]) - dist(Ph - [0, e, 0]), dist(Ph + [0, 0, e]) - dist(Ph - [0, 0, e])], axis=1)
        n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
        mat = scene(to_obj(Ph))[1]
        base = np.array([m[0] for m in mats], float)[mat]
        sp_s = np.array([m[1] for m in mats], float)[mat]
        diff = np.clip(n @ LIGHT, 0, 1)
        spec = np.clip(n @ HALF, 0, 1) ** 28
        shade = ambient + (1.10 - ambient) * diff          # ambient 0,42 par defaut : identique a la version validee
        col[H_idx] = np.clip(base * shade[:, None] + 255.0 * (sp_s * spec)[:, None], 0, 255)
    cov = hit.reshape(sh, K, sw, K).astype(float)
    colb = col.reshape(sh, K, sw, K, 3)
    a = cov.mean(axis=(1, 3))
    pre = (colb * cov[..., None]).mean(axis=(1, 3))
    rgb = np.where(a[..., None] > 1e-6, pre / np.maximum(a[..., None], 1e-6), 0.0)
    return np.rint(np.concatenate([np.clip(rgb, 0, 255), (a * 255)[..., None]], axis=2)).astype(np.uint8)


# nom : (scene, matieres, lw, lh, cx, cy, ppu, draft%, sub%, yaw, securite de pas du lancer de rayons)
# draft% = enfoncement dans l'EAU (le firmware le divise par la densite du liquide : Archimede) : canard 27 (= 30 % dans la cire, densite 0,9, comme valide), Benchy 29 (= 22 % dans le sirop, densite 1,3)
# plunge% = enfournement MAXIMUM DANS L'EAU (la surface peut depasser l'objet de ce pourcentage de sa hauteur) ; le firmware le MULTIPLIE par un facteur du liquide (eau 1, huile 0,85, sirop 0,2, miel 0,15,
#           cire 0,6, mercure 0,7) : l'objet enfourne le plus dans l'eau, tres peu dans les liquides epais. Canard 80 (= 48 % dans la cire, comme valide), Benchy 30 (= 6 % dans le sirop : sa coque ne depasse
#           la ligne d'eau que d'environ 1 px, au-dela l'eau passait PAR-DESSUS la coque, valide) ; emerge% = remontee maximale au-dessus de la surface.
# nom : (scene, matieres, lw, lh, cx, cy, ppu, draft%, sub%, yaw, securite de pas du lancer de rayons, plunge%, emerge%, caps des vues, drapeaux)
# drapeaux : bit 0 = l'objet ROULE (le firmware tourne la vue au lieu de choisir une vue selon le cap)
FULL = list(range(-90, 91, STEP))
ROLL = list(range(0, 360, STEP))
SPRITES = {"duck": (duck_scene, DUCK_MATS, 18, 13, 0.02, 0.20, 6.6, 27, 25, 3, 1.0, 80, 35, FULL, 0),     # canard agrandi de 14x11 a 18x13 et plus detaille (retour utilisateur)
           "benchy": (benchy_scene, BENCHY_MATS, 20, 14, 0.0, 0.48, 7.5, 29, 25, 8, 0.6, 30, 35, FULL, 0),   # Benchy agrandi de 25 % (16x11 -> 20x14) sur demande de l'utilisateur
           # ballon de plage : tres leger (gonflable) : 20 % d'enfoncement dans l'eau (14 % dans le miel) ; UNE vue, il roule
           "beach": (beach_scene, BEACH_MATS, 16, 16, 0.0, 0.0, 7.2, 20, 25, 3, 1.0, 60, 35, ROLL, 3),
           # REQUIN : il NAGE seul (drapeau bit 2, vitesse dans l'octet 15), sous la surface la plupart du temps : draft 72 % (aileron + bout de queue dehors), ombre du corps visible a 55 % ; pas d'Archimede (il regle sa profondeur)
           "shark": (shark_scene, SHARK_MATS, 36, 16, -0.19, 0.26, 10.0, 70, 70, 3, 0.6, 15, 20, FULL, 4),   # v2 : 36x16, ombre du corps a 70 % (se voyait trop peu dans l'eau)
           # Poke Ball : meme taille ; plus enfoncee (36 % dans l'eau, ~14 % dans le mercure : retour utilisateur « elle ne s'enfonce pas du tout, ca fait bizarre »)
           "poke": (poke_scene, POKE_MATS, 16, 16, 0.0, 0.0, 7.2, 36, 25, 3, 1.0, 40, 35, ROLL, 3)}
# RONDEUR : les objets qui roulent ont 24 VUES de roulis (0 a 345 degres par pas de 15) a ECLAIRAGE FIXE : le motif tourne en volume, l'ombrage et le reflet restent en place (retour utilisateur : « une animation 3D
# de la Poke Ball dans son roulement » ; faire tourner l'image rendue d'un bloc faisait tourner aussi le reflet = rendu 2D). Drapeaux : bit 0 = roule, bit 1 = ADHERENCE (film de liquide sur le ballon).
ROLLPOSE = {"poke": -50.0, "beach": 0.0}   # orientation au repos (cap, degres) : le bouton de la Poke Ball est a 50 degres de l'axe du regard -> il decrit un cercle en roulant (il ne reste pas fixe au centre)


SWIM = {"shark": 26}   # vitesse de nage (x 0,01 px / image) des objets qui nagent (octet 15 de l'en-tete)
AMBIENT = {"poke": 0.62, "shark": 0.58}   # eclairage ambiant propre a un objet : la moitie blanche de la Poke Ball se lit « blanche » et non « grise » (defaut 0,42 pour les autres)


def build(name):
    scene, mats, lw, lh, cx, cy, ppu, draft, sub, yaw, safety, plunge, emerge, angles, flags = SPRITES[name]
    amb = AMBIENT.get(name, 0.42)
    roll = bool(flags & 1)
    views = [render_view(scene, mats, math.radians(a), lw, lh, cx, cy, ppu, safety, amb, roll, math.radians(ROLLPOSE.get(name, 0.0))) for a in angles]
    sw, sh = lw * SUPER, lh * SUPER
    data = struct.pack("<2sBBBBBBBBBBBBBB", b"LS", 3, len(views), sw, sh, lw, lh, draft, sub, yaw, STEP, plunge, emerge, flags, SWIM.get(name, 0)) + b"".join(v.tobytes() for v in views)
    assert len(data) == 16 + len(views) * sw * sh * 4
    return data, views, angles, (lw, lh)


def sheet(views, angles, size, path, bg=(6, 8, 20)):
    lw, lh = size; k = 8
    n = len(views)
    S = Image.new("RGB", (n * (lw * k + 8) + 8, 2 * (lh * k + 8) + 8), (24, 24, 28))
    for i, (v, a) in enumerate(zip(views, angles)):
        im = Image.fromarray(v, "RGBA")
        for row in (0, 1):
            tile = Image.new("RGBA", im.size, bg + (255,)); tile.alpha_composite(im)
            t = tile.convert("RGB")
            if row == 1: t = t.resize((lw, lh), Image.BOX)
            t = t.resize((lw * k, lh * k), Image.NEAREST)
            S.paste(t, (8 + i * (lw * k + 8), 8 + row * (lh * k + 8)))
    S.save(path)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name in SPRITES:
        if ONLY and name != ONLY: continue
        data, views, angles, size = build(name)
        with open(os.path.join(OUT, name + ".spr"), "wb") as f: f.write(data)
        print("%s.spr : %d vues (%d a %d deg, pas %d), %d octets" % (name, len(views), angles[0], angles[-1], STEP, len(data)))
        for a in sys.argv[1:]:
            if a.startswith("--sheet="): sheet(views, angles, size, a[8:].replace(".png", "_" + name + ".png"))
