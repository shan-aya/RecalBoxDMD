"""Test du Mode 15 fusionne « Citations » (themes officiels + communaute, SD ou Wi-Fi) (RecalBoxDMD_GUI) dans un VRAI mainloop Tk, contre un faux GitHub et un faux DMD :
liste a cocher (nombre d'entrees + auteur), installation sur carte SD factice, Mode 1 (themes officiels + communaute dans la MEME fenetre),
envoi Wi-Fi (Pi, puis ESP32 avec memoire critique), limite de 24 themes, FR/EN/ES. Usage : python test_community_quotes_gui.py"""
import os as _os, tempfile as _tf
_os.environ["RECALBOXDMD_INSTALLED_REC"] = _os.path.join(_tf.mkdtemp(prefix="rec_"), "_installed.json")   # trace isolee
import hashlib
import json
import sys
import tempfile
import threading
import time
import tkinter as tk
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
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


# ------------------------------------------------------------------ faux GitHub (paquet officiel + communaute) et faux DMD
def theme(lines):
    return ("\n".join(lines) + "\n").encode("utf-8")


OFF_FILE = theme([f"Citation {i} | Auteur {i}" for i in range(10)])
COM_QUOTE = theme([f"Réplique {i} | Auteur {i}" for i in range(12)])
COM_QUIZ = theme([f"Q{i} ? | A / B / C | {1 + i % 3}" for i in range(10)])


def entry(rel, data, kind, lang, title, lines, author=None):
    e = {"lang": lang, "name": Path(rel).stem, "kind": kind, "title": title, "lines": lines, "size": len(data), "bg": "x", "sample": "s",
         "sha256": hashlib.sha256(data).hexdigest(), "file": rel}
    if author:
        e["author"] = author
    return e


OFF = {"pack": "quotes", "rev": 1, "backgrounds": [], "themes": [entry("fr/citations-celebres.txt", OFF_FILE, "quote", "fr", "Citations célèbres", 10)]}
COM = {"pack": "quotes_community", "rev": 2, "backgrounds": [], "themes": [
    entry("fr/celebres-films.txt", COM_QUOTE, "quote", "fr", "Citations de films", 12, "Jamyz"),
    entry("en/quiz-retro-games.txt", COM_QUIZ, "quiz", "en", "Games quiz", 10)]}   # sans author -> CONTRIBUTORS.md
CONTRIB = ("| Date | Discord | Fichier | Thèmes |\n|---|---|---|---|\n"
           "| 2026-11-05 | Léa M (lea) | [en/quiz-retro-games.txt](en/quiz-retro-games.txt) | quiz, en |\n").encode()


class Raw(BaseHTTPRequestHandler):
    kind = "off"

    def log_message(self, *a):
        pass

    def do_GET(self):
        p = urllib.parse.unquote(self.path.split("?")[0].lstrip("/"))
        files = {"fr/citations-celebres.txt": OFF_FILE, "fr/celebres-films.txt": COM_QUOTE, "en/quiz-retro-games.txt": COM_QUIZ}
        man = OFF if self.server.kind == "off" else COM
        body = {"manifest.json": json.dumps(man).encode(), "CONTRIBUTORS.md": CONTRIB}.get(p) or files.get(p)
        self.send_response(200 if body else 404)
        self.end_headers()
        if body:
            self.wfile.write(body)


