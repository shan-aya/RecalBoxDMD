# -*- coding: utf-8 -*-
"""Test de l'application REELLE : le badge d'avis « ⚠ n » a cote du selecteur de cible CLIGNOTE tant que l'avis n'a pas ete ouvert (couleurs normales / inversees),
cesse de clignoter apres l'ouverture du detail, repart pour un avis modifie, disparait a 0. Usage : python test_compat_badge_blink.py"""
import os
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
os.environ["APPDATA"] = os.environ["LOCALAPPDATA"] = tempfile.mkdtemp()
import RecalBoxDMD_tool as tkm  # noqa: E402
import RecalBoxDMD_GUI as g  # noqa: E402

fails = 0


def check(cond, what):
    global fails
    print(("ok     " if cond else "ECHEC  ") + what, file=sys.__stdout__, flush=True)
    if not cond:
        fails += 1


app = g.RetroBoxLEDGui(tkm, Path(tempfile.mkdtemp()))
for _ in range(10):
    app.root.update()
btn = app._compat_btn


def sample(seconds=1.4, step=0.05):
    seen = set()
    t0 = time.time()
    while time.time() - t0 < seconds:
        app.root.update()
        seen.add((str(btn.cget("bg")).upper(), str(btn.cget("fg")).upper()))
        time.sleep(step)
    return seen


def info(text):
    return {"title": "t", "text": text, "labels": [], "actions": [], "later": "OK", "lang": "fr", "download_url": "", "notes": None, "commit": lambda: None}


banner_bg = app._TARGET_COLORS[app._target_key()][0].upper()
check(not btn.winfo_manager(), "aucun avis : badge masque")
app._compat_info = info("avis A")
app._update_compat_badge(2)
app.root.update()
check(bool(btn.winfo_manager()) and btn.cget("text") == "\u26a0 2", "avis : badge « ⚠ 2 » affiche : %r" % btn.cget("text"))
seen = sample()
check(("#B00020", "#FFFFFF") in seen and (banner_bg, "#B00020") in seen, "le badge CLIGNOTE : couleurs normales et inversees alternent : %s" % sorted(seen))
check(app._compat_blink_job is not None, "tache de clignotement active")

# changement de cible pendant le clignotement : le badge reste lisible (jamais texte blanc sur fond du bandeau)
for tgt in ("pi", "esp", "pi", "esp"):
    app._apply_target(tgt, save=False, resync=False)
    app.root.update()
    bg, fg = str(btn.cget("bg")).upper(), str(btn.cget("fg")).upper()
    check((bg, fg) in {("#B00020", "#FFFFFF"), (app._TARGET_COLORS[tgt][0].upper(), "#B00020")}, "cible %s : couleurs du badge coherentes (%s / %s)" % (tgt, bg, fg))

# ouverture du detail = avis vu : plus de clignotement, badge toujours la
app._ask_update_choice = lambda *a, **k: None
app._show_compat_details()
seen = sample(1.3)
check(len(seen) == 1 and app._compat_blink_job is None, "detail ouvert : le badge cesse de clignoter (couleurs fixes) : %s" % sorted(seen))
check(bool(btn.winfo_manager()), "detail ouvert : le badge reste affiche tant que l'avis existe")
app._update_compat_badge(2)
seen = sample(1.3)
check(len(seen) == 1, "meme avis rafraichi : pas de nouveau clignotement")

# avis modifie : repart
app._compat_info = info("avis B (nouveau)")
app._update_compat_badge(3)
seen = sample()
check(btn.cget("text") == "\u26a0 3" and len(seen) == 2, "avis modifie : le badge « ⚠ 3 » clignote a nouveau")

# plus d'avis : masque et arrete
app._update_compat_badge(0)
app.root.update()
check(not btn.winfo_manager() and app._compat_blink_job is None, "plus d'avis : badge masque, clignotement arrete")
app.root.destroy()
print("OK" if not fails else f"{fails} echec(s)", file=sys.__stdout__, flush=True)
sys.exit(1 if fails else 0)
