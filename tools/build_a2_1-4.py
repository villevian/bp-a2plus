"""Business Partner A2 · 1.4 Work skills: Talking about people and roles — LESSON (+ EXTRA).
Mirrors the coursebook: Lead-in 1 · Video 2A–C (book video 1.4.1, kept) · Language boxes · Speaking 3A–C.
IT adaptation (Vale's choice: "роби все"): A Meet the team (3B role-play on a first video call),
B Who can help me? (subject / object questions with a team chart), C Our team page → Extra.
Simple language + short UA hints (Maryna's real level ≈ A1).
Usage: python3 build_a2_1-4.py LESSON_DIR [STUDENT_CODE]  -> LESSON_DIR/all/lesson.html, LESSON_DIR/all/extra.html
"""
import sys, os
from bp_page import page, fb, sel, inp, ta, ctl, SELF
from vocab_a2 import lesson
import vcard
ROOT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
ACC, ACC2, DARK, GR2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
_, GROUPS = lesson("1.4")
VOC, VJS = vcard.build(GROUPS, ACC, ACC2, DARK, show_uk=True)
YT = "T_7A4cKOslc"
def ua(t): return '<span class="ua">🇺🇦 %s</span>' % t
def radio(k, opts):
    return "".join('<label class="opt"><input type="radio" name="%s" data-k="%s" value="%s"> %s</label>' % (k, k, o, o) for o in opts)
VIDEO = ('<div class="vbox"><div class="vt"><span class="vn">▶ 1.4.1</span> What do you do? · Maria’s first day in the London office '
         '<a href="https://www.youtube.com/watch?v=%s" target="_blank">open on YouTube</a></div>'
         '<div class="fr"><iframe src="https://www.youtube-nocookie.com/embed/%s?rel=0&cc_load_policy=1" allowfullscreen loading="lazy"></iframe></div></div>') % (YT, YT)
TEAM = [("👨‍💼", "Oleh", "Product Manager", "manages the mobile team", "He plans new features."),
        ("👩‍🎨", "Iryna", "UX designer", "works in the design team", "She designs the app screens."),
        ("👨‍💻", "Andrii", "back-end developer", "works with Oleh and Iryna", "He works on the payment system."),
        ("👩‍🔬", "Sofiia", "QA engineer", "works in the QA team", "She tests new features and finds bugs."),
        ("🧑‍🔧", "Nazar", "DevOps engineer", "works in the IT team", "He looks after the servers."),
        ("👩‍💼", "Kateryna", "HR manager", "works in HR", "She hires new people and helps new employees.")]
TEAMH = '<div class="team">%s</div>' % "".join('<div class="tm"><div class="em2">%s</div><b>%s</b><i>%s</i><span>%s.<br>%s</span></div>' % t for t in TEAM)
XCSS = r"""
document.head.insertAdjacentHTML("beforeend",`<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}
.vbox{margin:10px 0 14px;max-width:720px}.vt{font-size:15px;margin-bottom:6px}.vt .vn{font-weight:600;color:#2a5fb0;margin-right:6px}.vt a{margin-left:8px;color:#2a5fb0}
.fr{position:relative;padding-top:56.25%;border-radius:8px;overflow:hidden}.fr iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.convs{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}@media(max-width:760px){.convs{grid-template-columns:1fr}}
.cv{border:1px solid #d6dbe4;border-radius:8px;padding:8px 12px;background:#fff}.cv h4{margin:0 0 4px;color:#2a5fb0}.cv .row{font-size:15.5px}
.scenes{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:8px 0 14px}@media(max-width:760px){.scenes{grid-template-columns:1fr}}
.sc{background:#e3eefb;border-radius:8px;padding:10px 12px;font-size:15px}.sc b{color:#2a5fb0;font-size:18px;margin-right:6px}
.team{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:10px 0}@media(max-width:760px){.team{grid-template-columns:1fr 1fr}}
.tm{border:1px solid #d6dbe4;border-radius:10px;padding:10px;background:#fff;font-size:14.5px}.tm .em2{font-size:28px}.tm b{display:block;font-size:17px}.tm i{display:block;color:#2a5fb0;font-style:normal;font-weight:500}.tm span{color:#555}
.prof{display:grid;grid-template-columns:1fr 1fr;gap:16px}@media(max-width:760px){.prof{grid-template-columns:1fr}}
.pc{border:1px solid #d6dbe4;border-radius:8px;padding:10px 14px;background:#fff}.pc .pr{display:flex;gap:10px;padding:5px 0;border-bottom:1px dotted #ccc;align-items:center}.pc .pr b{min-width:110px;font-size:13px;color:#666;font-weight:600}.pc .pr i{color:#2a5fb0}
.pc input.g{flex:1}.role{border-radius:8px;padding:10px 14px;margin:8px 0}.r1{background:#e3eefb}.r2{background:#eaf7ee}.r3{background:#fdf3e6}
.post{border:1px solid #d6dbe4;border-radius:10px;padding:12px 16px;background:#fff;margin:8px 0}</style>`);"""

