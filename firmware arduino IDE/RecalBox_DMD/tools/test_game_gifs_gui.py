# -*- coding: utf-8 -*-
"""Banc de la fenetre « GIFs du jeu » en VRAI mainloop Tk : SD et dossier ROMs factices, detection, liste, apercu anime, filtres, renommage, import."""
import os
import sys
import tempfile
import time
import tkinter as tk
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
import RecalBoxDMD_game_gifs_gui as gui
import game_gifs as gg

bad = 0


def check(cond, msg):
    global bad
    if not cond:
        bad += 1
        print("ECHEC :", msg)


def make_gif(path: Path, n=3):
    path.parent.mkdir(parents=True, exist_ok=True)
    frames = [Image.new("RGB", (64, 16), (40 * i, 80, 200 - 40 * i)) for i in range(n)]
    frames[0].save(path, save_all=True, append_images=frames[1:], duration=80, loop=0)


def pump(root, cond, timeout=15.0):
    """Boucle d'evenements REELLE (mainloop) jusqu'a ce que `cond()` soit vrai : un thread ne peut appeler after() que si le mainloop tourne (update() seul leve RuntimeError)."""
    t0 = time.time()

    def chk():
        if cond() or time.time() - t0 > timeout:
            root.quit()
        else:
            root.after(20, chk)
    root.after(20, chk)
    root.mainloop()
    return cond()


class FakeApp:
    def __init__(self, root, sd):
        self.root = root
        self.lang_var = tk.StringVar(value="fr")
        self._sd = sd

    def _theme_colors(self):
        return {}

    def _find_dmd_sd_root(self):
        return self._sd


