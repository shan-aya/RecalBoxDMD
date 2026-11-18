# -*- coding: utf-8 -*-
# make_plaquette_18.py -- plaquette publicitaire n°18 : PERSONNALISATION DES LOGOS (boite a outils > onglet Personnalisation > page « Remplacement de logo »).
# 1920x1080, FR / EN / ES, meme charte que les plaquettes 6 a 17 (fonctions de make_plaquettes_9_10.py, ecrans de make_plaquette_17.py). Rendus SIMULES (panneaux 128x32 en points,
# maquette de l'onglet dessinee par le script ; titre de jeu fictif, aucune image tierce).
# Usage : python make_plaquette_18.py [fr|en|es]     Sortie : promo_assets/marketing/plaquette_18_personnalisation_<lang>.png
import os
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_plaquettes_9_10 as m  # noqa: E402
import make_plaquette_17 as p17  # noqa: E402

F, W, H = m.F, m.W, m.H
ORANGE, CYAN, GREEN, CREAM, DIM, PANEL_LN = m.ORANGE, m.CYAN, m.GREEN, m.CREAM, m.DIM, m.PANEL_LN
AMBER = (255, 185, 60)
ARIAL_B, MONO_B = m.ARIAL_B, m.MONO_B

T = {
 "fr": dict(
  badge1="NOUVEAUTÉ — PERSONNALISATION DES LOGOS", badge2=m.FREE["fr"], title="VOS LOGOS, À VOTRE FAÇON",
  sub="Remplacez le logo de n'importe quel jeu — image, GIF animé ou carte texte — sur la carte SD ou le Raspberry Pi", foot=m.FOOT["fr"],
  game="STAR BLASTER", top_title="UN JEU SANS VISUEL, UN LOGO TROP MOCHE ? REMPLACEZ-LE PAR…",
  caps=["SANS VISUEL", "UNE IMAGE FIXE", "UN GIF ANIMÉ", "UNE CARTE TEXTE"],
  tab_title="BOÎTE À OUTILS › ONGLET PERSONNALISATION", cols=("Jeu", "État"), states=("OK", "Sans visuel", "Carte texte", "Perso"),
  prev=("Existant", "Remplaçant", "Original"), btns=("Choisir un remplaçant", "Carte texte", "Valider", "Annuler (3)"), multi="3 jeux sélectionnés",
  right_title="SIMPLE ET SÛR",
  bullets=["Sélection multiple (Ctrl ou Maj + clic) : une carte texte ou un « Annuler » pour tout un groupe de jeux", "Annuler : retour à la version précédente, puis au logo d'origine — rien n'est jamais perdu", "Image, GIF animé (ou une seule image du GIF) ou carte texte avec le nom du jeu", "Carte SD du DMD ou Raspberry Pi en Wi-Fi : les mêmes gestes"],
  boxes=[("REMETTRE EN ÉTAT", "Après un nouveau scrape ou le Mode 1 : Outils › Remettre en état réécrit tous vos logos d'un clic."),
         ("SAUVEGARDE EN ZIP", "Outils › Sauvegarder toutes mes personnalisations : un seul zip, que la restauration relit."),
         ("ORIGINAUX CONSERVÉS", "Le logo d'origine de chaque jeu est gardé : « Annuler » le rend à tout moment.")]),
 "en": dict(
  badge1="WHAT'S NEW — LOGO CUSTOMIZATION", badge2=m.FREE["en"], title="YOUR LOGOS, YOUR WAY",
  sub="Replace any game's logo — picture, animated GIF or text card — on the SD card or the Raspberry Pi", foot=m.FOOT["en"],
  game="STAR BLASTER", top_title="A GAME WITH NO PICTURE, OR A LOGO YOU DISLIKE? REPLACE IT WITH…",
  caps=["NO PICTURE", "A STILL IMAGE", "AN ANIMATED GIF", "A TEXT CARD"],
  tab_title="TOOLKIT › CUSTOMIZE TAB", cols=("Game", "State"), states=("OK", "No picture", "Text card", "Custom"),
  prev=("Existing", "Replacement", "Original"), btns=("Choose a replacement", "Text card", "Validate", "Cancel (3)"), multi="3 games selected",
  right_title="SIMPLE AND SAFE",
  bullets=["Multiple selection (Ctrl or Shift + click): one text card or one “Cancel” for a whole group of games", "Cancel: back to the previous version, then to the original logo — nothing is ever lost", "Picture, animated GIF (or a single frame of the GIF) or a text card with the game's name", "DMD SD card or Raspberry Pi over Wi-Fi: the same gestures"],
  boxes=[("RESTORE IN ONE CLICK", "After a new scrape or Mode 1: Tools › Restore my logos rewrites all your logos at once."),
         ("ZIP BACKUP", "Tools › Back up all my customizations: a single zip that the restore reads back."),
         ("ORIGINALS KEPT", "Each game's original logo is kept: “Cancel” gives it back at any time.")]),
 "es": dict(
  badge1="NOVEDAD — PERSONALIZACIÓN DE LOGOS", badge2=m.FREE["es"], title="TUS LOGOS, A TU MANERA",
  sub="Sustituye el logo de cualquier juego — imagen, GIF animado o tarjeta de texto — en la tarjeta SD o la Raspberry Pi", foot=m.FOOT["es"],
  game="STAR BLASTER", top_title="¿UN JUEGO SIN IMAGEN, O UN LOGO QUE NO TE GUSTA? SUSTITÚYELO POR…",
  caps=["SIN IMAGEN", "UNA IMAGEN FIJA", "UN GIF ANIMADO", "UNA TARJETA DE TEXTO"],
  tab_title="CAJA DE HERRAMIENTAS › PESTAÑA PERSONALIZACIÓN", cols=("Juego", "Estado"), states=("OK", "Sin imagen", "Tarjeta texto", "Perso"),
  prev=("Existente", "Reemplazo", "Original"), btns=("Elegir un reemplazo", "Tarjeta de texto", "Validar", "Cancelar (3)"), multi="3 juegos seleccionados",
  right_title="SENCILLO Y SEGURO",
  bullets=["Selección múltiple (Ctrl o Mayús + clic): una tarjeta de texto o un «Cancelar» para todo un grupo de juegos", "Cancelar: vuelve a la versión anterior y luego al logo original — nunca se pierde nada", "Imagen, GIF animado (o un solo fotograma del GIF) o tarjeta de texto con el nombre del juego", "Tarjeta SD del DMD o Raspberry Pi por Wi-Fi: los mismos gestos"],
  boxes=[("RESTAURAR DE UN CLIC", "Tras un nuevo scrape o el Modo 1: Herramientas › Restaurar mis logos reescribe todos tus logos."),
         ("COPIA EN ZIP", "Herramientas › Guardar todas mis personalizaciones: un solo zip que la restauración vuelve a leer."),
         ("ORIGINALES CONSERVADOS", "Se guarda el logo original de cada juego: «Cancelar» lo devuelve en cualquier momento.")]),
}


