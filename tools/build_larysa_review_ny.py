# -*- coding: utf-8 -*-
"""Larysa · Lesson Fri 1.01.2027 · Review & speaking "2026 → 2027: looking back, looking forward".
Pulls together the last three lessons: future forms (22/26.12), modals in the past (28.12), third conditional (30.12).
Mostly speaking, no audio. Usage: python3 build_larysa_review_ny.py OUT_FILE [STUDENT_CODE]"""
import sys
from bp_page import page, fb, sel, inp, ta, ctl, SELF
from lar_common import e, variants, EX0, RULE, WHYBOX, TARGET, why_js
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
K, HINT, WHY = {}, {}, {}
S = []
VOC = [("Looking back", ["must / might / can't have + 3rd form", "should / shouldn't have + 3rd form", "If I had…, I would have…", "I'm glad I… — я рада, що…"]),
       ("Looking forward", ["I'm going to… — намір", "I'm meeting… on Monday — домовленість", "I think … will… — думка", "when / as soon as + present simple", "a New Year's resolution"])]

S.append(("1", '<div class="bsec">Happy New Year! <span class="sub">warm-up</span></div>'
 '<p class="ins"><b class="x">1</b>Talk with your teacher. <span class="ua">Поговоріть з викладачкою — спершу все речення англійською.</span></p>'
 '<ol class="qs"><li>How did you celebrate New Year? Who were you with?</li><li>What did you eat? What was the best dish?</li><li>What time did you go to bed?</li></ol>' + ta("w1", "My notes (optional)", 60)))

N2 = [("Everybody is very tired on 1 January. They <b>___</b> gone to bed very late. (I'm sure)", "must have", "Доказ — усі втомлені → must have."),
      ("Your friend didn't answer your New Year message. She <b>___</b> been asleep. (maybe)", "might have", "Можливо → might have."),
      ("Tom says he cooked all twelve dishes himself. He <b>___</b> — he can't cook at all! (I'm sure he didn't)", "can't have done it", "Точно ні → can't have."),
      ("I ate too much last night. I <b>___</b> eaten the third piece of cake. (bad idea)", "shouldn't have", "Зробила, але не варто було → shouldn't have."),
      ("If I <b>___</b> to bed earlier, I wouldn't have felt so tired this morning. (I didn't go to bed early)", "had gone", "Уявне минуле: If + had + 3-тя форма.")]
rows = ""
for i, (t, a, w) in enumerate(N2, 1):
    k = "n2_%d" % i; K[k] = [a] + (["may have", "could have"] if a == "might have" else []); HINT[k] = "Sure / maybe / sure it didn't / bad idea / imaginary past?"; WHY[k] = w
    rows += '<div class="row">%d. %s%s</div>' % (i, t.replace("<b>___</b>", sel(k, ["must have", "might have", "can't have done it", "shouldn't have", "had gone"], 170)), fb(k))
S.append(("2", '<div class="bsec">The morning after <span class="sub">must / might / should have · if</span></div>'
 '<p class="ins"><b class="x">2</b>Quick review of Monday and Wednesday. Choose the right form. <span class="ua">Повторення понеділка й середи.</span></p>' + rows + ctl("n2")))

STORY = ("<b>Emily's 2026</b><br>In January Emily lost her job. She was very upset, but she didn't stay at home — she took an online course in accounting. "
 "In May she met a woman on the course who worked for a big company. The woman told her about a job there. Emily applied and got the job! "
 "In the summer Emily worked a lot and didn't take a holiday. In October she felt exhausted and was ill for three weeks. "
 "Now she says: “Losing my job was the best thing that happened to me.”")
B3 = [("Emily took an online course. → She met the woman.", "If / Emily / not take / the course → she / not meet / the woman", "If Emily hadn't taken the course, she wouldn't have met the woman."),
      ("The woman told her about the job. → Emily applied.", "If / the woman / not tell / her → Emily / not apply", "If the woman hadn't told her, Emily wouldn't have applied."),
      ("She didn't take a holiday in the summer. → She was ill in October.", "If / she / take / a holiday → she / might not / be / ill", "If she had taken a holiday, she might not have been ill."),
      ("She didn't take a holiday.", "should / take / a holiday", "She should have taken a holiday.")]
