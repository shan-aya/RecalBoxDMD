"""Tests hors interface du moteur « themes » (theme_sync) : extraction fidele de la logique du Mode 12 + etats lisibles + plan."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import theme_logos as tl
import theme_sync as ts

MAN = {"pipeline": tl.PIPELINE_VERSION, "themes": {
    "bounitos-midnight": {"version": "3.1", "packaged_from": "hub"},
    "recalbox-next": {"version": "2026-11-16", "packaged_from": "rb"},
    "serviettzky-neoretro": {"version": "1.2"},
}}


def row(state, detail="", rb=True, rb_version=None, hub_version=None, **kw):
    return {"state": state, "detail": detail, "rb": rb, "hub": hub_version is not None, "rb_version": rb_version, "hub_version": hub_version, "sd": None, **kw}


def mark(rows, man=MAN):
    ts.mark_package_equivalents(rows, man, tl)
    return rows


class Equivalents(unittest.TestCase):
    def test_nouveau_meme_version_telechargement(self):
        r = mark({"bounitos-midnight": row("NOUVEAU", "installe sur la Recalbox, jamais converti", rb_version="3.1")})["bounitos-midnight"]
        self.assertTrue(r["pkg"])
        self.assertEqual(r["detail"], "disponible dans le paquet GitHub (téléchargement rapide)")

    def test_maj_rendu_meme_version_telechargement(self):
        r = mark({"bounitos-midnight": row("MAJ", "rendu v20 -> v21", rb_version="3.1")})["bounitos-midnight"]
        self.assertTrue(r["pkg"])
        self.assertTrue(r["detail"].startswith("paquet GitHub : rendu v20") and r["detail"].endswith("(téléchargement)"))

    def test_logos_modifies_sur_la_recalbox_conversion(self):
        r = mark({"bounitos-midnight": row("MAJ", "logos modifies sur la Recalbox depuis la conversion", rb_version="3.1")})["bounitos-midnight"]
        self.assertFalse(r["pkg"])

    def test_version_differente_conversion(self):
        r = mark({"bounitos-midnight": row("NOUVEAU", rb_version="3.2")})["bounitos-midnight"]
        self.assertFalse(r["pkg"])

    def test_theme_absent_du_paquet_perso_ou_patron_conversion(self):
        r = mark({"mon-theme-perso": row("NOUVEAU", rb_version="1.0")})["mon-theme-perso"]
        self.assertFalse(r["pkg"])

    def test_paquet_plus_ancien_que_le_moteur_conversion(self):
        old = dict(MAN, pipeline=tl.PIPELINE_VERSION - 1)
        r = mark({"bounitos-midnight": row("NOUVEAU", rb_version="3.1")}, old)["bounitos-midnight"]
        self.assertFalse(r["pkg"])

    def test_deja_a_jour_ou_erreur_ignores(self):
        rows = mark({"bounitos-midnight": row("A JOUR", rb_version="3.1"), "serviettzky-neoretro": row("ERREUR", rb_version="1.2")})
        self.assertFalse(rows["bounitos-midnight"]["pkg"])
        self.assertFalse(rows["serviettzky-neoretro"]["pkg"])

    def test_sans_copie_recalbox_version_du_hub(self):
        r = mark({"bounitos-midnight": row("NOUVEAU", rb=False, hub_version="3.1")})["bounitos-midnight"]
        self.assertTrue(r["pkg"])

    def test_pipeline_du_paquet_illisible(self):
        self.assertEqual(ts.package_pipeline({"pipeline": "x"}), 0)
        self.assertEqual(ts.package_pipeline(None), 0)


class AlphaDefault(unittest.TestCase):
    def test_seulement_le_theme_par_defaut_issu_d_une_alpha(self):
        self.assertTrue(ts.is_alpha_default("recalbox-next", MAN, tl.theme_dir_name))
        self.assertFalse(ts.is_alpha_default("bounitos-midnight", MAN, tl.theme_dir_name))
        self.assertFalse(ts.is_alpha_default("recalbox-next", {"themes": {"recalbox-next": {"packaged_from": "hub"}}}, tl.theme_dir_name))
        self.assertFalse(ts.is_alpha_default("recalbox-next", None, tl.theme_dir_name))


class EtatsLisibles(unittest.TestCase):
    def test_correspondance(self):
        self.assertEqual(ts.user_state(row("A JOUR")), ts.ON_DMD)
        self.assertEqual(ts.user_state(row("NOUVEAU")), ts.TO_SEND)
        self.assertEqual(ts.user_state(row("MAJ", "rendu v20 -> v21")), ts.UPDATE)
        self.assertEqual(ts.user_state(row("DIFFERENT")), ts.UPDATE)
        self.assertEqual(ts.user_state(row("SANS LOGOS")), ts.NO_LOGOS)
        self.assertEqual(ts.user_state(row("ERREUR")), ts.ERROR)
        self.assertEqual(ts.user_state(None), ts.UPDATE)

    def test_theme_de_la_recalbox_perime_prime_sur_le_reste(self):
        d = "à mettre à jour sur la Recalbox (gestionnaire de thèmes) : v1.5 -> v1.6"
        for st in ("NOUVEAU", "MAJ", "A JOUR"):
            self.assertEqual(ts.user_state(row(st, d)), ts.RB_UPDATE, st)

    def test_texte_partage_avec_check_status(self):
        src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "theme_logos.py"), encoding="utf-8").read()
        self.assertIn(ts._RB_OUTDATED_PREFIX, src)       # si le texte change dans theme_logos, l'etat « a mettre a jour sur la Recalbox » ne serait plus reconnu


class Plan(unittest.TestCase):
    def test_plans(self):
        self.assertEqual(ts.plan_for(row("NOUVEAU", pkg=True)), ts.PLAN_DOWNLOAD)
        self.assertEqual(ts.plan_for(row("NOUVEAU", pkg=False)), ts.PLAN_CONVERT)
        self.assertEqual(ts.plan_for(row("MAJ"), default_theme_row=True), ts.PLAN_DEFAULT)
        self.assertEqual(ts.plan_for(row("SANS LOGOS")), ts.PLAN_NONE)
        self.assertEqual(ts.plan_for(row("ERREUR"), default_theme_row=True), ts.PLAN_NONE)

class FenetreDuMode12(unittest.TestCase):
    """La fenetre du Mode 12 delegue a theme_sync : meme resultat qu'avant l'extraction."""

    def setUp(self):
        try:
            import RecalBoxDMD_theme_logos_gui as L
        except Exception as e:  # tkinter absent
            self.skipTest(f"fenetre non importable : {e}")
        self.L = L

    def test_mark_package_equivalents_delegue(self):
        import types
        me = types.SimpleNamespace(pkg_manifest=MAN, tl=tl)
        rows = {"bounitos-midnight": row("NOUVEAU", rb_version="3.1"), "perso": row("NOUVEAU", rb_version="1.0")}
        self.L.ThemeLogosWindow._mark_package_equivalents(me, rows)
        self.assertTrue(rows["bounitos-midnight"]["pkg"])
        self.assertFalse(rows["perso"]["pkg"])

    def test_is_alpha_default_delegue_et_exige_une_sd(self):
        import types
        me = types.SimpleNamespace(pkg_manifest=MAN, tl=tl, tkmod=types.SimpleNamespace(DEFAULT_THEME="recalbox-next"), on_sd=True)
        self.assertTrue(self.L.ThemeLogosWindow._is_alpha_default(me, "recalbox-next"))
        me.on_sd = False
        self.assertFalse(self.L.ThemeLogosWindow._is_alpha_default(me, "recalbox-next"))
        me.on_sd = True
        self.assertFalse(self.L.ThemeLogosWindow._is_alpha_default(me, "bounitos-midnight"))

class SansCible(unittest.TestCase):
    """Ni carte SD du DMD ni Pi : l'etat sur le DMD est INCONNU (les etats NOUVEAU / MAJ ne comparent qu'au dossier de travail, vide)."""

    def test_etat_inconnu_sans_cible(self):
        for st in ("NOUVEAU", "MAJ", "A JOUR", "DIFFERENT"):
            self.assertEqual(ts.user_state(row(st), target_ok=False), ts.NO_TARGET, st)

    def test_ce_qui_ne_depend_pas_de_la_cible_reste_affiche(self):
        d = "à mettre à jour sur la Recalbox (gestionnaire de thèmes) : v1.5 -> v1.6"
        self.assertEqual(ts.user_state(row("MAJ", d), target_ok=False), ts.RB_UPDATE)
        self.assertEqual(ts.user_state(row("SANS LOGOS"), target_ok=False), ts.NO_LOGOS)
        self.assertEqual(ts.user_state(row("ERREUR"), target_ok=False), ts.ERROR)

    def test_pas_de_plan_sans_cible(self):
        self.assertEqual(ts.plan_for(row("NOUVEAU", pkg=True), target_ok=False), ts.PLAN_NONE)
        self.assertEqual(ts.plan_for(row("NOUVEAU", pkg=True), target_ok=True), ts.PLAN_DOWNLOAD)

    def test_defaut_avec_cible_inchange(self):
        self.assertEqual(ts.user_state(row("NOUVEAU")), ts.TO_SEND)


if __name__ == "__main__":
    unittest.main()
