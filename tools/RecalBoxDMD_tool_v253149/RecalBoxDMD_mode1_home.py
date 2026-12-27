# -*- coding: utf-8 -*-
"""RecalBoxDMD_mode1_home.py -- v2 (2026-12-25) : etape « firmware par USB » et cable USB annonces pour l'ESP32 (flash dans l'installation). v1 (2026-11-29) : page d'ACCUEIL de l'onglet Installation (refonte guidee pour le neophyte).

Un cadre pose sur l'onglet (comme le panneau guide du Mode 1) qui remplace, tant que rien n'est lance : le libelle « Mode 1 », les deux pastilles de page, les boutons
Demarrer / Quitter et le cadre « Details du mode selectionne ». Trois gestes : choisir sa situation (deux cartes : Avec / Sans Recalbox), voir ce que fait l'installation
et ce qu'il faut avoir sous la main (verifie en direct, en arriere-plan), puis « Commencer l'installation ». Le texte technique reste sous « Details techniques ».

Le formulaire d'origine (dossier ROMs, systemes, version Recalbox) reste dessous : « Commencer » appelle gui._on_start_clicked, exactement comme l'ancien bouton Demarrer.
Le cadre se masque tout seul des que le formulaire passe a l'etape 1 ou 2, qu'un panneau guide est ouvert ou qu'un traitement tourne (sondage toutes les 400 ms : aucun
point d'accroche a oublier). Aucune detection ne bloque l'interface (thread), aucune n'est obligatoire : « Commencer » reste actif quoi qu'elle trouve."""
from __future__ import annotations

import threading
import tkinter as tk

try:
    from RecalBoxDMD_mode1_guide import _is_dark
except Exception:   # noqa: BLE001
    def _is_dark(color: str) -> bool:
        try:
            c = color.lstrip("#")
            return (int(c[0:2], 16) * 299 + int(c[2:4], 16) * 587 + int(c[4:6], 16) * 114) / 1000 < 110
        except Exception:   # noqa: BLE001
            return False

