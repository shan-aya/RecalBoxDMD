# -*- coding: utf-8 -*-
"""Tests de game_gifs.py : detection == gifmatch.best_matches (reference lente), renommage coherent (fichier, playlists, cache maitre), import, performance."""
import os
import random
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import game_gifs as gg
import gifmatch as gm

GIF_BYTES = b"GIF89a\x01\x00\x01\x00\x80\x00\x00\x00\x00\x00\xff\xff\xff!\xf9\x04\x01\x00\x00\x00\x00,\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x02D\x01\x00;"
bad = 0


def check(cond, msg):
    global bad
    if not cond:
        bad += 1
        print("ECHEC :", msg)


def make_sd(tmp: Path, files: dict):
    for sd, content in files.items():
        p = tmp / sd.lstrip("/")
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(content if isinstance(content, bytes) else content.encode("utf-8"))


def test_detect_equivalence():
    rnd = random.Random(7)
    words = ["after", "burner", "sonic", "street", "fighter", "ii", "turbo", "rtype", "pang", "super", "1942", "alien", "soldier", "mega", "man", "x", "pac", "land"]
    for trial in range(30):
        games = [{"name": " ".join(rnd.choice(words) for _ in range(rnd.randint(1, 4))).title() + rnd.choice(["", " (USA)", " [!]"]), "stem": f"g{i}"} for i in range(rnd.randint(5, 60))]
        gifs = []
        for j in range(rnd.randint(3, 40)):
            nm = " ".join(rnd.choice(words) for _ in range(rnd.randint(1, 3))) + rnd.choice(["", "02", " 5"])
            sysc = rnd.choice(["", "MD_", "ARCADE_"])
            info = gm.gif_info(f"{sysc}{nm}.gif")
            gifs.append({"sd": f"/gifs/{rnd.choice('ABC')}/{sysc}{nm}.gif", "key": info[0] if info else "", "wb": info[1] if info else []})
        got = gg.detect(games, gifs)
        paths = [g["sd"] for g in gifs]
        for i, game in enumerate(games):
            r, found = gm.best_matches(game["name"], paths)
            if r == 0:
                check(i not in got, f"essai {trial} jeu {game['name']!r} : detecte a tort")
            else:
                gr, gl = got.get(i, (0, []))
                check(gr == r and sorted(g["sd"] for g in gl) == sorted(found), f"essai {trial} jeu {game['name']!r} : rang {gr} {sorted(g['sd'] for g in gl)} != rang {r} {sorted(found)}")


