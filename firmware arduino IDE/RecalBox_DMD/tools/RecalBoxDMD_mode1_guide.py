# -*- coding: utf-8 -*-
# ============================================
# safe-modify — Historique des modifications
# ============================================
# Version actuelle : v1
#
# v1 - 2026-11-29 - safe-modify - Creation initiale. MODE 1 GUIDE (palier A de la refonte, voir la maquette validee) : pendant le traitement, un panneau recouvre l'onglet
#      Installation avec la liste des ETAPES (a faire / en cours avec spinner / terminee avec coche / ignoree / en erreur), une carte unique qui explique l'etape en cours
#      (phrase simple, barre, detail), les taches en parallele (pack de GIF, ecriture de la carte du Pi), un journal technique cache derriere un lien, et un ecran de fin
#      (ce qui a ete fait, « Et maintenant ? »). Les icones sont DESSINEES (Canvas) : identiques sur tous les PC et tous les themes. Aucun traitement n'est modifie : le panneau
#      est alimente par les types de progression deja emis (progress_cb) et par quelques marqueurs d'etape (Mode1Guide.enter).
"""Panneau guide du Mode 1 : étapes, spinner, coches. Tout est appelé depuis le thread de l'interface (le GUI relaie les appels des threads de travail par after())."""
import collections
import time
import tkinter as tk
from tkinter import ttk  # noqa: F401  (reserve : barres ttk si un theme les impose)

