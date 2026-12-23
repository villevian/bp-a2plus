"""Anna K. (ge-annak): homework after the first lesson (22 Dec) + business collocations practice.
python3 build_annak_hw.py TEMPLATE_HW.html OUTDIR
TEMPLATE_HW.html = any ge-* homework page with the shared engine (e.g. ge-yulia/lessons/hw-2026-12-19.html):
its <style> and the engine part of its <script> are reused; sections and KEY are built here.
Listening audio is made in Google AI Studio only (script in /mnt/project-files/annak/); until the mp3 exists the page shows a note."""
import sys, re, json, html as H

CODE = "f538f9464a6dfca39a8a93d9f7335f33"
tpl = open(sys.argv[1], encoding="utf-8").read()
OUT = sys.argv[2]
CSS = re.search(r"<style>(.*?)</style>", tpl, re.S).group(1)
s0 = tpl.find("<script>\nconst SB_URL")
s1 = tpl.find("\nconst WB6")
ENGINE = tpl[s0 + len("<script>\n"):s1]
ENGINE = re.sub(r'const LESSON=".*?";', 'const LESSON="__LESSON__";', ENGINE, count=1)
ENGINE = re.sub(r'const STUDENT_CODE=.*?;const KEY=\{.*?\};', 'const STUDENT_CODE="__CODE__";const KEY=__KEY__;', ENGINE, count=1, flags=re.S)
assert "__KEY__" in ENGINE and "__LESSON__" in ENGINE
EXTRA_CSS = """.why{display:block;font-size:14px;color:#5b5f66;margin:2px 0 6px}.why i{color:#77787b}
.aunote{max-width:600px;background:#fff7e6;border:1px dashed #f2b631;border-radius:10px;padding:10px 14px;font-size:15px}
details.scr{margin:12px 0;border:1px solid #d6dbe6;border-radius:8px;padding:4px 14px}details.scr summary{cursor:pointer;color:#1f4f8f;font-weight:500;padding:6px 0}
.coll{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin:10px 0}.coll .c{border:1.5px solid #cfe0f5;border-radius:10px;padding:10px 14px;background:#f8fbff}
.coll .c h4{margin:0 0 6px;color:#1f4f8f;font-weight:600;font-size:15px}.coll .c div{margin:5px 0;font-size:15.5px}.coll .c em{font-style:normal;color:#77787b;font-size:13.5px;display:block}
.flip{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:10px;margin:10px 0}.flip button{min-height:86px;border:1.5px solid #2f6db5;border-radius:10px;background:#fff;color:#1f4f8f;font:500 16px "Fira Sans",system-ui,sans-serif;cursor:pointer;padding:10px}
.flip button.on{background:#e7f0fb;color:#231f20;font-weight:400}"""

KEY = {}
def esc(s): return s
def ins(n, txt, bloom): return '<p class="ins"><b class="x">%s</b>%s<span class="bl">%s</span></p>' % (n, txt, bloom)
def ex0(txt, ans): return '<div class="row ex0"><span class="w">0</span><span class="lab">Example</span>%s <span class="ex0a">→ %s</span></div>' % (txt, ans)
def fb(k): return '<span class="fb" id="fb_%s"><span class="h"></span></span>' % k
def sel(k, opts, ans, w=200):
    KEY[k] = ans if isinstance(ans, list) else [ans]
    return '<select class="g" data-k="%s" style="width:%dpx;max-width:100%%"><option value="">—</option>%s</select>%s' % (k, w, "".join("<option>%s</option>" % o for o in opts), fb(k))
def inp(k, ans, w=130):
    KEY[k] = ans if isinstance(ans, list) else [ans]
    return '<input class="g" data-k="%s" style="width:%dpx;max-width:100%%" autocomplete="off">%s' % (k, w, fb(k))
def row(n, body): return '<div class="row"><span class="w">%s</span>%s</div>' % (n, body)
def ctl(p): return '<div class="ctl"><button class="btn" onclick="chkSet(\'%s\')">Check</button><span class="res" id="r_%s"></span></div>' % (p, p)
def rule(title, body): return '<details class="rule"><summary>📘 Відкрий, подивись правило · %s</summary><div class="rb">%s</div></details>' % (title, body)
def match(p, pairs, w=420):
    opts = sorted(m for _, m in pairs)
    return "".join(row(i, '<b style="display:inline-block;min-width:250px">%s</b>%s' % (a, sel("%s_%d" % (p, i), opts, m, w))) for i, (a, m) in enumerate(pairs, 1)) + ctl(p)
