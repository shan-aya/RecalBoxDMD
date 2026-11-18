"""Tests : le paquet GitHub du theme par defaut (issu d'une Recalbox ALPHA) n'est plus ecrase par une reconversion depuis le hub public (Modes 1 / 13) : python test_theme_package_override.py"""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))

import RecalBoxDMD_tool as tool  # noqa: E402
import theme_logos as tl  # noqa: E402


def _workdir(source: str) -> Path:
    tmp = Path(tempfile.mkdtemp())
    t = tmp / "systems" / "_defaults" / "_themes" / "recalbox-next"
    t.mkdir(parents=True)
    (t / "_source.json").write_text(json.dumps({"source": source, "package_rev": "abc"}), encoding="utf-8")
    (t / "_index.bin").write_bytes(b"\0\0\0\0")
    (tmp / "systems" / "_defaults").mkdir(exist_ok=True)
    return tmp


CAT = [{"folder": "recalbox-next", "version": "2026-02-05-febce03", "license": "CC", "zips": ["u"]}]


class ConvertSystemThemesTest(unittest.TestCase):
    def _run(self, sd, manifest):
        calls = []
        with mock.patch.object(tl, "SYSTEM_THEMES", ["recalbox-next"]), mock.patch.object(tl, "system_catalog", lambda log=None: CAT), \
                mock.patch.object(tl, "known_systems_from_dir", lambda d: set()), \
                mock.patch.object(tl, "open_hub_source", lambda h, log=None: calls.append("open_hub_source") or (_ for _ in ()).throw(RuntimeError("stop"))), \
                mock.patch.object(tool, "fetch_theme_package_manifest", lambda timeout=20: manifest):
            logs = []
            n = tool.convert_system_themes(sd, ["recalbox-next"], log=logs.append)
        return n, calls, logs

    def test_package_from_alpha_recalbox_is_not_overwritten(self):
        sd = _workdir("package")
        n, calls, logs = self._run(sd, {"themes": {"recalbox-next": {"packaged_from": "rb", "rev": "x"}}})
        self.assertEqual((n, calls), (0, []))                       # aucune conversion, le hub n'est meme pas ouvert
        self.assertTrue(any("IGNOREE" in l for l in logs))

    def test_package_from_public_hub_is_still_converted(self):
        sd = _workdir("package")
        n, calls, _logs = self._run(sd, {"themes": {"recalbox-next": {"packaged_from": "hub", "rev": "x"}}})
        self.assertEqual(calls, ["open_hub_source"])                # comportement d'avant : conversion locale tentee

    def test_copy_not_from_the_package_is_converted(self):
        sd = _workdir("hub")                                        # copie deja reconvertie depuis le hub : pas protegee par le test du paquet
        n, calls, _logs = self._run(sd, {"themes": {"recalbox-next": {"packaged_from": "rb", "rev": "x"}}})
        self.assertEqual(calls, ["open_hub_source"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
