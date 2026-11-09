# -*- coding: utf-8 -*-
# gen_widget_assets_manifest.py -- ressources des widgets telechargees par le firmware >= 4.04 (remplace gen_widget_bg_header.py : les fonds ne sont plus embarques dans le firmware).
# Copie sd_card/widgets/quotes/bg/* vers <sortie>/bg/ (dossier `widget_assets/` a la racine du depot public) et ecrit <sortie>/manifest_keys.json = les cles a FUSIONNER dans docs/install/manifest.json :
#   "wbg_<fichier>_size": N, "wbg_<fichier>_sha256": "..."   (otaFetchBootFile(..., asset=true) dans ota_update.h)
# + le PAQUET DE PAGES du firmware courant (tools/gen_web_config_gz.py -> _web_pack/<hash>/) : "webpack_hash" / "webpack_size" / "webpack_sha256" (le Mode 1 du toolkit le copie sur la SD : /web/pack_<hash>.bin) et widget_assets/web/<hash>/{pack.bin,index.json}.
# La liste doit rester egale a kWidgetBgFiles[] de RecalBox_DMD.ino (verifiee ci-dessous). Usage : python gen_widget_assets_manifest.py [dossier_de_sortie]
import hashlib, json, os, re, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "sd_card", "widgets", "quotes", "bg")
INO = os.path.join(HERE, "..", "RecalBox_DMD.ino")
out = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "_widget_assets_out"))
m = re.search(r"kWidgetBgFiles\[\]\s*=\s*\{([^}]*)\}", open(INO, encoding="utf-8", errors="replace").read())
fw = re.findall(r'"([^"]+)"', m.group(1))
files = sorted(f for f in os.listdir(SRC) if f.endswith((".raw565", ".col")))
assert sorted(fw) == files, "kWidgetBgFiles[] (firmware) != fichiers de sd_card/widgets/quotes/bg : %s / %s" % (sorted(fw), files)
os.makedirs(os.path.join(out, "bg"), exist_ok=True)
keys = {}
for f in files:
    shutil.copyfile(os.path.join(SRC, f), os.path.join(out, "bg", f))
    d = open(os.path.join(SRC, f), "rb").read()
    keys["wbg_%s_size" % f] = len(d); keys["wbg_%s_sha256" % f] = hashlib.sha256(d).hexdigest()
# v3 (2026-11-09) : SPRITES des objets flottants du widget Liquide : sd_card/widgets/liquid/*.spr -> <sortie>/liq/ ; cles "wspr_<fichier>_size" / "wspr_<fichier>_sha256" (otaFetchBootFile(..., asset=true)) ;
# la liste doit etre egale a kLiquidSprFiles[] de RecalBox_DMD.ino (verifiee).
SRC_LIQ = os.path.join(HERE, "..", "sd_card", "widgets", "liquid")
ino_txt = open(INO, encoding="utf-8", errors="replace").read()
ml = re.search(r"kLiquidSprFiles\[\]\s*=\s*\{([^}]*)\}", ino_txt)
fw_liq = re.findall(r'"([^"]+)"', ml.group(1)) if ml else []
liq_files = sorted(f for f in os.listdir(SRC_LIQ) if f.endswith(".spr")) if os.path.isdir(SRC_LIQ) else []
assert sorted(fw_liq) == liq_files, "kLiquidSprFiles[] (firmware) != fichiers de sd_card/widgets/liquid : %s / %s" % (sorted(fw_liq), liq_files)
os.makedirs(os.path.join(out, "liq"), exist_ok=True)
for f in liq_files:
    shutil.copyfile(os.path.join(SRC_LIQ, f), os.path.join(out, "liq", f))
    d = open(os.path.join(SRC_LIQ, f), "rb").read()
    assert 12 <= len(d) <= 400000, "sprite hors limites : " + f
    keys["wspr_%s_size" % f] = len(d); keys["wspr_%s_sha256" % f] = hashlib.sha256(d).hexdigest()
# paquet de pages (genere par gen_web_config_gz.py a chaque compilation)
hdr = open(os.path.join(HERE, "..", "web_config_html_gz.h"), encoding="utf-8").read()
mh = re.search(r'WEB_PACK_HASH "(\w+)"', hdr)
if mh:
    h = mh.group(1); pdir = os.path.join(HERE, "..", "_web_pack", h)
    pk = open(os.path.join(pdir, "pack.bin"), "rb").read()
    os.makedirs(os.path.join(out, "web", h), exist_ok=True)
    shutil.copyfile(os.path.join(pdir, "pack.bin"), os.path.join(out, "web", h, "pack.bin")); shutil.copyfile(os.path.join(pdir, "index.json"), os.path.join(out, "web", h, "index.json"))
    keys["webpack_hash"] = h; keys["webpack_size"] = len(pk); keys["webpack_sha256"] = hashlib.sha256(pk).hexdigest()
open(os.path.join(out, "manifest_keys.json"), "w", encoding="utf-8", newline="\n").write(json.dumps(keys, indent=2) + "\n")
print("ok :", len(files), "fonds +", len(liq_files), "sprites ->", out)
