# -*- coding: utf-8 -*-
"""Test de l'application REELLE (vrai mainloop Tk) : l'ACCUEIL de l'onglet Avance (RecalBoxDMD_advanced_home). Verifie : AIDE est le dernier onglet, l'accueil recouvre l'onglet Avance,
les modes de l'autre cible sont masques (14 en cible Pi, 16/17 en cible ESP32) puis reapparaissent avec « Voir aussi l'autre cible », la recherche et les filtres reduisent les cartes,
un clic sur une carte selectionne le mode et masque l'accueil, le rail ne montre que le groupe du mode, « Tous les outils » rouvre l'accueil, les titres suivent la langue.
Usage : python test_advanced_home_gui.py"""
import os
import sys
import tempfile
import tkinter as tk
from pathlib import Path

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
tkm.ensure_dependencies = lambda *a, **k: None


def pump(sec=0.6):
    app.root.after(int(sec * 1000), app.root.quit)
    app.root.mainloop()


def card_modes():
    """numeros des cartes affichees (pastille = 1er Label de chaque carte)."""
    out = []
    for w in app._adv_home.inner.winfo_children():
        if isinstance(w, tk.Frame) and w.cget("relief") == "solid" and w.cget("cursor") == "hand2":      # cartes seules (pas les pastilles de titre)
            row1 = w.winfo_children()[0]
            out.append(row1.winfo_children()[0].cget("text"))
    return out


def home_shown():
    h = app._adv_home
    return h is not None and h.frame is not None and h.frame.winfo_exists() and bool(h.frame.winfo_manager())


tabs = [app.nb_top.tab(t, "text") for t in app.nb_top.tabs()]
check(app.nb_top.index(app.tab_help) == len(tabs) - 1, "AIDE est le dernier onglet (%s)" % tabs)
check(app._adv_home is not None, "l'accueil Avance est instancie")

pump(2.0)     # laisse finir les rappels de demarrage (suivi de la cible dans les onglets, etc.) avant de fixer la cible
app.nb_top.select(app.tab_advanced)
pump(0.5)
app.target_var.set("esp")
app._apply_target("esp", resync=False)    # sans le garde-fou « carte SD » du clic manuel (il peut rebasculer ou alerter)
app.nb_top.select(app.tab_advanced)
pump(1.0)
check(home_shown(), "l'accueil recouvre l'onglet Avance")
m = card_modes()
check(len(m) >= 14, "cartes affichees : %s" % m)
check("14" in m and "16" not in m and "17" not in m, "cible ESP32 : 14 visible, 16/17 masques")

app._adv_home._toggle_other()
pump(0.3)
check({"14", "16", "17"} <= set(card_modes()), "« voir l'autre cible » montre 14, 16 et 17")
app._adv_home._toggle_other()

app._adv_home.query.set("cache")
pump(0.3)
check(set(card_modes()) == {"6", "7"}, "recherche « cache » -> 6 et 7 (%s)" % card_modes())
app._adv_home.query.set("9")
pump(0.3)
check("9" in card_modes() and len(card_modes()) <= 3, "recherche par numero « 9 » (%s)" % card_modes())
app._adv_home.query.set("")
app._adv_home._toggle_filter("wifi")
pump(0.3)
check(set(card_modes()) >= {"15", "10", "14", "19"} and "6" not in card_modes(), "filtre Wi-Fi (%s)" % card_modes())
app._adv_home._toggle_filter("wifi")

hh = app._adv_home
check(hh.cv.yview()[1] < 1.0, "accueil : contenu plus haut que la fenetre (defilement possible)")
hh.cv.yview_moveto(0)
# molette au-dessus d'un widget SANS liaison propre (titre de groupe, espace vide entre les cartes) : l'accueil defile quand meme
pt_ = None       # un point du canvas qui ne tombe sur aucune carte ni titre (fond / espace entre cartes)
for yy in range(2, 120, 3):
    for xx in range(2, hh.cv.winfo_width(), 5):
        if app.root.winfo_containing(hh.cv.winfo_rootx() + xx, hh.cv.winfo_rooty() + yy) is hh.cv:
            pt_ = (xx, yy)
            break
    if pt_:
        break
check(pt_ is not None, "point de test de la molette = espace libre du canvas (%s)" % (pt_,))
lbl = hh.cv
pt_ = pt_ or (2, 2)
app.root.update_idletasks()
before = hh.cv.yview()[0]
app.root.event_generate("<MouseWheel>", delta=-360, rootx=lbl.winfo_rootx() + pt_[0], rooty=lbl.winfo_rooty() + pt_[1])
pump(0.3)
check(hh.cv.yview()[0] > before, "molette sur un titre / espace vide de l'accueil : defilement (%.2f -> %.2f)" % (before, hh.cv.yview()[0]))
hh.cv.yview_moveto(0)

