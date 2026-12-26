"""Maryna · BP A2 · the table of modal verb functions promised on 21.12 (lesson 2.2 phone orders, Fireflies 47:51:
"у модальних дієслів є багато функцій, на наступний раз я хочу підготувати цілу таку табличку").
Her explanation from the lesson goes into the rule boxes: modals are "aristocrats" — no to after them, no do/don't, no -s, two forms;
let / make / help + verb without to; can for ability, possibility (he can be working), permission (Can I use your pen? No, you cannot), requests;
could = more polite (Could you deliver the order on Monday?); will is a modal too.
Page = the A4 table (printable) + practice. Bloom ↑: remember (table, match) → understand (function) → apply (phone order) → analyse (mistakes, listening)
→ evaluate (listening C) → create (own phone dialogue with a word box, voice message).
Listening audio: AI Studio (script /mnt/project-files/maryna/maryna-modals-ai-studio-script.txt) → bp-maryna/lessons/2-2/audio/modals-call.mp3.
Usage: python3 build_maryna_modals.py OUT.html [STUDENT_CODE]"""
import sys, os, json
from bp_page import page, fb, sel, inp, ta, ctl, radios, SELF
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
ACC, ACC2, DARK, GR2 = "#2e8b57", "#e3f3ea", "#1f6b42", "#5bbd86"
FB = "../../../feedback/2026-12-21.html"
def ua(t): return '<span class="ua">🇺🇦 %s</span>' % t
def rule(html): return '<details class="rl"><summary>📘 Відкрий, подивись правило</summary><div class="rb">%s</div></details>' % html
K = {}; H = {}; LET = "ABCDEF"
FBC = '<a class="fbl" href="%s">📝 <b>Feedback on our lesson 21.12</b> — the phone order, can / can’t, could you…? →</a>' % FB

ROWS = [  # function UA, function EN, modal, example, negative / question
 ("Я вмію", "ability", "can / can’t<br><small>минуле: could / couldn’t</small>", "I <b>can</b> speak English.<br>I <b>couldn’t</b> swim when I was five.", "Can you drive? — Yes, I can."),
 ("Можливо (припущення)", "possibility", "can · may · might", "Peter <b>can</b> be on a call now.<br>It <b>might</b> rain today.", "He <b>might not</b> answer."),
 ("Можна? (дозвіл)", "permission", "can · could · may", "<b>Can</b> I use your pen?<br><b>May</b> I come in?", "No, you <b>cannot</b>. I need it."),
 ("Прохання", "request", "can you…? · could you…?<br><small>could = ввічливіше</small>", "<b>Could</b> you deliver the order on Monday?", "<b>Can</b> you send me the price list?"),
 ("Пропоную допомогу", "offer", "can I…? · shall I…? · I’ll…", "<b>Can</b> I help you?<br><b>Shall</b> I call you back?", "<b>I’ll</b> check it for you."),
 ("Хочу (ввічливо)", "polite wish", "would like", "<b>I’d like</b> to order some boxes.", "<b>Would</b> you <b>like</b> anything else?"),
 ("Порада", "advice", "should / shouldn’t", "You <b>should</b> order early.", "You <b>shouldn’t</b> work so much."),
 ("Треба, обов’язок", "obligation", "must · have to", "I <b>must</b> finish this today.<br>We <b>have to</b> pay by Friday.", "Do you <b>have to</b> work on Saturday?"),
 ("Не треба (можна не робити)", "no obligation", "don’t have to", "You <b>don’t have to</b> pay for delivery.", "— it’s free!"),
 ("Не можна, заборона", "prohibition", "mustn’t · can’t", "You <b>mustn’t</b> smoke here.<br>You <b>can’t</b> park here.", ""),
 ("Майбутнє, обіцянка", "future, promise", "will / won’t", "We <b>will</b> deliver it on Monday.<br>I <b>won’t</b> be late.", "<b>Will</b> it be in stock?")]
