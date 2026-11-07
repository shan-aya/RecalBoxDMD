"""Noyau des themes de la communaute (Mode 21) contre un faux GitHub et un faux DMD : manifeste + auteurs, controle du contenu, carte SD (index, sauvegarde), Wi-Fi Pi / ESP32 (relance memoire critique, ecriture tronquee, limite 24, versions minimales). Usage : python test_community_quotes_core.py"""
import os as _os, tempfile as _tf
_os.environ["RECALBOXDMD_INSTALLED_REC"] = _os.path.join(_tf.mkdtemp(prefix="rec_"), "_installed.json")   # trace isolee
import hashlib, json, os, re, sys, tempfile, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import RecalBoxDMD_tool as T

# --- thèmes de test
def theme(lines): return ("\n".join(lines) + "\n").encode("utf-8")
good = theme([f"Réplique {i} | Auteur {i}" for i in range(12)])
quiz = theme([f"Q{i} ? | A / B / C | {1 + i % 3}" for i in range(10)])
toolong = theme(["x" * 300 + " | y"] * 10)
FILES = {"fr/celebres-films.txt": good, "en/quiz-retro-games.txt": quiz, "fr/blague-trop-longue.txt": toolong, "es/citas-corrompu.txt": good}
def entry(rel, data, kind, lang, title, author=None, sha=None):
    e = {"lang": lang, "name": Path(rel).stem, "kind": kind, "title": title, "lines": 10, "size": len(data), "bg": "x", "sample": "s",
         "sha256": sha or hashlib.sha256(data).hexdigest(), "file": rel}
    if author: e["author"] = author
    return e
MAN = {"pack": "quotes_community", "rev": 3, "backgrounds": [], "themes": [
    entry("fr/celebres-films.txt", good, "quote", "fr", "Citations de films", "Jamyz"),
    entry("en/quiz-retro-games.txt", quiz, "quiz", "en", "Games quiz"),                      # sans author -> CONTRIBUTORS.md
    entry("fr/blague-trop-longue.txt", toolong, "joke", "fr", "Trop long", "X"),
    entry("es/citas-corrompu.txt", good, "quote", "es", "Corrompu", "Y", sha="0" * 64)]}
CONTRIB = ("# Contributeurs\n\n| Date | Discord | Fichier / File | Thèmes |\n|---|---|---|---|\n"
           "| 2026-11-05 | Jamyz (jamyz) | [fr/celebres-films.txt](fr/celebres-films.txt) | quote, fr |\n"
           "| 2026-11-05 | Léa M (lea) | [en/quiz-retro-games.txt](en/quiz-retro-games.txt) | quiz, en |\n").encode()

