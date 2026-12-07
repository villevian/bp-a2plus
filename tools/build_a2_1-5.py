"""Business Partner A2 · 1.5 Business workshop: We want to meet you — LESSON.
IT version (option A): BrightCode, a small IT agency in Kyiv; Ewa from a Polish start-up (Zdrowo) wants to meet the team on a video call.
Follows the workshop pattern: Background · 1 company webpage · 2 the message · 3 arranging the call · 4 the video call (speaking) · 5 writing (follow-up).
Recycles Unit 1: daily tasks (1.1), plans (1.2), questions (1.3), people and roles (1.4). Simple language + UA hints (Maryna ≈ A1).
Usage: python3 build_a2_1-5.py LESSON_DIR [STUDENT_CODE] -> LESSON_DIR/all/lesson.html
"""
import sys, os, re
from bp_page import page, fb, sel, inp, ta, ctl, SELF
from vocab_a2 import lesson
import vcard
ROOT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
ACC, ACC2, DARK, GR2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
_, GROUPS = lesson("1.5")
VOC, VJS = vcard.build(GROUPS, ACC, ACC2, DARK, show_uk=True)
def ua(t): return '<span class="ua">🇺🇦 %s</span>' % t
def radio(k, opts): return "".join('<label class="opt"><input type="radio" name="%s" data-k="%s" value="%s"> %s</label>' % (k, k, o, o) for o in opts)
CSS = r"""document.head.insertAdjacentHTML("beforeend",`<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}
.web{border:1px solid #d6dbe4;border-radius:12px;overflow:hidden;background:#fff;margin:10px 0}.web .bar{background:#f1f3f7;padding:6px 12px;font-size:13px;color:#777}
.web .hero{background:linear-gradient(120deg,#e3eefb,#f3f8ff);padding:16px 20px}.web .hero h3{margin:0;color:#2a5fb0;font-size:24px}.web .in{padding:12px 20px;font-size:16.5px;line-height:1.6}
.team{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}@media(max-width:760px){.team{grid-template-columns:1fr 1fr}}
.tm{border:1px solid #e1e5ec;border-radius:10px;padding:8px 10px;font-size:14.5px}.tm b{display:block}.tm i{color:#2a5fb0;font-style:normal}
.msg{border:1px solid #d6dbe4;border-radius:12px;background:#fff;padding:12px 18px;margin:10px 0;font-size:16.5px;line-height:1.6}.msg .mh{color:#666;font-size:14px;margin-bottom:6px}
.chat .m{margin:6px 0;padding:8px 12px;border-radius:12px;max-width:85%;font-size:16px}.chat .me{background:#e3eefb;margin-left:auto}.chat .th{background:#f3f4f6}
.cal{border-collapse:collapse;width:100%;font-size:14.5px;margin:8px 0}.cal th,.cal td{border:1px solid #dde2ea;padding:6px;text-align:center}.cal th{background:#f1f3f7}.cal .b{background:#fde8ea;color:#a23}.cal .f{background:#eaf7ee;color:#1f7a45}
.role{border-radius:8px;padding:10px 14px;margin:8px 0}.r1{background:#e3eefb}.r2{background:#eaf7ee}.post{border:1px solid #d6dbe4;border-radius:10px;background:#fff;padding:12px 18px;margin:8px 0}.post .fb{display:inline!important;margin:0 4px 0 2px}.post .fb .h{display:inline}.box{background:#f1f3f7;border-radius:8px;padding:8px 12px;margin:8px 0}.slack{border:1px solid #d6dbe4;border-radius:12px;background:#fff;margin:10px 0;overflow:hidden}.slack .sh{background:#4a154b;color:#fff;padding:7px 14px;font-weight:600;font-size:14px}.sm{display:flex;gap:10px;padding:9px 14px;border-top:1px solid #f0f1f4;font-size:16.5px;line-height:1.55}.sm .av{font-size:24px}.sm .rl{color:#888;font-size:13px}.ch{border-bottom:2px solid #f2a66e;cursor:pointer;position:relative}.ch:hover::after,.ch:focus::after,.ch.on::after{content:attr(data-ua);position:absolute;left:0;bottom:calc(100% + 6px);background:#fff8e6;border:1px solid #f2c48a;border-radius:8px;padding:4px 10px;font-size:14px;color:#333;white-space:nowrap;z-index:5;box-shadow:0 4px 12px rgba(0,0,0,.12)}details.ad{margin:8px 0}details.ad summary{cursor:pointer;color:#2a5fb0;font-weight:600}.card{background:#fff7e0;border:1.5px dashed #f2b631;border-radius:8px;padding:10px 14px;margin:10px 0}</style>`);"""

