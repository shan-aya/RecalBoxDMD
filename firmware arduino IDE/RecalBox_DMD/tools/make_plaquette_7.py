# -*- coding: utf-8 -*-
# make_plaquette_7.py -- plaquette publicitaire n°7 (1920x1080, FR / EN / ES) : UNIQUEMENT les nouvelles fonctions depuis la v2.0
# (widgets, melange playlist + widgets, plusieurs Recalbox, bouton physique). Meme esprit que la plaquette n°6.
# Prerequis : python promo_widgets.py (rendus simules dans ../medias/widgets). Sortie : promo_assets/marketing/plaquette_7_widgets_<lang>.png
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
WID = os.path.join(HERE, "..", "medias", "widgets")
OUT = os.path.join(HERE, "promo_assets", "marketing")
VERSION = "3.20"   # a ajuster a la publication
FONTS = r"C:\Windows\Fonts"
def F(name, size): return ImageFont.truetype(os.path.join(FONTS, name), size)
MONO_B, MONO, BLACK, ARIAL_B, ARIAL_BI = "consolab.ttf", "consola.ttf", "ariblk.ttf", "arialbd.ttf", "arialbi.ttf"
ORANGE, CYAN, GREEN, CREAM, DIM = (255, 100, 30), (0, 220, 255), (150, 255, 60), (245, 225, 200), (160, 130, 110)

TXT = {
 "fr": dict(
  badge1="NOUVEAUTÉ — FIRMWARE %s + TOOLKIT" % VERSION, badge2="GRATUIT · PROJET COMMUNAUTAIRE",
  title="VOTRE DMD DEVIENT VIVANT", sub="Playlist de GIF + widgets : mélangez les deux à volonté",
  cap=["DATE", "MÉTÉO", "ÉPHÉMÉRIDE", "COMPTE À REBOURS", "CHALLENGE RECALBOX", "RÉCOMPENSES RECALBOX", "SANTÉ RECALBOX", "QUIZ ILLUSTRÉS"],
  boxes=[("CIEL VIVANT", "Le fond suit le vrai lever / coucher du soleil de votre lieu et la météo en direct."),
         ("MÉLANGEZ", "Widgets à la place de l'horloge, en plus, ou widgets seuls sans GIF : tout se règle en ligne."),
         ("PLUSIEURS RECALBOX", "Listez jusqu'à 4 IP : le DMD bascule seul sur celle qui est allumée."),
         ("BOUTON PHYSIQUE", "4 gestes, chacun lié à l'action de votre choix : GIF suivant, horloge, pause…")],
  steps_h="— EN 3 ÉTAPES —", steps=[("FLASHER", "Le firmware avec le Web Installer"), ("METTRE À JOUR", "Les scripts Recalbox (Mode 9)"), ("RÉGLER", "La page web « Widgets » du DMD")],
  foot="Rendus simulés du panneau 128×32 avec les routines de dessin du firmware · Projet communautaire, non affilié à Recalbox"),
 "en": dict(
  badge1="NEW — FIRMWARE %s + TOOLKIT" % VERSION, badge2="FREE · COMMUNITY PROJECT",
  title="YOUR DMD COMES ALIVE", sub="GIF playlist + widgets: mix the two as you like",
  cap=["DATE", "WEATHER", "EPHEMERIS", "COUNTDOWN", "RECALBOX CHALLENGE", "RECALBOX REWARDS", "RECALBOX HEALTH", "ILLUSTRATED QUIZZES"],
  boxes=[("LIVING SKY", "The background follows the real sunrise / sunset of your location and the live weather."),
         ("MIX THEM", "Widgets instead of the clock, on top of it, or widgets only with no GIF: all set online."),
         ("SEVERAL RECALBOX", "List up to 4 IPs: the DMD switches by itself to the one that is on."),
         ("PHYSICAL BUTTON", "4 gestures, each tied to the action you choose: next GIF, clock, pause…")],
  steps_h="— IN 3 STEPS —", steps=[("FLASH", "The firmware with the Web Installer"), ("UPDATE", "The Recalbox scripts (Mode 9)"), ("SET UP", "The DMD « Widgets » web page")],
  foot="Simulated renders of the 128×32 panel using the firmware's own drawing routines · Community project, not affiliated with Recalbox"),
 "es": dict(
  badge1="NOVEDAD — FIRMWARE %s + TOOLKIT" % VERSION, badge2="GRATIS · PROYECTO COMUNITARIO",
  title="TU DMD COBRA VIDA", sub="Lista de GIF + widgets: mézclalos a tu gusto",
  cap=["FECHA", "TIEMPO", "EFEMÉRIDES", "CUENTA ATRÁS", "DESAFÍO RECALBOX", "RECOMPENSAS RECALBOX", "SALUD RECALBOX", "QUIZ ILUSTRADOS"],
  boxes=[("CIELO VIVO", "El fondo sigue el amanecer / atardecer real de tu lugar y el tiempo en directo."),
         ("MEZCLA", "Widgets en lugar del reloj, además de él, o solo widgets sin GIF: todo se ajusta en línea."),
         ("VARIAS RECALBOX", "Lista hasta 4 IP: el DMD cambia solo a la que esté encendida."),
         ("BOTÓN FÍSICO", "4 gestos, cada uno ligado a la acción que elijas: GIF siguiente, reloj, pausa…")],
  steps_h="— EN 3 PASOS —", steps=[("FLASHEAR", "El firmware con el Web Installer"), ("ACTUALIZAR", "Los scripts de Recalbox (Modo 9)"), ("AJUSTAR", "La página web « Widgets » del DMD")],
  foot="Renders simulados del panel 128×32 con las rutinas de dibujo del firmware · Proyecto comunitario, no afiliado a Recalbox"),
}

