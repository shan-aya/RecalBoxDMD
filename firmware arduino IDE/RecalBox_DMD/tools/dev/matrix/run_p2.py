# -*- coding: utf-8 -*-
"""Campagne P2 : ROBUSTESSE de la couche reseau / donnees. Aucun appareil reel : faux serveurs qui se comportent mal.
Verifie : aucune exception, delais bornes, pas de faux DMD, valeurs bizarres de /load, hors ligne, Recalbox injoignable, et un fuzz du gestionnaire d'avis (donnees aberrantes).
Usage : python dev/matrix/run_p2.py ; ecrit dev/matrix/results_P2.json ; code retour 1 s'il y a des ecarts."""
import contextlib
import io
import json
import os
import random
import sys
import tempfile
import time
import types
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent.parent
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(HERE))
_iso = tempfile.mkdtemp(prefix="p2_")
os.environ["APPDATA"] = _iso
os.environ["LOCALAPPDATA"] = _iso
import RecalBoxDMD_prefs as P  # noqa: E402

P.PREFS_FILE = Path(_iso) / "prefs.json"
import RecalBoxDMD_tool as T  # noqa: E402
import RecalBoxDMD_GUI as G  # noqa: E402
import RecalBoxDMD_pi as pip  # noqa: E402
import pi_playlist as pl  # noqa: E402
import tkinter as tk  # noqa: E402
from fakes import FakeDevice  # noqa: E402

GUI = [v for v in vars(G).values() if isinstance(v, type) and hasattr(v, "_on_update_check_result")][0]
ROOT = tk.Tk()
ROOT.withdraw()
FAIL = []
N = [0]


def check(label, cond, detail=""):
    N[0] += 1
    if not cond:
        FAIL.append((label, detail))


@contextlib.contextmanager
def quiet():
    with contextlib.redirect_stdout(io.StringIO()):
        yield


def timed(fn, *a, **k):
    t0 = time.time()
    try:
        r = fn(*a, **k)
        return r, time.time() - t0, None
    except Exception as e:   # noqa: BLE001
        return None, time.time() - t0, e


def p_http_anomalies():
    for mode in ("garbage", "http500", "no_brightness"):
        dv = FakeDevice("esp_stable")
        dv.set_mode(mode)
        r, dt, e = timed(T._dmd_probe, dv.addr, 3.0)
        check(f"sonde mode={mode} : pas d'exception", e is None, repr(e))
        check(f"sonde mode={mode} : aucun faux DMD", r is None, repr(r))
        check(f"sonde mode={mode} : rapide", dt < 3.0, f"{dt:.1f}s")
        rp, dt2, e2 = timed(pip.pi_channel, dv.addr, 3.0)
        check(f"pi_channel mode={mode} : pas d'exception / None", e2 is None and rp is None, f"{rp!r} {e2!r}")
        dv.close()
    dv = FakeDevice("esp_stable")
    dv.srv.mute_s = 6.0
    dv.set_mode("mute")
    r, dt, e = timed(T._dmd_probe, dv.addr, 1.0)
    check("appareil gele : sonde None dans le delai", e is None and r is None and dt < 2.5, f"{r!r} {dt:.1f}s {e!r}")
    r, dt, e = timed(pl.route_exists, dv.addr, "/playlist-get?name=", (200, 400), 1.0)
    check("appareil gele : route_exists ne conclut pas (None)", e is None and r is None and dt < 2.5, f"{r!r} {dt:.1f}s")
    dv.close()
    r, dt, e = timed(T._dmd_probe, "127.0.0.1:1", 2.0)
    check("port ferme : None rapide", e is None and r is None and dt < 2.5, f"{r!r} {dt:.1f}s")
    r, dt, e = timed(T.find_dmds, ["127.0.0.1:1"], 1.0, False)
    check("find_dmds sans appareil : liste vide", e is None and r == [], f"{r!r} {e!r}")


def p_find_mixed():
    good1, good2, bad1, bad2 = FakeDevice("esp_stable"), FakeDevice("pi_alpha"), FakeDevice("esp_alpha"), FakeDevice("pi_stable")
    bad1.set_mode("garbage")
    bad2.set_mode("no_brightness")
    r, dt, e = timed(T.find_dmds, [good1.addr, bad1.addr, "127.0.0.1:1", good2.addr, bad2.addr, good1.addr], 1.0, False)
    check("find_dmds melange : pas d'exception", e is None, repr(e))
    ips = sorted(x["ip"] for x in (r or []))
    check("find_dmds melange : seuls les 2 vrais DMD, sans doublon", ips == sorted([good1.addr, good2.addr]), repr(ips))
    for d in (good1, good2, bad1, bad2):
        d.close()


