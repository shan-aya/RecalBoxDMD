"""Regenere web_config_html_gz.h depuis les blocs WEB_CONFIG_*_HTML
de web_config.h (gzip + tableau C uint8_t PROGMEM). A relancer apres CHAQUE
modification du HTML/JS source -- voir compile.ps1/compile_and_merge.bat qui
l'appellent automatiquement.
"""
import gzip
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "web_config.h"
DST = ROOT / "web_config_html_gz.h"

src = SRC.read_text(encoding="utf-8")


# v335+ -- fichiers PARTAGES (web_shared/), servis a part avec cache navigateur longue duree ; le hash du contenu remplace @@CFGCSS@@ dans les pages
import hashlib
SHARED_DIR = ROOT / "web_shared"
CFG_CSS = (SHARED_DIR / "cfg.css").read_bytes().replace(b"\r\n", b"\n")
CFG_CSS_HASH = hashlib.sha1(CFG_CSS).hexdigest()[:8]
CFG_JS = b"".join((SHARED_DIR / f).read_bytes().replace(b"\r\n", b"\n") + b"\n" for f in ("cfg.js", "cfg_help.js", "cfg_i18n.js", "cfg_i18n_extra.js") if (SHARED_DIR / f).exists())   # v344 : bundle unique /cfg.js
CFG_JS_HASH = hashlib.sha1(CFG_JS).hexdigest()[:8]


def extract(name):
    pat = re.compile(
        r'static const char ' + re.escape(name) + r'\[\] PROGMEM = R"rawliteral\((.*?)\)rawliteral";',
        re.DOTALL,
    )
    m = pat.search(src)
    if not m:
        raise SystemExit(f"ERREUR: bloc {name} introuvable dans web_config.h")
    return m.group(1).replace("@@CFGCSS@@", CFG_CSS_HASH).replace("@@CFGJS@@", CFG_JS_HASH)


def to_c_array(data: bytes, name: str) -> str:
    lines = [f"static const uint8_t {name}[] PROGMEM = {{"]
    for i in range(0, len(data), 20):
        chunk = data[i:i + 20]
        lines.append("  " + ", ".join(f"0x{b:02x}" for b in chunk) + ",")
    lines.append("};")
    lines.append(f"static const size_t {name}_LEN = {len(data)};")
    return "\n".join(lines)


# v266 -- budget de poids (gzip) des pages ajoutees : le build echoue au-dela (les pages existantes ne sont pas concernees)
PAGE_BUDGET_GZ = {"WEB_CONFIG_SETTINGS_HTML": 12288, "WEB_CONFIG_BRIGHT_HTML": 12288, "WEB_CONFIG_BUTTON_HTML": 12288, "WEB_CONFIG_DECO_HTML": 12288, "WEB_CONFIG_PLACE_HTML": 12288, "WEB_CONFIG_DIAG_HTML": 12288, "WEB_CONFIG_EVENTS_HTML": 12288, "WEB_CONFIG_QUOTES_HTML": 12288, "WEB_CONFIG_CLOCKCOLORS_HTML": 12288, "WEB_CONFIG_SPORTS_HTML": 12288, "WEB_CONFIG_SCHEDULE_HTML": 12288}

page_names = [
    "WEB_CONFIG_MENU_HTML",
    "WEB_CONFIG_SETTINGS_HTML",   # v347 -- page Reglages
    "WEB_CONFIG_BASIC_HTML",
    "WEB_CONFIG_PLAYLIST_HTML",
    "WEB_CONFIG_NETWORK_HTML",
    "WEB_CONFIG_CLOCK_HTML",
    "WEB_CONFIG_BUTTON_HTML",   # v265 -- bouton physique
    "WEB_CONFIG_DECO_HTML",     # v266 -- decor (sequence horloge + widgets)
    "WEB_CONFIG_PLACE_HTML",    # v273 -- lieu (ephemeride)
    "WEB_CONFIG_DIAG_HTML",     # v391 -- diagnostic Wi-Fi / Recalbox
    "WEB_CONFIG_EVENTS_HTML",   # v274 -- evenements (compte a rebours)
    "WEB_CONFIG_QUOTES_HTML",   # v283 -- citations (themes)
    "WEB_CONFIG_CLOCKCOLORS_HTML",   # v294 -- couleurs des horloges
    "WEB_CONFIG_SPORTS_HTML",   # v405 -- widget Scores en direct
    "WEB_CONFIG_SCHEDULE_HTML",   # v443 -- periodes d'activation des widgets
    "WEB_CONFIG_MEDIA_HTML",
    "WEB_CONFIG_BRIGHT_HTML",   # v357 -- planificateur de luminosite
    "WEB_CONFIG_AP_HTML",
]

