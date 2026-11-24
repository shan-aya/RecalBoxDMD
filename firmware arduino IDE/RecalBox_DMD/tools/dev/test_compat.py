# -*- coding: utf-8 -*-
"""Tests AUTOMATIQUES de la couche de compatibilite du toolkit (DEV_RULES.md) : profils Recalbox, canaux acceptes, promotion, scripts du Mode 9, retour en arriere,
avis par DMD (probleme + solution), badge, grisage par capacite. HORS LIGNE (aucun reseau, aucun materiel) : les donnees sont simulees.

Usage (Python du build, avec tkinter / markdown / paramiko) :  python dev/test_compat.py            depuis le dossier tools/
Les tests de la fenetre sont ignores si le GUI ne s'importe pas (dependances absentes)."""
import os
import sys
import tempfile
import types
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(TOOLS))
_iso = tempfile.mkdtemp(prefix="tkcompat_")
os.environ["APPDATA"] = _iso
os.environ["LOCALAPPDATA"] = _iso
import RecalBoxDMD_prefs as P  # noqa: E402

P.PREFS_FILE = Path(_iso) / "prefs.json"
import RecalBoxDMD_tool as T  # noqa: E402

try:
    import RecalBoxDMD_GUI as G  # noqa: E402
    import tkinter as tk
    GUI = [v for v in vars(G).values() if isinstance(v, type) and hasattr(v, "_on_update_check_result")][0]
    _root = tk.Tk()
    _root.withdraw()
except Exception as _e:   # noqa: BLE001
    G = GUI = _root = None
    print("(tests de fenetre ignores :", type(_e).__name__, _e, ")")

TABLES = (dict(T.PROFILE_OK_CHANNELS), dict(T.PROFILE_SCRIPTS_CHANNEL))


def restore_tables():
    T.PROFILE_OK_CHANNELS.clear(); T.PROFILE_OK_CHANNELS.update(TABLES[0])
    T.PROFILE_SCRIPTS_CHANNEL.clear(); T.PROFILE_SCRIPTS_CHANNEL.update(TABLES[1])


class Profiles(unittest.TestCase):
    def tearDown(self):
        restore_tables()

    def test_profil_par_version_majeure(self):
        for v, p in (("10.1.1", "rb10"), ("10.0.7", "rb10"), ("11.0", "rb11"), ("11.0-patron-3.2", "rb11"), ("11.0-patron-1-alpha-4", "rb11"), ("12.0", "rb11"), ("", ""), ("abc", "")):
            self.assertEqual(T.recalbox_profile_of(v), p, v)

    def test_prerelease_n_est_que_maturite(self):
        self.assertTrue(T.recalbox_is_prerelease("11.0-patron-3.2"))
        self.assertFalse(T.recalbox_is_prerelease("11.0"))
        self.assertEqual(T.recalbox_profile_of("11.0"), T.recalbox_profile_of("11.0-patron-3.2"))   # 11.0 STABLE = meme profil que la patron

    def test_matrice_des_ecarts(self):
        m = T.recalbox_channel_mismatch
        self.assertEqual(m("10.1.1", "stable", "stable"), {})
        self.assertEqual(m("11.0-patron-3.2", "alpha", "alpha"), {})
        self.assertEqual(m("11.0", "alpha", "alpha"), {})                              # RB 11 STABLE : un DMD alpha est correct
        self.assertEqual(m("10.1.1", "stable", "alpha")["who"], "toolkit")
        self.assertEqual(m("11.0-patron-3.2", "stable", "alpha")["who"], "dmd")
        self.assertEqual(m("11.0-patron-3.2", "stable", "stable")["who"], "both")
        self.assertEqual(m("11.0-patron-3.2", "stable", "stable")["want"], "alpha")
        self.assertEqual(m("", "stable", "alpha"), {})                                  # version illisible : aucun avis

    def test_promotion_bascule_deux_tables(self):
        self.assertTrue(T.recalbox_channel_mismatch("11.0", "stable", "stable"))        # avant la promotion
        T.PROFILE_OK_CHANNELS["rb11"] = ("stable", "alpha")
        T.PROFILE_SCRIPTS_CHANNEL["rb11"] = "stable"
        self.assertEqual(T.recalbox_channel_mismatch("11.0", "stable", "stable"), {})   # apres
        self.assertEqual(T.recalbox_channel_mismatch("11.0", "alpha", "alpha"), {})     # l'alpha reste accepte
        self.assertEqual(T.recalbox_channel_of("11.0"), "stable")


