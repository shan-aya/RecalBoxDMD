# -*- coding: utf-8 -*-
"""P4b : handler d'alerte REEL (GUI) avec sondes et versions Recalbox REELLES, pour chaque rattachement DMD x Recalbox active (lecture seule : rb_active force dans la sonde)."""
import sys, json
sys.path.insert(0, "dev/matrix")
import run_p2 as R
T = R.T
ESP, PI, RBS = "192.168.0.51", "192.168.0.26", ["192.168.0.35", "192.168.0.49"]
probes = {d["ip"]: d for d in T.find_dmds([ESP, PI], 1.0, False)}
rbv = {ip: T.read_recalbox_version(ip) for ip in RBS}
print("versions:", rbv)
CM = T.fetch_channel_manifests()
print("manifestes scripts:", {k: v.get("scripts") for k, v in CM.items()})
out = []
for dip, d in probes.items():
    for rb in RBS:
        p = dict(d); p["rb_active"] = rb; p["rb_ips"] = RBS
        f = R.handler_run([p], rbv, tc=d["channel"], chan_man=CM)
        info = getattr(f, "_compat_info", None)
        print(f"\n=== DMD {'Pi' if d['is_pi'] else 'ESP32'} {d['channel']} {d['version']} @ {dip} + RB {rb} ({rbv[rb]}) -> badge={f.badge}")
        print(json.dumps(info, ensure_ascii=False, default=str)[:900] if info else "(aucun avis)")
        out.append((dip, rb, f.badge))
print(out)