TABLE = ('<div class="a4" id="a4"><div class="a4h"><b>Modal verbs · what they do</b><span>Maryna · BP A2 · from our lesson 21.12</span></div>'
         '<div class="tbl"><table><tr><th>Що хочу сказати</th><th>Function</th><th>Modal verb</th><th>Example</th><th>– / ?</th></tr>' +
         "".join("<tr><td><b>%s</b></td><td>%s</td><td class='mv'>%s</td><td>%s</td><td>%s</td></tr>" % r for r in ROWS) + '</table></div>'
         '<div class="aristo"><b>🎩 Modals are aristocrats</b> (як ми казали на уроці): ① після них <b>немає to</b>: <i>We can deliver</i> (не <s>can to deliver</s>) · '
         '② вони <b>не потребують do / does</b>: <i>They <b>can’t</b> deliver today</i> (не <s>don’t can</s>), <i><b>Can</b> you deliver?</i> · '
         '③ <b>без -s</b>: <i>She can</i> (не <s>cans</s>) · ④ лише дві форми: <i>can – could</i>. Майбутнє: <i>I can’t today = I can’t tomorrow</i>.<br>'
         '<b>Також без to:</b> <i>let</i> (дозволяти), <i>make</i> (змушувати), <i>help</i>: <i>Let me check. · Can you help me carry it?</i><br>'
         '<b>have to</b> — не аристократ: <i>Do you have to…? · I don’t have to…</i></div>'
         '<div class="ctl"><button class="btn l" onclick="window.print()">🖨 Print the table (A4)</button></div></div>')
s1 = (FBC + '<div class="bsec">Grammar <span class="sub">The table of modal verbs</span></div><p class="ins"><b class="x">1</b>Read the table. Say every example out loud. '
      + ua("Це табличка, яку я обіцяла на уроці 21.12. Можна роздрукувати на A4 і тримати біля комп’ютера.") + '</p>' + TABLE)

# 2 Match sentence → function (two parts of 6)
P1 = [("I can speak a little Italian.", "ability"), ("Could you send me the invoice?", "request"), ("Can I open the window?", "permission"),
      ("You should try this café.", "advice"), ("We have to pay by Friday.", "obligation"), ("He might be on a call.", "possibility")]
P2 = [("Shall I call you back?", "offer"), ("I’d like to order ten boxes.", "polite wish"), ("You mustn’t park here.", "prohibition"),
      ("You don’t have to pay for delivery.", "no obligation"), ("We’ll deliver it on Monday.", "future, promise"), ("I couldn’t swim when I was five.", "ability in the past")]
MIX = [[2, 5, 0, 4, 1, 3], [4, 1, 3, 0, 5, 2]]
s2 = ('<div class="bsec">Grammar <span class="sub">What does it do?</span></div><p class="ins"><b class="x">2</b>Match the sentences (1–6) with the functions (A–F). Write the letter. '
      + ua("Дві короткі частини по шість. Підглядай у табличку — так і треба.") + '</p>')
for part, (P, pre, mix) in enumerate(((P1, "a", MIX[0]), (P2, "b", MIX[1]))):
    for qi in range(6): K["%s_%d" % (pre, qi + 1)] = [LET[mix.index(qi)]]
    left = "".join('<div class="mq">%d %s <b>%s</b>%s</div>' % (i + 1, inp("%s_%d" % (pre, i + 1), 46, "A–F"), w, fb("%s_%d" % (pre, i + 1))) for i, (w, _) in enumerate(P))
    right = "".join('<div class="ma"><b>%s</b> %s</div>' % (LET[n], P[qi][1]) for n, qi in enumerate(mix))
    s2 += ('<div class="ph">Part %d of 2</div><div class="match2"><div>%s</div><div>%s</div></div>' % (part + 1, left, right)) + ctl(pre)
H["a"] = H["b"] = "Знайди модальне дієслово в реченні й подивись, у якому рядку таблиці воно стоїть."

# 3 Phone order — choose the modal
OPT3 = ["can", "can’t", "could", "would like", "will", "should", "have to", "don’t have to"]
Q3 = [("Customer: Hello, I ___ to order some takeaway boxes.", "would like"), ("Salesperson: Of course. How ___ I help you?", "can"),
      ("Customer: I ___ see the prices in the online catalogue.", "can’t"), ("Customer: ___ you tell me the price of the white boxes?", "could"),
      ("Salesperson: I’m sorry, we ___ deliver white boxes. They’re out of stock.", "can’t"), ("Salesperson: But you ___ try the natural ones. They’re very popular.", "should"),
      ("Customer: OK. ___ I pay extra for delivery?", "Do I have to"), ("Salesperson: No, you ___ pay. Delivery is free.", "don’t have to"),
      ("Salesperson: We ___ deliver them on Monday the 26th.", "will")]