class DMD(BaseHTTPRequestHandler):
    store = {"fr": {}, "en": {}, "es": {}}
    platform, version, heap_fail = "rpi", "3.76", 0
    calls = []      # journal : "pause" / "upload" / "resume" (ordre des appels)

    def log_message(self, *a):
        pass

    def _send(self, code, body, ctype="application/json"):
        b = body if isinstance(body, bytes) else body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        path, _, q = self.path.partition("?")
        a = dict(x.split("=", 1) for x in q.split("&") if "=" in x)
        if path == "/load":
            return self._send(200, json.dumps({"brightness": 5, "fw_version": DMD.version, "platform": DMD.platform}))
        if path == "/quotes-list":
            return self._send(200, json.dumps([{"n": n, "s": len(d)} for n, d in sorted(DMD.store[a["lang"]].items())]))
        if path == "/quotes-get":
            d = DMD.store[a["lang"]].get(urllib.parse.unquote(a["name"]))
            return self._send(200, d, "text/plain") if d is not None else self._send(404, "ERR")
        self._send(404, "")

    def do_POST(self):
        path, _, q = self.path.partition("?")
        a = dict(x.split("=", 1) for x in q.split("&") if "=" in x)
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if path == "/dmd-pause":
            DMD.calls.append("pause")
            return self._send(200, "OK", "text/plain")
        if path == "/dmd-resume":
            DMD.calls.append("resume")
            return self._send(200, "OK", "text/plain")
        if path == "/upload" and a.get("kind") == "quote":
            DMD.calls.append("upload")
            if DMD.heap_fail > 0:
                DMD.heap_fail -= 1
                return self._send(200, "ERR: heap critique, reessayez", "text/plain")
            DMD.store[a["lang"]][urllib.parse.unquote(a["dir"])] = body.split(b"\r\n\r\n", 1)[1].rsplit(b"\r\n--", 1)[0]
            return self._send(200, json.dumps({"files": [{"ok": True}]}) if DMD.platform == "rpi" else "OK", "application/json" if DMD.platform == "rpi" else "text/plain")
        self._send(404, "")


def serve(handler, port, kind=None):
    srv = ThreadingHTTPServer(("127.0.0.1", port), handler)
    srv.kind = kind
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


serve(Raw, 8771, "off")
serve(Raw, 8772, "com")
serve(DMD, 8773)
tkm.QUOTES_RAW_BASE = "http://127.0.0.1:8771"
tkm.QUOTES_COMMUNITY_RAW_BASE = "http://127.0.0.1:8772"
IP = "127.0.0.1:8773"


# ------------------------------------------------------------------ harnais Tk
class Prefs:
    def __init__(self):
        self.d = {"dmd_ip": IP}

    def get(self, k, default=None):
        return self.d.get(k, default)

    def set(self, k, v):
        self.d[k] = v


class Stub:
    _app_closing = False

    def __init__(self, root, lang, sd):
        self.root, self.tkmod, self._lang, self._sd = root, tkm, lang, sd
        self.lang_var = tk.StringVar(value=lang)
        self.infos = []

    def _theme_colors(self):
        return {}

    def _center_toplevel(self, win):
        pass

    def _get_ui_t(self):
        return g.UI_TRANSLATIONS[self._lang]

    def _find_dmd_sd_root(self):
        return self._sd

    def _themed_info(self, title, msg):
        self.infos.append(msg)


def walk(w):
    yield w
    for c in w.winfo_children():
        yield from walk(c)


def texts(win):
    return [w.cget("text") for w in walk(win) if isinstance(w, (tk.Label, tk.Checkbutton, tk.Button, tk.Radiobutton))]


def pump(root, cond, timeout=10.0):
    """Attend cond() dans un VRAI mainloop (les threads de l'appli postent dans la file Tk par root.after : sans mainloop ils echouent)."""
    state = {"ok": False}
    t0 = time.time()

    def tick():
        if cond():
            state["ok"] = True
            root.quit()
        elif time.time() - t0 > timeout:
            root.quit()
        else:
            root.after(30, tick)
    root.after(30, tick)
    root.mainloop()
    return state["ok"]

def btn(win, text):
    return next(w for w in walk(win) if isinstance(w, tk.Button) and w.cget("text") == text)


def checks(win):
    return [w for w in walk(win) if isinstance(w, tk.Checkbutton)]


def open_win(root, lang, sd, **kw):
    g.prefs = Prefs()
    stub = Stub(root, lang, sd)
    g.RetroBoxLEDGui._open_quotes_window(stub, **kw)
    win = stub._quotes_win if hasattr(stub, "_quotes_win") else None
    return stub, win


