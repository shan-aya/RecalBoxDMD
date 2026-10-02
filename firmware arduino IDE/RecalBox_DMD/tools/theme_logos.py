#!/usr/bin/env python3
"""Logos de THEME Recalbox -> .raw565 128x32 pour la SD du DMD (+ verification du theme-hub).

Moteur unique (pas de dependance a l'interface) : conversion (SVG/PNG), alias des systemes virtuels, index
_index.bin, suivi _source.json, detection des logos d'un theme (modele du theme.xml puis heuristique), lecture du
catalogue https://gitlab.com/recalbox/themes/theme-hub (nouveaux themes / mises a jour).

Dependances : pillow, numpy, resvg-py (pip install resvg-py pillow numpy). Stdlib pour le reseau et les ZIP.

Usage (ligne de commande) :
    python theme_logos.py check   [--out <dossier _themes>] [--rb <\\\\RECALBOX\\share\\themes>] [--no-hub]
    python theme_logos.py convert <theme-hub | dossier> [--source hub|rb|dir] [--out <dossier _themes>] [--rb ...]
        (<theme-hub> = nom de dossier du hub, ex. bounitos-midnight ; ou chemin d'un dossier de theme)

Sortie : <out>/<nom du theme, 31 car. max>/<systeme>.raw565 (8192 o) + _index.bin + _source.json.
Sur la SD : systems/_defaults/_themes/<nom>/ (le firmware v233 lit ce chemin, voir DECISIONS.md).

safe-modify -- v1 - 2026-10-03 - creation (prototype valide sur midnight : logos RB1 identiques au prototype).
"""
import argparse
import hashlib
import io
import json
import os
import re
import struct
import sys
import time
import urllib.request
import zipfile

W, H, SS = 128, 32, 8
PIPELINE_VERSION = 1          # a incrementer quand le rendu change (declenche "a reconvertir" dans check)
HUB_BASE = "https://gitlab.com/recalbox/themes/theme-hub/-/raw/main"
HUB_ZIP_MIRROR = "https://media.recalbox.com/hub/-/raw/main"
DEFAULT_RB_THEMES = r"\\RECALBOX\share\themes"
USER_AGENT = "RecalBoxDMD-Toolkit/theme_logos"


# --------------------------------------------------------------------------- noms
def theme_dir_name(folder):
    """Meme assainissement que le firmware (CMD=theme) : [A-Za-z0-9._-], 31 car. max."""
    clean = re.sub(r"[^A-Za-z0-9._-]", "", folder or "")[:31]
    return "" if clean in ("", ".", "..") else clean


def fnv1a32(name):
    """Hash des noms du fichier _index.bin (identique au firmware : FNV-1a 32 bits sur le nom en minuscules)."""
    h = 2166136261
    for b in name.lower().encode("ascii", "replace"):
        h = ((h ^ b) * 16777619) & 0xFFFFFFFF
    return h


# --------------------------------------------------------------------------- rendu
def _imports():
    import numpy as np
    from PIL import Image
    return np, Image


def _render_svg(svg_bytes, height):
    import resvg_py
    np, Image = _imports()
    txt = svg_bytes.decode("utf-8", errors="replace")

    def fix_root(m):
        tag = m.group(0)
        if "viewBox" in tag:   # unites mixtes (ex. height="29.01mm") : on repart du viewBox
            tag = re.sub(r"\s(width|height)=\"[^\"]*\"", "", tag)
        return tag

    txt = re.sub(r"<svg\b[^>]*>", fix_root, txt, count=1)
    png = resvg_py.svg_to_bytes(svg_string=txt, height=height)
    return Image.open(io.BytesIO(bytes(png))).convert("RGBA")


