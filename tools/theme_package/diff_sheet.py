#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Planche de difference AVANT / APRES des seuls logos modifies d'un paquet de themes (relecture avant publication).

  python diff_sheet.py --old <dossier _themes publie> --new <dossier _themes candidat> --out <dossier de sortie>
  python diff_sheet.py --old-ref origin/main --profile rb10 --new <dossier candidat> --out <dossier>

--old-ref : l'ancien paquet est extrait d'une reference git du depot (jamais modifie ; extraction en dossier temporaire).
--profile : rb10 = "carte SD/systems/_defaults/_themes", rb11 = ".../_themes_rb11".
Un theme sans changement n'a pas de planche. Sortie : <out>/<theme>.png (une ligne par logo : avant | apres | ecart)
+ <out>/resume.txt (ajoutes / retires / modifies par theme). Lecture seule sur les deux paquets.
"""
import argparse
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import theme_logos as tl   # noqa: E402  (moteur unique, voir engine_sync.py)

PROFILES = {"rb10": "carte SD/systems/_defaults/_themes", "rb11": "carte SD/systems/_defaults/_themes_rb11"}
ROWS_PER_SHEET = 40
SCALE = 3


def _logos(theme_dir):
    """{chemin relatif avec / : chemin absolu} des .raw565 d'un theme (sous-dossiers de langue/region inclus)."""
    out = {}
    for root, _d, files in os.walk(theme_dir):
        for f in files:
            if f.endswith(".raw565"):
                p = os.path.join(root, f)
                out[os.path.relpath(p, theme_dir).replace("\\", "/")] = p
    return out


def compare_theme(old_dir, new_dir):
    """-> (ajoutes, retires, modifies) : listes triees de chemins relatifs."""
    o = _logos(old_dir) if old_dir and os.path.isdir(old_dir) else {}
    n = _logos(new_dir) if new_dir and os.path.isdir(new_dir) else {}
    mod = []
    for k in sorted(set(o) & set(n)):
        with open(o[k], "rb") as a, open(n[k], "rb") as b:
            if a.read() != b.read():
                mod.append(k)
    return sorted(set(n) - set(o)), sorted(set(o) - set(n)), mod


def _theme_names(root):
    return sorted(d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d))) if os.path.isdir(root) else []


def sheet(theme, old_dir, new_dir, rels):
    """Planches (liste d'images PIL) : nom | avant | apres | ecart (blanc = pixel different)."""
    np, Image = tl._imports()
    from PIL import ImageDraw
    W, H = tl.W, tl.H
    cw = W * SCALE + 6
    out = []
    for i0 in range(0, len(rels), ROWS_PER_SHEET):
        part = rels[i0:i0 + ROWS_PER_SHEET]
        row = H * SCALE + 6
        img = Image.new("RGB", (150 + cw * 3, 20 + row * len(part)), (45, 45, 45))
        d = ImageDraw.Draw(img)
        d.text((4, 4), theme, fill=(255, 220, 90))
        for j, h in enumerate(("avant", "apres", "ecart")):
            d.text((150 + cw * j + 4, 4), h, fill=(255, 220, 90))
        for r, rel in enumerate(part):
            y = 20 + r * row
            d.text((4, y + 2), rel[:-7], fill=(120, 255, 120))
            a = tl.raw565_to_image(os.path.join(old_dir, rel))
            b = tl.raw565_to_image(os.path.join(new_dir, rel))
            diff = (np.asarray(a).astype(int) != np.asarray(b).astype(int)).any(-1)
            e = Image.fromarray((diff * 255).astype("uint8")).convert("RGB")
            for j, im in enumerate((a, b, e)):
                img.paste(im.resize((W * SCALE, H * SCALE), Image.NEAREST), (150 + cw * j + 2, y))
        out.append(img)
    return out


def run(old_root, new_root, out_dir, log=print):
    os.makedirs(out_dir, exist_ok=True)
    lines, changed = [], 0
    for name in sorted(set(_theme_names(old_root)) | set(_theme_names(new_root))):
        od, nd = os.path.join(old_root, name), os.path.join(new_root, name)
        if not os.path.isdir(od):
            lines.append(f"{name}: NOUVEAU THEME ({len(_logos(nd))} logos)")
            changed += 1
            continue
        if not os.path.isdir(nd):
            lines.append(f"{name}: THEME RETIRE ({len(_logos(od))} logos)")
            changed += 1
            continue
        add, rem, mod = compare_theme(od, nd)
        if not (add or rem or mod):
            continue
        changed += 1
        lines.append(f"{name}: {len(mod)} modifie(s), {len(add)} ajoute(s), {len(rem)} retire(s)")
        for tag, lst in (("+", add), ("-", rem)):
            lines += [f"    {tag} {x[:-7]}" for x in lst[:30]] + ([f"    {tag} ... (+{len(lst) - 30})"] if len(lst) > 30 else [])
        for k, img in enumerate(sheet(name, od, nd, mod)):
            suffix = "" if len(mod) <= ROWS_PER_SHEET else f"_{k + 1}"
            img.save(os.path.join(out_dir, f"{name}{suffix}.png"))
    lines.append("" if changed else "Aucune difference.")
    with open(os.path.join(out_dir, "resume.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    log("\n".join(lines))
    return changed


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--old")
    ap.add_argument("--old-ref")
    ap.add_argument("--profile", choices=sorted(PROFILES), default="rb10")
    ap.add_argument("--new", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    sys.stdout.reconfigure(errors="replace")   # noms de logos avec caracteres exotiques sur console cp1252
    if bool(a.old) == bool(a.old_ref):
        ap.error("donner --old OU --old-ref")
    if a.old:
        return 0 if run(a.old, a.new, a.out) >= 0 else 1
    repo = subprocess.check_output(["git", "-C", os.path.dirname(os.path.abspath(__file__)), "rev-parse", "--show-toplevel"], text=True).strip()
    with tempfile.TemporaryDirectory() as tmp:
        import zipfile   # zip + zipfile : noms non ASCII preserves (tar de Windows les deforme)
        arch = os.path.join(tmp, "old.zip")
        subprocess.check_call(["git", "-C", repo, "archive", "--format=zip", "-o", arch, a.old_ref, PROFILES[a.profile]])
        with zipfile.ZipFile(arch) as z:
            z.extractall(tmp)
        run(os.path.join(tmp, *PROFILES[a.profile].split("/")), a.new, a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