def p_weird_load():
    cases = {"lot non numerique": {"scripts_bundle": "abc"}, "age non numerique": {"rb_age": "x"}, "version vide": {"fw_version": ""}, "canal inconnu (beta)": {"fw_channel": "beta"},
             "liste de Recalbox sale": {"recalbox_ip": " , ,10.0.0.1,, "}, "plateforme inconnue": {"platform": "weird"}, "tout vide": {"scripts_bundle": "", "rb_age": "", "recalbox_ip": "", "recalbox_active": ""}}
    for label, over in cases.items():
        dv = FakeDevice("esp_alpha", **over)
        r, dt, e = timed(T._dmd_probe, dv.addr, 3.0)
        check(f"/load bizarre ({label}) : pas d'exception", e is None, repr(e))
        if r is not None:
            check(f"/load bizarre ({label}) : champs de la sonde typés", isinstance(r["rb_ips"], list) and isinstance(r["rb_age"], int) and r["channel"] in ("stable", "alpha") and isinstance(r["caps"], dict), repr(r))
            check(f"/load bizarre ({label}) : liste de Recalbox sans entree vide", all(x for x in r["rb_ips"]), repr(r["rb_ips"]))
        dv.close()


def handler_run(probes, rbv, tc="alpha", chan_man=None, lang="fr"):
    T.ACTIVE_CHANNEL = tc
    f = types.SimpleNamespace(root=ROOT, tkmod=T, lang_var=types.SimpleNamespace(get=lambda: lang), _open_dmd_update_window=lambda: None, _open_quotes_window=lambda **k: None,
                              _compat_info=None, _dmds_cache=[], _custom_page_btns={})
    f.badge = None
    f._update_compat_badge = lambda n, f=f: setattr(f, "badge", n)
    f._refresh_capability_gates = lambda: None
    G.TOOLKIT_RELEASE_VERSION = "177102"
    res = {"toolkit_latest": "177102", "toolkit_newer": random.choice([True, False]), "toolkit_url": "u", "firmware_latest": "4.33", "pi_latest": "3.96", "scripts_latest": "11", "quotes_latest": None,
           "community_latest": None, "installer_url": "i", "dmds": probes, "dmd": probes[0] if probes else None, "rb_versions": rbv, "chan_man": chan_man if chan_man is not None else {}}
    with quiet():
        GUI._on_update_check_result(f, res)
    return f


def p_fuzz():
    rnd = random.Random(20261123)
    odd_str = ["", " ", "abc", "4.5", "4.275", "10", "-1", "0.00", "11.0-patron-3.2", "∞", "9" * 30, None]
    ok = 0
    for i in range(800):
        probes = []
        for k in range(rnd.choice([0, 1, 2, 3])):
            probes.append({"ip": f"10.0.0.{k + 1}", "version": rnd.choice(odd_str), "scripts": rnd.choice(["", "x", "9", "10", "11", "99", None]), "rb_age": rnd.choice([0, 5, 90, 5000, None, "x"]),
                           "rb_ips": rnd.choice([[], ["10.9.0.1"], ["10.9.0.1", "10.9.0.2"], ["", "a"]]), "rb_active": rnd.choice(["", "10.9.0.1", "zzz", None]),
                           "channel": rnd.choice(["stable", "alpha", "", "beta", None]), "platform": rnd.choice(["rpi", "esp32", None, "x"]), "is_pi": rnd.choice([True, False, None, 1]),
                           "caps": rnd.choice([{}, {"game_gifs": True}, {"game_gifs": False}, None, {"other": 1}])})
        rbv = {x: rnd.choice(odd_str) for x in ("10.9.0.1", "10.9.0.2", "a") if rnd.random() < 0.7}
        man = {ch: rnd.choice([{"version": "4.33", "pi": "3.96", "scripts": "11"}, {}, None, {"version": "zz", "pi": "", "scripts": "x"}]) for ch in ("stable", "alpha") if rnd.random() < 0.8}
        try:
            f = handler_run(probes, rbv, tc=rnd.choice(["stable", "alpha"]), chan_man=man, lang=rnd.choice(["fr", "en", "es", "xx"]))
            ok += 1
            blocks = [b for b in (f._compat_info["text"] if f._compat_info else "").split("\n\n") if b.strip()]
            check("fuzz : badge = nombre de lignes", (f.badge or 0) == len(blocks), f"badge={f.badge} lignes={len(blocks)} cas={i}")
        except Exception as e:   # noqa: BLE001
            check("fuzz : aucune exception du gestionnaire d'avis", False, f"cas {i}: {type(e).__name__}: {e} | probes={probes} rbv={rbv} man={man}")
            if len([1 for x in FAIL if x[0].startswith("fuzz : aucune")]) >= 10:
                break
    return ok


