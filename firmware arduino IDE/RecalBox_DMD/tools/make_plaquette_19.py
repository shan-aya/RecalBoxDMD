# -*- coding: utf-8 -*-
# make_plaquette_19.py -- plaquette publicitaire n°19 : COULEURS DE LA DALLE, CANAL STABLE/ALPHA, PAGE REGLAGES (firmware 4.23 stable / 4.31 alpha, demon Pi 3.84 / 3.95).
# 1920x1080, FR / EN / ES, meme charte que les plaquettes 6 a 18 (fonctions de make_plaquettes_9_10.py, ecrans de make_plaquette_17.py). Rendus SIMULES (panneau 128x32 en points,
# maquette de la page Reglages dessinee par le script ; aucune image tierce).
# Usage : python make_plaquette_19.py [fr|en|es]     Sortie : promo_assets/marketing/plaquette_19_couleurs_reglages_<lang>.png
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
ORDERS = ("RGB", "RBG", "GRB", "GBR", "BRG", "BGR")

T = {
 "fr": dict(
  badge1="NOUVEAUTÉ — COULEURS ET RÉGLAGES", badge2=m.FREE["fr"], title="DES COULEURS JUSTES, DES RÉGLAGES CLAIRS",
  sub="Ordre des couleurs de la dalle, canal stable ou alpha et page Réglages remise en ordre — DMD ESP32 et Raspberry Pi", foot=m.FOOT["fr"],
  top_title="LE ROUGE S'AFFICHE EN VERT OU EN BLEU ? CHOISISSEZ L'ORDRE DE VOTRE DALLE",
  cap_bad="AVANT : couleurs inversées", cap_ok="APRÈS : ordre GRB", cap_pick="Ordre des couleurs", names=("ROUGE", "VERT", "BLEU"),
  page_title="PAGE RÉGLAGES — MÊME PAGE SUR ESP32 ET RASPBERRY PI",
  sec_chan="Canal du firmware", cur="Canal actuel", btn_chan="Passer au canal STABLE…",
  sec_disp="Affichage", rgb="Ordre des couleurs", btn_rgb="Appliquer et redémarrer", bright="Luminosité (%)",
  sec_boot="Démarrage et modes", boot=("Démarrage silencieux", "Mode Pinball (VPX)", "Alertes RetroAchievements"),
  right_title="CE QUI CHANGE POUR VOUS",
  bullets=["Six ordres au choix (RGB, RBG, GRB, GBR, BRG, BGR) : le DMD redémarre et la dalle s'affiche enfin dans les bonnes couleurs", "Un bouton pour passer du canal stable au canal alpha de test — et revenir — sans rien flasher", "Réglages regroupés : affichage, démarrage et modes, canal du firmware", "Même page sur le DMD ESP32 et sur le Raspberry Pi"],
  boxes=[("CANAL STABLE OU ALPHA", "Le build est verrouillé sur son canal ; le bouton de la page Réglages télécharge et installe l'autre canal."),
         ("CONFIG PLUS SÛRE", "Une écriture ratée ne peut plus vider les réglages : copie de secours et restauration automatique au démarrage."),
         ("ESP32 + RASPBERRY PI", "Firmware 4.23 stable / 4.31 alpha et démon Pi 3.84 / 3.95 : mêmes fonctions des deux côtés.")]),
 "en": dict(
  badge1="WHAT'S NEW — COLOURS AND SETTINGS", badge2=m.FREE["en"], title="RIGHT COLOURS, CLEARER SETTINGS",
  sub="Panel colour order, stable or alpha channel and a tidied Settings page — ESP32 DMD and Raspberry Pi", foot=m.FOOT["en"],
  top_title="RED SHOWS AS GREEN OR BLUE? PICK YOUR PANEL'S COLOUR ORDER",
  cap_bad="BEFORE: swapped colours", cap_ok="AFTER: GRB order", cap_pick="Colour order", names=("RED", "GREEN", "BLUE"),
  page_title="SETTINGS PAGE — SAME PAGE ON ESP32 AND RASPBERRY PI",
  sec_chan="Firmware channel", cur="Current channel", btn_chan="Switch to channel STABLE…",
  sec_disp="Display", rgb="Colour order", btn_rgb="Apply and restart", bright="Brightness (%)",
  sec_boot="Startup and modes", boot=("Silent startup", "Pinball mode (VPX)", "RetroAchievements alerts"),
  right_title="WHAT CHANGES FOR YOU",
  bullets=["Six orders to choose from (RGB, RBG, GRB, GBR, BRG, BGR): the DMD restarts and the panel finally shows the right colours", "One button to switch from the stable channel to the alpha test channel — and back — with nothing to flash", "Settings grouped: display, startup and modes, firmware channel", "Same page on the ESP32 DMD and on the Raspberry Pi"],
  boxes=[("STABLE OR ALPHA CHANNEL", "The build is locked to its channel; the Settings button downloads and installs the other one."),
         ("SAFER CONFIG", "A failed write can no longer empty your settings: backup copy and automatic restore at startup."),
         ("ESP32 + RASPBERRY PI", "Firmware 4.23 stable / 4.31 alpha and Pi daemon 3.84 / 3.95: same features on both sides.")]),
 "es": dict(
  badge1="NOVEDAD — COLORES Y AJUSTES", badge2=m.FREE["es"], title="COLORES CORRECTOS, AJUSTES CLAROS",
  sub="Orden de colores del panel, canal estable o alfa y página Ajustes reorganizada — DMD ESP32 y Raspberry Pi", foot=m.FOOT["es"],
  top_title="¿EL ROJO SE VE VERDE O AZUL? ELIJA EL ORDEN DE COLORES DE SU PANEL",
  cap_bad="ANTES: colores invertidos", cap_ok="DESPUÉS: orden GRB", cap_pick="Orden de colores", names=("ROJO", "VERDE", "AZUL"),
  page_title="PÁGINA AJUSTES — LA MISMA EN ESP32 Y RASPBERRY PI",
  sec_chan="Canal del firmware", cur="Canal actual", btn_chan="Cambiar al canal STABLE…",
  sec_disp="Pantalla", rgb="Orden de colores", btn_rgb="Aplicar y reiniciar", bright="Brillo (%)",
  sec_boot="Arranque y modos", boot=("Arranque silencioso", "Modo Pinball (VPX)", "Alertas de RetroAchievements"),
  right_title="LO QUE CAMBIA PARA USTED",
  bullets=["Seis órdenes a elegir (RGB, RBG, GRB, GBR, BRG, BGR): el DMD se reinicia y el panel muestra por fin los colores correctos", "Un botón para pasar del canal estable al canal alfa de pruebas — y volver — sin flashear nada", "Ajustes agrupados: pantalla, arranque y modos, canal del firmware", "La misma página en el DMD ESP32 y en la Raspberry Pi"],
  boxes=[("CANAL ESTABLE O ALFA", "El build está fijado a su canal; el botón de Ajustes descarga e instala el otro."),
         ("CONFIG MÁS SEGURA", "Una escritura fallida ya no puede vaciar los ajustes: copia de seguridad y restauración automática al arrancar."),
         ("ESP32 + RASPBERRY PI", "Firmware 4.23 estable / 4.31 alfa y demonio Pi 3.84 / 3.95: las mismas funciones en ambos.")]),
}


