# -*- coding: utf-8 -*-
"""Larysa · Lesson Mon 28.12.2026 (moved from 30.12 when Vale added a Monday lesson) · Modals in the past (agreed at the end of the 26.12 lesson).
Through-line: Mark (Ann's husband from 9.1 'Under the weather') — 28.12 what might have happened / what he should have done,
30.12 if he hadn't…, he wouldn't have… (third conditional). Real audio only: Ann's voice message from 9.1 hw2 (already in the cabinet).
Usage: python3 build_larysa_past_modals.py OUT_FILE [STUDENT_CODE]"""
import sys
from bp_page import page, fb, sel, inp, ta, ctl, SELF
from lar_common import e, variants, EX0, RULE, WHYBOX, V3TABLE, TARGET, why_js
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
K, HINT, WHY = {}, {}, {}
S = []
VOC = [("How sure am I?", ["must have + 3rd form = I'm sure it happened", "might / may / could have + 3rd form = maybe", "can't have + 3rd form = I'm sure it didn't happen"]),
       ("It was a mistake", ["should have + 3rd form = it was a good idea, but he didn't do it", "shouldn't have + 3rd form = he did it, but it was a bad idea", "could have + 3rd form = it was possible, but he didn't"]),
       ("Words", ["evidence /ˈevɪdəns/ — доказ", "a guess /ɡes/ — припущення", "soaking wet — мокрий наскрізь", "a deadline /ˈdedlaɪn/", "freezing — дуже холодно", "exhausted — дуже втомлений"])]

# 1 WARM-UP
S.append(("1", '<div class="bsec">Warm-up <span class="sub">your week</span></div>'
 '<p class="ins"><b class="x">1</b>Talk with your teacher. Short answers are OK — say the whole sentence in English first. <span class="ua">Поговоріть з викладачкою. Спершу все речення англійською, навіть з пропущеним словом.</span></p>'
 '<ol class="qs"><li>How was your weekend? Did you have time to rest?</li><li>What happened at work after the news about 5 January?</li><li>Did anything go wrong this week? What happened?</li></ol>'
 + ta("w1", "My notes (optional)", 60)))

# 2 REMEMBER MARK — real audio from 9.1 hw2
G = [("What's wrong with Mark?", ["a high fever and a terrible cough", "a toothache", "a broken leg"], "a high fever and a terrible cough", "Перше речення про Марка: He's got…"),
     ("Guess 1: where did he catch the flu?", ["at work", "at the gym", "on holiday"], "at work", "Half of his office is ill!"),
     ("Guess 2: what did they do on Sunday?", ["walked in the park for three hours", "went to a restaurant", "stayed at home"], "walked in the park for three hours", "We walked in the park for…"),
     ("Is Ann 100% sure why Mark is ill?", ["No — she says 'he might have…'", "Yes — she says 'he must have…'"], "No — she says 'he might have…'", "Ann uses might: maybe, not sure.")]
rows = ""
for i, (q, o, a, h) in enumerate(G, 1):
    k = "r2_%d" % i; K[k] = [a]; HINT[k] = h; WHY[k] = ""
    rows += '<div class="row">%d. %s %s%s</div>' % (i, e(q), sel(k, o, 330), fb(k))
S.append(("2", '<div class="bsec">Remember Mark? <span class="sub">Ann\'s voice message</span></div>'
 '<p class="ins"><b class="x">2</b>You know this message from your homework. Listen once more to the end and answer. <span class="ua">Ви знаєте це голосове з домашки. Прослухайте ще раз до кінця і дайте відповіді.</span></p>'
 '<div class="msg">🎤 Ann · voice message<audio controls preload="metadata" src="../../outcomes-9-1/audio/ann-gb.mp3" style="width:100%;margin-top:8px"></audio></div>'
 + rows + ctl("r2")))

# 3 HOW SURE ARE YOU? — the scale
RULE3 = ('<p>When we <b>guess about the past</b>, we choose the modal by <b>how sure we are</b>. After it always: <b>have + 3rd form</b> (never <i>has</i>).</p>'
 '<p>✅ <b>must have</b> + 3rd form — I\'m sure it happened (I have evidence): <i>The roads are white. It must have snowed at night.</i></p>'
 '<p>🤔 <b>might / may / could have</b> + 3rd form — maybe: <i>He might have caught the flu at work.</i></p>'
 '<p>❌ <b>can\'t have</b> + 3rd form — I\'m sure it did NOT happen: <i>She can\'t have forgotten — I reminded her twice.</i></p>'
 '<p class="ua">Припущення про минуле: модальне дієслово показує, наскільки ми впевнені. must have — «напевно (є докази)», might/may/could have — «можливо», can\'t have — «не може бути, щоб». Після них — have + 3-тя форма, навіть з he/she. Заперечення «точно ні» — can\'t have, а не mustn\'t have (mustn\'t = заборона).</p>')
