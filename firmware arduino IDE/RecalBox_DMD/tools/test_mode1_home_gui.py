# -*- coding: utf-8 -*-
"""Test de l'application REELLE (vrai mainloop Tk) : la page d'ACCUEIL de l'onglet Installation (RecalBoxDMD_mode1_home). Verifie : le cadre recouvre l'onglet a l'etape 0, les deux
cartes changent de page (et memorisent le choix), « Commencer » (Avec une Recalbox) fait passer le formulaire d'origine a l'etape 1 et l'accueil se masque, il revient quand le
formulaire se replie, il se masque pendant un panneau guide, les detections ne bloquent pas et leur resultat s'affiche (Recalbox absente -> avis sans bloquer « Commencer »).
Usage : python test_mode1_home_gui.py"""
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
import RecalBoxDMD_mode1_home as H  # noqa: E402

fails = 0


def check(cond, what):
    global fails
    print(("ok     " if cond else "ECHEC  ") + what, file=sys.__stdout__, flush=True)
    if not cond:
        fails += 1


# detections factices : la Recalbox est absente, la carte du DMD est la
H.check_recalbox = lambda tk_, pf: (False, "")
H.check_device = lambda tk_, pf, pi: ("found", "E: · 14,8 Go")
app = g.RetroBoxLEDGui(tkm, Path(tempfile.mkdtemp()))
tkm.ensure_dependencies = lambda *a, **k: None


def pump(sec=0.3):
    app.root.after(int(sec * 1000), app.root.quit)
    app.root.mainloop()


def shown():
    h = app._mode1_home
    return h is not None and h.frame is not None and h.frame.winfo_exists() and bool(h.frame.winfo_manager())


def texts():
    out = []

    def walk(w):
        for c in w.winfo_children():
            try:
                out.append(str(c.cget("text")))
            except tk.TclError:
                pass
            walk(c)
    walk(app._mode1_home.frame)
    return out


pump(1.5)
app.nb_top.select(app.tab_main)
pump(1.0)
check(getattr(app, "_mode1_home", None) is not None, "l'accueil est cree")
check(shown(), "l'accueil recouvre l'onglet Installation a l'etape 0")
tx = texts()
check(any("Commencer l'installation" in t for t in tx), "le bouton « Commencer l'installation » est la")
check(any(t.startswith("Recalbox introuvable") for t in tx), "Recalbox absente : avis affiche")
check(any("Quitter" == t for t in tx), "« Quitter » est present (lien discret)")

# appareil : seul aiguillage (carte SD vierge, DMD absent a la 1re installation)
tx = texts()
check("DMD ESP32" in tx and "Raspberry Pi" in tx, "l'accueil propose le choix ESP32 / Raspberry Pi")
check(any(t.startswith("Carte microSD de 8 Go") or t.startswith("Carte microSD") for t in tx) and not any("détectée" in t for t in tx), "prerequis de l'appareil : information, jamais une detection de la carte")
app._mode1_home._choose_device("esp")
pump(1.0)
check(app._target_key() == "esp" and any(t.startswith("Carte microSD de 8 Go") for t in texts()), "choix ESP32 : cible changee, prerequis suivis")
app._mode1_home._choose_device("pi")
pump(1.0)
check(app._target_key() == "pi" and any(t.startswith("Carte microSD") for t in texts()), "choix Raspberry Pi : cible changee, prerequis suivis")
app._home_target_chosen = True
check(app._mode1_target_answer() == "pi", "appareil choisi sur l'accueil : la question du guide n'est pas posee")
app._guide_open_questions()
check("target" not in app._guide.qlist, "... et elle n'est plus dans la liste des questions du panneau")
app._guide.close()
app._guide = None
app._home_target_chosen = False
pump(0.8)

# cartes : Sans Recalbox
app._mode1_home._choose("norb")
pump(1.2)
check(app._install_norb_view and shown(), "carte « Sans Recalbox » : page changee, accueil toujours affiche")
check(P.get("install_page") == "norb" if hasattr(P, "get") else True, "le choix de page est memorise")
check(not any(t.startswith("Recalbox introuvable") or t == "Recalbox trouvée" for t in texts()), "page Sans Recalbox : pas de verification de la Recalbox")
app._mode1_home._choose("rb")
pump(1.2)
check(not app._install_norb_view, "carte « Avec une Recalbox » : retour")

# « Commencer » (Avec une Recalbox) : le formulaire d'origine passe a l'etape 1, l'accueil se masque
started = []
with mock.patch.object(app, "_validate_roms_step", lambda: object()), mock.patch.object(app, "_guided_source_questions", lambda: "fallback"):      # repli : formulaire d'origine
    app._mode1_home._go()
    pump(0.8)
check(app._rb_step == 1, f"« Commencer » (repli, panneau indisponible) : le formulaire passe a l'etape 1 (etape {app._rb_step})")
check(not shown(), "l'accueil se masque pendant le formulaire (etape 1)")
app._rb_step = 0
app._apply_install_view()
pump(1.0)
check(shown(), "le formulaire se replie : l'accueil revient")

# panneau guide ouvert : accueil masque
app._guide_open_questions()
pump(0.8)
check(app._guide is not None and app._guide.active and not shown(), "panneau guide ouvert : l'accueil est masque")
app._guide.close()
app._guide = None
pump(1.0)
check(shown(), "panneau guide ferme : l'accueil revient")

# autre onglet : masque
app.nb_top.select(app.tab_playlist)
pump(0.8)
check(not shown(), "autre onglet : l'accueil est masque")
app.nb_top.select(app.tab_main)
pump(0.8)
check(shown(), "retour sur Installation : l'accueil revient")

app._mode1_home.stop()
app.root.destroy()
print("OK" if not fails else "ECHEC (%d)" % fails, file=sys.__stdout__, flush=True)
sys.exit(1 if fails else 0)
