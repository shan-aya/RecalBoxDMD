# -*- coding: utf-8 -*-
"""Rejoue toute la campagne hors ligne (P1 matrice de decision, P2 robustesse, P3 fonctions) + les tests unitaires. Usage : python dev/matrix/run_all.py (Python du build). Code 0 = tout vert."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent.parent
rc = 0
for label, args in (("tests unitaires", ["dev/test_compat.py"]), ("P1 matrice de decision", ["dev/matrix/run_matrix.py"]), ("P2 robustesse", ["dev/matrix/run_p2.py"]), ("P3 fonctions", ["dev/matrix/run_p3.py"]), ("P5 scripts Recalbox (bash)", ["dev/matrix/run_p5.py"])):
    r = subprocess.run([sys.executable, *args], cwd=TOOLS, capture_output=True, text=True, encoding="utf-8", errors="replace")
    tail = [ln for ln in (r.stdout + r.stderr).splitlines() if ln.startswith(("[", "Ran ", "OK", "FAILED"))][-2:]
    print(f"{'OK ' if r.returncode == 0 else 'KO '} {label} : " + " | ".join(tail))
    rc |= r.returncode
sys.exit(rc)