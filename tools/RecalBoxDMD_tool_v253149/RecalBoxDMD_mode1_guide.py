# -*- coding: utf-8 -*-
# ============================================
# safe-modify — Historique des modifications
# ============================================
# Version actuelle : v6
#
# v6 - 2026-12-25 - safe-modify - ESP32 : questions « Firmware du DMD » puis « Carte microSD » en tete de liste (flash USB en 1re etape, GUI v212). Raspberry Pi inchange.
# v5 - 2026-12-14 - safe-modify - Ecran de fin : la mention « (ignore) » des etapes sautees n'existait qu'en francais ; ajoutee en anglais et en espagnol.
# v4 - 2026-12-14 - safe-modify - Ecran de fin : le 3e bouton (« Terminer (copier plus tard) ») etait coupe au bord de la carte ; les boutons restent sur une rangee, texte sur deux lignes si la largeur manque ; le recapitulatif passe sur deux colonnes si la hauteur manque (avis « etapes ignorees » : le lien du detail sortait de la carte).
# v3 - 2026-11-29 - safe-modify - PALIER C : run_inline rattache a la fenetre principale les boites natives (messagebox) ouvertes depuis un dialogue en ligne ; « Un instant… » reste affiche
#      jusqu'a l'apparition du dialogue (InlineDialog le masque) ; libelles « ignore », « N theme(s) », « aucun » (3 langues).
# v2 - 2026-11-29 - safe-modify - PALIER B : phase de QUESTIONS (open_questions / q / record / set_target / run_inline / begin_run / show_wait), doublure InlineDialog d'un Toplevel (les
#      dialogues existants s'affichent dans la carte), GuideCancelled (BaseException), liste des questions avec reponses, passage au traitement dans le meme panneau, « Deja fait pendant
#      vos reponses », durees des etapes dans le journal, echappe au decoupage / a la recoloration du theme.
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
        "q_of": "Question {i} sur {n}", "cancel": "Annuler l'installation", "wait": "Un instant…", "next_phase": "Ensuite : l'installation ({n} étapes)",
        "wait_playlist": "Ajoutez vos GIF dans l'onglet Playlist. L'installation reprend quand vous cliquez sur « Continuer ».",
        "q": {"flash": "Firmware du DMD", "roms": "Vos jeux", "systems": "Systèmes à traiter", "version": "Version de la Recalbox", "target": "Votre appareil", "desclang": "Langue de la description", "wifi": "Wi-Fi du DMD", "recalbox": "Votre Recalbox", "fallback": "Image de secours",
              "themes": "Thèmes de la Recalbox", "card_esp": "Carte microSD du DMD", "card_pi": "Carte du Raspberry Pi", "quotes": "Citations", "pack": "Pack de GIF", "gifs": "Vos GIF perso", "playlists": "Vos playlists"},
        "before": "Déjà fait pendant vos réponses", "pack_done": "Télécharger le pack de GIF", "gifs_done": "Ajouter vos GIF perso et leur playlist",
        "rail": "Installation", "choices": "Vos choix ({n})", "step_of": "Étape {i} sur {n}", "also": "En même temps", "parallel": "en parallèle", "done_meta": "terminé",
        "elapsed": "écoulé {t}", "remaining": "reste ≈ {m} min", "glob": "Étape {i} sur {n} — {t}", "idle": "Vous pouvez réduire la fenêtre. Fermer l'application interromprait l'installation.",
        "card_warn": "Ne retirez pas la carte pendant l'écriture. ", "log_show": "Voir le détail technique", "log_hide": "Masquer le détail technique",
        "waiting": "Les étapes principales sont faites. J'attends la fin de : {t}.", "copy_replace": "Copier (remplacer les fichiers existants)", "copy_keep": "Copier (garder les fichiers existants)", "later_copy": "Terminer (copier plus tard)", "skip_mark": "(ignoré)", "retry": "Réessayer",
        "copy_eyebrow": "Copie en cours", "copy_title": "Copie sur la carte microSD", "copy_hint": "Ne retirez pas la carte pendant la copie.", "copy_ready_title": "La carte microSD est prête",
        "copy_ready_hint": "Mettez la carte dans le DMD et allumez-le.", "copy_fail_title": "La copie n'a pas abouti", "copy_fail_hint": "Vérifiez que la carte est bien insérée, puis réessayez.",
        "copy_ok_text": "{n} fichier(s) copié(s) sur {d}.", "copy_nocard": "La carte {d} n'est plus détectée : réinsérez-la puis réessayez.", "copy_stopped": "Copie arrêtée.",
        "copy_partial": "{n} fichier(s) en échec sur {d}. Le détail technique indique lesquels.", "done_eyebrow": "Terminé", "done_title": "L'installation est terminée",
        "done_esp": "Les fichiers sont prêts à être copiés sur la carte microSD du DMD.", "done_pi": "La carte du Raspberry Pi est prête.", "next": "Et maintenant ?",
        "next_esp": "Vérifiez que la carte microSD choisie est dans ce PC, puis copiez le dossier préparé : choisissez ci-dessous comment traiter les fichiers déjà présents sur la carte.",
        "next_pi": "Insérez la carte dans le Raspberry Pi et branchez-le. Il finit de s'installer seul en 3 à 4 minutes, puis son écran affiche l'assistant de configuration.",
        "skipped": "Étapes ignorées : {t}. Vous pourrez les refaire plus tard.", "copy": "Copier sur la carte microSD", "finish": "Terminer", "close": "Fermer",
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
            "final_esp": ("Préparer la copie sur la carte microSD", "Dernières vérifications. Ensuite, vous copierez le dossier préparé sur la carte microSD du DMD.", "≈ 30 s"),
            "final_pi": ("Copier le contenu dans la carte du Pi", "Je copie tous les fichiers dans la carte du Raspberry Pi. Ne la retirez pas.", "plusieurs minutes"),
        },
        "bg": {"pack": ("Télécharger le pack de GIF", "Le téléchargement avance en arrière-plan pendant les autres étapes."),
               "card": ("Écrire la carte du Raspberry Pi", "La carte s'écrit pendant que le contenu se prépare. Ne la retirez pas.")},
        "ch": {"device": "Appareil", "recalbox": "Recalbox", "imglang": "Langue des images", "pack": "Pack de GIF", "gifs": "GIF perso", "yes": "oui", "no": "non", "later": "plus tard",
               "esp": "DMD ESP32", "pi": "Raspberry Pi", "not_installed": "scripts non installés", "skipped": "ignoré", "systems_n": "{n} système(s)", "gifs_n": "{n} dossier(s) de GIF", "playlists_n": "{n} playlist(s)", "default_img": "image du projet", "themes_n": "{n} thème(s)", "themes_none": "aucun"},
    },
    "en": {
        "q_of": "Question {i} of {n}", "cancel": "Cancel installation", "wait": "One moment…", "next_phase": "Next: the installation ({n} steps)",
        "wait_playlist": "Add your GIFs in the Playlist tab. The installation resumes when you click “Continue”.",
        "q": {"flash": "DMD firmware", "roms": "Your games", "systems": "Systems to process", "version": "Recalbox version", "target": "Your device", "desclang": "Description language", "wifi": "DMD Wi-Fi", "recalbox": "Your Recalbox", "fallback": "Fallback image",
              "themes": "Recalbox themes", "card_esp": "DMD microSD card", "card_pi": "Raspberry Pi card", "quotes": "Quotes", "pack": "GIF pack", "gifs": "Your custom GIFs", "playlists": "Your playlists"},
        "before": "Already done while you answered", "pack_done": "Download the GIF pack", "gifs_done": "Add your custom GIFs and their playlist",
        "rail": "Installation", "choices": "Your choices ({n})", "step_of": "Step {i} of {n}", "also": "At the same time", "parallel": "in parallel", "done_meta": "done",
        "elapsed": "elapsed {t}", "remaining": "about {m} min left", "glob": "Step {i} of {n} — {t}", "idle": "You can minimise the window. Closing the application would interrupt the installation.",
        "card_warn": "Do not remove the card while it is being written. ", "log_show": "Show technical details", "log_hide": "Hide technical details",
        "waiting": "The main steps are done. Waiting for: {t}.", "copy_replace": "Copy (replace existing files)", "copy_keep": "Copy (keep existing files)", "later_copy": "Finish (copy later)", "skip_mark": "(skipped)", "retry": "Try again",
        "copy_eyebrow": "Copying", "copy_title": "Copying to the microSD card", "copy_hint": "Do not remove the card during the copy.", "copy_ready_title": "The microSD card is ready",
        "copy_ready_hint": "Put the card in the DMD and switch it on.", "copy_fail_title": "The copy did not complete", "copy_fail_hint": "Check that the card is inserted, then try again.",
        "copy_ok_text": "{n} file(s) copied to {d}.", "copy_nocard": "Card {d} is no longer detected: re-insert it, then try again.", "copy_stopped": "Copy stopped.",
        "copy_partial": "{n} file(s) failed on {d}. The technical detail shows which.", "done_eyebrow": "Done", "done_title": "Installation finished",
        "done_esp": "The files are ready to be copied to the DMD's microSD card.", "done_pi": "The Raspberry Pi card is ready.", "next": "What now?",
        "next_esp": "Insert the DMD's microSD card into this PC, then copy the prepared folder: the “Copy to microSD card” panel is waiting for you.",
        "next_pi": "Insert the card into the Raspberry Pi and power it on. It finishes installing by itself in 3 to 4 minutes, then its screen shows the setup assistant.",
        "skipped": "Skipped steps: {t}. You can redo them later.", "copy": "Copy to microSD card", "finish": "Done", "close": "Close",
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
            "final_esp": ("Prepare the copy to the microSD card", "Final checks. Then you will copy the prepared folder to the DMD's microSD card.", "≈ 30 s"),
            "final_pi": ("Copy the content to the Pi's card", "I copy all the files to the Raspberry Pi's card. Do not remove it.", "several minutes"),
        },
        "bg": {"pack": ("Download the GIF pack", "The download runs in the background during the other steps."),
               "card": ("Write the Raspberry Pi card", "The card is written while the content is being prepared. Do not remove it.")},
        "ch": {"device": "Device", "recalbox": "Recalbox", "imglang": "Image language", "pack": "GIF pack", "gifs": "Custom GIFs", "yes": "yes", "no": "no", "later": "later",
               "esp": "ESP32 DMD", "pi": "Raspberry Pi", "not_installed": "scripts not installed", "skipped": "skipped", "systems_n": "{n} system(s)", "gifs_n": "{n} GIF folder(s)", "playlists_n": "{n} playlist(s)", "default_img": "project image", "themes_n": "{n} theme(s)", "themes_none": "none"},
    },
    "es": {
        "q_of": "Pregunta {i} de {n}", "cancel": "Cancelar la instalación", "wait": "Un momento…", "next_phase": "Después: la instalación ({n} pasos)",
        "wait_playlist": "Añade tus GIF en la pestaña Playlist. La instalación continúa cuando pulses «Continuar».",
        "q": {"flash": "Firmware del DMD", "roms": "Tus juegos", "systems": "Sistemas a procesar", "version": "Versión de Recalbox", "target": "Tu dispositivo", "desclang": "Idioma de la descripción", "wifi": "Wi-Fi del DMD", "recalbox": "Tu Recalbox", "fallback": "Imagen de reserva",
              "themes": "Temas de Recalbox", "card_esp": "Tarjeta microSD del DMD", "card_pi": "Tarjeta de la Raspberry Pi", "quotes": "Citas", "pack": "Pack de GIF", "gifs": "Tus GIF propios", "playlists": "Tus listas"},
        "before": "Ya hecho mientras respondías", "pack_done": "Descargar el pack de GIF", "gifs_done": "Añadir tus GIF propios y su lista",
        "rail": "Instalación", "choices": "Tus elecciones ({n})", "step_of": "Paso {i} de {n}", "also": "Al mismo tiempo", "parallel": "en paralelo", "done_meta": "hecho",
        "elapsed": "transcurrido {t}", "remaining": "quedan ≈ {m} min", "glob": "Paso {i} de {n} — {t}", "idle": "Puedes minimizar la ventana. Cerrar la aplicación interrumpiría la instalación.",
        "card_warn": "No retires la tarjeta mientras se escribe. ", "log_show": "Ver el detalle técnico", "log_hide": "Ocultar el detalle técnico",
        "waiting": "Los pasos principales han terminado. Esperando el final de: {t}.", "copy_replace": "Copiar (reemplazar los archivos existentes)", "copy_keep": "Copiar (conservar los archivos existentes)", "later_copy": "Terminar (copiar más tarde)", "skip_mark": "(omitido)", "retry": "Reintentar",
        "copy_eyebrow": "Copiando", "copy_title": "Copia en la tarjeta microSD", "copy_hint": "No retire la tarjeta durante la copia.", "copy_ready_title": "La tarjeta microSD está lista",
        "copy_ready_hint": "Ponga la tarjeta en el DMD y enciéndalo.", "copy_fail_title": "La copia no se completó", "copy_fail_hint": "Compruebe que la tarjeta está insertada y vuelva a intentarlo.",
        "copy_ok_text": "{n} archivo(s) copiado(s) en {d}.", "copy_nocard": "La tarjeta {d} ya no se detecta: vuelva a insertarla y reintente.", "copy_stopped": "Copia detenida.",
        "copy_partial": "{n} archivo(s) con error en {d}. El detalle técnico indica cuáles.", "done_eyebrow": "Terminado", "done_title": "La instalación ha terminado",
        "done_esp": "Los archivos están listos para copiarse a la tarjeta microSD del DMD.", "done_pi": "La tarjeta de la Raspberry Pi está lista.", "next": "¿Y ahora?",
        "next_esp": "Inserta la tarjeta microSD del DMD en este PC y copia la carpeta preparada: el panel «Copiar a la tarjeta microSD» te espera.",
        "next_pi": "Inserta la tarjeta en la Raspberry Pi y enciéndela. Termina de instalarse sola en 3 o 4 minutos y su pantalla muestra el asistente de configuración.",
        "skipped": "Pasos omitidos: {t}. Podrás repetirlos más tarde.", "copy": "Copiar a la tarjeta microSD", "finish": "Terminar", "close": "Cerrar",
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
            "final_esp": ("Preparar la copia a la tarjeta microSD", "Últimas comprobaciones. Después copiarás la carpeta preparada a la tarjeta microSD del DMD.", "≈ 30 s"),
            "final_pi": ("Copiar el contenido a la tarjeta de la Pi", "Copio todos los archivos a la tarjeta de la Raspberry Pi. No la retires.", "varios minutos"),
        },
        "bg": {"pack": ("Descargar el pack de GIF", "La descarga avanza en segundo plano durante los demás pasos."),
               "card": ("Escribir la tarjeta de la Raspberry Pi", "La tarjeta se escribe mientras se prepara el contenido. No la retires.")},
        "ch": {"device": "Dispositivo", "recalbox": "Recalbox", "imglang": "Idioma de las imágenes", "pack": "Pack de GIF", "gifs": "GIF propios", "yes": "sí", "no": "no", "later": "más tarde",
               "esp": "DMD ESP32", "pi": "Raspberry Pi", "not_installed": "scripts no instalados", "skipped": "omitido", "systems_n": "{n} sistema(s)", "gifs_n": "{n} carpeta(s) de GIF", "playlists_n": "{n} lista(s)", "default_img": "imagen del proyecto", "themes_n": "{n} tema(s)", "themes_none": "ninguno"},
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


