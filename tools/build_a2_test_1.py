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

# 1 — jobs and tasks (1.1), typed with a UA hint
I1 = [("Oleh writes code every day. He’s a ", "(розробник)", ".", ["developer", "a developer", "software developer"]),
      ("Sofiia ", "(аналізує)", " data and makes charts for the team.", ["analyses", "analyzes"]),
      ("I ", "(телефоную)", " customers every morning.", ["call", "phone"]),
      ("Our team has a short ", "(коротка щоденна зустріч команди)", " every morning at 10.", ["stand-up", "standup", "stand up", "daily call", "daily stand-up", "daily meeting"]),
      ("Users like the app. Their ", "(відгук)", " is very good.", ["feedback"])]
for i, (_, _, _, a) in enumerate(I1): K["t1_%d" % (i + 1)] = a
s1 = (h("Language · 1.1 Jobs and tasks", "1", "Complete the sentences. The Ukrainian hint tells you the meaning.", "Напиши англійське слово. Підказка в дужках — переклад.") +
      '<div class="row"><i>0 Iryna draws app screens in Figma. She’s a <b>designer</b> <span class="hint">(дизайнерка)</span>.</i></div>' +
      "".join('<div class="row">%d %s%s <span class="hint">%s</span>%s</div>' % (i + 1, a, gap("t1_%d" % (i + 1), 170), u, c) for i, (a, u, c, _) in enumerate(I1)) + tc("t1") + pts(5))

# 2 — present simple + frequency (1.1)
I2 = [("Maryna usually ", "(answer)", " messages in the morning.", ["answers"]),
      ("Andrii never ", "(travel)", " for work.", ["travels"]),
      ("My manager ", "(not / work)", " on Fridays.", ["doesn’t work", "doesn't work", "does not work"]),
      ("", "(you / often / go)", " to meetings? — Yes, every day.", ["Do you often go", "do you often go"]),
      ("We sometimes ", "(do)", " research for new features.", ["do"]),
      ("Sofiia ", "(always / test)", " the app before a release.", ["always tests"])]
for i, (_, _, _, a) in enumerate(I2): K["t2_%d" % (i + 1)] = a
s2 = (h("Language · 1.1 Present Simple", "2", "Write the verb in the Present Simple. Put the frequency word in the right place.", "Present Simple: he / she / it + -s; заперечення — doesn’t; питання — Do / Does. Слова always, often… — перед дієсловом.") +
      '<div class="row"><i>0 I <b>usually start</b> (usually / start) work at 9.</i></div>' +
      "".join('<div class="row">%d %s%s <span class="hint">%s</span>%s</div>' % (i + 1, a, gap("t2_%d" % (i + 1), 190), u, c) for i, (a, u, c, _) in enumerate(I2)) + tc("t2") + pts(6))

# 3 — Present Simple vs Continuous in one Slack update (1.2)
I3 = [("prepare", ["’m preparing", "'m preparing", "am preparing", "i'm preparing", "i’m preparing"]), ("design", ["is designing", "’s designing", "'s designing"]),
      ("usually / work", ["usually works"]), ("not / come", ["isn’t coming", "isn't coming", "is not coming", "’s not coming", "'s not coming"]),
      ("have", ["have"])]
for i, (_, a) in enumerate(I3): K["t3_%d" % (i + 1)] = a
g3 = [gap("t3_%d" % (i + 1), 160) for i in range(5)]
s3 = (h("Language · 1.2 Work plan", "3", "Complete Maryna’s Slack update: <b>Present Simple</b> (usually, every day) or <b>Present Continuous</b> (now, this week)?", "Що відбувається зараз / цього тижня — am / is / are + -ing. Що буває завжди / зазвичай — Present Simple.") +
      ('<div class="card" style="max-width:720px;line-height:2.3">💬 <b>Maryna</b> · #team<br>Hi team! This week I ¹%s (prepare) a presentation for Zdrowo. Iryna ²%s (design) the app screens right now. '
       'Andrii ³%s (usually / work) from the office, but today he ⁴%s (not / come) — he’s at the dentist. We ⁵%s (have) our daily call at 10, as always. 🙂</div>') % tuple(g3) +
      '<p class="hint">Write the full verb form, e.g. <i>’m preparing</i> or <i>am preparing</i>.</p>' + tc("t3") + pts(5))

