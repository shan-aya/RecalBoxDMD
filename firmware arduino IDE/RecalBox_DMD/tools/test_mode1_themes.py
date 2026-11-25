"""Tests hors reseau de la boite « themes » du Mode 1 / Mode 13 : themes de la Recalbox hors depot proposes en conversion locale, versions perimees signalees,
themes sans logo ignores, bouton Actualiser, pipelines qui ne telechargent jamais « tout le paquet » par erreur."""
import os
import sys
import types
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("APPDATA", os.path.join(os.environ.get("TEMP", "."), "rbdmd_test_appdata"))
import theme_logos as tl

try:
    import RecalBoxDMD_GUI as G
    import RecalBoxDMD_tool as T
    GUI = [v for v in vars(G).values() if isinstance(v, type) and hasattr(v, "_choose_repo_themes_once")][0]
except Exception as _e:  # tkinter / dependances absentes
    G = T = None
    _IMPORT_ERR = _e

MAN = {"pipeline": tl.PIPELINE_VERSION, "skipped": {"helmicretro-haigenco": "aucun logo"},
       "themes": {"bounitos-midnight": {"version": "3.1"}, "bounitos-artnpop": {"version": "1.3"}, "recalbox-next": {"version": "x", "packaged_from": "rb"}}}


def make_gui(rb_names, method="smb", outdated=None, active="bounitos-midnight", refresh_seq=None, per_host=None, versions=None):
    """per_host = {hote: (themes, methode, theme actif)} : plusieurs Recalbox ; versions = {(hote, theme): version} pour les themes presents sur plusieurs Recalbox."""
    seen = {}
    ui = GUI._get_ui_t(types.SimpleNamespace(lang_var=types.SimpleNamespace(get=lambda: "fr"))) if True else {}
    tk = types.SimpleNamespace(
        fetch_theme_package_manifest=lambda *a, **k: MAN,
        list_package_themes=lambda man: [{"name": n, "version": e["version"], "size_mb": 3.0, "variants": {}} for n, e in sorted(man["themes"].items())],
        list_recalbox_themes=(lambda host: (per_host[host][0], per_host[host][1])) if per_host else (lambda host: (rb_names, method)),
        split_recalbox_ips=T.split_recalbox_ips, resolve_recalbox_ip=lambda h: {"RECALBOX": "192.168.0.35"}.get(h, h),
        match_recalbox_themes_to_package=T.match_recalbox_themes_to_package,
        read_recalbox_active_theme=(lambda host: per_host[host][2]) if per_host else (lambda host: active),
        _package_theme_name=T._package_theme_name,
        compare_sd_with_theme_package=lambda *a, **k: [],
        DEFAULT_THEME="recalbox-next", LOGOS_REELS_THEME="logos-reels", system_theme_names=lambda: ["recalbox-next", "recalbox-240p"],
    )

    def pick(intro, items, pre, extra="", refresh=False):
        seen.update(intro=intro, items=dict(items), pre=set(pre), extra=extra, refresh=refresh)
        return refresh_seq.pop(0) if refresh_seq else ["bounitos-midnight"]

    calls = []
    me = types.SimpleNamespace(
        _get_ui_t=lambda: ui, tkmod=tk, lang_var=types.SimpleNamespace(get=lambda: "fr"),
        _busy_call=lambda msgs, fn, *a: fn(*a), _themed_info=lambda *a: None, _find_dmd_sd_root=lambda: None,
        _rb_outdated_map=lambda target, names: calls.append((target, list(names))) or (outdated or {}), _pick_themes_dialog=pick, _systems_image_lang="fr",
        _rb_theme_version=lambda host, n: (versions or {}).get((host, n)), outdated_calls=calls)
    me._themes_hosts = lambda primary, extras=None: GUI._themes_hosts(me, primary, extras)
    return me, seen