# ---------------------------------------------------------------------------- textes (FR / EN / ES)
T = {
    "fr": {
        "before": "Déjà fait pendant vos réponses", "pack_done": "Télécharger le pack de GIF", "gifs_done": "Ajouter vos GIF perso et leur playlist",
        "rail": "Installation", "choices": "Vos choix ({n})", "step_of": "Étape {i} sur {n}", "also": "En même temps", "parallel": "en parallèle", "done_meta": "terminé",
        "elapsed": "écoulé {t}", "remaining": "reste ≈ {m} min", "glob": "Étape {i} sur {n} — {t}", "idle": "Vous pouvez réduire la fenêtre. Fermer l'application interromprait l'installation.",
        "card_warn": "Ne retirez pas la carte pendant l'écriture. ", "log_show": "Voir le détail technique", "log_hide": "Masquer le détail technique",
        "waiting": "Les étapes principales sont faites. J'attends la fin de : {t}.", "done_eyebrow": "Terminé", "done_title": "L'installation est terminée",
        "done_esp": "Les fichiers sont prêts à être copiés sur la carte SD du DMD.", "done_pi": "La carte du Raspberry Pi est prête.", "next": "Et maintenant ?",
        "next_esp": "Insérez la carte SD du DMD dans ce PC, puis copiez le dossier préparé : le panneau « Copier sur la carte SD » vous attend.",
        "next_pi": "Insérez la carte dans le Raspberry Pi et branchez-le. Il finit de s'installer seul en 3 à 4 minutes, puis son écran affiche l'assistant de configuration.",
        "skipped": "Étapes ignorées : {t}. Vous pourrez les refaire plus tard.", "copy": "Copier sur la carte SD", "finish": "Terminer", "close": "Fermer",
        "stop_eyebrow": "Arrêtée", "stop_title": "Installation arrêtée",
        "stop_text": "Rien n'a été copié sur la carte. Votre Recalbox n'a pas été modifiée au-delà des scripts déjà installés. Vous pouvez relancer quand vous voulez.",
        "fail_eyebrow": "Un problème", "fail_title": "L'installation s'est arrêtée",
        "fail_text": "Une erreur inattendue a interrompu l'installation. Le détail technique ci-dessous peut aider à comprendre. Les fichiers déjà préparés sont conservés.",
        "steps": {
            "prep": ("Préparer le dossier de travail", "Je prépare un dossier temporaire sur votre PC et j'y écris vos réglages (langue, premier démarrage). Rien n'est encore écrit sur la carte.", "quelques secondes"),
            "scripts": ("Installer les scripts sur votre Recalbox", "Ces petits scripts permettent à votre Recalbox de parler au DMD. Je les copie par le réseau, puis je transfère les scores déjà enregistrés.", "≈ 1 min"),
            "read": ("Lire la liste de vos jeux", "Je lis le catalogue de chaque système sur votre Recalbox. C'est l'étape la plus longue quand vos jeux sont sur un NAS : ne fermez pas la fenêtre.", "plusieurs minutes"),
            "conv": ("Convertir les images pour le DMD", "Chaque logo est redimensionné aux 128 × 32 points de l'écran. Pour un jeu sans logo, je crée une carte avec son nom.", "plusieurs minutes"),
            "cache": ("Construire les index de jeux", "Ces index permettent au DMD de retrouver très vite l'image d'un jeu.", "≈ 30 s"),
            "defaults": ("Télécharger les images par défaut", "Logos de systèmes et de genres, dans la langue que vous avez choisie.", "≈ 1 min"),
            "themes": ("Préparer les logos des thèmes Recalbox", "Je prépare les logos des thèmes que votre Recalbox utilise.", "≈ 1 min"),
            "anim": ("Animations de démarrage", "Le logo Shan_ayA et les animations de fête, vérifiés après la copie.", "≈ 30 s"),
            "gifs": ("Pack de GIF et playlist", "Je termine le pack de GIF, puis je construis la playlist par défaut : le DMD saura quoi afficher dès son premier démarrage.", "≈ 1 min"),
            "final_esp": ("Préparer la copie sur la carte SD", "Dernières vérifications. Ensuite, vous copierez le dossier préparé sur la carte SD du DMD.", "≈ 30 s"),
            "final_pi": ("Copier le contenu dans la carte du Pi", "Je copie tous les fichiers dans la carte du Raspberry Pi. Ne la retirez pas.", "plusieurs minutes"),
        },
        "bg": {"pack": ("Télécharger le pack de GIF", "Le téléchargement avance en arrière-plan pendant les autres étapes."),
               "card": ("Écrire la carte du Raspberry Pi", "La carte s'écrit pendant que le contenu se prépare. Ne la retirez pas.")},
        "ch": {"device": "Appareil", "recalbox": "Recalbox", "imglang": "Langue des images", "pack": "Pack de GIF", "gifs": "GIF perso", "yes": "oui", "no": "non", "later": "plus tard",
               "esp": "DMD ESP32", "pi": "Raspberry Pi", "not_installed": "scripts non installés"},
    },
    "en": {
        "before": "Already done while you answered", "pack_done": "Download the GIF pack", "gifs_done": "Add your custom GIFs and their playlist",
        "rail": "Installation", "choices": "Your choices ({n})", "step_of": "Step {i} of {n}", "also": "At the same time", "parallel": "in parallel", "done_meta": "done",
        "elapsed": "elapsed {t}", "remaining": "about {m} min left", "glob": "Step {i} of {n} — {t}", "idle": "You can minimise the window. Closing the application would interrupt the installation.",
        "card_warn": "Do not remove the card while it is being written. ", "log_show": "Show technical details", "log_hide": "Hide technical details",
        "waiting": "The main steps are done. Waiting for: {t}.", "done_eyebrow": "Done", "done_title": "Installation finished",
        "done_esp": "The files are ready to be copied to the DMD's SD card.", "done_pi": "The Raspberry Pi card is ready.", "next": "What now?",
        "next_esp": "Insert the DMD's SD card into this PC, then copy the prepared folder: the “Copy to SD card” panel is waiting for you.",
        "next_pi": "Insert the card into the Raspberry Pi and power it on. It finishes installing by itself in 3 to 4 minutes, then its screen shows the setup assistant.",
        "skipped": "Skipped steps: {t}. You can redo them later.", "copy": "Copy to SD card", "finish": "Done", "close": "Close",
        "stop_eyebrow": "Stopped", "stop_title": "Installation stopped",
        "stop_text": "Nothing was copied to the card. Your Recalbox was not modified beyond the scripts already installed. You can start again whenever you like.",
        "fail_eyebrow": "A problem", "fail_title": "The installation stopped",
        "fail_text": "An unexpected error interrupted the installation. The technical details below may help understand it. Files already prepared are kept.",
        "steps": {
            "prep": ("Prepare the work folder", "I prepare a temporary folder on your PC and write your settings in it (language, first boot). Nothing is written to the card yet.", "a few seconds"),
            "scripts": ("Install the scripts on your Recalbox", "These small scripts let your Recalbox talk to the DMD. I copy them over the network, then transfer the scores already saved.", "≈ 1 min"),
            "read": ("Read your game list", "I read the catalogue of each system on your Recalbox. This is the longest step when your games are on a NAS: do not close the window.", "several minutes"),
            "conv": ("Convert the images for the DMD", "Each logo is resized to the screen's 128 × 32 dots. For a game without a logo, I create a card with its name.", "several minutes"),
            "cache": ("Build the game indexes", "These indexes let the DMD find a game's image very quickly.", "≈ 30 s"),
            "defaults": ("Download the default images", "System and genre logos, in the language you chose.", "≈ 1 min"),
            "themes": ("Prepare the Recalbox theme logos", "I prepare the logos for the themes your Recalbox uses.", "≈ 1 min"),
            "anim": ("Start-up animations", "The Shan_ayA logo and the holiday animations, checked after the copy.", "≈ 30 s"),
            "gifs": ("GIF pack and playlist", "I finish the GIF pack, then build the default playlist: the DMD will know what to show from its very first start.", "≈ 1 min"),
            "final_esp": ("Prepare the copy to the SD card", "Final checks. Then you will copy the prepared folder to the DMD's SD card.", "≈ 30 s"),
            "final_pi": ("Copy the content to the Pi's card", "I copy all the files to the Raspberry Pi's card. Do not remove it.", "several minutes"),
        },
        "bg": {"pack": ("Download the GIF pack", "The download runs in the background during the other steps."),
               "card": ("Write the Raspberry Pi card", "The card is written while the content is being prepared. Do not remove it.")},
        "ch": {"device": "Device", "recalbox": "Recalbox", "imglang": "Image language", "pack": "GIF pack", "gifs": "Custom GIFs", "yes": "yes", "no": "no", "later": "later",
               "esp": "ESP32 DMD", "pi": "Raspberry Pi", "not_installed": "scripts not installed"},
    },
    "es": {
        "before": "Ya hecho mientras respondías", "pack_done": "Descargar el pack de GIF", "gifs_done": "Añadir tus GIF propios y su lista",
        "rail": "Instalación", "choices": "Tus elecciones ({n})", "step_of": "Paso {i} de {n}", "also": "Al mismo tiempo", "parallel": "en paralelo", "done_meta": "hecho",
        "elapsed": "transcurrido {t}", "remaining": "quedan ≈ {m} min", "glob": "Paso {i} de {n} — {t}", "idle": "Puedes minimizar la ventana. Cerrar la aplicación interrumpiría la instalación.",
        "card_warn": "No retires la tarjeta mientras se escribe. ", "log_show": "Ver el detalle técnico", "log_hide": "Ocultar el detalle técnico",
        "waiting": "Los pasos principales han terminado. Esperando el final de: {t}.", "done_eyebrow": "Terminado", "done_title": "La instalación ha terminado",
        "done_esp": "Los archivos están listos para copiarse a la tarjeta SD del DMD.", "done_pi": "La tarjeta de la Raspberry Pi está lista.", "next": "¿Y ahora?",
        "next_esp": "Inserta la tarjeta SD del DMD en este PC y copia la carpeta preparada: el panel «Copiar a la tarjeta SD» te espera.",
        "next_pi": "Inserta la tarjeta en la Raspberry Pi y enciéndela. Termina de instalarse sola en 3 o 4 minutos y su pantalla muestra el asistente de configuración.",
        "skipped": "Pasos omitidos: {t}. Podrás repetirlos más tarde.", "copy": "Copiar a la tarjeta SD", "finish": "Terminar", "close": "Cerrar",
        "stop_eyebrow": "Detenida", "stop_title": "Instalación detenida",
        "stop_text": "No se copió nada a la tarjeta. Tu Recalbox no se modificó más allá de los scripts ya instalados. Puedes volver a empezar cuando quieras.",
        "fail_eyebrow": "Un problema", "fail_title": "La instalación se detuvo",
        "fail_text": "Un error inesperado interrumpió la instalación. El detalle técnico de abajo puede ayudar a entenderlo. Los archivos ya preparados se conservan.",
        "steps": {
            "prep": ("Preparar la carpeta de trabajo", "Preparo una carpeta temporal en tu PC y escribo en ella tus ajustes (idioma, primer arranque). Todavía no se escribe nada en la tarjeta.", "unos segundos"),
            "scripts": ("Instalar los scripts en tu Recalbox", "Estos pequeños scripts permiten que tu Recalbox hable con el DMD. Los copio por la red y luego transfiero las puntuaciones ya guardadas.", "≈ 1 min"),
            "read": ("Leer la lista de tus juegos", "Leo el catálogo de cada sistema de tu Recalbox. Es el paso más largo cuando tus juegos están en un NAS: no cierres la ventana.", "varios minutos"),
            "conv": ("Convertir las imágenes para el DMD", "Cada logo se redimensiona a los 128 × 32 puntos de la pantalla. Para un juego sin logo, creo una tarjeta con su nombre.", "varios minutos"),
            "cache": ("Construir los índices de juegos", "Estos índices permiten al DMD encontrar muy rápido la imagen de un juego.", "≈ 30 s"),
            "defaults": ("Descargar las imágenes por defecto", "Logos de sistemas y de géneros, en el idioma que elegiste.", "≈ 1 min"),
            "themes": ("Preparar los logos de los temas de Recalbox", "Preparo los logos de los temas que usa tu Recalbox.", "≈ 1 min"),
            "anim": ("Animaciones de arranque", "El logo Shan_ayA y las animaciones festivas, comprobadas tras la copia.", "≈ 30 s"),
            "gifs": ("Pack de GIF y lista de reproducción", "Termino el pack de GIF y construyo la lista por defecto: el DMD sabrá qué mostrar desde su primer arranque.", "≈ 1 min"),
            "final_esp": ("Preparar la copia a la tarjeta SD", "Últimas comprobaciones. Después copiarás la carpeta preparada a la tarjeta SD del DMD.", "≈ 30 s"),
            "final_pi": ("Copiar el contenido a la tarjeta de la Pi", "Copio todos los archivos a la tarjeta de la Raspberry Pi. No la retires.", "varios minutos"),
        },
        "bg": {"pack": ("Descargar el pack de GIF", "La descarga avanza en segundo plano durante los demás pasos."),
               "card": ("Escribir la tarjeta de la Raspberry Pi", "La tarjeta se escribe mientras se prepara el contenido. No la retires.")},
        "ch": {"device": "Dispositivo", "recalbox": "Recalbox", "imglang": "Idioma de las imágenes", "pack": "Pack de GIF", "gifs": "GIF propios", "yes": "sí", "no": "no", "later": "más tarde",
               "esp": "DMD ESP32", "pi": "Raspberry Pi", "not_installed": "scripts no instalados"},
    },
}

