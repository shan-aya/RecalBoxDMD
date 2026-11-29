#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Comparatif VISUEL des regles de conversion : logo ORIGINAL du theme | conversion du moteur A | conversion B | ecart A/B, logo par logo.

  python compare_sheet.py --source <dossier d'un theme> --out <dossier planches> [--systems snes,mame,...] [--max 40] [--scale 3]
                          [--engine-b <theme_logos.py alternatif> | --package <dossier de .raw565 deja publie>]

Moteur A = theme_logos.py de ce dossier (le moteur epingle, engine_pin.json).
Colonne B (facultative) :
  --engine-b   un autre theme_logos.py (ex. une version candidate du moteur, une regle modifiee) : meme theme converti avec les DEUX moteurs ;
  --package    des .raw565 deja publies (ex. carte SD/systems/_defaults/_themes/<theme>) pour comparer « publie » et « moteur actuel ».
Sans colonne B : original | conversion A seulement. Avec B : les logos les plus differents d'abord (nombre de pixels qui changent).
Lecture seule : le theme source n'est jamais modifie ; les conversions vont dans un dossier temporaire.
"""
import argparse
import importlib.util
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import theme_logos as tl   # noqa: E402

DEFAULT_KNOWN = os.path.normpath(os.path.join(HERE, "..", "..", "carte SD", "systems", "_defaults"))


def load_engine(path):
    d = os.path.dirname(os.path.abspath(path))
    sys.path.insert(1, d)       # le moteur alternatif importe dgc_mark a cote de lui
    spec = importlib.util.spec_from_file_location("theme_logos_b", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def convert(engine, source_dir, known_dir, out_dir, log):
    src = engine.DirSource(source_dir)
    known = engine.known_systems_from_dir(known_dir)
    engine.convert_theme(src, out_dir, known, log=lambda s: None)
    return src, known


def read_raw(folder, sid):
    p = os.path.join(folder, sid + ".raw565")
    return open(p, "rb").read() if os.path.isfile(p) else None


def original_image(src, rel, box):
    """Logo source (SVG ou image) rendu a la taille de la case, fond sombre, proportions conservees."""
    np, Image = tl._imports()
    data = src.read(rel)
    if rel.lower().endswith(".svg"):
        im = tl._render_svg(data, box[1] * 2)
    else:
        import io
        im = Image.open(io.BytesIO(data)).convert("RGBA")
    w, h = im.size
    k = min(box[0] / w, box[1] / h)
    im = im.resize((max(1, int(w * k)), max(1, int(h * k))), Image.LANCZOS)
    bg = Image.new("RGB", box, (16, 16, 16))
    flat = Image.new("RGBA", im.size, (16, 16, 16, 255))
    flat.alpha_composite(im)
    bg.paste(flat.convert("RGB"), ((box[0] - im.size[0]) // 2, (box[1] - im.size[1]) // 2))
    return bg


def diff_pixels(a, b):
    if a is None or b is None:
        return None
    np, _Image = tl._imports()
    va, vb = np.frombuffer(a, dtype="<u2"), np.frombuffer(b, dtype="<u2")
    return int((va != vb).sum()) if va.shape == vb.shape else None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--known", default=DEFAULT_KNOWN)
    ap.add_argument("--systems", default="")
    ap.add_argument("--max", type=int, default=40)
    ap.add_argument("--scale", type=int, default=3)
    ap.add_argument("--engine-b")
    ap.add_argument("--package")
    ap.add_argument("--only-different", action="store_true")
    a = ap.parse_args(argv)
    sys.stdout.reconfigure(errors="replace")
    np, Image = tl._imports()
    from PIL import ImageDraw
    theme = os.path.basename(os.path.normpath(a.source))
    os.makedirs(a.out, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="cmp_") as tmp:
        print(f"[1/3] conversion avec le moteur A ({theme})…", flush=True)
        dir_a = os.path.join(tmp, "A")
        src, known = convert(tl, a.source, a.known, dir_a, print)
        dir_b, label_b = None, None
        if a.engine_b:
            print(f"[2/3] conversion avec le moteur B ({os.path.basename(a.engine_b)})…", flush=True)
            dir_b, label_b = os.path.join(tmp, "B"), "moteur B"
            convert(load_engine(a.engine_b), a.source, a.known, dir_b, print)
        elif a.package:
            dir_b, label_b = a.package, "publie"
            print("[2/3] colonne B = paquet publié", flush=True)
        else:
            print("[2/3] pas de colonne B", flush=True)
        print("[3/3] planches…", flush=True)
        base = tl.find_logos(src, known, tl.prefer_keys("en_US", "us"))[0]
        wanted = [s.strip() for s in a.systems.split(",") if s.strip()] or sorted(base)
        rows = []
        for sid in wanted:
            ra = read_raw(dir_a, sid)
            if ra is None or sid not in base:
                continue
            rb_ = read_raw(dir_b, sid) if dir_b else None
            rows.append((sid, base[sid], ra, rb_, diff_pixels(ra, rb_) if dir_b else None))
        if dir_b:
            rows.sort(key=lambda r: -(r[4] if r[4] is not None else 10 ** 9))
            if a.only_different:
                rows = [r for r in rows if r[4]]
        W, H, S = tl.W, tl.H, a.scale
        cw, rh = W * S, H * S
        ncol = 2 + (1 if dir_b else 0) + (1 if dir_b else 0)
        head = ["original", "moteur A"] + ([label_b, "ecart A / B"] if dir_b else [])
        n_sheets = max(1, (len(rows) + a.max - 1) // a.max)
        for k in range(n_sheets):
            part = rows[k * a.max:(k + 1) * a.max]
            sheet = Image.new("RGB", (150 + (cw + 8) * ncol, 22 + (rh + 8) * max(1, len(part))), (45, 45, 45))
            d = ImageDraw.Draw(sheet)
            for j, h in enumerate(head):
                d.text((150 + (cw + 8) * j + 4, 5), h, fill=(255, 220, 90))
            for r, (sid, rel, ra, rb_, nd) in enumerate(part):
                y = 22 + r * (rh + 8)
                d.text((4, y + 2), sid, fill=(120, 255, 120))
                if nd is not None:
                    d.text((4, y + 18), f"{nd} px", fill=(255, 140, 120) if nd else (150, 150, 150))
                try:
                    sheet.paste(original_image(src, rel, (cw, rh)), (150, y))
                except Exception:      # noqa: BLE001
                    d.text((154, y + 4), "source illisible", fill=(255, 120, 120))
                ia = tl.raw565_to_image(ra).resize((cw, rh), Image.NEAREST)
                sheet.paste(ia, (150 + (cw + 8), y))
                if dir_b:
                    if rb_ is None:
                        d.text((150 + (cw + 8) * 2 + 4, y + 4), "absent", fill=(255, 120, 120))
                    else:
                        ib = tl.raw565_to_image(rb_).resize((cw, rh), Image.NEAREST)
                        sheet.paste(ib, (150 + (cw + 8) * 2, y))
                        diff = (np.asarray(ia).astype(int) != np.asarray(ib).astype(int)).any(-1)
                        sheet.paste(Image.fromarray((diff * 255).astype("uint8")).convert("RGB"), (150 + (cw + 8) * 3, y))
            sheet.save(os.path.join(a.out, f"{theme}_comparatif_{k + 1}.png"))
        lines = [f"{theme} : {len(rows)} logo(s) comparé(s), {n_sheets} planche(s)"]
        if dir_b:
            same = sum(1 for r in rows if r[4] == 0)
            lines.append(f"{same} identique(s), {sum(1 for r in rows if r[4])} différent(s) entre A et {label_b}")
        with open(os.path.join(a.out, "resume.txt"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
        print("\n".join(lines), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
