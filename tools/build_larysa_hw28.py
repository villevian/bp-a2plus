# -*- coding: utf-8 -*-
"""Larysa · Homework after 28.12 (Outcomes 9.1 listening, track 53). Everything Vale said in the lesson goes in:
listen again + script, redo ex 7 from memory, repeat the words, reactions, advice (should / ought to / why don't you / might), her mistakes.
Usage: python3 build_larysa_hw28.py OUT_FILE [STUDENT_CODE]"""
import sys
from bp_page import page, fb, sel, inp, ta, ctl, SELF
from lar_common import e, variants, EX0, RULE, WHYBOX, why_js
from oa_pre_9_1_scripts import T53_1, T53_2
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
K, HINT, WHY = {}, {}, {}
S = []
VOC = [("From the listening", ["weak — слабкий (≠ week)", "tired — втомлений", "my muscles ache — болять м'язи", "a cold — застуда ≠ the flu — грип", "spread it — заразити інших", "sneeze — чхати", "sore eyes — запалені очі", "rub — терти", "worse — гірше", "the chemist's — аптека", "sunglasses — сонячні окуляри"]),
       ("Reactions", ["You poor thing!", "That sounds horrible.", "Take it easy.", "Get well soon!"]),
       ("Advice", ["Maybe you should…", "You ought to…", "Why don't you…?", "It might work for you."])]
dl = lambda L: "".join('<p style="margin:2px 0"><b>%s:</b> %s</p>' % (w, e(t)) for w, t in L)
SCR = ('<details class="txt" style="margin:8px 0"><summary style="cursor:pointer;color:#1450c8;font-weight:600;min-height:36px">📄 Audio script — open only after you listen · Скрипт (відкрийте лише після прослуховування)</summary>'
       '<p><b>Conversation 1</b></p>' + dl(T53_1) + '<p style="margin-top:10px"><b>Conversation 2</b></p>' + dl(T53_2) + '</details>')

# 1 listen again
G1 = [("Conversation 1: what's the problem?", ["the flu (maybe a cold)", "a toothache", "hay fever"], "the flu (maybe a cold)"),
      ("Conversation 1: how long has he had it?", ["for a few days", "since yesterday", "for a month"], "for a few days"),
      ("Conversation 1: what advice does he get?", ["go home and get some rest", "take four pills a day", "get some sunglasses"], "go home and get some rest"),
      ("Conversation 2: what happens when the sun comes out?", ["she can't stop sneezing", "she feels better", "she gets a headache"], "she can't stop sneezing"),
      ("Conversation 2: what advice does she get?", ["get some sunglasses", "go to the doctor's", "stay in bed"], "get some sunglasses"),
      ("Conversation 2: does she take the advice?", ["maybe, if things get really bad", "yes, today", "no, never"], "maybe, if things get really bad")]
rows = ""
for i, (q, o, a) in enumerate(G1, 1):
    k = "g1_%d" % i; K[k] = [a]; HINT[k] = "Listen to that conversation again."; WHY[k] = ""
    rows += '<div class="row">%d. %s %s%s</div>' % (i, e(q), sel(k, o, 300), fb(k))
S.append(("1", '<div class="bsec">Listen again <span class="sub">two conversations</span></div>'
 '<p class="ins"><b class="x">1</b>Listen to both conversations once more, like in the lesson: ① once to the end ② again, stop after each sentence ③ only then open the script. '
 '<span class="ua">Прослухайте обидві розмови ще раз, як на уроці: ① до кінця ② ще раз, зупиняючись після кожного речення ③ лише потім відкрийте скрипт.</span></p>'
 '<div class="card"><p style="margin:4px 0"><b>Conversation 1</b></p><audio controls preload="metadata" src="../audio/track53-1.mp3" style="width:100%"></audio>'
 '<p style="margin:10px 0 4px"><b>Conversation 2</b></p><audio controls preload="metadata" src="../audio/track53-2.mp3" style="width:100%"></audio></div>'
 + rows + ctl("g1") + SCR))

