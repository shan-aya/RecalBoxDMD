"""Hook PostToolUse (Edit|Write) : verifie la syntaxe du fichier .py qui vient d'etre modifie.

Compile en memoire (aucun .pyc ecrit). Exit 2 = l'erreur est renvoyee a Claude pour correction
immediate, au lieu d'etre decouverte au lancement du GUI ou du script sur la Recalbox.
"""
import json
import sys
import tokenize
import warnings


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0
    path = (data.get("tool_input") or {}).get("file_path") or ""
    if not path.lower().endswith(".py"):
        return 0
    try:
        with tokenize.open(path) as f:  # respecte l'encodage declare et le BOM
            source = f.read()
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            compile(source, path, "exec")
    except (SyntaxError, ValueError, UnicodeDecodeError) as e:
        line = getattr(e, "lineno", None)
        where = f" ligne {line}" if line else ""
        sys.stderr.write(f"ERREUR DE SYNTAXE dans {path}{where} : {getattr(e, 'msg', e)}")
        return 2
    except OSError:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