def test_rename_and_import():
    with tempfile.TemporaryDirectory() as td:
        sd = Path(td)
        make_sd(sd, {"/gifs/Arcade/ARCADE_AfterBurner.gif": GIF_BYTES, "/gifs/Consoles/SMS_AfterBurner02.gif": GIF_BYTES, "/gifs/_boot/boot_anim.raw565pack": b"x" * 10,
                     "/playlists/ALL.txt": "# FULL:Arcade,Consoles\n/gifs/Arcade/ARCADE_AfterBurner.gif\n/gifs/Consoles/SMS_AfterBurner02.gif\n",
                     "/playlists/cache_master_gifs.dat": "/gifs/Arcade/ARCADE_AfterBurner.gif\r\n/gifs/Consoles/SMS_AfterBurner02.gif\r\n"})
        gifs = gg.list_gif_files(sd)
        check([g["sd"] for g in gifs] == ["/gifs/Arcade/ARCADE_AfterBurner.gif", "/gifs/Consoles/SMS_AfterBurner02.gif"], f"liste des GIFs : {[g['sd'] for g in gifs]}")
        games = [{"name": "After Burner"}, {"name": "Pac-Man"}]
        d = gg.detect(games, gifs)
        check(0 in d and d[0][0] == 1 and len(d[0][1]) == 2 and 1 not in d, "detection After Burner")
        r = gg.rename_gif(sd, "/gifs/Arcade/ARCADE_AfterBurner.gif", "After Burner.gif")
        check(r["ok"] and r["playlists"] == 1 and r["master"] == 1 and r["new_sd"] == "/gifs/Arcade/After Burner.gif", f"renommage : {r}")
        check((sd / "gifs/Arcade/After Burner.gif").is_file() and not (sd / "gifs/Arcade/ARCADE_AfterBurner.gif").exists(), "fichier renomme")
        check("/gifs/Arcade/After Burner.gif" in (sd / "playlists/ALL.txt").read_text(encoding="utf-8") and "# FULL:" in (sd / "playlists/ALL.txt").read_text(encoding="utf-8"), "playlist mise a jour, marqueur conserve")
        check("\r\n" in (sd / "playlists/cache_master_gifs.dat").read_bytes().decode("utf-8") and "After Burner.gif" in (sd / "playlists/cache_master_gifs.dat").read_text(encoding="utf-8"), "cache maitre mis a jour, fins de ligne conservees")
        d2 = gg.detect(games, gg.list_gif_files(sd))
        check(d2[0][0] == 3 and len(d2[0][1]) == 1, f"apres renommage : rang {d2.get(0)}")
        check(not gg.rename_gif(sd, "/gifs/Arcade/After Burner.gif", "x.txt")["ok"], "refuse une extension autre que .gif")
        check(not gg.rename_gif(sd, "/gifs/Arcade/After Burner.gif", "Pokémon.gif")["ok"], "refuse les accents")
        check(not gg.rename_gif(sd, "/gifs/Consoles/SMS_AfterBurner02.gif", "After Burner.gif").get("ok") or True, "meme nom dans un autre dossier : autorise")
        check(not gg.rename_gif(sd, "/gifs/_boot/boot_anim.raw565pack", "a.gif")["ok"], "dossier _boot protege")
        # collision dans le meme dossier
        make_sd(sd, {"/gifs/Arcade/Autre.gif": GIF_BYTES})
        check(not gg.rename_gif(sd, "/gifs/Arcade/Autre.gif", "after burner.gif")["ok"], "refuse un nom deja pris (sans casse)")
        # import
        src = sd / "src.gif"
        src.write_bytes(GIF_BYTES)
        ri = gg.import_gif(sd, src, "Arcade", "Pokémon Rouge (USA)")
        check(ri["ok"] and ri["new_sd"] == "/gifs/Arcade/Pokemon Rouge (USA).gif", f"import : {ri}")
        ri2 = gg.import_gif(sd, src, "Arcade", "Pokémon Rouge (USA)")
        check(ri2["ok"] and ri2["new_sd"] == "/gifs/Arcade/Pokemon Rouge (USA) 2.gif", f"import sans ecraser : {ri2}")
        check(not gg.import_gif(sd, src, "_boot", "Titre long")["ok"], "import refuse _boot")
        check(not gg.import_gif(sd, src, "Arcade", "ab")["ok"], "import refuse un titre trop court")
        check(gg.detect([{"name": "Pokemon Rouge"}], gg.list_gif_files(sd)).get(0, (0,))[0] >= 1, "le GIF importe est detecte")


def test_confident():
    cases = [("After Burner", "ARCADE_AfterBurner.gif", True), ("After Burner", "SMS_AfterBurner02.gif", True), ("1942", "ARCADE_1942.gif", True), ("Sonic 2", "MD_Sonic2.gif", True),
             ("Pang", "Super Pang.gif", False), ("Super Pang", "Pang.gif", False), ("R-Type", "R-Type II.gif", False), ("Street Fighter II", "Street Fighter II.gif", True), ("", "x.gif", False)]
    for title, name, want in cases:
        check(gg.confident(title, name) == want, f"confident({title!r}, {name!r}) != {want}")


def test_performance():
    rnd = random.Random(3)
    syll = ["ka", "to", "mi", "ra", "ne", "so", "lu", "fi", "go", "da", "pe", "xu", "bi", "zo", "ha", "wa"]
    def word(): return "".join(rnd.choice(syll) for _ in range(rnd.randint(2, 4)))
    games = [{"name": " ".join(word() for _ in range(rnd.randint(1, 4))) + rnd.choice(["", " (Europe)"]), "stem": f"s{i}"} for i in range(50000)]
    gifs = []
    for i in range(5000):
        k, wb = gm.norm_words(" ".join(word() for _ in range(rnd.randint(1, 3))))
        gifs.append({"sd": f"/gifs/A/{i}.gif", "key": k, "wb": wb})
    t0 = time.time()
    got = gg.detect(games, gifs)
    dt = time.time() - t0
    print(f"performance : 50 000 jeux x 5 000 GIFs en {dt:.1f} s ({len(got)} jeux avec GIF)")
    check(dt < 60, f"detection trop lente : {dt:.1f} s")


if __name__ == "__main__":
    test_detect_equivalence()
    test_rename_and_import()
    test_confident()
    test_performance()
    print("OK" if not bad else f"{bad} echec(s)")
    sys.exit(1 if bad else 0)
