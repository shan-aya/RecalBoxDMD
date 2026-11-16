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
import game_gifs_store as gs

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


def start_fake_pi(sd):
    """Faux demon Pi (memes routes /gg-* que le demon >= 3.87, memes regles de chemins) au-dessus d'un dossier local : le Mode 21 en Wi-Fi s'y branche comme sur le vrai Pi."""
    import http.server
    import threading
    import urllib.parse
    st = gs.SdStore(sd)

    def ok(p, write):
        if not p.startswith("/") or ".." in p or "//" in p or "\\" in p:
            return False
        if p == "/custom/game_gifs_state.json":
            return True
        jeux = p == "/gifs_jeux" or p.startswith("/gifs_jeux/")
        if write:
            return jeux
        lp = p.lower()
        if lp == "/gifs/_boot" or lp.startswith("/gifs/_boot/"):
            return False
        return jeux or p == "/gifs" or p.startswith("/gifs/")

    class H(http.server.BaseHTTPRequestHandler):
        def q(self):
            u = urllib.parse.urlparse(self.path)
            return u.path, {k: v[0] for k, v in urllib.parse.parse_qs(u.query, keep_blank_values=True).items()}

        def send(self, code, body=b"", ctype="application/json"):
            if isinstance(body, str):
                body = body.encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            path, a = self.q()
            if path == "/gg-ls":
                p = a.get("path", "")
                if not ok(p, False):
                    return self.send(400, "ERR")
                exists, items = st.ls(p)
                items = [i for i in items if not (p == "/gifs" and i[0].lower() == "_boot") and not i[0].startswith(".")]
                return self.send(200, json.dumps({"exists": exists, "items": [[n, 1 if d else 0, sz] for n, d, sz in items]}))
            if path == "/gg-get":
                p = a.get("path", "")
                if not ok(p, False) or not st.p(p).is_file():
                    return self.send(404 if ok(p, False) else 400, "ERR")
                return self.send(200, st.p(p).read_bytes(), "application/octet-stream")
            if path == "/gg-info":
                return self.send(200, json.dumps({"free": 10 ** 10}))
            if path == "/game-gifs-exclude":
                return self.send(200, st.read_excl(), "text/plain")
            if path == "/games-snapshot":
                f = st.p("/custom/games.json")
                return self.send(200, f.read_bytes()) if f.is_file() else self.send(404, "ERR")
            self.send(404, "ERR")

        def do_POST(self):
            path, a = self.q()
            n = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(n) if n else b""
            try:
                if path == "/gg-put" and ok(a.get("path", ""), True):
                    st.put(a["path"], body)
                elif path == "/gg-cp" and ok(a.get("src", ""), False) and ok(a.get("dst", ""), True):
                    if st.p(a["dst"]).exists():
                        return self.send(409, "ERR")
                    st.cp(a["src"], a["dst"])
                elif path == "/gg-mv" and ok(a.get("src", ""), True) and ok(a.get("dst", ""), True):
                    st.mv(a["src"], a["dst"])
                elif path == "/gg-rm" and ok(a.get("path", ""), True):
                    st.rm(a["path"])
                elif path == "/game-gifs-exclude":
                    st.write_excl(body.decode("utf-8"))
                elif path == "/dmd-resume":
                    pass
                else:
                    return self.send(400, "ERR")
            except OSError:
                return self.send(500, "ERR")
            self.send(200, '{"ok":1}')

        def log_message(self, *a):
            pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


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


