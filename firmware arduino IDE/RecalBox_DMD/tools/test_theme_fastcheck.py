"""Tests hors reseau : verification RAPIDE de la page Themes (un theme a la version du paquet GitHub n'est pas analyse logo par logo) et fusion de plusieurs Recalbox."""
import json
import os
import sys
import tempfile
import types
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import theme_logos as tl
import theme_sync as ts


def make_rb(base, themes):
    rb = os.path.join(base, "themes")
    for name, ver in themes.items():
        os.makedirs(os.path.join(rb, name))
        with open(os.path.join(rb, name, "theme.xml"), "w", encoding="utf-8") as f:
            f.write('<theme version="%s"/>' % ver)
    return rb


def man(pipeline=None, skipped=None, **versions):
    return {"pipeline": tl.PIPELINE_VERSION if pipeline is None else pipeline, "skipped": skipped or {}, "themes": {k.replace("_", "-"): {"version": v} for k, v in versions.items()}}


class VerificationRapide(unittest.TestCase):
    def run_check(self, themes, manifest, local=None):
        scanned = []
        with tempfile.TemporaryDirectory() as d:
            rb = make_rb(d, themes)
            out = os.path.join(d, "out")
            os.makedirs(out)
            for name, src in (local or {}).items():
                os.makedirs(os.path.join(out, name))
                with open(os.path.join(out, name, "_source.json"), "w", encoding="utf-8") as f:
                    json.dump({"source": src, "pipeline": tl.PIPELINE_VERSION, "hub_version": themes.get(name), "prefer": [], "signature": "old"}, f)
            prog = []
            with mock.patch.object(tl, "DirSource", lambda p: types.SimpleNamespace(path=p)), \
                    mock.patch.object(tl, "find_logos", lambda src, known=None, prefer=(): (scanned.append(os.path.basename(src.path)) or {"x": 1}, {})), \
                    mock.patch.object(tl, "logo_signature", lambda logos, src: "sig"):
                rows = tl.check_status(out, rb, False, {}, log=lambda *a: None, package=manifest, progress=lambda d_, t, n: prog.append((d_, t, n)))
        return rows, sorted(scanned), prog

    def test_meme_version_que_le_paquet_pas_d_analyse(self):
        rows, scanned, prog = self.run_check({"t-same": "1.0", "t-diff": "2.0"}, man(t_same="1.0", t_diff="1.0"))
        self.assertEqual(scanned, ["t-diff"])                                                     # seul le theme a version differente est analyse
        st = {r[0]: r[1] for r in rows}
        self.assertEqual(st["t-same"], "NOUVEAU")                                                 # jamais converti : disponible dans le paquet
        self.assertEqual(len(prog), 2)                                                            # la progression compte aussi les themes non analyses
        self.assertEqual(prog[-1][:2], (2, 2))

    def test_theme_ignore_par_le_paquet_est_analyse(self):
        rows, scanned, _ = self.run_check({"t-skip": "1.0"}, man(skipped={"t-skip": "aucun logo"}, t_skip="1.0"))
        self.assertEqual(scanned, ["t-skip"])

    def test_converti_depuis_la_recalbox_ou_le_hub_est_analyse(self):
        for src in ("rb", "hub"):
            rows, scanned, _ = self.run_check({"t-same": "1.0"}, man(t_same="1.0"), local={"t-same": src})
            self.assertEqual(scanned, ["t-same"], src)                                          # sa signature doit etre comparee a la copie installee

    def test_copie_du_paquet_a_jour_sans_analyse(self):
        rows, scanned, _ = self.run_check({"t-same": "1.0"}, man(t_same="1.0"), local={"t-same": "package"})
        self.assertEqual(scanned, [])
        self.assertEqual(rows[0][1], "A JOUR")

    def test_paquet_plus_ancien_que_le_moteur_tout_est_analyse(self):
        rows, scanned, _ = self.run_check({"t-same": "1.0"}, man(pipeline=tl.PIPELINE_VERSION - 1, t_same="1.0"))
        self.assertEqual(scanned, ["t-same"])

    def test_sans_manifeste_comportement_d_avant(self):
        rows, scanned, _ = self.run_check({"t-same": "1.0"}, None)
        self.assertEqual(scanned, ["t-same"])


class PlusieursRecalbox(unittest.TestCase):
    def rows(self, **kw):
        return [(f, "NOUVEAU", "installe", v, "rb") for f, v in kw.items()]

    def test_la_copie_la_plus_recente_est_retenue(self):
        a, b = r"\\A\share\themes", r"\\B\share\themes"
        out, root_of, conflicts = ts.merge_rb_rows([(a, self.rows(midnight="3.0", seul_a="1.0")), (b, self.rows(midnight="3.1", seul_b="2.0"))], tl.version_newer)
        self.assertEqual(root_of, {"midnight": b, "seul_a": a, "seul_b": b})
        self.assertEqual({r[0]: r[3] for r in out}, {"midnight": "3.1", "seul_a": "1.0", "seul_b": "2.0"})
        self.assertEqual([(f, c) for f, _l, c in conflicts], [("midnight", b)])

    def test_egalite_premiere_recalbox_et_pas_de_conflit(self):
        a, b = r"\\A\share\themes", r"\\B\share\themes"
        out, root_of, conflicts = ts.merge_rb_rows([(a, self.rows(t="1.0")), (b, self.rows(t="1.0"))], tl.version_newer)
        self.assertEqual(root_of["t"], a)
        self.assertEqual(conflicts, [])

    def test_lignes_hub_gardees_une_fois(self):
        hub = [("t", "NOUVEAU", "jamais converti", "1.0", "hub")]
        out, _r, _c = ts.merge_rb_rows([("a", hub + self.rows(t="1.0")), ("b", hub + self.rows(t="1.0"))], tl.version_newer)
        self.assertEqual([r[4] for r in out].count("hub"), 1)
        self.assertEqual([r[4] for r in out].count("rb"), 1)

    def test_aucune_recalbox_seulement_le_hub(self):
        out, root_of, conflicts = ts.merge_rb_rows([(None, [("t", "NOUVEAU", "x", "1.0", "hub")])], tl.version_newer)
        self.assertEqual(len(out), 1)
        self.assertEqual((root_of, conflicts), ({}, []))

    def test_version_inconnue_ne_remplace_pas_une_version_connue(self):
        out, root_of, _c = ts.merge_rb_rows([("a", self.rows(t="1.0")), ("b", self.rows(t=None))], tl.version_newer)
        self.assertEqual(root_of["t"], "a")


if __name__ == "__main__":
    unittest.main()