C3 = [("Mark has a temperature of 39 °C. He <b>___</b> caught the flu. (I'm sure — half of his office is ill)", "must have", "Є докази — пів офісу хворіє → must have. / There is evidence → must have."),
      ("Ann's phone is off. She <b>___</b> forgotten to charge it. (maybe)", "might have", "Ми не впевнені → might have. / We are not sure → might have."),
      ("Mark <b>___</b> gone to work today — he's in bed with a fever. (I'm sure he didn't)", "can't have", "Точно ні → can't have. / Sure it didn't happen → can't have."),
      ("The office is dark and empty. Everyone <b>___</b> gone home. (I'm sure)", "must have", "Доказ: темно й порожньо → must have."),
      ("I can't find my keys. I <b>___</b> left them at the office. (maybe)", "might have", "Можливо → might have / may have / could have."),
      ("Larysa's colleague <b>___</b> seen the new rules — they aren't published yet! (I'm sure she didn't)", "can't have", "Правил ще немає → точно не бачила → can't have.")]
rows = EX0("The streets are wet. It <b>must have</b> rained at night. <span class=\"cue\">(I'm sure — evidence)</span>")
for i, (t, a, w) in enumerate(C3, 1):
    k = "s3_%d" % i; K[k] = [a] + (["may have", "could have"] if a == "might have" else []); HINT[k] = "Look at the words in brackets: sure / maybe / sure it didn't. · Подивіться на дужки."; WHY[k] = w
    rows += '<div class="row">%d. %s %s%s</div>' % (i, t.replace("<b>___</b>", sel(k, ["must have", "might have", "can't have"], 140)), "", fb(k))
S.append(("3", '<div class="bsec">How sure are you? <span class="sub">must / might / can\'t have</span></div>'
 '<div class="scale"><div class="y"><b>✅ must have</b>I\'m sure it happened.<br><i>He must have caught it at work.</i></div>'
 '<div class="m"><b>🤔 might / may / could have</b>Maybe it happened.<br><i>He might have got cold in the park.</i></div>'
 '<div class="n"><b>❌ can\'t have</b>I\'m sure it didn\'t happen.<br><i>He can\'t have gone to work.</i></div></div>'
 + RULE("guesses about the past", RULE3)
 + '<p class="ins"><b class="x">3</b>Choose the right modal. Look at the words in brackets. <span class="ua">Оберіть модальне дієслово — підказка в дужках.</span></p>' + rows + ctl("s3")))

# 4 DETECTIVE — build the sentence
D4 = [("Mark is soaking wet.", "he / must / forget / his umbrella", "He must have forgotten his umbrella."),
      ("Ann looks exhausted.", "she / must / sleep / badly", "She must have slept badly."),
      ("There is a chocolate box on Mark's desk, and it's empty.", "his colleagues / must / eat / all the chocolates", "His colleagues must have eaten all the chocolates."),
      ("A client hasn't answered your email.", "he / might / not / see / it", "He might not have seen it."),
      ("Your colleague is late for the meeting.", "she / may / miss / the bus", "She may have missed the bus."),
      ("Mark says he did the report. But the file is empty!", "he / can't / save / it", "He can't have saved it.")]
rows = EX0('The grass is white. <span class="cue">(it / must / snow / at night)</span> → <b>It must have snowed at night.</b>')
for i, (sit, cue, a) in enumerate(D4, 1):
    k = "d4_%d" % i; K[k] = variants(a); HINT[k] = "Order: who + modal + (not) + have + 3rd form. · Порядок: хто + модальне + (not) + have + 3-тя форма."; WHY[k] = a
    if i == 4: rows += '<p class="hint">⬇️ Now a negative: <b>might not have</b> + 3rd form. · Тепер заперечення: might not have.</p>'
    rows += '<div class="row">%d. %s <span class="cue">(%s)</span><br>%s%s</div>' % (i, e(sit), e(cue), inp(k, 440, "Write the whole sentence"), fb(k))