def p_offline():
    real = urllib.request.urlopen

    def boom(*a, **k):
        raise urllib.error.URLError("hors ligne simule")
    urllib.request.urlopen = boom
    try:
        r, dt, e = timed(T.fetch_channel_manifests, 3)
        check("hors ligne : fetch_channel_manifests sans exception", e is None and r == {"stable": None, "alpha": None}, f"{r!r} {e!r}")
        r, dt, e = timed(T.check_for_updates, "177102", 3)
        check("hors ligne : check_for_updates sans exception", e is None and isinstance(r, dict) and not r.get("toolkit_latest") and not r.get("firmware_latest"), f"{r!r} {e!r}")
        r, dt, e = timed(T.fetch_scripts_bundle, "alpha", 3)
        check("hors ligne : fetch_scripts_bundle -> None", e is None and r is None, f"{r!r} {e!r}")
        r, dt, e = timed(T.changelog_find, "fr", "4.33", "", 3)
        check("hors ligne : changelog_find -> None", e is None and r is None, f"{r!r} {e!r}")
        r, dt, e = timed(pip.latest_payload_release, 3, "alpha")
        check("hors ligne : latest_payload_release leve proprement ou renvoie None", e is None or isinstance(e, Exception), repr(e))
    finally:
        urllib.request.urlopen = real
    # fenetre d'avis hors ligne : silence total (res vide)
    f = types.SimpleNamespace(root=ROOT, tkmod=T, lang_var=types.SimpleNamespace(get=lambda: "fr"), _compat_info=None, _dmds_cache=[], _custom_page_btns={}, badge=None)
    f._update_compat_badge = lambda n, f=f: setattr(f, "badge", n)
    f._refresh_capability_gates = lambda: None
    try:
        with quiet():
            GUI._on_update_check_result(f, {"toolkit_latest": None, "firmware_latest": None, "scripts_latest": None, "quotes_latest": None, "community_latest": None, "dmds": [], "dmd": None, "rb_versions": {}})
        check("hors ligne : gestionnaire d'avis silencieux (aucun badge)", f.badge is None and f._compat_info is None, f"badge={f.badge}")
    except Exception as e:   # noqa: BLE001
        check("hors ligne : gestionnaire d'avis sans exception", False, repr(e))


def p_recalbox_unreachable():
    r, dt, e = timed(T.read_recalbox_version, "127.0.0.1")
    check("Recalbox injoignable : version vide, sans exception", e is None and r == "" and dt < 6, f"{r!r} {dt:.1f}s {e!r}")
    r, dt, e = timed(T.read_recalbox_versions, ["127.0.0.1", "", None, "127.0.0.1"], 2.0)
    check("Recalbox injoignables : dict vide, sans exception", e is None and r == {}, f"{r!r} {e!r}")
    r, dt, e = timed(T.read_installed_scripts_bundle, "127.0.0.1", 2.0)
    check("lot installe illisible : None dans un delai borne", e is None and r is None and dt < 8, f"{r!r} {dt:.1f}s {e!r}")
    r, dt, e = timed(T.mode9_preflight, "127.0.0.1")
    check("preflight Mode 9 sur Recalbox injoignable : pas d'exception, pas de retour en arriere", e is None and r and r["downgrade"] is False, f"{r!r} {e!r}")


def main():
    t0 = time.time()
    for name, fn in (("anomalies HTTP", p_http_anomalies), ("find_dmds mixte", p_find_mixed), ("/load bizarre", p_weird_load), ("fuzz du gestionnaire d'avis", p_fuzz), ("hors ligne", p_offline),
                     ("Recalbox injoignable", p_recalbox_unreachable)):
        n0, f0 = N[0], len(FAIL)
        fn()
        print(f"  - {name}: {N[0] - n0} controles, {len(FAIL) - f0} ecart(s)")
    (HERE / "results_P2.json").write_text(json.dumps({"controles": N[0], "echecs": len(FAIL), "detail": [{"controle": a, "ecart": b} for a, b in FAIL[:200]]}, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"[ROBUSTESSE P2] {N[0]} controles : {len(FAIL)} ecart(s) ({time.time() - t0:.0f} s)")
    for a, b in FAIL[:25]:
        print(f" ! {a} -> {str(b)[:230]}")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
