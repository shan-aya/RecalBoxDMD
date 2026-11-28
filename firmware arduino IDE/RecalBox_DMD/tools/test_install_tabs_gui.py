# -*- coding: utf-8 -*-
"""Test de l'application REELLE (vrai mainloop Tk) : onglet INSTALLATION = deux pages « Sans Recalbox » / « Avec une Recalbox ».
Verifie : nom de l'onglet (3 langues), widgets masques / restaures, largeur de la colonne de gauche, memorisation de la page, parcours de « Demarrer » sans aucune
question Recalbox, pipeline « Sans Recalbox » (restes retires, aucun reglage Recalbox ecrit). Usage : python test_install_tabs_gui.py"""
import os
import sys
import tempfile
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import RecalBoxDMD_prefs as P  # noqa: E402

_tmp = Path(tempfile.mkdtemp())
P.PREFS_FILE = _tmp / "prefs.json"          # preferences isolees (jamais les vraies)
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


work = Path(tempfile.mkdtemp())
app = g.RetroBoxLEDGui(tkm, work)
import time


def pump(sec=0.4):
    t0 = time.time()
    while time.time() - t0 < sec:
        app.root.update()
        time.sleep(0.02)


pump(0.5)          # laisse passer le repli des cadres a l'ouverture (after 120 ms)


def roms_ok():
    """Dossier ROMs valide factice : un systeme « snes » coche (selection « Tout »)."""
    app.sys_list.delete(0, "end")
    for item in ("Tout", "Rien", "", "snes"):
        app.sys_list.insert("end", item)
    app.sys_list.selection_set(0)
    return mock.patch.multiple(app, _get_roms_root_or_warn=lambda: work, _find_systems=lambda root: [work / "snes"])
nb = app.nb_top

# 1) nom de l'onglet, boutons de page
for lang, tab, norb, rb in (("fr", "Installation", "Sans Recalbox", "Avec une Recalbox"), ("en", "Installation", "Without Recalbox", "With a Recalbox"),
                            ("es", "Instalación", "Sin Recalbox", "Con una Recalbox")):
    app.lang_var.set(lang)
    app._on_language_changed()
    app.root.update()
    check(nb.tab(app.tab_main, "text") == tab, f"onglet {lang} : {nb.tab(app.tab_main, 'text')}")
    check(app._install_page_btns["norb"].cget("text") == norb and app._install_page_btns["rb"].cget("text") == rb, f"boutons de page {lang}")
app.lang_var.set("fr")
app._on_language_changed()
app.root.update()

# 2) page par defaut = « Avec une Recalbox » (chemin d'origine)
check(app._install_page.get() == "rb" and not app._install_norb_view, "page par defaut : Avec une Recalbox")
left = app._mode1_profile_frame.master
w_rb = left.winfo_width()
check(not app._mode1_profile_frame.winfo_ismapped() and not app._mode1_path_box.winfo_ismapped() and not app.middle.winfo_ismapped(), "page rb a l'ouverture : profil, dossier ROMs et systemes masques")
check(app.btn_start.cget("text") == "DÉMARRER" or app.btn_start.cget("text").lower().startswith("d"), f"page rb : bouton Demarrer ({app.btn_start.cget('text')})")
check(app.btn_start.winfo_ismapped() and app.btn_quit_app.winfo_ismapped(), "page rb : Demarrer et Quitter visibles")
check(app._mode_radios["1"].cget("text") == tkm.tr("mode1_title"), "page rb : titre du Mode 1 d'origine")

# 3) page « Sans Recalbox »
app._install_page.set("norb")
app._show_install_page()
for _ in range(5):
    app.root.update()
check(app._install_norb_view and P.get("install_page") == "norb", "page memorisee (prefs install_page=norb)")
check(not app._mode1_profile_frame.winfo_ismapped(), "norb : profil Recalbox masque")
check(not app._mode1_path_box.winfo_ismapped(), "norb : dossier ROMs masque")
check(not app.middle.winfo_ismapped(), "norb : colonne des systemes masquee")
check(app.btn_start.winfo_ismapped() and app.btn_quit_app.winfo_ismapped(), "norb : Demarrer et Quitter visibles")
check("SANS RECALBOX" in app._mode_radios["1"].cget("text"), "norb : titre du mode")
check("SANS Recalbox" in app.mode_desc_label.get("1.0", "end"), "norb : descriptif de la page")
w_norb = left.winfo_width()
check(app.mode_var.get() == "1", "mode courant = 1")

