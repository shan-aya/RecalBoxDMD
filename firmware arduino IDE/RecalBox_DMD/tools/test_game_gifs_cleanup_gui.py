# -*- coding: utf-8 -*-
"""Banc (vrai mainloop Tk) des fenetres « Nettoyer les noms » et « Annuler un nettoyage » du Mode 21 : plan, mode renommage, mode copie, annulation."""
import json
import os
import sys
import tempfile
import tkinter as tk
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import RecalBoxDMD_game_gifs_gui as gui
import test_game_gifs_gui as base

bad = 0


def check(cond, msg):
    global bad
    if not cond:
        bad += 1
        print("ECHEC :", msg)


def toplevels(w):
    return [c for c in w.win.winfo_children() if isinstance(c, tk.Toplevel)]


def tree_of(dlg):
    def find(x):
        for c in x.winfo_children():
            if c.winfo_class() == "Treeview":
                return c
            r = find(c)
            if r:
                return r
    return find(dlg)


def buttons(dlg, text):
    out = []

    def walk(x):
        for c in x.winfo_children():
            if c.winfo_class() in ("Button", "TButton") and c.cget("text") == text:
                out.append(c)
            walk(c)
    walk(dlg)
    return out


def main():
    with tempfile.TemporaryDirectory() as td:
        sd = Path(td) / "sd"
        for n in ("Pang.gif", "Zelda.gif"):
            base.make_gif(sd / "gifs/Arcade" / n)
        (sd / "playlists").mkdir(parents=True)
        (sd / "playlists/p.txt").write_text("/gifs/Arcade/Pang.gif\n")
        (sd / "custom").mkdir()
        games = [("pang.zip", "Pang"), ("spang.zip", "Super Pang"), ("z.zip", "The Legend of Zelda")]
        (sd / "custom/games.json").write_text(json.dumps({"version": 1, "systems": {"arcade": {"date": "2026-11-15", "images": 0, "games": [{"r": r, "n": n} for r, n in games]}}}), encoding="utf-8")
        root = tk.Tk()
        root.withdraw()
        app = base.FakeApp(root, str(sd))
        with mock.patch.object(gui, "_pref_get", lambda k, d="": d), mock.patch.object(gui, "_pref_set", lambda k, v: None), \
                mock.patch.object(gui.messagebox, "askyesno", lambda *a, **k: True), mock.patch.object(gui.messagebox, "showinfo", lambda *a, **k: None), \
                mock.patch.object(gui.messagebox, "showerror", lambda *a, **k: print("showerror", a[1:2]) or None):
            w = gui.open_window(app)
            check(base.pump(root, lambda: len(w.tree.get_children()) > 0), "liste chargee")
            # --- mode renommage
            w._cleanup()
            dlg = toplevels(w)[-1]
            tv = tree_of(dlg)
            check(base.pump(root, lambda: len(tv.get_children()) == 2), f"plan : 2 lignes ({len(tv.get_children())})")
            vals = {tv.item(i, "values")[3]: tv.item(i, "values")[4] for i in tv.get_children()}
            check(vals == {"Pang.gif": "Pang 01.gif", "Zelda.gif": "The Legend of Zelda.gif"}, f"propositions : {vals}")
            btn = buttons(dlg, w.t("cleanup_apply"))
            check(len(btn) == 1 and str(btn[0].cget("state")) == "normal", "bouton Appliquer actif (lignes cochees d'office)")
            btn[0].invoke()
            root.update()
            check((sd / "gifs/Arcade/Pang 01.gif").is_file() and not (sd / "gifs/Arcade/Pang.gif").exists(), "renommage applique")
            check((sd / "playlists/p.txt").read_text().strip() == "/gifs/Arcade/Pang 01.gif", "playlist mise a jour")
            jr = list(sd.glob("custom/game_gifs_cleanup_*.json"))
            check(len(jr) == 1, f"journal ecrit : {jr}")
            # --- annulation
            w._undo_cleanup()
            dlg = toplevels(w)[-1]
            ub = buttons(dlg, w.t("undo_apply"))
            check(len(ub) == 1, "dialogue d'annulation")
            ub[0].invoke()
            root.update()
            check((sd / "gifs/Arcade/Pang.gif").is_file() and (sd / "gifs/Arcade/Zelda.gif").is_file() and not (sd / "gifs/Arcade/Pang 01.gif").exists(), "annulation : anciens noms")
            check((sd / "playlists/p.txt").read_text().strip() == "/gifs/Arcade/Pang.gif", "annulation : playlist")
            # --- mode copie
            base.pump(root, lambda: not toplevels(w), 1.0)
            w._cleanup()
            dlg = toplevels(w)[-1]
            tv = tree_of(dlg)
            check(base.pump(root, lambda: len(tv.get_children()) == 2), "plan (copie)")
            radios = []

            def walk(x):
                for c in x.winfo_children():
                    if c.winfo_class() == "Radiobutton":
                        radios.append(c)
                    walk(c)
            walk(dlg)
            radios[1].invoke()
            root.update()
            buttons(dlg, w.t("cleanup_apply"))[0].invoke()
            root.update()
            check((sd / "gifs/Noms_nettoyes/Pang 01.gif").is_file() and (sd / "gifs/Arcade/Pang.gif").is_file(), "copie : copie creee, original conserve")
            check("*;Pang.gif" in (sd / "playlists/game_gifs_exclude.txt").read_text(), "copie : original exclu de la lecture en partie")
            check("/gifs/Noms_nettoyes/Pang 01.gif" not in (sd / "playlists/p.txt").read_text(), "copie : playlist d'origine inchangee")
            base.pump(root, lambda: not toplevels(w), 1.0)
            w._undo_cleanup()
            buttons(toplevels(w)[-1], w.t("undo_apply"))[0].invoke()
            root.update()
            check(not (sd / "gifs/Noms_nettoyes").exists() and not (sd / "playlists/game_gifs_exclude.txt").exists(), "annulation de la copie : dossier et exclusions retires")
        root.destroy()
    print("OK" if not bad else f"{bad} echec(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