def lesson_page():
    K = {}
    # 1 Lead-in
    CV = [("1", ["Nice to meet you, too.", "Sylvia, this is Evan from the Kraków office.", "Nice to meet you."], "bca"),
          ("2", ["Sarah Jones? Yes. She works in my team.", "She’s fine.", "How is she?", "Do you know Sarah in the Berlin office?"], "dacb"),
          ("3", ["About ten.", "That’s the development team.", "How many people work in development?"], "bca")]
    conv = ""
    for n, lines, order in CV:
        rows = ""
        for j, l in enumerate(lines):
            L = "abcd"[j]; k = "l1_%s%s" % (n, L); K[k] = [str(order.index(L) + 1)]
            rows += '<div class="row">%s %s %s%s</div>' % (sel(k, [str(x + 1) for x in range(len(lines))], 60), L, l, fb(k))
        conv += '<div class="cv"><h4>Conversation %s</h4>%s</div>' % (n, rows)
    SC = ('<div class="scenes"><div class="sc"><b>A</b>👋 Two people meet a visitor. They shake hands.</div>'
          '<div class="sc"><b>B</b>☕ Two colleagues chat in the office kitchen about a person they know.</div>'
          '<div class="sc"><b>C</b>🏢 A manager shows a visitor the open space with many desks.</div></div>')
    for n, ph in (("1", "A"), ("2", "B"), ("3", "C")): K["l1m_" + n] = [ph]
    s1 = ('<div class="bsec">Lead-in</div><p class="ins"><b class="x">1</b>Put conversations 1–3 in the correct order (1, 2, 3 …). Then match the conversations with pictures A–C. '
          + ua("Розстав репліки по порядку. Потім знайди картинку до кожної розмови.") + '</p><div class="convs">' + conv + '</div>' + ctl("l1") + SC +
          "".join('<div class="row">Conversation %s → %s%s</div>' % (n, sel("l1m_" + n, ["A", "B", "C"], 70), fb("l1m_" + n)) for n in "123") + ctl("l1m"))
    # 2A video gist
    Q2 = [("Where are Max and Maria?", ["in the London office", "in the Madrid office", "at a client meeting"], "in the London office"),
          ("Do Izabela and Maria know each other?", ["Yes, they do.", "No, they don’t."], "No, they don’t."),
          ("Does Izabela know Josie?", ["Yes, she does.", "No, she doesn’t."], "Yes, she does."),
          ("Does Maria know Josie?", ["Yes, she does.", "No, she doesn’t."], "No, she doesn’t.")]
    body = ""
    for i, (q, o, a) in enumerate(Q2):
        k = "v2a_%d" % (i + 1); K[k] = [a]
        body += '<div class="row"><b>%d</b> %s<br>%s%s</div>' % (i + 1, q, radio(k, o), fb(k))
    s2 = ('<div class="bsec">Video <span class="sub">What do you do?</span></div><p class="ins"><b class="x">2</b><b>A</b> Watch the video. Answer the questions. '
          + ua("Подивись відео один раз. Не треба розуміти кожне слово.") + '</p>' + VIDEO +
          '<div class="card" style="font-size:15.5px"><b>People:</b> Max (London) · Maria — Sales Manager, Madrid office · Izabela — Office Manager, London · Josie — Admin Assistant</div>'
          + body + ctl("v2a", "chkRad"))
    # 2B gaps
    G = [("<b>Max:</b> Izabela, ___ is Maria, ___ the Madrid office.", ["this", "from"]),
         ("<b>Izabela:</b> ___ department do you ___ in?", ["Which", "work"]),
         ("<b>Izabela:</b> Oh, yes, I ___ Monica. She often ___ this office.", ["know", "visits"]),
         ("<b>Maria:</b> I ___ clients and I work with the local ___ teams.", ["visit", "sales"]),
         ("<b>Maria:</b> I give a ___ about my work, and they give an ___ on their activities.", ["presentation|talk", "update"])]
    rows = ""
    for i, (s, ans) in enumerate(G):
        t = s
        for j, a in enumerate(ans):
            k = "v2b_%d%s" % (i + 1, "ab"[j]); K[k] = a.split("|"); t = t.replace("___", inp(k, 120), 1)
        rows += '<div class="row">%d. %s%s%s</div>' % (i + 1, t, fb("v2b_%da" % (i + 1)), fb("v2b_%db" % (i + 1)))
    s3 = ('<div class="bsec">Video</div><p class="ins"><b class="x">2</b><b>B</b> Complete the sentences with one word. Watch the video again and check your answers. '
          + ua("Одне слово в кожен пропуск. Подивись відео ще раз і перевір.") + '</p>' + VIDEO.replace('loading="lazy"', 'loading="lazy" title="1.4.1"') +
          '<div class="box">this · from · which · work · know · visits · visit · sales · presentation · update</div>' + rows + ctl("v2b"))
    # 2C match
    M = [("Maria, do you know Josie?", "No, I don’t."), ("Josie, this is Maria.", "Nice to meet you, Josie."), ("What do you do, Josie?", "I’m an Admin Assistant."),
         ("And which department do you work in?", "I work in office facilities."), ("And who manages that team?", "Pietro Russo. Do you know Pietro?"),
         ("What about you, Maria?", "I’m a Sales Manager with the Madrid team.")]
    OPTS = sorted(a for _, a in M)
    for i, (_, a) in enumerate(M): K["v2c_%d" % (i + 1)] = [a]
    s4 = ('<div class="bsec">Video</div><p class="ins"><b class="x">2</b><b>C</b> Match the sentences with the answers. Watch the video again and check. '
          + ua("Знайди відповідь на кожне речення.") + '</p>' +
          "".join('<div class="row">%d. %s → %s%s</div>' % (i + 1, q, sel("v2c_%d" % (i + 1), OPTS, 330), fb("v2c_%d" % (i + 1))) for i, (q, _) in enumerate(M)) + ctl("v2c") +
          '<p class="hint">Practise: read the dialogue aloud with your teacher. You are Maria, then Josie.</p>')
    # Language boxes + subject/object questions (B: Who can help me?)
    LB = ('<div class="gbox"><div class="gh">Talking about people and roles</div>'
          '<p><b>Introductions</b><br>Maria, do you know Josie? — No, I don’t. / Yes, I do.<br>Maria, this is Izabela. — Nice to meet you. — Nice to meet you, too.<br>She works in the Madrid office. · He’s a QA engineer.</p>'
          '<p><b>Asking about roles</b><br>What do you do? — I’m a UX designer.<br>Which department do you work in? — (I work in) the design team.<br>Who’s your manager? — Oleh.</p>'
          '<p><b>Talking about roles</b><br>Oleh is our Product Manager. He manages the mobile team.<br>I’m a designer with the web team. I work with developers and …</p></div>'
          '<div class="gbox"><div class="gh">Subject and object questions</div>'
          '<p><b>Subject question</b> (we don’t know the person): <b>Who manages</b> the team? → <b>Oleh manages</b> the team. <span class="ua">🇺🇦 Без do / does!</span></p>'
          '<p><b>Object question</b> (we know the person): Which team <b>does</b> Oleh <b>manage</b>? → He manages <b>the mobile team</b>.</p></div>')
    QS = [("___ the mobile team?", ["Who manages", "Who does manage"], "Who manages"),
          ("Which team ___?", ["does Oleh manage", "Oleh manages"], "does Oleh manage"),
          ("___ new features?", ["Who tests", "Who does test"], "Who tests"),
          ("What ___ test?", ["does Sofiia", "Sofiia"], "does Sofiia"),
          ("___ the servers?", ["Who looks after", "Who does look after"], "Who looks after"),
          ("What ___ work on?", ["does Andrii", "Andrii"], "does Andrii")]
    for i, (_, _, a) in enumerate(QS): K["g3_%d" % (i + 1)] = [a]
    s5 = ('<div class="bsec">Language <span class="sub">Who can help me?</span></div><p class="ins"><b class="x">✦</b>Read the boxes. Then look at the team and choose the correct question. '
          + ua("Ти новенька в команді й шукаєш, хто тобі допоможе. Обери правильне питання.") + '</p>' + LB + TEAMH +
          "".join('<div class="row">%d. %s%s</div>' % (i + 1, q.replace("___", sel("g3_%d" % (i + 1), o, 210)), fb("g3_%d" % (i + 1))) for i, (q, o, _) in enumerate(QS)) + ctl("g3"))
    WHO = [("Who designs the app screens?", ["Iryna", "Sofiia", "Kateryna"], "Iryna"), ("Who hires new people?", ["Oleh", "Kateryna", "Nazar"], "Kateryna"),
           ("Which team does Oleh manage?", ["the mobile team", "the QA team", "HR"], "the mobile team"),
           ("What does Nazar look after?", ["the servers", "the app screens", "new employees"], "the servers"),
           ("Who finds bugs?", ["Andrii", "Sofiia", "Iryna"], "Sofiia"), ("Who does Andrii work with?", ["Oleh and Iryna", "Nazar", "Kateryna"], "Oleh and Iryna")]
    for i, (_, _, a) in enumerate(WHO): K["g4_%d" % (i + 1)] = [a]
    s6 = ('<div class="bsec">Language</div><p class="ins"><b class="x">✦</b>Answer the questions about the team. Then ask your teacher: <i>Who …? / What does … do?</i> '
          + ua("Дай відповідь. Потім сама постав питання вчительці.") + '</p>' + TEAMH +
          "".join('<div class="row">%d. %s %s%s</div>' % (i + 1, q, sel("g4_%d" % (i + 1), o, 180), fb("g4_%d" % (i + 1))) for i, (q, o, _) in enumerate(WHO)) + ctl("g4") +
          '<p class="hint">Problem → who can help? “My laptop is very slow.” → <i>Ask Nazar. He looks after the servers and the computers.</i> · “I can’t open the app.” → <i>Ask …</i></p>')
    # 3A profile
    EX = [("NAME", "Miguel Diaz"), ("OFFICE", "Kraków office (remote)"), ("JOB", "Front-end developer"), ("TEAM / DEPARTMENT", "Web team"),
          ("ACTIVITIES", "I work with the designers. We build new pages for the website. I sometimes meet clients on Zoom.")]
    FL = [("p_name", "NAME", "Maryna …"), ("p_office", "OFFICE", "Kyiv office / remote"), ("p_job", "JOB", "e.g. project manager"), ("p_dep", "TEAM / DEPARTMENT", "e.g. Sales"),
          ("p_act", "ACTIVITIES", "I work with … I usually … I sometimes …")]
    s7 = ('<div class="bsec">Speaking</div><p class="ins"><b class="x">3</b><b>A</b> Complete the information about yourself. Use the example to help you. '
          + ua("Заповни картку про себе. Можна про справжню роботу або вигадану.") + '</p>'
          '<div class="prof"><div class="pc">%s</div><div class="pc">%s</div></div>' % (
              "".join('<div class="pr"><b>%s:</b><i>%s</i></div>' % e for e in EX),
              "".join('<div class="pr"><b>%s:</b>%s</div>' % (l, inp(k, 260, ph)) for k, l, ph in FL)))
    # 3B role-play: first video call (Meet the team)
    s8 = ('<div class="bsec">Speaking <span class="sub">Meet the team</span></div><p class="ins"><b class="x">3</b><b>B</b> Your first video call with a new team. Use your card from 3A. Write a short dialogue: one person introduces two others. '
          + ua("Перший дзвінок з новою командою. Ти, вчителька і ще одна людина (вчителька грає дві ролі).") + '</p>'
          '<div class="role r1"><b>Student A — team lead (your teacher):</b> You know B and C. Introduce them. <i>B, this is C. C works in …</i></div>'
          '<div class="role r2"><b>Student B — new person (you):</b> It’s your first day in the team. Use your card from 3A.</div>'
          '<div class="role r3"><b>Student C — Office Manager:</b> Welcome B. Ask about B’s job, team, manager, activities.</div>'
          '<div class="card" style="font-size:15.5px"><b>Help:</b> Do you know …? · …, this is … · Nice to meet you. · Nice to meet you, too. · What do you do? · Which department do you work in? · Who’s your manager? · I work with … · I usually … · Welcome to the team!</div>'
          + ta("d3b", "A: Hi everyone! Maryna, do you know …?\nB: No, I don’t.\nA: Maryna, this is …", 160) +
          '<button class="btn l" onclick="model(\'m3b\')" style="margin-top:6px">Show an example</button><div class="model" id="m3b">'
          'A: Hi everyone! Maryna, do you know Olena?\nB: No, I don’t.\nA: Maryna, this is Olena. She’s our Office Manager.\nB: Nice to meet you, Olena.\nC: Nice to meet you, too. Welcome to the team! What do you do, Maryna?\n'
          'B: I’m a project manager.\nC: Which department do you work in?\nB: I work in the web team.\nC: And who’s your manager?\nB: Oleh. He manages the web and mobile teams.\nC: Great. What do you usually do?\n'
          'B: I usually plan the work and I work with the designers and developers. I sometimes meet clients on Zoom.</div>')
    s9 = ('<div class="bsec">Speaking</div><p class="ins"><b class="x">3</b><b>C</b> Practise the dialogue. Change roles and practise again. '
          + ua("Розіграйте діалог. Потім поміняйтеся ролями: тепер ти знайомиш людей.") + '</p>'
          '<div class="card">Round 2: you are <b>A</b>. Introduce your teacher to “Andrii”, a new developer. Then ask Andrii: <i>What do you do? Which team do you work in? Who’s your manager?</i></div>'
          '<div class="card">★ Round 3: talk about your real team. <i>Who manages …? What does … do? Who do you work with?</i></div>'
          '<div style="margin-top:20px">%s</div>' % (SELF % "I can greet a visitor, make introductions and talk about people and roles. How well can you do this now?"))
    secs = [("1", s1), ("2A", s2), ("2B", s3), ("2C", s4), ("✦ Who?", s5), ("✦ Team", s6), ("3A", s7), ("3B", s8), ("3C", s9)]
    sk = {"v2a": "listening", "v2b": "listening", "v2c": "listening", "g3": "grammar:Subject and object questions", "g4": "grammar:Subject and object questions", "l1": "reading", "l1m": "reading"}
    return page("1.4", "Talking about people and roles", "LESSON", "Learners can greet a visitor, make introductions and talk about people and roles.",
                "BP A2 1.4 Talking about people and roles · Lesson", CODE, secs, K, VOC, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2,
                footer="Video 1.4.1 from the coursebook (YouTube). IT version: Meet the team, Who can help me? ", extra_js=VJS + XCSS, skills=sk)

