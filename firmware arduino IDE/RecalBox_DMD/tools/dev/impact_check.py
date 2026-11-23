# -*- coding: utf-8 -*-
"""Controle d'IMPACT d'un commit (DEV_RULES.md) : quelles ZONES de code (common / compat / experimental / rb10 / rb11) la modification touche-t-elle ?
Le message de commit doit declarer la cible : une ligne « Scope: <zone> » ; le controle echoue si la zone declaree ne COUVRE PAS ce qui est reellement touche
(par exemple « Scope: experimental » alors que du code commun est modifie). Les zones viennent de scopes.json (tout ce qui n'y figure pas = common).

Usage : python impact_check.py [--staged | --rev A..B] [--message-file F] [--scope Z] [--quiet]
Code retour : 0 = coherent ; 1 = scope absent ou insuffisant ; 2 = erreur d'utilisation."""
import argparse
import ast
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent                      # .../tools
REG = json.loads((HERE / "scopes.json").read_text(encoding="utf-8"))


def git(*a, cwd=None):
    r = subprocess.run(["git", *a], capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=cwd or TOOLS)
    return r.stdout


def repo_prefix() -> str:
    return git("rev-parse", "--show-prefix").strip()          # ex. « firmware arduino IDE/RecalBox_DMD/tools/ »


def changed_hunks(rev_args):
    """{chemin relatif a tools/ : [(debut, fin) lignes cote NOUVEAU]} d'apres `git diff -U0`."""
    out, cur = {}, None
    pre = repo_prefix()
    for line in git("diff", "-U0", "--no-color", *rev_args, "--", ".").splitlines():
        if line.startswith("+++ b/"):
            p = line[6:].rstrip("\t").strip()     # git ajoute une tabulation apres un chemin contenant des espaces
            cur = p[len(pre):] if p.startswith(pre) else p
            out.setdefault(cur, [])
        elif line.startswith("@@") and cur is not None:
            m = re.search(r"\+(\d+)(?:,(\d+))?", line)
            s, n = int(m.group(1)), int(m.group(2) if m.group(2) is not None else 1)
            out[cur].append((s, s + max(n, 1) - 1))
    return out


def new_text(path, staged, rev_end):
    pre = repo_prefix()
    spec = (":" if staged else f"{rev_end}:") + pre + path
    return git("show", spec)


def symbols_touched(src, ranges):
    """Noms des fonctions / methodes / constantes de module touches. Pour chaque ligne modifiee on retient le plus PETIT noeud qui la contient (une methode, pas toute sa classe) ;
    les lignes de l'en-tete (commentaires de version avant le 1er code) sont de la documentation : ignorees."""
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return None
    nodes = []
    for n in ast.walk(tree):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            nodes.append((n.lineno, getattr(n, "end_lineno", n.lineno), n.name))
    for n in tree.body:
        if isinstance(n, (ast.Assign, ast.AnnAssign)):
            tg = n.targets if isinstance(n, ast.Assign) else [n.target]
            for t in tg:
                if isinstance(t, ast.Name):
                    nodes.append((n.lineno, getattr(n, "end_lineno", n.lineno), t.id))
    first_code = 1
    for i, ln in enumerate(src.splitlines(), 1):
        t = ln.strip()
        if t and not t.startswith("#"):
            first_code = i
            break
    names = set()
    lines = src.splitlines()
    for (a, b2) in ranges:
        for line in range(max(a, 1), min(b2, a + 3000, len(lines)) + 1):
            if line < first_code:
                continue                                     # en-tete / historique des versions : documentation
            if not lines[line - 1].strip() or lines[line - 1].lstrip().startswith("#"):
                continue                                     # ligne vide / commentaire : documentation
            best = None
            for (s0, e0, nm) in nodes:
                if s0 <= line <= e0 and (best is None or (e0 - s0) < (best[1] - best[0])):
                    best = (s0, e0, nm)
            names.add(best[2] if best else "(hors fonction)")
    return names


def zone_of(path, names):
    """Zones touchees par ce fichier : {zone: [symboles]}."""
    base = path.replace("\\", "/")
    f = REG.get("files", {})
    for k, z in f.items():
        if base == k or base.endswith("/" + k):
            return {z: ["(fichier)"]}
    sym = REG.get("symbols", {}).get(base.split("/")[-1], {})
    res = {}
    if names is None:
        return {REG["default_scope"]: ["(syntaxe illisible : zone par defaut)"]}
    for nm in sorted(names):
        z = next((zz for zz, lst in sym.items() if nm in lst), REG["default_scope"])
        res.setdefault(z, []).append(nm)
    return res


def declared_scope(msg):
    m = re.search(r"^\s*Scope:\s*([a-z0-9]+)\s*$", msg or "", re.M | re.I)
    return m.group(1).lower() if m else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--staged", action="store_true")
    ap.add_argument("--rev", default="")
    ap.add_argument("--message-file", default="")
    ap.add_argument("--scope", default="")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    staged = a.staged or not a.rev
    rev_args = ["--cached"] if staged else [a.rev]
    rev_end = "" if staged else a.rev.split("..")[-1]
    hunks = changed_hunks(rev_args)
    touched = {}
    for path, ranges in hunks.items():
        if not path.endswith(".py"):
            z = zone_of(path, set())
            if not z:                                     # fichier non .py non liste : documentation (.md / .txt) neutre, sinon zone par defaut
                z = {"docs": ["(fichier)"]} if path.lower().endswith((".md", ".txt")) else {REG["default_scope"]: ["(fichier)"]}
            for k, v in z.items():
                touched.setdefault(k, []).extend(f"{path}:{x}" for x in v)
            continue
        src = new_text(path, staged, rev_end)
        names = symbols_touched(src, ranges) if src else set()
        for k, v in zone_of(path, names).items():
            touched.setdefault(k, []).extend(f"{path}:{x}" for x in v)
    msg = Path(a.message_file).read_text(encoding="utf-8", errors="replace") if a.message_file else ""
    decl = (a.scope or declared_scope(msg)).lower()
    if not touched:
        if not a.quiet:
            print("[IMPACT] rien a controler (aucun fichier du toolkit modifie)")
        return 0
    print("[IMPACT] zones touchees :")
    for z in sorted(touched):
        print(f"   - {z:12s}: " + ", ".join(sorted(set(touched[z]))[:8]) + (" ..." if len(set(touched[z])) > 8 else ""))
    need = [z for z in touched if z != "docs"]          # la documentation seule ne demande aucune cible
    if not need:
        print("[IMPACT] OK : documentation seule (aucune zone de code touchee)")
        return 0
    cov = REG["covers"].get(decl, [])
    missing = [z for z in need if z not in cov]
    tm = REG.get("test_matrix", {})
    print("[IMPACT] a verifier : " + " | ".join(sorted({tm.get(z, "") for z in need if tm.get(z)})))
    if not decl:
        order = ["common", "compat", "experimental", "rb10", "rb11"]
        sugg = "common" if "common" in need else (need[0] if len(need) == 1 else "common")
        print(f"[IMPACT] ECHEC : declarez la cible dans le message de commit (ligne « Scope: {sugg} »).")
        return 1
    if missing:
        print(f"[IMPACT] ECHEC : « Scope: {decl} » ne couvre pas {missing} (code touche hors de la cible declaree). Declarez « Scope: common » (touche TOUS les profils) ou scindez le commit.")
        return 1
    print(f"[IMPACT] OK : « Scope: {decl} » couvre les zones touchees.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
