"""Emule EXACTEMENT l'algorithme de lecture en flux prevu pour le firmware (fenetre glissante + aiguilles ordonnees)
et le compare a un vrai parseur JSON, sur des reponses ESPN reelles."""
import json, sys, glob, os

class S:
    def __init__(self, data): self.d = data; self.i = 0; self.win = b""
    def nb(self):
        if self.i >= len(self.d): return -1
        c = self.d[self.i]; self.i += 1; return c
    def seek_any(self, needles, want_val=True):
        """retourne (index, valeur) ou (-1, None)"""
        mx = max(len(n) for n in needles)
        while True:
            c = self.nb()
            if c < 0: return -1, None
            self.win = (self.win + bytes([c]))[-mx:]
            for k, n in enumerate(needles):
                if self.win.endswith(n):
                    if not want_val: return k, ""
                    v = bytearray()
                    while True:
                        c = self.nb()
                        if c < 0 or c == 0x22: break
                        if len(v) < 40: v.append(c)
                    self.win = b""
                    return k, v.decode("utf8", "replace")

def parse(data):
    s = S(data); out = []
    N = [b'"season":{"year":', b'"displayClock":"', b'"state":"', b'"shortDetail":"', b'"homeAway":"', b'"score":"', b'"team":{"id":"', b'"date":"']
    ev = None; last = ""
    def fin():
        if ev and ev["c"] == 2 and ev["ab"][0] and ev["ab"][1] and ev["sc"][0] is not None and ev["sc"][1] is not None and ev["st"]:
            out.append((ev["dt"], ev["clk"], ev["st"], ev["sd"], [(ev["ha"][0], ev["sc"][0], ev["ab"][0]), (ev["ha"][1], ev["sc"][1], ev["ab"][1])]))
    while True:
        k, v = s.seek_any(N)
        if k < 0: break
        if k == 7: last = v; continue
        if k == 0:
            fin(); ev = {"dt": last, "clk": "", "st": "", "sd": "", "c": 0, "ha": ["", ""], "sc": [None, None], "ab": ["", ""]}
            continue
        if ev is None: continue
        if k == 1:
            if not ev["clk"]: ev["clk"] = v
        elif k == 2:
            if not ev["st"] and v in ("pre", "in", "post"): ev["st"] = v
        elif k == 3:
            if not ev["sd"]: ev["sd"] = v
        elif k == 4:
            ev["c"] += 1
            if ev["c"] <= 2: ev["ha"][ev["c"] - 1] = v
        elif k == 5:
            c = ev["c"] - 1
            if 0 <= c < 2 and ev["sc"][c] is None: ev["sc"][c] = v
        else:
            c = ev["c"] - 1
            if 0 <= c < 2 and not ev["ab"][c]:
                k2, a = s.seek_any([b'"abbreviation":"'])
                if k2 < 0: break
                ev["ab"][c] = a
    fin()
    return out
def truth(data):
    j = json.loads(data); r = []
    for e in j["events"]:
        c = e["competitions"][0]
        r.append((c["startDate"], e["status"]["type"]["state"],
                  [(x["homeAway"], str(x.get("score", "")), x["team"]["abbreviation"]) for x in c["competitors"]]))
    return r

for f in sorted(glob.glob(sys.argv[1] + "/*.body")):
    data = open(f, "rb").read()
    try: t = truth(data)
    except Exception as ex: print(os.path.basename(f), "truth KO", ex); continue
    p = parse(data); ok = len(p) == len(t)
    for a, b in zip(p, t):
        if a[0] != b[0] or a[2] != b[1] or [tuple(x) for x in a[4]] != b[2]: ok = False
    print("%-26s events=%2d parsed=%2d %s" % (os.path.basename(f), len(t), len(p), "OK" if ok else "MISMATCH"))
    if not ok or "-v" in sys.argv:
        for a in p[:3]: print("   P:", a)
        for b in t[:3]: print("   T:", b)
    elif p: print("   ex:", p[0][0], p[0][1], p[0][2], p[0][3], [(c[0], c[1], c[2]) for c in p[0][4]])

