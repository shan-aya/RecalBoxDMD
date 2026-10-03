#!/usr/bin/env python3
"""Genere le PAQUET de logos de themes Recalbox a publier sur GitHub (outil du mainteneur, pas de l'utilisateur final).

Pour chaque theme (themes actifs du theme-hub + themes installes sur la Recalbox) :
  _themes/<theme>/<systeme>.raw565   logos de BASE (variante US / anglais), + _index.bin + _source.json
  _themes/<theme>/fr/<systeme>.raw565  SEULEMENT les logos qui different en fr_FR (a superposer a plat, comme _defaults/fr)
  _themes/<theme>/es/<systeme>.raw565  idem pour es_ES
  _themes/manifest.json              liste de tous les fichiers (une seule requete pour le toolkit, pas d'API GitHub)

Le toolkit (Mode 1) telecharge manifest.json puis les fichiers de la langue choisie pour les logos par defaut.
Les mises a jour / ajouts ulterieurs se font par la fenetre "Logos de theme Recalbox" (theme_logos.py).

Usage : python build_theme_package.py <dossier de sortie _themes> [--known <dossier _defaults>] [--only theme1,theme2]
Dependances : resvg-py, numpy, pillow.   safe-modify -- v5 - manifest : skipped (themes du hub sans logo de systeme). v4 - manifest : champ rev (revision du contenu de chaque theme, comparee par le toolkit avec la SD). v3 : champ variants (langues/regions proposees par theme). v2 - 2026-10-03 - fr/es utilisent la region eu (consoles europeennes), base = us. v1 : creation. Sauvegarde : _backups/build_theme_package.py.v1_20261003.bak
"""
import argparse
import hashlib
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import theme_logos as tl   # noqa: E402

LANGS = {"en": "en_US", "fr": "fr_FR", "es": "es_ES"}
REGIONS = {"en": "us", "fr": "eu", "es": "eu"}   # v2 : region d origine des consoles associee a chaque langue (fr/es -> logos de consoles europeens)
PACKAGE_FORMAT = 1


def _open_source(folder, hub, rb_root):
    """ZIP du THEME-HUB en priorite (reference publique/stable : decision utilisateur 2026-10-03, les copies installees sur une
    Recalbox de test sont trop variables) ; copie de la Recalbox seulement si le theme n est pas dans le hub ET que rb_root est fourni."""
    h = hub.get(folder)
    if h and h.get("zips"):
        rf = tl.RangeFile(tl.hub_zip_urls(folder, h["zips"][0]))
        return tl.ZipSource(rf), "hub", rf
    rb_dir = os.path.join(rb_root, folder) if rb_root else ""
    if rb_dir and os.path.exists(os.path.join(rb_dir, "theme.xml")):
        return tl.DirSource(rb_dir), "rb", None
    return None, None, None


def _alias_name(sid, base_ids):
    """'auto-X' -> 'X' (SystemId envoye par ES) quand X n'est pas un vrai logo de base (meme regle que convert_theme)."""
    return sid[5:] if sid.startswith("auto-") and len(sid) > 5 and sid[5:] not in base_ids else None


def theme_rev(theme_dir):
    """Revision du contenu publie d'un theme (12 car.) : hash des logos de base + surcharges fr/es + _index.bin.
    Stockee dans le manifeste (entry["rev"]) ; le toolkit la recopie dans <theme>/_source.json sur la SD pour savoir si la SD est a jour."""
    h = hashlib.sha1()
    for root, dirs, files in os.walk(theme_dir):
        dirs.sort()
        for name in sorted(files):
            if name.endswith(".raw565") or name == "_index.bin":
                p = os.path.join(root, name)
                h.update(os.path.relpath(p, theme_dir).replace(os.sep, "/").encode("utf-8"))
                with open(p, "rb") as f:
                    h.update(hashlib.sha1(f.read()).digest())
    return h.hexdigest()[:12]