def logo_screen(text, pitch):
    """Logo fixe fictif : texte jaune a double contour sur fond sombre (rendu simule)."""
    img, dd, dot = p17._grid(5)
    tt = m.led_text(text, 14, 5, (255, 224, 60))
    if tt.width > 590:
        tt = m.led_text(text, 11, 5, (255, 224, 60))
    img.paste(tt, ((img.width - tt.width) // 2, (img.height - tt.height) // 2 - 10), tt)
    for x in range(8, 120):                                    # filet colore sous le logo
        for y in (25, 26):
            dot(x, y, (255, 90, 40))
    return img.resize((128 * pitch, 32 * pitch), Image.LANCZOS)


def nopic_screen(pitch):
    img, dd, dot = p17._grid(5)
    tt = m.led_text("?", 14, 5, (110, 110, 130))
    img.paste(tt, ((img.width - tt.width) // 2, (img.height - tt.height) // 2), tt)
    return img.resize((128 * pitch, 32 * pitch), Image.LANCZOS)


def build(lang):
    t = T[lang]
    bg, d = m.canvas(t)
    left, full = 72, 1776
    # --- 1) un jeu sans visuel -> quatre rendus possibles
    top, ph = 278, 232
    m.panel(d, left, top, full, ph, t["top_title"], AMBER)
    pitch = 3
    pw = 128 * pitch
    gap = (full - 2 * 40 - 4 * pw) // 3
    px = [left + 40 + i * (pw + gap) for i in range(4)]
    py = top + 62
    screens = [nopic_screen(pitch), logo_screen(t["game"], pitch), p17.sprite_screen(0, pitch), p17.text_screen(t["game"], (255, 255, 255), pitch)]
    cols = (DIM, AMBER, GREEN, CYAN)
    for i in range(4):
        sc = screens[i]
        d.rectangle([px[i] - 6, py - 6, px[i] + pw + 6, py + sc.height + 6], fill=(30, 30, 36), outline=cols[i], width=3)
        bg.paste(sc, (px[i], py))
        d.text((px[i] + pw / 2, py + sc.height + 30), t["caps"][i], font=F(MONO_B, 20), fill=cols[i], anchor="mm")
    for i in range(3):
        p17.arrow(d, px[i] + pw + 8, py + 48, px[i + 1] - 10, py + 48, GREEN, w=5)
    # GIF anime : deuxieme pose en filigrane (petite vignette)
    th = p17.sprite_screen(1, 4).resize((128, 32), Image.LANCZOS)
    d.rectangle([px[2] + pw - 128 - 6, py + sc.height - 32 - 10, px[2] + pw - 4, py + sc.height - 4], fill=(30, 30, 36), outline=GREEN, width=2)
    bg.paste(th, (px[2] + pw - 128 - 2, py + sc.height - 32 - 6))
    # --- 2) maquette de l'onglet + « simple et sur »
    y0, h2 = top + ph + 14, 262
    tw = 1200
    m.panel(d, left, y0, tw, h2, t["tab_title"], CYAN)
    iy = y0 + 44
    lx, lw = left + 18, 330
    d.rectangle([lx, iy, lx + lw, iy + 142], fill=(250, 250, 250), outline=PANEL_LN)
    d.rectangle([lx, iy, lx + lw, iy + 22], fill=(210, 210, 214))
    d.text((lx + 8, iy + 11), t["cols"][0], font=F(ARIAL_B, 14), fill=(30, 30, 30), anchor="lm")
    d.text((lx + lw - 70, iy + 11), t["cols"][1], font=F(ARIAL_B, 14), fill=(30, 30, 30), anchor="mm")
    rows = (("Star Blaster", t["states"][3], (30, 90, 200), True), ("Space Racer", t["states"][2], (210, 120, 0), True), ("Moon Patrol X", t["states"][1], (200, 50, 50), True),
            ("Pixel Quest", t["states"][0], (30, 140, 60), False), ("Neon Rally", t["states"][0], (30, 140, 60), False))
    for k, (g, st, col, sel) in enumerate(rows):
        yy = iy + 36 + k * 22
        if sel:
            d.rectangle([lx + 1, yy - 11, lx + lw - 1, yy + 10], fill=(200, 220, 250))
        d.text((lx + 8, yy), g, font=F(ARIAL_B, 15), fill=(20, 20, 20), anchor="lm")
        d.text((lx + lw - 70, yy), st, font=F(ARIAL_B, 14), fill=col, anchor="mm")
    d.text((lx + lw / 2, iy + 158), t["multi"], font=F(ARIAL_B, 15), fill=CYAN, anchor="mm")
    # trois apercus : existant / remplacant / original
    ppitch = 2
    ppw = 128 * ppitch
    pxs = left + 18 + lw + 22
    shots = [nopic_screen(ppitch), logo_screen(t["game"], ppitch), p17.text_screen(t["game"], (255, 255, 255), ppitch)]
    for i in range(3):
        sx = pxs + i * (ppw + 14)
        d.rectangle([sx - 4, iy - 4, sx + ppw + 4, iy + 64 + 4], fill=(30, 30, 36), outline=(AMBER if i == 1 else PANEL_LN), width=2)
        bg.paste(shots[i], (sx, iy))
        d.text((sx + ppw / 2, iy + 86), t["prev"][i], font=F(ARIAL_B, 16), fill=CREAM, anchor="mm")
    # boutons de la page
    bx = pxs
    for k, lab in enumerate(t["btns"]):
        wbtn = 172 if k == 0 else 128
        colr = (255, 255, 255) if k in (0, 1) else ((0, 208, 132) if k == 2 else (255, 92, 92))
        d.rounded_rectangle([bx, iy + 116, bx + wbtn, iy + 150], radius=6, fill=colr, outline=(40, 40, 46), width=2)
        d.text((bx + wbtn / 2, iy + 133), lab, font=F(ARIAL_B, 14), fill=(0, 0, 0), anchor="mm")
        bx += wbtn + 10
    ux = left + tw + 24
    uw = full - tw - 24
    m.panel(d, ux, y0, uw, h2, t["right_title"], GREEN)
    m.bullets(d, ux + 20, y0 + 52, uw - 40, t["bullets"], size=19, dot=GREEN)
    # --- 3) trois encadres
    by, bh = y0 + h2 + 12, 162
    bw = (full - 2 * 20) // 3
    for i in range(3):
        m.small_box(d, left + i * (bw + 20), by, bw, bh, t["boxes"][i][0], t["boxes"][i][1], (AMBER, CYAN, GREEN)[i], 21)
    m.footer(d, t)
    return bg


def main():
    langs = [sys.argv[1]] if len(sys.argv) > 1 else ["fr", "en", "es"]
    os.makedirs(m.OUT, exist_ok=True)
    for lang in langs:
        p = os.path.join(m.OUT, "plaquette_18_personnalisation_%s.png" % lang)
        build(lang).save(p)
        print(p)


if __name__ == "__main__":
    main()
