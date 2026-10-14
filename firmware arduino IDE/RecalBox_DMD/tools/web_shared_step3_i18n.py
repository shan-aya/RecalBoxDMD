"""Etape 3a de la mise en commun des pages web (DECISIONS.md 3.20) : traductions COMMUNES dans /cfg.js (window.CFG_I18N).

Outil A USAGE UNIQUE (idempotent) : lit les dictionnaires PAGE_I18N / MENU_I18N de chaque page de web_config.h, sort les entrees IDENTIQUES
(meme cle, meme valeur dans fr / en / es, dans TOUTES les pages qui la definissent, >= MIN_PAGES pages) vers web_shared/cfg_i18n.js, et les retire des
pages. tr() devient : page(langue) -> commun(langue) -> page(fr) -> commun(fr) -> cle. Verification avant ecriture : pour chaque page, chaque langue et
chaque cle, la nouvelle recherche rend EXACTEMENT la valeur d'avant (sinon l'outil s'arrete sans rien ecrire).
Les entrees « opaques » (ex. ...HELP_I18N.fr) restent telles quelles dans la page.
Usage : python web_shared_step3_i18n.py [--dry-run]
"""
import re, sys, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "web_config.h"
OUT = ROOT / "web_shared" / "cfg_i18n.js"
PAGES = ["WEB_CONFIG_MENU_HTML", "WEB_CONFIG_BASIC_HTML", "WEB_CONFIG_PLAYLIST_HTML", "WEB_CONFIG_NETWORK_HTML", "WEB_CONFIG_CLOCK_HTML", "WEB_CONFIG_BUTTON_HTML",
         "WEB_CONFIG_DECO_HTML", "WEB_CONFIG_PLACE_HTML", "WEB_CONFIG_EVENTS_HTML", "WEB_CONFIG_CLOCKCOLORS_HTML", "WEB_CONFIG_QUOTES_HTML", "WEB_CONFIG_MEDIA_HTML"]
MIN_PAGES = 3
DRY = "--dry-run" in sys.argv
LANGS = ("fr", "en", "es")

raw = SRC.read_bytes().decode("utf-8")
crlf = "\r\n" in raw
text = raw.replace("\n", "\n").replace("\r\n", "\n")
ENT = re.compile(r"^([A-Za-z0-9_]+):'((?:[^'\\]|\\.)*)'$", re.S)

def match_brace(s, i):
    """s[i] == '{' : retourne l'indice de l'accolade fermante correspondante (guillemets simples + echappements pris en compte)."""
    depth, q, esc = 0, False, False
    for j in range(i, len(s)):
        ch = s[j]
        if q:
            if esc: esc = False
            elif ch == "\\": esc = True
            elif ch == "'": q = False
        else:
            if ch == "'": q = True
            elif ch == "{": depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0: return j
    raise SystemExit("accolade non fermee")

def split_entries(body):
    out, cur, q, esc, depth = [], [], False, False, 0
    for ch in body:
        if q:
            cur.append(ch)
            if esc: esc = False
            elif ch == "\\": esc = True
            elif ch == "'": q = False
        else:
            if ch == "'": q = True; cur.append(ch)
            elif ch in "{[(": depth += 1; cur.append(ch)
            elif ch in "}])": depth -= 1; cur.append(ch)
            elif ch == "," and depth == 0: out.append("".join(cur)); cur = []
            else: cur.append(ch)
    if "".join(cur).strip(): out.append("".join(cur))
    return [e.strip() for e in out if e.strip()]

def parse_dict(html, name):
    m = re.search(r"const (PAGE_I18N|MENU_I18N)=\{", html)
    if not m: raise SystemExit("dictionnaire introuvable : " + name)
    start = m.start(); ob = m.end() - 1; cb = match_brace(html, ob)
    end = cb + 1
    if html[end] != ";": raise SystemExit("« ; » attendu apres le dictionnaire : " + name)
    end += 1
    inner = html[ob + 1:cb]
    langs = {}
    pos = 0
    for lang in LANGS:
        mm = re.compile(r"\s*" + lang + r":\{").match(inner, pos)
        if not mm: raise SystemExit("langue attendue (" + lang + ") : " + name)
        lb = mm.end() - 1; le = match_brace(inner, lb)
        ents = []
        for e in split_entries(inner[lb + 1:le]):
            em = ENT.match(e)
            ents.append((em.group(1), e, em.group(2)) if em else (None, e, None))
        langs[lang] = ents
        pos = le + 1
        c = re.compile(r"\s*,?").match(inner, pos); pos = c.end()
    if inner[pos:].strip(): raise SystemExit("reste inattendu dans le dictionnaire : " + name)
    return m.group(1), start, end, langs