def build(out_root, known_dir, only=None, rb_root=None, log=print):
    known = tl.known_systems_from_dir(known_dir)
    hub = {h["folder"]: h for h in tl.hub_catalog() if h.get("active", True)}
    rb_names = []
    if rb_root and os.path.isdir(rb_root):
        rb_names = [n for n in sorted(os.listdir(rb_root)) if os.path.exists(os.path.join(rb_root, n, "theme.xml"))]
    folders = [f for f in dict.fromkeys(list(hub) + rb_names) if not only or f in only]
    os.makedirs(out_root, exist_ok=True)
    manifest = {"format": PACKAGE_FORMAT, "pipeline": tl.PIPELINE_VERSION, "generated": time.strftime("%Y-%m-%d %H:%M"), "themes": {}}   # heure incluse : le toolkit compare cette valeur pour savoir si un theme est a jour
    for folder in folders:
        src, origin, rf = _open_source(folder, hub, rb_root)
        if not src:
            log(f"[{folder}] source introuvable, ignore")
            continue
        by_lang = {}
        for code, lang in LANGS.items():
            by_lang[code] = tl.find_logos(src, known, tl.prefer_keys(lang, REGIONS[code]))[0]
        base = by_lang["en"]
        if not base:
            log(f"[{folder}] aucun logo de systeme : ignore")
            manifest.setdefault("skipped", {})[folder] = "aucun logo de système exploitable"   # affiche par le toolkit (SANS LOGOS)
            continue
        name = tl.theme_dir_name(folder)
        out = os.path.join(out_root, name)
        hub_info = {"hub_version": hub[folder].get("version")} if folder in hub else {}
        hub_info["packaged_from"] = origin
        info = tl.convert_theme(src, out, known, log=lambda s, f=folder: log(f"[{f}] {s}"), hub_info=hub_info,
                                source_label="package", prefer=tl.prefer_keys(LANGS["en"]))
        base_files = sorted(f for f in os.listdir(out) if f.endswith(".raw565"))
        entry = {"version": hub[folder].get("version") if folder in hub else None, "packaged_from": origin, "variants": tl.detect_variants(src, known),
                 "files": base_files, "overlays": {}, "bytes": sum(os.path.getsize(os.path.join(out, f)) for f in base_files)}
        for code in ("fr", "es"):
            diff = {sid: f for sid, f in by_lang[code].items() if base.get(sid) != f}
            if not diff:
                continue
            odir = os.path.join(out, code)
            os.makedirs(odir, exist_ok=True)
            written = []
            for sid, rel in sorted(diff.items()):
                data = tl.convert_bytes(src.read(rel), rel.lower().endswith(".svg"))
                names = [sid]
                a = _alias_name(sid, set(base))
                if a:
                    names.append(a)
                for n in names:
                    with open(os.path.join(odir, n + ".raw565"), "wb") as f:
                        f.write(data)
                    written.append(n + ".raw565")
            entry["overlays"][code] = sorted(written)
            entry["bytes"] += sum(os.path.getsize(os.path.join(odir, w)) for w in written)
        if rf is not None:
            log(f"[{folder}] telecharge : {rf.fetched / 1e6:.1f} Mo")
        entry["rev"] = theme_rev(out)
        manifest["themes"][name] = entry
        log(f"[{folder}] base {len(base_files)} fichiers ; surcharges : " + (", ".join(f"{k}={len(v)}" for k, v in entry["overlays"].items()) or "aucune"))
    with open(os.path.join(out_root, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    total = sum(e["bytes"] for e in manifest["themes"].values())
    log(f"manifest : {len(manifest['themes'])} themes, {total / 1e6:.1f} Mo")
    return manifest


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out")
    ap.add_argument("--known", default=os.path.join("sd_card", "systems", "_defaults"))
    ap.add_argument("--only", default="")
    ap.add_argument("--rb", default=None, help="themes installes sur une Recalbox (hors hub) a ajouter ; par defaut : hub uniquement")
    a = ap.parse_args()
    only = {x for x in a.only.split(",") if x} or None
    build(a.out, a.known, only, a.rb)
    return 0


if __name__ == "__main__":
    sys.exit(main())
