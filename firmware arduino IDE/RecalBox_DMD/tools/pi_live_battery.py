"""Batterie de tests REELS sur un Raspberry Pi (demon >= 3.91) : onglet Personnalisation / pi_logos.py contre le vrai demon.

    python pi_live_battery.py [--ip 192.168.0.26] [--out DOSSIER_CAPTURES] [--check]

Ce que fait la batterie (jeu de test `mame/zzpilotest`, CREE PUIS SUPPRIME ; verifie a la fin que le nombre de logos de `mame` est inchange) :
  1 image fixe : envoi, index du Pi complete, empreinte, /logos-list, 2e envoi = rien renvoye
  2 fixe -> animation (3 images) : le fixe est retire du Pi ET du miroir local
  3 animation -> fixe : l'animation est supprimee
  4 une seule image d'un paquet anime
  5 retrait : l'original du Pi est conserve puis restaure
  6 nom non enregistrable (espace insecable) : classe a part, pas une erreur
  + RENDU du demon SANS ecran ni reseau : `dmd_play --no-panel --snap` (script /tmp/play.sh copie sur le Pi), captures PNG recuperees dans --out
--check : verifie seulement l'acces (route /logos-list, SSH, dmd_play) sans rien ecrire sur le Pi.
Prerequis : cle SSH ~/.ssh/id_dmdpi (utilisateur pi), sources compilees dans ~/dmd/rpi_daemon/build (dmd_play), PIL. Le miroir local est isole (RBDMD_MIRROR_DIR).
Ne PAS lancer sur un Pi en production : il ecrit (puis supprime) un logo de jeu et modifie brievement l'index du Pi."""
import argparse, sys, os, subprocess, tempfile, time
from pathlib import Path
tmp = tempfile.mkdtemp(); os.environ["RBDMD_MIRROR_DIR"] = tmp                  # miroir LOCAL isole
sys.path.insert(0, str(Path(__file__).resolve().parent))
from PIL import Image, ImageDraw
import custom_logos as cl, pi_logos as pl
ap = argparse.ArgumentParser(description="Batterie de tests reels sur un Pi")
ap.add_argument("--ip", default=os.environ.get("PI_LOGOS_LIVE", "192.168.0.26"))
ap.add_argument("--out", default=str(Path(tempfile.gettempdir()) / "pi_battery_shots"))
ap.add_argument("--check", action="store_true", help="verifie l'acces sans rien ecrire")
ARGS = ap.parse_args()
IP = ARGS.ip; KEY = os.path.expanduser(r"~\.ssh\id_dmdpi"); OUT = Path(ARGS.out); OUT.mkdir(parents=True, exist_ok=True)
PLAY_SH = """#!/bin/bash
# rejoue « CMD=game ARG=mame/zzpilotest » sur le moteur du demon SANS ecran ni reseau et ecrit une capture PNG (zoom 4)
cd ~/dmd/rpi_daemon/build || exit 1
rm -f /tmp/zz_$1*.png
timeout 40 ./dmd_play --sd /media/dmd --no-panel --wait 2.2 --snap /tmp/zz_$1 --do "CMD=game ARG=mame/zzpilotest" 2>&1 | grep -iE "open|raw565|zzpilo|erreur|error|OK|cache" | head -6
ls /tmp/zz_$1*.png 2>/dev/null
"""
def _ssh(cmd, timeout=90):
    return subprocess.run(["ssh", "-i", KEY, "-o", "BatchMode=yes", f"pi@{IP}", cmd], capture_output=True, text=True, timeout=timeout)
def _upload_play_sh():
    f = Path(tempfile.gettempdir()) / "pi_play.sh"
    f.write_bytes(PLAY_SH.replace("\r\n", "\n").encode("utf-8"))
    subprocess.run(["scp", "-i", KEY, "-o", "BatchMode=yes", str(f), f"pi@{IP}:/tmp/play.sh"], capture_output=True, timeout=60)
if ARGS.check:
    has, st, an = pl.list_logos(IP, "mame")
    print("route /logos-list :", "OK (%d logos fixes dans mame)" % len(st) if has else "ABSENTE (demon < 3.91 ?)")
    _upload_play_sh(); r = _ssh("test -x ~/dmd/rpi_daemon/build/dmd_play && echo dmd_play OK || echo dmd_play ABSENT")
    print("SSH / dmd_play :", (r.stdout or r.stderr).strip()); sys.exit(0)
_upload_play_sh()
SYS, STEM = "mame", "zzpilotest"; KEYK = f"{SYS}/{STEM}"
res = []
def check(name, ok, detail=""):
    res.append((name, ok)); print(("  OK   " if ok else "  ECHEC"), name, ("— " + str(detail)) if detail else "")
