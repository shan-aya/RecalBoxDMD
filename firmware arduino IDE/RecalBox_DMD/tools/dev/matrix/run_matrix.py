# -*- coding: utf-8 -*-
"""Campagne P1 : matrice de DECISION exhaustive, hors ligne, avec un ORACLE ecrit a part (a partir des regles de DEV_RULES.md, pas du code teste).

Dimensions : canal du toolkit (stable / alpha) x ensemble de DMD (8 profils de firmware seuls, 6 paires, aucun) x versions des Recalbox (6 cas) x lot de scripts annonce (5 cas).
Verifie, pour CHAQUE combinaison : aucune exception ; avis exactement attendus (toolkit/DMD, Recalbox/DMD, mise a jour, scripts) ; solution = bon bouton ; badge = nombre de lignes ;
mise a jour proposee = version du canal DU DMD ; grisage par capacite ; visibilite des fonctions experimentales ; scripts du Mode 9 (canal, retour en arriere) ; canal des donnees.

Usage : python dev/matrix/run_matrix.py [--max-fail 25]  (Python du build) ; ecrit dev/matrix/results_P1.json ; code retour 1 s'il y a des ecarts."""
import contextlib
import io
import itertools
import json
import os
import re
import sys
import tempfile
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent.parent
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(HERE))
_iso = tempfile.mkdtemp(prefix="matrix_")
os.environ["APPDATA"] = _iso
os.environ["LOCALAPPDATA"] = _iso
import RecalBoxDMD_prefs as P  # noqa: E402

P.PREFS_FILE = Path(_iso) / "prefs.json"
import RecalBoxDMD_tool as T  # noqa: E402
import RecalBoxDMD_GUI as G  # noqa: E402
import tkinter as tk  # noqa: E402
from fakes import FakeDevice, FakeFleet, PROFILES  # noqa: E402
DEVS = {}

GUI = [v for v in vars(G).values() if isinstance(v, type) and hasattr(v, "_on_update_check_result")][0]
ROOT = tk.Tk()
ROOT.withdraw()

# ------------------------------------------------------------------ ORACLE (regles du projet, independantes du code)
SPEC_OK = {"rb10": ("stable",), "rb11": ("alpha",)}                                   # canaux acceptes par profil de Recalbox (etat avant promotion)
SPEC_SCRIPTS_CH = {"rb10": "stable", "rb11": "alpha"}
MANIFESTS = {"stable": {"version": "4.25", "pi": "3.85", "scripts": "10"}, "alpha": {"version": "4.33", "pi": "3.96", "scripts": "11"}}


def spec_profile(ver):
    m = re.match(r"\s*(\d+)", ver or "")
    return "" if not m else ("rb11" if int(m.group(1)) >= 11 else "rb10")


def spec_num(v):
    m = re.fullmatch(r"(\d+)\.(\d{2})", v or "")
    return int(m.group(1)) * 100 + int(m.group(2)) if m else 0


def spec_channel(name):
    return PROFILES[name]["fw_channel"] or "stable"                                   # absent = firmware anterieur aux canaux = stable


def spec_is_pi(name):
    p = PROFILES[name]
    return p.get("platform") == "rpi" or (p.get("platform") is None and p.get("boot_reason") == "raspberry-pi")


def spec_caps_gifs(name):
    return "feat_game_gifs" in PROFILES[name]["caps"]


def expected_flags(tc, name, rbs, announced):
    dch, is_pi = spec_channel(name), spec_is_pi(name)
    exp = set()
    if dch != tc:
        exp.add("TK")
    for ver in rbs.values():
        pr = spec_profile(ver)
        if pr and dch not in SPEC_OK[pr]:
            exp.add("RB")
    man = MANIFESTS[dch]
    if spec_num(man["pi" if is_pi else "version"]) > spec_num(PROFILES[name]["fw_version"]):
        exp.add("FW")
    # v197 : lot de reference = celui du PROFIL de la Recalbox ACTIVE (la 1re, 10.9.0.1) ; profil inconnu -> manifeste du canal du DMD
    pr_act = spec_profile(rbs.get("10.9.0.1"))
    s = int(MANIFESTS[SPEC_SCRIPTS_CH[pr_act]]["scripts"]) if pr_act else int(man["scripts"])
    if (announced.isdigit() and int(announced) < s) or (announced == "" and True):
        exp.add("SC")
    return exp


