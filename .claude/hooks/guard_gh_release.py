"""Hook PreToolUse (PowerShell/Bash) : garde-fou des releases GitHub.

Regle projet : le badge « Latest » appartient au TOOLKIT (tag RecalBoxDMD_tool_v...).
Une release Pi (pi-v...) ne doit jamais le prendre : sinon les utilisateurs qui cherchent
le toolkit tombent sur le demon Pi (incident du 2026-12-19, pi-v4.19).

Blocages (exit 2, le message stderr est renvoye a Claude) :
  1. `gh release create pi-v...` sans `--latest=false`
  2. `gh release create|edit <tag>` avec `--latest` (vrai) si le tag n'est pas RecalBoxDMD_tool_v...
  3. `gh release create|edit` sans `gh release list` dans la meme commande
     (les numeros de tag libres se verifient toujours AVANT de publier).
"""
import json
import re
import sys

CALL = re.compile(r"gh(?:\.exe)?\s+release\s+(create|edit)\s+[\"']?([^\s\"']+)", re.I)
LATEST_ON = re.compile(r"--latest(?:\s*=\s*true|(?!\s*=|\s+false)\b)", re.I)
LATEST_OFF = re.compile(r"--latest(?:\s*=\s*false|\s+false)", re.I)
LIST = re.compile(r"gh(?:\.exe)?\s+release\s+list", re.I)


def block(msg: str) -> int:
    sys.stderr.write("BLOQUE (garde-fou releases) : " + msg +
                     " -- 'Latest' appartient au toolkit RecalBoxDMD_tool_v...; voir CLAUDE.md.")
    return 2


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0
    cmd = (data.get("tool_input") or {}).get("command") or ""
    calls = CALL.findall(cmd)
    if not calls:
        return 0
    if not LIST.search(cmd):
        return block("ajoute `gh release list` dans la meme commande pour verifier tags/numeros libres avant de publier.")
    for action, tag in calls:
        is_pi = tag.lower().startswith("pi-v")
        is_tool = tag.startswith("RecalBoxDMD_tool_v")
        if action.lower() == "create" and is_pi and not LATEST_OFF.search(cmd):
            return block(f"release Pi '{tag}' sans --latest=false.")
        if LATEST_ON.search(cmd) and not is_tool:
            return block(f"--latest sur '{tag}' interdit (reserve aux tags RecalBoxDMD_tool_v...).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
