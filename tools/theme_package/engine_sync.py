#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Moteur unique de conversion des logos : theme_logos.py + dgc_mark.py viennent du toolkit.

Le paquet n'a PLUS de moteur propre : les deux fichiers de ce dossier sont des copies
mecaniques de ceux d'une version PUBLIEE du toolkit (tools/RecalBoxDMD_tool_vNNNNNN),
epinglee dans engine_pin.json (version + sha256).

  python engine_sync.py --check                 # echoue (code 1) si une copie diverge du pin
  python engine_sync.py --check-source          # + compare au dossier source epingle (depot complet)
  python engine_sync.py --update vNNNNNN        # copie depuis tools/RecalBoxDMD_tool_vNNNNNN et re-epingle
  python engine_sync.py --update vNNNNNN --apply   # (sans --apply : simulation)

Ne modifier JAMAIS theme_logos.py / dgc_mark.py ici : corriger dans le toolkit, publier, puis --update.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
PIN = HERE / "engine_pin.json"
FILES = ("theme_logos.py", "dgc_mark.py")


def sha256(p: Path) -> str:
    # fins de ligne normalisees : un checkout autocrlf ne doit pas changer l'empreinte
    return hashlib.sha256(p.read_bytes().replace(b'\r\n', b'\n')).hexdigest()


def load_pin() -> dict:
    return json.loads(PIN.read_text(encoding="utf-8"))


def check(with_source=False) -> list:
    pin = load_pin()
    errs = []
    for f in FILES:
        p = HERE / f
        want = pin["files"].get(f)
        if not p.exists():
            errs.append(f"{f} : absent")
        elif sha256(p) != want:
            errs.append(f"{f} : copie DIVERGENTE du pin {pin['source']} (sha256 {sha256(p)[:12]} != {str(want)[:12]})")
        if with_source:
            src = REPO / "tools" / f"RecalBoxDMD_tool_{pin['source']}" / f
            if not src.exists():
                src = REPO / "history" / f"RecalBoxDMD_tool_{pin['source']}" / f
            if not src.exists():
                errs.append(f"{f} : source epinglee {pin['source']} introuvable dans ce depot")
            elif sha256(src) != want:
                errs.append(f"{f} : le pin ne correspond plus a la source {pin['source']}")
    return errs


def update(version: str, apply: bool) -> int:
    if not version.startswith("v"):
        version = "v" + version
    base = None
    for root in (REPO / "tools", REPO / "history"):
        d = root / f"RecalBoxDMD_tool_{version}"
        if (d / FILES[0]).exists():
            base = d
            break
    if base is None:
        print(f"ERREUR : tools|history/RecalBoxDMD_tool_{version}/ introuvable")
        return 2
    new = {f: sha256(base / f) for f in FILES}
    for f in FILES:
        cur = sha256(HERE / f) if (HERE / f).exists() else "-"
        print(f"{f}: {cur[:12]} -> {new[f][:12]} {'(identique)' if cur == new[f] else '(change)'}")
    if not apply:
        print("Simulation : rien ecrit (ajouter --apply).")
        return 0
    for f in FILES:
        (HERE / f).write_bytes((base / f).read_bytes())
    PIN.write_text(json.dumps({"source": version, "files": new}, indent=2) + "\n", encoding="utf-8")
    print(f"Copie faite, pin = {version}. Relancer verify_package.py, puis mark_package / build pour voir les logos changes.")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--check-source", action="store_true")
    ap.add_argument("--update", metavar="VERSION")
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args(argv)
    if a.update:
        return update(a.update, a.apply)
    errs = check(with_source=a.check_source)
    for e in errs:
        print("ECART :", e)
    if not errs:
        print(f"Moteur OK (pin {load_pin()['source']}).")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
