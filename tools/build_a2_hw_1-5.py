"""Business Partner A2 · 1.5 Workshop — HOMEWORK after the 12 Dec lesson (BrightCode × Strovo call, team roles, scheduling,
Present Simple vs Continuous, questions, it takes / it took, prepositions). No ready-made answers in the writing task.
Usage: python3 build_a2_hw_1-5.py OUT.html [STUDENT_CODE]
"""
import sys, os
from bp_page import page, fb, sel, inp, ta, ctl, SELF
from vocab_a2 import lesson
import vcard
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
ACC, ACC2, DARK, GR2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
_, GROUPS = lesson("1.5")
VOC, VJS = vcard.build(GROUPS, ACC, ACC2, DARK, show_uk=True)
def ua(t): return '<span class="ua">🇺🇦 %s</span>' % t
K = {}

# A — workplace phrases from the lesson
A = [("відстежувати задачі", "track tasks"), ("забронювати переговорну", "book a meeting room"), ("зробити перерву", "take a break"),
     ("вкластися в дедлайн", "meet the deadline"), ("розіслати (план, запрошення)", "send out"), ("знаходити баги", "find bugs"),
     ("працювати з дому", "work from home"), ("складатися з", "consist of"), ("залежати від", "depend on")]
OPT = sorted(e for _, e in A)
for i, (_, e) in enumerate(A): K["a_%d" % (i + 1)] = [e]
s1 = ('<div class="bsec">Vocabulary</div><p class="ins"><b class="x">A</b>Match. ' + ua("Знайди англійську фразу з нашого уроку.") + '</p>' +
      "".join('<div class="row">%d. %s → %s%s</div>' % (i + 1, u, sel("a_%d" % (i + 1), OPT, 220), fb("a_%d" % (i + 1))) for i, (u, _) in enumerate(A)) + ctl("a"))

# B — team roles: who does what
B = [("A project manager", "plans meetings and sets deadlines"), ("A designer", "designs the app screens"),
     ("A backend developer", "works on the payment system"), ("A QA engineer", "tests new features and finds bugs"),
     ("An HR manager", "hires new people"), ("A CEO", "manages the company")]
BOPT = sorted(d for _, d in B)
for i, (_, d) in enumerate(B): K["b_%d" % (i + 1)] = [d]
s2 = ('<div class="bsec">Vocabulary</div><p class="ins"><b class="x">B</b>Our BrightCode team. Who does what? ' + ua("Хто що робить у команді?") + '</p>' +
      "".join('<div class="row">%d. %s %s%s</div>' % (i + 1, r, sel("b_%d" % (i + 1), BOPT, 300), fb("b_%d" % (i + 1))) for i, (r, _) in enumerate(B)) + ctl("b"))

# C — questions: put the words in order
C = [("people / How / work / many / at Strovo", ["How many people work at Strovo?"]),
     ("your clients / What / need / do", ["What do your clients need?"]),
     ("the app / do / need / When / you", ["When do you need the app?"]),
     ("have / How often / QA meetings / you / do", ["How often do you have QA meetings?"]),
     ("have / Does / a gym / your office", ["Does your office have a gym?"]),
     ("on / What / working / are / you / this week", ["What are you working on this week?"]),
     ("does / Which team / manage / Oleh", ["Which team does Oleh manage?"]),
     ("on Monday / you / Are / available", ["Are you available on Monday?"])]
for i, (_, a) in enumerate(C): K["c_%d" % (i + 1)] = a
s3 = ('<div class="bsec">Questions</div><p class="ins"><b class="x">C</b>Put the words in order to make questions. ' +
      ua("Склади питання. Як на нашому дзвінку з клієнтом.") + '</p>' +
      "".join('<div class="row">%d. <i>%s</i><br>%s%s</div>' % (i + 1, w, inp("c_%d" % (i + 1), 380), fb("c_%d" % (i + 1))) for i, (w, _) in enumerate(C)) + ctl("c"))

