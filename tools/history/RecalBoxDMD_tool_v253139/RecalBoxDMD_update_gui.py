# -*- coding: utf-8 -*-
# ============================================
# safe-modify -- Historique des modifications
# ============================================
# Version actuelle : v2
#
# v2 -- 2026-12-24 -- safe-modify -- consoles (3) et politique (4) cote a cote (colonnes), liste reduite en largeur : tout tient sur une page.
#
# v1 -- 2026-12-24 -- Creation : panneau « Mettre a jour mon installation » de l'onglet Installation (ouvert depuis le cadre de l'accueil, RecalBoxDMD_mode1_home).
#      Complete une carte microSD / un dossier / un Raspberry Pi EXISTANTS : plusieurs sources de ROMs (ordre = priorite), consoles nouvelles ou deja presentes
#      (grisees mais cochables), « uniquement les manquants » (defaut) ou « tout remplacer », simulation. La logique est dans RecalBoxDMD_update.py (testee sans fenetre).
# ============================================
from __future__ import annotations

import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

import RecalBoxDMD_cachesync as cs
import RecalBoxDMD_cachesync_gui as csg
import RecalBoxDMD_prefs as prefs
import RecalBoxDMD_update as up

MAX_SOURCES = 3

P = {
    "fr": {
        "title": "Mettre à jour mon installation", "back": "‹ Retour à l'installation",
        "intro": "Ajoute de nouvelles consoles ou met à jour un nouveau scrape sur une carte ou un Raspberry Pi déjà installés. Rien n'est effacé : les caches sont complétés, pas refaits.",
        "target": "1. Où est l'installation ?", "t_sd": "Carte microSD / dossier", "t_pi": "Raspberry Pi", "drive": "Lecteur ou dossier :", "browse": "Parcourir…",
        "pi_host": "Adresse du Pi :", "pi_user": "Utilisateur :", "pi_pw": "Mot de passe :", "read": "Lire la cible",
        "sources": "2. D'où viennent les ROMs et les scrapes ?", "src_help": "Plusieurs sources possibles (ex. deux Recalbox). Pour un même jeu, la source du haut a la priorité.",
        "src_n": "Source {n}", "ver": "Version Recalbox :", "up": "↑", "rm": "✕", "add_src": "+ Ajouter une source", "list": "Lister les consoles",
        "consoles": "3. Quelles consoles ?", "cons_help": "Gris = déjà sur la cible (cochables pour un nouveau scrape). Ctrl / Maj pour en choisir plusieurs.", "detect": "Cocher les nouveautés",
        "policy": "4. Pour une console déjà présente :", "p_missing": "Uniquement les manquants (rien n'est modifié)", "p_replace": "Tout remplacer (images de même nom remplacées)",
        "p_warn": "Les images déjà sur la cible seront remplacées par celles du scrape (une carte texte ne remplace jamais un vrai logo).",
        "simul": "Simulation (ne rien écrire)", "run": "Mettre à jour", "stop": "Arrêter",
        "idle": "Choisissez la cible puis « {read} ».", "connecting": "Connexion au Pi…", "reading": "Lecture de la cible…", "pw_refused": "Mot de passe refusé par le Pi.",
        "pi_fail": "Pi injoignable ({e}).", "no_target": "Choisissez un lecteur ou un dossier contenant « systems ».", "no_systems_dir": "Pas de dossier « systems » dans {p}.",
        "read_ok": "{label} : {nd} console(s) avec images.", "no_src": "Indiquez au moins un dossier de ROMs valable (contenant des consoles avec gamelist.xml).",
        "listed": "{n} console(s) trouvée(s) dans {k} source(s).", "need_read": "Lisez d'abord la cible (bouton « {read} »).", "pick": "Cochez au moins une console.",
        "cons_new": "nouvelle", "cons_present": "déjà présente", "from_src": "source(s) {s}", "detect_n": "{n} nouvelle(s) console(s) cochée(s).",
        "confirm": "{n} console(s) : {names}\n\n{pol}\n\nVers : {label}\n\nLes caches seront complétés (anciens gardés en .bak). Continuer ?",
        "pol_missing": "Rien d'existant ne sera modifié : seules les images manquantes sont ajoutées.", "pol_replace": "ATTENTION : les images de même nom seront remplacées.",
        "step_extract": "Extraction et conversion ({n} console(s))… plusieurs minutes", "step_write": "Copie et mise à jour des caches…", "step_restart": "Redémarrage du service du Pi…",
        "sim_new": "{n} : NOUVELLE console (extraction, copie, images par défaut et logos de thèmes manquants, caches)",
        "sim_present": "{n} : déjà présente ({pol})", "sim_end": "Simulation terminée : rien n'a été écrit.",
        "done": "Terminé : {added} ajoutée(s), {updated} mise(s) à jour, {skipped} sans image ({copied} fichier(s) copié(s)).",
        "failed": "Échec : {e}", "cancelled": "Arrêté.", "unknown": "Console introuvable dans les sources : {x}",
    },
    "en": {
        "title": "Update my installation", "back": "‹ Back to the installation",
        "intro": "Adds new systems or applies a new scrape on a card or Raspberry Pi that is already installed. Nothing is erased: the caches are completed, not rebuilt.",
        "target": "1. Where is the installation?", "t_sd": "microSD card / folder", "t_pi": "Raspberry Pi", "drive": "Drive or folder:", "browse": "Browse…",
        "pi_host": "Pi address:", "pi_user": "User:", "pi_pw": "Password:", "read": "Read the target",
        "sources": "2. Where do the ROMs and scrapes come from?", "src_help": "Several sources are possible (e.g. two Recalbox). For the same game, the top source has priority.",
        "src_n": "Source {n}", "ver": "Recalbox version:", "up": "↑", "rm": "✕", "add_src": "+ Add a source", "list": "List the systems",
        "consoles": "3. Which systems?", "cons_help": "Grey = already on the target (tickable for a new scrape). Ctrl / Shift for several.", "detect": "Tick what is new",
        "policy": "4. For a system that is already there:", "p_missing": "Only the missing ones (nothing is modified)", "p_replace": "Replace everything (same-name images replaced)",
        "p_warn": "Images already on the target will be replaced by those of the scrape (a text card never replaces a real logo).",
        "simul": "Simulation (write nothing)", "run": "Update", "stop": "Stop",
        "idle": "Pick the target then « {read} ».", "connecting": "Connecting to the Pi…", "reading": "Reading the target…", "pw_refused": "Password refused by the Pi.",
        "pi_fail": "Pi unreachable ({e}).", "no_target": "Pick a drive or a folder containing « systems ».", "no_systems_dir": "No « systems » folder in {p}.",
        "read_ok": "{label}: {nd} system(s) with images.", "no_src": "Give at least one valid ROMs folder (with systems that have a gamelist.xml).",
        "listed": "{n} system(s) found in {k} source(s).", "need_read": "Read the target first (« {read} » button).", "pick": "Tick at least one system.",
        "cons_new": "new", "cons_present": "already there", "from_src": "source(s) {s}", "detect_n": "{n} new system(s) ticked.",
        "confirm": "{n} system(s): {names}\n\n{pol}\n\nTo: {label}\n\nThe caches will be completed (old ones kept as .bak). Continue?",
        "pol_missing": "Nothing existing will be modified: only missing images are added.", "pol_replace": "WARNING: same-name images will be replaced.",
        "step_extract": "Extracting and converting ({n} system(s))… several minutes", "step_write": "Copying and updating the caches…", "step_restart": "Restarting the Pi service…",
        "sim_new": "{n}: NEW system (extraction, copy, missing default images and theme logos, caches)",
        "sim_present": "{n}: already there ({pol})", "sim_end": "Simulation finished: nothing was written.",
        "done": "Done: {added} added, {updated} updated, {skipped} without images ({copied} file(s) copied).",
        "failed": "Failed: {e}", "cancelled": "Stopped.", "unknown": "System not found in the sources: {x}",
    },
    "es": {
        "title": "Actualizar mi instalación", "back": "‹ Volver a la instalación",
        "intro": "Añade consolas nuevas o aplica un scrape nuevo en una tarjeta o una Raspberry Pi ya instaladas. No se borra nada: las cachés se completan, no se rehacen.",
        "target": "1. ¿Dónde está la instalación?", "t_sd": "Tarjeta microSD / carpeta", "t_pi": "Raspberry Pi", "drive": "Unidad o carpeta:", "browse": "Examinar…",
        "pi_host": "Dirección de la Pi:", "pi_user": "Usuario:", "pi_pw": "Contraseña:", "read": "Leer el destino",
        "sources": "2. ¿De dónde vienen las ROMs y los scrapes?", "src_help": "Varias fuentes posibles (p. ej. dos Recalbox). Para un mismo juego, la fuente de arriba tiene prioridad.",
        "src_n": "Fuente {n}", "ver": "Versión de Recalbox:", "up": "↑", "rm": "✕", "add_src": "+ Añadir una fuente", "list": "Listar las consolas",
        "consoles": "3. ¿Qué consolas?", "cons_help": "Gris = ya está en el destino (marcable para un scrape nuevo). Ctrl / Mayús para varias.", "detect": "Marcar las novedades",
        "policy": "4. Para una consola que ya está:", "p_missing": "Solo las que faltan (no se modifica nada)", "p_replace": "Reemplazar todo (imágenes del mismo nombre reemplazadas)",
        "p_warn": "Las imágenes que ya están en el destino se reemplazarán por las del scrape (una tarjeta de texto nunca reemplaza un logo real).",
        "simul": "Simulación (no escribir nada)", "run": "Actualizar", "stop": "Detener",
        "idle": "Elija el destino y « {read} ».", "connecting": "Conectando con la Pi…", "reading": "Leyendo el destino…", "pw_refused": "Contraseña rechazada por la Pi.",
        "pi_fail": "Pi inaccesible ({e}).", "no_target": "Elija una unidad o carpeta que contenga « systems ».", "no_systems_dir": "No hay carpeta « systems » en {p}.",
        "read_ok": "{label}: {nd} consola(s) con imágenes.", "no_src": "Indique al menos una carpeta de ROMs válida (con consolas que tengan gamelist.xml).",
        "listed": "{n} consola(s) encontrada(s) en {k} fuente(s).", "need_read": "Lea primero el destino (botón « {read} »).", "pick": "Marque al menos una consola.",
        "cons_new": "nueva", "cons_present": "ya está", "from_src": "fuente(s) {s}", "detect_n": "{n} consola(s) nueva(s) marcada(s).",
        "confirm": "{n} consola(s): {names}\n\n{pol}\n\nHacia: {label}\n\nLas cachés se completarán (las antiguas se guardan como .bak). ¿Continuar?",
        "pol_missing": "No se modificará nada existente: solo se añaden las imágenes que faltan.", "pol_replace": "ATENCIÓN: las imágenes del mismo nombre se reemplazarán.",
        "step_extract": "Extrayendo y convirtiendo ({n} consola(s))… varios minutos", "step_write": "Copiando y actualizando las cachés…", "step_restart": "Reiniciando el servicio de la Pi…",
        "sim_new": "{n}: consola NUEVA (extracción, copia, imágenes por defecto y logos de temas que faltan, cachés)",
        "sim_present": "{n}: ya está ({pol})", "sim_end": "Simulación terminada: no se escribió nada.",
        "done": "Terminado: {added} añadida(s), {updated} actualizada(s), {skipped} sin imágenes ({copied} archivo(s) copiado(s)).",
        "failed": "Error: {e}", "cancelled": "Detenido.", "unknown": "Consola no encontrada en las fuentes: {x}",
    },
}


