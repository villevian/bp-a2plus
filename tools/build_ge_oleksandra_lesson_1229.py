"""Oleksandra · lesson 29.12 (60 min, 1:1, B1+ → B2, General + PM English, no coursebook).
Usage: build_ge_oleksandra_lesson_1229.py OUTDIR CODE  →  OUTDIR/lesson-2026-12-29.html
Plan (Vale's rule 28.12: a lesson revisits the homework with NEW, livelier tasks, never the same structure):
 1 Small talk warm-up (5) · 2 Project rescue: PM phrases from the starter pack in decisions, not matching (12) ·
 3 Fix the teacher's story: her 22.12 patterns hidden in a story (8) · 4 NEW: introducing yourself at work, a kick-off
 call typed out (15) · 5 Keep the conversation going (8) · 6 Speaking: role-play kick-off call (12).
No listening (no AI Studio audio tonight), no coursebook, everything typed. American names only, never the student."""
import sys, os, json, re
from bp_page import fb, sel, inp, ta, ctl, SELF, tagged

OUTDIR = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
os.makedirs(OUTDIR, exist_ok=True)
K, WHY = {}, {}
L = "abcdefghij"
def X(n, l=""): return '<b class="x">%s</b><b>%s</b> ' % (n, l)
def GUIDE(t): return '<div class="card" style="background:#f4f6ff;border-left:4px solid #5b5fc7;margin:6px 0 14px;font-size:16.5px">🧭 %s</div>' % t
def V(*xs):
    out = []
    for x in xs:
        for y in (x, x.replace(",", "")):
            out += [y, y.replace("’", "'"), y.replace("'", "’")]
    return list(dict.fromkeys(out))
def combos(fmt, **parts):
    import itertools
    keys = list(parts)
    return V(*[fmt.format(**dict(zip(keys, vals))) for vals in itertools.product(*[parts[k] for k in keys])])
def RULE(title, body): return '<details class="ad rule"><summary>📘 Відкрий, подивись правило &middot; %s</summary><div class="rb">%s</div></details>' % (title, body)
def MB(i, txt, lab="Show a model answer"): return '<button class="btn l" onclick="model(\'%s\')" style="margin-top:6px">%s</button><div class="model" id="%s">%s</div>' % (i, lab, i, txt)

CSS = ('<style>.rule{border:1.5px solid #c9d7f5;border-radius:10px;padding:4px 12px;background:#f7f9ff;margin:12px 0}.rule summary{padding:6px 0}.rb{font-size:15.5px;padding:2px 0 8px}.rb ul{margin:4px 0;padding-left:20px}'
       '.why{margin:4px 0 2px}.why summary{font-size:14px;color:#5b5fc7;cursor:pointer}.why div{font-size:14px;color:#55607a;background:#f7f8fb;border-radius:8px;padding:5px 10px;margin-top:4px}.why .ua{color:#7a6a9a}'
       '.story{background:#fffaf3;border:1.5px solid #f6dfb5;border-radius:12px;padding:12px 18px;font-size:17px;line-height:1.7}.story p{margin:0 0 8px}'
       '.call{background:#fff;border:1.5px solid #e6e9f1;border-radius:12px;padding:12px 18px;font-size:16.5px;line-height:1.65}.call p{margin:0 0 9px}.call b.sp{color:#2f5ec4}'
       '.keep{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;margin:10px 0}.keep div{background:#eef4ff;border-radius:12px;padding:10px 14px;font-size:15.5px}.keep b{display:block;color:#2f5ec4;margin-bottom:4px}'
       '.role{background:#f4fbf6;border:1.5px solid #bfe3cc;border-radius:12px;padding:12px 16px;margin:10px 0;font-size:16px}.role h4{margin:0 0 6px;color:#23824a}'
       '.case{background:#f7f9fd;border-radius:12px;padding:10px 16px;margin:8px 0;font-size:16px}</style>')

