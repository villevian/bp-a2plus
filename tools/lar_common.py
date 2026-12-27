# -*- coding: utf-8 -*-
"""Shared helpers for Larysa's December lessons (past modals 30.12, third conditional 1.01)."""
import re, json, html as H
e = lambda s: H.escape(s, quote=True)
def variants(s):
    """Accept contracted and full forms: hadn't / had not, wouldn't / would not, he'd / he had …"""
    pairs = [("hadn't", "had not"), ("wouldn't", "would not"), ("shouldn't", "should not"), ("couldn't", "could not"),
             ("can't", "cannot"), ("mightn't", "might not"), ("didn't", "did not"), ("wasn't", "was not"), ("weren't", "were not"),
             ("I'd", "I would"), ("we'd", "we would"), ("she'd", "she would"), ("he'd", "he would"), ("they'd", "they would"), ("you'd", "you would")]
    out = {s}
    for _ in range(3):
        for v in list(out):
            for a, b in pairs:
                if a in v: out.add(v.replace(a, b))
                if b in v: out.add(v.replace(b, a))
                if a.lower() in v: out.add(v.replace(a.lower(), b.lower()))
    out |= {v.replace("’", "'") for v in out}
    return [s] + sorted(out - {s})
EX0 = lambda s: '<div class="row ex0"><span class="z">0</span> %s <span class="done">✓ example</span></div>' % s
RULE = lambda title, body: '<details class="rulebox"><summary>📘 Відкрий, подивись правило · %s</summary><div>%s</div></details>' % (title, body)
WHYBOX = lambda ua, en: '<details class="why"><summary>Чому? · Why?</summary><div><b>UA:</b> %s<br><b>EN:</b> %s</div></details>' % (ua, en)
V3 = [("be", "was / were", "been"), ("catch", "caught", "caught"), ("drink", "drank", "drunk"), ("eat", "ate", "eaten"), ("forget", "forgot", "forgotten"),
      ("get", "got", "got"), ("go", "went", "gone"), ("have", "had", "had"), ("know", "knew", "known"), ("leave", "left", "left"), ("lose", "lost", "lost"),
      ("pay", "paid", "paid"), ("send", "sent", "sent"), ("take", "took", "taken"), ("tell", "told", "told"), ("wear", "wore", "worn"), ("make", "made", "made"), ("see", "saw", "seen")]
V3TABLE = ('<details class="rulebox"><summary>📗 3rd forms you need today (verb – past – 3rd form)</summary><div class="v3">'
           + "".join('<span><b>%s</b> – %s – <b class="v">%s</b></span>' % v for v in V3) + '</div></details>')
TARGET = lambda what, why, take, out: ('<div class="target"><div><b>🎯 What we practise:</b> %s</div><div><b>❓ Why:</b> %s</div>'
                                       '<div><b>🎒 What you take away:</b> %s</div><div><b>✅ Lesson outcomes:</b> %s</div></div>') % (what, why, take, out)
CSS = """<style>.ex0{background:#f4fbfb;border-radius:8px;padding:8px 10px}.z{display:inline-block;min-width:22px;font-weight:700;color:#2b8185}.done{color:#2b8185;font-size:13px;margin-left:6px}
.cue{color:#5f7070;font-size:15px}.sub{margin:14px 0 4px;color:#2b8185}.ua{display:block;color:#5d6b6b;font-size:15px;font-weight:300;margin-top:2px}
details.rulebox{border:1.5px solid #3fa9ad;border-radius:8px;margin:12px 0;background:#f7fcfc}details.rulebox summary{cursor:pointer;padding:9px 14px;color:#2b8185;font-weight:600;min-height:40px}details.rulebox>div{padding:4px 16px 12px}
.v3{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:4px 14px}.v3 .v{color:#2b8185}
details.why{display:inline-block;margin-left:8px;font-size:14.5px}details.why summary{cursor:pointer;color:#1450c8}details.why>div{background:#fff8e8;border-left:4px solid #f2b631;padding:6px 10px;border-radius:4px;margin-top:4px}
.scale{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:10px 0}.scale>div{border-radius:10px;padding:10px 12px;font-size:15.5px}.scale .y{background:#e7f6ec}.scale .m{background:#fff4e0}.scale .n{background:#fdecec}.scale b{display:block;font-size:17px}
@media(max-width:700px){.scale{grid-template-columns:1fr}}.story{background:#fbfaf6;border:1px solid #e8e3d3;border-radius:10px;padding:12px 18px;font-size:17px;line-height:1.65}
.target{background:#eef7f7;border:2px solid #3fa9ad;border-radius:10px;padding:10px 16px;margin:10px 0 14px;font-size:15.5px}.target div{margin:3px 0}
.pcs{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}@media(max-width:700px){.pcs{grid-template-columns:1fr}}.pc{background:#fff;border:1px solid #e3e8e8;border-radius:10px;padding:10px}.pc .em{font-size:40px;text-align:center}
.msg{background:#fff;border:1px solid #cfe3e3;border-radius:14px;padding:10px 14px;margin:8px 0;font-weight:600}.qs li{margin:6px 0}.wrongs{color:#b23a48}</style>"""
def why_js(WHY, HINT):
    return "window.WHY=%s;window.HINTS=%s;document.head.insertAdjacentHTML('beforeend',%s);" % (json.dumps(WHY, ensure_ascii=False), json.dumps(HINT, ensure_ascii=False), json.dumps(CSS))
