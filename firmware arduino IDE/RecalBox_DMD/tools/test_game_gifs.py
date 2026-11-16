# -*- coding: utf-8 -*-
"""Tests de game_gifs.py : detection large == gifmatch.best_matches, regle stricte == gifmatch.strict_match, dossier dedie (/gifs_jeux : copie, index, lettres, import, renommage, retrait), synchronisation, exclusions, performance."""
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


def test_strict():
    """detect_strict == reference lente (gifmatch.strict_match sur chaque couple) ; exclusions appliquees ; GIFs de collection ecartes."""
    rnd = random.Random(5)
    words = ["after", "burner", "sonic", "street", "fighter", "alien", "storm", "pang", "super", "mega", "man", "pinball", "halloween", "quiz", "tetris"]
    for trial in range(40):
        games = [{"name": " ".join(rnd.choice(words) for _ in range(rnd.randint(1, 3))).title() + rnd.choice(["", " (USA)"])} for _ in range(rnd.randint(5, 40))]
        gifs = []
        for j in range(rnd.randint(3, 40)):
            nm = " ".join(rnd.choice(words) for _ in range(rnd.randint(1, 3))).replace(" ", rnd.choice([" ", "_", ""])).title() + rnd.choice(["", "01", "02", "3", "_x"])
            pre = rnd.choice(["", "MD_", "ARCADE_", "ARCADE_NEOGEO_", "HALLOWEEN_", "QUIZ_"])
            name = f"{pre}{nm}.gif"
            info = gm.gif_info(name)
            gifs.append({"sd": f"/gifs/A/{name}", "name": name, "key": info[0] if info else "", "wb": info[1] if info else []})
        got = gg.detect_strict(games, gifs)
        for i, game in enumerate(games):
            tn = gm.norm(game["name"])
            want = sorted(g["sd"] for g in gifs if gm.strict_match(tn, g["name"]))
            have = sorted(g["sd"] for g in got.get(i, (3, []))[1])
            check(have == want, f"strict essai {trial} jeu {game['name']!r} : {have} != {want}")
    gifs = [{"sd": "/gifs/A/ARCADE_AlienStorm01.gif", "name": "ARCADE_AlienStorm01.gif"}, {"sd": "/gifs/A/SNES_Alien3.gif", "name": "SNES_Alien3.gif"},
            {"sd": "/gifs/A/HALLOWEEN_Halloween.gif", "name": "HALLOWEEN_Halloween.gif"}]
    games = [{"name": "Alien Storm"}, {"name": "Alien"}, {"name": "Alien 3"}, {"name": "Halloween"}]
    d = gg.detect_strict(games, gifs)
    check(sorted(d) == [0, 2] and d[0][1][0]["name"] == "ARCADE_AlienStorm01.gif" and d[2][1][0]["name"] == "SNES_Alien3.gif", f"cas metier : {d}")
    d2 = gg.detect_strict(games, gifs, "Alien Storm;ARCADE_AlienStorm01.gif\n*;SNES_Alien3.gif\n")
    check(d2 == {}, f"exclusions (titre;GIF et *;GIF) : {d2}")


