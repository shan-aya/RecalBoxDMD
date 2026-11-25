# -*- coding: utf-8 -*-
"""Test de l'application REELLE : page « Themes » de l'onglet Personnalisation (presentation simple du Mode 12).
Usage : python test_themes_page_gui.py [stable]
  (sans argument : build alpha -> 3 pages ; « stable » : seule la page Themes, onglet toujours present)
La detection reseau de la page est neutralisee : les lignes sont simulees (resultat deterministe, aucun acces reseau)."""
import os
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
STABLE = len(sys.argv) > 1 and sys.argv[1] == "stable"
os.environ.pop("RECALBOXDMD_EXPERIMENTAL", None)
os.environ["APPDATA"] = os.environ["LOCALAPPDATA"] = tempfile.mkdtemp()
import RecalBoxDMD_tool as tkm  # noqa: E402
if STABLE:
    tkm.BUILD_CHANNEL = tkm.ACTIVE_CHANNEL = "stable"
import RecalBoxDMD_GUI as g  # noqa: E402
import RecalBoxDMD_theme_logos_gui as tlg  # noqa: E402
tlg.ThemeLogosWindow._detect_rb = lambda self, lang="en": self._post("busy", False)      # pas de detection reseau dans le test

fails = 0


def check(cond, what):
    global fails
    print(("ok     " if cond else "ECHEC  ") + what, file=sys.__stdout__, flush=True)
    if not cond:
        fails += 1


def spin(n=10, pause=0.0):
    for _ in range(n):
        app.root.update()
        if pause:
            time.sleep(pause)


def row(state, detail="", rb=True, ver="1.0", pkg=False):
    return {"state": state, "detail": detail, "rb": rb, "hub": False, "rb_version": ver, "hub_version": None, "sd": None, "pkg": pkg, "variants_txt": ""}


app = g.RetroBoxLEDGui(tkm, Path(tempfile.mkdtemp()))
spin(12)
check(g.CUSTOM_LOGOS_TAB, "onglet Personnalisation present (build %s)" % ("stable" if STABLE else "alpha"))
check(app._LOGS_TAB_INDEX == 4, "index de l'onglet Logs = 4")
if STABLE:
    check(set(app._custom_page_btns) == {"themes"}, "stable : seule la page Themes")
    check(app._custom_tab is None, "stable : page Remplacement de logo non construite")
else:
    check(set(app._custom_page_btns) == {"logos", "gifs", "themes"}, "alpha : 3 pages")

# --- ouverture de l'onglet : la page se construit toute seule (une page detruite par le changement de langue du demarrage laissait un ecran vide)
if STABLE:
    app.lang_var.set("en")
    app._on_language_changed()
    spin(5)
    app.lang_var.set("fr")
    app._on_language_changed()
    spin(5)
    app.nb_top.select(app.tab_custom)
    spin(20, 0.02)
    check(bool(app._themes_win) and len(app._custom_pages["themes"].winfo_children()) > 1, "stable : onglet ouvert -> page construite (pas d'ecran vide)")
    app.nb_top.select(app.tab_playlist)
    spin(5)
    app.lang_var.set("en")
    app._on_language_changed()
    spin(5)
    app.lang_var.set("fr")
    app._on_language_changed()
    spin(5)
    app.nb_top.select(app.tab_custom)
    spin(20, 0.02)
    check(bool(app._themes_win) and len(app._custom_pages["themes"].winfo_children()) > 1, "stable : page detruite par un changement de langue -> reconstruite a la reouverture")

# --- raccourci du Mode 12 -> page Themes
app._open_theme_logos_window()
spin(10)
check("12" not in app._mode_radios_adv and all("12" not in m for _k, _u, m in app._accordion_categories), "Mode 12 supprime du menu avance")
check(app.nb_top.select() == str(app.tab_custom) and app._custom_page.get() == "themes", "le bouton d'avis ouvre la page Themes")
tw = app._themes_win
check(bool(tw) and tw.simple and tw.win.winfo_ismapped(), "page Themes construite et affichee")
check(not hasattr(tw.win, "title"), "page integree (cadre, pas de fenetre a part)")
for _ in range(60):                               # la detection neutralisee libere la page au prochain passage de la file d'evenements
    if not tw.busy:
        break
    spin(1, 0.05)