app._adv_home.open_mode("6")
pump(0.8)
check(not home_shown() and app.mode_var.get() == "6", "clic carte 6 : mode selectionne, accueil masque")
check(app._accordion_open_category == "caches" and app._rail_frames["caches"].winfo_ismapped()
      and not any(f.winfo_ismapped() for k, f in app._rail_frames.items() if k != "caches"), "rail REDUIT a la section du mode (caches seul)")
check(app._mode_radios_adv["6"].winfo_ismapped() and app._mode_radios_adv["7"].winfo_ismapped() and not app._mode_radios_adv["20"].winfo_ismapped(), "rail : modes 6 et 7 seulement")
check(app._adv_home_btn.winfo_ismapped(), "bouton « Tous les outils » visible")
app._on_accordion_toggle("images")
pump(0.3)
rb = app._mode_radios_adv["10"]      # groupe le plus long du rail
check(rb.winfo_ismapped() and rb.winfo_rooty() + rb.winfo_height() <= app._adv_actions.winfo_rooty(), "le rail (groupe images, 6 modes) ne deborde pas sur la barre d'action")
w = app._rail_frames["images"].winfo_width()
check(w < 260, "rail etroit (%d px)" % w)
app._on_accordion_toggle("caches")
for w in (app._adv_action_card.btn, app.btn_pick_roms_adv, app.btn_quit_app_adv):      # mode 6 : carte d'action (remplace DEMARRER), dossier ROMs, Quitter
    check(w.winfo_ismapped() and w.winfo_rooty() + w.winfo_height() <= app.root.winfo_rooty() + app.root.winfo_height(), "barre d'action visible : %s" % w.cget("text"))
check(app.mode_detail_title_lbl_adv.cget("text").startswith("6 · "), "en-tete du detail : « %s »" % app.mode_detail_title_lbl_adv.cget("text"))
app._mode_radios_adv["20"].invoke()
pump(0.3)
check(app.mode_var.get() == "20", "un clic dans le rail change de mode sans repasser par l'accueil")

for m, card in (("2", True), ("11", True), ("3", False)):       # modes sans reglages : carte d'action + gros bouton, DEMARRER du bas masque
    app._adv_home.open_mode(m)
    pump(0.8)
    c_ = getattr(app, "_adv_action_card", None)
    shown = c_ is not None and bool(c_.winfo_manager())
    check(shown == card, "mode %s : carte d'action %s" % (m, "affichee" if card else "absente"))
    check(bool(app.btn_start_adv.winfo_manager()) != card, "mode %s : bouton DEMARRER du bas %s" % (m, "masque" if card else "visible"))
    if card:
        check("▶" in c_.btn.cget("text") and not c_.need.winfo_manager() and c_.btn.pack_info()["anchor"] == "center", "mode %s : pas de mention « Il faut », bouton centre" % m)

# mode 14 : le panneau de mise a jour du firmware s'affiche DANS la page detail (plus de fenetre a part)
tkm.check_for_updates = lambda *a, **k: {"firmware_latest": "9.99"}
tkm.find_dmd = lambda *a, **k: {"ip": "192.168.1.50", "version": "1.00", "is_pi": False, "channel": None}
tkm.fetch_channel_manifests = lambda **k: {}
tkm.mode14_latest = lambda dmd, mans: "9.99"
tkm.mode14_state = lambda dmd, latest: "available"
app._adv_home.open_mode("14")
pump(0.8)
n_top = len([w for w in app.root.winfo_children() if isinstance(w, tk.Toplevel)])
app._on_start_clicked_impl()
pump(1.5)
h = getattr(app, "_adv_inline", None)
check(h is not None and h.winfo_ismapped() and str(h).startswith(str(app.right_adv)), "mode 14 : panneau integre a la page detail")
check(len([w for w in app.root.winfo_children() if isinstance(w, tk.Toplevel)]) == n_top, "mode 14 : aucune fenetre a part")
check(not app._adv_action_card.winfo_manager(), "mode 14 : la carte d'action cede la place au panneau")
txt = []
walk_ = lambda w: [txt.append(str(c.cget("text"))) if "text" in c.keys() else None or walk_(c) for c in w.winfo_children()]
def _w(w):
    for c in w.winfo_children():
        if "text" in c.keys():
            txt.append(str(c.cget("text")))
        _w(c)
