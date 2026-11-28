# -*- coding: utf-8 -*-
"""Tests : alerte « version Recalbox / medias scrapes » du Mode 1 (mesure scan_profile_coverage + dialogues de l'application reelle). Usage : python test_profile_check.py"""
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

fails = 0


def check(cond, what):
    global fails
    print(("ok     " if cond else "ECHEC  ") + what, file=sys.__stdout__, flush=True)
    if not cond:
        fails += 1


def make_roms(kind: str, n: int = 40, with_files: bool = True, hidden: int = 0) -> Path:
    """kind : balise utilisee dans le gamelist (logo / thumbnail / image) ; sous-dossier media du profil correspondant."""
    sub = {"logo": "media/wheels", "thumbnail": "media/thumbnails", "image": "media/images"}[kind]
    root = Path(tempfile.mkdtemp())
    sd = root / "snes"
    (sd / sub).mkdir(parents=True)
    games = []
    for i in range(n):
        h = "<hidden>true</hidden>" if i < hidden else ""
        games.append(f"<game><path>./g{i}.sfc</path><name>Jeu {i}</name>{h}<{kind}>./{sub}/g{i}.png</{kind}></game>")
        if with_files:
            (sd / sub / f"g{i}.png").write_bytes(b"x")
    (sd / "gamelist.xml").write_text("<?xml version='1.0'?><gameList>" + "".join(games) + "</gameList>", encoding="utf-8")
    return root


# ── mesure
r = make_roms("logo")
c = tkm.scan_profile_coverage(r, [r / "snes"])
check(c["games"] == 40 and c["profiles"]["11.x-10.x"] == 40 and c["profiles"]["9.x"] == 0 and c["profiles"]["legacy"] == 0, f"logo : 11.x-10.x couvre tout ({c})")
r = make_roms("thumbnail")
c = tkm.scan_profile_coverage(r, [r / "snes"])
check(c["profiles"]["9.x"] == 40 and c["profiles"]["11.x-10.x"] == 0, f"thumbnail : 9.x couvre tout ({c['profiles']})")
r = make_roms("logo", with_files=False)
c = tkm.scan_profile_coverage(r, [r / "snes"])
check(c["games"] == 40 and c["profiles"]["11.x-10.x"] == 0, "balise presente mais fichiers absents : rien de compte")
r = make_roms("logo", hidden=10)
c = tkm.scan_profile_coverage(r, [r / "snes"])
check(c["games"] == 30, f"jeux caches exclus ({c['games']})")
r = make_roms("logo", n=600)
c = tkm.scan_profile_coverage(r, [r / "snes"], per_system=100)
check(c["games"] <= 100 and c["profiles"]["11.x-10.x"] == c["games"], f"echantillon plafonne ({c['games']})")
check(tkm.scan_profile_coverage(Path(tempfile.mkdtemp()) / "inexistant", None)["games"] == 0, "dossier inexistant : aucune erreur")

# ── dialogues
app = g.RetroBoxLEDGui(tkm, Path(tempfile.mkdtemp()))
app.root.update()
asked = []


def yn(answers):
    it = iter(answers)

    def f(title, msg, *a, **k):
        asked.append(msg)
        return next(it)
    return f


def run(kind, profile, answers):
    asked.clear()
    r = make_roms(kind)
    app._mode1_profile_var.set(profile)
    with mock.patch.object(app, "_themed_yesno", yn(answers)):
        ok = app._check_profile_vs_media(r, [r / "snes"])
    return ok, list(asked)


ok, a = run("logo", "11.x-10.x", [])
check(ok and not a, "version juste : aucune alerte")
ok, a = run("thumbnail", "11.x-10.x", [True])
check(ok and len(a) == 1 and "9.x" in a[0] and app._mode1_profile_var.get() == "9.x", "mauvaise version, autre proposee : « Oui » change la version et continue")
ok, a = run("thumbnail", "11.x-10.x", [False, True])
check(ok and len(a) == 2 and app._mode1_profile_var.get() == "11.x-10.x", "« Non » puis « continuer quand meme » : on continue avec la version choisie")
ok, a = run("thumbnail", "11.x-10.x", [False, False])
check(not ok and len(a) == 2, "« Non » puis « Non » : le traitement est annule")
asked.clear()
r = make_roms("logo", with_files=False)
app._mode1_profile_var.set("11.x-10.x")
with mock.patch.object(app, "_themed_yesno", yn([False])):
    ok = app._check_profile_vs_media(r, [r / "snes"])
