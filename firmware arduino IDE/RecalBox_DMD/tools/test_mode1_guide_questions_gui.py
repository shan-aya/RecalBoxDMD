# -*- coding: utf-8 -*-
"""Test de l'application REELLE (vrai mainloop Tk) : les QUESTIONS du Mode 1 s'affichent dans le panneau guide (palier B). Un « utilisateur » automatique clique les boutons
des dialogues affiches DANS la carte : appareil, citations, pack de GIF, GIF perso (page « Sans Recalbox », cible Raspberry Pi). Verifie : le panneau s'ouvre des la premiere
question, la liste des questions et les reponses, le passage au traitement (meme panneau), « Annuler l'installation », le garde-fou des fenetres modales (la question n'est
jamais cachee derriere une fenetre), et le repli sur les fenetres d'origine hors du Mode 1. Usage : python test_mode1_guide_questions_gui.py"""
import os
import sys
import tempfile
import time
import tkinter as tk
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import RecalBoxDMD_prefs as P  # noqa: E402

_tmp = Path(tempfile.mkdtemp())
P.PREFS_FILE = _tmp / "prefs.json"
os.environ["APPDATA"] = str(_tmp)
os.environ["LOCALAPPDATA"] = str(_tmp)
import RecalBoxDMD_GUI as g  # noqa: E402
import RecalBoxDMD_tool as tkm  # noqa: E402

fails = 0


def check(cond, what):
    global fails
    print(("ok     " if cond else "ECHEC  ") + what, file=sys.__stdout__, flush=True)
    if not cond:
        fails += 1


work = Path(tempfile.mkdtemp())
app = g.RetroBoxLEDGui(tkm, work)
tkm.ensure_dependencies = lambda *a, **k: None


def pump(sec=0.3):
    app.root.after(int(sec * 1000), app.root.quit)
    app.root.mainloop()


def wait(cond, timeout=15.0):
    t0 = time.time()

    def chk():
        if cond() or time.time() - t0 > timeout:
            app.root.quit()
        else:
            app.root.after(20, chk)
    app.root.after(20, chk)
    app.root.mainloop()
    return cond()


def walk(w):
    for c in w.winfo_children():
        yield c
        yield from walk(c)


seen_questions = []          # (qid, boutons) vus par l'utilisateur automatique
mode = {"cancel_at": None, "target": "Raspberry"}


def auto():
    """Utilisateur automatique : repond au dialogue AFFICHE DANS la carte (il est dans un wait_window imbrique)."""
    try:
        gd = app._guide
        if gd is not None and gd.active and gd.phase == "ask" and gd._inline_host is not None and gd._inline_host.winfo_exists():
            qid = gd._qid
            buttons = [w for w in walk(gd._inline_host) if isinstance(w, tk.Button)]
            if buttons and not any(s[0] == qid and s[2] is gd._inline_host for s in seen_questions):
                seen_questions.append((qid, [b.cget("text") for b in buttons], gd._inline_host))
                if mode["cancel_at"] == qid:
                    gd._cancel_clicked()
                elif qid == "target":
                    next(b for b in buttons if mode["target"] in b.cget("text")).invoke()
                else:
                    buttons[1].invoke()          # « Non » / « Plus tard »
    except tk.TclError:
        pass
    app.root.after(80, auto)


app.root.after(80, auto)
pump(0.5)
popups = []


def prep():
    app._install_page.set("norb")
    app._show_install_page()
    pump(0.3)
    app.nb_top.select(app.tab_main)
    pump(0.2)
    app._guide = None
    seen_questions.clear()


def fake_norb(self_, toolkit, c):
    app._guide_call("enter", "prep")
    app._guide_call("enter", "gifs")
    app._guide_call("enter", "final")
    print("[GUI] DONE mode 1 (sans Recalbox)")


