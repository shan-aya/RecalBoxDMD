"""Separation de la page d'accueil en MENU + page REGLAGES (DECISIONS.md 3.20, demande utilisateur du 14/10/2026).

Outil A USAGE UNIQUE (idempotent). Sur web_config.h :
 1. cree WEB_CONFIG_SETTINGS_HTML (/config/settings, « Reglages ») = l'ancien contenu de l'accueil sans logo ni boutons de menu : section Affichage
    (luminosite, demarrage silencieux, mode Pinball, alertes RA), Mode Recalbox natif, bloc firmware / mise a jour OTA, Enregistrer / Enreg. & Redemarrer ;
 2. reecrit WEB_CONFIG_MENU_HTML en menu seul (logo, 7 boutons dont Reglages en premier, aide, langue) ;
 3. ajoute le lien « Reglages » juste apres « Accueil » dans le menu de navigation de toutes les autres pages.
Le reste (route, generateur, traductions du lien, avis de mise a jour dans cfg.js) est fait a part. Usage : python web_split_settings.py [--dry-run]
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "web_config.h"
DRY = "--dry-run" in sys.argv
raw = SRC.read_bytes().decode("utf-8")
crlf = "\r\n" in raw
text = raw.replace("\r\n", "\n")

def literal(name):
    m = re.search(r'(static const char ' + re.escape(name) + r'\[\] PROGMEM = R"rawliteral\()(.*?)(\)rawliteral";)', text, re.S)
    return m

if literal("WEB_CONFIG_SETTINGS_HTML"):
    print("deja transforme"); sys.exit(0)
m = literal("WEB_CONFIG_MENU_HTML")
H = m.group(2)

def must(cond, msg):
    if not cond: raise SystemExit("ERREUR : " + msg)

# ---------------------------------------------------------------- page REGLAGES
S = H
must(S.count("<title>RecalBox DMD</title>") == 1, "title")
S = S.replace("<title>RecalBox DMD</title>", "<title>RecalBox DMD - R&eacute;glages</title>")
m_logo = re.search(r'<div class="logo-wrap">.*?</div>\n<div class="tagline"[^\n]*</div>\n', S, re.S)
must(m_logo, "logo/tagline")
S = S[:m_logo.start()] + S[m_logo.end():]
m_menu = re.search(r'<div class="section">\n<div class="menu">.*?<div class="small"[^\n]*</div>\n</div>\n', S, re.S)
must(m_menu, "section menu")
S = S[:m_menu.start()] + S[m_menu.end():]
NAV = ('<div class="topnav">\n'
       '<a href="/" onclick="showPageLoadingOverlay()" data-i18n="nav_home">&#x1F3E0; Accueil</a>\n'
       '<a href="/config/settings" onclick="showPageLoadingOverlay()" class="active" data-i18n="nav_settings">&#x2699; R&eacute;glages</a>\n'
       '<a href="/config/basic" onclick="showPageLoadingOverlay()" data-i18n="nav_basic">&#x1F4A1; Affichage</a>\n'
       '<a href="/config/playlist" onclick="showPageLoadingOverlay()" data-i18n="nav_playlist">&#x1F4BF; Playlist</a>\n'
       '<a href="/config/network" onclick="showPageLoadingOverlay()" data-i18n="nav_network">&#x1F4F6; Wi-Fi</a>\n'
       '<a href="/config/widgets" onclick="showPageLoadingOverlay()" data-i18n="nav_deco">&#x2728; Widgets &amp; Horloge</a>\n'
       '<a href="/config/media" onclick="showPageLoadingOverlay()" data-i18n="nav_media">&#x1F4BF; M&eacute;dias</a>\n'
       '<a href="/config/button" onclick="showPageLoadingOverlay()" data-i18n="nav_button">&#x1F518; Bouton</a>\n'
       '</div>\n<h1 data-i18n="h1">R&eacute;glages</h1>\n')
must(S.count('<div class="fwbox">') == 1, "fwbox")
S = S.replace('<div class="fwbox">', NAV + '<div class="fwbox">')
# dictionnaire : titres propres, plus de cles du menu
for lang, t, h in (("fr", "RecalBox DMD - Réglages", "Réglages"), ("en", "RecalBox DMD - Settings", "Settings"), ("es", "RecalBox DMD - Ajustes", "Ajustes")):
    old = "\n" + lang + ":{title:'RecalBox DMD',"
    must(S.count(old) == 1, "dico " + lang)
    S = S.replace(old, "\n" + lang + ":{title:'" + t + "',h1:'" + h + "',")
S = re.sub(r",(?:menu_[a-z]+|tagline|small_hint):'(?:[^'\\]|\\.)*'", "", S)
S = re.sub(r"\n\.(?:logo-wrap|tagline|menu)[^\n]*\{[^\n]*\}", "", S)
S = re.sub(r"\n\.logo-wrap img\{[^\n]*\}", "", S)
S = S.replace("renderFw();\n}\nfunction setLang", "renderFw();\n}\nfunction setLang")  # no-op : renderFw() reste dans applyLang (bloc firmware ici)

# ---------------------------------------------------------------- nouvelle page d'ACCUEIL (menu seul)
m_head = re.search(r"^(.*?</head>\n)", H, re.S); must(m_head, "head")
head = m_head.group(1)
head = re.sub(r"\n\.(?:fwbox|otabtn|fwnew|featinfo|hbtn|desc|btn-row|row input)[^\n]*\{[^\n]*\}", "", head)
head = re.sub(r"\n#featInfoBackdrop[^\n]*\{[^\n]*\}", "", head)
m_ov = re.search(r'<div id="pageLoadingOverlay">.*?<div class="logo-wrap">', H, re.S); must(m_ov, "overlay..aide")
top_blocks = m_ov.group(0)[:-len('<div class="logo-wrap">')]           # overlay + langue + aide
m_logo2 = re.search(r'<div class="logo-wrap">.*?</div>\n<div class="tagline"[^\n]*</div>\n', H, re.S); must(m_logo2, "logo accueil")
menu_links = re.findall(r'<a class="btn" href="/config/[a-z]+"[^\n]*</a>\n', H); must(len(menu_links) == 6, "6 boutons de menu")
settings_btn = '<a class="btn" href="/config/settings" onclick="showPageLoadingOverlay()" data-i18n="menu_settings">&#x2699; R&eacute;glages</a>\n'
m_small = re.search(r'<div class="small"[^\n]*</div>\n', H); must(m_small, "small")
body_html = ("<body>\n" + top_blocks + m_logo2.group(0) + '<div class="section">\n<div class="menu">\n' + settings_btn + "".join(menu_links) + "</div>\n" + m_small.group(0) + "</div>\n")
# dictionnaire du menu : on garde les entrees utiles de l'ancien
dico = re.search(r"const MENU_I18N=\{\n(fr:\{.*\},)\n(en:\{.*\},)\n(es:\{.*\})\n\};", H); must(dico, "MENU_I18N")
keep = ("title", "tagline", "menu_basic", "menu_playlist", "menu_network", "menu_deco", "menu_media", "menu_button", "small_hint")
extra = {"fr": "&#x2699; Réglages", "en": "&#x2699; Settings", "es": "&#x2699; Ajustes"}
lines = []
for i, lang in enumerate(("fr", "en", "es")):
    ents = re.findall(r"([A-Za-z0-9_]+):'((?:[^'\\]|\\.)*)'", dico.group(i + 1))
    d = {k: v for k, v in ents}
    must(all(k in d for k in keep), "cle de menu manquante en " + lang)
    parts = ["menu_settings:'" + extra[lang] + "'"] + [k + ":'" + d[k] + "'" for k in keep] + ["...HELP_I18N." + lang]
    lines.append(lang + ":{" + ",".join(parts) + "}")
script = ("<script>\nconst HELP_I18N=window.CFG_HELP;\nconst MENU_I18N={\n" + ",\n".join(lines) + "\n};\nlet currentLang='fr';\n"
          "function showPageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='flex';}\n"
          "function hidePageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='none';}\n"
          "function tr(k){return (MENU_I18N[currentLang]&&MENU_I18N[currentLang][k])||(window.CFG_I18N&&CFG_I18N[currentLang]&&CFG_I18N[currentLang][k])||MENU_I18N.fr[k]||(window.CFG_I18N&&CFG_I18N.fr&&CFG_I18N.fr[k])||k;}\n"
          "function applyLang(backendLang){\n"
          "  const stored=localStorage.getItem('dmd_lang');\n"
          "  if(stored&&MENU_I18N[stored]){currentLang=stored;}\n"
          "  else if(backendLang&&MENU_I18N[backendLang]){currentLang=backendLang;}\n"
          "  else{const nav=(navigator.language||'').substring(0,2);currentLang=MENU_I18N[nav]?nav:'fr';}\n"
          "  document.documentElement.lang=currentLang;\n"
          "  document.title=tr('title');\n"
          "  document.querySelectorAll('[data-i18n]').forEach(function(el){el.innerHTML=tr(el.dataset.i18n);});\n"
          "  document.getElementById('langSelect').value=currentLang;\n"
          "}\n"
          "function setLang(code){\n"
          "  localStorage.setItem('dmd_lang',code);\n"
          "  applyLang();\n"
          "  fetch('/save-language',{method:'POST',body:'language='+code,headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});\n"
          "}\n"
          "// /load : lu par cfg.js au passage (version du firmware -> avis de mise a jour affiche en haut de CHAQUE page, accueil comprise)\n"
          "fetch('/lang').then(function(r){return r.json();}).then(function(d){applyLang(d.language);if(d.first_boot==='1'&&!sessionStorage.getItem('dmd_help_seen')){sessionStorage.setItem('dmd_help_seen','1');showHelpModal();}}).catch(function(){applyLang();}).then(function(){return fetch('/load');}).catch(function(){}).finally(hidePageLoadingOverlay);\n"
          "</script>\n<script src=\"/native.js\"></script>\n</body>\n</html>\n")
NEWHOME = head + body_html + script

# ---------------------------------------------------------------- lien Reglages dans les autres pages
PAGES = ["WEB_CONFIG_BASIC_HTML", "WEB_CONFIG_PLAYLIST_HTML", "WEB_CONFIG_NETWORK_HTML", "WEB_CONFIG_CLOCK_HTML", "WEB_CONFIG_BUTTON_HTML", "WEB_CONFIG_DECO_HTML",
         "WEB_CONFIG_PLACE_HTML", "WEB_CONFIG_EVENTS_HTML", "WEB_CONFIG_CLOCKCOLORS_HTML", "WEB_CONFIG_QUOTES_HTML", "WEB_CONFIG_MEDIA_HTML"]
LINK = '<a href="/config/settings" onclick="showPageLoadingOverlay()" data-i18n="nav_settings">&#x2699; R&eacute;glages</a>\n'
HOME_A = re.compile(r'(<a href="/" onclick="showPageLoadingOverlay\(\)"[^\n]*data-i18n="nav_home">[^\n]*</a>\n)')
new_text = text
done = 0
for name in PAGES:
    mm = literal(name); must(mm, "bloc " + name)
    h = mm.group(2)
    if "/config/settings" in h: continue
    c = len(HOME_A.findall(h))
    if c != 1:
        print(f"  ATTENTION {name} : {c} lien(s) Accueil dans le menu -> pas de lien Reglages ajoute"); continue
    h2 = HOME_A.sub(lambda x: x.group(1) + LINK, h, count=1)
    new_text = new_text.replace(mm.group(0), mm.group(1) + h2 + mm.group(3), 1); done += 1
print(f"lien Reglages ajoute dans {done} / {len(PAGES)} pages")

# ---------------------------------------------------------------- ecriture : accueil reduit + page reglages juste apres
m2 = re.search(r'(static const char WEB_CONFIG_MENU_HTML\[\] PROGMEM = R"rawliteral\()(.*?)(\)rawliteral";)', new_text, re.S)
repl = m2.group(1) + NEWHOME + m2.group(3) + "\n\n// v347 -- page REGLAGES (/config/settings) : ex-contenu de l'accueil (luminosite, mode natif, firmware / mise a jour OTA)\nstatic const char WEB_CONFIG_SETTINGS_HTML[] PROGMEM = R\"rawliteral(" + S + ")rawliteral\";"
new_text = new_text.replace(m2.group(0), repl, 1)
print(f"accueil : {len(H)} -> {len(NEWHOME)} o ; page reglages : {len(S)} o")
if DRY: print("--dry-run : rien ecrit"); sys.exit(0)
SRC.write_bytes((new_text.replace("\n", "\r\n") if crlf else new_text).encode("utf-8"))
print("ecrit")
