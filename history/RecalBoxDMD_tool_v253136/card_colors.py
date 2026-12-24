"""Couleurs des cartes texte (2026-12-07) : la carte est ecrite aux couleurs Recalbox du systeme avec un REPERE ; le DMD (fw >= 4.40) la reteinte aux couleurs
du theme actif lues dans _themes/<theme>/_colors.txt (une ligne « systeme=RRGGBB »). Un firmware plus ancien affiche la carte telle quelle.

Table : color.band1 et color.background des system.ini de Recalbox (commit f5130571 « system view colors come from the romfs »), valeur sans region sinon EU.
Repere : 4 pixels quasi noirs ligne 1, x 0..3 (non porteurs du filigrane DGC) = 0x0802, 0x1001, luminance de la couleur de base en 2 quartets. Meme calcul que
cardTintBuffer() du firmware. Dependances : Pillow + numpy.
"""
import colorsys
from pathlib import Path

_TABLE = """
240ptestsuite:B00000:0F143A 3do:FF0000:2C1F5E 64dd:DCAF36:333333 aleck64:2A9FD6:CFD3D6 alice:E52421:8C1419 amiga1200:192753:2E0E0F
amiga600:192753:2E0E0F amigacd32:FF5853:910E00 amigacdtv:C86388:490700 amstradcpc:E91C23:7A1837 apf:EF00EB:1B1464 apple2:009DDC:494842
apple2gs:D27C35:6B6B6B archimedes:0CBF39:019ADE arduboy:C6A237:7F571F atari2600:E6CC33:630503 atari5200:1E6547:0F3160 atari7800:BABBBD:AFAFAF
atari800:B6B896:FFB600 atarist:152D7D:1E647F atomiswave:C11127:264F31 bbcmicro:DAD6CA:888888 bk:DDD6BA:151515 c64:BBAD93:474237
cassettevision:616164:494949 cdi:6B6D65:14617A channelf:E0E0E0:777449 colecovision:EF8185:CC6651 daphne:DEBA27:888888 dice:FFFFFF:383838
dos:1F70C1:3D003D dragon:F50019:6D8E12 dreamcast:C1C3C2:2C436B easyrpg:4D603D:34422B enterprise:FB030B:2B2B2E exl100:363531:C44E00 fbneo:B7151D:AA663F
fds:A71636:FF9000 fm7:EA0000:2C2C2C fmtown:EA0000:1B7237 gamate:E2E217:4A5240 gamecube:7B79AA:4848A5 gamegear:CCCBCB:004E82 gb:9B2063:6F7C08
gba:5C67A9:14046D gbc:F63B77:01756D gp32:3D2FA4:1C164E gw:C4353D:CCCCCC gx4000:E5B3B2:D4A500 hikaru:0F4592:E9EDF3 imageviewer:F2F2F2:008710
intellivision:D4C1A0:5E5442 jaguar:FF0000:6B0A00 loopy:4F50A0:4F50A0 lowresnx:222222:DB3D04 lutro:74282B:0A042B lynx:FD6420:CC351E
macintosh:76B845:E5DDB3 mame:00ADEF:182E47 marty:EA0000:002F49 mastersystem:CBCBCB:001B42 megadrive:DCE3E6:22427C megaduck:35B8C3:D7D8D7
model1:D7262B:D9C49A model2:1F5FC8:E8E4D8 model3:16A252:888888 moonlight:82BD0F:888888 msx1:9D9B91:DBDBDB msx2:D6D4D4:4A0000 msxturbor:637080:919191
multivision:EFEBE1:E3CC00 n-gage:ED1C24:E6E7E8 n64:233387:575123 namcos10:A51E23:F0ECE4 namcos11:A51E23:F0ECE4 namcos12:A51E23:F0ECE4
namcos22:EE7D1A:121314 namcos23:092A74:E8ECF4 naomi:E4E7D7:890000 naomi2:F36418:9C3900 naomigd:E4E7D7:471E00 nds:5C67A9:888888 neogeo:BF9328:937632
neogeocd:74756E:878787 nes:C23435:6B6B6B ngp:B2B8BD:990000 ngpc:E92A30:18A94E o2em:8C1914:D9B657 openbor:E17930:E68181 oricatmos:BFB8A8:AEBAAD
p2000t:9696A0:6B6B6B palm:B2AFAC:465FAB pc66:C62D33:2F3136 pc88:B6A781:888888 pc98:951610:888888 pcengine:B2B2B2:520101 pcenginecd:B2B2B2:610D0D
pcfx:FEC101:39255E pcv2:92AA6C:0C0914 pico:6C378B:1AB5BB pico8:FF004D:F2824B pokemini:FCE200:F8E023 ps2:33438A:6B6B6B psp:313131:6B6B6B
psx:DC0029:8A8484 pv1000:1B5394:0E2D52 pyuuta:D1ABC8:28466F samcoupe:2A46A5:96958C satellaview:37336C:647A54 saturn:0D7176:0E0E1B
scummvm:EFD052:CE6B0A scv:CFCFCE:FFB81F sega32x:DCE3E6:5B5B7D segacd:DCE3E6:1C5099 sg1000:D6A763:134AB7 sharpmz:DC2222:ECE9E1 snes:FED01B:490000
solarus:E5B131:9B8EFF sordm5:000000:CAC19E spectravideo:B74E6C:4A4237 stv:0B85C9:2A2B2E sufami:FF0000:4D4248 superacan:258337:800004
supergrafx:B2B2B2:0D4251 supervision:55C5CC:08D2BF thomson:E6F0EF:0880A1 ti994a:FFFFFF:9C9F97 tic80:4E76B4:212333 trs80coco:B3B3B3:9A9CAF
uzebox:C43F32:888888 vectrex:EEF020:07DDDF vg5000:F2F5F7:FFC000 vic20:A07445:B58345 videopacplus:F6C514:292F33 vircon32:5CD48C:6B6B6B
virtualboy:363636:47060C vpinball:FDF4D4:680F24 vsmile:E48437:3B4186 wasm4:FFCD21:FF52A2 wii:EEEEEE:36B8D8 wswan:8797A4:9E225B wswanc:009CD4:085F87
x1:752421:888888 x68000:2B3138:0F780F xbox:93C83E:0F780F zmachine:EEF5F8:81F2CC zx81:EF5857:852828 zxspectrum:CA2825:888888
"""
RB_COLORS = {s: (b1, bg) for s, b1, bg in (e.split(":") for e in _TABLE.split())}

