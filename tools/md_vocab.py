"""Tiny markdown -> HTML for Vale's vocabulary files (## items become collapsible <details>)."""
import re, html
def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"~~(.+?)~~", r"<s>\1</s>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)\*(?!\w)", r"<i>\1</i>", s)
    return s
def convert(md, open_first=False):
    out, cur, para, lst, tbl = [], None, [], [], []
    def flush():
        nonlocal para, lst, tbl
        if para: cur.append("<p>" + "<br>".join(inline(x) for x in para) + "</p>"); para = []
        if lst: cur.append("<ul>" + "".join("<li>%s</li>" % inline(x) for x in lst) + "</ul>"); lst = []
        if tbl:
            rows = [r for r in tbl if not re.match(r"^\|[\s:|-]+\|$", r)]
            cells = [[c.strip() for c in r.strip("|").split("|")] for r in rows]
            h = "<table class='vt'><tr>" + "".join("<th>%s</th>" % inline(c) for c in cells[0]) + "</tr>"
            h += "".join("<tr>" + "".join("<td>%s</td>" % inline(c) for c in r) + "</tr>" for r in cells[1:]) + "</table>"
            cur.append(h); tbl = []
    items = []
    for line in md.splitlines():
        t = line.rstrip()
        if t.startswith("# ") : continue
        if t.startswith("## "):
            if cur is not None: flush(); items.append((title, cur))
            title, cur = t[3:], []; continue
        if cur is None: continue
        if t.startswith("### "): flush(); cur.append("<h4>%s</h4>" % inline(t[4:])); continue
        if t.startswith("|"): 
            if para or lst: flush()
            tbl.append(t); continue
        if t.startswith("- "):
            if para or tbl: flush()
            lst.append(t[2:]); continue
        if not t.strip(): flush(); continue
        if lst or tbl: flush()
        para.append(t.strip())
    if cur is not None: flush(); items.append((title, cur))
    css = ("<style>.vt{border-collapse:collapse;width:100%;margin:8px 0;font-size:15px}.vt th,.vt td{border:1px solid #e6e9f1;padding:6px 10px;text-align:left;vertical-align:top}"
           ".vt th{background:#f4f7fd}.vw h4{margin:14px 0 6px;color:#4a78e0;font-size:15px}.vw p,.vw ul{margin:6px 0}</style>")
    return css + "".join("<details class='vw'%s><summary>%s</summary>%s</details>" % (" open" if open_first and i == 0 else "", inline(t), "".join(c)) for i, (t, c) in enumerate(items))
