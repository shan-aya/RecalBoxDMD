# -*- coding: utf-8 -*-
"""Campagne P4 : sondes REELLES, LECTURE SEULE (aucune ecriture, aucune commande, aucun POST) sur les appareils du banc.
Verifie que les routes que le firmware STABLE n'a pas repondent 404 sans destabiliser l'appareil (uptime_s monotone, meme boot_reason), et que les fonctions du toolkit concluent
correctement sur du MATERIEL REEL. Usage : python dev/matrix/run_p4_real.py --esp 192.168.0.51 --pi 192.168.0.26 [--rb 192.168.0.35,192.168.0.49]"""
import argparse
import json
import os
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent.parent
sys.path.insert(0, str(TOOLS))
_iso = tempfile.mkdtemp(prefix="p4_")
os.environ["APPDATA"] = _iso
os.environ["LOCALAPPDATA"] = _iso
import RecalBoxDMD_prefs as P  # noqa: E402

P.PREFS_FILE = Path(_iso) / "prefs.json"
import RecalBoxDMD_tool as T  # noqa: E402
import RecalBoxDMD_pi as pip  # noqa: E402
import pi_playlist as pl  # noqa: E402
import pi_logos as plg  # noqa: E402

FAIL, N, INFO = [], [0], []


def check(label, cond, detail=""):
    N[0] += 1
    if not cond:
        FAIL.append((label, detail))


