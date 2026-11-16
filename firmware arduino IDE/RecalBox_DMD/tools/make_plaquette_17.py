# -*- coding: utf-8 -*-
# make_plaquette_17.py -- plaquette publicitaire n°17 : GIFS DES JEUX (le DMD joue le GIF qui porte le nom du jeu lance ; dossier /gifs_jeux ; boite a outils > Personnalisation > Gestion des GIFs).
# 1920x1080, FR / EN / ES, meme charte que les plaquettes 6 a 16 (fonctions de make_plaquettes_9_10.py). Rendus SIMULES (panneaux 128x32 en points ; sprite dessine par le script,
# aucune image tierce).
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
  badge1="NOUVEAUTÉ — GIFS DES JEUX", badge2=m.FREE["fr"], title="LE GIF DE VOTRE JEU",
  sub="Le DMD joue le GIF qui porte le nom du jeu lancé — tout se gère depuis la boîte à outils", foot=m.FOOT["fr"],
  game="ALIEN STORM", ingame="EN JEU", pan="PANNEAU 128×32", sd="CARTE SD", pi="RASPBERRY PI · WI-FI", folder="/gifs_jeux", film="LE GIF, IMAGE PAR IMAGE", rec="RECALBOX",
  boxes=[("LE NOM DU GIF = LE TITRE", "ARCADE_AlienStorm03.gif joue pour Alien Storm, pas pour Alien. Aucune liste à tenir à jour : le titre suffit."),
         ("VOTRE DOSSIER /gifs_jeux", "Importez un GIF (converti en 128×32, aperçu LED) ou « Ajout auto » : tous les GIFs sûrs copiés d'un coup. Vos originaux ne sont jamais touchés."),
         ("SD OU PI, EN WI-FI", "Boîte à outils › Personnalisation › Gestion des GIFs : jeux, cases à cocher, exclusions par jeu. Carte SD du DMD, ou Raspberry Pi en Wi-Fi.")],
  also="ET AUSSI", also_t=["Aperçu LED fidèle avec réglage de luminosité  ·  Filtre et colonne « Copié dans /gifs_jeux »  ·  Aide au survol des boutons", "Remplacement de logo : l'aperçu joue le GIF en boucle  ·  Interface en 3 langues, aux couleurs de vos thèmes"]),
 "en": dict(
  badge1="WHAT'S NEW — GAME GIFS", badge2=m.FREE["en"], title="YOUR GAME'S OWN GIF",
  sub="The DMD plays the GIF named after the game being played — all managed from the toolkit", foot=m.FOOT["en"],
  game="ALIEN STORM", ingame="IN GAME", pan="128×32 PANEL", sd="SD CARD", pi="RASPBERRY PI · WI-FI", folder="/gifs_jeux", film="THE GIF, FRAME BY FRAME", rec="RECALBOX",
  boxes=[("GIF NAME = GAME TITLE", "ARCADE_AlienStorm03.gif plays for Alien Storm, not for Alien. No list to maintain: the title is enough."),
         ("YOUR /gifs_jeux FOLDER", "Import a GIF (converted to 128×32, LED preview) or use “Auto add”: every sure GIF copied at once. Your originals are never touched."),
         ("SD OR PI, OVER WI-FI", "Toolkit › Customize › Game GIFs: games, tick boxes, per-game exclusions. The DMD's SD card, or a Raspberry Pi over Wi-Fi.")],
  also="ALSO", also_t=["Faithful LED preview with brightness control  ·  “Copied into /gifs_jeux” filter and column  ·  Hover help on every button", "Logo replacement: the preview now loops the GIF  ·  Interface in 3 languages, in your theme colours"]),
 "es": dict(
  badge1="NOVEDAD — GIFS DE LOS JUEGOS", badge2=m.FREE["es"], title="EL GIF DE TU JUEGO",
  sub="El DMD reproduce el GIF que lleva el nombre del juego en curso — todo se gestiona desde la caja de herramientas", foot=m.FOOT["es"],
  game="ALIEN STORM", ingame="EN JUEGO", pan="PANEL 128×32", sd="TARJETA SD", pi="RASPBERRY PI · WI-FI", folder="/gifs_jeux", film="EL GIF, IMAGEN A IMAGEN", rec="RECALBOX",
  boxes=[("NOMBRE DEL GIF = TÍTULO", "ARCADE_AlienStorm03.gif suena para Alien Storm, no para Alien. Ninguna lista que mantener: basta el título."),
         ("TU CARPETA /gifs_jeux", "Importa un GIF (convertido a 128×32, vista LED) o usa «Añadir auto»: todos los GIFs seguros copiados de una vez. Tus originales nunca se tocan."),
         ("SD O PI, POR WI-FI", "Caja de herramientas › Personalización › Gestión de GIFs: juegos, casillas, exclusiones por juego. Tarjeta SD del DMD o Raspberry Pi por Wi-Fi.")],
  also="Y TAMBIÉN", also_t=["Vista LED fiel con control de brillo  ·  Filtro y columna «Copiado en /gifs_jeux»  ·  Ayuda al pasar el ratón por cada botón", "Reemplazo de logo: la vista previa reproduce el GIF en bucle  ·  Interfaz en 3 idiomas, con los colores de tus temas"]),
}

