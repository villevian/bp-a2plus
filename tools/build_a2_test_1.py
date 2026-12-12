"""Business Partner A2 · Unit 1 TEST — our IT version of Unit 1 (1.1 jobs & daily tasks · 1.2 work plan · 1.3 questions · 1.4 people & roles · 1.5 arranging a call).
Same mechanics as the Unit 7 test: ONE try per task (Check locks the answers), Ukrainian meaning hints instead of first letters,
writing + speaking marked by the teacher. Ukrainian instructions under every task (Maryna ≈ A1+).
Usage: python3 build_a2_test_1.py ROOT_LESSON_DIR(1-5) [STUDENT_CODE] -> ROOT/all/test.html
"""
import sys, os, re
from bp_page import page, fb, sel, inp, ta, ctl, SELF
ROOT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
ACC, ACC2, DARK, GR2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
K = {}
def ua(t): return '<span class="ua">🇺🇦 %s</span>' % t
def pts(n): return '<p class="hint" style="text-align:right;margin:4px 0 0">— / %d points</p>' % n
def h(sec, num, txt, u): return '<div class="bsec">%s</div><p class="ins"><b class="x">%s</b>%s %s</p>' % (sec, num, txt, ua(u))
def gap(k, w=150): return inp(k, w)
def tc(p): return ('<div class="tctl"><input type="hidden" class="g" data-k="lock_%s"><button class="btn" id="tb_%s" onclick="tChk(\'%s\')">Check</button>'
                   '<span class="res" id="r_%s"></span><span class="hint" id="tw_%s" style="margin-left:10px">One try only: after Check you can’t change your answers.</span></div>') % (p, p, p, p, p)

# 1 — VOCABULARY, all lessons mixed (typed, UA hint)
I1 = [("Oleh writes code every day. He’s a ", "(розробник)", ".", ["developer", "a developer"]),                         # 1.1
      ("Can you ", "(відстежувати задачі)", " in Jira every day?", ["track tasks", "track the tasks"]),                      # 1.5
      ("I need a quiet place for the call. Can you ", "(забронювати переговорну)", " for 2 p.m.?", ["book a meeting room", "book the meeting room"]),  # 1.2
      ("I work a lot, so at 1 p.m. I always ", "(роблю перерву)", " and have lunch.", ["take a break"]),                        # 1.3
      ("Kateryna works in HR. She ", "(бере на роботу)", " new people.", ["hires"]),                                           # 1.4
      ("The demo is on Friday. Can we ", "(вкластися в дедлайн)", "?", ["meet the deadline"]),                                  # 1.5
      ("Please ", "(розішли порядок денний)", " before the meeting.", ["send out the agenda"]),                                   # 1.2
      ("Users like the app. Their ", "(відгук)", " is very good.", ["feedback"]),                                               # 1.1/1.3
      ("Our office has a gym, but I usually ", "(працюю з дому)", " on Fridays.", ["work from home"]),                          # 1.3
      ("Sofiia is a QA engineer. She tests new features and ", "(знаходить баги)", ".", ["finds bugs"])]                         # 1.4
for i, (_, _, _, a) in enumerate(I1): K["t1_%d" % (i + 1)] = a
s1 = (h("Language · Vocabulary (Unit 1)", "1", "Complete the sentences. The Ukrainian hint tells you the meaning. Write the English word or phrase.", "Слова з усіх уроків Unit 1. Напиши англійською — підказка в дужках.") +
      '<div class="row ex0"><i>0 Iryna draws app screens in Figma. She’s a <b>designer</b> <span class="hint">(дизайнерка)</span>.</i></div>' +
      "".join('<div class="row">%d %s%s <span class="hint">%s</span>%s</div>' % (i + 1, a, gap("t1_%d" % (i + 1), 200), u, c) for i, (a, u, c, _) in enumerate(I1)) + tc("t1") + pts(10))

