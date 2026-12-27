"""Shared pieces for the A2 Unit 2 pages built 27.12 (2.3 book lesson, homework, grammar reference, pronunciation bank,
2.4, Business workshop 2, Review 2). Light palette of the A2 student sites, Ukrainian hints, no student names in texts.
"""
import json
from bp_page import page, fb, inp, ta, ctl, radios, SELF

ACC, ACC2, DARK, GR2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
LET = "ABCDEFGHIJKL"


def ua(t):
    return '<span class="ua">🇺🇦 %s</span>' % t


def ins(n, en, uk=""):
    return '<p class="ins"><b class="x">%s</b>%s %s</p>' % (n, en, ua(uk) if uk else "")


def bsec(t, sub=""):
    return '<div class="bsec">%s%s</div>' % (t, ' <span class="sub">%s</span>' % sub if sub else "")


def rule(title, body, open_=False):
    return '<details class="rule"%s><summary>📘 %s</summary>%s</details>' % (" open" if open_ else "", title, body)


def card(html, cls=""):
    return '<div class="card %s">%s</div>' % (cls, html)


def aud(src, label, fid=None, title=""):
    """Own light player with the book mp3 next to the page (../audio/...). Drive preview only as a fallback."""
    f = ""
    if fid:
        f = ('<iframe src="https://drive.google.com/file/d/%s/preview" allow="autoplay" style="width:100%%;max-width:520px;height:96px;border:0;border-radius:8px"></iframe>' % fid).replace('"', "&quot;")
    return ('<div class="aud"><b>🔊 %s</b> %s<br><audio controls preload="metadata" src="%s" style="width:100%%;max-width:520px;margin-top:6px"%s></audio></div>'
            % (label, title, src, (' onerror="this.outerHTML=this.dataset.f" data-f="%s"' % f) if f else ""))


def video(fid, label, title=""):
    return ('<div class="vid"><b>🎬 %s</b> %s<div class="vbox"><iframe src="https://drive.google.com/file/d/%s/preview" allow="autoplay; fullscreen" allowfullscreen></iframe></div></div>'
            % (label, title, fid))


def match2(p, K, pairs, order, head=("", ""), ph="A–H"):
    """Two columns: numbered items left (write a letter), lettered answers right. pairs = [(left, right)], order = list of pair indexes as shown A, B, C..."""
    for i in range(len(pairs)):
        K["%s_%d" % (p, i + 1)] = [LET[order.index(i)]]
    left = "".join('<div class="mq">%d %s %s%s</div>' % (i + 1, inp("%s_%d" % (p, i + 1), 46, ph), l, fb("%s_%d" % (p, i + 1))) for i, (l, _) in enumerate(pairs))
    right = "".join('<div class="ma"><b>%s</b> %s</div>' % (LET[n], pairs[i][1]) for n, i in enumerate(order))
    return ('<div class="match2"><div><div class="mh">%s</div>%s</div><div><div class="mh">%s</div>%s</div></div>' % (head[0], left, head[1], right)) + ctl(p)


def gaps(p, K, items, w=130, num=True):
    """items = [(sentence with ___ , [answers])]; several ___ in one sentence -> keys p_i_a, p_i_b ..."""
    rows = []
    for i, (s, a) in enumerate(items):
        parts = s.split("___")
        if len(parts) == 2:
            K["%s_%d" % (p, i + 1)] = a
            h = parts[0] + inp("%s_%d" % (p, i + 1), w) + parts[1] + fb("%s_%d" % (p, i + 1))
        else:
            h = parts[0]
            for j in range(1, len(parts)):
                k = "%s_%d%s" % (p, i + 1, "abcdef"[j - 1])
                K[k] = a[j - 1]
                h += inp(k, w) + parts[j]
            h += "".join(fb("%s_%d%s" % (p, i + 1, "abcdef"[j - 1])) for j in range(1, len(parts)))
        rows.append('<div class="row">%s%s</div>' % ("%d " % (i + 1) if num else "", h))
    return "".join(rows) + ctl(p)


def choose(p, K, items):
    """items = [(sentence, [options], correct option)] -> inline radios"""
    rows = []
    for i, (s, opts, a) in enumerate(items):
        K["%s_%d" % (p, i + 1)] = [a]
        rows.append('<div class="row">%d %s &nbsp; %s%s</div>' % (i + 1, s, radios("%s_%d" % (p, i + 1), [(o, o) for o in opts]), fb("%s_%d" % (p, i + 1))))
    return "".join(rows) + ctl(p, "chkRad")


def order_words(p, K, items, w=420):
    """items = [(shuffled words, [answers])]"""
    rows = []
    for i, (wds, a) in enumerate(items):
        K["%s_%d" % (p, i + 1)] = a
        rows.append('<div class="row">%d <span class="wds">%s</span><br>%s%s</div>' % (i + 1, " / ".join(wds.split("|")), inp("%s_%d" % (p, i + 1), w), fb("%s_%d" % (p, i + 1))))
    return "".join(rows) + ctl(p)


def model_box(mid, html, label="Show a model answer"):
    return ('<div class="ctl"><button class="btn ghost" onclick="model(\'%s\')">%s</button></div><div class="model" id="%s">%s</div>' % (mid, label, mid, html))