# 2 redo ex 7 from memory
E7 = [("Oh no! You ___. Are you sure it's not just a cold?", "poor thing", "Бідолашка! — коротка реакція без дієслова."),
      ("I just feel really ___ ___ ___ all the time.", "weak and tired", "weak (w-e-a-k) — слабкий; спершу weak, потім tired."),
      ("No-one will thank you if you ___ ___ ___ it!", "stay and spread", "stay — залишитися, spread — заразити інших."),
      ("Well, you take it easy and ___ ___ ___.", "get well soon", "Одужуй! — get well soon."),
      ("I always get like this ___ ___ ___ of year.", "at this time", "at this time of year — у цю пору року."),
      ("I really want to rub them, but that just ___ ___ ___.", "makes them worse", "make + them + worse — робить їм гірше."),
      ("That's ___ ___ ___ idea, actually.", "not a bad", "idea злічуване → a bad idea."),
      ("You never know. It might ___ ___ ___.", "work for you", "work for you — тобі підійде, допоможе.")]
rows = '<div class="row ex0"><span class="z">0</span> Maybe you should go home and <b>get some rest</b>. <span class="done">✓ example</span></div>'
for i, (t, a, w) in enumerate(E7, 1):
    k = "r2_%d" % i; K[k] = [a] + (["weak & tired"] if a == "weak and tired" else []); HINT[k] = "Three words (in 1 — two). Listen to the conversation again or open the script."; WHY[k] = w
    t2 = t.replace(" ___ ___ ___", " ___").replace(" ___", " " + inp(k, 190, "…"), 1)
    rows += '<div class="row">%d. %s%s</div>' % (i, t2, fb(k))
S.append(("2", '<div class="bsec">Exercise 7 again <span class="sub">from memory</span></div>'
 '<p class="ins"><b class="x">2</b>We agreed to do this exercise again so the phrases stay. Complete the sentences from memory. Write three words (in number 1 — two). '
 '<span class="ua">Ми домовилися зробити цю вправу ще раз, щоб фрази запам\'яталися. Допишіть з пам\'яті по три слова (у першому — два).</span></p>' + rows + ctl("r2")))

# 3 words
W3 = [("weak", "not strong — слабкий"), ("week", "seven days — тиждень"), ("ache", "to hurt for a long time — довго боліти"), ("sneeze", "Atchoo! — чхати"),
      ("rub", "to move your hand on something — терти"), ("worse", "more bad — гірше"), ("the chemist's", "a shop for medicine — аптека"), ("spread", "to give an illness to other people — розносити, заражати")]
opts = [m for _, m in W3]
rows = ""
for i, (w, m) in enumerate(W3, 1):
    k = "w3_%d" % i; K[k] = [m]; HINT[k] = "Say the word aloud and think of the sentence from the listening."; WHY[k] = ""
    rows += '<div class="row"><b>%s</b> %s%s</div>' % (e(w), sel(k, opts, 330), fb(k))
C3 = [("I think it's ___ — I just have a runny nose. (застуда)", ["a cold"], "a cold — легка застуда; the flu — грип, висока температура."),
      ("He's got ___: a high fever and his muscles ache. (грип)", ["the flu"], "the flu — з the.")]
for i, (t, a, w) in enumerate(C3, 1):
    k = "w3_c%d" % i; K[k] = a; HINT[k] = "a cold or the flu?"; WHY[k] = w
    rows += '<div class="row">%s%s</div>' % (t.replace("___", sel(k, ["a cold", "the flu"], 110)), fb(k))
S.append(("3", '<div class="bsec">Words from the lesson</div>'
 '<p class="ins"><b class="x">3</b>Match the words to their meaning. Then choose <i>a cold</i> or <i>the flu</i>. <span class="ua">Знайдіть значення слів. Потім оберіть a cold чи the flu.</span></p>' + rows + ctl("w3")))