class Mode9(unittest.TestCase):
    def setUp(self):
        self.o = (T.read_recalbox_version, T.read_installed_scripts_bundle, T.fetch_scripts_bundle)

    def tearDown(self):
        T.read_recalbox_version, T.read_installed_scripts_bundle, T.fetch_scripts_bundle = self.o
        restore_tables()

    def pf(self, ver, inst, tgt):
        T.read_recalbox_version = lambda h, t=4.0: ver
        T.read_installed_scripts_bundle = lambda h, t=5.0: inst
        T.fetch_scripts_bundle = lambda ch=None, timeout=10: tgt if ch in ("alpha", "stable") else None
        return T.mode9_preflight("x")

    def test_scripts_suivent_le_profil(self):
        self.assertEqual(self.pf("11.0-patron-3.2", 10, 11)["scripts_channel"], "alpha")
        self.assertEqual(self.pf("10.1.1", 10, 10)["scripts_channel"], "stable")
        self.assertEqual(self.pf("", 10, 10)["scripts_channel"], T.ACTIVE_CHANNEL)

    def test_retour_en_arriere_detecte(self):
        self.assertTrue(self.pf("11.0-patron-3.2", 12, 11)["downgrade"])
        self.assertFalse(self.pf("11.0-patron-3.2", 11, 11)["downgrade"])
        self.assertFalse(self.pf("11.0-patron-3.2", 10, 11)["downgrade"])
        self.assertFalse(self.pf("11.0-patron-3.2", None, 11)["downgrade"])            # lot installe illisible : pas de blocage

    def test_branche_des_scripts(self):
        T.set_scripts_channel("stable"); self.assertEqual(T.scripts_branch(), "main")
        T.set_scripts_channel("alpha"); self.assertEqual(T.scripts_branch(), "alpha")
        T.set_scripts_channel(None); self.assertEqual(T.scripts_branch(), T.channel_cfg()["branch"])


