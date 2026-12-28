"""Lesson feedback pages for a student: python3 build_feedback.py <student> <outdir>
Data lives in feedback_<student>.py: LESSONS = [ {date, title, level{...}, speed{...}, ...}, ... ] (oldest first).
Each lesson gets <outdir>/<date>.html; meters show the history of all lessons up to that date."""
import sys, json, importlib, os, html as H

LV = ["A2", "A2+", "B1", "B1+", "B2", "B2+", "C1"]

CSS = """
*{box-sizing:border-box}body{margin:0;background:#f6f7fb;color:#1d2433;font:16px/1.55 Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
.wrap{max-width:880px;margin:0 auto;padding:28px 18px 60px}
header{background:linear-gradient(135deg,#eef4ff,#fdf3ff);border:1px solid #e3e8f4;border-radius:22px;padding:26px 24px}
.kick{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#5b6b8c;font-weight:600}
h1{font-size:28px;line-height:1.2;margin:6px 0 8px}h2{font-size:20px;margin:0 0 12px}h3{font-size:16px;margin:18px 0 6px}
.lead{font-size:17px;color:#344055;margin:0}
.card{background:#fff;border:1px solid #e6e9f1;border-radius:18px;padding:22px;margin-top:16px;box-shadow:0 1px 2px rgba(20,30,60,.04)}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}@media(max-width:700px){.grid{grid-template-columns:1fr}h1{font-size:24px}}
.tag{display:inline-block;font-size:12px;font-weight:600;padding:3px 9px;border-radius:99px;background:#eef2fb;color:#3b4d78}
.muted{color:#6a7590;font-size:14px}
/* level scale */
.scale{position:relative;margin:34px 6px 8px;height:14px;border-radius:99px;background:linear-gradient(90deg,#ffe3d6,#fff1c7 35%,#dff3e4 70%,#d9ecff)}
.scale .fill{position:absolute;left:0;top:0;bottom:0;border-radius:99px;background:linear-gradient(90deg,#ff9a6b,#f5c04a,#4cbf7a);opacity:.9;transition:width 1.2s cubic-bezier(.2,.8,.2,1)}
.ticks{display:flex;justify-content:space-between;margin:8px 0 0;font-size:12px;color:#6a7590;font-weight:600}
.pin{position:absolute;top:-30px;transform:translateX(-50%);font-size:12px;font-weight:700;white-space:nowrap;transition:left 1.2s cubic-bezier(.2,.8,.2,1)}
.pin.now{color:#1d2433}.pin.now:after{content:"";display:block;width:3px;height:22px;background:#1d2433;margin:2px auto 0;border-radius:2px}
.pin.goal{color:#7a3fd1}.pin.goal:after{content:"";display:block;width:0;height:22px;border-left:3px dashed #7a3fd1;margin:2px auto 0}
.dot{position:absolute;top:50%;width:10px;height:10px;margin:-5px 0 0 -5px;border-radius:50%;background:#fff;border:2px solid #9aa4bb}
.path{display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center;font-size:13px;color:#4a5570;margin:4px 0 14px}.path b{color:#1d2433}.path i{font-style:normal;color:#9aa4bb}
.sk{display:grid;grid-template-columns:150px 1fr 48px;align-items:center;gap:10px;margin:9px 0;font-size:14px}
.bar{height:9px;border-radius:99px;background:#eef1f7;overflow:hidden}.bar i{display:block;height:100%;border-radius:99px;transition:width 1.2s}
/* speed */
.big{font-size:44px;font-weight:800;line-height:1}.big small{font-size:15px;font-weight:600;color:#6a7590;margin-left:4px}
.zone{position:relative;height:12px;border-radius:99px;margin:16px 0 6px;background:linear-gradient(90deg,#ffe3d6 0 33.3%,#fff1c7 33.3% 55.5%,#dff3e4 55.5% 77.7%,#d9ecff 77.7%)}.zone b.raw{background:none;border-left:3px dashed #1d2433;width:0}
.zone b{position:absolute;top:-6px;width:4px;height:24px;background:#1d2433;border-radius:2px;transform:translateX(-50%);transition:left 1.2s}
.zl{display:grid;grid-template-columns:33.3% 22.2% 22.2% 22.3%;font-size:11px;line-height:1.3;color:#6a7590}.zl span{padding-right:4px}.spgrid{display:grid;grid-template-columns:minmax(0,340px) minmax(0,1fr);gap:32px;align-items:start}.spgrid>div{min-width:0}@media(max-width:820px){.spgrid{grid-template-columns:minmax(0,1fr)}}.leg{font-size:12px;color:#6a7590;margin-top:6px}
.focus{border:2px solid #ffd7a8;background:#fffaf3}.focus .fi{display:flex;flex-direction:column;gap:2px;padding:10px 0;border-top:1px solid #f6e6d0}.focus .fi:first-of-type{border-top:0}.focus .fi span{font-size:14px;color:#4a5570}
.hist{display:flex;align-items:flex-end;gap:6px;padding:22px 2px 0;height:96px;margin-top:10px;border-bottom:1px solid #e6e9f1}
.hist div{flex:1 1 0;max-width:44px;min-width:0;background:#c9d7f5;border-radius:6px 6px 0 0;position:relative}.hist div.cur{background:#4a78e0}
.hist div span{position:absolute;top:100%;margin-top:5px;text-align:center;line-height:1.25;left:50%;transform:translateX(-50%);font-size:clamp(8px,1.6vw,10px);color:#6a7590;white-space:nowrap}
.hist div em{position:absolute;top:-17px;left:50%;transform:translateX(-50%);font-size:clamp(9px,1.8vw,11px);font-style:normal;font-weight:700}
.stat{display:flex;flex-direction:column;gap:8px;margin-top:20px}.stat div{display:flex;align-items:baseline;gap:12px;background:#f7f9fd;border-radius:12px;padding:10px 14px}
.stat b{flex:0 0 64px;font-size:22px;white-space:nowrap}.stat span{font-size:13px;color:#6a7590;line-height:1.35}
ul{padding-left:20px;margin:6px 0}li{margin:4px 0}
.ok li::marker{content:"✓  ";color:#2f9d5b;font-weight:700}
table{width:100%;border-collapse:separate;border-spacing:0;font-size:14px;margin-top:6px}
th{text-align:left;font-size:12px;text-transform:uppercase;letter-spacing:.05em;color:#6a7590;padding:8px 10px;border-bottom:1px solid #e6e9f1}
td{padding:10px;border-bottom:1px solid #f0f2f7;vertical-align:top}
td.bad{color:#b3261e;background:#fff5f4}td.good{color:#1e7a45;background:#f2fbf5}td.p{font-weight:600;width:24%}
.tbl{overflow-x:auto}
details{border:1px solid #e6e9f1;border-radius:14px;padding:4px 16px;margin:10px 0;background:#fff}
summary{cursor:pointer;font-weight:700;padding:10px 0;list-style:none;display:flex;justify-content:space-between}summary::-webkit-details-marker{display:none}
summary:after{content:"+";color:#4a78e0;font-size:20px;line-height:1}details[open] summary:after{content:"–"}
.ua{color:#6a7590;font-size:13px}
.tip{background:#f4f0ff;border-radius:12px;padding:12px 14px;margin-top:12px;font-size:15px}
pre.pr{white-space:pre-wrap;background:#f7f9fd;border:1px solid #e6e9f1;border-radius:12px;padding:14px;font:14px/1.55 inherit;font-family:inherit;margin:10px 0}.cp{border:0;background:#4a78e0;color:#fff;font-weight:700;border-radius:10px;padding:11px 16px;min-height:44px;cursor:pointer}.cp+a{margin-left:12px;color:#4a78e0;font-weight:600}
nav.top{display:flex;justify-content:space-between;margin:0 0 12px}nav.top a{color:#4a78e0;font-weight:700;text-decoration:none;padding:10px 4px;min-height:44px}
footer{text-align:center;color:#8a93a8;font-size:13px;margin-top:34px}
"""
# level scale: "You"/"Goal" labels on separate rows, clamped inside the scale (no overlap)
PINFIX_CSS = r"""/* level scale: "You" and "Goal" labels on separate rows, kept inside the scale */
.scale:has(> .pin){margin-top:66px}
.pin{top:auto;bottom:6px;line-height:1.25;text-align:center;transform:translateX(calc(-50% + var(--dx,0px)))}
.pin:after{transform:translateX(calc(-1 * var(--dx,0px)))}
.pin.now{z-index:3}.pin.goal{z-index:2}.pin.goal:after{height:44px}
.pin.now .pt{background:#fff;padding:1px 5px;border-radius:6px;box-shadow:0 0 0 2px #fff}
.pin.wrap{white-space:normal}"""
CSS += PINFIX_CSS
PINFIX_JS = r"""<script id="pinfix-js">(function(){function fit(s){var sr=s.getBoundingClientRect();if(!sr.width)return;var up=0;s.querySelectorAll('.pin').forEach(function(p){if(!p.querySelector('.pt')){var t=document.createElement('span');t.className='pt';while(p.firstChild)t.appendChild(p.firstChild);p.appendChild(t);}p.style.setProperty('--dx','0px');p.classList.remove('wrap');p.style.width='';var r=p.getBoundingClientRect(),room=sr.width+12;if(r.width>room){p.classList.add('wrap');p.style.width=room+'px';r=p.getBoundingClientRect();}var dx=0,lo=sr.left-6,hi=sr.right+6;if(r.left<lo)dx=lo-r.left;else if(r.right>hi)dx=hi-r.right;p.style.setProperty('--dx',Math.round(dx)+'px');up=Math.max(up,sr.top-r.top);});s.style.marginTop=Math.max(40,Math.ceil(up)+10)+'px';}function all(){S().forEach(fit);}function S(){return Array.prototype.filter.call(document.querySelectorAll('.scale'),function(s){return s.querySelector('.pin');});}if(window.ResizeObserver){var ro=new ResizeObserver(function(es){es.forEach(function(e){fit(e.target);});});S().forEach(function(s){ro.observe(s);});}window.addEventListener('resize',all);window.addEventListener('load',all);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(all);all();})();</script>"""