def mistakes(p, items, ex=None):
    h = ""
    if ex:
        h += ex0('<span style="text-decoration:line-through;color:#b03a2e">%s</span>' % ex[0], "<b>%s</b>" % ex[1]) + '<div class="why" style="margin-left:52px">🇺🇦 %s <i>🇬🇧 %s</i></div>' % (ex[2], ex[3])
    for i, (bad, ans, ua, en) in enumerate(items, 1):
        k = "%s_%d" % (p, i); KEY[k] = ans
        h += row(i, '<span style="color:#b03a2e">%s</span><span class="why">🇺🇦 %s <i>🇬🇧 %s</i></span><input class="g" data-k="%s" style="width:560px;max-width:100%%" autocomplete="off">%s' % (bad, ua, en, k, fb(k)))
    return h + ctl(p)
def writing(k, n, task, chips, ph, model, lines=(6, 10), need=6):
    js = "const WB_%s=%s;function wc_%s(){const v=(document.querySelector('[data-k=%s]').value||'').toLowerCase().replace(/’/g,\"'\");const n=v.split('\\n').filter(x=>x.trim()).length;const u=WB_%s.filter(x=>v.includes(x)).length;document.getElementById('wc_%s').textContent=n+' lines (%d–%d) · '+u+' phrases from the box (%d+)'+(n>=%d&&u>=%d?' ✓ Great!':'')}document.querySelector('[data-k=%s]').addEventListener('input',wc_%s);" % (
        k, json.dumps([c.lower().split(" / ")[0].replace("…", "").replace(" + -ing", "").replace("’", "'").strip() for c in chips if len(c) > 6]), k, k, k, k, lines[0], lines[1], need, lines[0], need, k, k)
    WJS.append(("wc_%s" % k, js))
    return (ins(n, task, "create") + '<div class="chips">%s</div>' % "".join("<span>%s</span>" % c for c in chips) +
            '<textarea class="g" data-k="%s" placeholder="%s" style="min-height:220px"></textarea><div class="hint" id="wc_%s"></div>' % (k, H.escape(ph), k) +
            '<button class="btn l" onclick="model(\'m%s\')" style="margin-top:6px">Compare with a model answer</button><div class="model" id="m%s">%s</div>' % (k, k, H.escape(model)))
def listening(n, title, mp3, script_lines, mins="about 2 minutes"):
    scr = "".join("<div><b>%s:</b> %s</div>" % (w, t) for w, t in script_lines)
    return ('<div style="margin:10px 0 14px"><b>🎧 %s</b> <span class="hint">(%s)</span><br>'
            '<audio class="au" controls preload="none" style="width:100%%;max-width:560px;display:none" src="audio/%s"></audio>'
            '<div class="aunote" style="display:none">🎧 The audio for this dialogue is coming very soon. Do the other exercises first and come back to this one later. Please don’t read the script before you listen.</div></div>' % (title, mins, mp3),
            '<details class="scr"><summary>📄 Script: open only after you have listened</summary>%s</details>' % scr)
def speaking(n, qs, check):
    return (ins(n, "Voice message (1–2 minutes). Choose ONE question and send your answer to your teacher in our Telegram chat.", "evaluate") +
            '<div class="spk"><h4>🗣 Choose one</h4><ol>%s</ol></div><div class="up"><h4>Checklist</h4><ul>%s</ul></div>' % ("".join("<li>%s</li>" % q for q in qs), "".join("<li>%s</li>" % c for c in check)) +
            '<textarea class="g" data-k="v_self" placeholder="Mistakes I noticed when I listened to my message:" style="min-height:60px"></textarea>'
            '<div style="margin-top:22px"><div class="selfa"><div class="l">Self-assessment</div><div class="r">How confident are you with today’s phrases? 0 = I need more practice, 5 = I can use them in a real call.'
            '<div class="score" id="score">%s</div><textarea class="g" data-k="q" placeholder="Questions for your teacher (optional)" style="min-height:60px"></textarea></div></div></div>' % "".join('<button data-v="%d">%d</button>' % (i, i) for i in range(6)))

