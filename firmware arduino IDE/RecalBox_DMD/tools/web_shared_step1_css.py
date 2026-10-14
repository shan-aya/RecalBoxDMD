"""Etape 1 de la mise en commun des pages web (DECISIONS.md 3.20) : CSS partage /cfg.css.

Outil A USAGE UNIQUE (idempotent) : lit les pages WEB_CONFIG_*_HTML de web_config.h, sort les regles CSS communes
vers web_shared/cfg.css et remplace le <style> de chaque page par <link .../cfg.css?h=@@CFGCSS@@> + <style> des regles propres.
@@CFGCSS@@ est remplace par le hash du contenu au build (tools/gen_web_config_gz.py) : cache navigateur longue duree,
invalide uniquement quand cfg.css change.

Reste EN LIGNE (critique : l'ecran « Chargement en cours » doit s'afficher meme si cfg.css n'arrive pas) :
*, body, #pageLoadingOverlay*, @keyframes pgspin.
Une regle commune n'est PAS sortie d'une page si cette page a, AVANT elle, une autre regle de meme selecteur (l'ordre de cascade changerait).
"""
import re, sys, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "web_config.h"
SHARED = ROOT / "web_shared"
PAGES = ["WEB_CONFIG_MENU_HTML", "WEB_CONFIG_BASIC_HTML", "WEB_CONFIG_PLAYLIST_HTML", "WEB_CONFIG_NETWORK_HTML",
         "WEB_CONFIG_CLOCK_HTML", "WEB_CONFIG_BUTTON_HTML", "WEB_CONFIG_DECO_HTML", "WEB_CONFIG_PLACE_HTML",
         "WEB_CONFIG_EVENTS_HTML", "WEB_CONFIG_CLOCKCOLORS_HTML", "WEB_CONFIG_QUOTES_HTML", "WEB_CONFIG_MEDIA_HTML"]
MIN_PAGES = 6
CRITICAL = re.compile(r"^(\*|body|#pageLoadingOverlay.*|@keyframes pgspin)$")

raw = SRC.read_bytes().decode("utf-8")
crlf = "\r\n" in raw
text = raw.replace("\r\n", "\n")

def literal(name):
    m = re.search(r'(static const char ' + re.escape(name) + r'\[\] PROGMEM = R"rawliteral\()(.*?)(\)rawliteral";)', text, re.S)
    if not m: raise SystemExit("bloc introuvable : " + name)
    return m

def parse_blocks(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    res, depth, cur = [], 0, []
    for ch in css:
        cur.append(ch)
        if ch == "{": depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                full = "".join(cur).strip(); cur = []
                sel = re.sub(r"\s+", " ", full[:full.index("{")].strip())
                res.append((sel, full))
    return res

def norm(b): return re.sub(r"\s+", "", b)

info = {}
for name in PAGES:
    m = literal(name); html = m.group(2)
    if "/cfg.css" in html: print(name, ": deja transforme, ignore"); continue
    sm = re.search(r"<style>(.*?)</style>", html, re.S)
    if not sm: raise SystemExit(name + " : pas de <style>")
    info[name] = (m, html, sm, parse_blocks(sm.group(1)))
if not info: print("rien a faire"); sys.exit(0)

cnt = collections.Counter()
for name, (_, _, _, bl) in info.items():
    for k in {norm(b[1]) for b in bl if not CRITICAL.match(b[0])}: cnt[k] += 1
common = {k for k, c in cnt.items() if c >= MIN_PAGES}
# selecteurs CONTESTES : si une page definit le meme selecteur avec un autre texte, la regle commune ajouterait a cette page des proprietes
# qu'elle n'avait pas (fuite, ex. .btn de l'accueil) -> toutes les variantes de ce selecteur restent en ligne
variants = collections.defaultdict(set)
for name, (_, _, _, bl) in info.items():
    for sel, full in bl: variants[sel].add(norm(full))
contested = {sel for sel, v in variants.items() if len(v) > 1}
common = {k for k in common if not any(norm(f) == k and s in contested for _, (_, _, _, bl) in info.items() for s, f in bl)}
print("selecteurs contestes laisses en ligne :", sorted(contested))
# ordre et texte de reference : premiere page ou la regle apparait
order, seen = [], set()
for name in PAGES:
    if name not in info: continue
    for sel, full in info[name][3]:
        k = norm(full)
        if k in common and k not in seen: seen.add(k); order.append(full)

new_text = text
removed_total = 0
for name in PAGES:
    if name not in info: continue
    m, html, sm, bl = info[name]
    keep, kept_sel = [], collections.defaultdict(list)
    for idx, (sel, full) in enumerate(bl):
        k = norm(full)
        if k in common and not CRITICAL.match(sel):
            # conflit de cascade : une regle de meme selecteur (texte different) deja gardee AVANT
            if any(norm(x) != k for x in kept_sel.get(sel, [])):
                keep.append(full); kept_sel[sel].append(full); print("  conflit cascade conserve en ligne :", name, sel)
            else:
                removed_total += len(full)
        else:
            keep.append(full); kept_sel[sel].append(full)
    inline = "\n".join(keep)
    new_style = '<link rel="stylesheet" href="/cfg.css?h=@@CFGCSS@@">\n<style>\n' + inline + "\n</style>"
    new_html = html[:sm.start()] + new_style + html[sm.end():]
    new_text = new_text.replace(m.group(0), m.group(1) + new_html + m.group(3), 1)
    print(f"{name}: style {len(sm.group(1))} -> {len(inline)} octets en ligne")

SHARED.mkdir(exist_ok=True)
(SHARED / "cfg.css").write_text("/* cfg.css -- feuille partagee des pages web config (genere par tools/web_shared_step1_css.py, DECISIONS.md 3.20) */\n" + "\n".join(order) + "\n", encoding="utf-8", newline="\n")
out = new_text.replace("\n", "\r\n") if crlf else new_text
SRC.write_bytes(out.encode("utf-8"))
print(f"cfg.css : {len(order)} regles ; {removed_total} octets sortis des pages (somme)")
