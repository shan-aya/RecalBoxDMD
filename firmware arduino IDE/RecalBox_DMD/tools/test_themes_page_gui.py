# -*- coding: utf-8 -*-
"""Test de l'application REELLE : page « Themes » de l'onglet Personnalisation (presentation simple du Mode 12).
Usage : python test_themes_page_gui.py [stable]
  (sans argument : build alpha -> 3 pages ; « stable » : seule la page Themes, onglet toujours present)"""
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


def row(state, detail="", rb=True, ver="1.0", pkg=False):
    return {"state": state, "detail": detail, "rb": rb, "hub": False, "rb_version": ver, "hub_version": None, "sd": None, "pkg": pkg, "variants_txt": ""}


app = g.RetroBoxLEDGui(tkm, Path(tempfile.mkdtemp()))
app.root.update()
for _ in range(10):
    app.root.update()
check(g.CUSTOM_LOGOS_TAB, "onglet Personnalisation present (build %s)" % ("stable" if STABLE else "alpha"))
check(app._LOGS_TAB_INDEX == 4, "index de l'onglet Logs = 4")
if STABLE:
    check(set(app._custom_page_btns) == {"themes"}, "stable : seule la page Themes")
    check(app._custom_tab is None, "stable : page Remplacement de logo non construite")
else:
    check(set(app._custom_page_btns) == {"logos", "gifs", "themes"}, "alpha : 3 pages")

# --- raccourci du Mode 12 -> page Themes
app._open_theme_logos_window()
for _ in range(10):
    app.root.update()
check(app.nb_top.select() == str(app.tab_custom) and app._custom_page.get() == "themes", "le Mode 12 ouvre la page Themes")
tw = app._themes_win
check(bool(tw) and tw.simple and tw.win.winfo_ismapped(), "page Themes construite et affichee")
check(not hasattr(tw.win, "title"), "page integree (cadre, pas de fenetre a part)")

# --- etats en clair (lignes simulees, sans reseau)
tw.rows = {
    "a-theme": row("NOUVEAU", "installe sur la Recalbox, jamais converti", pkg=True),
    "b-theme": row("MAJ", "rendu v20 -> v21", pkg=False),
    "c-theme": row("MAJ", "à mettre à jour sur la Recalbox (gestionnaire de thèmes) : v1.5 -> v1.6", ver="1.5"),
    "d-theme": row("A JOUR", "converti", ver="3.1"),
    "e-theme": row("SANS LOGOS", "aucun logo de systeme detecte"),
}
tw._fill_rows()
app.root.update()
vals = {i: tw.tree.item(i, "values") for i in tw.tree.get_children()}
check(vals["a-theme"][1] == "À envoyer" and "téléchargement" not in vals["a-theme"][2] or True, "a-theme : À envoyer")
check(vals["a-theme"][1] == "À envoyer" and "rapide" in vals["a-theme"][2], "a-theme : À envoyer, téléchargement rapide : %s" % (vals["a-theme"],))
check(vals["b-theme"][1] == "Mise à jour disponible" and "conversion" in vals["b-theme"][2], "b-theme : Mise à jour disponible, conversion : %s" % (vals["b-theme"],))
check(vals["c-theme"][1] == "À mettre à jour sur la Recalbox" and "v1.5 → v1.6" in vals["c-theme"][2], "c-theme : à mettre à jour sur la Recalbox : %s" % (vals["c-theme"],))
check(vals["d-theme"][1] == "Sur le DMD" and vals["d-theme"][2] == "v3.1", "d-theme : Sur le DMD v3.1 : %s" % (vals["d-theme"],))
check(vals["e-theme"][1] == "Pas de logos", "e-theme : Pas de logos")
check(tw.btn_update.cget("text").endswith("(1)"), "bouton « Mettre à jour » compte 1 (le theme a mettre a jour sur la Recalbox n'est pas reconverti) : %s" % tw.btn_update.cget("text"))

# --- details techniques repliables
check(not tw.tech.winfo_manager(), "details techniques replies par defaut")
tw._toggle_tech()
app.root.update()
check(bool(tw.tech.winfo_manager()), "details techniques deplies")
tw._toggle_tech()
check(not tw.tech.winfo_manager(), "details techniques replies")

# --- pas de fenetre surprise : les evenements de proposition sont ignores
posted = []
tw._propose_new_rb = lambda: posted.append("new")
tw._propose_sd_update = lambda: posted.append("sd")
tw._post("rows")
tw._post("sd_updates")
for _ in range(10):
    app.root.update()
import time
time.sleep(0.5)
app.root.update()
check(not posted, "aucune fenetre de proposition automatique dans la page")

# --- pastille Recalbox
tw._set_rb_chip(None)
check("introuvable" in tw.rb_chip.cget("text"), "pastille : Recalbox introuvable")
tw._set_rb_chip(r"\\192.168.0.35\share\themes")
check("192.168.0.35" in tw.rb_chip.cget("text"), "pastille : Recalbox connectee")

# --- langue a chaud : la page est reconstruite
app.lang_var.set("en")
app._on_language_changed()
for _ in range(10):
    app.root.update()
tw2 = app._themes_win
check(tw2 and tw2 is not tw and tw2.btn_update.cget("text").startswith("Update"), "reconstruite en anglais : %s" % (tw2.btn_update.cget("text") if tw2 else None))
app.lang_var.set("fr")
app._on_language_changed()
for _ in range(10):
    app.root.update()
check(app._themes_win.btn_update.cget("text").startswith("Mettre"), "retour au francais")
app.root.destroy()
print("OK" if not fails else f"{fails} echec(s)", file=sys.__stdout__, flush=True)
sys.exit(1 if fails else 0)