# 2 — PHRASES in one story, all lessons mixed (box, two extra)
BOX2 = ["this is", "Nice to meet you, too", "What do you do", "How often", "Are you available on", "I’m busy then", "How about", "That works for me", "See you then", "Who manages"]
A2 = ["this is", "Nice to meet you, too", "What do you do", "Who manages", "How often", "Are you available on", "I’m busy then", "How about"]
for i, a in enumerate(A2): K["t2_%d" % (i + 1)] = [a]
g2 = [sel("t2_%d" % (i + 1), sorted(BOX2, key=str.lower), 210) for i in range(len(A2))]
s2 = (h("Language · Useful phrases (Unit 1)", "2", "Maryna’s first day. Complete the conversation with phrases from the box. There are <b>two extra</b> phrases.", "Фрази з усіх уроків в одній розмові. Дві фрази зайві.") +
      '<p class="hint">Box: <b>%s</b></p>' % " · ".join(sorted(BOX2, key=str.lower)) +
      ('<div class="card" style="max-width:740px;line-height:2.5"><b>Oleh:</b> Maryna, ¹%s Sofiia, our QA engineer.<br><b>Maryna:</b> Nice to meet you, Sofiia!<br><b>Sofiia:</b> ²%s! ³%s, Maryna?<br>'
       '<b>Maryna:</b> I’m a project manager. ⁴%s the QA team?<br><b>Sofiia:</b> I do! 🙂<br><b>Maryna:</b> ⁵%s do you have QA meetings?<br><b>Sofiia:</b> Every week. Let’s talk more. ⁶%s Monday at 10?<br>'
       '<b>Maryna:</b> Sorry, ⁷%s — I have the daily call. ⁸%s Monday at 11?<br><b>Sofiia:</b> Perfect! 👍</div>') % tuple(g2) + tc("t2") + pts(8))

# 3 — GRAMMAR mixed in one text: Present Simple / Continuous / questions / he-she-it -s
I3 = [("usually / start", ["usually start"]), ("work", ["’m working", "'m working", "am working"]), ("manage", ["manages"]), ("not / work", ["doesn’t work", "doesn't work", "does not work"]),
      ("test", ["is testing", "’s testing", "'s testing"]), ("you / often / work", ["Do you often work", "do you often work"]), ("have", ["have"]), ("Who / design", ["Who designs", "who designs"])]
for i, (_, a) in enumerate(I3): K["t3_%d" % (i + 1)] = a
g3 = ['%s <span class="hint">(%s)</span>' % (gap("t3_%d" % (i + 1), 170), v) for i, (v, _) in enumerate(I3)]
s3 = (h("Language · Grammar (Unit 1)", "3", "Complete the text. Write the correct form: <b>Present Simple</b> (usually, every day), <b>Present Continuous</b> (now, this week) or a <b>question</b>.", "Уся граматика юніту в одному тексті. Пиши форму сама.") +
      ('<div class="card" style="max-width:740px;line-height:2.5"><b>📓 A new week at BrightCode</b><br>I ¹%s work at 9, but this week I ²%s from home. '
       'Oleh ³%s the company. He ⁴%s on Fridays. Right now Sofiia ⁵%s the new app for Zdrowo.<br>Ewa asks me: “⁶%s from home?” — “Yes, on Fridays. And we ⁷%s a daily call every morning at 10.”<br>'
       'Ewa: “And ⁸%s the app screens?” — “Iryna does!”</div>') % tuple(g3) + tc("t3") + pts(8))

# 4 — QUESTIONS word order, all lessons mixed
I4 = [("you / How often / call customers / do", ["How often do you call customers?"]), ("working on / are / What / you / this week", ["What are you working on this week?"]),
      ("your office / have / Does / a gym", ["Does your office have a gym?"]), ("manages / the mobile team / Who", ["Who manages the mobile team?"]),
      ("Oleh / Which team / manage / does", ["Which team does Oleh manage?"]), ("free / on Monday / you / Are", ["Are you free on Monday?"])]
for i, (_, a) in enumerate(I4): K["t4_%d" % (i + 1)] = a
s4 = (h("Language · Questions (Unit 1)", "4", "Put the words in order to make questions.", "Склади питання з усіх уроків. Не забудь знак питання.") +
      '<div class="row ex0"><i>0 is / What / your job → <b>What is your job?</b></i></div>' +
      "".join('<div class="row">%d <i>%s</i><br>%s</div>' % (i + 1, q, gap("t4_%d" % (i + 1), 380)) for i, (q, _) in enumerate(I4)) + tc("t4") + pts(6))

# 5 — READING, one text with everything from the unit
TXT = ('<div class="card" style="max-width:740px;line-height:1.75">💬 <b>Oleh</b> · #general<br>Hi everyone! 👋 Please welcome <b>Anna</b>, our new UX designer. She works in the mobile team with Iryna. '
       'Anna usually starts work at 10 and she often works from home on Fridays. This week she’s preparing her first designs for the Zdrowo app.<br>'
       'Anna, a few things: we have a daily call every morning at 10. The kitchen area is on the 2nd floor, and there’s a quiet room for calls next to it. '
       'Sofiia tests new features and finds bugs — ask her about the app. Kateryna works in HR — ask her about your laptop.<br>'
       'The Zdrowo demo is on Thursday. Can we meet the deadline? Let’s have a short call today. Are you available at 3? 🙂</div>')
T5 = [("Anna is a new developer.", "F"), ("Anna often works from home on Fridays.", "T"), ("This week Anna is preparing designs for Zdrowo.", "T"),
      ("The quiet room is on the 1st floor.", "F"), ("Anna should ask Kateryna about the app.", "F"), ("Oleh wants a short call today.", "T")]