def colorbars(perm, pitch):
    """Mire de couleurs simulee ; perm = ordre applique a la dalle (ex. « GRB » : l'entree R recoit le canal G) ; « RGB » = couleurs justes."""
    img, dd, dot = p17._grid(5)
    base = ((255, 40, 40), (40, 255, 60), (60, 90, 255))
    idx = {"R": 0, "G": 1, "B": 2}
    for k in range(3):
        c = base[k]
        shown = (c[idx[perm[0]]], c[idx[perm[1]]], c[idx[perm[2]]])
        for x in range(10 + k * 40, 10 + k * 40 + 32):
            for y in range(4, 22):
                dot(x, y, shown)
    for x in range(10, 122):
        for y in (25, 26):
            dot(x, y, (255, 255, 255))
    return img.resize((128 * pitch, 32 * pitch), Image.LANCZOS)


def chip(d, x, y, label, on):
    d.rounded_rectangle([x, y, x + 96, y + 44], radius=8, fill=((0, 208, 132) if on else (36, 40, 58)), outline=((255, 255, 255) if on else PANEL_LN), width=2)
    d.text((x + 48, y + 22), label, font=F(MONO_B, 22), fill=((0, 0, 0) if on else CREAM), anchor="mm")


def btn(d, x, y, w, h, label, size=15):
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=(15, 52, 96), outline=(70, 110, 170), width=1)
    d.text((x + w / 2, y + h / 2), label, font=F(ARIAL_B, size), fill=(240, 240, 240), anchor="mm")