# 1) parcours complet : cible Pi, citations non, pack non, GIF perso plus tard
prep()
mode["cancel_at"] = None
launched = []
with mock.patch.object(app, "_pipeline_mode_1_norb", lambda t, c: fake_norb(None, t, c)), \
        mock.patch("RecalBoxDMD_pi_gui.prompt_pi_setup", lambda gui: {"host": "x"}), \
        mock.patch.object(app, "_quotes_offer_previews", lambda: []), \
        mock.patch.object(app, "_set_sd_copy_locked", lambda *a, **k: None), \
        mock.patch.object(app, "_apply_target", lambda k: app.target_var.set(k)), \
        mock.patch("RecalBoxDMD_pi_gui.start_card_build", lambda gui: setattr(gui, "_pi_card", None)):
    app._on_start_clicked()
    qids = [s[0] for s in seen_questions]
    check(qids[:1] == ["target"], f"la 1re question (appareil) s'affiche dans le panneau : {qids}")
    check(qids == ["target", "quotes", "pack", "gifs"], f"cible Pi / sans Recalbox : 4 questions dans le panneau, pas de Wi-Fi : {qids}")
    check(app._guide is not None and app._guide.active, "apres les questions, le panneau est toujours la")
    check(app._guide.phase == "run", f"... et il est passe au traitement (phase {app._guide.phase})")
    labels = dict(app._guide.choices)
    check(labels.get("Votre appareil") == "Raspberry Pi" and labels.get("Citations") == "non" and labels.get("Pack de GIF") == "non" and labels.get("Vos GIF perso", "").lower() == "plus tard"
          and labels.get("Carte du Raspberry Pi") == "x" and len(app._guide.choices) == len(labels) == 5,
          f"« Vos choix » reprend les reponses (dont le nom du Pi, saisi dans sa fenetre), sans doublon : {labels}")
    ok = wait(lambda: app._guide is not None and app._guide.phase == "done")
    check(ok, f"traitement termine dans le meme panneau (phase {getattr(app._guide, 'phase', None)})")
    if app._guide:
        app._guide._close_clicked()
    pump(0.2)
    check(app._guide is None, "« Terminer » ferme le panneau")

# 2) « Annuler l'installation » a la 2e question : rien ne demarre, le formulaire revient
prep()
mode["cancel_at"] = "quotes"
workers_before = len(app._active_workers)
with mock.patch.object(app, "_pipeline_mode_1_norb", lambda t, c: fake_norb(None, t, c)), \
        mock.patch("RecalBoxDMD_pi_gui.prompt_pi_setup", lambda gui: {"host": "x"}), \
        mock.patch.object(app, "_quotes_offer_previews", lambda: []), \
        mock.patch.object(app, "_set_sd_copy_locked", lambda *a, **k: None), \
        mock.patch.object(app, "_apply_target", lambda k: app.target_var.set(k)):
    app._on_start_clicked()
    pump(0.3)
    check([s[0] for s in seen_questions] == ["target", "quotes"], f"annulation a la 2e question : {[s[0] for s in seen_questions]}")
    check(app._guide is None, "annulation : le panneau est ferme")
    check(not app._is_processing() and len(app._active_workers) == workers_before, "annulation : aucun traitement n'a demarre")
    check(app.nb_top.index(app.nb_top.select()) == app.nb_top.index(app.tab_main), "annulation : on est revenu sur le formulaire de l'onglet Installation")
mode["cancel_at"] = None

# 3) garde-fou : une fenetre modale ouverte -> la question n'est PAS mise dans le panneau
prep()
app._guide_open_questions()
app._guide_q("target")
check(app._guide_q_active(), "phase de questions + onglet Installation : question dans le panneau")
modal = tk.Toplevel(app.root)
modal.grab_set()
check(not app._guide_q_active(), "une fenetre modale est ouverte : la question reste une fenetre (jamais cachee derriere)")
modal.grab_release()
modal.destroy()
app.nb_top.select(app.tab_playlist)
pump(0.2)
check(not app._guide_q_active(), "onglet Playlist visible : la question reste une fenetre")
app.nb_top.select(app.tab_main)
pump(0.2)
app._playlist_temp_mode = True
check(not app._guide_q_active(), "mode temporaire de l'onglet Playlist : la question reste une fenetre")
app._playlist_temp_mode = False
app._guide.close()
app._guide = None

# 4) hors du Mode 1 (pas de panneau) : les popups d'origine, comportement inchange
seen = []
orig_toplevel = tk.Toplevel
check(not app._guide_q_active(), "sans panneau : fenetres d'origine")
check(tk.Toplevel is orig_toplevel and tk.Toplevel.__name__ == "Toplevel", "tk.Toplevel n'est jamais laisse remplace")

app.root.destroy()
print("OK" if not fails else "ECHEC (%d)" % fails, file=sys.__stdout__, flush=True)
sys.exit(1 if fails else 0)