for i, (_, a) in enumerate(T5): K["t5_%d" % (i + 1)] = [a]
s5 = (h("Skills · Reading", "5", "Read Oleh’s message. True (T) or false (F)?", "Прочитай повідомлення. Правда (T) чи неправда (F)?") + TXT +
      '<div class="row ex0"><i>0 Anna works in the mobile team. → <b>T</b></i></div>' +
      "".join('<div class="row">%d %s %s</div>' % (i + 1, q, sel("t5_%d" % (i + 1), ["T", "F"], 70)) for i, (q, _) in enumerate(T5)) + tc("t5") + pts(6))

# 8 — writing (teacher marks)
s8 = (h("Skills · Writing", "6", "You join a new team. Write a <b>Slack message</b> to introduce yourself (<b>40–60 words</b>).", "Напиши про себе в Slack новій команді: 40–60 слів.") +
      '<p class="hint">Include: your name and job · your team · what you usually do (2 things) · what you’re working on this week · one question to the team.</p>' +
      ta("t8_text", "Hi everyone! 👋 I’m … I’m a … I work in …", 150) + '<p class="hint" id="wc8">0 words</p>' +
      '<p class="hint">Your teacher marks this task (10 points): content, Present Simple / Continuous, Unit 1 words, organisation.</p>' + pts(10))

# 9 — speaking (voice message, teacher marks)
CL9 = ["Hi, I’m … I’m a … at …", "I work in … / I work with …", "I usually … I often … I never …", "This week I’m working on …",
       "Our team: … manages … · … designs … · … tests …", "I’m free on … / It works for me.", "Thank you! Talk soon!"]
s9 = (h("Speaking · Voice message", "7", "Record a <b>voice message (1–2 minutes)</b> and send it to your teacher in <b>Telegram</b>: introduce yourself and your team. Don’t read — look at the list only. Tick what you used.",
        "Запиши голосове (1–2 хв) і надішли в Telegram: розкажи про себе і свою команду. Не читай — тільки підглядай у список.") +
      "".join('<label class="row" style="display:block;cursor:pointer"><input type="checkbox" class="c9" data-i="%d" onchange="c9()"> %s</label>' % (i + 1, c) for i, c in enumerate(CL9)) + '<input type="hidden" class="g" data-k="t9_used">' +
      '<p class="hint">Your teacher marks the speaking task (10 points): content, he / she / it + -s, Unit 1 phrases, fluency.</p>' + pts(10) +
      '<p class="ins" style="margin-top:16px">✅ When you finish all 7 tasks and send your voice message, press <b>Send to my teacher</b>.</p>' +
      '<div style="margin-top:20px">%s</div>' % (SELF % "How did the test go? How well do you know Unit 1 now?"))

src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_a2_test_7.py")).read()
m = re.search(r"^XJS = .*$", src, re.M); ns = {}; exec(m.group(0), ns); XJS = ns["XJS"]
XJS = XJS.replace("n>=80&&n<=100", "n>=40&&n<=60").replace("n>100", "n>60")
XJS += """
function c9(){const h=document.querySelector('.g[data-k="t9_used"]');h.value=[...document.querySelectorAll('.c9:checked')].map(x=>x.dataset.i).join(',');if(typeof later==='function')later()}
(()=>{const _af=window.afterFill;window.afterFill=()=>{_af&&_af();const u=(_hv('t9_used')||'').split(',');document.querySelectorAll('.c9').forEach(x=>x.checked=u.includes(x.dataset.i))}})();
document.head.insertAdjacentHTML("beforeend","<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}.ex0{color:#2a5fb0;background:#eef4ff;border-left:4px solid #3b7dd8;border-radius:8px;padding:6px 12px}.ex0 b{color:#1d4fa0}.ex0 .hint{color:#5b7fc0}</style>");
"""
OUT = "Unit 1 test — everything from 1.1–1.5 mixed in every task. ONE try per task: after Check you can’t change your answers. Vocabulary 10 · Phrases 8 · Grammar 8 · Questions 6 · Reading 6 · Writing 10 · Speaking 10. Total 58."
SK = {"t1": "vocabulary", "t2": "vocabulary", "t3": "grammar:Present Simple vs Continuous", "t4": "grammar:Questions", "t5": "reading"}
secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s8), ("7", s9)]
h_ = page("1", "Unit 1 Test", "TEST · UNIT 1", OUT, "BP A2 Unit 1 · Test", CODE, secs, K, None, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2,
          footer="BrightCode and Zdrowo are invented companies. ", extra_js=XJS, skills=SK)
d = os.path.join(ROOT, "all"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "test.html"), "w").write(h_); print("ok", d, len(h_))