@unittest.skipIf(G is None, "GUI non importable")
class BoiteThemes(unittest.TestCase):
    def run_choose(self, rb_names, **kw):
        me, seen = make_gui(rb_names, **kw)
        trace = []
        res = GUI._choose_repo_themes_once(me, trace, "1.2.3.4")
        return res, seen, trace, me

    def test_theme_de_la_recalbox_hors_depot_propose_en_conversion(self):
        res, seen, trace, me = self.run_choose(["bounitos-midnight", "mon-theme-perso"])
        self.assertIn("mon-theme-perso", seen["items"])
        self.assertIn("conversion sur votre PC", seen["items"]["mon-theme-perso"])
        self.assertEqual(me._rb_convert_names, {"mon-theme-perso"})
        self.assertEqual(me._rb_convert_host, "1.2.3.4")
        self.assertNotIn("mon-theme-perso", seen["pre"])                     # pas pre-coche (30 s) sauf s'il est actif

    def test_theme_perso_actif_precoche(self):
        res, seen, trace, me = self.run_choose(["bounitos-midnight", "mon-theme-perso"], active="mon-theme-perso")
        self.assertIn("mon-theme-perso", seen["pre"])

    def test_theme_sans_logo_ignore(self):
        res, seen, trace, me = self.run_choose(["bounitos-midnight", "helmicretro-haigenco"])
        self.assertNotIn("helmicretro-haigenco", seen["items"])
        self.assertEqual(me._rb_convert_names, set())
        self.assertTrue(any("sans logo exploitable" in t for t in trace))

    def test_sans_partage_reseau_pas_de_conversion_et_message(self):
        res, seen, trace, me = self.run_choose(["bounitos-midnight", "mon-theme-perso"], method="ssh")
        self.assertNotIn("mon-theme-perso", seen["items"])
        self.assertEqual(me._rb_convert_names, set())
        self.assertIn("mon-theme-perso", seen["extra"])                          # explique pourquoi (partage reseau inaccessible)

    def test_version_perimee_signalee(self):
        res, seen, trace, me = self.run_choose(["bounitos-midnight", "mon-theme-perso"], outdated={"bounitos-midnight": ("3.0", "3.1"), "mon-theme-perso": ("1.0", "1.2")})
        self.assertIn("v3.0 → v3.1", seen["items"]["bounitos-midnight"])
        self.assertIn("v1.0 → v1.2", seen["items"]["mon-theme-perso"])

    def test_bouton_actualiser_propose_quand_la_recalbox_est_connue(self):
        res, seen, trace, me = self.run_choose(["bounitos-midnight"])
        self.assertTrue(seen["refresh"])
        me, seen = make_gui(["bounitos-midnight"])
        GUI._choose_repo_themes_once(me, [], None)
        self.assertFalse(seen["refresh"])                                         # Recalbox non confirmee : pas d'Actualiser

    def test_actualiser_relit_la_recalbox(self):
        me, seen = make_gui(["bounitos-midnight"], refresh_seq=["__refresh__", ["bounitos-midnight"]])
        me._choose_repo_themes_once = lambda trace, target, ignore_sd: GUI._choose_repo_themes_once(me, trace, target, ignore_sd)
        trace = []
        res = GUI._choose_repo_themes(me, trace, "1.2.3.4")
        self.assertEqual(res, ["bounitos-midnight"])
        self.assertTrue(any("Actualiser" in t for t in trace))


@unittest.skipIf(T is None, "outil non importable")
class ConversionHorsDepot(unittest.TestCase):
    def test_sans_noms_ou_sans_hote_ne_fait_rien(self):
        self.assertEqual(T.convert_rb_themes(__import__("pathlib").Path("."), [], "1.2.3.4"), 0)
        self.assertEqual(T.convert_rb_themes(__import__("pathlib").Path("."), ["x"], ""), 0)

    def test_theme_introuvable_ignore_sans_erreur(self):
        import tempfile
        from pathlib import Path
        logs = []
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "systems", "_defaults"))
            self.assertEqual(T.convert_rb_themes(Path(d), ["absent"], "hote-inexistant.invalid", log=logs.append), 0)
        self.assertTrue(any("introuvable" in l for l in logs))

