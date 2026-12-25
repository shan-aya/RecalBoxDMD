# -*- coding: utf-8 -*-
"""RecalBoxDMD_advanced_home.py -- v1 (2026-11-30) : page d'ACCUEIL de l'onglet Avance (refonte : tout visible, par intention, recherche, filtres, recents).

Un cadre pose sur l'onglet (comme Mode1Home sur l'onglet Installation) qui liste les outils (modes) en cartes groupees par intention, avec une recherche et des filtres de
besoin (Internet / Wi-Fi / Carte SD / Dossier ROMs). Un clic sur une carte selectionne le mode (gui.mode_var) et masque l'accueil : le formulaire d'origine (colonne de gauche =
« rail » du groupe, detail du mode a droite) reste dessous, inchange. « Tous les outils » (bouton de la colonne de gauche) rouvre l'accueil.

Les modes propres a l'autre cible (14 = ESP32 ; 16/17 = Pi) sont MASQUES (pas grises) ; « Voir aussi l'autre cible » les montre. Titres de groupes et libelles suivent le
selecteur de langue (T ci-dessous) ; les titres de cartes reprennent mode<N>_short_title de la GUI (prefixe « MODE N — » retire, numero en pastille).
Le cadre se masque tout seul quand l'onglet n'est pas affiche ou qu'un traitement tourne (sondage 400 ms : aucun point d'accroche a oublier)."""
from __future__ import annotations

import re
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

# groupe -> modes (ordre d'affichage). Les cles de groupe sont celles de gui._accordion_categories.
GROUPS = [("content", ["2", "15", "11", "20"]), ("images", ["3", "8", "18", "4", "5", "10"]), ("caches", ["6", "7", "22", "23"]),
          ("recalbox", ["9"]), ("dmd", ["14", "19", "21"]), ("pi", ["16", "17"])]
# besoins de chaque mode (filtres) : net / wifi / sd / roms
NEEDS = {"2": ("net",), "15": ("net", "wifi"), "11": ("net",), "20": ("net",), "3": ("roms",), "8": ("sd",), "18": ("roms",), "4": (), "5": (), "10": ("wifi",),
         "6": ("roms",), "7": ("roms",), "22": ("sd",), "23": ("sd",), "9": ("lan",), "14": ("wifi",), "19": ("wifi",), "21": ("wifi",), "16": ("sd",), "17": ("lan",)}
FILTERS = ("net", "wifi", "sd", "roms")

