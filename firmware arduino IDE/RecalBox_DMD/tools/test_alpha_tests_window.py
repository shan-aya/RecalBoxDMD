# -*- coding: utf-8 -*-
"""Test de la fenetre « Tests alpha » du toolkit alpha (module RecalBoxDMD_alpha_tests + bloc Discord de RecalBoxDMD_diag_gui). Aucun acces reseau :
le plan de tests est un petit fichier local. Usage : python test_alpha_tests_window.py"""
import json
import os
import sys
import tempfile
import time
import tkinter as tk
from tkinter import ttk
import types
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
tmp = Path(tempfile.mkdtemp()) / "alpha-tests.json"
plan = {"targets": {"toolkit": "209115"}, "tests": [
    {"id": f"T{i:02d}", "area": ("ESP32", "PI", "ESP32", "ALL", "TOOL")[i - 1], "title": {"fr": f"Test {i}", "en": f"Test {i}"}, "steps": {"fr": ["étape **un**", "étape deux"], "en": ["step one"]},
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
o.dc_code = tk.StringVar(value="ABCD2345")
o.t = lambda k, **kw: k
o._dc_detect = lambda: ({"toolkit": "211115", "channel": "alpha"}, [])
memory = {}
o._at_load = lambda: memory
o._at_save = lambda m: None
mode, pend = {"auto": True}, []
def _send(kind, versions, files, text, on_ok=None, on_fail=None):
    sent.append((kind, text))
    if mode["auto"]:
        on_ok and on_ok()
    else:
        pend.append((on_ok, on_fail))      # envoi lent : la reponse n'arrive pas encore
o._dc_send = _send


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
tree = next(w for w in walk(win) if isinstance(w, ttk.Treeview))
cb = next(w for w in walk(win) if isinstance(w, ttk.Combobox))
leaves = lambda: [i for g in tree.get_children() for i in tree.get_children(g)] if tree.get_children() and tree.get_children(tree.get_children()[0]) else list(tree.get_children())
check(len(tree.get_children()) == 4 and len(leaves()) == 5, "groupe par zone : 4 zones, 5 tests")
check("ESP32 (2)" in tree.item(tree.get_children()[0], "text"), "libelle de zone avec effectif")
check(int(win.geometry().split("x")[0]) >= 1100 and int(tree.column("#0", "width")) >= 340, "fenetre large, colonne des titres assez large")
cb.set("N°")
cb.event_generate("<<ComboboxSelected>>")
pump(3)
check(len(tree.get_children()) == 5 and not tree.get_children(tree.get_children()[0]), "tri par numero : liste plate")
cb.set("Titre")
cb.event_generate("<<ComboboxSelected>>")
pump(3)
check([tree.item(i, "text") for i in tree.get_children()][0].split(" ", 1)[1].startswith("T01"), "tri par titre")
cb.set("Zone")
cb.event_generate("<<ComboboxSelected>>")
pump(3)
check([x["id"] for x in A.sort_tests(plan["tests"], "area", "fr")] == ["T01", "T03", "T02", "T05", "T04"], "ordre des zones ESP32, Pi, Toolkit, General")
tree.selection_set(leaves()[2])
pump(3)
rb = [w for w in walk(win) if isinstance(w, tk.Radiobutton)]
send = next(w for w in walk(win) if isinstance(w, tk.Button) and "Envoyer" in str(w.cget("text")))
pv_w = next(w for w in walk(win) if isinstance(w, tk.Text) and str(w.cget("font")).find("Consolas") >= 0)
pv = lambda: pv_w.get("1.0", "end")
check(len(rb) == 4, "4 resultats possibles")
v = rb[0].getvar(str(rb[0].cget("variable")))
check(v not in A.RESULTS and v != str(rb[0].cget("tristatevalue")), f"aucun resultat precoche a l'ouverture ({v!r})")
rb[1].invoke()
send.invoke()
pump(3)
check(not sent, "KO sans commentaire : refuse")
check("toolkit=" in pv() or "211115" in pv(), "apercu : versions detectees affichees dans la fenetre")
rb[0].invoke()
pump(3)
check("ALPHA-RESULT test=" in pv() and "result=ok" in pv(), "apercu : bloc de resultat affiche avant l'envoi")
send.invoke()
pump(3)
check(sent and sent[0][1].startswith("ALPHA-RESULT test="), f"OK : bloc envoye ({sent})")
check(win.winfo_exists(), "la fenetre Tests alpha reste ouverte apres l'envoi")
check(rb[0].getvar(str(rb[0].cget("variable"))) not in A.RESULTS, "formulaire remis a zero apres l'envoi")
# --- ce qui est fait / ce qui reste a faire
texts = lambda: [tree.item(i, "text") for g in tree.get_children() for i in (tree.get_children(g) or [g])]
prog = next(w for w in walk(win) if isinstance(w, tk.Label) and "faits" in str(w.cget("text")))
check(any(x.startswith("✅") for x in texts()) and sum(x.startswith("⚪") for x in texts()) == 4, "1 test fait (✅), 4 restent a faire (⚪)")
check(prog.cget("text") == "1/5 faits", f"compteur {prog.cget('text')!r}")
filt = [w for w in walk(win) if isinstance(w, ttk.Combobox)][1]
filt.set("Reste à faire"); filt.event_generate("<<ComboboxSelected>>"); pump(3)
check(len(leaves()) == 4, "filtre « Reste a faire » : 4 tests")
filt.set("Faits"); filt.event_generate("<<ComboboxSelected>>"); pump(3)
check(len(leaves()) == 1, "filtre « Faits » : 1 test")
filt.set("Tous"); filt.event_generate("<<ComboboxSelected>>"); pump(3)
# renvoi identique refuse
done_iid = next(i for i in leaves() if tree.item(i, "text").startswith("✅"))
tree.selection_set(done_iid); pump(3)
n_before = len(sent)
next(w for w in walk(win) if isinstance(w, tk.Radiobutton)).invoke()
send.invoke(); pump(3)
check(len(sent) == n_before, "renvoi identique (meme resultat, memes versions) : refuse")
# annulation
wd = next(w for w in walk(win) if isinstance(w, tk.Button) and "Annuler" in str(w.cget("text")))
wd.invoke(); pump(3)
check(sent[-1][1].startswith("ALPHA-RESULT test=") and sent[-1][1].endswith("result=withdraw"), f"annulation envoyee ({sent[-1]})")
check(prog.cget("text") == "0/5 faits" and not any(x.startswith("✅") for x in texts()), "apres annulation : plus aucun test fait")
# versions qui changent : le resultat n'est plus valable (⚠ a refaire)
mem = {"T01": {"result": "ok", "vkey": A.vkey("ESP32", {"esp32_fw": "4.35"}), "ts": 1}}
check(A.status_of(mem["T01"], "ESP32", {"esp32_fw": "4.36"}) == ("old", "⚠"), "autres versions : a refaire")
check(A.status_of(mem["T01"], "ESP32", {"esp32_fw": "4.35"}) == ("done", "✅") and A.status_of(None, "PI", {})[0] == "todo", "memes versions : fait ; sans resultat : a faire")
check(A.progress(plan["tests"], {"T01": mem["T01"]}, {"esp32_fw": "4.35"}) == (1, 5), "compteur du module")
check(A.load_memory("pas du json") == {} and A.load_memory(A.dump_memory(mem)) == mem, "memoire : lecture et ecriture robustes")
# --- envoi LENT : le test est verrouille (⏳), les boutons grises, plus de double clic
mode["auto"] = False
btn = lambda txt: next(w for w in walk(win) if isinstance(w, tk.Button) and txt in str(w.cget("text")))
target = leaves()[0]
tree.selection_set(target); pump(3)
rbs = [w for w in walk(win) if isinstance(w, tk.Radiobutton)]
rbs[0].invoke(); n0 = len(sent)
send.invoke(); pump(3)
check(len(sent) == n0 + 1 and len(pend) == 1, "envoi lent : une seule requete partie")
check(str(btn("Envoyer").cget("state")) == "disabled" and str(btn("Annuler").cget("state")) == "disabled", "boutons grises pendant l'envoi")
check(any(x.startswith("⏳") for x in texts()), "le test en cours est marque ⏳")
check("s" in next(w for w in walk(win) if isinstance(w, tk.Label) and "Envoi en cours" in str(w.cget("text"))).cget("text"), "chrono « Envoi en cours… n s »")
for _ in range(3):                              # plusieurs clics pendant l'attente
    rbs[0].invoke(); send.invoke(); btn("Annuler").invoke(); pump(2)
check(len(sent) == n0 + 1, "clics repetes pendant l'envoi : aucun nouvel envoi")
cb_ok, _fail = pend.pop(); cb_ok(); pump(3)
check(str(btn("Envoyer").cget("state")) == "normal" and not any(x.startswith("⏳") for x in texts()), "envoi termine : boutons reactives, plus de ⏳")
check(any(x.startswith("✅") for x in texts()), "envoi termine : test passe a ✅")
# echec de l'envoi : on libere tout, le test reste a faire
tree.selection_set(leaves()[1]); pump(3)
rbs[0].invoke(); send.invoke(); pump(3)
check(str(btn("Envoyer").cget("state")) == "disabled", "2e envoi lent : boutons grises")
_ok, cb_fail = pend.pop(); cb_fail(); pump(3)
check(str(btn("Envoyer").cget("state")) == "normal" and not any(x.startswith("⏳") for x in texts()), "envoi en echec : boutons reactives, plus de ⏳")
mode["auto"] = True
print("OK" if not fails else f"{fails} echec(s)")
sys.exit(1 if fails else 0)
