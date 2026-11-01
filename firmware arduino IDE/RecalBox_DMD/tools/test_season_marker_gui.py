"""Test de l'application REELLE (RecalBoxDMD_GUI v146) : cadran 🕒 devant les playlists utilisees par une periode saisonniere (menu de l'onglet Playlist),
nom reel conserve a la selection, avertissement avant la suppression d'une playlist utilisee. Usage : python test_season_marker_gui.py"""
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import RecalBoxDMD_GUI as g  # noqa: E402
import RecalBoxDMD_tool as tkm  # noqa: E402

out_path = HERE.parent / "_season_marker_gui_result.txt"
lines = []
fails = 0


def check(cond, what):
    global fails
    lines.append(("ok     " if cond else "ECHEC  ") + what)
    if not cond:
        fails += 1


MARK = "\U0001F552"
sd = Path(tempfile.mkdtemp())
(sd / "playlists").mkdir()
for n in ("Halloween", "Noel", "Defaut"):
    (sd / "playlists" / f"{n}.txt").write_text("/gifs/x/a.gif\n", encoding="utf-8")
tkm.write_season_rules(sd, [{"fete": "halloween", "start": 0, "end": 0, "playlist": "Halloween", "mode": "excl"}])

app = g.RetroBoxLEDGui(tkm, Path(tempfile.mkdtemp()))
asked = []
app._themed_yesno = lambda title, msg: (asked.append(msg) or True)          # on enregistre les questions posees
app._playlist_log = lambda *a, **k: None
app._playlist_sd_root = sd
app._refresh_playlist_existing_list()
app.root.update()
vals = list(app._playlist_name_combo["values"])
check(vals == ["---", "Defaut", MARK + " Halloween", "Noel"], f"menu : {vals}")

# selection d'une entree marquee : le champ garde le NOM REEL
app._playlist_name_var.set(MARK + " Halloween")
app._on_playlist_selected()
check(app._playlist_name_var.get() == "Halloween", f"champ apres selection : {app._playlist_name_var.get()!r}")

# suppression d'une playlist utilisee : avertissement PUIS confirmation habituelle
app._playlist_name_var.set("Halloween")
app._on_playlist_delete_clicked()
check(len(asked) == 2 and "saisonni" in asked[0].lower() or "seasonal" in asked[0].lower(), f"2 questions posees, la 1re = avertissement : {len(asked)}")
check(not (sd / "playlists" / "Halloween.txt").exists(), "playlist supprimee apres les deux confirmations")
check(vals and "Halloween" not in " ".join(app._playlist_name_combo["values"]), "menu rafraichi sans Halloween")

# suppression d'une playlist NON utilisee : une seule question
asked.clear()
app._playlist_name_var.set("Noel")
app._on_playlist_delete_clicked()
check(len(asked) == 1, f"playlist non saisonniere : 1 seule question ({len(asked)})")

# refus a l'avertissement : rien n'est supprime
(sd / "playlists" / "Halloween.txt").write_text("/gifs/x/a.gif\n", encoding="utf-8")
asked.clear()
app._themed_yesno = lambda title, msg: (asked.append(msg) or False)
app._playlist_name_var.set("Halloween")
app._on_playlist_delete_clicked()
check(len(asked) == 1 and (sd / "playlists" / "Halloween.txt").exists(), "refus a l'avertissement : fichier conserve, 1 question")

# 3 langues : cle presente
for lg in ("fr", "en", "es"):
    check("playlist_delete_seasonal_warn" in g.UI_TRANSLATIONS[lg], f"cle de traduction {lg}")

app.root.destroy()
out_path.write_text("\n".join(lines) + ("\nOK" if not fails else f"\n{fails} echec(s)") + "\n", encoding="utf-8")
sys.exit(1 if fails else 0)
