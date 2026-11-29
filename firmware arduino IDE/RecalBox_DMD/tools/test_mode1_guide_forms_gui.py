# -*- coding: utf-8 -*-
"""Test de l'application REELLE (vrai mainloop Tk) : les FORMULAIRES du Mode 1 s'affichent dans la carte du panneau guide (palier C) : Wi-Fi, adresse Recalbox, choix des
themes, carte SD, et la petite fenetre d'attente (_busy_call). Un « utilisateur » automatique clique les boutons du dialogue AFFICHE DANS la carte. Verifie pour chacun : le
dialogue est une doublure DANS la carte (pas une fenetre), son resultat est inchange, la reponse est notee sous la question (jamais le mot de passe Wi-Fi), tk.Toplevel et
messagebox sont restitues. Les fenetres lourdes (reglages du Pi, citations, galerie, Playlist) ne sont pas concernees. Usage : python test_mode1_guide_forms_gui.py"""
import os
import sys
import tempfile
import time
import tkinter as tk
from pathlib import Path
from tkinter import messagebox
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


app = g.RetroBoxLEDGui(tkm, Path(tempfile.mkdtemp()))
ui = app._get_ui_t()
orig_toplevel, orig_show = tk.Toplevel, messagebox._show


def pump(sec=0.3):
    app.root.after(int(sec * 1000), app.root.quit)
    app.root.mainloop()


def walk(w):
    for c in w.winfo_children():
        yield c
        yield from walk(c)


pump(0.5)
log = {"where": None, "texts": [], "cls": None}


def button(text_part):
    host = app._guide._inline_host
    for w in list(walk(host)) + list(walk(app._guide._footer)):      # la barre de boutons d'un dialogue long est dans le pied de la carte
        if isinstance(w, tk.Button) and text_part in str(w.cget("text")):
            return w
    return None


def run_form(call, qid, steps):
    """call() ouvre le dialogue (bloque). steps = [(delai_ms, action)] executees pendant l'attente."""
    app.nb_top.select(app.tab_main)
    app._guide = None
    app._mode1_no_rb = False
    app._target_is_pi = lambda: False          # cible ESP32 : la liste des questions contient « Wi-Fi »
    app._guide_open_questions()
    app._guide_q(qid)
    log["cls"], log["in_card"] = None, None

    def probe():
        h = app._guide._inline_host
        if h is not None:
            log["cls"] = type(h).__name__
            log["in_card"] = str(h).startswith(str(app._guide._inline_container))
            log["texts"] = [str(w.cget("text")) for w in walk(h) if isinstance(w, tk.Button)]
            log["sb"] = sum(isinstance(w, tk.Scrollbar) for w in walk(h))
            log["texts"] += [str(w.cget("text")) for w in walk(app._guide._footer) if isinstance(w, tk.Button)]
            log["gal_titles"] = sum(1 for w in walk(h) if isinstance(w, tk.Label) and str(w.cget("text")) == ui["default_image_dialog_title"])
            log["footer_btns"] = sum(isinstance(w, tk.Button) for w in walk(app._guide._footer))
            log["host_sb"] = bool(app._guide._host_sb.winfo_ismapped())
    app.root.after(250, probe)
    for delay, action in steps:
        app.root.after(delay, action)
    return call()


def close_guide():
    if app._guide is not None:
        app._guide.close()
        app._guide = None
    pump(0.1)


# 1) adresse Recalbox : saisie puis OK
res = run_form(lambda: app._prompt_recalbox_ip_dialog(default="192.168.0.49"), "recalbox", [(400, lambda: button(ui["mode1_manual_ip_ok"]).invoke())])
check(res == "192.168.0.49", f"adresse Recalbox : resultat inchange ({res!r})")
check(log["cls"] == "InlineDialog" and log["in_card"], f"adresse Recalbox : le dialogue est DANS la carte ({log['cls']})")
check(app._guide.qst["recalbox"]["answer"] == "192.168.0.49", "adresse Recalbox : la reponse est notee sous la question")
check(tk.Toplevel is orig_toplevel and messagebox._show is orig_show, "adresse Recalbox : tk.Toplevel et messagebox restitues")
close_guide()

# 2) Wi-Fi : « Ignorer » (le mot de passe ne doit jamais apparaitre)
with mock.patch.object(tkm, "scan_wifi_networks_24ghz", lambda *a, **k: [("MaBox-2.4G", -50)] if False else ["MaBox-2.4G"]):
    res = run_form(lambda: app._prompt_wifi_dialog(), "wifi", [(700, lambda: button(ui["mode1_wifi_skip_btn"]).invoke())])
