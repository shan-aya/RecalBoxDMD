# -*- coding: utf-8 -*-
# build_checklist_html.py -- transforme TESTS_A_FAIRE_*.md en page HTML AUTONOME avec cases a cocher cliquables (etat memorise dans le navigateur, par fichier).
# Usage : python build_checklist_html.py [fichier.md]   (defaut : le TESTS_A_FAIRE_*.md le plus recent) -> meme nom en .html, a ouvrir par double-clic.
import glob, html, os, re, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob(os.path.join(D, "TESTS_A_FAIRE_*.md")))[-1]
lines = open(src, encoding="utf-8").read().split("\n")

def inline(s):
    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    s = re.sub(r"_(.+?)_", r"<i>\1</i>", s)
    return s

body, n = [], 0
for ln in lines:
    if ln.startswith("# "): body.append("<h1>%s</h1>" % inline(ln[2:]))
    elif ln.startswith("## "): body.append("<h2>%s</h2>" % inline(ln[3:]))
    elif ln.startswith("- [ ] ") or ln.startswith("- [x] "):
        m = re.match(r"- \[( |x)\] \*\*(\w+)\*\* ?(.*)", ln)
        tid, txt = (m.group(2), m.group(3)) if m else ("t%d" % n, ln[6:])
        n += 1
        pre = ' checked' if ln.startswith("- [x] ") else ""
        body.append('<label class="t"><input type="checkbox" data-id="%s"%s><span class="id">%s</span><span class="tx">%s</span></label>' % (tid, pre, tid, inline(txt)))
    elif ln.strip(): body.append("<p>%s</p>" % inline(ln))

page = """<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Tests a faire</title><style>
:root{color-scheme:dark} body{background:#0f1520;color:#e8edf5;font:15px/1.5 "Segoe UI",system-ui,sans-serif;max-width:860px;margin:0 auto;padding:20px 16px 80px}
h1{font-size:22px;color:#ffd146} h2{font-size:17px;margin:26px 0 8px;color:#8ab4f8;border-bottom:1px solid #26334a;padding-bottom:4px}
.t{display:flex;gap:10px;align-items:flex-start;padding:8px 10px;margin:4px 0;background:#16202f;border:1px solid #223048;border-radius:8px;cursor:pointer}
.t:hover{border-color:#3b5a8a} .t input{margin-top:4px;width:18px;height:18px;flex:none;accent-color:#3ee06a}
.id{font:700 12px/1.9 Consolas,monospace;color:#ffd146;flex:none;width:30px} .tx{flex:1} code{background:#0b111b;padding:1px 5px;border-radius:4px;color:#9fe3ff}
.t:has(input:checked){opacity:.55;border-color:#2e6b45} .t:has(input:checked) .tx{text-decoration:line-through}
#bar{position:sticky;top:0;background:#0f1520;padding:8px 0;z-index:5;display:flex;gap:12px;align-items:center}
#prog{flex:1;height:10px;background:#1c2738;border-radius:6px;overflow:hidden} #prog i{display:block;height:100%;width:0;background:#3ee06a;transition:width .2s}
button{background:#223048;color:#e8edf5;border:1px solid #35507a;border-radius:6px;padding:5px 10px;cursor:pointer}
</style></head><body><div id="bar"><div id="prog"><i></i></div><span id="cnt"></span><button onclick="resetAll()">Tout décocher</button></div>
@@BODY@@
<script>
var KEY="checklist:"+@@KEY@@, boxes=[].slice.call(document.querySelectorAll("input[data-id]"));
function load(){try{var s=JSON.parse(localStorage.getItem(KEY)||"{}");boxes.forEach(function(b){if(s[b.dataset.id]!==undefined)b.checked=s[b.dataset.id];});}catch(e){}}
function save(){try{var s={};boxes.forEach(function(b){s[b.dataset.id]=b.checked;});localStorage.setItem(KEY,JSON.stringify(s));}catch(e){}upd();}
function upd(){var d=boxes.filter(function(b){return b.checked;}).length;document.getElementById("cnt").textContent=d+" / "+boxes.length;document.querySelector("#prog i").style.width=(100*d/boxes.length)+"%";}
function resetAll(){if(confirm("Tout décocher ?")){boxes.forEach(function(b){b.checked=false;});save();}}
boxes.forEach(function(b){b.addEventListener("change",save);});load();upd();
</script></body></html>""".replace("@@BODY@@", "\n".join(body)).replace("@@KEY@@", repr(os.path.basename(src)))
out = os.path.splitext(src)[0] + ".html"
open(out, "w", encoding="utf-8").write(page)
print("ok", out, n, "tests")