WJS = []
def page(title, tag, outcome, vocab, secs, lesson, foot, desc):
    global KEY
    nav = "".join('<button data-s="s%d"%s>%d</button>' % (i, ' class="on"' if i == 1 else "", i) for i in range(1, len(secs) + 1))
    body = "".join('<section id="s%d" class="sec%s">%s</section>' % (i, " on" if i == 1 else "", s) for i, s in enumerate(secs, 1))
    eng = ENGINE.replace("__LESSON__", lesson).replace("__CODE__", CODE).replace("__KEY__", json.dumps(KEY, ensure_ascii=False))
    aujs = """document.querySelectorAll('audio.au').forEach(a=>{const n=a.parentElement.querySelector('.aunote');fetch(a.getAttribute('src'),{method:'HEAD'}).then(r=>{if(r.ok)a.style.display='block';else n.style.display='block'}).catch(()=>{n.style.display='block'})});
document.querySelectorAll('.flip button').forEach(b=>b.onclick=()=>{const on=b.classList.toggle('on');b.innerHTML=on?b.dataset.b:b.dataset.a});"""
    wjs = "".join(j for _, j in WJS) + "window.afterFill=function(){%s};window.afterFill();" % "".join("%s();" % f for f, _ in WJS)
    html = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>%s</title><meta name="claude:search" content="%s"><link href="https://fonts.googleapis.com/css2?family=Fira+Sans:ital,wght@0,300;0,400;0,500;0,600;1,300&display=swap" rel="stylesheet"><style>%s%s</style></head><body>'
            '<header><div class="n">%s</div><h1>%s</h1><div class="tag">%s</div></header><div class="out1"><b>Lesson outcome</b><span>%s</span></div>'
            '<div class="wrap">%s<div class="top"><a href="../index.html">← My lessons</a><div class="bar"><span class="st" id="st">Loading…</span></div></div>'
            '<div class="tcom" id="tcom"><b>💬 Teacher’s comment</b><div id="tcomt"></div></div><nav>%s</nav><main>%s'
            '<div class="ctl" style="margin-top:26px"><button class="btn" id="submit">Send to my teacher</button><span class="st" id="st2"></span></div>'
            '<div class="done" id="done">✓ Sent to your teacher. You can still change your answers: they save automatically.</div></main></div>'
            '<footer>%s Valentyna Hordiienko · Middle Learning Architect</footer><script>\n%s\n%s\n%s\nstart();\n</script></body></html>') % (
        title, desc, CSS, EXTRA_CSS, title.split(" ")[0], title, tag, outcome, vocab, nav, body, foot, eng, aujs, wjs)
    KEY = {}; WJS.clear()
    return html

def vocab_box(groups, date="22 December"):
    return '<details class="voc"><summary>📖 Words from our lesson on %s: click to hide / show</summary><div class="vgs">%s</div></details>' % (date, "".join(
        '<div class="vg"><h4>%s</h4>%s</div>' % (h, "".join('<span>%s <em class="tr">— %s</em></span>' % w for w in ws)) for h, ws in groups))

VOC = [("Work & partners", [("on a daily basis", "щодня"), ("handle an urgent issue", "вирішити термінове питання"), ("keep someone in the loop", "тримати в курсі"), ("meet in person / face to face", "зустрітися наживо"), ("an invitation from a partner", "запрошення від партнера")]),
       ("Risks & plans", [("mitigate the risk", "знизити ризик"), ("mitigate the impact of …", "пом’якшити вплив …"), ("from point A to point B", "з точки А в точку Б"), ("build a plan", "скласти план"), ("build something into your routine", "вбудувати в розпорядок")]),
       ("Learning & talking", [("keep up my English", "підтримувати англійську"), ("revisit a topic", "повернутися до теми"), ("deep dive into", "глибоко зануритися в"), ("no fluff", "без води"), ("explain something to someone", "пояснити щось комусь")]),
       ("Everyday", [("every day feels like Groundhog Day", "кожен день — день бабака"), ("sweet and sour sauce", "кисло-солодкий соус"), ("I like cooking …", "я люблю готувати …")])]

GOOD = ('<div class="good"><h4>🌟 What you said really well on Tuesday</h4><i>I have team members who build sites.</i> · <i>Sometimes it really depends on the accent.</i> · '
        '<i>My second job allows me to visit different cities.</i> · <i>I’m not sure if it’s called that in English.</i><br>A relative clause, the right preposition, <i>allow + to</i> and a polite indirect question. Keep these and reuse them in exercises 6 and 7.</div>')

# ---------- HOMEWORK ----------
L1 = [("Lauren", "Hi Tyler! Thanks for jumping on the call. I know it’s late in Madrid."),
      ("Tyler", "No worries. As usual, the day was crazy, so I’m happy to talk to a friendly face."),
      ("Lauren", "I’ll keep it short, no fluff. The new site for your team won’t be ready on Friday. Our designer was sick for three days."),
      ("Tyler", "Okay… that’s not great. Our marketing campaign starts on Monday."),
      ("Lauren", "I know. That’s why I’m calling you now and not on Friday. I want to mitigate the impact of the delay on your campaign."),
      ("Tyler", "I appreciate that. So what’s the plan?"),
      ("Lauren", "We can launch a simple version on Friday: the main page and the contact form. The rest goes live on Wednesday. That way we mitigate the risk of a bad start."),
      ("Tyler", "That works for me. Can you keep me in the loop on a daily basis? A short message in Slack is enough."),
      ("Lauren", "Of course. I’ll send you an update every evening, and I’ll follow up on the payment question with our finance team tomorrow."),
      ("Tyler", "Perfect. You know, you usually explain things so clearly. Thanks for not hiding the problem."),
      ("Lauren", "Thanks! I’ve worked with partners for six years, and I’ve learned one thing: bad news gets worse with time."),
      ("Tyler", "Ha! True. By the way, did you get our invitation? We’d love to meet you in person in April."),
      ("Lauren", "I did! I’m really excited. Online calls are great, but sometimes every day feels like Groundhog Day: call, message, call."),
      ("Tyler", "So come to Madrid. We’ll build a plan for the next year together, and then I’ll take you to the best tapas bar in the city."),
      ("Lauren", "Deal. And I’ll bring a plan from point A to point B, so the meeting has a clear direction."),
      ("Tyler", "Great. Talk tomorrow, then.")]

