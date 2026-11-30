# -*- coding: utf-8 -*-
"""Test de l'application REELLE : verrou d'onglets pendant un traitement. Plus de bascule forcee sur Logs au demarrage ; pendant le traitement seuls la page d'origine et l'onglet Logs
sont accessibles (tout autre onglet est refuse) ; un message d'alerte / d'erreur fait clignoter l'onglet Logs jusqu'a ce qu'on l'ouvre ; le verrou tombe a la fin, sans retour force.
Usage : python test_tab_lock_gui.py"""
import os
import sys
import tempfile
import threading
from pathlib import Path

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


app = g.RetroBoxLEDGui(tkm, Path(tempfile.mkdtemp()))


def pump(sec=0.5):
    app.root.after(int(sec * 1000), app.root.quit)
    app.root.mainloop()


def cur():
    return app.nb_top.select()


pump(2.0)
app.nb_top.select(app.tab_advanced)
pump(0.5)
check(cur() == str(app.tab_advanced), "depart : onglet Avance")

release = threading.Event()
app._start_worker(lambda: release.wait(30))
pump(0.8)
check(cur() == str(app.tab_advanced), "demarrage d'un traitement : on RESTE sur la page (plus de bascule forcee sur Logs)")

app.nb_top.select(app.tab_playlist)
pump(0.5)
check(cur() == str(app.tab_advanced), "traitement en cours : Playlist refuse (retour sur Avance)")
app.nb_top.select(app.tab_main)
pump(0.5)
check(cur() == str(app.tab_advanced), "traitement en cours : Installation refuse")

app.nb_top.select(app.tab_logs)
pump(0.5)
check(cur() == str(app.tab_logs), "traitement en cours : Logs accessible")
app.nb_top.select(app.tab_playlist)
pump(0.5)
check(cur() == str(app.tab_logs), "depuis Logs : Playlist refuse (retour sur Logs, d'ou l'on vient)")
app.nb_top.select(app.tab_advanced)
pump(0.5)
check(cur() == str(app.tab_advanced), "depuis Logs : retour a la page d'origine autorise")

# clignotement de l'onglet Logs sur alerte / erreur
base = app.nb_top.tab(app.tab_logs, "text")
app._append_log("une information banale\n")
pump(0.3)
check(getattr(app, "_logs_alert_job", None) is None, "message d'information : pas de clignotement")
app._append_log("❌ ERREUR : quelque chose a echoue\n")
seen = set()
for _ in range(6):
    pump(0.25)
    seen.add(app.nb_top.tab(app.tab_logs, "text"))
check(getattr(app, "_logs_alert_job", None) is not None and len(seen) == 2 and base in seen, "erreur : l'onglet Logs clignote (%s)" % sorted(seen))
app.nb_top.select(app.tab_logs)
pump(0.5)
check(getattr(app, "_logs_alert_job", None) is None and app.nb_top.tab(app.tab_logs, "text") == base, "ouverture de Logs : clignotement arrete, titre restaure")
app._append_log("⚠️ WARNING : attention\n")
pump(0.3)
check(getattr(app, "_logs_alert_job", None) is None, "alerte recue pendant qu'on est SUR Logs : pas de clignotement")
app.nb_top.select(app.tab_advanced)
pump(0.5)
app._append_log("⚠️ ALERTE : autre chose\n")
pump(0.3)
check(getattr(app, "_logs_alert_job", None) is not None, "alerte recue hors de Logs : clignotement")
app.nb_top.select(app.tab_logs)
pump(0.4)

# fin du traitement : le verrou tombe, aucun retour force
release.set()
pump(1.5)
check(app._origin_tab_idx is None and not app._is_processing(foreground_only=True), "fin du traitement : verrou libere")
cur_before = cur()
check(cur_before == str(app.tab_logs), "fin du traitement : on reste sur Logs (aucun retour force)")
app.nb_top.select(app.tab_playlist)
pump(0.5)
check(cur() == str(app.tab_playlist), "apres le traitement : tous les onglets sont a nouveau accessibles")

# panneau integre de l'onglet Avance (Mode 14, 15, 16, 17, 19) avec une operation en cours : meme verrou
import RecalBoxDMD_advanced_home as ah  # noqa: E402
flag = {"busy": True}
app.nb_top.select(app.tab_advanced)
pump(0.5)
app._adv_home.open_mode("14")
pump(0.5)
ah.open_inline(app, "14", lambda host: setattr(host, "busy_fn", lambda: flag["busy"]))
pump(0.3)
check(app._is_processing(foreground_only=True), "panneau integre occupe : traitement en cours")
app.nb_top.select(app.tab_playlist)
pump(0.5)
check(cur() == str(app.tab_advanced), "panneau integre occupe : Playlist refuse")
app.nb_top.select(app.tab_logs)
pump(0.5)
check(cur() == str(app.tab_logs), "panneau integre occupe : Logs accessible")
flag["busy"] = False
app.nb_top.select(app.tab_playlist)
pump(0.5)
check(cur() == str(app.tab_playlist), "panneau integre libere : tous les onglets accessibles")

print("%d echec(s)" % fails, file=sys.__stdout__)
app.root.destroy()
sys.exit(1 if fails else 0)