X = {   # question « autres sources de ROMs » du Mode 1 (posee seulement si l'utilisateur a declare une 2e Recalbox)
    "fr": {"ask_t": "Autres sources de ROMs", "ask_q": "Voulez-vous aussi lire les ROMs et les scrapes d'une AUTRE Recalbox (un seul DMD pour plusieurs Recalbox) pour que le DMD ait tous les logos à jour ?\n\nRépondez Non si vous n'avez qu'une Recalbox.\n\n(Pour un même jeu, la Recalbox principale a la priorité.)",
           "dlg_t": "Autres sources de ROMs", "dlg_h": "Dossier des ROMs de l'autre Recalbox (celui qui contient les consoles) et sa version. Jusqu'à 2 sources de plus ; la source du haut passe avant la suivante.",
           "only": "Ajouter aussi les consoles qui n'existent que sur ces sources", "ok": "Valider", "skip": "Continuer sans autre source", "browse": "Parcourir…", "ver": "Version :", "src": "Source supplémentaire {n}",
           "bad": "Aucun dossier valable (avec des consoles contenant un gamelist.xml) : ces sources sont ignorées."},
    "en": {"ask_t": "Other ROMs sources", "ask_q": "Do you also want to read the ROMs and scrapes of ANOTHER Recalbox (one DMD for several Recalbox) so the DMD has all the logos up to date?\n\nAnswer No if you only have one Recalbox.\n\n(For the same game, the main Recalbox has priority.)",
           "dlg_t": "Other ROMs sources", "dlg_h": "ROMs folder of the other Recalbox (the one holding the systems) and its version. Up to 2 more sources; the top one comes before the next.",
           "only": "Also add the systems that only exist on these sources", "ok": "Confirm", "skip": "Continue without another source", "browse": "Browse…", "ver": "Version:", "src": "Extra source {n}",
           "bad": "No valid folder (with systems holding a gamelist.xml): these sources are ignored."},
    "es": {"ask_t": "Otras fuentes de ROMs", "ask_q": "¿Quiere leer también las ROMs y scrapes de OTRA Recalbox (un solo DMD para varias Recalbox) para que el DMD tenga todos los logos al día?\n\nResponda No si solo tiene una Recalbox.\n\n(Para un mismo juego, la Recalbox principal tiene prioridad.)",
           "dlg_t": "Otras fuentes de ROMs", "dlg_h": "Carpeta de ROMs de la otra Recalbox (la que contiene las consolas) y su versión. Hasta 2 fuentes más; la de arriba va antes que la siguiente.",
           "only": "Añadir también las consolas que solo existen en estas fuentes", "ok": "Validar", "skip": "Continuar sin otra fuente", "browse": "Examinar…", "ver": "Versión:", "src": "Fuente adicional {n}",
           "bad": "Ninguna carpeta válida (con consolas que tengan gamelist.xml): estas fuentes se ignoran."},
}