# v405 -- PAQUET DE PAGES SUR LA SD : toutes les pages (sauf la page du mode AP, indispensable sans Wi-Fi/SD) et cfg.js ne sont plus embarques dans le firmware (~170 Ko) mais concatenees (gzip) dans UN fichier
# `pack_<hash>.bin` ecrit sur la SD (/web/) ; le firmware connait seulement l'annuaire (nom, decalage, longueur) genere ici + le hash. Le hash est celui du CONTENU : un firmware ne sert jamais le paquet d'un autre.
# Le paquet est publie dans widget_assets/web/<hash>/ (pack.bin + index.json) ; le firmware le telecharge s'il manque (voir ota_update.h otaInstallBootAnim, g_webPackDl).
EMBEDDED = {"WEB_CONFIG_AP_HTML"}
parts = []
pack = bytearray(); pack_dir = []
def pack_add(key, gzdata):
    pack_dir.append((key, len(pack), len(gzdata))); pack.extend(gzdata)
for name in page_names:
    html = extract(name)
    gz = gzip.compress(html.encode("utf-8"), compresslevel=9, mtime=0)
    budget = PAGE_BUDGET_GZ.get(name)
    if budget and len(gz) > budget:
        raise SystemExit(f"ERREUR: {name} = {len(gz)} octets gzip > budget {budget} (poids des pages web, voir DECISIONS.md)")
    if name in EMBEDDED: parts.append(to_c_array(gz, f"{name}_GZ"))
    else: pack_add(name[len("WEB_CONFIG_"):-len("_HTML")].lower(), gz)

# fichiers partages : le CSS (1 Ko) reste embarque, le JS (12 Ko) va dans le paquet
parts.append(to_c_array(gzip.compress(CFG_CSS, compresslevel=9, mtime=0), "WEB_CFG_CSS_GZ"))
pack_add("cfgjs", gzip.compress(CFG_JS, compresslevel=9, mtime=0))
PACK_HASH = hashlib.sha256(bytes(pack)).hexdigest()[:8]
parts.append(f'#define WEB_PACK_HASH "{PACK_HASH}"')
parts.append(f"static const size_t WEB_PACK_SIZE = {len(pack)};")
parts.append(f'#define WEB_PACK_SHA256 "{hashlib.sha256(bytes(pack)).hexdigest()}"   // v406 : verifie au demarrage (webPackOk(true)) : une alteration de MEME taille est detectee et le paquet retelecharge')
parts.append("struct WebPackEnt { const char *name; uint32_t off; uint32_t len; };")
parts.append("static const WebPackEnt WEB_PACK_DIR[] = {" + ", ".join(f'{{"{k}", {o}, {l}}}' for k, o, l in pack_dir) + "};")
parts.append("#define WEB_PACK_COUNT ((unsigned)(sizeof(WEB_PACK_DIR) / sizeof(WEB_PACK_DIR[0])))")
PACK_OUT = ROOT / "_web_pack" / PACK_HASH
PACK_OUT.mkdir(parents=True, exist_ok=True)
(PACK_OUT / "pack.bin").write_bytes(bytes(pack))
(PACK_OUT / "index.json").write_text('{\n  "pack_size": %d,\n  "pack_sha256": "%s"\n}\n' % (len(pack), hashlib.sha256(bytes(pack)).hexdigest()), encoding="ascii", newline="\n")

out = [
    "// Fichier GENERE -- ne pas editer a la main.",
    "// Contenu HTML gzip-compresse des pages WEB_CONFIG_*_HTML (voir web_config.h).",
    "// IMPORTANT : regenere automatiquement par compile.ps1/compile_and_merge.bat -- si vous compilez",
    "// autrement (Arduino IDE, arduino-cli directement), relancez",
    "// tools/gen_web_config_gz.py a la main apres CHAQUE modification du HTML/JS",
    "// source dans web_config.h.",
    "",
]
out.extend(parts)
out.append("")

DST.write_text("\n".join(out), encoding="utf-8", newline="\n")

for name in page_names:
    html = extract(name)
    gz = gzip.compress(html.encode("utf-8"), compresslevel=9, mtime=0)
    budget = PAGE_BUDGET_GZ.get(name)
    if budget and len(gz) > budget:
        raise SystemExit(f"ERREUR: {name} = {len(gz)} octets gzip > budget {budget} (poids des pages web, voir DECISIONS.md)")
    print(f"{name}: {len(html)} octets -> gzip {len(gz)} octets")
print(f"cfg.css: {len(CFG_CSS)} octets -> gzip {len(gzip.compress(CFG_CSS, compresslevel=9, mtime=0))} octets (hash {CFG_CSS_HASH})")
print(f"cfg.js: {len(CFG_JS)} octets -> gzip {len(gzip.compress(CFG_JS, compresslevel=9, mtime=0))} octets (hash {CFG_JS_HASH})")
print(f"paquet SD : {len(pack)} octets, hash {PACK_HASH}, {len(pack_dir)} entrees -> {PACK_OUT}")
print("Ecrit:", DST)
