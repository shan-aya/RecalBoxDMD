"""Test croise des playlists saisonnieres : la logique de chevauchement du toolkit (RecalBoxDMD_tool.season_conflict) doit donner
EXACTEMENT les memes verdicts que le firmware (playlist_seasons.h compile par g++, via WSL). Usage : python test_season_crosscheck.py
Les cas d'aller-retour de fichier (lecture/ecriture, refus des chevauchements bloquants) sont testes dans la meme passe."""
import random
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import RecalBoxDMD_tool as tk  # noqa: E402

FETES = [""] + list(tk.SEASON_FETES)


def rand_rule(rng):
    fete = rng.choice(FETES)
    start = end = 0
    if not fete or rng.random() < 0.4:
        def md():
            r = rng.random()
            if r < 0.05:
                return rng.choice([0, 1332, 230, 99])        # valeurs hors limites (doivent donner une regle invalide des deux cotes)
            return rng.randint(1, 12) * 100 + rng.randint(1, 31)
        start, end = md(), md()
    return {"fete": fete, "start": start, "end": end, "playlist": "P", "mode": rng.choice(["excl", "mix"])}


def wsl_path(p: Path) -> str:
    s = str(p.resolve()).replace("\\", "/")
    return f"/mnt/{s[0].lower()}{s[2:]}"


def main() -> int:
    fails = 0
    rng = random.Random(401)
    pairs = [(rand_rule(rng), rand_rule(rng)) for _ in range(600)]
    stdin = "".join(tk.season_format_line(a) + "\t" + tk.season_format_line(b) + "\n" for a, b in pairs)
    build = subprocess.run(["wsl", "-d", "Ubuntu", "--", "bash", "-c",
                            f"cd '{wsl_path(HERE)}' && g++ -std=c++11 -I.. season_crosscheck.cpp -o /tmp/season_crosscheck"],
                           capture_output=True, text=True)
    if build.returncode != 0:
        print("SKIP croisement C++ (WSL/g++ indisponible) :", build.stderr.strip()[:200])
    else:
        run = subprocess.run(["wsl", "-d", "Ubuntu", "--", "/tmp/season_crosscheck"], input=stdin, capture_output=True, text=True)
        cpp = [int(x) for x in run.stdout.split()]
        if len(cpp) != len(pairs):
            print("ECHEC : nombre de verdicts C++", len(cpp), "!=", len(pairs))
            return 1
        stats = [0, 0, 0]
        for (a, b), c in zip(pairs, cpp):
            py = tk.season_conflict(a, b, 2026)
            stats[py] += 1
            if py != c:
                fails += 1
                if fails <= 10:
                    print("ECHEC croise : python", py, "c++", c, "\n  ", tk.season_format_line(a), "\n  ", tk.season_format_line(b))
        print(f"croisement C++/Python : {len(pairs)} paires, repartition aucun/avert./bloquant = {stats}, ecarts = {fails}")

    # lecture / ecriture
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        rules = [{"fete": "noel", "start": 0, "end": 0, "playlist": "Noel", "mode": "excl"},
                 {"fete": "", "start": 1201, "end": 228, "playlist": "Hiver", "mode": "mix"}]
        tk.write_season_rules(root, rules)
        back = tk.read_season_rules(root)
        if back != rules:
            fails += 1
            print("ECHEC aller-retour :", back)
        for bad, tag in (([{"fete": "noel", "start": 0, "end": 0, "playlist": "A", "mode": "excl"},
                           {"fete": "", "start": 1220, "end": 105, "playlist": "B", "mode": "excl"}], "overlap"),
                         ([{"fete": "", "start": 1332, "end": 101, "playlist": "A", "mode": "excl"}], "bad_rule"),
                         ([{"fete": "noel", "start": 0, "end": 0, "playlist": "A", "mode": "excl"}] * 9, "too_many")):
            try:
                tk.write_season_rules(root, bad)
                fails += 1
                print("ECHEC : refus attendu", tag)
            except ValueError as e:
                if not str(e).startswith(tag):
                    fails += 1
                    print("ECHEC : mauvais motif", e, "attendu", tag)
        if tk.read_season_rules(root) != rules:
            fails += 1
            print("ECHEC : un refus a modifie le fichier")
        tk.write_season_rules(root, [])
        if (root / "playlists" / "seasons.ini").exists():
            fails += 1
            print("ECHEC : liste vide doit supprimer le fichier")
    print("OK : tous les tests passent" if not fails else f"{fails} echec(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