def load(ip, timeout=10):
    with urllib.request.urlopen(urllib.request.Request(f"http://{ip}/load", headers={"User-Agent": "recalbox-toolkit"}), timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def get_status(ip, path, timeout=8):
    t0 = time.time()
    try:
        with urllib.request.urlopen(urllib.request.Request(f"http://{ip}{path}", headers={"User-Agent": "recalbox-toolkit"}), timeout=timeout) as r:
            return r.status, time.time() - t0
    except urllib.error.HTTPError as e:
        return e.code, time.time() - t0
    except Exception as e:   # noqa: BLE001
        return repr(e), time.time() - t0


def stability(name, ip, routes, expect):
    """GET sequentiels (le serveur de l'ESP32 est mono-connexion) ; l'appareil ne doit NI redemarrer NI se figer."""
    b = load(ip)
    t0 = time.time()
    for path in routes:
        st, dt = get_status(ip, path)
        e = expect.get(path.split("?")[0])
        check(f"{name} GET {path} -> {e} attendu", st == e, f"{st}")
        check(f"{name} GET {path} : repond en moins de 6 s", dt < 6.0, f"{dt:.1f}s")
        time.sleep(0.8)
    a = load(ip)
    el = time.time() - t0
    check(f"{name} : PAS de redemarrage (uptime_s croissant)", int(a.get("uptime_s", 0)) >= int(b.get("uptime_s", 0)) + int(el) - 3, f"avant={b.get('uptime_s')} apres={a.get('uptime_s')}")
    check(f"{name} : meme boot_reason", a.get("boot_reason") == b.get("boot_reason"), f"{b.get('boot_reason')} -> {a.get('boot_reason')}")
    INFO.append(f"{name}: uptime {b.get('uptime_s')} -> {a.get('uptime_s')} s, boot_reason inchange")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--esp", required=True)
    ap.add_argument("--pi", required=True)
    ap.add_argument("--rb", default="")
    a = ap.parse_args()
    le, lp = load(a.esp), load(a.pi)
    esp_ch, pi_ch = (le.get("fw_channel") or "stable"), (lp.get("fw_channel") or "stable")
    INFO.append(f"ESP32 {a.esp}: firmware {le.get('fw_version')} canal {esp_ch} | Pi {a.pi}: demon {lp.get('fw_version')} canal {pi_ch}")
    alpha_only = ["/game-gifs-exclude", "/webpack-status", "/playlist-get?name=", "/logos-list?dir=mame", "/gg-ls?path=%2Fgifs", "/delete-files", "/playlist-write"]
    # --- routes que le firmware STABLE n'a pas : 404 attendu, sans destabiliser
    if esp_ch == "stable":
        stability("ESP32 stable", a.esp, alpha_only, {p.split("?")[0]: 404 for p in alpha_only})
    # --- Pi alpha : les routes de lecture existent (400 / 200), jamais de requete d'ecriture ici
    if pi_ch == "alpha":
        stability("Pi alpha", a.pi, ["/playlist-get?name=", "/logos-list?dir=mame", "/lsgifdirs", "/lsplaylists"], {"/playlist-get": 400, "/logos-list": 200, "/lsgifdirs": 200, "/lsplaylists": 200})
    # --- fonctions du toolkit sur MATERIEL REEL
    ps = T.find_dmds([a.esp, a.pi], 1.0, False)
    by = {d["ip"]: d for d in ps}
    check("find_dmds trouve les 2 appareils reels", set(by) == {a.esp, a.pi}, str(sorted(by)))
    de, dp = by.get(a.esp), by.get(a.pi)
    if de and dp:
        check("sonde ESP32 reelle : canal / pas Pi", de["channel"] == esp_ch and not de["is_pi"], repr({k: de[k] for k in ("channel", "is_pi", "version")}))
        check("sonde Pi reelle : canal / Pi", dp["channel"] == pi_ch and dp["is_pi"], repr({k: dp[k] for k in ("channel", "is_pi", "version")}))
        man = T.fetch_channel_manifests()
        check("manifestes GitHub des 2 canaux lus", bool(man.get("stable")) and bool(man.get("alpha")))
        if man.get("stable") and man.get("alpha"):
            for nm, d in (("ESP32", de), ("Pi", dp)):
                lat = T.mode14_latest(d, man)
                st = T.mode14_state(d, lat)
                INFO.append(f"Mode 14 {nm}: version {d['version']} / publiee {lat} ({d['channel']}) -> {st}")
                check(f"Mode 14 {nm} reel : version publiee du bon type", lat == str(man[d["channel"]].get("pi" if d["is_pi"] else "version")), f"{lat}")
        has_pl_esp, has_pl_pi = pl.route_exists(a.esp), pl.route_exists(a.pi)
        check("playlists Wi-Fi : route ABSENTE sur l'ESP32 reel, presente sur le Pi alpha reel", has_pl_esp is False and has_pl_pi is (pi_ch == "alpha"), f"esp={has_pl_esp} pi={has_pl_pi}")
        check("playlists Wi-Fi : supported() Pi reel", bool(pl.supported(dp)) == (pi_ch == "alpha"), repr(pl.supported(dp)))
        lg_pi, lg_esp = plg.list_logos(a.pi, "mame", 15), plg.list_logos(a.esp, "mame", 6)
        check("logos : /logos-list lue sur le Pi alpha reel, absente sur l'ESP32 reel", (lg_pi is not None) == (pi_ch == "alpha") and lg_esp is None, f"pi={'oui' if lg_pi else lg_pi} esp={lg_esp}")
        P.set("dmd_ip", a.esp)
        check("target_channel reel (ESP32)", T.target_channel() == esp_ch)
        P.set("dmd_ip", a.pi)
        check("target_channel reel (Pi)", T.target_channel() == pi_ch)
        for built in ("stable", "alpha"):
            dec = pip.payload_decision(pip.pi_channel(a.pi), built)
            check(f"Mode 17 reel : toolkit {built} sur le Pi {pi_ch}", dec == ("same" if built == pi_ch else "refetch"), dec)
    # --- Recalbox reelles : version + lot, lecture seule
    for rb in [x for x in a.rb.split(",") if x]:
        pf = T.mode9_preflight(rb)
        INFO.append(f"Recalbox {rb}: version {pf['rb_version'] or '?'} profil {T.recalbox_profile_of(pf['rb_version']) or '?'} -> scripts canal {pf['scripts_channel']} ; lot installe {pf['installed']} / propose {pf['target']} ; retour en arriere : {pf['downgrade']}")
        check(f"Recalbox {rb} : version lue en SSH", bool(pf["rb_version"]))
        check(f"Recalbox {rb} : canal des scripts = profil", pf["scripts_channel"] == (T.PROFILE_SCRIPTS_CHANNEL.get(T.recalbox_profile_of(pf["rb_version"])) or T.ACTIVE_CHANNEL))
    for line in INFO:
        print("  " + line)
    (HERE / "results_P4.json").write_text(json.dumps({"controles": N[0], "echecs": len(FAIL), "info": INFO, "detail": [{"controle": x, "ecart": y} for x, y in FAIL]}, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"[REEL P4] {N[0]} controles : {len(FAIL)} ecart(s)")
    for x, y in FAIL:
        print(f" ! {x} -> {y}")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
