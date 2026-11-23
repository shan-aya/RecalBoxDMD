# -*- coding: utf-8 -*-
"""P6 : ECRITURES REELLES. Mode 9 (scripts -> Recalbox, SFTP, sauvegarde prealable + verification par hash, aucune relance) et Mode 1 (ressources -> dossier temporaire, canal stable ET alpha).
Usage : python dev/matrix/run_p6_write.py [--rb 192.168.0.35,192.168.0.49]"""
import argparse, hashlib, json, os, stat, sys, tempfile, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent.parent
sys.path.insert(0, str(TOOLS))
_iso = tempfile.mkdtemp(prefix="p6_")
os.environ["APPDATA"] = _iso; os.environ["LOCALAPPDATA"] = _iso
import RecalBoxDMD_prefs as P
P.PREFS_FILE = Path(_iso) / "prefs.json"
import RecalBoxDMD_tool as T
FAIL, N, INFO = [], [0], []
def check(l, c, d=""):
    N[0] += 1
    if not c: FAIL.append((l, d))
def sha(b): return hashlib.sha256(b).hexdigest()
def backup(host, dest):
    c = T._ssh_connect_recalbox(host); sf = c.open_sftp(); n = 0
    def walk(r, l):
        nonlocal n
        l.mkdir(parents=True, exist_ok=True)
        for a in sf.listdir_attr(r):
            if stat.S_ISDIR(a.st_mode): walk(r + "/" + a.filename, l / a.filename)
            else: sf.get(r + "/" + a.filename, str(l / a.filename)); n += 1
    walk(T.RECALBOX_SSH_USERSCRIPTS_PATH, dest); sf.close(); c.close(); return n
def remote_hashes(host):
    c = T._ssh_connect_recalbox(host); sf = c.open_sftp(); out = {}
    def walk(r, rel):
        for a in sf.listdir_attr(r):
            if stat.S_ISDIR(a.st_mode): walk(r + "/" + a.filename, rel + a.filename + "/")
            else:
                with sf.open(r + "/" + a.filename) as f: out[rel + a.filename] = sha(f.read())
    walk(T.RECALBOX_SSH_USERSCRIPTS_PATH, ""); sf.close(); c.close(); return out
def local_hashes(d):
    d = Path(d); return {p.relative_to(d).as_posix(): sha(p.read_bytes()) for p in d.rglob("*") if p.is_file()}
def mode9(host, bak_root):
    v = T.read_recalbox_version(host); prof = T.recalbox_profile_of(v); ch = T.PROFILE_SCRIPTS_CHANNEL[prof]
    pre = T.mode9_preflight(host)
    check(f"Mode 9 {host} : pas de retour en arriere propose", not pre["downgrade"], str(pre))
    bak = Path(bak_root) / host.replace(".", "_"); nb = backup(host, bak)
    INFO.append(f"Mode 9 {host} ({v}, {prof}) : sauvegarde {nb} fichiers -> {bak} ; lot installe {pre['installed']} -> propose {pre['target']} (canal {ch})")
    before = remote_hashes(host)
    T.set_scripts_channel(ch)
    stage = Path(tempfile.mkdtemp(prefix="p6stage_"))
    with __import__("contextlib").redirect_stdout(__import__("io").StringIO()):
        ok, total = T.stage_recalbox_scripts_locally(stage)
    check(f"Mode 9 {host} : mise en scene locale complete", total > 0 and ok == total, f"{ok}/{total}")
    with __import__("contextlib").redirect_stdout(__import__("io").StringIO()):
        iok, itot = T.install_staged_scripts_via_ssh(stage, host)
    check(f"Mode 9 {host} : installation SFTP complete", itot > 0 and iok == itot, f"{iok}/{itot}")
    after = remote_hashes(host); loc = local_hashes(stage)
    def key(rel):  # arborescence locale : manual/ et dmd_helpers/ identiques a la distante
        return rel
    miss = [k for k, h in loc.items() if after.get(k) != h]
    check(f"Mode 9 {host} : chaque fichier distant = fichier publie du canal {ch} (hash)", not miss, str(miss[:5]))
    stale_removed = sorted(set(before) - set(after))
    INFO.append(f"Mode 9 {host} : {iok}/{itot} fichiers ecrits ; {len(stale_removed)} fichier(s) obsolete(s) supprime(s) {stale_removed[:6]}")
    pre2 = T.mode9_preflight(host)
    INFO.append(f"Mode 9 {host} apres : lot installe {pre2['installed']} (propose {pre2['target']})")
    check(f"Mode 9 {host} : lot installe = lot propose apres installation", str(pre2["installed"]) == str(pre2["target"]), str(pre2))
    T.set_scripts_channel(None)
def mode1():
    for ch in ("stable", "alpha"):
        man = T.fetch_channel_manifests().get(ch)
        sd = Path(tempfile.mkdtemp(prefix=f"p6sd_{ch}_"))
        done, skipped, failed = T.install_widget_assets(sd, manifest=man, base=T.widget_assets_base(ch))
        check(f"Mode 1 ({ch}) : aucune ressource en echec", not failed, str(failed[:5]))
        check(f"Mode 1 ({ch}) : des ressources ecrites", len(done) > 0, f"done={len(done)}")
        pk = list((sd / "web").glob("pack_*.bin")) if (sd / "web").exists() else []
        want = (man or {}).get("webpack") or (man or {}).get("pack") or ""
        INFO.append(f"Mode 1 {ch} : {len(done)} ecrites, {len(skipped)} ignorees, {len(failed)} echecs ; pack web {[p.name for p in pk]}")
        again = T.install_widget_assets(sd, manifest=man, base=T.widget_assets_base(ch))
        check(f"Mode 1 ({ch}) : 2e passage idempotent (rien a ecrire)", not again[0] and not again[2], f"{len(again[0])} / {len(again[2])}")
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--rb", default="192.168.0.35,192.168.0.49"); a = ap.parse_args()
    bak_root = Path(tempfile.gettempdir()) / ("rb_scripts_backup_" + time.strftime("%Y%m%d_%H%M%S"))
    mode1()
    for rb in [x for x in a.rb.split(",") if x]: mode9(rb, bak_root)
    for l in INFO: print("  " + l)
    (HERE / "results_P6.json").write_text(json.dumps({"controles": N[0], "echecs": len(FAIL), "info": INFO, "detail": [{"controle": x, "ecart": y} for x, y in FAIL]}, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"[ECRITURES P6] {N[0]} controles : {len(FAIL)} ecart(s) ; sauvegardes : {bak_root}")
    for x, y in FAIL: print(f" ! {x} -> {y}")
    return 1 if FAIL else 0
if __name__ == "__main__": sys.exit(main())