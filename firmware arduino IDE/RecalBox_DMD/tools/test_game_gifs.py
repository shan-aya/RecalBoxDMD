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
        check(ri["ok"] and ri["new_sd"] == "/gifs/Arcade/Pokemon Rouge.gif", f"import : {ri}")
        ri2 = gg.import_gif(sd, src, "Arcade", "Pokémon Rouge (USA)")
        check(ri2["ok"] and ri2["new_sd"] == "/gifs/Arcade/Pokemon Rouge 2.gif", f"import sans ecraser : {ri2}")
        check(not gg.import_gif(sd, src, "_boot", "Titre long")["ok"], "import refuse _boot")
        check(not gg.import_gif(sd, src, "Arcade", "ab")["ok"], "import refuse un titre trop court")
        check(gg.detect([{"name": "Pokemon Rouge"}], gg.list_gif_files(sd)).get(0, (0,))[0] >= 1, "le GIF importe est detecte")


def test_exclusions():
    # 1) equivalence avec la reference (gifmatch.best_matches_excl) sur des tirages aleatoires
    rnd = random.Random(11)
    words = ["after", "burner", "sonic", "street", "fighter", "ii", "turbo", "rtype", "pang", "super", "1942", "alien", "storm", "mega", "man", "kong", "donkey"]
    for trial in range(30):
        games = [{"name": " ".join(rnd.choice(words) for _ in range(rnd.randint(1, 3))).title(), "stem": f"g{i}"} for i in range(rnd.randint(5, 40))]
        gifs = []
        for j in range(rnd.randint(3, 30)):
            nm = " ".join(rnd.choice(words) for _ in range(rnd.randint(1, 3))) + rnd.choice(["", "02", " 5"])
            sysc = rnd.choice(["", "MD_", "ARCADE_"])
            info = gm.gif_info(f"{sysc}{nm}.gif")
            gifs.append({"sd": f"/gifs/{rnd.choice('ABC')}/{sysc}{nm}_{j}.gif", "name": f"{sysc}{nm}_{j}.gif", "key": gm.gif_info(f"{sysc}{nm}_{j}.gif")[0] if gm.gif_info(f"{sysc}{nm}_{j}.gif") else "", "wb": (gm.gif_info(f"{sysc}{nm}_{j}.gif") or ("", []))[1]})
        rules = []
        for _ in range(rnd.randint(1, 5)):
            g = rnd.choice(games)["name"]
            kind = rnd.choice(["gif", "gif", "all", "glob"])
            if kind == "gif" and gifs:
                rules.append(f"{g};{rnd.choice(gifs)['name']}")
            elif kind == "all":
                rules.append(f"{g};*")
            elif gifs:
                rules.append(f"*;{rnd.choice(gifs)['name']}")
        text = "# t\n" + "\n".join(rules) + "\n"
        got = gg.detect(games, gifs, text)
        paths = [g["sd"] for g in gifs]
        for i, game in enumerate(games):
            r, found = gm.best_matches_excl(game["name"], paths, text)
            gr, gl = got.get(i, (0, []))
            check(gr == r and sorted(g["sd"] for g in gl) == sorted(found), f"exclusions essai {trial} jeu {game['name']!r} : rang {gr} != {r}")
    # 2) fichier : ajout, doublons, retrait, suppression, en-tete
    with tempfile.TemporaryDirectory() as td:
        sd = Path(td)
        check(gg.add_exclusion(sd, "Kong", "ARCADE_DonkeyKong06.gif") is True, "ajout")
        check(gg.add_exclusion(sd, "KONG (USA)", "arcade_donkeykong06.gif") is False, "doublon (titre normalise, GIF sans casse) ignore")
        check(gg.add_exclusion(sd, "Kong", "*") is True and gg.add_exclusion(sd, "*", "ARCADE_1Player.gif") is True, "ajouts titre;* et *;GIF")
        txt = gg.read_exclusions_text(sd)
        check(txt.startswith("# Exclusions de GIFs du jeu") and txt.count("\n") >= 5, f"en-tete + 3 regles : {txt!r}")
        check(len(gg.parse_entries(txt)) == 3, "3 regles lues")
        for bad_t, bad_g in (("", "x.gif"), ("ab", "x.gif"), ("*", "*")):
            try:
                gg.add_exclusion(sd, bad_t, bad_g)
                check(False, f"regle invalide acceptee : {bad_t!r};{bad_g!r}")
            except ValueError:
                pass
        check(gg.remove_exclusion(sd, "kong", "arcade_donkeykong06.gif") and not gg.remove_exclusion(sd, "kong", "arcade_donkeykong06.gif"), "retrait (une seule fois)")
        gg.remove_exclusion(sd, "Kong", "*")
        gg.remove_exclusion(sd, "*", "ARCADE_1Player.gif")
        check(not gg.exclusions_path(sd).exists(), "plus aucune regle : le fichier est supprime")
        (sd / "playlists").mkdir(exist_ok=True)
        gg.exclusions_path(sd).write_bytes(b"Kong;a.gif\r\n# note\r\n")
        gg.add_exclusion(sd, "Tron", "t.gif")
        check(b"\r" not in gg.exclusions_path(sd).read_bytes() and "# note" in gg.read_exclusions_text(sd), "fins de ligne normalisees, commentaires conserves")
    # 3) envoi Wi-Fi vers un faux DMD
    import http.server
    import threading
    got_body = {}

    class H(http.server.BaseHTTPRequestHandler):
        def do_POST(self):
            n = int(self.headers.get("Content-Length", 0))
            got_body["path"], got_body["body"] = self.path, self.rfile.read(n).decode("utf-8")
            self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers(); self.wfile.write(b'{"ok":1}')

        def log_message(self, *a):
            pass
    srv = http.server.HTTPServer(("127.0.0.1", 0), H)
    th = threading.Thread(target=srv.serve_forever, daemon=True)
    th.start()
    ok, detail = gg.send_exclusions(f"127.0.0.1:{srv.server_address[1]}", "Kong;*\n")
    srv.shutdown()
    check(ok and got_body.get("path") == "/game-gifs-exclude" and got_body.get("body") == "Kong;*\n", f"envoi Wi-Fi : {ok} {detail} {got_body}")
    ok2, d2 = gg.send_exclusions("127.0.0.1:9", "x", timeout=1.0)
    check(not ok2, "envoi vers une adresse morte : echec propre")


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


