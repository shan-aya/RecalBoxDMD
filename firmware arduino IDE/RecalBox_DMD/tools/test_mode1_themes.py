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


def make_gui(rb_names, method="smb", outdated=None, active="bounitos-midnight", refresh_seq=None):
    seen = {}
    ui = GUI._get_ui_t(types.SimpleNamespace(lang_var=types.SimpleNamespace(get=lambda: "fr"))) if True else {}
    tk = types.SimpleNamespace(
        fetch_theme_package_manifest=lambda *a, **k: MAN,
        list_package_themes=lambda man: [{"name": n, "version": e["version"], "size_mb": 3.0, "variants": {}} for n, e in sorted(man["themes"].items())],
        list_recalbox_themes=lambda host: (rb_names, method),
        match_recalbox_themes_to_package=T.match_recalbox_themes_to_package,
        read_recalbox_active_theme=lambda host: active,
        _package_theme_name=T._package_theme_name,
        compare_sd_with_theme_package=lambda *a, **k: [],
        DEFAULT_THEME="recalbox-next", LOGOS_REELS_THEME="logos-reels", system_theme_names=lambda: ["recalbox-next", "recalbox-240p"],
    )

    def pick(intro, items, pre, extra="", refresh=False):
        seen.update(intro=intro, items=dict(items), pre=set(pre), extra=extra, refresh=refresh)
        return refresh_seq.pop(0) if refresh_seq else ["bounitos-midnight"]

    me = types.SimpleNamespace(
        _get_ui_t=lambda: ui, tkmod=tk, lang_var=types.SimpleNamespace(get=lambda: "fr"),
        _busy_call=lambda msgs, fn, *a: fn(*a), _themed_info=lambda *a: None, _find_dmd_sd_root=lambda: None,
        _rb_outdated_map=lambda target, names: outdated or {}, _pick_themes_dialog=pick, _systems_image_lang="fr")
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


if __name__ == "__main__":
    unittest.main()
