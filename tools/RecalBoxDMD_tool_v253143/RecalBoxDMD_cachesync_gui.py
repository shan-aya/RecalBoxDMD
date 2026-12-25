# -*- coding: utf-8 -*-
# ============================================
# safe-modify -- Historique des modifications
# ============================================
# Version actuelle : v1
#
# v1 -- 2026-12-24 -- Creation : panneaux des Modes 22 (ajouter / mettre a jour / retirer une console, caches mis a jour et non remplaces, avec
#      extraction + conversion + copie vers la carte ou le Raspberry Pi) et 23 (nettoyage : remet les caches en accord avec le contenu reel de la carte
#      ou du Pi), plus le controle d'information affiche a la fin des modes isoles 3 a 7. La logique est dans RecalBoxDMD_cachesync.py (testee sans fenetre).
# ============================================
from __future__ import annotations

import shutil
import tempfile
import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk
from typing import Optional

import RecalBoxDMD_cachesync as cs
import RecalBoxDMD_prefs as prefs

# ─────────────────────────────────────────────────────────────────────────────
#  Textes (FR / EN / ES)
# ─────────────────────────────────────────────────────────────────────────────

TITLES = {
    "fr": {"22": "MODE 22 — Retirer une console", "23": "MODE 23 — Nettoyage des caches"},
    "en": {"22": "MODE 22 — Remove a system", "23": "MODE 23 — Cache cleanup"},
    "es": {"22": "MODO 22 — Quitar una consola", "23": "MODO 23 — Limpieza de las cachés"},
}
SHORT = {   # carte de l'accueil (une ligne)
    "fr": {"22": "Retire une console des caches (et, au choix, ses images) sans rien refaire.", "23": "Remet les caches en accord avec le contenu réel de la carte ou du Pi."},
    "en": {"22": "Removes a system from the caches (and, optionally, its images) without redoing anything.", "23": "Puts the caches back in line with what is really on the card or Pi."},
    "es": {"22": "Quita una consola de las cachés (y, si se desea, sus imágenes) sin rehacer nada.", "23": "Pone las cachés de acuerdo con lo que hay realmente en la tarjeta o en la Pi."},
}
ACTION_TITLE = {
    "fr": {"22": "Ajouter / mettre à jour une console", "23": "Nettoyer les caches"},
    "en": {"22": "Add / update a system", "23": "Clean up the caches"},
    "es": {"22": "Añadir / actualizar una consola", "23": "Limpiar las cachés"},
}
DETAIL = {
    "fr": {
        "22": ("Retire une console d'une carte microSD ou d'un Raspberry Pi : elle disparaît de systems_cache.dat et de games_cache.bin, qui sont MIS À JOUR (jamais refaits), et, si vous le demandez, son dossier d'images est aussi supprimé (définitif). "
               "Les autres consoles ne sont pas touchées ; les anciens caches sont gardés en .bak.\n\n"
               "Pour AJOUTER une console ou appliquer un nouveau scrape, utilisez « Mettre à jour mon installation » dans l'onglet Installation.\n\n"
               "Marche à suivre :\n1. Choisissez la cible (carte ou Pi) puis « Lire la cible »\n2. Choisissez la ou les consoles à retirer\n3. « Simulation » pour voir sans rien écrire, puis lancez"),
        "23": ("Remet les caches en cohérence quand des consoles ont été ajoutées ou supprimées à la main sur la carte ou le Pi, sans passer par le toolkit : retire des caches les consoles disparues, ajoute celles qui manquent, "
               "recalcule celles dont le contenu a changé. L'analyse ne modifie rien ; la correction garde les anciens caches en .bak.\n\n"
               "Marche à suivre :\n1. Choisissez la cible puis « Analyser »\n2. Lisez le rapport\n3. « Corriger » si des écarts sont signalés"),
    },
    "en": {
        "22": ("Removes a system from a microSD card or a Raspberry Pi: it disappears from systems_cache.dat and games_cache.bin, which are UPDATED (never rebuilt), and, if you ask, its image folder is deleted too (permanent). "
               "Other systems are not touched; old caches are kept as .bak.\n\n"
               "To ADD a system or apply a new scrape, use « Update my installation » in the Installation tab.\n\n"
               "Steps:\n1. Pick the target (card or Pi) then « Read the target »\n2. Pick the system(s) to remove\n3. « Simulation » to preview without writing, then run"),
        "23": ("Brings the caches back in line when systems were added or deleted by hand on the card or Pi, without going through the toolkit: removes vanished systems from the caches, adds the missing ones, "
               "recomputes those whose content changed. The analysis changes nothing; the fix keeps the old caches as .bak.\n\n"
               "Steps:\n1. Pick the target then « Analyse »\n2. Read the report\n3. « Fix » if differences are reported"),
    },
    "es": {
        "22": ("Quita una consola de una tarjeta microSD o de una Raspberry Pi: desaparece de systems_cache.dat y de games_cache.bin, que se ACTUALIZAN (nunca se rehacen), y, si lo pide, su carpeta de imágenes también se borra (definitivo). "
               "Las demás consolas no se tocan; las cachés antiguas se guardan como .bak.\n\n"
               "Para AÑADIR una consola o aplicar un scrape nuevo, use « Actualizar mi instalación » en la pestaña Instalación.\n\n"
               "Pasos:\n1. Elija el destino (tarjeta o Pi) y « Leer el destino »\n2. Elija la(s) consola(s) a quitar\n3. « Simulación » para ver sin escribir, luego ejecute"),
        "23": ("Pone las cachés de acuerdo cuando se han añadido o borrado consolas a mano en la tarjeta o la Pi, sin pasar por el toolkit: quita de las cachés las consolas desaparecidas, añade las que faltan, "
               "recalcula aquellas cuyo contenido cambió. El análisis no cambia nada; la corrección guarda las cachés antiguas como .bak.\n\n"
               "Pasos:\n1. Elija el destino y « Analizar »\n2. Lea el informe\n3. « Corregir » si se señalan diferencias"),
    },
}
P = {
    "fr": {
        "target": "Cible :", "t_sd": "Carte microSD / dossier", "t_pi": "Raspberry Pi", "browse": "Parcourir…", "drive": "Lecteur ou dossier :",
        "pi_host": "Adresse du Pi :", "pi_user": "Utilisateur :", "pi_pw": "Mot de passe :", "read": "Lire la cible", "analyse": "Analyser", "fix": "Corriger",
        "action": "Action :", "a_add": "Ajouter / mettre à jour", "a_rm": "Retirer des caches", "roms": "Dossier ROMs :", "list": "Lister",
        "sys_roms": "Consoles du dossier ROMs (Ctrl/Maj pour en choisir plusieurs) :", "sys_target": "Consoles de la cible (caches et dossiers) :",
        "simul": "Simulation (ne rien écrire)", "delfiles": "Supprimer aussi les images de la console sur la cible (définitif)", "run": "Lancer", "cancel": "Arrêter",
        "status_idle": "Choisissez la cible puis « {read} ».", "connecting": "Connexion au Pi…", "reading": "Lecture de la cible…", "pw_refused": "Mot de passe refusé par le Pi.",
        "pi_fail": "Pi injoignable ({e}).", "no_target": "Choisissez un lecteur ou un dossier contenant « systems ».", "no_systems_dir": "Pas de dossier « systems » dans {p}.",
        "read_ok": "{label} : {nd} console(s) avec images, {ns} dans systems_cache.dat, {ng} dans games_cache.bin.",
        "no_roms": "Aucun dossier ROMs avec des gamelist.xml : {p}", "pick_some": "Choisissez au moins une console.", "busy": "Opération en cours…",
        "confirm_add": "{n} console(s) : {names}\n\nExtraction des images, conversion (plusieurs minutes), copie vers :\n{label}\npuis mise à jour des caches (sauvegardés en .bak).\n\nContinuer ?",
        "confirm_rm": "Retirer des caches de {label} : {names}.\n\nLes dossiers d'images ne sont pas touchés.\n\nContinuer ?",
        "confirm_rm_del": "Retirer des caches de {label} : {names}\net SUPPRIMER leurs dossiers d'images ({n} fichier(s)).\n\nCette suppression est DÉFINITIVE.\n\nContinuer ?",
        "confirm_fix": "Mettre les caches de {label} en cohérence ?\n\n{summary}\n\nLes anciens caches sont gardés en .bak.", "step_extract": "Extraction des images ({n} console(s))…",
        "step_convert": "Conversion des images…", "step_copy": "Copie vers la cible…", "step_caches": "Mise à jour des caches…", "step_restart": "Redémarrage du service du Pi…",
        "done_add": "Terminé : {added} ajoutée(s), {updated} mise(s) à jour, {skipped} sans image ({copied} fichier(s) copié(s)).",
        "done_rm": "Terminé : {n} console(s) retirée(s) des caches{extra}.", "done_rm_files": ", {f} fichier(s) supprimé(s)",
        "done_fix": "Caches mis en cohérence.", "sim_add_new": "{n} : NOUVELLE console (extraction, conversion, copie, ajout aux caches)", "sim_add_upd": "{n} : déjà présente (mise à jour de ses images et de ses caches)",
        "sim_rm": "{n} : retirée des caches{files}", "sim_rm_files": " + {f} fichier(s) supprimé(s)", "sim_end": "Simulation terminée : rien n'a été écrit.",
        "failed": "Échec : {e}", "cancelled": "Arrêté.", "extract_none": "Aucune image extraite pour : {names}.",
        "rep_ok": "Tout est en ordre : {nd} console(s), systems_cache.dat et games_cache.bin à jour.",
        "rep_head": "Écarts relevés :", "rep_files": "  • fichier(s) absent(s) : {x} (Mode 7 pour systems_cache.dat, Mode 6 pour games_cache.bin, ou Mode 23)",
        "rep_gerr": "  • games_cache.bin illisible ({x}) : sera reconstruit par le nettoyage", "rep_sysc_add": "  • absentes de systems_cache.dat : {x}",
        "rep_sysc_rm": "  • dans systems_cache.dat mais plus sur la cible : {x}", "rep_sysc_ref": "  • lignes de systems_cache.dat à recalculer : {x}",
        "rep_g_add": "  • absentes de games_cache.bin : {x}", "rep_g_rm": "  • dans games_cache.bin mais plus sur la cible : {x}", "rep_g_ref": "  • contenu changé depuis games_cache.bin : {x}",
        "rep_empty": "  (information) dossiers sans image de jeu : {x}", "rep_fix_hint": "→ Mode 23 pour tout remettre en cohérence.", "rep_none": "Aucune console avec des images dans {p} : contrôle sans objet.",
        "ctl_title": "Contrôle des caches ({p}) :", "close": "Fermer",
        "add_src": "Ajouter une source…", "detect": "Cocher les nouveautés", "detect_n": "{n} console(s) absente(s) de la cible cochée(s).", "detect_need": "Lisez d'abord la cible (bouton « Lire la cible »).",
        "roms_multi": "Dossiers ROMs (plusieurs possibles, séparés par « ; ») :",
    },
    "en": {
        "target": "Target:", "t_sd": "microSD card / folder", "t_pi": "Raspberry Pi", "browse": "Browse…", "drive": "Drive or folder:",
        "pi_host": "Pi address:", "pi_user": "User:", "pi_pw": "Password:", "read": "Read the target", "analyse": "Analyse", "fix": "Fix",
        "action": "Action:", "a_add": "Add / update", "a_rm": "Remove from the caches", "roms": "ROMs folder:", "list": "List",
        "sys_roms": "Systems in the ROMs folder (Ctrl/Shift for several):", "sys_target": "Systems on the target (caches and folders):",
        "simul": "Simulation (write nothing)", "delfiles": "Also delete the system's images on the target (permanent)", "run": "Run", "cancel": "Stop",
        "status_idle": "Pick the target then « {read} ».", "connecting": "Connecting to the Pi…", "reading": "Reading the target…", "pw_refused": "Password refused by the Pi.",
        "pi_fail": "Pi unreachable ({e}).", "no_target": "Pick a drive or a folder containing « systems ».", "no_systems_dir": "No « systems » folder in {p}.",
        "read_ok": "{label}: {nd} system(s) with images, {ns} in systems_cache.dat, {ng} in games_cache.bin.",
        "no_roms": "No ROMs folder with gamelist.xml: {p}", "pick_some": "Pick at least one system.", "busy": "Operation in progress…",
        "confirm_add": "{n} system(s): {names}\n\nImage extraction, conversion (several minutes), copy to:\n{label}\nthen cache update (backed up as .bak).\n\nContinue?",
        "confirm_rm": "Remove from the caches of {label}: {names}.\n\nImage folders are not touched.\n\nContinue?",
        "confirm_rm_del": "Remove from the caches of {label}: {names}\nand DELETE their image folders ({n} file(s)).\n\nThis deletion is PERMANENT.\n\nContinue?",
        "confirm_fix": "Bring the caches of {label} back in line?\n\n{summary}\n\nOld caches are kept as .bak.", "step_extract": "Extracting images ({n} system(s))…",
        "step_convert": "Converting images…", "step_copy": "Copying to the target…", "step_caches": "Updating the caches…", "step_restart": "Restarting the Pi service…",
        "done_add": "Done: {added} added, {updated} updated, {skipped} without images ({copied} file(s) copied).",
        "done_rm": "Done: {n} system(s) removed from the caches{extra}.", "done_rm_files": ", {f} file(s) deleted",
        "done_fix": "Caches brought back in line.", "sim_add_new": "{n}: NEW system (extraction, conversion, copy, added to the caches)", "sim_add_upd": "{n}: already present (images and caches updated)",
        "sim_rm": "{n}: removed from the caches{files}", "sim_rm_files": " + {f} file(s) deleted", "sim_end": "Simulation finished: nothing was written.",
        "failed": "Failed: {e}", "cancelled": "Stopped.", "extract_none": "No image extracted for: {names}.",
        "rep_ok": "All good: {nd} system(s), systems_cache.dat and games_cache.bin up to date.",
        "rep_head": "Differences found:", "rep_files": "  • missing file(s): {x} (Mode 7 for systems_cache.dat, Mode 6 for games_cache.bin, or Mode 23)",
        "rep_gerr": "  • games_cache.bin unreadable ({x}): the cleanup will rebuild it", "rep_sysc_add": "  • missing from systems_cache.dat: {x}",
        "rep_sysc_rm": "  • in systems_cache.dat but no longer on the target: {x}", "rep_sysc_ref": "  • systems_cache.dat lines to recompute: {x}",
        "rep_g_add": "  • missing from games_cache.bin: {x}", "rep_g_rm": "  • in games_cache.bin but no longer on the target: {x}", "rep_g_ref": "  • content changed since games_cache.bin: {x}",
        "rep_empty": "  (information) folders without game images: {x}", "rep_fix_hint": "→ Mode 23 to bring everything back in line.", "rep_none": "No system with images in {p}: nothing to check.",
        "ctl_title": "Cache check ({p}):", "close": "Close",
        "add_src": "Add a source…", "detect": "Tick what is new", "detect_n": "{n} system(s) missing from the target ticked.", "detect_need": "Read the target first (« Read the target » button).",
        "roms_multi": "ROMs folders (several allowed, separated by « ; »):",
    },
    "es": {
        "target": "Destino:", "t_sd": "Tarjeta microSD / carpeta", "t_pi": "Raspberry Pi", "browse": "Examinar…", "drive": "Unidad o carpeta:",
        "pi_host": "Dirección de la Pi:", "pi_user": "Usuario:", "pi_pw": "Contraseña:", "read": "Leer el destino", "analyse": "Analizar", "fix": "Corregir",
        "action": "Acción:", "a_add": "Añadir / actualizar", "a_rm": "Quitar de las cachés", "roms": "Carpeta ROMs:", "list": "Listar",
        "sys_roms": "Consolas de la carpeta ROMs (Ctrl/Mayús para varias):", "sys_target": "Consolas del destino (cachés y carpetas):",
        "simul": "Simulación (no escribir nada)", "delfiles": "Borrar también las imágenes de la consola en el destino (definitivo)", "run": "Ejecutar", "cancel": "Detener",
        "status_idle": "Elija el destino y « {read} ».", "connecting": "Conectando con la Pi…", "reading": "Leyendo el destino…", "pw_refused": "Contraseña rechazada por la Pi.",
        "pi_fail": "Pi inaccesible ({e}).", "no_target": "Elija una unidad o carpeta que contenga « systems ».", "no_systems_dir": "No hay carpeta « systems » en {p}.",
        "read_ok": "{label}: {nd} consola(s) con imágenes, {ns} en systems_cache.dat, {ng} en games_cache.bin.",
        "no_roms": "Ninguna carpeta ROMs con gamelist.xml: {p}", "pick_some": "Elija al menos una consola.", "busy": "Operación en curso…",
        "confirm_add": "{n} consola(s): {names}\n\nExtracción de imágenes, conversión (varios minutos), copia a:\n{label}\ny actualización de cachés (copia .bak).\n\n¿Continuar?",
        "confirm_rm": "Quitar de las cachés de {label}: {names}.\n\nLas carpetas de imágenes no se tocan.\n\n¿Continuar?",
        "confirm_rm_del": "Quitar de las cachés de {label}: {names}\ny BORRAR sus carpetas de imágenes ({n} archivo(s)).\n\nEste borrado es DEFINITIVO.\n\n¿Continuar?",
        "confirm_fix": "¿Poner las cachés de {label} de acuerdo?\n\n{summary}\n\nLas cachés antiguas se guardan como .bak.", "step_extract": "Extrayendo imágenes ({n} consola(s))…",
        "step_convert": "Convirtiendo imágenes…", "step_copy": "Copiando al destino…", "step_caches": "Actualizando las cachés…", "step_restart": "Reiniciando el servicio de la Pi…",
        "done_add": "Terminado: {added} añadida(s), {updated} actualizada(s), {skipped} sin imágenes ({copied} archivo(s) copiado(s)).",
        "done_rm": "Terminado: {n} consola(s) quitada(s) de las cachés{extra}.", "done_rm_files": ", {f} archivo(s) borrado(s)",
        "done_fix": "Cachés puestas de acuerdo.", "sim_add_new": "{n}: consola NUEVA (extracción, conversión, copia, alta en las cachés)", "sim_add_upd": "{n}: ya presente (imágenes y cachés actualizadas)",
        "sim_rm": "{n}: quitada de las cachés{files}", "sim_rm_files": " + {f} archivo(s) borrado(s)", "sim_end": "Simulación terminada: no se escribió nada.",
        "failed": "Error: {e}", "cancelled": "Detenido.", "extract_none": "Ninguna imagen extraída para: {names}.",
        "rep_ok": "Todo en orden: {nd} consola(s), systems_cache.dat y games_cache.bin al día.",
        "rep_head": "Diferencias detectadas:", "rep_files": "  • archivo(s) ausente(s): {x} (Modo 7 para systems_cache.dat, Modo 6 para games_cache.bin, o Modo 23)",
        "rep_gerr": "  • games_cache.bin ilegible ({x}): la limpieza lo reconstruirá", "rep_sysc_add": "  • ausentes de systems_cache.dat: {x}",
        "rep_sysc_rm": "  • en systems_cache.dat pero ya no en el destino: {x}", "rep_sysc_ref": "  • líneas de systems_cache.dat por recalcular: {x}",
        "rep_g_add": "  • ausentes de games_cache.bin: {x}", "rep_g_rm": "  • en games_cache.bin pero ya no en el destino: {x}", "rep_g_ref": "  • contenido cambiado desde games_cache.bin: {x}",
        "rep_empty": "  (información) carpetas sin imágenes de juego: {x}", "rep_fix_hint": "→ Modo 23 para ponerlo todo de acuerdo.", "rep_none": "Ninguna consola con imágenes en {p}: nada que comprobar.",
        "ctl_title": "Control de cachés ({p}):", "close": "Cerrar",
        "add_src": "Añadir una fuente…", "detect": "Marcar las novedades", "detect_n": "{n} consola(s) ausente(s) del destino marcada(s).", "detect_need": "Lea primero el destino (botón « Leer el destino »).",
        "roms_multi": "Carpetas ROMs (varias posibles, separadas por « ; »):",
    },
}


