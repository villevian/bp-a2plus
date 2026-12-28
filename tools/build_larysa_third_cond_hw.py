# -*- coding: utf-8 -*-
"""Larysa · Homework after the 30.12 lesson (third conditional) — DRAFT made before the lesson, adjust after the recording.
Not on the dashboard until Vale assigns it. No audio. Usage: python3 build_larysa_third_cond_hw.py OUT_FILE [STUDENT_CODE]"""
import sys
from bp_page import page, fb, sel, inp, ta, ctl, SELF
from lar_common import e, variants, EX0, RULE, WHYBOX, why_js
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
K, HINT, WHY = {}, {}, {}
S = []
VOC = [("Third conditional", ["If + had (not) + 3rd form, … would (not) have + 3rd form", "might / could have = maybe"]),
       ("3rd forms", ["know – knew – known", "take – took – taken", "leave – left – left", "miss – missed – missed", "be – was – been", "come – came – come"])]
RULE1 = ('<p><b>If + had (not) + 3rd form</b>, … <b>would (not) have + 3rd form</b> — an imaginary past, the opposite of what happened.</p>'
 '<p><i>If I had known, I would have helped.</i> = I didn\'t know, so I didn\'t help.</p><p><b>might / could have</b> = maybe: <i>If he had left earlier, he might have caught the train.</i></p>'
 '<p class="ua">Якби… (але так не сталося). У частині з if — тільки had + 3-тя форма, ніколи would. В іншій частині — would / might / could + have + 3-тя форма.</p>')

C1 = [("If Megan had left home earlier, she wouldn't have missed the train. → Did Megan miss the train?", "Yes", "wouldn't have missed = «не запізнилася б» → насправді запізнилася."),
      ("If I had known about the party, I would have come. → Did I know about the party?", "No", "had known = «якби знала» → насправді не знала."),
      ("If they hadn't booked a table, they wouldn't have got a seat. → Did they book a table?", "Yes", "hadn't booked = «якби не забронювали» → насправді забронювали."),
      ("If Kevin had studied more, he might have passed the exam. → Is it 100% sure he would pass?", "No", "might have = можливо, не 100%.")]
rows = ""
for i, (t, a, w) in enumerate(C1, 1):
    k = "c1_%d" % i; K[k] = [a]; HINT[k] = "The sentence says the opposite of what really happened. · Речення каже протилежне до реальності."; WHY[k] = w
    rows += '<div class="row">%d. %s %s%s</div>' % (i, e(t), sel(k, ["Yes", "No"], 90), fb(k))
S.append(("1", '<div class="bsec">What really happened?</div>' + RULE("third conditional", RULE1)
 + '<p class="ins"><b class="x">1</b>Read and answer. <span class="ua">Прочитайте й дайте відповідь: що сталося насправді?</span></p>' + rows + ctl("c1")))

F2 = [("If I ___ (know) about the traffic, I ___ (leave) earlier.", "had known", "would have left"),
      ("If she ___ (not / forget) her phone, she ___ (call) us.", "hadn't forgotten", "would have called"),
      ("If we ___ (take) a taxi, we ___ (not / be) late.", "had taken", "wouldn't have been"),
      ("If the client ___ (send) the documents on time, he ___ (get) the deferment.", "had sent", "would have got"),
      ("If you ___ (tell) me, I ___ (help) you.", "had told", "would have helped")]
rows = EX0("If he ___ (wear) a hat, he ___ (not / get) cold. → <b>had worn</b> · <b>wouldn't have got</b>")
for i, (t, a, b) in enumerate(F2, 1):
    ka, kb = "f2_%da" % i, "f2_%db" % i
    K[ka] = variants(a); K[kb] = variants(b) + (variants(b.replace("got", "gotten")) if "got" in b else [])
    HINT[ka] = "if-part: had (not) + 3rd form"; HINT[kb] = "other part: would (not) have + 3rd form"; WHY[ka] = a; WHY[kb] = b
    parts = t.split("___")
    rows += '<div class="row">%d. %s%s%s%s%s%s%s</div>' % (i, e(parts[0]), inp(ka, 150), e(parts[1]), inp(kb, 190), e(parts[2]), fb(ka), fb(kb))
S.append(("2", '<div class="bsec">Complete the sentences</div>'
 '<p class="ins"><b class="x">2</b>Put the verbs in the right form. <span class="ua">Поставте дієслова в правильну форму.</span></p>' + rows + ctl("f2")))

J3 = [("Linda didn't set an alarm. She overslept.", "If Linda had set an alarm, she wouldn't have overslept."),
      ("She overslept. She missed the bus.", "If she hadn't overslept, she wouldn't have missed the bus."),
      ("She missed the bus. She was late for the meeting.", "If she hadn't missed the bus, she wouldn't have been late for the meeting."),
      ("She was late. Her boss was angry.", "If she hadn't been late, her boss wouldn't have been angry.")]
