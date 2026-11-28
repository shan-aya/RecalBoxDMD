# -*- coding: utf-8 -*-
"""Test de l'application REELLE (vrai mainloop Tk) : le panneau guide du Mode 1 (RecalBoxDMD_mode1_guide) branche sur _launch_pipeline_worker / _worker_main /
_on_pipeline_finished. Le traitement lui-meme est SIMULE (types de progression et marqueurs d'etape reels, aucun travail) pour verifier : creation du panneau sur l'onglet
Installation, maintien sur cet onglet (plus de bascule sur Logs), verrou des autres onglets, enchainement des etapes, fin SANS popup, arret, erreur inattendue,
cible Pi (message de la carte), fermeture. Usage : python test_mode1_guide_gui.py"""
import os
import sys
import tempfile
import time
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import RecalBoxDMD_prefs as P  # noqa: E402

_tmp = Path(tempfile.mkdtemp())
P.PREFS_FILE = _tmp / "prefs.json"
os.environ["APPDATA"] = str(_tmp)
os.environ["LOCALAPPDATA"] = str(_tmp)   # journaux de session isoles (jamais ceux de l'utilisateur)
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
    """Boucle d'evenements REELLE (mainloop) pendant `sec` secondes : un thread de travail ne peut appeler after() que si le mainloop tourne (update() seul leve RuntimeError)."""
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


pump(0.5)
popups = []
app._themed_info = lambda *a, **k: popups.append(a)
app._themed_yesno = lambda *a, **k: popups.append(a) or False


def cfg():
    return g.GuiConfig("1", Path(work), [], "", "", False)


def prep_flags(pi=False, norb=False, pack=True):
    app._mode1_no_rb, app._mode1_download_pack, app._mode1_add_custom_gifs = norb, pack, False
    app._mode1_gifpack_bg_thread = None
    app._mode1_scripts_target = None if norb else "192.168.0.49"
    app._mode1_scripts_installed_ok = True
    app._systems_image_lang = "fr"
    app._target_is_pi = lambda: pi


def fake_ok(self_, toolkit, c):
    app._mode1_step("Extraction", "read")
    app._progress_cb("extraction", 1, 2, "mame")
    for i in (10, 50, 100):
        app._progress_cb("extraction_imgs", i, 100, f"{i}/100 — x.png")
        time.sleep(0.05)
    app._mode1_step("Conversion", "conv")
    app._progress_cb("conversion", 5, 10, "snes|a.png")
    app._mode1_step("Cache", "cache")
    app._mode1_step("Defaults", "defaults")
    app._guide_call("enter", "anim")
    app._guide_call("enter", "gifs")
    app._guide_call("bg", "pack", None, "done")
    app._guide_call("enter", "final")
    print("[GUI] DONE mode 1")


# 1) ESP32 / Avec une Recalbox : deroule complet
prep_flags()
shown_log_tab = []
orig_select = app.nb_top.select
with mock.patch.object(app, "_pipeline_mode_1", lambda t, c: fake_ok(None, t, c)), mock.patch.object(app, "_target_is_pi", lambda: False):
    app.nb_top.select(app.tab_main)
    pump(0.2)
    app._launch_pipeline_worker(cfg())
    check(app._guide_active() and app._guide.frame is not None, "le panneau guide est cree au lancement")
    pump(0.15)
    check(app._guide.frame.winfo_ismapped() and app._guide.frame.master is app.tab_main, "il recouvre l'onglet Installation")
    check(app.nb_top.index(app.nb_top.select()) == app.nb_top.index(app.tab_main), "on reste sur l'onglet Installation (pas de bascule sur Logs)")
    # verrou : un autre onglet est refuse, on est ramene a Installation
    try:
        app.nb_top.select(app.tab_advanced)
        pump(0.1)
        check(app.nb_top.index(app.nb_top.select()) == app.nb_top.index(app.tab_main), "pendant le traitement, un autre onglet ramene sur Installation")
    except Exception as e:   # noqa: BLE001
        check(False, f"selection d'onglet : {e}")
    ok = wait(lambda: app._guide is not None and app._guide.phase in ("done", "failed", "stopped"))
    check(ok and app._guide.phase == "done", f"fin du traitement : phase {getattr(app._guide, 'phase', None)}")
    g1 = app._guide
    check(g1.st["read"]["state"] == "done" and g1.st["conv"]["state"] == "done" and g1.st["final"]["state"] == "done", "etapes lecture, conversion et finale terminees")
    check(g1.st["scripts"]["state"] in ("skipped", "done") and g1.st["themes"]["state"] == "skipped", "scripts / themes sans activite : ignorees")
    check(popups == [], f"fin SANS popup ({popups})")
    check("Étape" in app.progress_var.get() or "terminée" in app.progress_var.get().lower(), f"cadre du bas : {app.progress_var.get()!r}")
    check(g1.logbuf and any("DONE mode 1" in x for x in g1.logbuf), "le detail technique a recu le journal")
    pump(0.2)
    g1._close_clicked()
    pump(0.2)
    check(app._guide is None and not g1.active, "« Terminer » ferme le panneau")
    check(app._is_processing() is False, "plus aucun traitement actif")