# sprite (invader 11x8) : deux positions des pattes pour l'animation
_A = ["..#.....#..", "...#...#...", "..#######..", ".##.###.##.", "###########", "#.#######.#", "#.#.....#.#", "...##.##..."]
_B = ["..#.....#..", "#..#...#..#", "#.#######.#", "###.###.###", "###########", ".#########.", "..#.....#..", ".#.......#."]


def sprite_screen(frame, pitch=5, x_off=0):
    """Panneau 128x32 en points : un envahisseur (2 poses) qui traverse, quelques etoiles. Rendu simule, dessine par le script."""
    img = Image.new("RGB", (128 * pitch, 32 * pitch), (6, 6, 8))
    dd = ImageDraw.Draw(img)

    def dot(x, y, col):
        if 0 <= x < 128 and 0 <= y < 32:
            if pitch < 4:                              # petits pas : un carre par point (une ellipse de 1-2 px n'est pas valide)
                dd.rectangle([x * pitch, y * pitch, x * pitch + pitch - 2, y * pitch + pitch - 2], fill=col)
            else:
                dd.ellipse([x * pitch + 1, y * pitch + 1, x * pitch + pitch - 2, y * pitch + pitch - 2], fill=col)
    for y in range(32):
        for x in range(128):
            dot(x, y, (20, 20, 24))
    for sx, sy in ((10, 5), (30, 24), (52, 9), (78, 27), (101, 6), (118, 20), (66, 3), (22, 14)):
        dot(sx, sy, (120, 120, 150))
    pat = _A if frame % 2 == 0 else _B
    ox, oy = 10 + x_off, 12
    for r, row in enumerate(pat):
        for c, ch in enumerate(row):
            if ch == "#":
                for k in range(2):                    # sprite agrandi x2
                    for l in range(2):
                        dot(ox + c * 2 + k, oy - 4 + r * 2 + l, (60, 255, 90))
    # tir
    for yy in range(26, 31):
        dot(64 + x_off // 2, yy, (255, 224, 60))
    return img


def arrow(d, x0, y0, x1, y1, col):
    d.line([(x0, y0), (x1 - 14, y1)], fill=col, width=7)
    d.polygon([(x1, y1), (x1 - 24, y1 - 14), (x1 - 24, y1 + 14)], fill=col)


def build(lang):
    t = T[lang]
    bg, d = m.canvas(t)
    top, left, full = 278, 72, 1776
    ph = 436
    m.panel(d, left, top, full, ph, t["ingame"] + " : " + t["game"], AMBER)
    # Recalbox (gauche)
    rx, ry, rw, rh = left + 50, top + 120, 300, 190
    d.rounded_rectangle([rx, ry, rx + rw, ry + rh], radius=14, fill=(46, 24, 14), outline=ORANGE, width=3)
    d.text((rx + rw / 2, ry + 36), t["rec"], font=F(BLACK, 30), fill=ORANGE, anchor="mm")
    d.rectangle([rx + 30, ry + 70, rx + rw - 30, ry + 140], fill=(10, 10, 14), outline=PANEL_LN)
    d.text((rx + rw / 2, ry + 105), t["game"], font=F(MONO_B, 26), fill=(255, 224, 60), anchor="mm")
    cw = int(d.textlength(t["ingame"], font=F(MONO_B, 15))) + 20
    d.rectangle([rx + rw / 2 - cw / 2, ry + 154, rx + rw / 2 + cw / 2, ry + 178], fill=GREEN)
    d.text((rx + rw / 2, ry + 166), t["ingame"], font=F(MONO_B, 15), fill=(10, 30, 10), anchor="mm")
    # grand panneau : le GIF joue
    sx, sy = left + 640, top + 60
    scr = sprite_screen(0, 5, 0)
    d.rectangle([sx - 6, sy - 6, sx + scr.width + 6, sy + scr.height + 6], fill=(30, 30, 36), outline=PANEL_LN, width=2)
    bg.paste(scr, (sx, sy))
    arrow(d, rx + rw + 12, ry + 95, sx - 22, sy + 80, GREEN)
    # pellicule : 4 images du meme GIF
    fy = sy + scr.height + 112
    d.text((sx, fy - 30), t["film"], font=F(MONO_B, 16), fill=AMBER)
    fw = 128 * 2
    for i in range(4):
        fr = sprite_screen(i, 2, x_off=i * 6)
        fx = sx + i * (fw + 24)
        d.rectangle([fx - 3, fy - 3, fx + fr.width + 3, fy + fr.height + 3], fill=(30, 30, 36), outline=PANEL_LN, width=2)
        bg.paste(fr, (fx, fy))
    # sources a droite : carte SD et Raspberry Pi
    lx = sx + 128 * 5 + 44
    m.draw_sd(d, lx, sy - 4, 0.9, label="DMD")
    d.text((lx + 130, sy + 14), t["sd"], font=F(BLACK, 22), fill=CYAN)
    d.text((lx + 130, sy + 48), t["folder"], font=F(MONO_B, 17), fill=DIM)
    m.draw_pi(d, lx, sy + 92, 0.9)
    d.text((lx + 160, sy + 108), t["pi"], font=F(BLACK, 20), fill=GREEN)
    d.text((lx + 160, sy + 142), t["folder"], font=F(MONO_B, 17), fill=DIM)
    # trois encarts
    by = top + ph + 16
    gx = 24
    bw = (full - 2 * gx) // 3
    for i, (h1, body) in enumerate(t["boxes"]):
        m.small_box(d, left + i * (bw + gx), by, bw, 150, h1, body, (CYAN, GREEN, AMBER)[i], 21)
    # et aussi
    wy = by + 150 + 18
    d.rectangle([left, wy, left + full, wy + 84], fill=(30, 16, 10), outline=PANEL_LN, width=2)
    cw = int(d.textlength(t["also"], font=F(MONO_B, 16))) + 24
    d.rectangle([left + 12, wy + 28, left + 12 + cw, wy + 56], fill=AMBER)
    d.text((left + 12 + cw / 2, wy + 42), t["also"], font=F(MONO_B, 16), fill=(40, 20, 5), anchor="mm")
    for k, line in enumerate(t["also_t"]):
        d.text((left + 12 + cw + 20, wy + 24 + k * 36), line, font=F(ARIAL_B, 19), fill=CREAM, anchor="lm")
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