TOP = ('<div class="card" style="background:linear-gradient(135deg,#eef4ff,#fdf3ff);border:0;margin-bottom:16px">'
       '<div style="font-size:12px;font-weight:700;letter-spacing:.06em;color:#5b6b8c">LESSON · 29 DECEMBER</div>'
       '<div style="font-size:18px;font-weight:700;margin-top:4px">Introducing yourself at work and keeping a conversation going, with the project management phrases from your starter pack.</div>'
       '<div style="font-size:15px;margin-top:6px;color:#4a5570">Today you talk most of the time. We do the exercises together in class.</div></div>')

# ---------- 1 Warm-up: small talk ----------
s1 = (CSS + TOP + GUIDE("<b>Small talk before a meeting.</b> Short, friendly, positive. Answer, add one detail, ask a question back.") +
      '<p class="ins">' + X(1, "") + '<b>Before the call starts.</b> Talk about these questions with your teacher.</p>'
      '<ol style="font-size:17px;line-height:1.9;padding-left:24px"><li>How are you getting ready for the New Year?</li>'
      '<li>What do you feel like doing on the first of January?</li>'
      '<li>Is there anything you’d like to start in the new year, or something you don’t want to postpone any more?</li></ol>'
      '<div class="keep"><div><b>Answer + 1 detail</b><i>Pretty busy, to be honest. We’re still buying presents.</i></div>'
      '<div><b>Ask back</b><i>What about you? · How about you?</i></div>'
      '<div><b>React</b><i>Oh, nice! · That sounds lovely. · Lucky you!</i></div></div>' +
      '<p class="ins">Write the one phrase you liked most from your teacher’s answers:</p>' + inp("w1", 420, "a phrase I want to steal…"))

# ---------- 2 Project rescue: PM phrases in decisions ----------
CASE = [("Laura’s client sends five new feature ideas every week. The team is tired and the plan keeps growing.", "That’s scope creep. Let’s agree on the scope in writing.",
         ["That’s scope creep. Let’s agree on the scope in writing.", "We reached a milestone. Let’s celebrate.", "Let’s allocate more resources to marketing."]),
        ("The launch is on Friday, but testing is two days behind schedule. Laura knows a delay is possible.", "Let’s prepare a plan B to mitigate the risk.",
         ["Let’s prepare a plan B to mitigate the risk.", "Let’s avoid the deadline.", "We’re on track, no worries."]),
        ("One designer does all the screens, and everybody waits for her.", "She’s the main bottleneck. We need to allocate more resources.",
         ["She’s the main bottleneck. We need to allocate more resources.", "She’s a stakeholder. Let’s sign off on her.", "Let’s push back the milestone forever."]),
        ("The director wants to know how the project is going, but she doesn’t have time for long meetings.", "I’ll send a short status update every Friday to keep her in the loop.",
         ["I’ll send a short status update every Friday to keep her in the loop.", "I’ll follow up with her in March.", "I’ll miss the deadline to save her time."]),
        ("The new plan is ready. Nobody can start before the client approves it.", "We need the client to sign off on the plan by Wednesday.",
         ["We need the client to sign off on the plan by Wednesday.", "We need the client to mitigate the plan.", "We need the client to reach the plan."]),
        ("The meeting is over. Everybody talked a lot, but nobody knows who does what.", "Let’s finish with the action items: who does what and by when.",
         ["Let’s finish with the action items: who does what and by when.", "Let’s give a status update next year.", "Let’s set the bottleneck."])]
cs = ""
for i, (sit, a, opts) in enumerate(CASE):
    k = "r2_%d" % (i + 1); K[k] = [a]; WHY[k] = "<b>%s</b>" % a
    o = sorted(opts, key=lambda x: (len(x) * 7 + i) % 5)
    cs += '<div class="case"><b>%d.</b> %s<br>What should Laura say? %s%s</div>' % (i + 1, sit, sel(k, o, 520), fb(k))
