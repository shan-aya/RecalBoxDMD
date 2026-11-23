# -*- coding: utf-8 -*-
"""Campagne P5 : COTE RECALBOX (scripts shell reellement publies : lot 10 stable = branche main, lot 11 alpha = branche alpha). Les fonctions de garde (feat_enabled, feat_follow, feat_value,
gifs_feature_on, enabled_panel_types) sont extraites des scripts tels quels et executees avec bash sur des caches FEATURES simules (message d'un firmware stable / alpha, tronque, absent...).
Verifie surtout : un firmware STABLE (qui n'annonce pas game_gifs) ne declenche JAMAIS le panneau de GIFs (donc jamais CMD=gamegif), quel que soit le lot de scripts.
Usage : python dev/matrix/run_p5.py [--stable <dossier recalbox_scripts du lot 10>] [--alpha <dossier du lot 11>] ; code 1 s'il y a des ecarts."""
import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_ROOT = Path("F:/RETROBOXLED.worktrees")
FAIL, N = [], [0]
BASH = "bash"


def check(label, cond, detail=""):
    N[0] += 1
    if not cond:
        FAIL.append((label, detail))


def script_of(folder: Path) -> Path:
    return next(p for p in folder.iterdir() if p.name.startswith("dmd_score"))


def functions(text: str) -> str:
    out = []
    for name in ("feat_enabled", "feat_follow", "feat_value", "gifs_feature_on", "enabled_panel_types"):
        m = re.search(r"^" + name + r"\(\) \{\n.*?^\}\n", text, re.S | re.M)
        if m:
            out.append(m.group(0))
    return "\n".join(out)


def run_bash(code: str) -> str:
    with tempfile.NamedTemporaryFile("w", suffix=".sh", delete=False, encoding="utf-8", newline="\n") as f:
        f.write(code)
        path = f.name
    r = subprocess.run([BASH, path], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
    Path(path).unlink(missing_ok=True)
    return (r.stdout or "").strip()


FEATURES = {
    # nom : (contenu du cache, game_gifs attendu actif, demo_gifs attendu actif)
    "firmware stable (sans cles GIFs)": ("FEATURES:hiscore_ingame=1;hiscore_browse=1;description_ingame=0;description_browse=1;info_ingame=1;info_browse=1;repeat_cycles=2;dwell_seconds=6", False, False),
    "firmware alpha, GIFs du jeu actifs": ("FEATURES:hiscore_ingame=1;hiscore_browse=1;description_ingame=0;description_browse=1;info_ingame=1;info_browse=1;game_gifs=1;game_gif_count=3;demo_gifs=0", True, False),
    "firmware alpha, GIFs coupes": ("FEATURES:hiscore_ingame=1;game_gifs=0;game_gif_count=3;demo_gifs=0", False, False),
    "firmware alpha, GIFs de demo": ("FEATURES:hiscore_ingame=1;game_gifs=0;demo_gifs=1", False, True),
    "message tronque (cle sans valeur)": ("FEATURES:hiscore_ingame=1;game_gifs=", False, False),
    "valeur hors 0/1": ("FEATURES:game_gifs=2;demo_gifs=7", False, False),
    "cache vide": ("", False, False),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stable", default=str(DEFAULT_ROOT / "main-publication" / "tools" / "recalbox_scripts"))
    ap.add_argument("--alpha", default=str(DEFAULT_ROOT / "alpha-publication" / "tools" / "recalbox_scripts"))
    a = ap.parse_args()
    try:
        subprocess.run([BASH, "--version"], capture_output=True, timeout=20)
    except Exception as e:   # noqa: BLE001
        print(f"[SCRIPTS P5] bash indisponible : {e}")
        return 2
    variants = {"lot 10 (stable)": Path(a.stable), "lot 11 (alpha)": Path(a.alpha)}
    for vname, folder in variants.items():
        text = script_of(folder).read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
        fns = functions(text)
        has_gifs = "gifs_feature_on() {" in fns
        check(f"{vname} : fonctions de garde extraites", "feat_enabled" in fns and "enabled_panel_types" in fns)
        check(f"{vname} : panneau GIFs " + ("present" if vname.endswith("(alpha)") else "ABSENT du lot stable"), has_gifs == vname.endswith("(alpha)"), f"gifs_feature_on={has_gifs}")
        # le declenchement de CMD=gamegif n'existe que dans la branche « gifs) » de la rotation
        sends = len(re.findall(r"CMD=gamegif", text))
        check(f"{vname} : CMD=gamegif " + ("uniquement apres garde" if has_gifs else "jamais envoye"), (sends > 0) == has_gifs, f"{sends} occurrence(s)")
        for fname, (content, exp_game, exp_demo) in FEATURES.items():
            with tempfile.TemporaryDirectory() as td:
                ff = Path(td) / "feat"
                if fname != "cache vide":
                    ff.write_text(content + "\n", encoding="utf-8", newline="\n")
                head = f'FEATURES_FILE="{ff.as_posix()}"\nRR_IS_DEMO=0\n{fns}\n'
                game = run_bash(head + ('gifs_feature_on && echo YES || echo NO\n' if has_gifs else 'feat_enabled "game_gifs" && echo YES || echo NO\n'))
                demo = run_bash(head.replace("RR_IS_DEMO=0", "RR_IS_DEMO=1") + ('gifs_feature_on && echo YES || echo NO\n' if has_gifs else 'feat_enabled "demo_gifs" && echo YES || echo NO\n'))
                types_in = run_bash(head + 'enabled_panel_types ingame\n')
                types_br = run_bash(head + 'enabled_panel_types browse\n')
            check(f"{vname} | {fname} : GIFs du jeu {'actifs' if exp_game else 'inactifs'}", (game == "YES") == exp_game, game)
            check(f"{vname} | {fname} : GIFs de demo {'actifs' if exp_demo else 'inactifs'}", (demo == "YES") == exp_demo, demo)
            if has_gifs:
                check(f"{vname} | {fname} : panneau « gifs » en jeu seulement si annonce", ("gifs" in types_in.split()) == exp_game, types_in)
            else:
                check(f"{vname} | {fname} : lot stable : jamais de panneau « gifs »", "gifs" not in types_in.split(), types_in)
            check(f"{vname} | {fname} : jamais de panneau « gifs » en navigation", "gifs" not in types_br.split(), types_br)
        # absence de fichier : prudence (false) pour feat_enabled, « suivre » pour feat_follow
        with tempfile.TemporaryDirectory() as td:
            head = f'FEATURES_FILE="{(Path(td) / "absent").as_posix()}"\nRR_IS_DEMO=0\n{fns}\n'
            r1 = run_bash(head + 'feat_enabled "game_gifs" && echo YES || echo NO\n')
            r2 = run_bash(head + 'feat_follow "clip_follow" && echo YES || echo NO\n')
            r3 = run_bash(head + 'feat_value "dwell_seconds"\n')
        check(f"{vname} : cache absent -> feat_enabled prudent (NO)", r1 == "NO", r1)
        check(f"{vname} : cache absent -> feat_follow reste actif (YES)", r2 == "YES", r2)
        check(f"{vname} : cache absent -> feat_value = 0", r3 == "0", r3)
    (HERE / "results_P5.json").write_text(json.dumps({"controles": N[0], "echecs": len(FAIL), "detail": [{"controle": x, "ecart": y} for x, y in FAIL]}, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"[SCRIPTS P5] {N[0]} controles : {len(FAIL)} ecart(s)")
    for x, y in FAIL[:30]:
        print(f" ! {x} -> {y}")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