def _lighten_dark(img, thr=0.10, bigfrac=0.18, lift=0.38):
    """Quasi-noir -> blanc (sauf grand aplat clair, ex. cadre blanc 3DO) puis releve les couleurs sombres (teinte gardee)."""
    np, Image = _imports()
    a = np.asarray(img, dtype=np.float32).copy()
    lum = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) / 255.0
    if ((a[..., 3] > 200) & (lum > 0.80)).mean() >= bigfrac:
        return img
    m = (lum < thr) & (a[..., 3] > 0)
    a[m, 0:3] = 255.0
    lum2 = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) / 255.0
    dk = (a[..., 3] > 0) & (lum2 >= thr) & (lum2 < lift)
    f = np.minimum(lift / np.maximum(lum2[dk], 1e-3), 3.0)
    a[dk, 0:3] = np.minimum(a[dk, 0:3] * f[:, None], 255.0)
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def _fit(big):
    """RGBA grande taille -> canvas RGB 128x32 (rognage des marges, ajustement proportionnel centre, filtre BOX)."""
    np, Image = _imports()
    bb = big.split()[3].point(lambda v: 255 if v > 8 else 0).getbbox()
    if bb:
        big = big.crop(bb)
    big = _lighten_dark(big)
    bg = Image.new("RGBA", big.size, (0, 0, 0, 255))
    bg.alpha_composite(big)
    rgb = bg.convert("RGB")
    sc = min(W / rgb.width, H / rgb.height)
    nw, nh = max(1, round(rgb.width * sc)), max(1, round(rgb.height * sc))
    small = rgb.resize((nw, nh), Image.BOX)
    canvas = Image.new("RGB", (W, H), (0, 0, 0))
    canvas.paste(small, ((W - nw) // 2, (H - nh) // 2))
    return canvas


def convert_bytes(data, is_svg):
    """Octets d'un logo (SVG ou PNG) -> 8192 octets RGB565 little-endian."""
    np, Image = _imports()
    if is_svg:
        big = _render_svg(data, H * SS)
    else:
        big = Image.open(io.BytesIO(data)).convert("RGBA")
    a = np.asarray(_fit(big), dtype=np.uint16)
    v = ((a[..., 0] & 0xF8) << 8) | ((a[..., 1] & 0xFC) << 3) | (a[..., 2] >> 3)
    return v.astype("<u2").tobytes()


# --------------------------------------------------------------------------- sources (dossier / ZIP)
class DirSource:
    kind = "dir"

    def __init__(self, root):
        self.root = root

    def files(self):
        out = []
        for base, _dirs, names in os.walk(self.root):
            for n in names:
                out.append(os.path.relpath(os.path.join(base, n), self.root).replace("\\", "/"))
        return out

    def read(self, rel):
        with open(os.path.join(self.root, rel), "rb") as f:
            return f.read()


class ZipSource:
    kind = "zip"

    def __init__(self, path):
        self.zf = zipfile.ZipFile(path)
        names = [n for n in self.zf.namelist() if not n.endswith("/")]
        # un dossier racine unique contenant theme.xml : on le traite comme la racine du theme
        self.prefix = ""
        cands = [n for n in names if n.lower().endswith("theme.xml")]
        if cands:
            best = min(cands, key=lambda n: n.count("/"))
            self.prefix = best[: -len("theme.xml")]
        self._names = names

    def files(self):
        return [n[len(self.prefix):] for n in self._names if n.startswith(self.prefix)]

    def read(self, rel):
        return self.zf.read(self.prefix + rel)


# --------------------------------------------------------------------------- detection des logos
IMG_EXT = (".svg", ".png")
# suffixes de decoration courants autour du nom de systeme dans les themes
_STRIP = [r"\s*-\s*whlogo$", r"[-_ ]?logo$", r"^logo[-_ ]?"]


def known_systems_from_dir(path):
    """Noms de systemes connus = noms des .raw565 par defaut (sd_card/systems/_defaults)."""
    out = set()
    if path and os.path.isdir(path):
        for n in os.listdir(path):
            if n.lower().endswith(".raw565"):
                out.add(os.path.splitext(n)[0].lower())
    return out


def _aspect(src, rel):
    """Rapport largeur/hauteur d'une image du theme (SVG : viewBox ; PNG : taille), None si illisible."""
    try:
        data = src.read(rel)
        if rel.lower().endswith(".svg"):
            head = data[:2048].decode("utf-8", errors="replace")
            m = re.search(r"viewBox=\"\s*[-\d.]+[ ,]+[-\d.]+[ ,]+([\d.]+)[ ,]+([\d.]+)\s*\"", head)
            if m and float(m.group(2)) > 0:
                return float(m.group(1)) / float(m.group(2))
            w = re.search(r"\swidth=\"([\d.]+)", head)
            h = re.search(r"\sheight=\"([\d.]+)", head)
            return float(w.group(1)) / float(h.group(1)) if w and h and float(h.group(1)) > 0 else None
        _np, Image = _imports()
        with Image.open(io.BytesIO(data)) as im:
            return im.width / im.height if im.height else None
    except Exception:
        return None


def _looks_like_logos(src, files, sample=12, min_ratio=1.6):
    """Un dossier de logos de systeme contient des images LARGES (mediane largeur/hauteur >= 1,6)."""
    if len(files) < 25:
        return True   # pas assez pour juger ; le recouvrement des noms tranchera
    step = max(1, len(files) // sample)
    ratios = sorted(r for r in (_aspect(src, f) for f in files[::step][:sample]) if r)
    return bool(ratios) and ratios[len(ratios) // 2] >= min_ratio


def _xml_logo_templates(src):
    """Modeles de chemin 'name="logo"' ... path="...$system..." du theme.xml (attributs path dupliques tolere : regex)."""
    names = [f for f in src.files() if f.lower() == "theme.xml"]
    if not names:
        return []
    try:
        xml = src.read(names[0]).decode("utf-8", errors="replace")
    except Exception:
        return [], {}

    def compile_tpl(p):
        rel = re.sub(r"^\$\{root\}/|^\./", "", p)
        rx = re.escape(rel).replace(re.escape("$system"), r"(?P<sid>[^/]+?)")
        try:
            return re.compile("^" + rx + "$", re.I)
        except re.error:
            return None

    base, variants = [], {}
    for tag in re.findall(r"<image\b[^>]*\bname=\"logo\"[^>]*>", xml, flags=re.S | re.I):
        for p in re.findall(r"(?<![\w.])path=\"([^\"]*\$system(?![\w.{])[^\"]*)\"", tag):
            rx = compile_tpl(p)
            if rx:
                base.append(rx)
        # variantes de region/langue : path.EU / path.JP / path.US / path.fr ...
        for key, p in re.findall(r"\bpath\.([A-Za-z]{2})=\"([^\"]*\$system(?![\w.{])[^\"]*)\"", tag):
            rx = compile_tpl(p)
            if rx:
                variants.setdefault(key.lower(), []).append(rx)
    return base, variants


def prefer_keys(language):
    """Ordre de preference des variantes pour une langue Recalbox (ex. 'en_US' -> ['en','us'], 'fr_FR' -> ['fr','eu'])."""
    m = re.match(r"^([a-z]{2})_([A-Z]{2})$", language or "")
    if not m:
        return []
    lang, cc = m.group(1), m.group(2)
    region = "us" if cc == "US" else "jp" if cc == "JP" else "eu"
    return [lang, region]


def find_logos(src, known=None, prefer=()):
    """Retourne ({systeme: chemin relatif}, methode). Methode 'modele' (theme.xml) ou 'heuristique' (dossier).
    `prefer` = cles de variantes (langue/region) : le logo de BASE reprend la variante que le theme definit pour elle
    (ES a pris 'megadrive - whlogo-us.svg' pour une Recalbox en en_US)."""
    files = [f for f in src.files() if f.lower().endswith(IMG_EXT)]
    found = {}
    base_tpl, var_tpl = _xml_logo_templates(src)
    for rx in base_tpl:
        for f in files:
            m = rx.match(f)
            if m:
                sid = m.group("sid").lower()
                if sid not in found or (f.lower().endswith(".svg") and not found[sid].lower().endswith(".svg")):
                    found[sid] = f
    if len(found) >= 20:
        chosen = {}   # systeme -> (rang de preference, fichier) ; rang le plus bas = prefere
        for rank, key in enumerate(prefer):
            for rx in var_tpl.get(key, []):
                for f in files:
                    m = rx.match(f)
                    if m:
                        sid = m.group("sid").lower()
                        if sid not in chosen or rank < chosen[sid][0]:
                            chosen[sid] = (rank, f)
        used = 0
        for sid, (_rank, f) in chosen.items():
            if found.get(sid) != f:
                found[sid] = f
                used += 1
        return found, "modele" + (f"+variantes({','.join(prefer)}:{used})" if used else "")
    if not known:
        return found, "modele" if found else "aucune"
    # heuristique : le dossier dont les noms recouvrent le plus les systemes connus ET dont les images ressemblent a des
    # logos (larges ; les vignettes carrees d'un theme ne sont pas des logos)
    best, best_score = {}, 0
    by_dir = {}
    for f in files:
        by_dir.setdefault(f.rsplit("/", 1)[0] if "/" in f else "", []).append(f)
    for d, fl in by_dir.items():
        if not _looks_like_logos(src, fl):
            continue
        cur = {}
        for f in fl:
            stem = os.path.splitext(f.rsplit("/", 1)[-1])[0].lower()
            cands = [stem] + [re.sub(p, "", stem) for p in _STRIP]
            for c in cands:
                if c in known:
                    if c not in cur or (f.lower().endswith(".svg") and not cur[c].lower().endswith(".svg")):
                        cur[c] = f
                    break
        if len(cur) > best_score:
            best, best_score = cur, len(cur)
    if best_score >= 25:
        return best, "heuristique"
    return found, "modele" if found else "aucune"


# --------------------------------------------------------------------------- conversion d'un theme
def convert_theme(src, out_dir, known=None, log=print, hub_info=None, source_label="dir", prefer=()):
    """Convertit les logos de `src` dans out_dir. Retourne le dict _source.json ecrit."""
    logos, method = find_logos(src, known, prefer)
    if not logos:
        raise RuntimeError("aucun logo de systeme detecte dans ce theme")
    os.makedirs(out_dir, exist_ok=True)
    made, errors = {}, []
    for sid, rel in sorted(logos.items()):
        try:
            data = convert_bytes(src.read(rel), rel.lower().endswith(".svg"))
        except Exception as e:  # un logo defectueux ne bloque pas le theme
            errors.append((sid, str(e)[:80]))
            continue
        with open(os.path.join(out_dir, sid + ".raw565"), "wb") as f:
            f.write(data)
        made[sid] = rel
    # alias : 'auto-X' (systemes virtuels nommes par le theme) -> 'X' (SystemId envoye par ES), sans ecraser un vrai 'X'
    alias = []
    for sid in list(made):
        if sid.startswith("auto-") and len(sid) > 5 and sid[5:] not in made:
            a = sid[5:]
            with open(os.path.join(out_dir, sid + ".raw565"), "rb") as f, open(os.path.join(out_dir, a + ".raw565"), "wb") as g:
                g.write(f.read())
            alias.append(a)
    n_idx = write_index(out_dir)
    sig = logo_signature(logos, src)
    info = {
        "pipeline": PIPELINE_VERSION,
        "source": source_label,
        "method": method,
        "prefer": list(prefer),
        "logo_count": len(made),
        "alias_count": len(alias),
        "index_count": n_idx,
        "errors": errors[:20],
        "signature": sig,
        "converted": time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    if hub_info:
        info.update(hub_info)
    with open(os.path.join(out_dir, "_source.json"), "w", encoding="utf-8") as f:
        json.dump(info, f, indent=2, ensure_ascii=False)
    log(f"{len(made)} logos ({method}) + {len(alias)} alias, index {n_idx}, {len(errors)} echec(s)")
    return info


def write_index(out_dir):
    stems = [os.path.splitext(n)[0] for n in os.listdir(out_dir) if n.lower().endswith(".raw565")]
    hashes = sorted({fnv1a32(s) for s in stems})
    with open(os.path.join(out_dir, "_index.bin"), "wb") as f:
        f.write(b"".join(struct.pack("<I", h) for h in hashes))
    return len(hashes)


def logo_signature(logos, src):
    """Empreinte du contenu des logos (noms + contenu) : detecte une mise a jour du theme sans reconvertir."""
    h = hashlib.sha1()
    for sid, rel in sorted(logos.items()):
        h.update(sid.encode())
        try:
            h.update(hashlib.sha1(src.read(rel)).digest())
        except Exception:
            pass
    return h.hexdigest()


# --------------------------------------------------------------------------- theme-hub
def _http_get(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def hub_catalog(log=print):
    """[{folder, active, name, version, zips:[...], error?}] depuis list.json + descriptor.json de chaque theme."""
    out = []
    lst = json.loads(_http_get(f"{HUB_BASE}/list.json").decode("utf-8-sig"))
    for t in lst.get("themes", []):
        row = {"folder": t.get("folder", ""), "active": bool(t.get("active", True))}
        try:
            d = json.loads(_http_get(f"{HUB_BASE}/{row['folder']}/descriptor.json").decode("utf-8-sig"))
            row.update(name=d.get("name", row["folder"]), version=d.get("version"),
                       zips=[f.get("file") for f in d.get("files", []) if f.get("file")])
        except Exception as e:
            row["error"] = str(e)[:80]
        out.append(row)
    return out


def hub_download(folder, zipname, cache_dir, log=print):
    """Telecharge le ZIP du hub (cache, reprise non geree). Retourne le chemin local."""
    os.makedirs(cache_dir, exist_ok=True)
    dst = os.path.join(cache_dir, f"{folder}__{zipname}")
    url = f"{HUB_BASE}/{folder}/{urllib.request.quote(zipname)}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=60) as r:
        total = int(r.headers.get("Content-Length") or 0)
        if os.path.exists(dst) and total and os.path.getsize(dst) == total:
            log(f"ZIP deja en cache ({total/1e6:.0f} Mo)")
            return dst
        tmp = dst + ".part"
        got, last = 0, 0
        with open(tmp, "wb") as f:
            while True:
                chunk = r.read(1 << 20)
                if not chunk:
                    break
                f.write(chunk)
                got += len(chunk)
                if got - last >= 20 << 20:
                    last = got
                    log(f"  telecharge {got/1e6:.0f}/{total/1e6:.0f} Mo")
    os.replace(tmp, dst)
    return dst


def default_cache_dir():
    base = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
    return os.path.join(base, "RecalBoxDMD", "theme_cache")


def _read_source_json(out_root, folder):
    p = os.path.join(out_root, theme_dir_name(folder), "_source.json")
    try:
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def read_rb_language(rb_themes):
    """system.language de la Recalbox (ex. en_US) lu a cote du dossier des themes ; en_US par defaut."""
    try:
        conf = os.path.join(os.path.dirname(os.path.normpath(rb_themes)), "system", "recalbox.conf")
        with open(conf, encoding="utf-8", errors="replace") as f:
            for line in f:
                line = line.strip()
                if line.startswith("system.language="):
                    return line.split("=", 1)[1].strip()
    except Exception:
        pass
    return "en_US"


def check_status(out_root, rb_themes=None, use_hub=True, known=None, log=print, prefer=()):
    """Etat de chaque theme : NOUVEAU (jamais converti), MAJ (version du hub / logos du theme installe / rendu), A JOUR."""
    rows = []
    hub = []
    if use_hub:
        try:
            hub = hub_catalog(log)
        except Exception as e:
            log(f"theme-hub injoignable : {e}")
    seen = set()
    for h in hub:
        if not h.get("active", True):
            continue
        seen.add(h["folder"])
        local = _read_source_json(out_root, h["folder"])
        st, why = "NOUVEAU", "jamais converti"
        if local:
            if local.get("pipeline", 0) < PIPELINE_VERSION:
                st, why = "MAJ", f"rendu v{local.get('pipeline')} -> v{PIPELINE_VERSION}"
            elif local.get("source") == "hub" and str(local.get("hub_version")) != str(h.get("version")):
                st, why = "MAJ", f"hub {local.get('hub_version')} -> {h.get('version')}"
            else:
                st, why = "A JOUR", f"converti {local.get('converted')} (source {local.get('source')})"
        rows.append((h["folder"], st, why, h.get("version"), "hub"))
    # themes installes sur la Recalbox (copie utilisee par ES) : comparaison de l'empreinte des logos
    if rb_themes and os.path.isdir(rb_themes):
        for name in sorted(os.listdir(rb_themes)):
            p = os.path.join(rb_themes, name)
            if not os.path.isdir(p) or not os.path.exists(os.path.join(p, "theme.xml")):
                continue
            local = _read_source_json(out_root, name)
            try:
                src = DirSource(p)
                logos, _m = find_logos(src, known, prefer)
                sig = logo_signature(logos, src) if logos else None
            except Exception as e:
                rows.append((name, "ERREUR", str(e)[:60], None, "rb"))
                continue
            if not logos:
                rows.append((name, "SANS LOGOS", "aucun logo de systeme detecte", None, "rb"))
            elif not local:
                rows.append((name, "NOUVEAU", "installe sur la Recalbox, jamais converti", None, "rb"))
            elif local.get("pipeline", 0) < PIPELINE_VERSION:
                rows.append((name, "MAJ", f"rendu v{local.get('pipeline')} -> v{PIPELINE_VERSION}", None, "rb"))
            elif list(local.get("prefer", [])) != list(prefer):
                rows.append((name, "MAJ", f"langue/region des logos {local.get('prefer')} -> {list(prefer)}", None, "rb"))
            elif local.get("signature") != sig and local.get("source") == "rb":
                rows.append((name, "MAJ", "logos modifies sur la Recalbox depuis la conversion", None, "rb"))
            elif local.get("source") == "hub" and local.get("signature") != sig:
                rows.append((name, "DIFFERENT", "converti depuis le hub, la copie de la Recalbox a d'autres logos", None, "rb"))
            else:
                rows.append((name, "A JOUR", f"converti {local.get('converted')} (source {local.get('source')})", None, "rb"))
    return rows


# --------------------------------------------------------------------------- ligne de commande
def _cli():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("check", "convert"):
        p = sub.add_parser(name)
        p.add_argument("--out", default=os.path.join("sd_card", "systems", "_defaults", "_themes"))
        p.add_argument("--rb", default=DEFAULT_RB_THEMES)
        p.add_argument("--known", default=os.path.join("sd_card", "systems", "_defaults"),
                       help="dossier des logos par defaut (noms de systemes connus)")
        p.add_argument("--lang", default=None, help="langue de la Recalbox (ex. en_US) ; defaut : lue dans recalbox.conf")
        if name == "check":
            p.add_argument("--no-hub", action="store_true")
        else:
            p.add_argument("theme")
            p.add_argument("--source", choices=("auto", "hub", "rb", "dir"), default="auto")
            p.add_argument("--cache", default=default_cache_dir())
    a = ap.parse_args()
    known = known_systems_from_dir(a.known)
    prefer = prefer_keys(a.lang or read_rb_language(a.rb))
    if a.cmd == "check":
        for folder, st, why, ver, src in check_status(a.out, a.rb, not a.no_hub, known, prefer=prefer):
            print(f"{st:10s} {folder:34s} [{src}] {why}")
        return 0
    # convert
    theme = a.theme
    is_path = os.path.isdir(theme)
    folder = os.path.basename(os.path.normpath(theme)) if is_path else theme
    out_dir = os.path.join(a.out, theme_dir_name(folder))
    rb_dir = os.path.join(a.rb, folder)
    source = a.source
    if source == "auto":
        source = "dir" if is_path else ("rb" if os.path.isdir(rb_dir) else "hub")
    hub_info = None
    if source == "dir":
        src = DirSource(theme if is_path else rb_dir)
    elif source == "rb":
        src = DirSource(rb_dir)
    else:
        cat = {h["folder"]: h for h in hub_catalog()}
        h = cat.get(folder)
        if not h or not h.get("zips"):
            print(f"theme '{folder}' absent du hub"); return 2
        z = hub_download(folder, h["zips"][0], a.cache)
        src = ZipSource(z)
        hub_info = {"hub_version": h.get("version"), "zip": h["zips"][0]}
    convert_theme(src, out_dir, known, hub_info=hub_info, source_label=source, prefer=prefer)
    print("->", out_dir)
    return 0


if __name__ == "__main__":
    sys.exit(_cli())