CSS = r"""<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}
.card{border:1px solid #d6dbe4;border-radius:10px;padding:10px 14px;background:#fff;margin:10px 0}.card ol,.card ul{margin:6px 0 0 18px;padding:0}
.row{margin:8px 0}.row .fb{display:inline!important;margin:0 4px}.row .opt{display:inline-flex;align-items:center;gap:4px;margin:4px 12px 0 4px}.row .opt input{margin:0}
.wds{color:#2a5fb0;font-weight:500}.mq input{text-align:center;text-transform:uppercase;font-weight:700}
.outc{border:1.5px solid #bfe5cf;background:#f1faf5;border-radius:10px;padding:10px 14px;margin:0 0 14px}
.match2{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:760px){.match2{grid-template-columns:1fr}}
.mh{font-size:12px;text-transform:uppercase;letter-spacing:.5px;color:#6d6e70;margin:4px 0}.mq,.ma{padding:7px 10px;margin:6px 0;border-radius:8px;background:#fff;border:1px solid #dde3ec}.ma b{color:#2a5fb0}
.gbox{border:2px solid #4f9be8;border-radius:10px;padding:8px 14px;margin:10px 0;background:#f7fbff}.gh{font-weight:700;color:#2a5fb0;margin-bottom:4px;letter-spacing:.3px}.gbox p{margin:4px 0}
.gbox table{border-collapse:collapse;margin:6px 0}.gbox td,.gbox th{border:1px solid #c9dcf5;padding:4px 10px;text-align:left;vertical-align:top}.gbox th{background:#e3eefb;color:#2a5fb0;font-weight:600}
.rule{border:1.5px solid #c9dcf5;border-radius:10px;background:#f5f9ff;padding:8px 14px;margin:10px 0}.rule summary{cursor:pointer;font-weight:600;color:#2a5fb0}.rule ul{margin:8px 0 4px 18px;padding:0}
.mail{border:1px solid #cfd8e6;border-radius:10px;overflow:hidden;margin:10px 0;max-width:720px;background:#fff}.mail .mh2{background:#f1f4f9;padding:8px 14px;font-size:14px;color:#4d4d4f;border-bottom:1px solid #e1e6ee}
.mail .mb{padding:10px 16px}.mail .mb p{margin:6px 0}
.chat{border:1px solid #d6dbe4;border-radius:12px;overflow:hidden;margin:10px 0;max-width:680px;background:#fff}.ch{background:#eef2ff;padding:7px 12px;font-weight:600;color:#3558d4;font-size:14px}
.cm{padding:8px 14px;border-top:1px solid #f0f2f7}.cm .who{font-weight:600;color:#2a5fb0}.cm .tm{color:#9aa4bb;font-size:12px;margin-left:6px}.cm.me{background:#f7fbff}
.faq{border:1px solid #c8d3e3;border-radius:12px;overflow:hidden;margin:10px 0;max-width:760px;background:#fff}.fh{background:#2a5fb0;color:#fff;padding:8px 14px;font-weight:600}
.fq{padding:8px 14px;border-top:1px solid #e3e8f0}.fq p{margin:4px 0 0}.fq .qn{display:inline-block;background:#e3eefb;color:#2a5fb0;font-weight:700;border-radius:4px;padding:0 7px;margin-right:6px}
.role{border-radius:8px;padding:10px 14px;margin:8px 0}.role ul{margin:6px 0 0 18px;padding:0}.r1{background:#e3eefb}.r2{background:#eaf7ee}
.aud{margin:10px 0}.vid{margin:10px 0}.vbox{position:relative;width:100%;max-width:720px;aspect-ratio:16/9;margin-top:6px;background:#eef2f7;border-radius:10px;overflow:hidden}.vbox iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.model{display:none;border-left:4px solid #4f9be8;background:#f7fbff;padding:8px 14px;border-radius:6px;margin:6px 0}.model.show{display:block}
.btn.ghost{background:#fff;color:#2a5fb0;border:1.5px solid #4f9be8}
.ver{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 12px}.ver a{padding:5px 12px;border-radius:14px;border:1.5px solid #4f9be8;color:#2a5fb0;text-decoration:none;font-size:14px}.ver a.on{background:#3b7dd8;color:#fff;border-color:#3b7dd8}
.cat{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px;margin:10px 0;max-width:760px}.cat div{border-radius:10px;padding:10px 12px;background:#fff8ee;border:1px solid #f2d9b3}.cat b{display:block;color:#8a4b08}
.notes{background:#fffdf3;border:1px dashed #d9c77a;border-radius:10px;padding:10px 14px;margin:10px 0;max-width:720px}
.tbl{border-collapse:collapse;margin:8px 0}.tbl td,.tbl th{border:1px solid #dde3ec;padding:5px 10px;text-align:left}.tbl th{background:#e3eefb;color:#2a5fb0}
.say{background:#fff7e6;border-left:4px solid #f0a33a;border-radius:6px;padding:8px 12px;margin:8px 0}
.ipa{font-family:"Doulos SIL","Charis SIL","Gentium Plus",serif}.words span{display:inline-block;background:#e3eefb;border-radius:12px;padding:2px 10px;margin:2px}
</style>"""

HASH = r"""(function(){function go(){var h=(location.hash||"").slice(1);if(!h)return;var b=document.querySelector('[data-s="'+h+'"]');if(b&&typeof goStep==="function")goStep(b);else if(b)b.click();}
if(document.readyState!=="loading")setTimeout(go,300);else document.addEventListener("DOMContentLoaded",function(){setTimeout(go,300)});window.addEventListener("hashchange",go);})();"""


def xjs(hints=None, extra=""):
    return ("window.HINTS=%s;" % json.dumps(hints or {}, ensure_ascii=False)) + 'document.head.insertAdjacentHTML("beforeend",`' + CSS + '`);' + HASH + extra


def build(out, num, title, tag, outcome, key, code, secs, K, H=None, vocab=None, vjs="", skills=None, footer="", stage=None):
    import os
    h = page(num, title, tag, outcome, key, code, secs, K, vocab, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2,
             footer=footer.rstrip() + " ", extra_js=vjs + xjs(H), skills=skills, stage=stage)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    open(out, "w").write(h)
    print("ok", out, len(h))