# D — Present Simple vs Present Continuous
D = [("I usually ___ at nine, but this week", ["start", "am starting"], "start"),
     ("… this week I ___ from home.", ["work", "am working"], "am working"),
     ("Sophia is busy right now. She ___ the new menu screen.", ["tests", "is testing"], "is testing"),
     ("Our CEO ___ on Fridays.", ["doesn’t work", "isn’t working"], "doesn’t work"),
     ("We ___ a daily call every morning at 10.", ["have", "are having"], "have"),
     ("I usually eat steak, but now I’m on a diet, so I ___ only vegetables.", ["eat", "am eating"], "am eating"),
     ("How often ___ you call customers?", ["do", "are"], "do"),
     ("Look! Andrey ___ the payment system now.", ["fixes", "is fixing"], "is fixing")]
for i, (_, _, a) in enumerate(D): K["d_%d" % (i + 1)] = [a]
s4 = ('<div class="bsec">Grammar</div><p class="ins"><b class="x">D</b>Present Simple or Present Continuous? Choose. ' +
      ua("Звично / регулярно → Present Simple. Зараз / цього тижня / тимчасово → Present Continuous.") + '</p>' +
      "".join('<div class="row">%d. %s%s</div>' % (i + 1, q.replace("___", sel("d_%d" % (i + 1), o, 150)), fb("d_%d" % (i + 1))) for i, (q, o, _) in enumerate(D)) + ctl("d"))

# E — it takes / it took + prepositions
E = [("Usually it ___ three months to build and release an app.", ["takes", "took"], "takes"),
     ("It ___ me one day to build this pipeline last week.", ["takes", "took"], "took"),
     ("How long did it ___ you to do your homework?", ["take", "took"], "take"),
     ("I divided the homework ___ three days.", ["into", "on"], "into"),
     ("I put the documents ___ the drawer.", ["into", "on"], "into"),
     ("She is sitting ___ the chair.", ["on", "into"], "on"),
     ("It’s cold. Can you turn ___ the air con?", ["off", "up"], "off"),
     ("I can’t hear you. Can you turn ___ the volume?", ["up", "down"], "up")]
for i, (_, _, a) in enumerate(E): K["e_%d" % (i + 1)] = [a]
s5 = ('<div class="bsec">Grammar</div><p class="ins"><b class="x">E</b>Choose: <i>it takes / it took</i> and prepositions. ' +
      ua("Скільки часу займає + прийменники into / on / turn up / turn off.") + '</p>' +
      "".join('<div class="row">%d. %s%s</div>' % (i + 1, q.replace("___", sel("e_%d" % (i + 1), o, 110)), fb("e_%d" % (i + 1))) for i, (q, o, _) in enumerate(E)) + ctl("e"))

# F — writing, prompts only
s6 = ('<div class="bsec wr">Writing</div><p class="ins"><b class="x">F</b>You are the project manager at BrightCode. Write a short message to Eva from Strovo after the call (5–6 sentences). ' +
      ua("Напиши повідомлення клієнтці: 1) подякуй за дзвінок; 2) коротко представ команду (хто що робить); 3) скажи, скільки зазвичай триває такий проєкт (It usually takes…); 4) постав 1–2 питання клієнту; 5) запропонуй наступну зустріч (Are you available on…? / How about…?).") + '</p>' +
      '<p class="ins" style="font-size:14px">🤖 А давай зробимо так: спершу напиши свою версію — як вийде, помилки — це нормально. Якщо потім захочеш перевірити в ChatGPT — залиш обидві одна під одною: <b>Моя версія:</b> … <b>Виправлена (ChatGPT):</b> … 💙</p>' +
      ta("f", "Hi Eva, thank you for the call today…", 150) + '<div style="margin-top:20px">%s</div>' % (SELF % "I can talk to a client about a project and my team. How well can you do this now?"))

XJS = VJS + r"""document.head.insertAdjacentHTML("beforeend",`<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}</style>`);"""
secs = [("A", s1), ("B", s2), ("C", s3), ("D", s4), ("E", s5), ("F", s6)]
SK = {"a": "vocabulary", "b": "vocabulary", "c": "grammar:Questions", "d": "grammar:Present Simple vs Continuous", "e": "grammar:it takes / prepositions"}
h = page("1.5", "Workshop: We want to meet you", "HOMEWORK",
         "After our 12 December lesson: talk to a client about your team, ask questions, plan a meeting.",
         "BP A2 1.5 Workshop · Homework", CODE, secs, K, VOC, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2, extra_js=XJS, skills=SK)
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True); open(OUT, "w").write(h); print("ok hw", len(h))
