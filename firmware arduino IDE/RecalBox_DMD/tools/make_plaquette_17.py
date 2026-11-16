# -*- coding: utf-8 -*-
# make_plaquette_17.py -- plaquette publicitaire n°17 : GIFS DU JEU PENDANT LA PARTIE (option « GIFs du jeu en partie » de la page web du DMD ; alternance logo / scores / GIF ; boite a outils >
# Personnalisation > Gestion des GIFs). Refaite a la demande de l'utilisateur : « on ne comprend pas la fonction : montrer l'option de la web config, a quoi ca sert, quand ca se declenche ».
# 1920x1080, FR / EN / ES, meme charte que les plaquettes 6 a 16 (fonctions de make_plaquettes_9_10.py). Rendus SIMULES (panneaux 128x32 en points ; sprite et page web dessines par le script,
# aucune image tierce). Textes de la page web = ceux du firmware (lbl_gg / lbl_gg_cnt / sec_gg / desc_gg).
# Usage : python make_plaquette_17.py [fr|en|es]     Sortie : promo_assets/marketing/plaquette_17_gifs_jeux_<lang>.png
import os
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_plaquettes_9_10 as m  # noqa: E402

F, W, H = m.F, m.W, m.H
ORANGE, CYAN, GREEN, CREAM, DIM, PANEL_LN = m.ORANGE, m.CYAN, m.GREEN, m.CREAM, m.DIM, m.PANEL_LN
AMBER = (255, 185, 60)
BLACK, ARIAL_B, MONO, MONO_B = m.BLACK, m.ARIAL_B, m.MONO, m.MONO_B