_w(h)
check(any("192.168.1.50" in s for s in txt), "mode 14 : etat du DMD affiche dans le panneau (%s)" % [s[:50] for s in txt][:3])
h.destroy()
pump(0.4)
check(getattr(app, "_adv_inline", None) is None and bool(app._adv_action_card.winfo_manager()), "mode 14 : « Fermer » rend la carte d'action")
app._on_start_clicked_impl()
pump(0.8)
app._adv_home.open_mode("2")
pump(0.8)
check(getattr(app, "_adv_inline", None) is None, "changement de mode : le panneau du mode 14 disparait")

tkm.BOOT_ANIM_MIN_FW_NUM = 0
app._adv_home.open_mode("19")
pump(0.8)
app._on_start_clicked_impl()
pump(1.5)
h = getattr(app, "_adv_inline", None)
check(h is not None and h.mode == "19" and h.winfo_ismapped(), "mode 19 : panneau integre a la page detail")
check(len([w for w in app.root.winfo_children() if isinstance(w, tk.Toplevel)]) == n_top, "mode 19 : aucune fenetre a part")
txt.clear()
_w(h)
check(any("192.168.1.50" in s for s in txt), "mode 19 : etat du DMD affiche (%s)" % [s[:40] for s in txt][:3])
h.destroy()
pump(0.4)
check(getattr(app, "_adv_inline", None) is None and bool(app._adv_action_card.winfo_manager()), "mode 19 : « Fermer » rend la carte d'action")

tkm.fetch_quotes_manifest = lambda *a, **k: None
tkm.fetch_community_manifest = lambda *a, **k: None
import RecalBoxDMD_prefs as _pp  # noqa: E402
_pp.set("pi_payload_dir", str(Path(tempfile.mkdtemp())))     # pas de telechargement de la charge utile pendant le test
app.target_var.set("pi")
app._apply_target("pi", resync=False)
pump(0.5)
for m in ("15", "16", "17"):
    app._adv_home.open_mode(m)
    pump(0.8)
    app._p4_ok = True
    app._on_start_clicked_impl()
    pump(1.5)
    h = getattr(app, "_adv_inline", None)
    check(h is not None and h.mode == m and h.winfo_ismapped(), "mode %s : panneau integre a la page detail" % m)
    check(len([w for w in app.root.winfo_children() if isinstance(w, tk.Toplevel)]) == n_top, "mode %s : aucune fenetre a part" % m)
    txt.clear()
    if h is not None:
        _w(h)
    check(len(txt) >= 2, "mode %s : contenu du panneau (%s)" % (m, [s[:30] for s in txt][:3]))
    if h is not None:
        h.destroy()
    pump(0.4)
    check(getattr(app, "_adv_inline", None) is None and bool(app._adv_action_card.winfo_manager()), "mode %s : fermeture rend la carte d'action" % m)

# mode 10 : la galerie de l'image de secours s'affiche DANS la page detail (avant : fenetre modale)
app.target_var.set("esp")
app._apply_target("esp", resync=False)
pump(0.5)
app._adv_home.open_mode("10")
pump(0.8)
card10 = app._adv_action_card
check(int(str(card10.cget("bd"))) == 0 and card10.cget("relief") == "flat", "carte d'action : plus de cadre autour du bouton (bd=%s, relief=%s)" % (card10.cget("bd"), card10.cget("relief")))
check(not app._default_image_frame_adv.winfo_manager(), "mode 10 : l'ancien bouton « Image de secours » (fenetre) n'est plus affiche")
pump(1.5)
h = getattr(app, "_adv_inline", None)
check(h is not None and h.mode == "10" and h.winfo_ismapped(), "mode 10 : la galerie s'ouvre DIRECTEMENT dans la page (sans bouton intermediaire)")
check(not app._adv_action_card.winfo_manager() and not app.btn_start_adv.winfo_manager(), "mode 10 : ni carte d'action ni bouton DEMARRER")
check(len([w for w in app.root.winfo_children() if isinstance(w, tk.Toplevel)]) == n_top, "mode 10 : aucune fenetre a part")
txt.clear()
_w(h)
check(any("Importer" in s or "Import" in s for s in txt), "mode 10 : bouton d'import present (%s)" % [s[:25] for s in txt][:4])
check(not any(s == "Fermer" for s in txt), "mode 10 : pas de bouton Fermer")
cvs_ = []
def _fc(w):
    for c_ in w.winfo_children():
        if isinstance(c_, tk.Canvas):
            cvs_.append(c_)
        _fc(c_)
