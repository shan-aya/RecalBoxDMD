"""Tests hors reseau de la gestion du DMD dans la page « Themes » : themes « sur le DMD seulement », themes ni installes ni presents ignores, tailles, suppression (carte SD et Pi)."""
import os
import sys
import tempfile
import types
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import theme_logos as tl
import theme_sync as ts

try:
    import RecalBoxDMD_theme_logos_gui as L
    W = L.ThemeLogosWindow
except Exception as _e:
    L = W = None


def make_dmd(base, themes):
    """<base>/systems/_defaults/_themes/<theme>/ avec des logos (+ marqueurs) ; themes = {nom: [fichiers]}"""
    tdir = Path(base) / "systems" / "_defaults" / "_themes"
    for name, files in themes.items():
        (tdir / name).mkdir(parents=True, exist_ok=True)
        for f in files:
            (tdir / name / f).write_bytes(b"x" * 1000)
    return tdir


def window(tdir, pi=None, tkmod=None, sd_root=None):
    me = types.SimpleNamespace(
        on_sd=True, pi=pi, out_root=tdir, tl=tl, sd_root=sd_root or str(Path(tdir).parent.parent.parent) + "\\", tkmod=tkmod or types.SimpleNamespace(DEFAULT_THEME="recalbox-next"),
        tr=W.__init__.__globals__["T"]["fr"], work_root=Path(tdir).parent / "_work", MARKERS=W.MARKERS, _NAME_OK=W._NAME_OK, posted=[], logs=[], _elsewhere={}, _rb_unreachable=[])
    me._post = lambda *a: me.posted.append(a)
    me._log = lambda s: me.logs.append(str(s))
    me._pending_dir = lambda: me.work_root / "_pending"
    me._dmd_theme_dirs = lambda: W._dmd_theme_dirs(me)
    me._dir_mb = lambda n: W._dir_mb(me, n)
    me._delete_sd = lambda d: W._delete_sd(me, d)
    me._delete_pi = lambda d: W._delete_pi(me, d)
    return me


def row(rb=True, state="NOUVEAU"):
    return {"state": state, "detail": "", "rb": rb, "hub": not rb, "hub_version": None, "sd": None, "pkg": False, "variants_txt": ""}


