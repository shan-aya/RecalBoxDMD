#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Paquet de themes du widget CITATIONS : validation + manifest.json (+ mise en place pour la publication).

Sources : themes_citations/<fr|en|es>/<theme>.txt (UTF-8 sans BOM, fins de ligne LF).
Publication : « carte SD/widgets/quotes/<langue>/<theme>.txt » + « carte SD/widgets/quotes/manifest.json » dans la branche main
(meme arborescence que la carte SD ; le toolkit telecharge le manifeste puis les fichiers choisis).

Usage :
  python tools/gen_quotes_manifest.py                  -> valide + ecrit themes_citations/manifest.json
  python tools/gen_quotes_manifest.py --stage <dossier> -> copie en plus vers <dossier>/carte SD/widgets/quotes/
  python tools/gen_quotes_manifest.py --check          -> valide seulement (code 1 si erreur)

Revision du paquet (« rev ») : entier incremente a la main quand le CONTENU d'un theme change (le toolkit compare aussi le sha256 :
le « rev » n'est qu'un repere d'affichage).
"""
import argparse, hashlib, json, sys, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "themes_citations"
BG_SRC = Path(__file__).resolve().parent.parent / "sd_card" / "widgets" / "quotes" / "bg"   # fonds d'image (firmware) : sources des apercus du toolkit
KIND_BG = {"quote": "citations-celebres", "cookie": "biscuit-chinois", "joke": "blagues", "riddle": "devinettes", "quiz": "quiz-retrogaming"}
PACK_REV = 1

# kind : quote (auteur), cookie (sans auteur), joke / riddle (question | reponse), quiz (question | A / B / C | n)
THEMES = {
    "fr": {"citations-celebres": ("quote", "Citations célèbres"), "biscuit-chinois": ("cookie", "Biscuit chinois"),
           "blagues": ("joke", "Blagues"), "devinettes": ("riddle", "Devinettes"), "quiz-retrogaming": ("quiz", "Quiz rétrogaming")},
    "en": {"famous-quotes": ("quote", "Famous quotes"), "fortune-cookie": ("cookie", "Fortune cookie"),
           "jokes": ("joke", "Jokes"), "riddles": ("riddle", "Riddles"), "retro-quiz": ("quiz", "Retro gaming quiz")},
    "es": {"citas-celebres": ("quote", "Citas célebres"), "galleta-fortuna": ("cookie", "Galleta de la fortuna"),
           "chistes": ("joke", "Chistes"), "adivinanzas": ("riddle", "Adivinanzas"), "quiz-retrogaming": ("quiz", "Quiz de retrogaming")},
}
MAX_TEXT, MAX_SUITE, MAX_LINE = 239, 79, 320   # decoQuotePick : text <= 239, suite <= 79, tampon de ligne 330


def ascii_len(s):
    return len(s)


def validate(lang, name, kind, path):
    errs = []
    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        errs.append("BOM UTF-8")
    if b"\r" in raw:
        errs.append("fins de ligne CRLF (LF attendu)")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as e:
        return [f"UTF-8 invalide : {e}"], 0
    lines = [l for l in text.split("\n") if l.strip() and not l.lstrip().startswith("#")]
    if len(lines) < 40:
        errs.append(f"seulement {len(lines)} lignes")
    seen = set()
    for i, l in enumerate(lines, 1):
        where = f"{path.name}:{i}"
        if len(l.encode("utf-8")) > MAX_LINE:
            errs.append(f"{where} : ligne trop longue ({len(l.encode('utf-8'))} o)")
        if "¿" in l or "¡" in l:
            errs.append(f"{where} : « ¿ » / « ¡ » (la police les remplace par « ? »)")
        if l in seen:
            errs.append(f"{where} : doublon")
        seen.add(l)
        parts = l.split(" | ")
        head = parts[0]
        if len(head) > MAX_TEXT:
            errs.append(f"{where} : texte > {MAX_TEXT} car.")
        if kind in ("quote", "joke", "riddle", "quiz") and len(parts) < 2:
            errs.append(f"{where} : « | » manquant")
        if kind == "cookie" and len(parts) != 1:
            errs.append(f"{where} : « | » inattendu")
        if kind in ("joke", "riddle", "quiz") and not head.rstrip().endswith("?"):
            errs.append(f"{where} : la question ne finit pas par « ? » (la reponse ne serait pas traitee comme telle)")
        if kind in ("quote", "joke", "riddle") and len(parts) == 2 and len(parts[1]) > MAX_SUITE:
            errs.append(f"{where} : suite > {MAX_SUITE} car. ({len(parts[1])})")
        if kind == "quiz":
            if len(parts) != 3:
                errs.append(f"{where} : format quiz « question | A / B / C | n »")
            else:
                ans = parts[1].split(" / ")
                if len(ans) not in (2, 3):
                    errs.append(f"{where} : {len(ans)} reponses")
                if not parts[2].strip().isdigit() or not (1 <= int(parts[2]) <= len(ans)):
                    errs.append(f"{where} : indice de bonne reponse invalide « {parts[2]} »")
                if any(len(a) > 38 for a in ans):
                    errs.append(f"{where} : reponse de plus de 38 car.")
    return errs, len(lines)


def pick_sample(path, kind):
    """Une entree courte (texte <= 70 car.) pour l'apercu du toolkit."""
    for l in path.read_text(encoding="utf-8").split("\n"):
        if l.strip() and len(l.split(" | ")[0]) <= 70 and (kind != "quiz" or len(l) <= 110):
            return l
    return path.read_text(encoding="utf-8").split("\n")[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--stage")
    a = ap.parse_args()
    manifest = {"pack": "quotes", "rev": PACK_REV, "themes": []}
    bad = 0
    for lang, d in THEMES.items():
        found = {p.stem for p in (ROOT / lang).glob("*.txt")}
        if found != set(d):
            print(f"[{lang}] fichiers inattendus / manquants : {sorted(found ^ set(d))}")
            bad += 1
        for name, (kind, title) in d.items():
            p = ROOT / lang / f"{name}.txt"
            if not p.exists():
                continue
            errs, n = validate(lang, name, kind, p)
            for e in errs:
                print(f"[{lang}/{name}] {e}")
            bad += len(errs)
            data = p.read_bytes()
            manifest["themes"].append({"lang": lang, "name": name, "kind": kind, "title": title, "lines": n, "size": len(data), "bg": KIND_BG[kind], "sample": pick_sample(p, kind),
                                       "sha256": hashlib.sha256(data).hexdigest(), "file": f"{lang}/{name}.txt"})
    # fonds d'image des apercus : copies dans themes_citations/bg/ (+ .col des fonds qui en ont un), references par le manifeste
    bgdir = ROOT / "bg"
    bgdir.mkdir(exist_ok=True)
    manifest["backgrounds"] = []
    for name in sorted(set(KIND_BG.values())):
        for ext in ("raw565", "col"):
            src = BG_SRC / f"{name}.{ext}"
            if not src.exists():
                if ext == "raw565":
                    print(f"fond manquant : {src}"); bad += 1
                continue
            shutil.copyfile(src, bgdir / src.name)
            d = src.read_bytes()
            manifest["backgrounds"].append({"file": f"bg/{src.name}", "size": len(d), "sha256": hashlib.sha256(d).hexdigest()})
    print(f"{len(manifest['themes'])} themes, {bad} probleme(s)")
    if bad:
        return 1
    if a.check:
        return 0
    (ROOT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print("manifest.json ecrit")
    if a.stage:
        dst = Path(a.stage) / "carte SD" / "widgets" / "quotes"
        for lang in THEMES:
            (dst / lang).mkdir(parents=True, exist_ok=True)
            for p in (ROOT / lang).glob("*.txt"):
                shutil.copyfile(p, dst / lang / p.name)
        (dst / "bg").mkdir(exist_ok=True)
        for f in (ROOT / "bg").iterdir():
            shutil.copyfile(f, dst / "bg" / f.name)
        shutil.copyfile(ROOT / "manifest.json", dst / "manifest.json")
        print("copie vers", dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
