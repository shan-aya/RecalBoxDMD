# -*- coding: utf-8 -*-
# gen_quote_bgs.py -- genere les fonds raw565 (128x32, uint16 RGB565 little-endian = 8192 o) des citations dans sd_card/widgets/quotes/bg/
import os, sys, struct
import numpy as np
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import quote_bg_preview as q
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "..", "sd_card", "widgets", "quotes", "bg")
os.makedirs(out, exist_ok=True)
def save(name, img):
    a = np.clip(img, 0, 255).astype(np.uint16)
    v = ((a[..., 0] >> 3) << 11) | ((a[..., 1] >> 2) << 5) | (a[..., 2] >> 3)
    with open(os.path.join(out, name + ".raw565"), "wb") as f: f.write(v.astype("<u2").tobytes())
    print(name, v.size * 2, "o")
lg = np.array(Image.open(os.path.join(here, "quote_bg_assets", "quiz_emblem_128x32.png")).convert("RGB")).astype(float)
mm = lg.sum(axis=2) > 24
quiz = q.bg_millions(False).copy(); quiz[mm] = quiz[mm] * 0.45 + lg[mm] * 0.55    # emblem en filigrane 55 %
save("quiz", quiz); save("quiz-retrogaming", q.bg_arcade()); save("biscuit-chinois", q.bg_biscuit()); save("citations-celebres", q.bg_parchemin())
save("blagues", q.bg_rideau())\n_dv = os.path.join(here, "quote_bg_assets", "devinettes_carambar_style_128x32.png")   # fond « papillote jaune / rose » (image fournie, nettoyee puis attenuee)\nsave("devinettes", np.array(Image.open(_dv).convert("RGB")).astype(float) if os.path.exists(_dv) else q.bg_devinette())