RISK = ["Your expert often sends materials late. The deadline is in two weeks.",
        "A big storm is forecast for the day of an outdoor company party.",
        "A new developer makes a lot of small mistakes in the code.",
        "The only person who knows the payment system is going on holiday next month."]
rk = "".join('<div class="row"><b>%d</b> %s %s<span style="display:block;margin-top:4px">%s</span></div>' % (i + 1, t, sel("k2_%d" % (i + 1), ["avoid", "reduce", "minimise", "mitigate"], 130), inp("k2w_%d" % (i + 1), 520, "What exactly would you do?")) for i, t in enumerate(RISK))
s2 = (GUIDE("<b>Project rescue.</b> You know these phrases from your starter pack. Now use them to make decisions. Laura is a project manager at a small digital agency in Denver.") +
      '<p class="ins">' + X(2, "A") + '<b>What should Laura say?</b> Choose the best reaction, then say <b>why</b> aloud.</p>' + cs + ctl("r2") +
      '<p class="ins" style="margin-top:20px">' + X(2, "B") + '<b>You are the PM.</b> Would you <b>avoid</b>, <b>reduce</b>, <b>minimise</b> or <b>mitigate</b> each risk? There is no one right answer: choose, then explain your plan in one sentence.</p>' + rk +
      RULE("avoid / reduce / minimise / mitigate a risk",
           "<ul><li><b>avoid</b>: you don’t do the risky thing at all. <span class=\"ua\">уникнути: взагалі не робимо цього</span></li>"
           "<li><b>reduce / minimise</b>: make the chance or the size smaller / as small as possible. <span class=\"ua\">зменшити / звести до мінімуму</span></li>"
           "<li><b>mitigate</b>: you accept it may happen and prepare a “cushion” in advance. <span class=\"ua\">пом’якшити: «підкладаємо подушку»</span></li></ul>"))

# ---------- 3 Fix the teacher's story ----------
FIX = [("When I was a pupil of the third form, I had my first English teacher.", combos("When I was in third grade, I had my first English teacher{e}", e=["", "."]) + combos("When I was a third grader, I had my first English teacher{e}", e=["", "."]) + combos("When I was in the third grade, I had my first English teacher{e}", e=["", "."]),
        "Today we say <b>in third grade / a third grader</b>; <i>pupil, form</i> sound very old.", "Сьогодні кажуть in third grade / a third grader; pupil і form — застарілі."),
       ("Her showed me pictures of animals, and I loved it.", combos("She showed me pictures of animals, and I loved it{e}", e=["", "."]),
        "The subject is <b>she</b>, not <i>her</i>.", "Підмет — she, а не her."),
       ("I have been learning with her for five years, until I finished school.", combos("I {v} with her for five years, until I finished school{e}", v=["studied", "learned", "learnt", "had lessons"], e=["", "."]),
        "It’s finished → <b>past simple</b>. <i>have been learning</i> = it still continues now.", "Це закінчилось → past simple. have been learning = досі триває."),
       ("Then she told that she has already taught me everything.", combos("Then she {s} that she had already taught me everything{e}", s=["told me", "said"], e=["", "."]),
        "<b>told + person</b> or <b>said</b>; a story about the past → <b>had taught</b>.", "told + кому або said; у минулому → had taught."),
       ("Sometimes I couldn’t make myself doing my homework.", combos("Sometimes I couldn’t make myself do my homework{e}", e=["", "."]) + combos("Sometimes I could not make myself do my homework{e}", e=["", "."]),
        "<b>make myself + verb</b>: no <i>to</i>, no <i>-ing</i>.", "make myself + дієслово без to і -ing."),
       ("Now I even don’t remember her name, and I feel myself a bit sad about it.", combos("Now I don’t even remember her name, and I feel a bit sad about it{e}", e=["", "."]) + combos("Now I don’t even remember her name and I feel a bit sad about it{e}", e=["", "."]),
        "<b>don’t even</b> (even after don’t); <b>feel + adjective</b>, never <i>feel myself</i>.", "don’t even; feel + прикметник, ніколи feel myself.")]