# 4 — arranging a time (1.2 / 1.5), box with one extra
BOX4 = ["Are you free on", "I’m busy then", "How about", "That works for me", "See you then", "I’ll send an invite"]
A4 = ["Are you free on", "I’m busy then", "How about", "That works for me", "See you then"]
for i, a in enumerate(A4): K["t4_%d" % (i + 1)] = [a]
g4 = [sel("t4_%d" % (i + 1), sorted(BOX4), 200) for i in range(5)]
s4 = (h("Language · 1.2 & 1.5 Arranging a call", "4", "Complete the chat with phrases from the box. There is <b>one extra</b> phrase.", "Обери фразу. Одна зайва.") +
      '<p class="hint">Box: <b>%s</b></p>' % " · ".join(sorted(BOX4)) +
      ('<div class="card" style="max-width:720px;line-height:2.4"><b>Ewa:</b> Hi Maryna! ¹%s Monday at 10 Kyiv time?<br><b>Maryna:</b> Sorry, ²%s — I have our daily call.<br>'
       '<b>Maryna:</b> ³%s Monday at 11?<br><b>Ewa:</b> Monday at 11? ⁴%s!<br><b>Maryna:</b> Great. ⁵%s! 👋</div>') % tuple(g4) + tc("t4") + pts(5))

# 5 — questions word order (1.3)
I5 = [("you / How often / work from home / do", ["How often do you work from home?"]), ("your office / have / Does / a gym", ["Does your office have a gym?"]),
      ("is / Where / the kitchen area", ["Where is the kitchen area?"]), ("your lunch break / How long / is", ["How long is your lunch break?"]),
      ("get to work / you / How / do", ["How do you get to work?"])]
for i, (_, a) in enumerate(I5): K["t5_%d" % (i + 1)] = a
s5 = (h("Language · 1.3 Questions", "5", "Put the words in order to make questions for an employee survey.", "Склади питання. Не забудь знак питання.") +
      '<div class="row"><i>0 is / What / your job → <b>What is your job?</b></i></div>' +
      "".join('<div class="row">%d <i>%s</i><br>%s</div>' % (i + 1, q, gap("t5_%d" % (i + 1), 380)) for i, (q, _) in enumerate(I5)) + tc("t5") + pts(5))

# 6 — people & roles, subject/object questions (1.4)
I6 = [("Josie, ", ["this is", "it is", "she is"], " Maryna. She’s our new project manager.", "this is"),
      ("Nice to meet you. — Nice to meet you, ", ["too", "also", "again"], ".", "too"),
      ("", ["Who manages", "Who does manage"], " the mobile team? — Oleh.", "Who manages"),
      ("Which team ", ["does Oleh manage", "Oleh manages"], "? — The mobile team.", "does Oleh manage"),
      ("What ", ["do you do", "are you do"], "? — I’m a QA engineer.", "do you do"),
      ("Kateryna works in HR. She ", ["hires", "fires"], " new people.", "hires")]
for i, (_, _, _, a) in enumerate(I6): K["t6_%d" % (i + 1)] = [a]
s6 = (h("Language · 1.4 People and roles", "6", "Choose the correct words.", "Who + дієслово (без does) — коли питаємо про людину.") +
      "".join('<div class="row">%d %s%s%s</div>' % (i + 1, a, sel("t6_%d" % (i + 1), o, 190), b) for i, (a, o, b, _) in enumerate(I6)) + tc("t6") + pts(6))

# 7 — reading in context (1.5 + lesson chunks)
THREAD = ('<div class="card" style="max-width:720px;line-height:1.7">💬 <b>#zdrowo-app</b><br>'
          '<b>Oleh:</b> Ewa wants the demo on Wednesday, not Friday. Can we meet the deadline?<br>'
          '<b>Sofiia:</b> I can test the new features on Monday and Tuesday. I think we can do it.<br>'
          '<b>Kateryna:</b> I’m hiring a new designer this week, but he starts in January.<br>'
          '<b>Maryna:</b> OK! I’ll track tasks in Jira every day. Wednesday at 2 works for me. I’ll send Ewa an invite.<br>'
          '<b>Iryna:</b> Wednesday doesn’t work for me — I’m off. But my screens are ready on Tuesday. 👍</div>')
T7 = [("The demo is on Friday now.", "F"), ("Sofiia thinks they can meet the deadline.", "T"), ("The new designer starts this week.", "F"),
      ("Maryna will send Ewa an invite.", "T"), ("Iryna can join the demo on Wednesday.", "F")]