# 4) retour a « Avec une Recalbox » : ordre d'empilement restaure
app._install_page.set("rb")
app._show_install_page()
pump(0.3)
check(not app._mode1_profile_frame.winfo_ismapped() and not app._mode1_path_box.winfo_ismapped() and not app.middle.winfo_ismapped(), "retour en rb : tout replie (etape 0)")
# deroule : « Demarrer » -> cadre de la version Recalbox ; « Suivant » -> dossier ROMs + systemes
app._on_start_clicked()
pump(0.3)
check(app._rb_step == 1 and app._mode1_path_box.winfo_ismapped() and app.middle.winfo_ismapped() and not app._mode1_profile_frame.winfo_ismapped(), "etape 1 : dossier ROMs et systemes s'ouvrent (la version Recalbox pas encore)")
check(app.btn_start.cget("text") == "Suivant", f"etape 1 : bouton « Suivant » ({app.btn_start.cget('text')})")
warns = []
with mock.patch.object(g.messagebox, "showwarning", lambda *a, **k: warns.append(a[1] if len(a) > 1 else "")):
    with mock.patch.object(app, "_find_systems", lambda root: []):        # dossier sans aucun systeme (le chemin par defaut = dossier de travail)
        app._on_start_clicked()
    check(app._rb_step == 1 and len(warns) == 1, f"« Suivant » sans systeme detecte : on reste a l'etape 1 avec un avertissement ({len(warns)})")
    app.sys_list.delete(0, "end")
    with mock.patch.object(app, "_get_roms_root_or_warn", lambda: work), mock.patch.object(app, "_find_systems", lambda root: [work / "snes"]):
        app._on_start_clicked()            # systemes detectes mais aucun coche
    check(app._rb_step == 1 and len(warns) == 2, f"« Suivant » sans systeme coche : on reste a l'etape 1 ({len(warns)})")
with roms_ok():
    app._on_start_clicked()
pump(0.3)
check(app._rb_step == 2 and app._mode1_profile_frame.winfo_ismapped() and not app._mode1_path_box.winfo_ismapped() and app.middle.winfo_ismapped(), "etape 2 : le cadre de la version Recalbox s'ouvre, le cadre du dossier ROMs se masque, les systemes restent")
check(app.btn_start.cget("text") == "Continuer", f"etape 2 : bouton « Continuer » ({app.btn_start.cget('text')})")
order = [str(w) for w in left.pack_slaves()]
ip, isp, istart = (order.index(str(w)) for w in (app._mode1_profile_frame, app._mode1_spacer, app.btn_start))
check(ip < isp < istart and str(app._mode1_path_box) not in order, f"rb : ordre profil < espaceur < Demarrer, cadre du dossier ROMs retire ({ip},{isp},{istart})")
# retour a l'etape 1 (changement de page) : le cadre du dossier ROMs reapparait AVANT le bouton Demarrer
app._install_page.set("norb"); app._show_install_page(); app._install_page.set("rb"); app._show_install_page(); pump(0.2)
app._on_start_clicked(); pump(0.2)
order1 = [str(w) for w in left.pack_slaves()]
check(order1.index(str(app._mode1_spacer)) < order1.index(str(app._mode1_path_box)) < order1.index(str(app.btn_start)), "etape 1 : le cadre du dossier ROMs est entre l'espaceur et Demarrer")
with roms_ok():
    app._on_start_clicked()
pump(0.2)
check(app._mode_radios["1"].cget("text") == tkm.tr("mode1_title") and "SANS Recalbox" not in app.mode_desc_label.get("1.0", "end"), "rb : titre et descriptif d'origine")
check(abs(left.winfo_width() - w_norb) <= 2, f"largeur de la colonne de gauche identique dans les deux pages ({w_norb} / {left.winfo_width()}) ; origine {w_rb}")
check(left.winfo_width() - w_rb <= 12, "la page rb ne s'elargit presque pas par rapport a l'origine")

