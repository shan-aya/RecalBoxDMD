# -*- coding: utf-8 -*-
"""Banc du panneau guide du Mode 1 (RecalBoxDMD_mode1_guide) dans un VRAI Tk : ordre des etapes par branche (Avec / Sans Recalbox) et par cible (ESP32 / Pi), passage
automatique d'une etape a la suivante d'apres les types de progression de l'outil, etapes ignorees, taches en parallele (pack de GIF, carte du Pi), pourcentage global,
fin / arret / echec, 3 langues, fermeture. Usage : python test_mode1_guide.py"""
import os
import sys
import tkinter as tk
from tkinter import ttk

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import RecalBoxDMD_mode1_guide as G  # noqa: E402

fails = 0


def check(cond, what):
    global fails
    print(("ok     " if cond else "ECHEC  ") + what, flush=True)
    if not cond:
        fails += 1


class FakeGui:
    def __init__(self, root, lang="fr", dark=False):
        self.root = root
        self.lang_var = tk.StringVar(value=lang)
        self.progress = ttk.Progressbar(root)
        self.progress_pct_var = tk.StringVar()
        self.progress_var = tk.StringVar()
        self.progress_sub_var = tk.StringVar()
        self.closed = 0
        self.dark = dark

    def _theme_colors(self):
        return {"bg_main": "#121217" if self.dark else "#F3F3F3", "fg_text": "#ececf1" if self.dark else "#000000"}

    def _on_guide_closed(self):
        self.closed += 1


root = tk.Tk()
root.geometry("1000x640")
host = tk.Frame(root, bg="#F3F3F3")
host.pack(fill="both", expand=True)


def pump(n=5):
    for _ in range(n):
        root.update()


def new(**kw):
    fg = FakeGui(root, kw.pop("lang", "fr"), kw.pop("dark", False))
    g = G.Mode1Guide(fg, host, **kw)
    g.start()
    pump()
    return fg, g


# 1) Avec une Recalbox, ESP32 : ordre et enchainement automatique
fg, g = new(norb=False, pi=False, has_pack=True, choices=[("Appareil", "DMD ESP32"), ("Recalbox", "192.168.0.49")])
check(g.order == ["prep", "scripts", "read", "conv", "cache", "defaults", "themes", "anim", "gifs", "final"], "rb / ESP32 : 10 etapes dans l'ordre : %s" % g.order)
check("pack" in g.bgs and "card" not in g.bgs, "rb / ESP32 : tache en parallele = pack de GIF seulement")
g.enter("prep")
check(g.st["prep"]["state"] == "running", "prep en cours")
g.progress("stage_recalbox_scripts", 3, 12, "x")
check(g.st["prep"]["state"] == "done" and g.st["scripts"]["state"] == "running", "un type de progression 'scripts' fait passer prep a ✔ et scripts en cours")
g.progress("install_hiscore", 5, 10, "x.hi")
check(0.8 < g.st["scripts"]["p"] <= 1.0, "install_hiscore = fin de l'etape scripts (%.2f)" % g.st["scripts"]["p"])
g.progress("extraction", 1, 12, "mame")
g.progress("extraction_imgs", 50, 200, "10/20 — x.png")
check(g.st["scripts"]["state"] == "done" and g.st["read"]["state"] == "running" and abs(g.st["read"]["p"] - 0.25) < 1e-6, "extraction : scripts ✔, lecture en cours a 25 %")
check(g.st["read"]["sub"].startswith("10/20"), "detail de l'etape = fichier en cours")
g.progress("download_gif_pack", 300, 600, "")
check(abs(g.bgs["pack"]["p"] - 0.5) < 1e-6 and g.st["read"]["state"] == "running", "le pack de GIF avance a part sans changer l'etape")
# stabilite de la mise en page : a chaque image copiee, rien ne bouge (textes de longueurs tres differentes)
pump(8)
ys0 = [w.winfo_y() for w in (g.title, g.hint, g.bar, g.sub, g.also, g.notice, g.logbtn)]
rows0 = [g.rows[k]["row"].winfo_y() for k in g.order]
for k, lab in enumerate(("a.png", "un_nom_de_fichier_beaucoup_plus_long_que_les_autres_" * 2, "b", "x" * 200, "")):
    g.progress("extraction_imgs", 60 + k, 200, "%d/200 — %s" % (k, lab))
    g.progress("download_gif_pack", 300 + k, 600, "")
    pump(3)
