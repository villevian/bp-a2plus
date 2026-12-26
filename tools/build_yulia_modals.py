"""Yulia · GE B2 · the table of modal verb functions promised on 19.12 (Fireflies 53:23–54:52):
"ми пройдемося по модальним дієсловам, які у них функції ... в мене була табличка на 2 A4 сторінки, і там всі функції: і для критики, і для advice,
і для logical assumption, і попросити, requirement, і заборонити, prohibition, to show that something is okay" + you might have heard (might + have + 3rd form → the way to the 3rd conditional).
Page = the two-page A4 table (present / future and past side by side, printable) + B2 practice in her world (legal and business English, an international company).
Bloom ↑: remember (table, match) → understand (functions) → apply (deduction, past modals) → analyse (typical mistakes with why UA/EN, listening) → evaluate (listening C) → create (Slack thread with a box, voice).
Listening: AI Studio (script /mnt/project-files/yulia/yulia-modals-ai-studio-script.txt) → ge-yulia/lessons/audio/modals-contract.mp3.
Usage: python3 build_yulia_modals.py OUT.html [STUDENT_CODE]"""
import sys, os, json
from bp_page import page, fb, sel, inp, ta, ctl, radios, SELF
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
ACC, ACC2, DARK, GR2 = "#2f6db5", "#e7f0fb", "#1f4f8f", "#6fa8e6"
FB = "../feedback/2026-12-19.html"
def ua(t): return '<span class="ua">🇺🇦 %s</span>' % t
def rule(html): return '<details class="rl"><summary>📘 Відкрий, подивись правило</summary><div class="rb">%s</div></details>' % html
K = {}; H = {}; LET = "ABCDEF"
FBC = '<a class="fbl" href="%s">📝 <b>Feedback on our first lesson 19.12</b> →</a>' % FB

T1 = [  # function, UA, present / future, past
 ("Ability", "вміти, змогти", "<b>can</b> · <b>be able to</b><br><i>I can read contracts in English. · I’ll be able to join at 3.</i>",
  "<b>could</b> (взагалі) · <b>was able to / managed to</b> (один раз, з зусиллям)<br><i>I could read at four. · We managed to close the deal.</i>"),
 ("Logical assumption: sure YES", "логічний висновок: точно так", "<b>must</b> + verb<br><i>The client must be busy — she isn’t answering.</i>",
  "<b>must have</b> + V3<br><i>They must have received the contract — it was delivered.</i>"),
 ("Logical assumption: sure NO", "точно ні, неможливо", "<b>can’t / couldn’t</b> + verb<br><i>That can’t be the final version.</i>",
  "<b>can’t have / couldn’t have</b> + V3<br><i>He can’t have signed it — he was on holiday.</i>"),
 ("Logical assumption: maybe", "можливо", "<b>may / might / could</b> (+ not)<br><i>The court might postpone the hearing.</i>",
  "<b>may / might / could have</b> + V3<br><i>You might have heard about the new rules.</i>"),
 ("Permission", "дозвіл: можна", "<b>can · may · be allowed to</b><br><i>May I record the call? · We’re allowed to share the draft.</i>",
  "<b>could · was allowed to</b><br><i>We were allowed to see the documents.</i>"),
 ("Requirement / obligation", "вимога, обов’язок", "<b>must</b> (я вважаю) · <b>have to / need to</b> (правило, ззовні) · <b>be supposed to</b> (так домовлено)<br><i>All partners have to sign by Friday.</i>",
  "<b>had to</b> · <b>was supposed to</b> (але не зробив)<br><i>He was supposed to send it yesterday.</i>"),
 ("No obligation: something is OK", "не обов’язково, і так нормально", "<b>don’t have to · don’t need to · needn’t</b><br><i>You don’t have to come to the office — Zoom is fine.</i>",
  "<b>didn’t need to</b> (і не робили) · <b>needn’t have</b> + V3 (зробили, а було не треба)<br><i>We needn’t have hurried — the meeting was moved.</i>"),
 ("Prohibition", "заборона", "<b>mustn’t · can’t · not be allowed to</b><br><i>You mustn’t share client data.</i>", "<b>couldn’t · wasn’t allowed to</b><br><i>We weren’t allowed to take photos.</i>")]