hw_secs = []
hw_secs.append('<div class="bsec">Vocabulary <span class="sub">phrases from our first lesson</span></div>' + GOOD +
    ins(1, "Match the phrase with its meaning.", "remember") + ex0('<b style="display:inline-block;min-width:250px">on a daily basis</b>', "every day") +
    match("v1", [("mitigate the risk", "make a possible problem smaller in advance"), ("mitigate the impact of a delay", "make the bad effect of a delay softer"),
                 ("keep someone in the loop", "regularly tell someone what is happening"), ("human-in-the-loop", "a person checks everything AI does"),
                 ("from point A to point B", "the clear way from where you are to your goal"), ("revisit a topic", "come back to a topic and repeat it"),
                 ("keep up my English", "practise regularly so I don’t lose my level"), ("no fluff", "only what matters, nothing extra"),
                 ("every day feels like Groundhog Day", "every day is exactly the same"), ("meet in person", "see each other face to face, not online")]))

art = [("I’m ____ team lead in ____ international IT company.", "a", "an"), ("It was ____ really intense day.", "a"), ("We have ____ new partners from Spain.", "–"),
       ("Next spring I’m going on ____ business trip.", "a"), ("She works as ____ coach.", "a"), ("____ partners usually call me in the morning.", "–"),
       ("I need ____ hour to prepare the report.", "an"), ("____ training I did last year was really useful.", "The"), ("I want to explain it in ____ different way.", "a")]
rows2 = ""
for i, a in enumerate(art, 1):
    s = a[0]
    parts = s.split("____")
    b = parts[0]
    for j, ans in enumerate(a[1:]):
        k = "a2_%d%s" % (i, "abc"[j] if len(a) > 2 else "")
        b += sel(k, ["a", "an", "the", "The", "–"] if ans == "The" else ["a", "an", "the", "–"], ans, 80) + parts[j + 1]
    rows2 += row(i, b)
hw_secs.append('<div class="bsec">Grammar <span class="sub">a / an / the / no article</span></div>' +
    rule("a / an / no article", "<b>a / an</b> — одна злічувана річ або професія: <i>I’m <b>a</b> team lead. It was <b>an</b> intense day.</i><br>"
         "<b>an</b> — перед голосним <i>звуком</i>: <i>an international company, an hour</i> (h не читається).<br>"
         "<b>без артикля (–)</b> — множина або загальна ідея: <i>Partners call me every day. Training is important.</i><br>"
         "<b>the</b> — конкретна річ, про яку ми вже знаємо: <i><b>The</b> training I did last year…</i><br>"
         "<span class=\"hint\">EN: a / an = one countable thing or a job; an before a vowel sound; no article for plurals and general ideas; the = a specific thing we both know.</span><br>"
         "⚠️ Українська не має артиклів, тому у швидкому мовленні вони «зникають». Перевіряй перед професією та «одним чимось».") +
    ins(2, "Choose <b>a</b>, <b>an</b>, <b>the</b> or <b>–</b> (no article).", "apply") + ex0("I’m ____ coach and business trainer.", "<b>a</b>") + rows2 + ctl("a2"))

g3 = [("I ____ speak really fast, especially when there is an urgent issue.", ["usually", "as usual"], "usually"),
      ("____, the meeting with the finance team started late. Nothing new!", ["Usually", "As usual"], "As usual"),
      ("I ____ English many times: at school, at university and on courses.", ["learned", "’ve studied"], "’ve studied"),
      ("The course lasted four months, and then I ____ another one.", ["bought", "buy", "’ve bought"], "bought"),
      ("This year I ____ my English, so I’m a bit rusty.", ["didn’t keep up", "haven’t kept up"], "haven’t kept up"),
      ("I like ____ chicken in sweet and sour sauce.", ["cook", "cooking"], "cooking"),
      ("I want to build ____ sentences.", ["more better", "better"], "better"),
      ("Could you explain ____ how the new process works?", ["me", "to me"], "to me"),
      ("I tried to deep dive ____ this topic.", ["into", "within", "in"], "into"),
      ("Now I also coach people ____ my organization.", ["extent of", "outside", "out"], "outside")]
