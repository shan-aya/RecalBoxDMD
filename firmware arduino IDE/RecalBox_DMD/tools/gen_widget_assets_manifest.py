# -*- coding: utf-8 -*-
# gen_widget_assets_manifest.py -- ressources des widgets telechargees par le firmware >= 4.04 (remplace gen_widget_bg_header.py : les fonds ne sont plus embarques dans le firmware).
# Copie sd_card/widgets/quotes/bg/* vers <sortie>/bg/ (dossier `widget_assets/` a la racine du depot public) et ecrit <sortie>/manifest_keys.json = les cles a FUSIONNER dans docs/install/manifest.json :
#   "wbg_<fichier>_size": N, "wbg_<fichier>_sha256": "..."   (otaFetchBootFile(..., asset=true) dans ota_update.h)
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
open(os.path.join(out, "manifest_keys.json"), "w", encoding="utf-8", newline="\n").write(json.dumps(keys, indent=2) + "\n")
print("ok :", len(files), "fichiers ->", out)
