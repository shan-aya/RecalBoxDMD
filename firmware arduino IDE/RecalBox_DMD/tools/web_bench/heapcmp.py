import re, glob, os, io, sys, statistics
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
d = r"F:\RETROBOXLED.worktrees\dev-deco-widgets\firmware arduino IDE\RecalBox_DMD\tools\serial_logs"
files = sorted(glob.glob(d + "\\dmd_capture_2026-10-14_18*.txt") + glob.glob(d + "\\dmd_capture_2026-10-14_19*.txt") + glob.glob(d + "\\dmd_capture_2026-10-14_20*.txt"))
for f in files:
    try: txt = open(f, encoding="utf-8", errors="replace").read()
    except Exception as e: print(os.path.basename(f), "illisible"); continue
    fr = [int(x) for x in re.findall(r"LOOPDIAG\].*? free=(\d+)", txt)]
    ma = [int(x) for x in re.findall(r"LOOPDIAG\].*?maxalloc=(\d+)", txt)]
    mf = [int(x) for x in re.findall(r"LOOPDIAG\].*?minFreeHeap=(\d+)", txt)]
    fw = re.findall(r"firmware=(\d+)", txt)
    lines = txt.count("\n")
    if fr:
        print(f"{os.path.basename(f)[16:-4]} fw={fw[:1]} lignes={lines} free med={int(statistics.median(fr))} min={min(fr)} | maxalloc med={int(statistics.median(ma))} | minFreeHeap={min(mf)}")
    else:
        print(f"{os.path.basename(f)[16:-4]} fw={fw[:1]} lignes={lines} (aucun LOOPDIAG)")