fx = ""
for i, (wrong, ans, en, ua) in enumerate(FIX):
    k = "x3_%d" % (i + 1); K[k] = ans; WHY[k] = en
    fx += ('<div class="row"><b>%d</b> <span style="color:#7a4a10">%s</span><details class="why"><summary>💡 Why is it wrong?</summary><div>%s <span class="ua">&middot; %s</span></div></details>%s%s</div>'
           % (i + 1, wrong, en, ua, inp(k, 520, "Fix it…"), fb(k)))
s3 = (GUIDE("<b>Fix the teacher.</b> Valentyna wrote a story about her first English teacher, but she made <b>your</b> mistakes from 22.12, one in each sentence. Be the teacher: find the mistake and fix it. Open “Why?” only if you’re stuck.") +
      '<p class="ins">' + X(3, "") + '<b>My first English teacher</b> (by Valentyna, with mistakes)</p>' + fx + ctl("x3") +
      RULE("past simple · said / told · make myself do",
           "<ul><li>Finished story → <b>past simple</b>: <i>I studied with her for five years.</i></li>"
           "<li><b>tell + person</b> (<i>she told me</i>), <b>say</b> without a person (<i>she said</i>). Past story: <i>has taught → had taught</i>.</li>"
           "<li><b>make / let + someone + verb</b>: <i>I couldn’t make myself do it.</i></li>"
           "<li><b>even, always</b>: after <i>don’t / can’t</i>, before the main verb: <i>I don’t even remember.</i></li></ul>") +
      '<p class="ins" style="margin-top:20px">' + X(3, "B") + '<b>Your turn.</b> Tell your teacher about <b>a teacher who influenced you</b>. Use past simple and at least one <i>she said / she told me</i>.</p>')

# ---------- 4 NEW: introducing yourself at work ----------
CALL = [("Jason", "Okay, I think everyone’s here. Welcome to the kick-off call for the new booking app. Since we have some new faces, let’s do a quick round of introductions. I’ll start. I’m Jason, the team lead. I’ve been with the company for about six years, and I’m in charge of the whole project, so if something goes wrong, it’s my fault."),
        ("Emily", "Hi, everyone. I’m Emily. I joined the team in October. My background is in sales, but I’ve just moved into project management, so this is my first big project as a PM. I’ll be responsible for the schedule and for keeping everyone in the loop. Looking forward to working with you all!"),
        ("Carlos", "Hey, I’m Carlos. I’m a front-end developer, so I build what you see on the screen. At the moment I’m also working on the website redesign, so I’m a bit busy until mid-January. Emily, nice to meet you. Where did you work before?"),
        ("Emily", "At a fashion retailer. I was head of a small sales team there. And you? Have you been here long?"),
        ("Carlos", "Three years. Time flies! Anyway, if you have any questions about the tech side, feel free to ask me."),
        ("Jason", "Great. Thanks, guys. Okay, let’s get down to business.")]
call = "".join('<p><b class="sp">%s:</b> %s</p>' % c for c in CALL)
WHO = [("is new in project management.", "Emily", "<i>I’ve just moved into project management.</i>"),
       ("is responsible for the whole project.", "Jason", "<i>I’m in charge of the whole project.</i>"),
       ("will be busy until mid-January.", "Carlos", "<i>I’m a bit busy until mid-January.</i>"),
       ("has worked for the company the longest.", "Jason", "<i>about six years</i> vs Carlos: three years."),
       ("asks a question to keep the conversation going.", "Carlos", "<i>Where did you work before?</i> (Emily asks too, but second.)"),
       ("used to work in sales.", "Emily", "<i>My background is in sales.</i>")]