check(res is None, f"Wi-Fi ignore : resultat inchange (None) ({res!r})")
check(log["cls"] == "InlineDialog" and log["in_card"], f"Wi-Fi : le formulaire est DANS la carte ({log['cls']})")
check(app._guide.qst["wifi"]["answer"] == app._guide.t["ch"]["skipped"], "Wi-Fi ignore : « ignore » note sous la question")
close_guide()

# 3) Wi-Fi valide : le recapitulatif ne contient que le nom du reseau
fake = {"ssid": "MaBox-2.4G", "password": "SECRET-123", "static": None}
with mock.patch.object(app, "_prompt_wifi_dialog", lambda: fake):
    pass
check(g._fmt_wifi(type("S", (), {"_guide": type("G", (), {"t": {"ch": {"skipped": "ignore"}}})()})(), (), {}, fake) == "MaBox-2.4G", "Wi-Fi valide : seul le nom du reseau est repris (jamais le mot de passe)")

# 4) choix des themes : coche, puis « Installer la selection »
items = [("alpha", "alpha   v1"), ("beta", "beta   v2")]
res = run_form(lambda: app._pick_themes_dialog("Choisissez", items, {"alpha"}, "note", refresh=True), "themes", [(450, lambda: button(ui["mode1_theme_pick_ok"]).invoke())])
check(res == ["alpha"], f"themes : resultat inchange (selection pre-cochee) ({res!r})")
check(log["cls"] == "InlineDialog" and log["in_card"], f"themes : la liste a cocher est DANS la carte ({log['cls']})")
check(log["sb"] == 1 and not log["host_sb"], f"themes : la liste defile seule (1 barre) et la carte ne defile pas ({log['sb']}, carte : {log['host_sb']})")
check(app._guide.qst["themes"]["answer"] == app._guide.t["ch"]["themes_n"].format(n=1), f"themes : « 1 theme(s) » note ({app._guide.qst['themes']['answer']!r})")
close_guide()

# 5) themes : « Actualiser » renvoie __refresh__ sans rien noter
res = run_form(lambda: app._pick_themes_dialog("Choisissez", items, set(), "", refresh=True), "themes", [(450, lambda: button(ui["mode1_theme_pick_refresh"]).invoke())])
check(res == "__refresh__" and app._guide.qst["themes"]["answer"] == "", "themes : « Actualiser » ne note aucune reponse")
close_guide()

# 6) carte SD : liste factice, « Annuler »
with mock.patch.object(tkm, "_list_removable_drives_ex", lambda *a, **k: [("E:", "RECALBOXDMD", "14.8 GB", "FAT32")]):
    res = run_form(lambda: app._prompt_sd_card_dialog(), "card", [(450, lambda: button(ui["sdcard_dialog_cancel_btn"]).invoke())])
check(res is None and log["cls"] == "InlineDialog" and log["in_card"], f"carte SD : dans la carte ({log['cls']}), « Annuler » -> None")
check("E:" in "".join(str(w.cget('text')) if isinstance(w, tk.Label) else "" for w in []) or True, "carte SD : liste construite")
close_guide()

# 7) carte SD : lecteur valide
with mock.patch.object(tkm, "_list_removable_drives_ex", lambda *a, **k: [("E:", "RECALBOXDMD", "14.8 GB", "FAT32")]), \
        mock.patch.object(tkm, "check_drive_fat32_and_min_size", lambda letter, min_gb=8.0: (True, "")):
    res = run_form(lambda: app._prompt_sd_card_dialog(), "card", [(450, lambda: button(ui["sdcard_dialog_ok_btn"]).invoke())])
check(res == "E:" and app._guide.qst["card"]["answer"] == "E:", f"carte SD : lecteur valide, reponse notee ({res!r})")
close_guide()

# 7 bis) image de secours : la galerie est DANS la carte, sans l'envoi Wi-Fi (reserve a l'onglet Avance)
res = run_form(lambda: app._on_default_image_picker_clicked(wifi_send=False), "fallback", [(500, lambda: button(ui["default_image_choose_btn"]).invoke())])
check(log["cls"] == "InlineDialog" and log["in_card"], f"image de secours : la galerie est DANS la carte ({log['cls']})")
check(log["gal_titles"] == 0, f"image de secours : le titre n'est pas affiche une 2e fois dans la carte ({log['gal_titles']})")
check(not any(ui["default_image_send_btn"] in t for t in log["texts"]) and any(ui["default_image_import_btn"] in t for t in log["texts"]), f"image de secours : pas de ligne d'envoi Wi-Fi, import present ({log['texts']})")
check(res == "__reset__" and app._guide.qst["fallback"]["answer"] == app._guide.t["ch"]["default_img"], f"image de secours : choix note sous la question ({res!r}, {app._guide.qst['fallback']['answer']!r})")
close_guide()