def lvpos(v):  # 0..6 -> %
    return v / (len(LV) - 1) * 100

def _page(L, hist, goal, raw=False):
    HUA = L.get("h_ua", {})
    hu = lambda k: (' <span class="ua" style="font-weight:500">· %s</span>' % HUA[k]) if k in HUA else ""
    cur = L["level"]
    dd = lambda h: h["date"][8:10] + "." + h["date"][5:7]
    pins = "".join('<span class="dot" style="left:%.1f%%" title="%s · %s"></span>' % (lvpos(h["level"]["overall"]), dd(h), h["level"]["label"]) for h in hist[:-1])
    path = '<div class="path">' + ' <i>→</i> '.join(('%s <b>%s</b>' % (("📍 Start " if i == 0 else "") + dd(h) if h is not L else "Now " + dd(h), h["level"]["label"])) for i, h in enumerate(hist)) + '</div>' 
    skills = ""
    for name, v, lab in cur["skills"]:
        col = "#4cbf7a" if v >= 3 else ("#f5c04a" if v >= 2 else "#ff9a6b")
        skills += '<div class="sk"><span>%s</span><div class="bar"><i data-w="%.1f" style="width:0;background:%s"></i></div><b>%s</b></div>' % (name, lvpos(v), col, lab)
    sp = L["speed"]; zmax = 180
    bars = ""; mx = max(h["speed"]["wpm"] for h in hist)
    for h in hist:
        bars += '<div class="%s" style="height:%d%%"><em>%d</em><span>%s</span></div>' % ("cur" if h is L else "", h["speed"]["wpm"] / max(mx, 140) * 100, h["speed"]["wpm"], h["date"][8:10] + "." + h["date"][5:7] + (("<br>" + h["speed"]["kind"]) if h["speed"].get("kind") else ""))
    why4 = any(len(r) > 3 for r in L["errors"])  # optional 4th column: why (EN + UA)
    rows = "".join(('<tr><td class="p">%s</td><td class="bad">%s</td><td class="good">%s</td>' % tuple(r[:3])) + (('<td>%s</td>' % (r[3] if len(r) > 3 else "")) if why4 else "") + '</tr>' for r in L["errors"])
    rules = "".join('<details><summary>%s</summary>%s</details>' % r for r in L["rules"])
    body = """
<nav class="top"><a href="../index.html" style="display:inline-flex;align-items:center;gap:6px;background:#fff;border:1.5px solid #d0d5e2;border-radius:12px;padding:9px 16px;min-height:44px;font-weight:700;text-decoration:none;box-shadow:0 1px 3px rgba(20,30,60,.08)">🏠 My dashboard</a><a href="index.html">📅 All feedback</a></nav><header><div class="kick">Lesson feedback · {datehuman}</div><h1>{title}</h1><p class="lead">{lead}</p></header>{focus}

<div class="card"><h2>Where you are now{hu_now}</h2>
<div class="scale"><div class="fill" data-w="{curpct:.1f}" style="width:0"></div>{pins}
<div class="pin now" style="left:{curpct:.1f}%">You · {curlab}</div><div class="pin goal" style="left:{goalpct:.1f}%">Goal · {goallab}</div></div>
<div class="ticks">{ticks}</div>
<h3>By skill{hu_skill}</h3>{skills}
<p class="muted">{levnote}</p></div>

<div class="card"><h2>Your speaking speed{hu_speed}</h2>
<div class="spgrid"><div><div class="big">{wpm}<small>words / min</small></div>
<div class="zone"><b style="left:{realpct:.1f}%"></b><b class="raw" style="left:{wpmpct:.1f}%"></b></div><div class="zl"><span>&lt; 60<br>slow</span><span>60–100<br>B1</span><span>100–140<br>B2</span><span>140+<br>fluent</span></div><div class="leg">▌ your real pace without uh (≈{real}) · ┆ total with uh ({wpm})</div>
<div class="stat"><div><b>{fill}</b><span>uh / um per 100 words · goal &lt; {fillgoal}</span></div><div><b>≈{real}</b><span>words / min without uh</span></div><div><b>{share}%</b><span>your speaking time (you vs teacher) · goal 60%</span></div></div></div>
<div><div class="muted">Your speaking speed progress</div><div class="hist">{bars}</div><div style="height:34px"></div><p class="muted" style="margin:0;font-size:13px">{speednote}</p></div></div>
<div class="tip">{speedtip}</div></div>

<div class="grid"><div class="card"><h2>{better_title}{hu_better}</h2><ul class="ok">{better}</ul></div>
<div class="card"><h2>What you do well{hu_well}</h2><ul class="ok">{well}</ul></div></div>

<div class="card"><h2>What we did{hu_did}</h2><ol>{did}</ol></div>

<div class="card"><h2>What to work on{hu_work}</h2><p class="muted">{worknote}</p>
<div class="tbl"><table><tr><th>{th1}</th><th>{th2}</th><th>{th3}</th>{th4}</tr>{rows}</table></div>
<div class="tip">{checktip}</div></div>

<div class="card"><h2>Rules card{hu_rules}</h2><p class="muted">{rulesnote}</p>{rules}</div>

{extra}<div class="card"><h2>Next lesson{hu_next}</h2><p style="margin:0">{next}</p></div>
<footer>Valentyna Hordiienko · Middle Learning Architect</footer>
""".format(focus=focus_html(L.get("focus")), datehuman=L["datehuman"], title=H.escape(L["title"]), lead=L["lead"], curpct=lvpos(cur["overall"]), curlab=cur["label"],
           goalpct=lvpos(goal["level"]), goallab=goal["label"], pins=pins, path=path, ticks="".join("<span>%s</span>" % x for x in LV), skills=skills,
           levnote=cur["note"], wpm=sp["wpm"], wpmpct=min(sp["wpm"], zmax) / zmax * 100, realpct=min(sp["real"], zmax) / zmax * 100, fill=sp["fillers"], fillgoal=sp["fillgoal"],
           real=sp["real"], share=sp["share"], bars=bars, speednote=sp["note"], speedtip=sp["tip"],
           better="".join("<li>%s</li>" % x for x in L["better"]), well="".join("<li>%s</li>" % x for x in L["well"]),
           did="".join("<li>%s</li>" % x for x in L["did"]), rows=rows, checktip=L["checktip"], rules=rules, next=L["next"], extra="".join('<div class="card"><h2>%s</h2>%s</div>' % c for c in L.get("extra", [])), worknote=HUA.get("worknote", "Patterns that came up several times, not single slips."), rulesnote=HUA.get("rulesnote", "Open a rule when you do homework."), th1=HUA.get("th1", "Pattern"), th2=HUA.get("th2", "You said"), th3=HUA.get("th3", "Better"), th4=('<th>%s</th>' % HUA.get("th4", "Why")) if why4 else "", better_title=L.get("better_title", "Better since last time"), **{"hu_" + k: hu(k) for k in ["now", "skill", "speed", "better", "well", "did", "work", "rules", "next"]})
    js = """<script>function cpy(b){const t=b.parentElement.querySelector('pre').innerText;navigator.clipboard.writeText(t).then(()=>{b.textContent='Copied ✓';setTimeout(()=>b.textContent='Copy prompt',1500)})}requestAnimationFrame(()=>setTimeout(()=>document.querySelectorAll('[data-w]').forEach(e=>e.style.width=e.dataset.w+'%'),120))</script>"""
    if raw: return body, js
    return ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>Lesson feedback · %s</title><style>%s</style></head><body><div class="wrap">%s</div>%s%s</body></html>') % (L["datehuman"], CSS, body, js, PINFIX_JS)