def build(lang):
    t = T[lang]
    bg, d = m.canvas(t)
    left, full = 72, 1776
    # --- 1) avant -> ordre -> apres
    top, ph = 278, 214
    m.panel(d, left, top, full, ph, t["top_title"], AMBER)
    pitch = 3
    pw = 128 * pitch
    py = top + 62
    bad, ok = colorbars("GRB", pitch), colorbars("RGB", pitch)
    xb = left + 40
    xo = left + full - 40 - pw
    for x, sc, col, cap in ((xb, bad, (255, 92, 92), t["cap_bad"]), (xo, ok, GREEN, t["cap_ok"])):
        d.rectangle([x - 6, py - 6, x + pw + 6, py + sc.height + 6], fill=(30, 30, 36), outline=col, width=3)
        bg.paste(sc, (x, py))
        d.text((x + pw / 2, py + sc.height + 30), cap, font=F(MONO_B, 20), fill=col, anchor="mm")
    for k, nm in enumerate(t["names"]):
        d.text((xb + 10 + k * 120 + 48, py + 14), nm, font=F(MONO_B, 14), fill=(255, 255, 255), anchor="mm")
    mid0, mid1 = xb + pw + 20, xo - 20
    cx = (mid0 + mid1) // 2
    d.text((cx, py - 4), t["cap_pick"].upper(), font=F(MONO_B, 20), fill=AMBER, anchor="mm")
    for i, o in enumerate(ORDERS):
        chip(d, cx - 3 * 52 + (i % 3) * 104 - 0, py + 18 + (i // 3) * 56, o, o == "GRB")
    p17.arrow(d, xb + pw + 8, py + 48, mid0 + 30, py + 48, GREEN, w=5)
    p17.arrow(d, mid1 - 30, py + 48, xo - 8, py + 48, GREEN, w=5)
    # --- 2) maquette de la page Reglages + « ce qui change »
    y0, h2 = top + ph + 14, 336
    tw = 1000
    m.panel(d, left, y0, tw, h2, t["page_title"], CYAN)
    px0, pw2 = left + 24, tw - 48
    yy = y0 + 50
    d.rectangle([px0, yy, px0 + pw2, y0 + h2 - 14], fill=(26, 26, 46))
    # section canal
    d.rounded_rectangle([px0 + 10, yy + 6, px0 + pw2 - 10, yy + 66], radius=8, fill=(22, 33, 62))
    d.text((px0 + 26, yy + 20), t["sec_chan"], font=F(ARIAL_B, 17), fill=(150, 170, 255), anchor="lm")
    d.text((px0 + 26, yy + 46), t["cur"], font=F(ARIAL_B, 15), fill=(200, 200, 210), anchor="lm")
    d.text((px0 + 190, yy + 46), "ALPHA (v4.31)", font=F(ARIAL_B, 16), fill=(255, 209, 70), anchor="lm")
    btn(d, px0 + 520, yy + 32, 230, 28, t["btn_chan"])
    # section affichage
    d.rounded_rectangle([px0 + 10, yy + 74, px0 + pw2 - 10, yy + 176], radius=8, fill=(22, 33, 62))
    d.text((px0 + 26, yy + 88), t["sec_disp"], font=F(ARIAL_B, 17), fill=(150, 170, 255), anchor="lm")
    d.text((px0 + 26, yy + 118), t["rgb"], font=F(ARIAL_B, 15), fill=(200, 200, 210), anchor="lm")
    d.rounded_rectangle([px0 + 190, yy + 104, px0 + 320, yy + 132], radius=5, fill=(30, 46, 84), outline=(70, 110, 170), width=1)
    d.text((px0 + 204, yy + 118), "GRB", font=F(MONO_B, 16), fill=CREAM, anchor="lm")
    btn(d, px0 + 520, yy + 104, 230, 28, t["btn_rgb"])
    d.text((px0 + 26, yy + 156), t["bright"], font=F(ARIAL_B, 15), fill=(200, 200, 210), anchor="lm")
    d.rounded_rectangle([px0 + 190, yy + 153, px0 + 700, yy + 159], radius=3, fill=(240, 240, 240))
    d.ellipse([px0 + 380, yy + 148, px0 + 394, yy + 164], fill=(30, 120, 255))
    # section demarrage
    d.rounded_rectangle([px0 + 10, yy + 184, px0 + pw2 - 10, yy + 270], radius=8, fill=(22, 33, 62))
    d.text((px0 + 26, yy + 198), t["sec_boot"], font=F(ARIAL_B, 17), fill=(150, 170, 255), anchor="lm")
    for k, lab in enumerate(t["boot"]):
        ry = yy + 220 + k * 18
        d.text((px0 + 26, ry), lab, font=F(ARIAL_B, 15), fill=(200, 200, 210), anchor="lm")
        d.rounded_rectangle([px0 + 330, ry - 7, px0 + 344, ry + 7], radius=3, fill=(30, 120, 255))
    ux = left + tw + 24
    uw = full - tw - 24
    m.panel(d, ux, y0, uw, h2, t["right_title"], GREEN)
    m.bullets(d, ux + 20, y0 + 52, uw - 40, t["bullets"], size=23, dot=GREEN)
    # --- 3) trois encadres
    by, bh = y0 + h2 + 12, 112
    bw = (full - 2 * 20) // 3
    for i in range(3):
        m.small_box(d, left + i * (bw + 20), by, bw, bh, t["boxes"][i][0], t["boxes"][i][1], (AMBER, CYAN, GREEN)[i], 19)
    m.footer(d, t)
    return bg


def main():
    langs = [sys.argv[1]] if len(sys.argv) > 1 else ["fr", "en", "es"]
    os.makedirs(m.OUT, exist_ok=True)
    for lang in langs:
        p = os.path.join(m.OUT, "plaquette_19_couleurs_reglages_%s.png" % lang)
        build(lang).save(p)
        print(p)


if __name__ == "__main__":
    main()
