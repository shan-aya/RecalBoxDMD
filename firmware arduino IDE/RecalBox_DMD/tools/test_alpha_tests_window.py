# -*- coding: utf-8 -*-
"""Test de la fenetre « Tests alpha » du toolkit alpha (module RecalBoxDMD_alpha_tests + bloc Discord de RecalBoxDMD_diag_gui). Aucun acces reseau :
le plan de tests est un petit fichier local. Usage : python test_alpha_tests_window.py"""
import json
import os
import sys
import tempfile
import time
import tkinter as tk
import types
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
tmp = Path(tempfile.mkdtemp()) / "alpha-tests.json"
plan = {"targets": {"toolkit": "209115"}, "tests": [
    {"id": f"T{i:02d}", "area": "ESP32", "title": {"fr": f"Test {i}", "en": f"Test {i}"}, "steps": {"fr": ["étape **un**", "étape deux"], "en": ["step one"]},
     "expect": {"fr": "ça marche", "en": "it works"}, "warn": {}} for i in range(1, 6)]}
tmp.write_text(json.dumps(plan, ensure_ascii=False), "utf-8")
os.environ["DMD_ALPHA_TESTS"] = tmp.as_uri()
import RecalBoxDMD_alpha_tests as A  # noqa: E402
import RecalBoxDMD_diag_gui as g  # noqa: E402

fails = 0


def check(cond, what):
    global fails
    print(("ok     " if cond else "ECHEC  ") + what)
    fails += 0 if cond else 1


d = A.load_tests(force=True)
check(len(d["tests"]) == 5 and A.title_of(d["tests"][0], "fr") == "T01 — Test 1", "plan lu et titre")
txt = A.test_text(d["tests"][0], "fr")
check("Étapes" in txt and "**" not in txt and "ça marche" in txt, "texte du test sans Markdown")
check(A.result_block("t05", "ko", "pi", " bandeau noir ") == "ALPHA-RESULT test=T05 result=ko device=pi\nbandeau noir", "bloc de resultat (KO, appareil, commentaire)")
check(A.result_block("T01", "ok") == "ALPHA-RESULT test=T01 result=ok", "bloc de resultat (OK)")
for bad in (("T01", "bof"), ("", "ok")):
    try:
        A.result_block(*bad)
        check(False, f"{bad} doit lever")
    except ValueError:
        check(True, f"{bad} refuse")
A.URL = "file:///inexistant.json"
A._CACHE["data"] = None
try:
    A.load_tests(force=True)
    check(False, "plan injoignable doit lever")
except A.AlphaTestsError:
    check(True, "plan injoignable : erreur claire")
A.URL = tmp.as_uri()
A._CACHE["data"] = None

cls = next(c for c in vars(g).values() if isinstance(c, type) and hasattr(c, "at_open"))
root = tk.Tk()
sent, q = [], []
o = object.__new__(cls)
o.bg, o.fg, o.bg_action = "#fff", "#000", "#ff0"
o.gui = types.SimpleNamespace(root=root, lang_var=types.SimpleNamespace(get=lambda: "fr"))
o._post = lambda fn, *a: q.append((fn, a))
o.dc_start = lambda kind="support", extra="": sent.append((kind, extra))


def pump(n=60):
    for _ in range(n):
        while q:
            fn, a = q.pop(0)
            fn(*a)
        root.update()
        time.sleep(0.02)


def walk(w):
    yield w
    for c in w.winfo_children():
        yield from walk(c)


o.at_open()
pump()
win = next(w for w in root.winfo_children() if isinstance(w, tk.Toplevel))
lb = next(w for w in walk(win) if isinstance(w, tk.Listbox))
check(lb.size() == 5, "fenetre : 5 tests listes")
lb.selection_set(2)
lb.event_generate("<<ListboxSelect>>")
pump(3)
rb = [w for w in walk(win) if isinstance(w, tk.Radiobutton)]
send = next(w for w in walk(win) if isinstance(w, tk.Button))
check(len(rb) == 4, "4 resultats possibles")
rb[1].invoke()
send.invoke()
pump(3)
check(not sent, "KO sans commentaire : refuse")
rb[0].invoke()
send.invoke()
pump(3)
check(sent == [("test", "ALPHA-RESULT test=T03 result=ok")], f"OK : bloc envoye ({sent})")
print("OK" if not fails else f"{fails} echec(s)")
sys.exit(1 if fails else 0)