check(not tw.busy, "page libre apres le demarrage (aucun traitement en cours)")
calls = []
def _fake_check():                                # les verifications reelles (reseau) sont remplacees par un compteur
    calls.append(1)
    tw._last_check = time.time()
    tw._last_target_key = tw._target_key()
tw._on_check = _fake_check
tkm.set_sd_target("esp")
tw._last_target_key = "esp"

# --- etats en clair (lignes simulees) ; cible presente
tw.on_sd = True
tw.rows = {
    "a-theme": row("NOUVEAU", "installe sur la Recalbox, jamais converti", pkg=True),
    "b-theme": row("MAJ", "rendu v20 -> v21", pkg=False),
    "c-theme": row("MAJ", "à mettre à jour sur la Recalbox (gestionnaire de thèmes) : v1.5 -> v1.6", ver="1.5"),
    "d-theme": dict(row("A JOUR", "converti", ver="3.1"), sd=True, size_mb=3.9),
    "f-orphelin": dict(row("A JOUR", "", rb=False), dmd_only=True, sd=True, size_mb=12.3),
    "g-ailleurs": dict(row("A JOUR", "", rb=False), other_rb="192.168.0.35", sd=True, size_mb=4.0),
    "h-dmd-maj": dict(row("MAJ", "hub 1.0 -> 2.0", rb=False), dmd_only=True, sd=True),
    "i-autre-maj": dict(row("MAJ", "hub 1.0 -> 2.0", rb=False), other_rb="192.168.0.35", sd=True),
    "e-theme": row("SANS LOGOS", "aucun logo de systeme detecte"),
}
tw._fill_rows()
spin()
vals = {i: tw.tree.item(i, "values") for i in tw.tree.get_children()}
check(vals["a-theme"][1] == "À envoyer" and "rapide" in vals["a-theme"][2], "a-theme : À envoyer, téléchargement rapide : %s" % (vals["a-theme"],))
check(vals["b-theme"][1] == "Mise à jour disponible" and "conversion" in vals["b-theme"][2], "b-theme : Mise à jour disponible, conversion : %s" % (vals["b-theme"],))
check(vals["c-theme"][1] == "À mettre à jour sur la Recalbox" and "v1.5 → v1.6" in vals["c-theme"][2], "c-theme : à mettre à jour sur la Recalbox : %s" % (vals["c-theme"],))
check(vals["d-theme"][1] == "Sur le DMD et la Recalbox" and vals["d-theme"][2] == "v3.1 · 3.9 Mo", "d-theme : Sur le DMD et la Recalbox, version et taille : %s" % (vals["d-theme"],))
check(vals["f-orphelin"][1] == "Sur le DMD seulement" and "12.3 Mo" in vals["f-orphelin"][2] and "libérer" in vals["f-orphelin"][2], "f-orphelin : Sur le DMD seulement, taille et mention de suppression : %s" % (vals["f-orphelin"],))
check("dmdonly" in tw.tree.item("f-orphelin", "tags"), "f-orphelin : couleur distincte")
check(vals["g-ailleurs"][1] == "Sur le DMD · autre Recalbox" and "192.168.0.35" in vals["g-ailleurs"][2] and "non sélectionnée" in vals["g-ailleurs"][2], "g-ailleurs : present sur une AUTRE Recalbox du DMD, jamais « sans Recalbox » : %s" % (vals["g-ailleurs"],))
check("otherrb" in tw.tree.item("g-ailleurs", "tags"), "g-ailleurs : couleur distincte")
tw._rb_unreachable = ["192.168.0.49"]
tw._fill_rows()
v2 = tw.tree.item("f-orphelin", "values")
check("injoignable" in v2[2], "Recalbox du DMD injoignable : le theme « seulement DMD » porte l'avertissement : %s" % (v2[2][-70:],))
tw._rb_unreachable = []
tw._fill_rows()
check(vals["e-theme"][1] == "Pas de logos", "e-theme : Pas de logos")
check(tw.btn_update.cget("text").endswith("(1)"), "bouton « Mettre à jour » compte 1 (ni « seulement DMD » ni « autre Recalbox » meme s'ils sont MAJ) : %s" % tw.btn_update.cget("text"))
check(tw._updatable(tw.rows["b-theme"]) and not tw._updatable(tw.rows["h-dmd-maj"]) and not tw._updatable(tw.rows["i-autre-maj"]) and not tw._updatable(tw.rows["c-theme"]), "seuls les themes de la Recalbox a mettre a jour sont reconvertis")
check(not tw.target_banner.winfo_manager() and str(tw.btn_update.cget("state")) == "normal", "cible presente : pas de bandeau, boutons actifs")