@unittest.skipIf(GUI is None, "GUI non importable")
class Avis(unittest.TestCase):
    def run_avis(self, dmds, rbv, toolkit="alpha", sc="11", fw="4.33", pi="3.96", themes_pkg=None, themes_seen=""):
        T.ACTIVE_CHANNEL = toolkit
        for k in ("update_fw_seen", "update_pi_seen", "update_notified_toolkit", "quotes_rev_seen", "quotes_comm_rev_seen"):
            P.set(k, "")
        P.set("themes_pkg_seen", themes_seen)
        f = types.SimpleNamespace(root=_root, tkmod=T, lang_var=types.SimpleNamespace(get=lambda: "fr"), _open_dmd_update_window=lambda: None, _open_quotes_window=lambda **k: None,
                                  _compat_info=None, _dmds_cache=[], _custom_page_btns={})
        f._update_compat_badge = lambda n: setattr(f, "badge", n)
        f._refresh_capability_gates = lambda: None
        f.badge = None
        G.TOOLKIT_RELEASE_VERSION = "177102"
        man = {"stable": {"version": "4.25", "pi": "3.85", "scripts": "10"}, "alpha": {"version": fw, "pi": pi, "scripts": sc}}
        res = {"toolkit_latest": "177102", "toolkit_newer": False, "toolkit_url": "u", "firmware_latest": fw, "pi_latest": pi, "scripts_latest": sc, "quotes_latest": None, "community_latest": None, "themes_pkg": themes_pkg,
               "installer_url": "i", "dmds": dmds, "dmd": dmds[0] if dmds else None, "rb_versions": rbv, "chan_man": man}
        GUI._on_update_check_result(f, res)
        return f

    @staticmethod
    def dmd(ip, ch, ver, pi=False, scripts="11", rbs=("1.1.1.1",)):
        return {"ip": ip, "channel": ch, "version": ver, "is_pi": pi, "scripts": scripts, "rb_age": 100, "rb_ips": list(rbs), "rb_active": rbs[0], "caps": {"game_gifs": ch == "alpha"}}

    def tearDown(self):
        T.ACTIVE_CHANNEL = "alpha"
        restore_tables()

    def test_theme_mis_a_jour_propose_le_mode_12(self):
        import json
        ok = self.dmd("a", "alpha", "4.33")
        rbv = {"1.1.1.1": "11.0-patron-3.2"}
        f = self.run_avis([ok], rbv, themes_pkg={"bounitos-midnight": "r2", "airdream-mukashi": "r1"}, themes_seen=json.dumps({"bounitos-midnight": "r1", "airdream-mukashi": "r1"}))
        self.assertEqual(f.badge, 1)
        self.assertIn("bounitos-midnight", f._compat_info["text"])
        self.assertNotIn("airdream-mukashi", f._compat_info["text"])                       # inchange : pas cite
        self.assertIn("Ouvrir le Mode 12 (thèmes)", f._compat_info["labels"])
        f._compat_info["commit"]()                                                          # l'avis a ete vu : memorise, plus d'avis ensuite
        f = self.run_avis([ok], rbv, themes_pkg={"bounitos-midnight": "r2", "airdream-mukashi": "r1"}, themes_seen=P.get("themes_pkg_seen"))
        self.assertEqual(f.badge, 0)

    def test_theme_premier_lancement_silencieux_puis_nouveau_theme_ignore(self):
        import json
        ok = self.dmd("a", "alpha", "4.33")
        rbv = {"1.1.1.1": "11.0-patron-3.2"}
        f = self.run_avis([ok], rbv, themes_pkg={"a": "r1"}, themes_seen="")
        self.assertEqual(f.badge, 0)                                                        # pas de reference : aucun avis sur tout le paquet
        self.assertEqual(json.loads(P.get("themes_pkg_seen")), {"a": "r1"})                 # ... mais reference memorisee
        f = self.run_avis([ok], rbv, themes_pkg={"a": "r1", "nouveau": "r1"}, themes_seen=json.dumps({"a": "r1"}))
        self.assertEqual(f.badge, 0)                                                        # theme AJOUTE : pas une mise a jour

    def test_tout_compatible_aucun_badge(self):
        f = self.run_avis([self.dmd("a", "alpha", "4.33")], {"1.1.1.1": "11.0-patron-3.2"})
        self.assertEqual(f.badge, 0)
        self.assertIsNone(f._compat_info)

    def test_esp32_stable_avec_rb11_et_toolkit_alpha(self):
        f = self.run_avis([self.dmd("a", "stable", "4.25")], {"1.1.1.1": "11.0-patron-3.2"})
        self.assertEqual(f.badge, 2)
        txt, labs = f._compat_info["text"], f._compat_info["labels"]
        self.assertIn("Télécharger la boîte à outils STABLE", labs)                        # solution du probleme « toolkit / firmware »
        self.assertTrue(any("Réglages du DMD" in x for x in labs))                          # solution du probleme « Recalbox / firmware »
        self.assertEqual(txt.count("→ Solution"), 2)                                       # chaque probleme est suivi de SA solution
        self.assertIn("[DMD ESP32 a]", txt)                                                # la cible est nommee

    def test_rb10_dmd_stable_toolkit_stable_ok(self):
        f = self.run_avis([self.dmd("a", "stable", "4.25", scripts="10")], {"1.1.1.1": "10.1.1"}, toolkit="stable", sc="10")
        self.assertEqual(f.badge, 0)

    def test_rb11_stable_dmd_alpha_ok_et_promotion(self):
        f = self.run_avis([self.dmd("a", "alpha", "4.33")], {"1.1.1.1": "11.0"})
        self.assertEqual(f.badge, 0)                                                       # RB 11.0 STABLE + DMD alpha : correct
        f = self.run_avis([self.dmd("a", "stable", "4.25")], {"1.1.1.1": "11.0"}, toolkit="stable")
        self.assertGreaterEqual(f.badge, 1)                                                # avant promotion : DMD stable + RB 11 = probleme
        T.PROFILE_OK_CHANNELS["rb11"] = ("stable", "alpha")
        f = self.run_avis([self.dmd("a", "stable", "4.25")], {"1.1.1.1": "11.0"}, toolkit="stable")
        self.assertEqual(f.badge, 0)                                                       # apres promotion : plus de probleme

    def test_deux_dmd_un_seul_en_probleme(self):
        f = self.run_avis([self.dmd("a", "stable", "4.25"), self.dmd("p", "alpha", "3.96", pi=True)], {"1.1.1.1": "11.0-patron-3.2"})
        self.assertIn("[DMD ESP32 a]", f._compat_info["text"])
        self.assertNotIn("[DMD Pi p]", f._compat_info["text"])                             # le Pi alpha est coherent : pas d'avis pour lui

    def test_scripts_perimes_nomme_la_recalbox(self):
        f = self.run_avis([self.dmd("p", "alpha", "3.96", pi=True, scripts="10", rbs=("9.9.9.9",))], {"9.9.9.9": "11.0-patron-3.2"})
        self.assertIn("9.9.9.9", f._compat_info["text"])
        self.assertIn("Mode 9", f._compat_info["text"])

    def test_recalbox_illisible_aucune_conclusion(self):
        f = self.run_avis([self.dmd("a", "alpha", "4.33")], {})                            # SSH KO : on ne conclut pas sur la Recalbox
        self.assertEqual(f.badge, 0)