UA_LABELS = [
 ("🏠 My dashboard", "🏠 Мій кабінет"), ("🎯 Our focus now", "🎯 Наш фокус зараз"), ("What we practise in every lesson and every homework until it becomes automatic.", "Те, що ми тренуємо на кожному уроці й у кожній домашці, поки це не стане автоматичним."), ("📅 All feedback", "📅 Усі відгуки"), ("Lesson feedback · ", "Відгук про урок · "),
 ("<h2>Where you are now</h2>", "<h2>Де ви зараз</h2>"), (">You · ", ">Ви · "), (">Goal · ", ">Мета · "), ("<h3>By skill</h3>", "<h3>За навичками</h3>"),
 ("<h2>Your speaking speed</h2>", "<h2>Темп вашого мовлення</h2>"), ("<small>words / min</small>", "<small>слів / хв</small>"),
 ("&lt; 60 slow", "&lt; 60 повільно"), ("140+ fluent", "140+ вільно"), ("your real pace without uh", "реальний темп без «е-е»"), ("total with uh", "загалом з «е-е»"),
 ("uh / um per 100 words · goal", "«е-е» на 100 слів · мета"), ("words / min without uh", "слів / хв без «е-е»"), ("your speaking time (you vs teacher) · goal 60%", "ваш час говоріння (ви і вчитель) · мета 60%"),
 ("Your speaking speed progress", "Ваш прогрес у темпі мовлення"), ("<h2>Better since last time</h2>", "<h2>Краще, ніж минулого разу</h2>"), ("<h2>What you do well</h2>", "<h2>Що вам вдається</h2>"),
 ("<h2>What we did</h2>", "<h2>Що ми робили</h2>"), ("<h2>What to work on</h2>", "<h2>Над чим попрацювати</h2>"),
 ("Patterns that came up several times, not single slips.", "Помилки, які повторювалися кілька разів, а не випадкові."),
 ("<th>Pattern</th><th>You said</th><th>Better</th>", "<th>Що</th><th>Ви сказали</th><th>Краще</th>"),
 ("<h2>Rules card</h2>", "<h2>Картка правил</h2>"), ("Open a rule when you do homework.", "Відкривайте правило, коли робите домашнє завдання."),
 ("<h2>Next lesson</h2>", "<h2>Наступний урок</h2>"), (">Copy prompt<", ">Скопіювати промпт<")]