WEB = ('<div class="web"><div class="bar">🔒 brightcode.ua/about</div><div class="hero"><h3>BrightCode</h3>We build web and mobile apps for small companies.</div><div class="in">'
       '<p><b>About us</b><br>BrightCode is a small IT company in Kyiv. 25 people work here. We build apps and websites for clients in Ukraine and Poland. '
       'We work in small teams. Every team has a project manager, a designer, developers and a QA engineer. We usually start the day with a short daily call at 10:00.</p>'
       '<p><b>Our team</b></p><div class="team">'
       '<div class="tm"><b>Oleh</b><i>CEO</i>He manages the company and talks to new clients.</div>'
       '<div class="tm"><b>Maryna</b><i>Project Manager</i>She plans the work and talks to clients every week.</div>'
       '<div class="tm"><b>Iryna</b><i>UX designer</i>She designs the app screens.</div>'
       '<div class="tm"><b>Andrii</b><i>Back-end developer</i>He works on the payment systems.</div>'
       '<div class="tm"><b>Sofiia</b><i>QA engineer</i>She tests new features and finds bugs.</div>'
       '<div class="tm"><b>Kateryna</b><i>HR manager</i>She hires new people.</div></div>'
       '<p style="margin-top:10px"><b>Our clients say:</b> “BrightCode is fast and friendly. They answer every question!” — a client from Kraków</p></div></div>')
EWA = ('<div class="msg"><div class="mh">✉️ From: Ewa Nowak, Marketing Manager, Zdrowo (Warsaw) · To: BrightCode</div>'
       'Hi BrightCode team,<br><br>I’m Ewa, the Marketing Manager at <b>Zdrowo</b>. We are a small start-up in Warsaw — we deliver healthy lunches to offices. '
       'We need a mobile app for our clients. I like your website and your apps. <b>We want to meet you!</b><br><br>'
       'Can we have a short video call next week? About 30 minutes. <b>Are you free on Tuesday at 11:00</b> (Warsaw time)? '
       'Or <b>how about Thursday</b> morning? I want to meet your project manager and ask some questions about your team and your work.<br><br>'
       'Best wishes,<br>Ewa</div>')