class ImpactCheck(unittest.TestCase):
    """Le garde-fou lui-meme : il doit nommer la PLUS PETITE fonction touchee, ignorer l'en-tete et les commentaires, et classer les zones."""
    SRC = "# en-tete\n# v1 historique\n\nX = 1\n\n\nclass K:\n    def a(self):\n        return 1\n\n    def b(self):\n        # commentaire\n        return 2\n\n\ndef f():\n    return 3\n"

    def setUp(self):
        sys.path.insert(0, str(TOOLS / "dev"))
        import impact_check as IC
        self.IC = IC

    def test_plus_petit_noeud(self):
        self.assertEqual(self.IC.symbols_touched(self.SRC, [(9, 9)]), {"a"})          # une methode, pas toute sa classe K
        self.assertEqual(self.IC.symbols_touched(self.SRC, [(16, 16)]), {"f"})
        self.assertEqual(self.IC.symbols_touched(self.SRC, [(4, 4)]), {"X"})

    def test_entete_et_commentaires_ignores(self):
        self.assertEqual(self.IC.symbols_touched(self.SRC, [(1, 2)]), set())          # historique des versions
        self.assertEqual(self.IC.symbols_touched(self.SRC, [(12, 12)]), set())        # ligne de commentaire

    def test_zones(self):
        z = self.IC.zone_of("RecalBoxDMD_tool.py", {"mode9_preflight", "autre_fonction"})
        self.assertEqual(sorted(z), ["common", "compat"])
        self.assertEqual(list(self.IC.zone_of("RecalBoxDMD_game_gifs_gui.py", set())), ["experimental"])

    def test_promotion_est_une_zone_a_part(self):
        self.assertEqual(list(self.IC.zone_of("RecalBoxDMD_tool.py", {"FEATURE_MATURITY"})), ["promotion"])      # retirer une etiquette exige « Scope: promotion » ou common
        self.assertIn("promotion", self.IC.REG["covers"]["promotion"])
        self.assertNotIn("promotion", self.IC.REG["covers"]["compat"])

    def test_scope_declare(self):
        self.assertEqual(self.IC.declared_scope("msg\n\nScope: compat\n\nCo-Authored-By: x"), "compat")
        self.assertEqual(self.IC.declared_scope("pas de scope"), "")