def _t(lang: str) -> dict:
    return P.get(lang, P["fr"])


def title(lang: str, mode: str) -> str:
    return TITLES.get(lang, TITLES["fr"])[mode]


def _names(lst, k=8) -> str:
    lst = list(lst)
    return ", ".join(lst[:k]) + (f" … (+{len(lst) - k})" if len(lst) > k else "")


def report_lines(plan: dict, lang: str, label: str = "") -> list:
    """Rapport lisible d'un plan de reconcile_plan() : une seule ligne « tout est en ordre » ou la liste des ecarts."""
    t = _t(lang)
    if not plan["disk"]:
        return [t["rep_none"].format(p=label)]
    if plan["ok"]:
        return [t["rep_ok"].format(nd=len(plan["disk"]))]
    out = [t["rep_head"]]
    if plan["files_missing"]:
        out.append(t["rep_files"].format(x=", ".join(plan["files_missing"])))
    if plan["games_error"]:
        out.append(t["rep_gerr"].format(x=plan["games_error"]))
    for key, msg in (("sysc_add", "rep_sysc_add"), ("sysc_remove", "rep_sysc_rm"), ("sysc_refresh", "rep_sysc_ref"),
                     ("games_add", "rep_g_add"), ("games_remove", "rep_g_rm"), ("games_refresh", "rep_g_ref")):
        if plan[key] and not (plan["files_missing"] and key in ("sysc_add", "games_add")):
            out.append(t[msg].format(x=_names(plan[key])))
    if plan["empty"]:
        out.append(t["rep_empty"].format(x=_names(plan["empty"])))
    out.append(t["rep_fix_hint"])
    return out