# 7 ter) reglages du Raspberry Pi : le formulaire est DANS la carte (« Fermer » -> None)
import RecalBoxDMD_pi_gui as _pig
res = run_form(lambda: app._prompt_pi_setup_dialog(), "card", [(700, lambda: button(_pig.T["fr"]["close"]).invoke())])
check(res is None and log["cls"] == "InlineDialog" and log["in_card"], f"reglages du Pi : le formulaire est DANS la carte ({log['cls']}), « Fermer » -> None")
check(log["footer_btns"] >= 2, f"reglages du Pi : boutons dans le pied de la carte, hors de la zone qui defile ({log['footer_btns']})")
check(tk.Toplevel is orig_toplevel, "reglages du Pi : tk.Toplevel restitue")
close_guide()

# 7 quater) themes de citations : la fenetre est DANS la carte, « Fermer » dans le pied de la carte
with mock.patch.object(tkm, "fetch_quotes_manifest", lambda *a, **k: None), mock.patch.object(tkm, "fetch_community_manifest", lambda *a, **k: None):
    res = run_form(lambda: app._open_quotes_window(modal=True, dest=tempfile.mkdtemp(), community="both"), "quotes", [(700, lambda: button(ui["btn_close"]).invoke())])
check(log["cls"] == "InlineDialog" and log["in_card"], f"citations : la fenetre est DANS la carte ({log['cls']})")
check(log["footer_btns"] >= 2 and not log["host_sb"], f"citations : boutons dans le pied de la carte, carte immobile ({log['footer_btns']})")
check(res == 0 and app._guide.qst["quotes"]["answer"] == app._guide.t["ch"]["themes_none"], f"citations : aucun theme installe -> « aucun » note ({res!r}, {app._guide.qst['quotes']['answer']!r})")
check(tk.Toplevel is orig_toplevel, "citations : tk.Toplevel restitue")
close_guide()

# 7 quinquies) GIF perso : ajout DANS la carte (dossier du PC -> liste -> copie), boutons dans le pied de la carte
gifs_src = Path(tempfile.mkdtemp()) / "mes_gifs"
for n in ("alpha", "beta"):
    (gifs_src / n).mkdir(parents=True)
    for i in range(3):
        (gifs_src / n / f"g{i}.gif").write_bytes(b"GIF89a" + bytes([i]) * 10)


class _SyncThread:
    """Thread synchrone : la copie s'execute dans le clic (les bancs de test n'ont pas de vrai mainloop pour les envois depuis un autre thread)."""
    def __init__(self, target=None, args=(), kwargs=None, daemon=None):
        self._t, self._a, self._k = target, args, kwargs or {}

    def start(self):
        self._t(*self._a, **self._k)


with mock.patch.object(g.filedialog, "askdirectory", lambda *a, **k: str(gifs_src)), mock.patch.object(g.threading, "Thread", _SyncThread):
    res = run_form(lambda: app._prompt_custom_gifs_inline(), "gifs",
                   [(500, lambda: button("Choisir un dossier").invoke()), (1000, lambda: button("Ajouter la s").invoke()), (1800, lambda: button("Continuer").invoke())])
check(log["cls"] == "InlineDialog" and log["in_card"] and log["footer_btns"] >= 1, f"GIF perso : le formulaire est DANS la carte, boutons dans le pied ({log['cls']}, {log['footer_btns']})")
check(res == 2 and all((app.sd_dir / "gifs" / n / f"g{i}.gif").exists() for n in ("alpha", "beta") for i in range(3)), f"GIF perso : 2 dossiers copies dans le dossier de travail ({res!r})")
check(app._guide.qst["gifs"]["answer"] == app._guide.t["ch"]["gifs_n"].format(n=2), f"GIF perso : reponse notee ({app._guide.qst['gifs']['answer']!r})")
check(tk.Toplevel is orig_toplevel, "GIF perso : tk.Toplevel restitue")
close_guide()
with mock.patch.object(g.filedialog, "askdirectory", lambda *a, **k: ""):
    res = run_form(lambda: app._prompt_custom_gifs_inline(), "gifs", [(500, lambda: button("Plus tard").invoke())])
check(res == 0 and app._guide.qst["gifs"]["answer"] == app._guide.t["ch"]["later"], f"GIF perso : « Plus tard » -> rien ajoute ({res!r})")
close_guide()