# ------------------------------------------------------------------ cas
DMD_SETS = [("esp_stable",), ("esp_alpha",), ("esp_legacy",), ("esp_old",), ("pi_stable",), ("pi_alpha",), ("pi_legacy",), ("pi_old",),
            ("esp_stable", "pi_alpha"), ("esp_alpha", "pi_stable"), ("esp_stable", "pi_stable"), ("esp_alpha", "pi_alpha"), ("esp_legacy", "pi_legacy"), ("esp_stable", "esp_alpha"), ()]
RB_CASES = {"tous_rb10": {"10.9.0.1": "10.1.1", "10.9.0.2": "10.1.1"}, "tous_patron": {"10.9.0.1": "11.0-patron-3.2", "10.9.0.2": "11.0-patron-3.2"},
            "tous_rb11_stable": {"10.9.0.1": "11.0", "10.9.0.2": "11.0"}, "mixte_10_patron": {"10.9.0.1": "10.1.1", "10.9.0.2": "11.0-patron-3.2"},
            "illisibles": {}, "une_seule_lue": {"10.9.0.1": "10.1.1"}}
ANNOUNCED = ["", "9", "10", "11", "12"]


class Quiet:
    def __enter__(self):
        self.c = contextlib.redirect_stdout(io.StringIO())
        self.c.__enter__()

    def __exit__(self, *a):
        self.c.__exit__(*a)