hw_secs.append('<div class="bsec">Grammar <span class="sub">your patterns from Tuesday</span></div>' +
    rule("usually / as usual · past or present perfect · like + -ing", "<b>1. usually ≠ as usual.</b> <i>I <b>usually</b> speak fast.</i> = зазвичай, більшість часу. <i><b>As usual</b>, the call started late.</i> = як завжди, в одній ситуації.<br>"
         "<span class=\"hint\">EN: usually = most of the time; as usual = the same as always, about one situation.</span><br><br>"
         "<b>2. Past simple чи present perfect.</b> Закінчений момент (then, last year, at university) → past simple: <i>Then I <b>bought</b> another course.</i> "
         "Досвід без часу або «до сьогодні» (this year, many times) → present perfect: <i>I’<b>ve studied</b> English many times. I <b>haven’t kept up</b> my English this year.</i><br>"
         "<span class=\"hint\">EN: finished time → past simple; life experience or a period up to now → present perfect.</span><br><br>"
         "<b>3. like + -ing:</b> <i>I like <b>cooking</b>.</i> · <b>better</b> без more. · <b>explain to</b> someone · <b>deep dive into</b> · <b>outside</b> my organization.<br>"
         "<span class=\"hint\">EN: like + -ing; better already means more good; explain something to someone.</span>") +
    ins(3, "Choose the correct option.", "apply") + ex0("It depends ____ the accent. (on / from)", "<b>on</b>") +
    "".join(row(i, s.replace("____", sel("g3_%d" % i, o, a, 160))) for i, (s, o, a) in enumerate(g3, 1)) + ctl("g3"))

M = [("It was really intensive day.", ["It was a really intense day", "It was a really intensive day", "It was a very intense day"], "Один день — злічуване, потрібен a; про напружений день кажуть intense.", "One day is countable, so we need a; a busy, stressful day is intense."),
     ("I am team lead at international company.", ["I'm a team lead at an international company", "I am a team lead at an international company"], "Професія → a; international починається з голосного звуку → an.", "A job takes a; international starts with a vowel sound, so an."),
     ("I speak, as usual, really quick.", ["I usually speak really fast", "I usually speak really quickly", "I usually speak very fast", "I usually speak very quickly"], "Зазвичай = usually; як говорю — прислівник fast / quickly.", "Most of the time = usually; how you speak needs an adverb: fast or quickly."),
     ("I learned English a lot of times.", ["I've studied English many times", "I have studied English many times", "I've learned English many times", "I have learned English many times", "I've studied English lots of times", "I've studied English a lot of times"], "Досвід без конкретного часу → present perfect; many times звучить природніше.", "Life experience with no time given takes the present perfect."),
     ("Then I buy a next course.", ["Then I bought another course", "Then I bought the next course"], "Історія в минулому → bought; «ще один» = another.", "The story is in the past, so bought; one more = another."),
     ("This year I don't support my English.", ["This year I haven't kept up my English", "I haven't kept up my English this year", "This year I haven't practised my English", "I haven't practised my English this year", "This year I haven't maintained my English", "I haven't maintained my English this year"], "Support — калька з «підтримувати»; кажемо keep up. This year → present perfect.", "Support is a word-for-word translation; we say keep up. This year (up to now) takes the present perfect."),
     ("I want to create more better sentences.", ["I want to build better sentences", "I want to create better sentences", "I want to make better sentences", "I want to build stronger sentences"], "Better вже означає «кращий», more не потрібне.", "Better already means more good, so no more."),
     ("I like cook chicken.", ["I like cooking chicken", "I like to cook chicken"], "Після like — дієслово з -ing або з to.", "After like, the verb takes -ing or to."),
     ("Someone who can explain me this topic.", ["Someone who can explain this topic to me", "Someone who can explain it to me"], "Explain завжди з to: explain something to someone.", "Explain always takes to: explain something to someone."),
     ("I tried to deep dive within this topic.", ["I tried to deep dive into this topic", "I tried to take a deep dive into this topic"], "Deep dive into — сталий прийменник.", "Deep dive always goes with into."),
     ("Now I do it extent of my organization.", ["Now I do it outside my organization", "Now I also do it outside my organization", "Now I do it outside of my organization", "Now I do it outside the organization"], "Поза компанією = outside my organization.", "Not inside your company = outside your organization."),
     ("I work with owners of business.", ["I work with business owners"], "Англійською іменник-означення стоїть перед словом: business owners.", "In English the describing noun goes first: business owners.")]
hw_secs.append('<div class="bsec">Work with your mistakes <span class="sub">real sentences from our lesson</span></div>' +
    ins(4, "Rewrite each sentence correctly. The note under each one tells you why it’s a mistake.", "analyse") +
    mistakes("m4", [(b, a, u, e) for b, a, u, e in M], ex=("It depends from the accent.", "It depends on the accent.", "Depend завжди з on (не from).", "Depend always goes with on, not from.")))