def logo(path, color, text_x=10):
    im = Image.new("RGBA", (256, 64), (0, 0, 0, 255)); d = ImageDraw.Draw(im)
    d.rectangle([text_x, 12, 230, 52], fill=color + (255,)); d.rectangle([40, 24, 90, 40], fill=(0, 0, 0, 255)); im.save(path); return path
def on_pi():
    has, st, an = pl.list_logos(IP, SYS); return st, an
def render(tag):
    r = _ssh(f"bash /tmp/play.sh {tag}")
    pngs = [l.strip() for l in r.stdout.splitlines() if l.strip().endswith(".png")]
    got = []
    for p in pngs:
        dst = OUT / f"{tag}_{Path(p).name}"
        subprocess.run(["scp", "-i", KEY, "-o", "BatchMode=yes", f"pi@{IP}:{p}", str(dst)], capture_output=True, timeout=60); got.append(dst)
    logs = [l for l in r.stdout.splitlines() if not l.strip().endswith(".png")]
    print("   dmd_play :", " | ".join(logs)[:230] or "(aucune ligne de journal)"); return got
st0, an0 = on_pi(); base_n = len(st0)
print("ETAT DE DEPART : mame a %d logos fixes, %d animations ; %s deja present : %s" % (len(st0), len(an0), STEM, STEM in st0 or STEM in an0))
assert STEM not in st0 and STEM not in an0, "le jeu de test existe deja : arret"
mirror = pl.mirror_root(IP)
store = cl.new_store()
# ---- 1. IMAGE FIXE
print("\n[1] Image fixe")
a, _r, _i = cl.make_item(SYS, f"{STEM}.zip", logo(Path(tmp) / "a.png", (255, 200, 0)))
cl.put_item(store, a)
rep = pl.push_store(IP, store, log=lambda *_: None, mirror=mirror)
check("envoi", rep["sent"] == [KEYK] and not rep["errors"], rep["errors"] or rep["sent"])
check("index du Pi complete (cache ok)", (rep.get("refresh") or {}).get("cache") == "ok", rep.get("refresh"))
info = pl.logo_info(IP, SYS, STEM); check("empreinte identique a l'envoi", info and info.get("fnv") == pl.fnv32(cl.item_raw(a)), info)
st, an = on_pi(); check("present dans /logos-list (fixe)", STEM in st and STEM not in an)
again = pl.push_store(IP, store, log=lambda *_: None, mirror=mirror)
check("2e envoi : rien n'est renvoye (empreinte identique)", again["sent"] == [] and again["unchanged"] == [KEYK], again["unchanged"])
shots = render("1_fixe"); check("rendu du demon : une capture ecrite", len(shots) >= 1, [s.name for s in shots][:2])
# ---- 2. FIXE -> ANIMATION
print("\n[2] Animation (3 images) a la place du fixe")
frames = []
for i, col in enumerate(((255, 40, 40), (40, 255, 40), (40, 40, 255))):
    im = Image.new("RGB", (160, 40), (0, 0, 0)); ImageDraw.Draw(im).rectangle([10 + i * 30, 8, 60 + i * 30, 32], fill=col); frames.append(im)