# 4 bis) selection des systemes conservee entre l'etape 1 et l'etape de la version Recalbox (vrai dossier, aucun mock)
real = Path(tempfile.mkdtemp())
for nm in ("atari2600", "gba", "nes", "snes"):
    (real / nm).mkdir()
    (real / nm / "gamelist.xml").write_text("<gameList/>", encoding="utf-8")
app._install_page.set("norb"); app._show_install_page(); app._install_page.set("rb"); app._show_install_page(); pump(0.2)
app.roms_path_var.set(str(real))
app._on_start_clicked(); pump(0.3)            # etape 1 : dossier ROMs + systemes ; remplit la liste
app._maybe_autodetect_systems()
names = [app.sys_list.get(i) for i in range(app.sys_list.size())]
check(names[3:] == ["atari2600", "gba", "nes", "snes"], f"liste des systemes remplie depuis le vrai dossier ({names})")
app.sys_list.selection_clear(0, "end")
app.sys_list.selection_set(4)                 # gba
app.sys_list.selection_set(6)                 # snes
app._on_start_clicked(); pump(0.4)            # « Suivant » (validation reelle) -> etape 2
chosen = [app.sys_list.get(i) for i in app.sys_list.curselection()]
check(app._rb_step == 2 and chosen == ["gba", "snes"], f"etape 2 : la selection (gba, snes) est conservee ({chosen}, etape {app._rb_step})")
check(app.middle.winfo_ismapped() and not app._mode1_path_box.winfo_ismapped() and app._mode1_profile_frame.winfo_ismapped(), "etape 2 : systemes visibles, dossier ROMs masque, version Recalbox visible")
app.roms_path_var.set(str(Path(tempfile.mkdtemp())))
app._maybe_autodetect_systems()
check(not app.sys_list.curselection(), "un AUTRE dossier ROMs : la selection est remise a zero")
app.roms_path_var.set(str(app.sd_dir / "systems"))

# 5) « Demarrer » en page norb : aucune question Recalbox, aucun dossier ROMs
app._install_page.set("norb")
app._show_install_page()
app.root.update()
calls = []
launched = {}


def rec(name, ret=None):
    def f(*a, **k):
        calls.append(name)
        return ret
    return f


with mock.patch.object(app, "_get_roms_root_or_warn", rec("roms")), mock.patch.object(app, "_find_systems", rec("find_systems", [])), \
        mock.patch.object(app, "_prompt_mode1_target", rec("target", "esp")), mock.patch.object(app, "_prompt_wifi_dialog", rec("wifi")), \
        mock.patch.object(app, "_prompt_recalbox_ip_dialog", rec("rb_ip")), mock.patch.object(app, "_prompt_systems_image_lang_dialog", rec("img_lang")), \
        mock.patch.object(app, "_prompt_mode1_themes", rec("themes")), mock.patch.object(app, "_prompt_sd_card_dialog", rec("sd", "E:")), \
        mock.patch.object(app, "_themed_yesno", rec("yesno", False)), mock.patch.object(app, "_themed_choice", rec("choice", False)), \
        mock.patch.object(app, "_on_default_image_picker_clicked", rec("fallback")), mock.patch.object(app, "_set_sd_copy_locked", rec("lock")), \
        mock.patch.object(app, "_launch_pipeline_worker", lambda cfg: launched.update(cfg=cfg)), \
        mock.patch.object(tkm, "detect_recalbox_share", rec("detect_rb")), mock.patch.object(tkm, "is_recalbox_reachable", rec("reach_rb", False)):
    app._on_start_clicked()
check(launched.get("cfg") is not None and launched["cfg"].mode_choice == "1", "norb : le pipeline est lance (mode 1)")
check(app._mode1_no_rb is True, "norb : drapeau _mode1_no_rb")
for bad in ("roms", "find_systems", "wifi_never", "rb_ip", "img_lang", "themes", "fallback", "detect_rb", "reach_rb"):
    if bad == "wifi_never":
        continue
    check(bad not in calls, f"norb : aucun appel « {bad} »")