# --- suppression d'un theme du DMD : confirmation detaillee, jamais sans selection
import RecalBoxDMD_theme_logos_gui as _L
asked, infos = [], []
_L.messagebox.askyesno = lambda title, msg, **kw: asked.append(msg) or False        # l'utilisateur repond « non » : rien ne part
_L.messagebox.showinfo = lambda title, msg, **kw: infos.append(msg)
tw.tree.selection_set("f-orphelin")
tw._on_delete()
check(len(asked) == 1 and "Place libérée : 12.3 Mo" in asked[0] and "définitive" in asked[0] and "f-orphelin" in asked[0], "confirmation : liste, place liberee, avertissement « definitive » : %s" % (asked[0][:90].replace("\n", " | ") if asked else None))
check(not tw.busy, "reponse « non » : aucune suppression lancee")
asked.clear()
tw.tree.selection_set("d-theme")
tw._on_delete()
check(len(asked) == 1 and "pourront être renvoyés" in asked[0] and "définitive" not in asked[0], "theme encore sur la Recalbox : message « pourra etre renvoye », pas de mention definitive")
tw.tree.selection_set("a-theme")
tw._on_delete()
check(len(infos) == 1 and "présents sur le DMD" in infos[0], "theme absent du DMD selectionne : message « selectionnez un theme present sur le DMD »")
tw.tree.selection_remove(*tw.tree.get_children())

# --- AUCUNE CIBLE (ni carte SD du DMD ESP32 ni Pi) : pas d'instruction de conversion, etat « Cible absente », boutons d'envoi desactives
tkm.set_sd_target("esp")
tw.on_sd = False
tw._fill_rows()
spin()
vals = {i: tw.tree.item(i, "values") for i in tw.tree.get_children()}
check(vals["a-theme"][1] == "Cible absente" and vals["a-theme"][2] == "", "sans cible : a-theme « Cible absente », aucune consigne de conversion : %s" % (vals["a-theme"],))
check(vals["b-theme"][1] == "Cible absente" and vals["d-theme"][1] == "Cible absente", "sans cible : aucun theme ne pretend etre « sur le DMD » ni « a envoyer »")
check(vals["c-theme"][1] == "À mettre à jour sur la Recalbox", "sans cible : « à mettre à jour sur la Recalbox » reste affiche (independant de la cible)")
check(bool(tw.target_banner.winfo_manager()) and "carte SD" in tw.target_banner.cget("text"), "sans cible (ESP32) : bandeau qui demande la carte SD : %s" % tw.target_banner.cget("text")[:60])
check(str(tw.btn_update.cget("state")) == "disabled" and str(tw.btn_convert.cget("state")) == "disabled" and str(tw.btn_delete.cget("state")) == "disabled", "sans cible : boutons d'envoi et de suppression desactives")
check(tw.btn_update.cget("text").endswith("(0)"), "sans cible : compteur de mises a jour = 0")
tkm.set_sd_target("pi")
tw.pi_why = "aucun Raspberry Pi ne répond sur le réseau"
tw._apply_target_gating()
check("Raspberry Pi" in tw.target_banner.cget("text") and "ne répond" in tw.target_banner.cget("text"), "sans cible (Pi) : bandeau qui explique pourquoi le Pi n'est pas joignable")
tkm.set_sd_target("esp")
tw.on_sd = True
tw._fill_rows()
check(not tw.target_banner.winfo_manager() and str(tw.btn_update.cget("state")) == "normal", "cible retrouvee : bandeau masque, boutons actifs")

