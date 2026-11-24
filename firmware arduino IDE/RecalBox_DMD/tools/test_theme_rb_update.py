"""Tests hors reseau : comparaison de version des themes INSTALLES sur la Recalbox (lecture seule).

rb_outdated (theme_logos) : copie de la Recalbox plus ancienne que la derniere version publiee.
rb_patron_latest_versions (outil) : la version des themes patron est demandee A LA RECALBOX (SSH) ; le toolkit ne lit ni n'envoie jamais la cle.
"""
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import theme_logos as tl
import RecalBoxDMD_tool as T

PATRON_URL = "https://media.recalbox.com/hub-patron/-/raw/main/x-patron/x.zip"
FREE_URL = "https://media.recalbox.com/hub/-/raw/main/x-free/x.zip"


def make_theme(base, name, version=None, installed_from=None):
    d = os.path.join(base, name)
    os.makedirs(d)
    with open(os.path.join(d, "theme.xml"), "w", encoding="utf-8") as f:
        f.write('<theme version="%s"/>' % version if version else "<theme/>")
    if installed_from:
        with open(os.path.join(d, ".installedFrom"), "w", encoding="utf-8") as f:
            f.write(installed_from)


class RbOutdated(unittest.TestCase):
    def test_versions(self):
        with tempfile.TemporaryDirectory() as b:
            make_theme(b, "ancien", "1.5")
            make_theme(b, "meme", "1.0")
            make_theme(b, "plus_recent_que_le_hub", "2.0")
            make_theme(b, "sans_version")
            make_theme(b, "inconnu_du_hub", "1.0")
            latest = {"ancien": "1.6", "meme": "1", "plus_recent_que_le_hub": "1.4", "sans_version": "3.0"}
            self.assertEqual(tl.rb_outdated(b, os.listdir(b), latest), {"ancien": ("1.5", "1.6")})      # 1.0 == 1 ; hub en retard ignore ; version illisible ignoree

    def test_installed_from(self):
        with tempfile.TemporaryDirectory() as b:
            make_theme(b, "a", "1.0", FREE_URL)
            make_theme(b, "b", "1.0")
            self.assertEqual(tl.rb_installed_from(b, "a"), FREE_URL)
            self.assertIsNone(tl.rb_installed_from(b, "b"))            # copie manuelle


class FakeSsh:
    def __init__(self, descriptor):
        self.cmds, self.descriptor, self.closed = [], descriptor, False

    def exec_command(self, cmd, timeout=None):
        self.cmds.append(cmd)
        out = mock.Mock()
        out.read.return_value = self.descriptor.encode("utf-8")
        return None, out, None

    def close(self):
        self.closed = True


class PatronLatest(unittest.TestCase):
    def run_query(self, themes, descriptor='{"name":"X","version":2.7}'):
        fake = FakeSsh(descriptor)
        with tempfile.TemporaryDirectory() as b:
            for n, (v, u) in themes.items():
                make_theme(b, n, v, u)
            with mock.patch.object(T, "_ssh_connect_recalbox", return_value=fake) as conn:
                res = T.rb_patron_latest_versions("1.2.3.4", b, log=lambda *a: None)
        return res, fake, conn

    def test_cle_jamais_manipulee_par_le_toolkit(self):
        res, fake, _ = self.run_query({"x-patron": ("2.5", PATRON_URL)})
        self.assertEqual(res, {"x-patron": "2.7"})
        self.assertEqual(len(fake.cmds), 1)
        cmd = fake.cmds[0]
        self.assertIn("grep '^patron.privatekey=' /recalbox/share/system/recalbox.conf", cmd)      # la cle est lue PAR LE SHELL de la Recalbox
        self.assertIn("Authorization: Bearer $K", cmd)                                               # jamais une valeur litterale
        self.assertIn("/hub-patron/-/raw/main/x-patron/descriptor.json", cmd)
        self.assertTrue(fake.closed)

    def test_theme_gratuit_ou_manuel_pas_de_ssh(self):
        res, fake, conn = self.run_query({"x-free": ("1.0", FREE_URL), "manuel": ("1.0", None)})
        self.assertEqual(res, {})
        conn.assert_not_called()                                                                     # aucun theme patron : aucune connexion

    def test_adresse_suspecte_refusee(self):
        for bad in ("https://evil.example.com/hub-patron/-/raw/main/x/x.zip",
                    "https://media.recalbox.com/hub-patron/-/raw/main/x;rm -rf ~/x.zip",
                    "http://media.recalbox.com/hub-patron/-/raw/main/x/x.zip"):
            res, fake, conn = self.run_query({"x": ("1.0", bad)})
            self.assertEqual(res, {}, bad)
            conn.assert_not_called()

    def test_cle_refusee_reponse_vide(self):
        res, _, _ = self.run_query({"x-patron": ("2.5", PATRON_URL)}, descriptor="")
        self.assertEqual(res, {})                                                                    # non patron : rien, sans erreur

    def test_ssh_impossible(self):
        with tempfile.TemporaryDirectory() as b:
            make_theme(b, "x-patron", "2.5", PATRON_URL)
            with mock.patch.object(T, "_ssh_connect_recalbox", return_value=None):
                self.assertEqual(T.rb_patron_latest_versions("1.2.3.4", b, log=lambda *a: None), {})


if __name__ == "__main__":
    unittest.main()