wh = ""
for i, (t, a, why) in enumerate(WHO):
    k = "y4_%d" % (i + 1); K[k] = [a]; WHY[k] = why
    wh += '<div class="row">%s) %s %s%s</div>' % (L[i], sel(k, ["Jason", "Emily", "Carlos"], 110), t, fb(k))
FIND = [("my previous experience is in…", V("my background is in")), ("I’m responsible for (the whole project)", V("I’m in charge of", "in charge of")),
        ("I started working here in October", V("I joined the team in October", "I joined the team")), ("I will be the person who does…", V("I’ll be responsible for", "responsible for")),
        ("I’m excited about working with you", V("looking forward to working with you all", "looking forward to working with you")),
        ("you can ask me any time", V("feel free to ask me", "feel free to ask")), ("let’s start the real work", V("let’s get down to business", "get down to business"))]
fd = ""
for i, (m, a) in enumerate(FIND):
    k = "f4_%d" % (i + 1); K[k] = a; WHY[k] = "In the call: <b>%s</b>" % a[0]
    fd += '<div class="row"><b>%d</b> %s → %s%s</div>' % (i + 1, m, inp(k, 330, "phrase from the call…"), fb(k))
s4 = (GUIDE("<b>New: introducing yourself at work.</b> This is a kick-off call: the first meeting of a new project team. Read it like a script, with your teacher. You read Emily, your teacher reads Jason and Carlos.") +
      '<p class="ins">' + X(4, "A") + '<b>Kick-off call: the booking app.</b></p><div class="call">' + call + '</div>' +
      '<p class="ins" style="margin-top:18px">' + X(4, "B") + '<b>Who…?</b> Choose the person.</p>' + wh + ctl("y4") +
      '<p class="ins" style="margin-top:20px">' + X(4, "C") + '<b>Steal the phrases.</b> Find the phrase in the call that means…</p>' + fd + ctl("f4") +
      RULE("present perfect for your work story",
           "<ul><li>Started in the past and still true → <b>present perfect</b>: <i>I’ve been with the company for six years. I’ve just moved into project management.</i></li>"
           "<li>A finished job or a date → <b>past simple</b>: <i>I joined the team in October. I was head of a sales team.</i> <span class=\"ua\">конкретний час у минулому → past simple</span></li></ul>"))

# ---------- 5 Keep the conversation going ----------
DEAD = [("Have you been here long?", "Yes.", "Yes, about three years. Time flies! And you? When did you join?"),
        ("Do you like working remotely?", "Yes, I do.", "Yes, I love it, especially in winter. I don’t have to go out in the snow. How about you? Do you work from home?"),
        ("Did you have a good weekend?", "It was OK.", "It was OK, quite quiet. We just stayed at home and watched a film. Did you do anything nice?"),
        ("Is this your first project as a PM?", "Yes.", "Yes, it is, so I’m a bit nervous, to be honest. Any tips for a beginner?")]
dd = ""
for i, (q, bad, good) in enumerate(DEAD):
    dd += ('<div class="row"><b>%d</b> <i>“%s”</i> → <s style="color:#8a93a8">%s</s>%s%s</div>'
           % (i + 1, q, bad, ta("d5_%d" % (i + 1), "Answer + 1 detail + a question back…", 44), MB("m5_%d" % (i + 1), good, "Show an example")))
s5 = ('<p class="ins">' + X(5, "") + '<b>Don’t kill the conversation!</b> These answers stop the talk. Make them better: <b>answer + one detail + a question back</b>. Say it first, then write it.</p>'
      '<div class="keep"><div><b>Answer</b><i>Yes, about three years.</i></div><div><b>+ 1 detail</b><i>Time flies!</i></div><div><b>+ question back</b><i>And you? When did you join?</i></div></div>' + dd)