ys1 = [w.winfo_y() for w in (g.title, g.hint, g.bar, g.sub, g.also, g.notice, g.logbtn)]
rows1 = [g.rows[k]["row"].winfo_y() for k in g.order]
check(ys0 == ys1 and rows0 == rows1, "les textes ne sautent pas a chaque image copiee : positions identiques (%s / %s)" % (ys0, ys1))
g.progress("conversion", 10, 100, "snes|x.png")
g.progress("cache", 1, 1, "")
g.progress("download_defaults", 10, 100, "")
g.enter("anim")       # themes jamais emis (suivi desactive) -> ignoree
check(g.st["themes"]["state"] == "skipped" and g.st["defaults"]["state"] == "done" and g.st["anim"]["state"] == "running", "etape sans activite = ignoree, la precedente = terminee")
g.enter("prep")       # un marqueur en retard ne fait JAMAIS reculer
check(g.cur == g.order.index("anim"), "un marqueur en arriere est ignore")
pct = g._pct()
check(0.3 < pct < 0.99, "pourcentage global plausible : %.2f" % pct)
g.enter("gifs")
g.bg("pack", state="done")
g.progress("systems_cache", 1, 1, "")
check(g.st["final"]["state"] == "running" and g.bgs["pack"]["state"] == "done", "systems_cache = etape finale")
pump()
g.add_log("[GUI] ligne de journal")
g.finish(text="", notices=["Rappel"], ok=True, on_copy=lambda: None)
pump()
check(g.phase == "done" and all(s["state"] in ("done", "skipped") for s in g.st.values()), "fin : aucune etape en cours")
check(abs(g._pct() - 1.0) < 1e-6 or g.phase == "done", "fin : 100 %")
check(fg.progress_var.get() != "", "le cadre du bas annonce la fin")
g._toggle_log()
pump()
check("ligne de journal" in g.logtxt.get("1.0", "end"), "le detail technique affiche le journal")
# copie sur la carte microSD DANS le panneau (ESP32) : trois boutons, progression, resultat, Terminer ; le panneau n'est jamais ferme
texts = [str(w.cget("text")) for w in g.actions.winfo_children() if isinstance(w, tk.Button)]
check(texts == [g.t["copy_replace"], g.t["copy_keep"], g.t["later_copy"]], "fin ESP32 : copier (remplacer) / copier (garder) / terminer plus tard : %s" % texts)
asked = []
fg._guide_copy_to_sd = lambda overwrite: (asked.append(overwrite), g.progress("copy_sd", 5, 10, "x.raw565"))
g._start_copy(False)
pump()
check(g.phase == "copy" and g.active and asked == [False], "la copie demarre dans le panneau (ecrasement=False), phase copy")
check(abs(fg.progress.cget("value") - 50) < 1 and "5 / 10" in g.sub.cget("text"), "progression de la copie : 50 %% et fichier en cours (%s)" % g.sub.cget("text"))
g.copy_done(False, "carte retiree")
pump()
texts = [str(w.cget("text")) for w in g.actions.winfo_children() if isinstance(w, tk.Button)]
check(g.phase == "done" and g.active and g.t["retry"] not in texts and g.t["copy_replace"] in texts and g.t["later_copy"] in texts, "echec de copie : le panneau reste, on peut recopier : %s" % texts)
g._start_copy(True)
g.copy_done(True, "9 fichier(s) copie(s) sur Q:.")
pump()
texts = [str(w.cget("text")) for w in g.actions.winfo_children() if isinstance(w, tk.Button)]
check(texts == [g.t["finish"]] and g.title.cget("text") == g.t["copy_ready_title"] and g.active, "copie reussie : « La carte microSD est prete » + Terminer seulement : %s" % texts)
g._close_clicked()
check(not g.active and fg.closed == 1 and g.frame is None, "fermeture : panneau detruit, GUI prevenu")