T2 = [
 ("Advice", "порада", "<b>should · ought to</b> · <b>had better</b> (інакше будуть проблеми)<br><i>You should ask a local lawyer. · We’d better check the dates.</i>",
  "<b>should have / ought to have</b> + V3 (жаль)<br><i>I should have read the small print.</i>"),
 ("Criticism / regret", "критика, жаль", "<b>You should / shouldn’t…</b><br><i>You shouldn’t promise dates you can’t keep.</i>",
  "<b>should have · shouldn’t have · could have</b> + V3<br><i>You could have told me! · They shouldn’t have changed the terms.</i>"),
 ("Requests", "прохання", "<b>Could you…? · Would you mind + -ing? · Can / May I…?</b><br><i>Would you mind sending the draft again?</i>", "—"),
 ("Offers & suggestions", "пропозиція", "<b>Shall I…? · I’ll… · You could… · You might want to…</b><br><i>Shall I set up a call? · You might want to check clause 5.</i>", "<b>could have</b> + V3 (була можливість)<br><i>We could have used a different form.</i>"),
 ("Expectation", "очікування: мабуть, має", "<b>should</b> = probably<br><i>The documents should arrive tomorrow.</i>", "<b>should have</b> + V3 (мало бути, але ні)<br><i>The courier should have come by now.</i>"),
 ("Willingness / refusal, habits", "згода, відмова, звички", "<b>will / won’t</b><br><i>I’ll help you. · The system won’t accept my file.</i>",
  "<b>would</b> (звичка) · <b>wouldn’t</b> (відмовився)<br><i>We would meet every Friday. · He wouldn’t sign.</i>")]
def tbl(rows, page_no):
    return ('<div class="a4" id="a4p%d"><div class="a4h"><b>Modal verbs · functions</b><span>Page %d of 2 · Yulia · B2</span></div><div class="tbl"><table>'
            '<tr><th>Function</th><th>Present / future</th><th>Past</th></tr>' % (page_no, page_no) +
            "".join("<tr><td><b>%s</b><br><small>🇺🇦 %s</small></td><td>%s</td><td>%s</td></tr>" % r for r in rows) + '</table></div></div>')
RULE0 = ('<div class="aristo"><b>🎩 Three rules for all modals:</b> ① no <b>to</b> after them: <i>must sign</i> · ② no <b>do / does</b>: <i>Can I…? · They mustn’t…</i> · '
         '③ no <b>-s</b>: <i>she should</i>. <b>Past</b> = modal + <b>have + V3</b>: <i>might have heard, must have sent, should have checked</i> — '
         'це той самий місток, який потім веде нас до 3rd conditional.<br>Not real modals, so they change: <i>have to, need to, be able to, be allowed to, be supposed to</i>.</div>')
s1 = (FBC + '<div class="bsec">Grammar <span class="sub">The two-page table</span></div><p class="ins"><b class="x">1</b>Read the table: one function per row, present on the left, past on the right. '
      + ua("Це табличка на 2 сторінки A4, яку я обіцяла на першому уроці. Друкується альбомно, по сторінці на аркуш.") + '</p>' +
      tbl(T1, 1) + tbl(T2, 2) + RULE0 + '<div class="ctl"><button class="btn l" onclick="window.print()">🖨 Print the table (2 × A4)</button></div>')

# 2 Match — two parts of six
P1 = [("He can’t have read the email.", "logical assumption: sure no (past)"), ("You might want to check clause 4.", "a polite suggestion"), ("We were supposed to sign on Monday.", "an arrangement that didn’t happen"),
      ("You don’t have to attend in person.", "no obligation"), ("She must be in court today.", "logical assumption: sure yes"), ("We managed to settle the case.", "ability on one occasion (past)")]
P2 = [("You shouldn’t have sent the draft to the client.", "criticism"), ("Would you mind resending the invoice?", "a polite request"), ("The parcel should arrive by noon.", "expectation"),
      ("We needn’t have printed all the copies.", "did it, but it wasn’t necessary"), ("You mustn’t disclose the price.", "prohibition"), ("The bank wouldn’t open the account.", "refusal in the past")]