def test_folder():
    with tempfile.TemporaryDirectory() as td:
        sd = Path(td)
        make_sd(sd, {"/gifs/Arcade/ARCADE_AlienStorm01.gif": GIF_BYTES, "/gifs/Arcade/ARCADE_AlienStorm02.gif": GIF_BYTES, "/playlists/p.txt": "/gifs/Arcade/ARCADE_AlienStorm01.gif\n"})
        check(not gg.has_folder(sd) and gg.active_gifs(sd) == gg.list_gif_files(sd), "sans dossier : le mode auto lit /gifs")
        src = sd / "src.gif"
        src.write_bytes(GIF_BYTES)
        r = gg.add_many(sd, [{"src": src, "title": "Alien Storm"}, {"src": src, "title": "Alien Storm"}, {"src": src, "title": "7th Saga (USA)"}, {"src": src, "title": "ab"}])
        names = [d for _it, d in r["done"]]
        check(names == ["/gifs_jeux/A/Alien Storm.gif", "/gifs_jeux/A/Alien Storm 01.gif", "/gifs_jeux/#/7th Saga.gif"], f"noms exportes : {names}")
        check(len(r["failed"]) == 1 and "trop court" in r["failed"][0][1], f"titre trop court refuse : {r['failed']}")
        idx = (sd / "gifs_jeux/_index.dat").read_text(encoding="utf-8").split("\n")
        check(sorted(idx[:-1]) == sorted(["#/7th Saga.gif", "A/Alien Storm 01.gif", "A/Alien Storm.gif"]) and idx[-1] == "", f"index : {idx}")
        check(gg.has_folder(sd) and [g["name"] for g in gg.active_gifs(sd)] == ["7th Saga.gif", "Alien Storm 01.gif", "Alien Storm.gif"] or sorted(g["name"] for g in gg.active_gifs(sd)) == sorted(["7th Saga.gif", "Alien Storm 01.gif", "Alien Storm.gif"]), "avec dossier : seul le dossier est lu")
        check((sd / "gifs/Arcade/ARCADE_AlienStorm01.gif").is_file() and (sd / "playlists/p.txt").read_text() == "/gifs/Arcade/ARCADE_AlienStorm01.gif\n", "originaux et playlists intacts")
        games = [{"name": "Alien Storm"}, {"name": "Alien"}]
        d = gg.detect_strict(games, gg.active_gifs(sd))
        check(sorted(g["name"] for g in d[0][1]) == ["Alien Storm 01.gif", "Alien Storm.gif"] and 1 not in d, f"detection dans le dossier : {d}")
        # import avec un nom voulu
        ri = gg.import_gif(sd, src, "Alien Storm", name="Alien Storm 02")
        check(ri["ok"] and ri["new_sd"] == "/gifs_jeux/A/Alien Storm 02.gif", f"import nom voulu : {ri}")
        check(not gg.import_gif(sd, src, "Alien Storm", name="Alien")["ok"], "refuse un nom qui ne correspond pas au titre")
        check(not gg.import_gif(sd, src, "Alien Storm", name="Alien Storm 02")["ok"], "refuse un nom deja pris")
        check(not gg.import_gif(sd, sd / "x.txt", "Alien Storm")["ok"], "refuse un fichier non .gif")
        # renommage dans le dossier (change de sous-dossier si la lettre change)
        make_sd(sd, {"/playlists/game_gifs_exclude.txt": "Aliens Storm;Alien Storm 02.gif\n"})
        rr = gg.rename_in_folder(sd, "/gifs_jeux/A/Alien Storm 02.gif", "Alien Storm 03.gif", "Alien Storm")
        check(rr["ok"] and (sd / "gifs_jeux/A/Alien Storm 03.gif").is_file() and not (sd / "gifs_jeux/A/Alien Storm 02.gif").exists(), f"renommage : {rr}")
        check("Alien Storm 03.gif" in gg.read_exclusions_text(sd), "l'exclusion suit le renommage")
        check(not gg.rename_in_folder(sd, "/gifs_jeux/A/Alien Storm 03.gif", "Autre.gif", "Alien Storm")["ok"], "renommage vers un nom qui ne correspond plus : refuse")
        check(not gg.rename_in_folder(sd, "/gifs/Arcade/ARCADE_AlienStorm01.gif", "Alien Storm 09.gif", "Alien Storm")["ok"], "les originaux de /gifs ne se renomment pas")
        # retrait
        rm = gg.remove_from_folder(sd, "/gifs_jeux/#/7th Saga.gif")
        check(rm["ok"] and not (sd / "gifs_jeux/#").exists() and "7th Saga" not in (sd / "gifs_jeux/_index.dat").read_text(), f"retrait + dossier de lettre vide supprime : {rm}")
        check(not gg.remove_from_folder(sd, "/gifs/Arcade/ARCADE_AlienStorm01.gif")["ok"], "refuse de retirer un original")
        # dernier GIF retire : le dossier disparait (retour au mode auto)
        for g in gg.list_folder_gifs(sd):
            check(gg.remove_from_folder(sd, g["sd"])["ok"], "retrait de " + g["sd"])
        check(not (sd / "gifs_jeux").exists() and not gg.has_folder(sd), "dossier vide supprime : mode auto")
        check([g["sd"] for g in gg.active_gifs(sd)] == [g["sd"] for g in gg.list_gif_files(sd)], "retour au mode auto : /gifs est lu")
        (sd / "gifs_jeux/A").mkdir(parents=True)
        check(not gg.has_folder(sd) and [g["sd"] for g in gg.active_gifs(sd)] == [g["sd"] for g in gg.list_gif_files(sd)], "un dossier SANS GIF n'est pas le mode dossier")
        check(gg.reset_if_empty(sd) and not (sd / "gifs_jeux").exists(), "reset_if_empty supprime le dossier vide")
        check(gg.letter_dir("alien.gif") == "A" and gg.letter_dir("7th.gif") == "#" and gg.letter_dir("_x.gif") == "#", "lettre de rangement")