LCSS = """.lang{position:sticky;top:0;z-index:20;display:flex;justify-content:center;gap:8px;padding:10px 0;margin:-28px -18px 14px;background:rgba(246,247,251,.94);backdrop-filter:blur(6px);border-bottom:1px solid #e3e8f4}
.lang button{display:flex;align-items:center;gap:8px;font:600 16px/1 inherit;font-family:inherit;padding:10px 18px;min-height:44px;border-radius:99px;border:2px solid #c9d7f5;background:#fff;color:#1d2433;cursor:pointer}
.lang button .f{font-size:22px;line-height:1}.lang button.on{background:#4a78e0;border-color:#4a78e0;color:#fff;box-shadow:0 4px 14px rgba(74,120,224,.3)}
[data-l]{display:none}[data-l].on{display:block}"""
def page(L, hist, goal):
    if not L.get("ua"):
        return _page(L, hist, goal)
    en_b, js = _page(L, hist, goal, raw=True)
    U = dict(L); U.update(L["ua"])
    ua_b, _ = _page(U, [dict(h, **h.get("ua", {})) if h is not L else U for h in hist], dict(goal, label=(goal.get("label_ua") or goal["label"])), raw=True)
    for a, b in UA_LABELS: ua_b = ua_b.replace(a, b)
    bar = ('<div class="lang" role="tablist" aria-label="Language"><button type="button" data-set="en" class="on" role="tab"><span class="f">🇬🇧</span>English</button>'
           '<button type="button" data-set="ua" role="tab"><span class="f">🇺🇦</span>Українська</button></div>')
    ljs = """<script>(function(){function set(l){document.querySelectorAll('[data-l]').forEach(e=>e.classList.toggle('on',e.dataset.l===l));document.querySelectorAll('.lang button').forEach(b=>b.classList.toggle('on',b.dataset.set===l));document.documentElement.lang=l==='ua'?'uk':'en';try{localStorage.setItem('fb_lang',l)}catch(e){}document.querySelectorAll('[data-l].on [data-w]').forEach(e=>{e.style.width='0';setTimeout(()=>e.style.width=e.dataset.w+'%',60)})}
document.querySelectorAll('.lang button').forEach(b=>b.onclick=()=>set(b.dataset.set));let l='en';try{l=localStorage.getItem('fb_lang')||'en'}catch(e){}set(l)})()</script>"""
    body = bar + '<div data-l="en" class="on">%s</div><div data-l="ua">%s</div>' % (en_b, ua_b)
    js = js.replace("b.textContent='Copied ✓';setTimeout(()=>b.textContent='Copy prompt',1500)", "const o=b.textContent;b.textContent='✓';setTimeout(()=>b.textContent=o,1500)")
    return ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>Lesson feedback · %s</title><style>%s%s</style></head><body><div class="wrap">%s</div>%s%s%s</body></html>') % (L["datehuman"], CSS, LCSS, body, js, ljs, PINFIX_JS)