# --- choix d'une autre Recalbox : liste visible + actualisation automatique
check(hasattr(tw, "rb_combo") and "RECALBOX" in tw._rb_hosts(), "liste deroulante des Recalbox presente (contient RECALBOX)")
calls.clear()
tw.rb_host_var.set("192.168.0.49")
tw._on_rb_chosen()
check(tw.rb_var.get() == r"\\192.168.0.49\share\themes" and len(calls) == 1, "Recalbox choisie : chemin mis a jour et page actualisee : %s" % tw.rb_var.get())
calls.clear()
tw.rb_host_var.set(r"\\RB1\share\themes")
tw._on_rb_chosen()
check(tw.rb_var.get() == r"\\RB1\share\themes" and len(calls) == 1, "chemin UNC saisi conserve tel quel")
tw._post("rb", r"\\192.168.0.35\share\themes")
spin(15, 0.02)
check(tw.rb_host_var.get() == "192.168.0.35", "Recalbox detectee affichee dans la liste : %s" % tw.rb_host_var.get())

# --- plusieurs Recalbox pour un DMD : une seule operation
import RecalBoxDMD_prefs as P
BOTH = [r"\\192.168.0.35\share\themes", r"\\192.168.0.49\share\themes"]
P.set("recalbox_ip", "192.168.0.35,192.168.0.49")
check(tw._rb_configured() == ["192.168.0.35", "192.168.0.49"], "Recalbox rattachees au DMD lues dans les reglages (recalbox_ip)")
check(tw._rb_hosts()[0] == "192.168.0.35 + 192.168.0.49", "liste : premiere entree = toutes les Recalbox du DMD : %s" % tw._rb_hosts()[:3])
check(tw._rb_default_roots("192.168.0.9") == BOTH, "par defaut : toutes les Recalbox renseignees (la detectee est ignoree)")
calls.clear()
tw.rb_host_var.set("192.168.0.35 + 192.168.0.49")
tw._on_rb_chosen()
check(tw.rb_var.get() == ";".join(BOTH) and len(calls) == 1, "choix « a + b » : 2 chemins, 1 seule actualisation : %s" % tw.rb_var.get())
tw._post("rb", ";".join(BOTH))
spin(15, 0.02)
check(tw.rb_host_var.get() == "192.168.0.35 + 192.168.0.49", "liste affiche les deux Recalbox : %s" % tw.rb_host_var.get())
P.set("recalbox_ip", "192.168.0.35")
check(tw._rb_default_roots("192.168.0.9") == [r"\\192.168.0.35\share\themes"], "une seule Recalbox renseignee : c'est elle qui est utilisee")
P.set("recalbox_ip", "")
check(tw._rb_default_roots("192.168.0.9") == [r"\\192.168.0.9\share\themes"], "aucune Recalbox renseignee : la detectee est utilisee")
tw.pi = {"ip": "1.2.3.4", "rb_ips": ["192.168.0.49", "192.168.0.35"]}                # le Pi CIBLE annonce ses deux Recalbox
check(tw._rb_dmd_hosts() == ["192.168.0.49", "192.168.0.35"] and tw._rb_default_roots("RECALBOX") == BOTH[::-1], "Pi cible : ses deux Recalbox sont traitees ensemble (la detectee est ignoree)")
check(tw._rb_hosts()[0] == "192.168.0.49 + 192.168.0.35", "liste : premiere entree = les deux Recalbox du Pi : %s" % tw._rb_hosts()[:2])
calls.clear()
tw.rb_host_var.set("192.168.0.49 + 192.168.0.35")
tw._on_rb_chosen()
check(tw._rb_manual is False and len(calls) == 1, "choisir « toutes les Recalbox du DMD » = mode automatique")
tw.rb_host_var.set("192.168.0.49")
tw._on_rb_chosen()
check(tw._rb_manual is True, "choisir une seule Recalbox = choix manuel (l'automatisme ne l'ecrase plus)")
tw.pi = None
tw._rb_manual = False