S.append(("4", '<div class="bsec">Be a detective <span class="sub">what happened?</span></div>'
 '<p class="ins"><b class="x">4</b>Look at the evidence and write a guess about the past. <span class="ua">Подивіться на «докази» й напишіть припущення про минуле.</span></p>'
 + V3TABLE + rows + ctl("d4")))

# 5 SHOULD HAVE — Mark's mistakes
RULE5 = ('<p><b>should have + 3rd form</b> — it was a good idea, but he <b>didn\'t</b> do it: <i>He should have worn a warm hat.</i></p>'
 '<p><b>shouldn\'t have + 3rd form</b> — he <b>did</b> it, but it was a bad idea: <i>He shouldn\'t have walked for three hours.</i></p>'
 '<p><b>could have + 3rd form</b> — it was possible, but he didn\'t (often a soft criticism): <i>You could have called me!</i></p>'
 '<p class="ua">should have — «варто було (але не зробив)»; shouldn\'t have — «не варто було (а зробив)»; could have — «міг би (але не зробив)», м\'який докір: She could at least have waited until five.</p>')
M5 = [("Mark walked in the freezing park for three hours.", "shouldn't / walk / for so long", "He shouldn't have walked for so long."),
      ("He didn't wear a hat.", "should / wear / a warm hat", "He should have worn a warm hat."),
      ("He went to the office with a cough on Monday.", "shouldn't / go / to the office", "He shouldn't have gone to the office."),
      ("He didn't call the doctor on Monday — only on Wednesday.", "should / call / the doctor earlier", "He should have called the doctor earlier."),
      ("Ann didn't tell her friends that she couldn't come on Saturday — they waited for an hour!", "could / tell / them", "She could have told them.")]
rows = EX0('Mark ate ice cream with a sore throat. <span class="cue">(shouldn\'t / eat / ice cream)</span> → <b>He shouldn\'t have eaten ice cream.</b>')
for i, (sit, cue, a) in enumerate(M5, 1):
    k = "m5_%d" % i; K[k] = variants(a); HINT[k] = "should(n't) + have + 3rd form. Did he do it or not? · Зробив чи ні?"; WHY[k] = a
    rows += '<div class="row">%d. %s <span class="cue">(%s)</span><br>%s%s</div>' % (i, e(sit), e(cue), inp(k, 440, "He should / shouldn't have…"), fb(k))
S.append(("5", '<div class="bsec">Mark\'s mistakes <span class="sub">should / shouldn\'t have</span></div>' + RULE("should have / could have", RULE5)
 + '<p class="ins"><b class="x">5</b>What did Mark do wrong last week? Write what was a good or a bad idea. <span class="ua">Що Марк зробив не так? Напишіть, що варто чи не варто було робити.</span></p>' + rows + ctl("m5")))

# 6 MISTAKE CLINIC (why in UA + EN beside each item)
E6 = [("He might has caught the flu.", ["He might have caught the flu."], "Після модального — завжди have, не has.", "After a modal verb we always use have, never has."),
      ("Maybe he might have got cold.", ["He might have got cold.", "Maybe he got cold."], "might вже означає «можливо» — maybe зайве.", "might already means 'maybe', so don't use both."),
      ("She must have forget her keys.", ["She must have forgotten her keys."], "Після have — 3-тя форма: forget – forgot – forgotten.", "After have we need the 3rd form: forgotten."),
      ("He mustn't have seen the email.", ["He can't have seen the email."], "«Точно ні» в минулому — can't have; mustn't = заборона.", "For 'I'm sure it didn't happen' we say can't have; mustn't means 'it's forbidden'."),
      ("You should to have called me.", ["You should have called me."], "Після should — без to.", "No to after should."),
      ("Yesterday I must stay at home.", ["Yesterday I had to stay at home."], "Обов'язок у минулому — had to; must have = припущення.", "A past obligation is had to; must have is a guess.")]
rows = ""
for i, (w, acc, ua, en) in enumerate(E6, 1):
    k = "e6_%d" % i; K[k] = acc; HINT[k] = "Open «Чому? · Why?» next to the sentence."; WHY[k] = acc[0]
    rows += '<div class="row">%d. <s class="wrongs">%s</s> %s<br>%s%s</div>' % (i, e(w), WHYBOX(ua, en), inp(k, 440, "Write the correct sentence"), fb(k))
S.append(("6", '<div class="bsec">Mistake clinic</div>'
 '<p class="ins"><b class="x">6</b>Correct the mistakes. These are typical mistakes with modals (some are from our lessons). <span class="ua">Виправте помилки. Біля кожної — пояснення українською та англійською.</span></p>' + rows + ctl("e6")))