GREY = (170, 180, 200)                    # logo monochrome, ou systeme sans couleur Recalbox
OFFICIAL_THEMES = ("recalbox-next",)      # theme par defaut : couleurs Recalbox plutot que la couleur du logo
NOT_A_THEME = ("logos-reels",)


def is_official(name: str) -> bool:
    """Theme par defaut, y compris son dossier pour une Recalbox plus ancienne (« recalbox-next__rb10 », 2026-12-24)."""
    return str(name).split("__rb")[0] in OFFICIAL_THEMES


def _rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def readable(c):
    """Remonte la luminosite d'une couleur sombre (teinte conservee) : lisible sur la dalle."""
    h, s, v = colorsys.rgb_to_hsv(*[x / 255 for x in c])
    return tuple(int(x * 255) for x in colorsys.hsv_to_rgb(h, s, max(v, 0.8)))


def _mix(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def palette(system):
    """(haut du degrade, couleur de base, extrusion, fond) au format de text_card.PALETTES."""
    entry = RB_COLORS.get((system or "").lower())
    base = readable(_rgb(entry[0])) if entry else GREY
    back = _rgb(entry[1]) if entry else (40, 44, 60)
    return (_mix(base, (255, 255, 255), 0.72), base, _mix(base, (0, 0, 0), 0.45), _mix(back, (0, 0, 0), 0.25))


def _word(c):
    return ((c[0] & 0xF8) << 8) | ((c[1] & 0xFC) << 3) | (c[2] >> 3)


def _unword(w):
    return ((w >> 11) << 3, ((w >> 5) & 63) << 2, (w & 31) << 3)


def _luma(w):
    r, g, b = _unword(w)
    return (r * 77 + g * 150 + b * 29) >> 8


def mark(img, base):
    """Pose le repere sur une image RGB 128x32."""
    y = _luma(_word(base))
    nib = lambda n: ((n >> 2) << 11) | 0x20 | (n & 3)
    for x, w in enumerate((0x0802, 0x1001, nib(y >> 4), nib(y & 15))):
        img.putpixel((x, 1), _unword(w))


def has_mark(img) -> bool:
    if img.size != (128, 32):
        return False
    rgb = img.convert("RGB")
    w = [_word(rgb.getpixel((x, 1))) for x in range(4)]
    return w[0] == 0x0802 and w[1] == 0x1001 and (w[2] & ~0x1803) == 0x0020 and (w[3] & ~0x1803) == 0x0020


def logo_color(raw565: bytes):
    """Teinte dominante d'un logo raw565 128x32 ; GREY s'il est monochrome."""
    import numpy as np

    a = np.frombuffer(raw565, "<u2").astype(np.int32)
    rgb = np.stack([(a >> 11) * 255 // 31, ((a >> 5) & 63) * 255 // 63, (a & 31) * 255 // 31], axis=1).astype(float)
    mx, mn = rgb.max(axis=1), rgb.min(axis=1)
    sat = np.divide(mx - mn, mx, out=np.zeros_like(mx), where=mx > 0)
    keep = (sat > 0.35) & (mx / 255 > 0.3)
    weight = (sat * mx / 255)[keep]
    if weight.sum() < 12:
        return GREY
    px = rgb[keep]
    hues = np.array([int(colorsys.rgb_to_hsv(*(p / 255))[0] * 24) % 24 for p in px])
    hist = np.bincount(hues, weights=weight, minlength=24)
    top = hues == int(hist.argmax())
    return readable(tuple(int(v) for v in (px[top] * weight[top, None]).sum(axis=0) / weight[top].sum()))


def theme_colors_text(theme_dir: Path) -> str:
    """Contenu de _colors.txt d'un dossier de theme. Systeme sans logo dans le theme : pas de ligne (la carte garde ses couleurs Recalbox)."""
    theme_dir = Path(theme_dir)
    lines = []
    for system in sorted(RB_COLORS):
        if is_official(theme_dir.name):
            color = readable(_rgb(RB_COLORS[system][0]))
        else:
            logo = theme_dir / f"{system}.raw565"
            if not logo.is_file() or logo.stat().st_size != 8192:
                continue
            color = logo_color(logo.read_bytes())
        lines.append("%s=%02X%02X%02X\n" % ((system,) + color))
    return "".join(lines)


def write_theme_colors(themes_dir: Path, log=print) -> int:
    """Ecrit / met a jour _colors.txt dans chaque dossier de theme. Renvoie le nombre de fichiers ecrits. Une erreur est journalisee, jamais levee."""
    themes_dir = Path(themes_dir)
    done = 0
    if not themes_dir.is_dir():
        return 0
    for d in sorted(themes_dir.iterdir()):
        if not d.is_dir() or d.name in NOT_A_THEME or d.name.startswith("_"):
            continue
        try:
            data = theme_colors_text(d).encode("ascii")
            dst = d / "_colors.txt"
            if data and (not dst.is_file() or dst.read_bytes() != data):
                dst.write_bytes(data)
                done += 1
        except Exception as e:   # noqa: BLE001
            log(f"[THEMES] {d.name} : couleurs des cartes non ecrites ({type(e).__name__}: {e})")
    return done