pages = {}
for name in PAGES:
    m = re.search(r'(static const char ' + re.escape(name) + r'\[\] PROGMEM = R"rawliteral\()(.*?)(\)rawliteral";)', text, re.S)
    if not m: raise SystemExit("bloc introuvable : " + name)
    html = m.group(2)
    var, s, e, langs = parse_dict(html, name)
    trold = "function tr(k){return (%s[currentLang]&&%s[currentLang][k])||%s.fr[k]||k;}" % (var, var, var)
    pages[name] = dict(var=var, html=html, match=m, dstart=s, dend=e, langs=langs, trold=trold, has_tr=(trold in html), done=("CFG_I18N" in html))

if all(p["done"] for p in pages.values()):
    print("deja transforme"); sys.exit(0)

occ = collections.defaultdict(dict)
for name, p in pages.items():
    for lang in LANGS:
        for k, e, v in p["langs"][lang]:
            if k is not None: occ[k].setdefault(name, {})[lang] = v
shared = {}
for k, byp in occ.items():
    if len(byp) < MIN_PAGES: continue
    if any(set(v.keys()) != set(LANGS) for v in byp.values()): continue
    triples = {tuple(v[l] for l in LANGS) for v in byp.values()}
    if len(triples) != 1: continue
    shared[k] = next(iter(triples))
print(f"cles partagees : {len(shared)} (sur {len(occ)} cles distinctes)")

def old_tr(p, lang, k):
    d = {l: {kk: vv for kk, e, vv in p["langs"][l] if kk is not None} for l in LANGS}
    return d[lang].get(k) or d["fr"].get(k) or k
def new_tr(p, lang, k):
    d = {l: {kk: vv for kk, e, vv in p["langs"][l] if kk is not None and kk not in shared} for l in LANGS}
    sh = {l: {kk: shared[kk][i] for kk in shared} for i, l in enumerate(LANGS)}
    return d[lang].get(k) or sh[lang].get(k) or d["fr"].get(k) or sh["fr"].get(k) or k
bad = 0
for name, p in pages.items():
    keys = {kk for l in LANGS for kk, e, vv in p["langs"][l] if kk is not None}
    for lang in LANGS:
        for k in keys:
            if old_tr(p, lang, k) != new_tr(p, lang, k): bad += 1; print("ECART", name, lang, k)
if bad: raise SystemExit(f"{bad} ecart(s) : rien n'est ecrit")
print("equivalence verifiee : 0 ecart")

before = sum(len(p["html"]) for p in pages.values())
new_text = text
for name, p in pages.items():
    html = p["html"]
    newlines = []
    for lang in LANGS:
        keep = [e for k, e, v in p["langs"][lang] if k is None or k not in shared]
        newlines.append(lang + ":{" + ",".join(keep) + "}")
    newdict = "const " + p["var"] + "={\n" + ",\n".join(newlines) + "\n};"
    html = html[:p["dstart"]] + newdict + html[p["dend"]:]
    if not p["has_tr"]: raise SystemExit("tr() non reconnu dans " + name)
    trnew = "function tr(k){return (%s[currentLang]&&%s[currentLang][k])||(window.CFG_I18N&&CFG_I18N[currentLang]&&CFG_I18N[currentLang][k])||%s.fr[k]||(window.CFG_I18N&&CFG_I18N.fr&&CFG_I18N.fr[k])||k;}" % (p["var"], p["var"], p["var"])
    html = html.replace(p["trold"], trnew)
    p["newhtml"] = html
    new_text = new_text.replace(p["match"].group(0), p["match"].group(1) + html + p["match"].group(3), 1)
after = sum(len(p["newhtml"]) for p in pages.values())
print(f"pages : {before} -> {after} octets ({before - after} en moins, hors compression)")

shared_js = "/* cfg_i18n.js -- traductions COMMUNES aux pages web config (genere par tools/web_shared_step3_i18n.py, DECISIONS.md 3.20). Les pages gardent la priorite (tr()). */\nwindow.CFG_I18N={\n"
shared_js += ",\n".join(lang + ":{" + ",".join(k + ":'" + shared[k][i] + "'" for k in shared) + "}" for i, lang in enumerate(LANGS)) + "\n};\n"
print(f"cfg_i18n.js : {len(shared_js)} octets")
if DRY: print("--dry-run : rien ecrit"); sys.exit(0)
OUT.write_text(shared_js, encoding="utf-8", newline="\n")
SRC.write_bytes((new_text.replace("\n", "\r\n") if crlf else new_text).encode("utf-8"))
print("ecrit")