import re, calendar, datetime
def strip(x): return re.sub(r"<[^>]+>", "", x)
def points(L):
    if L.get("points"): return L["points"]
    out = []
    for d in L.get("did", [])[:4]:
        m = re.match(r"\s*<b>(.*?)</b>", d)
        out.append(strip(m.group(1)).rstrip(":") if m else strip(d)[:60])
    return out
ICSS = """
.cal{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:16px;margin-top:16px}
.mon{background:#fff;border:1px solid #e6e9f1;border-radius:18px;padding:16px}.mon h3{margin:0 0 10px;font-size:16px}
.dg{display:grid;grid-template-columns:repeat(7,1fr);gap:4px;text-align:center;font-size:13px}
.dg .wd{font-size:11px;color:#8a93a8;font-weight:700;padding-bottom:4px}
.dg>span,.dg>a{display:flex;align-items:center;justify-content:center;aspect-ratio:1;border-radius:10px;color:#9aa4bb}
.dg a{background:#4a78e0;color:#fff;font-weight:800;text-decoration:none;position:relative}.dg a:hover,.dg a:focus{background:#2f5ec4;outline:none}
.dg>span.today{border:2px solid #c9d7f5;color:#1d2433;font-weight:700}
.mon{position:relative}.dg a{position:static}
.tipb{display:block;position:absolute;left:12px;right:12px;bottom:calc(100% - 6px);background:#fff;color:#1d2433;text-align:left;font-weight:500;font-size:13px;line-height:1.45;padding:12px 14px;border-radius:14px;border:1px solid #c9d7f5;opacity:0;pointer-events:none;transition:.15s;z-index:5;box-shadow:0 10px 28px rgba(40,70,140,.16)}
.tipb b{display:block;font-size:14px;margin-bottom:4px;color:#2f5ec4}.tipb ul{margin:0;padding-left:18px}.tipb li{display:list-item}
.dg a:hover .tipb,.dg a:focus .tipb{opacity:1}
.list a{display:block;text-decoration:none;color:inherit}.list .card{transition:.15s}.list .card:hover{border-color:#4a78e0}
.empty{text-align:center;color:#6a7590;padding:30px 10px}
"""
def focus_html(F):
    if not F: return ""
    items = "".join('<div class="fi"><b>%s</b><span>%s</span></div>' % f for f in F)
    return '<div class="card focus"><h2>🎯 Our focus now</h2><p class="muted" style="margin:-4px 0 10px">What we practise in every lesson and every homework until it becomes automatic.</p>%s</div>' % items