# --- actualisation automatique : changement de cible, reouverture de l'onglet, page choisie
calls.clear()
tw._last_target_key = "esp"
app._apply_target("esp", save=False, resync=False)
check(len(calls) == 0, "cible inchangee (detection automatique au demarrage) -> pas d'actualisation inutile")
app._apply_target("pi", save=False, resync=False)
check(len(calls) == 1, "changement de cible (ESP32 -> Pi) -> page actualisee")
app._apply_target("pi", save=False, resync=False)
check(len(calls) == 1, "meme cible reappliquee -> pas de nouvelle actualisation")
tw.busy = True
app._apply_target("esp", save=False, resync=False)
check(len(calls) == 1 and tw._recheck_pending, "cible changee pendant un traitement : actualisation differee")
tw.busy = False
calls.clear()
tw._last_check = 0
app.nb_top.select(app.tab_playlist)
spin(10)
app.nb_top.select(app.tab_custom)
spin(15, 0.02)
check(len(calls) == 1, "onglet Personnalisation reouvert -> page actualisee (%d appel)" % len(calls))
tw._last_check = time.time()                      # une verification vient de partir (independant de la vitesse de la machine)
app.nb_top.select(app.tab_playlist)
spin(5)
app.nb_top.select(app.tab_custom)
spin(15, 0.02)
check(len(calls) == 1, "reouverture immediate (< 3 s) -> pas de seconde actualisation")

# --- details techniques repliables
check(not tw.tech.winfo_manager(), "details techniques replies par defaut")
tw._toggle_tech()
spin()
check(bool(tw.tech.winfo_manager()), "details techniques deplies")
tw._toggle_tech()
check(not tw.tech.winfo_manager(), "details techniques replies")

# --- pas de fenetre surprise
posted = []
tw._propose_new_rb = lambda: posted.append("new")
tw._propose_sd_update = lambda: posted.append("sd")
tw._post("rows")
tw._post("sd_updates")
spin(10, 0.05)
check(not posted, "aucune fenetre de proposition automatique dans la page")

# --- pastille Recalbox
tw._set_rb_chip(None)
check("introuvable" in tw.rb_chip.cget("text"), "pastille : Recalbox introuvable")
tw._set_rb_chip(r"\\192.168.0.35\share\themes")
check("192.168.0.35" in tw.rb_chip.cget("text"), "pastille : Recalbox connectee")

# --- envoi : un theme « seulement DMD » / « autre Recalbox » n'est jamais reconverti depuis le hub
import RecalBoxDMD_theme_logos_gui as _L2
infos2 = []
_L2.messagebox.showinfo = lambda title, msg, **kw: infos2.append(msg)
tw.busy = False
tw.tree.selection_set("f-orphelin", "g-ailleurs")
tw._on_convert()
check(len(infos2) == 1 and "rien à envoyer" in infos2[0] and "f-orphelin" in infos2[0] and not tw.busy, "envoi de themes « seulement DMD / autre Recalbox » : refuse avec explication, aucune conversion : %s" % (infos2[0][:60] if infos2 else None))
tw.tree.selection_remove(*tw.tree.get_children())

# --- une Recalbox qui tombe pendant la verification n'invalide pas les autres ; secours sur la Recalbox detectee
base = tempfile.mkdtemp()
rootA, rootB = os.path.join(base, "A"), os.path.join(base, "B")
os.makedirs(rootA)
os.makedirs(rootB)
os.makedirs(os.path.join(base, "out"))
saved = (tw.tl.check_status, tw.tl.hub_latest_versions, tw.tl.hub_catalog, tw.tkmod.fetch_theme_package_manifest, tw._resolve_target, tw.out_root, tw.on_sd, tw._rb_dmd_hosts, tw._root_of_host)
def _fake_cs(out_root, rb, use_hub, known, **kw):
    if rb == rootB:
        raise OSError("partage coupe")
    rows = [("theme-a", "NOUVEAU", "installe", "1.0", "rb")]
    if use_hub:
        rows.append(("theme-hub", "NOUVEAU", "x", "1.0", "hub"))
    return rows
