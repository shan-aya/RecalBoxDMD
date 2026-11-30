# -*- coding: utf-8 -*-
"""Test : un DMD Raspberry Pi joint par ETHERNET (demon >= 4.02, /load annonce net_wired=1) est reconnu et utilisable comme par Wi-Fi. Le toolkit passe par l'adresse IP, quelle que
soit l'interface : on verifie la sonde (_dmd_probe : champ « wired », plateforme Pi), la recherche par nom mDNS rbpidmd.local dans find_dmd / find_dmds, et la sonde du Pi (find_pi_dmd).
Usage : python test_pi_ethernet.py"""
import json
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import RecalBoxDMD_tool as t  # noqa: E402

fails = 0


def check(cond, what):
    global fails
    print(("ok     " if cond else "ECHEC  ") + what)
    if not cond:
        fails += 1


class H(BaseHTTPRequestHandler):
    def do_GET(self):
        body = json.dumps({"brightness": "47", "fw_version": "4.02", "fw_channel": "alpha", "platform": "rpi", "net_wired": "1", "wifi_enabled": "0", "wifi_ssid": "",
                           "recalbox_ip": "192.168.0.35"}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


srv = HTTPServer(("127.0.0.1", 0), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
host = "127.0.0.1:%d" % srv.server_port

r = t._dmd_probe(host, 3.0)
check(bool(r) and r["is_pi"] and r["platform"] == "rpi", "sonde : Raspberry Pi reconnu (%s)" % (r and r["platform"]))
check(bool(r) and r["wired"] is True, "sonde : liaison Ethernet annoncee (wired=%s)" % (r and r["wired"]))
check(bool(r) and r["version"] == "4.02" and r["channel"] == "alpha", "sonde : version / canal lus sans Wi-Fi configure")

# recherche : le nom mDNS d'un Pi (Ethernet ou Wi-Fi) est essaye avant le balayage ; ici le nom « rbpidmd.local » est force vers le faux DMD
t._resolve_mdns = lambda name, timeout=2.5: host if name == "rbpidmd.local" else None
t._local_ipv4_prefixes = lambda: []
_orig_probe = t._dmd_probe
t._dmd_probe = lambda ip, timeout=8.0: _orig_probe(ip, timeout) if ip == host else None      # isole le test des vrais DMD du reseau (192.168.0.51...)
f = t.find_dmd(None, scan_timeout=0.2)
check(bool(f) and f["is_pi"] and f["wired"], "find_dmd : trouve le Pi par rbpidmd.local, sans balayage")
fp = t.find_pi_dmd(None, scan_timeout=0.2)
check(bool(fp) and fp["is_pi"], "find_pi_dmd : trouve le Pi par rbpidmd.local")
fs = t.find_dmds([], scan_timeout=0.2)
check(len(fs) == 1 and fs[0]["is_pi"], "find_dmds : trouve le Pi par rbpidmd.local (%d)" % len(fs))

# un meme Pi vu par deux adresses (Ethernet .44 + Wi-Fi .26) = UN seul DMD ; l'adresse filaire est gardee
eth = {"ip": "192.168.0.44", "platform": "rpi", "wired": True, "wifi_ip": "192.168.0.26", "is_pi": True}
wifi = {"ip": "192.168.0.26", "platform": "rpi", "wired": True, "wifi_ip": "192.168.0.26", "is_pi": True}
esp = {"ip": "192.168.0.51", "platform": "esp32", "wired": False, "wifi_ip": "192.168.0.51", "is_pi": False}
res = t.dedupe_dmds([eth, wifi, esp])
check([d["ip"] for d in res] == ["192.168.0.44", "192.168.0.51"], "un Pi en Ethernet + Wi-Fi n'est compte qu'une fois, adresse filaire gardee (%s)" % [d["ip"] for d in res])
check(res[0].get("alt_ips") == ["192.168.0.26"], "l'autre adresse est notee (alt_ips)")
res2 = t.dedupe_dmds([wifi, eth])      # ordre inverse
check([d["ip"] for d in res2] == ["192.168.0.44"], "ordre indifferent")
two = t.dedupe_dmds([dict(eth), {"ip": "192.168.0.60", "platform": "rpi", "wired": False, "wifi_ip": "192.168.0.60", "is_pi": True}])
check(len(two) == 2, "deux Pi differents restent deux DMD")
check(len(t.dedupe_dmds([{"ip": "10.0.0.2", "platform": "esp32", "wifi_ip": "10.0.0.2"}, {"ip": "10.0.0.3", "platform": "esp32", "wifi_ip": "10.0.0.3"}])) == 2, "deux ESP32 restent deux DMD")

print("%d echec(s)" % fails)
sys.exit(1 if fails else 0)
