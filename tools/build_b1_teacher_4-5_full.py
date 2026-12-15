# -*- coding: utf-8 -*-
"""Continuous word-for-word lesson script for B1 4.5 (Kate). Source: scripts/kate_4-5_script.txt
Usage: python3 build_b1_teacher_4-5_full.py OUT_HTML"""
import sys, os, html
D = os.path.dirname(os.path.abspath(__file__))
HEAD = open(os.path.join(D, "teacher_head_4-5.html")).read().replace('lang="uk"', 'lang="en"').replace("<title>4.5 Speaking — Teacher’s script</title>", "<title>4.5 Confirming an order — Lesson script</title>")
CSS = ('<style>.sc{max-width:820px}.sc h2{font-weight:500;font-size:19px;color:#c4642a;border-bottom:2px solid #f3d5bf;padding-bottom:3px;margin:26px 0 8px}'
       '.l{margin:7px 0;font-size:16.5px;line-height:1.55}.l .s{display:inline-block;min-width:84px;font-weight:600;font-size:14px}'
       '.t .s{color:#3a7bd5}.t{font-weight:400}.k{color:#5f6062;font-size:15.5px}.k .s{color:#c4642a}.r .s{color:#8a4fb5}.r{font-weight:400}'
       '.ans{background:#eaf6ee;border-left:5px solid #2e9b5a;padding:8px 14px;border-radius:4px;margin:10px 0;font-size:16px;font-weight:500;color:#1e5c36}.ans .s{color:#2e9b5a;font-weight:700;font-size:13.5px;margin-right:6px}'
       'nav.toc{font-size:14.5px;margin:8px 0}nav.toc a{margin-right:12px}</style>')
out = []; toc = []; n = 0
for line in open(os.path.join(D, "scripts", "kate_4-5_script.txt")):
    line = line.rstrip("\n")
    if not line.strip(): continue
    if line.startswith("# "):
        n += 1; title = line[2:]; toc.append('<a href="#p%d">%s</a>' % (n, html.escape(title.split(" (")[0])))
        out.append('<h2 id="p%d">%s</h2>' % (n, html.escape(title))); continue
    if line.startswith("A: "):
        out.append('<div class="ans"><span class="s">✔ ANSWERS</span> %s</div>' % html.escape(line[3:])); continue
    who, _, txt = line.partition(": ")
    cls = "k" if who == "K" else ("r" if "as " in who else "t")
    lab = {"T": "YOU", "K": "KATE"}.get(who, who.replace("T (as ", "YOU as ").replace(")", ""))
    out.append('<div class="l %s"><span class="s">%s</span> %s</div>' % (cls, html.escape(lab), html.escape(txt)))
body = ('<body><header><div class="n">4.5</div><h1>Confirming an order — lesson script</h1><div class="tag">TEACHER</div></header><div class="wrap sc">'
        '<p><a href="lesson.html">← Kate’s page</a></p><p style="font-size:15px;color:#4d4d4f">Read it top to bottom: your lines in blue, Kate’s expected answers in grey, role-play lines in purple, correct answers in green boxes. 60 minutes.</p>'
        '<nav class="toc">%s</nav>%s</div></body></html>') % ("".join(toc), "".join(out))
open(sys.argv[1], "w").write(HEAD.replace("</head>", CSS + "</head>") + body)
print("ok", len(out))
