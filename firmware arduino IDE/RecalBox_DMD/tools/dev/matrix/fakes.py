# -*- coding: utf-8 -*-
"""Faux appareils HTTP pour la campagne de tests (dev/matrix/CAMPAIGN) : un serveur par PROFIL de firmware, qui repond comme le vrai (cles de /load, routes presentes ou 404).
Les profils reproduisent ce qui a ete MESURE sur le banc et lu dans les sources : ESP32 stable 4.27 / alpha 4.35, Pi stable 3.87 / alpha 3.98, anciens firmwares sans canal.
Usage : with FakeFleet() as fleet: fleet.addr("esp_stable") -> "127.0.0.1:PORT" (utilisable comme `ip` par _dmd_probe)."""
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

# cles communes de /load (extrait fidele du banc) ; les capacites se distinguent par la PRESENCE de cles
BASE = {"brightness": "50", "info": "1", "rb_age": "300", "scripts_bundle": "10", "recalbox_ip": "10.9.0.1,10.9.0.2", "recalbox_active": "10.9.0.1"}

PROFILES = {
    # nom : (plateforme, version, canal annonce (None = absent), capacites {cle /load: valeur}, routes presentes)
    "esp_stable":   {"platform": "esp32", "fw_version": "4.27", "fw_channel": "stable", "caps": {}, "routes": {"/load", "/upload", "/lsgifdirs", "/lsplaylists", "/delete-folders", "/ota/start"}},
    "esp_alpha":    {"platform": "esp32", "fw_version": "4.35", "fw_channel": "alpha", "caps": {"feat_game_gifs": "1", "game_gif_count": "3", "feat_demo_gifs": "0"},
                     "routes": {"/load", "/upload", "/lsgifdirs", "/lsplaylists", "/delete-folders", "/ota/start", "/game-gifs-exclude"}},
    "esp_legacy":   {"platform": "esp32", "fw_version": "4.20", "fw_channel": None, "caps": {}, "routes": {"/load", "/upload", "/lsgifdirs", "/lsplaylists", "/ota/start"}},        # avant les canaux (4.28)
    "esp_old":      {"platform": None, "fw_version": "2.43", "fw_channel": None, "caps": {}, "routes": {"/load", "/upload"}, "boot_reason": "POWERON"},                            # avant l'OTA (2.44)
    "pi_stable":    {"platform": "rpi", "fw_version": "3.87", "fw_channel": "stable", "caps": {}, "routes": {"/load", "/upload", "/lsgifdirs", "/lsplaylists", "/delete-folders", "/delete-playlist", "/add-to-playlists-batch", "/logo", "/logo-info", "/games-snapshot", "/ota/start"}},
    "pi_alpha":     {"platform": "rpi", "fw_version": "3.98", "fw_channel": "alpha", "caps": {"feat_game_gifs": "1", "game_gif_count": "3", "playlist_last": ""},
                     "routes": {"/load", "/upload", "/lsgifdirs", "/lsplaylists", "/delete-folders", "/delete-playlist", "/add-to-playlists-batch", "/logo", "/logo-info", "/games-snapshot", "/playlist-get", "/playlist-write", "/delete-files", "/logos-list", "/gg-ls", "/ota/start"}},
    "pi_legacy":    {"platform": "rpi", "fw_version": "3.82", "fw_channel": None, "caps": {}, "routes": {"/load", "/upload", "/lsgifdirs", "/lsplaylists", "/delete-folders", "/logo", "/games-snapshot", "/ota/start"}},           # avant les canaux (3.93)
    "pi_old":       {"platform": None, "fw_version": "3.71", "fw_channel": None, "caps": {}, "routes": {"/load", "/upload", "/ota/start"}, "boot_reason": "raspberry-pi"},                        # avant « platform » (3.72)
}


def load_json(name, **over):
    p = PROFILES[name]
    d = dict(BASE)
    d["fw_version"] = p["fw_version"]
    if p.get("platform"):
        d["platform"] = p["platform"]
    d["boot_reason"] = p.get("boot_reason", "raspberry-pi" if p.get("platform") == "rpi" else "POWERON (alimentation/reset externe) (code=1)")
    if p["fw_channel"]:
        d["fw_channel"] = p["fw_channel"]
    d.update(p["caps"])
    d.update(over)
    return d


class _H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _send(self, code, body, ctype="text/plain"):
        b = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype + "; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def _handle(self):
        path = self.path.split("?")[0]
        srv = self.server
        srv.hits.append((self.command, self.path))
        mode = srv.mode
        if mode == "mute":                       # n'envoie jamais de reponse (appareil gele)
            import time
            time.sleep(srv.mute_s)
            return
        if path == "/load":
            if mode == "garbage":
                return self._send(200, "<html>pas du JSON</html>", "text/html")
            if mode == "http500":
                return self._send(500, "ERR")
            if mode == "no_brightness":          # un autre serveur web (Recalbox, Freebox) : pas de « brightness »
                return self._send(200, json.dumps({"hello": "world"}), "application/json")
            return self._send(200, json.dumps(srv.load), "application/json")
        if path not in srv.routes:
            return self._send(404, "not found")
        q = self.path.split("?", 1)[1] if "?" in self.path else ""
        if path == "/playlist-get":
            if q in ("name=", "") or "name=&" in q:
                return self._send(400, "ERR: nom invalide")      # route presente : parametre invalide
            return self._send(200, "/gifs/x/a.gif\n")
        if path == "/ota/start":
            srv.ota_started = True
            return self._send(200, "OK")
        if path == "/lsgifdirs":
            return self._send(200, json.dumps(["x"]), "application/json")
        if path == "/gg-ls":
            return self._send(200, json.dumps({"items": [["a.gif", False]]}), "application/json")
        if path == "/lsplaylists":
            return self._send(200, json.dumps(["p.txt"]), "application/json")
        if path == "/logos-list":
            return self._send(200, json.dumps({"sys": True, "static": ["a"], "anim": []}), "application/json")
        return self._send(200, "OK", "text/plain")

    do_GET = _handle
    do_POST = _handle


class FakeDevice:
    def __init__(self, name, **load_over):
        p = PROFILES[name]
        self.name = name
        self.srv = ThreadingHTTPServer(("127.0.0.1", 0), _H)
        self.srv.load = load_json(name, **load_over)
        self.srv.routes = set(p["routes"])
        self.srv.hits, self.srv.mode, self.srv.mute_s, self.srv.ota_started = [], "ok", 5.0, False
        self.port = self.srv.server_address[1]
        self.thread = threading.Thread(target=self.srv.serve_forever, daemon=True)
        self.thread.start()

    @property
    def addr(self):
        return f"127.0.0.1:{self.port}"

    def set_mode(self, mode):
        self.srv.mode = mode

    def close(self):
        self.srv.shutdown()
        self.srv.server_close()


class FakeFleet:
    """Un serveur par profil, demarres a la demande."""

    def __init__(self):
        self.devs = {}

    def dev(self, name, **over):
        if name not in self.devs or over:
            if name in self.devs:
                self.devs[name].close()
            self.devs[name] = FakeDevice(name, **over)
        return self.devs[name]

    def addr(self, name, **over):
        return self.dev(name, **over).addr

    def __enter__(self):
        return self

    def __exit__(self, *a):
        for d in self.devs.values():
            d.close()