def extra_page():
    K = {}
    POST = ('<div class="post"><b>🌐 Meet our team — PixelPay</b>'
            '<p><b>Oleh Koval</b> — Product Manager. Oleh <b>manages the mobile team</b>. He <b>plans new features</b> and talks to clients.</p>'
            '<p><b>Iryna Melnyk</b> — UX designer. Iryna <b>works in the design team</b>. She <b>designs the app screens</b> and <b>works with the developers</b>.</p>'
            '<p><b>Sofiia Bondar</b> — QA engineer. Sofiia <b>tests new features</b> and <b>finds bugs</b> before every release.</p>'
            '<p><b>Kateryna Shevchuk</b> — HR manager. Kateryna <b>hires new people</b> and <b>helps new employees</b> in their first weeks.</p></div>')
    TF = [("Oleh manages the design team.", "F"), ("Iryna works with the developers.", "T"), ("Sofiia tests new features.", "T"), ("Kateryna designs the app screens.", "F"), ("Kateryna helps new employees.", "T")]
    for i, (_, a) in enumerate(TF): K["e1_%d" % (i + 1)] = [a]
    s1 = ('<div class="bsec">Reading <span class="sub">Our team page</span></div><p class="ins"><b class="x">1</b>Read the team page. True (T) or false (F)? '
          + ua("Прочитай сторінку команди. Правда чи ні?") + '</p>' + POST +
          "".join('<div class="row">%d. %s %s%s</div>' % (i + 1, q, radio("e1_%d" % (i + 1), ["T", "F"]), fb("e1_%d" % (i + 1))) for i, (q, _) in enumerate(TF)) + ctl("e1", "chkRad"))
    Q = [("Who ___ the mobile team?", "manages"), ("What ___ Iryna design?", "does"), ("Who ___ new features?", "tests"), ("Which team ___ Iryna work in?", "does"), ("Who ___ new people?", "hires")]
    for i, (_, a) in enumerate(Q): K["e2_%d" % (i + 1)] = [a]
    s2 = ('<div class="bsec">Grammar</div><p class="ins"><b class="x">2</b>Complete the questions: <i>manages · tests · hires · does</i>. '
          + ua("Subject question — без does; object question — з does.") + '</p><div class="box">manages · tests · hires · does · does</div>' +
          "".join('<div class="row">%d. %s%s</div>' % (i + 1, q.replace("___", inp("e2_%d" % (i + 1), 110)), fb("e2_%d" % (i + 1))) for i, (q, _) in enumerate(Q)) + ctl("e2"))
    s3 = ('<div class="bsec wr">Writing</div><p class="ins"><b class="x">3</b>Write a short text about you for your team page (2–3 sentences). Then write about one colleague. '
          + ua("Напиши про себе і про одного колегу, як на сторінці команди.") + '</p>'
          '<div class="card" style="font-size:15.5px">Name — job. … works in … / manages … · He / She … (what he / she does) · He / She works with …</div>'
          + ta("e3a", "Maryna … — … . I work in … I …", 70) + ta("e3b", "My colleague … — … . He / She …", 70) +
          '<button class="btn l" onclick="model(\'m3\')" style="margin-top:6px">Show an example</button><div class="model" id="m3">Maryna Ivanenko — Project Manager. I work in the web team. I plan the work and I work with the designers and developers.\n\nAndrii — back-end developer. He works on the payment system. He works with Oleh and Iryna.</div>'
          '<div style="margin-top:20px">%s</div>' % (SELF % "I can write about people and roles in a team. How well can you do this now?"))
    return page("1.4", "Talking about people and roles", "EXTRA", "Optional: our team page — read, ask questions, write about your team.",
                "BP A2 1.4 Talking about people and roles · Extra", CODE, [("1", s1), ("2", s2), ("3", s3)], K, VOC, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2,
                footer="Extra: Our team page. ", extra_js=VJS + XCSS, skills={"e1": "reading", "e2": "grammar:Subject and object questions"})

out = os.path.join(ROOT, "all"); os.makedirs(out, exist_ok=True)
for name, fn in (("lesson.html", lesson_page), ("extra.html", extra_page)):
    h = fn(); open(os.path.join(out, name), "w").write(h); print("ok", name, len(h))