MIX = [[4, 2, 0, 5, 1, 3], [3, 5, 1, 0, 4, 2]]
s2 = ('<div class="bsec">Grammar <span class="sub">What does it do?</span></div><p class="ins"><b class="x">2</b>Match the sentences (1–6) with the functions (A–F). Write the letter. '
      + ua("Дві короткі частини по шість. Звіряйся з таблицею.") + '</p>')
for part, (P, pre, mix) in enumerate(((P1, "a", MIX[0]), (P2, "b", MIX[1]))):
    for qi in range(6): K["%s_%d" % (pre, qi + 1)] = [LET[mix.index(qi)]]
    left = "".join('<div class="mq">%d %s <b>%s</b>%s</div>' % (i + 1, inp("%s_%d" % (pre, i + 1), 46, "A–F"), w, fb("%s_%d" % (pre, i + 1))) for i, (w, _) in enumerate(P))
    right = "".join('<div class="ma"><b>%s</b> %s</div>' % (LET[n], P[qi][1]) for n, qi in enumerate(mix))
    s2 += ('<div class="ph">Part %d of 2</div><div class="match2"><div>%s</div><div>%s</div></div>' % (part + 1, left, right)) + ctl(pre)
H["a"] = H["b"] = "Дивись на форму: have + V3 = минуле; must / can’t = впевненість; might = можливо."

# 3 Logical assumptions — rewrite
Q3 = [("I’m sure the client has received the contract.", "The client ___ the contract.", ["must have received"]),
      ("It’s impossible that Mark signed it — he was in Istanbul.", "Mark ___ it.", ["can't have signed", "can’t have signed", "couldn't have signed", "couldn’t have signed"]),
      ("Perhaps they sent the wrong version.", "They ___ the wrong version.", ["might have sent", "may have sent", "could have sent"]),
      ("I’m sure she is in a meeting now.", "She ___ in a meeting now.", ["must be"]),
      ("It’s impossible that this is the final draft.", "This ___ the final draft.", ["can't be", "can’t be", "couldn't be", "couldn’t be"]),
      ("Maybe the court will postpone the hearing.", "The court ___ the hearing.", ["might postpone", "may postpone", "could postpone"]),
      ("Perhaps you have heard about the new GDPR fines.", "You ___ about the new GDPR fines.", ["might have heard", "may have heard"])]
for i, (_, _, a) in enumerate(Q3): K["c_%d" % (i + 1)] = a
R3 = ("<p><b>Logical assumption</b> — висновок з фактів. Обираємо, наскільки ми впевнені:</p>"
      "<div class='tbl'><table><tr><th></th><th>зараз</th><th>у минулому</th></tr>"
      "<tr><td>точно так (95%)</td><td><b>must</b> be</td><td><b>must have</b> been / sent</td></tr>"
      "<tr><td>можливо (50%)</td><td><b>may / might / could</b> be</td><td><b>may / might / could have</b> sent</td></tr>"
      "<tr><td>точно ні (0%)</td><td><b>can’t / couldn’t</b> be</td><td><b>can’t / couldn’t have</b> sent</td></tr></table></div>"
      "<p>⚠️ Протилежність до <i>must</i> у висновках — <b>can’t</b>, а не <s>mustn’t</s> (mustn’t = заборона).</p>"
      "<p class='en'>EN: must (sure yes) · might (maybe) · can’t (sure no). Past: + have + V3. The opposite of must here is can’t, not mustn’t.</p>")
s3 = ('<div class="bsec">Grammar <span class="sub">Logical assumptions: now and in the past</span></div><p class="ins"><b class="x">3</b>Rewrite the sentences with a modal verb. Write only the missing words. '
      + ua("Спершу вирішуй, наскільки ти впевнена: точно так, можливо чи точно ні. Потім — зараз чи в минулому.") + '</p>' + rule(R3) +
      "".join('<div class="row">%d <span class="src">%s</span><br>→ %s%s</div>' % (i + 1, q, t.replace("___", inp("c_%d" % (i + 1), 190)), fb("c_%d" % (i + 1))) for i, (q, t, _) in enumerate(Q3)) + ctl("c"))
H["c"] = "I’m sure → must. Impossible → can’t. Perhaps → might. Минуле → додай have + V3."

