#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Atelier themes : construit un paquet candidat (rb10 OU rb11), le controle, montre la difference, puis (sur ordre) commit + PR.

Outil du MAINTENEUR, local. Trois niveaux, chacun doit etre demande explicitement :
  (defaut)    SIMULATION : construit dans un dossier TEMPORAIRE, controle, ecrit les planches de difference. Le depot n'est pas modifie.
  --apply     copie le candidat dans le depot (branche courante, jamais main/alpha ; --branch NOM la cree depuis origin/main) et commite.
  --push      + git push et `gh pr create` vers main (demande confirmation ; --yes dans un script). Sans --push RIEN ne quitte la machine.

Profils :
  rb11  _themes_rb11 : theme recalbox-next lu en SSH sur une Recalbox 11 (RB_SSH_PASSWORD ou saisie masquee, jamais ecrit)
          python publish_pr.py --profile rb11 --host 192.168.0.35
  rb10  _themes      : themes lus sur une Recalbox via son partage (comme refresh_package_from_recalbox.ps1)
          python publish_pr.py --profile rb10 --rb \\\\RECALBOX\\share\\themes [--only a,b] [--exclude c]

Controles (tous bloquants avant --apply) : moteur epingle = toolkit (engine_sync), filigrane DGC sur tous les logos (verify_package.unmarked_files),
build sans erreur. Planches : <out>/<theme>.png + resume.txt (voir diff_sheet.py). Ne touche ni aux .spec, ni aux numeros de build.
"""
import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(HERE))
import engine_sync   # noqa: E402
import diff_sheet    # noqa: E402

DEFAULTS = REPO / "carte SD" / "systems" / "_defaults"
PROFILE_DIR = {"rb10": DEFAULTS / "_themes", "rb11": DEFAULTS / "_themes_rb11"}
STATE_FILE = HERE / "system_theme_state.json"


def git(*a, check=True, capture=True):
    r = subprocess.run(["git", "-C", str(REPO), *a], capture_output=capture, text=True, encoding="utf-8", errors="replace")
    if check and r.returncode:
        sys.exit(f"git {' '.join(a)} : {r.stderr.strip() or r.stdout.strip()}")
    return r.stdout.strip() if capture else ""


def mirror(src: Path, dst: Path):
    """Rend dst identique a src (octets) ; retourne (copies, supprimes)."""
    n_copy = n_del = 0
    s_files = {p.relative_to(src).as_posix(): p for p in src.rglob("*") if p.is_file()}
    d_files = {p.relative_to(dst).as_posix(): p for p in dst.rglob("*") if p.is_file()} if dst.exists() else {}
    for rel, p in s_files.items():
        t = dst / rel
        if rel not in d_files or d_files[rel].read_bytes() != p.read_bytes():
            t.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(p, t)
            n_copy += 1
    for rel, p in d_files.items():
        if rel not in s_files:
            p.unlink()
            n_del += 1
    for d in sorted((x for x in dst.rglob("*") if x.is_dir()), key=lambda x: len(x.parts), reverse=True):
        if not any(d.iterdir()):
            d.rmdir()
    return n_copy, n_del


def build_candidate(a, cand: Path) -> int:
    """Construit le paquet candidat dans `cand` (copie du dossier du depot). Retourne 0 si OK."""
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    if a.profile == "rb11":
        cmd = [sys.executable, str(HERE / "check_recalbox_system_theme.py"), "--host", a.host, "--build", str(cand), "--known", str(DEFAULTS)]
        cmd += ["--expect-major", "11"]       # garde-fou : le paquet rb11 ne se reconstruit que depuis une Recalbox 11.x
        if a.force:
            cmd.append("--force")
        if a.allow_major_mismatch:
            cmd.append("--allow-major-mismatch")
    else:
        cmd = [sys.executable, "-W", "ignore", str(HERE / "build_theme_package.py"), str(cand), "--known", str(DEFAULTS), "--rb", a.rb, "--prefer-rb", "--incremental"]
        if a.only:
            cmd += ["--only", a.only]
        if a.exclude:
            cmd += ["--exclude", a.exclude]
    print("Construction :", " ".join(cmd))
    return subprocess.run(cmd, env=env).returncode


def commit_message(a, out_dir: Path) -> str:
    resume = (out_dir / "resume.txt").read_text(encoding="utf-8").strip()
    head = f"Paquet de themes {a.profile} : mise a jour depuis une Recalbox ({date.today().isoformat()})"
    return f"{head}\n\n{resume}\n\nMoteur epingle : {engine_sync.load_pin()['source']}\n\nCo-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--profile", choices=sorted(PROFILE_DIR), required=True)
    ap.add_argument("--host", help="rb11 : Recalbox lue en SSH")
    ap.add_argument("--rb", help="rb10 : partage des themes de la Recalbox")
    ap.add_argument("--only", default="")
    ap.add_argument("--exclude", default="")
    ap.add_argument("--force", action="store_true", help="rb11 : reconstruire meme si l'empreinte est deja traitee")
    ap.add_argument("--allow-major-mismatch", action="store_true", help="rb11 : passer outre le refus si la Recalbox lue n'est pas en 11.x")
    ap.add_argument("--out", help="dossier des planches (defaut : dossier temporaire affiche)")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--branch", help="avec --apply : cree cette branche depuis origin/main (obligatoire si on est sur main/alpha)")
    ap.add_argument("--push", action="store_true", help="avec --apply : push + PR (confirmation demandee)")
    ap.add_argument("--yes", action="store_true", help="ne pas demander la confirmation du push")
    a = ap.parse_args(argv)
    sys.stdout.reconfigure(errors="replace")
    if a.profile == "rb11" and not a.host:
        ap.error("rb11 demande --host")
    if a.profile == "rb10" and not a.rb:
        ap.error("rb10 demande --rb")
    if a.push and not a.apply:
        ap.error("--push demande --apply")

    # 1. moteur
    errs = engine_sync.check()
    if errs:
        print("\n".join("MOTEUR : " + e for e in errs))
        return 1
    print(f"Moteur OK (pin {engine_sync.load_pin()['source']}).")
    target = PROFILE_DIR[a.profile]
    if not target.is_dir():
        sys.exit(f"dossier du paquet introuvable : {target}")
    rel = target.relative_to(REPO).as_posix()
    dirty = git("status", "--porcelain", "--", rel)
    if dirty:
        sys.exit(f"{rel} a des modifications non commitees : les traiter d'abord.\n{dirty[:400]}")

    # 2. candidat (temporaire)
    state_before = STATE_FILE.read_bytes() if STATE_FILE.exists() else None
    work = Path(tempfile.mkdtemp(prefix="atelier_themes_"))
    cand = work / target.name
    shutil.copytree(target, cand)
    try:
        rc = build_candidate(a, cand)
    finally:
        state_after = STATE_FILE.read_bytes() if STATE_FILE.exists() else None
        if not a.apply and state_before is not None and state_after != state_before:
            STATE_FILE.write_bytes(state_before)          # la simulation ne laisse aucune trace dans le depot
    if rc:
        print(f"ECHEC de la construction (code {rc}) : rien n'est modifie.")
        return 1

    # 3. controles
    import verify_package
    um = verify_package.unmarked_files(str(cand))
    if um:
        print(f"FILIGRANE DGC ABSENT sur {len(um)} logo(s) du candidat (ex. {um[0]}) : refus.")
        return 1
    print("Filigrane DGC : present sur tous les logos du candidat.")

    # 3b. systemes NOUVEAUX : presents dans le candidat, absents du paquet actuel ET des logos par defaut (_defaults)
    old_ids = {p.stem.lower() for p in target.rglob("*.raw565")}
    known_ids = {p.stem.lower() for p in DEFAULTS.glob("*.raw565")} if DEFAULTS.is_dir() else set()
    new_ids = sorted({p.stem.lower() for p in cand.rglob("*.raw565")} - old_ids)
    if new_ids:
        unknown = [s for s in new_ids if s not in known_ids]
        print(f"SYSTEMES NOUVEAUX dans le candidat : {len(new_ids)} ({', '.join(new_ids[:15])}{' ...' if len(new_ids) > 15 else ''})")
        if unknown:
            print(f"  dont {len(unknown)} sans logo par defaut dans _defaults (a verifier : logo de repli, nom cote firmware) : "
                  f"{', '.join(unknown[:15])}{' ...' if len(unknown) > 15 else ''}")

    # 4. difference
    out = Path(a.out) if a.out else work / "planches"
    changed = diff_sheet.run(str(target), str(cand), str(out))
    print(f"\nPlanches : {out}  ({changed} theme(s) concerne(s))")
    if not changed:
        print("Rien a publier.")
        return 0
    if not a.apply:
        print("SIMULATION : depot inchange. Relire les planches, puis relancer avec --apply (+ --branch NOM).")
        return 0

    # 5. application locale
    cur = git("rev-parse", "--abbrev-ref", "HEAD")
    if cur in ("main", "alpha", "HEAD"):
        if not a.branch:
            sys.exit(f"branche courante '{cur}' : donner --branch NOM (cree depuis origin/main) ; jamais de commit direct sur main/alpha.")
        git("switch", "-c", a.branch, "origin/main")
        cur = a.branch
    elif a.branch and a.branch != cur:
        sys.exit(f"--branch {a.branch} demande mais la branche courante est {cur}.")
    n_copy, n_del = mirror(cand, target)
    print(f"Depot mis a jour : {n_copy} fichier(s) copie(s), {n_del} supprime(s) ({rel}).")
    git("add", "-A", "--", rel)
    if STATE_FILE.exists() and a.profile == "rb11":
        git("add", "--", STATE_FILE.relative_to(REPO).as_posix())
    msg = commit_message(a, out)
    git("commit", "-m", msg)
    print(f"Commit local sur {cur} : {git('rev-parse', '--short', 'HEAD')}")
    if not a.push:
        print("Rien n'est parti. Pour la PR : relancer avec --apply --push apres relecture.")
        return 0

    # 6. push + PR (confirmation)
    if not a.yes:
        if input(f"Pousser '{cur}' sur origin et ouvrir la PR vers main ? Taper oui : ").strip().lower() != "oui":
            print("Annule (le commit local reste).")
            return 0
    git("push", "-u", "origin", cur)
    title = msg.splitlines()[0]
    body = msg.split("Co-Authored-By")[0].strip() + "\n\n\U0001F916 Generated with [Claude Code](https://claude.com/claude-code)"
    r = subprocess.run(["gh", "pr", "create", "--base", "main", "--head", cur, "--title", title, "--body", body], cwd=str(REPO))
    return r.returncode


if __name__ == "__main__":
    sys.exit(main())
