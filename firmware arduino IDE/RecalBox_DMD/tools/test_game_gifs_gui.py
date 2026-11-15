# -*- coding: utf-8 -*-
"""Banc de la fenetre « GIFs du jeu » en VRAI mainloop Tk (SD factice avec instantane du Mode 1) : mode auto strict, candidats, copie dans le dossier dedie /gifs_jeux
(le dossier devient alors la SEULE source), import, renommage, retrait, mise a jour du dossier (nouveautes), exclusions + envoi Wi-Fi."""
import json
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


def toplevels(w):
    return [c for c in w.win.winfo_children() if isinstance(c, tk.Toplevel)]


def find(x, cls):
    out = []
    for c in x.winfo_children():
        if c.winfo_class() == cls:
            out.append(c)
        out += find(c, cls)
    return out


def vals(w):
    return {w.tree.item(i, "text"): w.tree.item(i, "values")[0] for i in w.tree.get_children()}


def main():
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        sd = td / "sd"
        make_gif(sd / "gifs/Arcade/ARCADE_AfterBurner.gif")
        make_gif(sd / "gifs/Consoles/SMS_AfterBurner02.gif", 5)
        make_gif(sd / "gifs/Consoles/Pang.gif")
        (sd / "gifs/_boot").mkdir(parents=True, exist_ok=True)
        (sd / "playlists").mkdir()
        (sd / "playlists/p.txt").write_text("/gifs/Consoles/Pang.gif\n")
        (sd / "custom").mkdir(parents=True)
        games = [("afterbrn.zip", "After Burner", 0), ("pang.zip", "Pang", 0), ("spang.zip", "Super Pang", 0), ("sf2.zip", "Street Fighter II", 0), ("hid.zip", "Hidden", 0), ("hid2.zip", "Cache", 1)]
        (sd / "custom/games.json").write_text(json.dumps({"version": 1, "systems": {"arcade": {"date": "2026-11-15", "images": 0, "games": [({"r": r, "n": n, "h": 1} if h else {"r": r, "n": n}) for r, n, h in games]}}}), encoding="utf-8")
        root = tk.Tk()
        root.withdraw()
        app = FakeApp(root, str(sd))
        with mock.patch.object(gui, "_pref_get", lambda k, d="": d), mock.patch.object(gui, "_pref_set", lambda k, v: None), \
                mock.patch.object(gui.messagebox, "askyesno", lambda *a, **k: True), mock.patch.object(gui.messagebox, "showinfo", lambda *a, **k: None), \
                mock.patch.object(gui.messagebox, "showerror", lambda *a, **k: print("showerror", a[1:2]) or None):
            w = gui.open_window(app)
            check(pump(root, lambda: len(w.tree.get_children()) > 0), "la liste des jeux se charge")
            v = vals(w)
            check(set(v) == {"After Burner", "Pang", "Super Pang", "Street Fighter II", "Hidden"}, f"jeux affiches (cache exclu) : {sorted(v)}")
            check("2026-11-15" in w.src_lbl.cget("text"), f"source de la liste : {w.src_lbl.cget('text')!r}")
            check("mode auto" in w.mode_lbl.cget("text"), f"mode auto : {w.mode_lbl.cget('text')!r}")
            # mode auto STRICT : After Burner 2 GIFs (prefixe retire, numero de serie 02), Pang 1, Super Pang = candidat seulement (« ? »), SF2 rien
            check(v.get("After Burner") == "2" and v.get("Pang") == "1" and v.get("Super Pang") == "?" and v.get("Street Fighter II") == "—", f"detection stricte : {v}")
            w.view_var.set(w.t("v_none"))
            w._refill()
            check({w.tree.item(i, "text") for i in w.tree.get_children()} == {"Super Pang", "Street Fighter II", "Hidden"}, "filtre Sans GIF")
            w.view_var.set(w.t("v_weak"))
            w._refill()
            check({w.tree.item(i, "text") for i in w.tree.get_children()} == {"Super Pang"}, "filtre Candidats a verifier")
            w.view_var.set(w.t("v_all"))
            w.filter_var.set("super")
            w._refill()
            check([w.tree.item(i, "text") for i in w.tree.get_children()] == ["Super Pang"], "filtre texte")
            w.filter_var.set("")
            w._refill()
            iid_ab = next(i for i in w.tree.get_children() if w.tree.item(i, "text") == "After Burner")
            iid_sp = next(i for i in w.tree.get_children() if w.tree.item(i, "text") == "Super Pang")
            iid_sf = next(i for i in w.tree.get_children() if w.tree.item(i, "text") == "Street Fighter II")
            iid_pg = next(i for i in w.tree.get_children() if w.tree.item(i, "text") == "Pang")
            w.tree.selection_set(iid_ab)
            root.update()
            check(w.gif_list.size() == 2 and "After Burner" in w.sel_lbl.cget("text"), "detail : 2 GIFs joues")
            check(len(w._anim_frames) in (3, 5), f"apercu anime : {len(w._anim_frames)} images")
            i0 = w._anim_i
            pump(root, lambda: w._anim_i > i0 + 1, 3.0)
            check(w._anim_i > i0 + 1, "l'apercu avance")
            check(str(w.copy_btn.cget("state")) == "normal" and str(w.rename_btn.cget("state")) == "disabled", "GIF d'origine : copie possible, renommage impossible")
            # candidat : Super Pang <- Pang.gif (rang 2, approximatif)
            w.tree.selection_set(iid_sp)
            root.update()
            check(w.gif_list.size() == 0 and w.cand_list.size() == 1 and "Pang.gif" in w.cand_list.get(0), f"candidat approximatif : {w.cand_list.get(0, 'end')}")
            check(str(w.copy_btn.cget("state")) == "normal", "copie du candidat possible")
            w.tree.selection_set(iid_sf)
            root.update()
            check(w.gif_list.size() == 0 and w.cand_list.size() == 0 and str(w.import_btn.cget("state")) == "normal", "jeu sans GIF : importer actif")
            # dialogues : ouverture sans erreur
            w.tree.selection_set(iid_sf)
            root.update()
            # ---- copie du candidat dans le dossier dedie : le dossier devient la SEULE source
            w.tree.selection_set(iid_sp)
            root.update()
            w._copy_to_folder()
            check(pump(root, lambda: "/gifs_jeux" in w.mode_lbl.cget("text")), f"le dossier existe : mode dossier ({w.mode_lbl.cget('text')!r})")
            root.update()
            check((sd / "gifs_jeux/S/Super Pang.gif").is_file() and (sd / "gifs/Consoles/Pang.gif").is_file(), "copie dans /gifs_jeux/S/, original conserve")
            check((sd / "gifs_jeux/_index.dat").read_text(encoding="utf-8") == "S/Super Pang.gif\n", f"index : {(sd / 'gifs_jeux/_index.dat').read_text(encoding='utf-8')!r}")
            check((sd / "playlists/p.txt").read_text() == "/gifs/Consoles/Pang.gif\n", "playlists intactes")
            pump(root, lambda: vals(w).get("Super Pang") == "1")
            v = vals(w)
            check(v.get("Super Pang") == "1" and v.get("After Burner") == "?" and v.get("Pang") == "?", f"en mode dossier seul le dossier est lu (les originaux ne sont plus que des candidats) : {v}")
            st = gg.read_state(sd)
            check(st["exported"].get("/gifs/Consoles/Pang.gif|superpang") == "/gifs_jeux/S/Super Pang.gif", f"copie memorisee : {st['exported']}")
            # ---- import pour SF2 (nom propose = titre)
            src = td / "sf.gif"
            make_gif(src)
            w.tree.selection_set(iid_sf)
            root.update()
            with mock.patch.object(gui.filedialog, "askopenfilename", lambda **k: str(src)):
                w._import()
            root.update()
            dl = toplevels(w)
            check(len(dl) == 1, "dialogue d'import ouvert")
            ent = find(dl[0], "Entry")[0]
            check(ent.get() == "Street Fighter II.gif", f"nom propose : {ent.get()!r}")
            next(b for b in find(dl[0], "Button") if b.cget("text") == w.t("ok")).invoke()
            check(pump(root, lambda: vals(w).get("Street Fighter II") == "1"), "SF2 importe et detecte")
            check((sd / "gifs_jeux/S/Street Fighter II.gif").is_file(), "fichier dans le sous-dossier S")
            # ---- renommage dans le dossier
            w.tree.selection_set(iid_sf)
            root.update()
            check(str(w.rename_btn.cget("state")) == "normal" and str(w.remove_btn.cget("state")) == "normal", "GIF du dossier : renommer / retirer actifs")
            w._rename()
            root.update()
            dl = toplevels(w)
            ent = find(dl[0], "Entry")[0]
            ent.delete(0, "end")
            ent.insert(0, "Autre nom.gif")
            root.update()
            ok_btn = next(b for b in find(dl[0], "Button") if b.cget("text") == w.t("ok"))
            check(str(ok_btn.cget("state")) == "disabled", "un nom qui ne correspond pas au titre est refuse")
            ent.delete(0, "end")
            ent.insert(0, "Street Fighter II 01.gif")
            root.update()
            check(str(ok_btn.cget("state")) == "normal", "numero de serie accepte")
            ok_btn.invoke()
            check(pump(root, lambda: (sd / "gifs_jeux/S/Street Fighter II 01.gif").is_file()), "renomme")
            pump(root, lambda: w.msg.cget("text") != "", 5)
            # ---- retrait
            w.tree.selection_set(iid_sf)
            root.update()
            w._remove_from_folder()
            check(pump(root, lambda: vals(w).get("Street Fighter II") == "—"), "retire du dossier")
            check(not (sd / "gifs_jeux/S/Street Fighter II 01.gif").exists() and (sd / "gifs_jeux/_index.dat").read_text(encoding="utf-8") == "S/Super Pang.gif\n", "copie retiree, index reecrit")
            # ---- mise a jour du dossier : nouveautes
            check("nouveaut" in w.mode_lbl.cget("text") or "tout est" in w.mode_lbl.cget("text"), f"nouveautes annoncees : {w.mode_lbl.cget('text')!r}")
            w._sync()
            root.update()
            dl = toplevels(w)
            tv = find(dl[-1], "Treeview")[0]
            check(pump(root, lambda: len(tv.get_children()) > 0), "plan de synchronisation")
            rows = sorted((tv.item(i, "values")[3], tv.item(i, "values")[4]) for i in tv.get_children())
            check(rows == [("ARCADE_AfterBurner.gif", "After Burner.gif"), ("Pang.gif", "Pang.gif"), ("SMS_AfterBurner02.gif", "After Burner 01.gif")], f"copies proposees : {rows}")
            next(b for b in find(dl[-1], "Button") if b.cget("text") == w.t("sync_apply")).invoke()
            check(pump(root, lambda: vals(w).get("After Burner") == "2" and vals(w).get("Pang") == "1"), f"apres synchronisation : {vals(w)}")
            check(gg.news(sd, w.snap, gg.list_gif_files(sd)) == {"gifs": 0, "games": 0, "first": False}, "plus de nouveautes apres synchronisation")
            # ---- exclusions (restent appliquees) : Pang exclu -> plus de GIF
            w.tree.selection_set(iid_pg)
            root.update()
            check(w.gif_list.size() == 1, "avant exclusion")
            w.gif_list.selection_set(0)
            w._exclude_gif()
            check(pump(root, lambda: "Pang.gif" in w.excl_text), "exclusion ecrite")
            check(pump(root, lambda: vals(w).get("Pang") == "—"), "le GIF exclu n'est plus joue")
            w._open_exclusions()
            root.update()
            rows = [(w._excl_tree.item(i, "text"), w._excl_tree.item(i, "values")[0]) for i in w._excl_tree.get_children()]
            check(len(rows) == 1, f"liste des exclusions : {rows}")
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
            w._excl_tree.selection_set("0")
            [b for b in w._excl_dlg.winfo_children()[-1].winfo_children() if str(b.cget("text")) == w.t("excl_remove")][0].invoke()
            check(not (sd / "playlists/game_gifs_exclude.txt").exists(), "plus aucune regle : fichier supprime")
            check(pump(root, lambda: vals(w).get("Pang") == "1"), "apres retrait de l'exclusion le jeu retrouve son GIF")
            w._excl_dlg.destroy()
            w._close()
        root.destroy()
    print("OK" if not bad else f"{bad} echec(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
