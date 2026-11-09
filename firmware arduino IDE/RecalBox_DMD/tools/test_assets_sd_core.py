"""Mode 1 : copie des fonds d'image des widgets + du paquet de pages web du firmware >= 4.04 sur la SD (install_widget_assets) contre un faux GitHub (file://).
Usage : python test_assets_sd_core.py"""
import hashlib, json, os, sys, tempfile
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import RecalBoxDMD_tool as T

fails = 0
def check(name, cond, extra=""):
    global fails
    print(("OK   " if cond else "FAIL ") + name + (" " + str(extra) if (extra and not cond) else ""))
    if not cond: fails += 1

tmp = Path(tempfile.mkdtemp(prefix="assets_sd_"))
gh = tmp / "gh"; (gh / "bg").mkdir(parents=True)
BG = {"quiz.raw565": b"\x01" * 8192, "blagues.col": b"FFD000 FFFFFF 000000\n"}
PACK = bytes(range(256)) * 40
HASH = hashlib.sha256(PACK).hexdigest()[:8]
(gh / "web" / HASH).mkdir(parents=True)
for n, d in BG.items(): (gh / "bg" / n).write_bytes(d)
(gh / "web" / HASH / "pack.bin").write_bytes(PACK)
BASE = gh.as_uri()
MAN = {"version": "4.05"}
for n, d in BG.items(): MAN["wbg_%s_size" % n] = len(d); MAN["wbg_%s_sha256" % n] = hashlib.sha256(d).hexdigest()
MAN.update({"webpack_hash": HASH, "webpack_size": len(PACK), "webpack_sha256": hashlib.sha256(PACK).hexdigest()})

# --- plan
plan = T.widget_assets_plan(MAN)
check("plan : 2 fonds + 1 paquet", len(plan) == 3 and sorted(p["kind"] for p in plan) == ["bg", "bg", "pack"], plan)
check("plan : chemins relatifs a la racine de la SD", {p["rel"] for p in plan} == {"widgets/quotes/bg/quiz.raw565", "widgets/quotes/bg/blagues.col", "web/pack_%s.bin" % HASH})
bad = dict(MAN); bad["wbg_../evil_size"] = 5; bad["wbg_../evil_sha256"] = "0" * 64; bad["wbg_x.col_size"] = 3; bad["wbg_x.col_sha256"] = "zz"
check("plan : nom avec separateur et sha invalide ignores", len(T.widget_assets_plan(bad)) == 3)
check("plan : manifeste absent / ancien (sans cles) -> vide", T.widget_assets_plan(None) == [] and T.widget_assets_plan({"version": "4.03"}) == [])

# --- installation
sd = tmp / "sd_card"
done, skipped, failed = T.install_widget_assets(sd, manifest=MAN, base=BASE)
check("installation : 3 fichiers ecrits", len(done) == 3 and not skipped and not failed, (done, skipped, failed))
check("contenu identique (fond)", (sd / "widgets/quotes/bg/quiz.raw565").read_bytes() == BG["quiz.raw565"])
check("contenu identique (paquet)", (sd / "web" / ("pack_%s.bin" % HASH)).read_bytes() == PACK)
check("aucun .part laisse", not list(sd.rglob("*.part")))

# --- relance : rien a refaire ; un fond personnalise n'est jamais ecrase
(sd / "widgets/quotes/bg/quiz.raw565").write_bytes(b"perso")
done, skipped, failed = T.install_widget_assets(sd, manifest=MAN, base=BASE)
check("relance : tout ignore", not done and len(skipped) == 3 and not failed, (done, skipped, failed))
check("fond personnalise conserve", (sd / "widgets/quotes/bg/quiz.raw565").read_bytes() == b"perso")

# --- paquet tronque sur la SD -> reecrit ; ancien paquet supprime
(sd / "web" / ("pack_%s.bin" % HASH)).write_bytes(b"tronque")
(sd / "web" / "pack_deadbeef.bin").write_bytes(b"ancien")
done, skipped, failed = T.install_widget_assets(sd, manifest=MAN, base=BASE)
check("paquet tronque reecrit", done == ["web/pack_%s.bin" % HASH] and not failed, (done, skipped, failed))
check("ancien paquet supprime", not (sd / "web" / "pack_deadbeef.bin").exists() and (sd / "web" / ("pack_%s.bin" % HASH)).read_bytes() == PACK)