_fc(h)
gal_ = cvs_[0].winfo_children()[0]
check(abs(cvs_[0].winfo_height() - gal_.winfo_reqheight()) <= 4, "mode 10 : le cadre defilant est ajuste aux apercus (%d px pour %d px de contenu)" % (cvs_[0].winfo_height(), gal_.winfo_reqheight()))
check(len(gal_.winfo_children()) >= 4, "mode 10 : au moins 4 apercus (%d)" % len(gal_.winfo_children()))
sizes_ = {(w_.winfo_width(), w_.winfo_height()) for w_ in gal_.winfo_children()}
check(len(sizes_) == 1, "mode 10 : tous les cadres d'apercu ont la meme taille (%s)" % sorted(sizes_))
sbs_ = [c_ for c_ in cvs_[0].master.winfo_children() if isinstance(c_, tk.Scrollbar)]
check(bool(sbs_) and not sbs_[0].winfo_manager(), "mode 10 : 4 apercus tiennent : pas d'ascenseur")
# beaucoup d'images : le cadre cesse de grandir et l'ascenseur revient
from PIL import Image as _Im  # noqa: E402
_ud = app._default_images_user_dir()
_ud.mkdir(parents=True, exist_ok=True)
for _i in range(10):
    _Im.new("RGB", (128, 32), (20 * _i, 80, 160)).save(_ud / ("perso_%d.png" % _i))
import RecalBoxDMD_advanced_home as _ahm  # noqa: E402
_ahm.open_inline(app, "10", lambda h_: app._on_default_image_picker_clicked(host=h_))
pump(1.2)
h = app._adv_inline
cvs_ = []
_fc(h)
gal_ = cvs_[0].winfo_children()[0]
sbs_ = [c_ for c_ in cvs_[0].master.winfo_children() if isinstance(c_, tk.Scrollbar)]
check(len(gal_.winfo_children()) >= 14 and bool(sbs_) and bool(sbs_[0].winfo_manager()), "mode 10 : beaucoup d'images (%d) : l'ascenseur revient" % len(gal_.winfo_children()))
check(cvs_[0].winfo_height() < gal_.winfo_reqheight(), "mode 10 : le cadre ne depasse pas sa hauteur maximale (%d px pour %d px de contenu)" % (cvs_[0].winfo_height(), gal_.winfo_reqheight()))
_vis = {(w_.winfo_width(), w_.winfo_height()) for w_ in gal_.winfo_children() if w_.winfo_ismapped() and w_.winfo_y() + w_.winfo_height() <= cvs_[0].winfo_height()}
check(len({h_ for _w2, h_ in _vis}) == 1 and max(w_ for w_, _h2 in _vis) - min(w_ for w_, _h2 in _vis) <= 1, "mode 10 : tailles identiques aussi avec beaucoup d'images (apercus visibles : %s)" % sorted(_vis))
for _p in _ud.glob("perso_*.png"):
    _p.unlink()

# onglet Installation : l'image du theme est decoupee entre les cadres (colonnes), les cadres restent pleins
app.nb_top.select(app.tab_main)
pump(2.0)
mh = app._mode1_home
fr_ = mh.frame
if fr_ is not None:
    cols = [w for w in fr_.winfo_children() if isinstance(w, tk.Frame)]
    check(not getattr(fr_, "_no_bg_slice", False) and any(getattr(c_, "_slice_labels", None) for c_ in [fr_] + cols), "Installation : image du theme derriere les colonnes (entre les cadres)")
    boxes = [w for c_ in cols for w in c_.winfo_children() if isinstance(w, tk.Frame)]
    check(bool(boxes) and all(getattr(b_, "_no_bg_slice", False) and not getattr(b_, "_slice_labels", None) for b_ in boxes), "Installation : les cadres restent pleins (%d)" % len(boxes))
else:
    check(False, "Installation : accueil affiche")
app.nb_top.select(app.tab_advanced)
pump(0.5)

app._adv_home.show_home()
pump(0.8)
check(home_shown(), "« Tous les outils » rouvre l'accueil")

app.lang_var.set("en")
app._on_language_changed() if hasattr(app, "_on_language_changed") else None
pump(1.0)
tx = []


def walk(w):
    for c in w.winfo_children():
        try:
            tx.append(str(c.cget("text")))
        except tk.TclError:
            pass
        walk(c)


walk(app._adv_home.frame)
check(any(s.startswith("GET CONTENT") for s in tx),"titres de groupe en anglais apres changement de langue")

print("%d echec(s)" % fails, file=sys.__stdout__)
app.root.destroy()
sys.exit(1 if fails else 0)