def main():
    root = tk.Tk()
    root.withdraw()
    ui = g.UI_TRANSLATIONS["fr"]

    # ---- 1) Mode 21, carte SD : liste (nombre d'entrees + auteur), installation
    sd = Path(tempfile.mkdtemp(prefix="sd_"))
    stub, win = open_win(root, "fr", str(sd), community="only")
    check(pump(root, lambda: len(checks(win)) >= 2), "Mode 21 : les 2 themes de la communaute s'affichent")
    tx = texts(win)
    check(any("Citations de films" in t and "12 entrées" in t and "par Jamyz" in t for t in tx), f"ligne avec nombre d'entrees + auteur : {tx}")
    check(any("Games quiz" in t and "par Léa M" in t for t in tx), "auteur repris de CONTRIBUTORS.md quand le manifeste n'en a pas")
    check(not any("Citations célèbres" in t for t in tx), "Mode 21 : aucun theme officiel")
    check(all(not v.get() for v in [w for w in []]), "")
    cbs = checks(win)
    for c in cbs:
        c.invoke() if not c.getvar(c.cget("variable")) == "1" else None
    btn(win, ui["mode15_btn_install"]).invoke()
    check(pump(root, lambda: (sd / "widgets/quotes/fr/celebres-films.txt").exists() and (sd / "widgets/quotes/en/quiz-retro-games.txt").exists()), "installation sur la carte SD")
    check((sd / "widgets/quotes/fr/celebres-films.txt").read_bytes() == b"# auteur: Jamyz\n" + COM_QUOTE, "contenu identique (+ en-tete auteur)")
    check(pump(root, lambda: stub.infos), "compte rendu affiche")
    check(any("2 thème" in i for i in stub.infos), f"compte rendu : {stub.infos}")
    check(pump(root, lambda: any("à jour" in t for t in texts(win))), "les themes installes passent « a jour »")
    check(not (sd / "widgets/quotes/_pack.json").exists(), "l'index officiel n'est pas touche")
    win.destroy()

    # ---- 2) Mode 1 : officiels + communaute dans la MEME fenetre (dossier de travail)
    work = Path(tempfile.mkdtemp(prefix="work_"))
    stub, win = open_win(root, "fr", None, dest=str(work), community="both")
    check(pump(root, lambda: len(checks(win)) >= 3), "Mode 1 : 3 themes (1 officiel + 2 communaute)")
    tx = texts(win)
    check(ui["mode21_section_official"] in tx and ui["mode21_section"] in tx, "deux sections dans la meme fenetre")
    cb = {c.cget("text"): c for c in checks(win)}
    check(any(k.startswith("Citations de films") for k in cb), "theme communautaire present")
    next(c for k, c in cb.items() if k.startswith("Citations de films")).select()
    btn(win, ui["mode15_btn_install"]).invoke()
    check(pump(root, lambda: (work / "widgets/quotes/fr/celebres-films.txt").exists()), "Mode 1 : theme communautaire coche installe dans le dossier de travail")
    check((work / "widgets/quotes/fr/citations-celebres.txt").exists(), "Mode 1 : theme officiel pre-coche (langue de l'interface) installe aussi")
    win.destroy()

    # ---- 3) Wi-Fi (Pi)
    DMD.calls.clear()
    stub, win = open_win(root, "fr", str(sd), community="only")
    pump(root, lambda: len(checks(win)) >= 2)
    next(w for w in walk(win) if isinstance(w, tk.Radiobutton) and w.cget("text") == ui["mode21_dest_wifi"]).invoke()
    check(pump(root, lambda: any(ui["mode21_btn_install_wifi"] == t for t in texts(win))), "destination Wi-Fi : bouton « Envoyer au DMD »")
    check(any("Raspberry Pi" in t and IP in t for t in texts(win)), "intro Wi-Fi : appareil et adresse")
    for c in checks(win):
        c.select()
    btn(win, ui["mode21_btn_install_wifi"]).invoke()
    check(pump(root, lambda: "celebres-films" in DMD.store["fr"] and "quiz-retro-games" in DMD.store["en"], 15), "envoi Wi-Fi : themes presents sur le DMD")
    check(DMD.store["fr"].get("celebres-films") == b"# auteur: Jamyz\n" + COM_QUOTE, "envoi Wi-Fi : contenu verifie (+ en-tete auteur)")
    check("pause" not in DMD.calls and "resume" not in DMD.calls and "upload" in DMD.calls, f"Raspberry Pi : ni pause ni reprise : {DMD.calls}")
    check(pump(root, lambda: stub.infos and "Wi-Fi" in stub.infos[-1]), "compte rendu Wi-Fi")
    win.destroy()

    # ---- 3b) Mode 15 fusionne (officiels + communaute, SD ou Wi-Fi) : envoi Wi-Fi d'un theme officiel ET d'un theme communautaire
    DMD.store["fr"].clear(); DMD.store["en"].clear()
    stub, win = open_win(root, "fr", str(sd), community="both")
    pump(root, lambda: len(checks(win)) >= 3)
    tx = texts(win)
    check(ui["mode21_section_official"] in tx and ui["mode21_section"] in tx, "Mode 15 fusionne : deux sections")
    next(w for w in walk(win) if isinstance(w, tk.Radiobutton) and w.cget("text") == ui["mode21_dest_wifi"]).invoke()
    check(pump(root, lambda: any(ui["mode21_btn_install_wifi"] == t for t in texts(win))), "Mode 15 fusionne : destination Wi-Fi proposee")
    for c in checks(win):
        c.deselect()
    [c.select() for c in checks(win) if c.cget("text").startswith(("Citations célèbres", "Citations de films"))]
    btn(win, ui["mode21_btn_install_wifi"]).invoke()
    check(pump(root, lambda: "celebres-films" in DMD.store["fr"], 15), "Mode 15 fusionne : theme communautaire envoye par Wi-Fi")
    check(pump(root, lambda: any("citations-celebres" in k for k in DMD.store["fr"]), 15), "Mode 15 fusionne : theme officiel envoye par Wi-Fi")
    win.destroy()

    # ---- 3b2) la fenetre n'apparait qu'une fois COMPLETE (cachee pendant le chargement, puis affichee avec la liste)
    root.deiconify()       # une fenetre liee a une fenetre principale masquee reste masquee : on l'affiche pour ce controle
    stub, win = open_win(root, "fr", str(sd), community="both")
    check(win.state() == "withdrawn", "pendant le chargement : fenetre cachee (pas ouverte vide)")
    check(pump(root, lambda: len(checks(win)) >= 3), "liste chargee")
    check(pump(root, lambda: win.state() == "normal"), "liste prete : la fenetre est affichee, complete")
    win.destroy()
    root.withdraw()

    # ---- 3c) double declenchement (double clic, avis + bouton) : UNE seule fenetre Citations
    stub, win = open_win(root, "fr", str(sd), community="both")
    n_before = sum(1 for w in root.winfo_children() if isinstance(w, tk.Toplevel))
    g.RetroBoxLEDGui._open_quotes_window(stub, community="both")
    n_after = sum(1 for w in root.winfo_children() if isinstance(w, tk.Toplevel))
    check(n_after == n_before, f"2e declenchement : pas de 2e fenetre ({n_before} -> {n_after})")
    check(stub._quotes_win is win, "2e declenchement : la fenetre existante est reutilisee")
    win.destroy()
    g.RetroBoxLEDGui._open_quotes_window(stub, community="both")
    check(stub._quotes_win is not win and stub._quotes_win.winfo_exists(), "apres fermeture : la fenetre se rouvre")
    stub._quotes_win.destroy()

    # ---- 3d) ESP32 : le DMD est mis en pause AVANT les envois et REPRIS apres
    DMD.platform, DMD.version = "esp32", "4.01"
    DMD.calls.clear(); DMD.store["fr"].clear(); DMD.store["en"].clear()
    stub, win = open_win(root, "fr", str(sd), community="only")
    pump(root, lambda: len(checks(win)) >= 2)
    next(w for w in walk(win) if isinstance(w, tk.Radiobutton) and w.cget("text") == ui["mode21_dest_wifi"]).invoke()
    check(pump(root, lambda: any(ui["mode21_btn_install_wifi"] == t for t in texts(win))), "ESP32 : destination Wi-Fi proposee")
    [c.select() for c in checks(win)]
    btn(win, ui["mode21_btn_install_wifi"]).invoke()
    check(pump(root, lambda: DMD.calls and DMD.calls[-1] == "resume", 20), f"ESP32 : le DMD est REPRIS a la fin : {DMD.calls}")
    check(DMD.calls[0] == "pause" and DMD.calls.count("pause") == 1 and DMD.calls.count("resume") == 1 and DMD.calls.count("upload") >= 2,
          f"ESP32 : pause AVANT les envois, reprise APRES : {DMD.calls}")
    win.destroy()
    DMD.platform, DMD.version = "rpi", "3.76"
    DMD.store["fr"].clear(); DMD.store["en"].clear()

    # ---- 4) Wi-Fi : firmware trop ancien, puis ESP32 (memoire critique, relance)
    DMD.platform, DMD.version = "rpi", "3.40"
    stub, win = open_win(root, "fr", str(sd), community="only")
    pump(root, lambda: len(checks(win)) >= 2)
    next(w for w in walk(win) if isinstance(w, tk.Radiobutton) and w.cget("text") == ui["mode21_dest_wifi"]).invoke()
    check(pump(root, lambda: any("trop ancien" in t for t in texts(win))), "Pi 3.40 : refuse (trop ancien)")
    win.destroy()
    DMD.platform, DMD.version, DMD.heap_fail = "esp32", "3.97", 1
    DMD.store["en"].clear()
    stub, win = open_win(root, "fr", str(sd), community="only")
    pump(root, lambda: len(checks(win)) >= 2)
    next(w for w in walk(win) if isinstance(w, tk.Radiobutton) and w.cget("text") == ui["mode21_dest_wifi"]).invoke()
    check(pump(root, lambda: any("ESP32" in t and "un par un" in t for t in texts(win))), "ESP32 : consigne « un par un » affichee")
    [c.select() for c in checks(win)]
    btn(win, ui["mode21_btn_install_wifi"]).invoke()
    check(pump(root, lambda: "quiz-retro-games" in DMD.store["en"], 20), "ESP32 : envoi reussi apres la relance (memoire critique)")
    win.destroy()
    DMD.platform, DMD.version = "rpi", "3.76"

    # ---- 5) carte SD : limite de 24 themes / langue
    full = Path(tempfile.mkdtemp(prefix="full_"))
    (full / "widgets/quotes/fr").mkdir(parents=True)
    for i in range(24):
        (full / f"widgets/quotes/fr/t{i}.txt").write_text("x\n")
    stub, win = open_win(root, "fr", str(full), community="only")
    pump(root, lambda: len(checks(win)) >= 2)
    [c.select() for c in checks(win) if "Citations de films" in c.cget("text")]
    [c.deselect() for c in checks(win) if "Games" in c.cget("text")]
    btn(win, ui["mode15_btn_install"]).invoke()
    check(pump(root, lambda: any("24" in t and "Limite" in t for t in texts(win))), "limite de 24 themes annoncee")
    check(not (full / "widgets/quotes/fr/celebres-films.txt").exists(), "rien n'est ecrit au-dela de la limite")
    win.destroy()

    # ---- 6) carte SD introuvable : la liste s'affiche quand meme
    stub, win = open_win(root, "fr", None, community="only")
    check(pump(root, lambda: len(checks(win)) >= 2), "sans carte SD : liste affichee")
    check(any("non détectée" in t for t in texts(win)), "sans carte SD : message")
    win.destroy()

    # ---- 6b) Mode 15 inchange : themes officiels seuls, aucune trace de la communaute
    off_sd = Path(tempfile.mkdtemp(prefix="off_"))
    stub, win = open_win(root, "fr", str(off_sd))
    check(pump(root, lambda: len(checks(win)) >= 1), "Mode 15 : theme officiel affiche")
    tx = texts(win)
    check(not any("par Jamyz" in t or ui["mode21_section"] == t or ui["mode21_dest_wifi"] == t for t in tx), "Mode 15 : ni communaute ni destination Wi-Fi")
    btn(win, ui["mode15_btn_install"]).invoke()
    check(pump(root, lambda: (off_sd / "widgets/quotes/fr/citations-celebres.txt").exists()), "Mode 15 : installation officielle")
    check((off_sd / "widgets/quotes/_pack.json").exists() and not (off_sd / "widgets/quotes/_pack_community.json").exists(), "Mode 15 : index officiel seul")
    win.destroy()

    # ---- 7) FR / EN / ES : aucun libelle manquant
    for lang in ("en", "es"):
        stub, win = open_win(root, lang, str(sd), community="only")
        check(pump(root, lambda: len(checks(win)) >= 2), f"{lang} : liste")
        u = g.UI_TRANSLATIONS[lang]
        check(any(u["mode21_dest_wifi"] == t for t in texts(win)), f"{lang} : selecteur de destination traduit")
        win.destroy()
    for lang in ("fr", "en", "es"):
        u = g.UI_TRANSLATIONS[lang]
        miss = [k for k in g.UI_TRANSLATIONS["fr"] if k.startswith("mode21_") and k not in u]
        check(not miss, f"{lang} : cles manquantes {miss}")
    root.destroy()
    print("OK : tous les controles passent" if not fails else f"{fails} echec(s)")
    return fails


if __name__ == "__main__":
    sys.exit(main())

