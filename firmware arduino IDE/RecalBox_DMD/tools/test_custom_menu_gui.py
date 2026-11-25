# -*- coding: utf-8 -*-
"""Test de l'application REELLE : onglet Personnalisation = menu a deux entrees (Remplacement de logo / Gestion des GIFs des jeux), Mode 21 supprime.
Usage : python test_custom_menu_gui.py"""
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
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
check(g.CUSTOM_LOGOS_TAB, "onglet Personnalisation affiche")
check("21" not in app._mode_radios_adv, "Mode 21 supprime du menu avance")
check(all("21" not in m for _k, _u, m in app._accordion_categories), "Mode 21 absent des categories")
check("13" not in app._mode_radios_adv, "Mode 13 supprime du menu avance (remplace par la page Themes)")
check(all("13" not in m for _k, _u, m in app._accordion_categories), "Mode 13 absent des categories")
check(set(app._custom_page_btns) == {"logos", "gifs", "themes"}, "menu : trois entrees (logos, GIFs, themes)")
check(app._custom_tab is not None, "page Remplacement de logo construite")
check(app._game_gifs_win is None, "page GIFs construite a la demande")
for lang, a, b in (("fr", "Remplacement", "Gestion"), ("en", "Logo", "Game GIFs"), ("es", "Reemplazo", "Gestión")):
    app.lang_var.set(lang)
    app._on_language_changed()
    app.root.update()
    check(app._custom_page_btns["logos"].cget("text").startswith(a) and app._custom_page_btns["gifs"].cget("text").startswith(b), f"libelles {lang}")
app.lang_var.set("fr")
app._on_language_changed()
app.nb_top.select(app.tab_custom)
app.root.update()
app._custom_page.set("gifs")
app._show_custom_page()
app.root.update()
w = app._game_gifs_win
check(w and w.embedded and w.win.winfo_ismapped(), "page GIFs affichee dans l'onglet")
check(not app._custom_pages["logos"].winfo_ismapped(), "page logos masquee")
import time
def plain_frames(x):
    for c in x.winfo_children():
        if getattr(c, "_no_bg_slice", False):
            continue
        if c.winfo_class() == "Frame":
            yield str(c.cget("bg"))
        yield from plain_frames(c)
for theme in ("gameboy", "atari2600", "neogeo"):
    app._theme_var.set(theme)
    app._on_theme_selected()
    for _ in range(60):
        app.root.update()
        time.sleep(0.03)
    bgm = app._theme_colors().get("bg_main")
    got = set(plain_frames(w.win))
    check(got == {bgm}, f"la page des GIFs suit le theme {theme} : {sorted(got)} / {bgm}")
# changement de langue a chaud : la page des GIFs est reconstruite dans la nouvelle langue
app.lang_var.set("en")
app._on_language_changed()
app.root.update()
w2 = app._game_gifs_win
check(w2 and w2 is not w and w2.import_btn.cget("text").startswith("Import"), f"page des GIFs reconstruite en anglais : {w2.import_btn.cget('text') if w2 else None}")
app.lang_var.set("fr")
app._on_language_changed()
app.root.update()
check(app._game_gifs_win.import_btn.cget("text").startswith("Importer"), "retour au francais")
app._custom_page.set("logos")
app._show_custom_page()
app.root.update()
check(app._custom_pages["logos"].winfo_ismapped() and not app._custom_pages["gifs"].winfo_ismapped(), "retour a la page logos")
app.root.destroy()
print("OK" if not fails else f"{fails} echec(s)", file=sys.__stdout__, flush=True)
sys.exit(1 if fails else 0)