# 2) arret demande
prep_flags()


def fake_stop(self_, toolkit, c):
    app._mode1_step("Extraction", "read")
    app._progress_cb("extraction_imgs", 10, 100, "")
    tkm.PAUSE.request_stop()
    time.sleep(0.2)


with mock.patch.object(app, "_pipeline_mode_1", lambda t, c: fake_stop(None, t, c)), mock.patch.object(app, "_target_is_pi", lambda: False):
    app._launch_pipeline_worker(cfg())
    wait(lambda: app._guide is not None and app._guide.phase != "run")
    check(app._guide is not None and app._guide.phase == "stopped", f"arret : phase {getattr(app._guide, 'phase', None)}")
    check(popups == [], "arret : aucun popup")
    if app._guide:
        app._guide._close_clicked()
    tkm.PAUSE.request_resume()
    pump(0.2)

# 3) erreur inattendue
prep_flags()


def fake_boom(self_, toolkit, c):
    app._mode1_step("Extraction", "read")
    raise RuntimeError("Boom de test")


with mock.patch.object(app, "_pipeline_mode_1", lambda t, c: fake_boom(None, t, c)), mock.patch.object(app, "_target_is_pi", lambda: False):
    app._launch_pipeline_worker(cfg())
    wait(lambda: app._guide is not None and app._guide.phase != "run")
    check(app._guide is not None and app._guide.phase == "failed", f"erreur : phase {getattr(app._guide, 'phase', None)}")
    check(app._guide.st["read"]["state"] == "error", "erreur : l'etape en cours est en erreur")
    pump(0.2)
    check("Boom de test" in app._guide.logtxt.get("1.0", "end") or "ERREUR INATTENDUE" in app._guide.logtxt.get("1.0", "end"), "erreur : detail technique ouvert avec le journal")
    app._guide._close_clicked()
    pump(0.2)

# 4) cible Raspberry Pi, sans Recalbox : le message de la carte devient l'ecran de fin
prep_flags(pi=True, norb=True, pack=False)


def fake_pi(self_, toolkit, c):
    app._guide_call("enter", "prep")
    app._guide_call("bg", "card", 0.5)
    app._guide_call("enter", "gifs")
    app._guide_call("enter", "final")
    app._pi_card_written = True
    app._pi_final_msg = "La carte est prête (texte de test)."
    app._guide_call("bg", "card", 1.0, "done")


pump(0.8)          # laisse le sondage du journal publier la fenetre « Erreur grave » du test precedent (elle arrive en differe) avant de compter les popups
popups.clear()
with mock.patch.object(app, "_pipeline_mode_1", lambda t, c: fake_pi(None, t, c)), mock.patch.object(app, "_target_is_pi", lambda: True), \
        mock.patch("RecalBoxDMD_pi_gui.start_card_build", lambda gui: setattr(gui, "_pi_card", None)):
    app._mode1_no_rb = True
    app._launch_pipeline_worker(cfg())
    check(app._guide.order == ["prep", "gifs", "final"] and "card" in app._guide.bgs, "Pi sans Recalbox : 3 etapes + carte en parallele")
    wait(lambda: app._guide is not None and app._guide.phase != "run")
    check(app._guide.phase == "done" and "texte de test" in (app._guide.sub.cget("text")), "Pi : le message de la carte est affiche dans le panneau")
    check(popups == [], f"Pi : aucun popup ({popups})")
    check(not app._guide.actions.winfo_children() or all("SD" not in b.cget("text") for b in app._guide.actions.winfo_children()), "Pi : pas de bouton « Copier sur la carte SD »")
    app._guide._close_clicked()
    pump(0.2)

# 5) le panneau est indisponible : repli sur le comportement d'avant (Logs)
prep_flags()
with mock.patch.object(app, "_guide_begin", lambda: False), mock.patch.object(app, "_pipeline_mode_1", lambda t, c: print("[GUI] DONE mode 1")), \
        mock.patch.object(app, "_target_is_pi", lambda: False):
    app.nb_top.select(app.tab_main)
    pump(0.1)
    app._launch_pipeline_worker(cfg())
    wait(lambda: not app._is_processing(), 10)
    pump(0.5)
    check(app._guide is None, "repli : pas de panneau")
    check(any("DONE mode 1" in x["text"] for x in app._log_lines), "repli : le Mode 1 se deroule comme avant (journal)")

app.root.destroy()
print("OK" if not fails else "ECHEC (%d)" % fails, file=sys.__stdout__, flush=True)
sys.exit(1 if fails else 0)