# 7 AT WORK — Larysa's context (clients, 5 January)
W7 = [("A client called you in a panic: his company didn't get the deferment for its workers.", "He might not have sent all the documents. He should have checked the list."),
      ("Your colleague answered a client's question with the old rules.", "She can't have read the news. She should have asked you first."),
      ("A client paid the tax twice.", "He must have made a mistake in the bank app. He should have called you before he paid.")]
rows = '<div class="row ex0"><span class="z">0</span> A client missed the deadline for the report. → <b>He might have forgotten the date. He should have put it in his calendar.</b> <span class="done">✓ example</span></div>'
for i, (sit, model) in enumerate(W7, 1):
    rows += ('<div class="row">%d. %s<br>%s<details class="model"><summary>Compare with a model answer</summary><i>%s</i><br><small>Your answer can be different. Check: a guess (<b>must / might / can\'t have</b>) + advice (<b>should have</b>)?</small></details></div>'
             % (i, e(sit), ta("w7_%d" % i, "He might have… He should have…", 50), e(model)))
S.append(("7", '<div class="bsec">At work <span class="sub">your clients</span></div>'
 '<p class="ins"><b class="x">7</b>Situations from your job. Say two sentences: a guess about what happened + what the person should have done. Say it first, then write. '
 '<span class="ua">Ситуації з вашої роботи. Скажіть два речення: припущення (що сталося) + що варто було зробити. Спершу скажіть, потім запишіть.</span></p>' + rows))

# 8 SPEAKING — final task
PICS = [("🧳✈️❌", "Kevin is at the airport. His plane left without him."), ("🎂😢📱", "Megan's friends didn't come to her birthday party."), ("🍝🤢🏥", "Ryan was in hospital after dinner in a new restaurant.")]
cards = "".join('<div class="pc"><div class="em">%s</div><p class="cue">%s</p>%s</div>' % (em, e(d), ta("p8_%d" % i, "must / might / can't have… should have…", 80)) for i, (em, d) in enumerate(PICS, 1))
S.append(("8", '<div class="bsec">★ Speaking <span class="sub">What happened?</span></div>'
 + TARGET("guessing about the past (<i>must / might / can't have</i> + 3rd form) and talking about mistakes (<i>should / shouldn't have</i>).",
          "in real life we often talk about the past without knowing all the facts: at work (why a client missed a deadline), with friends, with family.",
          "you can explain a problem, guess the reason and say what someone should have done — without translating in your head.",
          "I can say how sure I am about the past · I can say what was a good or a bad idea · I can use <i>have + 3rd form</i> after a modal.")
 + '<p class="ins"><b class="x">8A</b>Three stories. For each one, say <b>two guesses</b> (one sure, one maybe) and <b>one should have</b>. Speak for about 30 seconds. '
 '<span class="ua">Три історії. До кожної: два припущення (одне впевнене, одне «можливо») і одне should have. Говоріть ≈30 секунд.</span></p>'
 '<div class="pcs">' + cards + '</div>'
 '<p class="ins"><b class="x">8B</b>Your year 2026. Tell your teacher: ① one thing you <b>should have</b> done ② one thing you <b>shouldn\'t have</b> done ③ one thing you\'re glad you did. '
 '<span class="ua">Ваш 2026 рік: що варто було зробити, чого не варто було, і чим ви задоволені.</span></p>'
 + ta("y8", "In 2026 I should have… I shouldn't have… I'm glad I…", 70)
 + '<div style="margin-top:20px">%s</div>' % (SELF % "Я можу припустити, що сталося (must / might / can't have…), і сказати, що варто було зробити інакше (should have…). Наскільки впевнено?")))

SK = {"r2": "listening", "s3": "grammar:Modals in the past", "d4": "grammar:Modals in the past", "m5": "grammar:Modals in the past", "e6": "grammar:Modals in the past"}
html = page("28.12", "What might have happened?", "LESSON", "Я можу припустити, що сталося в минулому (must / might / can't have + 3-тя форма), і сказати, що варто було зробити інакше (should / shouldn't have).",
            "Larysa · Modals in the past · Lesson 28.12", CODE, S, K, VOC, acc="#3fa9ad", acc2="#e6f4f4", dark="#2b8185", grad2="#5cc1c4", footer="", extra_js=why_js(WHY, HINT), skills=SK)
open(OUT, "w").write(html); print("ok", OUT, len(K), "keys")