T = {
 "fr": dict(
  badge1="NOUVEAUTÉ — GIFS DES JEUX", badge2=m.FREE["fr"], title="LES GIFS DE VOTRE JEU",
  sub="Pendant la partie et en veille démo, le DMD lit aussi les GIFs du jeu en cours (carte SD ou Pi)", foot=m.FOOT["fr"],
  game="SPACE INVADERS", score="HI 125400",
  cyc_title="QUAND ? PENDANT LA PARTIE ET EN VEILLE DÉMO DES JEUX, DANS LA ROTATION DU DMD", steps=["1 · LOGO DU JEU", "2 · SCORES, INFOS…", "3 · LES GIFS DU JEU  (×1 à 5)"],
  loop="…puis retour au logo, et ça recommence jusqu'à la fin de la partie ou de la veille démo",
  web_title="ACTIVER : PAGE WEB DU DMD › BASIC", card_h="GIFs du jeu", card_d="Après les autres écrans, le DMD joue le nombre de GIFs choisi puis revient au logo.",
  lbl1="GIFs du jeu en partie", lbl2="GIFs par passage", off="Désactivé par défaut : une case à cocher, un curseur de 1 à 5.",
  use_title="À QUOI ÇA SERT",
  use=["Le DMD ne montre plus seulement le logo du jeu : il lit aussi ses GIFs animés", "Il lit les GIFs du jeu présents sur la carte SD ou le Raspberry Pi : ceux dont le nom est le titre du jeu (ARCADE_SpaceInvaders02.gif pour Space Invaders, pas pour Space Invaders Deluxe)", "Aussi en veille démo des jeux : 1 GIF à chaque passage, sans aucun réglage", "Un score ou la fin de partie interrompt la lecture : l'affichage n'est jamais bloqué"],
  boxes=[("LUS TOUT SEULS", "Tous les GIFs nommés comme le jeu sont lus : ARCADE_SpaceInvaders02.gif pour Space Invaders, pas pour Space Invaders Deluxe. Aucune liste à tenir à jour."),
         ("VOUS CHOISISSEZ", "Boîte à outils › Personnalisation › Gestion des GIFs : importer, « Ajout auto », exclusions par jeu. Vos originaux ne sont jamais touchés."),
         ("À FAIRE UNE FOIS", "Relancez le Mode 9 de la boîte à outils (scripts Recalbox), puis cochez « GIFs du jeu en partie » dans la page web du DMD.")]),
 "en": dict(
  badge1="WHAT'S NEW — GAME GIFS", badge2=m.FREE["en"], title="YOUR GAME'S GIFS",
  sub="During the game and in demo sleep, the DMD also plays the current game's GIFs (SD card or Pi)", foot=m.FOOT["en"],
  game="SPACE INVADERS", score="HI 125400",
  cyc_title="WHEN? DURING THE GAME AND IN THE GAMES' DEMO SLEEP, IN THE DMD'S ROTATION", steps=["1 · GAME LOGO", "2 · SCORES, INFO…", "3 · THE GAME'S GIFS  (×1 to 5)"],
  loop="…then back to the logo, and it starts over until the game or the demo sleep ends",
  web_title="TURN IT ON: DMD WEB PAGE › BASIC", card_h="Game GIFs", card_d="After the other screens, the DMD plays the chosen number of GIFs, then returns to the logo.",
  lbl1="Game GIFs while playing", lbl2="GIFs per pass", off="Off by default: one tick box, one slider from 1 to 5.",
  use_title="WHAT IT'S FOR",
  use=["The DMD no longer shows only the game's logo: it also plays its animated GIFs", "It plays the game's GIFs found on the SD card or the Raspberry Pi: those named after the game's title (ARCADE_SpaceInvaders02.gif for Space Invaders, not for Space Invaders Deluxe)", "Also in the games' demo sleep: 1 GIF per pass, nothing to set", "A score or the end of the game interrupts playback: the display is never stuck"],
  boxes=[("READ ON THEIR OWN", "Every GIF named like the game is played: ARCADE_SpaceInvaders02.gif for Space Invaders, not for Space Invaders Deluxe. No list to maintain."),
         ("YOU CHOOSE", "Toolkit › Customize › Game GIFs: import, “Auto add”, per-game exclusions. Your originals are never touched."),
         ("DO IT ONCE", "Re-run the toolkit's Mode 9 (Recalbox scripts), then tick “Game GIFs while playing” in the DMD's web page.")]),
 "es": dict(
  badge1="NOVEDAD — GIFS DE LOS JUEGOS", badge2=m.FREE["es"], title="LOS GIFS DE TU JUEGO",
  sub="Durante la partida y en reposo demo, el DMD reproduce también los GIFs del juego en curso (SD o Pi)", foot=m.FOOT["es"],
  game="SPACE INVADERS", score="HI 125400",
  cyc_title="¿CUÁNDO? EN LA PARTIDA Y EN EL REPOSO DEMO DE LOS JUEGOS, EN LA ROTACIÓN DEL DMD", steps=["1 · LOGO DEL JUEGO", "2 · MARCADORES, INFO…", "3 · LOS GIFS DEL JUEGO  (×1 a 5)"],
  loop="…y vuelve al logo, y se repite hasta el final de la partida o del reposo demo",
  web_title="ACTIVAR: PÁGINA WEB DEL DMD › BASIC", card_h="GIFs del juego", card_d="Tras las demás pantallas, el DMD reproduce el número de GIFs elegido y vuelve al logo.",
  lbl1="GIFs del juego en partida", lbl2="GIFs por pasada", off="Desactivado por defecto: una casilla y un control de 1 a 5.",
  use_title="PARA QUÉ SIRVE",
  use=["El DMD ya no muestra solo el logo: también reproduce sus GIFs", "Reproduce los GIFs del juego de la tarjeta SD o la Raspberry Pi: los que se llaman como el título (ARCADE_SpaceInvaders02.gif para Space Invaders, no para Space Invaders Deluxe)", "También en el reposo demo de los juegos: 1 GIF por pasada, sin ajustes", "Un marcador o el fin de la partida interrumpe la reproducción: nunca se bloquea"],
  boxes=[("SE LEEN SOLOS", "Se reproducen todos los GIFs que se llaman como el juego: ARCADE_SpaceInvaders02.gif para Space Invaders, no para Space Invaders Deluxe. Ninguna lista que mantener."),
         ("TÚ ELIGES", "Caja de herramientas › Personalización › Gestión de GIFs: importar, «Añadir auto», exclusiones por juego. Tus originales nunca se tocan."),
         ("SE HACE UNA VEZ", "Vuelve a ejecutar el Modo 9 de la caja de herramientas (scripts Recalbox) y marca «GIFs del juego en partida» en la página web del DMD.")]),
}

