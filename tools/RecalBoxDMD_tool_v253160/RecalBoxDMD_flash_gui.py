# -*- coding: utf-8 -*-
# RecalBoxDMD_flash_gui.py -- 1re etape de l'installation d'un DMD ESP32 : flash par USB, puis coupure nette USB -> carte microSD.
#
# v1 - 2026-12-25 - safe-modify - Creation. Deux ecrans dans un meme tk.Toplevel (affiche dans la carte du panneau guide par run_inline) : (1) flash du firmware,
#   avec « Passer » ; (2) ecran BLOQUANT « le cable USB ne sert plus : mettez la carte microSD dans ce PC » (un utilisateur pensait que le toolkit remplissait
#   le DMD par le cable). Le « Continuer » ne s'active que carte detectee (et DMD debranche s'il vient d'etre flashe). Scope: toolkit
from __future__ import annotations

import threading
import tkinter as tk
import webbrowser
from tkinter import ttk

import RecalBoxDMD_flash as F

T = {
    "fr": {
        "title": "Installer le firmware du DMD", "intro": "Branchez le DMD à ce PC avec un câble USB de données (pas un câble de charge seule).",
        "power": "Si l'écran du DMD fige pendant l'installation, débranchez l'alimentation des dalles : le port USB du PC suffit à la carte.",
        "port": "Port USB", "refresh": "Rafraîchir", "no_port": "Aucun DMD détecté. Vérifiez le câble (données), essayez une autre prise. Sinon installez le pilote CH340 ou CP210x, puis « Rafraîchir ».",
        "reading": "Lecture de la version installée…", "installed": "Version installée : {cur}. Version publiée : {new}.", "uptodate": "Ce DMD est déjà à jour (v{new}) : vous pouvez passer.",
        "unknown": "Version publiée : {new}.", "flash": "Installer le firmware  ▶", "skip": "Passer (déjà installé)",
        "dl_tool": "Téléchargement de l'outil de flash (une seule fois, {mb} Mo)… {p} %", "dl_fw": "Téléchargement du firmware… {p} %", "writing": "Écriture sur le DMD… {p} %  — ne débranchez pas",
        "checking": "Vérification du démarrage…", "web": "Ouvrir le Web Installer (navigateur) à la place",
        "e_port_busy": "Le port est occupé par un autre logiciel (moniteur série, Arduino IDE, onglet Diagnostic). Fermez-le, puis réessayez.",
        "e_connect": "Le DMD ne répond pas. Maintenez le bouton BOOT de la carte pendant le prochain essai, ou changez de câble.",
        "e_wrong_chip": "Cette carte n'est pas un ESP32 compatible.", "e_download": "Téléchargement impossible. Vérifiez la connexion internet.",
        "e_offline": "La version publiée est illisible (pas d'internet ?).", "e_checksum": "Le fichier téléchargé est incorrect. Réessayez.", "e_failed": "L'écriture a échoué. Réessayez, avec un autre câble si possible.",
        "swap_title": "Passez à la carte microSD", "done_flash": "✔ Firmware installé (v{new}).", "done_unverified": "✔ Firmware écrit. Le démarrage n'a pas pu être relu : ce n'est pas forcément une erreur.",
        "usb_over": "Le câble USB ne sert plus. Les images, les réglages et les GIF passent par la carte microSD.",
        "s1": "Débranchez le DMD", "s2": "Retirez sa carte microSD", "s3": "Mettez-la dans ce PC", "nocard_screen": "« NO CARD » sur le DMD est normal tant que la carte n'y est pas.",
        "wait_card": "En attente de la carte microSD…", "wait_unplug": "Carte détectée. Débranchez maintenant le DMD du PC.", "card_ok": "Carte détectée : {d}",
        "cont": "Continuer  ▶", "noreader": "Je n'ai pas de lecteur de carte", "noreader_txt": "Il en faut un : un adaptateur USB pour carte microSD coûte quelques euros. Le DMD ne peut pas être rempli par son câble USB.",
        "cancel": "Annuler", "pc": "CE PC", "close": "Fermer", "kept": "La carte microSD et vos réglages sont conservés. Débranchez le câble USB et rebranchez l'alimentation du DMD.",
    },
    "en": {
        "title": "Install the DMD firmware", "intro": "Connect the DMD to this PC with a USB data cable (not a charge-only cable).",
        "power": "If the DMD screen freezes during the installation, unplug the panel power supply: the PC's USB port is enough for the board.",
        "port": "USB port", "refresh": "Refresh", "no_port": "No DMD detected. Check the cable (data), try another socket. Otherwise install the CH340 or CP210x driver, then “Refresh”.",
        "reading": "Reading the installed version…", "installed": "Installed version: {cur}. Published version: {new}.", "uptodate": "This DMD is already up to date (v{new}): you can skip.",
        "unknown": "Published version: {new}.", "flash": "Install the firmware  ▶", "skip": "Skip (already installed)",
        "dl_tool": "Downloading the flashing tool (only once, {mb} MB)… {p} %", "dl_fw": "Downloading the firmware… {p} %", "writing": "Writing to the DMD… {p} %  — do not unplug",
        "checking": "Checking the start-up…", "web": "Open the Web Installer (browser) instead",
        "e_port_busy": "The port is used by another program (serial monitor, Arduino IDE, Diagnostics tab). Close it, then try again.",
        "e_connect": "The DMD does not answer. Hold the board's BOOT button during the next try, or change the cable.",
        "e_wrong_chip": "This board is not a compatible ESP32.", "e_download": "Download failed. Check the internet connection.",
        "e_offline": "The published version cannot be read (no internet?).", "e_checksum": "The downloaded file is wrong. Try again.", "e_failed": "Writing failed. Try again, with another cable if possible.",
        "swap_title": "Now the microSD card", "done_flash": "✔ Firmware installed (v{new}).", "done_unverified": "✔ Firmware written. The start-up could not be read back: not necessarily an error.",
        "usb_over": "The USB cable is no longer used. Images, settings and GIFs go through the microSD card.",
        "s1": "Unplug the DMD", "s2": "Remove its microSD card", "s3": "Insert it into this PC", "nocard_screen": "“NO CARD” on the DMD is normal while the card is not in it.",
        "wait_card": "Waiting for the microSD card…", "wait_unplug": "Card detected. Now unplug the DMD from the PC.", "card_ok": "Card detected: {d}",
        "cont": "Continue  ▶", "noreader": "I have no card reader", "noreader_txt": "You need one: a USB microSD adapter costs a few euros. The DMD cannot be filled through its USB cable.",
        "cancel": "Cancel", "pc": "THIS PC", "close": "Close", "kept": "The microSD card and your settings are kept. Unplug the USB cable and plug the DMD's power back in.",
    },
    "es": {
        "title": "Instalar el firmware del DMD", "intro": "Conecte el DMD a este PC con un cable USB de datos (no un cable solo de carga).",
        "power": "Si la pantalla del DMD se congela durante la instalación, desconecte la alimentación de los paneles: el puerto USB del PC basta para la placa.",
        "port": "Puerto USB", "refresh": "Actualizar", "no_port": "No se detecta ningún DMD. Compruebe el cable (datos), pruebe otra toma. Si no, instale el controlador CH340 o CP210x y pulse «Actualizar».",
        "reading": "Leyendo la versión instalada…", "installed": "Versión instalada: {cur}. Versión publicada: {new}.", "uptodate": "Este DMD ya está al día (v{new}): puede omitir este paso.",
        "unknown": "Versión publicada: {new}.", "flash": "Instalar el firmware  ▶", "skip": "Omitir (ya instalado)",
        "dl_tool": "Descargando la herramienta de grabación (una sola vez, {mb} MB)… {p} %", "dl_fw": "Descargando el firmware… {p} %", "writing": "Grabando en el DMD… {p} %  — no desconecte",
        "checking": "Comprobando el arranque…", "web": "Abrir el Web Installer (navegador) en su lugar",
        "e_port_busy": "El puerto lo usa otro programa (monitor serie, Arduino IDE, pestaña Diagnóstico). Ciérrelo y vuelva a intentarlo.",
        "e_connect": "El DMD no responde. Mantenga pulsado el botón BOOT de la placa en el próximo intento, o cambie de cable.",
        "e_wrong_chip": "Esta placa no es un ESP32 compatible.", "e_download": "Descarga imposible. Compruebe la conexión a internet.",
        "e_offline": "No se puede leer la versión publicada (¿sin internet?).", "e_checksum": "El archivo descargado es incorrecto. Vuelva a intentarlo.", "e_failed": "La grabación ha fallado. Vuelva a intentarlo, con otro cable si es posible.",
        "swap_title": "Ahora la tarjeta microSD", "done_flash": "✔ Firmware instalado (v{new}).", "done_unverified": "✔ Firmware grabado. No se ha podido releer el arranque: no es necesariamente un error.",
        "usb_over": "El cable USB ya no sirve. Las imágenes, los ajustes y los GIF pasan por la tarjeta microSD.",
        "s1": "Desconecte el DMD", "s2": "Saque su tarjeta microSD", "s3": "Métala en este PC", "nocard_screen": "«NO CARD» en el DMD es normal mientras no tenga la tarjeta.",
        "wait_card": "Esperando la tarjeta microSD…", "wait_unplug": "Tarjeta detectada. Desconecte ahora el DMD del PC.", "card_ok": "Tarjeta detectada: {d}",
        "cont": "Continuar  ▶", "noreader": "No tengo lector de tarjetas", "noreader_txt": "Hace falta uno: un adaptador USB para microSD cuesta unos pocos euros. El DMD no se puede llenar por su cable USB.",
        "cancel": "Cancelar", "pc": "ESTE PC", "close": "Cerrar", "kept": "La tarjeta microSD y sus ajustes se conservan. Desconecte el cable USB y vuelva a conectar la alimentación del DMD.",
    },
}