@unittest.skipIf(W is None, "fenetre non importable")
class ThemesSurLeDmd(unittest.TestCase):
    def test_lignes_sur_le_dmd_seulement(self):
        with tempfile.TemporaryDirectory() as d:
            tdir = make_dmd(d, {"rb-theme": ["a.raw565", "_index.bin"], "orphelin": ["a.raw565", "b.raw565"], "ancien-hub": ["a.raw565"], "logos-reels": ["a.raw565"],
                                "_pending": ["x.json"], "vide": ["_source.json"]})
            me = window(tdir)
            merged = {"rb-theme": row(True), "ancien-hub": row(False), "inutile-hub": row(False), "recalbox-next": row(False), "recalbox-240p": row(False)}
            W._add_dmd_rows(me, merged)
            self.assertEqual(sorted(merged), ["ancien-hub", "orphelin", "rb-theme", "recalbox-next"])       # 240p (non present) et themes du hub non installes : masques
            self.assertTrue(merged["orphelin"]["dmd_only"] and merged["ancien-hub"]["dmd_only"])           # present sur le DMD, sur aucune Recalbox
            self.assertFalse(merged["rb-theme"].get("dmd_only"))
            self.assertFalse(merged["recalbox-next"].get("dmd_only"))                                       # theme par defaut : toujours liste, jamais « seulement DMD »
            self.assertAlmostEqual(merged["orphelin"]["size_mb"], 0.002, places=4)                           # 2 fichiers de 1000 octets
            self.assertNotIn("logos-reels", merged)
            self.assertNotIn("_pending", merged)
            self.assertNotIn("vide", merged)                                                                # dossier sans logos : pas un theme du DMD
            self.assertEqual(ts.user_state(merged["orphelin"]), ts.DMD_ONLY)
            self.assertEqual(ts.plan_for(merged["orphelin"]), ts.PLAN_NONE)

    def test_sans_cible_le_dossier_de_travail_n_est_pas_le_dmd(self):
        with tempfile.TemporaryDirectory() as d:
            tdir = make_dmd(d, {"copie-de-travail": ["a.raw565"]})
            me = window(tdir)
            me.on_sd = False
            merged = {"rb-theme": row(True), "inutile-hub": row(False)}
            W._add_dmd_rows(me, merged)
            self.assertEqual(sorted(merged), ["rb-theme"])

    def test_pi_taille_inconnue(self):
        with tempfile.TemporaryDirectory() as d:
            tdir = make_dmd(d, {"t": ["_pi.raw565"]})
            me = window(tdir, pi={"ip": "1.2.3.4"})
            merged = {}
            W._add_dmd_rows(me, merged)
            self.assertIsNone(merged["t"]["size_mb"])

    def test_suppression_carte_sd(self):
        with tempfile.TemporaryDirectory() as d:
            tdir = make_dmd(d, {"a": ["x.raw565", "_index.bin"], "b": ["y.raw565"]})
            me = window(tdir)
            (me.work_root / "_pending").mkdir(parents=True)
            (me.work_root / "_pending" / "a.json").write_text("{}")
            (me.work_root / "a").mkdir()
            W._delete_worker(me, ["a"])
            self.assertFalse((tdir / "a").exists())
            self.assertTrue((tdir / "b").exists())                                                          # les autres themes ne sont pas touches
            self.assertFalse((me.work_root / "_pending" / "a.json").exists())
            self.assertFalse((me.work_root / "a").exists())
            self.assertEqual(me.posted[-1], ("recheck",))

    def test_suppression_refuse_les_noms_dangereux(self):
        with tempfile.TemporaryDirectory() as d:
            tdir = make_dmd(d, {"a": ["x.raw565"]})
            me = window(tdir)
            for bad in ("..", ".", "../x", "a/b", "", "a b"):
                W._delete_worker(me, [bad])
            self.assertTrue((tdir / "a").exists())
            self.assertTrue(Path(d, "systems", "_defaults").exists())
            self.assertTrue(any("ÉCHEC" in l for l in me.logs))

    def test_suppression_pi_marqueurs_d_abord(self):
        calls, http = [], []
        files = {"_themes/t": {"dirs": ["l_fr"], "files": [{"n": "a.raw565"}, {"n": "_index.bin"}, {"n": "_source.json"}, {"n": "_package.json"}]},
                 "_themes/t/l_fr": {"dirs": [], "files": [{"n": "b.raw565"}, {"n": "_index.bin"}]}}
        tk_ = types.SimpleNamespace(pi_defaults_list=lambda ip, rel: files.get(rel), pi_defaults_delete=lambda ip, rel, n: calls.append((rel, n)) or True,
                                    _dmd_http=lambda ip, path, method, t: http.append(path))
        with tempfile.TemporaryDirectory() as d:
            tdir = make_dmd(d, {"t": ["_pi.raw565"]})
            me = window(tdir, pi={"ip": "1.2.3.4"}, tkmod=tk_)
            W._delete_pi(me, "t")
            order = [n for _r, n in calls]
            self.assertEqual(len(calls), 6)
            self.assertEqual(set(order[:2]), {"_source.json", "_package.json"})                               # marqueurs d'abord : jamais un theme a moitie supprime declare a jour
            self.assertEqual(set(order[2:4]), {"_index.bin"})
            self.assertIn("/reels-refresh", http)
            self.assertFalse((tdir / "t").exists())                                                           # image legere du Pi mise a jour

    def test_suppression_pi_echec_signale(self):
        tk_ = types.SimpleNamespace(pi_defaults_list=lambda ip, rel: {"dirs": [], "files": [{"n": "a.raw565"}]}, pi_defaults_delete=lambda ip, rel, n: False, _dmd_http=lambda *a: "")
        with tempfile.TemporaryDirectory() as d:
            tdir = make_dmd(d, {"t": ["_pi.raw565"]})
            me = window(tdir, pi={"ip": "1.2.3.4"}, tkmod=tk_)
            with self.assertRaises(RuntimeError):
                W._delete_pi(me, "t")
            tk_.pi_defaults_list = lambda ip, rel: None
            with self.assertRaises(RuntimeError):
                W._delete_pi(me, "t")                                                                         # Pi injoignable