def index(lessons, name=""):
    today = datetime.date.today()
    byd = {L["date"]: L for L in lessons}
    if lessons:
        d0 = datetime.date.fromisoformat(lessons[0]["date"]).replace(day=1)
    else:
        d0 = today.replace(day=1)
    months, d = [], d0
    while d <= today.replace(day=1) or (lessons and d <= datetime.date.fromisoformat(lessons[-1]["date"]).replace(day=1)):
        months.append(d); d = (d.replace(day=28) + datetime.timedelta(days=4)).replace(day=1)
    cal = ""
    for m in reversed(months):
        g = "".join('<div class="wd">%s</div>' % w for w in "MTWTFSS")
        for wk in calendar.Calendar(0).monthdatescalendar(m.year, m.month):
            for day in wk:
                if day.month != m.month: g += "<span></span>"; continue
                iso = day.isoformat()
                if iso in byd:
                    L = byd[iso]
                    tip = '<span class="tipb"><b>%s</b><ul>%s</ul></span>' % (H.escape(L["title"]), "".join("<li>%s</li>" % H.escape(p) for p in points(L)))
                    g += '<a href="%s.html" aria-label="%s">%d%s</a>' % (iso, H.escape(L["title"]), day.day, tip)
                else:
                    g += '<span%s>%d</span>' % (' class="today"' if day == today else "", day.day)
        cal += '<div class="mon"><h3>%s %d</h3><div class="dg">%s</div></div>' % (calendar.month_name[m.month], m.year, g)
    lst = "".join('<a href="%s.html"><div class="card"><div class="kick">%s</div><h2 style="margin:4px 0 6px">%s</h2><div class="muted">%s</div></div></a>' % (
        L["date"], L["datehuman"], H.escape(L["title"]), " · ".join(H.escape(p) for p in points(L))) for L in reversed(lessons))
    if not lessons: lst = '<div class="card empty">Your first lesson feedback will appear here after our next lesson.</div>'
    body = ('<nav class="top"><a href="../index.html" style="display:inline-flex;align-items:center;gap:6px;background:#fff;border:1.5px solid #d0d5e2;border-radius:12px;padding:9px 16px;min-height:44px;font-weight:700;text-decoration:none;box-shadow:0 1px 3px rgba(20,30,60,.08)">🏠 My dashboard</a></nav>'
            '<header><div class="kick">Lesson feedback</div><h1>Your lessons</h1><p class="lead">Choose a day in the calendar. Hover over a blue day to see what we did.</p></header>%s'
            '<div class="cal">%s</div><div class="list" style="margin-top:8px">%s</div><footer>Valentyna Hordiienko · Middle Learning Architect</footer>') % (focus_html(lessons[-1].get("focus")) if lessons else "", cal, lst)
    return ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>Lesson feedback</title><style>%s%s</style></head><body><div class="wrap">%s</div>%s</body></html>') % (CSS, ICSS, body, PINFIX_JS)

if __name__ == "__main__":
    st, out = sys.argv[1], sys.argv[2]
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    try: D = importlib.import_module("feedback_" + st)
    except ModuleNotFoundError: D = type("D", (), {"LESSONS": [], "GOAL": None})
    if getattr(D, "LV", None): LV[:] = D.LV  # per-student scale (e.g. A1…B2)
    os.makedirs(out, exist_ok=True)
    for L in D.LESSONS: L.setdefault("focus", getattr(D, "FOCUS", None))
    open(os.path.join(out, "index.html"), "w").write(index(D.LESSONS))
    for L in D.LESSONS: L.setdefault("focus", getattr(D, "FOCUS", None))
    for i, L in enumerate(D.LESSONS):
        open(os.path.join(out, L["date"] + ".html"), "w").write(page(L, D.LESSONS[:i + 1], D.GOAL))
    print("feedback pages:", len(D.LESSONS))
