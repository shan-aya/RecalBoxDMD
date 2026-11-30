# -*- coding: utf-8 -*-
"""Test de l'application REELLE : le controle « version Recalbox / medias scrapes » (echantillon des jeux, v170) du Mode 1 s'applique aussi aux modes 3 et 18 de l'onglet Avance.
Verifie : (1) _check_profile_vs_media propose la bonne version quand les logos sont scrapes selon une autre (et la prend si l'utilisateur accepte) ; (2) ne dit rien quand la version
choisie convient ; (3) « Demarrer » des modes 3 et 18 declenche le controle.
Usage : python test_scrape_profile_check_gui.py"""
import os
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import RecalBoxDMD_prefs as P  # noqa: E402

_tmp = Path(tempfile.mkdtemp())
P.PREFS_FILE = _tmp / "prefs.json"
os.environ["APPDATA"] = str(_tmp)
os.environ["LOCALAPPDATA"] = str(_tmp)
import RecalBoxDMD_GUI as g  # noqa: E402
import RecalBoxDMD_tool as tkm  # noqa: E402

fails = 0


def check(cond, what):
    global fails
    print(("ok     " if cond else "ECHEC  ") + what, file=sys.__stdout__, flush=True)
    if not cond:
        fails += 1


def make_roms(tag, subdir, n=12):
    """dossier ROMs factice : un systeme, n jeux dont le logo est scrape selon le profil (balise `tag`, fichier present)."""
    root = Path(tempfile.mkdtemp())
    sysd = root / "snes"
    (sysd / subdir).mkdir(parents=True)
    games = []
    for i in range(n):
        (sysd / subdir / f"g{i}.png").write_bytes(b"x")
        games.append(f"<game><path>./g{i}.zip</path><name>Jeu {i}</name><{tag}>./{subdir}/g{i}.png</{tag}></game>")
    (sysd / "gamelist.xml").write_text("<gameList>" + "".join(games) + "</gameList>", encoding="utf-8")
    return root, sysd


app = g.RetroBoxLEDGui(tkm, Path(tempfile.mkdtemp()))
tkm.ensure_dependencies = lambda *a, **k: None
asked = []
app._with_wait_dialog = lambda title, msg, fn: fn()                      # pas de fenetre d'attente dans le test
app._themed_yesno = lambda title, msg: (asked.append(msg), True)[1]     # l'utilisateur accepte toujours

# (1) logos scrapes en « 9.x » alors que « 11.x-10.x » est choisi -> proposition de passer a « 9.x », acceptee
root, sysd = make_roms("thumbnail", "media/thumbnails")
app._mode1_profile_var.set("11.x-10.x")
ok = app._check_profile_vs_media(root, [sysd])
check(ok and app._mode1_profile_var.get() == "9.x" and len(asked) == 1, "logos scrapes en 9.x : le controle propose 9.x et la prend (%s)" % app._mode1_profile_var.get())

# (2) la version choisie convient -> aucune question
asked.clear()
root2, sysd2 = make_roms("logo", "media/wheels")
app._mode1_profile_var.set("11.x-10.x")
ok = app._check_profile_vs_media(root2, [sysd2])
check(ok and not asked and app._mode1_profile_var.get() == "11.x-10.x", "version qui convient : aucune question")

# (3) « Demarrer » des modes 3 et 18 declenche le controle ; pas le mode 8 ni le mode 2
calls = []
app._check_profile_vs_media = lambda roms_root, systems: (calls.append(1), False)[1]    # False = l'utilisateur renonce : le demarrage s'arrete la
app._get_roms_root_or_warn = lambda: root2
app._current_systems_selection = lambda r: [sysd2]
for mode, expect in (("3", True), ("18", True)):      # (le mode 8 n'est pas teste ici : son demarrage lancerait la verification reelle)
    calls.clear()
    app.mode_var.set(mode)
    app._p4_ok = True
    try:
        app._on_start_clicked_impl()
    except Exception as e:   # noqa: BLE001
        print("exception mode", mode, type(e).__name__, e, file=sys.__stdout__)
    check(bool(calls) == expect, "mode %s : controle de la version %s" % (mode, "declenche" if expect else "non declenche"))

print("%d echec(s)" % fails, file=sys.__stdout__)
app.root.destroy()
sys.exit(1 if fails else 0)