rows = EX0('Emily lost her job. → She took the course. <span class="cue">(If / she / not lose / her job → she / not take / the course)</span><br>→ <b>If she hadn\'t lost her job, she wouldn\'t have taken the course.</b>')
for i, (fact, cue, a) in enumerate(B3, 1):
    k = "b3_%d" % i; K[k] = variants(a); HINT[k] = "If + had (not) + 3rd form, … would / might (not) have + 3rd form · should have + 3rd form."; WHY[k] = a
    rows += '<div class="row">%d. %s <span class="cue">(%s)</span><br>%s%s</div>' % (i, e(fact), e(cue), inp(k, 560, "Write the whole sentence"), fb(k))
S.append(("3", '<div class="bsec">Emily\'s 2026 <span class="sub">looking back</span></div>'
 '<p class="ins"><b class="x">3</b>Read Emily\'s story. Then write sentences about her year. <span class="ua">Прочитайте історію Емілі й напишіть речення про її рік.</span></p>'
 '<div class="story">' + STORY + '</div>' + rows + ctl("b3")))

RULE4 = ('<p><b>going to</b> — a plan I decided before: <i>I\'m going to read more.</i> · a prediction from what I see: <i>Look at the sky! It\'s going to snow.</i></p>'
 '<p><b>present continuous</b> — an arrangement in my calendar: <i>I\'m meeting a client on Monday.</i></p>'
 '<p><b>will</b> — a decision now, a promise, an opinion: <i>I\'ll call you. · I think 2027 will be better.</i></p>'
 '<p><b>present simple</b> — a timetable; after <i>when, as soon as, before, after, if</i>: <i>I\'ll call you when I arrive.</i></p>'
 '<p class="ua">going to — намір; present continuous — домовленість (в календарі); will — рішення зараз, обіцянка, думка; після when / as soon as — present simple, не will.</p>')
F4 = [("My New Year's resolution: I ___ exercise every morning. (a plan, decided before)", ["'m going to", "am going to"], "Намір, вирішено раніше → going to."),
      ("I ___ my accountant on 5 January at 10 a.m. It's in my calendar. (arrangement)", ["'m meeting", "am meeting"], "Домовленість у календарі → present continuous."),
      ("I think 2027 ___ a better year. (opinion)", ["will be"], "Думка про майбутнє → will."),
      ("I'll call you as soon as the new rules ___ out. (after as soon as)", ["come"], "Після as soon as — present simple."),
      ("— I can't open the file! — Don't worry, I ___ it to you again. (decision now)", ["'ll send", "will send"], "Рішення в момент розмови → will.")]
rows = ""
for i, (t, acc, w) in enumerate(F4, 1):
    k = "f4_%d" % i; K[k] = acc; HINT[k] = "Plan / arrangement / opinion / after as soon as / decision now?"; WHY[k] = w
    p = t.split("___")
    rows += '<div class="row">%d. %s%s%s%s</div>' % (i, e(p[0]), inp(k, 140), e(p[1]), fb(k))
S.append(("4", '<div class="bsec">2027 <span class="sub">looking forward</span></div>' + RULE("future forms", RULE4)
 + '<p class="ins"><b class="x">4</b>Remember the future forms from December? Write the right form. <span class="ua">Пригадайте форми майбутнього з грудня й напишіть правильну форму.</span></p>' + rows + ctl("f4")))

E5 = [("He might has forgotten.", ["He might have forgotten."], "Після модального — have.", "After a modal: have, never has."),
      ("If I would have known, I would have helped.", ["If I had known, I would have helped."], "У частині з if — had, не would.", "In the if-part: had, not would."),
      ("I will call you when I will arrive.", ["I will call you when I arrive.", "I'll call you when I arrive."], "Після when — present simple.", "After when we use the present simple."),
      ("I should went to bed earlier.", ["I should have gone to bed earlier."], "should have + 3-тя форма (go – went – gone).", "should have + 3rd form: gone."),
      ("Next year I will to learn Italian.", ["Next year I'm going to learn Italian.", "Next year I am going to learn Italian.", "Next year I will learn Italian."], "Після will — без to; для наміру краще going to.", "No to after will; for a plan, going to is better.")]
rows = ""
for i, (w, acc, ua, en) in enumerate(E5, 1):
    k = "e5_%d" % i; K[k] = [v for a in acc for v in variants(a)]; HINT[k] = "Open «Чому? · Why?»."; WHY[k] = acc[0]
    rows += '<div class="row">%d. <s class="wrongs">%s</s> %s<br>%s%s</div>' % (i, e(w), WHYBOX(ua, en), inp(k, 500, "Write the correct sentence"), fb(k))
