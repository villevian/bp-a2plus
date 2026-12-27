"""Teacher's Book page builder for the A2 Unit 2 lessons built 27.12 (English, 60-minute script).
Each section: the student's page with answers filled in + the script (T: what to say, S: expected answer, 👉 notes). No student names."""
import os


def T(s): return '<div class="t"><b>T:</b> %s</div>' % s
def S(s): return '<div class="s"><b>S:</b> <i>%s</i></div>' % s
def N(s): return '<div class="n">👉 %s</div>' % s
def A(s): return '<span class="a">%s</span>' % s


def L(url, label): return '<a class="go" href="%s" target="_blank">▶ %s</a>' % (url, label)


def sec(sid, title, mins, links, student, script):
    return ('<section id="%s"><h2>%s <span class="tm">⏱ %s</span></h2><div class="links">%s</div><div class="sv"><div class="lab">Student’s page — answers filled in</div>%s</div>'
            '<div class="sc"><div class="lab">Script</div>%s</div></section>') % (sid, title, mins, links, student, script)


CSS = """body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#f6f8fb;color:#222;line-height:1.55}
header{background:linear-gradient(120deg,#2a5fb0,#4f9be8);color:#fff;padding:18px 24px}header h1{margin:0;font-size:24px}header p{margin:4px 0 0;opacity:.95}header a{color:#fff}
nav{position:sticky;top:0;background:#fff;border-bottom:1px solid #dde3ec;padding:8px 16px;display:flex;flex-wrap:wrap;gap:6px;z-index:5}nav a{padding:4px 10px;border-radius:14px;background:#e3eefb;color:#2a5fb0;text-decoration:none;font-size:14px}
main{max-width:980px;margin:0 auto;padding:16px}section,.ov{background:#fff;border:1px solid #dde3ec;border-radius:12px;padding:14px 18px;margin:16px 0}
h2{margin:0 0 10px;font-size:20px;color:#2a5fb0}.tm{font-size:14px;color:#6d6e70;font-weight:400}.lab{font-size:12px;text-transform:uppercase;letter-spacing:.5px;color:#6d6e70;margin-bottom:6px}
.sv{background:#f4f8fd;border-left:4px solid #3b7dd8;padding:10px 14px;border-radius:6px}.sv ol,.sv ul{margin:4px 0 4px 20px;padding:0}.sc{margin-top:12px}
.a{background:#d9f2e1;color:#14532d;font-weight:600;padding:0 5px;border-radius:4px}.t{margin:6px 0}.s{margin:4px 0 4px 18px;color:#2a5fb0}
.n{margin:8px 0;padding:6px 10px;background:#fff8e1;border-radius:6px;font-size:14.5px}.links{margin:0 0 10px}.go{display:inline-block;margin:0 8px 6px 0;padding:6px 12px;border-radius:16px;background:#2a5fb0;color:#fff;text-decoration:none;font-size:14px}
.card{background:#eaf7ee;border-radius:8px;padding:8px 12px;margin:8px 0}table.f{border-collapse:collapse}table.f td,table.f th{border:1px solid #dde5f0;padding:4px 10px;text-align:left}
footer{text-align:center;color:#77787b;font-size:12px;padding:20px}"""


def write(outdir, fname, title, sub, overview, sections, navlabels, index_line):
    os.makedirs(outdir, exist_ok=True)
    nav = "".join('<a href="#%s">%s</a>' % (sid, lab) for sid, lab in navlabels)
    html = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Teacher’s Book · A2 %s</title>'
            '<style>%s</style></head><body><header><h1>%s · Teacher’s Book</h1><p>%s</p></header><nav>%s</nav><main><div class="ov">%s</div>%s</main>'
            '<footer>Valentyna Hordiienko · Middle Learning Architect</footer></body></html>') % (title, CSS, title, sub, nav, overview, "".join(sections))
    open(os.path.join(outdir, fname), "w").write(html)
    ip = os.path.join(outdir, "index.html")
    if os.path.exists(ip):
        s = open(ip).read()
        if 'href="%s"' % fname not in s:
            anchor = '<li><a href="2-2.html">'
            if anchor in s:
                s = s.replace(anchor, '<li><a href="%s">%s</a></li>' % (fname, index_line) + anchor, 1)
            else:
                s = s.replace("</ul>", '<li><a href="%s">%s</a></li></ul>' % (fname, index_line), 1)
            open(ip, "w").write(s)
    print("ok", fname)