class Maturite(unittest.TestCase):
    """Etiquette de maturite PAR FONCTION : visible en pre-release, masquee en release stable, jamais de case utilisateur."""

    def setUp(self):
        self.old = (T.ACTIVE_CHANNEL, dict(T.FEATURE_MATURITY), list(sys.argv), os.environ.pop("RECALBOXDMD_EXPERIMENTAL", None))

    def tearDown(self):
        T.ACTIVE_CHANNEL = self.old[0]
        T.FEATURE_MATURITY.clear(); T.FEATURE_MATURITY.update(self.old[1])
        sys.argv[:] = self.old[2]
        os.environ.pop("RECALBOXDMD_EXPERIMENTAL", None)
        if self.old[3] is not None:
            os.environ["RECALBOXDMD_EXPERIMENTAL"] = self.old[3]

    def test_pre_release_montre_release_masque(self):
        T.FEATURE_MATURITY["f_test"] = "experimental"
        T.ACTIVE_CHANNEL = "alpha"; self.assertTrue(T.feature_visible("f_test"))
        T.ACTIVE_CHANNEL = "stable"; self.assertFalse(T.feature_visible("f_test"))

    def test_fonction_validee_ou_inconnue_toujours_visible(self):
        T.ACTIVE_CHANNEL = "stable"
        self.assertTrue(T.feature_visible("fonction_qui_n_existe_pas"))                   # pas d'etiquette = validee
        T.FEATURE_MATURITY["f_ok"] = "validated"; self.assertTrue(T.feature_visible("f_ok"))

    def test_promotion_retire_l_etiquette(self):
        T.ACTIVE_CHANNEL = "stable"
        T.FEATURE_MATURITY["f_test"] = "experimental"; self.assertFalse(T.feature_visible("f_test"))
        del T.FEATURE_MATURITY["f_test"]; self.assertTrue(T.feature_visible("f_test"))

    def test_override_developpeur(self):
        T.ACTIVE_CHANNEL = "stable"; T.FEATURE_MATURITY["f_test"] = "experimental"
        os.environ["RECALBOXDMD_EXPERIMENTAL"] = "1"; self.assertTrue(T.feature_visible("f_test"))
        os.environ.pop("RECALBOXDMD_EXPERIMENTAL"); self.assertFalse(T.feature_visible("f_test"))
        sys.argv.append("--experimental"); self.assertTrue(T.feature_visible("f_test"))

    def test_registre_valide(self):
        for k, v in T.FEATURE_MATURITY.items():
            self.assertIn(v, ("experimental", "validated"), k)
        self.assertEqual(T.FEATURE_MATURITY.get("custom_logos_tab"), "experimental")      # l'onglet Personnalisation n'est PAS encore promu

    @unittest.skipIf(GUI is None, "GUI non importable")
    def test_plus_de_case_utilisateur(self):
        self.assertFalse(hasattr(GUI, "_on_experimental_toggled"))
        self.assertFalse(hasattr(G, "_experimental_enabled"))


@unittest.skipIf(GUI is None, "GUI non importable")
class Capacites(unittest.TestCase):
    def test_cap_inconnue_ne_grise_jamais(self):
        f = types.SimpleNamespace(_dmds_cache=[], _target_is_pi=lambda: False)
        ok, d = GUI._cap_for_target(f, "game_gifs")
        self.assertIsNone(ok)

    def test_cap_par_cible(self):
        dm = [{"ip": "e", "is_pi": False, "caps": {"game_gifs": False}}, {"ip": "p", "is_pi": True, "caps": {"game_gifs": True}}]
        for pi, want in ((False, False), (True, True)):
            f = types.SimpleNamespace(_dmds_cache=dm, _target_is_pi=lambda pi=pi: pi)
            self.assertEqual(GUI._cap_for_target(f, "game_gifs")[0], want)


