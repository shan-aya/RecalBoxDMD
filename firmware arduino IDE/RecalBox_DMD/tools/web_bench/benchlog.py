import re, glob, os, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
d = r"F:\RETROBOXLED.worktrees\dev-deco-widgets\firmware arduino IDE\RecalBox_DMD\tools\serial_logs"
f = sorted(glob.glob(d + "\\dmd_capture_2026-10-14_2*.txt"))[-1] if len(sys.argv) < 2 else sys.argv[1]
lines = open(f, encoding="utf-8", errors="replace").read().split("\n")
print(os.path.basename(f), len(lines))
def sec(l):
    m = re.match(r"(\d\d):(\d\d):(\d\d)\.(\d+)", l)
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3)) + int(m.group(4)) / 1000 if m else None
prev = None; gaps = []
for l in lines:
    s = sec(l)
    if s is None: continue
    if prev is not None and s - prev > 2.5: gaps.append((l[:12], round(s - prev, 1), l[13:90]))
    prev = s
print("trous > 2,5 s entre lignes consecutives :", len(gaps))
for g in gaps[:20]: print("  ", g)
ev = [l[:120] for l in lines if re.search(r"\[WEB\]|\[DECO\]|\[DIAG\] currentMode|\[CMD\]|UDPGAP|RBSW", l)]
print("--- evenements (60 premiers apres le debut du banc) ---")
for l in ev[:60]: print(l)
