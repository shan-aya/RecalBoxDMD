# -*- coding: utf-8 -*-
"""Test de l'application REELLE : la pastille de cible (a droite de la ligne des onglets) ne recouvre AUCUN onglet (Aide, Diagnostic...), dans les 3 langues,
sur l'onglet Installation (affichage « Dossier de travail », le plus long) et sur les autres. Usage : python test_tabs_banner_gui.py"""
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
os.environ["LOCALAPPDATA"] = str(_tmp)   # journaux de session isoles (jamais ceux de l'utilisateur)
import RecalBoxDMD_GUI as g  # noqa: E402
import RecalBoxDMD_tool as tkm  # noqa: E402

fails = 0


def check(cond, what):
    global fails
    print(("ok     " if cond else "ECHEC  ") + what, file=sys.__stdout__, flush=True)
    if not cond:
        fails += 1


app = g.RetroBoxLEDGui(tkm, Path(tempfile.mkdtemp()))
app.root.update()
nb = app.nb_top


def last_tab_right() -> int:
    """x du bord droit du dernier onglet (balayage de la ligne des onglets : identify() renvoie « label » sur un onglet, meme recouvert)."""
    right = 0
    for x in range(nb.winfo_width()):
        if nb.identify(x, 10):
            right = x
    return right


for lang in ("fr", "en", "es"):
    app.lang_var.set(lang)
    app._on_language_changed()
    for tab in (app.tab_main, app.tab_playlist, app.tab_diag):
        nb.select(tab)
        for _ in range(8):
            app.root.update()
        if tab is app.tab_main:
            check(not app._target_banner.winfo_ismapped(), f"{lang} / Installation : pastille masquee")
            continue
        bx = app._target_banner.winfo_x()
        check(app._target_banner.winfo_ismapped() and bx >= last_tab_right() + 4, f"{lang} / {nb.tab(tab, 'text')} : pastille x={bx}, dernier onglet jusqu'a x={last_tab_right()}")
app.root.destroy()
print("OK" if not fails else f"{fails} echec(s)", file=sys.__stdout__, flush=True)
sys.exit(1 if fails else 0)
