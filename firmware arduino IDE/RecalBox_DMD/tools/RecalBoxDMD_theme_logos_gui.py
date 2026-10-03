"""Fenetre "Logos de theme Recalbox" du toolkit RecalBoxDMD (v1, 2026-10-03).

Verifie les themes (theme-hub + themes installes sur la Recalbox), convertit leurs logos de systeme en .raw565 pour la
SD du DMD (staging : <sd_card>/systems/_defaults/_themes/<theme>/), affiche une planche de controle, copie vers la SD.
Moteur : theme_logos.py (aucune logique ici, seulement l'interface). Ouverte par RetroBoxLEDGui._open_theme_logos_window().

Dependances (en plus du toolkit) : resvg-py, numpy, pillow. Si absentes : message explicite, rien d'autre ne casse.
"""
import os
import queue
import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

T = {
    "fr": {
        "title": "Logos de thème Recalbox → DMD",
        "intro": "Récupère les logos des thèmes Recalbox (thèmes du hub, sans les installer sur la Recalbox, ou thèmes déjà installés), "
                 "les convertit pour le DMD et les copie sur la SD. Le DMD les affiche à la place des logos par défaut quand ce thème est actif dans Recalbox.",
        "rb_path": "Thèmes installés sur la Recalbox :",
        "browse": "Parcourir…",
        "lang": "Langue des logos (variantes) :",
        "use_hub": "Interroger le theme-hub",
        "check": "Vérifier les thèmes",
        "convert": "Convertir la sélection",
        "preview": "Aperçu",
        "copy": "Copier vers la SD…",
        "open_out": "Ouvrir le dossier",
        "col_theme": "Thème", "col_source": "Source", "col_state": "État", "col_detail": "Détail",
        "src_rb": "Recalbox", "src_hub": "hub", "src_both": "Recalbox + hub",
        "deps_missing": "Dépendances manquantes pour la conversion des logos de thème :\n{err}\n\nInstallez-les avec :\npip install resvg-py numpy pillow",
        "no_sel": "Sélectionnez au moins un thème dans la liste.",
        "checking": "Vérification en cours…",
        "check_done": "{n} thème(s) listé(s).",
        "converting": "Conversion de {name}…",
        "convert_done": "Terminé : {ok} converti(s), {ko} en échec.",
        "no_conv": "Ce thème n'a pas encore été converti : utilisez « Convertir la sélection ».",
        "no_drive": "Aucun lecteur amovible détecté. Insérez la carte SD du DMD.",
        "pick_drive": "Lecteur de la carte SD :",
        "copy_confirm": "Copier {n} thème(s) ({size} Mo) vers {drive}\\systems\\_defaults\\_themes\\ ?",
        "copying": "Copie de {name} vers {drive}…",
        "copy_done": "Copie terminée ({n} thème(s)). Éjectez la carte avant de la retirer.",
        "check_hint": "Source de conversion : la copie installée sur la Recalbox si elle existe (c'est celle qu'ES utilise), sinon l'archive du hub (seuls les logos sont téléchargés).",
        "ok": "OK", "close": "Fermer", "sample": "Planche de contrôle — {name}",
        "states": {"NOUVEAU": "NOUVEAU", "MAJ": "MISE À JOUR", "A JOUR": "À JOUR", "SANS LOGOS": "SANS LOGOS",
                   "DIFFERENT": "DIFFÉRENT", "ERREUR": "ERREUR"},
    },
    "en": {
        "title": "Recalbox theme logos → DMD",
        "intro": "Fetches the logos of Recalbox themes (hub themes without installing them on the Recalbox, or already installed themes), "
                 "converts them for the DMD and copies them to the SD card. The DMD shows them instead of the default logos when that theme is active in Recalbox.",
        "rb_path": "Themes installed on the Recalbox:",
        "browse": "Browse…",
        "lang": "Logo language (variants):",
        "use_hub": "Query the theme-hub",
        "check": "Check themes",
        "convert": "Convert selection",
        "preview": "Preview",
        "copy": "Copy to SD…",
        "open_out": "Open folder",
        "col_theme": "Theme", "col_source": "Source", "col_state": "Status", "col_detail": "Details",
        "src_rb": "Recalbox", "src_hub": "hub", "src_both": "Recalbox + hub",
        "deps_missing": "Missing dependencies for theme logo conversion:\n{err}\n\nInstall them with:\npip install resvg-py numpy pillow",
        "no_sel": "Select at least one theme in the list.",
        "checking": "Checking…",
        "check_done": "{n} theme(s) listed.",
        "converting": "Converting {name}…",
        "convert_done": "Done: {ok} converted, {ko} failed.",
        "no_conv": "This theme has not been converted yet: use “Convert selection”.",
        "no_drive": "No removable drive detected. Insert the DMD SD card.",
        "pick_drive": "SD card drive:",
        "copy_confirm": "Copy {n} theme(s) ({size} MB) to {drive}\\systems\\_defaults\\_themes\\ ?",
        "copying": "Copying {name} to {drive}…",
        "copy_done": "Copy finished ({n} theme(s)). Eject the card before removing it.",
        "check_hint": "Conversion source: the copy installed on the Recalbox when present (the one ES uses), otherwise the hub archive (only the logos are downloaded).",
        "ok": "OK", "close": "Close", "sample": "Check sheet — {name}",
        "states": {"NOUVEAU": "NEW", "MAJ": "UPDATE", "A JOUR": "UP TO DATE", "SANS LOGOS": "NO LOGOS",
                   "DIFFERENT": "DIFFERENT", "ERREUR": "ERROR"},
    },
    "es": {
        "title": "Logos de tema Recalbox → DMD",
        "intro": "Obtiene los logos de los temas de Recalbox (temas del hub sin instalarlos en la Recalbox, o temas ya instalados), "
                 "los convierte para el DMD y los copia en la SD. El DMD los muestra en lugar de los logos por defecto cuando ese tema está activo en Recalbox.",
        "rb_path": "Temas instalados en la Recalbox:",
        "browse": "Examinar…",
        "lang": "Idioma de los logos (variantes):",
        "use_hub": "Consultar el theme-hub",
        "check": "Comprobar temas",
        "convert": "Convertir selección",
        "preview": "Vista previa",
        "copy": "Copiar a la SD…",
        "open_out": "Abrir carpeta",
        "col_theme": "Tema", "col_source": "Origen", "col_state": "Estado", "col_detail": "Detalle",
        "src_rb": "Recalbox", "src_hub": "hub", "src_both": "Recalbox + hub",
        "deps_missing": "Faltan dependencias para convertir los logos de tema:\n{err}\n\nInstálelas con:\npip install resvg-py numpy pillow",
        "no_sel": "Seleccione al menos un tema de la lista.",
        "checking": "Comprobando…",
        "check_done": "{n} tema(s) listado(s).",
        "converting": "Convirtiendo {name}…",
        "convert_done": "Terminado: {ok} convertido(s), {ko} con error.",
        "no_conv": "Este tema aún no se ha convertido: use «Convertir selección».",
        "no_drive": "No se detecta ninguna unidad extraíble. Inserte la tarjeta SD del DMD.",
        "pick_drive": "Unidad de la tarjeta SD:",
        "copy_confirm": "¿Copiar {n} tema(s) ({size} MB) a {drive}\\systems\\_defaults\\_themes\\ ?",
        "copying": "Copiando {name} a {drive}…",
        "copy_done": "Copia terminada ({n} tema(s)). Expulse la tarjeta antes de retirarla.",
        "check_hint": "Origen de la conversión: la copia instalada en la Recalbox si existe (la que usa ES); si no, el archivo del hub (solo se descargan los logos).",
        "ok": "OK", "close": "Cerrar", "sample": "Hoja de control — {name}",
        "states": {"NOUVEAU": "NUEVO", "MAJ": "ACTUALIZAR", "A JOUR": "AL DÍA", "SANS LOGOS": "SIN LOGOS",
                   "DIFFERENT": "DISTINTO", "ERREUR": "ERROR"},
    },
}


