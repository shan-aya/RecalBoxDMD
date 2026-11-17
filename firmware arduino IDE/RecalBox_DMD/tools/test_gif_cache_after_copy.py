"""Cache des GIFs mis a jour SUR LA SD apres la copie d'un pack de GIFs (Mode 11)."""
import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import RecalBoxDMD_GUI as gui  # noqa: E402
import RecalBoxDMD_tool as tool  # noqa: E402


def _gif(p):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(b"GIF89a")


class GifCacheAfterCopyTest(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.sd = Path(self.t.name) / "sd"
        self.work = Path(self.t.name) / "work"
        _gif(self.sd / "gifs" / "perso" / "ancien.gif")          # GIF perso deja sur la SD
        _gif(self.work / "gifs" / "pack" / "nouveau.gif")        # pack copie par le Mode 11
        _gif(self.sd / "gifs" / "pack" / "nouveau.gif")          # ... une fois copie

    def tearDown(self):
        self.t.cleanup()

    def test_cache_lists_old_and_new_gifs_from_the_sd(self):
        done = gui._refresh_gif_cache_after_copy(str(self.sd), self.work, tool)
        self.assertEqual(done, ["cache_master_gifs.dat"])
        txt = (self.sd / "playlists" / "cache_master_gifs.dat").read_text(encoding="utf-8")
        self.assertIn("/gifs/perso/ancien.gif", txt)
        self.assertIn("/gifs/pack/nouveau.gif", txt)

    def test_all_playlist_only_refreshed_when_it_exists(self):
        gui._refresh_gif_cache_after_copy(str(self.sd), self.work, tool)
        self.assertFalse((self.sd / "playlists" / "ALL.txt").exists())
        (self.sd / "playlists" / "ALL.txt").write_text("/gifs/perso/ancien.gif\n", encoding="utf-8")
        done = gui._refresh_gif_cache_after_copy(str(self.sd), self.work, tool)
        self.assertEqual(done, ["cache_master_gifs.dat", "ALL.txt"])
        self.assertIn("/gifs/pack/nouveau.gif", (self.sd / "playlists" / "ALL.txt").read_text(encoding="utf-8"))

    def test_nothing_without_gifs_in_the_work_folder_or_without_work_folder(self):
        empty = Path(self.t.name) / "vide"; empty.mkdir()
        self.assertEqual(gui._refresh_gif_cache_after_copy(str(self.sd), empty, tool), [])
        self.assertEqual(gui._refresh_gif_cache_after_copy(str(self.sd), None, tool), [])
        self.assertFalse((self.sd / "playlists" / "cache_master_gifs.dat").exists())

    def test_never_raises(self):
        class Boom:
            def regenerate_playlist_gifs_cache(self, sd): raise OSError("carte retiree")
        self.assertEqual(gui._refresh_gif_cache_after_copy(str(self.sd), self.work, Boom()), [])


if __name__ == "__main__":
    unittest.main()