class PlaylistsWifi(unittest.TestCase):
    """Capacite « playlists par Wi-Fi d'un Pi » : version >= 3.92 ET route presente (sonde) ; reseau muet = on s'en tient a la version."""

    def setUp(self):
        import pi_playlist as pl
        self.pl, self.old = pl, pl.route_exists

    def tearDown(self):
        self.pl.route_exists = self.old

    def test_combinaisons(self):
        info = {"is_pi": True, "ip": "x", "version": "3.98"}
        self.pl.route_exists = lambda ip, *a, **k: True;  self.assertTrue(self.pl.supported(info))
        self.pl.route_exists = lambda ip, *a, **k: False; self.assertFalse(self.pl.supported(info))     # numero recent MAIS route absente (demon stable plus recent qu'un alpha)
        self.pl.route_exists = lambda ip, *a, **k: None;  self.assertTrue(self.pl.supported(info))      # Pi muet : on suit la version
        self.pl.route_exists = lambda ip, *a, **k: True
        self.assertFalse(self.pl.supported({"is_pi": True, "ip": "x", "version": "3.87"}))              # trop ancien : pas meme de sonde
        self.assertFalse(self.pl.supported({"is_pi": False, "ip": "x", "version": "4.30"}))             # ESP32 : autre chemin (carte SD)

    def test_mention_alpha_dans_les_trois_langues(self):
        if GUI is None:
            self.skipTest("GUI non importable")
        for lg in ("fr", "en", "es"):
            self.assertIn("ALPHA", GUI._PL_PI_MSG[lg]["old"], lg)


@unittest.skipIf(GUI is None, "GUI non importable")
class GrisageAlpha(unittest.TestCase):
    def mk(self, caps_gifs):
        f = types.SimpleNamespace(
            _custom_page_btns={"gifs": tk.Radiobutton(_root, text="Gestion des GIFs des jeux")}, _custom_page=tk.StringVar(value="logos"), _show_custom_page=lambda: None,
            _dmds_cache=[{"ip": "10.0.0.5", "is_pi": False, "version": "4.27", "caps": {"game_gifs": caps_gifs}}], _target_is_pi=lambda: False,
            lang_var=types.SimpleNamespace(get=lambda: "fr"))
        f._cap_for_target = lambda cap: GUI._cap_for_target(f, cap)
        return f

    def test_grise_avec_mention_alpha(self):
        f = self.mk(False)
        GUI._refresh_capability_gates(f)
        b = f._custom_page_btns["gifs"]
        self.assertEqual(str(b.cget("state")), "normal")                                  # v198 : bouton CLIQUABLE (plus de texte rouge permanent)
        self.assertTrue(b.cget("text").endswith("[ALPHA]"))
        self.assertIn("ALPHA", f._gifs_why)                                               # la raison dit que c'est une fonction d'un firmware alpha
        self.assertIn("10.0.0.5", f._gifs_why)
        self.assertIsNone(getattr(f, "_cap_gifs_lbl", None))                              # aucun texte permanent
        f._dmds_cache[0]["caps"]["game_gifs"] = True                                      # la cible annonce la capacite : bouton retabli, mention retiree
        GUI._refresh_capability_gates(f)
        self.assertEqual(str(b.cget("state")), "normal")
        self.assertEqual(b.cget("text"), "Gestion des GIFs des jeux")
        self.assertIsNone(f._gifs_why)

    def test_clic_sur_alpha_explique_sans_ouvrir_la_page(self):
        f = self.mk(False)
        f.root, f._game_gifs_win, f._custom_tab = _root, None, None
        f._custom_pages = {"logos": tk.Frame(_root), "gifs": tk.Frame(_root)}
        GUI._refresh_capability_gates(f)
        shown = []
        mb = sys.modules[GUI.__module__].messagebox
        real = mb.showinfo
        mb.showinfo = lambda title, msg, **k: shown.append((title, msg))
        try:
            f._custom_page.set("gifs")                                                   # clic sur le bouton [ALPHA]
            GUI._show_custom_page(f)
        finally:
            mb.showinfo = real
        self.assertEqual(len(shown), 1)
        self.assertIn("ALPHA", shown[0][1])
        self.assertEqual(f._custom_page.get(), "logos")                                  # la page des GIFs n'est PAS ouverte


