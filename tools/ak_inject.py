"""Inject answer_kit.js (Show answer after 3 tries + lock, restore checks on load) into lesson HTML."""
import os, re, sys
KIT = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "answer_kit.js")).read()
STEP = ('<script id="stepmem">(function(){if(/[?&](view|teacher)/.test(location.search))return;const K="step:"+location.pathname;'
        'const B=()=>[...document.querySelectorAll("nav button[data-s]")];'
        'document.addEventListener("click",e=>{const b=e.target.closest&&e.target.closest("nav button[data-s]");if(b)try{localStorage.setItem(K,b.dataset.s)}catch(x){}},true);'
        'let s=null;try{s=localStorage.getItem(K)}catch(x){}if(!s)return;const go=()=>{const b=B().find(x=>x.dataset.s===s);if(b&&!b.classList.contains("on"))b.click();scrollTo(0,0)};'
        'if(document.readyState==="complete")setTimeout(go,50);else addEventListener("load",()=>setTimeout(go,50))})();</script>')
def step(html):
    if '_SK="step:' in html or 'id="stepmem"' in html or "data-s=" not in html: return html
    i = html.rfind("</body>")
    return html if i < 0 else html[:i] + STEP + html[i:]
def ak(html):
    html = step(html)
    if "function chk" not in html or "KEY" not in html: return html
    html = re.sub(r'<script id="ak">.*?</script>', "", html, flags=re.S)
    i = html.rfind("</body>")
    return html if i < 0 else html[:i] + '<script id="ak">' + KIT + "</script>" + html[i:]
if __name__ == "__main__":
    n = 0
    for p in sys.argv[1:]:
        h = open(p).read(); h2 = ak(h)
        if h2 != h: open(p, "w").write(h2); n += 1
    print("patched", n)
