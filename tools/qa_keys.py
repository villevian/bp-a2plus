"""Fill every KEY field of a lesson page with its first answer (inputs and radios) and report scores() — all must be full.
Usage: python3 qa_keys.py page1.html [page2.html ...]"""
import sys, json
from playwright.sync_api import sync_playwright
JS = r"""()=>{const bad=[];for(const k in KEY){const v=KEY[k][0];const el=document.querySelector(`.g[data-k="${k}"]`);
if(el){el.value=v;el.dispatchEvent(new Event('input',{bubbles:true}));continue}
const r=[...document.querySelectorAll(`input[type=radio][data-k="${k}"]`)].find(x=>x.value===v);if(r){r.checked=true;continue}bad.push(k)}
return {bad,scores:scores(),steps:document.querySelectorAll('nav button[data-s], [data-s]').length}}"""
with sync_playwright() as p:
    b = p.chromium.launch()
    for f in sys.argv[1:]:
        pg = b.new_page(); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.route("**/*", lambda r: r.abort() if not r.request.url.startswith("file:") else r.continue_())
        pg.goto("file://" + f); pg.wait_for_timeout(400)
        r = pg.evaluate(JS)
        notfull = {k: v for k, v in r["scores"].items() if v.split("/")[0] != v.split("/")[1]}
        print(f.split("/")[-2:], "missing:", r["bad"], "not full:", notfull, "groups:", len(r["scores"]), "js errors:", errs[:3])
    b.close()