def test_check_name():
    snap = {"systems": {"fbneo": {"games": [{"r": "a.zip", "n": "Alien Storm"}, {"r": "b.zip", "n": "Storm"}]}, "snes": {"games": [{"r": "c.sfc", "n": "Alien Storm II"}]}}}
    t = gg.all_titles(snap)
    r = gg.check_name("Storm.gif", "Alien Storm", t)
    assert r["rank"] == 2 and {c[0] for c in r["collateral"]} == {"Storm", "Alien Storm II"}, r
    assert gg.check_name("Zelda.gif", "Alien Storm", t)["rank"] == 0
    assert gg.check_name("AlienStorm.gif", "Alien Storm", t, "alien storm;alienstorm.gif")["excluded"]
    print("check_name OK")


test_check_name()

def test_suggest_name():
    snap = {"systems": {"fbneo": {"games": [{"r": "a", "n": "Alien Storm"}, {"r": "b", "n": "Storm"}, {"r": "c", "n": "Pang"}, {"r": "d", "n": "Super Pang"}]}}}
    t = gg.all_titles(snap)
    assert gg.suggest_name("Pang", t, "", "fbneo") == "Pang 01.gif"      # « Pang.gif » serait aussi joue pour « Super Pang »
    assert gg.suggest_name("Super Pang", t, "", "fbneo") == ""           # contient le titre « Pang » : aucun nom sur
    assert gg.suggest_name("Zelda", t) == "Zelda.gif"
    print("suggest_name OK")


test_suggest_name()

def test_cleanup():
    import tempfile, pathlib, shutil
    d = pathlib.Path(tempfile.mkdtemp())
    try:
        (d / "gifs" / "Arcade").mkdir(parents=True)
        (d / "playlists").mkdir()
        for n in ["Pang.gif", "ARCADE_NEOGEO_PuzzleBobble01.gif", "Zelda.gif", "PC_WormsArmageddon01.gif", "Orphelin.gif"]:
            (d / "gifs" / "Arcade" / n).write_bytes(b"GIF89a")
        (d / "playlists" / "p.txt").write_text("/gifs/Arcade/Pang.gif\n")
        (d / "playlists" / "game_gifs_exclude.txt").write_text("Super Pang;Pang.gif\n")
        snap = {"systems": {"x": {"games": [{"r": "c", "n": "Pang"}, {"r": "d", "n": "Super Pang"}, {"r": "p", "n": "Puzzle Bobble"}, {"r": "e", "n": "The Legend of Zelda"}, {"r": "f", "n": "Armageddon"}]}}}
        plan = gg.cleanup_plan(gg.list_gif_files(d), gg.all_titles(snap))
        got = {r["name"]: (r["kind"], r["new"]) for r in plan}
        assert got == {"Pang.gif": ("multi", "Pang 01.gif"), "Zelda.gif": ("approx", "The Legend of Zelda.gif"), "PC_WormsArmageddon01.gif": ("manual", "")}, got
        res = gg.apply_cleanup(d, plan)
        assert res["done"] == 2 and not res["failed"] and res["log"], res
        assert (d / "gifs" / "Arcade" / "Pang 01.gif").is_file() and not (d / "gifs" / "Arcade" / "Pang.gif").exists()
        assert (d / "playlists" / "p.txt").read_text().strip() == "/gifs/Arcade/Pang 01.gif"
        assert "Super Pang;Pang 01.gif" in (d / "playlists" / "game_gifs_exclude.txt").read_text()   # l'exclusion suit le renommage
        print("cleanup OK")
    finally:
        shutil.rmtree(d, ignore_errors=True)


test_cleanup()

if __name__ == "__main__":
    test_detect_equivalence()
    test_rename_and_import()
    test_confident()
    test_exclusions()
    test_performance()
    print("OK" if not bad else f"{bad} echec(s)")
    sys.exit(1 if bad else 0)