OPT3 = ["can", "can’t", "could", "would like", "will", "should", "Do I have to", "don’t have to"]
for i, (_, a) in enumerate(Q3): K["c_%d" % (i + 1)] = [a, a.replace("’", "'")]
s3 = ('<div class="bsec">Speaking <span class="sub">A phone order</span></div><p class="ins"><b class="x">3</b>A café owner calls a packaging company. Choose the right words. '
      + ua("Як на нашому уроці: замовлення телефоном. Одне слово може бути двічі.") + '</p>' +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", sel("c_%d" % (i + 1), OPT3, 150)), fb("c_%d" % (i + 1))) for i, (q, _) in enumerate(Q3)) + ctl("c"))
H["c"] = "Ввічливе прохання → could. Не можемо → can’t. Безкоштовно, платити не треба → don’t have to."

# 4 Aristocrats: correct the sentence (why UA + EN)
M4 = [("She cans deliver on Monday.", ["She can deliver on Monday."], "Модальні без -s: she can.", "No -s after he / she / it: she can."),
      ("We can to deliver the order tomorrow.", ["We can deliver the order tomorrow."], "Після модального немає to.", "No to after a modal verb."),
      ("They don’t can deliver today.", ["They can't deliver today.", "They can’t deliver today.", "They cannot deliver today."], "Аристократам не потрібне don’t: can’t / cannot.", "Modals make the negative themselves: can’t."),
      ("Do you can help me?", ["Can you help me?"], "Питання: модальне на початок, без do.", "Questions: Can you…? No do."),
      ("You must to pay by Friday.", ["You must pay by Friday."], "Must — модальне, тому без to.", "must + verb, no to."),
      ("Let me to check the price.", ["Let me check the price."], "Після let немає to (як після make і help).", "let + verb, no to."),
      ("I would like order ten boxes.", ["I would like to order ten boxes.", "I'd like to order ten boxes.", "I’d like to order ten boxes."], "Would like + to + дієслово (це виняток!).", "would like + to + verb."),
      ("She have to work on Saturday.", ["She has to work on Saturday."], "Have to — не модальне, тому з she → has to.", "have to is not a modal: she has to.")]
for i, (_, a, _, _) in enumerate(M4): K["m_%d" % (i + 1)] = a
R4 = ("<p><b>Аристократи</b> (can, could, may, might, must, should, will, would, shall) поводяться «гордо»: без to, без do, без -s.</p>"
      "<p>Але <b>would like</b> — після нього <b>to</b>: <i>I’d like <b>to</b> order</i>. А <b>have to</b> — звичайне дієслово: <i>she <b>has</b> to, <b>do</b> you have to…?</i></p>"
      "<p class='en'>EN: modal + verb (no to, no do, no -s). Exceptions: would like + to; have to works like a normal verb.</p>")
s4 = ('<div class="bsec">Grammar <span class="sub">Aristocrats: no to, no do, no -s</span></div><p class="ins"><b class="x">4</b>Correct the sentences. '
      + ua("Під кожним реченням — чому це помилка. Напиши правильно.") + '</p>' + rule(R4) +
      "".join('<div class="row">%d <s class="bad">%s</s><div class="why">🇺🇦 %s<br>🇬🇧 %s</div>%s%s</div>' % (i + 1, q, wu, we, inp("m_%d" % (i + 1), 380), fb("m_%d" % (i + 1))) for i, (q, _, wu, we) in enumerate(M4)) + ctl("m"))
H["m"] = "Прибери зайве: to, do / don’t, -s. Два останні — винятки (would like to, has to)."

# 5 Listening
AUD = ('<div class="aud"><audio controls preload="none" src="../audio/modals-call.mp3" onerror="this.nextElementSibling.style.display=\'block\';this.style.display=\'none\'"></audio>'
       '<div class="pend" style="display:none">🎧 Аудіо зовсім скоро з’явиться тут. Поки зроби інші завдання.</div></div>')
Q5 = [("Rachel wants to order cups for her bakery.", "T"), ("The company can deliver the cups on Friday.", "F"), ("Rachel can’t pay by card.", "F"),
      ("Rachel doesn’t have to pay for delivery.", "T"), ("Rachel has to sign for the order.", "T"), ("Rachel will call back tomorrow.", "F")]
for i, (_, a) in enumerate(Q5): K["g_%d" % (i + 1)] = [a]
Q5b = [("I’d ___ to order some paper cups.", ["like"]), ("___ you tell me the price, please?", ["Could"]), ("I’m afraid we ___ deliver on Friday.", ["can't", "can’t", "cannot"]),
       ("You ___ pay for delivery, it’s free.", ["don't have to", "don’t have to"]), ("Someone ___ sign for the boxes.", ["has to", "must"]), ("Shall I ___ you the invoice by email?", ["send"])]
for i, (_, a) in enumerate(Q5b): K["h_%d" % (i + 1)] = a
s5 = ('<div class="bsec">Listening <span class="sub">Ordering on the phone</span></div><p class="ins"><b class="x">5</b>🎧 Rachel has a small bakery. She calls Tyler from a packaging company. Listen. '
      + ua("Слухай двічі. Перший раз — що вона замовляє і коли привезуть?") + '</p>' + AUD +
      '<p class="ins"><b class="q">A</b>True (T) or false (F)?</p>' +
      "".join('<div class="row">%d %s &nbsp; %s%s</div>' % (i + 1, q, radios("g_%d" % (i + 1), [("T", "T"), ("F", "F")]), fb("g_%d" % (i + 1))) for i, (q, _) in enumerate(Q5)) + ctl("g", "chkRad") +
      '<p class="ins"><b class="q">B</b>Listen again. Write the words you hear. ' + ua("Слів-підказок немає: пиши те, що почула.") + '</p>' +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", inp("h_%d" % (i + 1), 140)), fb("h_%d" % (i + 1))) for i, (q, _) in enumerate(Q5b)) + ctl("h") +
      '<p class="ins"><b class="q">C</b>Your opinion. Was Tyler a good salesperson? Find <b>two</b> things he did well (what words did he use?). What could he do better? Write 3 sentences. '
      + ua("Наприклад: He was polite because he said “Could you…?” He could…") + '</p>' + ta("h_c", "I think Tyler was … because he said … He could …", 90))
H["g"] = "Слухай ще раз частину про доставку й оплату."
H["h"] = "Це модальні з таблиці: could, can’t, don’t have to, has to."

# 6 Own phone dialogue with a word box
BOX = ["I’d like to…", "Could you…?", "Can I…?", "I’m afraid we can’t…", "You should…", "You don’t have to…", "We’ll…", "Shall I…?"]
AI = ('<div class="card" style="background:#eef4ff;border-left:4px solid #3b7dd8">🤖 Спершу напиши <b>свою</b> версію — помилки це нормально. Якщо потім перевіриш у ChatGPT, '
      '<b>залиш обидві</b>: <i>Моя версія: … / Виправлена (ChatGPT): …</i> Так я побачу, що потренувати на уроці. 💙</div>')
s6 = ('<div class="bsec">Writing <span class="sub">Your phone order</span></div><p class="ins"><b class="x">6</b>Write a phone dialogue (8–10 lines). You are Maryna at BrightCode and you order things for the office party: '
      'cups, plates and a big cake. Use at least <b>6</b> phrases from the box. '
      + ua("Ти пишеш і за себе, і за продавця. Спитай ціну, колір, доставку й загальну суму, як на уроці. Продавець один раз каже «на жаль, не можемо».") + '</p>'
      '<div class="chips">' + "".join("<span>%s</span>" % b for b in BOX) + '</div>' + ta("s6", "Salesperson: Good morning, Party Plus. How can I help you?\nMaryna: Hello! I’d like to …", 170) + AI +
      '<div class="bsec">Speaking <span class="sub">Voice message</span></div><p class="ins"><b class="x">7</b>Record a voice message in Telegram (about 1 minute): read your dialogue as a role-play — change your voice for the salesperson 😄. '
      'Then add 2 sentences of your own: <i>At work I have to… / I don’t have to…</i> ' + ua("Не поспішай. Головне — без to після can, could, must, should.") + '</p>'
      '<div class="card">📌 Checklist: ☐ Could you…? ☐ I’m afraid we can’t… ☐ I’d like <b>to</b>… ☐ I have to / I don’t have to</div>' + ta("v7", "I sent it ✅", 50) +
      '<div style="margin-top:20px">%s</div>' % (SELF % "I know what modal verbs do and I can use them in a phone order. How well can you do this now?") + FBC)

XJS = ("window.HINTS=%s;" % json.dumps(H, ensure_ascii=False)) + r"""document.head.insertAdjacentHTML("beforeend",`<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}
.card{border:1px solid #d6dbe4;border-radius:10px;padding:10px 14px;background:#fff;margin:10px 0}.row .fb{display:inline!important;margin:0 4px}
.ph{font-weight:600;color:#1f6b42;margin:14px 0 4px}.match2{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:760px){.match2{grid-template-columns:1fr}}.mq,.ma{padding:7px 10px;margin:6px 0;border-radius:8px;background:#fff;border:1px solid #d6dbe4}.ma{background:#f3faf6}.mq input{text-align:center;text-transform:uppercase;font-weight:700}
details.rl{margin:8px 0 12px;border:1.5px dashed #2e8b57;border-radius:10px;background:#f7fcf9}details.rl summary{cursor:pointer;padding:8px 14px;color:#1f6b42;font-weight:600}.rb{padding:2px 16px 10px;font-size:15.5px}.rb .en{color:#555;font-size:14.5px}
.why{font-size:14px;color:#5a5f6a;background:#fff8ec;border-left:3px solid #f0b44c;padding:4px 10px;margin:4px 0 6px;border-radius:4px}s.bad{color:#b03a2e}
.aud{margin:10px 0}.aud audio{width:100%;max-width:560px}.pend{background:#fff8ec;border:1px solid #f0c36d;border-radius:8px;padding:10px 14px}
.row .opt{display:inline-flex;align-items:center;gap:4px;margin:0 14px 0 6px}.row .opt input{margin:0}
.fbl{display:block;margin:0 0 14px;padding:10px 14px;border-radius:10px;background:#fff7e6;border:1.5px solid #f0c36d;color:#7a4b00;text-decoration:none}.fbl:hover{background:#ffefcc}
.a4{background:#fff;border:1px solid #cfe6d8;border-radius:12px;padding:14px 16px;margin:8px 0}.a4h{display:flex;justify-content:space-between;flex-wrap:wrap;gap:6px;border-bottom:2px solid #2e8b57;padding-bottom:6px;margin-bottom:8px}.a4h b{font-size:20px;color:#1f6b42;font-weight:600}.a4h span{color:#6d6e70;font-size:14px}
.tbl{overflow-x:auto}.tbl table{border-collapse:collapse;width:100%;font-size:15px}.tbl th,.tbl td{border:1px solid #d5e9dd;padding:6px 8px;text-align:left;vertical-align:top}.tbl th{background:#e3f3ea;color:#1f6b42;font-weight:600}.tbl td.mv{color:#1f6b42;font-weight:500;white-space:nowrap}.tbl tr:nth-child(even) td{background:#fbfdfc}
.aristo{background:#f3faf6;border-left:4px solid #2e8b57;padding:10px 14px;margin-top:10px;border-radius:6px;font-size:15px}
@media print{body *{visibility:hidden}#a4,#a4 *{visibility:visible}#a4{position:absolute;left:0;top:0;width:100%;border:0}#a4 .ctl{display:none}@page{size:A4 landscape;margin:10mm}}</style>`);"""
secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6)]
SK = {"a": "grammar:modal verbs", "b": "grammar:modal verbs", "c": "grammar:modal verbs", "m": "grammar:modal verbs", "g": "listening", "h": "listening"}
h = page("🎩", "Modal verbs: what they do", "TABLE + PRACTICE · promised 21.12", "Know the functions of modal verbs (ability, request, advice, obligation…) and use them in a phone order.",
         "BP A2 2.2 · Modal verbs table", CODE, secs, K, None, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2, extra_js=XJS, skills=SK)
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True); open(OUT, "w").write(h); print("ok", len(h))