check(not ok and len(asked) == 1 and "Scrapez d'abord" in asked[0], "aucun logo nulle part : conseil de scraper, « Non » annule")
for lang in ("en", "es"):
    app.lang_var.set(lang)
    ok, a = run("thumbnail", "11.x-10.x", [True])
    check(ok and a and ("9.x" in a[0]), f"message {lang} : {a[0][:50] if a else None}")
app.lang_var.set("fr")
# ── branchement dans « Continuer » : AVANT le choix de l'appareil et toute autre question
r = make_roms("logo")
app._install_page.set("rb")
app._show_install_page()
app._on_start_clicked()
app.sys_list.delete(0, "end")
for item in ("Tout", "Rien", "", "snes"):
    app.sys_list.insert("end", item)
app.sys_list.selection_set(0)
with mock.patch.object(app, "_get_roms_root_or_warn", lambda: r), mock.patch.object(app, "_find_systems", lambda root: [r / "snes"]):
    app._on_start_clicked()
seen = {}
with mock.patch.object(app, "_get_roms_root_or_warn", lambda: r), mock.patch.object(app, "_find_systems", lambda root: [r / "snes"]), \
        mock.patch.object(app, "_prompt_mode1_target", lambda: seen.update(target=True) or "esp"), mock.patch.object(app, "_themed_yesno", lambda *a, **k: True), \
        mock.patch.object(app, "_check_profile_vs_media", lambda root, systems: seen.update(root=root, systems=list(systems)) or False):
    app._on_start_clicked()
check(seen.get("root") == r and seen.get("systems") == [r / "snes"] and "target" not in seen, "« Continuer » : controle appele (dossier ROMs + systemes) AVANT le choix de l'appareil ; « Non » annule")
seen.clear()
with mock.patch.object(app, "_get_roms_root_or_warn", lambda: r), mock.patch.object(app, "_find_systems", lambda root: [r / "snes"]), \
        mock.patch.object(app, "_prompt_mode1_target", lambda: seen.update(target=True) or None), mock.patch.object(app, "_themed_yesno", lambda *a, **k: True), \
        mock.patch.object(app, "_check_profile_vs_media", lambda root, systems: True):
    app._on_start_clicked()
check(seen.get("target") is True, "controle accepte : on passe au choix de l'appareil")
# fenetre d'information pendant la mesure
titles = []
orig_dialog = app._with_wait_dialog


def spy(title, text, func):
    titles.append((title, text))
    wins = [w for w in app.root.winfo_children() if isinstance(w, g.tk.Toplevel)]
    seen["open_before"] = len(wins)
    return orig_dialog(title, text, func)


r2 = make_roms("logo")
app._mode1_profile_var.set("11.x-10.x")
with mock.patch.object(app, "_with_wait_dialog", spy):
    check(app._check_profile_vs_media(r2, [r2 / "snes"]) is True and titles and "Vérification" in titles[0][1], f"fenetre d'information pendant la mesure ({titles[0][1][:40] if titles else None})")
check(not [w for w in app.root.winfo_children() if isinstance(w, g.tk.Toplevel)], "la fenetre d'information est refermee")
with mock.patch.object(tkm, "scan_profile_coverage", side_effect=RuntimeError("boom")):
    check(app._check_profile_vs_media(Path("."), [Path(".")]) is True, "erreur de mesure : jamais bloquant")
app.root.destroy()
print("OK" if not fails else f"{fails} echec(s)", file=sys.__stdout__, flush=True)
sys.exit(1 if fails else 0)