lis_top, lis_scr = listening(5, "A delay, a plan and an invitation to Madrid", "hw-22-madrid-call.mp3", L1)
lA = [("Why is Lauren calling Tyler?", ["The new site won’t be ready on Friday.", "She wants to cancel the project.", "She needs a new designer."], "The new site won’t be ready on Friday."),
      ("Why is the delay a problem for Tyler?", ["His marketing campaign starts on Monday.", "His boss is angry.", "He is going on holiday."], "His marketing campaign starts on Monday."),
      ("What does Lauren suggest?", ["A simple version on Friday, the rest on Wednesday.", "Moving everything to next month.", "Asking another company."], "A simple version on Friday, the rest on Wednesday."),
      ("How will Lauren keep Tyler in the loop?", ["A short Slack message every evening.", "A long report every Friday.", "A call every morning."], "A short Slack message every evening."),
      ("What does Tyler like about Lauren?", ["She explains things clearly and doesn’t hide problems.", "She always says yes.", "She speaks Spanish."], "She explains things clearly and doesn’t hide problems."),
      ("What will they do in Madrid?", ["Build a plan for next year and go to a tapas bar.", "Sign a new contract.", "Hire new people."], "Build a plan for next year and go to a tapas bar.")]
lB = [("I’ll keep it short, no ____.", "fluff"), ("I want to mitigate the ____ of the delay on your campaign.", "impact"), ("That way we mitigate the ____ of a bad start.", "risk"),
      ("Can you keep me in the ____ on a daily basis?", "loop"), ("I’ll follow ____ on the payment question.", "up"), ("You ____ explain things so clearly.", "usually"),
      ("I’ve ____ with partners for six years.", "worked"), ("We’d love to meet you in ____ in April.", "person"), ("Sometimes every day feels like Groundhog ____.", "Day"),
      ("I’ll bring a plan from point A to point ____.", "B")]
hw_secs.append('<div class="bsec">Listening <span class="sub">Lauren and Tyler</span></div>' + lis_top +
    ins("5A", "Listen once and choose.", "understand") + "".join(row(i, q + "<br>" + sel("l5_%d" % i, o, a, 460)) for i, (q, o, a) in enumerate(lA, 1)) + ctl("l5") +
    ins("5B", "Listen again and write the missing word. <b>No word box</b>: trust your ears.", "remember") + ex0("Thanks for jumping on the ____.", "<b>call</b>") +
    "".join(row(i, s.replace("____", inp("f5_%d" % i, a))) for i, (s, a) in enumerate(lB, 1)) + ctl("f5") +
    ins("5C", "Think and answer in 2–3 sentences: Lauren called before Friday, not on Friday. Why was that a good decision? Would you do the same with your partners? Why / why not?", "evaluate") +
    '<textarea class="g" data-k="l5_think" placeholder="I think Lauren…" style="min-height:90px"></textarea>' + lis_scr)

hw_secs.append('<div class="bsec wr">Writing</div>' + writing("w6", 6,
    "Slack messages (6–10 messages). A partner abroad writes to you: an important task will be late because of a problem on your side. Write the chat: you and your partner. Explain the problem, offer a plan, promise to keep them in the loop. Use at least 6 phrases from the box. (We practise Slack, not emails.)",
    ["mitigate the risk", "mitigate the impact of", "keep you in the loop", "on a daily basis", "handle an urgent issue", "follow up on", "no fluff", "from point A to point B", "meet in person", "a / an", "usually", "explain to"],
    "Partner: Hi! Any news about the release?\nMe: Hi! …",
    "Partner: Hi! Any news about the release?\nMe: Hi Carlos! Short update, no fluff: the release will be two days late. Our developer is sick.\nPartner: Hmm. Our clients are waiting for it.\nMe: I know, and I’m sorry. To mitigate the impact of the delay, we can give you a test version tomorrow.\nPartner: That helps. When will the full version be ready?\nMe: On Thursday. I usually don’t promise dates I’m not sure about, but this one is safe.\nPartner: Okay. Please keep me in the loop.\nMe: Of course. I’ll update you on a daily basis, and I’ll follow up on the invoice with our finance team today.\nPartner: Great, thanks for being so clear.\nMe: Thanks for understanding! Let’s also discuss the next steps when we meet in person in April.",
    lines=(6, 10)))

hw_secs.append('<div class="bsec">Speaking</div>' + speaking(7, [
    "Tell me about an urgent situation at work: what happened, how you handled it and how you kept everyone in the loop.",
    "Your English story: what you have done before, what didn’t work, and what you need now to get from point A to point B.",
    "Your coaching work: what kind of goals people bring to you, and how you help them build these goals into their routine."],
    ["Use 5+ phrases from this homework.", "Check <b>a / an</b> before a job or one thing: <i>a team lead, a coach, an urgent issue</i>.", "<i>usually</i> for most of the time; past simple for finished moments, present perfect for experience.",
     "Instead of <i>uh</i>: <i>Let me put it this way… · The thing is…</i> Use at least two.", "Listen once before you send it and write down any mistakes you hear."]))