@unittest.skipIf(G is None, "GUI non importable")
class PlusieursRecalbox(unittest.TestCase):
    """Mode 1 / Mode 13 : la Recalbox confirmee + les autres Recalbox du DMD, traitees en UNE seule operation."""

    def choose(self, per_host, versions=None, outdated=None, target="A,B"):
        me, seen = make_gui([], per_host=per_host, versions=versions, outdated=outdated)
        trace = []
        GUI._choose_repo_themes_once(me, trace, target)
        return seen, trace, me

    def test_union_des_themes_et_conversion_depuis_la_recalbox_qui_porte_le_theme(self):
        per = {"A": (["bounitos-midnight", "perso-a"], "smb", "bounitos-midnight"), "B": (["bounitos-artnpop", "perso-b"], "smb", None)}
        seen, trace, me = self.choose(per)
        for n in ("bounitos-midnight", "bounitos-artnpop", "perso-a", "perso-b"):
            self.assertIn(n, seen["items"])
        self.assertEqual(me._rb_convert_hosts, {"perso-a": "A", "perso-b": "B"})                       # chaque theme est converti depuis SA Recalbox
        self.assertEqual(me._rb_convert_names, {"perso-a", "perso-b"})
        self.assertEqual(me._rb_convert_host, "A")
        self.assertIn("4", seen["intro"].replace("(", " ").replace(")", " "))                          # 4 themes installes (union)

    def test_theme_present_sur_deux_recalbox_la_version_la_plus_recente(self):
        per = {"A": (["perso"], "smb", None), "B": (["perso"], "smb", None)}
        seen, trace, me = self.choose(per, versions={("A", "perso"): "1.0", ("B", "perso"): "1.2"})
        self.assertEqual(me._rb_convert_hosts, {"perso": "B"})
        self.assertTrue(any("perso" in t and "plus recente" in t for t in trace))
        seen, trace, me = self.choose(per, versions={("A", "perso"): "1.2", ("B", "perso"): "1.2"})
        self.assertEqual(me._rb_convert_hosts, {"perso": "A"})                                         # egalite : la premiere
        seen, trace, me = self.choose(per, versions={})
        self.assertEqual(me._rb_convert_hosts, {"perso": "A"})                                         # versions illisibles : la premiere

    def test_theme_actif_de_chaque_recalbox_precoche(self):
        per = {"A": (["bounitos-midnight", "perso-a"], "smb", "bounitos-midnight"), "B": (["perso-b"], "smb", "perso-b")}
        seen, trace, me = self.choose(per)
        self.assertIn("bounitos-midnight", seen["pre"])
        self.assertIn("perso-b", seen["pre"])                                                          # le theme actif de la 2e Recalbox aussi
        self.assertNotIn("perso-a", seen["pre"])

    def test_une_recalbox_injoignable_les_autres_restent_lues(self):
        per = {"A": ([], None, None), "B": (["perso-b"], "smb", None)}
        seen, trace, me = self.choose(per)
        self.assertIn("perso-b", seen["items"])
        self.assertTrue(any("Recalbox A" in t and "aucun theme detecte" in t for t in trace))

    def test_versions_perimees_demandees_a_chaque_recalbox_pour_ses_propres_themes(self):
        per = {"A": (["bounitos-midnight", "perso-a"], "smb", None), "B": (["bounitos-artnpop"], "smb", None)}
        seen, trace, me = self.choose(per, outdated={"bounitos-midnight": ("3.0", "3.1")})
        self.assertEqual([(h, sorted(n)) for h, n in me.outdated_calls], [("A", ["bounitos-midnight", "perso-a"]), ("B", ["bounitos-artnpop"])])

    def test_themes_hosts(self):
        me, _ = make_gui([])
        self.assertEqual(GUI._themes_hosts(me, "RECALBOX", ["192.168.0.35", "192.168.0.49"]), "RECALBOX,192.168.0.49")      # l'IP de RECALBOX n'est pas comptee deux fois
        self.assertEqual(GUI._themes_hosts(me, "192.168.0.35", []), "192.168.0.35")
        self.assertIsNone(GUI._themes_hosts(me, None, ["x"]))
        self.assertIsNone(GUI._themes_hosts(me, "", ["x"]))

    def test_conversion_groupee_par_recalbox(self):
        calls = []
        tk = types.SimpleNamespace(convert_rb_themes=lambda sd, names, host: calls.append((host, list(names))))
        me = types.SimpleNamespace(_rb_convert_hosts={"a": "A", "b": "B", "c": "A"}, _rb_convert_host="A")
        GUI._convert_rb_themes_multi(me, tk, "SD", ["a", "b", "c", "z"])
        self.assertEqual(sorted((h, sorted(n)) for h, n in calls), [("A", ["a", "c", "z"]), ("B", ["b"])])     # inconnu : Recalbox par defaut
        calls.clear()
        tk.convert_rb_themes = lambda sd, names, host: (_ for _ in ()).throw(OSError("x"))
        GUI._convert_rb_themes_multi(me, tk, "SD", ["a"])                                                      # une erreur n'interrompt pas la suite (journalisee)

    def test_une_seule_recalbox_comportement_inchange(self):
        seen, trace, me = self.choose({"A": (["perso"], "smb", None)}, target="A")
        self.assertEqual(me._rb_convert_hosts, {"perso": "A"})
        me2, seen2 = make_gui(["perso"])
        GUI._choose_repo_themes_once(me2, [], "1.2.3.4")
        self.assertEqual(me2._rb_convert_hosts, {"perso": "1.2.3.4"})


if __name__ == "__main__":
    unittest.main()