# poids (secondes approximatives) servant UNIQUEMENT au pourcentage global ; l'estimation du temps restant, elle, est extrapolee du temps ecoule
WEIGHT = {"prep": 5, "scripts": 40, "read": 180, "conv": 240, "cache": 20, "defaults": 60, "themes": 60, "anim": 20, "gifs": 60, "final_esp": 30, "final_pi": 90}

# type de progression emis par l'outil -> (etape, borne basse, borne haute) ; "@pack" = tache en parallele
KIND = {
    "stage_recalbox_scripts": ("scripts", 0.0, 0.3), "install_recalbox_scripts": ("scripts", 0.3, 0.8), "install_hiscore": ("scripts", 0.8, 1.0),
    "extraction": ("read", None, None), "extraction_imgs": ("read", 0.0, 1.0),
    "conversion": ("conv", 0.0, 1.0), "cache": ("cache", 0.0, 1.0),
    "download_defaults": ("defaults", 0.0, 0.7), "download_defaults_lang": ("defaults", 0.7, 1.0), "download_theme_logos": ("themes", 0.0, 1.0),
    "systems_cache": ("final", 0.0, 0.1), "copy_sd": ("final", 0.1, 1.0), "copy_sd_retry": ("final", 0.1, 1.0), "send_pi": ("final", 0.1, 1.0),
    "download_gif_pack": ("@pack", 0.0, 1.0),
}

GREEN, RED, INK_ON_GREEN = "#00d084", "#d6283c", "#06140d"


def _is_dark(color: str) -> bool:
    try:
        c = color.lstrip("#")
        r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
        return (0.299 * r + 0.587 * g + 0.114 * b) < 110
    except Exception:   # noqa: BLE001
        return False