for i, (_, a) in enumerate(T7): K["t7_%d" % (i + 1)] = [a]
s7 = (h("Skills · Reading", "7", "Read the team chat. True (T) or false (F)?", "Прочитай чат. Правда (T) чи неправда (F)?") + THREAD +
      '<div class="row"><i>0 Ewa wants a demo. → <b>T</b></i></div>' +
      "".join('<div class="row">%d %s %s</div>' % (i + 1, q, sel("t7_%d" % (i + 1), ["T", "F"], 70)) for i, (q, _) in enumerate(T7)) + tc("t7") + pts(5))

# 8 — writing (teacher marks)
s8 = (h("Skills · Writing", "8", "You join a new team. Write a <b>Slack message</b> to introduce yourself (<b>40–60 words</b>).", "Напиши про себе в Slack новій команді: 40–60 слів.") +
      '<p class="hint">Include: your name and job · your team · what you usually do (2 things) · what you’re working on this week · one question to the team.</p>' +
      ta("t8_text", "Hi everyone! 👋 I’m … I’m a … I work in …", 150) + '<p class="hint" id="wc8">0 words</p>' +
      '<p class="hint">Your teacher marks this task (10 points): content, Present Simple / Continuous, Unit 1 words, organisation.</p>' + pts(10))

# 9 — speaking (voice message, teacher marks)
CL9 = ["Hi, I’m … I’m a … at …", "I work in … / I work with …", "I usually … I often … I never …", "This week I’m working on …",
       "Our team: … manages … · … designs … · … tests …", "I’m free on … / It works for me.", "Thank you! Talk soon!"]
s9 = (h("Speaking · Voice message", "9", "Record a <b>voice message (1–2 minutes)</b> and send it to your teacher in <b>Telegram</b>: introduce yourself and your team. Don’t read — look at the list only. Tick what you used.",
        "Запиши голосове (1–2 хв) і надішли в Telegram: розкажи про себе і свою команду. Не читай — тільки підглядай у список.") +
      "".join('<label class="row" style="display:block;cursor:pointer"><input type="checkbox" class="c9" data-i="%d" onchange="c9()"> %s</label>' % (i + 1, c) for i, c in enumerate(CL9)) + '<input type="hidden" class="g" data-k="t9_used">' +
      '<p class="hint">Your teacher marks the speaking task (10 points): content, he / she / it + -s, Unit 1 phrases, fluency.</p>' + pts(10) +
      '<p class="ins" style="margin-top:16px">✅ When you finish all tasks and send your voice message, press <b>Send to my teacher</b>.</p>' +
      '<div style="margin-top:20px">%s</div>' % (SELF % "How did the test go? How well do you know Unit 1 now?"))

src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_a2_test_7.py")).read()
m = re.search(r"^XJS = .*$", src, re.M); ns = {}; exec(m.group(0), ns); XJS = ns["XJS"]
XJS = XJS.replace("n>=80&&n<=100", "n>=40&&n<=60").replace("n>100", "n>60")
XJS += """
function c9(){const h=document.querySelector('.g[data-k="t9_used"]');h.value=[...document.querySelectorAll('.c9:checked')].map(x=>x.dataset.i).join(',');if(typeof later==='function')later()}
(()=>{const _af=window.afterFill;window.afterFill=()=>{_af&&_af();const u=(_hv('t9_used')||'').split(',');document.querySelectorAll('.c9').forEach(x=>x.checked=u.includes(x.dataset.i))}})();
document.head.insertAdjacentHTML("beforeend","<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}</style>");
"""
OUT = "Unit 1 test: jobs and tasks, Present Simple and Continuous, questions, people and roles, arranging a call. ONE try per task: after Check you can’t change your answers. Language 32 · Reading 5 · Writing 10 · Speaking 10. Total 57."
SK = {"t1": "vocabulary", "t2": "grammar:Present Simple", "t3": "grammar:Present Simple vs Continuous", "t4": "vocabulary", "t5": "grammar:Questions", "t6": "grammar:Subject and object questions", "t7": "reading"}
secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6), ("7", s7), ("8", s8), ("9", s9)]
h_ = page("1", "Unit 1 Test", "TEST · UNIT 1", OUT, "BP A2 Unit 1 · Test", CODE, secs, K, None, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2,
          footer="BrightCode and Zdrowo are invented companies. ", extra_js=XJS, skills=SK)
d = os.path.join(ROOT, "all"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "test.html"), "w").write(h_); print("ok", d, len(h_))