# 4 Tricky pairs — choose
Q4 = [("We ___ — the client cancelled the meeting, so I stayed at home and slept longer.", ["didn’t need to go", "needn’t have gone"], "didn’t need to go"),
      ("We ___ — we drove two hours, and then the meeting was cancelled!", ["didn’t need to go", "needn’t have gone"], "needn’t have gone"),
      ("You ___ use your personal email for client files. It’s against our policy.", ["mustn’t", "don’t have to"], "mustn’t"),
      ("You ___ print the contract. An e-signature is fine.", ["mustn’t", "don’t have to"], "don’t have to"),
      ("We ___ send the invoice today, or they won’t pay before the holidays.", ["had better", "would rather"], "had better"),
      ("He ___ call me yesterday, but he forgot.", ["was supposed to", "had to"], "was supposed to"),
      ("The system was down, but in the end we ___ submit the documents on time.", ["could", "managed to"], "managed to"),
      ("— Can I borrow your charger? — Sorry, I ___ give it to you. I need it for court.", ["can’t", "mustn’t"], "can’t")]
for i, (_, _, a) in enumerate(Q4): K["d_%d" % (i + 1)] = [a, a.replace("’", "'")]
R4 = ("<ul><li><b>didn’t need to go</b> — не треба було, і <b>не пішли</b> · <b>needn’t have gone</b> — пішли, а виявилося, що <b>не треба</b> 😤</li>"
      "<li><b>mustn’t</b> — заборонено · <b>don’t have to</b> — не обов’язково (можна, але не треба)</li>"
      "<li><b>had better</b> — краще зробити, бо інакше будуть наслідки (сильніше за should)</li>"
      "<li><b>was supposed to</b> — так домовлялися, але не сталося · <b>had to</b> — довелося (і зробили)</li>"
      "<li><b>could</b> — вміла взагалі · <b>managed to / was able to</b> — змогла <b>один раз</b>, у конкретній ситуації</li></ul>"
      "<p class='en'>EN: needn’t have done = did it, unnecessarily · mustn’t = prohibited · don’t have to = not necessary · had better = or there’ll be trouble · "
      "was supposed to = planned but didn’t happen · managed to = succeeded once.</p>")
s4 = ('<div class="bsec">Grammar <span class="sub">Tricky pairs</span></div><p class="ins"><b class="x">4</b>Choose the right option. '
      + ua("Тут ті пари, які найчастіше плутають на B2. Правило — під кнопкою.") + '</p>' + rule(R4) +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", sel("d_%d" % (i + 1), o, 180)), fb("d_%d" % (i + 1))) for i, (q, o, _) in enumerate(Q4)) + ctl("d"))
H["d"] = "Зробили зайве → needn’t have. Заборона → mustn’t. Домовлялися, але ні → was supposed to. Один раз змогли → managed to."

# 5 Criticism and regret in a Slack thread
Q5 = [("Lauren: The client got the draft with our internal comments 😱 Who sent it?\nRyan: I did. I ___ (check) it first. I’m so sorry.", ["should have checked"]),
      ("Lauren: Well, you ___ (send) it without asking me.", ["shouldn't have sent", "shouldn’t have sent"]),
      ("Ryan: You’re right. And you ___ (tell) me the file had comments!", ["could have told"]),
      ("Lauren: Fair. We both ___ (be) more careful.", ["should have been"]),
      ("Ryan: Next time I ___ (ask) you before I send anything. Promise.", ["will ask", "'ll ask", "’ll ask"]),
      ("Lauren: OK. Now we ___ (write) to them before they read clause 7 😅", ["had better write", "'d better write", "’d better write", "should write"])]
for i, (_, a) in enumerate(Q5): K["e_%d" % (i + 1)] = a
s5 = ('<div class="bsec">Grammar <span class="sub">Criticism and regret</span></div><p class="ins"><b class="x">5</b>Complete the Slack thread. Use the verb in brackets with <i>should have, shouldn’t have, could have, will</i> or <i>had better</i>. '
      + ua("Як говорять, коли щось пішло не так: жаль, критика, обіцянка, терміновий крок.") + '</p>'
      '<div class="slack"><b>#legal-team</b> · Monday, 9:12</div>' +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("\n", "<br>").replace("___", inp("e_%d" % (i + 1), 200)), fb("e_%d" % (i + 1))) for i, (q, _) in enumerate(Q5)) + ctl("e"))
