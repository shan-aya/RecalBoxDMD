# -*- coding: utf-8 -*-
"""Test de l'application REELLE (RecalBoxDMD_GUI v160) : le Mode 21 « GIFs du jeu » est declare (radio, 3 langues, categorie « gamelist », descriptif) et « Demarrer »
ouvre la fenetre. Usage : python test_mode21_gui.py (resultats dans ../_mode21_gui_result.txt)."""
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import RecalBoxDMD_GUI as g  # noqa: E402
import RecalBoxDMD_tool as tkm  # noqa: E402

out_path = HERE.parent / "_mode21_gui_result.txt"
lines = []
fails = 0


def check(cond, what):
    global fails
    lines.append(("ok     " if cond else "ECHEC  ") + what)
    if not cond:
        fails += 1


app = g.RetroBoxLEDGui(tkm, Path(tempfile.mkdtemp()))
app.root.update()
check("21" in app._mode_radios_adv, "radio du mode 21 present dans le menu avance")
cats = {k: m for k, _u, m in app._accordion_categories}
check("21" in cats.get("gamelist", []), f"mode 21 dans la categorie gamelist : {cats.get('gamelist')}")
for lang, start in (("fr", "MODE 21"), ("en", "MODE 21"), ("es", "MODO 21")):
    app.lang_var.set(lang)
    app._on_language_changed()
    app.root.update()
    txt = app._mode_radios_adv["21"].cget("text")
    check(txt.startswith(start), f"titre {lang} : {txt!r}")
app.lang_var.set("fr")
app.root.update()
ui = app._get_ui_t()
check("mode21_short_title" in ui, "cle de titre FR")
# « Demarrer » sur le mode 21 : ouvre la fenetre (sans pipeline)
app.mode_var.set("21")
app.root.update()
app._on_start_clicked()
app.root.update()
w = getattr(app, "_game_gifs_win", None)
check(w is not None and w.win.winfo_exists(), "la fenetre GIFs du jeu s'ouvre")
if w is not None:
    check("GIFs" in w.win.title(), f"titre de fenetre : {w.win.title()!r}")
    app._on_start_clicked()          # deuxieme appel : la meme fenetre est reutilisee
    check(app._game_gifs_win is w, "une seule fenetre")
    w._close()
check(not (app._worker and app._worker.is_alive()), "aucun pipeline lance")
app.root.destroy()
out_path.write_text("\n".join(lines) + f"\n{'OK' if not fails else str(fails) + ' echec(s)'}\n", encoding="utf-8")
print("\n".join(lines))
print("OK" if not fails else f"{fails} echec(s)")
sys.exit(1 if fails else 0)