@unittest.skipIf(W is None, "fenetre non importable")
class RecalboxDuDmdCible(unittest.TestCase):
    """Les Recalbox traitees sont celles du DMD CIBLE (annoncees par lui) ; un theme present sur une autre Recalbox du DMD n'est jamais « sans Recalbox »."""

    def me(self, pi=None, dmds=None, prefs="", target="esp"):
        import RecalBoxDMD_prefs as P
        P.set("recalbox_ip", prefs)
        me = types.SimpleNamespace(pi=pi, gui=types.SimpleNamespace(_dmds_cache=dmds or []), tl=tl, _elsewhere={}, _rb_unreachable=[],
                                   tkmod=types.SimpleNamespace(get_sd_target=lambda: target, split_recalbox_ips=lambda v: [x.strip() for x in str(v).split(",") if x.strip()]))
        me._target_dmd_probe = lambda: W._target_dmd_probe(me)
        me._rb_dmd_hosts = lambda: W._rb_dmd_hosts(me)
        me._rb_host_of = W._rb_host_of
        me._root_of_host = lambda h: rf"\\{h}\share\themes"
        me._rb_default_roots = lambda d=None: W._rb_default_roots(me, d)
        return me

    def test_le_pi_cible_annonce_ses_deux_recalbox(self):
        me = self.me(pi={"ip": "1.1.1.1", "rb_ips": ["192.168.0.49", "192.168.0.35"]}, target="pi")
        self.assertEqual(W._rb_dmd_hosts(me), ["192.168.0.49", "192.168.0.35"])
        self.assertEqual(W._rb_default_roots(me, "RECALBOX"), [r"\\192.168.0.49\share\themes", r"\\192.168.0.35\share\themes"])      # la detectee est ignoree

    def test_esp32_cible_prend_le_dmd_esp32_du_cache_pas_le_pi(self):
        dmds = [{"ip": "p", "is_pi": True, "rb_ips": ["P1", "P2"]}, {"ip": "e", "is_pi": False, "rb_ips": ["E1", "E2"]}]
        self.assertEqual(W._rb_dmd_hosts(self.me(dmds=dmds, target="esp")), ["E1", "E2"])
        self.assertEqual(W._rb_dmd_hosts(self.me(dmds=dmds, target="pi")), ["P1", "P2"])

    def test_reglage_recalbox_ip_complete_sans_doublon(self):
        me = self.me(pi={"ip": "1.1.1.1", "rb_ips": ["A", "B"]}, prefs="B,C", target="pi")
        self.assertEqual(W._rb_dmd_hosts(me), ["A", "B", "C"])

    def test_sans_dmd_ni_reglage_la_recalbox_detectee(self):
        me = self.me()
        self.assertEqual(W._rb_dmd_hosts(me), [])
        self.assertEqual(W._rb_default_roots(me, "RECALBOX"), [r"\\RECALBOX\share\themes"])
        self.assertEqual(W._rb_default_roots(me, None), [])

    def test_autre_recalbox_du_dmd_themes_presents_ailleurs(self):
        with tempfile.TemporaryDirectory() as d:
            sel, other = os.path.join(d, "sel"), os.path.join(d, "autre")
            for base, names in ((sel, ["a"]), (other, ["b", "c"])):
                for n in names:
                    os.makedirs(os.path.join(base, n))
                    Path(base, n, "theme.xml").write_text("<theme/>")
            os.makedirs(os.path.join(other, "sans-theme-xml"))
            me = self.me(prefs=",".join([sel, other, os.path.join(d, "eteinte")]))
            me.tkmod.split_recalbox_ips = lambda v: [x for x in str(v).split(",") if x]
            me._root_of_host = lambda h: h                                     # dans ce test, « hote » = dossier temporaire
            W._scan_other_rbs(me, [sel], [sel])
            self.assertEqual(me._elsewhere, {"b": other, "c": other})                                     # b et c sont sur l'autre Recalbox
            self.assertEqual([os.path.basename(h) for h in me._rb_unreachable], ["eteinte"])             # injoignable : signalee

    def test_present_ailleurs_n_est_pas_sans_recalbox(self):
        with tempfile.TemporaryDirectory() as d:
            tdir = make_dmd(d, {"sur-lautre": ["a.raw565"], "vraiment-orphelin": ["a.raw565"]})
            me = window(tdir)
            me._elsewhere, me._rb_unreachable = {"sur-lautre": "192.168.0.35"}, []
            merged = {}
            W._add_dmd_rows(me, merged)
            self.assertFalse(merged["sur-lautre"].get("dmd_only"))
            self.assertEqual(merged["sur-lautre"]["other_rb"], "192.168.0.35")
            self.assertEqual(ts.user_state(merged["sur-lautre"]), ts.OTHER_RB)
            self.assertEqual(ts.plan_for(merged["sur-lautre"]), ts.PLAN_NONE)
            self.assertTrue(merged["vraiment-orphelin"]["dmd_only"])
            # un theme connu du hub, present sur le DMD, installe sur l'autre Recalbox
            merged2 = {"sur-lautre": row(False)}
            W._add_dmd_rows(me, merged2)
            self.assertEqual(merged2["sur-lautre"]["other_rb"], "192.168.0.35")
            self.assertFalse(merged2["sur-lautre"].get("dmd_only"))


class EtatsDmdSeulement(unittest.TestCase):
    def test_etat(self):
        m = {"state": "SANS LOGOS", "detail": "", "dmd_only": True}
        self.assertEqual(ts.user_state(m), ts.DMD_ONLY)                                                       # prime sur « pas de logos » et sur la cible
        self.assertEqual(ts.user_state(dict(m, state="A JOUR"), target_ok=False), ts.DMD_ONLY)
        self.assertEqual(ts.user_state({"state": "ERREUR", "dmd_only": True}), ts.ERROR)


if __name__ == "__main__":
    unittest.main()