open(OUT + "/lessons/hw-2026-12-22.html", "w", encoding="utf-8").write(page(
    "📝 Homework · First lesson", "B1+ · 22 DEC", "Reuse the phrases from our first lesson, fix the patterns that came up when you spoke fast, and practise a real partner situation: bad news, a plan and keeping people in the loop.",
    vocab_box(VOC), hw_secs, "GE Anna K 22 Dec: homework", "Homework from our first lesson on 22 December. Audio: dialogue voiced with Google AI Studio; the people are invented.",
    "An interactive English homework page for a B1+ team lead: matching business phrases, articles, usually or as usual, past or present perfect, correcting her own mistakes with explanations in Ukrainian and English, a listening dialogue about a project delay, Slack messages and a voice message."))

# ---------- PRACTICE: business collocations ----------
GROUPS = [("⚡ Urgent issues", [("handle an urgent issue", "вирішити термінове питання", "I need to handle an urgent issue with the payment."), ("deal with a problem", "розібратися з проблемою", "Let me deal with it today."), ("escalate an issue", "передати питання вище", "If it’s not fixed by noon, I’ll escalate the issue."), ("a quick fix", "швидке рішення", "This is only a quick fix, not a real solution.")]),
          ("🛡 Risks", [("mitigate the risk", "знизити ризик", "We test early to mitigate the risk."), ("mitigate the impact of …", "пом’якшити вплив …", "How can we mitigate the impact of the delay?"), ("a high / low risk", "високий / низький ризик", "It’s a low risk, but let’s watch it."), ("take a risk", "ризикнути", "I don’t want to take that risk before the launch.")]),
          ("📣 Updates", [("keep someone in the loop", "тримати в курсі", "Please keep me in the loop."), ("follow up on …", "повернутися до …, нагадати", "I’ll follow up on the invoice tomorrow."), ("give a quick update", "коротко оновити інформацію", "Let me give you a quick update."), ("on a daily basis", "щодня", "We sync on a daily basis.")]),
          ("🤝 Agreements", [("reach an agreement", "дійти згоди", "We reached an agreement on the price."), ("meet a deadline", "вкластися в дедлайн", "We can’t meet the Friday deadline."), ("push back a deadline", "перенести дедлайн", "Can we push back the deadline to Wednesday?"), ("make a compromise", "піти на компроміс", "Let’s make a compromise: a simple version first.")]),
          ("🎯 Goals & coaching", [("set a goal", "поставити ціль", "Let’s set one clear goal for the quarter."), ("build a plan", "скласти план", "We built a plan for next year."), ("build something into your routine", "вбудувати в розпорядок", "Build ten minutes of English into your routine."), ("keep track of progress", "відстежувати прогрес", "How do you keep track of your progress?")]),
          ("💬 Meetings", [("run a meeting", "вести зустріч", "I run a meeting with partners every Monday."), ("get straight to the point", "одразу до суті", "Let’s get straight to the point."), ("meet in person", "зустрітися наживо", "We meet in person twice a year."), ("be on the same page", "однаково розуміти ситуацію", "Just to make sure we’re on the same page…")])]
coll = '<div class="coll">' + "".join('<div class="c"><h4>%s</h4>%s</div>' % (h, "".join("<div><b>%s</b> <em>%s · <i>%s</i></em></div>" % w for w in ws)) for h, ws in GROUPS) + "</div>"
flips = [("знизити ризик", "mitigate the risk"), ("тримати мене в курсі", "keep me in the loop"), ("вкластися в дедлайн", "meet a deadline"), ("перенести дедлайн", "push back a deadline"), ("дійти згоди", "reach an agreement"),
         ("нагадати про рахунок", "follow up on the invoice"), ("одразу до суті", "get straight to the point"), ("вирішити термінове питання", "handle an urgent issue"), ("однаково розуміти ситуацію", "be on the same page"), ("відстежувати прогрес", "keep track of progress")]
flip = '<div class="flip">' + "".join('<button type="button" data-a="%s" data-b="%s">%s</button>' % (H.escape(a), H.escape(b), a) for a, b in flips) + "</div>"
pr_secs = []
pr_secs.append('<div class="bsec">Collocations <span class="sub">your work phrases</span></div>' +
    '<p class="ins"><b class="x">1</b>Read the phrases. Say each example aloud twice. Then tap the cards: say the English phrase first, then check.<span class="bl">remember</span></p>' + coll +
    '<p class="hint">Tip: a collocation is a pair of words that people always use together. <i>mitigate</i> + <i>risk</i>, <i>meet</i> + <i>a deadline</i>. Learn the pair, not the single word.</p>' + flip)
verbs = [("____ an urgent issue", "handle"), ("____ the risk", "mitigate"), ("____ me in the loop", "keep"), ("____ an agreement", "reach"), ("____ a deadline (do it on time)", "meet"),
         ("____ back a deadline", "push"), ("____ up on the invoice", "follow"), ("____ a meeting", "run"), ("____ a plan", "build"), ("____ track of progress", "keep")]
