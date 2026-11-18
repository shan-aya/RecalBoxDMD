"""Tests de custom_logos.py (sans Tk) : python test_custom_logos.py"""
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from PIL import Image, ImageDraw  # noqa: E402

import custom_logos as cl  # noqa: E402


def _logo(path, size=(256, 64), bg=(0, 0, 0, 0), fg=(255, 200, 0, 255)):
    im = Image.new("RGBA", size, bg)
    ImageDraw.Draw(im).rectangle([size[0] // 8, size[1] // 4, size[0] * 7 // 8, size[1] * 3 // 4], fill=fg)
    im.save(path)
    return path


class CustomLogosTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self.sd = self.tmp / "sd"
        (self.sd / "systems" / "mame").mkdir(parents=True)
        self.src = _logo(self.tmp / "logo.png")
        self._appdata = os.environ.get("APPDATA")
        os.environ["APPDATA"] = str(self.tmp / "appdata")

    def tearDown(self):
        if self._appdata is None:
            os.environ.pop("APPDATA", None)
        else:
            os.environ["APPDATA"] = self._appdata
        self._tmp.cleanup()

    def _store_with(self, rom="Pac Man.zip", system="mame", **kw):
        item, _rep, _img = cl.make_item(system, rom, self.src, **kw)
        store = cl.new_store()
        cl.put_item(store, item)
        return store, item

    def test_key_and_target_follow_firmware_rules(self):
        self.assertEqual(cl.make_key("mame", "Pac Man.zip"), "mame/PacMan")
        self.assertEqual(cl.make_key("mame", 'a:b*c.zip'), "mame/a_b_c")
        self.assertEqual(cl.target_path(self.sd, "mame/PacMan"), self.sd / "systems/mame/P/PacMan.raw565")
        self.assertEqual(cl.target_path(self.sd, "mame/1942"), self.sd / "systems/mame/#/1942.raw565")

    def test_keys_cannot_escape_systems(self):
        for bad in ("../x/y", "mame/..", "mame/a/b", "_defaults/default", "mame/", "/x", "ma me/x", "mame/a|b", "mame/ x"):
            with self.assertRaises(ValueError, msg=bad):
                cl.split_key(bad)

    def test_make_item_produces_8192_bytes_and_matching_sha(self):
        for mode in cl.MODES:
            item, rep, img = cl.make_item("mame", "pacman.zip", self.src, mode=mode)
            self.assertEqual(img.size, (128, 32), mode)
            raw = cl.item_raw(item)
            self.assertEqual(len(raw), cl.RAW_SIZE)
            self.assertIn("transparent", rep["warnings"])
            self.assertNotIn("dark", rep["warnings"])

    def test_dark_logo_is_flagged(self):
        dark = _logo(self.tmp / "dark.png", fg=(5, 5, 5, 255), bg=(0, 0, 0, 255))
        _item, rep, _img = cl.make_item("mame", "x.zip", dark)
        self.assertIn("dark", rep["warnings"])

    def test_altered_entry_is_rejected(self):
        _store, item = self._store_with()
        item["sha1"] = "0" * 40
        with self.assertRaises(ValueError):
            cl.item_raw(item)

    def test_collision_warning_and_history(self):
        store, _ = self._store_with("Pac Man.zip")
        other, _r, _i = cl.make_item("mame", "PacMan.zip", self.src, mode="fill")
        self.assertEqual(cl.put_item(store, other), ["collision"])
        self.assertEqual(len(store["items"]), 1)
        self.assertIn("prev", store["items"][0])

    def test_store_roundtrip_and_corrupt_is_not_overwritten(self):
        store, _ = self._store_with()
        p = cl.store_path(self.sd)
        cl.save_store(p, store)
        self.assertEqual(cl.load_store(p)["items"][0]["key"], "mame/PacMan")
        self.assertFalse(p.with_name(p.name + ".part").exists())
        p.write_text("{pas du json", encoding="utf-8")
        with self.assertRaises(ValueError):
            cl.load_store(p)
        self.assertEqual(p.read_text(encoding="utf-8"), "{pas du json")

    def test_apply_restores_after_destruction(self):
        store, item = self._store_with()
        rep = cl.apply_store(self.sd, store, log=lambda *_: None)
        dst = cl.target_path(self.sd, "mame/PacMan")
        self.assertEqual(rep["written"], ["mame/PacMan"])
        self.assertTrue(rep["cache"])
        self.assertTrue((self.sd / "games_cache.bin").exists())
        before = dst.read_bytes()
        # 2e passage : rien a faire, cache non reconstruit
        (self.sd / "games_cache.bin").unlink()
        rep = cl.apply_store(self.sd, store, log=lambda *_: None)
        self.assertEqual((rep["written"], rep["unchanged"], rep["cache"]), ([], ["mame/PacMan"], False))
        self.assertFalse((self.sd / "games_cache.bin").exists())
        # un re-scrape ecrase le fichier (meme taille !) : le store le remet
        dst.write_bytes(b"\x01" * cl.RAW_SIZE)
        rep = cl.apply_store(self.sd, store, log=lambda *_: None)
        self.assertEqual(rep["written"], ["mame/PacMan"])
        self.assertFalse(rep["cache"])          # le jeu existait deja : pas de reconstruction
        self.assertEqual(dst.read_bytes(), before)
        # dossier systems/mame vide : retour a l'identique
        dst.unlink()
        cl.apply_store(self.sd, store, log=lambda *_: None)
        self.assertEqual(dst.read_bytes(), before)

    def test_orphan_error_and_shadow(self):
        store, item = self._store_with("Pac Man.zip")
        ghost, _r, _i = cl.make_item("snes", "zelda.zip", self.src)
        cl.put_item(store, ghost)
        bad = dict(item, key="../evil/x")
        store["items"].append(bad)
        dst = cl.target_path(self.sd, "mame/PacMan")
        dst.parent.mkdir(parents=True)
        dst.with_suffix(".raw565pack").write_bytes(b"x")
        rep = cl.apply_store(self.sd, store, rebuild_cache=False, log=lambda *_: None)
        self.assertEqual(rep["orphans"], ["snes/zelda"])
        self.assertEqual([k for k, _ in rep["errors"]], ["../evil/x"])
        self.assertEqual(rep["shadows"], [("mame/PacMan", ".raw565pack")])
        self.assertFalse((self.tmp / "evil").exists())

    def test_cache_lacking_a_game_is_rebuilt_even_if_file_exists(self):
        """Copie SD : le .raw565 perso existe deja mais le games_cache.bin recopie depuis le dossier de travail ne le liste pas."""
        tool = cl._tool()
        other = self.sd / "systems" / "mame" / "G" / "galaga.raw565"
        other.parent.mkdir(parents=True)
        other.write_bytes(b"\0" * cl.RAW_SIZE)
        store, _ = self._store_with("Pac Man.zip")
        dst = cl.target_path(self.sd, "mame/PacMan")
        dst.parent.mkdir(parents=True)
        dst.write_bytes(cl.item_raw(store["items"][0]))
        # cache construit SANS le jeu perso : un autre jeu de la meme lettre bigramme n'est pas confondu avec lui
        dst.rename(dst.with_name("tmp.bin"))
        tool.build_cache(self.sd / "systems", self.sd)
        dst.with_name("tmp.bin").rename(dst)
        self.assertTrue(cl._cache_lacks(self.sd, [("mame", "PacMan")]))
        self.assertTrue(cl._cache_lacks(self.sd, [("snes", "x")]))      # systeme absent du cache
        self.assertFalse(cl._cache_lacks(self.sd, [("mame", "galaga")]))
        rep = cl.apply_store(self.sd, store, log=lambda *_: None)
        self.assertEqual(rep["unchanged"], ["mame/PacMan"])
        self.assertTrue(rep["cache"])
        self.assertFalse(cl._cache_lacks(self.sd, [("mame", "PacMan"), ("mame", "galaga")]))
        self.assertFalse(cl.apply_store(self.sd, store, log=lambda *_: None)["cache"])

    def test_no_cache_means_nothing_to_rebuild(self):
        self.assertFalse(cl._cache_lacks(self.sd, [("mame", "PacMan")]))

    def test_apply_on_drive_after_overwriting_copy(self):
        store, _ = self._store_with("Pac Man.zip")
        cl.save_store(cl.store_path(self.sd), store)
        msgs = []
        rep = cl.apply_on_drive(self.sd, log=msgs.append)
        dst = cl.target_path(self.sd, "mame/PacMan")
        good = dst.read_bytes()
        self.assertEqual(rep["written"], ["mame/PacMan"])
        self.assertTrue(cl.mirror_path().exists())                      # miroir PC cree depuis le store de la SD
        dst.write_bytes(b"\x07" * cl.RAW_SIZE)                          # la copie du dossier de travail ecrase le logo
        self.assertEqual(cl.apply_on_drive(self.sd, log=msgs.append)["written"], ["mame/PacMan"])
        self.assertEqual(dst.read_bytes(), good)
        # SD neuve : seul le miroir PC connait les logos
        new_sd = self.tmp / "sd2"
        (new_sd / "systems" / "mame").mkdir(parents=True)
        cl.apply_on_drive(new_sd, log=msgs.append)
        self.assertEqual(cl.target_path(new_sd, "mame/PacMan").read_bytes(), good)
        self.assertTrue(cl.store_path(new_sd).exists())

    def test_apply_on_drive_silent_without_customization_and_never_raises(self):
        msgs = []
        self.assertIsNone(cl.apply_on_drive(self.sd, log=msgs.append))
        self.assertFalse(cl.store_path(self.sd).exists())
        self.assertFalse(cl.mirror_path().exists())
        cl.store_path(self.sd).parent.mkdir(parents=True)
        cl.store_path(self.sd).write_text("{casse", encoding="utf-8")
        self.assertIsNone(cl.apply_on_drive(self.sd, log=msgs.append))
        self.assertTrue(any("impossible" in m for m in msgs))
        self.assertEqual(cl.store_path(self.sd).read_text(encoding="utf-8"), "{casse")

    def test_raw565_roundtrip_and_led_preview(self):
        item, _r, img = cl.make_item("mame", "x.zip", self.src)
        back = cl.raw565_to_image(cl.item_raw(item))
        self.assertEqual(cl.rgb_to_raw565(back), cl.item_raw(item))     # 565 -> 888 -> 565 sans perte
        big = cl.led_preview(back, 3, True)
        self.assertEqual(big.size, (384, 96))
        self.assertEqual(cl.led_preview(back, 1, True).size, (128, 32))
        with self.assertRaises(ValueError):
            cl.raw565_to_image(b"\0" * 10)

    def test_led_style_matches_dmd_gif_creator_rendering(self):
        img = Image.new("RGB", (128, 32), (0, 0, 0))
        img.putpixel((10, 5), (255, 0, 0))
        out = cl.led_style(img, 3, 0.5)
        self.assertEqual(out.size, (384, 96))
        self.assertGreater(out.getpixel((10 * 3 + 1, 5 * 3 + 1))[0], 150)         # le point rouge est allume au centre de sa cellule
        self.assertEqual(out.getpixel((200, 60)), (0, 0, 0))                       # LED eteintes : fond noir, pas de halo lointain
        dim, bright = cl.led_style(img, 3, 0.0), cl.led_style(img, 3, 1.0)
        lit = lambda im: sum(1 for p in im.getdata() if p[0] > 40)   # noqa: E731
        self.assertLess(lit(dim), lit(bright))                                    # plus de luminosite = point + halo plus gros
        self.assertEqual(cl.led_style(Image.new("RGB", (128, 32)), 4).size, (512, 128))

    def test_gamelist_rows_and_states(self):
        gl = self.tmp / "roms" / "mame"
        gl.mkdir(parents=True)
        (gl / "gamelist.xml").write_text(
            '<?xml version="1.0"?><gameList>'
            '<game><path>./Pac Man.zip</path><name>Pac-Man</name></game>'
            '<game><path>./galaga.zip</path><name>Galaga</name></game>'
            '<game><path>./Ms.Pac.zip</path><name>Ms. Pac</name></game>'
            '<game><path>./bios.zip</path><name>ZZZ(notgame): bios</name></game>'
            '<game><path>./hid.zip</path><name>Hidden</name><hidden>true</hidden></game>'
            '<game><path>./Caf%C3%A9 Racer.zip</path><name>Café</name></game>'
            '</gameList>', encoding="utf-8")
        games = cl.games_from_gamelist(gl / "gamelist.xml")
        self.assertEqual(len(games), 6)
        stems = {g["stem"] for g in games}
        self.assertTrue({"PacMan", "Ms.Pac", "CaféRacer"} <= stems)     # « Ms.Pac.zip » -> « Ms.Pac » : une seule extension retiree
        g_dir = self.sd / "systems" / "mame" / "G"
        g_dir.mkdir(parents=True)
        (g_dir / "galaga.raw565").write_bytes(b"\0" * cl.RAW_SIZE)
        anim_dir = self.sd / "systems" / "mame" / "M"
        anim_dir.mkdir()
        (anim_dir / "Ms.Pac.raw565pack").write_bytes(b"\0" * cl.RAW_SIZE * 2)
        store, _ = self._store_with("Pac Man.zip")
        rows = {r["stem"]: r["state"] for r in cl.system_rows(self.sd, "mame", games, store)}
        self.assertEqual(rows, {"PacMan": "custom", "galaga": "ok", "Ms.Pac": "anim", "CaféRacer": "missing"})   # non-jeu et cache exclus
        dark = {r["stem"]: d for r, d in cl.scan_dark(cl.system_rows(self.sd, "mame", games, cl.new_store()))}
        self.assertEqual(dark, {"galaga": True, "Ms.Pac": True})        # fichiers noirs
        sd_games = cl.games_from_sd(self.sd, "mame")
        self.assertEqual({g["stem"] for g in sd_games}, {"galaga", "Ms.Pac"})

    def test_stem_param_keeps_dotted_names(self):
        item, _r, _i = cl.make_item("mame", "Ms.Pac", self.src, stem="Ms.Pac")
        self.assertEqual(item["key"], "mame/Ms.Pac")
        self.assertEqual(cl.make_item("mame", "Ms.Pac", self.src)[0]["key"], "mame/Ms")      # sans stem : comme marquee.sh

    def test_restore_original_and_delete(self):
        orig_src = _logo(self.tmp / "orig.png", fg=(0, 200, 255, 255), bg=(0, 0, 0, 255))
        o_item, _r, _i = cl.make_item("mame", "pacman.zip", orig_src)
        dst = cl.target_path(self.sd, "mame/pacman")
        dst.parent.mkdir(parents=True)
        dst.write_bytes(cl.item_raw(o_item))
        orig_b64 = cl.capture_original(self.sd, "mame", "pacman")
        self.assertTrue(orig_b64)
        store = cl.new_store()
        new, _r, _i = cl.make_item("mame", "pacman.zip", self.src)
        new["orig_b64"] = orig_b64
        cl.put_item(store, new)
        cl.apply_store(self.sd, store, log=lambda *_: None)
        self.assertNotEqual(dst.read_bytes(), cl.item_raw(o_item))
        # remplacer a nouveau : l'original d'AVANT la 1re personnalisation est conserve
        again, _r, _i = cl.make_item("mame", "pacman.zip", self.src, mode="fill")
        cl.put_item(store, again)
        self.assertEqual(store["items"][0]["orig_b64"], orig_b64)
        self.assertEqual(cl.restore_original(self.sd, store, "mame/pacman"), "restored")
        self.assertEqual(dst.read_bytes(), cl.item_raw(o_item))
        self.assertEqual(store["items"], [])
        # sans original : le fichier perso est supprime
        s2, _ = self._store_with("Galaga.zip")
        cl.apply_store(self.sd, s2, log=lambda *_: None)
        g = cl.target_path(self.sd, "mame/Galaga")
        self.assertTrue(g.exists())
        self.assertEqual(cl.restore_original(self.sd, s2, "mame/Galaga"), "deleted")
        self.assertFalse(g.exists())
        self.assertEqual(cl.restore_original(self.sd, s2, "mame/Galaga"), "none")

    def test_keys_filter(self):
        store, _ = self._store_with("Pac Man.zip")
        other, _r, _i = cl.make_item("mame", "galaga.zip", self.src)
        cl.put_item(store, other)
        rep = cl.apply_store(self.sd, store, keys=["mame/galaga"], rebuild_cache=False, log=lambda *_: None)
        self.assertEqual(rep["written"], ["mame/galaga"])

    def test_merge_and_sync_prefer_newest(self):
        a, ia = self._store_with()
        b, ib = self._store_with(mode="fill")
        ia["date"], ib["date"] = "2026-01-01T00:00:00", "2026-02-01T00:00:00"
        self.assertEqual(cl.merge_stores(a, b)["items"][0]["mode"], "fill")
        cl.save_store(cl.store_path(self.sd), a)
        cl.save_store(cl.mirror_path(), b)
        merged = cl.sync_stores(self.sd)
        self.assertEqual(merged["items"][0]["mode"], "fill")
        self.assertEqual(cl.load_store(cl.store_path(self.sd))["items"][0]["mode"], "fill")


    def test_batch_plan_and_import(self):
        folder = self.tmp / "batch"
        folder.mkdir()
        for n in ("pacman.png", "Donkey Kong.png", "ghost.png", "galaga.png", "Galaga.jpg"):
            Image.new("RGB", (200, 60), (10, 90, 200)).save(folder / n)
        (folder / "readme.txt").write_text("x")
        (folder / "bad.png").write_bytes(b"not an image")
        games = [{"rom": r, "stem": cl.stem_for_rom(r), "name": nm, "hidden": False}
                 for r, nm in (("pacman.zip", "Pac-Man"), ("dkong.zip", "Donkey Kong"), ("galaga.zip", "Galaga"), ("bad.zip", "Bad"))]
        rows = cl.system_rows(self.sd, "mame", games, cl.new_store())
        plan = cl.plan_batch(folder, rows)
        names = {p.name: r["stem"] for p, r in plan["matched"]}
        self.assertEqual(names, {"pacman.png": "pacman", "Donkey Kong.png": "dkong", "Galaga.jpg": "galaga", "bad.png": "bad"})
        self.assertEqual([p.name for p in plan["unknown"]], ["ghost.png"])
        self.assertEqual([p.name for p, _c in plan["ambiguous"]], ["galaga.png"])      # 2e fichier pour le meme jeu
        store = cl.new_store()
        res = cl.import_batch(self.sd, store, plan["matched"], log=lambda *_: None)
        self.assertEqual(res["done"], 3)
        self.assertEqual([n for n, _m in res["errors"]], ["bad.png"])                  # le lot continue malgre l'image illisible
        self.assertEqual(sorted(i["key"] for i in store["items"]), ["mame/dkong", "mame/galaga", "mame/pacman"])
        self.assertTrue(cl.target_path(self.sd, "mame/dkong").exists())
        self.assertEqual(cl.target_path(self.sd, "mame/pacman").stat().st_size, cl.RAW_SIZE)

    def test_pack_export_import_and_validation(self):
        import json
        import zipfile

        store, item = self._store_with("Pac Man.zip")
        item["orig_b64"] = "SECRET"
        other, _r, _i = cl.make_item("mame", "galaga.zip", self.src, mode="fill")
        cl.put_item(store, other)
        pk = self.tmp / "pack.zip"
        self.assertEqual(cl.export_pack(store, pk), 2)
        with zipfile.ZipFile(pk) as z:
            self.assertNotIn("SECRET", z.read("logos.json").decode())          # pas d'original de la SD dans le paquet
            # 2026-11-17 : le zip ne contenait que du JSON (aucun logo « visible ») -> un apercu PNG par logo, agrandi x4, que l'import ne lit pas
            previews = sorted(n for n in z.namelist() if n.startswith("apercus/"))
            self.assertEqual(previews, ["apercus/mame/PacMan.png", "apercus/mame/galaga.png"])
            from PIL import Image
            import io
            self.assertEqual(Image.open(io.BytesIO(z.read(previews[0]))).size, (cl.W * 4, cl.H * 4))
            self.assertIn("apercus/", z.read("LISEZMOI.txt").decode("utf-8"))
        self.assertEqual(cl.export_pack(store, self.tmp / "p1.zip", keys=["MAME/galaga"]), 1)
        items, bad = cl.read_pack(pk)
        self.assertEqual((len(items), bad), (2, []))
        s2 = cl.new_store()
        res = cl.import_pack(self.sd, s2, items, log=lambda *_: None)
        self.assertEqual((res["added"], res["replaced"], res["skipped"]), (2, 0, []))
        self.assertEqual(cl.target_path(self.sd, "mame/PacMan").read_bytes(), cl.item_raw(item))
        res = cl.import_pack(self.sd, s2, items, log=lambda *_: None)
        self.assertEqual((res["added"], sorted(res["skipped"])), (0, ["mame/PacMan", "mame/galaga"]))      # deja perso : conserve
        self.assertEqual(cl.import_pack(self.sd, s2, items, overwrite=True, log=lambda *_: None)["replaced"], 2)
        # paquet hostile : traversee de dossier, empreinte fausse, mauvaise taille, doublon
        data = json.loads(zipfile.ZipFile(pk).read("logos.json"))
        good = data["items"][0]
        small = cl.image_to_png_b64(Image.new("RGB", (10, 10)))
        data["items"] = [dict(good, key="../evil/x"), dict(good, key="_defaults/default"), dict(good, key="snes/ok2", sha1="0" * 40),
                         dict(good, key="snes/small", png_b64=small, sha1=""), dict(good, key="snes/fine"), dict(good, key="SNES/fine")]
        evil = self.tmp / "evil.zip"
        with zipfile.ZipFile(evil, "w") as z:
            z.writestr("logos.json", json.dumps(data))
        items, bad = cl.read_pack(evil)
        self.assertEqual([i["key"] for i in items], ["snes/fine"])
        self.assertEqual(len(bad), 5)
        (self.tmp / "notzip.zip").write_bytes(b"nope")
        with self.assertRaises(ValueError):
            cl.read_pack(self.tmp / "notzip.zip")
        with zipfile.ZipFile(self.tmp / "nojson.zip", "w") as z:
            z.writestr("x.txt", "y")
        with self.assertRaises(ValueError):
            cl.read_pack(self.tmp / "nojson.zip")

    def test_text_cards(self):
        item, rep, img = cl.make_card_item("mame", "Zaxxon.zip", "Zaxxon", stem="Zaxxon")
        self.assertEqual((item["key"], item["mode"], img.size), ("mame/Zaxxon", "card", (128, 32)))
        self.assertNotIn("dark", rep["warnings"])
        self.assertEqual(len(cl.item_raw(item)), cl.RAW_SIZE)
        games = [{"rom": f"{n}.zip", "stem": n, "name": n, "hidden": False} for n in ("Alpha", "Beta", "Gamma")]
        (self.sd / "systems" / "mame" / "B").mkdir(parents=True)
        cl.target_path(self.sd, "mame/Beta").write_bytes(b"\0" * cl.RAW_SIZE)          # logo noir
        rows = cl.system_rows(self.sd, "mame", games, cl.new_store())
        dark = [r["key"] for r, d in cl.scan_dark(rows) if d]
        self.assertEqual(dark, ["mame/Beta"])
        store = cl.new_store()
        res = cl.import_cards(self.sd, store, rows, dark_keys=dark, log=lambda *_: None)
        self.assertEqual(res["done"], 3)                                               # Alpha + Gamma (sans logo) + Beta (noir)
        self.assertIn("orig_b64", cl.find_item(store, "mame/Beta"))                    # le noir est garde comme « original »
        self.assertNotEqual(cl.target_path(self.sd, "mame/Beta").read_bytes(), b"\0" * cl.RAW_SIZE)
        rows = cl.system_rows(self.sd, "mame", games, store)
        self.assertEqual(cl.import_cards(self.sd, store, rows, log=lambda *_: None)["done"], 0)   # deja perso : rien

    def _gif(self, name="a.gif", n=4, durations=(80, 120, 60, 200)):
        frames = []
        for i in range(n):
            im = Image.new("RGB", (160, 40), (0, 0, 0))
            ImageDraw.Draw(im).rectangle([10 + i * 30, 8, 40 + i * 30, 32], fill=(255, 60 + i * 40, 20))
            frames.append(im)
        p = self.tmp / name
        frames[0].save(p, save_all=True, append_images=frames[1:], duration=list(durations[:n]), loop=0)
        return p

    def test_gif_clip_and_frame_capture(self):
        gif = self._gif()
        # extrait images 1..2 (la 2e et la 3e) : 2 images, delais correspondants
        item, rep, img = cl.make_gif_item("mame", "pacman.zip", gif, start=1, end=2)
        self.assertEqual((rep["frames"], item["delays"]), (2, [120, 60]))
        self.assertEqual(item["src"], "a.gif")
        full, _r, _i = cl.make_gif_item("mame", "pacman.zip", gif)
        raw = cl.item_files(item)[0][1]
        self.assertEqual(raw, cl.item_files(full)[0][1][cl.RAW_SIZE:3 * cl.RAW_SIZE])      # memes octets que dans le GIF entier
        # fin None = jusqu'a la fin ; extrait d'une seule image = image FIXE (capture), source numerotee
        self.assertEqual(cl.make_gif_item("mame", "p.zip", gif, start=2)[1]["frames"], 2)
        still, srep, simg = cl.make_gif_item("mame", "p.zip", gif, start=3, end=3)
        self.assertFalse(cl.is_anim(still))
        self.assertEqual(still["src"], "a.gif#4")
        self.assertEqual(cl.raw565_to_image(cl.item_raw(still)).tobytes(), cl.raw565_to_image(cl.item_files(full)[0][1][3 * cl.RAW_SIZE:]).tobytes())
        with self.assertRaises(ValueError):
            cl.make_gif_item("mame", "p.zip", gif, start=3, end=1)
        with self.assertRaises(IndexError):
            cl.gif_frame(gif, 9)

    def test_long_gif_is_sampled_not_cut_when_fit(self):
        durs = (80, 120, 60, 200, 40, 40, 90, 30, 70, 50)
        frames = []
        for i in range(10):                                    # 10 images toutes DIFFERENTES (PIL fusionne les images identiques consecutives)
            im = Image.new("RGB", (160, 40), (0, 0, 0))
            ImageDraw.Draw(im).rectangle([5 + i * 14, 8, 15 + i * 14, 32], fill=(255, 60 + i * 15, 20))
            frames.append(im)
        gif = self.tmp / "long.gif"
        frames[0].save(gif, save_all=True, append_images=frames[1:], duration=list(durs), loop=0)
        self.assertEqual(cl.gif_frame_count(gif), 10)
        old = cl.MAX_ANIM_FRAMES
        cl.MAX_ANIM_FRAMES = 4
        try:
            with self.assertRaises(ValueError):                                          # sans fit : refus, comme avant
                cl.make_gif_item("mame", "p.zip", gif)
            item, rep, _img = cl.make_gif_item("mame", "p.zip", gif, fit=True)
            self.assertEqual((rep["frames"], rep["resampled"], rep["src_frames"]), (4, 3, 10))
            self.assertEqual(sum(item["delays"]), sum(durs))                              # la DUREE TOTALE est conservee
            self.assertEqual(item["delays"], [80 + 120 + 60, 200 + 40 + 40, 90 + 30 + 70, 50])
            # un extrait qui tient n'est jamais echantillonne
            short, srep, _i = cl.make_gif_item("mame", "p.zip", gif, start=2, end=5, fit=True)
            self.assertEqual((srep["frames"], short["delays"]), (4, [60, 200, 40, 40]))
            self.assertNotIn("resampled", srep)
        finally:
            cl.MAX_ANIM_FRAMES = old

    def test_animated_gif_item_apply_restore_and_pack(self):
        import struct

        gif = self._gif()
        item, rep, img = cl.make_gif_item("mame", "pacman.zip", gif)
        self.assertTrue(cl.is_anim(item))
        self.assertEqual((rep["frames"], img.size), (4, (128, 32)))
        (ext1, pack), (ext2, meta) = cl.item_files(item)
        self.assertEqual((ext1, ext2, len(pack), len(meta)), (".raw565pack", ".meta", 4 * cl.RAW_SIZE, 8))
        self.assertEqual(list(struct.unpack("<4H", meta)), item["delays"])
        self.assertEqual(item["delays"], [80, 120, 60, 200])
        # un GIF a 1 image reste une image fixe ; trop d'images refusees
        self.assertFalse(cl.is_anim(cl.make_best_item("mame", "x.zip", self.src, animate=True)[0]))
        self.assertEqual(cl.gif_frame_count(gif), 4)
        # logo fixe d'origine, puis animation par-dessus : le .raw565 d'origine n'est pas touche, le cache passe en type 'g'
        orig_src = _logo(self.tmp / "o.png", fg=(0, 200, 255, 255), bg=(0, 0, 0, 255))
        o_item, _r, _i = cl.make_item("mame", "pacman.zip", orig_src)
        dst = cl.target_path(self.sd, "mame/pacman")
        dst.parent.mkdir(parents=True)
        dst.write_bytes(cl.item_raw(o_item))
        cl._tool().build_cache(self.sd / "systems", self.sd)
        self.assertTrue(cl._cache_lacks(self.sd, [("mame", "pacman", cl.TYPE_ANIM)]))      # fixe en cache, animation voulue
        self.assertFalse(cl._cache_lacks(self.sd, [("mame", "pacman", cl.TYPE_STATIC)]))
        store = cl.new_store()
        cl.commit_item(self.sd, store, item, log=lambda *_: None)
        self.assertEqual(dst.with_suffix(".raw565pack").read_bytes(), pack)
        self.assertEqual(dst.with_suffix(".meta").read_bytes(), meta)
        self.assertEqual(dst.read_bytes(), cl.item_raw(o_item))
        self.assertFalse(cl._cache_lacks(self.sd, [("mame", "pacman", cl.TYPE_ANIM)]))     # cache reconstruit
        # re-scrape qui supprime le pack : reapplication
        dst.with_suffix(".meta").unlink()
        rep2 = cl.apply_store(self.sd, store, log=lambda *_: None)
        self.assertEqual(rep2["written"], ["mame/pacman"])
        self.assertEqual(cl.apply_store(self.sd, store, log=lambda *_: None)["unchanged"], ["mame/pacman"])
        # retrait : pack+meta disparaissent, le logo fixe reste, le cache repasse en 'p'
        self.assertEqual(cl.restore_original(self.sd, store, "mame/pacman"), "restored")
        self.assertFalse(dst.with_suffix(".raw565pack").exists() or dst.with_suffix(".meta").exists())
        self.assertEqual(dst.read_bytes(), cl.item_raw(o_item))
        self.assertFalse(cl._cache_lacks(self.sd, [("mame", "pacman", cl.TYPE_STATIC)]))

    def test_animation_replaced_by_still_and_original_animation_restored(self):
        gif = self._gif("orig.gif", 3, (50, 50, 50))
        o_item, _r, _i = cl.make_gif_item("mame", "galaga.zip", gif)
        sd_items = cl.new_store()
        cl.commit_item(self.sd, sd_items, o_item, log=lambda *_: None)       # sert juste a poser une animation « d'origine » sur la SD
        dst = cl.target_path(self.sd, "mame/galaga")
        orig_pack = dst.with_suffix(".raw565pack").read_bytes()
        store = cl.new_store()
        new_gif = self._gif("new.gif", 2, (90, 90))
        n_item, _r, _i = cl.make_gif_item("mame", "galaga.zip", new_gif)
        cl.commit_item(self.sd, store, n_item, log=lambda *_: None)
        self.assertIn("orig_pack_z", store["items"][0])
        self.assertEqual(len(dst.with_suffix(".raw565pack").read_bytes()), 2 * cl.RAW_SIZE)
        still, _r, _i = cl.make_item("mame", "galaga.zip", self.src)
        cl.commit_item(self.sd, store, still, log=lambda *_: None)             # animation -> image fixe : l'ancien pack ne doit pas masquer
        self.assertFalse(dst.with_suffix(".raw565pack").exists())
        self.assertEqual(dst.read_bytes(), cl.item_raw(still))
        self.assertEqual(cl.restore_original(self.sd, store, "mame/galaga"), "restored")
        self.assertEqual(dst.with_suffix(".raw565pack").read_bytes(), orig_pack)         # l'animation d'origine est rendue
        self.assertEqual(len(dst.with_suffix(".meta").read_bytes()), 6)

    def test_animation_validation_and_pack_roundtrip(self):
        import json
        import zipfile

        item, _r, _i = cl.make_gif_item("mame", "pacman.zip", self._gif())
        store = cl.new_store()
        cl.put_item(store, item)
        pk = self.tmp / "anim.zip"
        cl.export_pack(store, pk)
        items, bad = cl.read_pack(pk)
        self.assertEqual((len(items), bad), (1, []))
        self.assertEqual(items[0]["delays"], [80, 120, 60, 200])
        res = cl.import_pack(self.sd, cl.new_store(), items, log=lambda *_: None)
        self.assertEqual(res["added"], 1)
        self.assertTrue(cl.target_path(self.sd, "mame/pacman").with_suffix(".raw565pack").exists())
        for mutate in (lambda it: it.update(delays=[1, 2]), lambda it: it.update(delays=[0, 1, 1, 1]), lambda it: it.update(delays="x"),
                       lambda it: it.update(pack_z="!!"), lambda it: it.update(sha1="0" * 40), lambda it: it.update(delays=[70000] * 4)):
            bad_item = dict(item)
            mutate(bad_item)
            with self.assertRaises(ValueError):
                cl.item_files(bad_item)
        big = dict(item, delays=[10] * (cl.MAX_ANIM_FRAMES + 1))
        with self.assertRaises(ValueError):
            cl.item_files(big)
        # lot : un GIF anime est importe en animation
        folder = self.tmp / "b2"
        folder.mkdir()
        self._gif().replace(folder / "galaga.gif")
        rows = cl.system_rows(self.sd, "mame", [{"rom": "galaga.zip", "stem": "galaga", "name": "Galaga", "hidden": False}], cl.new_store())
        plan = cl.plan_batch(folder, rows)
        st = cl.new_store()
        self.assertEqual(cl.import_batch(self.sd, st, plan["matched"], log=lambda *_: None)["done"], 1)
        self.assertTrue(cl.is_anim(st["items"][0]))

    # ---- instantane du Mode 1 (liste des jeux rangee sur la SD) ----
    def _roms(self, games_by_system):
        roms = self.tmp / "roms"
        for system, games in games_by_system.items():
            (roms / system).mkdir(parents=True, exist_ok=True)
            body = "".join(f"<game><path>./{r}</path><name>{n}</name>{'<hidden>true</hidden>' if h else ''}</game>" for r, n, h in games)
            (roms / system / "gamelist.xml").write_text(f"<?xml version='1.0'?><gameList>{body}</gameList>", encoding="utf-8")
        return roms

    def _work(self, systems):
        work = self.tmp / "work"
        for s in systems:
            d = work / "systems" / s / "P"
            d.mkdir(parents=True, exist_ok=True)
            (d / "Pacman.raw565").write_bytes(b"\0" * cl.RAW_SIZE)
        return work

    def test_snapshot_written_merged_and_partial_run_keeps_other_systems(self):
        roms = self._roms({"mame": [("pacman.zip", "Pac-Man", False), ("secret.zip", "Secret", True)], "snes": [("zelda.sfc", "Zelda", False)]})
        work = self._work(["mame", "snes"])
        self.assertEqual(cl.write_snapshot(work, roms, None, log=lambda *_: None), 2)
        self.assertTrue(cl.merge_snapshot_to_drive(work, self.sd, log=lambda *_: None))
        snap = cl.load_snapshot(cl.snapshot_path(self.sd))
        self.assertEqual(sorted(snap["systems"]), ["mame", "snes"])
        self.assertEqual(snap["systems"]["mame"]["images"], 1)
        games = cl.games_from_snapshot(snap, "mame")
        self.assertEqual([(g["rom"], g["name"], g["hidden"]) for g in games], [("pacman.zip", "Pac-Man", False), ("secret.zip", "Secret", True)])
        self.assertEqual(games[0]["stem"], "pacman")
        # Mode 1 sur le seul systeme snes (systems/ du dossier de travail vide a chaque Mode 1) : mame reste dans la liste de la SD
        import shutil
        shutil.rmtree(work / "systems" / "mame")
        self._roms({"snes": [("zelda.sfc", "Zelda", False), ("metroid.sfc", "Metroid", False)]})
        cl.write_snapshot(work, roms, [roms / "snes"], log=lambda *_: None)
        cl.merge_snapshot_to_drive(work, self.sd, log=lambda *_: None)
        snap = cl.load_snapshot(cl.snapshot_path(self.sd))
        self.assertEqual(sorted(snap["systems"]), ["mame", "snes"])
        self.assertEqual(len(cl.games_from_snapshot(snap, "snes")), 2)
        self.assertEqual(len(cl.games_from_snapshot(snap, "mame")), 2)

    def test_snapshot_ignores_systems_without_images_in_work_folder(self):
        roms = self._roms({"mame": [("pacman.zip", "Pac-Man", False)], "snes": [("zelda.sfc", "Zelda", False)]})
        work = self._work(["mame", "snes"])
        cl.write_snapshot(work, roms, None, log=lambda *_: None)
        import shutil
        shutil.rmtree(work / "systems" / "snes")      # un Mode 1 ulterieur n'a pas retraite snes : rien de snes n'est copie
        cl.merge_snapshot_to_drive(work, self.sd, log=lambda *_: None)
        self.assertEqual(sorted(cl.load_snapshot(cl.snapshot_path(self.sd))["systems"]), ["mame"])

    def test_snapshot_corrupt_or_hostile_is_ignored(self):
        p = cl.snapshot_path(self.sd)
        p.parent.mkdir(parents=True)
        p.write_text("{pas du json", encoding="utf-8")
        self.assertEqual(cl.load_snapshot(p)["systems"], {})
        p.write_text('{"systems": {"../x": {"games": []}, "_defaults": {"games": []}, "mame": {"date": "d", "images": "x", "games": []}}}', encoding="utf-8")
        self.assertEqual(cl.load_snapshot(p)["systems"], {})
        self.assertEqual(cl.load_snapshot(self.tmp / "absent.json")["systems"], {})

    def test_snapshot_extras_and_comparison_with_rom_folder(self):
        old = [{"rom": "pacman.zip", "stem": "pacman", "name": "Pac-Man", "hidden": False}, {"rom": "gone.zip", "stem": "gone", "name": "Gone", "hidden": False},
               {"rom": "hid.zip", "stem": "hid", "name": "Hid", "hidden": True}]
        new = [{"rom": "pacman.zip", "stem": "pacman", "name": "Pac-Man", "hidden": False}, {"rom": "fresh.zip", "stem": "fresh", "name": "Fresh", "hidden": False}]
        self.assertEqual(cl.compare_games(old, new), (["fresh"], ["gone"]))     # les caches ne comptent pas
        for stem in ("pacman", "stranger"):
            p = cl.target_path(self.sd, f"mame/{stem}")
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(b"\0" * cl.RAW_SIZE)
        self.assertEqual(cl.snapshot_extras(self.sd, "mame", old, cl.new_store()), ["stranger"])
        store, _item = self._store_with(rom="stranger.zip")
        self.assertEqual(cl.snapshot_extras(self.sd, "mame", old, store), [])    # une perso n'est pas « hors liste »

    def test_snapshot_card_flag_and_states_card_new_missing(self):
        """Refonte 2026-11-09 : la carte texte est un .raw565 comme un autre sur la SD ; seul le drapeau « c » de l'instantane la distingue d'un logo. L'existant
        (scrape) fait la liste ; la Recalbox signale seulement les logos qu'elle possede (« avail »)."""
        roms = self._roms({"mame": [("pacman.zip", "Pac-Man", False), ("galaga.zip", "Galaga", False), ("dig.zip", "Dig Dug", False)]})
        work = self._work(["mame"])
        cards = {"mame": {"pacman"}}
        cl.write_snapshot(work, roms, None, log=lambda *_: None, cards=cards)
        self.assertEqual(cards, {}, "le registre des cartes est consomme par le systeme note")
        cl.merge_snapshot_to_drive(work, self.sd, log=lambda *_: None)
        snap = cl.load_snapshot(cl.snapshot_path(self.sd))
        games = {g["stem"]: g for g in cl.games_from_snapshot(snap, "mame")}
        self.assertTrue(games["pacman"]["card"])
        self.assertFalse(games["galaga"]["card"])
        for stem in ("pacman", "galaga"):                      # dig n'a aucun fichier sur la SD
            p = cl.target_path(self.sd, f"mame/{stem}")
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(b"\0" * cl.RAW_SIZE)
        # Refonte : la liste reste l'EXISTANT (scrape). La Recalbox n'apporte que ses LOGOS : pacman (carte) et dig (aucun fichier) deviennent « avail » si la
        # Recalbox possede maintenant leur logo ; galaga a deja un vrai logo : inchange.
        media = self.tmp / "roms" / "mame" / "media" / "wheels"
        media.mkdir(parents=True)
        for stem in ("pacman", "dig", "galaga"):
            (media / f"{stem}.png").write_bytes(b"png")
        body = "".join(f"<game><path>./{s}.zip</path><name>{s}</name><logo>./media/wheels/{s}.png</logo></game>" for s in ("pacman", "dig", "galaga"))
        body += "<game><path>./nologo.zip</path><name>nologo</name></game><game><path>./gone.zip</path><name>gone</name><logo>./media/wheels/absent.png</logo></game>"
        (self.tmp / "roms" / "mame" / "gamelist.xml").write_text(f"<?xml version='1.0'?><gameList>{body}</gameList>", encoding="utf-8")
        rb = cl.rb_logos(self.tmp / "roms" / "mame" / "gamelist.xml", "logo")
        self.assertEqual(sorted(rb), ["dig", "galaga", "pacman"], "seuls les logos dont le fichier existe comptent")
        snap_games = cl.games_from_snapshot(snap, "mame")
        states = {r["stem"]: r["state"] for r in cl.system_rows(self.sd, "mame", snap_games, cl.new_store(), rb)}
        self.assertEqual(states, {"pacman": "avail", "galaga": "ok", "dig": "avail"})
        # sans logo cote Recalbox : l'etat reste « card » / « missing »
        states = {r["stem"]: r["state"] for r in cl.system_rows(self.sd, "mame", snap_games, cl.new_store(), {})}
        self.assertEqual(states, {"pacman": "card", "galaga": "ok", "dig": "missing"})
        rows = {r["stem"]: r for r in cl.system_rows(self.sd, "mame", snap_games, cl.new_store(), rb)}
        self.assertTrue(rows["pacman"]["rb_logo"].endswith("pacman.png") and rows["pacman"]["was_card"])
        # galaga a deja un vrai logo : son etat reste « ok » ; le logo de la Recalbox est connu quand meme (si le logo de la SD se revele NOIR apres coup, la GUI le propose)
        self.assertEqual(rows["galaga"]["state"], "ok")
        self.assertTrue(rows["galaga"]["rb_logo"].endswith("galaga.png"))

    def test_stale_card_flag_is_corrected_from_the_file(self):
        """2026-11-16 : le drapeau « c » de l'instantane date du scrape ; un vrai logo arrive ensuite (3DO Alone in the Dark...) et le drapeau reste. scan_cards() compare le
        fichier a la carte rendue du nom : vraie carte = conservee, vrai logo = remis a « ok »."""
        import text_card
        roms = self._roms({"mame": [("pacman.zip", "Pac-Man", False), ("galaga.zip", "Galaga", False)]})
        work = self._work(["mame"])
        cl.write_snapshot(work, roms, None, log=lambda *_: None, cards={"mame": {"pacman", "galaga"}})
        cl.merge_snapshot_to_drive(work, self.sd, log=lambda *_: None)
        snap_games = cl.games_from_snapshot(cl.load_snapshot(cl.snapshot_path(self.sd)), "mame")
        for stem, name in (("pacman", "Pac-Man"), ("galaga", "Galaga")):
            p = cl.target_path(self.sd, f"mame/{stem}")
            p.parent.mkdir(parents=True, exist_ok=True)
            if stem == "pacman":
                p.write_bytes(cl.rgb_to_raw565(text_card.render_card(name)))           # une vraie carte
            else:
                im = Image.new("RGB", (cl.W, cl.H), (0, 0, 0))                        # un vrai logo qui a remplace la carte
                ImageDraw.Draw(im).rectangle([10, 6, 118, 24], fill=(255, 200, 0))
                p.write_bytes(cl.rgb_to_raw565(im))
        rows = cl.system_rows(self.sd, "mame", snap_games, cl.new_store(), {})
        self.assertEqual({r["stem"]: r["state"] for r in rows}, {"pacman": "card", "galaga": "card"}, "avant verification : l'instantane dit « carte » pour les deux")
        verdict = {r["stem"]: real for r, real in cl.scan_cards(rows)}
        self.assertEqual(verdict, {"pacman": True, "galaga": False})
        self.assertEqual(cl.apply_card_check(rows, {r["key"] for r, real in cl.scan_cards(rows) if not real}), 1)
        self.assertEqual({r["stem"]: r["state"] for r in rows}, {"pacman": "card", "galaga": "ok"})
        self.assertFalse([r for r in rows if r["stem"] == "galaga"][0]["was_card"])

    def test_undo_previous_one_level_then_original(self):
        """Bouton « Annuler » : revient a la personnalisation PRECEDENTE (un niveau, ecrite sur la SD, date du jour), puis le coup suivant rend l'original."""
        store = cl.new_store()
        log = lambda *_: None  # noqa: E731
        dst = cl.target_path(self.sd, "mame/pacman")
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(b"\x01\x02" * (cl.RAW_SIZE // 2))                                      # logo d'origine sur la SD
        a, _r, _i = cl.make_item("mame", "pacman.zip", _logo(self.tmp / "a.png", fg=(255, 200, 0, 255)), name="Pac-Man")
        b, _r, _i = cl.make_item("mame", "pacman.zip", _logo(self.tmp / "b.png", fg=(0, 200, 255, 255)), name="Pac-Man")
        cl.commit_item(self.sd, store, a, log=log)
        bytes_a = dst.read_bytes()
        self.assertFalse(cl.has_previous(cl.find_item(store, a["key"])), "1re personnalisation : rien de precedent")
        cl.commit_item(self.sd, store, b, log=log)
        bytes_b = dst.read_bytes()
        self.assertNotEqual(bytes_a, bytes_b)
        self.assertTrue(cl.has_previous(cl.find_item(store, a["key"])))
        self.assertTrue(cl.undo_previous(self.sd, store, a["key"], log=log))
        it = cl.find_item(store, a["key"])
        self.assertEqual(dst.read_bytes(), bytes_a, "la SD retrouve la version precedente")
        self.assertEqual(it["sha1"], a["sha1"])
        self.assertFalse(cl.has_previous(it), "un seul niveau : pas de « refaire »")
        self.assertGreaterEqual(it["date"], b["date"], "date du jour : la fusion SD / miroir ne ramene pas la version annulee")
        self.assertIn("orig_b64", it, "l'original sauvegarde est conserve")
        self.assertFalse(cl.undo_previous(self.sd, store, a["key"], log=log), "2e appel : plus rien a annuler")
        self.assertEqual(cl.restore_original(self.sd, store, a["key"]), "restored")             # le coup suivant : l'original
        self.assertEqual(dst.read_bytes(), b"\x01\x02" * (cl.RAW_SIZE // 2))

    def test_custom_animation_wins_over_the_neighbouring_fixed_logo_in_the_list(self):
        """2026-11-17 (batterie ESP32) : pour un jeu dont la personnalisation est une ANIMATION et qui a deja un .raw565 voisin, l'aperçu « Existant » doit montrer l'animation (le firmware
        ESP32 des systemes g / B tente le .raw565pack en premier) et non l'ancien logo fixe ; un jeu sans animation perso garde la regle « le .raw565 l'emporte »."""
        sysd = self.sd / "systems" / "mame"
        for stem in ("pacman", "galaga"):
            p = cl.target_path(self.sd, f"mame/{stem}")
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(b"\x01" * cl.RAW_SIZE)
            p.with_suffix(".raw565pack").write_bytes(b"\x02" * (2 * cl.RAW_SIZE))
        store = cl.new_store()
        frames = []
        for i in range(2):
            im = Image.new("RGB", (160, 40), (0, 0, 0)); ImageDraw.Draw(im).rectangle([10 + i * 30, 8, 40 + i * 30, 32], fill=(255, 60, 20)); frames.append(im)
        gif = self.tmp / "anim2.gif"
        frames[0].save(gif, save_all=True, append_images=frames[1:], duration=[80] * 2, loop=0)
        item = cl.make_gif_item("mame", "pacman.zip", gif, name="Pac-Man", stem="pacman")[0]
        cl.put_item(store, item)
        games = [{"rom": "pacman.zip", "name": "Pac-Man", "hidden": False, "stem": "pacman"}, {"rom": "galaga.zip", "name": "Galaga", "hidden": False, "stem": "galaga"}]
        rows = {r["stem"]: r for r in cl.system_rows(self.sd, "mame", games, store)}
        self.assertTrue(str(rows["pacman"]["path"]).endswith(".raw565pack"), rows["pacman"]["path"])      # animation perso : le pack
        self.assertEqual(rows["pacman"]["state"], "custom")
        self.assertTrue(str(rows["galaga"]["path"]).endswith(".raw565"), rows["galaga"]["path"])          # pas d'animation perso : regle inchangee
        self.assertEqual(sysd.exists(), True)

    def test_one_frame_of_an_animation_pack_becomes_a_still(self):
        """Choisir UNE image d'un .raw565pack (fenetre « Choisir le remplacant ») : image fixe reprise telle quelle ; le paquet entier reste une animation."""
        frames = []
        for i, col in enumerate(((255, 0, 0), (0, 255, 0), (0, 0, 255))):
            im = Image.new("RGB", (cl.W, cl.H), (0, 0, 0))
            ImageDraw.Draw(im).rectangle([10 + i * 4, 6, 100, 24], fill=col)
            frames.append(cl.rgb_to_raw565(im))
        pack = self.tmp / "anim.raw565pack"
        pack.write_bytes(b"".join(frames))
        self.assertEqual(cl.pack_frame_count(pack), 3)
        self.assertEqual(cl.pack_frame_count(self.tmp / "absent.raw565pack"), 0)
        self.assertEqual(cl.rgb_to_raw565(cl.pack_frame_image(pack, 1)), frames[1])
        self.assertIsNone(cl.pack_frame_image(pack, 3))
        item, rep, _img = cl.make_raw_frame_item("mame", "pacman.zip", pack, 1, name="Pac-Man", stem="pacman")
        self.assertFalse(cl.is_anim(item), "une image choisie = image fixe")
        self.assertEqual(item["src"], "anim.raw565pack#2")
        files = dict(cl.item_files(item))
        self.assertEqual(files[".raw565"], frames[1], "octets repris tels quels")
        whole, _r, _i = cl.make_raw_item("mame", "pacman.zip", pack, name="Pac-Man", stem="pacman")
        self.assertTrue(cl.is_anim(whole))
        with self.assertRaises(ValueError):
            cl.make_raw_frame_item("mame", "pacman.zip", pack, 3, name="x", stem="pacman")

    def test_dim_but_readable_logo_is_not_dark(self):
        """3DO Striker - World Cup Special : maximum 49 (< 60) mais 28 % des LED allumees = lisible, pas « noir » ; un logo presque eteint (Shockwave : 0,7 %) l'est."""
        dim = Image.new("RGB", (cl.W, cl.H), (0, 0, 0))
        ImageDraw.Draw(dim).rectangle([8, 4, 100, 12], fill=(49, 49, 49))
        self.assertFalse(cl.is_dark(dim))
        faint = Image.new("RGB", (cl.W, cl.H), (0, 0, 0))
        ImageDraw.Draw(faint).rectangle([8, 4, 10, 6], fill=(37, 37, 37))
        self.assertTrue(cl.is_dark(faint))
        self.assertTrue(cl.is_dark(Image.new("RGB", (cl.W, cl.H), (0, 0, 0))))
        self.assertFalse(cl.is_dark(Image.new("RGB", (cl.W, cl.H), (255, 255, 255))))

    def test_mode18_adds_card_marks_without_replacing_the_scrape(self):
        """Mode 18 (cartes texte regenerees) : ses marques « c » S'AJOUTENT a celles d'un Mode 1 precedent, la liste des jeux et la date du scrape ne changent pas ;
        un Mode 1 suivant, lui, remplace l'entree."""
        import shutil
        roms = self._roms({"mame": [("pacman.zip", "Pac-Man", False), ("galaga.zip", "Galaga", False), ("dig.zip", "Dig Dug", False)]})
        work = self._work(["mame"])
        cl.write_snapshot(work, roms, None, log=lambda *_: None, cards={"mame": {"pacman"}})
        cl.merge_snapshot_to_drive(work, self.sd, log=lambda *_: None)
        before = cl.load_snapshot(cl.snapshot_path(self.sd))["systems"]["mame"]
        shutil.rmtree(work / "_snapshot")
        n = cl.write_snapshot(work, roms, None, log=lambda *_: None, cards={"mame": {"galaga"}}, add_cards=True)
        self.assertEqual(n, 1)
        staged = cl.load_snapshot(work / "_snapshot" / "games.json")["systems"]["mame"]
        self.assertTrue(staged.get("add_cards"), "l'apport du Mode 18 est marque")
        self.assertTrue(cl.merge_snapshot_to_drive(work, self.sd, log=lambda *_: None))
        after = cl.load_snapshot(cl.snapshot_path(self.sd))["systems"]["mame"]
        cards = {g["r"]: bool(g.get("c")) for g in after["games"]}
        self.assertEqual(cards, {"pacman.zip": True, "galaga.zip": True, "dig.zip": False}, "pacman reste une carte, galaga le devient, dig non")
        self.assertEqual(after["date"], before["date"], "la date du scrape ne bouge pas")
        self.assertNotIn("add_cards", after)
        # un Mode 1 suivant remplace l'entree (les cartes regenerees sont de nouveau a zero)
        shutil.rmtree(work / "_snapshot")
        cl.write_snapshot(work, roms, None, log=lambda *_: None, cards={"mame": {"dig"}})
        cl.merge_snapshot_to_drive(work, self.sd, log=lambda *_: None)
        again = {g["r"]: bool(g.get("c")) for g in cl.load_snapshot(cl.snapshot_path(self.sd))["systems"]["mame"]["games"]}
        self.assertEqual(again, {"pacman.zip": False, "galaga.zip": False, "dig.zip": True})
        # Mode 18 sur un systeme que le scrape ne connait pas : l'entree est creee (sans marque d'apport)
        shutil.rmtree(work / "_snapshot")
        self._roms({"mame": [("pacman.zip", "Pac-Man", False)], "snes": [("zelda.sfc", "Zelda", False)]})
        (work / "systems" / "snes" / "Z").mkdir(parents=True)
        (work / "systems" / "snes" / "Z" / "zelda.raw565").write_bytes(b"\0" * cl.RAW_SIZE)
        cl.write_snapshot(work, roms, None, log=lambda *_: None, cards={"snes": {"zelda"}}, add_cards=True)
        cl.merge_snapshot_to_drive(work, self.sd, log=lambda *_: None)
        snes = cl.load_snapshot(cl.snapshot_path(self.sd))["systems"]["snes"]
        self.assertTrue(snes["games"][0].get("c"))
        self.assertNotIn("add_cards", snes)

    def test_make_raw_item_clone_and_gifs_folder(self):
        """Remplacant deja au format de la dalle (logo d'un autre jeu de la SD, fichier du dossier gifs) : octets repris tels quels, delais du .meta."""
        import struct
        frame = lambda b: bytes([b, 0xF8]) * (cl.RAW_SIZE // 2)      # noqa: E731
        sub = self.sd / "gifs" / "sub"
        sub.mkdir(parents=True)
        pack = frame(1) + frame(2) + frame(3)
        (sub / "anim.raw565pack").write_bytes(pack)
        (sub / "anim.meta").write_bytes(struct.pack("<3H", 40, 50, 60))
        (self.sd / "gifs" / "fixe.raw565").write_bytes(frame(9))
        self.assertEqual([(d["label"], d["kind"]) for d in cl.list_gifs(self.sd)], [("fixe", "raw"), ("sub/anim", "anim")])
        self.assertEqual(cl.list_gifs(self.tmp / "absent"), [])
        item, rep, _first = cl.make_raw_item("mame", "pacman.zip", sub / "anim.raw565pack", name="Pac-Man", stem="pacman")
        self.assertTrue(cl.is_anim(item))
        self.assertEqual((item["delays"], rep["frames"], item["key"]), ([40, 50, 60], 3, "mame/pacman"))
        self.assertEqual(dict(cl.item_files(item))[".raw565pack"], pack)
        item1, _r, _i = cl.make_raw_item("mame", "pacman.zip", self.sd / "gifs" / "fixe.raw565", stem="pacman")
        self.assertFalse(cl.is_anim(item1))
        self.assertEqual(cl.item_raw(item1), frame(9), "clone exact d'un visuel fixe")
        bad = self.tmp / "bad.raw565pack"
        bad.write_bytes(b"x" * 100)
        with self.assertRaises(ValueError):
            cl.make_raw_item("mame", "p.zip", bad, stem="p")

    def test_roms_systems_accepts_root_or_single_system_folder(self):
        roms = self._roms({"3do": [("a.chd", "A", False)], "snes": [("z.sfc", "Z", False)]})
        (roms / "vide").mkdir()
        (roms / "Mauvais Nom").mkdir()
        (roms / "Mauvais Nom" / "gamelist.xml").write_text("<gameList/>", encoding="utf-8")
        self.assertEqual(sorted(cl.roms_systems(roms)), ["3do", "snes"])
        self.assertEqual(sorted(cl.roms_systems(roms / "3do")), ["3do"])
        self.assertEqual(cl.roms_systems(self.tmp / "nulle-part"), {})

    def test_old_sd_gets_a_snapshot_from_the_rom_folder_without_touching_images(self):
        roms = self._roms({"mame": [("pacman.zip", "Pac-Man", False), ("new.zip", "New", False)], "snes": [("zelda.sfc", "Zelda", False)], "gba": [("x.gba", "X", False)]})
        rmap = cl.roms_systems(roms)
        p = cl.target_path(self.sd, "mame/pacman")
        p.parent.mkdir(parents=True)
        p.write_bytes(b"\1" * cl.RAW_SIZE)
        os.utime(p, (1_700_000_000, 1_700_000_000))
        (self.sd / "systems" / "snes").mkdir()           # dossier sans image : rien a decrire
        (self.sd / "systems" / "psx" / "A").mkdir(parents=True)
        (self.sd / "systems" / "psx" / "A" / "a.raw565").write_bytes(b"\0" * cl.RAW_SIZE)       # pas de gamelist.xml pour psx
        snap = cl.new_snapshot()
        self.assertEqual(cl.snapshot_missing_systems(self.sd, cl.list_systems_sd(self.sd), rmap, snap), ["mame"])
        before = p.read_bytes()
        self.assertEqual(cl.convert_snapshot(self.sd, rmap, ["mame", "snes", "psx", "gba"], log=lambda *_: None), ["mame"])
        self.assertEqual(p.read_bytes(), before)
        loaded = cl.load_snapshot(cl.snapshot_path(self.sd))
        ent = loaded["systems"]["mame"]
        self.assertEqual((ent["images"], [g["r"] for g in ent["games"]]), (1, ["pacman.zip", "new.zip"]))
        self.assertTrue(ent["date"].startswith("2023-11-1"))      # date du fichier le plus recent, pas celle d'aujourd'hui
        # rien a refaire ensuite, et une entree existante n'est jamais ecrasee
        self.assertEqual(cl.snapshot_missing_systems(self.sd, cl.list_systems_sd(self.sd), rmap, loaded), [])
        self._roms({"mame": [("autre.zip", "Autre", False)]})
        self.assertEqual(cl.convert_snapshot(self.sd, cl.roms_systems(roms), ["mame"], log=lambda *_: None), [])
        self.assertEqual(len(cl.load_snapshot(cl.snapshot_path(self.sd))["systems"]["mame"]["games"]), 2)

    def test_system_type_in_systems_cache_follows_custom_animation_or_static(self):
        """Le firmware n'essaie que le type du systeme (p = fixe, g = animation, B = les deux) : sans mise a jour de systems_cache.dat,
        une animation perso dans un systeme 'p' ne serait jamais lue en navigation."""
        flags = "N" * 27
        for s in ("snes", "psx"):
            (self.sd / "systems" / s).mkdir()
        sysc = self.sd / "systems_cache.dat"
        sysc.write_text(f"p mame N {flags}\ng snes N {flags}\n", encoding="utf-8", newline="\n")

        def types():
            return {ln.split(" ")[1]: ln.split(" ")[0] for ln in sysc.read_text(encoding="utf-8").splitlines()}

        quiet = dict(log=lambda *_: None)
        gif = self._gif()
        store = cl.new_store()
        anim, _r, _i = cl.make_gif_item("mame", "pacman.zip", gif)
        cl.commit_item(self.sd, store, anim, **quiet)
        self.assertEqual(types()["mame"], "B")                       # p + animation -> B
        still, _r, _i = cl.make_item("snes", "zelda.sfc", self.src)
        cl.commit_item(self.sd, store, still, **quiet)
        self.assertEqual(types()["snes"], "B")                       # g + image fixe -> B
        before = sysc.read_text(encoding="utf-8")
        more, _r, _i = cl.make_item("mame", "galaga.zip", self.src)
        cl.commit_item(self.sd, store, more, **quiet)
        self.assertEqual(sysc.read_text(encoding="utf-8"), before)  # B reste B : fichier non reecrit
        new_anim, _r, _i = cl.make_gif_item("psx", "crash.bin", gif)
        cl.commit_item(self.sd, store, new_anim, **quiet)
        self.assertEqual(list(types().items()), [("mame", "B"), ("psx", "g"), ("snes", "B")])   # systeme absent du fichier : ajoute, trie, 27 drapeaux
        self.assertIn(f"g psx N {flags}", sysc.read_text(encoding="utf-8"))
        rep = cl.apply_store(self.sd, store, **quiet)
        self.assertEqual(rep["sysc"], [])                            # deja a jour
        sysc.unlink()                                                # pas de fichier : le firmware deduit les types au demarrage, rien a creer
        cl.apply_store(self.sd, store, **quiet)
        self.assertFalse(sysc.exists())

    def test_snapshot_dir_is_never_copied_to_the_sd(self):
        import RecalBoxDMD_tool as tool
        self.assertIn(cl.SNAP_STAGE_DIR, tool._SD_COPY_EXCLUDED_DIRS)

    # ---- sauvegarde complete en zip (export_backup / read_backup / restore_backup) et cartes texte de groupe (import_cards_for)
    def test_backup_roundtrip_keeps_originals_and_previous(self):
        quiet = dict(log=lambda *_: None)
        store = cl.new_store()
        first, _r, _i = cl.make_item("mame", "alpha.zip", self.src)
        cl.commit_item(self.sd, store, first, **quiet)
        other = _logo(self.tmp / "other.png", fg=(10, 10, 250, 255))
        second, _r, _i = cl.make_item("mame", "alpha.zip", other)
        cl.commit_item(self.sd, store, second, **quiet)              # 2e personnalisation : `prev` rempli
        self.assertTrue(cl.has_previous(cl.find_item(store, "mame/alpha")))
        zp = self.tmp / "b.zip"
        self.assertEqual(cl.export_backup(store, zp), 1)
        items, bad = cl.read_backup(zp)
        self.assertEqual((len(items), bad), (1, []))
        self.assertTrue(items[0].get("prev"))                        # contrairement au paquet partageable, la sauvegarde garde `prev`
        # restauration dans un store qui a deja une AUTRE entree : celle-ci est conservee, la sauvegarde l'emporte sur la meme cle
        target = cl.new_store()
        keep, _r, _i = cl.make_item("mame", "gamma.zip", self.src)
        cl.commit_item(self.sd, target, keep, **quiet)
        res = cl.restore_backup(self.sd, target, items, **quiet)
        self.assertEqual(res, {"restored": 1, "replaced": 0})
        self.assertEqual(sorted(i["key"] for i in target["items"]), ["mame/alpha", "mame/gamma"])

    def test_read_backup_refuses_a_shareable_pack(self):
        store = cl.new_store()
        it, _r, _i = cl.make_item("mame", "alpha.zip", self.src)
        cl.commit_item(self.sd, store, it, log=lambda *_: None)
        zp = self.tmp / "pack.zip"
        cl.export_pack(store, zp)
        with self.assertRaises(ValueError):
            cl.read_backup(zp)

    def test_import_cards_for_replaces_even_a_customised_game_and_keeps_undo(self):
        quiet = dict(log=lambda *_: None)
        store = cl.new_store()
        it, _r, _i = cl.make_item("mame", "alpha.zip", self.src)
        cl.commit_item(self.sd, store, it, **quiet)
        rows = [dict(system="mame", rom="alpha.zip", name="Alpha", stem="alpha", key="mame/alpha"),
                dict(system="mame", rom="beta.zip", name="Beta", stem="beta", key="mame/beta")]
        res = cl.import_cards_for(self.sd, store, rows, **quiet)
        self.assertEqual((res["done"], res["errors"]), (2, []))
        alpha = cl.find_item(store, "mame/alpha")
        self.assertEqual(alpha["mode"], "card")
        self.assertTrue(cl.has_previous(alpha))                      # l'ancien remplacant reste annulable
        self.assertTrue(cl.undo_previous(self.sd, store, "mame/alpha", **quiet))
        self.assertNotEqual(cl.find_item(store, "mame/alpha")["mode"], "card")


if __name__ == "__main__":
    unittest.main(verbosity=2)
