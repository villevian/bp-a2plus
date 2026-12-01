"""Inject answer_kit.js (Show answer after 3 tries + lock, restore checks on load) into lesson HTML."""
import os, re, sys
KIT = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "answer_kit.js")).read()
def ak(html):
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