def build():
    K = {}
    # Background + 1A
    Q1 = [("Where is BrightCode?", ["in Kyiv", "in Warsaw", "in Kraków"], "in Kyiv"), ("How many people work at BrightCode?", ["25", "15", "52"], "25"),
          ("What does BrightCode build?", ["apps and websites", "offices", "healthy lunches"], "apps and websites"),
          ("Who plans the work and talks to clients?", ["Maryna", "Oleh", "Sofiia"], "Maryna"), ("When is the daily call?", ["at 10:00", "at 11:00", "on Friday"], "at 10:00")]
    for i, (_, _, a) in enumerate(Q1): K["b1_%d" % (i + 1)] = [a]
    s1 = ('<div class="bsec">Background <span class="sub">BrightCode</span></div><p class="ins"><b class="x">1</b><b>A</b> Read the company webpage. Answer the questions. '
          + ua("Прочитай сторінку компанії. Ти — Марина, Project Manager у BrightCode.") + '</p>' + WEB +
          "".join('<div class="row">%d. %s %s%s</div>' % (i + 1, q, sel("b1_%d" % (i + 1), o, 190), fb("b1_%d" % (i + 1))) for i, (q, o, _) in enumerate(Q1)) + ctl("b1"))
    Q1B = [("Who manages the company?", "Oleh"), ("Who designs the app screens?", "Iryna"), ("Who tests new features?", "Sofiia"), ("Which city are the clients from?", "Kraków")]
    for i, (_, a) in enumerate(Q1B): K["b1b_%d" % (i + 1)] = [a, a.lower()]
    s2 = ('<div class="bsec">Background</div><p class="ins"><b class="x">1</b><b>B</b> Ask and answer about the team. Write one word. Then ask your teacher one more question: <i>Who …? What does … do?</i> '
          + ua("Запитання з уроку 1.4: Who … ? — без does.") + '</p><details class="ad"><summary>🌐 Показати сторінку</summary>' + WEB + '</details>' +
          "".join('<div class="row">%d. %s %s%s</div>' % (i + 1, q, inp("b1b_%d" % (i + 1), 140), fb("b1b_%d" % (i + 1))) for i, (q, _) in enumerate(Q1B)) + ctl("b1b"))
    # 2 Ewa's message
    Q2 = [("Ewa works for …", ["a start-up in Warsaw", "BrightCode", "a bank in Kyiv"], "a start-up in Warsaw"), ("Zdrowo needs …", ["a mobile app", "a new office", "new monitors"], "a mobile app"),
          ("Ewa wants …", ["a short video call", "a trip to Kyiv", "a long email"], "a short video call"), ("The call is about …", ["30 minutes", "3 hours", "5 minutes"], "30 minutes"),
          ("Ewa wants to meet …", ["the project manager", "the HR manager", "the QA engineer"], "the project manager")]
    for i, (_, _, a) in enumerate(Q2): K["m2_%d" % (i + 1)] = [a]
    s3 = ('<div class="bsec">Task 1 <span class="sub">We want to meet you!</span></div><p class="ins"><b class="x">2</b><b>A</b> Read Ewa’s message. Choose the correct answer. '
          + ua("Нова клієнтка пише в BrightCode. Що вона хоче?") + '</p>' + EWA +
          "".join('<div class="row">%d. %s %s%s</div>' % (i + 1, q, sel("m2_%d" % (i + 1), o, 210), fb("m2_%d" % (i + 1))) for i, (q, o, _) in enumerate(Q2)) + ctl("m2"))
    F2 = [("Ми хочемо з вами познайомитися.", ["we want to meet you", "we want to meet you!"]), ("Ти вільна у вівторок о 11?", ["are you free on tuesday at 11:00", "are you free on tuesday at 11:00?", "are you free on tuesday at 11", "are you free on tuesday at 11?"]),
          ("Як щодо четверга?", ["how about thursday", "how about thursday?", "how about thursday morning", "how about thursday morning?"]), ("за варшавським часом", ["warsaw time", "(warsaw time)"])]
    for i, (_, a) in enumerate(F2): K["m2b_%d" % (i + 1)] = a
    s4 = ('<div class="bsec">Task 1</div><p class="ins"><b class="x">2</b><b>B</b> Find these phrases in Ewa’s message. Write them in English. '
          + ua("Знайди фрази в листі Еви.") + '</p><details class="ad"><summary>✉️ Показати лист</summary>' + EWA + '</details>' +
          "".join('<div class="row">%d. 🇺🇦 <b>%s</b><br>%s%s</div>' % (i + 1, u, inp("m2b_%d" % (i + 1), 330), fb("m2b_%d" % (i + 1))) for i, (u, _) in enumerate(F2)) + ctl("m2b"))
    # 3A calendar
    CAL = ('<p class="ins" style="font-size:15px">🕐 <b>Kyiv = Warsaw + 1 hour.</b> 11:00 Warsaw time = 12:00 Kyiv time. Maryna’s calendar is in <b>Kyiv time</b>.</p>'
           '<table class="cal"><tr><th>Kyiv time</th><th>Tue</th><th>Wed</th><th>Thu</th></tr>'
           '<tr><td>10:00</td><td class="b">daily call</td><td class="b">daily call</td><td class="b">daily call</td></tr>'
           '<tr><td>11:00</td><td class="f">free</td><td class="b">meeting with designers</td><td class="f">free</td></tr>'
           '<tr><td>12:00</td><td class="b">sprint planning</td><td class="f">free</td><td class="f">free</td></tr>'
           '<tr><td>14:00</td><td class="f">free</td><td class="b">call with a client</td><td class="b">lunch with the team</td></tr></table>')
    Q3 = [("Ewa: Tuesday at 11:00 Warsaw time. What time is it in Kyiv?", ["12:00", "10:00", "11:00"], "12:00"),
          ("Is Maryna free then?", ["No — she has sprint planning.", "Yes, she is free.", "No — she has the daily call."], "No — she has sprint planning."),
          ("Ewa: Thursday morning. Which time works for Maryna?", ["Thursday at 11:00 Kyiv time", "Thursday at 10:00 Kyiv time", "Thursday at 14:00 Kyiv time"], "Thursday at 11:00 Kyiv time"),
          ("Thursday at 11:00 Kyiv time is … Warsaw time.", ["10:00", "12:00", "11:00"], "10:00")]
    for i, (_, _, a) in enumerate(Q3): K["c3_%d" % (i + 1)] = [a]
    s5 = ('<div class="bsec">Task 2 <span class="sub">Find a time</span></div><p class="ins"><b class="x">3</b><b>A</b> Look at Maryna’s calendar. When can she meet Ewa? '
          + ua("Подивись календар Марини. Не забудь про різницю в часі!") + '</p>' + CAL +
          "".join('<div class="row">%d. %s<br>%s%s</div>' % (i + 1, q, radio("c3_%d" % (i + 1), o), fb("c3_%d" % (i + 1))) for i, (q, o, _) in enumerate(Q3)) + ctl("c3", "chkRad"))
    # 3B chat gap-fill
    CH = [("me", "Hi Ewa! Thank you for your message. ", "We want to meet you, too", "! 😊"),
          ("me", "Tuesday at 11:00 Warsaw time? ", "Sorry, I’m busy then", ". I have sprint planning."),
          ("me", "", "How about", " Thursday at 10:00 Warsaw time (11:00 Kyiv time)?"),
          ("th", "Thursday at 10:00? ", "That works for me", "!"),
          ("me", "Great! I’ll ", "send an invite", " for Google Meet."),
          ("th", "Perfect. ", "Talk soon", "!")]
    OPTS = sorted(set(c[2] for c in CH))
    rows = ""
    for i, (w, a, g, b) in enumerate(CH):
        k = "h3_%d" % (i + 1); K[k] = [g]
        rows += '<div class="m %s"><b>%s:</b> %s%s%s%s</div>' % (w, "Maryna" if w == "me" else "Ewa", a, sel(k, OPTS, 230), b, fb(k))
    s6 = ('<div class="bsec">Task 2</div><p class="ins"><b class="x">3</b><b>B</b> Maryna answers Ewa on LinkedIn. Complete the chat. Then read it aloud with your teacher. '
          + ua("Домовляємося про дзвінок. Обери фразу.") + '</p><div class="chat">' + rows + '</div>' + ctl("h3") +
          '<div class="card">🗣 Now practise with your teacher: she is Ewa and suggests a new day. Use your calendar. <i>Are you free on …? · How about …? · Does … work for you? · That works for me. · Sorry, I’m busy then.</i></div>')
    # 4 Speaking: the video call
    s7 = ('<div class="bsec">Task 3 <span class="sub">The video call</span></div><p class="ins"><b class="x">4</b><b>A</b> Prepare for the call. Write short answers about you and your team. '
          + ua("Готуємося до дзвінка: короткі відповіді. Можна про BrightCode або про свою справжню роботу.") + '</p>' +
          "".join('<div class="row"><b>%s</b><br>%s</div>' % (q, inp(k, 420, ph)) for k, q, ph in [
              ("p4_1", "What do you do?", "I’m a project manager."), ("p4_2", "Which team do you work in?", "I work in …"),
              ("p4_3", "What do you usually do every day?", "I usually … I often …"), ("p4_4", "What are you doing this week?", "This week I’m working on …"),
              ("p4_5", "Who do you work with?", "I work with … She / He …")]) +
          '<p class="hint">Use Unit 1: daily tasks (1.1) · plans for this week (1.2) · questions (1.3) · people and roles (1.4).</p>')

    # 4B–4D: the expressions from class (7 Dec) IN CONTEXT — one story: the Zdrowo demo moves earlier
    THREAD = [
      ("👨‍💼", "Oleh", "CEO", "Morning, team! ☀️ News from Zdrowo: Ewa wants the first demo <b>on Friday</b>, not next Wednesday. Can we <c ua='вкластися в дедлайн'>meet the deadline</c>?"),
      ("👨‍💻", "Andrii", "Back-end", "Hmm 😬 The payment system isn’t ready. If we start new features now, we’ll <c ua='зірвемо дедлайн'>miss the deadline</c>."),
      ("👩‍🔬", "Sofiia", "QA", "And I can’t <c ua='тестувати нові функції'>test new features</c> and <c ua='знаходити баги'>find bugs</c> in two days. We need one more QA engineer."),
      ("👩‍💼", "Kateryna", "HR", "I can <c ua='взяти на роботу'>hire</c> a freelance QA for two weeks 🙌 Don’t worry, nobody gets <c ua='звільнений'>fired</c> 😄"),
      ("👨‍💼", "Oleh", "CEO", "Great! @Maryna, can you <c ua='поставити нові дедлайни'>set new deadlines</c>? Then let’s <c ua='домовитися про дедлайн'>agree on a deadline</c> with Ewa."),
      ("👩‍💼", "Maryna", "PM", "Sure! I’ll <c ua='запланувати зустріч'>plan a meeting</c> with the team at 11, <c ua='організувати роботу в команді'>organize the work in my team</c> and <c ua='відстежувати задачі'>track tasks</c> in Jira every day."),
      ("👩‍🎨", "Iryna", "Design", "Friday <c ua='мені не підходить'>doesn’t work for me</c> — I’m off. <c ua='Четвер підходить?'>Does Thursday work</c> for everyone?"),
      ("👩‍💼", "Maryna", "PM", "Thursday <c ua='мені підходить'>works for me</c>. I’ll <c ua='поговорю з клієнткою'>talk to the client</c> today. We’re a good team — real <c ua='командні гравці'>team players</c>! 💪")]
    def thread(tips):
        out = ""
        for em, n, r, t in THREAD:
            body = re.sub(r"<c ua='([^']*)'>(.*?)</c>", (lambda m: '<span class="ch" tabindex="0" data-ua="%s">%s</span>' % (m.group(1), m.group(2))) if tips else (lambda m: m.group(2)), t)
            out += '<div class="sm"><div class="av">%s</div><div><b>%s</b> <span class="rl">%s</span><br>%s</div></div>' % (em, n, r, body)
        return '<div class="slack"><div class="sh"># zdrowo-app · BrightCode Slack</div>%s</div>' % out
    QB = [("What’s the problem?", ["Ewa wants the demo earlier — on Friday.", "Ewa doesn’t want the app.", "The office is closed on Friday."], "Ewa wants the demo earlier — on Friday."),
          ("What does Andrii think?", ["They can miss the deadline.", "They can meet the deadline easily.", "He wants to hire a new developer."], "They can miss the deadline."),
          ("What will Kateryna do?", ["hire a freelance QA", "fire a QA engineer", "test new features"], "hire a freelance QA"),
          ("What does Oleh ask Maryna to do?", ["set new deadlines and agree on a deadline with Ewa", "design the app screens", "find bugs"], "set new deadlines and agree on a deadline with Ewa"),
          ("What will Maryna do every day?", ["track tasks in Jira", "test new features", "hire people"], "track tasks in Jira"),
          ("Why doesn’t Friday work for Iryna?", ["She’s off.", "She has sprint planning.", "She is sick of the app."], "She’s off.")]
    for i, (_, _, a) in enumerate(QB): K["j4_%d" % (i + 1)] = [a]
    sJ = ('<div class="bsec">Task 3 <span class="sub">A busy week</span></div><p class="ins"><b class="x">4</b><b>B</b> Big news in the team chat! Read the Slack thread. Answer the questions. '
          + ua("Ева хоче демо раніше. Прочитай, що пише команда. Наведи / натисни на підкреслену фразу — побачиш переклад.") + '</p>' + thread(True) +
          "".join('<div class="row">%d. %s<br>%s%s</div>' % (i + 1, q, radio("j4_%d" % (i + 1), o), fb("j4_%d" % (i + 1))) for i, (q, o, _) in enumerate(QB)) + ctl("j4", "chkRad"))
    FIND = [("вкластися в дедлайн", ["meet the deadline"]), ("зірвати дедлайн", ["miss the deadline"]), ("взяти на роботу (найняти)", ["hire"]),
            ("поставити нові дедлайни", ["set new deadlines"]), ("домовитися про дедлайн", ["agree on a deadline"]), ("відстежувати задачі", ["track tasks"]),
            ("мені не підходить", ["doesn’t work for me", "doesn't work for me", "it doesn’t work for me", "it doesn't work for me"]), ("мені підходить", ["works for me", "it works for me", "that works for me"])]
    for i, (_, a) in enumerate(FIND): K["f4_%d" % (i + 1)] = a
    sF = ('<div class="bsec">Task 3</div><p class="ins"><b class="x">4</b><b>C</b> Find the phrases in the Slack thread. Write them in English. '
          + ua("Ці фрази ти чула на уроці. Знайди їх у чаті — тепер без підказок.") + '</p><details class="ad"><summary>💬 Показати чат</summary>' + thread(False) + '</details>' +
          "".join('<div class="row">%d. 🇺🇦 <b>%s</b><br>%s%s</div>' % (i + 1, u, inp("f4_%d" % (i + 1), 300), fb("f4_%d" % (i + 1))) for i, (u, _) in enumerate(FIND)) + ctl("f4"))
    RP = [("💬 Ewa (LinkedIn): <i>Hi Maryna! Can we move our call to Friday at 9:00 Warsaw time?</i><br><span class='ua'>🇺🇦 9:00 у Варшаві = 10:00 у Києві. О 10 у тебе daily call.</span>",
           ["Sorry, it doesn’t work for me because I have a daily call. How about 11:00 Kyiv time?", "Sorry, it don’t work for me. I have daily call.", "Yes, Friday works for me!"]),
          ("💬 Ewa: <i>11:00 Kyiv time is 10:00 for me. Perfect!</i> — your answer:",
           ["Great! That works for me. I’ll send an invite for Google Meet.", "Great! That work for me. I send invite.", "Sorry, I’m busy then."]),
          ("💬 Oleh: <i>Maryna, are we OK with the new deadline?</i>",
           ["Yes! We agreed on a deadline with Ewa: Thursday. I track tasks in Jira every day.", "Yes, we missed the deadline.", "Yes, I fire a new QA."]),
          ("💬 Kateryna: <i>The freelance QA starts tomorrow. Who can help him on day 1?</i>",
           ["Sofiia can. She tests new features and finds bugs.", "Sofiia can. She test new feature.", "Sofiia hires new people."]),
          ("💬 Andrii: <i>I’m worried. Can we really meet the deadline?</i>",
           ["Yes, I’m sure. We’re a good team and I organize the work every day.", "Yes, I sure. We good team.", "No, we always miss deadlines."])]
    for i, (_, o) in enumerate(RP): K["r4_%d" % (i + 1)] = [o[0]]
    import random as _r
    rows = ""
    for i, (q, o) in enumerate(RP):
        oo = o[:]; _r.Random(i + 7).shuffle(oo)
        rows += '<div class="row">%s<br>%s%s</div>' % (q, radio("r4_%d" % (i + 1), oo), fb("r4_%d" % (i + 1)))
    sK = ('<div class="bsec">Task 3 <span class="sub">Your replies</span></div><p class="ins"><b class="x">4</b><b>D</b> Now you are Maryna. Everybody writes to you! Choose the best reply. '
          + ua("Обери найкращу відповідь: правильна фраза + правильна форма (-s, I’m, a).") + '</p>' + rows + ctl("r4", "chkRad"))
    PLAN = [("cp_1", "1 👋 Start the call", "Hi Ewa! Nice to meet you. Thank you for your time.", "Привітайся і подякуй."),
            ("cp_2", "2 🙋 About me (2–3 sentences)", "I’m a project manager at BrightCode. I plan meetings and …", "Хто ти і що робиш (з 4D)."),
            ("cp_3", "3 👥 My team (2 people)", "Iryna is our UX designer. She designs … · Andrii works on …", "Хто є хто: designs / works on / tests."),
            ("cp_4", "4 ❓ Questions for Ewa (3 questions)", "How many people work at Zdrowo? · What do your clients need? · When do you need the app?", "Три питання клієнтці."),
            ("cp_5", "5 ✅ Next steps + goodbye", "Next steps: I send you our prices by Friday. Does that work for you? Talk soon!", "Що далі і коли + прощання.")]
    sP = ('<div class="bsec">Task 3 <span class="sub">Your call plan</span></div><p class="ins"><b class="x">4</b><b>E</b> On Thursday <b>you lead the call</b> with Ewa (your teacher). Write your plan — short sentences. '
          + ua("У четвер ти ведеш дзвінок. Напиши свій план: що скажеш на кожному кроці. Можна дивитися в нього під час дзвінка.") + '</p>' +
          "".join('<p class="ins" style="margin:14px 0 4px"><b>%s</b> %s</p>%s' % (t, ua(u), ta(k, ph, 52)) for k, t, ph, u in PLAN) +
          '<div class="card">🎙 Read your plan aloud 2 times before Thursday. You can send me a voice message in Telegram.</div>')
    s8 = ('<div class="bsec">Task 3</div><p class="ins"><b class="x">4</b><b>F</b> The video call: <b>you lead it</b>. Your teacher is Ewa. Use your plan from 4E. Ewa may ask about the new deadline! '
          + ua("Відеодзвінок: ти ведеш розмову за своїм планом, вчителька — Ева.") + '</p>'
          '<div class="role r1"><b>You — Maryna, Project Manager at BrightCode</b><br>1 Say hello and thank Ewa. 2 Introduce yourself and your job. 3 Talk about your team (who does what). '
          '4 Ask Ewa 2–3 questions about Zdrowo. 5 Agree on next steps.</div>'
          '<div class="role r2"><b>Teacher — Ewa, Marketing Manager at Zdrowo</b><br>Ask about Maryna’s job, the team and a usual day. Answer her questions about Zdrowo.</div>'
          '<div class="card" style="font-size:15.5px"><b>Help:</b> Hi Ewa, nice to meet you! · Thank you for your time. · I’m a project manager. I plan the work and … · '
          'Our team: Iryna is our designer. She … · How many people work at Zdrowo? · What do your clients need? · When do you need the app? · Next steps: I send you … by Friday. · Talk soon!</div>'
          + ta("d4b", "Notes after the call: …", 70))
    # 5 Writing
    s9 = ('<div class="bsec wr">Task 4 <span class="sub">Writing</span></div><p class="ins"><b class="x">5</b>Write a short follow-up message to Ewa after the call (40–60 words). '
          + ua("Повідомлення після дзвінка: подякуй, нагадай, про що говорили, наступні кроки.") + '</p>'
          '<div class="card" style="font-size:15.5px">1 Thank you for the call. · 2 What we talked about. · 3 Next steps (what + when). · 4 Talk soon!</div>'
          + ta("w5", "Hi Ewa,\nThank you for the call today. …", 130) +
          '<p class="hint" id="w5n">0 words</p><button class="btn l" onclick="model(\'m5\')">Show an example</button><div class="model" id="m5">Hi Ewa,\n'
          'Thank you for the call today. It was nice to meet you! We talked about the Zdrowo app and our team.\nNext steps: Iryna sends you some app designs on Monday, and I send you our prices by Friday.\n'
          'Talk soon!\nMaryna, Project Manager, BrightCode</div>'
          '<div style="margin-top:20px">%s</div>' % (SELF % "I can read a company webpage, arrange a video call and talk about my job and my team. How well can you do this now?"))
    JS = CSS + r"""
document.addEventListener("click",e=>{const c=e.target.closest(".ch");document.querySelectorAll(".ch.on").forEach(x=>{if(x!==c)x.classList.remove("on")});if(c)c.classList.toggle("on")});
document.addEventListener("input",e=>{if(e.target.dataset&&e.target.dataset.k==="w5"){const n=(e.target.value.trim().match(/\S+/g)||[]).length;$("w5n").textContent=n+" words"}});"""
    secs = [("1A", s1), ("1B", s2), ("2A", s3), ("2B", s4), ("3A", s5), ("3B", s6), ("4A", s7), ("4B", sJ), ("4C", sF), ("4D", sK), ("4E", sP), ("4F", s8), ("5", s9)]
    sk = {"b1": "reading", "b1b": "reading", "m2": "reading", "m2b": "vocabulary", "c3": "reading", "h3": "vocabulary", "j4": "reading", "f4": "vocabulary", "r4": "vocabulary"}
    return page("1.5", "Business workshop: We want to meet you", "LESSON", "Learners can read a company webpage, arrange a video call and talk about their job and team.",
                "BP A2 1.5 Business workshop: We want to meet you · Lesson", CODE, secs, K, VOC, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2,
                footer="Business workshop 1 · IT version: BrightCode × Zdrowo. ", extra_js=VJS + JS, skills=sk)

out = os.path.join(ROOT, "all"); os.makedirs(out, exist_ok=True)
h = build(); open(os.path.join(out, "lesson.html"), "w").write(h); print("ok", len(h))
