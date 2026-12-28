"""Tiny Markdown → HTML for teacher vocabulary sheets (## word sections as <details>, ### subheads, tables, lists, **bold**)."""
import re, html as H
def inline(t):
    t = H.escape(t, quote=False)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
def render(md, open_first=True):
    out, sec, i = [], [], 0
    lines = md.splitlines()
    def flush_table(rows):
        hd = [c.strip() for c in rows[0].strip("|").split("|")]
        body = [[c.strip() for c in r.strip("|").split("|")] for r in rows[2:]]
        return ('<div class="vt"><table><thead><tr>' + "".join("<th>%s</th>" % inline(c) for c in hd) + "</tr></thead><tbody>" +
                "".join("<tr>" + "".join("<td>%s</td>" % inline(c) for c in r) + "</tr>" for r in body) + "</tbody></table></div>")
    cur, n = None, 0
    while i < len(lines):
        l = lines[i]
        if l.startswith("# "): i += 1; continue
        if l.startswith("## "):
            if cur is not None: out.append("</div></details>")
            n += 1
            out.append('<details class="vw"%s><summary>%s</summary><div class="vb">' % (" open" if (open_first and n == 1) else "", inline(l[3:])))
            cur = l; i += 1; continue
        if l.startswith("### "): out.append("<h4>%s</h4>" % inline(l[4:])); i += 1; continue
        if l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"): rows.append(lines[i]); i += 1
            out.append(flush_table(rows)); continue
        if re.match(r"^(- |\d+\. )", l):
            tag = "ol" if l[0].isdigit() else "ul"; items = []
            while i < len(lines) and re.match(r"^(- |\d+\. )", lines[i]): items.append(re.sub(r"^(- |\d+\. )", "", lines[i])); i += 1
            out.append("<%s>%s</%s>" % (tag, "".join("<li>%s</li>" % inline(x) for x in items), tag)); continue
        if l.strip(): out.append("<p>%s</p>" % inline(l))
        i += 1
    if cur is not None: out.append("</div></details>")
    css = ('<style>details.vw{border:1px solid #e3e8f4;border-radius:14px;margin:10px 0;background:#fbfcff}details.vw>summary{cursor:pointer;padding:10px 14px;font-weight:700;color:#2a5fb0;font-size:16px}'
           'details.vw .vb{padding:0 14px 12px}details.vw h4{margin:14px 0 6px;font-size:14px;color:#4a5570;text-transform:uppercase;letter-spacing:.04em}'
           '.vt{overflow-x:auto}.vt table{margin:4px 0 8px}.vt th{background:#eef3fc;text-align:left}.vt td,.vt th{padding:6px 10px;border-bottom:1px solid #eef1f7;vertical-align:top}</style>')
    return css + "".join(out)