# --- sha256 faux, fichier absent, hors ligne
sd2 = tmp / "sd2"
bad_man = dict(MAN); bad_man["wbg_quiz.raw565_sha256"] = "0" * 64
done, skipped, failed = T.install_widget_assets(sd2, manifest=bad_man, base=BASE)
check("sha256 faux : refuse, rien d'ecrit", failed == ["widgets/quotes/bg/quiz.raw565"] and not (sd2 / "widgets/quotes/bg/quiz.raw565").exists() and len(done) == 2, (done, failed))
(gh / "bg" / "blagues.col").unlink()
sd3 = tmp / "sd3"
done, skipped, failed = T.install_widget_assets(sd3, manifest=MAN, base=BASE)
check("fichier absent du depot : echec isole, les autres copies", failed == ["widgets/quotes/bg/blagues.col"] and len(done) == 2, (done, failed))
check("hors ligne (manifeste None, URL morte) : aucune exception", T.install_widget_assets(tmp / "sd4", manifest={}, base="file:///inexistant") == ([], [], []))

# --- sprites des objets flottants (firmware >= 4.18) : widget_assets/liq/<nom>.spr -> widgets/liquid/<nom>.spr
(gh / "liq").mkdir(exist_ok=True)
SPR = {"duck.spr": b"LS\x03" + bytes(300), "shark.spr": b"LS\x03" + bytes(range(256)) * 3}
for n, d in SPR.items(): (gh / "liq" / n).write_bytes(d)
MAN5 = {"version": "4.18"}
for n, d in SPR.items(): MAN5["wspr_%s_size" % n] = len(d); MAN5["wspr_%s_sha256" % n] = hashlib.sha256(d).hexdigest()
plan5 = T.widget_assets_plan(MAN5)
check("sprites : plan = 2 sprites de type liq", len(plan5) == 2 and all(p["kind"] == "liq" for p in plan5) and {p["rel"] for p in plan5} == {"widgets/liquid/duck.spr", "widgets/liquid/shark.spr"}, plan5)
bad5 = dict(MAN5); bad5["wspr_../evil.spr_size"] = 5; bad5["wspr_../evil.spr_sha256"] = "0" * 64; bad5["wspr_x.exe_size"] = 30; bad5["wspr_x.exe_sha256"] = "0" * 64; bad5["wspr_big.spr_size"] = 999999; bad5["wspr_big.spr_sha256"] = "0" * 64
check("sprites : nom avec separateur, extension autre, taille hors limites ignores", len(T.widget_assets_plan(bad5)) == 2)
sd5 = tmp / "sd5"
done, skipped, failed = T.install_widget_assets(sd5, manifest=MAN5, base=BASE)
check("sprites : 2 ecrits dans widgets/liquid", sorted(done) == ["widgets/liquid/duck.spr", "widgets/liquid/shark.spr"] and not skipped and not failed, (done, skipped, failed))
check("sprites : contenu identique", all((sd5 / "widgets/liquid" / n).read_bytes() == d for n, d in SPR.items()))
done, skipped, failed = T.install_widget_assets(sd5, manifest=MAN5, base=BASE)
check("sprites : relance, tout ignore (meme taille)", not done and len(skipped) == 2 and not failed, (done, skipped, failed))
(sd5 / "widgets/liquid/duck.spr").write_bytes(b"tronque")
done, skipped, failed = T.install_widget_assets(sd5, manifest=MAN5, base=BASE)
check("sprites : sprite tronque reecrit", done == ["widgets/liquid/duck.spr"] and (sd5 / "widgets/liquid/duck.spr").read_bytes() == SPR["duck.spr"], (done, skipped, failed))
bad_s = dict(MAN5); bad_s["wspr_shark.spr_sha256"] = "0" * 64
done, skipped, failed = T.install_widget_assets(tmp / "sd6", manifest=bad_s, base=BASE)
check("sprites : sha256 faux refuse, l'autre copie", failed == ["widgets/liquid/shark.spr"] and done == ["widgets/liquid/duck.spr"], (done, failed))

# --- textes
for lang in ("fr", "en", "es"):
    T.CURRENT_LANG = lang
    try:
        ok = all(isinstance(T.tr(k), str) for k in ("mode1_assets_phase", "mode1_assets_offline")) and "1" in T.tr("mode1_assets_res")(1, 2, 0) and "3" in T.tr("mode1_assets_res")(1, 2, 3)
    except Exception as e:
        ok = False
    check("textes %s" % lang, ok)

print("ECHECS :", fails)
sys.exit(1 if fails else 0)