def main(mode="sd"):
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
        pisrv = start_fake_pi(sd) if mode == "pi" else None
        app = FakeApp(root, "" if mode == "pi" else str(sd))
        with mock.patch.object(gui, "_pref_get", lambda k, d="": (f"127.0.0.1:{pisrv.server_address[1]}" if (k == "game_gifs_pi" and pisrv) else d)), mock.patch.object(gui, "_pref_set", lambda k, v: None), \
                mock.patch.object(gui.messagebox, "askyesno", lambda *a, **k: True), mock.patch.object(gui.messagebox, "showinfo", lambda *a, **k: None), \
                mock.patch.object(gui.messagebox, "showerror", lambda *a, **k: print("showerror", a[1:2]) or None):
            w = gui.open_window(app)
            if mode == "pi":
                w.src_mode.set("pi")
                w._on_src_mode()                     # la liste se charge toute seule (adresse memorisee)
            check(pump(root, lambda: len(w.tree.get_children()) > 0), f"la liste des jeux se charge ({mode})")
            v = vals(w)
            check(set(v) == {"After Burner", "Pang", "Super Pang", "Street Fighter II", "Hidden"}, f"jeux affiches (cache exclu) : {sorted(v)}")
            check("2026-11-15" in w.src_lbl.cget("text"), f"source de la liste : {w.src_lbl.cget('text')!r}")
            check("mode auto" in w.mode_lbl.cget("text"), f"mode auto : {w.mode_lbl.cget('text')!r}")
            # mode auto STRICT : After Burner 2 GIFs (prefixe retire, numero de serie 02), Pang 1, Super Pang = candidat seulement (« ? »), SF2 rien
            check(v.get("After Burner") == "2" and v.get("Pang") == "1" and v.get("Super Pang") == "?" and v.get("Street Fighter II") == "—", f"detection stricte : {v}")
            check(w.t("sys_all") in w.system_combo["values"], "« Tous » dans la liste des systemes")
            w.system_var.set(w.t("sys_all"))
            w.system_combo.event_generate("<<ComboboxSelected>>")
            check(pump(root, lambda: w.system == gui.ALL_KEY and set(vals(w)) == set(v)), f"systeme « Tous » : {sorted(vals(w))}")
            _shown = []
            with mock.patch.object(gui.messagebox, "showinfo", lambda *a, **k: _shown.append(a)):
                w._show_help()
            check(bool(_shown) and "MIXTE" in _shown[0][1] and "EXCLUSIF" in _shown[0][1] and "AUTO" in _shown[0][1], "aide : les trois modes (auto / exclusif / mixte)")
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
            check(len([r for r in w.rows if r["kind"] == "play"]) == 2 and "After Burner" in w.sel_lbl.cget("text"), "detail : 2 GIFs joues (zone a cocher)")
            check(len(w._anim_frames) in (3, 5), f"apercu anime : {len(w._anim_frames)} images")
            i0 = w._anim_i
            pump(root, lambda: w._anim_i > i0 + 1, 3.0)
            check(w._anim_i > i0 + 1, "l'apercu avance")
            check(str(w.copy_btn.cget("state")) == "disabled", "rien de coche : copie inactive")
            w._check_all()
            check(str(w.copy_btn.cget("state")) == "normal" and str(w.rename_btn.cget("state")) == "disabled" and str(w.excl_gif_btn.cget("state")) == "normal", "tout coche : copie / exclusion possibles, renommage impossible")
            w._check_none()
            check(str(w.copy_btn.cget("state")) == "disabled", "Aucun : tout decoche")
            # candidat : Super Pang <- Pang.gif (rang 2, approximatif)
            w.tree.selection_set(iid_sp)
            root.update()
            check(len(w.rows) == 1 and w.rows[0]["kind"] == "cand" and "Pang.gif" in w.rows[0]["gif"]["sd"], f"candidat approximatif : {[r['gif']['sd'] for r in w.rows]}")
            w._check_all()
            check(str(w.copy_btn.cget("state")) == "normal", "copie du candidat coche possible")
            w.tree.selection_set(iid_sf)
            root.update()
            check(len(w.rows) == 0 and str(w.import_btn.cget("state")) == "normal", "jeu sans GIF : ajout actif")
            # dialogues : ouverture sans erreur
            w.tree.selection_set(iid_sf)
            root.update()
            # ---- copie du candidat dans le dossier dedie : le dossier devient la SEULE source
            w.tree.selection_set(iid_sp)
            root.update()
            w._check_all()
            w._copy_to_folder()
            check(pump(root, lambda: "/gifs_jeux" in w.mode_lbl.cget("text")), f"le dossier existe : mode dossier ({w.mode_lbl.cget('text')!r})")
            root.update()
            check((sd / "gifs_jeux/S/Super Pang.gif").is_file() and (sd / "gifs/Consoles/Pang.gif").is_file(), "copie dans /gifs_jeux/S/, original conserve")
            check((sd / "gifs_jeux/_index.dat").read_text(encoding="utf-8") == "S/Super Pang.gif\n", f"index : {(sd / 'gifs_jeux/_index.dat').read_text(encoding='utf-8')!r}")
            check((sd / "playlists/p.txt").read_text() == "/gifs/Consoles/Pang.gif\n", "playlists intactes")
            pump(root, lambda: len(w.det_dir) == 1)
            v = vals(w)
            check(v.get("After Burner") == "2" and v.get("Pang") == "1" and v.get("Super Pang") == "?", f"la liste des jeux montre la carte SD / le Pi, jamais le dossier : {v}")
            check(w.tree.item(iid_sp, "values")[1] == "1" and w.tree.item(iid_ab, "values")[1] == "\u2014", f"colonne Dossier : {w.tree.item(iid_sp, 'values')} / {w.tree.item(iid_ab, 'values')}")
            w.view_var.set(w.t("v_dir"))
            w._refill()
            check(set(vals(w)) == {"Super Pang"}, f"filtre Copie dans /gifs_jeux : {sorted(vals(w))}")
            w.view_var.set(w.t("v_all"))
            w._refill()
            w.tree.selection_set(iid_sp)
            root.update()
            check([(r["folder"], r["var"].get()) for r in w.rows if "Super Pang" in r["gif"]["sd"]] == [(True, True)], "le GIF du dossier est dans la zone des GIFs du jeu, pre-coche")
            st = gg.read_state(sd)
            check(st["exported"].get("/gifs/Consoles/Pang.gif|superpang") == "/gifs_jeux/S/Super Pang.gif", f"copie memorisee : {st['exported']}")
            # ---- import pour SF2 (nom propose = titre)
            src = td / "sf.gif"
            make_gif(src)
            w.tree.selection_set(iid_sf)
            root.update()
            import RecalBoxDMD_custom_logos_gui as clg
            cap = {}

            class FakePicker:                      # le selecteur d'image de l'onglet de remplacement de logo (meme moteur) : on simule le choix du fichier
                def __init__(self, tab, row, on_pick):
                    cap["row"], cap["cb"] = row, on_pick
            with mock.patch.object(clg, "ImagePicker", FakePicker):
                w._import()
            check(cap.get("row", {}).get("name") == "Street Fighter II", "selecteur d'image ouvert pour ce jeu")
            cap["cb"](str(src), "pixel", (0, 0, 0), None)
            check(pump(root, lambda: len(toplevels(w)) == 1), "dialogue d'import ouvert")
            dl = toplevels(w)
            ent = find(dl[0], "Entry")[0]
            check(ent.get() == "Street Fighter II.gif", f"nom propose : {ent.get()!r}")
            next(b for b in find(dl[0], "Button") if b.cget("text") == w.t("ok")).invoke()
            check(pump(root, lambda: any(r["folder"] and r["var"].get() for r in w.rows)), "SF2 importe : GIF du dossier dans la zone, pre-coche")
            check(vals(w).get("Street Fighter II") == "\u2014", "la liste des jeux ne change pas (carte SD / Pi)")
            check((sd / "gifs_jeux/S/Street Fighter II.gif").is_file(), "fichier dans le sous-dossier S")
            from PIL import Image as _Im
            with _Im.open(sd / "gifs_jeux/S/Street Fighter II.gif") as _g:
                check(_g.size == (128, 32), f"GIF converti au format de la dalle : {_g.size}")
            # ---- renommage dans le dossier
            w.tree.selection_set(iid_sf)
            root.update()
            w._check_all()
            check(str(w.rename_btn.cget("state")) == "normal" and str(w.remove_btn.cget("state")) == "normal", "GIF du dossier coche : renommer / retirer actifs")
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
            pump(root, lambda: any("Street Fighter II 01.gif" in r["gif"]["sd"] for r in w.rows), 8)      # attend la relecture apres renommage (les lignes de la zone portent le nouveau nom)
            # ---- retrait
            w.tree.selection_set(iid_sf)
            root.update()
            w._check_all()
            w._remove_from_folder()
            check(pump(root, lambda: not (sd / "gifs_jeux/S/Street Fighter II 01.gif").exists()), "retire du dossier")
            check(pump(root, lambda: (sd / "gifs_jeux/_index.dat").read_text(encoding="utf-8") == "S/Super Pang.gif\n") and not (sd / "gifs_jeux/S/Street Fighter II 01.gif").exists(), "copie retiree, index reecrit")      # l'index est reecrit APRES la suppression du fichier (arriere-plan)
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
            check(pump(root, lambda: (sd / "gifs_jeux/P/Pang.gif").is_file() and "Pang" in {w.games[i]["name"] for i in w.det_dir}), f"apres synchronisation : {sorted(w.games[i]['name'] for i in w.det_dir)}")
            check(gg.news(sd, w.snap, gg.list_gif_files(sd)) == {"gifs": 0, "games": 0, "first": False}, "plus de nouveautes apres synchronisation")
            # ---- exclusions (restent appliquees) : Pang exclu -> plus de GIF
            w.tree.selection_set(iid_pg)
            root.update()
            check(len([r for r in w.rows if r["kind"] == "play"]) == 2, f"avant exclusion (GIF du dossier + GIF de /gifs) : {[r['gif']['sd'] for r in w.rows]}")
            w._check_all()
            w._exclude_gif()
            check(pump(root, lambda: "Pang.gif" in w.excl_text), "exclusion ecrite")
            check(pump(root, lambda: vals(w).get("Pang") == "—"), "le GIF exclu n'est plus joue")
            w._open_exclusions()
            root.update()
            rows = [(w._excl_tree.item(i, "text"), w._excl_tree.item(i, "values")[0]) for i in w._excl_tree.get_children()]
            check(len(rows) == 1, f"liste des exclusions : {rows}")
            if mode == "sd":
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
            # ---- Tout supprimer : vide le dossier apres confirmation, retour au mode auto, originaux intacts
            check(len(list((sd / "gifs_jeux").rglob("*.gif"))) >= 1, "le dossier contient des GIFs avant")
            w._clear_folder()
            check(pump(root, lambda: not list((sd / "gifs_jeux").rglob("*.gif"))), "dossier vide apres Tout supprimer")
            check(pump(root, lambda: "mode auto" in w.mode_lbl.cget("text")), f"retour au mode auto : {w.mode_lbl.cget('text')!r}")
            check((sd / "gifs/Consoles/Pang.gif").is_file(), "originaux de /gifs intacts")
            w._clear_folder()                  # deja vide : simple message
            w._close()
        root.destroy()
    print("OK" if not bad else f"{bad} echec(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    rc = main("sd")
    rc2 = main("pi")
    sys.exit(1 if (rc or rc2) else 0)
