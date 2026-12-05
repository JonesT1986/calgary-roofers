import re, json
from pathlib import Path
PUB = Path("public"); import base64
css = (PUB/"style.css").read_text()
for n in ("logo.svg","logo-white.svg"):
    css = css.replace(f"url(/{n})", "url(data:image/svg+xml;base64," + base64.b64encode((PUB/n).read_bytes()).decode() + ")")
pages = {}
for f in sorted(PUB.rglob("index.html")):
    path = "/" + str(f.parent.relative_to(PUB)).replace(".", "") 
    path = "/" if path == "/" else path.rstrip("/") + "/"
    h = f.read_text()
    title = re.search(r"<title>(.*?)</title>", h).group(1)
    body = re.search(r"<body>(.*)</body>", h, re.S).group(1)
    body = re.sub(r'<script type="application/ld\+json">.*?</script>', "", body, flags=re.S)
    body = re.sub(r'href="(/[^"]*)"', r'href="#\1"', body)
    pages[path] = {"t": title, "b": body}
out = f"""<!DOCTYPE html><html lang="en-CA"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Calgary Roofers preview</title><style>{css}
.pv{{background:#111;color:#fff;font:600 13px/1.4 system-ui;padding:8px 14px;text-align:center}}</style></head><body>
<div class="pv">Preview of the rebuilt calgary-roofers.com. Not live. The form is switched off here.</div><div id="app"></div>
<script>const P={json.dumps(pages).replace("</", "<\\/")};
function go(){{if(location.hash&&!location.hash.startsWith("#/")){{const el=document.getElementById(location.hash.slice(1));if(el)el.scrollIntoView();return;}}const k=location.hash.slice(1)||"/";const p=P[k]||P["/"];document.getElementById("app").innerHTML=p.b;document.title=p.t;window.scrollTo(0,0);
document.querySelectorAll("form").forEach(f=>f.addEventListener("submit",e=>{{e.preventDefault();f.querySelector("button").textContent="Form is off in preview";}}));}}
addEventListener("hashchange",go);go();</script></body></html>"""
Path("preview").mkdir(exist_ok=True); Path("preview/index.html").write_text(out)
print(len(pages), len(out))