S.append(("5", '<div class="bsec">Mistake clinic <span class="sub">all December grammar</span></div>'
 '<p class="ins"><b class="x">5</b>Correct the mistakes. <span class="ua">Виправте помилки — уся граматика грудня.</span></p>' + rows + ctl("e5")))

Q6 = [("Looking back", "What was the best decision you made in 2026? What would have happened if you hadn't made it?", "The best decision was to do the professional course. If I hadn't done it, I wouldn't have understood the new rules."),
      ("Looking back", "Think of a problem at work this year. Why do you think it happened?", "A client lost his documents. He must have sent them to the wrong address. He should have called me first."),
      ("Looking back", "Is there anything you should have done differently in 2026?", "I should have rested more. I shouldn't have worked on weekends."),
      ("Looking forward", "What are you going to do differently in 2027?", "I'm going to rest more, and I'm going to speak English every day."),
      ("Looking forward", "Do you have any plans or arrangements for January already?", "I'm meeting my clients on the 5th of January. We're discussing the new rules."),
      ("Looking forward", "What do you think will change in your job in 2027?", "I think the new rules will be clearer, and clients will call less.")]
rows = ""
for i, (grp, q, m) in enumerate(Q6, 1):
    rows += ('<div class="row"><b>%s %d.</b> %s<br>%s<details class="model"><summary>Compare with a model answer</summary><i>%s</i></details></div>'
             % (e(grp), i, e(q), ta("q6_%d" % i, "Say it first, then write key words", 44), e(m)))
S.append(("6", '<div class="bsec">Interview <span class="sub">questions for you</span></div>'
 '<p class="ins"><b class="x">6</b>Your teacher asks, you answer in 2–3 sentences. Then you ask your teacher one question from each group. '
 '<span class="ua">Викладачка питає — ви відповідаєте 2–3 реченнями. Потім ви ставите їй по одному питанню з кожної групи.</span></p>' + rows))

S.append(("7", '<div class="bsec">★ Speaking <span class="sub">My 2026 → my 2027</span></div>'
 + TARGET("all the December grammar together: <i>must / might / should have</i>, <i>If I had…, I would have…</i> and the future forms (<i>going to, present continuous, will</i>).",
          "real conversations mix past and future: we look back, explain, regret and make plans — with friends, family and clients.",
          "you can talk for 2 minutes about your year and your plans, choosing the right form without translating.",
          "I can talk about the past with guesses and regrets · I can imagine a different past · I can talk about plans, arrangements and predictions.")
 + '<p class="ins"><b class="x">7</b>A 2-minute talk. Use the plan. Your teacher listens and writes down your best sentences. '
 '<span class="ua">Розповідь на 2 хвилини за планом. Викладачка слухає і записує ваші найкращі речення.</span></p>'
 '<div class="card">① The best moment of 2026 (<i>I\'m glad I…</i>) ② A lucky chain (<i>If I hadn\'t…, I wouldn\'t have…</i>) ③ One thing I should have done ④ My resolution (<i>I\'m going to…</i>) ⑤ An arrangement in January (<i>I\'m meeting… / I\'m starting…</i>) ⑥ My prediction (<i>I think 2027 will…</i>)</div>'
 + ta("t7", "My key words: …", 90)
 + '<div style="margin-top:20px">%s</div>' % (SELF % "Я можу розповісти про свій рік і плани, змішуючи минуле й майбутнє. Наскільки впевнено?")))

SK = {"n2": "grammar:Modals in the past", "b3": "grammar:Third conditional", "f4": "grammar:Future forms", "e5": "grammar"}
html = page("1.01", "Looking back, looking forward", "LESSON", "Я можу розповісти про свій 2026 рік (припущення, жаль, уявне минуле) і про плани на 2027 рік, обираючи правильну форму.",
            "Larysa · Review 2026 → 2027 · Lesson 1.01", CODE, S, K, VOC, acc="#3fa9ad", acc2="#e6f4f4", dark="#2b8185", grad2="#5cc1c4", footer="", extra_js=why_js(WHY, HINT), skills=SK)
open(OUT, "w").write(html); print("ok", OUT, len(K), "keys")
