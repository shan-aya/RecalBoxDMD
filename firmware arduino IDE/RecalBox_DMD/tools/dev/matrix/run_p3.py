# -*- coding: utf-8 -*-
"""Campagne P3 : FONCTIONS executables avec faux appareils (Mode 14 / OTA, Mode 17 / charge utile, Mode 9 / sources des scripts, Mode 1 / ressources, playlists Pi Wi-Fi, logos Pi).
Pour chaque profil de firmware simule : la fonction doit se comporter comme le firmware REEL (route presente ou 404) sans exception ni blocage.
Usage : python dev/matrix/run_p3.py ; ecrit dev/matrix/results_P3.json ; code retour 1 s'il y a des ecarts."""
import json
import os
import re
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent.parent
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(HERE))
_iso = tempfile.mkdtemp(prefix="p3_")
os.environ["APPDATA"] = _iso
os.environ["LOCALAPPDATA"] = _iso
import RecalBoxDMD_prefs as P  # noqa: E402

P.PREFS_FILE = Path(_iso) / "prefs.json"
import RecalBoxDMD_tool as T  # noqa: E402
import RecalBoxDMD_pi as pip  # noqa: E402
import pi_playlist as pl  # noqa: E402
import pi_logos as plg  # noqa: E402
from fakes import FakeDevice, PROFILES  # noqa: E402

FAIL, N = [], [0]
MAN = {"stable": {"version": "4.25", "pi": "3.85", "scripts": "10"}, "alpha": {"version": "4.33", "pi": "3.96", "scripts": "11"}}


def check(label, cond, detail=""):
    N[0] += 1
    if not cond:
        FAIL.append((label, detail))


def num(v):
    m = re.fullmatch(r"(\d+)\.(\d{2})", v or "")
    return int(m.group(1)) * 100 + int(m.group(2)) if m else 0


def spec_channel(n):
    return PROFILES[n]["fw_channel"] or "stable"


def spec_is_pi(n):
    p = PROFILES[n]
    return p.get("platform") == "rpi" or (p.get("platform") is None and p.get("boot_reason") == "raspberry-pi")


def p_static():
    src = (TOOLS / "RecalBoxDMD_tool.py").read_text(encoding="utf-8", errors="replace")
    code = [ln for ln in src.splitlines() if "GITHUB_SCRIPTS_RAW_BASE" in ln and not ln.lstrip().startswith("#")]
    check("scripts : plus aucune URL `main` en dur (GITHUB_SCRIPTS_RAW_BASE seulement defini, commentaires exclus)", len(code) == 1, f"{len(code)} lignes de code : {code[:3]}")
    check("Mode 1 : ressources prises sur le canal du DMD vise", "widget_assets_base(_wa_ch)" in src and "_wa_ch = target_channel()" in src)
    pig = (TOOLS / "RecalBoxDMD_pi_gui.py").read_text(encoding="utf-8", errors="replace")
    check("Mode 17 : decision de charge utile par payload_decision", "pi.payload_decision(pch, mch)" in pig)
    gui = (TOOLS / "RecalBoxDMD_GUI.py").read_text(encoding="utf-8", errors="replace")
    check("Mode 14 : comparaison via mode14_latest / mode14_state", "tkmod.mode14_state(dmd, latest)" in gui and "tkmod.mode14_latest(dmd, mans)" in gui)


def p_scripts_urls():
    class R:
        def __init__(self, body):
            self.b = body

        def read(self, *a):
            return self.b

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False
    seen = []
    real = urllib.request.urlopen

    def fake(req, *a, **k):
        seen.append(req.full_url if hasattr(req, "full_url") else str(req))
        return R(b"[]")
    urllib.request.urlopen = fake
    try:
        for ch, branch in (("stable", "main"), ("alpha", "alpha"), (None, T.channel_cfg()["branch"])):
            T.set_scripts_channel(ch)
            seen.clear()
            T._list_recalbox_script_files()
            T._list_recalbox_manual_files()
            T._list_recalbox_dmd_helpers_files()
            check(f"sources des scripts canal={ch} : 3 appels API", len(seen) == 3, f"{seen}")
            check(f"sources des scripts canal={ch} : tous sur la branche {branch}", all(u.endswith("?ref=" + branch) for u in seen), f"{seen}")
            check(f"URL brute des scripts canal={ch}", T._gh_scripts_raw().split("/RecalBoxDMD/")[1].startswith(branch + "/"), T._gh_scripts_raw())
    finally:
        urllib.request.urlopen = real
        T.set_scripts_channel(None)