vopts = sorted(set(v for _, v in verbs))
pr_secs.append('<div class="bsec">Verb + noun <span class="sub">which verb?</span></div>' + ins(2, "Choose the verb that goes with the noun.", "remember") + ex0("____ a goal", "<b>set</b>") +
    "".join(row(i, s.replace("____", sel("c2_%d" % i, vopts, a, 130))) for i, (s, a) in enumerate(verbs, 1)) + ctl("c2"))
up = [("We need to make the risk smaller.", "mitigate the risk", ["mitigate the risk", "keep track of progress", "reach an agreement"]),
      ("Please tell me what’s happening.", "keep me in the loop", ["keep me in the loop", "push back a deadline", "run a meeting"]),
      ("I’ll ask about the invoice again tomorrow.", "follow up on the invoice", ["follow up on the invoice", "escalate the invoice", "meet the invoice"]),
      ("We agreed on the price.", "reached an agreement on", ["reached an agreement on", "took a risk on", "built a plan on"]),
      ("We can’t finish it by Friday.", "meet the Friday deadline", ["meet the Friday deadline", "set the Friday deadline", "handle the Friday deadline"]),
      ("Let’s not talk around it. What is the problem?", "get straight to the point", ["get straight to the point", "be on the same page", "deal with a quick fix"]),
      ("Can we move the deadline to later?", "push back the deadline", ["push back the deadline", "mitigate the deadline", "follow up the deadline"]),
      ("Do we understand the situation in the same way?", "Are we on the same page", ["Are we on the same page", "Are we in the loop", "Are we straight to the point"])]
pr_secs.append('<div class="bsec">Say it stronger <span class="sub">B1 → B2+</span></div>' + ins(3, "You say the simple version. Choose the stronger, more precise phrase.", "apply") +
    ex0("I need to solve an urgent problem.", "<b>handle an urgent issue</b>") + "".join(row(i, "<i>%s</i><br>%s" % (s, sel("u3_%d" % i, sorted(o), a, 300))) for i, (s, a, o) in enumerate(up, 1)) + ctl("u3"))
gaps = [("Hi Tyler, a quick update: we can’t ____ the Friday deadline.", "meet"), ("To ____ the impact on your campaign, we’ll launch a simple version first.", "mitigate"),
        ("I’ll keep you in the ____ on a daily basis.", "loop"), ("I’ll follow ____ on the payment with our finance team.", "up"), ("If it’s not fixed by Monday, I’ll ____ the issue to my manager.", "escalate"),
        ("Let’s ____ a compromise: the main page on Friday, the rest on Wednesday.", "make"), ("Just to make sure we’re on the same ____: the price stays the same, right?", "page"),
        ("Great, so we’ve ____ an agreement. Thanks!", "reached")]
pr_secs.append('<div class="bsec">In a real chat <span class="sub">Slack messages</span></div>' + ins(4, "Complete the Slack messages to a partner. Write one word. No word box.", "apply") +
    ex0("Let me give you a quick ____.", "<b>update</b>") + "".join(row(i, s.replace("____", inp("s4_%d" % i, a))) for i, (s, a) in enumerate(gaps, 1)) + ctl("s4"))
pr_secs.append('<div class="bsec">Speaking <span class="sub">role-plays for our lesson</span></div>' +
    '<p class="ins"><b class="x">5</b>Prepare 2 of these situations. Say them aloud at home (1 minute each). In the lesson we play them together: I am your partner.<span class="bl">create</span></p>'
    '<div class="spk"><h4>🗣 Situations</h4><ol><li><b>Bad news early.</b> A task for a partner will be three days late. Call them, explain the reason, offer a plan and promise updates. <i>meet a deadline, mitigate the impact of, keep you in the loop</i></li>'
    '<li><b>The partner wants more.</b> Your partner asks for two extra pages for the same price. Say no politely and offer a compromise. <i>make a compromise, reach an agreement, be on the same page</i></li>'
    '<li><b>Planning the trip to Spain.</b> Agree with your partner what you will do in the week in person: meetings, a strategy session, dinner. <i>meet in person, build a plan, set a goal, run a meeting</i></li>'
    '<li><b>Coaching a team lead.</b> A young team lead is always late with reports. Ask questions and help them build a habit. <i>set a goal, build something into your routine, keep track of progress</i></li></ol></div>'
    '<textarea class="g" data-k="r5_notes" placeholder="My notes for the role-plays (key phrases, not full sentences):" style="min-height:120px"></textarea>')
open(OUT + "/lessons/practice-collocations.html", "w", encoding="utf-8").write(page(
    "💼 Business collocations · Practice", "B1+ → B2", "Use precise work phrases for urgent issues, risks, updates, agreements, goals and meetings, so the right word comes as fast as you speak.",
    "", pr_secs, "GE Anna K: business collocations practice", "Practice materials for our lessons.",
    "An interactive practice page of business collocations for a team lead who talks to international partners: phrases by situation with Ukrainian translations, flip cards, verb and noun matching, stronger phrase choices, Slack message gaps and role-plays."))
print("ok", OUT)