T = {
    "fr": {
        "search": "Rechercher un outil : cache, logo, wifi, 9…", "recent": "RÉCEMMENT UTILISÉS", "all": "Tous les outils", "other": "Voir aussi l'autre cible",
        "empty": "Aucun outil ne correspond. Effacez la recherche ou un filtre.", "only_pi": "Raspberry Pi seulement", "only_esp": "DMD ESP32 seulement",
        "f": {"net": "Internet", "wifi": "Wi-Fi", "sd": "Carte SD", "roms": "Dossier ROMs"},
        "tag": {"net": "Internet", "wifi": "Wi-Fi", "sd": "Carte SD", "roms": "Dossier ROMs", "lan": "Réseau"},
        "g": {"content": ("RÉCUPÉRER DU CONTENU", "depuis GitHub, sans rien préparer"), "images": ("PRÉPARER MES IMAGES DE JEUX", "à partir de mes gamelist ou de mes fichiers"),
              "caches": ("CACHES DE LA CARTE", "accélèrent le démarrage"), "recalbox": ("RECALBOX", "scripts et hi-scores"),
              "dmd": ("MON DMD EN WI-FI", "mises à jour sans sortir la carte"), "pi": ("RASPBERRY PI", "carte et installation")},
        "d": {"2": "Télécharge _defaults : images système et image de secours.", "15": "Citations officielles et communautaires, sur la carte ou en Wi-Fi.",
              "11": "Le pack gratuit de 600 GIF, copié dans /gifs/.", "20": "Uniquement le dossier des logos réels des consoles.",
              "3": "Lit les gamelist.xml du dossier ROMs et prépare les images.", "8": "Rapport des jeux sans image, selon la version de Recalbox.",
              "18": "Régénère seulement les cartes texte des jeux sans image.", "4": "PNG en raw565, GIF en raw565pack.", "5": "Adapte des images au format 128x32 du DMD.",
              "10": "Choisit l'image de secours, avec envoi Wi-Fi possible.", "6": "Génère games_cache.bin.", "7": "Génère systems_cache.dat.",
              "22": "Retire une console des caches (et, au choix, ses images) sans rien refaire.", "23": "Remet les caches en accord avec le contenu réel de la carte ou du Pi.",
              "9": "Installe les scripts et hi-scores, sans jamais écraser vos fichiers.", "14": "Mise à jour par Wi-Fi depuis GitHub, retour arrière automatique.",
              "19": "Shan_ayA et 5 animations festives, avec vérification.", "21": "Teste le type de dalle LED (image étirée ou mélangée), un profil à la fois.", "16": "Prépare une carte microSD complète (remplace Raspberry Pi Imager).",
              "17": "Installe ou met à jour le logiciel du DMD sur un Pi déjà démarré."},
    },
    "en": {
        "search": "Search a tool: cache, logo, wifi, 9…", "recent": "RECENTLY USED", "all": "All tools", "other": "Also show the other target",
        "empty": "No tool matches. Clear the search or a filter.", "only_pi": "Raspberry Pi only", "only_esp": "ESP32 DMD only",
        "f": {"net": "Internet", "wifi": "Wi-Fi", "sd": "SD card", "roms": "ROMs folder"},
        "tag": {"net": "Internet", "wifi": "Wi-Fi", "sd": "SD card", "roms": "ROMs folder", "lan": "Network"},
        "g": {"content": ("GET CONTENT", "from GitHub, nothing to prepare"), "images": ("PREPARE MY GAME IMAGES", "from my gamelists or my own files"),
              "caches": ("CARD CACHES", "speed up start-up"), "recalbox": ("RECALBOX", "scripts and hi-scores"),
              "dmd": ("MY DMD OVER WI-FI", "updates without removing the card"), "pi": ("RASPBERRY PI", "card and installation")},
        "d": {"2": "Downloads _defaults: system images and the fallback image.", "15": "Official and community quotes, on the card or over Wi-Fi.",
              "11": "The free pack of 600 GIFs, copied to /gifs/.", "20": "Only the real console logos folder.",
              "3": "Reads the gamelist.xml files of the ROMs folder and prepares the images.", "8": "Report of games without an image, by Recalbox version.",
              "18": "Regenerates only the text cards of games without an image.", "4": "PNG to raw565, GIF to raw565pack.", "5": "Fits images to the DMD's 128x32 format.",
              "10": "Chooses the fallback image, with optional Wi-Fi sending.", "6": "Builds games_cache.bin.", "7": "Builds systems_cache.dat.",
              "22": "Removes a system from the caches (and, optionally, its images) without redoing anything.", "23": "Puts the caches back in line with what is really on the card or Pi.",
              "9": "Installs scripts and hi-scores, never overwriting your files.", "14": "Wi-Fi update from GitHub, automatic rollback.",
              "19": "Shan_ayA and 5 festive animations, with verification.", "21": "Tests the LED panel type (stretched or scrambled image), one profile at a time.", "16": "Prepares a complete microSD card (replaces Raspberry Pi Imager).",
              "17": "Installs or updates the DMD software on a Pi that is already running."},
    },
    "es": {
        "search": "Buscar una herramienta: caché, logo, wifi, 9…", "recent": "USADOS RECIENTEMENTE", "all": "Todas las herramientas", "other": "Ver también el otro destino",
        "empty": "Ninguna herramienta coincide. Borre la búsqueda o un filtro.", "only_pi": "Solo Raspberry Pi", "only_esp": "Solo DMD ESP32",
        "f": {"net": "Internet", "wifi": "Wi-Fi", "sd": "Tarjeta SD", "roms": "Carpeta ROMs"},
        "tag": {"net": "Internet", "wifi": "Wi-Fi", "sd": "Tarjeta SD", "roms": "Carpeta ROMs", "lan": "Red"},
        "g": {"content": ("OBTENER CONTENIDO", "desde GitHub, sin preparar nada"), "images": ("PREPARAR MIS IMÁGENES DE JUEGOS", "desde mis gamelist o mis archivos"),
              "caches": ("CACHÉS DE LA TARJETA", "aceleran el arranque"), "recalbox": ("RECALBOX", "scripts y hi-scores"),
              "dmd": ("MI DMD POR WI-FI", "actualizaciones sin sacar la tarjeta"), "pi": ("RASPBERRY PI", "tarjeta e instalación")},
        "d": {"2": "Descarga _defaults: imágenes del sistema e imagen de reserva.", "15": "Citas oficiales y de la comunidad, en la tarjeta o por Wi-Fi.",
              "11": "El pack gratuito de 600 GIF, copiado en /gifs/.", "20": "Solo la carpeta de logos reales de las consolas.",
              "3": "Lee los gamelist.xml de la carpeta de ROMs y prepara las imágenes.", "8": "Informe de juegos sin imagen, según la versión de Recalbox.",
              "18": "Regenera solo las tarjetas de texto de los juegos sin imagen.", "4": "PNG a raw565, GIF a raw565pack.", "5": "Adapta imágenes al formato 128x32 del DMD.",
              "10": "Elige la imagen de reserva, con envío por Wi-Fi opcional.", "6": "Genera games_cache.bin.", "7": "Genera systems_cache.dat.",
              "22": "Quita una consola de las cachés (y, si se desea, sus imágenes) sin rehacer nada.", "23": "Pone las cachés de acuerdo con lo que hay realmente en la tarjeta o en la Pi.",
              "9": "Instala scripts y hi-scores, sin sobrescribir nunca sus archivos.", "14": "Actualización por Wi-Fi desde GitHub, vuelta atrás automática.",
              "19": "Shan_ayA y 5 animaciones festivas, con verificación.", "21": "Prueba el tipo de panel LED (imagen estirada o mezclada), un perfil cada vez.", "16": "Prepara una tarjeta microSD completa (sustituye a Raspberry Pi Imager).",
              "17": "Instala o actualiza el software del DMD en una Pi ya encendida."},
    },
}


