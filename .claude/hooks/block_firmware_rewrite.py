"""Hook PreToolUse (Write) : interdit la reecriture complete des fichiers firmware existants.

Regle projet : jamais de copie/reecriture d'un fichier firmware entier (divergence dev/reel,
chantiers non commites d'un seul cote) -> toujours Edit cible fonction par fonction.
Creer un NOUVEAU fichier reste autorise. Exit 2 = blocage, le message stderr est renvoye a Claude.
"""
import json
import os
import sys

PROTECTED_NAMES = {"web_config.h", "clock_themes.h"}
PROTECTED_EXTS = {".ino"}


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0  # payload illisible : ne jamais bloquer par erreur
    path = (data.get("tool_input") or {}).get("file_path") or ""
    name = os.path.basename(path).lower()
    ext = os.path.splitext(name)[1]
    if (name in PROTECTED_NAMES or ext in PROTECTED_EXTS) and os.path.isfile(path):
        sys.stderr.write(
            f"BLOQUE : reecriture complete de '{os.path.basename(path)}' interdite (fichier firmware existant). "
            "Regle projet : modifications ciblees uniquement via Edit (old_string verifie dans le fichier reel), "
            "jamais de copie/reecriture integrale -- voir CLAUDE.md."
        )
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