def open_window(gui):
    """Point d'entree appele par le GUI principal. Verifie les dependances avant d'ouvrir la fenetre."""
    lang = "fr"
    try:
        lang = gui.lang_var.get()
    except Exception:
        pass
    tr = T.get(lang, T["fr"])
    try:
        import theme_logos as tl   # noqa: F401  (meme dossier que le GUI)
        import numpy  # noqa: F401
        import PIL  # noqa: F401
        import resvg_py  # noqa: F401
    except Exception as e:
        messagebox.showerror(tr["title"], tr["deps_missing"].format(err=f"{type(e).__name__}: {e}"), parent=gui.root)
        return
    return ThemeLogosWindow(gui, tr)


class ThemeLogosWindow:
    def __init__(self, gui, tr):
        import theme_logos as tl
        self.tl, self.gui, self.tr = tl, gui, tr
        self.tkmod = gui.tkmod
        self.sd_dir = Path(gui.sd_dir)
        self.out_root = self.sd_dir / "systems" / "_defaults" / "_themes"
        self.default_dir = self.sd_dir / "systems" / "_defaults"
        self.known = tl.known_systems_from_dir(str(self.default_dir))
        self.q: "queue.Queue" = queue.Queue()
        self.rows = {}          # dossier du theme -> dict (etat fusionne)
        self.hub = {}           # dossier -> ligne du catalogue du hub
        self.busy = False
        colors = {}
        try:
            colors = gui._theme_colors()
        except Exception:
            pass
        self.bg = colors.get("bg_main", "#F3F3F3")
        self.fg = colors.get("fg_text", "#000000")
        self.bg_action = colors.get("bg_button_action", "#00D084")

        w = self.win = tk.Toplevel(gui.root)
        w.title(tr["title"])
        w.configure(bg=self.bg)
        w.geometry("940x640")
        w.transient(gui.root)

        tk.Label(w, text=tr["intro"], bg=self.bg, fg=self.fg, wraplength=900, justify="left").pack(anchor="w", padx=12, pady=(10, 4))

        top = tk.Frame(w, bg=self.bg)
        top.pack(fill="x", padx=12, pady=4)
        tk.Label(top, text=tr["rb_path"], bg=self.bg, fg=self.fg).grid(row=0, column=0, sticky="w")
        self.rb_var = tk.StringVar(value=tl.DEFAULT_RB_THEMES)
        tk.Entry(top, textvariable=self.rb_var, width=52).grid(row=0, column=1, padx=6, sticky="we")
        tk.Button(top, text=tr["browse"], command=self._browse_rb).grid(row=0, column=2)
        tk.Label(top, text=tr["lang"], bg=self.bg, fg=self.fg).grid(row=1, column=0, sticky="w", pady=(4, 0))
        self.lang_var = tk.StringVar(value="en_US")
        tk.Entry(top, textvariable=self.lang_var, width=10).grid(row=1, column=1, sticky="w", padx=6, pady=(4, 0))
        self.region_var = tk.StringVar(value="us")      # emulationstation.theme.region (us par defaut, comme ES)
        tk.Label(top, text="région :", bg=self.bg, fg=self.fg).grid(row=1, column=1, sticky="w", padx=(90, 0), pady=(4, 0))
        ttk.Combobox(top, textvariable=self.region_var, values=("us", "eu", "jp"), width=4, state="readonly").grid(row=1, column=1, sticky="w", padx=(140, 0), pady=(4, 0))
        self.hub_var = tk.BooleanVar(value=True)
        tk.Checkbutton(top, text=tr["use_hub"], variable=self.hub_var, bg=self.bg, fg=self.fg, selectcolor="white").grid(row=1, column=1, sticky="e", pady=(4, 0))
        top.columnconfigure(1, weight=1)

        bar = tk.Frame(w, bg=self.bg)
        bar.pack(fill="x", padx=12, pady=(6, 4))
        self.btn_check = self._btn(bar, tr["check"], self._on_check, action=True)
        self.btn_convert = self._btn(bar, tr["convert"], self._on_convert, action=True)
        self.btn_preview = self._btn(bar, tr["preview"], self._on_preview)
        self.btn_copy = self._btn(bar, tr["copy"], self._on_copy)
        self._btn(bar, tr["open_out"], self._on_open_out)

        tk.Label(w, text=tr["check_hint"], bg=self.bg, fg="#555555", wraplength=900, justify="left").pack(anchor="w", padx=12)

        frame = tk.Frame(w, bg=self.bg)
        frame.pack(fill="both", expand=True, padx=12, pady=6)
        cols = ("theme", "source", "state", "detail")
        self.tree = ttk.Treeview(frame, columns=cols, show="headings", selectmode="extended", height=11)
        for c, key, wd in (("theme", "col_theme", 250), ("source", "col_source", 110), ("state", "col_state", 120), ("detail", "col_detail", 380)):
            self.tree.heading(c, text=tr[key])
            self.tree.column(c, width=wd, anchor="w")
        sb = ttk.Scrollbar(frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        self.tree.pack(side="left", fill="both", expand=True)
        sb.pack(side="left", fill="y")

        self.status = tk.StringVar(value=f"{self.out_root}")
        tk.Label(w, textvariable=self.status, bg=self.bg, fg=self.fg, anchor="w").pack(fill="x", padx=12)
        self.log = tk.Text(w, height=8, state="disabled", bg="#101010", fg="#d0d0d0")
        self.log.pack(fill="x", padx=12, pady=(2, 10))

        w.protocol("WM_DELETE_WINDOW", self._on_close)
        self.win.after(100, self._drain)
        threading.Thread(target=self._detect_rb, daemon=True).start()

    # ------------------------------------------------------------------ utilitaires
    def _btn(self, parent, text, cmd, action=False):
        b = tk.Button(parent, text=text, command=cmd, bd=2, relief="solid", padx=10, pady=4,
                      bg=self.bg_action if action else "#FFFFFF", fg="#000000", font=("TkDefaultFont", 10, "bold"))
        b.pack(side="left", padx=(0, 8))
        return b

    def _post(self, kind, *a):
        self.q.put((kind, a))

    def _drain(self):
        try:
            while True:
                kind, a = self.q.get_nowait()
                if kind == "log":
                    self.log.config(state="normal")
                    self.log.insert("end", a[0] + "\n")
                    self.log.see("end")
                    self.log.config(state="disabled")
                elif kind == "status":
                    self.status.set(a[0])
                elif kind == "rows":
                    self._fill_rows()
                elif kind == "rb":
                    self.rb_var.set(a[0])
                elif kind == "lang":
                    self.lang_var.set(a[0])
                elif kind == "region":
                    self.region_var.set(a[0] if a[0] in ("us", "eu", "jp") else "us")
                elif kind == "busy":
                    self._set_busy(a[0])
                elif kind == "info":
                    messagebox.showinfo(self.tr["title"], a[0], parent=self.win)
                elif kind == "error":
                    messagebox.showerror(self.tr["title"], a[0], parent=self.win)
                elif kind == "preview":
                    self._show_preview(a[0])
                elif kind == "recheck":
                    self._on_check()
        except queue.Empty:
            pass
        if self.win.winfo_exists():
            self.win.after(100, self._drain)

    def _set_busy(self, on):
        self.busy = on
        for b in (self.btn_check, self.btn_convert, self.btn_copy):
            b.config(state="disabled" if on else "normal")

    def _log(self, s):
        self._post("log", str(s))

    def _on_close(self):
        self.win.destroy()

    def _browse_rb(self):
        d = filedialog.askdirectory(parent=self.win, title=self.tr["rb_path"])
        if d:
            self.rb_var.set(d)

    def _on_open_out(self):
        os.makedirs(self.out_root, exist_ok=True)
        try:
            os.startfile(str(self.out_root))   # Windows
        except Exception:
            pass

    def _detect_rb(self):
        """Detecte le partage de la Recalbox (hors thread principal : la resolution reseau peut etre lente)."""
        try:
            host = self.tkmod.detect_recalbox_share()
        except Exception:
            host = None
        if host:
            path = rf"\\{host}\share\themes"
            self._post("rb", path)
            self._post("lang", self.tl.read_rb_language(path))
            self._post("region", self.tl.read_rb_region(path))
            self._log(f"Recalbox détectée : {path}")

    def _prefer(self):
        return self.tl.prefer_keys(self.lang_var.get().strip(), self.region_var.get())

    def _fill_rows(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for folder, r in sorted(self.rows.items(), key=lambda kv: ({"NOUVEAU": 0, "MAJ": 1}.get(kv[1]["state"], 2), kv[0])):
            src = {"rb": self.tr["src_rb"], "hub": self.tr["src_hub"], "both": self.tr["src_both"]}[r["source"]]
            self.tree.insert("", "end", iid=folder, values=(folder, src, self.tr["states"].get(r["state"], r["state"]), r["detail"]))

    def _selected(self):
        sel = list(self.tree.selection())
        if not sel:
            messagebox.showinfo(self.tr["title"], self.tr["no_sel"], parent=self.win)
        return sel

    # ------------------------------------------------------------------ verifier
    def _on_check(self):
        if self.busy:
            return
        self._post("busy", True)
        self._post("status", self.tr["checking"])
        threading.Thread(target=self._check_worker, args=(self.rb_var.get().strip(), self.hub_var.get(), self._prefer()), daemon=True).start()

    def _check_worker(self, rb, use_hub, prefer):
        tl = self.tl
        try:
            rb_ok = bool(rb) and os.path.isdir(rb)
            if not rb_ok:
                self._log(f"Thèmes de la Recalbox inaccessibles ({rb}) : seul le hub sera interrogé.")
            raw = tl.check_status(str(self.out_root), rb if rb_ok else None, use_hub, self.known, log=self._log, prefer=prefer)
            merged = {}
            for folder, st, why, ver, src in raw:
                m = merged.setdefault(folder, {"state": st, "detail": why, "rb": False, "hub": False, "hub_version": None})
                m["rb" if src == "rb" else "hub"] = True
                if src == "hub":
                    m["hub_version"] = ver
                if src == "rb" or (not m["rb"] and src == "hub"):
                    m["state"], m["detail"] = st, why        # l'etat de la copie Recalbox prime
            for folder, m in merged.items():
                m["source"] = "both" if (m["rb"] and m["hub"]) else "rb" if m["rb"] else "hub"
                if m["hub_version"] is not None and m["source"] == "both":
                    m["detail"] += f"  (hub v{m['hub_version']})"
            self.rows = merged
            if use_hub:
                try:
                    self.hub = {h["folder"]: h for h in tl.hub_catalog()}
                except Exception as e:
                    self._log(f"theme-hub injoignable : {e}")
            self._post("rows")
            self._post("status", self.tr["check_done"].format(n=len(merged)))
        except Exception as e:
            self._post("error", f"{type(e).__name__}: {e}")
        finally:
            self._post("busy", False)

    # ------------------------------------------------------------------ convertir
    def _on_convert(self):
        if self.busy:
            return
        sel = self._selected()
        if not sel:
            return
        self._post("busy", True)
        threading.Thread(target=self._convert_worker, args=(sel, self.rb_var.get().strip(), self._prefer()), daemon=True).start()

    def _convert_worker(self, folders, rb, prefer):
        tl = self.tl
        ok = ko = 0
        last_ok = None
        for folder in folders:
            self._post("status", self.tr["converting"].format(name=folder))
            self._log(f"=== {folder}")
            try:
                out = str(self.out_root / tl.theme_dir_name(folder))
                rb_dir = os.path.join(rb, folder) if rb else ""
                hub_info, src, label, rf = None, None, "hub", None
                # reference = theme-hub (stable/public) ; copie de la Recalbox seulement si le theme n est pas dans le hub
                h = self.hub.get(folder)
                if not h and self.hub_var.get():
                    try:
                        h = {x["folder"]: x for x in tl.hub_catalog()}.get(folder)
                    except Exception:
                        h = None
                if h and h.get("zips"):
                    rf = tl.RangeFile(tl.hub_zip_urls(folder, h["zips"][0]))
                    src = tl.ZipSource(rf)
                    hub_info = {"hub_version": h.get("version"), "zip": h["zips"][0]}
                elif rb_dir and os.path.isdir(rb_dir) and os.path.exists(os.path.join(rb_dir, "theme.xml")):
                    src, label = tl.DirSource(rb_dir), "rb"
                else:
                    raise RuntimeError("thème absent du hub et non installé sur la Recalbox")
                tl.convert_theme(src, out, self.known, log=self._log, hub_info=hub_info, source_label=label, prefer=prefer)
                if rf is not None:
                    self._log(f"téléchargé : {rf.fetched / 1e6:.1f} Mo sur {rf.size / 1e6:.0f} Mo")
                ok += 1
                last_ok = folder
            except Exception as e:
                ko += 1
                self._log(f"ÉCHEC {folder} : {e}")
        self._post("status", self.tr["convert_done"].format(ok=ok, ko=ko))
        self._post("busy", False)
        # planche de controle du dernier theme converti, puis rafraichit l'etat (les themes convertis passent en "A JOUR")
        if last_ok:
            self._post("preview", last_ok)
        self._post("recheck")

    # ------------------------------------------------------------------ apercu
    def _on_preview(self):
        sel = self._selected()
        if sel:
            self._show_preview(sel[0])

    def _show_preview(self, folder):
        tl = self.tl
        d = self.out_root / tl.theme_dir_name(folder)
        if not d.is_dir() or not any(f.endswith(".raw565") for f in os.listdir(d)):
            messagebox.showinfo(self.tr["title"], self.tr["no_conv"], parent=self.win)
            return
        try:
            from PIL import ImageTk
            sheet, _names = tl.preview_sheet(str(d), str(self.default_dir))
        except Exception as e:
            messagebox.showerror(self.tr["title"], f"{type(e).__name__}: {e}", parent=self.win)
            return
        pw = tk.Toplevel(self.win)
        pw.title(self.tr["sample"].format(name=folder))
        pw.configure(bg=self.bg)
        canvas = tk.Canvas(pw, bg="#2d2d2d", width=min(sheet.width + 24, 900), height=min(sheet.height + 8, 700), highlightthickness=0)
        vs = ttk.Scrollbar(pw, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=vs.set, scrollregion=(0, 0, sheet.width, sheet.height))
        photo = ImageTk.PhotoImage(sheet)
        canvas.create_image(0, 0, anchor="nw", image=photo)
        canvas.image = photo           # reference (evite le ramasse-miettes)
        canvas.pack(side="left", fill="both", expand=True)
        vs.pack(side="left", fill="y")

    # ------------------------------------------------------------------ copier vers la SD
    def _on_copy(self):
        if self.busy:
            return
        sel = self._selected()
        if not sel:
            return
        names = [self.tl.theme_dir_name(f) for f in sel]
        missing = [n for n in names if not (self.out_root / n).is_dir()]
        if missing:
            messagebox.showinfo(self.tr["title"], self.tr["no_conv"] + "\n" + ", ".join(missing), parent=self.win)
            return
        try:
            drives = self.tkmod._list_removable_drives_ex()
        except Exception:
            drives = []
        if not drives:
            messagebox.showinfo(self.tr["title"], self.tr["no_drive"], parent=self.win)
            return
        letter = self._pick_drive(drives)
        if not letter:
            return
        size = sum(f.stat().st_size for n in names for f in (self.out_root / n).rglob("*") if f.is_file()) / 1e6
        if not messagebox.askyesno(self.tr["title"], self.tr["copy_confirm"].format(n=len(names), size=f"{size:.1f}", drive=letter), parent=self.win):
            return
        self._post("busy", True)
        threading.Thread(target=self._copy_worker, args=(names, letter), daemon=True).start()

    def _pick_drive(self, drives):
        if len(drives) == 1:
            return drives[0][0]
        dlg = tk.Toplevel(self.win)
        dlg.title(self.tr["pick_drive"])
        dlg.transient(self.win)
        dlg.grab_set()
        var = tk.StringVar(value=drives[0][0])
        tk.Label(dlg, text=self.tr["pick_drive"]).pack(padx=14, pady=(12, 4))
        for d in drives:
            tk.Radiobutton(dlg, text=f"{d[0]}  {d[1]}  ({d[2]}, {d[3] if len(d) > 3 else ''})", variable=var, value=d[0]).pack(anchor="w", padx=14)
        res = {"v": None}

        def ok():
            res["v"] = var.get()
            dlg.destroy()

        tk.Button(dlg, text=self.tr["ok"], command=ok, padx=14).pack(pady=12)
        self.win.wait_window(dlg)
        return res["v"]

    def _copy_worker(self, names, letter):
        n_ok = 0
        for name in names:
            self._post("status", self.tr["copying"].format(name=name, drive=letter))
            try:
                dst = f"{letter}\\systems\\_defaults\\_themes\\{name}"
                os.makedirs(dst, exist_ok=True)
                copied, failed, interrupted = self.tkmod._copy_to_drive(self.out_root / name, dst, True)
                self._log(f"{name} : {copied} fichier(s) copié(s), {len(failed)} échec(s)" + (" — INTERROMPU" if interrupted else ""))
                if not failed and not interrupted:
                    n_ok += 1
            except Exception as e:
                self._log(f"ÉCHEC copie {name} : {e}")
        self._post("status", self.tr["copy_done"].format(n=n_ok))
        self._post("busy", False)
