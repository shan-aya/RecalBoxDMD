# -*- coding: utf-8 -*-
# make_plaquette_16.py -- plaquette publicitaire n°16 : PLUSIEURS DMD SUR UNE MEME RECALBOX (scripts Recalbox v10) + clin d'oeil widget (ping-pong des recompenses, horloges sans nom).
# 1920x1080, FR / EN / ES, meme charte que les plaquettes 6 a 15 (fonctions de make_plaquettes_9_10.py). Rendus SIMULES (schema dessine, panneaux 128x32 en points).
# Usage : python make_plaquette_16.py [fr|en|es]     Sortie : promo_assets/marketing/plaquette_16_multidmd_<lang>.png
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
  badge1="NOUVEAUTÉ — PLUSIEURS DMD, UNE RECALBOX", badge2=m.FREE["fr"], title="2 DMD · 1 RECALBOX",
  sub="Un ESP32 et un Raspberry Pi affichent la même Recalbox en même temps", foot=m.FOOT["fr"],
  rb="RECALBOX", rb_game="PAC-MAN", pan="PANNEAU 128×32", esp="DMD ESP32", pi="DMD RASPBERRY PI", same="LE MÊME JEU, EN MÊME TEMPS",
  boxes=[("CHACUN CHOISIT SA RECALBOX", "Dans la page web de chaque DMD : sa liste d'adresses Recalbox et sa cible. Avec 2 Recalbox et 2 DMD, chacun suit la sienne."),
         ("UNE ADRESSE, PLUSIEURS DMD", "Tout DMD qui s'annonce à une Recalbox est alimenté par elle : marquee, scores, succès, widgets. Un DMD muet depuis 2 min est retiré."),
         ("À FAIRE UNE SEULE FOIS", "Relancez le Mode 9 de la boîte à outils : il installe les scripts Recalbox version 10. Rien d'autre à régler.")],
  also="ET AUSSI", also_t=["Liquide : un objet flotte dans le bac (canard, Benchy, ballon de plage, Poké Ball, requin)  ·  Récompenses : le texte trop long fait l'aller-retour", "Horloges sans nom de thème  ·  Aide et onglet Diagnostic du toolkit à jour  ·  Téléchargements SD plus fiables"]),
 "en": dict(
  badge1="WHAT'S NEW — SEVERAL DMDs, ONE RECALBOX", badge2=m.FREE["en"], title="2 DMDs · 1 RECALBOX",
  sub="An ESP32 and a Raspberry Pi show the same Recalbox at the same time", foot=m.FOOT["en"],
  rb="RECALBOX", rb_game="PAC-MAN", pan="128×32 PANEL", esp="ESP32 DMD", pi="RASPBERRY PI DMD", same="THE SAME GAME, AT THE SAME TIME",
  boxes=[("EACH ONE PICKS ITS RECALBOX", "In each DMD's web page: its Recalbox address list and its target. With 2 Recalbox and 2 DMDs, each follows its own."),
         ("ONE ADDRESS, SEVERAL DMDs", "Every DMD that announces itself to a Recalbox is fed by it: marquee, scores, achievements, widgets. A DMD silent for 2 min is dropped."),
         ("DO IT ONCE", "Re-run the toolkit's Mode 9: it installs the version 10 Recalbox scripts. Nothing else to set up.")],
  also="ALSO", also_t=["Liquid: an object floats in the tank (duck, Benchy, beach ball, Poké Ball, shark)  ·  Rewards: a text that is too long now scrolls back and forth", "Clocks without a theme name  ·  Toolkit help and Diagnostic tab up to date  ·  More reliable SD downloads"]),
 "es": dict(
  badge1="NOVEDAD — VARIOS DMD, UNA RECALBOX", badge2=m.FREE["es"], title="2 DMD · 1 RECALBOX",
  sub="Un ESP32 y una Raspberry Pi muestran la misma Recalbox a la vez", foot=m.FOOT["es"],
  rb="RECALBOX", rb_game="PAC-MAN", pan="PANEL 128×32", esp="DMD ESP32", pi="DMD RASPBERRY PI", same="EL MISMO JUEGO, A LA VEZ",
  boxes=[("CADA UNO ELIGE SU RECALBOX", "En la página web de cada DMD: su lista de direcciones Recalbox y su objetivo. Con 2 Recalbox y 2 DMD, cada uno sigue la suya."),
         ("UNA DIRECCIÓN, VARIOS DMD", "Todo DMD que se anuncia a una Recalbox es alimentado por ella: marquesina, marcadores, logros, widgets. Un DMD callado 2 min se retira."),
         ("SE HACE UNA SOLA VEZ", "Vuelve a ejecutar el Modo 9 de la caja de herramientas: instala los scripts Recalbox versión 10. Nada más que ajustar.")],
  also="Y TAMBIÉN", also_t=["Líquido: un objeto flota en la cubeta (pato, Benchy, balón de playa, Poké Ball, tiburón)  ·  Recompensas: el texto demasiado largo va y vuelve", "Relojes sin nombre de tema  ·  Ayuda y pestaña Diagnóstico de la caja de herramientas al día  ·  Descargas a la SD más fiables"]),
}