tw.tl.check_status, tw.tl.hub_latest_versions, tw.tl.hub_catalog = _fake_cs, (lambda *a, **k: {}), (lambda *a, **k: [])
tw.tkmod.fetch_theme_package_manifest = lambda *a, **k: None
tw._resolve_target = lambda: None
saved_root = tw.sd_root
tw.out_root, tw.on_sd, tw.sd_root = Path(base) / "out", True, base + "\\"
tw._rb_dmd_hosts = lambda: []
tw.q.queue.clear()
tw._rb_manual = True
tw._check_worker(rootA + ";" + rootB, True, (), "en")
errs = [e for e in list(tw.q.queue) if e[0] == "error"]
check(not errs and "theme-a" in tw.rows and rootB in tw._rb_unreachable, "une Recalbox qui tombe en pleine verification : l'autre reste lue, la panne est signalee, pas d'erreur globale (%s)" % (errs[:1],))
check("theme-hub" not in tw.rows, "theme du hub ni installe ni sur le DMD : masque")
tw.q.queue.clear()
tw._rb_manual = False
tw._rb_dmd_hosts = lambda: ["ghost1"]
tw._root_of_host = lambda h: os.path.join(base, h)
tw._check_worker(rootA, True, (), "en")
errs = [e for e in list(tw.q.queue) if e[0] == "error"]
check(not errs and "theme-a" in tw.rows, "adresses annoncees par le DMD injoignables : repli sur la Recalbox detectee")
(tw.tl.check_status, tw.tl.hub_latest_versions, tw.tl.hub_catalog, tw.tkmod.fetch_theme_package_manifest, tw._resolve_target, tw.out_root, tw.on_sd, tw._rb_dmd_hosts, tw._root_of_host) = saved
tw.sd_root = saved_root
tw.q.queue.clear()
tw._rb_manual = False

# --- les boutons suivent le theme du toolkit (au changement de theme, y compris apres la recoloration generique)
import RecalBoxDMD_themes as themes
for theme in ("gameboy", "neogeo", "atari2600"):
    app._theme_var.set(theme)
    app._on_theme_selected()
    spin(60, 0.03)
    col = themes.get_theme(theme)["colors"]
    nb, ab = col.get("bg_button_normal", "#FFFFFF"), col.get("bg_button_action", "#FFD400")
    got_n, got_a = str(tw.btn_check.cget("bg")), str(tw.btn_update.cget("bg"))
    check(got_n.upper() == nb.upper() and got_a.upper() == ab.upper(), "theme %s : bouton normal %s (attendu %s), bouton d'action %s (attendu %s)" % (theme, got_n, nb, got_a, ab))
    check(str(tw.btn_check.cget("fg")) in ("#000000", "#FFFFFF") and str(tw.btn_update.cget("fg")) in ("#000000", "#FFFFFF"), "theme %s : texte des boutons lisible (noir ou blanc selon le fond)" % theme)
    check(str(tw.btn_preview.cget("bg")).upper() == nb.upper() and str(tw.btn_convert.cget("bg")).upper() == ab.upper(), "theme %s : tous les boutons de la page suivent le theme" % theme)
    check(str(tw.default_banner.cget("bg")).upper() == "#FFF1CC", "theme %s : le bandeau d'avertissement garde ses couleurs" % theme)

# --- langue a chaud : la page est reconstruite
app.lang_var.set("en")
app._on_language_changed()
spin(10)
tw2 = app._themes_win
check(tw2 and tw2 is not tw and tw2.btn_update.cget("text").startswith("Update"), "reconstruite en anglais : %s" % (tw2.btn_update.cget("text") if tw2 else None))
app.lang_var.set("fr")
app._on_language_changed()
spin(10)
check(app._themes_win.btn_update.cget("text").startswith("Mettre"), "retour au francais")
app.root.destroy()
print("OK" if not fails else f"{fails} echec(s)", file=sys.__stdout__, flush=True)
sys.exit(1 if fails else 0)
