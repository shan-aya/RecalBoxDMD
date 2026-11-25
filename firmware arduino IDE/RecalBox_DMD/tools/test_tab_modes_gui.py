# -*- coding: utf-8 -*-
"""Test de l'application REELLE : le mode de l'onglet Avance est memorise / restaure sur l'onglet Avance (par sa reference, pas par son rang), jamais sur Personnalisation.
Usage : python test_tab_modes_gui.py [stable]"""
import os
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
STABLE = len(sys.argv) > 1 and sys.argv[1] == "stable"
os.environ.pop("RECALBOXDMD_EXPERIMENTAL", None)
os.environ["APPDATA"] = os.environ["LOCALAPPDATA"] = tempfile.mkdtemp()
import RecalBoxDMD_tool as tkm  # noqa: E402
if STABLE:
    tkm.BUILD_CHANNEL = tkm.ACTIVE_CHANNEL = "stable"
import RecalBoxDMD_GUI as g  # noqa: E402

fails = 0


def check(cond, what):
    global fails
    print(("ok     " if cond else "ECHEC  ") + what, file=sys.__stdout__, flush=True)
    if not cond:
        fails += 1


app = g.RetroBoxLEDGui(tkm, Path(tempfile.mkdtemp()))


def go(tab):
    app.nb_top.select(tab)
    for _ in range(12):
        app.root.update()


go(app.tab_main)
app.mode_var.set("1")
check(app.nb_top.index(app.tab_advanced) == app.nb_top.index(app.tab_custom) + 1, "Avance est juste apres Personnalisation (rang %d)" % app.nb_top.index(app.tab_advanced))
go(app.tab_custom)
check(app.mode_var.get() == "1", "ouvrir Personnalisation ne change PAS le mode (%s)" % app.mode_var.get())
go(app.tab_advanced)
check(app.mode_var.get() == "2", "premiere ouverture de l'onglet Avance : mode 2 par defaut (%s)" % app.mode_var.get())
app.mode_var.set("3")
go(app.tab_playlist)
go(app.tab_advanced)
check(app.mode_var.get() == "3", "reouverture de l'onglet Avance : le dernier mode est restaure (%s)" % app.mode_var.get())
go(app.tab_custom)
check(app.mode_var.get() == "3", "Personnalisation n'ecrase pas le mode memorise (%s)" % app.mode_var.get())
go(app.tab_main)
check(app.mode_var.get() == "1", "onglet Installation : mode 1")
app.root.destroy()
print("OK" if not fails else f"{fails} echec(s)", file=sys.__stdout__, flush=True)
sys.exit(1 if fails else 0)