def led_screen(text, color, pitch=5):
    """Panneau 128x32 en points (pitch px par point), texte centre."""
    img = Image.new("RGB", (128 * pitch, 32 * pitch), (6, 6, 8))
    dd = ImageDraw.Draw(img)
    for y in range(32):
        for x in range(128):
            dd.ellipse([x * pitch + 1, y * pitch + 1, x * pitch + pitch - 2, y * pitch + pitch - 2], fill=(20, 20, 24))
    t = m.led_text(text, 20, pitch, color)
    img.paste(t, ((img.width - t.width) // 2, (img.height - t.height) // 2), t)
    return img


def draw_esp(d, x, y, s=1.0):
    d.rounded_rectangle([x, y, x + 150 * s, y + 96 * s], radius=int(6 * s), fill=(30, 60, 150), outline=CYAN, width=2)
    d.rectangle([x + 40 * s, y + 20 * s, x + 110 * s, y + 62 * s], fill=(170, 170, 178))
    d.text((x + 75 * s, y + 41 * s), "ESP32", font=F(MONO_B, max(9, int(14 * s))), fill=(30, 30, 40), anchor="mm")
    for i in range(14):
        d.rectangle([x + (10 + i * 9) * s, y + 4 * s, x + (13 + i * 9) * s, y + 12 * s], fill=(230, 190, 60))
        d.rectangle([x + (10 + i * 9) * s, y + 84 * s, x + (13 + i * 9) * s, y + 92 * s], fill=(230, 190, 60))


def arrow(d, x0, y0, x1, y1, col):
    d.line([(x0, y0), (x1 - 14, y1)], fill=col, width=7)
    d.polygon([(x1, y1), (x1 - 24, y1 - 14), (x1 - 24, y1 + 14)], fill=col)


def build(lang):
    t = T[lang]
    bg, d = m.canvas(t)
    top, left, full = 278, 72, 1776
    ph = 436
    m.panel(d, left, top, full, ph, t["same"], AMBER)
    # Recalbox (gauche)
    rx, ry, rw, rh = left + 50, top + 150, 300, 190
    d.rounded_rectangle([rx, ry, rx + rw, ry + rh], radius=14, fill=(46, 24, 14), outline=ORANGE, width=3)
    d.text((rx + rw / 2, ry + 36), t["rb"], font=F(BLACK, 30), fill=ORANGE, anchor="mm")
    d.rectangle([rx + 40, ry + 70, rx + rw - 40, ry + 140], fill=(10, 10, 14), outline=PANEL_LN)
    d.text((rx + rw / 2, ry + 105), t["rb_game"], font=F(MONO_B, 28), fill=(255, 224, 60), anchor="mm")
    d.text((rx + rw / 2, ry + 166), "192.168.x.x", font=F(MONO_B, 18), fill=DIM, anchor="mm")
    # deux panneaux
    sx = left + 640
    ys = (top + 54, top + 238)
    for yy, lab, col in ((ys[0], t["esp"], CYAN), (ys[1], t["pi"], GREEN)):
        scr = led_screen(t["rb_game"], (255, 224, 60))
        d.rectangle([sx - 6, yy - 6, sx + scr.width + 6, yy + scr.height + 6], fill=(30, 30, 36), outline=PANEL_LN, width=2)
        bg.paste(scr, (sx, yy))
    # fleches
    arrow(d, rx + rw + 12, ry + 62, sx - 22, ys[0] + 80, GREEN)
    arrow(d, rx + rw + 12, ry + 128, sx - 22, ys[1] + 80, GREEN)
    # legendes (droite)
    lx = sx + 128 * 5 + 44
    draw_esp(d, lx, ys[0] + 6, 0.9)
    d.text((lx + 160, ys[0] + 30), t["esp"], font=F(BLACK, 22), fill=CYAN)
    d.text((lx + 160, ys[0] + 66), t["pan"], font=F(MONO_B, 16), fill=DIM)
    m.draw_pi(d, lx, ys[1] + 6, 0.9)
    d.text((lx + 160, ys[1] + 30), t["pi"], font=F(BLACK, 22), fill=GREEN)
    d.text((lx + 160, ys[1] + 66), t["pan"], font=F(MONO_B, 16), fill=DIM)
    # trois encarts
    by = top + ph + 16
    gx = 24
    bw = (full - 2 * gx) // 3
    for i, (h1, body) in enumerate(t["boxes"]):
        m.small_box(d, left + i * (bw + gx), by, bw, 150, h1, body, (CYAN, GREEN, AMBER)[i], 21)
    # clin d'oeil widget (bandeau discret)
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
        p = os.path.join(m.OUT, "plaquette_16_multidmd_%s.png" % lang)
        build(lang).save(p)
        print(p)


if __name__ == "__main__":
    main()