def info_after_mode(root, lang: str = "fr", log=print) -> None:
    """Fin d'un mode isole (3 a 7) : INFORME seulement (jamais d'action) sur l'etat des caches du dossier de sortie. Un probleme ici ne doit jamais faire echouer le mode."""
    try:
        t = _t(lang)
        tgt = cs.LocalTarget(root)
        if not tgt.exists():
            return
        plan = cs.reconcile_plan(tgt, deep=True)
        log(t["ctl_title"].format(p=root))
        for ln in report_lines(plan, lang, str(root)):
            log("   " + ln)
    except Exception as e:   # noqa: BLE001
        log(f"[cachesync] controle impossible ({type(e).__name__}: {e})")


# ─────────────────────────────────────────────────────────────────────────────
#  Panneau (Modes 22 et 23)
# ─────────────────────────────────────────────────────────────────────────────

def open_panel(gui, mode: str, host) -> None:
    lang = gui.lang_var.get() if hasattr(gui, "lang_var") else "fr"
    t = _t(lang)
    tool = gui.tkmod
    c = gui._theme_colors()
    bg, fg = c.get("bg_main", "#F3F3F3"), c.get("fg_text", "#000000")
    bg_action, bg_normal = c.get("bg_button_action", "#FFD400"), c.get("bg_button_normal", "#FFFFFF")
    bg_box = c.get("bg_text", "#FFFFFF")
    win = host
    body = tk.Frame(win, bg=bg, padx=6, pady=6)
    body.pack(fill="both", expand=True)
    state = {"closed": False, "busy": False, "target": None, "pi_client": None, "plan": None}
    win.busy_fn = lambda: state["busy"]
    win.bind("<Destroy>", lambda e: state.update(closed=True) if e.widget is win else None, add="+")

    def _post(fn, *a):
        if state["closed"] or getattr(gui, "_app_closing", False):
            return
        try:
            gui.root.after(0, lambda: None if state["closed"] else fn(*a))
        except (RuntimeError, tk.TclError):
            pass

    def lbl(parent, text, **kw):
        return tk.Label(parent, text=text, bg=bg, fg=fg, anchor="w", **kw)

    def btn(parent, text, cmd, action=False):
        return tk.Button(parent, text=text, command=cmd, bg=bg_action if action else bg_normal, fg="#000000", bd=2, relief="solid", padx=10, pady=4,
                         font=("TkDefaultFont", 10, "bold"))

    # ── cible ──────────────────────────────────────────────────────────────
    tv = tk.StringVar(value="pi" if str(prefs.get("mode1_target") or "") == "pi" and False else "sd")
    row = tk.Frame(body, bg=bg); row.pack(fill="x", pady=(0, 4))
    lbl(row, t["target"]).pack(side="left")
    for val, key in (("sd", "t_sd"), ("pi", "t_pi")):
        tk.Radiobutton(row, text=t[key], variable=tv, value=val, bg=bg, fg=fg, selectcolor=bg_box, activebackground=bg,
                       command=lambda: _show_target()).pack(side="left", padx=(8, 0))
    sd_row = tk.Frame(body, bg=bg)
    lbl(sd_row, t["drive"]).pack(side="left")
    drives = []
    try:
        for letter, _lab, _sz in tool._list_removable_drives(any_target=True):
            drives.append(letter + "\\")
    except Exception:   # noqa: BLE001
        pass
    sd_var = tk.StringVar(value=str(prefs.get("cachesync_sd") or (drives[0] if drives else "")))
    sd_combo = ttk.Combobox(sd_row, textvariable=sd_var, values=drives, width=34)
    sd_combo.pack(side="left", padx=6)
    btn(sd_row, t["browse"], lambda: _browse(sd_var)).pack(side="left")
    pi_row = tk.Frame(body, bg=bg)
    pi_host = tk.StringVar(value=str(prefs.get("pi_host") or "rbpidmd.local")); pi_user = tk.StringVar(value=str(prefs.get("pi_user") or "pi")); pi_pw = tk.StringVar()
    lbl(pi_row, t["pi_host"]).pack(side="left"); tk.Entry(pi_row, textvariable=pi_host, width=18).pack(side="left", padx=(4, 8))
    lbl(pi_row, t["pi_user"]).pack(side="left"); tk.Entry(pi_row, textvariable=pi_user, width=8).pack(side="left", padx=(4, 8))
    lbl(pi_row, t["pi_pw"]).pack(side="left"); tk.Entry(pi_row, textvariable=pi_pw, width=14, show="*").pack(side="left", padx=4)
    after_target = tk.Frame(body, bg=bg)

    def _show_target():
        sd_row.pack_forget(); pi_row.pack_forget()
        (sd_row if tv.get() == "sd" else pi_row).pack(fill="x", pady=(0, 4), before=after_target)
    after_target.pack(fill="x")

    def _browse(var):
        p = filedialog.askdirectory(parent=gui.root, initialdir=var.get() or None)
        if p:
            var.set(p)

    # ── specifique Mode 22 ────────────────────────────────────────────────
    action = tk.StringVar(value="rm")      # v2 : le Mode 22 (avance) ne fait plus que RETIRER une console ; l'ajout / la mise a jour est dans l'onglet Installation (RecalBoxDMD_update_gui)
    roms_var = tk.StringVar(value=str(prefs.get("cachesync_roms") or prefs.get("custom_roms_dir") or ""))
    simul = tk.BooleanVar(value=False)
    delfiles = tk.BooleanVar(value=False)
    lb = None
    if mode == "22":
        roms_row = tk.Frame(body, bg=bg)
        lbl(roms_row, t["roms_multi"]).pack(side="left")
        tk.Entry(roms_row, textvariable=roms_var, width=40).pack(side="left", padx=6)
        btn(roms_row, t["add_src"], lambda: _add_source()).pack(side="left", padx=(0, 4))
        btn(roms_row, t["list"], lambda: _list_roms()).pack(side="left", padx=(0, 4))
        btn(roms_row, t["detect"], lambda: _detect_new()).pack(side="left")
        list_lbl = lbl(body, t["sys_roms"])
        lb_frame = tk.Frame(body, bg=bg)
        lb = tk.Listbox(lb_frame, selectmode="extended", height=7, exportselection=False, bg=bg_box, fg=c.get("fg_textbox", "#000000"))
        sb = tk.Scrollbar(lb_frame, command=lb.yview); lb.config(yscrollcommand=sb.set)
        lb.pack(side="left", fill="both", expand=True); sb.pack(side="right", fill="y")
        opts = tk.Frame(body, bg=bg)
        tk.Checkbutton(opts, text=t["simul"], variable=simul, bg=bg, fg=fg, selectcolor=bg_box, activebackground=bg).pack(side="left")
        del_cb = tk.Checkbutton(opts, text=t["delfiles"], variable=delfiles, bg=bg, fg=fg, selectcolor=bg_box, activebackground=bg)

    status = tk.Label(body, text=t["status_idle"].format(read=t["analyse"] if mode == "23" else t["read"]), bg=bg, fg=fg, anchor="w", justify="left", wraplength=620)
    bar = ttk.Progressbar(body, mode="determinate", maximum=100)
    btns = tk.Frame(body, bg=bg)
    b_read = btn(btns, t["analyse"] if mode == "23" else t["read"], lambda: _read_clicked())
    b_fix = btn(btns, t["fix"], lambda: _fix_clicked(), True) if mode == "23" else None
    b_run = btn(btns, t["run"], lambda: _run_clicked(), True) if mode == "22" else None
    b_cancel = btn(btns, t["cancel"], lambda: tool.PAUSE.request_stop())
    out = tk.Text(body, height=9, wrap="word", bg=bg_box, fg=c.get("fg_textbox", "#000000"), state="disabled")

    def _action_changed():
        add = action.get() == "add"
        for w in (roms_row, list_lbl, lb_frame, opts):
            w.pack_forget()
        if add:
            roms_row.pack(fill="x", pady=2, before=status); list_lbl.pack(fill="x", before=status); lb_frame.pack(fill="x", before=status)
            del_cb.pack_forget()
        else:
            list_lbl.config(text=t["sys_target"]); list_lbl.pack(fill="x", before=status); lb_frame.pack(fill="x", before=status)
            del_cb.pack(side="left", padx=(14, 0))
        if add:
            list_lbl.config(text=t["sys_roms"])
            _fill_roms()
        else:
            _fill_target_list()
        opts.pack(fill="x", pady=2, before=status)

    def _log(msg):
        def _do():
            out.config(state="normal"); out.insert("end", msg + "\n"); out.see("end"); out.config(state="disabled")
        _post(_do)
        try:
            print(f"[Mode {mode}] {msg}")
        except Exception:   # noqa: BLE001
            pass

    def _clear_log():
        out.config(state="normal"); out.delete("1.0", "end"); out.config(state="disabled")

    def _set(text):
        _post(lambda: status.config(text=text))

    def _prog(done, total):
        _post(lambda: bar.config(value=int(done * 100 / max(1, total))))

    def _busy(on: bool):
        state["busy"] = on
        def _do():
            st = "disabled" if on else "normal"
            for b in (b_read, b_fix, b_run):
                if b is not None:
                    b.config(state=st)
            b_cancel.config(state="normal" if on else "disabled")
        _post(_do)

    # ── cible ──────────────────────────────────────────────────────────────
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
        """Construit la cible (thread). Renvoie la cible ou leve RuntimeError(message)."""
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
            cl, addr = pi.find_pi(pi_host.get().strip(), pi_user.get().strip(), pi_pw.get(), _log)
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

    def _summary_text(plan):
        return "\n".join(report_lines(plan, lang, state["target"].label() if state["target"] else ""))

    def _read_worker():
        try:
            _busy(True); _set(t["reading"]); _post(lambda: bar.config(mode="indeterminate")); _post(lambda: bar.start(12))
            tg = _make_target()
            state["target"] = tg
            st = cs.CacheState(tg)
            lst = tg.listing_all()
            plan = cs.reconcile_plan(tg, True, st, lst)
            state["plan"] = plan
            state["names"] = sorted(set(plan["disk"]) | set(st.sysc) | set(st.games), key=str.lower)
            _clear_log_post()
            _set(t["read_ok"].format(label=tg.label(), nd=len(plan["disk"]), ns=len(st.sysc), ng=len(st.games)))
            for ln in report_lines(plan, lang, tg.label()):
                _log(ln)
            if mode == "23":
                _post(lambda: b_fix.config(state="normal" if not plan["ok"] else "disabled"))
            else:
                _post(_fill_target_list)
        except Exception as e:   # noqa: BLE001
            state["target"] = None
            _set(t["failed"].format(e=e))
        finally:
            _post(lambda: (bar.stop(), bar.config(mode="determinate", value=0)))
            _busy(False)
            if mode == "23" and state.get("plan") is not None and not state["plan"]["ok"] and b_fix is not None and state["target"] is not None:
                _post(lambda: b_fix.config(state="normal"))

    def _clear_log_post():
        _post(_clear_log)

    def _read_clicked():
        if state["busy"]:
            return
        threading.Thread(target=_read_worker, daemon=True).start()

    def _fill_target_list():
        if lb is None or action.get() != "rm":
            return
        lb.delete(0, "end")
        for n in state.get("names", []):
            lb.insert("end", n)

    def _fill_roms():
        if lb is None or action.get() != "add":
            return
        lb.delete(0, "end")
        src = {}      # console -> dossier ROMs qui la fournit (la premiere source qui la contient l'emporte)
        for p in _roms_roots():
            try:
                for d in sorted(p.iterdir(), key=lambda x: x.name.lower()):
                    if d.is_dir() and (d / "gamelist.xml").exists() and d.name.lower() not in {k.lower() for k in src}:
                        src[d.name] = p
            except OSError:
                pass
        state["src"] = src
        if not src:
            _set(t["no_roms"].format(p=roms_var.get().strip()))
        for n in sorted(src, key=str.lower):
            lb.insert("end", n)

    def _roms_roots():
        return [Path(x.strip()) for x in roms_var.get().split(";") if x.strip() and Path(x.strip()).is_dir()]

    def _add_source():
        p = filedialog.askdirectory(parent=gui.root)
        if p:
            cur = roms_var.get().strip()
            roms_var.set((cur + ";" if cur else "") + p)
            _list_roms()

    def _detect_new():
        if state.get("target") is None or state.get("plan") is None:
            messagebox.showinfo(title(lang, "22"), t["detect_need"], parent=gui.root)
            return
        have = {x.lower() for x in state["plan"]["disk"]}
        lb.selection_clear(0, "end")
        n = 0
        for i in range(lb.size()):
            if lb.get(i).lower() not in have:
                lb.selection_set(i)
                n += 1
        _set(t["detect_n"].format(n=n))

    def _list_roms():
        prefs.set("cachesync_roms", roms_var.get().strip())
        _fill_roms()

    # ── Mode 22 : lancer ──────────────────────────────────────────────────
    def _run_clicked():
        if state["busy"]:
            return
        names = [lb.get(i) for i in lb.curselection()]
        if not names:
            messagebox.showinfo(title(lang, "22"), t["pick_some"], parent=gui.root)
            return
        threading.Thread(target=_run_worker, args=(names, action.get(), simul.get(), delfiles.get()), daemon=True).start()

    def _ask(kind, **kw):
        ev, res = threading.Event(), {"v": False}
        def _do():
            res["v"] = messagebox.askyesno(title(lang, mode), t[kind].format(**kw), parent=gui.root)
            ev.set()
        _post(_do)
        ev.wait()
        return res["v"]

    def _run_worker(names, act, sim, dele):
        work = None
        try:
            _busy(True); _clear_log_post()
            tg = _make_target()
            state["target"] = tg
            cancelled = tool.PAUSE.should_stop
            tool.PAUSE.start()
            if act == "rm":
                n_files = 0
                if dele:
                    n_files = sum(len(v) for v in tg.listing_all(names).values())
                if not sim and not _ask("confirm_rm_del" if dele else "confirm_rm", label=tg.label(), names=_names(names), n=n_files):
                    _set(t["cancelled"]); return
                if sim:
                    for n in names:
                        _log(t["sim_rm"].format(n=n, files=t["sim_rm_files"].format(f=n_files) if dele else ""))
                    _set(t["sim_end"]); return
                _set(t["step_caches"])
                res = cs.remove_systems(tg, names, delete_files=dele, log=_log)
                extra = t["done_rm_files"].format(f=res["files_deleted"]) if dele else ""
                _restart_pi(tg)
                _set(t["done_rm"].format(n=len(res["removed"]), extra=extra))
                _final_check(tg)
                return
            # ajout / mise a jour
            existing = {x.lower() for x in tg.systems()}
            if sim:
                for n in names:
                    _log((t["sim_add_upd"] if n.lower() in existing else t["sim_add_new"]).format(n=n))
                _set(t["sim_end"]); return
            if not _ask("confirm_add", n=len(names), names=_names(names), label=tg.label()):
                _set(t["cancelled"]); return
            prefs.set("cachesync_roms", roms_var.get().strip())
            work = Path(tempfile.mkdtemp(prefix="rbdmd_m22_"))
            wsys = work / "systems"
            wsys.mkdir()
            srcmap = state.get("src") or {}
            prof_name = str(prefs.get("recalbox_profile") or "11.x-10.x")
            prof = tool.RECALBOX_PROFILES.get(prof_name, tool.RECALBOX_PROFILES["11.x-10.x"])
            _set(t["step_extract"].format(n=len(names)))
            by_root = {}
            for n in names:
                by_root.setdefault(srcmap.get(n), []).append(n)
            with open(work / "images_manquantes.txt", "w", encoding="utf-8") as lf:
                for root_dir, group in by_root.items():
                    if root_dir is None or cancelled():
                        continue
                    tool.run_extraction(root_dir, wsys, [(prof["tag"], "")], lf, selected_systems=[root_dir / n for n in group],
                                        progress_cb=lambda k, d, tt, nm: _prog(d, tt), listen_keyboard=False)
            if cancelled():
                _set(t["cancelled"]); return
            got = [n for n in names if (wsys / n).is_dir() and any((wsys / n).rglob("*.*"))]
            miss = [n for n in names if n not in got]
            if miss:
                _log(t["extract_none"].format(names=_names(miss)))
            if not got:
                _set(t["failed"].format(e=t["extract_none"].format(names=_names(miss)))); return
            _set(t["step_convert"])
            tool.run_conversion(wsys, progress_cb=lambda k, d, tt, nm: _prog(d, tt), listen_keyboard=False)
            for ext in ("*.png", "*.gif"):          # comme le Mode 1 : sources retirees apres conversion
                for f in wsys.rglob(ext):
                    if (f.parent / (f.stem + (".raw565" if f.suffix == ".png" else ".raw565pack"))).exists():
                        try:
                            f.unlink()
                        except OSError:
                            pass
            if cancelled():
                _set(t["cancelled"]); return
            _set(t["step_copy"]); _prog(0, 1)
            res = cs.update_systems(tg, got, wsys, log=_log, progress=_prog, cancelled=cancelled)
            _restart_pi(tg)
            _set(t["done_add"].format(added=len(res["added"]), updated=len(res["updated"]), skipped=len(res["skipped"]) + len(miss), copied=res["copied"]))
            _final_check(tg)
        except Exception as e:   # noqa: BLE001
            _set(t["failed"].format(e=e))
            _log(t["failed"].format(e=e))
        finally:
            if work is not None:
                shutil.rmtree(work, ignore_errors=True)
            _post(lambda: bar.config(value=0))
            _busy(False)

    def _restart_pi(tg):
        if tg.kind != "pi":
            return
        try:
            _set(t["step_restart"])
            tg.pi.run_remote(tg.c, "systemctl restart recalboxdmd", _log, sudo_pw=pi_pw.get(), timeout=60)
        except Exception as e:   # noqa: BLE001
            _log(f"{type(e).__name__}: {e}")

    def _final_check(tg):
        plan = cs.reconcile_plan(tg, True)
        state["plan"] = plan
        for ln in report_lines(plan, lang, tg.label()):
            _log(ln)

    # ── Mode 23 : corriger ────────────────────────────────────────────────
    def _fix_clicked():
        if state["busy"] or state["target"] is None or not state.get("plan") or state["plan"]["ok"]:
            return
        threading.Thread(target=_fix_worker, daemon=True).start()

    def _fix_worker():
        try:
            _busy(True)
            tg = state["target"]
            if not _ask("confirm_fix", label=tg.label(), summary=_summary_text(state["plan"])):
                _set(t["cancelled"]); return
            _set(t["step_caches"]); _post(lambda: bar.config(mode="indeterminate")); _post(lambda: bar.start(12))
            cs.reconcile(tg, fix=True, log=_log)
            _restart_pi(tg)
            _set(t["done_fix"])
            _final_check(tg)
        except Exception as e:   # noqa: BLE001
            _set(t["failed"].format(e=e))
            _log(t["failed"].format(e=e))
        finally:
            _post(lambda: (bar.stop(), bar.config(mode="determinate", value=0)))
            _busy(False)
            if state.get("plan") is not None and b_fix is not None:
                _post(lambda: b_fix.config(state="disabled" if state["plan"]["ok"] else "normal"))

    # ── assemblage ─────────────────────────────────────────────────────────
    status.pack(fill="x", pady=(6, 2))
    bar.pack(fill="x", pady=(0, 4))
    for b in (b_read, b_fix, b_run, b_cancel):
        if b is not None:
            b.pack(side="left", padx=(0, 6))
    btns.pack(fill="x", pady=(0, 4))
    out.pack(fill="both", expand=True)
    b_cancel.config(state="disabled")
    if b_fix is not None:
        b_fix.config(state="disabled")
    _show_target()
    if mode == "22":
        _action_changed()