T = {
    "fr": {
        "s1": "ÉTAPE 1 · VOTRE SITUATION", "ask": "Comment utilisez-vous votre DMD ?",
        "rb": "Avec une Recalbox", "rb_d": "Le DMD affiche la même chose mais, connecté à votre Recalbox, il affiche aussi les logos et les infos de la Recalbox.",
        "norb": "Sans Recalbox", "norb_d": "Le DMD affiche des GIF, une horloge et des widgets, de manière autonome.",
        "plan": "CE QUE FAIT L'INSTALLATION", "total": "Durée totale : environ 10 minutes. Vous pouvez la mettre en pause ou l'arrêter à tout moment.",
        "s2": "ÉTAPE 3 · À AVOIR SOUS LA MAIN", "s2d": "ÉTAPE 2 · VOTRE APPAREIL", "dev_ask": "Sur quel appareil installez-vous ?", "esp": "DMD ESP32", "esp_d": "Une carte microSD que vous glisserez dans le DMD.", "pi": "Raspberry Pi", "pi_d": "Une carte microSD préparée pour le Pi.", "esp_need": "Carte microSD de 8 Go ou plus", "esp_need_d": "Au format FAT32 (le toolkit peut la reformater). Le guide vous la fera insérer dans ce PC au bon moment.", "pi_need": "Carte microSD de 16 Go ou plus", "pi_need_d": "Pour le système du Pi et le contenu du DMD. Le guide vous la fera insérer au bon moment ; elle sera effacée puis préparée.", "auto": "Ces vérifications se font toutes seules à l'ouverture.", "recheck": "Vérifier à nouveau", "checking": "Vérification…",
        "s3": "ÉTAPE 4", "go": "Commencer l'installation  ▶", "quit": "Quitter", "still": "Vous pouvez commencer quand même : le guide vous aidera.",
        "tech": "Détails techniques", "tech_hide": "Masquer les détails techniques",
        "upd_title": "Déjà installé ?", "upd_desc": "Ajoutez une console ou un nouveau scrape, sans rien effacer : caches complétés, pas refaits.",
        "upd_go": "Mettre à jour mon installation  ▶",
        "rb_found": "Recalbox trouvée", "rb_found_n": "Recalbox trouvées", "rb_none": "Recalbox introuvable", "rb_none_d": "Allumez-la sur le même réseau que ce PC, ou saisissez son adresse au moment de commencer.",
        "pi_found": "Raspberry Pi trouvé sur le réseau", "pi_card": "Carte du Raspberry Pi détectée", "pi_none": "Aucun Raspberry Pi ni carte détectés",
        "pi_none_d": "Insérez une carte de 16 Go ou plus : elle sera effacée et préparée pour vous.",
        "sd_found": "Carte microSD du DMD détectée", "sd_none": "Carte microSD du DMD non détectée", "sd_none_d": "Insérez-la dans ce PC : elle est lue et complétée, jamais effacée.",
        "wait": "Recherche en cours…",
        "flash_step": ("J'installe le firmware du DMD", "par le câble USB, puis la carte microSD dans ce PC", "≈ 2 min"), "usb_need": "Câble USB de données", "usb_need_d": "Sert uniquement au firmware. Le contenu passe par la carte microSD.",
        "rb_steps": [("Je lis votre Recalbox", "la liste de vos jeux et de leurs logos", "≈ 3 min"), ("Je prépare les images du DMD", "converties à la taille de l'écran", "≈ 4 min"),
                     ("J'installe les réglages et les extras", "scripts Recalbox, thèmes, animations, GIF", "≈ 2 min")],
        "norb_steps": [("Je règle le DMD", "langue, Wi-Fi, premier démarrage", "≈ 1 min"), ("J'ajoute les extras", "animations de démarrage, citations, pack de GIF", "≈ 2 min")],
        "last_pi": ("J'écris la carte du Raspberry Pi", "système + contenu, tout est automatique", "≈ 1 à 3 min"),
        "last_esp": ("Je prépare la carte microSD du DMD", "vous la copierez ensuite en un clic", "≈ 1 à 3 min"),
        "tech_rb": "Images extraites des gamelist.xml, conversion raw565 128×32, cache, images par défaut, scripts, thèmes, animations, GIF, playlist.",
        "tech_norb": "Langue et premier démarrage, animations de démarrage, thèmes de citations, pack de GIF et GIF perso, playlist par défaut.",
    },
    "en": {
        "s1": "STEP 1 · YOUR SETUP", "ask": "How do you use your DMD?",
        "rb": "With a Recalbox", "rb_d": "The DMD shows the same things but, connected to your Recalbox, it also shows the Recalbox logos and info.",
        "norb": "Without Recalbox", "norb_d": "The DMD shows GIFs, a clock and widgets, on its own.",
        "plan": "WHAT THE INSTALLATION DOES", "total": "Total time: about 10 minutes. You can pause or stop it at any moment.",
        "s2": "STEP 3 · WHAT YOU NEED", "s2d": "STEP 2 · YOUR DEVICE", "dev_ask": "Which device are you installing for?", "esp": "ESP32 DMD", "esp_d": "A microSD card you will slide into the DMD.", "pi": "Raspberry Pi", "pi_d": "A microSD card prepared for the Pi.", "esp_need": "A microSD card of 8 GB or more", "esp_need_d": "FAT32 format (the toolkit can reformat it). The guide will have you insert it in this PC at the right time.", "pi_need": "A microSD card of 16 GB or more", "pi_need_d": "For the Pi system and the DMD content. The guide will have you insert it at the right time; it will be erased, then prepared.", "auto": "These checks run by themselves when this page opens.", "recheck": "Check again", "checking": "Checking…",
        "s3": "STEP 4", "go": "Start the installation  ▶", "quit": "Quit", "still": "You can start anyway: the guide will help.",
        "tech": "Technical details", "tech_hide": "Hide technical details",
        "upd_title": "Already installed?", "upd_desc": "Add a system or a new scrape, erasing nothing: caches completed, not rebuilt.",
        "upd_go": "Update my installation  ▶",
        "rb_found": "Recalbox found", "rb_found_n": "Recalbox found (several)", "rb_none": "Recalbox not found", "rb_none_d": "Turn it on, on the same network as this PC, or type its address when you start.",
        "pi_found": "Raspberry Pi found on the network", "pi_card": "Raspberry Pi card detected", "pi_none": "No Raspberry Pi or card detected",
        "pi_none_d": "Insert a 16 GB or larger card: it will be erased and prepared for you.",
        "sd_found": "DMD microSD card detected", "sd_none": "DMD microSD card not detected", "sd_none_d": "Insert it in this PC: it is read and completed, never erased.",
        "wait": "Searching…",
        "flash_step": ("I install the DMD firmware", "over the USB cable, then the microSD card in this PC", "≈ 2 min"), "usb_need": "USB data cable", "usb_need_d": "For the firmware only. The content goes through the microSD card.",
        "rb_steps": [("I read your Recalbox", "the list of your games and their logos", "≈ 3 min"), ("I prepare the DMD images", "converted to the screen size", "≈ 4 min"),
                     ("I install the settings and extras", "Recalbox scripts, themes, animations, GIFs", "≈ 2 min")],
        "norb_steps": [("I set up the DMD", "language, Wi-Fi, first start", "≈ 1 min"), ("I add the extras", "boot animations, quotes, GIF pack", "≈ 2 min")],
        "last_pi": ("I write the Raspberry Pi card", "system + content, all automatic", "≈ 1 to 3 min"),
        "last_esp": ("I prepare the DMD microSD card", "you then copy it in one click", "≈ 1 to 3 min"),
        "tech_rb": "Image extraction from gamelist.xml, raw565 128×32 conversion, games cache, default images, Recalbox scripts, themes, boot animations, GIF pack, playlist.",
        "tech_norb": "Language and first start, boot animations, quote themes, GIF pack and own GIFs, default playlist.",
    },
    "es": {
        "s1": "PASO 1 · SU SITUACIÓN", "ask": "¿Cómo usa su DMD?",
        "rb": "Con una Recalbox", "rb_d": "El DMD muestra lo mismo pero, conectado a su Recalbox, muestra también los logos y la información de la Recalbox.",
        "norb": "Sin Recalbox", "norb_d": "El DMD muestra GIF, un reloj y widgets, de forma autónoma.",
        "plan": "LO QUE HACE LA INSTALACIÓN", "total": "Duración total: unos 10 minutos. Puede pausarla o detenerla en cualquier momento.",
        "s2": "PASO 3 · LO QUE NECESITA", "s2d": "PASO 2 · SU DISPOSITIVO", "dev_ask": "¿En qué dispositivo instala?", "esp": "DMD ESP32", "esp_d": "Una tarjeta microSD que pondrá en el DMD.", "pi": "Raspberry Pi", "pi_d": "Una tarjeta microSD preparada para la Pi.", "esp_need": "Tarjeta microSD de 8 GB o más", "esp_need_d": "Formato FAT32 (el toolkit puede reformatearla). La guía le hará insertarla en este PC en el momento oportuno.", "pi_need": "Tarjeta microSD de 16 GB o más", "pi_need_d": "Para el sistema de la Pi y el contenido del DMD. La guía le hará insertarla en el momento oportuno; se borrará y se preparará.", "auto": "Estas comprobaciones se hacen solas al abrir la página.", "recheck": "Comprobar de nuevo", "checking": "Comprobando…",
        "s3": "PASO 4", "go": "Empezar la instalación  ▶", "quit": "Salir", "still": "Puede empezar igualmente: la guía le ayudará.",
        "tech": "Detalles técnicos", "tech_hide": "Ocultar los detalles técnicos",
        "upd_title": "¿Ya instalado?", "upd_desc": "Añada una consola o un scrape nuevo, sin borrar nada: cachés completadas, no rehechas.",
        "upd_go": "Actualizar mi instalación  ▶",
        "rb_found": "Recalbox encontrada", "rb_found_n": "Recalbox encontradas", "rb_none": "Recalbox no encontrada", "rb_none_d": "Enciéndala en la misma red que este PC, o escriba su dirección al empezar.",
        "pi_found": "Raspberry Pi encontrada en la red", "pi_card": "Tarjeta de la Raspberry Pi detectada", "pi_none": "Ninguna Raspberry Pi ni tarjeta detectadas",
        "pi_none_d": "Inserte una tarjeta de 16 GB o más: se borrará y se preparará por usted.",
        "sd_found": "Tarjeta microSD del DMD detectada", "sd_none": "Tarjeta microSD del DMD no detectada", "sd_none_d": "Insértela en este PC: se lee y se completa, nunca se borra.",
        "wait": "Buscando…",
        "flash_step": ("Instalo el firmware del DMD", "por el cable USB, después la tarjeta microSD en este PC", "≈ 2 min"), "usb_need": "Cable USB de datos", "usb_need_d": "Solo para el firmware. El contenido pasa por la tarjeta microSD.",
        "rb_steps": [("Leo su Recalbox", "la lista de sus juegos y sus logos", "≈ 3 min"), ("Preparo las imágenes del DMD", "convertidas al tamaño de la pantalla", "≈ 4 min"),
                     ("Instalo los ajustes y extras", "scripts de Recalbox, temas, animaciones, GIF", "≈ 2 min")],
        "norb_steps": [("Configuro el DMD", "idioma, Wi-Fi, primer arranque", "≈ 1 min"), ("Añado los extras", "animaciones de arranque, citas, pack de GIF", "≈ 2 min")],
        "last_pi": ("Escribo la tarjeta de la Raspberry Pi", "sistema + contenido, todo automático", "≈ 1 a 3 min"),
        "last_esp": ("Preparo la tarjeta microSD del DMD", "luego la copia con un clic", "≈ 1 a 3 min"),
        "tech_rb": "Extracción de imágenes desde gamelist.xml, conversión raw565 128×32, caché de juegos, imágenes por defecto, scripts de Recalbox, temas, animaciones de arranque, pack de GIF, lista.",
        "tech_norb": "Idioma y primer arranque, animaciones de arranque, temas de citas, pack de GIF y GIF propios, lista por defecto.",
    },
}


