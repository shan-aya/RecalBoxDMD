"""Test de la fenetre « Playlists saisonnieres » (RecalBoxDMD_GUI v146) dans un VRAI mainloop Tk : ouverture, rendu des lignes, alerte de chevauchement
bloquante / avertissement, validation, enregistrement sur une SD factice, suppression, FR/EN/ES. Usage : python test_season_gui.py"""
import sys
import tempfile
import tkinter as tk
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import RecalBoxDMD_GUI as g  # noqa: E402
import RecalBoxDMD_tool as tkm  # noqa: E402

fails = 0


def check(cond, what):
    global fails
    if not cond:
        fails += 1
        print("ECHEC :", what)


class Stub:
    """Juste ce que _on_playlist_seasons_clicked utilise de RetroBoxLEDGui."""
    _season_parse_md = staticmethod(g.RetroBoxLEDGui._season_parse_md)
    _season_fmt_md = staticmethod(g.RetroBoxLEDGui._season_fmt_md)

    def __init__(self, root, lang, sd_root):
        self.root, self.tkmod, self._playlist_sd_root, self._lang = root, tkm, sd_root, lang

    def _theme_colors(self):                  # couleurs du theme actif (vide = valeurs par defaut de la fenetre)
        return {}

    def _center_toplevel(self, win):
        pass

    def _refresh_playlist_existing_list(self):   # appelee apres l'enregistrement sur la SD (marqueurs saisonniers)
        self.refreshed = getattr(self, "refreshed", 0) + 1

    def _get_ui_t(self):
        return g.UI_TRANSLATIONS[self._lang]


def walk(w):
    yield w
    for c in w.winfo_children():
        yield from walk(c)


def labels_text(win):
    return [w.cget("text") for w in walk(win) if isinstance(w, tk.Label)]


def find_btn(win, text):
    return next(w for w in walk(win) if isinstance(w, tk.Button) and w.cget("text") == text)


def combos_of(win):
    return [w for w in walk(win) if w.winfo_class() == "TCombobox"]


def main() -> int:
    root = tk.Tk()
    root.withdraw()
    with tempfile.TemporaryDirectory() as d:
        sd = Path(d)
        (sd / "playlists").mkdir()
        for n in ("Halloween", "Noel", "Hiver", "Defaut"):
            (sd / "playlists" / f"{n}.txt").write_text("/gifs/x/a.gif\n", encoding="utf-8")
        tkm.write_season_rules(sd, [{"fete": "halloween", "start": 0, "end": 0, "playlist": "Halloween", "mode": "excl"},
                                    {"fete": "", "start": 1201, "end": 228, "playlist": "Hiver", "mode": "mix"}])
        for lang in ("fr", "en", "es"):
            for k in ("playlist_season_btn", "season_title", "season_help", "season_add_btn", "season_save_sd_btn", "season_send_dmd_btn", "season_conf_block"):
                check(k in g.UI_TRANSLATIONS[lang], f"cle {k} absente en {lang}")
        ui = g.UI_TRANSLATIONS["fr"]
        g.RetroBoxLEDGui._on_playlist_seasons_clicked(Stub(root, "fr", sd))
        root.update()
        win = next(w for w in root.winfo_children() if isinstance(w, tk.Toplevel))
        check(win.title() == ui["season_title"], "titre de la fenetre")
        check(len(combos_of(win)) == 6, f"2 regles x 3 listes = 6 combobox, obtenu {len(combos_of(win))}")
        texts = " ".join(labels_text(win))
        check("⚠" not in texts and "⛔" not in texts, "Halloween et Hiver ne se recouvrent pas : aucune alerte")
        # + une periode (Noel exclusive par defaut) : sa playlist = Noel ; elle recouvre Hiver (mixte) -> avertissement
        find_btn(win, ui["season_add_btn"]).invoke()
        root.update()
        combos = combos_of(win)
        check(len(combos) == 9, f"3 regles = 9 combobox, obtenu {len(combos)}")
        combos[7].set("Noel")
        combos[7].event_generate("<<ComboboxSelected>>")
        root.update()
        texts = " ".join(labels_text(win))
        check("⚠" in texts, "avertissement attendu : Noel (exclusive) recouvre Hiver (mixte)")
        check("⛔" not in texts, "pas d'alerte bloquante pour exclusive / mixte")
        # ligne 1 -> Noel : deux exclusives Noel = bloquant
        combos[0].set(ui["season_fete_noel"])
        combos[0].event_generate("<<ComboboxSelected>>")
        root.update()
        check("⛔" in " ".join(labels_text(win)), "alerte BLOQUANTE attendue : deux exclusives Noel")
        find_btn(win, ui["season_save_sd_btn"]).invoke()
        root.update()
        check(tkm.read_season_rules(sd)[0]["fete"] == "halloween", "le refus ne doit pas modifier le fichier")
        check(ui["season_err_overlap"] in labels_text(win), "message de refus affiche")
        # correction -> enregistrement
        combos[0].set(ui["season_fete_halloween"])
        combos[0].event_generate("<<ComboboxSelected>>")
        root.update()
        find_btn(win, ui["season_save_sd_btn"]).invoke()
        root.update()
        saved = tkm.read_season_rules(sd)
        check(len(saved) == 3 and saved[2]["playlist"] == "Noel" and saved[2]["mode"] == "excl", f"enregistre : {saved}")
        # dates libres invalides : Entry « du » de la ligne 2 (Hiver, dates libres) -> « 99/99 »
        entries = [w for w in walk(win) if w.winfo_class() == "Entry"]   # (ttk.Combobox herite de Entry : on filtre sur la classe Tk)
        entries[2].delete(0, "end")
        entries[2].insert(0, "99/99")
        root.update()
        find_btn(win, ui["season_save_sd_btn"]).invoke()
        root.update()
        check(ui["season_err_dates"].format(n=2) in labels_text(win), "message de dates invalides (periode 2)")
        entries[2].delete(0, "end")
        entries[2].insert(0, "01/12")
        root.update()
        # suppression
        dels = [w for w in walk(win) if isinstance(w, tk.Button) and w.cget("text") == ui["season_delete_btn"]]
        check(len(dels) == 3, "3 boutons Supprimer")
        dels[2].invoke()
        root.update()
        check(len(combos_of(win)) == 6, "suppression d'une ligne")
        # sans carte SD : l'enregistrement local est refuse proprement
        win.destroy()
        g.RetroBoxLEDGui._on_playlist_seasons_clicked(Stub(root, "fr", None))
        root.update()
        w3 = [w for w in root.winfo_children() if isinstance(w, tk.Toplevel)][-1]
        find_btn(w3, ui["season_add_btn"]).invoke()
        root.update()
        pl = combos_of(w3)[1]
        pl.set("X")
        pl.event_generate("<<ComboboxSelected>>")
        find_btn(w3, ui["season_save_sd_btn"]).invoke()
        root.update()
        check(ui["season_no_sd"] in labels_text(w3), "message « aucune carte SD »")
        w3.destroy()
        for lang in ("en", "es"):
            g.RetroBoxLEDGui._on_playlist_seasons_clicked(Stub(root, lang, sd))
            root.update()
            w2 = [w for w in root.winfo_children() if isinstance(w, tk.Toplevel)][-1]
            check(w2.title() == g.UI_TRANSLATIONS[lang]["season_title"], f"titre {lang}")
            w2.destroy()
    root.destroy()
    print("OK : fenetre saisonniere (Tk mainloop) conforme" if not fails else f"{fails} echec(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