# 4 reactions
R4 = [("“I think I have the flu.”", "Oh no! You poor thing!"), ("“My eyes are red and sore every spring.”", "That sounds horrible."),
      ("“OK, I'm going home now. Bye!”", "Take it easy and get well soon!"), ("“I went to the chemist's and they gave me some pills.”", "Are they helping?")]
ro = [r for _, r in R4]; rows = ""
for i, (c, r) in enumerate(R4, 1):
    k = "c4_%d" % i; K[k] = [r]; HINT[k] = "What do people say in the listening?"; WHY[k] = ""
    rows += '<div class="row">%d. <span class="bub" style="display:inline-block;background:#e9f1ff;border-radius:14px;padding:4px 12px">%s</span> → %s%s</div>' % (i, e(c), sel(k, ro, 270), fb(k))
S.append(("4", '<div class="bsec">How to react <span class="sub">when someone complains</span></div>'
 + RULE("reactions", '<p><i>Oh no! <b>You poor thing!</b></i> — бідолашка! · <i><b>That sounds horrible / awful.</b></i> — звучить жахливо · <i>Are you taking anything for it?</i> · <i><b>Take it easy</b></i> — бережи себе · <i><b>Get well soon!</b></i> — одужуй!</p>')
 + '<p class="ins"><b class="x">4</b>Your friend complains. Choose the best reaction. <span class="ua">Подруга скаржиться. Оберіть найкращу реакцію.</span></p>' + rows + ctl("c4")))

# 5 advice
RULE5 = ('<p><b>should</b> + verb: <i>Maybe you <b>should</b> go home.</i> · <b>ought to</b> + verb (= should): <i>You <b>ought to</b> try it.</i> · <b>Why don\'t you</b> + verb? <i>Why don\'t you get some sunglasses?</i> · <b>might</b>: <i>It <b>might</b> work for you.</i> (maybe)</p>'
 '<p class="ua">should / ought to — тобі варто; Why don\'t you…? — чому б тобі не…? (дружня ідея); might — можливо. Після should / ought to / might — дієслово без to і без -s (ought <b>to</b> — частина фрази).</p>')
A5 = [("Your colleague has a terrible headache.", "should / take / a painkiller", "You should take a painkiller."),
      ("Your friend can't sleep at night.", "why don't you / drink / some herbal tea", "Why don't you drink some herbal tea?"),
      ("Your daughter has a sore throat.", "ought to / stay / at home today", "You ought to stay at home today."),
      ("Your neighbour sneezes every spring.", "why don't you / get / some sunglasses", "Why don't you get some sunglasses?"),
      ("A client is very tired after the reports.", "should / take / a few days off", "You should take a few days off."),
      ("Your friend wants to try yoga for her back.", "it / might / work / for you", "It might work for you.")]
rows = EX0('Your friend has a cold. <span class="cue">(should / go home / and get some rest)</span> → <b>You should go home and get some rest.</b>')
for i, (sit, cue, a) in enumerate(A5, 1):
    k = "a5_%d" % i; K[k] = variants(a) + variants("Maybe " + a[0].lower() + a[1:]); HINT[k] = "should / ought to / might + verb · Why don't you + verb?"; WHY[k] = a
    rows += '<div class="row">%d. %s <span class="cue">(%s)</span><br>%s%s</div>' % (i, e(sit), e(cue), inp(k, 440, "Write the advice"), fb(k))
S.append(("5", '<div class="bsec">Give advice <span class="sub">should · ought to · why don\'t you · might</span></div>' + RULE("advice", RULE5)
 + '<p class="ins"><b class="x">5</b>Give advice. Use the words in brackets. <span class="ua">Дайте пораду за словами в дужках.</span></p>' + rows + ctl("a5")))