# Modes sans panneau de reglages : la page detail porte une CARTE D'ACTION (prerequis + gros bouton) et la « Marche a suivre » reste depliee.
ACTION = {
    "fr": {"2": "Télécharger les images par défaut", "6": "Générer games_cache.bin", "7": "Générer systems_cache.dat", "11": "Télécharger le pack de 600 GIFs",
           "10": "Choisir l'image de secours", "14": "Mettre à jour le firmware du DMD", "15": "Installer les thèmes de citations", "16": "Préparer la carte du Raspberry Pi", "17": "Installer sur le Raspberry Pi",
           "19": "Envoyer les animations de démarrage", "21": "Tester le type de dalle LED", "20": "Télécharger les logos réels", "need": "Il faut : ", "none": "Rien de particulier à préparer"},
    "en": {"2": "Download the default images", "6": "Build games_cache.bin", "7": "Build systems_cache.dat", "11": "Download the 600-GIF pack",
           "10": "Choose the fallback image", "14": "Update the DMD firmware", "15": "Install the quote themes", "16": "Prepare the Raspberry Pi card", "17": "Install on the Raspberry Pi",
           "19": "Send the boot animations", "21": "Test the LED panel type", "20": "Download the real logos", "need": "You need: ", "none": "Nothing special to prepare"},
    "es": {"2": "Descargar las imágenes por defecto", "6": "Generar games_cache.bin", "7": "Generar systems_cache.dat", "11": "Descargar el pack de 600 GIF",
           "10": "Elegir la imagen de reserva", "14": "Actualizar el firmware del DMD", "15": "Instalar los temas de citas", "16": "Preparar la tarjeta de la Raspberry Pi", "17": "Instalar en la Raspberry Pi",
           "19": "Enviar las animaciones de arranque", "21": "Probar el tipo de panel LED", "20": "Descargar los logos reales", "need": "Necesita: ", "none": "Nada especial que preparar"},
}
AUTO_MODES = ("10", "22", "23")    # modes dont le panneau s'ouvre DIRECTEMENT (pas de carte d'action ni de bouton intermediaire)
ACTION_MODES = ("2", "6", "7", "11", "14", "15", "16", "17", "19", "20", "21")


class InlineWindow(tk.Frame):
    """Doublure d'un tk.Toplevel pour les modes qui ouvraient leur propre fenetre (14, 15, 19, 20, 16, 17) : le code de la fenetre construit ses widgets dans `win` comme avant,
    mais `win` est un cadre de la page DETAIL de l'onglet Avance (au lieu d'une fenetre a part). destroy() ferme le panneau et rend la carte d'action."""

    def __init__(self, gui, mode):
        tk.Frame.__init__(self, gui.right_adv)
        self._gui, self.mode = gui, mode
        try:
            self.configure(bg=palette(gui)["bg"])
        except Exception:   # noqa: BLE001
            pass
        self._theme_exempt = True
        self._no_bg_slice = True

    def title(self, text=None):
        if text is not None:
            self._title = str(text)       # titre des boites de dialogue ouvertes par le panneau (messagebox)
        return getattr(self, "_title", "")

    def configure(self, cnf=None, **kw):        # win.configure(bg=...) du code d'origine : accepte, la couleur vient de la palette
        return tk.Frame.configure(self, cnf, **kw) if (cnf or kw) else None

    def protocol(self, *a, **k):
        return ""

    transient = resizable = geometry = wm_geometry = attributes = minsize = maxsize = iconbitmap = overrideredirect = protocol

    busy_fn = None      # fonction sans argument -> True tant que le panneau a une operation en cours (posee par le code de la fenetre)

    def is_busy(self) -> bool:
        """Operation en cours dans ce panneau : le GUI verrouille alors les onglets (seul Logs reste accessible) et previent a la fermeture de l'application."""
        try:
            return bool(self.busy_fn()) if self.busy_fn else False
        except Exception:   # noqa: BLE001
            return False

    def grab_set(self):
        return None

    grab_release = lift = deiconify = withdraw = grab_set

    def state(self, *a, **k):
        return "normal"

    def focus_force(self):
        try:
            self.focus_set()
        except tk.TclError:
            pass

    def destroy(self):
        g = self._gui
        try:
            tk.Frame.destroy(self)
        finally:
            if getattr(g, "_adv_inline", None) is self:
                g._adv_inline = None
            update_action_card(g)


def open_inline(gui, mode, fn):
    """Lance `fn(host)` (la fenetre du mode, qui accepte un cadre hote) dans la page detail : une seule a la fois, la carte d'action cede la place."""
    old = getattr(gui, "_adv_inline", None)
    if old is not None:
        try:
            old.destroy()
        except tk.TclError:
            pass
    host = InlineWindow(gui, mode)
    gui._adv_inline = host
    card = getattr(gui, "_adv_action_card", None)
    if card is not None and card.winfo_manager():
        card.pack_forget()
    steps = getattr(gui, "_adv_steps_btn", None)
    host.pack(anchor="w", fill="both", expand=True, pady=(14, 0), after=steps if steps is not None and steps.winfo_manager() else gui.mode_desc_label_adv)
    fn(host)