def test_sync():
    with tempfile.TemporaryDirectory() as td:
        sd = Path(td)
        make_sd(sd, {"/gifs/Arcade/ARCADE_AlienStorm01.gif": GIF_BYTES, "/gifs/Arcade/ARCADE_AlienStorm02.gif": GIF_BYTES + b"2", "/gifs/Arcade/ARCADE_Zelda.gif": GIF_BYTES,
                     "/gifs/Halloween/HALLOWEEN_Halloween.gif": GIF_BYTES, "/gifs/Arcade/Orphelin.gif": GIF_BYTES})
        snap = {"systems": {"x": {"games": [{"r": "a", "n": "Alien Storm"}, {"r": "b", "n": "Alien"}, {"r": "c", "n": "Zelda"}, {"r": "d", "n": "Halloween"}]}}}
        src = gg.list_gif_files(sd)
        n0 = gg.news(sd, snap, src)
        check(n0 == {"gifs": 5, "games": 4, "first": True}, f"premier controle : {n0}")
        plan = gg.sync_plan(sd, snap, src)
        got = sorted((r["src"]["name"], r["new"]) for r in plan)
        check(got == [("ARCADE_AlienStorm01.gif", "Alien Storm.gif"), ("ARCADE_AlienStorm02.gif", "Alien Storm 01.gif"), ("ARCADE_Zelda.gif", "Zelda.gif")], f"plan : {got}")
        check(all(r["new_gif"] and r["new_game"] for r in plan), "tout est nouveau au premier controle")
        res = gg.apply_sync(sd, snap, src, [r for r in plan if r["title"] != "Zelda"])
        check(res["done"] == 2 and not res["failed"], f"copie : {res}")
        check((sd / "gifs_jeux/A/Alien Storm.gif").is_file() and (sd / "gifs/Arcade/ARCADE_AlienStorm01.gif").is_file(), "copie faite, original conserve")
        n1 = gg.news(sd, snap, src)
        check(n1 == {"gifs": 0, "games": 0, "first": False}, f"apres synchronisation : {n1}")
        plan2 = gg.sync_plan(sd, snap, src)
        check([(r["src"]["name"], r["new_gif"], r["new_game"]) for r in plan2] == [("ARCADE_Zelda.gif", False, False)], f"reste Zelda (decoche), plus nouveau : {[(r['src']['name'], r['new_gif'], r['new_game']) for r in plan2]}")
        # nouveau GIF + nouveau jeu
        make_sd(sd, {"/gifs/Arcade/ARCADE_Pang.gif": GIF_BYTES})
        snap["systems"]["x"]["games"].append({"r": "e", "n": "Pang"})
        src = gg.list_gif_files(sd)
        n2 = gg.news(sd, snap, src)
        check(n2 == {"gifs": 1, "games": 1, "first": False}, f"nouveautes : {n2}")
        p3 = {r["src"]["name"]: (r["new_gif"], r["new_game"]) for r in gg.sync_plan(sd, snap, src)}
        check(p3.get("ARCADE_Pang.gif") == (True, True), f"Pang nouveau : {p3}")
        # une copie supprimee a la main est reproposee
        (sd / "gifs_jeux/A/Alien Storm.gif").unlink()
        check("ARCADE_AlienStorm01.gif" in {r["src"]["name"] for r in gg.sync_plan(sd, snap, src)}, "une copie disparue est reproposee")


