# -*- coding: utf-8 -*-
"""Canal alpha / stable : une annonce de mise a jour (toolkit, charge utile Pi) ne vient JAMAIS de l'autre canal, quel que soit le numero de version.
Sans reseau : urllib.request.urlopen est remplace par une liste de releases fictive."""
import io
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import RecalBoxDMD_pi as pi  # noqa: E402
import RecalBoxDMD_tool as tool  # noqa: E402

OK = True


def check(label, cond):
    global OK
    print(("ok     " if cond else "ECHEC  ") + label)
    OK = OK and cond


def asset(n):
    return {"name": n, "browser_download_url": "https://x/" + n}


def rel(tag, pre):
    return {"tag_name": tag, "draft": False, "prerelease": pre, "html_url": "https://x/" + tag,
            "assets": [asset("RecalBoxDMD_pi_payload.zip"), asset("RecalBoxDMD_pi_payload.zip.sha256")]}


# stable PLUS RECENT et au numero PLUS ELEVE que l'alpha, dans les deux familles
RELS = [rel("RecalBoxDMD_tool_v174102", False), rel("pi-v3.96", False), rel("pi-v3.95", True), rel("RecalBoxDMD_tool_v173102", True),
        rel("pi-v3.84", False), rel("RecalBoxDMD_tool_v164100", True), rel("RecalBoxDMD_tool_v15994", False)]
MAN = {"version": "4.31", "pi": "3.95", "scripts": "11"}


class _Resp(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def fake_urlopen(req, timeout=None):
    url = req.full_url if hasattr(req, "full_url") else str(req)
    if "manifest.json" in url:
        return _Resp(json.dumps(MAN).encode())
    if url.endswith("/releases/latest"):
        return _Resp(json.dumps([r for r in RELS if not r["prerelease"]][0]).encode())
    return _Resp(json.dumps(RELS).encode())


urllib.request.urlopen = fake_urlopen

# --- charge utile Pi installee par le toolkit
check("Pi alpha : pre-release la plus haute (pi-v3.95), pas le stable 3.96", pi.latest_payload_release(channel="alpha")[0] == "pi-v3.95")
check("Pi stable : release normale la plus haute (pi-v3.96), pas la pre-release", pi.latest_payload_release(channel="stable")[0] == "pi-v3.96")
check("Pi : sans canal explicite, canal du build", pi.latest_payload_release()[0] == ("pi-v3.95" if tool.ACTIVE_CHANNEL == "alpha" else "pi-v3.96"))
RELS_SAVE = list(RELS)
RELS[:] = [r for r in RELS_SAVE if not r["prerelease"]]
check("Pi alpha sans aucune pre-release : None", pi.latest_payload_release(channel="alpha") is None)
RELS[:] = RELS_SAVE

# --- annonce du toolkit
for chan, want in (("alpha", "173102"), ("stable", "174102")):
    tool.ACTIVE_CHANNEL = chan
    res = tool.check_for_updates("100000", timeout=2)
    check("toolkit %s : derniere version annoncee = %s" % (chan, want), res.get("toolkit_latest") == want)
tool.ACTIVE_CHANNEL = "alpha"
res = tool.check_for_updates("173102", timeout=2)
check("toolkit alpha 173102 : PAS de mise a jour proposee malgre le stable 174102", res.get("toolkit_newer") is False)
# --- lien « Telecharger la boite a outils <canal> » : la derniere boite a outils du canal, jamais la page generique ni l'autre canal
check("lien alpha : pre-release la plus haute", tool.toolkit_release_url("alpha") == "https://x/RecalBoxDMD_tool_v173102")
check("lien stable : release normale la plus haute", tool.toolkit_release_url("stable") == "https://x/RecalBoxDMD_tool_v174102")
RELS[:] = [r for r in RELS_SAVE if not r["prerelease"]]
check("lien alpha sans pre-release : repli sur la page generique du canal", tool.toolkit_release_url("alpha") == tool.channel_cfg("alpha")["releases_page"])
RELS[:] = RELS_SAVE
print("OK" if OK else "ECHEC")
sys.exit(0 if OK else 1)