def run_alerts(fleet, failures):
    n = 0
    for tc, names, (rbn, rbs), ann in itertools.product(("stable", "alpha"), DMD_SETS, RB_CASES.items(), ANNOUNCED):
        n += 1
        T.ACTIVE_CHANNEL = tc
        ctx = f"toolkit={tc} dmd={'+'.join(names) or 'aucun'} rb={rbn} scripts_annonce={ann!r}"
        for k in ("update_fw_seen", "update_pi_seen", "update_notified_toolkit", "quotes_rev_seen", "quotes_comm_rev_seen"):
            P.set(k, "")
        probes, spec_of = [], {}
        for nm in names:
            if (nm, ann) not in DEVS:                     # un serveur par (profil, lot annonce) : reutilise (le banc etait lent)
                DEVS[(nm, ann)] = FakeDevice(nm, scripts_bundle=ann, rb_age="300")
            r = T._dmd_probe(DEVS[(nm, ann)].addr, 5.0)
            if r is None:
                failures.append((ctx, f"sonde None pour {nm}"))
                continue
            probes.append(r)
            spec_of[r["ip"]] = nm
            # ---- la sonde lit bien le profil
            if r["channel"] != spec_channel(nm) or bool(r["is_pi"]) != spec_is_pi(nm) or bool(r["caps"]["game_gifs"]) != spec_caps_gifs(nm) or r["version"] != PROFILES[nm]["fw_version"]:
                failures.append((ctx, f"sonde {nm}: canal={r['channel']} is_pi={r['is_pi']} caps={r['caps']} version={r['version']}"))
        f = types.SimpleNamespace(root=ROOT, tkmod=T, lang_var=types.SimpleNamespace(get=lambda: "fr"), _open_dmd_update_window=lambda: None, _open_quotes_window=lambda **k: None,
                                  _compat_info=None, _dmds_cache=[], _custom_page_btns={})
        f.badge = None
        f._update_compat_badge = lambda n_, f=f: setattr(f, "badge", n_)
        f._refresh_capability_gates = lambda: None
        G.TOOLKIT_RELEASE_VERSION = "177102"
        rbv = dict(rbs)
        # les probes portent des rb_ips fictives (communes a tous les profils) : ok pour la matrice
        res = {"toolkit_latest": "177102", "toolkit_newer": False, "toolkit_url": "u", "firmware_latest": "4.33", "pi_latest": "3.96", "scripts_latest": "11", "quotes_latest": None,
               "community_latest": None, "installer_url": "i", "dmds": probes, "dmd": probes[0] if probes else None, "rb_versions": rbv, "chan_man": MANIFESTS}
        try:
            with Quiet():
                GUI._on_update_check_result(f, res)
        except Exception as e:   # noqa: BLE001
            failures.append((ctx, f"EXCEPTION {type(e).__name__}: {e}"))
            continue
        info = f._compat_info
        text = info["text"] if info else ""
        labels = info["labels"] if info else []
        blocks = [b for b in text.split("\n\n") if b.strip()]
        # ---- badge = nombre de lignes ; rien = pas de badge
        if (f.badge or 0) != len(blocks) or (info is None) != (len(blocks) == 0):
            failures.append((ctx, f"badge={f.badge} lignes={len(blocks)} info={'oui' if info else 'non'}"))
        # ---- avis par DMD
        for r in probes:
            nm = spec_of[r["ip"]]
            tag = f"[DMD {'Pi' if r['is_pi'] else 'ESP32'} {r['ip']}]"
            mine = [b for b in blocks if b.startswith(tag)]
            obs = set()
            for b in mine:
                if "n'est pas du même canal" in b:
                    obs.add("TK")
                if "Problème : la Recalbox" in b:
                    obs.add("RB")
                if "scripts de la Recalbox" in b:
                    obs.add("SC")
                if "est publiée" in b:
                    obs.add("FW")
            exp = expected_flags(tc, nm, rbs, ann)
            if obs != exp:
                failures.append((ctx, f"{nm}: attendu={sorted(exp)} observe={sorted(obs)}"))
            dch = spec_channel(nm)
            if "TK" in exp and f"Télécharger la boîte à outils {dch.upper()}" not in labels:
                failures.append((ctx, f"{nm}: pas de bouton « Télécharger la boîte à outils {dch.upper()} » alors que le toolkit est du mauvais canal"))
            if "RB" in exp and not any(lb.startswith("Ouvrir la page Réglages du DMD") and r["ip"] in lb for lb in labels):
                failures.append((ctx, f"{nm}: pas de bouton Reglages du DMD pour le probleme Recalbox"))
            if "FW" in exp:
                pub = MANIFESTS[dch]["pi" if r["is_pi"] else "version"]
                if not any(f"v{pub}" in b for b in mine if "est publiée" in b):
                    failures.append((ctx, f"{nm}: mise a jour proposee ≠ version publiee du canal du DMD (v{pub} attendue)"))
        # ---- aucune ligne sans etiquette de DMD (rien d'autre n'est attendu ici)
        for b in blocks:
            if not any(b.startswith(f"[DMD {'Pi' if r['is_pi'] else 'ESP32'} {r['ip']}]") for r in probes):
                failures.append((ctx, f"ligne sans etiquette DMD : {b[:60]}"))
        # ---- grisage par capacite (cible ESP32 / cible Pi)
        f._dmds_cache = probes
        for want_pi in (False, True):
            f._target_is_pi = lambda w=want_pi: w
            ok, d = GUI._cap_for_target(f, "game_gifs")
            cands = [nm for nm in names if spec_is_pi(nm) == want_pi]
            if not cands:
                if ok is not None:
                    failures.append((ctx, f"capacite GIFs cible {'Pi' if want_pi else 'ESP32'} : None attendu, {ok} observe"))
            else:
                first = cands[0]
                if ok is not spec_caps_gifs(first):
                    failures.append((ctx, f"capacite GIFs cible {'Pi' if want_pi else 'ESP32'}: attendu {spec_caps_gifs(first)} observe {ok}"))
        # ---- fonctions experimentales : visibles seulement en pre-release
        if T.feature_visible("custom_logos_tab") != (tc == "alpha"):
            failures.append((ctx, "visibilite de l'onglet Personnalisation incoherente avec le canal du build"))
    return n


