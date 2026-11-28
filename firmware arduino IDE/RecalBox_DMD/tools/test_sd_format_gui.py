# -*- coding: utf-8 -*-
"""Test du popup « Carte SD » du Mode 1 : bouton « Formater en FAT32… » (vrai mainloop Tk, AUCUN formatage reel : le module fat32_format est simule).
Usage : python test_sd_format_gui.py"""
import os
import sys
import tempfile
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
import fat32_format as f32  # noqa: E402

fails = 0


def check(cond, what):
    global fails
    print(("ok     " if cond else "ECHEC  ") + what, file=sys.__stdout__, flush=True)
    if not cond:
        fails += 1


app = g.RetroBoxLEDGui(tkm, Path(tempfile.mkdtemp()))
for _ in range(25):
    app.root.update()

state = {"fs": "exFAT", "asks": [], "ask_ans": [True, True], "launched": [], "uac": True, "describe": {"Model": "Generic SD", "Size": 63864569856}, "prog": (["PCT 100"], True, "OK")}


def fake_ask(title, msg, **k):
    state["asks"].append(msg)
    return state["ask_ans"].pop(0) if state["ask_ans"] else False


def fake_list(any_target=False):
    return [("E:", "NO LABEL" if state["fs"] != "FAT32" else "RECALBOXDMD", "59.5 GB", state["fs"])]


def fake_launch(jp):
    state["launched"].append(jp)
    return state["uac"]


jobs = []
with mock.patch.object(g.messagebox, "askyesno", fake_ask), mock.patch.object(tkm, "_list_removable_drives_ex", fake_list), \
        mock.patch.object(f32, "describe_drive", lambda l: state["describe"]), mock.patch.object(f32, "write_job", lambda j: jobs.append(j) or Path("job.json")), \
        mock.patch.object(f32, "launch_elevated", fake_launch), mock.patch.object(f32, "read_progress", lambda jp: state["prog"]):

    steps = []

    def lbl():
        d = app._sd_dialog_fmt_btn.winfo_toplevel()
        return [w for w in d.winfo_children()[0].winfo_children() if w.winfo_class() == "Label"][-1].cget("text")

    def click():
        app._sd_dialog_fmt_btn.invoke()

    def s1():       # annulation a la 1re confirmation
        state["ask_ans"][:] = [False]
        click()
        check(len(state["asks"]) == 1 and not state["launched"], "1re confirmation refusee : rien n'est lance")
        check("E:" in state["asks"][0] and "Generic SD" in state["asks"][0] and "exFAT" in state["asks"][0] and "EFFAC" in state["asks"][0], "la confirmation nomme lecteur, carte, systeme et l'effacement")

    def s2():       # annulation a la 2e
        state["asks"].clear()
        state["ask_ans"][:] = [True, False]
        click()
        check(len(state["asks"]) == 2 and not state["launched"], "2e confirmation refusee : rien n'est lance")

    def s3():       # lecteur non formatable (disque systeme / non amovible)
        state["asks"].clear()
        state["describe"] = None
        click()
        check(not state["asks"] and not state["launched"] and "amovible" in lbl(), f"lecteur refuse par describe_drive : message, aucune question ({lbl()[:50]})")
        state["describe"] = {"Model": "Generic SD", "Size": 63864569856}

    def s4():       # UAC refuse
        state["ask_ans"][:] = [True, True]
        state["uac"] = False
        click()
        check(len(state["launched"]) == 1 and "administrateur" in lbl(), f"UAC refuse : message ({lbl()[:60]})")
        state["uac"] = True

    def s5():       # echec du processus eleve
        state["launched"].clear()
        state["ask_ans"][:] = [True, True]
        state["prog"] = (["ERREUR"], True, "ERR: OSError: volume utilise")
        click()

    def s5b():
        check("volume utilise" in lbl() and "Échec" in lbl(), f"echec du formatage : raison affichee ({lbl()[:70]})")

    def s6():       # succes
        state["launched"].clear()
        state["ask_ans"][:] = [True, True]
        state["prog"] = (["PCT 100"], True, "OK")
        state["fs"] = "FAT32"          # la carte apparaitra en FAT32 apres le rescan
        click()

    def s6b():
        t = lbl()
        check("formatée en FAT32" in t, f"succes : message ({t[:60]})")
        d = app._sd_dialog_fmt_btn.winfo_toplevel()

        def _find(w):
            for c in w.winfo_children():
                if c.winfo_class() == "Listbox":
                    return c
                r = _find(c)
                if r is not None:
                    return r
        lb = _find(d)
        check("RECALBOXDMD" in lb.get(0) and "FAT32" in lb.get(0) and lb.curselection() == (0,), f"la liste est rafraichie et la carte reselectionnee ({lb.get(0)})")
        job = jobs[-1]
        check(job["letter"] == "E:" and job["label"] == "RECALBOXDMD" and job["expected_model"] == "Generic SD" and job["expected_size"] == 63864569856, f"tache elevee : lecteur / nom / modele / taille ({job})")
        d.destroy()

    def _safe(fn):
        def w():
            try:
                fn()
            except Exception:   # noqa: BLE001
                import traceback
                print(traceback.format_exc(), file=sys.__stdout__)
        return w

    seq = [(300, s1), (500, s2), (500, s3), (500, s4), (500, s5), (1500, s5b), (200, s6), (1500, s6b)]
    t = 0
    for dt, fn in seq:
        t += dt
        app.root.after(t, _safe(fn))
    def _watchdog():      # garde-fou : si une etape a echoue, on ferme le popup au lieu de bloquer
        for w in app.root.winfo_children():
            if w.winfo_class() == "Toplevel":
                check(False, "popup toujours ouvert apres la sequence (une etape a echoue)")
                w.destroy()
    app.root.after(t + 4000, _watchdog)
    res = app._prompt_sd_card_dialog(min_gb=8.0)
    check(res is None, "le popup se ferme sans choix (aucune lettre renvoyee)")

# bouton present et libelle dans les 3 langues
for lang in ("fr", "en", "es"):
    ui = g.UI_TRANSLATIONS[lang]
    check(all(k in ui for k in ("sdcard_fmt_btn", "sdcard_fmt_confirm", "sdcard_fmt_confirm2", "sdcard_fmt_unsafe", "sdcard_fmt_done", "sdcard_fmt_err", "sdcard_fmt_timeout")), f"{lang} : chaines du formatage presentes")

print("OK" if not fails else f"{fails} ECHEC(S)", file=sys.__stdout__)
sys.exit(1 if fails else 0)


