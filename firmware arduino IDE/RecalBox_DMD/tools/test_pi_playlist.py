"""Tests de pi_playlist.py (onglet Playlist par Wi-Fi) contre un faux demon HTTP local : python test_pi_playlist.py"""
import json
import os
import sys
import tempfile
import threading
import unittest
import urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import pi_playlist as pp  # noqa: E402

STATE = {}


class FakePi(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _send(self, code, body, ctype="application/json"):
        data = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        q = urllib.parse.parse_qs(u.query)
        if u.path == "/lsgifdirs":
            self._send(200, json.dumps(sorted(STATE["gifs"])))
        elif u.path == "/gg-ls":
            d = q["path"][0].split("/")[-1]
            self._send(200, json.dumps({"exists": True, "items": [[n, 0, 10] for n in STATE["gifs"].get(d, [])] + [["sub", 1, 0]]}))
        elif u.path == "/lsplaylists":
            self._send(200, json.dumps(sorted(n + ".txt" for n in STATE["pl"])))
        elif u.path == "/playlist-get":
            n = q["name"][0]
            self._send(200 if n in STATE["pl"] else 404, STATE["pl"].get(n, "ERR"), "text/plain")
        else:
            self._send(404, "ERR")

    def do_POST(self):
        u = urllib.parse.urlparse(self.path)
        q = urllib.parse.parse_qs(u.query)
        body = self.rfile.read(int(self.headers.get("Content-Length", 0))).decode("utf-8")
        if u.path == "/playlist-write":
            full = q.get("full", [""])[0]
            STATE["pl"][q["name"][0]] = (("# FULL:" + full + "\n") if full else "") + body
            self._send(200, "OK: %d entree(s)" % len([l for l in body.splitlines() if l.strip()]), "text/plain")
        elif u.path == "/delete-files":
            form = urllib.parse.parse_qs(body)
            names = form["files"][0].split("\n") if form.get("sep") == ["nl"] else form["files"][0].split(",")
            d = form["dir"][0]
            STATE["gifs"][d] = [n for n in STATE["gifs"][d] if n not in names]
            self._send(200, "OK: %d supprime(s)" % len(names), "text/plain")
        elif u.path == "/delete-playlist":
            n = urllib.parse.parse_qs(body)["name"][0][:-4]
            STATE["pl"].pop(n, None)
            self._send(200, "OK: 1 fichiers supprimes pour " + n, "text/plain")
        else:
            self._send(404, "ERR")


class PiPlaylistTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        os.environ["RBDMD_MIRROR_DIR"] = str(Path(self._tmp.name) / "mir")
        STATE["gifs"] = {"Arcade": ["a1.gif", "a,2.gif"], "Logo": ["l1.gif"]}
        STATE["pl"] = {"ALL": "# FULL:Arcade,Logo\n/gifs/Arcade/a1.gif\n"}
        self.srv = HTTPServer(("127.0.0.1", 0), FakePi)
        self.ip = "127.0.0.1:%d" % self.srv.server_address[1]
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()

    def tearDown(self):
        self.srv.shutdown()
        self.srv.server_close()
        os.environ.pop("RBDMD_MIRROR_DIR", None)
        self._tmp.cleanup()

    def test_pull_builds_the_skeleton_with_empty_gifs_and_real_playlists(self):
        st = pp.pull(self.ip)
        self.assertEqual(st, {"dirs": 2, "gifs": 3, "playlists": 1})
        root = pp.skeleton_root(self.ip)
        self.assertTrue(pp.is_skeleton(root))
        self.assertEqual(sorted(p.name for p in (root / "gifs" / "Arcade").iterdir()), ["a,2.gif", "a1.gif"])
        self.assertEqual((root / "gifs" / "Arcade" / "a1.gif").stat().st_size, 0)       # noms seulement
        self.assertIn("# FULL:Arcade,Logo", (root / "playlists" / "ALL.txt").read_text(encoding="utf-8"))

    def test_pull_follows_the_pi(self):
        pp.pull(self.ip)
        STATE["gifs"].pop("Logo")
        STATE["gifs"]["Arcade"].remove("a1.gif")
        pp.pull(self.ip)
        root = pp.skeleton_root(self.ip)
        self.assertFalse((root / "gifs" / "Logo").exists())
        self.assertFalse((root / "gifs" / "Arcade" / "a1.gif").exists())

    def test_push_playlist_sends_full_marker_and_entries(self):
        pp.pull(self.ip)
        root = pp.skeleton_root(self.ip)
        (root / "playlists" / "mine.txt").write_text("# FULL:Arcade\n/gifs/Arcade/a1.gif\n/gifs/Arcade/a,2.gif\n", encoding="utf-8")
        ok, msg = pp.push_playlist(self.ip, root, "mine")
        self.assertTrue(ok, msg)
        self.assertEqual(STATE["pl"]["mine"], "# FULL:Arcade\n/gifs/Arcade/a1.gif\n/gifs/Arcade/a,2.gif\n")

    def test_delete_files_sends_one_name_per_line_so_commas_survive(self):
        ok, _msg = pp.delete_files(self.ip, "Arcade", ["a,2.gif"])
        self.assertTrue(ok)
        self.assertEqual(STATE["gifs"]["Arcade"], ["a1.gif"])

    def test_delete_playlist(self):
        ok, _msg = pp.delete_playlist(self.ip, "ALL")
        self.assertTrue(ok)
        self.assertNotIn("ALL", STATE["pl"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
