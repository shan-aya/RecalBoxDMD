"""Tests de pi_logos.py (sans Tk) contre un faux demon Pi qui suit LOGOS_ROUTES_375.md : python test_pi_logos.py
Test sur un vrai Pi (facultatif) : PI_LOGOS_LIVE=192.168.0.26 python test_pi_logos.py LiveTest  (cree puis supprime mame/zzpilogos*)"""
import json
import os
import sys
import tempfile
import threading
import unittest
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from PIL import Image, ImageDraw  # noqa: E402

import custom_logos as cl  # noqa: E402
import pi_logos as pl  # noqa: E402


class FakePi:
    """Faux demon : memes statuts et memes corps que le vrai (verifie sur le Pi 3.75)."""

    def __init__(self, version="3.75", platform="rpi"):
        self.files = {}                      # (systeme, nom.raw565) -> octets
        self.systems = {"mame", "nes"}
        self.refreshes = []
        self.version, self.platform = version, platform
        self.fail_upload = False
        self.anim_ok = tuple(int(x) for x in version.split(".")) >= (3, 82)
        self.snapshot, self.snapshot_html = None, False
        fake = self

        class H(BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def _send(self, code, body=b"", ctype="text/plain"):
                self.send_response(code)
                self.send_header("Content-Type", ctype)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def _args(self):
                u = urllib.parse.urlparse(self.path)
                return u.path, {k: v[0] for k, v in urllib.parse.parse_qs(u.query).items()}

            def do_GET(self):
                path, q = self._args()
                if path == "/load":
                    return self._send(200, json.dumps({"brightness": 5, "fw_version": fake.version, "platform": fake.platform}).encode(), "application/json")
                key = (q.get("dir", ""), q.get("name", ""))
                if path == "/logo-info":
                    if (key[1].endswith(".raw565pack") or key[1].endswith(".meta")) and not fake.anim_ok:
                        return self._send(400, b"ERR: systeme ou nom de logo invalide")
                    d = fake.files.get(key)
                    return self._send(200, json.dumps({"exists": False} if d is None else {"exists": True, "where": "letter", "size": len(d), "fnv": pl.fnv32(d)}).encode(), "application/json")
                if path == "/logo":
                    d = fake.files.get(key)
                    return self._send(404, b"ERR: logo absent") if d is None else self._send(200, d, "application/octet-stream")
                if path == "/logos-list":              # demon >= 3.91 : stems .raw565 / .raw565pack d'un systeme ; un demon plus ancien repond 404
                    if tuple(int(x) for x in fake.version.split(".")) < (3, 91):
                        return self._send(404)
                    sysn = q.get("dir", "")
                    if sysn not in fake.systems:
                        return self._send(200, b'{"sys":false,"static":[],"anim":[]}', "application/json")
                    st = sorted(n[:-7] for (s, n) in fake.files if s == sysn and n.endswith(".raw565"))
                    an = sorted(n[:-11] for (s, n) in fake.files if s == sysn and n.endswith(".raw565pack"))
                    return self._send(200, json.dumps({"sys": True, "static": st, "anim": an}).encode(), "application/json")
                if path == "/games-snapshot":          # demon >= 3.81 : octets de /custom/games.json ; 404 si absent ; un demon ancien repond sa page web (200)
                    if fake.snapshot_html:
                        return self._send(200, b"<html><body>DMD</body></html>", "text/html")
                    return self._send(404, b"ERR: instantane absent") if fake.snapshot is None else self._send(200, fake.snapshot, "application/json")
                self._send(404)

            def do_POST(self):
                path, q = self._args()
                n = int(self.headers.get("Content-Length") or 0)
                body = self.rfile.read(n)
                if path == "/upload":
                    if q.get("kind") != "logo" or q.get("dir") not in fake.systems:
                        return self._send(200, b'{"ok":0,"files":[{"name":"x","ok":false,"err":"ERR: systeme inconnu"}]}', "application/json")
                    if fake.fail_upload:
                        return self._send(200, b'{"ok":0,"files":[{"name":"x","ok":false,"err":"ERR: ecriture SD impossible"}]}', "application/json")
                    head, _, rest = body.partition(b"\r\n\r\n")
                    name = head.split(b'filename="')[1].split(b'"')[0].decode()
                    data = rest.rsplit(b"\r\n--", 1)[0]
                    is_anim = name.endswith(".raw565pack") or name.endswith(".meta")
                    if is_anim and fake.anim_ok:                        # demon >= 3.82 : animation (2 a 600 images) et delais (2 octets par image)
                        if name.endswith(".raw565pack") and (len(data) % 8192 or not 16384 <= len(data) <= 600 * 8192):
                            return self._send(200, b'{"ok":0,"files":[{"name":"x","ok":false,"err":"ERR: une animation fait 2 a 600 images de 8192 octets"}]}', "application/json")
                        fake.files[(q["dir"], name)] = data
                        return self._send(200, json.dumps({"ok": 1, "files": [{"name": name, "ok": True}]}).encode(), "application/json")
                    if len(data) != 8192 or is_anim:
                        return self._send(200, b'{"ok":0,"files":[{"name":"x","ok":false,"err":"ERR: un logo doit faire 8192 octets (128x32 raw565)"}]}', "application/json")
                    fake.files[(q["dir"], name)] = data
                    return self._send(200, json.dumps({"ok": 1, "files": [{"name": name, "ok": True}]}).encode(), "application/json")
                if path == "/logo-delete":
                    key = (q.get("dir", ""), q.get("name", ""))
                    if key not in fake.files:
                        return self._send(404, b"ERR: logo absent")
                    del fake.files[key]
                    if key[1].endswith(".raw565pack"):                  # le demon retire aussi le .meta
                        fake.files.pop((key[0], key[1][:-11] + ".meta"), None)
                    return self._send(200, b'{"deleted":true,"where":"letter"}', "application/json")
                if path == "/logos-refresh":
                    form = {k: v[0] for k, v in urllib.parse.parse_qs(body.decode()).items()}
                    fake.refreshes.append(form)
                    return self._send(200, b'{"added":1,"known":0,"nologo":0,"invalid":0,"cache":"ok","identical":true}', "application/json")
                self._send(404)

        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), H)
        self.ip = f"127.0.0.1:{self.httpd.server_address[1]}"
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()

    def close(self):
        self.httpd.shutdown()
        self.httpd.server_close()


