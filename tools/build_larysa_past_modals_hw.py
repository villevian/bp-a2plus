# -*- coding: utf-8 -*-
"""Larysa · Homework after the 28.12 lesson (modals in the past), due before Wed 30.12.
Recall → transform → should have → mistakes (why UA+EN) → Slack reply to a colleague → voice message. No audio.
Usage: python3 build_larysa_past_modals_hw.py OUT_FILE [STUDENT_CODE]"""
import sys
from bp_page import page, fb, sel, inp, ta, ctl, SELF
from lar_common import e, variants, EX0, RULE, WHYBOX, V3TABLE, why_js
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
K, HINT, WHY = {}, {}, {}
S = []
VOC = [("How sure am I?", ["must have + 3rd form = I'm sure", "might / may / could have + 3rd form = maybe", "can't have + 3rd form = sure it didn't"]),
       ("Mistakes", ["should have + 3rd form", "shouldn't have + 3rd form", "could have + 3rd form"])]
RULEALL = ('<p>✅ <b>must have</b> + 3rd form — I\'m sure · 🤔 <b>might / may / could have</b> — maybe · ❌ <b>can\'t have</b> — I\'m sure it didn\'t happen.</p>'
 '<p><b>should have</b> — a good idea, but it didn\'t happen · <b>shouldn\'t have</b> — it happened, but it was a bad idea · <b>could have</b> — it was possible (soft criticism).</p>'
 '<p class="ua">Після модального — завжди have + 3-тя форма (не has). «Точно ні» — can\'t have, а не mustn\'t have. Обов\'язок у минулому — had to.</p>')

C1 = [("Megan's eyes are red and she's smiling. She <b>___</b> watched a sad film. (maybe)", "might have", "Можливо → might / may / could have."),
      ("The fridge is empty. My son <b>___</b> eaten everything! (I'm sure)", "must have", "Доказ: холодильник порожній → must have."),
      ("David <b>___</b> stolen the money — he was on holiday in Spain that week. (I'm sure he didn't)", "can't have", "Він був в Іспанії → точно ні → can't have."),
      ("The client hasn't called back. He <b>___</b> lost my number. (maybe)", "might have", "Ми не знаємо напевно → might have."),
      ("The roads are white this morning. It <b>___</b> snowed at night. (I'm sure)", "must have", "Доказ → must have."),
      ("Jessica <b>___</b> finished the report — she started it only an hour ago, and it's 40 pages! (I'm sure she didn't)", "can't have", "Неможливо за годину → can't have.")]
rows = EX0("The street is wet. It <b>must have</b> rained. <span class=\"cue\">(I'm sure)</span>")
for i, (t, a, w) in enumerate(C1, 1):
    k = "c1_%d" % i; K[k] = [a] + (["may have", "could have"] if a == "might have" else []); HINT[k] = "Look at the brackets: sure / maybe / sure it didn't."; WHY[k] = w
    rows += '<div class="row">%d. %s%s</div>' % (i, t.replace("<b>___</b>", sel(k, ["must have", "might have", "can't have"], 140)), fb(k))
S.append(("1", '<div class="bsec">How sure are you?</div>' + RULE("modals in the past", RULEALL)
 + '<p class="ins"><b class="x">1</b>Choose the right modal. <span class="ua">Оберіть модальне дієслово за підказкою в дужках.</span></p>' + rows + ctl("c1")))

T2 = [("I'm sure he forgot his password.", "He must have forgotten his password."),
      ("Maybe she went to the doctor.", "She might have gone to the doctor."),
      ("I'm sure they didn't see the new rules.", "They can't have seen the new rules."),
      ("Maybe the client didn't get our message.", "The client might not have got our message."),
      ("I'm sure Ann was exhausted.", "Ann must have been exhausted.")]
rows = EX0("I'm sure Mark caught the flu at work. → <b>Mark must have caught the flu at work.</b>")
for i, (a, b) in enumerate(T2, 1):
    k = "t2_%d" % i; K[k] = variants(b) + (variants(b.replace("might", "may")) if "might" in b else []); HINT[k] = "I'm sure → must have · maybe → might have · I'm sure … didn't → can't have. Then have + 3rd form."; WHY[k] = b
    rows += '<div class="row">%d. %s<br>%s%s</div>' % (i, e(a), inp(k, 440, "Write the sentence with a modal"), fb(k))
S.append(("2", '<div class="bsec">Say it with a modal</div>'
 '<p class="ins"><b class="x">2</b>Rewrite the sentence with <b>must / might / can\'t have</b>. Don\'t use <i>maybe</i> or <i>I\'m sure</i>. <span class="ua">Перепишіть речення з модальним дієсловом — без maybe та I\'m sure.</span></p>'
 + V3TABLE + rows + ctl("t2")))

R3 = [("You didn't take an umbrella, and now you're wet.", "should / take / an umbrella", "I should have taken an umbrella."),
      ("You ate a big pizza at 11 p.m. and slept badly.", "shouldn't / eat / pizza so late", "I shouldn't have eaten pizza so late."),
      ("Your colleague didn't tell you about the meeting. You missed it!", "she / could / tell / me", "She could have told me."),
      ("The client sent the documents on the last day, and they were late.", "he / should / send / them earlier", "He should have sent them earlier."),
      ("You paid for the course and then found it 30% cheaper on another site.", "should / check / other sites", "I should have checked other sites.")]