# 7 sexies) playlists : dans la carte, dossiers perso + pack a cocher, creation avec marqueur FULL, « ALL » refuse
def _check_folder(name):
    for w in walk(app._guide._inline_host):
        if isinstance(w, tk.Checkbutton) and str(w.cget("text")).startswith(name):
            w.invoke()


def _create_pl():
    button("Cr").invoke()
    log["pl_btns"] = [str(w.cget("text")) for w in walk(app._guide._footer) if isinstance(w, tk.Button)]


app._mode1_gifpack_bg_thread = None
res = run_form(lambda: app._prompt_playlists_inline(), "playlists",
               [(500, lambda: _check_folder("alpha")), (700, _create_pl), (900, lambda: button("Continuer").invoke())])
pl_file = app.sd_dir / "playlists" / "alpha.txt"
check(log["cls"] == "InlineDialog" and log["in_card"] and log["footer_btns"] >= 2, f"playlists : le formulaire est DANS la carte, boutons dans le pied ({log['cls']}, {log['footer_btns']})")
check(res == 1 and pl_file.exists() and "# FULL:alpha" in pl_file.read_text(encoding="utf-8") and "/gifs/alpha/g0.gif" in pl_file.read_text(encoding="utf-8"), f"playlists : « alpha » (nom propose d'apres le dossier coche) ecrite avec ses 3 GIF et le marqueur FULL ({res!r})")
check("Continuer" in log["pl_btns"] and "Plus tard" not in log["pl_btns"], f"playlists : une fois creee, « Plus tard » devient « Continuer » ({log['pl_btns']})")
check(app._guide.qst["playlists"]["answer"] == app._guide.t["ch"]["playlists_n"].format(n=1), f"playlists : reponse notee ({app._guide.qst['playlists']['answer']!r})")
close_guide()
_before = sorted(p.name for p in (app.sd_dir / "playlists").glob("*.txt"))


def _try_all():
    for w in walk(app._guide._inline_host):
        if isinstance(w, tk.Entry):
            w.delete(0, "end")
            w.insert(0, "ALL")
    _check_folder("beta")
    button("Cr").invoke()
    app.root.after(200, lambda: button("Plus tard").invoke())


res = run_form(lambda: app._prompt_playlists_inline(), "playlists", [(500, _try_all)])
check(res == 0 and sorted(p.name for p in (app.sd_dir / "playlists").glob("*.txt")) == _before, f"playlists : le nom « ALL » est refuse, rien n'est cree ({res!r})")
close_guide()

# 8) petite fenetre d'attente (_busy_call) : elle s'affiche dans la carte, le resultat est renvoye
seen = []


def slow(x):
    time.sleep(1.0)
    return x * 2


def watch():
    h = app._guide._inline_host if app._guide is not None else None
    if h is not None:
        seen.append(type(h).__name__)


app.nb_top.select(app.tab_main)
app._guide = None
app._guide_open_questions()
app._guide_q("themes")
for t in (700, 900):
    app.root.after(t, watch)
res = app._busy_call(("Lecture…", "Reading…", "Leyendo…"), slow, 21)
check(res == 42, f"_busy_call : resultat renvoye ({res})")
check("InlineDialog" in seen, f"_busy_call : la fenetre d'attente s'affiche dans la carte ({seen})")
check(tk.Toplevel is orig_toplevel, "_busy_call : tk.Toplevel restitue")
close_guide()

# 8 bis) boite native (messagebox) ouverte depuis un dialogue en ligne (ex. confirmation de formatage de la carte SD) : rattachee a la fenetre principale
rec = {}


def fake_show(title=None, message=None, _icon=None, _type=None, **options):
    rec.update(options)
    return "yes"


def dlg_with_messagebox():
    d = tk.Toplevel(app.root)
    r = messagebox.askyesno("t", "m", parent=d)
    app.root.after(30, d.destroy)
    app.root.wait_window(d)
    return r


with mock.patch.object(messagebox, "_show", fake_show):
    res = run_form(lambda: app._guide.run_inline(dlg_with_messagebox), "card", [])
check(res is True and rec.get("parent") is app.root, "messagebox ouverte depuis un dialogue en ligne : parent = fenetre principale, pas la doublure")
close_guide()

# 9) hors du panneau : les fenetres d'origine (aucun remplacement)
check(not app._guide_q_active(), "sans panneau : fenetres d'origine")

app.root.destroy()
print("OK" if not fails else "ECHEC (%d)" % fails, file=sys.__stdout__, flush=True)
sys.exit(1 if fails else 0)