def test_performance_strict():
    rnd = random.Random(4)
    syll = ["ka", "to", "mi", "ra", "ne", "so", "lu", "fi", "go", "da", "pe", "xu", "bi", "zo", "ha", "wa"]

    def word():
        return "".join(rnd.choice(syll) for _ in range(rnd.randint(2, 4)))
    games = [{"name": " ".join(word() for _ in range(rnd.randint(1, 4)))} for _ in range(100000)]
    gifs = [{"sd": f"/gifs/A/{i}.gif", "name": f"ARCADE_{word()}{word()}{rnd.choice(['', '01'])}.gif"} for i in range(11000)]
    t0 = time.time()
    got = gg.detect_strict(games, gifs)
    dt = time.time() - t0
    print(f"performance (stricte) : 100 000 jeux x 11 000 GIFs en {dt:.2f} s ({len(got)} jeux avec GIF)")
    check(dt < 10, f"detection stricte trop lente : {dt:.1f} s")

def test_create_and_convert():
    from PIL import Image
    with tempfile.TemporaryDirectory() as t:
        sd = Path(t) / "sd"
        (sd / "gifs").mkdir(parents=True)
        check(gg.create_folder(sd) is True and (sd / "gifs_jeux").is_dir(), "dossier cree")
        check(gg.create_folder(sd) is False, "deja present : rien a faire")
        check(not gg.has_folder(sd), "dossier vide = pas de mode dossier (auto)")
        # conversion : image trop grande -> 128x32 ; GIF deja au bon format -> copie telle quelle
        big = Path(t) / "big.gif"
        fr = [Image.new("RGB", (300, 80), (30 * i, 90, 200 - 30 * i)) for i in range(5)]
        fr[0].save(big, save_all=True, append_images=fr[1:], duration=70, loop=0)
        check(not gg.native_ok(big), "300x80 : conversion necessaire")
        out = Path(t) / "out.gif"
        rep = gg.convert_gif(big, out, mode="fit")
        with Image.open(out) as im:
            check(im.size == (128, 32) and getattr(im, "n_frames", 1) == 5, f"converti 128x32, 5 images : {im.size} {getattr(im, 'n_frames', 1)}")
        check(rep["frames"] == 5 and rep["duration_ms"] >= 5 * 20, f"rapport : {rep}")
        check(gg.native_ok(out), "le resultat est au format natif")
        extrait = Path(t) / "ext.gif"
        r2 = gg.convert_gif(big, extrait, start=1, end=3)
        check(r2["frames"] == 3, "extrait des images 2 a 4")
        r3 = gg.convert_gif(big, Path(t) / "still.gif", still=2)
        check(r3["frames"] == 1, "capture d'une image fixe")
        res = gg.import_gif(sd, out, "Street Fighter II")
        check(res["ok"] and (sd / "gifs_jeux/S/Street Fighter II.gif").is_file() and gg.has_folder(sd), f"import dans le dossier : {res}")
        (sd / "gifs/Consoles").mkdir(parents=True)
        (sd / "gifs/Consoles/Orig.gif").write_bytes(out.read_bytes())
        check(gg.clear_folder(sd) == 1 and not (sd / "gifs_jeux").exists() and not gg.has_folder(sd), "Tout supprimer : dossier et index retires, mode auto")
        check((sd / "gifs/Consoles/Orig.gif").is_file(), "originaux intacts")
        check(gg.clear_folder(sd) == 0, "dossier absent : rien a supprimer")


if __name__ == "__main__":
    test_create_and_convert()
    test_detect_equivalence()
    test_strict()
    test_folder()
    test_sync()
    test_exclusions()
    test_performance()
    test_performance_strict()
    print("OK" if not bad else f"{bad} echec(s)")
    sys.exit(1 if bad else 0)
