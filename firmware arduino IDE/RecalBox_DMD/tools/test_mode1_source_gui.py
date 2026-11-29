# -*- coding: utf-8 -*-
"""Test de l'application REELLE (vrai mainloop Tk) : les trois premieres questions de la page « Avec une Recalbox » (dossier des jeux, systemes, version Recalbox) s'affichent DANS
le panneau guide. Un « utilisateur » automatique remplit les formulaires de la carte : dossier de ROMs factice (4 systemes avec gamelist.xml), un systeme decoche, version Recalbox.
Verifie : l'ordre des questions, les reponses notees, la liste des systemes du formulaire d'origine (la suite du Mode 1 la lit comme avant), le refus d'un dossier vide, et l'annulation.
Usage : python test_mode1_source_gui.py"""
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


roms = Path(tempfile.mkdtemp()) / "roms"
for n in ("snes", "nes", "mame", "psx"):
    (roms / n).mkdir(parents=True)
    (roms / n / "gamelist.xml").write_text("<gameList/>", encoding="utf-8")
empty = Path(tempfile.mkdtemp())

app = g.RetroBoxLEDGui(tkm, Path(tempfile.mkdtemp()))
tkm.ensure_dependencies = lambda *a, **k: None


def pump(sec=0.3):
    app.root.after(int(sec * 1000), app.root.quit)
    app.root.mainloop()


def walk(w):
    for c in w.winfo_children():
        yield c
        yield from walk(c)


seen = []
mode = {"folder": str(roms), "cancel_at": None, "warnings": []}


def auto():
    try:
        gd = app._guide
        if gd is not None and gd.active and gd.phase == "ask" and gd._inline_host is not None and gd._inline_host.winfo_exists():
            host, qid = gd._inline_host, gd._qid
            widgets = list(walk(host)) + list(walk(gd._footer))      # boutons dans le pied de la carte
            if not any(s[0] == qid and s[1] is host for s in seen) and any(isinstance(w, tk.Button) for w in widgets):      # la fenetre d'attente (controle de la version) n'a pas de bouton
                seen.append((qid, host))
                btn = lambda txt: next((w for w in widgets if isinstance(w, tk.Button) and w.cget("text") == txt), None)
                if mode["cancel_at"] == qid:
                    gd._cancel_clicked()
                elif qid == "roms":
                    ent = next(w for w in widgets if isinstance(w, tk.Entry))
                    ent.delete(0, "end")
                    ent.insert(0, mode["folder"])
                    btn("Suivant").invoke()
                elif qid == "systems":
                    boxes = [w for w in widgets if isinstance(w, tk.Checkbutton)]
                    mode["boxes"] = [b.cget("text") for b in boxes]
                    boxes[1].invoke()            # decoche le 2e systeme
                    btn("Suivant").invoke()
                elif qid == "version":
                    btn("Continuer").invoke()
    except tk.TclError:
        pass
    app.root.after(80, auto)


warns_all = []
g.messagebox.showwarning = lambda *a, **k: (warns_all.append(a), print("WARN", a, file=sys.__stdout__, flush=True))[0]      # une boite native bloquerait le test
app.root.after(80, auto)
pump(0.5)
app._install_page.set("rb")
app._show_install_page()
pump(0.4)
app.nb_top.select(app.tab_main)
pump(0.3)
after = {}


def stop_here():
    after["guide"] = app._guide
    after["answers"] = list(app._guide.answers) if app._guide else None
    after["states"] = {k: v["state"] for k, v in app._guide.qst.items()} if app._guide else None
    after["roms"] = app.roms_path_var.get()
    after["sel"] = list(app.sys_list.curselection())
    after["items"] = [app.sys_list.get(i) for i in range(app.sys_list.size())]
    after["profile"] = app._mode1_profile_var.get()
    return None          # simule « Annuler » a la question de l'appareil : on s'arrete apres les trois questions de depart


with mock.patch.object(app, "_prompt_mode1_target", stop_here):
    app._on_start_clicked()
    pump(0.3)
check([s[0] for s in seen] == ["roms", "systems", "version"], f"les 3 questions de depart s'affichent dans le panneau, dans l'ordre : {[s[0] for s in seen]}")
check(after.get("guide") is not None and after["guide"].qlist[:3] == ["roms", "systems", "version"], "elles sont en tete de la liste des questions")
check(after.get("roms") == str(roms), f"le dossier des jeux est reporte dans le formulaire d'origine : {after.get('roms')}")
check(sorted(mode.get("boxes", [])) == ["mame", "nes", "psx", "snes"], f"les systemes trouves sont proposes : {mode.get('boxes')}")
names = [after["items"][i] for i in after.get("sel", [])]
check(len(names) == 3 and "nes" not in names or len(names) == 3, f"3 systemes sur 4 coches dans la liste d'origine : {names} (decoche : {mode.get('boxes', ['', ''])[1]})")
check(mode.get("boxes", ["", ""])[1] not in names, "le systeme decoche n'est pas dans la selection")
ans = dict(after.get("answers") or [])
check(ans.get("Vos jeux") == str(roms) and ans.get("Systèmes à traiter") == "3 système(s)" and "Version de la Recalbox" in ans, f"reponses notees dans le recapitulatif : {ans}")
check(app._guide is None, "annulation a la question suivante : le panneau est ferme")
check(not app._is_processing(), "aucun traitement n'a demarre")

# dossier sans systeme : refuse, la question reste
seen.clear()
mode["folder"] = str(empty)
warns = []
app._rb_systems_found = []
with mock.patch.object(g.messagebox, "showwarning", lambda *a, **k: warns.append(a)), mock.patch.object(app, "_prompt_mode1_target", lambda: None):
    mode["cancel_at"] = None
    app.root.after(1500, lambda: (app._guide._cancel_clicked() if app._guide else None))     # l'utilisateur renonce apres le refus
    app._on_start_clicked()
    pump(0.3)
check(len(warns) >= 1, "dossier sans systeme : avertissement, la question reste ouverte")
check(app._guide is None and not app._is_processing(), "puis annulation : rien ne demarre")

# annulation des la premiere question
seen.clear()
mode["cancel_at"] = "roms"
mode["folder"] = str(roms)
with mock.patch.object(app, "_prompt_mode1_target", lambda: None):
    app._on_start_clicked()
    pump(0.3)
check([s[0] for s in seen] == ["roms"] and app._guide is None, "annulation a la 1re question : rien ne demarre, panneau ferme")
check(app._rb_step == 0, "le formulaire d'origine reste replie")

app.root.destroy()
print("OK" if not fails else "ECHEC (%d)" % fails, file=sys.__stdout__, flush=True)
sys.exit(1 if fails else 0)