H["e"] = "Жаль про минуле → should have + V3. Критика → shouldn’t have / could have. Обіцянка → will. Терміново → had better."

# 6 Listening
AUD = ('<div class="aud"><audio controls preload="none" src="audio/modals-contract.mp3" onerror="this.nextElementSibling.style.display=\'block\';this.style.display=\'none\'"></audio>'
       '<div class="pend" style="display:none">🎧 Аудіо зовсім скоро з’явиться тут. Поки зроби інші завдання.</div></div>')
Q6 = [("The partner in Bucharest hasn’t signed the agreement yet.", "T"), ("Megan is sure the courier lost the documents.", "F"),
      ("The agreement had to be signed by 31 December.", "T"), ("Daniel thinks they needn’t have used a courier.", "T"),
      ("They are not allowed to use e-signatures in this case.", "F"), ("Megan will call the partner today.", "T")]
for i, (_, a) in enumerate(Q6): K["g_%d" % (i + 1)] = [a]
Q6b = [("They ___ it by now — it’s been a week.", ["must have received"]), ("Or the courier ___ it to the wrong office.", ["might have taken", "may have taken"]),
       ("It ___ in the post — I tracked it.", ["can't be", "can’t be"]), ("We ___ a courier at all.", ["needn't have used", "needn’t have used"]),
       ("We ___ to use e-signatures, it’s in clause 12.", ["are allowed", "'re allowed", "’re allowed"]), ("We ___ call them today.", ["had better", "'d better", "’d better"])]
for i, (_, a) in enumerate(Q6b): K["h_%d" % (i + 1)] = a
s6 = ('<div class="bsec">Listening <span class="sub">Where is the signed agreement?</span></div><p class="ins"><b class="x">6</b>🎧 Megan and Daniel work at a London company. Their partner in Bucharest hasn’t returned the signed agreement. Listen. '
      + ua("Слухай двічі. Перший раз — що сталося і що вони вирішили.") + '</p>' + AUD +
      '<p class="ins"><b class="q">A</b>True (T) or false (F)?</p>' +
      "".join('<div class="row">%d %s &nbsp; %s%s</div>' % (i + 1, q, radios("g_%d" % (i + 1), [("T", "T"), ("F", "F")]), fb("g_%d" % (i + 1))) for i, (q, _) in enumerate(Q6)) + ctl("g", "chkRad") +
      '<p class="ins"><b class="q">B</b>Listen again. Write the modal phrase you hear. ' + ua("Слів-підказок немає: пиши те, що почула.") + '</p>' +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", inp("h_%d" % (i + 1), 180)), fb("h_%d" % (i + 1))) for i, (q, _) in enumerate(Q6b)) + ctl("h") +
      '<p class="ins"><b class="q">C</b>Your opinion. Daniel wants to switch to e-signatures for all foreign partners. What are the pros and the risks? Would you agree, as a lawyer? Write 4–5 sentences with at least three modals. '
      + ua("Почни так: On the one hand, we could … On the other hand, we might … I think we should …") + '</p>' + ta("h_c", "On the one hand, … On the other hand, … I think we should …", 110))
H["g"] = "Слухай ще раз частину про дедлайн і про clause 12."
H["h"] = "Це форми з таблиці: must have, might have, can’t be, needn’t have, be allowed to, had better."