class Raw(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        p = self.path.split("?")[0].lstrip("/")
        body = {"manifest.json": json.dumps(MAN).encode(), "CONTRIBUTORS.md": CONTRIB}.get(p) or FILES.get(__import__("urllib.parse").parse.unquote(p))
        self.send_response(200 if body else 404); self.end_headers()
        if body: self.wfile.write(body)

class DMD(BaseHTTPRequestHandler):
    store = {"fr": {"existant": b"ancien\n"}, "en": {}, "es": {}}
    platform = "rpi"; version = "3.76"; heap_fail = 0; corrupt = False
    def log_message(self, *a): pass
    def _send(self, code, body, ctype="application/json"):
        b = body if isinstance(body, bytes) else body.encode(); self.send_response(code); self.send_header("Content-Type", ctype); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        path, _, q = self.path.partition("?"); args = dict(x.split("=", 1) for x in q.split("&") if "=" in x)
        if path == "/load": return self._send(200, json.dumps({"brightness": 5, "fw_version": self.version, "platform": self.platform}))
        if path == "/quotes-list": return self._send(200, json.dumps([{"n": n, "s": len(d)} for n, d in sorted(self.store[args["lang"]].items())]))
        if path == "/quotes-get":
            name = __import__("urllib.parse").parse.unquote(args["name"]); d = self.store[args["lang"]].get(name)
            return self._send(200, d, "text/plain") if d is not None else self._send(404, "ERR")
        self._send(404, "")
    def do_POST(self):
        path, _, q = self.path.partition("?"); args = dict(x.split("=", 1) for x in q.split("&") if "=" in x)
        n = int(self.headers.get("Content-Length", 0)); body = self.rfile.read(n)
        if path == "/upload" and args.get("kind") == "quote":
            if DMD.heap_fail > 0:
                DMD.heap_fail -= 1; return self._send(200, "ERR: heap critique, reessayez", "text/plain")
            data = body.split(b"\r\n\r\n", 1)[1].rsplit(b"\r\n--", 1)[0]
            name = __import__("urllib.parse").parse.unquote(args["dir"])
            self.store[args["lang"]][name] = data[:-1] if DMD.corrupt else data
            return self._send(200, json.dumps({"files": [{"ok": True}]}) if self.platform == "rpi" else "OK", "application/json" if self.platform == "rpi" else "text/plain")
        self._send(404, "")

def serve(handler, port):
    srv = ThreadingHTTPServer(("127.0.0.1", port), handler); threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv

serve(Raw, 8761); srv_dmd = serve(DMD, 8762)
T.QUOTES_COMMUNITY_RAW_BASE = "http://127.0.0.1:8761"
# la sonde et _dmd_http visent le port 80 : on les redirige vers 127.0.0.1:8762 en encodant le port dans « l'ip »
ip = "127.0.0.1:8762"

print("== manifeste")
man = T.fetch_community_manifest(); print("thèmes:", len(man["themes"]), "| auteurs:", {t["name"]: t["author"] for t in man["themes"]})
print("== validation du contenu"); print({k: T.validate_community_theme(v) for k, v in FILES.items() if k != "es/citas-corrompu.txt"}, "| binaire:", T.validate_community_theme(b"\x00\x01abc"), "| vide:", T.validate_community_theme(b"# x\n"))

print("== carte SD")
sd = Path(tempfile.mkdtemp(prefix="sd_"))
st = {t["name"]: t["state"] for t in T.community_theme_states(sd, man)}; print("états avant:", st)
done, failed, bak = T.install_community_themes(sd, man, [t["file"] for t in man["themes"]])
print("installés:", done); print("échecs:", [f if isinstance(f, str) else f for f in failed]); print("sauvegarde:", bak)
print("fichiers SD:", sorted(str(p.relative_to(sd)).replace(os.sep, "/") for p in (sd / "widgets" / "quotes").rglob("*") if p.is_file()))
st = {t["name"]: t["state"] for t in T.community_theme_states(sd, man)}; print("états après:", st)
(sd / "widgets/quotes/fr/celebres-films.txt").write_bytes(b"modifie par moi\n")
print("fichier modifié ->", [t["state"] for t in T.community_theme_states(sd, man) if t["name"] == "celebres-films"])
done, failed, bak = T.install_community_themes(sd, man, ["fr/celebres-films.txt"]); print("réinstallation -> sauvegarde faite:", bool(bak), "| contenu restauré:", (sd / "widgets/quotes/fr/celebres-films.txt").read_bytes() == good)
print("l'index officiel n'est pas touché:", not (sd / "widgets/quotes/_pack.json").exists(), "| index communautaire:", (sd / "widgets/quotes/_pack_community.json").exists())

print("== Wi-Fi (Pi)")
# les fonctions utilisent http://{ip}/... : on passe « 127.0.0.1:8762 »
print("cible:", T.quotes_wifi_target(ip))
print("états:", {t["name"]: t["state"] for t in T.community_wifi_states(ip, man)})
bk = Path(tempfile.mkdtemp(prefix="bk_"))
r = T.install_community_themes_wifi(ip, man, [t["file"] for t in man["themes"]], backup_dir=bk)
print("résultat:", r["state"], "| installés:", r["installed"], "| échecs:", r["failed"])
print("sur le DMD:", {l: sorted(v) for l, v in DMD.store.items()})
print("états après:", {t["name"]: t["state"] for t in T.community_wifi_states(ip, man)})
print("== limite de 24 thèmes"); DMD.store["fr"] = {f"t{i}": b"x\n" for i in range(24)}
r = T.install_community_themes_wifi(ip, man, ["fr/celebres-films.txt"]); print(r["state"], r["failed"])
DMD.store["fr"] = {"celebres-films": b"ancien different\n"}
r = T.install_community_themes_wifi(ip, man, ["fr/celebres-films.txt"], backup_dir=bk); print("remplacement:", r["state"], "| sauvegarde de l'ancien:", (bk / "fr/celebres-films.txt").read_bytes())
print("== ESP32 : mémoire critique puis succès"); DMD.platform = "esp32"; DMD.version = "3.97"; DMD.store["en"] = {}; DMD.heap_fail = 1
t0 = time.time(); r = T.install_community_themes_wifi(ip, man, ["en/quiz-retro-games.txt"]); print(r["state"], r["installed"], f"| {time.time() - t0:.1f} s (relance après 2 s)")
print("== ESP32 : écriture tronquée détectée par la relecture"); DMD.corrupt = True; DMD.store["en"] = {}
r = T.install_community_themes_wifi(ip, man, ["en/quiz-retro-games.txt"]); print(r["state"], r["failed"]); DMD.corrupt = False
print("== firmware trop ancien"); DMD.version = "2.50"; r = T.install_community_themes_wifi(ip, man, ["en/quiz-retro-games.txt"]); print(r["state"], r["detail"])
DMD.platform = "rpi"; DMD.version = "3.40"; r = T.install_community_themes_wifi(ip, man, ["en/quiz-retro-games.txt"]); print("Pi 3.40:", r["state"], r["detail"])

# ---- quiz : une question de plus de 3 lignes d'ecran est RETIREE (le reste du theme est installe)
_longq = "Dans quel jeu les joueurs construisent-ils des structures avec des blocs cubiques et explorent-ils un monde genere aleatoirement ?"
_long = (_longq + " | MINECRAFT / TETRIS / ZELDA | 1\n").encode()
_ok = "Quel MMORPG se deroule dans l'univers de Warcraft ? | WOW / LOL / DOTA | 1\n".encode()
assert T.quiz_question_lines("Dans quel jeu construit-on avec des blocs cubiques dans un monde aleatoire ?") <= 3
assert T.quiz_question_lines(_longq) > 3
mix = b"# theme\n" + _ok + _long + _ok.replace(b"Warcraft", b"Diablo")
out, dropped = T.sanitize_community_theme(mix, "quiz")
assert dropped == [_longq], dropped
assert out.count(b"\n") == mix.count(b"\n") - 1 and b"cubiques" not in out and b"# theme" in out and b"Diablo" in out
assert T.validate_community_theme(out, "quiz") is None
assert T.sanitize_community_theme(_long, "joke") == (_long, [])      # seul le quiz est concerne
assert T.validate_community_theme(T.sanitize_community_theme(_long, "quiz")[0], "quiz") is not None   # plus rien d'utilisable -> theme refuse
print("OK : question de quiz > 3 lignes retiree, theme conserve")

# ---- auteur : ligne « # auteur: X » ajoutee en tete (une seule fois), sans casser la validation
_h = T.with_author_header(_ok, "Jamyz | test\nx")
assert _h.startswith(b"# auteur: Jamyz test x\n") and _h.endswith(_ok), _h
assert T.with_author_header(_h, "Autre") == _h and T.with_author_header(_ok, "") == _ok
assert T.validate_community_theme(_h, "quiz") is None
print("OK : en-tete auteur")

# ---- pause du DMD pendant l'envoi Wi-Fi, reprise a la fin (meme sur echec)
_calls = []
DMD.platform, DMD.version = "esp32", "4.01"      # ESP32 recent (la fin du script precedent avait mis le faux DMD en « Pi 3.40, trop ancien »)
_orig_pause, _orig_resume = T.dmd_transfer_pause, T.dmd_transfer_resume
T.dmd_transfer_pause = lambda ip_, msg="": (_calls.append("pause"), True)[1]
T.dmd_transfer_resume = lambda ip_: (_calls.append("resume"), True)[1]
_orig_core = T._install_community_themes_wifi_core
T._install_community_themes_wifi_core = lambda *a, **k: (_calls.append("core"), (_ for _ in ()).throw(RuntimeError("boom")))[1]
try:
    T.install_community_themes_wifi(ip, {"themes": []}, [])
except RuntimeError:
    pass
assert _calls == ["pause", "core", "resume"], _calls     # reprise garantie meme si l'envoi plante
_calls.clear(); DMD.platform, DMD.version = "rpi", "3.76"
try:
    T.install_community_themes_wifi(ip, {"themes": []}, [])
except RuntimeError:
    pass
assert _calls == ["core"], _calls                        # Raspberry Pi : ni pause ni reprise
T.dmd_transfer_pause, T.dmd_transfer_resume, T._install_community_themes_wifi_core = _orig_pause, _orig_resume, _orig_core
print("OK : pause avant, reprise apres (meme sur erreur)")

# ---- QCM : reponse qui serait coupee (> 2 lignes) -> la ligne est retiree ; meme verdict que le bot Discord (ttfit.py) sur de vrais fichiers
assert T.quiz_truncated_answers(["COLLECTER DES PIECES", "FINIR UNE COURSE", "ETRE LE DERNIER EN VIE"]) == ["ETRE LE DERNIER EN VIE"]
assert T.quiz_truncated_answers(["Crash Bandicoot", "Super Mario Bros.", "Sonic the Hedgehog"]) == []      # 2 lignes chacune : tient
assert T.quiz_truncated_answers(["Game Boy", "Nintendo 64", "NES"]) == []
_okq = "Quel MMORPG se deroule dans l'univers de Warcraft ? | WOW / LOL / DOTA | 1\n"
_badq = "Dans Fortnite, quel est l'objectif principal du mode Battle Royale ? | COLLECTER DES PIECES / FINIR UNE COURSE / ETRE LE DERNIER EN VIE | 3\n"
out2, dropped2 = T.sanitize_community_theme((_okq + _badq + _okq).encode(), "quiz")
assert len(dropped2) == 1 and b"Fortnite" not in out2 and out2.count(b"Warcraft") == 2, dropped2
import importlib.util, glob
_sp = importlib.util.spec_from_file_location("ttfit_bot", r"F:\RETROBOXLED_discord\ttfit.py")
if os.path.exists(_sp.origin):
    _bot = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_bot)
    _n = _diff = 0
    for f in glob.glob(r"F:\RETROBOXLED_quiz\fr\quiz-jeux-video.txt*"):
        for l in open(f, encoding="utf-8").read().splitlines():
            parts = [x.strip() for x in l.split(" | ")]
            if len(parts) == 3 and not l.startswith("#"):
                ch = [c.strip() for c in parts[1].split(" / ")]
                _n += 1
                if T.quiz_truncated_answers(ch) != _bot.truncated_answers(ch) or (T.quiz_question_lines(parts[0]) != _bot.qcm_lines(parts[0])):
                    _diff += 1
    assert _n > 100 and _diff == 0, (_n, _diff)
    print(f"OK : reponses coupees ; toolkit == bot sur {_n} lignes reelles")
else:
    print("OK : reponses coupees (bot absent : comparaison sautee)")