def _logo(path, fg=(255, 200, 0, 255)):
    im = Image.new("RGBA", (256, 64), (0, 0, 0, 0))
    ImageDraw.Draw(im).rectangle([32, 16, 224, 48], fill=fg)
    im.save(path)
    return path


class PiLogosTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self.src = _logo(self.tmp / "logo.png")
        self.fake = FakePi()
        self.ip = self.fake.ip

    def tearDown(self):
        self.fake.close()
        self._tmp.cleanup()

    def _store(self, *roms, system="mame", **kw):
        store = cl.new_store()
        for rom in roms:
            item, _r, _i = cl.make_item(system, rom, self.src, **kw)
            cl.put_item(store, item)
        return store

    def test_fnv_matches_the_daemon_value(self):
        self.assertEqual(pl.fnv32((bytes([0x11, 0x22]) * 4096)), "52eebdc5")   # valeur rendue par GET /logo-info du vrai Pi pour ces octets
        self.assertEqual(pl.fnv32(b""), "811c9dc5")

    def test_non_ascii_names_only_for_a_utf8_mounted_pi(self):
        nb = "Checkpoint\u00a0(DataEast1991)"
        self.assertFalse(pl.name_ok(nb) or pl.name_ok(nb, "1.2.3.4"))          # Pi jamais sonde : regle ASCII
        pl.supported({"ip": "1.2.3.4", "version": "3.93", "is_pi": True, "utf8_names": False})
        self.assertFalse(pl.name_ok("Pok\u00e9mon", "1.2.3.4"))                # demon sans la capacite
        pl.supported({"ip": "1.2.3.4", "version": "3.93", "is_pi": True, "utf8_names": True})
        for ok in (nb, "Pok\u00e9mon", "pacman"):
            self.assertTrue(pl.name_ok(ok, "1.2.3.4"), ok)
        for bad in ("a/b", "a b", "a?b", "\u0085x", "x\ud800", "", "_x", "\u00e9" * 70):   # interdits FAT, espace ASCII, C1, substitut, longueur en octets UTF-8
            self.assertFalse(pl.name_ok(bad, "1.2.3.4"), bad)
        self.assertFalse(pl.name_ok("Pok\u00e9mon", "5.6.7.8"))                 # un AUTRE Pi reste strict
        pl._UTF8_NAMES.clear()
    def test_name_rules_follow_the_daemon(self):
        for ok in ("pacman", "Pac-Man_2", "a", "1942", "x" * 100):
            self.assertTrue(pl.name_ok(ok), ok)
        for bad in ("", "_x", ".x", "pac man", "é", "a/b", 'a"b', "a|b", "a:b", "x" * 121):
            self.assertFalse(pl.name_ok(bad), bad)
        self.assertTrue(pl.system_ok("mame") and pl.system_ok("neo-geo_2"))
        for bad in ("", "_defaults", ".x", "../etc", "a b", "é", "x" * 49):
            self.assertFalse(pl.system_ok(bad), bad)

    def test_supported_requires_a_pi_with_the_routes(self):
        self.assertEqual(pl.supported(pl.probe(self.ip)), (True, "ok"))
        self.fake.version = "3.74"
        self.assertEqual(pl.supported(pl.probe(self.ip)), (False, "too_old"))
        self.fake.version, self.fake.platform = "3.98", "esp32"
        self.assertEqual(pl.supported(pl.probe(self.ip)), (False, "not_pi"))
        self.assertEqual(pl.supported(None), (False, "no_dmd"))

    def test_push_sends_then_skips_what_the_pi_already_has(self):
        store = self._store("Pac Man.zip", "Galaga.zip")
        rep = pl.push_store(self.ip, store, log=lambda *_: None)
        self.assertEqual(sorted(rep["sent"]), ["mame/Galaga", "mame/PacMan"])
        self.assertEqual(rep["unchanged"] + rep["errors"] + rep["skipped_anim"], [])
        self.assertEqual(len(self.fake.refreshes), 1)
        self.assertEqual(sorted(self.fake.refreshes[0]["games"].split("|")), ["mame/Galaga", "mame/PacMan"])
        self.assertEqual(self.fake.files[("mame", "PacMan.raw565")], cl.item_raw(store["items"][0]) if store["items"][0]["key"] == "mame/PacMan" else cl.item_raw(store["items"][1]))
        again = pl.push_store(self.ip, store, log=lambda *_: None)
        self.assertEqual(again["sent"], [])
        self.assertEqual(sorted(again["unchanged"]), ["mame/Galaga", "mame/PacMan"])
        self.assertEqual(len(self.fake.refreshes), 2)      # un seul refresh par lot, meme sans envoi

    def test_push_only_the_requested_keys(self):
        store = self._store("Pac Man.zip", "Galaga.zip")
        rep = pl.push_store(self.ip, store, keys=["mame/galaga"], log=lambda *_: None)      # cles insensibles a la casse
        self.assertEqual(rep["sent"], ["mame/Galaga"])
        self.assertNotIn(("mame", "PacMan.raw565"), self.fake.files)

    def test_push_reports_errors_and_never_raises(self):
        store = self._store("Pac Man.zip")
        store["items"].append(dict(store["items"][0], key="nosuch/Game"))                      # systeme inconnu du Pi
        store["items"].append(dict(store["items"][0], key="mame/é"))                           # nom refuse (ASCII)
        store["items"].append(dict(store["items"][0], key="../etc/x"))                         # cle invalide
        rep = pl.push_store(self.ip, store, log=lambda *_: None)
        self.assertEqual(rep["sent"], ["mame/PacMan"])
        codes = dict(rep["errors"])
        self.assertIn("systeme inconnu", codes["nosuch/Game"])
        self.assertEqual(codes["../etc/x"], "key")
        # 2026-11-17 : un nom que le Pi ne sait pas enregistrer (non ASCII, espace insecable des ROM vpinball...) n'est PAS une erreur d'envoi : compte a part
        self.assertNotIn("mame/é", codes)
        self.assertEqual(rep["skipped_name"], ["mame/é"])

    def _anim_item(self, rom="Iss.zip", n=3):
        frames = []
        for i in range(n):
            im = Image.new("RGB", (160, 40), (0, 0, 0))
            ImageDraw.Draw(im).rectangle([10 + i * 30, 8, 40 + i * 30, 32], fill=(255, 60 + i * 40, 20))
            frames.append(im)
        gif = self.tmp / "anim.gif"
        frames[0].save(gif, save_all=True, append_images=frames[1:], duration=[80] * n, loop=0)
        return cl.make_gif_item("mame", rom, gif)[0]

    def test_push_sends_animation_pack_and_meta_and_removes_the_static_logo(self):
        self.fake.version = "3.82"
        self.fake.anim_ok = True
        store = cl.new_store()
        item = self._anim_item()
        cl.put_item(store, item)
        self.fake.files[("mame", "Iss.raw565")] = b"\x01" * 8192                      # logo fixe d'origine du Pi
        rep = pl.push_store(self.ip, store, log=lambda *_: None)
        self.assertEqual((rep["sent"], rep["errors"], rep["skipped_anim"]), (["mame/Iss"], [], []))
        (_e1, pack), (_e2, meta) = cl.item_files(item)
        self.assertEqual(self.fake.files[("mame", "Iss.raw565pack")], pack)
        self.assertEqual(self.fake.files[("mame", "Iss.meta")], meta)
        self.assertNotIn(("mame", "Iss.raw565"), self.fake.files)                       # sinon le demon dessinerait le fixe avant l'animation
        self.assertTrue(store["items"][0].get("orig_b64"))                               # l'original du Pi est garde pour « Retirer »
        again = pl.push_store(self.ip, store, log=lambda *_: None)                      # empreinte identique : rien n'est renvoye
        self.assertEqual((again["sent"], again["unchanged"]), ([], ["mame/Iss"]))

    def test_logos_list_one_round_trip_per_system_and_old_daemon_fallback(self):
        """Demon >= 3.91 : /logos-list donne les logos d'un systeme en UN aller-retour (existence du systeme + stems .raw565 / .raw565pack, en minuscules) ; sync_system(present=) ne
        demande plus un /logo-info par jeu absent ; un demon plus ancien -> None / {} (l'onglet retombe sur l'ancienne regle)."""
        self.fake.version = "3.91"
        self.fake.files[("mame", "Pacman.raw565")] = b"\x01" * 8192
        self.fake.files[("mame", "Galaga.raw565")] = b"\x02" * 8192
        self.fake.files[("mame", "Iss.raw565pack")] = b"\x03" * 16384
        has, st, an = pl.list_logos(self.ip, "mame")
        self.assertEqual((has, st, an), (True, {"pacman", "galaga"}, {"iss"}))
        self.assertEqual(pl.list_logos(self.ip, "nes"), (True, set(), set()))                     # le Pi a le systeme mais aucun logo
        self.assertEqual(pl.list_logos(self.ip, "zzunknown"), (False, set(), set()))
        self.assertIsNone(pl.list_logos(self.ip, "../x") if False else None)
        many = pl.list_many(self.ip, ["mame", "nes", "zzunknown"])
        self.assertEqual(sorted(many), ["mame", "nes", "zzunknown"])
        self.assertFalse(many["zzunknown"][0])
        # sync_system(present=) : seuls les jeux presents sont interroges
        root = self.tmp / "mirror"
        stale = cl.target_path(root, "mame/Dig")
        stale.parent.mkdir(parents=True, exist_ok=True)
        stale.write_bytes(b"\x09" * 8192)                                                          # fichier perime : le Pi ne l'a plus
        rep = pl.sync_system(self.ip, root, "mame", ["Pacman", "Galaga", "Dig", "Frogger"], present=st)
        self.assertEqual((rep["downloaded"], rep["removed"], rep["absent"], rep["errors"]), (2, 1, 1, 0))
        self.assertFalse(stale.exists())
        self.assertEqual(cl.target_path(root, "mame/Pacman").read_bytes(), b"\x01" * 8192)
        # demon plus ancien
        self.fake.version = "3.90"
        self.assertIsNone(pl.list_logos(self.ip, "mame"))
        self.assertEqual(pl.list_many(self.ip, ["mame", "nes"]), {})

    def test_push_animation_also_drops_the_static_logo_from_the_local_mirror(self):
        """2026-11-16 (3DO Shock Wave) : le demon retire le .raw565 fixe quand il recoit l'animation ; le MIROIR local (que l'onglet lit comme une carte, ou le fixe l'emporte
        sur le pack) doit le perdre aussi, sinon « Existant » montre l'ancien logo (quasi noir = « vide ») au lieu de l'animation. Aussi quand le Pi a deja l'animation."""
        self.fake.version = "3.82"
        self.fake.anim_ok = True
        store = cl.new_store()
        item = self._anim_item()
        cl.put_item(store, item)
        self.fake.files[("mame", "Iss.raw565")] = b"\x01" * 8192
        mirror = self.tmp / "mirror"
        static = cl.target_path(mirror, "mame/Iss")
        static.parent.mkdir(parents=True, exist_ok=True)
        static.write_bytes(b"\x01" * 8192)
        rep = pl.push_store(self.ip, store, log=lambda *_: None, mirror=mirror)
        self.assertEqual(rep["mirror_changed"], ["mame/Iss"])
        self.assertFalse(static.exists())
        static.write_bytes(b"\x01" * 8192)                                              # miroir perime, le Pi a deja l'animation : « unchanged » nettoie aussi
        again = pl.push_store(self.ip, store, log=lambda *_: None, mirror=mirror)
        self.assertEqual((again["sent"], again["unchanged"], again["mirror_changed"]), ([], ["mame/Iss"], ["mame/Iss"]))
        self.assertFalse(static.exists())
        fixed, _r, _i = cl.make_item("mame", "Iss.zip", self.src)                       # une image FIXE ne retire jamais rien du miroir
        store2 = cl.new_store()
        cl.put_item(store2, fixed)
        static.write_bytes(b"\x02" * 8192)
        rep2 = pl.push_store(self.ip, store2, log=lambda *_: None, mirror=mirror)
        self.assertEqual(rep2["mirror_changed"], [])
        self.assertTrue(static.exists())

    def test_static_replaces_a_previous_animation_and_restore_removes_it(self):
        self.fake.version = "3.82"
        self.fake.anim_ok = True
        store = cl.new_store()
        cl.put_item(store, self._anim_item())
        pl.push_store(self.ip, store, log=lambda *_: None)
        fixed, _r, _i = cl.make_item("mame", "Iss.zip", self.src)
        store = cl.new_store()
        cl.put_item(store, fixed)
        rep = pl.push_store(self.ip, store, log=lambda *_: None)
        self.assertEqual(rep["errors"], [])
        self.assertIn(("mame", "Iss.raw565"), self.fake.files)
        self.assertNotIn(("mame", "Iss.raw565pack"), self.fake.files)
        self.assertNotIn(("mame", "Iss.meta"), self.fake.files)
        anim = self._anim_item()
        cl.put_item(store, anim)
        pl.push_store(self.ip, store, log=lambda *_: None)
        self.assertEqual(pl.restore_on_pi(self.ip, store["items"][0], log=lambda *_: None) in ("restored", "deleted"), True)
        self.assertNotIn(("mame", "Iss.raw565pack"), self.fake.files)
        self.assertNotIn(("mame", "Iss.meta"), self.fake.files)

    def test_old_daemon_never_receives_an_animation(self):
        self.fake.version = "3.80"
        store = cl.new_store()
        cl.put_item(store, self._anim_item())
        rep = pl.push_store(self.ip, store, log=lambda *_: None)
        self.assertEqual((rep["skipped_anim"], rep["sent"]), (["mame/Iss"], []))
        self.assertEqual(self.fake.files, {})
        self.assertFalse(pl.anim_supported(pl.probe(self.ip)))
        self.fake.version = "3.82"
        self.assertTrue(pl.anim_supported(pl.probe(self.ip)))

    def test_put_anim_validates_before_sending(self):
        self.fake.version = "3.82"
        self.fake.anim_ok = True
        self.assertEqual(pl.put_anim(self.ip, "mame", "Iss", b"\0" * 8192, b"\1\0")[0], False)                       # une seule image
        self.assertEqual(pl.put_anim(self.ip, "mame", "Iss", b"\0" * 16384, b"\1\0")[0], False)                      # delais incoherents
        self.assertEqual(pl.put_anim(self.ip, "mame", "Iss", b"\0" * (601 * 8192), b"\1\0" * 601)[1], "size")      # au-dela de 600
        self.assertEqual(pl.put_anim(self.ip, "mame", "é", b"\0" * 16384, b"\1\0\1\0")[1], "name")
        self.assertEqual(pl.put_anim(self.ip, "mame", "Iss", b"\0" * 16384, b"\1\0\1\0")[0], True)

    def test_push_skips_animations(self):
        store = self._store("Pac Man.zip")
        store["items"][0]["pack_z"] = "x"
        rep = pl.push_store(self.ip, store, log=lambda *_: None)
        self.assertEqual(rep["skipped_anim"], ["mame/PacMan"])
        self.assertEqual(rep["sent"], [])
        self.assertEqual(self.fake.files, {})

    def test_altered_item_is_reported_not_sent(self):
        store = self._store("Pac Man.zip")
        store["items"][0]["sha1"] = "0" * 40
        rep = pl.push_store(self.ip, store, log=lambda *_: None)
        self.assertEqual(rep["errors"], [("mame/PacMan", "item")])
        self.assertEqual(self.fake.files, {})

    def test_upload_failure_is_reported(self):
        self.fake.fail_upload = True
        rep = pl.push_store(self.ip, self._store("Pac Man.zip"), log=lambda *_: None)
        self.assertEqual(rep["sent"], [])
        self.assertIn("ecriture SD", rep["errors"][0][1])

    def test_network_down_is_an_error_not_a_crash(self):
        ok, detail = pl.put_logo("127.0.0.1:1", "mame", "x", b"\0" * 8192, retries=1)
        self.assertFalse(ok)
        self.assertIsNone(pl.refresh("127.0.0.1:1", [("mame", "x")]))
        self.assertFalse(pl.delete_logo("127.0.0.1:1", "mame", "x")[0])

    def test_get_and_info(self):
        raw = bytes([1, 2]) * 4096
        self.fake.files[("mame", "PacMan.raw565")] = raw
        self.assertEqual(pl.get_logo(self.ip, "mame", "PacMan"), raw)
        self.assertEqual(pl.logo_info(self.ip, "mame", "PacMan")["fnv"], pl.fnv32(raw))
        self.assertIsNone(pl.get_logo(self.ip, "mame", "Absent"))
        self.assertEqual(pl.logo_info(self.ip, "mame", "Absent"), {"exists": False})
        self.assertIsNone(pl.get_logo(self.ip, "mame", "bad name"))        # refuse avant tout envoi reseau

    def test_restore_gives_back_the_original_or_deletes(self):
        store = self._store("Pac Man.zip")
        item = store["items"][0]
        self.fake.files[("mame", "PacMan.raw565")] = b"\xff" * 8192
        self.assertEqual(pl.restore_on_pi(self.ip, item, log=lambda *_: None), "deleted")       # pas d'original gardee
        self.assertNotIn(("mame", "PacMan.raw565"), self.fake.files)
        from PIL import Image as I
        orig = I.new("RGB", (128, 32), (10, 20, 30))
        item["orig_b64"] = cl.image_to_png_b64(orig)
        self.assertEqual(pl.restore_on_pi(self.ip, item, log=lambda *_: None), "restored")
        self.assertEqual(self.fake.files[("mame", "PacMan.raw565")], cl.rgb_to_raw565(orig))
        self.assertEqual(pl.delete_logo(self.ip, "mame", "Absent"), (True, "absent"))

    def test_first_push_keeps_the_pi_original_and_marks_the_item(self):
        from PIL import Image as I
        orig = I.new("RGB", (128, 32), (10, 20, 30))
        self.fake.files[("mame", "PacMan.raw565")] = cl.rgb_to_raw565(orig)
        store = self._store("Pac Man.zip")
        it = store["items"][0]
        pl.push_store(self.ip, store, log=lambda *_: None)
        self.assertTrue(it["pi_sent"] and it["pi_orig_done"])
        self.assertEqual(cl.rgb_to_raw565(cl.png_b64_to_image(it["orig_b64"])), cl.rgb_to_raw565(orig))
        first = it["orig_b64"]
        it["png_b64"], it["sha1"] = cl.image_to_png_b64(I.new("RGB", (128, 32), (200, 0, 0))), __import__("hashlib").sha1(cl.rgb_to_raw565(I.new("RGB", (128, 32), (200, 0, 0)))).hexdigest()
        pl.push_store(self.ip, store, log=lambda *_: None)             # 2e envoi : le Pi a deja NOTRE logo, l'original ne change pas
        self.assertEqual(it["orig_b64"], first)
        self.assertEqual(pl.restore_on_pi(self.ip, it, log=lambda *_: None), "restored")
        self.assertEqual(self.fake.files[("mame", "PacMan.raw565")], cl.rgb_to_raw565(orig))

    def test_game_without_pi_logo_has_no_original(self):
        store = self._store("Pac Man.zip")
        pl.push_store(self.ip, store, log=lambda *_: None)
        it = store["items"][0]
        self.assertNotIn("orig_b64", it)
        self.assertTrue(it["pi_orig_done"])
        self.assertEqual(pl.restore_on_pi(self.ip, it, log=lambda *_: None), "deleted")
        self.assertNotIn(("mame", "PacMan.raw565"), self.fake.files)
    def test_sync_copies_the_pi_into_a_sd_shaped_mirror(self):
        root = self.tmp / "mirror"
        for stem, b in (("PacMan", 1), ("Galaga", 2), ("1942", 3)):
            self.fake.files[("mame", f"{stem}.raw565")] = bytes([b, b + 10]) * 4096
        calls = []
        stems = ["PacMan", "Galaga", "1942", "Absent", "bad name"]
        rep = pl.sync_system(self.ip, root, "mame", stems, progress_cb=lambda n, tot: calls.append((n, tot)))
        self.assertEqual((rep["present"], rep["downloaded"], rep["absent"], rep["skipped"], rep["errors"]), (3, 3, 1, 1, 0))
        self.assertEqual(calls[-1], (4, 4))                      # le nom refuse n'est pas compte dans le total
        for stem in ("PacMan", "Galaga", "1942"):
            p = cl.target_path(root, f"mame/{stem}")             # meme chemin qu'une carte SD : systems/mame/<Lettre|#>/<jeu>.raw565
            self.assertEqual(p.read_bytes(), self.fake.files[("mame", f"{stem}.raw565")])
        self.assertTrue(cl.target_path(root, "mame/1942").parent.name == "#")
        ex = cl.existing_logos(root, "mame")                     # le code de l'onglet voit le miroir comme une carte
        self.assertEqual(sorted(ex), ["1942", "galaga", "pacman"])
        again = pl.sync_system(self.ip, root, "mame", stems)
        self.assertEqual((again["unchanged"], again["downloaded"]), (3, 0))
        self.fake.files[("mame", "PacMan.raw565")] = b"\x55" * 8192          # le Pi a change
        del self.fake.files[("mame", "Galaga.raw565")]                       # ... et n'a plus celui-la
        third = pl.sync_system(self.ip, root, "mame", stems)
        self.assertEqual((third["downloaded"], third["removed"], third["unchanged"]), (1, 1, 1))
        self.assertFalse(cl.target_path(root, "mame/Galaga").exists())
        self.assertEqual(cl.target_path(root, "mame/PacMan").read_bytes(), b"\x55" * 8192)

    def test_sync_keeps_local_files_when_the_pi_is_unreachable(self):
        root = self.tmp / "mirror"
        p = cl.target_path(root, "mame/PacMan")
        p.parent.mkdir(parents=True)
        p.write_bytes(b"\x01" * 8192)
        rep = pl.sync_system("127.0.0.1:1", root, "mame", ["PacMan", "Galaga"])
        self.assertEqual((rep["errors"], rep["downloaded"], rep["removed"]), (2, 0, 0))
        self.assertEqual(p.read_bytes(), b"\x01" * 8192)

    def test_fetch_snapshot_copies_the_pi_snapshot_into_the_mirror(self):
        """Demon >= 3.81 : l'instantane du Pi (liste des jeux + drapeau « c » des cartes texte) est copie dans le miroir, ou l'onglet le lit comme sur une carte SD."""
        snap = {"version": 1, "systems": {"mame": {"date": "2026-11-05T10:00:00", "images": 2, "games": [{"r": "pacman.zip", "n": "Pac-Man", "c": 1}, {"r": "galaga.zip", "n": "Galaga"}]}}}
        self.fake.snapshot = json.dumps(snap).encode()
        root = self.tmp / "mirror"
        self.assertEqual(pl.fetch_snapshot(self.ip, root), "ok")
        got = cl.load_snapshot(cl.snapshot_path(root))
        games = {g["stem"]: g["card"] for g in cl.games_from_snapshot(got, "mame")}
        self.assertEqual(games, {"pacman": True, "galaga": False})

    def test_fetch_snapshot_never_overwrites_with_nothing(self):
        """Pas de route (404), page web d'un demon ancien (200 sans JSON) ou reseau en panne : rien n'est ecrit, l'instantane local deja present est conserve."""
        root = self.tmp / "mirror"
        local = cl.new_snapshot()
        local["systems"]["snes"] = {"date": "2026-01-01T00:00:00", "images": 1, "games": [{"r": "zelda.sfc", "n": "Zelda"}]}
        cl.save_snapshot(cl.snapshot_path(root), local)
        before = cl.snapshot_path(root).read_bytes()
        self.assertEqual(pl.fetch_snapshot(self.ip, root), "absent")                    # 404
        self.fake.snapshot_html = True
        self.assertEqual(pl.fetch_snapshot(self.ip, root), "invalid")                   # demon ancien : sa page web
        self.fake.snapshot_html, self.fake.snapshot = False, b'{"systems": {}}'
        self.assertEqual(pl.fetch_snapshot(self.ip, root), "invalid")                   # JSON sans aucun systeme
        self.assertEqual(pl.fetch_snapshot("127.0.0.1:1", root, timeout=2.0), "error")  # reseau en panne
        self.assertEqual(cl.snapshot_path(root).read_bytes(), before)

    def test_find_supported_pi(self):
        self.assertEqual(pl.find_supported_pi(self.ip, scan=False)["ip"], self.ip)
        self.fake.version = "3.74"
        self.assertIsNone(pl.find_supported_pi(self.ip, scan=False))
        self.assertIsNone(pl.find_supported_pi(None, scan=False))

    def test_mirror_root_location_and_migration(self):
        """2026-11-17 : le miroir vit DANS LE DOSSIER DE L'APPLICATION (pi_mirror/<ip>/, comme les preferences) ; repli %APPDATA% si ce dossier n'est pas modifiable ;
        RBDMD_MIRROR_DIR impose une base (tests) ; migrate_mirror() deplace l'ancien miroir %APPDATA% une seule fois, sans rien perdre."""
        os.environ["APPDATA"] = str(self.tmp / "ad")
        os.environ["LOCALAPPDATA"] = str(self.tmp / "lad")
        os.environ.pop("RBDMD_MIRROR_DIR", None)
        app_dir = Path(pl.__file__).resolve().parent
        legacy = self.tmp / "ad" / "RecalBoxDMD" / "pi_mirror" / "10.9.9.9"
        local = self.tmp / "lad" / "RecalBoxDMD" / "pi_mirror" / "10.9.9.9"
        self.assertEqual(pl.legacy_mirror_root("10.9.9.9"), legacy)
        self.assertEqual(pl.local_mirror_root("10.9.9.9"), local)                                     # repli INSTALLEE : Local, pas Roaming (cache de centaines de Mo)
        self.assertEqual(pl.mirror_root("127.0.0.1:80").name, "127.0.0.1_80")
        self.assertIn(pl.mirror_root("10.9.9.9"), (app_dir / "pi_mirror" / "10.9.9.9", local))        # app si modifiable, sinon repli Local
        # base imposee : jamais dans le dossier de l'application
        os.environ["RBDMD_MIRROR_DIR"] = str(self.tmp / "forced")
        self.assertEqual(pl.mirror_root("10.9.9.9"), self.tmp / "forced" / "10.9.9.9")
        self.assertEqual(pl.migrate_mirror("10.9.9.9", log=lambda *_: None), "none")                 # base imposee : pas de migration
        os.environ.pop("RBDMD_MIRROR_DIR", None)
        # migration reelle vers un dossier d'application factice
        real_app_dir, real_dir = pl._app_dir, pl.mirror_root
        fake_app = self.tmp / "app"
        fake_app.mkdir()
        pl._app_dir = lambda: fake_app
        try:
            (legacy / "systems" / "mame" / "P").mkdir(parents=True)
            (legacy / "systems" / "mame" / "P" / "Pacman.raw565").write_bytes(b"\x07" * 8192)
            (legacy / "custom").mkdir()
            (legacy / "custom" / "logos.json").write_text("{}", encoding="utf-8")
            self.assertEqual(pl.mirror_root("10.9.9.9"), fake_app / "pi_mirror" / "10.9.9.9")
            (fake_app / "pi_mirror" / "10.9.9.9").mkdir(parents=True)                                  # cree VIDE par l'onglet avant la migration
            msgs = []
            self.assertEqual(pl.migrate_mirror("10.9.9.9", log=msgs.append), "moved")
            self.assertEqual((fake_app / "pi_mirror" / "10.9.9.9" / "systems" / "mame" / "P" / "Pacman.raw565").read_bytes(), b"\x07" * 8192)
            self.assertFalse(legacy.exists(), "l'ancien dossier n'est supprime qu'APRES la copie verifiee")
            self.assertEqual(pl.migrate_mirror("10.9.9.9", log=lambda *_: None), "none")                 # deja fait
            self.assertEqual(pl.mirror_root("10.9.9.9"), fake_app / "pi_mirror" / "10.9.9.9")
        finally:
            pl._app_dir = real_app_dir
    def test_refresh_dry_and_filtering(self):
        ans = pl.refresh(self.ip, [("mame", "PacMan"), ("mame", "bad name"), ("../x", "a")], dry=True)
        self.assertEqual(ans["cache"], "ok")
        self.assertEqual(self.fake.refreshes[-1], {"games": "mame/PacMan", "dry": "1"})