class PaquetThemesParProfil(unittest.TestCase):
    """Paquet de logos de themes par PROFIL Recalbox (2026-11-24) : `_themes` = rb10, `_themes_rb11` = surcharge rb11 ; reseau simule."""
    BASE = {"generated": "g", "themes": {"recalbox-next": {"rev": "old", "files": ["a.raw565", "namco23.raw565"]}, "autre": {"rev": "x", "files": ["b.raw565"]}}}
    OVER = {"generated": "g2", "themes": {"recalbox-next": {"rev": "new", "files": ["a.raw565", "namcos23.raw565"]}}}

    def setUp(self):
        self._active = T.ACTIVE_CHANNEL
        T.set_theme_profile(None)

    def tearDown(self):
        T.ACTIVE_CHANNEL = self._active
        T.set_theme_profile(None)

    def _fetch(self, profile, overlay_ok=True):
        import json
        from unittest import mock
        asked = []

        class R:
            def __init__(s, d): s.d = d
            def __enter__(s): return s
            def __exit__(s, *a): return False
            def read(s): return json.dumps(s.d).encode("utf-8")

        def fake(req, timeout=0):
            asked.append(req.full_url)
            if "/_themes_rb11/" in req.full_url:
                if not overlay_ok:
                    raise OSError("hors ligne")
                return R(self.OVER)
            return R(self.BASE)
        T.set_theme_profile(profile)
        with mock.patch("urllib.request.urlopen", fake):
            return T.fetch_theme_package_manifest(), asked

    def test_profil_effectif_et_repli_sur_le_canal_du_build(self):
        T.ACTIVE_CHANNEL = "stable"
        self.assertEqual(T.theme_profile(), "rb10")
        T.ACTIVE_CHANNEL = "alpha"
        self.assertEqual(T.theme_profile(), "rb11")                     # cible inconnue + build alpha
        T.set_theme_profile("rb10")
        self.assertEqual(T.theme_profile(), "rb10")                     # la cible connue l'emporte sur le canal du build
        T.set_theme_profile("n'importe quoi")
        self.assertEqual(T.theme_profile(), "rb11")                     # valeur invalide = pas d'avis

    def test_profil_de_la_recalbox_active(self):
        v = {"192.168.0.35": "11.0-patron-3.3", "192.168.0.40": "10.1.1"}
        self.assertEqual(T.theme_profile_for(v, "192.168.0.35"), "rb11")
        self.assertEqual(T.theme_profile_for(v, "192.168.0.40"), "rb10")
        self.assertEqual(T.theme_profile_for(v, "192.168.0.99,192.168.0.40"), "rb10")   # 1re adresse dont la version est lue
        self.assertEqual(T.theme_profile_for(v, "192.168.0.99"), "")                      # version non lue : repli canal du build
        self.assertEqual(T.theme_profile_for({}, "192.168.0.35"), "")
        self.assertEqual(T.theme_profile_for(v, ""), "")                                  # aucune Recalbox active : on ne devine pas

    def test_rb10_ne_lit_que_le_paquet_rb10(self):
        man, asked = self._fetch("rb10")
        self.assertEqual(len(asked), 1)
        self.assertNotIn("/_themes_rb11/", asked[0])
        self.assertEqual(man["themes"]["recalbox-next"]["files"], ["a.raw565", "namco23.raw565"])
        self.assertEqual(T.theme_entry_base(man["themes"]["recalbox-next"]), T.GITHUB_THEMES_RAW_BASE)    # aucun `_base` : adresse du paquet rb10

    def test_rb11_surcharge_seulement_les_themes_listes(self):
        man, asked = self._fetch("rb11")
        self.assertEqual(len(asked), 2)
        rn, autre = man["themes"]["recalbox-next"], man["themes"]["autre"]
        self.assertEqual(rn["files"], ["a.raw565", "namcos23.raw565"])
        self.assertEqual(T.theme_entry_base(rn), T.GITHUB_THEMES_RB11_RAW_BASE)
        self.assertEqual(autre["files"], ["b.raw565"])                                       # theme absent de la surcharge : paquet rb10
        self.assertEqual(T.theme_entry_base(autre), T.GITHUB_THEMES_RAW_BASE)
        self.assertEqual(man["generated"], "g")                                              # les cles du manifeste de base sont conservees

    def test_rb11_surcharge_injoignable_retombe_sur_le_paquet_rb10(self):
        man, _ = self._fetch("rb11", overlay_ok=False)
        self.assertEqual(man["themes"]["recalbox-next"]["files"], ["a.raw565", "namco23.raw565"])
        self.assertEqual(T.theme_entry_base(man["themes"]["recalbox-next"]), T.GITHUB_THEMES_RAW_BASE)

    # --- fausse MAJ « hub 1.0 -> 2026-02-05-febce03 » du theme par defaut (constatee le 2026-11-24 sur le Pi) ---
    def test_theme_par_defaut_a_la_revision_du_paquet_n_est_plus_une_maj_hub(self):
        m = {"state": "MAJ", "detail": "hub 1.0 -> 2026-02-05-febce03", "rb": False}
        r = {"theme": "recalbox-next", "state": "A JOUR", "default": True, "sd_version": "1.0", "pkg_version": "1.0"}
        st, why = T.merge_package_state(m, r)
        self.assertEqual(st, "A JOUR")
        self.assertIn("paquet GitHub", why)

    def test_autres_causes_de_maj_conservees(self):
        r = {"state": "A JOUR", "default": True, "sd_version": "1.0"}
        for detail in ("rendu v18 -> v21", "langue/region des logos ['en'] -> ['fr']", "version inconnue (copie manuelle)"):
            self.assertIsNone(T.merge_package_state({"state": "MAJ", "detail": detail, "rb": False}, r), detail)

    def test_pas_de_passage_a_jour_hors_theme_par_defaut_ni_copie_recalbox(self):
        m = {"state": "MAJ", "detail": "hub 1.0 -> 1.1", "rb": False}
        self.assertIsNone(T.merge_package_state(m, {"state": "A JOUR", "default": False, "sd_version": "1.0"}))     # un autre theme : la version du hub fait foi
        self.assertIsNone(T.merge_package_state(dict(m, rb=True), {"state": "A JOUR", "default": True, "sd_version": "1.0"}))   # la Recalbox est la reference
        self.assertIsNone(T.merge_package_state(None, {"state": "A JOUR", "default": True}))

    def test_copie_plus_ancienne_que_le_paquet_reste_une_maj(self):
        r = {"state": "MAJ", "default": True, "detail": "thème par défaut mis à jour : à retélécharger depuis GitHub"}
        self.assertEqual(T.merge_package_state({"state": "A JOUR", "detail": "x", "rb": False}, r), ("MAJ", r["detail"]))
        r2 = {"state": "INCONNU", "default": False, "detail": "version inconnue"}
        self.assertEqual(T.merge_package_state({"state": "SANS LOGOS", "detail": "x", "rb": False}, r2), ("MAJ", "paquet GitHub : version inconnue"))

    def test_fusion_ne_modifie_pas_ses_entrees(self):
        import copy
        b, o = copy.deepcopy(self.BASE), copy.deepcopy(self.OVER)
        T.merge_theme_manifests(b, o)
        self.assertEqual((b, o), (self.BASE, self.OVER))
        self.assertEqual(T.merge_theme_manifests(None, None)["themes"], {})


if __name__ == "__main__":
    unittest.main(verbosity=1)