X = {
 "fr": dict(tk_title="GESTION AVANCÉE : ONGLET PERSONNALISATION DE LA BOÎTE À OUTILS", tk_cols=("Jeu", "GIFs", "Dossier"), tk_h1="Dans le dossier /gifs_jeux", tk_h2="Sur la carte SD, dans /gifs",
            tk_feat=["Importer un GIF : converti en 128×32, aperçu LED en boucle", "Ajout auto : tous les GIFs sûrs copiés d'un coup", "Exclusions par jeu · filtre « Copié dans /gifs_jeux »", "Carte SD ou Raspberry Pi en Wi-Fi · originaux jamais touchés"]),
 "en": dict(tk_title="ADVANCED MANAGEMENT: THE TOOLKIT'S CUSTOMIZE TAB", tk_cols=("Game", "GIFs", "Folder"), tk_h1="In the /gifs_jeux folder", tk_h2="On the SD card, in /gifs",
            tk_feat=["Import a GIF: converted to 128×32, looping LED preview", "Auto add: every sure GIF copied at once", "Per-game exclusions · “Copied into /gifs_jeux” filter", "SD card or Raspberry Pi over Wi-Fi · originals never touched"]),
 "es": dict(tk_title="GESTIÓN AVANZADA: PESTAÑA PERSONALIZACIÓN DE LA CAJA DE HERRAMIENTAS", tk_cols=("Juego", "GIFs", "Carpeta"), tk_h1="En la carpeta /gifs_jeux", tk_h2="En la tarjeta SD, en /gifs",
            tk_feat=["Importar un GIF: convertido a 128×32, vista LED en bucle", "Añadir auto: todos los GIFs seguros copiados de una vez", "Exclusiones por juego · filtro «Copiado en /gifs_jeux»", "Tarjeta SD o Raspberry Pi por Wi-Fi · originales nunca tocados"]),
}
for _k in T:
    T[_k].update(X[_k])

# sprite (invader 11x8) : deux poses
_A = ["..#.....#..", "...#...#...", "..#######..", ".##.###.##.", "###########", "#.#######.#", "#.#.....#.#", "...##.##..."]
_B = ["..#.....#..", "#..#...#..#", "#.#######.#", "###.###.###", "###########", ".#########.", "..#.....#..", ".#.......#."]


def _grid(pitch):
    img = Image.new("RGB", (128 * pitch, 32 * pitch), (6, 6, 8))
    dd = ImageDraw.Draw(img)

    def dot(x, y, col):
        if 0 <= x < 128 and 0 <= y < 32:
            if pitch < 4:
                dd.rectangle([x * pitch, y * pitch, x * pitch + pitch - 2, y * pitch + pitch - 2], fill=col)
            else:
                dd.ellipse([x * pitch + 1, y * pitch + 1, x * pitch + pitch - 2, y * pitch + pitch - 2], fill=col)
    for y in range(32):
        for x in range(128):
            dot(x, y, (20, 20, 24))
    return img, dd, dot