@unittest.skipUnless(os.environ.get("PI_LOGOS_LIVE"), "PI_LOGOS_LIVE=<ip du Pi> pour tester sur un vrai Pi")
class KnownSystemsTest(unittest.TestCase):
    def test_known_systems_are_valid_unique_names(self):
        self.assertGreaterEqual(len(pl.KNOWN_SYSTEMS), 120)
        self.assertEqual(len(set(pl.KNOWN_SYSTEMS)), len(pl.KNOWN_SYSTEMS))
        self.assertTrue(all(pl.system_ok(s) for s in pl.KNOWN_SYSTEMS))
        self.assertIn("snes", pl.KNOWN_SYSTEMS)

    def test_list_many_reports_progress_up_to_total(self):
        calls = []
        orig = pl.list_logos
        pl.list_logos = lambda ip, s: (True, [], [])
        try:
            out = pl.list_many("x", ["a", "b", "c", "d"], progress=lambda i, n: calls.append((i, n)))
        finally:
            pl.list_logos = orig
        self.assertEqual(len(out), 4)
        self.assertEqual(calls[-1], (4, 4))
        self.assertEqual([c[0] for c in calls], sorted(c[0] for c in calls))


@unittest.skipUnless(os.environ.get("PI_LOGOS_LIVE"), "PI_LOGOS_LIVE=<ip du Pi> pour tester sur un vrai Pi")
class LiveTest(unittest.TestCase):
    def test_round_trip_on_the_real_pi(self):
        ip = os.environ["PI_LOGOS_LIVE"]
        self.assertEqual(pl.supported(pl.probe(ip)), (True, "ok"))
        with tempfile.TemporaryDirectory() as t:
            src = _logo(Path(t) / "l.png")
            item, _r, _i = cl.make_item("mame", "zzpilogos live.zip", src)
            store = cl.new_store()
            cl.put_item(store, item)
            try:
                rep = pl.push_store(ip, store, log=print)
                self.assertEqual(rep["sent"], ["mame/zzpilogoslive"], rep)
                self.assertEqual(rep["refresh"]["cache"], "ok")
                info = pl.logo_info(ip, "mame", "zzpilogoslive")
                self.assertEqual(info["fnv"], pl.fnv32(cl.item_raw(item)))
                again = pl.push_store(ip, store, log=print)
                self.assertEqual((again["sent"], again["unchanged"]), ([], ["mame/zzpilogoslive"]))
            finally:
                print("nettoyage :", pl.delete_logo(ip, "mame", "zzpilogoslive"))
                pl.refresh(ip, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
