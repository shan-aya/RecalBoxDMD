# -*- coding: utf-8 -*-
# make_plaquette_7.py -- plaquette publicitaire n°8 (la n°7 existe deja : mode Recalbox natif) (1920x1080, FR / EN / ES) : UNIQUEMENT les nouvelles fonctions depuis la v2.0
# (widgets, melange playlist + widgets, plusieurs Recalbox, bouton physique). Meme esprit que la plaquette n°6.
# Prerequis : python promo_widgets.py (rendus simules dans ../medias/widgets). Sortie : promo_assets/marketing/plaquette_7_widgets_<lang>.png
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
WID = os.path.join(HERE, "..", "medias", "widgets")
OUT = os.path.join(HERE, "promo_assets", "marketing")
VERSION = "3.50"   # a ajuster a la publication
FONTS = r"C:\Windows\Fonts"
def F(name, size): return ImageFont.truetype(os.path.join(FONTS, name), size)
MONO_B, MONO, BLACK, ARIAL_B, ARIAL_BI = "consolab.ttf", "consola.ttf", "ariblk.ttf", "arialbd.ttf", "arialbi.ttf"
ORANGE, CYAN, GREEN, CREAM, DIM = (255, 100, 30), (0, 220, 255), (150, 255, 60), (245, 225, 200), (160, 130, 110)