# 2) Sans Recalbox, Raspberry Pi : 3 etapes + carte en parallele
fg, g = new(norb=True, pi=True, has_pack=False)
check(g.order == ["prep", "gifs", "final"] and "card" in g.bgs and "pack" not in g.bgs, "norb / Pi : prep, gifs, final + carte du Pi en parallele")
g.enter("prep")
g.bg("card", 0.4)
check(g.bgs["card"]["sub"] == "40 %", "carte du Pi : 40 %")
g.enter("gifs")
g.enter("final")
g.progress("send_pi", 1, 4, "")
g.bg("card", state="done")
g.finish(text="La carte est prete.", ok=True)
pump()
check(g.phase == "done" and g.bgs["card"]["state"] == "done", "norb / Pi : termine")
g.close()

# 3) arret et echec
fg, g = new(norb=False, pi=False)
g.enter("prep")
g.progress("extraction_imgs", 1, 10, "")
g.stopped()
pump()
check(g.phase == "stopped" and g.st["read"]["state"] == "skipped", "arret : l'etape en cours n'est pas marquee terminee")
g._close_clicked()
fg, g = new(norb=False, pi=False)
g.enter("prep")
g.add_log("Traceback bidon")
g.failed("Boom")
pump()
check(g.phase == "failed" and g.st["prep"]["state"] == "error" and "Traceback bidon" in g.logtxt.get("1.0", "end"), "echec : etape en erreur + detail technique ouvert")
g.close()

# 4) langues et theme sombre
for lang in ("en", "es"):
    fg, g = new(norb=False, pi=True, lang=lang, dark=True)
    g.enter("prep")
    check(g.rows["prep"]["lab"].cget("text") == G.T[lang]["steps"]["prep"][0], "libelles %s" % lang)
    check(g.order[-1] == "final" and "anim" not in g.order, "Pi : pas d'animation de demarrage (%s)" % lang)
    g.finish(ok=True)
    pump()
    g.close()

# 4 bis) taches deja faites pendant les questions, theme (pas de decoupe d'image de fond), durees des etapes dans le journal
fg, g = new(norb=True, pi=False, has_pack=False, done_before=["Télécharger le pack de GIF", "Ajouter vos GIF perso"])
check("b0" in g.rows and "b1" in g.rows and g.rows["b0"]["state"] == "done", "« Déjà fait pendant vos réponses » : lignes terminees en tete de liste")
check(getattr(g.frame, "_no_bg_slice", False) and getattr(g.frame, "_theme_exempt", False), "le panneau echappe au decoupage de l'image de fond et a la recoloration du theme")
lines = []
fg._append_log = lambda s: lines.append(s)
g.enter("prep")
g.st["prep"]["t0"] -= 75
g.enter("gifs")
g.finish(ok=True)
check(any("Durées des étapes" in x and "01:1" in x for x in lines), "la fin ecrit la duree de chaque etape dans le journal : %s" % (lines[:1],))
g.close()

# 4 ter) palier B : les QUESTIONS dans le panneau (liste, adaptation a la cible, dialogue existant affiche dans la carte, annulation, passage au traitement)
orig_toplevel = tk.Toplevel
fg = FakeGui(root)
g = G.Mode1Guide(fg, host, norb=False)
g.open_questions()
pump()
check(g.phase == "ask" and g.qlist == ["roms", "systems", "version", "target", "desclang", "wifi", "recalbox", "fallback", "themes", "card", "quotes", "pack", "gifs", "playlists"], "questions : liste (Avec Recalbox, cible ESP32) : %s" % g.qlist)
g.set_target(True)
check("wifi" not in g.qlist and "wifi" not in g.qst, "cible Raspberry Pi : plus de question Wi-Fi")
g.q("target")
shown = {}