def main():
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        sd, roms = td / "sd", td / "roms"
        make_gif(sd / "gifs/Arcade/ARCADE_AfterBurner.gif")
        make_gif(sd / "gifs/Consoles/SMS_AfterBurner02.gif", 5)
        make_gif(sd / "gifs/Consoles/Pang.gif")
        (sd / "gifs/_boot").mkdir(parents=True, exist_ok=True)
        # liste des jeux = instantane du dernier Mode 1 RANGE SUR LA SD (custom/games.json), pas un dossier ROMs
        (sd / "custom").mkdir(parents=True)
        games = [("afterbrn.zip", "After Burner", 0), ("pang.zip", "Pang", 0), ("spang.zip", "Super Pang", 0), ("sf2.zip", "Street Fighter II", 0), ("hid.zip", "Hidden", 0), ("hid2.zip", "Cache", 1)]
        import json
        (sd / "custom/games.json").write_text(json.dumps({"version": 1, "systems": {"arcade": {"date": "2026-11-15", "images": 0, "games": [({"r": r, "n": n, "h": 1} if h else {"r": r, "n": n}) for r, n, h in games]}}}), encoding="utf-8")
        root = tk.Tk()
        root.withdraw()
        app = FakeApp(root, str(sd))
        with mock.patch.object(gui, "_pref_get", lambda k, d="": d), mock.patch.object(gui, "_pref_set", lambda k, v: None):
            w = gui.open_window(app)
            check(pump(root, lambda: len(w.tree.get_children()) > 0), "la liste des jeux se charge")
            titles = {w.tree.item(i, "text"): w.tree.item(i, "values")[0] for i in w.tree.get_children()}
            check(set(titles) == {"After Burner", "Pang", "Super Pang", "Street Fighter II", "Hidden"}, f"jeux affiches (cache exclu) : {sorted(titles)}")
            check("2026-11-15" in w.src_lbl.cget("text"), f"source de la liste : {w.src_lbl.cget('text')!r}")
            check(titles.get("After Burner") == "2" and titles.get("Pang") == "1" and titles.get("Super Pang") == "1 ?", f"nombre de GIFs : {titles}")
            check(w.system == "arcade", "systeme choisi")
            # filtre « Sans GIF »
            w.view_var.set(w.t("v_none"))
            w._refill()
            check({w.tree.item(i, "text") for i in w.tree.get_children()} == {"Street Fighter II", "Hidden"}, "filtre Sans GIF")
            w.view_var.set(w.t("v_weak"))
            w._refill()
            check({w.tree.item(i, "text") for i in w.tree.get_children()} == {"Super Pang"}, "filtre Detection approximative")
            w.view_var.set(w.t("v_all"))
            w.filter_var.set("super")
            w._refill()
            check([w.tree.item(i, "text") for i in w.tree.get_children()] == ["Super Pang"], "filtre texte")
            w.filter_var.set("")
            w._refill()
            # selection + detail + apercu anime
            iid = next(i for i in w.tree.get_children() if w.tree.item(i, "text") == "After Burner")
            w.tree.selection_set(iid)
            root.update()
            check(w.gif_list.size() == 2 and "After Burner" in w.sel_lbl.cget("text"), "detail : 2 GIFs listes")
            check(len(w._anim_frames) in (3, 5), f"apercu anime : {len(w._anim_frames)} images")
            i0 = w._anim_i
            pump(root, lambda: w._anim_i > i0 + 1, 3.0)
            check(w._anim_i > i0 + 1, "l'apercu avance")
            # jeu sans GIF : detail vide, import possible
            iid2 = next(i for i in w.tree.get_children() if w.tree.item(i, "text") == "Street Fighter II")
            w.tree.selection_set(iid2)
            root.update()
            check(w.gif_list.size() == 0 and str(w.rename_btn.cget("state")) == "disabled" and str(w.import_btn.cget("state")) == "normal", "jeu sans GIF : renommer desactive, importer actif")
            # dialogues : ouverture sans erreur puis fermeture
            w.tree.selection_set(iid)
            root.update()
            w._rename()
            root.update()
            dlgs = [c for c in w.win.winfo_children() if isinstance(c, tk.Toplevel)]
            check(len(dlgs) == 1, "dialogue de renommage ouvert")
            for d in dlgs:
                d.destroy()
            # renommage reel via la bibliotheque puis rafraichissement de la fenetre
            gif = w._cur_gif()
            res = gg.rename_gif(sd, gif["sd"], "After Burner.gif") if gif["name"] == "ARCADE_AfterBurner.gif" else gg.rename_gif(sd, "/gifs/Arcade/ARCADE_AfterBurner.gif", "After Burner.gif")
            check(res["ok"], f"renommage : {res}")
            w._after_change("renomme")
            check(pump(root, lambda: w.msg.cget("text") == "renomme"), "rafraichissement apres renommage")
            root.update()
            check(w.tree.item(iid, "values")[0] == "1", f"After Burner a maintenant 1 GIF (nom identique) : {w.tree.item(iid, 'values')}")
            # import pour Street Fighter II
            src = td / "sf.gif"
            make_gif(src)
            r = gg.import_gif(sd, src, "Arcade", "Street Fighter II")
            check(r["ok"], f"import : {r}")
            w._after_change("importe")
            check(pump(root, lambda: w.msg.cget("text") == "importe"), "rafraichissement apres import")
            check(w.tree.item(iid2, "values")[0] == "1", f"Street Fighter II detecte apres import : {w.tree.item(iid2, 'values')}")
            # ---- exclusions (v423) : un GIF exclu laisse la place a un GIF de rang inferieur, « aucun GIF » vide le jeu, la liste permet de retirer, envoi Wi-Fi
            w.tree.selection_set(iid)
            root.update()
            check(w.gif_list.size() == 1 and "After Burner.gif" in w.gif_list.get(0), f"avant exclusion : {w.gif_list.get(0, 'end')}")
            w.gif_list.selection_set(0)
            w._exclude_gif()
            check(pump(root, lambda: "After Burner.gif" in w.excl_text), "exclusion d'un GIF ecrite")
            pump(root, lambda: w.msg.cget("text") != "", 5)
            root.update()
            check((sd / "playlists/game_gifs_exclude.txt").is_file() and "After Burner;After Burner.gif" in (sd / "playlists/game_gifs_exclude.txt").read_text(encoding="utf-8"), "fichier cree par le toolkit")
            pump(root, lambda: w.gif_list.size() == 1 and "SMS_AfterBurner02" in w.gif_list.get(0), 8)
            check(w.gif_list.size() == 1 and "SMS_AfterBurner02" in w.gif_list.get(0), f"apres exclusion : le GIF de rang inferieur reste : {w.gif_list.get(0, 'end')}")
            check("After Burner.gif" in w.excl_lbl.cget("text"), f"info d'exclusion : {w.excl_lbl.cget('text')!r}")
            w._exclude_all()
            check(pump(root, lambda: w.tree.item(iid, "values")[0] == "—"), "« aucun GIF pour ce jeu » : plus de detection")
            # liste des exclusions + retrait
            w._open_exclusions()
            root.update()
            rows = [(w._excl_tree.item(i, "text"), w._excl_tree.item(i, "values")[0]) for i in w._excl_tree.get_children()]
            check(len(rows) == 2, f"liste des exclusions : {rows}")
            # envoi Wi-Fi vers un faux DMD
            import http.server, threading
            got = {}

            class H(http.server.BaseHTTPRequestHandler):
                def do_POST(self):
                    n = int(self.headers.get("Content-Length", 0)); got["body"] = self.rfile.read(n).decode("utf-8"); got["path"] = self.path
                    self.send_response(200); self.end_headers(); self.wfile.write(b"{}")

                def log_message(self, *a): pass
            srv = http.server.HTTPServer(("127.0.0.1", 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()

            class FakeTool:
                @staticmethod
                def find_dmd(ip): return {"ip": f"127.0.0.1:{srv.server_address[1]}"}
            app.tkmod = FakeTool()
            send_btn = [b for b in w._excl_dlg.winfo_children()[-1].winfo_children() if "Wi-Fi" in str(b.cget("text"))][0]
            send_btn.invoke()
            check(pump(root, lambda: got.get("path") == "/game-gifs-exclude"), "envoi Wi-Fi declenche par le bouton")
            srv.shutdown()
            check("After Burner;After Burner.gif" in got.get("body", ""), "le fichier envoye contient les regles")
            w._excl_tree.selection_set("0")
            [b for b in w._excl_dlg.winfo_children()[-1].winfo_children() if str(b.cget("text")) == w.t("excl_remove")][0].invoke()
            w._excl_tree.selection_set("0")
            [b for b in w._excl_dlg.winfo_children()[-1].winfo_children() if str(b.cget("text")) == w.t("excl_remove")][0].invoke()
            check(not (sd / "playlists/game_gifs_exclude.txt").exists(), "plus aucune regle : fichier supprime")
            check(pump(root, lambda: w.tree.item(iid, "values")[0] == "1"), "apres retrait des exclusions le jeu retrouve son GIF")
            w._excl_dlg.destroy()
            w._close()
        root.destroy()
    print("OK" if not bad else f"{bad} echec(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