# 6 her mistakes
E6 = [("She have it every winter.", ["She has it every winter."], "З she — has.", "With she we say has."),
      ("She take pills every day.", ["She takes pills every day."], "З she дієслово отримує -s.", "With she the verb gets -s."),
      ("Women and men work together, and men is sick.", ["A woman and a man work together, and the man is sick."], "Двоє людей: a woman and a man; далі ми знаємо, про кого → the man.", "Two people: a woman and a man; then we know him → the man."),
      ("That is not bad idea.", ["That is not a bad idea.", "That's not a bad idea."], "idea злічуване → a bad idea.", "idea is countable → a bad idea."),
      ("My children read all books.", ["My children have read all the books."], "Результат зараз → have read; усі книжки серії → the.", "A result now → have read; all the books of the series → the."),
      ("He can go to home and relax.", ["He can go home and relax."], "Перед home — без to.", "No to before home."),
      ("I went there a lot of years ago.", ["I went there many years ago."], "З years — many years ago.", "With years we say many years ago.")]
rows = ""
for i, (w, acc, ua, en) in enumerate(E6, 1):
    k = "e6_%d" % i; K[k] = [v for a in acc for v in variants(a)]; HINT[k] = "Open «Чому? · Why?»."; WHY[k] = acc[0]
    rows += '<div class="row">%d. <s class="wrongs">%s</s> %s<br>%s%s</div>' % (i, e(w), WHYBOX(ua, en), inp(k, 480, "Write the correct sentence"), fb(k))
S.append(("6", '<div class="bsec">Your mistakes from Monday</div>'
 '<p class="ins"><b class="x">6</b>These are your sentences from the lesson. Correct them. <span class="ua">Це ваші речення з уроку. Виправте їх — пояснення поруч.</span></p>' + rows + ctl("e6")))

# 7 Slack
S.append(("7", '<div class="bsec">Slack <span class="sub">a colleague is ill</span></div>'
 '<p class="ins"><b class="x">7</b>Your colleague Jennifer writes in Slack. Reply in 3–4 sentences: a reaction + two pieces of advice (<i>should / ought to / why don\'t you</i>) + a wish. '
 '<span class="ua">Колега Дженніфер пише в Slack. Дайте відповідь 3–4 реченнями: реакція + дві поради + побажання.</span></p>'
 '<div class="slack"><b>Jennifer</b><span class="t">09:05</span><br>Morning! I feel awful 😷 I\'ve had a terrible cough for three days and my muscles ache. I don\'t think I can finish the report today.</div>'
 + ta("s7", "Oh no, you poor thing! …", 90)
 + '<button class="btn l" type="button" onclick="model(\'m7\')">Compare with a model answer</button>'
 '<div class="model" id="m7">Oh no, you poor thing! That sounds horrible. You should go home and get some rest — the report can wait. Why don\'t you see a doctor today? Take it easy and get well soon! 🙏</div>'))

# 8 voice
S.append(("8", '<div class="bsec">★ Voice message</div>'
 '<p class="ins"><b class="x">8</b>Record a voice message for your teacher in Telegram (about 1 minute): ① a time when you or someone in your family was ill — what was wrong? ② how long? (<i>I\'ve had it for… / I had it for…</i>) ③ what advice did you get, and did you take it? '
 '<span class="ua">Запишіть голосове в Telegram (≈1 хв): коли ви чи хтось у родині хворів, як довго, яку пораду отримали і чи скористалися нею.</span></p>'
 + ta("v8", "My key words (optional): …", 44)
 + '<div style="margin-top:20px">%s</div>' % (SELF % "Я розумію розмову про здоров\'я, можу відреагувати на скаргу й дати пораду. Наскільки впевнено?")))

SK = {"g1": "listening", "r2": "listening", "w3": "vocabulary", "c4": "vocabulary", "a5": "grammar:Giving advice", "e6": "grammar"}
html = page("9.1", "Under the weather: listen, react, advise", "HOMEWORK", "Я розумію розмови про здоров'я, можу відреагувати на скаргу (You poor thing!) і дати пораду (should, ought to, why don't you).",
            "Larysa · Outcomes 9.1 · Homework 28.12", CODE, S, K, VOC, acc="#3fa9ad", acc2="#e6f4f4", dark="#2b8185", grad2="#5cc1c4", footer="", extra_js=why_js(WHY, HINT), skills=SK)
open(OUT, "w").write(html); print("ok", OUT, len(K), "keys")