def run_mode9(failures):
    n = 0
    old = (T.read_recalbox_version, T.read_installed_scripts_bundle, T.fetch_scripts_bundle)
    try:
        for tc, ver, inst in itertools.product(("stable", "alpha"), ("10.1.1", "11.0", "11.0-patron-3.2", "", "abc"), (None, 8, 9, 10, 11, 12)):
            n += 1
            T.ACTIVE_CHANNEL = tc
            T.read_recalbox_version = lambda h, t=4.0, v=ver: v
            T.read_installed_scripts_bundle = lambda h, t=5.0, i=inst: i
            T.fetch_scripts_bundle = lambda ch=None, timeout=10: int(MANIFESTS[ch]["scripts"]) if ch in MANIFESTS else None
            pf = T.mode9_preflight("h")
            pr = spec_profile(ver)
            exp_ch = SPEC_SCRIPTS_CH.get(pr) or tc
            exp_tgt = int(MANIFESTS[exp_ch]["scripts"])
            exp_dg = inst is not None and inst > exp_tgt
            ctx = f"Mode 9 toolkit={tc} rb={ver!r} lot_installe={inst}"
            if pf["scripts_channel"] != exp_ch:
                failures.append((ctx, f"canal des scripts {pf['scripts_channel']} (attendu {exp_ch})"))
            if pf["target"] != exp_tgt:
                failures.append((ctx, f"lot propose {pf['target']} (attendu {exp_tgt})"))
            if pf["downgrade"] != exp_dg:
                failures.append((ctx, f"retour en arriere {pf['downgrade']} (attendu {exp_dg})"))
    finally:
        T.read_recalbox_version, T.read_installed_scripts_bundle, T.fetch_scripts_bundle = old
    return n


def run_data_channels(fleet, failures):
    n = 0
    import pi_playlist as pl
    import RecalBoxDMD_pi as pip
    for tc in ("stable", "alpha"):
        T.ACTIVE_CHANNEL = tc
        for nm in PROFILES:
            n += 1
            addr = fleet.addr(nm)
            P.set("dmd_ip", addr)
            ctx = f"donnees toolkit={tc} cible={nm}"
            got = T.target_channel()
            if got != spec_channel(nm):
                failures.append((ctx, f"target_channel={got} (attendu {spec_channel(nm)})"))
            got = pip.pi_channel(addr)
            if got != spec_channel(nm):
                failures.append((ctx, f"pi_channel={got} (attendu {spec_channel(nm)})"))
            rp = PROFILES[nm]["routes"]
            exp_route = "/playlist-get" in rp
            if pl.route_exists(addr) is not exp_route:
                failures.append((ctx, f"route_exists(/playlist-get)={pl.route_exists(addr)} (attendu {exp_route})"))
            probe = T._dmd_probe(addr, 5.0)
            exp_sup = spec_is_pi(nm) and spec_num(PROFILES[nm]["fw_version"]) >= 392 and exp_route
            if bool(pl.supported(probe)) is not exp_sup:
                failures.append((ctx, f"playlists Wi-Fi supportees={pl.supported(probe)} (attendu {exp_sup})"))
        # cible injoignable : repli sur le canal du build
        n += 1
        P.set("dmd_ip", "127.0.0.1:1")
        if T.target_channel() != tc:
            failures.append((f"donnees toolkit={tc} cible injoignable", f"target_channel={T.target_channel()} (attendu repli {tc})"))
    return n


def main():
    maxf = 25
    if "--max-fail" in sys.argv:
        maxf = int(sys.argv[sys.argv.index("--max-fail") + 1])
    failures = []
    with FakeFleet() as fleet:
        try:
            n1 = run_alerts(fleet, failures)
        finally:
            for dv in DEVS.values():
                dv.close()
            DEVS.clear()                      # un 2e appel de main() (mutations) ne doit pas reutiliser des serveurs fermes
        n2 = run_mode9(failures)
        n3 = run_data_channels(fleet, failures)
    total = n1 + n2 + n3
    (HERE / "results_P1.json").write_text(json.dumps({"cas": {"avis": n1, "mode9": n2, "donnees": n3}, "echecs": len(failures), "detail": [{"cas": c, "ecart": e} for c, e in failures[:500]]}, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"[MATRICE P1] {total} cas (avis {n1}, Mode 9 {n2}, donnees {n3}) : {len(failures)} ecart(s)")
    seen = {}
    for c, e in failures:
        key = re.sub(r"toolkit=\w+ |dmd=\S+ |rb=\S+ |scripts_annonce='\d*'|127\.0\.0\.1:\d+", "", e)[:110]
        seen.setdefault(key, []).append(c)
    for key, cs in list(seen.items())[:maxf]:
        print(f" - {key}   ({len(cs)} cas ; ex. {cs[0]})")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