def ask_extra_sources(gui, default_profile: str = "11.x-10.x") -> dict:
    """Mode 1 : demande (thread principal, avant tout worker) les dossiers de ROMs des AUTRES Recalbox. Renvoie {"sources": [(Path, profil)], "extra_only": bool} ; vide = aucune."""
    lang = gui.lang_var.get()
    x = X.get(lang, X["fr"])
    none = {"sources": [], "extra_only": False}
    if not gui._themed_yesno(x["ask_t"], x["ask_q"]):
        return none
    tool = gui.tkmod
    c = gui._theme_colors()
    bg, fg = c.get("bg_main", "#F3F3F3"), c.get("fg_text", "#000000")
    bg_action, bg_normal, bg_box = c.get("bg_button_action", "#FFD400"), c.get("bg_button_normal", "#FFFFFF"), c.get("bg_text", "#FFFFFF")
    keys = list(tool.RECALBOX_PROFILES.keys())
    labels = {k: f"{k} — {tool.RECALBOX_PROFILES[k]['description']}" for k in keys}
    dlg = tk.Toplevel(gui.root)
    dlg.title(x["dlg_t"]); dlg.configure(bg=bg); dlg.transient(gui.root); dlg.resizable(False, False)
    res = {"ok": False}
    rows = []
    tk.Label(dlg, text=x["dlg_h"], bg=bg, fg=fg, wraplength=640, justify="left", anchor="w").pack(fill="x", padx=14, pady=(12, 6))
    for n in (1, 2):
        f = tk.Frame(dlg, bg=bg); f.pack(fill="x", padx=14, pady=2)
        tk.Label(f, text=x["src"].format(n=n) + " :", bg=bg, fg=fg, width=18, anchor="w").pack(side="left")
        pv = tk.StringVar(); vv = tk.StringVar(value=default_profile if default_profile in keys else keys[0])
        tk.Entry(f, textvariable=pv, width=34).pack(side="left", padx=4)
        tk.Button(f, text=x["browse"], bg=bg_normal, fg="#000000", bd=2, relief="solid",
                  command=lambda v=pv: v.set(filedialog.askdirectory(parent=dlg) or v.get())).pack(side="left", padx=(0, 6))
        cb = ttk.Combobox(f, state="readonly", width=30, values=[labels[k] for k in keys])
        cb.set(labels[vv.get()])
        cb.bind("<<ComboboxSelected>>", lambda e, vv=vv, cb=cb: vv.set(keys[cb.current()]))
        cb.pack(side="left")
        rows.append((pv, vv))
    only = tk.BooleanVar(value=True)
    tk.Checkbutton(dlg, text=x["only"], variable=only, bg=bg, fg=fg, selectcolor=sel_rb, activebackground=act_rb).pack(anchor="w", padx=14, pady=(6, 0))
    bf = tk.Frame(dlg, bg=bg); bf.pack(fill="x", padx=14, pady=12)

    def _ok():
        res["ok"] = True
        dlg.destroy()
    tk.Button(bf, text=x["ok"], command=_ok, bg=bg_action, fg="#000000", bd=2, relief="solid", padx=12, pady=4, font=("TkDefaultFont", 10, "bold")).pack(side="left", padx=(0, 8))
    tk.Button(bf, text=x["skip"], command=dlg.destroy, bg=bg_normal, fg="#000000", bd=2, relief="solid", padx=12, pady=4).pack(side="left")
    dlg.grab_set()
    gui.root.wait_window(dlg)
    if not res["ok"]:
        return none
    out = []
    for pv, vv in rows:
        p = pv.get().strip()
        if p and up.list_consoles(Path(p)):
            out.append((Path(p), vv.get()))
        elif p:
            messagebox.showinfo(x["dlg_t"], x["bad"], parent=gui.root)
    return {"sources": out, "extra_only": bool(only.get())}