def update_action_card(gui):
    """Carte d'action des modes sans reglages (cf. ACTION_MODES) : « Il faut : Internet · Wi-Fi » + gros bouton vert qui lance le mode (= « Demarrer »). Pour ces modes le
    bouton DEMARRER de la barre du bas est masque (une seule action visible). Les autres modes : carte et bouton du bas comme avant."""
    try:
        mode = gui.mode_var.get()
        lang = gui.lang_var.get()
        A = ACTION.get(lang, ACTION["fr"])
        t = T.get(lang, T["fr"])
        c = palette(gui)
        card = getattr(gui, "_adv_action_card", None)
        if card is None:
            card = tk.Frame(gui.right_adv, bd=0, relief="flat", padx=0, pady=0)      # plus de cadre autour du bouton : le conteneur a exactement la taille du bouton
            card._theme_exempt = True
            card._no_bg_slice = True
            card.need = tk.Label(card, anchor="w", justify="left", font=("TkDefaultFont", 9))
            card.need.pack(anchor="w")
            card.btn = tk.Button(card, bd=2, relief="solid", padx=18, pady=10, font=("TkDefaultFont", 12, "bold"), cursor="hand2", command=gui._on_start_clicked)
            card.btn._fixed_theme_colors = ("#00D084", "#000000")
            card.btn.pack(anchor="w", pady=(8, 0))
            gui._adv_action_card = card
        st = getattr(gui, "btn_start_adv", None)
        host = getattr(gui, "_adv_inline", None)
        if host is not None:
            if host.mode != mode:      # changement de mode : le panneau du mode precedent disparait
                gui._adv_inline = None
                try:
                    host.destroy()
                except tk.TclError:
                    pass
            elif host.winfo_exists():     # panneau ouvert : il remplace la carte d'action
                if card.winfo_manager():
                    card.pack_forget()
                return
        if mode in AUTO_MODES:      # pas de carte d'action : le panneau du mode s'ouvre tout de suite dans la page (Mode 10 : galerie de l'image de secours)
            if card.winfo_manager():
                card.pack_forget()
            if st is not None and st.winfo_manager():
                st.pack_forget()
            if mode in ("22", "23"):
                import RecalBoxDMD_cachesync_gui as _csg
                open_inline(gui, mode, lambda h, m=mode: _csg.open_panel(gui, m, h))
            else:
                open_inline(gui, mode, lambda h, m=mode: gui._on_default_image_picker_clicked(host=h) if m == "10" else None)
            return
        if mode in ACTION_MODES:
            card.configure(bg=c["panel"])
            card.need.configure(bg=c["panel"], fg=c["muted"],
                                text=(A["need"] + " · ".join(t["tag"][k] for k in NEEDS[mode])) if NEEDS.get(mode) else A["none"])
            card.need.pack_forget()      # plus de mention de prerequis (« Il faut : Internet ... ») : bouton seul, centre
            card.btn.pack_configure(anchor="center", pady=0)
            card.btn.configure(text="▶  " + A[mode], bg="#00D084", fg="#000000", activebackground="#00B070")
            if not card.winfo_manager():
                steps = getattr(gui, "_adv_steps_btn", None)
                anchor = steps if steps is not None and steps.winfo_manager() else gui.mode_desc_label_adv
                card.pack(pady=(14, 0), after=anchor)      # centre (pas de fill)
            if st is not None and st.winfo_manager():
                st.pack_forget()
        else:
            if card.winfo_manager():
                card.pack_forget()
            if st is not None and not st.winfo_manager():
                kw = {"side": "left", "fill": "y", "padx": (10, 0)}
                st.pack(**kw)
    except Exception:   # noqa: BLE001
        pass


def group_title(lang: str, key: str) -> str:
    """Titre d'un groupe dans la langue courante (sert aussi a l'en-tete du rail de la GUI)."""
    return T.get(lang, T["fr"])["g"][key][0]


def _plain(title: str) -> str:
    """« MODE 14 — Firmware du DMD (Wi-Fi) » -> « Firmware du DMD (Wi-Fi) »."""
    return re.sub(r"^\S+\s+\d+\s+[—-]\s+", "", title or "").strip()


def palette(gui):
    """Palette commune (accueil ET detail) : tiree du theme courant, claire / sombre."""
    try:
        c = gui._theme_colors() or {}
    except Exception:   # noqa: BLE001
        c = {}
    bg = c.get("bg_main") or "#F3F3F3"
    dark = _is_dark(bg)
    fg = c.get("fg_text") or "#000000"
    panel = c.get("bg_button_normal") or ("#1c1c23" if dark else "#FFFFFF")      # cadres / cartes / boutons : la couleur « bouton » du THEME (plus de blanc fixe)
    return {"bg": bg, "fg": fg, "dark": dark, "panel": panel, "muted": _mix(fg, panel, 0.25),
            "line": "#5a5a68" if dark else "#15151b", "sel": "#3a3410" if dark else "#FFF2A8", "info": "#1c2b4d" if dark else "#DDE9FF", "infofg": "#bcd2ff" if dark else "#12306b",
            "warn": "#3a3410" if dark else "#FFF4C2", "action": c.get("bg_button_action") or "#FFD400"}


def _mix(a: str, b: str, t: float) -> str:
    """Melange de deux couleurs #rrggbb : (1 - t) * a + t * b (texte attenue = texte du theme tire vers le fond du cadre)."""
    try:
        a, b = a.lstrip("#"), b.lstrip("#")
        ra, rb = [int(a[i:i + 2], 16) for i in (0, 2, 4)], [int(b[i:i + 2], 16) for i in (0, 2, 4)]
        return "#%02x%02x%02x" % tuple(round(x * (1 - t) + y * t) for x, y in zip(ra, rb))
    except Exception:   # noqa: BLE001
        return "#777777"