def announced_recalbox_ips(tkmod, prefs):
    """Adresses de Recalbox JOIGNABLES connues autrement que par le nom reseau : reglage recalbox_ip, puis liste annoncee par le DMD. Sert a l'accueil ET a la question
    « Votre Recalbox » du guide (une Recalbox renommee n'est pas trouvee par son nom). Jamais d'exception."""
    cand = []
    try:
        cand += list(tkmod.split_recalbox_ips(prefs.get("recalbox_ip")))
    except Exception:   # noqa: BLE001
        pass
    try:
        known = [x for x in (prefs.get("dmd_ip"),) if x]
        for d in tkmod.find_dmds(known, scan_timeout=1.0, scan=False):
            cand += [ip for ip in d.get("rb_ips", [])]
    except Exception:   # noqa: BLE001
        pass
    out = []
    for ip in cand:
        if ip in out:
            continue
        try:
            if tkmod.is_recalbox_reachable(ip):
                out.append(ip)
        except Exception:   # noqa: BLE001
            pass
    return out


def check_recalbox(tkmod, prefs):
    """(trouvee, texte des adresses) -- 1) nom reseau « RECALBOX » ; 2) adresses memorisees (recalbox_ip) ; 3) adresses annoncees par le DMD (liste recalbox_ip du DMD, que
    l'on connait ou non : une Recalbox renommee n'est pas trouvee par son nom). Chaque adresse est testee (joignabilite SMB). Jamais d'exception."""
    found = []
    try:
        host = tkmod.detect_recalbox_share(2.0)
        if host:
            found.append(tkmod.resolve_recalbox_ip(host))
    except Exception:   # noqa: BLE001
        pass
    found += [ip for ip in announced_recalbox_ips(tkmod, prefs) if ip not in found]
    return (True, " · ".join(found)) if found else (False, "")