def _t(lang):
    return P.get(lang, P["fr"])


def title(lang):
    return _t(lang)["title"]


def open_overlay(gui) -> None:
    """Ouvre le panneau PAR-DESSUS l'onglet Installation (l'accueil se masque tant qu'il est ouvert)."""
    old = getattr(gui, "_update_overlay", None)
    if old is not None:
        try:
            old.destroy()
        except tk.TclError:
            pass
    c = gui._theme_colors()
    host = tk.Frame(gui.tab_main, bg=c.get("bg_main", "#F3F3F3"))
    host._theme_exempt = True
    host.place(x=0, y=0, relwidth=1, relheight=1)
    host.lift()
    gui._update_overlay = host
    gui._update_open = True

    def _closed(e=None):
        if e is None or e.widget is host:
            gui._update_open = False
            gui._update_overlay = None
    host.bind("<Destroy>", _closed, add="+")
    # Habillage du theme de l'appli (meme principe que l'accueil de l'onglet) : l'IMAGE du theme reste visible autour d'un cadre plein aux couleurs du theme.
    card = tk.Frame(host, bg=c.get("bg_main", "#F3F3F3"), bd=2, relief="solid")
    card._theme_exempt = True
    card._no_bg_slice = True
    card.pack(fill="both", expand=True, padx=10, pady=10)
    build_panel(gui, card, on_back=host.destroy)
    host.busy_fn = getattr(card, "busy_fn", None)

    def _slice():
        try:
            import RecalBoxDMD_themes as th
            gui.root.update_idletasks()
            th.slice_single_frame(gui, host)
        except Exception:   # noqa: BLE001
            pass
    host.after(120, _slice)


