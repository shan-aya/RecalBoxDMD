import re, glob, os, io, sys, collections
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
d = r"F:\RETROBOXLED.worktrees\dev-deco-widgets\firmware arduino IDE\RecalBox_DMD\tools\serial_logs"
f = sorted(glob.glob(d + "\\dmd_capture_2026-10-14_2*.txt"))[-1]
L = open(f, encoding="utf-8", errors="replace").read().split("\n")
def sec(l):
    m = re.match(r"(\d\d):(\d\d):(\d\d)\.(\d+)", l); return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3)) + int(m.group(4)) / 1000 if m else None
# fenetre du test Chrome : de la 1re page servie apres 20:23:50 a la derniere ligne [WEB]
web = [(sec(l), l) for l in L if "[WEB] sendGzipHtml: envoi" in l and sec(l) and sec(l) > 20 * 3600 + 23 * 60 + 50]
t0, t1 = web[0][0], web[-1][0]
print(f"fenetre test Chrome : {web[0][1][:12]} -> {web[-1][1][:12]} ({t1 - t0:.0f} s, {len(web)} pages)")
# mode courant : transitions
cnt = collections.Counter(); ex = {}
for l in L:
    s = sec(l)
    if s is None or s < t0 or s > t1 + 12: continue
    for key, pat in (("CACHE rechargement SD", r"\[CACHE\]"), ("sonde RBSW", r"\[RBSW\]"), ("ping UDP (UDPCHK)", r"\[UDPCHK\]"), ("coupure UDP (UDPGAP)", r"\[UDPGAP\]"), ("horloge/NTP", r"\[CLOCK\]"),
                     ("widget joue [DECO]", r"\[DECO\]"), ("meteo [WX]", r"\[WX\]"), ("commande UDP recue", r"\[UDP\] "), ("commande ignoree (web open)", r"ignored \(web open\)"),
                     ("changement de mode", r"currentMode"), ("LOOPDIAG", r"\[LOOPDIAG\]"), ("lsplaylists/lsgifdirs", r"lsplaylists|lsgifdirs"), ("[SD]", r"\[SD\]")):
        if re.search(pat, l): cnt[key] += 1; ex.setdefault(key, l[:110])
for k, v in cnt.most_common(): print(f"{v:4d}  {k:32s} ex: {ex[k]}")
gaps = []; prev = None
for l in L:
    s = sec(l)
    if s is None or s < t0 or s > t1: prev = s if s else prev; continue
    if prev and s - prev > 2.5: gaps.append((l[:12], round(s - prev, 1), l[13:80]))
    prev = s
print("trous > 2,5 s pendant le test :", len(gaps))
for g in gaps[:12]: print("  ", g)