class GuideCancelled(BaseException):
    """L'utilisateur a clique « Annuler l'installation » pendant une question : le GUI abandonne le Mode 1 comme si la fenetre avait ete fermee.
    BaseException (comme KeyboardInterrupt) : les « except Exception » du code existant autour de certaines questions (citations...) ne doivent pas l'avaler."""


class InlineDialog(tk.Frame):
    """Doublure d'un tk.Toplevel : les dialogues existants (oui/non, choix, information, appareil...) construisent leurs widgets dans `dlg` puis attendent `wait_window(dlg)`.
    Avec cette doublure, ils s'affichent DANS la carte du panneau, avec la meme mise en page et les memes boutons, sans reecrire un seul dialogue. destroy() les ferme."""

    def __init__(self, guide):
        tk.Frame.__init__(self, guide._inline_container, bg=guide.col["bg"])
        self._guide = guide
        self._proto = {}
        guide._inline_host = self
        try:
            guide._wait_lbl.pack_forget()          # « Un instant… » cede la place au dialogue
        except (tk.TclError, AttributeError):
            pass
        self.pack(fill="both", expand=True)

    # --- API Toplevel (sans objet dans un cadre)
    def title(self, text=None):
        if text is not None:
            self._guide._set_card_title(str(text))
        return ""

    def protocol(self, name=None, func=None):
        if func is not None:
            self._proto[name] = func
        return ""

    def transient(self, *a, **k):
        return ""

    def resizable(self, *a, **k):
        return ""

    def geometry(self, *a, **k):
        return ""

    def wm_geometry(self, *a, **k):
        return ""

    def attributes(self, *a, **k):
        return ""

    def minsize(self, *a, **k):
        return ""

    def maxsize(self, *a, **k):
        return ""

    def grab_set(self):
        return None

    def grab_release(self):
        return None

    def lift(self, *a, **k):
        return None

    def focus_force(self):
        try:
            self.focus_set()
        except tk.TclError:
            pass

    def deiconify(self):
        return None

    def withdraw(self):
        return None

    def iconbitmap(self, *a, **k):
        return ""

    def overrideredirect(self, *a, **k):
        return ""

    def state(self, *a, **k):
        return "normal"

    @property
    def footer(self):
        """Barre de boutons de la carte, HORS de la zone qui defile : un dialogue long y place ses boutons pour qu'ils restent toujours visibles."""
        return getattr(self._guide, "_footer", None)

    def destroy(self):
        g = self._guide
        try:
            for w in list(g._footer.winfo_children()):
                w.destroy()
        except (tk.TclError, AttributeError):
            pass
        try:
            tk.Frame.destroy(self)
        finally:
            if g._inline_host is self:
                g._inline_host = None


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
        self._init_steps(has_pack)
        self.cur = -1
        self.active = False
        self.phase = "run"          # ask | run | done | stopped | failed
        self.t0 = time.time()
        self.logbuf = collections.deque(maxlen=400)
        self.show_log = False
        self._angle = 0
        self._spin_job = None
        self._clock_job = None
        self._spinners = []
        self.frame = None
        # --- questions DANS le panneau (palier B)
        self.answers = []                 # [(libelle de la question, reponse)] -> recapitulatif « Vos choix » de la phase de traitement
        self.qlist, self.qst = [], {}
        self._qid = None
        self._cancelled = False
        self._inline_on = False
        self._inline_host = None          # InlineDialog actuellement affiche
        self._inline_container = None

    def _init_steps(self, has_pack):
        """Etapes du traitement et taches en parallele selon la page (Avec / Sans Recalbox) et la cible (ESP32 / Pi)."""
        order = self._order_for()
        self.order = order
        self.st = {sid: {"state": "pending", "p": 0.0, "sub": "", "drawn": None} for sid in order}
        self.bgs = {}
        if has_pack:
            self.bgs["pack"] = {"state": "running", "p": 0.0, "sub": "", "drawn": None}
        if self.pi:
            self.bgs["card"] = {"state": "running", "p": 0.0, "sub": "", "drawn": None}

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
    def _ensure_frame(self):
        """Cree (une fois) le cadre qui recouvre l'onglet Installation, pour les deux phases (questions puis traitement)."""
        if self.frame is not None:
            return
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

    def start(self):
        """Phase de TRAITEMENT d'emblee (sans phase de questions dans le panneau : tests, repli)."""
        self._ensure_frame()
        self._build_run_ui()
        self.active = True
        self.phase = "run"
        self._spin()
        self._tick_clock()
        self._render()

    def _build_run_ui(self):
        c = self.col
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
        self._main_sig = None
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
        self.sub = tk.Label(inner, text="", bg=c["panel"], fg=c["muted"], font=("Consolas", 9), anchor="nw", justify="left", height=2)      # hauteur fixe (2 lignes) : un nom plus long ne decale plus ce qui suit
        self.also = tk.Frame(inner, bg=c["panel"])
        self.also_rows = {}
        self.notice = tk.Label(inner, text="", bg=c["warn"], fg=c["fg"] if not c["dark"] else "#ececf1", font=("TkDefaultFont", 9), anchor="w", justify="left", bd=2, relief="solid", padx=8, pady=5)
        self.sumbox = tk.Frame(inner, bg=c["panel"])
        self.actions = tk.Frame(inner, bg=c["panel"])
        self.actions.bind("<Configure>", self._flow_buttons)
        self.logbtn = tk.Label(inner, text="", bg=c["panel"], fg=c["run"], font=("TkDefaultFont", 10, "bold", "underline"), anchor="w", cursor="hand2")
        self.logbtn.bind("<Button-1>", lambda e: self._toggle_log())
        self.logtxt = tk.Text(inner, height=9, bg=c["log_bg"], fg=c["log_fg"], font=("Consolas", 8), wrap="word", bd=2, relief="solid", state="disabled")
        for w in (self.hint, self.title, self.notice):
            pass
        self.card.bind("<Configure>", self._on_card_size)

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
        elif state == "current":      # question en cours : c'est a l'utilisateur d'agir (pas de spinner)
            cv.create_oval(2, 2, 20, 20, fill=c["action"], outline=c["line"], width=1)
            cv.create_oval(8, 8, 14, 14, fill=c["line"], outline=c["line"])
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

    # ------------------------------------------------------------------ PALIER B : les questions DANS le panneau
    def _qlabel(self, qid):
        if qid == "card":
            return self.t["q"]["card_pi" if self.pi else "card_esp"]
        return self.t["q"].get(qid, str(qid))

    def _build_qlist(self):
        q = []
        if not getattr(self.gui, "_home_target_chosen", False):
            q.append("target")          # v225 : appareil deja choisi sur l'accueil -> pas de question
        if not self.pi:
            q += ["flash", "card"]      # ESP32 : firmware par USB puis carte microSD AVANT tout le reste (GUI v212)
        if not self.norb:
            q += ["roms", "systems", "version"]       # v224 : dossier des jeux, systemes, version Recalbox (page Avec une Recalbox)
        if not self.norb:
            q.append("desclang")
        if not self.pi:
            q.append("wifi")             # Wi-Fi du DMD : cible ESP32 seulement
        if not self.norb:
            q += ["recalbox", "fallback", "themes"]
        if self.pi:
            q.append("card")
        q += ["quotes", "pack", "gifs", "playlists"]
        return q

    def _order_for(self):
        order = ["prep"]
        if not self.norb:
            order += ["scripts", "read", "conv", "cache", "defaults", "themes"]
        if not self.pi:
            order.append("anim")
        return order + ["gifs", "final"]

    def open_questions(self):
        """Phase des QUESTIONS : le panneau recouvre l'onglet des le debut ; chaque question s'affiche dans la carte (run_inline), la liste de gauche montre ou on en est."""
        self._ensure_frame()
        self.phase = "ask"
        self.active = True
        self.qlist = self._build_qlist()
        self.qst = {k: {"state": "pending", "answer": ""} for k in self.qlist}
        self._qid = None
        self._build_ask_ui()
        self._spin()
        self._render_ask()

    def _build_ask_ui(self):
        c = self.col
        for w in list(self.frame.winfo_children()):
            w.destroy()
        self._spinners = []
        fg = c["fg"] if not c["dark"] else "#ececf1"
        rail = tk.Frame(self.frame, bg=c["panel"], bd=2, relief="solid", width=330)
        rail.grid(row=0, column=0, sticky="ns", padx=(10, 6), pady=10)
        rail.grid_propagate(False)
        rail.pack_propagate(False)
        tk.Label(rail, text=self.t["rail"].upper(), bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 9, "bold"), anchor="w").pack(fill="x", padx=10, pady=(10, 4))
        self._qrail = tk.Frame(rail, bg=c["panel"])
        self._qrail.pack(fill="both", expand=True, padx=6, pady=(4, 6))
        # carte : les dialogues existants construisent leurs widgets avec la couleur de FOND DU THEME : la carte l'adopte pour que rien ne jure
        self.card = tk.Frame(self.frame, bg=c["bg"], bd=2, relief="solid")
        self.card.grid(row=0, column=1, sticky="nsew", padx=(6, 10), pady=10)
        inner = tk.Frame(self.card, bg=c["bg"])
        inner.pack(fill="both", expand=True, padx=18, pady=14)
        self.q_eyebrow = tk.Label(inner, text="", bg=c["bg"], fg=c["muted"], font=("TkDefaultFont", 9, "bold"), anchor="w")
        self.q_eyebrow.pack(fill="x")
        self.q_title = tk.Label(inner, text="", bg=c["bg"], fg=fg, font=("TkDefaultFont", 16, "bold"), anchor="w", justify="left")
        self.q_title.pack(fill="x", pady=(2, 6))
        self.cancel_lbl = tk.Label(inner, text=self.t["cancel"], bg=c["bg"], fg=c["muted"], font=("TkDefaultFont", 9, "underline"), anchor="w", cursor="hand2")
        self.cancel_lbl.pack(side="bottom", anchor="w", pady=(8, 0))
        self.cancel_lbl.bind("<Button-1>", lambda e: self._cancel_clicked())
        self._footer = tk.Frame(inner, bg=c["bg"])          # boutons d'un dialogue long : hors de la zone qui defile
        self._footer.pack(side="bottom", fill="x")
        host = tk.Frame(inner, bg=c["bg"])
        host.pack(fill="both", expand=True, pady=(6, 0))
        self._host_cv = tk.Canvas(host, bg=c["bg"], highlightthickness=0)
        self._host_sb = tk.Scrollbar(host, orient="vertical", command=self._host_cv.yview)
        self._host_cv.configure(yscrollcommand=self._host_sb.set)
        self._host_cv.pack(side="left", fill="both", expand=True)
        self._inline_container = tk.Frame(self._host_cv, bg=c["bg"])
        self._host_win = self._host_cv.create_window((0, 0), window=self._inline_container, anchor="nw")
        self._inline_container.bind("<Configure>", self._on_host_inner)
        self._host_cv.bind("<Configure>", self._on_host_canvas)
        self._wait_lbl = tk.Label(self._inline_container, text=self.t["wait"], bg=c["bg"], fg=c["muted"], font=("TkDefaultFont", 11), anchor="w")
        self._wait_lbl.pack(anchor="w", pady=20)

    def _on_host_inner(self, e=None):
        try:
            self._host_cv.configure(scrollregion=self._host_cv.bbox("all"))
            if self._inline_container.winfo_reqheight() > self._host_cv.winfo_height() + 2:
                if not self._host_sb.winfo_ismapped():
                    self._host_sb.pack(side="right", fill="y")
            elif self._host_sb.winfo_ismapped():
                self._host_sb.pack_forget()
        except tk.TclError:
            pass

    def _on_host_canvas(self, e):
        try:
            self._host_cv.itemconfigure(self._host_win, width=e.width)
            self._on_host_inner()
        except tk.TclError:
            pass

    def _set_card_title(self, text):
        try:
            self.q_title.configure(text=text)
        except (tk.TclError, AttributeError):
            pass

    def _render_ask(self):
        if not self.active or self.phase != "ask":
            return
        c = self.col
        fg = c["fg"] if not c["dark"] else "#ececf1"
        for w in self._qrail.winfo_children():
            w.destroy()
        for qid in self.qlist:
            s = self.qst[qid]
            row = tk.Frame(self._qrail, bg=c["cur"] if s["state"] == "running" else c["panel"])
            row.pack(fill="x")
            top = tk.Frame(row, bg=row.cget("bg"))
            top.pack(fill="x", padx=3, pady=2)
            cv = tk.Canvas(top, width=22, height=22, bg=row.cget("bg"), highlightthickness=0)
            cv.pack(side="left")
            self._draw_icon(cv, "current" if s["state"] == "running" else s["state"])
            quiet = s["state"] in ("pending", "skipped")
            tk.Label(top, text=self._qlabel(qid), bg=row.cget("bg"), fg=(c["muted"] if quiet else fg), font=("TkDefaultFont", 9, "normal" if quiet else "bold"),
                     anchor="w", justify="left", wraplength=230).pack(side="left", fill="x", expand=True, padx=(8, 4))
            if s["answer"] and s["state"] in ("done", "running"):
                tk.Label(row, text=s["answer"], bg=row.cget("bg"), fg=c["muted"], font=("TkDefaultFont", 8), anchor="w", justify="left", wraplength=250).pack(fill="x", padx=(33, 4), pady=(0, 2))
        tk.Frame(self._qrail, bg=c["soft"], height=1).pack(fill="x", padx=4, pady=(8, 6))
        tk.Label(self._qrail, text=self.t["next_phase"].format(n=len(self._order_for())), bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 9), anchor="w", justify="left",
                 wraplength=290).pack(fill="x", padx=6)
        if self._qid in self.qlist:
            self.q_eyebrow.configure(text=self.t["q_of"].format(i=self.qlist.index(self._qid) + 1, n=len(self.qlist)).upper())

    def q(self, qid):
        """Annonce la question qui va etre posee (les precedentes restees sans reponse sont ignorees : ex. Wi-Fi sur une cible Pi)."""
        if self.phase != "ask" or qid not in self.qst:
            return
        i = self.qlist.index(qid)
        for j in range(i):
            s = self.qst[self.qlist[j]]
            if s["state"] == "running":
                s["state"] = "done"
            elif s["state"] == "pending":
                s["state"] = "skipped"
        self.qst[qid]["state"] = "running"
        self._qid = qid
        self._render_ask()

    def set_target(self, pi):
        """La cible est connue : la liste des questions s'ajuste (pas de question Wi-Fi pour un Raspberry Pi)."""
        self.pi = bool(pi)
        if self.phase != "ask":
            return
        new = self._build_qlist()
        self.qst = {k: self.qst.get(k, {"state": "pending", "answer": ""}) for k in new}
        self.qlist = new
        self._render_ask()

    def record(self, answer):
        """Reponse donnee a la question courante : affichee sous sa ligne, puis reprise dans « Vos choix »."""
        if answer is None or self.phase != "ask":
            return
        qid = self._qid
        if qid in self.qst:
            self.qst[qid]["answer"] = str(answer)
            label = self._qlabel(qid)
            self.answers = [a for a in self.answers if a[0] != label] + [(label, str(answer))]
        self._render_ask()

    def show_wait(self, text=None):
        """Carte d'attente (ex. pendant que l'utilisateur ajoute ses GIF dans l'onglet Playlist)."""
        if self.phase != "ask":
            return
        try:
            self._wait_lbl.configure(text=text or self.t["wait"])
            self._wait_lbl.pack(anchor="w", pady=20)
        except (tk.TclError, AttributeError):
            pass

    def _cancel_clicked(self):
        self._cancelled = True
        host = self._inline_host
        if host is not None:
            try:
                host.destroy()
            except tk.TclError:
                pass

    def consume_cancel(self):
        if self._cancelled:
            self._cancelled = False
            raise GuideCancelled()

    def run_inline(self, fn, fmt=None):
        """Execute `fn` (un dialogue existant) en faisant apparaitre son tk.Toplevel DANS la carte. Un seul dialogue en ligne a la fois ; toute autre fenetre creee pendant ce
        temps (galerie, citations...) reste une vraie fenetre. fmt(resultat) -> texte de la reponse a afficher / garder, ou None."""
        self.consume_cancel()
        if self.phase != "ask" or self._inline_on or self._inline_container is None:
            return fn()
        gui = self.gui
        orig = tk.Toplevel
        guide = self

        def factory(master=None, *a, **kw):
            if guide._inline_host is not None or master is not gui.root:
                return orig(master, *a, **kw)
            return InlineDialog(guide)

        # les boites natives (messagebox) recoivent parent=<le dialogue> : une doublure n'est pas une fenetre de premier niveau, on les rattache a la fenetre principale
        from tkinter import messagebox as _mb
        orig_show = _mb._show

        def show(title=None, message=None, _icon=None, _type=None, **options):
            if isinstance(options.get("parent"), InlineDialog):
                options["parent"] = gui.root
            return orig_show(title, message, _icon, _type, **options)

        self._inline_on = True
        tk.Toplevel = factory
        _mb._show = show
        try:
            res = fn()
        finally:
            tk.Toplevel = orig
            _mb._show = orig_show
            self._inline_on = False
            if self.active and self.phase == "ask":
                self.show_wait()
        self.consume_cancel()
        if fmt is not None:
            try:
                self.record(fmt(res))
            except Exception:   # noqa: BLE001
                pass
        return res

    def begin_run(self, pi=None, has_pack=False, choices=None, done_before=None):
        """Fin des questions, debut du traitement : la liste des etapes remplace celle des questions ; les reponses donnees ici alimentent « Vos choix »."""
        self.consume_cancel()
        if pi is not None:
            self.pi = bool(pi)
        self.before = list(done_before or [])
        known = {a[0] for a in self.answers}
        self.choices = list(self.answers) + [c for c in (choices or []) if c[0] not in known]
        self._init_steps(has_pack)
        self.cur = -1
        self.t0 = time.time()
        self.phase = "run"
        for job in (self._spin_job, self._clock_job):
            try:
                if job and self.frame is not None:
                    self.frame.after_cancel(job)
            except Exception:   # noqa: BLE001
                pass
        self._inline_container = None
        for w in list(self.frame.winfo_children()):
            w.destroy()
        self._build_run_ui()
        self.active = True
        self._spin()
        self._tick_clock()
        self._render()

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
        if self.active and self.phase == "copy":
            if kind == "copy_sd":
                total = max(int(total or 1), 1)
                frac = max(0.0, min(1.0, float(idx) / total))
                shown = ("%d / %d  %s" % (idx, total, label or "")).strip()
                if len(shown) > 60:
                    shown = shown[:59] + "…"
                try:
                    self._set_bar(frac)
                    self.sub.configure(text=shown)
                    self.gui.progress.configure(maximum=100, value=int(frac * 100))
                    self.gui.progress_pct_var.set("%d%%" % int(frac * 100))
                except Exception:   # noqa: BLE001
                    pass
            return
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
            self._fit_summary()
        except tk.TclError:
            pass

    def _fit_summary(self):
        """Ecran de fin : une colonne tant que tout tient dans la carte, deux sinon (sans quoi le bas de la carte, dont le lien du detail, est coupe)."""
        if self.phase not in ("done", "failed", "stopped") or not self.sumbox.winfo_manager():
            return
        lines = self.sumbox.winfo_children()
        for cols in (1, 2):
            rows = max(1, (len(lines) + cols - 1) // cols)
            for i, line in enumerate(lines):
                line.grid(row=i % rows, column=i // rows, sticky="w", pady=1, padx=(0, 12))
            self.inner.update_idletasks()
            if self.inner.winfo_reqheight() <= self.inner.winfo_height():
                break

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

    def _logtail(self, same=False):
        self.logbtn.configure(text=self.t["log_hide"] if self.show_log else self.t["log_show"])
        if same:
            return
        self.logbtn.pack(anchor="w", pady=(10, 2))
        if self.show_log:
            self.logtxt.pack(fill="both", expand=True)

    def _card_main(self):
        c = self.col
        cur = self.order[self.cur] if 0 <= self.cur < len(self.order) else None
        if cur is None:
            self._clear_card()
            self.eyebrow.configure(text="")
            self.title.configure(text=self.t["steps"]["prep"][0])
            self.hint.configure(text=self.t["steps"]["prep"][1])
            self.bar.pack(fill="x", pady=(12, 4))
            self._set_bar(0.0)
            self._tail_main()
            return
        run = [k for k, b in self.bgs.items() if b["state"] == "running"]
        # v235 : la mise en page n'est refaite que si sa STRUCTURE change (etape, taches en parallele, journal) ; a chaque image copiee on ne met a jour que les textes et la barre :
        # avant, chaque mise a jour demontait puis remontait toute la carte et les textes « sautillaient »
        sig = (cur, tuple(run), self.show_log, bool(self.pi and self.bgs.get("card", {}).get("state") == "running"))
        same = sig == getattr(self, "_main_sig", None)
        if not same:
            self._clear_card()
        self._main_sig = sig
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
        if not same:
            self.bar.pack(fill="x", pady=(12, 4))
        self._set_bar(s["p"])
        self.sub.configure(text=s["sub"])
        if not same:
            self.sub.pack(fill="x")
        if run:
            self._fill_also(run, same)
            if not same:
                self.also.pack(fill="x", pady=(10, 0))
        self._tail_main(same)

    def _tail_main(self, same=False):
        note = (self.t["card_warn"] if (self.pi and self.bgs.get("card", {}).get("state") == "running") else "") + self.t["idle"]
        self.notice.configure(text=note, bg=self.col["warn"])
        if not same:
            self.notice.pack(fill="x", pady=(12, 0))
        self._logtail(same)
        if not same:
            self._on_card_size()

    def _fill_also(self, run, same=False):
        c = self.col
        if not same or set(self.also_rows) != set(run):
            for w in self.also.winfo_children():
                w.destroy()
            self.also_rows = {}
            tk.Label(self.also, text=self.t["also"].upper(), bg=c["panel"], fg=c["muted"], font=("TkDefaultFont", 8, "bold"), anchor="w").pack(fill="x")
            for k in run:
                row = tk.Frame(self.also, bg=c["panel"])
                row.pack(fill="x", pady=2)
                lab = tk.Label(row, text="", bg=c["panel"], fg=c["fg"] if not c["dark"] else "#ececf1", font=("TkDefaultFont", 9), anchor="w", width=46)      # largeur fixe : le texte ne pousse plus la barre
                lab.pack(side="left")
                mini = tk.Canvas(row, width=150, height=6, bg=c["soft"], highlightthickness=0)
                mini.pack(side="right", padx=4)
                self.also_rows[k] = (lab, mini)
        for k in run:
            b = self.bgs[k]
            lab, mini = self.also_rows[k]
            txt = self.t["bg"][k][0] + ("  —  " + b["sub"] if b["sub"] else "")
            lab.configure(text=txt if len(txt) <= 60 else txt[:59] + "…")
            mini.delete("all")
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
            line.grid(row=len(self.sumbox.winfo_children()) - 1, column=0, sticky="w", pady=1, padx=(0, 12))
            cv = tk.Canvas(line, width=22, height=22, bg=c["panel"], highlightthickness=0)
            cv.pack(side="left")
            self._draw_icon(cv, "skipped" if s["state"] == "skipped" else ("error" if s["state"] == "error" else "done"))
            tk.Label(line, text=self._step_tr(sid)[0] + ("  " + self.t["skip_mark"] if s["state"] == "skipped" else ""), bg=c["panel"], fg=fg, font=("TkDefaultFont", 10), anchor="w").pack(side="left", padx=8)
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
        cr = getattr(self, "_copy_result", None)
        if cr is not None:
            # une copie vient d'avoir lieu (ou d'echouer) : on reste dans le panneau
            if cr["ok"]:
                self.eyebrow.configure(text=self.t["done_eyebrow"].upper())
                self.title.configure(text=self.t["copy_ready_title"])
                self.hint.configure(text=self.t["copy_ready_hint"])
                self.sub.configure(text=cr["text"], font=("TkDefaultFont", 10), fg=fg, wraplength=max(300, self.card.winfo_width() - 60))
                btns.append((self.t["finish"], self._close_clicked, True))
            else:
                self.eyebrow.configure(text=self.t["fail_eyebrow"].upper())
                self.title.configure(text=self.t["copy_fail_title"])
                self.hint.configure(text=self.t["copy_fail_hint"])
                self.notice.configure(text=cr["text"], bg=c["err"])
                self.notice.pack(fill="x", pady=(8, 0))
                btns.append((self.t["copy_replace"], lambda: self._start_copy(True), True))
                btns.append((self.t["copy_keep"], lambda: self._start_copy(False), False))
                btns.append((self.t["later_copy"], self._close_clicked, False))
        elif not self.pi and fin.get("on_copy") is not None:
            btns.append((self.t["copy_replace"], lambda: self._start_copy(True), True))
            btns.append((self.t["copy_keep"], lambda: self._start_copy(False), False))
            btns.append((self.t["later_copy"], self._close_clicked, False))
        else:
            btns.append((self.t["finish"], self._close_clicked, True))
        self._buttons(btns)
        self._logtail()
        self._on_card_size()

    def _start_copy(self, overwrite):
        """v238 : la copie vers la carte microSD se fait DANS le panneau (avant, elle fermait le panneau et renvoyait a l'ancien formulaire du Mode 1)."""
        self._copy_result = None
        self.phase = "copy"
        c = self.col
        self._clear_card()
        self.eyebrow.configure(text=self.t["copy_eyebrow"].upper())
        self.title.configure(text=self.t["copy_title"])
        self.hint.configure(text=self.t["copy_hint"])
        self.bar.pack(fill="x", pady=(12, 4))
        self._set_bar(0.0)
        self.sub.configure(text="", font=("Consolas", 9), fg=c["muted"])
        self.sub.pack(fill="x")
        self._actions_clear()
        self._on_card_size()
        try:
            self.gui._guide_copy_to_sd(bool(overwrite))
        except Exception as e:   # noqa: BLE001
            self.copy_done(False, "%s: %s" % (type(e).__name__, e))

    def _actions_clear(self):
        for w in self.actions.winfo_children():
            w.destroy()
        self.actions.pack_forget()

    def copy_done(self, ok, text):
        """Fin de la copie (appele depuis l'interface) : la carte « Terminé » se redessine avec le resultat."""
        if not self.active:
            return
        self._copy_result = {"ok": bool(ok), "text": str(text)}
        self.phase = "done"
        self._render()

    def _buttons(self, items):
        c = self.col
        for w in self.actions.winfo_children():
            w.destroy()
        for text, cmd, primary in items:
            tk.Button(self.actions, text=text, command=cmd, bg=GREEN if primary else c["action"], fg="#000000", bd=2, relief="solid", padx=14, pady=6,
                      font=("TkDefaultFont", 10, "bold"))
        self.actions.pack(fill="x", pady=(14, 0))
        self._flow_buttons()

    def _flow_buttons(self, e=None):
        """Boutons de la carte sur UNE rangee : quand la largeur manque, leur texte passe sur deux lignes (le 3e depassait de la carte ; une 2e rangee poussait le lien du detail hors de l'ecran)."""
        try:
            bs = self.actions.winfo_children()
            if not bs:
                return
            for b in bs:
                b.configure(wraplength=0)
            self.actions.update_idletasks()
            wmax = self.actions.winfo_width()
            if wmax <= 1:
                wmax = max(300, self.card.winfo_width() - 40)
            gap = 8
            widths = [b.winfo_reqwidth() for b in bs]
            if sum(widths) + gap * (len(bs) - 1) > wmax:
                # les boutons deja plus etroits qu'une part egale gardent leur largeur, les autres se partagent le reste
                room, todo = wmax - gap * (len(bs) - 1), list(range(len(bs)))
                while todo and any(widths[i] <= room // len(todo) for i in todo):
                    for i in [i for i in todo if widths[i] <= room // len(todo)]:
                        room -= widths[i]
                        todo.remove(i)
                for i in todo:
                    widths[i] = room // len(todo)
                    bs[i].configure(wraplength=max(60, widths[i] - 2 * (14 + 4)))
                self.actions.update_idletasks()
            height = max(b.winfo_reqheight() for b in bs)
            x = 0
            for b, w in zip(bs, widths):
                b.place(x=x, y=0, width=w, height=height)
                x += w + gap
            self.actions.configure(height=height)
        except tk.TclError:
            pass

    def _close_clicked(self):
        self.close()
        try:
            self.gui._on_guide_closed()
        except Exception:   # noqa: BLE001
            pass