# 7 Typical B2 mistakes (why UA + EN)
M7 = [("The partners must to sign by Friday.", ["The partners must sign by Friday."], "Після модального — без to.", "No to after a modal."),
      ("She can’t came to the hearing yesterday.", ["She couldn't come to the hearing yesterday.", "She couldn’t come to the hearing yesterday.", "She wasn't able to come to the hearing yesterday.", "She wasn’t able to come to the hearing yesterday."], "Минуле від can — could / wasn’t able to, а дієслово в першій формі.", "Past of can: couldn’t + base verb."),
      ("He should has told us.", ["He should have told us."], "Should + have (завжди have, навіть з he) + V3.", "should + have + V3, never has."),
      ("Would you mind to send the draft again?", ["Would you mind sending the draft again?"], "Would you mind + -ing.", "Would you mind + -ing."),
      ("It must be Mark who sent it yesterday.", ["It must have been Mark who sent it yesterday."], "Висновок про минуле → must have been.", "A deduction about the past: must have been."),
      ("You mustn’t come to the office tomorrow, we can talk on Zoom. (= не обов’язково)", ["You don't have to come to the office tomorrow, we can talk on Zoom.", "You don’t have to come to the office tomorrow, we can talk on Zoom.", "You needn't come to the office tomorrow, we can talk on Zoom.", "You needn’t come to the office tomorrow, we can talk on Zoom."], "Не обов’язково = don’t have to / needn’t. Mustn’t = заборонено!", "not necessary = don’t have to; mustn’t = prohibited."),
      ("After three hours we could find the mistake in the contract.", ["After three hours we managed to find the mistake in the contract.", "After three hours we were able to find the mistake in the contract."], "Змогли один раз, з зусиллям → managed to / were able to.", "Success on one occasion: managed to / were able to."),
      ("You had better to check the dates.", ["You had better check the dates.", "You'd better check the dates.", "You’d better check the dates."], "Had better + дієслово без to.", "had better + base verb (no to).")]
for i, (_, a, _, _) in enumerate(M7): K["m_%d" % (i + 1)] = a
s7 = ('<div class="bsec">Accuracy <span class="sub">Typical B2 mistakes with modals</span></div><p class="ins"><b class="x">7</b>Correct the sentences. '
      + ua("Це типові помилки на рівні B2. Під кожним — чому це помилка, українською й англійською.") + '</p>' +
      "".join('<div class="row">%d <s class="bad">%s</s><div class="why">🇺🇦 %s<br>🇬🇧 %s</div>%s%s</div>' % (i + 1, q, wu, we, inp("m_%d" % (i + 1), 460), fb("m_%d" % (i + 1))) for i, (q, _, wu, we) in enumerate(M7)) + ctl("m"))
H["m"] = "Прибери to, постав have, -ing після mind, have been для минулого, managed to для одного разу."

# 8 Writing (Slack) + 9 voice
BOX = ["must have …", "can’t have …", "might have …", "should have …", "needn’t have …", "we’d better …", "be supposed to …", "Would you mind …ing?"]
AI = ('<div class="card" style="background:#eef4ff;border-left:4px solid #3b7dd8">🤖 Спершу напиши <b>свою</b> версію. Якщо потім перевіриш у ChatGPT, '
      '<b>залиш обидві</b>: <i>Моя версія: … / Виправлена (ChatGPT): …</i> Так я побачу, що потренувати на уроці.</div>')
s8 = ('<div class="bsec">Writing <span class="sub">A Slack thread</span></div><p class="ins"><b class="x">8</b>Write a Slack thread (6–8 messages) between you and your colleague in London, James. '
      'A partner in Istanbul has sent back a contract with a different payment date. Guess what happened, say what someone should or shouldn’t have done, and agree on the next step. Use at least <b>6</b> phrases from the box. '
      + ua("Ти пишеш і за себе, і за James. Пиши як у робочому Slack: коротко, по суті, ввічливо.") + '</p>'
      '<div class="chips">' + "".join("<span>%s</span>" % b for b in BOX) + '</div>'
      '<div class="slack"><b>#contracts</b> · James: <i>Morning! Have you seen the Istanbul contract? The payment date is 60 days, not 30 🤔</i></div>' +
      ta("s8", "You: Morning! Yes, I’ve just seen it. They must have …\nJames: …", 170) + AI +
      '<div class="bsec">Speaking <span class="sub">Voice message</span></div><p class="ins"><b class="x">9</b>Record a voice message in Telegram (about 1.5 minutes): <b>a situation at work that went wrong</b> (or almost went wrong). '
      'What happened? What might / must have caused it? What should you or others have done? What did you manage to do in the end? '
      + ua("Говори без листка — тільки план із 3 пунктів. Мета — не ідеальна граматика, а впевнене мовлення без довгих пауз.") + '</p>'
      '<div class="card">📌 Checklist: ☐ must have / might have ☐ should have / shouldn’t have ☐ managed to ☐ one more modal from page 2 of the table</div>' + ta("v9", "I sent it ✅ / my plan: 1) … 2) … 3) …", 60) +
      '<div style="margin-top:20px">%s</div>' % (SELF % "I know the functions of modal verbs and I can use them for the present and the past at work. How well can you do this now?") + FBC)