def open_dialog(gui, swap=True, channel=None):
    """Ouvre l'etape ; renvoie « flashed », « skipped » (puis carte dans le PC dans les deux cas) ou None (annule).
    swap=False : reinstallation seule (la carte reste dans le DMD, pas de « Passer » ni d'ecran carte) ; channel : canal du DMD vise (defaut : canal du toolkit)."""
    lang = gui.lang_var.get()
    t = T.get(lang, T["fr"])
    tkmod = gui.tkmod
    col = gui._theme_colors() or {}
    bg, fg = col.get("bg_main", "#F3F3F3"), col.get("fg_text", "#000000")
    action, normal = col.get("bg_button_action", "#FFD400"), col.get("bg_button_normal", "#FFFFFF")

    dlg = tk.Toplevel(gui.root)
    dlg.title(t["title"])
    dlg.configure(bg=bg)
    dlg.transient(gui.root)
    body = tk.Frame(dlg, bg=bg, padx=4, pady=4)
    body.pack(fill="both", expand=True)
    inline = getattr(dlg, "footer", None) is not None      # dans le panneau guide, le lien « Annuler l'installation » existe deja
    foot = getattr(dlg, "footer", None)
    foot = tk.Frame(foot if foot is not None else dlg, bg=bg)
    foot.pack(fill="x", pady=(4, 0))

    result = {"value": None}
    st = {"closed": False, "busy": False, "msg": None, "flashed": False, "port": "", "published": 0, "installed": None, "done": None, "poll": False, "card": "", "plugged": False}

    def _destroyed(e):
        if e.widget is dlg:
            st["closed"] = True
    dlg.bind("<Destroy>", _destroyed)

    def label(parent, text, size=10, bold=False, color=None, **kw):
        w = tk.Label(parent, text=text, bg=bg, fg=color or fg, font=("TkDefaultFont", size, "bold" if bold else "normal"), anchor="w", justify="left", wraplength=560)
        w.pack(fill="x", anchor="w", **kw)
        return w

    def button(parent, text, cmd, primary=False):
        b = tk.Button(parent, text=text, command=cmd, bg=action if primary else normal, fg="#000000" if primary else fg, bd=2, relief="solid", padx=12, pady=6,
                      font=("TkDefaultFont", 10, "bold"), cursor="hand2")
        if primary:
            b.configure(bg="#00D084", fg="#000000", activebackground="#33E0A3")
            b._fixed_theme_colors = ("#00D084", "#000000")      # le theme ne le recolore pas (bouton principal)
        b.pack(side="left", padx=(0, 6))
        return b

    def clear():
        for parent in (body, foot):
            for w in parent.winfo_children():
                w.destroy()

    # ------------------------------------------------------------------------------------------- ecran 1 : flash
    def screen_flash():
        clear()
        label(body, t["intro"])
        label(body, t["power"], 9, pady=(2, 8))
        row = tk.Frame(body, bg=bg)
        row.pack(fill="x")
        tk.Label(row, text=t["port"], bg=bg, fg=fg).pack(side="left", padx=(0, 6))
        combo = ttk.Combobox(row, state="readonly", width=48)
        combo.pack(side="left", padx=(0, 6))
        ver = label(body, "", 10, True, pady=(8, 2))
        bar = ttk.Progressbar(body, maximum=100)
        status = label(body, "", 9, pady=(2, 0))
        err = label(body, "", 10, False, "#D32F2F", pady=(4, 0))
        ports: list = []

        def read_version():
            port = st["port"]
            if not port or st["busy"]:
                return
            st["busy"], st["installed"] = True, None
            ver.configure(text=t["reading"])
            flash_btn.configure(state="disabled")

            def work():
                pub = F.version_number((tkmod.fetch_update_manifest(timeout=8, channel=channel) or {}).get("version"))
                cur = F.read_boot_version(port, timeout=8.0, cancelled=lambda: st["closed"])
                st["published"], st["installed"] = pub, cur
                st["done"] = "version"
            threading.Thread(target=work, daemon=True).start()

        def refresh(*_):
            if st["busy"]:
                return
            ports[:] = F.list_ports()
            combo.configure(values=[f"{p['device']} — {p['chip'] or p['description']}" for p in ports])
            err.configure(text="")
            if ports:
                combo.current(0)
                st["port"] = ports[0]["device"]
                flash_btn.configure(state="normal")
                read_version()
            else:
                combo.set("")
                st["port"] = ""
                ver.configure(text="")
                flash_btn.configure(state="disabled")
                err.configure(text=t["no_port"])

        def picked(_e=None):
            i = combo.current()
            if 0 <= i < len(ports):
                st["port"] = ports[i]["device"]
                read_version()

        def start_flash():
            if st["busy"] or not st["port"]:
                return
            st["busy"], port = True, st["port"]
            err.configure(text="")
            bar.pack(fill="x", pady=(6, 0), before=status)
            for w in (flash_btn, skip_btn, refresh_btn, combo):
                w.configure(state="disabled")
            cancelled = lambda: st["closed"]

            def progress(key):
                def cb(frac):
                    st["msg"] = (key, frac)
                return cb

            def work():
                try:
                    st["msg"] = ("dl_tool", 0.0)
                    exe = F.ensure_esptool(progress("dl_tool"), cancelled)
                    st["msg"] = ("dl_fw", 0.0)
                    man = tkmod.fetch_update_manifest(timeout=20, channel=channel)
                    image = F.fetch_firmware(man, tkmod.channel_cfg(channel)["manifest"], progress("dl_fw"), cancelled)
                    st["published"] = F.version_number(man.get("version"))
                    st["msg"] = ("writing", 0.0)
                    F.flash(exe, port, image, progress("writing"), print, cancelled)
                    st["msg"] = ("checking", 0.0)
                    st["installed"] = F.read_boot_version(port, cancelled=cancelled)
                    st["done"] = "flashed"
                except F.FlashError as e:
                    print(f"[FLASH] {e}")
                    st["done"] = ("error", e.code)
                except Exception as e:   # noqa: BLE001
                    print(f"[FLASH] {type(e).__name__}: {e}")
                    st["done"] = ("error", "failed")
            threading.Thread(target=work, daemon=True).start()

        def skip():
            st["flashed"] = False
            screen_swap()

        def show_error(code):
            bar.pack_forget()
            status.configure(text="")
            err.configure(text=t.get("e_" + code, t["e_failed"]))
            for w in (flash_btn, skip_btn, refresh_btn):
                w.configure(state="normal")
            combo.configure(state="readonly")
            if not web.winfo_manager():
                web.pack(anchor="w", pady=(4, 0))

        def tick():
            if st["closed"] or not status.winfo_exists():
                return
            msg, done = st["msg"], st["done"]
            if msg:
                key, frac = msg
                pct = int(frac * 100)
                status.configure(text=t[key].format(p=pct, mb=F.ESPTOOL_MB))
                bar["value"] = pct
            if done is not None:
                st["done"], st["msg"], st["busy"] = None, None, False
                if done == "version":
                    cur, pub = st["installed"], st["published"]
                    new = F.version_text(pub)
                    if cur and pub and cur >= pub:
                        ver.configure(text=t["uptodate"].format(new=F.version_text(cur)))
                    else:
                        ver.configure(text=(t["installed"] if cur else t["unknown"]).format(cur="v" + F.version_text(cur), new="v" + new))
                    flash_btn.configure(state="normal")
                elif done == "flashed":
                    st["flashed"] = True
                    screen_swap() if swap else screen_done()
                    return
                else:
                    show_error(done[1])
            dlg.after(150, tick)

        flash_btn = button(foot, t["flash"], start_flash, primary=True)
        skip_btn = button(foot, t["skip"], skip)
        if not swap:
            skip_btn.pack_forget()
        if not inline:
            button(foot, t["cancel"], dlg.destroy)
        refresh_btn = tk.Button(row, text=t["refresh"], command=refresh, bg=normal, fg=fg, bd=2, relief="solid", padx=8)
        refresh_btn.pack(side="left")
        web = tk.Label(body, text=t["web"], bg=bg, fg=fg, font=("TkDefaultFont", 9, "underline"), cursor="hand2")
        web.bind("<Button-1>", lambda e: webbrowser.open(tkmod.channel_cfg(channel)["installer"]))
        combo.bind("<<ComboboxSelected>>", picked)
        refresh()
        tick()

    def screen_done():
        clear()
        ok = st["installed"]
        label(body, t["done_flash"].format(new=F.version_text(ok)) if ok else t["done_unverified"], 11, True, "#2E7D32")
        label(body, t["kept"], 10, pady=(6, 0))
        button(foot, t["close"], dlg.destroy, primary=True)

    # ------------------------------------------------------------------------------------------- ecran 2 : bloquant, la carte microSD
    def screen_swap():
        clear()
        dlg.title(t["swap_title"])
        if st["flashed"]:
            ok = st["installed"]
            label(body, t["done_flash"].format(new=F.version_text(ok)) if ok else t["done_unverified"], 11, True, "#2E7D32")
        label(body, t["usb_over"], 12, True, pady=(4, 6))
        _draw_swap(body, t, bg, fg)
        label(body, t["nocard_screen"], 9, pady=(4, 0))
        state = label(body, t["wait_card"], 11, True, pady=(8, 2))
        help_lbl = tk.Label(body, text=t["noreader"], bg=bg, fg=fg, font=("TkDefaultFont", 9, "underline"), cursor="hand2")
        help_lbl.pack(anchor="w")
        help_txt = tk.Label(body, text=t["noreader_txt"], bg=bg, fg=fg, justify="left", wraplength=560)
        help_lbl.bind("<Button-1>", lambda e: help_txt.pack(anchor="w", pady=(2, 0)))

        def go():
            result["value"] = "flashed" if st["flashed"] else "skipped"
            dlg.destroy()

        cont = button(foot, t["cont"], go, primary=True)
        cont.configure(state="disabled")
        if not inline:
            button(foot, t["cancel"], dlg.destroy)
        port = st["port"] if st["flashed"] else ""      # si le flash a ete saute, on ne sait pas si ce port est le DMD : seule la carte est exigee

        def look():
            try:
                drives = tkmod._list_removable_drives_ex(any_target=True)
                pi_label = str(getattr(tkmod, "PI_MEDIA_LABEL", "RBPIDMD")).upper()
                drives = [d for d in drives if str(d[1]).upper() != pi_label and not str(d[2]).startswith("?")]      # « ? GB » = lecteur de cartes vide
                st["card"] = f"{drives[0][0]} [{drives[0][1]}] {drives[0][2]}" if drives else ""
                st["plugged"] = bool(port) and any(p["device"] == port for p in F.list_ports())
            except Exception as e:   # noqa: BLE001
                print(f"[FLASH] lecture des cartes impossible ({type(e).__name__}: {e})")
            st["poll"] = False

        def tick(n=0):
            if st["closed"] or not state.winfo_exists():
                return
            if n % 8 == 0 and not st["poll"]:
                st["poll"] = True
                threading.Thread(target=look, daemon=True).start()
            card, plugged = st["card"], st["plugged"]
            state.configure(text=t["wait_card"] if not card else (t["wait_unplug"] if plugged else t["card_ok"].format(d=card)))
            cont.configure(state="normal" if card and not plugged else "disabled")
            dlg.after(250, tick, n + 1)
        tick()

    dlg.protocol("WM_DELETE_WINDOW", dlg.destroy)
    screen_flash()
    dlg.update_idletasks()
    gui._center_toplevel(dlg)
    dlg.grab_set()
    gui.root.wait_window(dlg)
    return result["value"]


