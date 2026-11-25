"""Tests hors reseau : le paquet du theme par defaut (rb10 / rb11) suit les Recalbox VISEES ; conflit -> question, choix memorise."""
import sys, os, types, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import RecalBoxDMD_tool as t
import RecalBoxDMD_GUI as g

V = {"192.168.0.35": "10.1.1", "192.168.0.49": "11.0-patron-3.2"}


class Pure(unittest.TestCase):
    def test_une_seule_recalbox(self):
        self.assertEqual(t.theme_profile_conflict(["192.168.0.35"], V), ("rb10", None))
        self.assertEqual(t.theme_profile_conflict(["192.168.0.49"], V), ("rb11", None))

    def test_meme_profil(self):
        v = {"a": "10.0", "b": "10.1.1"}
        self.assertEqual(t.theme_profile_conflict(["a", "b"], v), ("rb10", None))

    def test_aucune_version(self):
        self.assertEqual(t.theme_profile_conflict(["x"], {}), ("", None))

    def test_conflit_puis_choix_memorise(self):
        p, c = t.theme_profile_conflict(["192.168.0.35", "192.168.0.49"], V)
        self.assertEqual(p, "")
        self.assertEqual(c["profiles"], ["rb10", "rb11"])
        self.assertEqual(c["by_host"]["192.168.0.49"], ("11.0-patron-3.2", "rb11"))
        self.assertEqual(t.theme_profile_conflict(["192.168.0.35", "192.168.0.49"], V, "rb11"), ("rb11", None))
        self.assertEqual(t.theme_profile_conflict(["192.168.0.35", "192.168.0.49"], V, "rb99")[0], "")     # choix memorise invalide : on redemande


class Demarrage(unittest.TestCase):
    def test_profil_du_dmd_et_non_du_reglage(self):
        # reglage recalbox_ip = RB2 (11) mais le DMD annonce RB1 (10.x) : l'avis de demarrage suit le DMD
        self.assertEqual(t.startup_theme_profile(["192.168.0.35"], V, None, "192.168.0.49"), "rb10")

    def test_conflit_sans_choix_premiere_recalbox_sans_question(self):
        self.assertEqual(t.startup_theme_profile(["192.168.0.35", "192.168.0.49"], V, None, ""), "rb10")
        self.assertEqual(t.startup_theme_profile(["192.168.0.49", "192.168.0.35"], V, None, ""), "rb11")
        self.assertEqual(t.startup_theme_profile(["192.168.0.35", "192.168.0.49"], V, "rb11", ""), "rb11")

    def test_dmd_illisible_repli_sur_le_reglage(self):
        self.assertEqual(t.startup_theme_profile(["10.9.9.9"], V, None, "192.168.0.49"), "rb11")
        self.assertEqual(t.startup_theme_profile([], {}, None, ""), "")


class FakePrefs:
    def __init__(self): self.d = {}
    def get(self, k, default=None): return self.d.get(k, default)
    def set(self, k, v): self.d[k] = v


class Suivi(unittest.TestCase):
    def setUp(self):
        self.old = (g.prefs, t.read_recalbox_versions, t._THEME_PROFILE[0])
        g.prefs = FakePrefs()
        t.read_recalbox_versions = lambda hosts, timeout=4.0: {h: V[h] for h in hosts if h in V}
        t.set_theme_profile(None)
        self.asked = []
        outer = self

        class App:
            tkmod = t
            lang_var = types.SimpleNamespace(get=lambda: "fr")
            root = None
            _PROFILE_ASK = g.RetroBoxLEDGui._PROFILE_ASK
            def _themed_choice(self, title, msg, yes, no):
                outer.asked.append((title, msg, yes, no)); return outer.answer
        self.app = App()
        self.follow = lambda hosts: g.RetroBoxLEDGui._follow_theme_profile(self.app, hosts)
        self.answer = True

    def tearDown(self):
        g.prefs, t.read_recalbox_versions, t._THEME_PROFILE[0] = self.old

    def test_la_recalbox_visee_decide(self):
        self.assertEqual(self.follow(["192.168.0.35"]), "rb10")
        self.assertEqual(t.theme_profile(), "rb10")
        self.assertEqual(self.follow(["192.168.0.49"]), "rb11")
        self.assertEqual(t.theme_profile(), "rb11")
        self.assertEqual(self.asked, [])

    def test_conflit_question_sans_coeur_ni_etoile(self):
        self.answer = True              # « Oui » = profil de la 1re Recalbox (10.x)
        self.assertEqual(self.follow(["192.168.0.35", "192.168.0.49"]), "rb10")
        title, msg, yes, no = self.asked[0]
        self.assertIn("192.168.0.35 : 10.1.1", msg); self.assertIn("192.168.0.49 : 11.0-patron-3.2", msg)
        self.assertEqual((yes, no), ("Recalbox 10.x", "Recalbox 11"))
        for w in ("coeur", "cœur", "étoile", "etoile"):
            self.assertNotIn(w, (title + msg).lower())
        self.assertEqual(g.prefs.get("theme_profile_choice"), {"192.168.0.35,192.168.0.49": "rb10"})
        self.assertEqual(self.follow(["192.168.0.49", "192.168.0.35"]), "rb10")      # memorise : plus de question, meme groupe dans un autre ordre
        self.assertEqual(len(self.asked), 1)

    def test_conflit_choix_de_l_autre(self):
        self.answer = False
        self.assertEqual(self.follow(["192.168.0.35", "192.168.0.49"]), "rb11")
        self.assertEqual(t.theme_profile(), "rb11")

    def test_aucune_recalbox_lisible_profil_inchange(self):
        t.set_theme_profile("rb10")
        self.assertEqual(self.follow(["10.9.9.9"]), "")
        self.assertEqual(t.theme_profile(), "rb10")


if __name__ == "__main__":
    unittest.main()