# ---------- 6 Speaking: role-play ----------
s6 = ('<p class="ins">' + X(6, "A") + '<b>Role-play: your first kick-off call.</b> You are the new project manager on a team. Your teacher is the team lead.</p>'
      '<div class="role"><h4>👩‍💼 You: the new PM</h4><ol style="margin:0;padding-left:22px;line-height:1.8">'
      '<li>Introduce yourself: your background, why project management, what you’ll be responsible for.</li>'
      '<li>Use at least <b>three</b> phrases: <i>my background is in · I’ve just moved into · I’ll be responsible for · keep everyone in the loop · looking forward to working with you</i>.</li>'
      '<li>Ask the team lead <b>two</b> questions to keep the conversation going.</li>'
      '<li>Answer the team lead’s questions: <b>answer + detail + question back</b>.</li></ol></div>' +
      '<p class="ins">Your notes (key words only):</p>' + ta("s6a", "background · why PM · responsible for · 2 questions…", 60) +
      '<p class="ins" style="margin-top:16px">' + X(6, "B") + '<b>Round 2: a problem appears.</b> The team lead tells you the designer will be away for two weeks. React like a PM: name the risk, say how you will mitigate it, and agree on one action item.</p>' +
      '<div class="card" style="background:linear-gradient(135deg,#eefaf3,#eef4ff);border:0;margin-top:22px">'
      '<b>✅ What we practised today</b><ul style="margin:6px 0 10px;padding-left:20px;line-height:1.7">'
      '<li>Small talk before a meeting: answer + detail + question back</li><li>Project management phrases in real decisions: scope creep, mitigate a risk, bottleneck, keep someone in the loop, sign off on, action items</li>'
      '<li>Your patterns from 22.12: past simple, said / told, make myself do, don’t even, feel + adjective</li>'
      '<li>Introducing yourself at work: my background is in, I’m in charge of, I’ll be responsible for, feel free to ask</li></ul>'
      '<b>🎯 Why</b><div style="margin:4px 0 10px">The first minutes of any new job or project are introductions and small talk. A confident start makes people want to work with you.</div>'
      '<b>🎒 What you take away</b><ul style="margin:6px 0 0;padding-left:20px;line-height:1.7">'
      '<li>A ready introduction for a kick-off call or an interview</li><li>A simple formula to keep any conversation going</li></ul></div>' +
      '<div style="margin-top:20px">%s</div>' % (SELF % "How confident do you feel introducing yourself at work in English now?"))

VOC = [("Introducing yourself", ["my background is in…", "I’ve just moved into…", "I joined the team in…", "I’ve been with the company for…", "I’m in charge of…", "I’ll be responsible for…", "looking forward to working with you", "feel free to ask me", "let’s get down to business"]),
       ("Small talk", ["Pretty busy, to be honest.", "What about you?", "Time flies!", "Lucky you!", "That sounds lovely."]),
       ("Project management", ["scope creep", "mitigate a risk", "the main bottleneck", "keep someone in the loop", "sign off on", "action items"])]
XJS = "window.WHY=" + json.dumps(WHY, ensure_ascii=False) + ";"
html = tagged({"r2": "vocabulary", "y4": "reading", "f4": "vocabulary", "x3": "grammar:Review 22.12"})(
    "1.1", "Introducing yourself at work", "LESSON",
    "I can introduce myself at work, keep a conversation going and use project management phrases in real decisions.",
    "GE Oleksandra 1.1 Introducing yourself · 29 Dec", CODE,
    [("1 Small talk", s1), ("2 Project rescue", s2), ("3 Fix the teacher", s3), ("4 Kick-off call", s4), ("5 Keep it going", s5), ("6 Role-play", s6)], K, VOC, extra_js=XJS,
    footer="Lesson on 29 December. The people in the stories are invented. ")
html = re.sub(r' · [^"·]*[а-яіїєґ]{3,}[^"]*"', '"', html)
html = html.replace('href="../../../index.html"', 'href="../index.html"')  # pages live in lessons/, not lessons/X/all/
open(os.path.join(OUTDIR, "lesson-2026-12-29.html"), "w").write(html)
print("ok", len(K), "keys")