def _draw_swap(parent, t, bg, fg):
    """Schema : DMD (cable USB barre) -> carte microSD -> PC, avec les trois gestes."""
    cv = tk.Canvas(parent, width=540, height=104, bg=bg, highlightthickness=0)
    cv.pack(anchor="w")
    cv.create_rectangle(10, 18, 130, 58, outline=fg, width=2)
    cv.create_text(70, 38, text="DMD", fill=fg, font=("TkDefaultFont", 12, "bold"))
    cv.create_line(130, 38, 165, 38, fill=fg, width=2)
    cv.create_line(140, 28, 158, 48, fill="#D32F2F", width=4)
    cv.create_line(158, 28, 140, 48, fill="#D32F2F", width=4)
    cv.create_polygon(228, 18, 256, 18, 266, 28, 266, 58, 228, 58, outline=fg, fill="", width=2)
    cv.create_text(247, 42, text="SD", fill=fg, font=("TkDefaultFont", 10, "bold"))
    cv.create_line(278, 38, 380, 38, fill="#00A86B", width=4, arrow="last", arrowshape=(14, 16, 6))
    cv.create_rectangle(400, 14, 510, 62, outline=fg, width=2)
    cv.create_text(455, 38, text=t["pc"], fill=fg, font=("TkDefaultFont", 10, "bold"))
    for x, n, key in ((70, "1", "s1"), (247, "2", "s2"), (455, "3", "s3")):
        cv.create_text(x, 84, text=f"{n}. {t[key]}", fill=fg, font=("TkDefaultFont", 9, "bold"), width=170, justify="center")