def led_text(text, size_dots_h, pitch, color, font_name=BLACK):
    """Texte en matrice de points (effet LED) : rendu bitmap bas-res puis chaque pixel devient un point."""
    f = F(font_name, size_dots_h)
    tmp = Image.new("L", (4000, size_dots_h * 2), 0); d = ImageDraw.Draw(tmp); d.text((4, 0), text, font=f, fill=255)
    bb = tmp.getbbox(); tmp = tmp.crop((bb[0], bb[1], bb[2], bb[3]))
    w, h = tmp.size; img = Image.new("RGBA", (w * pitch, h * pitch), (0, 0, 0, 0)); dd = ImageDraw.Draw(img)
    px = tmp.load()
    for y in range(h):
        for x in range(w):
            v = px[x, y]
            if v > 110: dd.ellipse([x * pitch, y * pitch, x * pitch + pitch - 1, y * pitch + pitch - 1], fill=color + (255,))
            elif v > 30: dd.ellipse([x * pitch + 2, y * pitch + 2, x * pitch + pitch - 3, y * pitch + pitch - 3], fill=color + (110,))
    return img

def build(lang):
    T = TXT[lang]; Wd, Hd = 1920, 1080
    bg = Image.new("RGB", (Wd, Hd), (22, 10, 6)); px = ImageDraw.Draw(bg)
    for y in range(Hd): px.line([(0, y), (Wd, y)], fill=(22 + int(14 * (1 - abs(y - 300) / 800)), 10, 6))
    d = ImageDraw.Draw(bg)
    d.rectangle([20, 20, Wd - 20, Hd - 20], outline=ORANGE, width=4)
    # badges
    d.polygon([(110, 78), (780, 62), (782, 120), (112, 134)], fill=CYAN); d.text((135, 80), T["badge1"], font=F(MONO_B, 26), fill=(10, 20, 40))
    d.polygon([(1290, 58), (1810, 70), (1808, 112), (1288, 100)], fill=GREEN); d.text((1312, 66), T["badge2"], font=F(MONO_B, 24), fill=(20, 40, 10))
    # bandeau LED
    d.rectangle([120, 118, 1800, 258], fill=(16, 10, 10), outline=(70, 50, 40), width=3)
    led = led_text(T["title"], 34, 5, ORANGE); led = led.resize((min(led.width, 1640), led.height)) if led.width > 1640 else led
    bg.paste(led, (120 + (1680 - led.width) // 2, 118 + (140 - led.height) // 2), led)
    d.text((Wd // 2, 292), T["sub"], font=F(ARIAL_BI, 34), fill=(255, 255, 255), anchor="mm")
    # 8 widgets (4 x 2)
    names = ["date", "weather", "ephemeris", "countdown", "rb_challenge_top", "rb_rewards_1", "rb_health", "quote"]
    cw, ch, gap = 400, 100, 24; x0 = (Wd - (4 * cw + 3 * gap)) // 2
    for i, n in enumerate(names):
        cx = x0 + (i % 4) * (cw + gap); cy = 350 + (i // 4) * 160
        d.text((cx, cy), T["cap"][i], font=F(MONO_B, 20), fill=CYAN)
        im = Image.open(os.path.join(WID, lang, n + ".png")).convert("RGB").resize((cw, ch), Image.LANCZOS)
        d.rectangle([cx - 3, cy + 26, cx + cw + 2, cy + 26 + ch + 3], fill=(40, 40, 46)); bg.paste(im, (cx, cy + 28))
    # 4 encarts
    bw, bh, bg_y = 400, 150, 685
    for i, (h, t) in enumerate(T["boxes"]):
        bx = x0 + i * (bw + gap)
        d.rectangle([bx, bg_y, bx + bw, bg_y + bh], fill=(38, 20, 12), outline=(110, 55, 30), width=2)
        d.text((bx + 18, bg_y + 14), h, font=F(BLACK, 25), fill=CYAN)
        words, line, y = t.split(), "", bg_y + 58
        fnt = F(ARIAL_B, 19)
        for w in words:
            test = (line + " " + w).strip()
            if d.textlength(test, font=fnt) > bw - 36: d.text((bx + 18, y), line, font=fnt, fill=CREAM); y += 25; line = w
            else: line = test
        d.text((bx + 18, y), line, font=fnt, fill=CREAM)
    # etapes
    d.text((Wd // 2, 880), T["steps_h"], font=F(BLACK, 30), fill=(230, 190, 150), anchor="mm")
    sw = 520
    for i, (h, t) in enumerate(T["steps"]):
        sx = (Wd - (3 * sw + 2 * 20)) // 2 + i * (sw + 20)
        d.rectangle([sx, 915, sx + sw, 985], fill=(34, 18, 10))
        d.ellipse([sx + 14, 925, sx + 64, 975], fill=ORANGE); d.text((sx + 39, 950), str(i + 1), font=F(BLACK, 28), fill=(20, 8, 4), anchor="mm")
        d.text((sx + 82, 925), h, font=F(BLACK, 24), fill=CYAN); d.text((sx + 82, 955), t, font=F(ARIAL_B, 20), fill=CREAM)
    d.text((Wd // 2, 1012), "shan-aya.github.io/RecalBoxDMD", font=F(MONO_B, 34), fill=(255, 180, 90), anchor="mm")
    d.text((Wd // 2, 1046), T["foot"], font=F(MONO, 15), fill=DIM, anchor="mm")
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "plaquette_7_widgets_%s.png" % lang); bg.save(path); print("ok", path)

if __name__ == "__main__":
    for l in ("fr", "en", "es"): build(l)