def check_device(tkmod, prefs, pi):
    """(etat, detail) : « found » / « card » / « none »."""
    try:
        drives = tkmod._list_removable_drives(any_target=True)
    except Exception:   # noqa: BLE001
        drives = []
    label = getattr(tkmod, "PI_MEDIA_LABEL", "RBPIDMD")
    if pi:
        pic = [d for d in drives if (d[1] or "").upper() == label]
        if pic:
            return "card", pic[0][0] + (" · " + pic[0][2] if len(pic[0]) > 2 and pic[0][2] else "")
        try:
            r = tkmod.find_pi_dmd(prefs.get("dmd_ip"))
        except Exception:   # noqa: BLE001
            r = None
        return ("found", r.get("ip", "")) if r else ("none", "")
    esp = [d for d in drives if (d[1] or "").upper() != label]
    return ("found", f"{esp[0][0]} · {esp[0][2]}") if esp else ("none", "")


class Mode1Home:
    def __init__(self, gui, parent):
        self.gui, self.parent = gui, parent
        self.frame = None
        self.sig = None
        self.pre = {"rb": None, "dev": None}       # None = en cours ; sinon tuple de detection
        self._gen = 0
        self._job = None
        self._tech_open = False
        self._detect_key = None

    # ------------------------------------------------------------------ etat
    def _t(self):
        try:
            lang = self.gui.lang_var.get()
        except Exception:   # noqa: BLE001
            lang = "fr"
        return T.get(lang, T["fr"])

    def _colors(self):
        try:
            c = self.gui._theme_colors() or {}
        except Exception:   # noqa: BLE001
            c = {}
        bg = c.get("bg_main") or "#F3F3F3"
        dark = _is_dark(bg)
        return {"bg": bg, "fg": c.get("fg_text") or "#000000", "dark": dark, "panel": "#1c1c23" if dark else "#FFFFFF", "muted": "#a3a3b0" if dark else "#5d5d69",
                "line": "#5a5a68" if dark else "#15151b", "sel": "#3a3410" if dark else "#FFF2A8", "ok": "#10301f" if dark else "#DFF7EA", "warn": "#3a3410" if dark else "#FFF4C2",
                "action": c.get("bg_button_action") or "#FFD400"}

    def _norb(self):
        return bool(getattr(self.gui, "_install_norb_view", False))

    def _pi(self):
        try:
            return bool(self.gui._target_is_pi())
        except Exception:   # noqa: BLE001
            return False

    def _should_show(self):
        g = self.gui
        try:
            if g.mode_var.get() != "1" or getattr(g, "_rb_step", 0) != 0 or getattr(g, "_playlist_temp_mode", False):
                return False
            if getattr(g, "_update_open", False):      # panneau « Mettre a jour mon installation » ouvert par-dessus l'onglet
                return False
            if getattr(g, "_guide", None) is not None and g._guide.active:
                return False
            if g._is_processing(foreground_only=True):
                return False
            return g.nb_top.select() == str(g.tab_main)
        except Exception:   # noqa: BLE001
            return False

    # ------------------------------------------------------------------ cycle de vie
    def start(self):
        self._tick()

    def stop(self):
        if self._job:
            try:
                self.gui.root.after_cancel(self._job)
            except Exception:   # noqa: BLE001
                pass
            self._job = None
        self._hide()

    def _tick(self):
        try:
            if self._should_show():
                self.gui._mode1_usb_done, self.gui._mode1_early_card = False, None      # v2 : nouveau lancement = flash (ou « Passer ») et carte redemandes
                self.gui._home_target_chosen = False       # l'accueil est de retour : le choix de l'appareil se refera ici (il reste valable tant qu'on ne revient pas a l'accueil, y compris apres un detour par l'onglet Playlist)
                col = self._colors()
                sig = (self._norb(), self._pi(), tuple(sorted(col.items())), self._t()["go"], self._tech_open, repr(self.pre))
                if self.frame is None or not self.frame.winfo_exists() or sig != self.sig:
                    self._render(col)
                    self.sig = sig
                else:
                    if not self.frame.winfo_manager():      # masque par _hide : on le replace
                        self.frame.place(x=0, y=0, relwidth=1, relheight=1)
                    self.frame.lift()
                key = (self._norb(),)          # l'appareil ne relance pas la detection : on ne cherche que la Recalbox
                if self._detect_key != key:
                    self._detect_key = key
                    self.detect()
            else:
                self._hide()
        except tk.TclError:
            self.frame = None
        except Exception as e:   # noqa: BLE001
            print(f"[GUI] Accueil Installation : {type(e).__name__}: {e}")
        try:
            self._job = self.gui.root.after(400, self._tick)
        except Exception:   # noqa: BLE001
            self._job = None

    def _hide(self):
        if self.frame is not None:
            try:
                self.frame.place_forget()
            except tk.TclError:
                pass

    def detect(self):
        """Verifications en arriere-plan (Recalbox + appareil) ; le resultat s'affiche au prochain sondage."""
        self._gen += 1
        gen = self._gen
        norb, pi = self._norb(), self._pi()
        self.pre = {"rb": None if not norb else ("skip",)}
        tk_, pf = self.gui.tkmod, self._prefs()

        def run():
            rb = ("skip",) if norb else check_recalbox(tk_, pf)
            if gen == self._gen:
                self.pre = {"rb": rb}
        threading.Thread(target=run, daemon=True).start()

    def _prefs(self):
        try:
            import RecalBoxDMD_prefs as P
            return P.prefs if hasattr(P, "prefs") else P
        except Exception:   # noqa: BLE001
            return {}

    # ------------------------------------------------------------------ dessin
    def _icon(self, parent, kind, c):
        cv = tk.Canvas(parent, width=22, height=22, bg=parent["bg"], highlightthickness=0)
        fill = {"ok": "#00D084", "no": "#FFD400", "wait": parent["bg"], "info": "#8AB4F8"}[kind]
        cv.create_oval(2, 2, 20, 20, fill=fill, outline=c["line"], width=2 if kind != "wait" else 1, dash=(2, 2) if kind == "wait" else ())
        if kind == "ok":
            cv.create_line(6, 11.5, 10, 15, 16, 8, fill="#06140D", width=3, capstyle="round", joinstyle="round")
        elif kind == "info":
            cv.create_line(11, 10, 11, 16, fill="#15151B", width=3, capstyle="round")
            cv.create_oval(9.8, 5.5, 12.2, 8, fill="#15151B", outline="#15151B")
        elif kind == "no":
            cv.create_line(11, 6, 11, 12.5, fill="#15151B", width=3, capstyle="round")
            cv.create_oval(9.8, 14.5, 12.2, 17, fill="#15151B", outline="#15151B")
        return cv

    def _chip(self, parent, kind, title, detail, c):
        bg = {"ok": c["ok"], "no": c["warn"], "wait": c["panel"], "info": c["panel"]}[kind]
        f = tk.Frame(parent, bg=bg, bd=2, relief="solid", padx=8, pady=6)
        f.pack(fill="x", pady=(0, 6))
        ic = self._icon(f, kind, c)
        ic.configure(bg=bg)
        ic.grid(row=0, column=0, rowspan=2, sticky="n", padx=(0, 8))
        tk.Label(f, text=title, bg=bg, fg=c["fg"] if bg == c["panel"] else ("#FFFFFF" if c["dark"] else "#000000"), font=("TkDefaultFont", 10, "bold"), anchor="w", justify="left", wraplength=440).grid(row=0, column=1, sticky="w")
        if detail:
            tk.Label(f, text=detail, bg=bg, fg=c["muted"], font=("TkDefaultFont", 9), anchor="w", justify="left", wraplength=440).grid(row=1, column=1, sticky="w")
        f.grid_columnconfigure(1, weight=1)

    def _box(self, parent, c):
        b = tk.Frame(parent, bg=c["panel"], bd=2, relief="solid", padx=12, pady=8)
        b._theme_exempt = True
        b._no_bg_slice = True        # le cadre reste plein (lisibilite) : pas d'image du theme dans ses sous-cadres
        return b

    def _reslice(self):
        """Image du theme derriere les colonnes de l'accueil : visible ENTRE les cadres (les cadres eux-memes restent pleins)."""
        fr = self.frame
        if fr is None:
            return
        try:
            import RecalBoxDMD_themes as th
            self.gui.root.update_idletasks()
            th.slice_single_frame(self.gui, fr)
            for ch in fr.winfo_children():
                if ch.winfo_class() == "Frame" and ch.winfo_width() > 8 and ch.winfo_height() > 8:
                    th.slice_single_frame(self.gui, ch)
        except Exception:   # noqa: BLE001
            pass

    def _card(self, parent, key, title, desc, c, selected, command=None):
        bg = c["sel"] if selected else c["panel"]
        fg = "#FFFFFF" if (c["dark"]) else "#000000"
        f = tk.Frame(parent, bg=bg, bd=2, relief="solid", padx=10, pady=10, cursor="hand2",
                     highlightthickness=3 if selected else 0, highlightbackground=c["action"], highlightcolor=c["action"])
        t = tk.Label(f, text=title, bg=bg, fg=fg, font=("TkDefaultFont", 12, "bold"), anchor="w", cursor="hand2")
        t.pack(anchor="w")
        d = tk.Label(f, text=desc, bg=bg, fg=c["muted"], font=("TkDefaultFont", 9), anchor="w", justify="left", wraplength=195, cursor="hand2")
        d.pack(anchor="w", pady=(4, 0))
        for w in (f, t, d):
            w.bind("<Button-1>", lambda e, k=key: (command or self._choose)(k))
        return f

    def _choose(self, key):
        g = self.gui
        try:
            if g._install_page.get() != key:
                g._install_page.set(key)
                g._show_install_page()
        except Exception as e:   # noqa: BLE001
            print(f"[GUI] Accueil Installation : choix de la situation impossible ({type(e).__name__}: {e})")

    def _choose_device(self, key):
        try:
            if self.gui._target_key() != key:
                self.gui._apply_target(key)
        except Exception as e:   # noqa: BLE001
            print(f"[GUI] Accueil Installation : choix de l'appareil impossible ({type(e).__name__}: {e})")

    def _steps(self, t):
        pi = self._pi()
        return ([] if pi else [t["flash_step"]]) + list(t["norb_steps"] if self._norb() else t["rb_steps"]) + [t["last_pi"] if pi else t["last_esp"]]

    def _render(self, c):
        t = self._t()
        if self.frame is not None:
            try:
                self.frame.destroy()
            except tk.TclError:
                pass
        fr = tk.Frame(self.parent, bg=c["bg"])
        fr._theme_exempt = True         # le theme ne recolore pas ses widgets ; en revanche l'IMAGE du theme reste visible entre les cadres (decoupee derriere fr / left / right, cf. _reslice) ; les cadres (_box) restent pleins
        fr.place(x=0, y=0, relwidth=1, relheight=1)
        fr.lift()
        self.frame = fr
        fr.grid_columnconfigure(0, weight=1, uniform="h")
        fr.grid_columnconfigure(1, weight=1, uniform="h")
        fr.grid_rowconfigure(0, weight=1)
        fg = "#FFFFFF" if c["dark"] else "#000000"
        left = tk.Frame(fr, bg=c["bg"])
        left.grid(row=0, column=0, sticky="nsew", padx=(10, 5), pady=10)
        right = tk.Frame(fr, bg=c["bg"])
        right.grid(row=0, column=1, sticky="nsew", padx=(5, 10), pady=10)

        # --- situation (deux cartes)
        b1 = self._box(left, c)
        b1.pack(fill="x")
        tk.Label(b1, text=t["s1"], bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 8, "bold")).pack(anchor="w")
        tk.Label(b1, text=t["ask"], bg=c["panel"], fg=fg, font=("TkDefaultFont", 13, "bold")).pack(anchor="w", pady=(2, 8))
        row = tk.Frame(b1, bg=c["panel"])
        row.pack(fill="x")
        row.grid_columnconfigure(0, weight=1, uniform="k")
        row.grid_columnconfigure(1, weight=1, uniform="k")
        norb = self._norb()
        self._card(row, "norb", t["norb"], t["norb_d"], c, norb).grid(row=0, column=0, sticky="nsew", padx=(0, 5))
        self._card(row, "rb", t["rb"], t["rb_d"], c, not norb).grid(row=0, column=1, sticky="nsew", padx=(5, 0))

        # --- installation existante : mise a jour (cadre compact, juste sous les deux cartes de situation : sa position ne depend pas de la longueur du plan, qui change selon « avec / sans Recalbox » ; le parcours neuf n'est pas modifie)
        # (uniquement « Avec une Recalbox » : sans Recalbox il n'y a pas de systemes de jeux, donc rien a mettre a jour)
        if not self._norb():
            bu = self._box(left, c)
            bu.pack(fill="x", pady=(8, 0))
            urow = tk.Frame(bu, bg=c["panel"])
            urow.pack(fill="x")
            ub = tk.Button(urow, text=t["upd_go"], command=self._open_update, bg=c["action"], fg="#000000", activebackground=c["action"], bd=2, relief="solid", padx=12, pady=4,
                           font=("TkDefaultFont", 10, "bold"), cursor="hand2")
            ub._fixed_theme_colors = (c["action"], "#000000")
            ub.pack(side="right")
            tk.Label(urow, text=t["upd_title"], bg=c["panel"], fg=fg, font=("TkDefaultFont", 11, "bold"), anchor="w").pack(side="left", fill="x", expand=True)
            tk.Label(bu, text=t["upd_desc"], bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 9), anchor="w", justify="left", wraplength=420).pack(anchor="w", pady=(4, 0))

        # --- ce que fait l'installation
        b2 = self._box(left, c)
        b2.pack(fill="x", pady=(8, 0))
        tk.Label(b2, text=t["plan"], bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 8, "bold")).pack(anchor="w")
        for i, (a, b, d) in enumerate(self._steps(t), 1):
            r = tk.Frame(b2, bg=c["panel"])
            r.pack(fill="x", pady=(4, 0))
            tk.Label(r, text=str(i), bg=c["panel"], fg=fg, font=("TkDefaultFont", 9, "bold"), bd=2, relief="solid", width=2).pack(side="left", anchor="n")
            tk.Label(r, text=d, bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 9)).pack(side="right", anchor="n", padx=(6, 0))
            tk.Label(r, text=f"{a} — {b}", bg=c["panel"], fg=fg, font=("TkDefaultFont", 10), anchor="w", justify="left", wraplength=390).pack(side="left", padx=(8, 0), fill="x", expand=True)
        tk.Label(b2, text=t["total"], bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 9), anchor="w", justify="left", wraplength=420).pack(anchor="w", pady=(8, 0))

        # --- appareil (seul aiguillage de l'installation : la carte SD du PC est vierge et le DMD absent a la 1re installation)
        bd = self._box(right, c)
        bd.pack(fill="x")
        tk.Label(bd, text=t["s2d"], bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 8, "bold")).pack(anchor="w")
        tk.Label(bd, text=t["dev_ask"], bg=c["panel"], fg=fg, font=("TkDefaultFont", 11, "bold")).pack(anchor="w", pady=(2, 8))
        drow = tk.Frame(bd, bg=c["panel"])
        drow.pack(fill="x")
        drow.grid_columnconfigure(0, weight=1, uniform="d")
        drow.grid_columnconfigure(1, weight=1, uniform="d")
        pi = self._pi()
        self._card(drow, "esp", t["esp"], t["esp_d"], c, not pi, self._choose_device).grid(row=0, column=0, sticky="nsew", padx=(0, 5))
        self._card(drow, "pi", t["pi"], t["pi_d"], c, pi, self._choose_device).grid(row=0, column=1, sticky="nsew", padx=(5, 0))

        # --- a avoir sous la main
        b3 = self._box(right, c)
        b3.pack(fill="x", pady=(8, 0))
        tk.Label(b3, text=t["s2"], bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 8, "bold")).pack(anchor="w", pady=(0, 8))
        missing = False
        if not norb:
            rb = self.pre.get("rb")
            if rb is None:
                self._chip(b3, "wait", t["wait"], "", c)
            elif rb[0] is True:
                self._chip(b3, "ok", t["rb_found_n"] if " · " in rb[1] else t["rb_found"], rb[1], c)
            else:
                missing = True
                self._chip(b3, "no", t["rb_none"], t["rb_none_d"], c)
        if not pi:
            self._chip(b3, "info", t["usb_need"], t["usb_need_d"], c)
        self._chip(b3, "info", t["pi_need"] if pi else t["esp_need"], t["pi_need_d"] if pi else t["esp_need_d"], c)
        rl = tk.Frame(b3, bg=c["panel"])
        rl.pack(fill="x")
        tk.Label(rl, text=t["auto"] + " ", bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 9)).pack(side="left")
        lk = tk.Label(rl, text=t["recheck"], bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 9, "underline"), cursor="hand2")
        lk.pack(side="left")
        lk.bind("<Button-1>", lambda e: (setattr(self, "_detect_key", None)))

        # --- demarrer
        b4 = self._box(right, c)
        b4.pack(fill="x", pady=(4, 0))
        row4 = tk.Frame(b4, bg=c["panel"])      # libelle de l'etape et bouton vert sur la MEME ligne (gagne une ligne pour les details techniques)
        row4.pack(fill="x")
        tk.Label(row4, text=t["s3"], bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 8, "bold")).pack(side="left", anchor="n", padx=(0, 12))
        go = tk.Button(row4, text=t["go"], command=self._go, bg="#00D084", fg="#000000", activebackground="#33E0A3", bd=2, relief="solid", padx=18, pady=6,
                       font=("TkDefaultFont", 12, "bold"), cursor="hand2")
        go._fixed_theme_colors = ("#00D084", "#000000")
        go.pack(side="left")
        q = tk.Label(row4, text=t["quit"], bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 10, "underline"), cursor="hand2")
        q.pack(side="right", anchor="s")
        q.bind("<Button-1>", lambda e: self._quit())
        if missing:
            tk.Label(b4, text=t["still"], bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 9), anchor="w", justify="left", wraplength=480).pack(anchor="w", pady=(4, 0))

        self.gui.root.after(80, self._reslice)

        # --- details techniques
        b5 = tk.Frame(right, bg=c["panel"], bd=2, relief="groove", padx=10, pady=3)      # colonne de droite, sous « Commencer l'installation » (a gauche, le texte ouvert etait illisible)
        b5._theme_exempt = True
        b5._no_bg_slice = True
        b5.pack(fill="x", pady=(4, 0))
        tg = tk.Label(b5, text=("▾ " if self._tech_open else "▸ ") + (t["tech_hide"] if self._tech_open else t["tech"]), bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 10, "bold"), cursor="hand2", anchor="w")
        tg.pack(side="left", anchor="n")
        tg.bind("<Button-1>", lambda e: (setattr(self, "_tech_open", not self._tech_open), setattr(self, "sig", None)))
        if self._tech_open:      # texte a droite du titre (et non dessous) : le cadre reste bas et lisible dans la zone visible
            tk.Label(b5, text=t["tech_norb"] if norb else t["tech_rb"], bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 9), anchor="w", justify="left", wraplength=350).pack(side="left", anchor="n", padx=(12, 0), fill="x", expand=True)

    # ------------------------------------------------------------------ actions
    def _go(self):
        self.gui._home_target_chosen = True          # l'appareil est choisi ici : le guide ne le redemande pas
        self._hide()      # le formulaire d'origine / le panneau guide prend le relais ; le sondage rouvre l'accueil si rien ne demarre
        self.gui._on_start_clicked()

    def _open_update(self):
        try:
            import RecalBoxDMD_update_gui as ug
            self._hide()
            ug.open_overlay(self.gui)
        except Exception as e:   # noqa: BLE001
            print(f"[GUI] Mise a jour de l'installation : {type(e).__name__}: {e}")

    def _quit(self):
        self.gui._on_quit_app_clicked()