def _mmss(s: float) -> str:
    s = max(0, int(s))
    return "%02d:%02d" % (s // 60, s % 60)


class Mode1Guide:
    """Panneau guide plaque sur `parent` (l'onglet Installation) pendant un Mode 1. `norb` = page « Sans Recalbox », `pi` = cible Raspberry Pi,
    `has_pack` = pack de GIF demande (tache en parallele), `choices` = [(libelle, valeur)] deja reponses par les questions (recapitulatif)."""

    def __init__(self, gui, parent, norb=False, pi=False, has_pack=False, choices=None, done_before=None):
        self.gui, self.parent, self.norb, self.pi = gui, parent, bool(norb), bool(pi)
        self.before = list(done_before or [])      # libelles des taches DEJA terminees pendant les questions (pack de GIF, GIF perso...)
        lang = "fr"
        try:
            lang = gui.lang_var.get()
        except Exception:   # noqa: BLE001
            pass
        self.t = T.get(lang, T["fr"])
        self.choices = list(choices or [])
        order = ["prep"]
        if not self.norb:
            order += ["scripts", "read", "conv", "cache", "defaults", "themes"]
        if not self.pi:
            order.append("anim")
        order += ["gifs", "final"]
        self.order = order
        self.st = {sid: {"state": "pending", "p": 0.0, "sub": "", "drawn": None} for sid in order}
        self.bgs = {}
        if has_pack:
            self.bgs["pack"] = {"state": "running", "p": 0.0, "sub": "", "drawn": None}
        if self.pi:
            self.bgs["card"] = {"state": "running", "p": 0.0, "sub": "", "drawn": None}
        self.cur = -1
        self.active = False
        self.phase = "run"          # run | done | stopped | failed
        self.t0 = time.time()
        self.logbuf = collections.deque(maxlen=400)
        self.show_log = False
        self._angle = 0
        self._spin_job = None
        self._clock_job = None
        self._spinners = []
        self.frame = None

    # ------------------------------------------------------------------ libelles
    def _step_tr(self, sid):
        key = ("final_pi" if self.pi else "final_esp") if sid == "final" else sid
        return self.t["steps"][key]

    def _colors(self):
        try:
            c = self.gui._theme_colors() or {}
        except Exception:   # noqa: BLE001
            c = {}
        bg = c.get("bg_main") or "#F3F3F3"
        fg = c.get("fg_text") or "#000000"
        dark = _is_dark(bg)
        return {"bg": bg, "fg": fg, "dark": dark,
                "panel": "#1c1c23" if dark else "#FFFFFF", "muted": "#a3a3b0" if dark else "#5d5d69", "soft": "#3a3a46" if dark else "#d6d6dc",
                "cur": "#3a3410" if dark else "#FFF2A8", "run": "#6aa5ff" if dark else "#1f6feb", "line": "#5a5a68" if dark else "#15151b",
                "warn": "#3a3410" if dark else "#FFF4C2", "ok": "#10301f" if dark else "#DFF7EA", "err": "#3a1a20" if dark else "#FDE3E6",
                "action": c.get("bg_button_action") or "#FFD400", "log_bg": "#0b0b0e", "log_fg": "#bfe3c9"}

    # ------------------------------------------------------------------ construction
    def start(self):
        self.col = self._colors()
        c = self.col
        self.frame = tk.Frame(self.parent, bg=c["bg"])
        # Le theme decoupe l'image de fond sur TOUS les cadres de la fenetre (_slice_widgets_later) et recolore les widgets (_walk_and_apply) : sans ces deux drapeaux, l'image
        # decorative transparait a travers le panneau (decalee des qu'une ligne change de taille). Le panneau garde ses propres couleurs, tirees du theme a sa creation.
        self.frame._no_bg_slice = True
        self.frame._theme_exempt = True
        self.frame.place(x=0, y=0, relwidth=1, relheight=1)
        self.frame.lift()
        self.frame.grid_columnconfigure(1, weight=1)
        self.frame.grid_rowconfigure(0, weight=1)
        rail = tk.Frame(self.frame, bg=c["panel"], bd=2, relief="solid", width=330)
        rail.grid(row=0, column=0, sticky="ns", padx=(10, 6), pady=10)
        rail.grid_propagate(False)
        rail.pack_propagate(False)
        tk.Label(rail, text=self.t["rail"].upper(), bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 9, "bold"), anchor="w").pack(fill="x", padx=10, pady=(10, 4))
        if self.choices:
            self._choices_open = False
            self._choices_btn = tk.Label(rail, text="", bg=c["panel"], fg=c["fg"] if not c["dark"] else "#ececf1", font=("TkDefaultFont", 10, "bold"), anchor="w", cursor="hand2")
            self._choices_btn.pack(fill="x", padx=10, pady=(0, 2))
            self._choices_btn.bind("<Button-1>", lambda e: self._toggle_choices())
            self._choices_body = tk.Frame(rail, bg=c["panel"])
            for k, v in self.choices:
                tk.Label(self._choices_body, text=f"{k} : {v}", bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 9), anchor="w", justify="left", wraplength=290).pack(fill="x", padx=18)
            self._update_choices_label()
        self.rows = {}
        steps_box = tk.Frame(rail, bg=c["panel"])
        steps_box.pack(fill="both", expand=True, padx=6, pady=(4, 6))
        if self.before:
            # taches terminees PENDANT les questions (telechargement du pack, copie des GIF perso...) : sans cette mention, leurs coches apparaissent « toutes seules » au lancement
            tk.Label(steps_box, text=self.t["before"].upper(), bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 8, "bold"), anchor="w").pack(fill="x", padx=4, pady=(0, 2))
            for i, label in enumerate(self.before):
                r = self._make_row(steps_box, label, parallel=False)
                self._draw_icon(r["cv"], "done")
                r["state"] = "done"
                self.rows["b%d" % i] = r
            tk.Frame(steps_box, bg=c["soft"], height=1).pack(fill="x", padx=4, pady=(4, 6))
        for sid in self.order:
            self.rows[sid] = self._make_row(steps_box, self._step_tr(sid)[0], parallel=False)
        for task in self.bgs:
            self.rows["@" + task] = self._make_row(steps_box, self.t["bg"][task][0], parallel=True)

        self.card = tk.Frame(self.frame, bg=c["panel"], bd=2, relief="solid")
        self.card.grid(row=0, column=1, sticky="nsew", padx=(6, 10), pady=10)
        inner = tk.Frame(self.card, bg=c["panel"])
        inner.pack(fill="both", expand=True, padx=18, pady=14)
        self.inner = inner
        self.eyebrow = tk.Label(inner, text="", bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 9, "bold"), anchor="w")
        self.eyebrow.pack(fill="x")
        self.title = tk.Label(inner, text="", bg=c["panel"], fg=c["fg"] if not c["dark"] else "#ececf1", font=("TkDefaultFont", 16, "bold"), anchor="w", justify="left")
        self.title.pack(fill="x", pady=(2, 6))
        self.hint = tk.Label(inner, text="", bg=c["panel"], fg=c["fg"] if not c["dark"] else "#ececf1", font=("TkDefaultFont", 10), anchor="w", justify="left")
        self.hint.pack(fill="x")
        self.bar = tk.Canvas(inner, height=24, bg=c["panel"], highlightthickness=2, highlightbackground=c["line"])
        self.sub = tk.Label(inner, text="", bg=c["panel"], fg=c["muted"], font=("Consolas", 9), anchor="w", justify="left")
        self.also = tk.Frame(inner, bg=c["panel"])
        self.also_rows = {}
        self.notice = tk.Label(inner, text="", bg=c["warn"], fg=c["fg"] if not c["dark"] else "#ececf1", font=("TkDefaultFont", 9), anchor="w", justify="left", bd=2, relief="solid", padx=8, pady=5)
        self.sumbox = tk.Frame(inner, bg=c["panel"])
        self.actions = tk.Frame(inner, bg=c["panel"])
        self.logbtn = tk.Label(inner, text="", bg=c["panel"], fg=c["run"], font=("TkDefaultFont", 10, "bold", "underline"), anchor="w", cursor="hand2")
        self.logbtn.bind("<Button-1>", lambda e: self._toggle_log())
        self.logtxt = tk.Text(inner, height=9, bg=c["log_bg"], fg=c["log_fg"], font=("Consolas", 8), wrap="word", bd=2, relief="solid", state="disabled")
        for w in (self.hint, self.title, self.notice):
            pass
        self.card.bind("<Configure>", self._on_card_size)
        self.active = True
        self.phase = "run"
        self._spin()
        self._tick_clock()
        self._render()

    def _make_row(self, parent, label, parallel):
        c = self.col
        row = tk.Frame(parent, bg=c["panel"])
        row.pack(fill="x", pady=0)
        top = tk.Frame(row, bg=c["panel"])
        top.pack(fill="x", padx=3, pady=2)
        cv = tk.Canvas(top, width=22, height=22, bg=c["panel"], highlightthickness=0)
        cv.pack(side="left")
        lab = tk.Label(top, text=label, bg=c["panel"], fg=c["fg"] if not c["dark"] else "#ececf1", font=("TkDefaultFont", 9, "bold"), anchor="w", justify="left", wraplength=230)
        lab.pack(side="left", fill="x", expand=True, padx=(8, 4))
        if parallel:
            tk.Label(top, text=self.t["parallel"].upper(), bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 7, "bold"), bd=1, relief="solid", padx=3).pack(side="right")
        sub = tk.Label(row, text="", bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 8), anchor="w")
        mini = tk.Canvas(row, height=5, bg=c["soft"], highlightthickness=0)
        return {"row": row, "top": top, "cv": cv, "lab": lab, "sub": sub, "mini": mini, "state": None, "shown": False}

    # ------------------------------------------------------------------ icones dessinees
    def _draw_icon(self, cv, state):
        c = self.col
        cv.delete("all")
        if cv in self._spinners:
            self._spinners.remove(cv)
        if state == "running":
            cv.create_oval(3, 3, 19, 19, outline=c["soft"], width=3)
            cv.create_arc(3, 3, 19, 19, start=self._angle, extent=100, style="arc", outline=c["run"], width=3, tags="arc")
            self._spinners.append(cv)
        elif state == "done":
            cv.create_oval(2, 2, 20, 20, fill=GREEN, outline=c["line"], width=1)
            cv.create_line(6, 11, 10, 15, 16, 7, fill=INK_ON_GREEN, width=3, capstyle="round", joinstyle="round")
        elif state == "error":
            cv.create_oval(2, 2, 20, 20, fill=RED, outline=c["line"], width=1)
            cv.create_line(7, 7, 15, 15, fill="#ffffff", width=3, capstyle="round")
            cv.create_line(15, 7, 7, 15, fill="#ffffff", width=3, capstyle="round")
        elif state == "skipped":
            cv.create_oval(3, 3, 19, 19, outline=c["muted"], width=2)
            cv.create_line(7, 11, 15, 11, fill=c["muted"], width=2)
        else:
            cv.create_oval(3, 3, 19, 19, outline=c["muted"], width=2, dash=(2, 3))

    def _spin(self):
        if not self.active:
            return
        self._angle = (self._angle - 28) % 360
        for cv in list(self._spinners):
            try:
                cv.itemconfigure("arc", start=self._angle)
            except tk.TclError:
                self._spinners.remove(cv)
        self._spin_job = self.frame.after(80, self._spin)

    def _tick_clock(self):
        if not self.active or self.phase != "run":
            return
        self._globals()
        self._clock_job = self.frame.after(1000, self._tick_clock)

    # ------------------------------------------------------------------ pilotage (appele depuis le thread de l'interface)
    def enter(self, sid):
        if not self.active or sid not in self.order or self.phase != "run":
            return
        idx = self.order.index(sid)
        if idx <= self.cur:
            return
        now = time.time()
        for i in range(0, idx):
            s = self.st[self.order[i]]
            if s["state"] == "running":
                s["state"], s["p"], s["t1"] = "done", 1.0, now
            elif s["state"] == "pending":
                s["state"] = "skipped"
        self.st[sid]["state"] = "running"
        self.st[sid]["t0"] = now
        self.cur = idx
        self._render()

    def progress(self, kind, idx, total, label=""):
        if not self.active or self.phase != "run":
            return
        m = KIND.get(kind)
        if not m:
            return
        sid, lo, hi = m
        total = max(int(total or 1), 1)
        frac = max(0.0, min(1.0, float(idx) / total))
        if sid == "@pack":
            b = self.bgs.get("pack")
            if b and b["state"] == "running":
                b["p"], b["sub"] = frac, "%d / %d" % (idx, total)
                self._render_light()
            return
        if sid == "final":
            sid = "final"
        if sid not in self.order:
            return
        i = self.order.index(sid)
        if i > self.cur:
            self.enter(sid)
        if i != self.cur:
            return
        s = self.st[sid]
        if lo is not None:
            s["p"] = max(s["p"], lo + (hi - lo) * frac) if sid != "read" else frac
        shown = str(label or "")
        if kind == "extraction":
            shown = shown.strip()
        elif kind not in ("extraction_imgs",):
            shown = ("%d / %d  %s" % (idx, total, shown)).strip()
        if len(shown) > 60:
            shown = shown[:59] + "…"
        if shown:
            s["sub"] = shown
        self._render_light()

    def bg(self, task, frac=None, state=None):
        b = self.bgs.get(task)
        if not b or not self.active:
            return
        if frac is not None:
            b["p"] = max(0.0, min(1.0, float(frac)))
            b["sub"] = "%d %%" % int(b["p"] * 100) if task == "card" else b["sub"]
        if state:
            b["state"] = state
            if state == "done":
                b["p"] = 1.0
        self._render()

    def mark(self, sid, state):
        """Fixe l'etat d'une etape (ex. « scripts » ignoree faute de Recalbox cible, ou en erreur si l'installation reseau est incomplete)."""
        if not self.active or sid not in self.st or state not in ("pending", "running", "done", "skipped", "error"):
            return
        self.st[sid]["state"] = state
        if state == "done":
            self.st[sid]["p"] = 1.0
        self._render()

    def add_log(self, line):
        self.logbuf.append(str(line).rstrip("\n"))
        if self.active and self.show_log and self.logtxt is not None:
            try:
                self.logtxt.configure(state="normal")
                self.logtxt.insert("end", str(line).rstrip("\n") + "\n")
                n = int(self.logtxt.index("end-1c").split(".")[0])
                if n > 400:
                    self.logtxt.delete("1.0", "%d.0" % (n - 400))
                self.logtxt.see("end")
                self.logtxt.configure(state="disabled")
            except tk.TclError:
                pass

    def finish(self, text="", notices=(), ok=True, on_copy=None):
        if not self.active:
            return
        now = time.time()
        for sid in self.order:
            s = self.st[sid]
            if s["state"] == "running":
                s["state"], s["p"], s["t1"] = "done", 1.0, now
            elif s["state"] == "pending":
                s["state"] = "skipped"
        for b in self.bgs.values():
            if b["state"] == "running":
                b["state"], b["p"] = ("done" if ok else "error"), 1.0
        self.phase = "done" if ok else "failed"
        self._final = {"text": text, "notices": list(notices), "on_copy": on_copy}
        self._render()
        # duree reelle de chaque etape, dans le journal : sert a caler les estimations affichees
        parts = ["%s %s" % (self._step_tr(sid)[0], _mmss(s["t1"] - s["t0"])) for sid, s in self.st.items() if s.get("t0") and s.get("t1")]
        try:
            self.gui._append_log("[GUI] Durées des étapes (total %s) : %s\n" % (_mmss(now - self.t0), " · ".join(parts)))
        except Exception:   # noqa: BLE001
            pass

    def stopped(self):
        if not self.active:
            return
        self.phase = "stopped"
        for s in self.st.values():
            if s["state"] == "running":
                s["state"] = "skipped"
        for b in self.bgs.values():
            if b["state"] == "running":
                b["state"] = "skipped"
        self._render()

    def failed(self, msg=""):
        if not self.active:
            return
        for s in self.st.values():
            if s["state"] == "running":
                s["state"] = "error"
        self.phase = "failed"
        self._final = {"text": msg, "notices": [], "on_copy": None}
        self.show_log = True
        self._render()
        self._fill_log()

    def close(self):
        self.active = False
        for job in (self._spin_job, self._clock_job):
            try:
                if job and self.frame is not None:
                    self.frame.after_cancel(job)
            except Exception:   # noqa: BLE001
                pass
        try:
            if self.frame is not None:
                self.frame.destroy()
        except tk.TclError:
            pass
        self.frame = None

    # ------------------------------------------------------------------ rendu
    def _toggle_choices(self):
        self._choices_open = not self._choices_open
        self._update_choices_label()

    def _update_choices_label(self):
        n = len(self.choices)
        self._choices_btn.configure(text=("▾ " if self._choices_open else "▸ ") + self.t["choices"].format(n=n))
        if self._choices_open:
            self._choices_body.pack(fill="x", after=self._choices_btn)
        else:
            self._choices_body.pack_forget()

    def _toggle_log(self):
        self.show_log = not self.show_log
        self._render()
        if self.show_log:
            self._fill_log()

    def _fill_log(self):
        """Recopie le tampon du journal dans le widget (a l'ouverture du detail ou apres un echec) ; ensuite add_log() ajoute au fil de l'eau."""
        try:
            self.logtxt.configure(state="normal")
            self.logtxt.delete("1.0", "end")
            self.logtxt.insert("end", "\n".join(self.logbuf) + ("\n" if self.logbuf else ""))
            self.logtxt.see("end")
            self.logtxt.configure(state="disabled")
        except tk.TclError:
            pass

    def _on_card_size(self, e=None):
        try:
            w = max(300, self.card.winfo_width() - 60)
            for lab in (self.title, self.hint, self.notice):
                lab.configure(wraplength=w)
            self.sub.configure(wraplength=w)
        except tk.TclError:
            pass

    def _pct(self):
        tot = done = 0.0
        for sid in self.order:
            w = WEIGHT.get("final_pi" if (sid == "final" and self.pi) else ("final_esp" if sid == "final" else sid), 20)
            tot += w
            s = self.st[sid]
            done += w * (1.0 if s["state"] in ("done", "skipped") else s["p"] if s["state"] == "running" else 0.0)
        return (done / tot) if tot else 0.0

    def _set_bar(self, frac, text=None):
        c = self.col
        cv = self.bar
        w = max(cv.winfo_width(), 50)
        cv.delete("all")
        cv.create_rectangle(0, 0, int(w * frac), 30, fill=GREEN, width=0)
        cv.create_text(w // 2, 12, text=text if text is not None else "%d %%" % int(frac * 100), fill=c["fg"] if not c["dark"] else "#ececf1", font=("TkDefaultFont", 9, "bold"))

    def _globals(self):
        """Barre et textes du cadre « Progression » du bas de la fenetre (reutilise tel quel, avec le Pause / Stop existants)."""
        g = self.gui
        pct = 1.0 if self.phase == "done" else self._pct()
        el = time.time() - self.t0
        rem = (" · " + self.t["remaining"].format(m=max(1, int(round(el * (1 - pct) / pct / 60.0))))) if (self.phase == "run" and pct >= 0.08 and pct < 0.995) else ""
        try:
            g.progress.configure(maximum=100, value=int(pct * 100))
            g.progress_pct_var.set("%d%%" % int(pct * 100))
            if self.phase == "run" and 0 <= self.cur < len(self.order):
                g.progress_var.set(self.t["glob"].format(i=self.cur + 1, n=len(self.order), t=self._step_tr(self.order[self.cur])[0]))
            elif self.phase == "done":
                g.progress_var.set(self.t["done_title"])
            elif self.phase == "stopped":
                g.progress_var.set(self.t["stop_title"])
            g.progress_sub_var.set(self.t["elapsed"].format(t=_mmss(el)) + rem)
        except Exception:   # noqa: BLE001
            pass
        try:
            self._set_bar(pct)
        except Exception:   # noqa: BLE001
            pass

    def _render_light(self):
        self._rows()
        self._card_main()
        self._globals()

    def _render(self):
        if not self.active:
            return
        self._rows()
        if self.phase == "run":
            self._card_main()
        else:
            self._card_end()
        self._globals()

    def _rows(self):
        c = self.col
        def one(key, state, p, sub, current):
            r = self.rows[key]
            if r["state"] != state:
                self._draw_icon(r["cv"], state)
                r["state"] = state
            bgc = c["cur"] if current else c["panel"]
            for w in (r["row"], r["top"], r["lab"], r["sub"]):
                w.configure(bg=bgc)
            r["cv"].configure(bg=bgc)
            quiet = state in ("pending", "skipped")
            r["lab"].configure(fg=(c["muted"] if quiet else (c["fg"] if not c["dark"] else "#ececf1")), font=("TkDefaultFont", 9, "normal" if quiet else "bold"))
            if state == "running":
                r["sub"].configure(text=sub)
                if not r["shown"]:
                    r["sub"].pack(fill="x", padx=(33, 4))
                    r["mini"].pack(fill="x", padx=(33, 6), pady=(1, 3))
                    r["shown"] = True
                mw = max(r["mini"].winfo_width(), 10)
                r["mini"].delete("all")
                r["mini"].create_rectangle(0, 0, int(mw * p), 5, fill=c["run"], width=0)
            elif r["shown"]:
                r["sub"].pack_forget()
                r["mini"].pack_forget()
                r["shown"] = False
        for i, sid in enumerate(self.order):
            s = self.st[sid]
            one(sid, s["state"], s["p"], s["sub"], i == self.cur and self.phase == "run")
        for task, b in self.bgs.items():
            one("@" + task, b["state"], b["p"], b["sub"], False)

    def _clear_card(self):
        for w in (self.bar, self.sub, self.also, self.notice, self.sumbox, self.actions, self.logbtn, self.logtxt):
            w.pack_forget()

    def _logtail(self):
        self.logbtn.configure(text=self.t["log_hide"] if self.show_log else self.t["log_show"])
        self.logbtn.pack(anchor="w", pady=(10, 2))
        if self.show_log:
            self.logtxt.pack(fill="both", expand=True)

    def _card_main(self):
        c = self.col
        self._clear_card()
        cur = self.order[self.cur] if 0 <= self.cur < len(self.order) else None
        if cur is None:
            self.eyebrow.configure(text="")
            self.title.configure(text=self.t["steps"]["prep"][0])
            self.hint.configure(text=self.t["steps"]["prep"][1])
            self.bar.pack(fill="x", pady=(12, 4))
            self._set_bar(0.0)
            self._tail_main()
            return
        label, hint, est = self._step_tr(cur)
        waiting = (cur == "final") and any(b["state"] == "running" for b in self.bgs.values())
        self.eyebrow.configure(text=(self.t["step_of"].format(i=self.cur + 1, n=len(self.order)) + " · " + est).upper())
        self.title.configure(text=label)
        s = self.st[cur]
        if waiting and s["p"] <= 0.0:
            t = [self.t["bg"][k][0].lower() for k, b in self.bgs.items() if b["state"] == "running"][0]
            self.hint.configure(text=self.t["waiting"].format(t=t))
        else:
            self.hint.configure(text=hint)
        self.bar.pack(fill="x", pady=(12, 4))
        self._set_bar(s["p"])
        self.sub.configure(text=s["sub"])
        self.sub.pack(fill="x")
        run = [k for k, b in self.bgs.items() if b["state"] == "running"]
        if run:
            self._fill_also(run)
            self.also.pack(fill="x", pady=(10, 0))
        self._tail_main()

    def _tail_main(self):
        note = (self.t["card_warn"] if (self.pi and self.bgs.get("card", {}).get("state") == "running") else "") + self.t["idle"]
        self.notice.configure(text=note, bg=self.col["warn"])
        self.notice.pack(fill="x", pady=(12, 0))
        self._logtail()
        self._on_card_size()

    def _fill_also(self, run):
        c = self.col
        for w in self.also.winfo_children():
            w.destroy()
        tk.Label(self.also, text=self.t["also"].upper(), bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 8, "bold"), anchor="w").pack(fill="x")
        for k in run:
            b = self.bgs[k]
            row = tk.Frame(self.also, bg=c["panel"])
            row.pack(fill="x", pady=2)
            tk.Label(row, text=self.t["bg"][k][0] + ("  —  " + b["sub"] if b["sub"] else ""), bg=c["panel"], fg=c["fg"] if not c["dark"] else "#ececf1", font=("TkDefaultFont", 9), anchor="w").pack(side="left")
            mini = tk.Canvas(row, width=150, height=6, bg=c["soft"], highlightthickness=0)
            mini.pack(side="right", padx=4)
            mini.create_rectangle(0, 0, int(150 * b["p"]), 6, fill=c["run"], width=0)

    def _card_end(self):
        c = self.col
        self._clear_card()
        fin = getattr(self, "_final", {"text": "", "notices": [], "on_copy": None})
        fg = c["fg"] if not c["dark"] else "#ececf1"
        for w in self.sumbox.winfo_children():
            w.destroy()
        if self.phase == "stopped":
            self.eyebrow.configure(text=self.t["stop_eyebrow"].upper())
            self.title.configure(text=self.t["stop_title"])
            self.hint.configure(text=self.t["stop_text"])
            self._buttons([(self.t["close"], self._close_clicked, True)])
            self._logtail()
            self._on_card_size()
            return
        if self.phase == "failed":
            self.eyebrow.configure(text=self.t["fail_eyebrow"].upper())
            self.title.configure(text=self.t["fail_title"])
            self.hint.configure(text=self.t["fail_text"])
            if fin.get("text"):
                self.notice.configure(text=str(fin["text"]), bg=c["err"])
                self.notice.pack(fill="x", pady=(10, 0))
            self._buttons([(self.t["close"], self._close_clicked, True)])
            self._logtail()
            self._on_card_size()
            return
        self.eyebrow.configure(text=self.t["done_eyebrow"].upper())
        self.title.configure(text=self.t["done_title"])
        self.hint.configure(text=self.t["done_pi"] if self.pi else self.t["done_esp"])
        # recapitulatif des etapes
        for sid in self.order:
            s = self.st[sid]
            line = tk.Frame(self.sumbox, bg=c["panel"])
            line.pack(fill="x", pady=1)
            cv = tk.Canvas(line, width=22, height=22, bg=c["panel"], highlightthickness=0)
            cv.pack(side="left")
            self._draw_icon(cv, "skipped" if s["state"] == "skipped" else ("error" if s["state"] == "error" else "done"))
            tk.Label(line, text=self._step_tr(sid)[0] + ("  (ignoré)" if s["state"] == "skipped" and self.t is T["fr"] else ""), bg=c["panel"], fg=fg, font=("TkDefaultFont", 10), anchor="w").pack(side="left", padx=8)
        self.sumbox.pack(fill="x", pady=(10, 4))
        skipped = [self._step_tr(sid)[0] for sid in self.order if self.st[sid]["state"] == "skipped"]
        notes = list(fin.get("notices") or [])
        if skipped:
            notes.append(self.t["skipped"].format(t=", ".join(skipped)))
        if notes:
            self.notice.configure(text="\n".join(notes), bg=c["warn"])
            self.notice.pack(fill="x", pady=(8, 0))
        self.sub.configure(text="")
        nxt = fin.get("text") or (self.t["next_pi"] if self.pi else self.t["next_esp"])
        self.sub.configure(text=self.t["next"] + "  " + nxt, font=("TkDefaultFont", 10), fg=fg, wraplength=max(300, self.card.winfo_width() - 60))
        self.sub.pack(fill="x", pady=(10, 0))
        btns = []
        if not self.pi and fin.get("on_copy") is not None:
            btns.append((self.t["copy"], lambda: self._copy_clicked(fin["on_copy"]), True))
        btns.append((self.t["finish"], self._close_clicked, not btns))
        self._buttons(btns)
        self._logtail()
        self._on_card_size()

    def _buttons(self, items):
        c = self.col
        for w in self.actions.winfo_children():
            w.destroy()
        for text, cmd, primary in items:
            tk.Button(self.actions, text=text, command=cmd, bg=GREEN if primary else c["action"], fg="#000000", bd=2, relief="solid", padx=14, pady=6,
                      font=("TkDefaultFont", 10, "bold")).pack(side="left", padx=(0, 8))
        self.actions.pack(fill="x", pady=(14, 0))

    def _copy_clicked(self, cb):
        self._close_clicked()
        try:
            cb()
        except Exception:   # noqa: BLE001
            pass

    def _close_clicked(self):
        self.close()
        try:
            self.gui._on_guide_closed()
        except Exception:   # noqa: BLE001
            pass