check("target" in calls and "sd" in calls, f"norb : popup d'appareil et carte SD demandes ({calls})")
check(app._mode1_theme_follow is False and app._mode1_theme_selection == [] and app._mode1_scripts_target is None, "norb : aucun theme ni cible Recalbox")

# 6) « Demarrer » en page rb : le chemin d'origine demande toujours le dossier ROMs
app._install_page.set("rb")
app._show_install_page()
pump(0.3)
calls.clear()
app._on_start_clicked()
with roms_ok():
    app._on_start_clicked()
pump(0.2)       # etapes 1 et 2 (aucun appel de dialogue)
check(calls == [] and app._rb_step == 2, f"rb : etapes 1 et 2 sans aucune question ({calls})")
with mock.patch.object(app, "_get_roms_root_or_warn", rec("roms")):
    app._on_start_clicked()
check(calls == ["roms"] and app._mode1_no_rb is False, f"rb : « Continuer » sans dossier ROMs valide : rien d'autre n'est demande ({calls})")
calls.clear()
with mock.patch.object(app, "_prompt_mode1_target", rec("target", "esp")), mock.patch.object(app, "_find_systems", lambda root: []), \
        mock.patch.object(app, "_get_roms_root_or_warn", lambda: work), mock.patch.object(g.messagebox, "showwarning", rec("warn")):
    app._on_start_clicked()
check(calls == ["warn"], f"rb : « Continuer » sur un dossier sans systeme : avertissement, ni appareil ni autre question ({calls})")
launched2 = {}
with mock.patch.object(app, "_start_worker", lambda *a, **k: None):
    app._launch_pipeline_worker(g.GuiConfig("1", Path(work), [], "", "", False))
check(app._rb_step == 0 and not app._mode1_profile_frame.winfo_ismapped(), "rb : la page se replie quand le traitement part")

# 7) pipeline « Sans Recalbox »
sd = app.sd_dir
sd.mkdir(parents=True, exist_ok=True)
(sd / "systems" / "snes").mkdir(parents=True, exist_ok=True)
(sd / "systems" / "snes" / "a.raw565").write_bytes(b"x" * 8)
(sd / "recalbox_userscripts").mkdir(exist_ok=True)
(sd / "recalbox_userscripts" / "marquee.sh").write_text("x")
(sd / "systems_cache.dat").write_text("x")
(sd / "games_cache.bin").write_bytes(b"x")
(sd / "images_manquantes.txt").write_text("x")
(sd / "config.ini").write_text("wifi_ssid=Box\nrecalbox_ip=192.168.0.10\nrecalbox_ips=192.168.0.10,192.168.0.11\nfeat_theme_follow=1\n", encoding="utf-8")
(sd / "gifs" / "mes").mkdir(parents=True, exist_ok=True)
(sd / "gifs" / "mes" / "a.raw565pack").write_bytes(b"x" * 8)
app._mode1_download_pack, app._mode1_add_custom_gifs = False, False
with mock.patch.object(tkm, "fetch_boot_anims", lambda *a, **k: ([], [])), mock.patch.object(app, "_target_is_pi", lambda: False):
    app._pipeline_mode_1_norb(tkm, None)
check(not (sd / "systems").exists() and not (sd / "recalbox_userscripts").exists(), "pipeline norb : systems/ et scripts retires")
check(not any((sd / n).exists() for n in ("systems_cache.dat", "games_cache.bin", "images_manquantes.txt")), "pipeline norb : caches et rapports retires")
ini = (sd / "config.ini").read_text(encoding="utf-8")
check("recalbox_ip" not in ini and "recalbox_ips" not in ini, "pipeline norb : adresses Recalbox retirees de config.ini")
check("feat_theme_follow=0" in ini and "wifi_ssid=Box" in ini and "language=fr" in ini, f"pipeline norb : suivi du theme coupe, reste conserve, langue ecrite ({ini!r})")
check((sd / "gifs" / "mes" / "a.raw565pack").exists(), "pipeline norb : les GIFs sont conserves")

# 8) page memorisee au prochain lancement
check(P.get("install_page") == "rb", "page rb memorisee")
app.root.destroy()
print("OK" if not fails else f"{fails} echec(s)", file=sys.__stdout__, flush=True)
sys.exit(1 if fails else 0)
