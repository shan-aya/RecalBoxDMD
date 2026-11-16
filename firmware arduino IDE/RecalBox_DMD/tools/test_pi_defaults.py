# Test de l'envoi Wi-Fi vers systems/_defaults d'un Raspberry Pi (toolkit v95) contre un FAUX demon local (aucun reseau, aucun Pi). Lancer : python -I test_pi_defaults.py
import sys, os, json, threading, tempfile, shutil, urllib.parse, re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import RecalBoxDMD_tool as T
STORE = {}
class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def _q(self):
        u = urllib.parse.urlparse(self.path); return u.path, {k: v[0] for k, v in urllib.parse.parse_qs(u.query).items()}
    def _send(self, body, ct="application/json", st=200):
        b = body if isinstance(body, bytes) else body.encode()
        self.send_response(st); self.send_header("Content-Type", ct); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        p, q = self._q()
        if p == "/load": return self._send(json.dumps({"brightness": "1", "fw_version": "3.88", "platform": "rpi"}))
        if p == "/defaults-list":
            d = q.get("dir", "."); pre = "" if d == "." else d + "/"
            dirs, files = set(), []
            for k, v in STORE.items():
                if k.startswith(pre):
                    rest = k[len(pre):]
                    if "/" in rest: dirs.add(rest.split("/")[0])
                    else: files.append({"n": rest, "s": len(v)})
            return self._send(json.dumps({"dirs": sorted(dirs), "files": files}))
        if p == "/defaults-file":
            k = (q["dir"] + "/" if q["dir"] != "." else "") + q["name"]
            return self._send(STORE[k], "application/octet-stream") if k in STORE else self._send("ERR", "text/plain", 404)
        self._send("no", "text/plain", 404)
    def do_POST(self):
        p, q = self._q(); n = int(self.headers.get("Content-Length", 0)); body = self.rfile.read(n)
        if p == "/upload":
            m = re.search(rb'filename="([^"]+)"\r\n.*?\r\n\r\n(.*)\r\n--', body, re.S)
            name, data = m.group(1).decode(), m.group(2)
            k = (q["dir"] + "/" if q["dir"] != "." else "") + name
            STORE[k] = data
            return self._send(json.dumps({"ok": 1, "files": [{"name": name, "ok": True}]}))
        if p == "/defaults-delete":
            k = (q["dir"] + "/" if q["dir"] != "." else "") + q["name"]
            return self._send('{"deleted":true}') if STORE.pop(k, None) is not None else self._send("ERR", "text/plain", 404)
        if p == "/reels-refresh": return self._send("OK", "text/plain")
        self._send("no", "text/plain", 404)
srv = ThreadingHTTPServer(("127.0.0.1", 0), H); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
ip = f"127.0.0.1:{port}"
tmp = Path(tempfile.mkdtemp())
th = tmp / "src" / "mytheme"; (th / "r_us").mkdir(parents=True); (th / "_pending").mkdir()
for n in ("snes.raw565", "nes.raw565"): (th / n).write_bytes(b"\x01" * 8192)
(th / "r_us" / "snes.raw565").write_bytes(b"\x02" * 8192); (th / "r_us" / "_index.bin").write_bytes(b"abcd")
(th / "_index.bin").write_bytes(b"idxx"); (th / "_source.json").write_text('{"pipeline": 5}'); (th / "_package.json").write_text('{"rev": "x"}')
(th / "notes.exe").write_bytes(b"no"); (th / "_pending" / "z.json").write_text("{}")
probe = T._dmd_probe(ip, 3); print("probe", probe)
print("supported", T.pi_defaults_supported(probe))
order = [f"{r}/{p.name}" for r, p in T.defaults_tree_files(th)]; print("order", order)
assert order[-2:] == ["./_package.json", "./_source.json"] or set(order[-2:]) == {"./_package.json", "./_source.json"}, order
assert "./notes.exe" not in order and not any("_pending" in o for o in order)
res = T.send_defaults_tree_to_pi(ip, th, "_themes/mytheme", probe=probe); print("send", res)
print(sorted(STORE))
assert res["state"] == "ok" and res["sent"] == 7
assert "_themes/mytheme/r_us/snes.raw565" in STORE and "_themes/mytheme/_source.json" in STORE
assert T.pi_defaults_delete(ip, "_themes/mytheme", "_source.json") and "_themes/mytheme/_source.json" not in STORE
assert not T.pi_defaults_delete(ip, "_themes/mytheme", "_source.json")
T.pi_defaults_send_file(ip, "_themes/mytheme", th / "_source.json")
sh = tmp / "shadow"; n = T.pi_theme_shadow(ip, sh); print("shadow n", n)
tt = sh / "systems" / "_defaults" / "_themes" / "mytheme"; print(sorted(x.name for x in tt.iterdir()))
assert n == 1 and (tt / "_pi.raw565").exists() and (tt / "_source.json").read_text() == '{"pipeline": 5}'
# theme_logos sees the shadow like an SD card
import theme_logos as tl
print("has_logos", tl._has_converted_logos(str(sh / "systems" / "_defaults" / "_themes"), "mytheme"), tl._read_source_json(str(sh / "systems" / "_defaults" / "_themes"), "mytheme"))
# non Pi / absent
print("unsupported probe:", T.pi_defaults_supported({"ip": ip, "is_pi": False}), T.pi_defaults_supported(None))
print("ALL OK")