def sprite_screen(frame, pitch=4, x_off=0):
    """Panneau 128x32 en points : un envahisseur (2 poses) et quelques etoiles. Rendu simule, dessine par le script."""
    img, dd, dot = _grid(pitch)
    for sx, sy in ((10, 5), (30, 24), (52, 9), (78, 27), (101, 6), (118, 20), (66, 3), (22, 14)):
        dot(sx, sy, (120, 120, 150))
    pat = _A if frame % 2 == 0 else _B
    ox, oy = 46 + x_off, 8
    for r, row in enumerate(pat):
        for c, ch in enumerate(row):
            if ch == "#":
                for k in range(2):
                    for l in range(2):
                        dot(ox + c * 2 + k, oy + r * 2 + l, (60, 255, 90))
    for yy in range(26, 31):
        dot(64 + x_off // 2, yy, (255, 224, 60))
    return img


def text_screen(text, color, pitch=4):
    """Texte en points LED : m.led_text exige un pas >= 5 ; on le rend a 5 puis on reduit l'image au pas voulu."""
    img, _dd, _dot = _grid(5)
    for size in (14, 12, 11, 10, 9, 8):                  # le texte le plus grand qui tient dans les 128 points (600 px a pas 5)
        tt = m.led_text(text, size, 5, color)
        if tt.width <= 590:
            break
    img.paste(tt, ((img.width - tt.width) // 2, (img.height - tt.height) // 2), tt)
    return img.resize((128 * pitch, 32 * pitch), Image.LANCZOS) if pitch != 5 else img


def arrow(d, x0, y0, x1, y1, col, w=6):
    d.line([(x0, y0), (x1 - 12, y1)], fill=col, width=w)
    d.polygon([(x1, y1), (x1 - 20, y1 - 12), (x1 - 20, y1 + 12)], fill=col)


def check(d, x, y, s, on=True):
    d.rounded_rectangle([x, y, x + s, y + s], radius=5, fill=(30, 30, 36), outline=CYAN, width=3)
    if on:
        d.line([(x + s * .2, y + s * .55), (x + s * .42, y + s * .78), (x + s * .82, y + s * .24)], fill=GREEN, width=5)


def build(lang):
    t = T[lang]
    bg, d = m.canvas(t)
    left, full = 72, 1776
    # --- 1) QUAND : l'alternance du DMD pendant la partie
    top = 278
    ph = 290
    m.panel(d, left, top, full, ph, t["cyc_title"], AMBER)
    pitch = 4
    pw = 128 * pitch
    gap = (full - 2 * 40 - 3 * pw) // 2
    px = [left + 40 + i * (pw + gap) for i in range(3)]
    py = top + 52
    screens = [text_screen(t["game"], (255, 224, 60), pitch), text_screen(t["score"], (80, 220, 255), pitch), sprite_screen(0, pitch)]
    cols = (AMBER, CYAN, GREEN)
    for i in range(3):
        sc = screens[i]
        d.rectangle([px[i] - 6, py - 6, px[i] + pw + 6, py + sc.height + 6], fill=(30, 30, 36), outline=cols[i] if i == 2 else PANEL_LN, width=3 if i == 2 else 2)
        bg.paste(sc, (px[i], py))
        d.text((px[i] + pw / 2, py + sc.height + 28), t["steps"][i], font=F(MONO_B, 19), fill=cols[i], anchor="mm")
    for i in range(2):
        arrow(d, px[i] + pw + 14, py + 64, px[i + 1] - 12, py + 64, GREEN)
    # retour a la boucle
    ly = py + 128 + 84
    d.line([(px[2] + pw / 2, ly - 14), (px[2] + pw / 2, ly + 14), (px[0] + pw / 2 + 12, ly + 14)], fill=GREEN, width=5)
    d.polygon([(px[0] + pw / 2, ly + 14), (px[0] + pw / 2 + 20, ly + 2), (px[0] + pw / 2 + 20, ly + 26)], fill=GREEN)
    d.text(((px[0] + px[2] + pw) / 2, ly - 20), t["loop"], font=F(ARIAL_B, 21), fill=CREAM, anchor="mm")
    # --- 2) OPTION de la page web + A QUOI CA SERT
    y0 = top + ph + 14
    h2 = 230
    wpw = 880
    m.panel(d, left, y0, wpw, h2, t["web_title"], CYAN)
    cx, cy, cw_, ch_ = left + 22, y0 + 44, wpw - 44, 160
    d.rounded_rectangle([cx, cy, cx + cw_, cy + ch_], radius=10, fill=(20, 20, 26), outline=PANEL_LN, width=2)
    d.polygon([(cx + 18, cy + 12), (cx + 18, cy + 32), (cx + 34, cy + 22)], fill=AMBER)
    d.text((cx + 46, cy + 22), t["card_h"], font=F(ARIAL_B, 22), fill=AMBER, anchor="lm")
    for k, line in enumerate(m.wrap(d, t["card_d"], F(ARIAL_B, 15), cw_ - 40)[:2]):
        d.text((cx + 18, cy + 50 + k * 20), line, font=F(ARIAL_B, 15), fill=DIM, anchor="lm")
    d.text((cx + 18, cy + 106), t["lbl1"], font=F(ARIAL_B, 20), fill=CREAM, anchor="lm")
    check(d, cx + cw_ - 60, cy + 90, 30)
    d.text((cx + 18, cy + 144), t["lbl2"], font=F(ARIAL_B, 20), fill=CREAM, anchor="lm")
    sx0, sx1 = cx + 300, cx + cw_ - 90
    d.rounded_rectangle([sx0, cy + 140, sx1, cy + 148], radius=4, fill=(60, 60, 72))
    kx = sx0 + (sx1 - sx0) * 2 / 4
    d.rounded_rectangle([sx0, cy + 140, kx, cy + 148], radius=4, fill=CYAN)
    d.ellipse([kx - 11, cy + 133, kx + 11, cy + 155], fill=CREAM, outline=CYAN, width=3)
    d.text((sx1 + 30, cy + 144), "3", font=F(MONO_B, 22), fill=(255, 209, 70), anchor="mm")
    d.text((left + wpw / 2, y0 + h2 - 16), t["off"], font=F(ARIAL_B, 16), fill=DIM, anchor="mm")
    ux = left + wpw + 24
    uw = full - wpw - 24
    m.panel(d, ux, y0, uw, h2, t["use_title"], GREEN)
    m.bullets(d, ux + 20, y0 + 52, uw - 40, t["use"], size=20, dot=GREEN)
    # --- 3) « a faire une fois » + GESTION AVANCEE (onglet du toolkit, maquette dessinee)
    by = y0 + h2 + 12
    bh = 164
    bw1 = 520
    m.small_box(d, left, by, bw1, bh, t["boxes"][2][0], t["boxes"][2][1], AMBER, 21)
    tx = left + bw1 + 20
    tw = full - bw1 - 20
    m.panel(d, tx, by, tw, bh, t["tk_title"], CYAN)
    iy = by + 38
    # liste des jeux (colonnes Jeu / GIFs / Dossier)
    lx, lw = tx + 14, 330
    d.rectangle([lx, iy, lx + lw, iy + 116], fill=(250, 250, 250), outline=PANEL_LN)
    d.rectangle([lx, iy, lx + lw, iy + 22], fill=(210, 210, 214))
    for cxp, lab in ((lx + 8, t["tk_cols"][0]), (lx + 205, t["tk_cols"][1]), (lx + 262, t["tk_cols"][2])):
        d.text((cxp, iy + 11), lab, font=F(ARIAL_B, 14), fill=(30, 30, 30), anchor="lm")
    for k, (g, a1, a2, col) in enumerate((("Space Invaders", "2", "2", (30, 30, 30)), ("Pac-Man", "1", "\u2014", (30, 30, 30)), ("Galaga", "\u2014", "\u2014", (200, 50, 50)), ("Asteroids", "?", "\u2014", (200, 120, 0)))):
        yy = iy + 34 + k * 20
        if k == 0:
            d.rectangle([lx + 1, yy - 10, lx + lw - 1, yy + 10], fill=(200, 220, 250))
        d.text((lx + 8, yy), g, font=F(ARIAL_B, 15), fill=col, anchor="lm")
        d.text((lx + 218, yy), a1, font=F(ARIAL_B, 15), fill=col, anchor="mm")
        d.text((lx + 295, yy), a2, font=F(ARIAL_B, 15), fill=col, anchor="mm")
    # zone des GIFs du jeu (cases a cocher, dossier puis SD)
    zx, zw = lx + lw + 16, 340
    d.rectangle([zx, iy, zx + zw, iy + 116], fill=(255, 255, 255), outline=PANEL_LN)
    d.rectangle([zx, iy, zx + zw, iy + 18], fill=(230, 230, 230))
    d.text((zx + 6, iy + 9), t["tk_h1"], font=F(ARIAL_B, 13), fill=(60, 60, 60), anchor="lm")
    for k, nm in enumerate(("SpaceInvaders.gif", "SpaceInvaders 01.gif")):
        yy = iy + 32 + k * 20
        check(d, zx + 8, yy - 8, 16)
        d.text((zx + 34, yy), nm, font=F(ARIAL_B, 15), fill=(0, 0, 0), anchor="lm")
    d.rectangle([zx, iy + 66, zx + zw, iy + 84], fill=(230, 230, 230))
    d.text((zx + 6, iy + 75), t["tk_h2"], font=F(ARIAL_B, 13), fill=(60, 60, 60), anchor="lm")
    check(d, zx + 8, iy + 92, 16, on=False)
    d.text((zx + 34, iy + 100), "ARCADE_SpaceInvaders02.gif", font=F(ARIAL_B, 15), fill=(0, 0, 0), anchor="lm")
    # ce que permet l'onglet
    fx = zx + zw + 22
    m.bullets(d, fx, iy + 4, tx + tw - fx - 14, t["tk_feat"], size=17, dot=CYAN)
    m.footer(d, t)
    return bg


def main():
    langs = [sys.argv[1]] if len(sys.argv) > 1 else ["fr", "en", "es"]
    os.makedirs(m.OUT, exist_ok=True)
    for lang in langs:
        p = os.path.join(m.OUT, "plaquette_17_gifs_jeux_%s.png" % lang)
        build(lang).save(p)
        print(p)


if __name__ == "__main__":
    main()