def restyle_detail(gui):
    """Habille la page DETAIL de l'onglet Avance (rail + description + panneaux de reglages + barre d'action) avec la palette de l'accueil : fond uni (plus d'image de theme
    derriere), cartes a bordure franche, textes secondaires attenues. Les widgets gardent leurs noms et leurs commandes : seules les COULEURS / bordures changent. Le theme
    n'y touche plus (outer._theme_exempt) : cette fonction est rappelee a chaque changement de theme (sondage de l'accueil) et de mode."""
    outer = getattr(gui, "_adv_outer", None)
    if outer is None or getattr(gui, "_adv_theme_bg", False):      # variante « fond du theme apparent » : le theme habille seul
        return
    c = palette(gui)
    try:
        gui.tab_advanced.configure(bg=c["bg"])
    except Exception:   # noqa: BLE001
        pass

    try:
        from RecalBoxDMD_themes import _destroy_slice_labels
    except Exception:   # noqa: BLE001
        _destroy_slice_labels = lambda w: None   # noqa: E731

    def walk(w, pbg):
        _destroy_slice_labels(w)      # morceaux d'image de theme poses avant l'exemption (ex. dans la liste des systemes)
        for ch in list(w.winfo_children()):
            try:
                cls = ch.winfo_class()
                if getattr(ch, "_fixed_theme_colors", None) is not None and cls == "Button":
                    walk(ch, pbg)
                    continue
                nbg = pbg
                if cls == "Frame":
                    card = str(ch.cget("relief")) == "solid"
                    nbg = c["panel"] if card else c["bg"]
                    ch.configure(bg=nbg, highlightbackground=c["line"])
                    if card:
                        ch.configure(highlightthickness=0)
                elif cls == "Label":
                    muted = getattr(ch, "_adv_muted", False)
                    ch.configure(bg=pbg, fg=c["muted"] if muted else c["fg"])
                elif cls == "Radiobutton":
                    ch.configure(bg=pbg, fg=c["fg"], activebackground=c["sel"], activeforeground=c["fg"], selectcolor=c["sel"], disabledforeground=c["muted"])
                elif cls == "Checkbutton":
                    ch.configure(bg=pbg, fg=c["fg"], activebackground=pbg, activeforeground=c["fg"], selectcolor=c["panel"])
                elif cls == "Button" and getattr(ch, "_adv_flat", False):      # lien discret (« Marche a suivre »)
                    ch.configure(bg=pbg, fg=c["muted"], activebackground=pbg, activeforeground=c["fg"])
                elif cls == "Button":
                    yellow = str(ch.cget("bg")).lower() in ("#ffd400", c["action"].lower())
                    ch.configure(bg=c["action"] if yellow else c["panel"], fg="#000000" if yellow else c["fg"], activebackground=c["sel"], activeforeground=c["fg"],
                                 disabledforeground=c["muted"])
                elif cls == "Listbox":
                    ch.configure(bg=c["panel"], fg=c["fg"], highlightbackground=c["line"])
                elif cls == "Entry":
                    ch.configure(bg=c["panel"], fg=c["fg"], insertbackground=c["fg"])
                elif cls == "Text":
                    if getattr(ch, "_theme_as_panel", False):      # description du mode : carte
                        ch.configure(bg=c["panel"], fg=c["fg"], bd=2, relief="solid", padx=8, pady=3, highlightthickness=0)
                    else:
                        ch.configure(bg=c["panel"], fg=c["fg"])
                elif cls == "Canvas":
                    ch.configure(bg=pbg)
                if cls not in ("TCombobox", "TScrollbar", "Scrollbar", "Canvas"):
                    walk(ch, nbg)
            except Exception:   # noqa: BLE001
                continue
    try:
        outer.configure(bg=c["bg"], bd=0, relief="flat", highlightthickness=0)
        walk(outer, c["bg"])
        gui._adv_restyle_bg = c["bg"]
    except Exception:   # noqa: BLE001
        pass