TXT = {
 "fr": dict(
  badge1="NOUVEAUTÉ — FIRMWARE %s + TOOLKIT" % VERSION, badge2="GRATUIT · PROJET COMMUNAUTAIRE",
  title="VOTRE DMD DEVIENT VIVANT", sub="Playlist de GIF + widgets : mélangez les deux à volonté",
  cap=["DATE", "MÉTÉO", "ÉPHÉMÉRIDE", "COMPTE À REBOURS", "CHALLENGE RECALBOX", "RÉCOMPENSES RECALBOX", "SANTÉ RECALBOX", "QUIZ · BLAGUES · CITATIONS"],
  boxes=[("CIEL VIVANT", "Le fond suit le vrai soleil et la météo en direct."),
         ("MÉLANGEZ", "Widgets à la place de l'horloge, en plus, ou seuls."),
         ("PLUSIEURS RECALBOX", "Jusqu'à 4 IP : bascule automatique sur celle allumée."),
         ("BOUTON PHYSIQUE", "4 gestes, chacun lié à l'action de votre choix."),
         ("THÈMES DE CITATIONS", "15 thèmes FR · EN · ES prêts à installer (Mode 15).")],
  wx_h="MÉTÉO — LE CIEL SUIT LE TEMPS ET L'HEURE", wx=["CLAIR (JOUR)", "ÉCLAIRCIES", "NUIT ÉTOILÉE", "PLUIE", "NEIGE", "ORAGE"], amb_h="8 AMBIANCES", amb=["PLASMA", "PLUIE", "ÉTOILES", "VIE", "LIQUIDE", "SABLE", "SABLE 2", "LAVE"], clk_h="5 NOUVELLES HORLOGES ANIMÉES", steps=[("FLASHER", "Le firmware avec le Web Installer"), ("METTRE À JOUR", "Les scripts Recalbox (Mode 9)"), ("RÉGLER", "La page web « Widgets » du DMD")],
  foot="Rendus simulés du panneau 128×32 avec les routines de dessin du firmware · Projet communautaire, non affilié à Recalbox"),
 "en": dict(
  badge1="NEW — FIRMWARE %s + TOOLKIT" % VERSION, badge2="FREE · COMMUNITY PROJECT",
  title="YOUR DMD COMES ALIVE", sub="GIF playlist + widgets: mix the two as you like",
  cap=["DATE", "WEATHER", "EPHEMERIS", "COUNTDOWN", "RECALBOX CHALLENGE", "RECALBOX REWARDS", "RECALBOX HEALTH", "QUIZ · JOKES · QUOTES"],
  boxes=[("LIVING SKY", "The background follows the real sun and the live weather."),
         ("MIX THEM", "Widgets instead of the clock, on top of it, or alone."),
         ("SEVERAL RECALBOX", "Up to 4 IPs: automatic switch to the one that is on."),
         ("PHYSICAL BUTTON", "4 gestures, each tied to the action you choose."),
         ("QUOTE THEMES", "15 ready-made themes in FR · EN · ES (Mode 15).")],
  wx_h="WEATHER — THE SKY FOLLOWS THE WEATHER AND THE TIME", wx=["CLEAR (DAY)", "PARTLY CLOUDY", "STARRY NIGHT", "RAIN", "SNOW", "STORM"], amb_h="8 AMBIENCES", amb=["PLASMA", "RAIN", "STARS", "LIFE", "LIQUID", "SAND", "SAND 2", "LAVA"], clk_h="5 NEW ANIMATED CLOCKS", steps=[("FLASH", "The firmware with the Web Installer"), ("UPDATE", "The Recalbox scripts (Mode 9)"), ("SET UP", "The DMD « Widgets » web page")],
  foot="Simulated renders of the 128×32 panel using the firmware's own drawing routines · Community project, not affiliated with Recalbox"),
 "es": dict(
  badge1="NOVEDAD — FIRMWARE %s + TOOLKIT" % VERSION, badge2="GRATIS · PROYECTO COMUNITARIO",
  title="TU DMD COBRA VIDA", sub="Lista de GIF + widgets: mézclalos a tu gusto",
  cap=["FECHA", "TIEMPO", "EFEMÉRIDES", "CUENTA ATRÁS", "DESAFÍO RECALBOX", "RECOMPENSAS RECALBOX", "SALUD RECALBOX", "QUIZ · CHISTES · CITAS"],
  boxes=[("CIELO VIVO", "El fondo sigue el sol real y el tiempo en directo."),
         ("MEZCLA", "Widgets en lugar del reloj, además de él, o solos."),
         ("VARIAS RECALBOX", "Hasta 4 IP: cambio automático a la encendida."),
         ("BOTÓN FÍSICO", "4 gestos, cada uno ligado a la acción que elijas."),
         ("TEMAS DE CITAS", "15 temas FR · EN · ES listos para instalar (Modo 15).")],
  wx_h="TIEMPO — EL CIELO SIGUE EL TIEMPO Y LA HORA", wx=["DESPEJADO (DÍA)", "NUBOSO", "NOCHE ESTRELLADA", "LLUVIA", "NIEVE", "TORMENTA"], amb_h="8 AMBIENTES", amb=["PLASMA", "LLUVIA", "ESTRELLAS", "VIDA", "LÍQUIDO", "ARENA", "ARENA 2", "LAVA"], clk_h="5 NUEVOS RELOJES ANIMADOS", steps=[("FLASHEAR", "El firmware con el Web Installer"), ("ACTUALIZAR", "Los scripts de Recalbox (Modo 9)"), ("AJUSTAR", "La página web « Widgets » del DMD")],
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
    d.rectangle([120, 118, 1800, 214], fill=(16, 10, 10), outline=(70, 50, 40), width=3)
    led = led_text(T["title"], 24, 5, ORANGE); led = led.resize((min(led.width, 1640), led.height)) if led.width > 1640 else led
    bg.paste(led, (120 + (1680 - led.width) // 2, 118 + (96 - led.height) // 2), led)
    d.text((Wd // 2, 242), T["sub"], font=F(ARIAL_BI, 34), fill=(255, 255, 255), anchor="mm")
    # 8 widgets (4 x 2)
    names = ["date", "weather", "ephemeris", "countdown", "rb_challenge_top", "rb_rewards_1", "rb_health", "qcm_question"]
    cw, ch, gap = 400, 100, 24; x0 = (Wd - (4 * cw + 3 * gap)) // 2
    for i, n in enumerate(names):
        cx = x0 + (i % 4) * (cw + gap); cy = 270 + (i // 4) * 128
        d.text((cx, cy), T["cap"][i], font=F(MONO_B, 17), fill=CYAN)
        im = Image.open(os.path.join(WID, lang, n + ".png")).convert("RGB").resize((cw, ch - 12), Image.LANCZOS)
        d.rectangle([cx - 3, cy + 20, cx + cw + 2, cy + 20 + im.height + 3], fill=(40, 40, 46)); bg.paste(im, (cx, cy + 22))
    # meteo : le ciel change avec le temps
    d.text((x0, 520), T["wx_h"], font=F(MONO_B, 18), fill=GREEN)
    ww, wh, wg = 270, 67, 20; wx0 = (Wd - (6 * ww + 5 * wg)) // 2
    for i, n in enumerate(["wx_clear", "wx_part", "wx_night", "wx_rain", "wx_snow", "wx_storm"]):
        wx = wx0 + i * (ww + wg)
        d.text((wx, 546), T["wx"][i], font=F(MONO_B, 14), fill=CREAM)
        bg.paste(Image.open(os.path.join(WID, lang, n + ".png")).convert("RGB").resize((ww, wh), Image.LANCZOS), (wx, 564))
    # 8 ambiances
    d.text((x0, 640), T["amb_h"], font=F(MONO_B, 18), fill=GREEN)
    aw, ah, ag = 200, 50, 20; ax0 = (Wd - (8 * aw + 7 * ag)) // 2
    for i, n in enumerate(["plasma", "rain", "stars", "life", "liquid", "sand1", "sand2", "lava"]):
        ax = ax0 + i * (aw + ag)
        d.text((ax, 664), T["amb"][i], font=F(MONO_B, 14), fill=CREAM)
        bg.paste(Image.open(os.path.join(WID, "amb_%s.png" % n)).convert("RGB").resize((aw, ah), Image.LANCZOS), (ax, 682))
    # 5 nouvelles horloges
    d.text((x0, 740), T["clk_h"], font=F(MONO_B, 18), fill=GREEN)
    kw, kh, kg = 288, 72, 24; kx0 = (Wd - (5 * kw + 4 * kg)) // 2
    for i, n in enumerate(["plasma", "life", "stars", "rain", "lava"]):
        kx = kx0 + i * (kw + kg)
        d.text((kx, 764), n.upper(), font=F(MONO_B, 14), fill=CREAM)
        bg.paste(Image.open(os.path.join(WID, "clk_%s.png" % n)).convert("RGB").resize((kw, kh), Image.LANCZOS), (kx, 782))
    # 5 encarts compacts (largeur calculee)
    nbx = len(T["boxes"]); bh, bg_y = 70, 868; bw = (Wd - 2 * x0 - (nbx - 1) * gap) // nbx
    for i, (h, tx) in enumerate(T["boxes"]):
        bx = x0 + i * (bw + gap)
        d.rectangle([bx, bg_y, bx + bw, bg_y + bh], fill=(38, 20, 12), outline=(110, 55, 30), width=2)
        d.text((bx + 14, bg_y + 6), h, font=F(BLACK, 19), fill=CYAN)
        words, line, y = tx.split(), "", bg_y + 31
        fnt = F(ARIAL_B, 15)
        for w in words:
            test = (line + " " + w).strip()
            if d.textlength(test, font=fnt) > bw - 28: d.text((bx + 14, y), line, font=fnt, fill=CREAM); y += 18; line = w
            else: line = test
        d.text((bx + 14, y), line, font=fnt, fill=CREAM)
    # etapes (une ligne)
    sw = 520
    for i, (h, tx) in enumerate(T["steps"]):
        sx = (Wd - (3 * sw + 2 * 20)) // 2 + i * (sw + 20)
        d.rectangle([sx, 950, sx + sw, 1000], fill=(34, 18, 10))
        d.ellipse([sx + 10, 955, sx + 50, 995], fill=ORANGE); d.text((sx + 30, 975), str(i + 1), font=F(BLACK, 22), fill=(20, 8, 4), anchor="mm")
        d.text((sx + 66, 954), h, font=F(BLACK, 19), fill=CYAN); d.text((sx + 66, 976), tx, font=F(ARIAL_B, 17), fill=CREAM)
    d.text((Wd // 2, 1021), "shan-aya.github.io/RecalBoxDMD", font=F(MONO_B, 26), fill=(255, 180, 90), anchor="mm")
    d.text((Wd // 2, 1048), T["foot"], font=F(MONO, 13), fill=DIM, anchor="mm")
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "plaquette_8_widgets_%s.png" % lang); bg.save(path); print("ok", path)

if __name__ == "__main__":
    for l in ("fr", "en", "es"): build(l)