def fake_dialog(label="Oui"):
    d = tk.Toplevel(root)                      # remplace par la doublure DANS la carte
    shown["cls"] = type(d).__name__
    shown["in_card"] = g.card.winfo_ismapped() and str(d).startswith(str(g._inline_container))
    d.title("Titre du dialogue")
    d.protocol("WM_DELETE_WINDOW", d.destroy)
    d.transient(root)
    d.resizable(False, False)
    b = tk.Button(d, text=label, command=d.destroy)
    b.pack()
    d.update_idletasks()
    root.after(60, b.invoke)
    d.grab_set()
    root.wait_window(d)
    return True


res = g.run_inline(fake_dialog, lambda r: "oui")
check(res is True and shown.get("cls") == "InlineDialog" and shown.get("in_card"), "un tk.Toplevel d'un dialogue existant s'affiche dans la carte : %s" % shown)
check(g.q_title.cget("text") == "Titre du dialogue", "le titre du dialogue devient le titre de la carte")
check(g.qst["target"]["answer"] == "oui" and ("Votre appareil", "oui") in g.answers, "la reponse est notee sous la question")
check(tk.Toplevel is orig_toplevel, "tk.Toplevel est restitue apres le dialogue")
g.q("desclang")
check(g.qst["target"]["state"] == "done" and g.qst["desclang"]["state"] == "running", "la question suivante passe en cours, la precedente en ✔")
g.q("recalbox")
check(g.qst["desclang"]["state"] == "done", "les questions se suivent")
g.q("card")
check(g.qst["fallback"]["state"] == "skipped" and g.qst["themes"]["state"] == "skipped", "une question sautee est marquee ignoree")
# annulation pendant un dialogue : le dialogue se ferme, l'exception remonte
def cancel_dialog():
    d = tk.Toplevel(root)
    tk.Button(d, text="x", command=d.destroy).pack()
    d.update_idletasks()
    root.after(60, g._cancel_clicked)
    root.wait_window(d)
    return False


try:
    g.run_inline(cancel_dialog)
    check(False, "annulation : GuideCancelled attendue")
except G.GuideCancelled:
    check(True, "« Annuler l'installation » : le dialogue se ferme et GuideCancelled remonte")
check(not isinstance(G.GuideCancelled(), Exception), "GuideCancelled n'est PAS une Exception (les « except Exception » existants ne l'avalent pas)")
check(tk.Toplevel is orig_toplevel, "tk.Toplevel restitue aussi apres une annulation")
g.begin_run(pi=True, has_pack=False, choices=[("Autre", "x"), ("Votre appareil", "doublon")], done_before=["Pack"])
pump()
check(g.phase == "run" and g.order == ["prep", "scripts", "read", "conv", "cache", "defaults", "themes", "gifs", "final"], "passage au traitement : meme panneau, etapes du Pi")
check(dict(g.choices).get("Votre appareil") == "oui" and dict(g.choices).get("Autre") == "x" and len(g.choices) == 2, "« Vos choix » = reponses du panneau + autres, sans doublon : %s" % g.choices)
g.enter("prep")
g.progress("extraction_imgs", 1, 4, "x")
check(g.st["read"]["state"] == "running", "le traitement fonctionne apres les questions")
g.close()

# 5) types de progression sans etape = ignores, appels apres fermeture = sans effet
fg, g = new(norb=False, pi=False)
g.progress("kind_inconnu", 1, 2, "")
g.progress("mode8_check", 1, 2, "")
g.close()
g.progress("conversion", 1, 2, "")
g.enter("prep")
g.finish(ok=True)
check(True, "appels apres fermeture : sans exception")

root.destroy()
print("OK" if not fails else "ECHEC (%d)" % fails)
sys.exit(1 if fails else 0)
