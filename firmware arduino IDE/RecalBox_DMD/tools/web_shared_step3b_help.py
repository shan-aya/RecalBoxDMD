"""Etape 3b de la mise en commun des pages web (DECISIONS.md 3.20) : AIDE commune dans /cfg.js.

Outil A USAGE UNIQUE (idempotent). Chaque page recopie le meme bloc : const HELP_I18N={fr/en/es} + function showHelpModal() + function closeHelpModal().
Les pages dont le bloc est IDENTIQUE au bloc le plus frequent le remplacent par « const HELP_I18N=window.CFG_HELP; » ; le bloc (dictionnaire + 2 fonctions)
va dans web_shared/cfg_help.js. Les pages dont le bloc differe gardent le leur (rien n'est modifie pour elles).
Usage : python web_shared_step3b_help.py [--dry-run]
"""
import re, sys, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "web_config.h"
OUT = ROOT / "web_shared" / "cfg_help.js"
PAGES = ["WEB_CONFIG_MENU_HTML", "WEB_CONFIG_BASIC_HTML", "WEB_CONFIG_PLAYLIST_HTML", "WEB_CONFIG_NETWORK_HTML", "WEB_CONFIG_CLOCK_HTML", "WEB_CONFIG_BUTTON_HTML",
         "WEB_CONFIG_DECO_HTML", "WEB_CONFIG_PLACE_HTML", "WEB_CONFIG_EVENTS_HTML", "WEB_CONFIG_CLOCKCOLORS_HTML", "WEB_CONFIG_QUOTES_HTML", "WEB_CONFIG_MEDIA_HTML"]
DRY = "--dry-run" in sys.argv

raw = SRC.read_bytes().decode("utf-8")
crlf = "\r\n" in raw
text = raw.replace("\r\n", "\n")
BLK = re.compile(r"const HELP_I18N=\{\n.*?\n\};\nfunction showHelpModal\(\)\{\n.*?\n\}\nfunction closeHelpModal\(\)\{[^\n]*\}", re.S)

found = {}
for name in PAGES:
    m = re.search(r'(static const char ' + re.escape(name) + r'\[\] PROGMEM = R"rawliteral\()(.*?)(\)rawliteral";)', text, re.S)
    if not m: raise SystemExit("bloc introuvable : " + name)
    b = BLK.search(m.group(2))
    found[name] = (m, b)
    print(f"{name:34s} {'bloc aide ' + str(len(b.group(0))) + ' o' if b else 'pas de bloc aide'}{'  (deja commun)' if 'window.CFG_HELP' in m.group(2) else ''}")
blocks = collections.Counter(b.group(0) for m, b in found.values() if b)
if not blocks:
    print("rien a faire"); sys.exit(0)
canon, nb = blocks.most_common(1)[0]
print(f"bloc le plus frequent : {len(canon)} o dans {nb} pages ; variantes : {len(blocks) - 1}")
if nb < 3: raise SystemExit("moins de 3 pages identiques : abandon")
dict_end = canon.index("\n};\n") + 3
dict_txt = canon[len("const HELP_I18N="):dict_end]           # {...}
funcs = canon[dict_end + 1:]                                    # function showHelpModal... closeHelpModal...
shared = "/* cfg_help.js -- aide COMMUNE des pages web config (genere par tools/web_shared_step3b_help.py, DECISIONS.md 3.20). */\nwindow.CFG_HELP=" + dict_txt + ";\n" + funcs.replace("HELP_I18N", "CFG_HELP") + "\n"
new_text = text; saved = 0; changed = []
for name, (m, b) in found.items():
    if not b or b.group(0) != canon:
        if b: print("  variante conservee :", name)
        continue
    html = m.group(2).replace(canon, "const HELP_I18N=window.CFG_HELP;")
    saved += len(m.group(2)) - len(html); changed.append(name)
    new_text = new_text.replace(m.group(0), m.group(1) + html + m.group(3), 1)
print(f"{len(changed)} pages transformees, {saved} octets en moins (hors compression) ; cfg_help.js = {len(shared)} octets")
if DRY: print("--dry-run : rien ecrit"); sys.exit(0)
OUT.write_text(shared, encoding="utf-8", newline="\n")
SRC.write_bytes((new_text.replace("\n", "\r\n") if crlf else new_text).encode("utf-8"))
print("ecrit")