def build_panel(gui, host, on_back=None) -> None:
    lang = gui.lang_var.get() if hasattr(gui, "lang_var") else "fr"
    t = _t(lang)
    tool = gui.tkmod
    c = gui._theme_colors()
    bg, fg = c.get("bg_main", "#F3F3F3"), c.get("fg_text", "#000000")
    bg_action, bg_normal, bg_box = c.get("bg_button_action", "#FFD400"), c.get("bg_button_normal", "#FFFFFF"), c.get("bg_text", "#FFFFFF")
    fg_box = c.get("fg_textbox", "#000000")
    bg_list, fg_list = c.get("bg_listbox", bg_box), c.get("fg_listbox", fg_box)      # memes couleurs que les listes du reste de l'appli
    sel_rb, act_rb = c.get("fg_heading", "#FF6600"), c.get("bg_frame", "#E7E7E7")      # pastille des cases et survol, comme _walk_and_apply
    fg_head = c.get("fg_heading", fg)
    cv = tk.Canvas(host, bg=bg, highlightthickness=0)
    vs = tk.Scrollbar(host, command=cv.yview)
    cv.configure(yscrollcommand=vs.set)
    vs.pack(side="right", fill="y")
    cv.pack(side="left", fill="both", expand=True)
    body = tk.Frame(cv, bg=bg, padx=10, pady=8)
    win_id = cv.create_window((0, 0), window=body, anchor="nw")
    body.bind("<Configure>", lambda e: cv.configure(scrollregion=cv.bbox("all")))
    cv.bind("<Configure>", lambda e: cv.itemconfigure(win_id, width=e.width))
    cv.bind("<Enter>", lambda e: cv.bind_all("<MouseWheel>", lambda ev: cv.yview_scroll(int(-ev.delta / 120), "units")))
    cv.bind("<Leave>", lambda e: cv.unbind_all("<MouseWheel>"))
    state ={"closed": False, "busy": False, "target": None, "pi_client": None, "have": None, "detected": None, "rows": [], "idx": []}
    host.busy_fn = lambda: state["busy"]
    host.bind("<Destroy>", lambda e: state.update(closed=True) if e.widget is host else None, add="+")

    def _post(fn, *a):
        if state["closed"] or getattr(gui, "_app_closing", False):
            return
        try:
            gui.root.after(0, lambda: None if state["closed"] else fn(*a))
        except (RuntimeError, tk.TclError):
            pass

    def lbl(parent, text, bold=False, **kw):
        return tk.Label(parent, text=text, bg=bg, fg=fg_head if bold else fg, anchor="w", font=("TkDefaultFont", 10, "bold") if bold else ("TkDefaultFont", 10), **kw)

    def btn(parent, text, cmd, action=False, w=None):
        return tk.Button(parent, text=text, command=cmd, bg=bg_action if action else bg_normal, fg="#000000", bd=2, relief="solid", padx=8, pady=3,
                         font=("TkDefaultFont", 10, "bold"), width=w)

    # ── en-tête ────────────────────────────────────────────────────────────
    top = tk.Frame(body, bg=bg); top.pack(fill="x")
    if on_back:
        btn(top, t["back"], lambda: None if state["busy"] else on_back()).pack(side="left")
    tk.Label(top, text=t["title"], bg=bg, fg=fg_head, font=("TkDefaultFont", 14, "bold")).pack(side="left", padx=12)
    tk.Label(body, text=t["intro"], bg=bg, fg=fg, anchor="w", justify="left", wraplength=760).pack(fill="x", pady=(4, 6))

    # ── 1. cible ───────────────────────────────────────────────────────────
    lbl(body, t["target"], True).pack(fill="x")
    tv = tk.StringVar(value="pi" if (hasattr(gui, "_target_is_pi") and gui._target_is_pi()) else "sd")
    r1 = tk.Frame(body, bg=bg); r1.pack(fill="x")
    for val, key in (("sd", "t_sd"), ("pi", "t_pi")):
        tk.Radiobutton(r1, text=t[key], variable=tv, value=val, bg=bg, fg=fg, selectcolor=sel_rb, activebackground=act_rb, command=lambda: _show_target()).pack(side="left", padx=(0, 10))
    sd_row = tk.Frame(body, bg=bg)
    pi_row = tk.Frame(body, bg=bg)
    holder = tk.Frame(body, bg=bg); holder.pack(fill="x")
    drives = []
    try:
        for letter, _l, _s in tool._list_removable_drives(any_target=True):
            drives.append(letter + "\\")
    except Exception:   # noqa: BLE001
        pass
    sd_var = tk.StringVar(value=str(prefs.get("cachesync_sd") or (drives[0] if drives else "")))
    lbl(sd_row, t["drive"]).pack(side="left")
    ttk.Combobox(sd_row, textvariable=sd_var, values=drives, width=34).pack(side="left", padx=6)
    btn(sd_row, t["browse"], lambda: _browse(sd_var)).pack(side="left")
    pi_host, pi_user, pi_pw = tk.StringVar(value=str(prefs.get("pi_host") or "rbpidmd.local")), tk.StringVar(value=str(prefs.get("pi_user") or "pi")), tk.StringVar()
    lbl(pi_row, t["pi_host"]).pack(side="left"); tk.Entry(pi_row, textvariable=pi_host, width=18).pack(side="left", padx=(4, 8))
    lbl(pi_row, t["pi_user"]).pack(side="left"); tk.Entry(pi_row, textvariable=pi_user, width=8).pack(side="left", padx=(4, 8))
    lbl(pi_row, t["pi_pw"]).pack(side="left"); tk.Entry(pi_row, textvariable=pi_pw, width=14, show="*").pack(side="left", padx=4)

    def _show_target():
        sd_row.pack_forget(); pi_row.pack_forget()
        (sd_row if tv.get() == "sd" else pi_row).pack(fill="x", pady=(2, 2), before=holder)

    def _browse(var):
        p = filedialog.askdirectory(parent=gui.root, initialdir=var.get() or None)
        if p:
            var.set(p)
    b_read = btn(body, t["read"], lambda: _read_clicked())
    b_read.pack(anchor="w", pady=(2, 6))

    # ── 2. sources ─────────────────────────────────────────────────────────
    lbl(body, t["sources"], True).pack(fill="x")
    tk.Label(body, text=t["src_help"], bg=bg, fg=fg, anchor="w", justify="left", wraplength=760, font=("TkDefaultFont", 9)).pack(fill="x")
    src_box = tk.Frame(body, bg=bg); src_box.pack(fill="x")
    profile_keys = list(tool.RECALBOX_PROFILES.keys())
    profile_lbl = {k: f"{k} — {tool.RECALBOX_PROFILES[k]['description']}" for k in profile_keys}

    def _initial_sources():
        try:
            import json
            saved = json.loads(prefs.get("update_sources") or "[]")
            out = [(str(p), str(v)) for p, v in saved if v in profile_keys][:MAX_SOURCES]
            if out:
                return out
        except Exception:   # noqa: BLE001
            pass
        return [(str(prefs.get("custom_roms_dir") or ""), str(prefs.get("recalbox_profile") or "11.x-10.x"))]

    def _render_sources():
        for w in src_box.winfo_children():
            w.destroy()
        for i, row in enumerate(state["rows"]):
            f = tk.Frame(src_box, bg=bg); f.pack(fill="x", pady=1)
            lbl(f, t["src_n"].format(n=i + 1) + " :", width=10).pack(side="left")
            tk.Entry(f, textvariable=row["path"], width=38).pack(side="left", padx=4)
            btn(f, t["browse"], lambda r=row: _browse(r["path"])).pack(side="left", padx=(0, 6))
            cb = ttk.Combobox(f, state="readonly", width=30, values=[profile_lbl[k] for k in profile_keys])
            cb.set(profile_lbl.get(row["prof"].get(), profile_lbl[profile_keys[0]]))
            cb.bind("<<ComboboxSelected>>", lambda e, r=row, cb=cb: r["prof"].set(profile_keys[cb.current()]))
            cb.pack(side="left", padx=(0, 6))
            if i > 0:
                btn(f, t["up"], lambda k=i: _move(k)).pack(side="left", padx=(0, 3))
            if len(state["rows"]) > 1:
                btn(f, t["rm"], lambda k=i: _remove(k)).pack(side="left")
    for p, v in _initial_sources():
        state["rows"].append({"path": tk.StringVar(value=p), "prof": tk.StringVar(value=v)})

    def _move(i):
        r = state["rows"]; r[i - 1], r[i] = r[i], r[i - 1]; _render_sources()

    def _remove(i):
        state["rows"].pop(i); _render_sources()

    def _add_source():
        if len(state["rows"]) < MAX_SOURCES:
            state["rows"].append({"path": tk.StringVar(value=""), "prof": tk.StringVar(value=profile_keys[0])})
            _render_sources()
    _render_sources()
    rr = tk.Frame(body, bg=bg); rr.pack(fill="x", pady=(2, 6))
    btn(rr, t["add_src"], _add_source).pack(side="left", padx=(0, 6))
    btn(rr, t["list"], lambda: _list_consoles()).pack(side="left")

    # ── 3. consoles (colonne de gauche) et 4. politique (colonne de droite, au meme niveau) : tout tient sur une page ──
    two = tk.Frame(body, bg=bg); two.pack(fill="x")
    colL = tk.Frame(two, bg=bg); colL.pack(side="left", anchor="n")
    colR = tk.Frame(two, bg=bg); colR.pack(side="left", anchor="n", fill="x", expand=True, padx=(16, 0))
    lbl(colL, t["consoles"], True).pack(fill="x")
    tk.Label(colL, text=t["cons_help"], bg=bg, fg=fg, anchor="w", justify="left", wraplength=330, font=("TkDefaultFont", 9)).pack(fill="x")
    lf = tk.Frame(colL, bg=bg); lf.pack(fill="x")
    lb = tk.Listbox(lf, selectmode="extended", height=7, width=34, exportselection=False, bg=bg_list, fg=fg_list, selectbackground="#1565C0", selectforeground="#FFFFFF")
    sb = tk.Scrollbar(lf, command=lb.yview); lb.config(yscrollcommand=sb.set)
    lb.pack(side="left"); sb.pack(side="left", fill="y")
    btn(colL, t["detect"], lambda: _detect_new()).pack(anchor="w", pady=(3, 6))

    lbl(colR, t["policy"], True).pack(fill="x")
    pol = tk.StringVar(value="missing")
    for val, key in (("missing", "p_missing"), ("replace", "p_replace")):
        tk.Radiobutton(colR, text=t[key], variable=pol, value=val, bg=bg, fg=fg, selectcolor=sel_rb, activebackground=act_rb, anchor="w", justify="left", wraplength=360, command=lambda: _pol_changed()).pack(fill="x")
    simul = tk.BooleanVar(value=False)
    tk.Checkbutton(colR, text=t["simul"], variable=simul, bg=bg, fg=fg, selectcolor=sel_rb, activebackground=act_rb, anchor="w", justify="left", wraplength=360).pack(fill="x", pady=(4, 0))
    warn = tk.Label(colR, text=t["p_warn"], bg=bg, fg="#B00020", anchor="w", justify="left", wraplength=360, font=("TkDefaultFont", 9, "bold"))

    def _pol_changed():
        (warn.pack(fill="x", pady=(4, 0)) if pol.get() == "replace" else warn.pack_forget())

    # ── action ─────────────────────────────────────────────────────────────
    status = tk.Label(body, text=t["idle"].format(read=t["read"]), bg=bg, fg=fg, anchor="w", justify="left", wraplength=760)
    status.pack(fill="x", pady=(4, 2))
    bar = ttk.Progressbar(body, mode="determinate", maximum=100); bar.pack(fill="x")
    btns = tk.Frame(body, bg=bg); btns.pack(fill="x", pady=4)
    b_run = btn(btns, t["run"], lambda: _run_clicked(), True); b_run.pack(side="left", padx=(0, 6))
    b_stop = btn(btns, t["stop"], lambda: tool.PAUSE.request_stop()); b_stop.pack(side="left"); b_stop.config(state="disabled")
    out = tk.Text(body, height=7, wrap="word", bg=bg_box, fg=fg_box, state="disabled"); out.pack(fill="both", expand=True)

    def _log(msg):
        def _do():
            out.config(state="normal"); out.insert("end", str(msg) + "\n"); out.see("end"); out.config(state="disabled")
        _post(_do)
        try:
            print(f"[Mise a jour] {msg}")
        except Exception:   # noqa: BLE001
            pass

    def _set(text):
        _post(lambda: status.config(text=text))

    def _prog(done, total):
        _post(lambda: bar.config(value=int(done * 100 / max(1, total))))

    def _busy(on):
        state["busy"] = on
        def _do():
            for b in (b_read, b_run):
                b.config(state="disabled" if on else "normal")
            b_stop.config(state="normal" if on else "disabled")
        _post(_do)

    def _ask(kind, **kw):
        ev, res = threading.Event(), {"v": False}
        def _do():
            res["v"] = messagebox.askyesno(t["title"], t[kind].format(**kw), parent=gui.root)
            ev.set()
        _post(_do)
        ev.wait()
        return res["v"]

    # ── cible (thread) ─────────────────────────────────────────────────────
    def _close_pi():
        if state["pi_client"] is not None:
            try:
                if state["target"] is not None and hasattr(state["target"], "close"):
                    state["target"].close()
                state["pi_client"].close()
            except Exception:   # noqa: BLE001
                pass
            state["pi_client"] = None

    def _make_target():
        _close_pi()
        if tv.get() == "sd":
            p = (sd_var.get() or "").strip()
            if not p:
                raise RuntimeError(t["no_target"])
            tg = cs.LocalTarget(p)
            if not tg.exists():
                raise RuntimeError(t["no_systems_dir"].format(p=p))
            prefs.set("cachesync_sd", p)
            return tg
        import RecalBoxDMD_pi as pi
        _set(t["connecting"])
        try:
            cl, _addr = pi.find_pi(pi_host.get().strip(), pi_user.get().strip(), pi_pw.get(), _log)
        except PermissionError:
            raise RuntimeError(t["pw_refused"])
        except RuntimeError as e:
            raise RuntimeError(t["pi_fail"].format(e=e))
        prefs.set("pi_host", pi_host.get().strip()); prefs.set("pi_user", pi_user.get().strip())
        state["pi_client"] = cl
        tg = cs.PiTarget(cl, "/opt/recalboxdmd/sd", pi)
        if not tg.exists():
            raise RuntimeError(t["no_systems_dir"].format(p=tg.root))
        return tg

    def _read_clicked():
        if state["busy"]:
            return
        threading.Thread(target=_read_worker, daemon=True).start()

    def _read_worker():
        try:
            _busy(True); _set(t["reading"])
            tg = _make_target()
            state["target"] = tg
            state["have"] = list(tg.systems())
            _set(t["read_ok"].format(label=tg.label(), nd=len(state["have"])))
            _post(_refresh_list)
        except Exception as e:   # noqa: BLE001
            state["target"] = None
            _set(t["failed"].format(e=e))
        finally:
            _busy(False)

    # ── sources / consoles ─────────────────────────────────────────────────
    def _sources():
        out_ = []
        for r in state["rows"]:
            p = r["path"].get().strip()
            if p and Path(p).is_dir():
                out_.append((Path(p), r["prof"].get()))
        return out_

    def _save_sources():
        try:
            import json
            prefs.set("update_sources", json.dumps([[r["path"].get().strip(), r["prof"].get()] for r in state["rows"] if r["path"].get().strip()]))
        except Exception:   # noqa: BLE001
            pass

    def _list_consoles():
        srcs = _sources()
        if not srcs:
            messagebox.showinfo(t["title"], t["no_src"], parent=gui.root)
            return
        _save_sources()
        state["detected"] = up.detect_systems(srcs)
        state["srcs"] = srcs
        _set(t["listed"].format(n=len(state["detected"]), k=len(srcs)))
        _refresh_list()

    def _refresh_list():
        det = state.get("detected")
        lb.delete(0, "end")
        state["idx"] = []
        if not det:
            return
        plan = up.plan_update(state["have"] or [], det)
        for n, kind in plan.items():
            srcs = ",".join(str(i + 1) for i in det[n])
            lb.insert("end", f"{n}   [{t['cons_new'] if kind == 'new' else t['cons_present']}]   {t['from_src'].format(s=srcs)}")
            if kind == "present":
                lb.itemconfig("end", foreground="#8A8A8A")
            state["idx"].append(n)

    def _detect_new():
        if state.get("have") is None:
            messagebox.showinfo(t["title"], t["need_read"].format(read=t["read"]), parent=gui.root)
            return
        if not state.get("detected"):
            _list_consoles()
        plan = up.plan_update(state["have"] or [], state.get("detected") or {})
        lb.selection_clear(0, "end")
        n = 0
        for i, name in enumerate(state["idx"]):
            if plan.get(name) == "new":
                lb.selection_set(i)
                n += 1
        _set(t["detect_n"].format(n=n))

    # ── lancer ─────────────────────────────────────────────────────────────
    def _run_clicked():
        if state["busy"]:
            return
        names = [state["idx"][i] for i in lb.curselection()]
        if not names:
            messagebox.showinfo(t["title"], t["pick"], parent=gui.root)
            return
        srcs = _sources()
        if not srcs:
            messagebox.showinfo(t["title"], t["no_src"], parent=gui.root)
            return
        _save_sources()
        threading.Thread(target=_run_worker, args=(names, srcs, pol.get(), simul.get()), daemon=True).start()

    def _run_worker(names, srcs, policy, sim):
        try:
            _busy(True)
            _post(lambda: (out.config(state="normal"), out.delete("1.0", "end"), out.config(state="disabled")))
            tg = _make_target()
            state["target"] = tg
            pol_txt = t["pol_missing"] if policy == "missing" else t["pol_replace"]
            if not sim and not _ask("confirm", n=len(names), names=csg._names(names), pol=pol_txt, label=tg.label()):
                _set(t["cancelled"]); return
            tool.PAUSE.start()
            lang_img = str(prefs.get("systems_image_lang") or "en")
            if sim:
                r = up.run_update(tg, srcs, names, policy, dry_run=True, log=_log)
                for n in r["new"]:
                    _log(t["sim_new"].format(n=n))
                for n in r["present"]:
                    _log(t["sim_present"].format(n=n, pol=pol_txt))
                for n in r["unknown"]:
                    _log(t["unknown"].format(x=n))
                _set(t["sim_end"]); return
            _set(t["step_extract"].format(n=len(names)))
            r = up.run_update(tg, srcs, names, policy, log=_log, progress=_prog, cancelled=tool.PAUSE.should_stop, lang=lang_img)
            if r["cancelled"]:
                _set(t["cancelled"]); return
            if tg.kind == "pi":
                try:
                    _set(t["step_restart"])
                    tg.pi.run_remote(tg.c, "systemctl restart recalboxdmd", _log, sudo_pw=pi_pw.get(), timeout=60)
                except Exception as e:   # noqa: BLE001
                    _log(f"{type(e).__name__}: {e}")
            state["have"] = list(tg.systems())
            _set(t["done"].format(added=len(r["added"]), updated=len(r["updated"]), skipped=len(r["skipped"]), copied=r["copied"]))
            plan = cs.reconcile_plan(tg, True)
            for ln in csg.report_lines(plan, lang, tg.label()):
                _log(ln)
            _post(_refresh_list)
        except Exception as e:   # noqa: BLE001
            _set(t["failed"].format(e=e)); _log(t["failed"].format(e=e))
        finally:
            _post(lambda: bar.config(value=0))
            _busy(False)

    _show_target()