XJS = ("window.HINTS=%s;" % json.dumps(H, ensure_ascii=False)) + r"""document.head.insertAdjacentHTML("beforeend",`<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}
.card{border:1px solid #d6dbe4;border-radius:10px;padding:10px 14px;background:#fff;margin:10px 0}.row .fb{display:inline!important;margin:0 4px}.src{color:#4d4d4f}
.ph{font-weight:600;color:#1f4f8f;margin:14px 0 4px}.match2{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:760px){.match2{grid-template-columns:1fr}}.mq,.ma{padding:7px 10px;margin:6px 0;border-radius:8px;background:#fff;border:1px solid #d6dbe4}.ma{background:#f3f7fd}.mq input{text-align:center;text-transform:uppercase;font-weight:700}
details.rl{margin:8px 0 12px;border:1.5px dashed #2f6db5;border-radius:10px;background:#f6f9fe}details.rl summary{cursor:pointer;padding:8px 14px;color:#1f4f8f;font-weight:600}.rb{padding:2px 16px 10px;font-size:15.5px}.rb .en{color:#555;font-size:14.5px}
.why{font-size:14px;color:#5a5f6a;background:#fff8ec;border-left:3px solid #f0b44c;padding:4px 10px;margin:4px 0 6px;border-radius:4px}s.bad{color:#b03a2e}
.aud{margin:10px 0}.aud audio{width:100%;max-width:560px}.pend{background:#fff8ec;border:1px solid #f0c36d;border-radius:8px;padding:10px 14px}
.row .opt{display:inline-flex;align-items:center;gap:4px;margin:0 14px 0 6px}.row .opt input{margin:0}
.fbl{display:block;margin:0 0 14px;padding:10px 14px;border-radius:10px;background:#fff7e6;border:1.5px solid #f0c36d;color:#7a4b00;text-decoration:none}.fbl:hover{background:#ffefcc}
.slack{border-left:4px solid #4a154b;background:#faf7fb;padding:8px 12px;border-radius:6px;margin:8px 0}
.a4{background:#fff;border:1px solid #cfdcef;border-radius:12px;padding:14px 16px;margin:10px 0}.a4h{display:flex;justify-content:space-between;flex-wrap:wrap;gap:6px;border-bottom:2px solid #2f6db5;padding-bottom:6px;margin-bottom:8px}.a4h b{font-size:20px;color:#1f4f8f;font-weight:600}.a4h span{color:#6d6e70;font-size:14px}
.tbl{overflow-x:auto}.tbl table{border-collapse:collapse;width:100%;font-size:15px}.tbl th,.tbl td{border:1px solid #d7e3f3;padding:6px 8px;text-align:left;vertical-align:top}.tbl th{background:#e7f0fb;color:#1f4f8f;font-weight:600}.tbl td:first-child{width:22%}.tbl tr:nth-child(even) td{background:#fbfcfe}
.aristo{background:#f3f7fd;border-left:4px solid #2f6db5;padding:10px 14px;margin-top:10px;border-radius:6px;font-size:15px}
@media print{body *{visibility:hidden}#a4p1,#a4p1 *,#a4p2,#a4p2 *{visibility:visible}#a4p1,#a4p2{position:relative;border:0;page-break-after:always}header,nav,.top,.out1,details.voc{display:none!important}.sec{display:block!important}@page{size:A4 landscape;margin:10mm}}</style>`);"""
secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6), ("7", s7), ("8", s8)]
SK = {"a": "grammar:modal verbs", "b": "grammar:modal verbs", "c": "grammar:logical assumptions", "d": "grammar:modal verbs", "e": "grammar:past modals",
      "g": "listening", "h": "listening", "m": "grammar:modal verbs"}
h = page("🎩", "Modal verbs: functions (B2)", "TABLE + PRACTICE · promised 19.12", "Know what modal verbs do (assumption, obligation, criticism, advice…) and use them for the present and the past at work.",
         "GE B2 Yulia · Modal verbs table", CODE, secs, K, None, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2, extra_js=XJS, skills=SK)
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True); open(OUT, "w").write(h); print("ok", len(h))