class AdvancedHome:
    def __init__(self, gui, parent):
        self.gui, self.parent = gui, parent
        self.frame = None
        self.want = True           # l'accueil est la page d'entree de l'onglet
        self.query = tk.StringVar(value="")
        self.filters: set = set()
        self.show_other = False
        self.recent: list = []
        self._sig = None
        self._cols = 0
        self._job = None
        try:
            import RecalBoxDMD_prefs as prefs
            for m in str(prefs.get("adv_recent") or "").split(","):
                if m and m not in self.recent:
                    self.recent.append(m)
        except Exception:   # noqa: BLE001
            pass
        self.query.trace_add("write", lambda *_: self._render_cards())

    # ------------------------------------------------------------------ etat
    def _t(self):
        try:
            lang = self.gui.lang_var.get()
        except Exception:   # noqa: BLE001
            lang = "fr"
        t = T.get(lang, T["fr"])
        try:
            if self.gui._target_is_pi():      # un Raspberry Pi se joint par Ethernet OU par Wi-Fi (le toolkit passe par son adresse IP, automatiquement) : l'etiquette le dit
                lab = {"fr": "Ethernet / Wi-Fi", "en": "Ethernet / Wi-Fi", "es": "Ethernet / Wi-Fi"}[lang if lang in ("fr", "en", "es") else "fr"]
                t = dict(t, f=dict(t["f"], wifi=lab), tag=dict(t["tag"], wifi=lab))
        except Exception:   # noqa: BLE001
            pass
        return t

    def _ui(self):
        try:
            return self.gui._get_ui_t()
        except Exception:   # noqa: BLE001
            return {}

    def _colors(self):
        return palette(self.gui)

    def _on_tab(self):
        g = self.gui
        try:
            return str(g.nb_top.select()) == str(g.tab_advanced)
        except Exception:   # noqa: BLE001
            return False

    def _should_show(self):
        g = self.gui
        try:
            if not self.want or not self._on_tab():
                return False
            if g._is_processing(foreground_only=True):
                return False
        except Exception:   # noqa: BLE001
            return False
        return True

    def _visible(self, mode):
        need = getattr(self.gui, "_MODES_ONLY_FOR", {}).get(mode)
        return self.show_other or need is None or self.gui._mode_enabled_for_target(mode)

    def _title(self, mode):
        return _plain(self._ui().get("mode%s_short_title" % mode, "Mode " + mode))

    # ------------------------------------------------------------------ cycle
    def _sync_btn(self):
        """Libelle du bouton « Tous les outils » (colonne de gauche) dans la langue courante."""
        try:
            self.gui._adv_home_btn.config(text="‹ " + self._t()["all"])
        except Exception:   # noqa: BLE001
            pass

    def start(self):
        self._sync_btn()
        self._poll()

    def _poll(self):
        try:
            if self._colors()["bg"] != getattr(self.gui, "_adv_restyle_bg", None):    # theme change (ou 1er passage) : on rehabille la page detail
                restyle_detail(self.gui)
            show = self._should_show()
            if show:
                c = self._colors()
                sig = (self.gui.lang_var.get(), c["bg"], c["panel"], self.gui._target_key())
                if self.frame is None or sig != self._sig:
                    self._build(sig)
                if not self.frame.winfo_ismapped():
                    self.frame.place(relx=0, rely=0, relwidth=1, relheight=1)
                    self.frame.lift()
            elif self.frame is not None and self.frame.winfo_ismapped():
                self.frame.place_forget()
        except tk.TclError:
            return
        except Exception:   # noqa: BLE001
            pass
        try:
            self._job = self.gui.root.after(400, self._poll)
        except Exception:   # noqa: BLE001
            pass

    def show_home(self):
        """« Tous les outils » : rouvre l'accueil (appele par le bouton de la colonne de gauche)."""
        self.want = True
        self._poll_now()

    def _poll_now(self):
        if self._job is not None:
            try:
                self.gui.root.after_cancel(self._job)
            except Exception:   # noqa: BLE001
                pass
        self._poll()

    def open_mode(self, mode):
        g = self.gui
        self.recent = [mode] + [m for m in self.recent if m != mode]
        self.recent = self.recent[:4]
        try:
            import RecalBoxDMD_prefs as prefs
            prefs.set("adv_recent", ",".join(self.recent))
        except Exception:   # noqa: BLE001
            pass
        self.want = False
        try:
            g._last_adv_mode = mode
            g.mode_var.set(mode)
            g._on_mode_changed()
        except Exception:   # noqa: BLE001
            pass
        self._poll_now()

    # ------------------------------------------------------------------ rendu
    def _build(self, sig):
        self._sig = sig
        self._sync_btn()
        if self.frame is not None:
            try:
                self.frame.destroy()
            except tk.TclError:
                pass
        c, t = self._colors(), self._t()
        f = tk.Frame(self.parent, bg=c["bg"])
        self._theme_bg = bool(getattr(self.gui, "_adv_theme_bg", False))
        if not self._theme_bg:           # variante « fond du theme apparent » : le cadre reste soumis au decoupage d'image du theme
            f._theme_exempt = True
            f._no_bg_slice = True
        self.frame = f
        if self._theme_bg:
            self._plate(f, t["search"], c, ("TkDefaultFont", 9)).pack(anchor="w", padx=14, pady=(10, 0))
        else:
            tk.Label(f, text=t["search"], bg=c["bg"], fg=c["muted"], font=("TkDefaultFont", 9), anchor="w").pack(fill="x", padx=14, pady=(10, 0))
        top = tk.Frame(f, bg=c["bg"])
        top.pack(fill="x", padx=14, pady=(2, 6))
        ent = tk.Entry(top, textvariable=self.query, font=("TkDefaultFont", 11), bg=c["panel"], fg=c["fg"], insertbackground=c["fg"], bd=2, relief="solid")
        ent.pack(side="left", fill="x", expand=True, ipady=4)
        self.entry = ent
        # loupe en fond de champ (dessinee : pas de dependance a une police d'emoji), a droite dans la zone de saisie
        mag = tk.Canvas(ent, width=22, height=22, bg=c["panel"], highlightthickness=0, bd=0, cursor="xterm")
        mag.create_oval(3, 3, 14, 14, outline=c["muted"], width=2)
        mag.create_line(13, 13, 19, 19, fill=c["muted"], width=3, capstyle="round")
        mag.place(relx=1.0, x=-6, rely=0.5, anchor="e")
        mag.bind("<Button-1>", lambda e: ent.focus_set())
        chips = tk.Frame(f, bg=c["bg"])
        chips.pack(fill="x", padx=14, pady=(0, 2))
        self._chip_btns = {}
        for k in FILTERS:
            b = tk.Button(chips, text=t["f"][k], bd=2, relief="solid", padx=8, pady=1, font=("TkDefaultFont", 9, "bold"), cursor="hand2", command=lambda kk=k: self._toggle_filter(kk))
            b.pack(side="left", padx=(0, 6))
            self._chip_btns[k] = b
        self._other_btn = tk.Button(chips, text=t["other"], bd=2, relief="solid", padx=8, pady=1, font=("TkDefaultFont", 9, "bold"), cursor="hand2", command=self._toggle_other)
        self._other_btn.pack(side="left", padx=(6, 0))
        wrap = tk.Frame(f, bg=c["bg"])
        wrap.pack(fill="both", expand=True, padx=(14, 4), pady=(4, 8))
        cv = tk.Canvas(wrap, bg=c["bg"], highlightthickness=0, bd=0)
        sb = tk.Scrollbar(wrap, orient="vertical", command=cv.yview)
        cv.configure(yscrollcommand=lambda a, b: (sb.set(a, b), self._fix_bg()))      # l'image du theme est un element FIXE du canvas : replacee dans le meme rafraichissement que le defilement
        sb.pack(side="right", fill="y")
        cv.pack(side="left", fill="both", expand=True)
        self.cv = self.inner = cv       # les cartes et titres sont des elements du canvas (create_window), poses directement : plus de cadre opaque derriere eux
        self._spec = []

        def _on_cv(e):
            cols = max(1, min(4, e.width // 250))
            if cols != self._cols:
                self._cols = cols
                self._render_cards()
            else:
                self._layout()
            self._set_bg()
        cv.bind("<Configure>", _on_cv)
        def _wheel_any(e):
            """Molette sur TOUTE la surface de l'accueil (cases, pastilles, titres, espaces vides), pas seulement sur les widgets qui portent une liaison."""
            try:
                if not (self.frame is not None and self.frame.winfo_exists() and self.frame.winfo_manager()):
                    return None
                w = self.gui.root.winfo_containing(e.x_root, e.y_root)
                while w is not None and w is not self.frame:
                    w = w.master
                if w is self.frame:
                    cv.yview_scroll(-1 * (e.delta // 120 or (1 if e.delta > 0 else -1)), "units")
            except tk.TclError:
                pass
            return None
        old = getattr(self.gui, "_adv_home_wheel_id", None)
        if old:
            try:
                self.gui.root.unbind("<MouseWheel>", old)
            except tk.TclError:
                pass
        self.gui._adv_home_wheel_id = self.gui.root.bind("<MouseWheel>", _wheel_any, add="+")
        self._cols = 0
        self._style_chips()
        self._render_cards()

    def _plate(self, parent, text, c, font):
        """Pastille pleine (couleur de carte, fine bordure) portant un titre : lisible sur l'image du theme, a l'abri de la recoloration / du decoupage."""
        p = tk.Frame(parent, bg=c["panel"], bd=1, relief="solid", padx=8, pady=2)
        p._theme_exempt = True
        p._no_bg_slice = True
        tk.Label(p, text=text, bg=c["panel"], fg=c["fg"], font=font).pack()
        return p

    def _reslice(self):
        """Variante « fond du theme apparent » : (re)decoupe l'image du theme derriere les cadres FIXES de l'accueil (recherche, filtres) et (re)pose l'image du canvas defilant."""
        if not getattr(self, "_theme_bg", False) or self.frame is None:
            return
        try:
            import RecalBoxDMD_themes as th
            self.gui.root.update_idletasks()

            def walk(w):
                for ch in w.winfo_children():
                    if ch.winfo_class() == "Frame" and ch.cget("relief") == "solid":
                        continue                 # une carte reste pleine (lisibilite) : on ne decoupe pas l'image dans ses sous-cadres
                    if ch.winfo_class() == "Frame" and ch.winfo_width() > 8 and ch.winfo_height() > 8:
                        th.slice_single_frame(self.gui, ch)
                    walk(ch)
            th.slice_single_frame(self.gui, self.frame)
            walk(self.frame)
            self._set_bg()
        except Exception:   # noqa: BLE001
            pass

    def _set_bg(self):
        """Image du theme DERRIERE le contenu defilant : un element du canvas, decoupe a la position ecran du canvas, jamais recree au defilement (_fix_bg le garde immobile)."""
        cv = getattr(self, "cv", None)
        if cv is None:
            return
        try:
            bg_img = getattr(self.gui, "_bg_pil_img", None)
            w, h = cv.winfo_width(), cv.winfo_height()
            if not getattr(self, "_theme_bg", False) or bg_img is None or w < 10 or h < 10:
                cv.delete("bgimg")
                cv.configure(bg=self._colors()["bg"])
                return
            from PIL import ImageTk
            rx, ry = self.gui.root.winfo_rootx(), self.gui.root.winfo_rooty()
            x0, y0 = cv.winfo_rootx() - rx, cv.winfo_rooty() - ry
            self._bg_photo = ImageTk.PhotoImage(bg_img.crop((x0, y0, x0 + w, y0 + h)))
            if cv.find_withtag("bgimg"):
                cv.itemconfigure("bgimg", image=self._bg_photo)
            else:
                cv.create_image(0, 0, anchor="nw", image=self._bg_photo, tags="bgimg")
            cv.tag_lower("bgimg")
            self._fix_bg()
        except Exception:   # noqa: BLE001
            pass

    def _fix_bg(self):
        """Appele par le canvas a CHAQUE defilement : l'image reste collee a la zone visible (meme rafraichissement que les cartes -> aucun saut)."""
        try:
            self.cv.coords("bgimg", 0, self.cv.canvasy(0))
        except (tk.TclError, AttributeError):
            pass

    def _layout(self):
        """Pose les elements du canvas : titres, lignes de pastilles, cartes en colonnes egales (hauteur de ligne = carte la plus haute) ; calcule la zone defilable."""
        cv = self.cv
        try:
            cv.update_idletasks()
            W = max(200, cv.winfo_width())
            cols = max(1, self._cols or 3)
            colw = (W - 8 * (cols - 1)) // cols
            y = 0
            for kind, items, pt, pb in self._spec:
                y += pt
                if kind == "head":
                    wid, wd = items[0]
                    cv.coords(wid, 0, y)
                    y += wd.winfo_reqheight()
                elif kind == "line":
                    x = 0
                    for wid, wd in items:
                        cv.coords(wid, x, y)
                        x += wd.winfo_reqwidth() + 6
                    y += max(wd.winfo_reqheight() for _w, wd in items)
                else:      # cards
                    rowh = max(wd.winfo_reqheight() for _w, wd in items)
                    for i, (wid, wd) in enumerate(items):
                        cv.coords(wid, i * (colw + 8), y)
                        cv.itemconfigure(wid, width=colw, height=rowh)
                    y += rowh
                y += pb
            cv.configure(scrollregion=(0, 0, W, max(y, 1)))
        except tk.TclError:
            pass
    def _style_chips(self):
        c = self._colors()
        for k, b in self._chip_btns.items():
            on = k in self.filters
            b.configure(bg=c["sel"] if on else c["panel"], fg=c["fg"], activebackground=c["sel"], activeforeground=c["fg"])
        self._other_btn.configure(bg=c["sel"] if self.show_other else c["panel"], fg=c["fg"], activebackground=c["sel"], activeforeground=c["fg"])

    def _toggle_filter(self, k):
        self.filters ^= {k}
        self._style_chips()
        self._render_cards()

    def _toggle_other(self):
        self.show_other = not self.show_other
        self._style_chips()
        self._render_cards()

    def _match(self, mode):
        if not self._visible(mode):
            return False
        needs = NEEDS.get(mode, ())
        if any(k not in needs for k in self.filters):
            return False
        q = "" if getattr(self, "_ph", False) else self.query.get().strip().lower()
        if not q:
            return True
        t = self._t()
        hay = " ".join([mode, self._title(mode), t["d"].get(mode, ""), " ".join(t["tag"].get(k, "") for k in needs)]).lower()
        return all(w in hay for w in q.split())

    def _render_cards(self):
        if self.frame is None or getattr(self, "_silent", False):
            return
        try:
            cv = self.cv
            cv.delete("all")
            for w in cv.winfo_children():
                w.destroy()
        except tk.TclError:
            return
        self._spec = []
        c, t = self._colors(), self._t()
        spec = self._spec

        def put(wd):
            return (cv.create_window(0, 0, window=wd, anchor="nw"), wd)

        def title(text, small=True):
            if self._theme_bg:       # variante fond du theme : le titre est une pastille pleine (pas de plaque grise sur l'image)
                return self._plate(cv, text, c, ("TkDefaultFont", 8 if small else 10, "bold"))
            return tk.Label(cv, text=text, bg=c["bg"], fg=c["muted"], font=("TkDefaultFont", 8 if small else 10, "bold"), anchor="w")

        searching = bool(self.filters) or bool(self.query.get().strip() and not getattr(self, "_ph", False))
        rec = [m for m in self.recent if self._match(m)]
        if rec and not searching:
            spec.append(("head", [put(title(t["recent"]))], 6, 3))
            btns = []
            for m in rec:
                btns.append(put(tk.Button(cv, text=self._title(m), bd=2, relief="solid", padx=8, pady=1, bg=c["panel"], fg=c["fg"], font=("TkDefaultFont", 9, "bold"), cursor="hand2",
                                          command=lambda mm=m: self.open_mode(mm))))
            spec.append(("line", btns, 0, 0))
        shown = 0
        lang = self.gui.lang_var.get()
        cols = max(1, self._cols or 3)
        for key, modes in GROUPS:
            ms = [m for m in modes if self._match(m)]
            if not ms:
                continue
            gt, sub = T.get(lang, T["fr"])["g"][key]
            spec.append(("head", [put(title(gt + "  ·  " + sub))], 12, 4))
            for i in range(0, len(ms), cols):
                spec.append(("cards", [put(self._card(cv, m, c, t)) for m in ms[i:i + cols]], 0, 8))
            shown += len(ms)
        if not shown:
            spec.append(("head", [put(title(t["empty"], small=False))], 30, 0))
        self._layout()
        self._set_bg()
        if getattr(self, "_theme_bg", False):
            self.gui.root.after(60, self._reslice)

    def _bind_wheel(self, w):
        return None      # la molette est geree globalement (_wheel_any dans _build) : plus de liaison widget par widget
    def _card(self, parent, m, c, t):
        only = getattr(self.gui, "_MODES_ONLY_FOR", {}).get(m)
        off = only is not None and not self.gui._mode_enabled_for_target(m)
        card = tk.Frame(parent, bg=c["panel"], bd=2, relief="solid", cursor="hand2", padx=10, pady=7)
        card._theme_exempt = True      # la carte reste pleine, a ses couleurs (ni recoloration ni image du theme dans ses sous-cadres)
        card._no_bg_slice = True
        row1 = tk.Frame(card, bg=c["panel"])
        row1.pack(fill="x")
        tk.Label(row1, text=m, bg=c["panel"], fg=c["fg"], bd=1, relief="solid", font=("TkDefaultFont", 8, "bold"), padx=3).pack(side="left")
        tk.Label(row1, text=self._title(m), bg=c["panel"], fg=c["fg"] if not off else c["muted"], font=("TkDefaultFont", 10, "bold"), anchor="w", justify="left",
                 wraplength=185).pack(side="left", padx=(6, 0), fill="x")
        tk.Label(card, text=t["d"].get(m, ""), bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 9), anchor="w", justify="left", wraplength=205).pack(fill="x", pady=(3, 3))
        tags = tk.Frame(card, bg=c["panel"])
        tags.pack(fill="x")
        for k in NEEDS.get(m, ()):
            tk.Label(tags, text=t["tag"][k], bg=c["info"], fg=c["infofg"], font=("TkDefaultFont", 8, "bold"), padx=4).pack(side="left", padx=(0, 4))
        if only:
            tk.Label(tags, text=t["only_pi" if only == "pi" else "only_esp"], bg=c["warn"], fg=c["fg"], font=("TkDefaultFont", 8, "bold"), padx=4).pack(side="left")

        def _go(_e=None, mm=m):
            if off:
                try:
                    self.gui._show_mode_tip(mm, card)
                except Exception:   # noqa: BLE001
                    pass
                return
            self.open_mode(mm)

        def _enter(_e=None):
            for w in (card, row1, tags) + tuple(card.winfo_children()) + tuple(row1.winfo_children()):
                if isinstance(w, tk.Frame):
                    w.configure(bg=c["sel"])
                elif isinstance(w, tk.Label) and w.cget("bg") == c["panel"]:
                    w.configure(bg=c["sel"])

        def _leave(_e=None):
            for w in (card, row1, tags) + tuple(card.winfo_children()) + tuple(row1.winfo_children()):
                if isinstance(w, tk.Frame):
                    w.configure(bg=c["panel"])
                elif isinstance(w, tk.Label) and w.cget("bg") == c["sel"]:
                    w.configure(bg=c["panel"])
        for w in [card] + list(card.winfo_children()) + list(row1.winfo_children()) + list(tags.winfo_children()):
            w.bind("<Button-1>", _go)
        card.bind("<Enter>", _enter)
        card.bind("<Leave>", lambda e: _leave() if not str(self.frame.winfo_containing(e.x_root, e.y_root)).startswith(str(card)) else None)
        return card