gif = Path(tmp) / "b.gif"; frames[0].save(gif, save_all=True, append_images=frames[1:], duration=[120] * 3, loop=0)
b = cl.make_gif_item(SYS, f"{STEM}.zip", gif)[0]
store2 = cl.new_store(); cl.put_item(store2, b)
loc = cl.target_path(mirror, KEYK); loc.parent.mkdir(parents=True, exist_ok=True); loc.write_bytes(b"\x01" * 8192)      # un fixe PERIME dans le miroir local
rep = pl.push_store(IP, store2, log=lambda *_: None, mirror=mirror)
check("envoi de l'animation", rep["sent"] == [KEYK] and not rep["errors"], rep["errors"] or rep["sent"])
ai = pl.anim_info(IP, SYS, STEM); check("animation presente sur le Pi (3 images)", ai and ai.get("exists") and ai.get("frames") == 3, ai)
check("le logo FIXE a ete retire du Pi", not (pl.logo_info(IP, SYS, STEM) or {}).get("exists"))
check("le fixe du miroir local a ete retire aussi", not loc.exists() and rep.get("mirror_changed") == [KEYK], rep.get("mirror_changed"))
st, an = on_pi(); check("/logos-list : animation, plus de fixe", STEM in an and STEM not in st)
shots = render("2_anim"); check("rendu du demon : captures de l'animation", len(shots) >= 1, [s.name for s in shots][:3])
# ---- 3. ANIMATION -> FIXE
print("\n[3] Image fixe a la place de l'animation")
c, _r, _i = cl.make_item(SYS, f"{STEM}.zip", logo(Path(tmp) / "c.png", (0, 200, 255)))
store3 = cl.new_store(); cl.put_item(store3, c)
rep = pl.push_store(IP, store3, log=lambda *_: None, mirror=mirror)
check("envoi du fixe", rep["sent"] == [KEYK] and not rep["errors"], rep["errors"] or rep["sent"])
check("l'animation a ete supprimee du Pi", not (pl.anim_info(IP, SYS, STEM) or {}).get("exists"))
check("le fixe est celui envoye (empreinte)", (pl.logo_info(IP, SYS, STEM) or {}).get("fnv") == pl.fnv32(cl.item_raw(c)))
# ---- 4. UNE SEULE IMAGE D'UN PAQUET
print("\n[4] Une seule image d'un paquet anime")
pack = Path(tmp) / "p.raw565pack"; raws = [cl.rgb_to_raw565(Image.new("RGB", (cl.W, cl.H), col)) for col in ((200, 0, 0), (0, 200, 0), (0, 0, 200))]
pack.write_bytes(b"".join(raws))
f, _r, _i = cl.make_raw_frame_item(SYS, f"{STEM}.zip", pack, 1, name=STEM, stem=STEM)
store4 = cl.new_store(); cl.put_item(store4, f)
rep = pl.push_store(IP, store4, log=lambda *_: None, mirror=mirror)
check("envoi de l'image 2/3", rep["sent"] == [KEYK] and not rep["errors"], rep["errors"] or rep["sent"])
check("octets = image 2 du paquet", (pl.get_logo(IP, SYS, STEM) or b"") == raws[1])
# ---- 5. RETRAIT : l'original revient
print("\n[5] Retrait : l'original revient")
orig_raw = cl.rgb_to_raw565(Image.new("RGB", (cl.W, cl.H), (90, 0, 140)))
okp, _d = pl.put_logo(IP, SYS, STEM, orig_raw)                       # « original » present sur le Pi AVANT la personnalisation
check("original ecrit", okp)
d_, _r, _i = cl.make_item(SYS, f"{STEM}.zip", logo(Path(tmp) / "d.png", (255, 0, 160)))
store5 = cl.new_store(); cl.put_item(store5, d_)
rep = pl.push_store(IP, store5, log=lambda *_: None, mirror=mirror)
it = store5["items"][0]
check("l'original du Pi est conserve dans l'entree (orig_b64)", bool(it.get("orig_b64")) and cl.rgb_to_raw565(cl.png_b64_to_image(it["orig_b64"])) == orig_raw)
check("la personnalisation est sur le Pi", (pl.logo_info(IP, SYS, STEM) or {}).get("fnv") == pl.fnv32(cl.item_raw(d_)))
out = pl.restore_on_pi(IP, it, log=print)
check("retrait -> « restored »", out == "restored", out)
check("l'original est revenu (empreinte)", (pl.logo_info(IP, SYS, STEM) or {}).get("fnv") == pl.fnv32(orig_raw))
# ---- 6. NOMS REFUSES
print("\n[6] Noms que le Pi ne sait pas enregistrer")
store6 = cl.new_store(); n_, _r, _i = cl.make_item(SYS, "zz\u00a0nbsp.zip", Path(tmp) / "a.png", name="x", stem="zz\u00a0nbsp")
cl.put_item(store6, n_)
rep = pl.push_store(IP, store6, log=lambda *_: None, mirror=mirror)
check("classe « non enregistrable », pas une erreur", rep["skipped_name"] == ["mame/zz\u00a0nbsp"] and not rep["errors"] and not rep["sent"], rep["skipped_name"])
# ---- NETTOYAGE
print("\n[NETTOYAGE]")
for fn in (pl.delete_anim, pl.delete_logo):
    print("  ", fn.__name__, fn(IP, SYS, STEM))
pl.refresh(IP, [])
st, an = on_pi()
check("jeu de test supprime du Pi", STEM not in st and STEM not in an)
check("aucun autre logo de mame touche (meme nombre qu'au depart)", len(st) == base_n, f"{len(st)} / {base_n}")
bad = [n for n, ok in res if not ok]
print("\nBILAN : %d verifications, %d echec(s)%s" % (len(res), len(bad), (" : " + ", ".join(bad)) if bad else ""))