def p_mode14():
    for name in PROFILES:
        dv = FakeDevice(name)
        probe = T._dmd_probe(dv.addr, 5.0)
        lat = T.mode14_latest(probe, MAN)
        st = T.mode14_state(probe, lat)
        ch, is_pi, ver = spec_channel(name), spec_is_pi(name), PROFILES[name]["fw_version"]
        pub = MAN[ch]["pi" if is_pi else "version"]
        if not is_pi and num(ver) < 244:
            exp = "too_old"
        elif num(pub) > num(ver):
            exp = "available"
        else:
            exp = "uptodate"
        check(f"Mode 14 {name} : version publiee du bon canal et de la bonne nature", lat == pub, f"{lat} vs {pub}")
        check(f"Mode 14 {name} : etat", st == exp, f"{st} (attendu {exp})")
        # le DMD accepte (ou non) la demande d'OTA : route /ota/start
        started = T.dmd_ota_start(dv.addr)
        check(f"Mode 14 {name} : /ota/start accepte seulement si la route existe", started == ("/ota/start" in PROFILES[name]["routes"]), f"started={started}")
        dv.close()
    check("Mode 14 : hors ligne (version publiee inconnue)", T.mode14_state({"version": "4.27", "is_pi": False, "channel": "stable"}, None) == "offline")
    # suivi d'une OTA scriptee : en-cours -> redemarrage (None) -> ok
    seq = iter([("4.27", "en-cours"), None, None, ("4.30", "ok:4.30")])
    r = T.dmd_ota_wait("x", _read=lambda: next(seq), _sleep=lambda s: None, _now=iter(range(0, 1000)).__next__, timeout=100, poll=1)
    check("OTA scriptee : etat ok", r.get("state") == "ok", repr(r))
    seq = iter([("4.27", "en-cours"), ("4.27", "echec:sha256")])
    r = T.dmd_ota_wait("x", _read=lambda: next(seq), _sleep=lambda s: None, _now=iter(range(0, 1000)).__next__, timeout=100, poll=1)
    check("OTA scriptee : echec signale", r.get("state") == "fail", repr(r))
    r = T.dmd_ota_wait("x", _read=lambda: None, _sleep=lambda s: None, _now=iter(range(0, 10000, 50)).__next__, timeout=100, poll=1)
    check("OTA scriptee : delai depasse", r.get("state") == "timeout", repr(r))


def p_mode17():
    exp = {(None, ""): "first", (None, "stable"): "first", (None, "alpha"): "first", ("stable", ""): "same", ("stable", "stable"): "same", ("stable", "alpha"): "refetch",
           ("alpha", ""): "same", ("alpha", "stable"): "refetch", ("alpha", "alpha"): "same"}
    for (pc, mc), e in exp.items():
        check(f"Mode 17 charge utile : Pi={pc} charge={mc!r}", pip.payload_decision(pc, mc) == e, f"{pip.payload_decision(pc, mc)} (attendu {e})")
    for name in ("pi_stable", "pi_alpha", "pi_legacy", "pi_old", "esp_stable"):
        dv = FakeDevice(name)
        pc = pip.pi_channel(dv.addr)
        check(f"Mode 17 {name} : canal lu", pc == spec_channel(name), f"{pc}")
        for built in ("stable", "alpha"):
            dec = pip.payload_decision(pc, built)
            if spec_channel(name) != built:
                check(f"Mode 17 {name} : un toolkit {built} NE change PAS le canal du Pi", dec == "refetch", dec)
            else:
                check(f"Mode 17 {name} : meme canal -> charge utile du build", dec == "same", dec)
        dv.close()


def p_playlists_logos():
    for name in ("pi_stable", "pi_alpha", "pi_legacy", "pi_old"):
        dv = FakeDevice(name)
        probe = T._dmd_probe(dv.addr, 5.0)
        has_pl = "/playlist-get" in PROFILES[name]["routes"]
        has_logos = "/logos-list" in PROFILES[name]["routes"]
        # logos : liste du Pi
        t0 = time.time()
        r = plg.list_logos(dv.addr, "mame", timeout=3.0)
        check(f"logos Pi {name} : /logos-list " + ("lue" if has_logos else "absente -> None (repli jeu par jeu)"), (r is not None) == has_logos, repr(r))
        check(f"logos Pi {name} : rapide", time.time() - t0 < 3.5)
        # playlists Wi-Fi : jamais d'exception inattendue, meme sur une route absente
        sup = pl.supported(probe)
        check(f"playlists Wi-Fi {name} : supporte = version et route", sup == (has_pl and num(PROFILES[name]["fw_version"]) >= 392), f"{sup}")
        try:
            res = pl.pull(dv.addr, log=lambda m: None)
            check(f"playlists Wi-Fi {name} : pull sur appareil complet", sup and isinstance(res, dict), repr(res))
        except OSError as e:
            check(f"playlists Wi-Fi {name} : pull echoue PROPREMENT (OSError) uniquement si non supporte", not sup, repr(e))
        except Exception as e:   # noqa: BLE001
            check(f"playlists Wi-Fi {name} : exception inattendue {type(e).__name__}", False, repr(e))
        dv.close()


def main():
    t0 = time.time()
    for name, fn in (("controles statiques", p_static), ("sources des scripts par canal", p_scripts_urls), ("Mode 14 / OTA", p_mode14), ("Mode 17 / charge utile", p_mode17),
                     ("logos et playlists d'un Pi", p_playlists_logos)):
        n0, f0 = N[0], len(FAIL)
        fn()
        print(f"  - {name}: {N[0] - n0} controles, {len(FAIL) - f0} ecart(s)")
    (HERE / "results_P3.json").write_text(json.dumps({"controles": N[0], "echecs": len(FAIL), "detail": [{"controle": a, "ecart": b} for a, b in FAIL[:200]]}, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"[FONCTIONS P3] {N[0]} controles : {len(FAIL)} ecart(s) ({time.time() - t0:.0f} s)")
    for a, b in FAIL[:30]:
        print(f" ! {a} -> {str(b)[:230]}")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