rows = EX0("It rained. Linda didn't go for a walk. → <b>If it hadn't rained, Linda would have gone for a walk.</b>")
for i, (fact, a) in enumerate(J3, 1):
    k = "j3_%d" % i; K[k] = variants(a); HINT[k] = "Fact was yes → if-part with not, and the other way round."; WHY[k] = a
    rows += '<div class="row">%d. %s<br>%s%s</div>' % (i, e(fact), inp(k, 560, "If …, … would(n't) have …"), fb(k))
S.append(("3", '<div class="bsec">Linda\'s bad Monday <span class="sub">a chain</span></div>'
 '<p class="ins"><b class="x">3</b>Make one sentence from two facts. <span class="ua">Зробіть одне речення з двох фактів — як ланцюжок на уроці з Марком.</span></p>' + rows + ctl("j3")))

E4 = [("If I would have known, I would have come.", ["If I had known, I would have come."], "У частині з if — had, не would.", "In the if-part: had, not would."),
      ("If she had took a taxi, she wouldn't have been late.", ["If she had taken a taxi, she wouldn't have been late."], "take – took – taken: після had — 3-тя форма.", "After had: the 3rd form taken."),
      ("If we hadn't gone out, we wouldn't got cold.", ["If we hadn't gone out, we wouldn't have got cold."], "would + have + 3-тя форма.", "We need would have + 3rd form."),
      ("If he called me, I would have helped him.", ["If he had called me, I would have helped him."], "Уявне минуле: had + 3-тя форма, не past simple.", "Imaginary past: had called, not called."),
      ("If I had more money in 2026, I would have travelled.", ["If I had had more money in 2026, I would have travelled."], "had (дієслово) у 3-й формі — had → had had.", "The 3rd form of have is had: had had.")]
rows = ""
for i, (w, acc, ua, en) in enumerate(E4, 1):
    k = "e4_%d" % i; K[k] = [v for a in acc for v in variants(a)]; HINT[k] = "Open «Чому? · Why?»."; WHY[k] = acc[0]
    rows += '<div class="row">%d. <s class="wrongs">%s</s> %s<br>%s%s</div>' % (i, e(w), WHYBOX(ua, en), inp(k, 560, "Write the correct sentence"), fb(k))
S.append(("4", '<div class="bsec">Mistake clinic</div>'
 '<p class="ins"><b class="x">4</b>Correct the mistakes. <span class="ua">Виправте помилки — біля кожної пояснення українською та англійською.</span></p>' + rows + ctl("e4")))

S.append(("5", '<div class="bsec">Slack <span class="sub">a lucky escape</span></div>'
 '<p class="ins"><b class="x">5</b>Your colleague Linda writes in Slack. Reply in 3–4 sentences with at least two third conditional sentences. '
 '<span class="ua">Колега Лінда пише в Slack. Дайте відповідь 3–4 реченнями, щонайменше два речення третього типу.</span></p>'
 '<div class="slack"><b>Linda</b><span class="t">09:15</span><br>Thank you SO much for calling that client yesterday! He almost missed the deadline for the new rules 😅 What would have happened if you hadn\'t called him?</div>'
 + ta("s5", "If I hadn't called him, …", 90)
 + '<button class="btn l" type="button" onclick="model(\'m5\')">Compare with a model answer</button>'
 '<div class="model" id="m5">No problem! If I hadn\'t called him, he would have missed the deadline. And if he had missed it, his company might have lost the deferment for its workers. If he had read our letter, he wouldn\'t have needed my call 😄</div>'))

S.append(("6", '<div class="bsec">★ Voice message</div>'
 '<p class="ins"><b class="x">6</b>Record a voice message for your teacher in Telegram (about 1 minute). Choose one moment from 2026 and tell the chain: what happened → what would have happened if…. Use at least three <i>If…, … would / might have…</i> '
 '<span class="ua">Запишіть голосове в Telegram (≈1 хв): один момент з 2026 року ланцюжком — що сталося і що було б, якби… Щонайменше три речення третього типу.</span></p>'
 + ta("v6", "My key words (optional): …", 44)
 + '<div style="margin-top:20px">%s</div>' % (SELF % "Я можу уявити інше минуле: If + had + 3-тя форма, … would / might have + 3-тя форма. Наскільки впевнено?")))

SK = {"c1": "grammar:Third conditional", "f2": "grammar:Third conditional", "j3": "grammar:Third conditional", "e4": "grammar:Third conditional"}
html = page("30.12", "If only…", "HOMEWORK", "Я можу уявити інше минуле й пояснити, що було б інакше: If + had + 3-тя форма, … would / might have + 3-тя форма.",
            "Larysa · Third conditional · Homework 30.12", CODE, S, K, VOC, acc="#3fa9ad", acc2="#e6f4f4", dark="#2b8185", grad2="#5cc1c4", footer="", extra_js=why_js(WHY, HINT), skills=SK)
open(OUT, "w").write(html); print("ok", OUT, len(K), "keys")