rows = EX0('You forgot your friend\'s birthday. <span class="cue">(should / write / to her)</span> → <b>I should have written to her.</b>')
for i, (sit, cue, a) in enumerate(R3, 1):
    k = "r3_%d" % i; K[k] = variants(a); HINT[k] = "should(n't) / could + have + 3rd form."; WHY[k] = a
    rows += '<div class="row">%d. %s <span class="cue">(%s)</span><br>%s%s</div>' % (i, e(sit), e(cue), inp(k, 440, "Write the whole sentence"), fb(k))
S.append(("3", '<div class="bsec">What a pity!</div>'
 '<p class="ins"><b class="x">3</b>Say what was a good or a bad idea. <span class="ua">Скажіть, що варто чи не варто було зробити.</span></p>' + rows + ctl("r3")))

E4 = [("She must has left early.", ["She must have left early."], "Після модального — have, не has.", "After a modal verb: have, never has."),
      ("He can't have go home already.", ["He can't have gone home already."], "Після have — 3-тя форма: go – went – gone.", "After have we need the 3rd form: gone."),
      ("Maybe they might have lost the key.", ["They might have lost the key.", "Maybe they lost the key."], "might = «можливо», maybe зайве.", "might already means 'maybe'."),
      ("You should called me!", ["You should have called me!", "You should have called me"], "should have + 3-тя форма.", "We need should have + 3rd form."),
      ("Last year I must work every Saturday.", ["Last year I had to work every Saturday."], "Обов'язок у минулому — had to.", "A past obligation is had to.")]
rows = ""
for i, (w, acc, ua, en) in enumerate(E4, 1):
    k = "e4_%d" % i; K[k] = [v for a in acc for v in variants(a)]; HINT[k] = "Open «Чому? · Why?»."; WHY[k] = acc[0]
    rows += '<div class="row">%d. <s class="wrongs">%s</s> %s<br>%s%s</div>' % (i, e(w), WHYBOX(ua, en), inp(k, 440, "Write the correct sentence"), fb(k))
S.append(("4", '<div class="bsec">Mistake clinic</div>'
 '<p class="ins"><b class="x">4</b>Correct the mistakes. <span class="ua">Виправте помилки — біля кожної пояснення українською та англійською.</span></p>' + rows + ctl("e4")))

S.append(("5", '<div class="bsec">Slack <span class="sub">reply to a colleague</span></div>'
 '<p class="ins"><b class="x">5</b>Your colleague Linda writes to you in Slack. Reply in 3–4 sentences: ① a guess about what happened (<i>might / must / can\'t have</i>) ② what someone should have done ③ what you will do now. '
 '<span class="ua">Колега Лінда пише вам у Slack. Дайте відповідь 3–4 реченнями: припущення, що варто було зробити, і що ви зробите зараз.</span></p>'
 '<div class="slack"><b>Linda</b><span class="t">10:42</span><br>Hi! A client says he didn\'t get our letter about the new rules from 5 January 😟 He\'s very upset. What happened, do you think?</div>'
 + ta("s5", "Hi Linda! He might have…", 90)
 + '<button class="btn l" type="button" onclick="model(\'m5\')">Compare with a model answer</button>'
 '<div class="model" id="m5">Hi Linda! He might have missed it — it could have gone to his spam folder. Or we might have used his old email address. We should have called our clients, not only written to them. I\'ll call him now and send the letter again 👍</div>'))

S.append(("6", '<div class="bsec">★ Voice message</div>'
 '<p class="ins"><b class="x">6</b>Record a voice message for your teacher in Telegram (about 1 minute). Don\'t write it first — just speak. Plan: ① a problem at work or at home this week ② two guesses why (<i>must have / might have</i>) ③ what someone should or shouldn\'t have done. '
 '<span class="ua">Запишіть голосове викладачці в Telegram (≈1 хв), не пишучи текст заздалегідь: проблема цього тижня, два припущення чому, що варто чи не варто було робити.</span></p>'
 + ta("v6", "My key words (optional): …", 44)
 + '<div style="margin-top:20px">%s</div>' % (SELF % "Я можу припустити, що сталося, і сказати, що варто було зробити інакше. Наскільки впевнено?")))

SK = {"c1": "grammar:Modals in the past", "t2": "grammar:Modals in the past", "r3": "grammar:Modals in the past", "e4": "grammar:Modals in the past"}
html = page("28.12", "Guesses and regrets", "HOMEWORK", "Я можу припустити, що сталося (must / might / can't have), і сказати, що варто було зробити інакше (should have).",
            "Larysa · Modals in the past · Homework 28.12", CODE, S, K, VOC, acc="#3fa9ad", acc2="#e6f4f4", dark="#2b8185", grad2="#5cc1c4", footer="", extra_js=why_js(WHY, HINT), skills=SK)
open(OUT, "w").write(html); print("ok", OUT, len(K), "keys")
