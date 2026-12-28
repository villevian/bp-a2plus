"""Maryna · HOMEWORK after the 28.12 lesson. The lesson was 2.3 Enquiries from the book page (lessons/2-3/all/book.html, GearHub), not the planned 2.2 roleplays.
Fireflies 01MAXTTSC2YWB5YHC1Q8EE6858 (Multi-Language): match exchange / purchase / refund / return; back verbs (give / call / send / get / take back);
fit vs suit (Vale promised an infographic — section 2 is it); GearHub FAQ: free of charge, there is a charge, charge vs change (she read change as charge),
discounts, cancel, 30 days, two ways, ASAP / FYI / FAQ; replies to Mrs Meyer and Mr Weber; phrases In response to your inquiry / Please find attached /
Please contact us / Thank you for your inquiry; there is / there are (no translation of there, translate from the end, negative, question, short answers).
Vale's homework in class: train saying there is / there are aloud (section 5 + voice), and the ready 2.3 homework (linked at the top).
Bloom ↑: remember (match) → understand (fit / suit, back) → apply (charge / change, there is / are) → analyse (listening, ticket, mistakes) → evaluate (D) → create (chat reply, voice).
Listening audio from Google AI Studio (script: /mnt/project-files/maryna/maryna-hw28-ai-studio-script.txt) → bp-maryna/lessons/2-3/audio/hw-28-support.mp3.
Normal <audio controls> player (seek bar + pause); until the file exists the page shows "audio coming soon".
Usage: python3 build_a2_hw28_maryna.py OUT.html [STUDENT_CODE]
"""
import sys, os, json
from bp_page import page, fb, sel, inp, ta, ctl, radios, SELF
from vocab_a2 import lesson
import vcard
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
FB = "../../../feedback/2026-12-28.html"
ACC, ACC2, DARK, GR2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
EXTRA = [("From our lesson 28.12", [
  ("fit", "підходити за розміром; влазити", "the right size or shape; there is space for it", "These shoes don’t fit. They’re too small.", ["it doesn’t fit", "fit in (вписуватися)", "fit the budget"]),
  ("suit", "личити, пасувати; влаштовувати", "it looks good on you or it is right for you", "Green doesn’t suit me. · Does Wednesday suit you?", ["it suits me", "this job doesn’t suit me"]),
  ("a response", "відповідь, реакція", "an answer or a reaction", "In response to your inquiry, …", ["respond to an email"]),
  ("attach", "прикріпити (файл)", "add a file to a message", "Please find attached a map.", ["I’ve attached the file"]),
  ("charge", "брати плату; плата", "ask money for a service; the money you pay", "How much do you charge? · There is a delivery charge.", ["free of charge"]),
  ("a pick-up point", "пункт видачі", "a place where you collect or return parcels", "Take it to a GearHub pick-up point.", ["pick up (забрати)"]),
  ("ASAP / FYI / FAQ", "якомога швидше / до відома / часті питання", "as soon as possible / for your information / frequently asked questions", "Please write to support ASAP.", [])])]
G = lesson("2.3")[1] + EXTRA
VOC, VJS = vcard.build(G, ACC, ACC2, DARK, show_uk=True)
def ua(t): return '<span class="ua">🇺🇦 %s</span>' % t
def rule(html): return '<details class="rl"><summary>📘 Відкрий, подивись правило</summary><div class="rb">%s</div></details>' % html
K = {}; H = {}
FBC = '<a class="fbl" href="%s">📝 <b>Feedback on our lesson 28.12</b> — what you did well, your mistakes and the rules →</a>' % FB
HW23 = ('<div class="card" style="background:#f1faf5;border-color:#bfe5cf">📌 <b>Your homework has two parts.</b> This page, and <a href="hw.html"><b>Homework 2.3</b></a> — the one we opened at the end of the lesson. '
        + ua("Домашка з двох частин: ця сторінка і «Homework 2.3», яку ми відкрили в кінці уроку. Маєш чотири вихідні — роби потроху.") + '</div>'
        '<div class="card">📚 <b>New in <a href="../../../vocab.html">My vocabulary</a>:</b> <i>fit, suit, a response, attach, charge, change, … back, a pick-up point, a way, FAQ · FYI · ASAP</i> — lesson 2.3, group “From our lesson 28.12”. '
        + ua("Я додала слова з уроку в твій словник, як обіцяла: тренуй їх там (картки, Learn, Write).") + '</div>')
LET = "ABCDEF"

# 1 Match — two short parts
P1 = [("exchange", "give back something you bought and get something different"), ("a purchase", "a thing you buy"), ("a refund", "money you get back"),
      ("return", "take or send back something you bought"), ("a discount", "a lower price"), ("cancel", "stop an order before they send it")]
P2 = [("an inquiry", "a question to a company"), ("attach", "add a file to a message"), ("a response", "an answer or a reaction"),
      ("a pick-up point", "a place where you collect or return parcels"), ("a courier", "a person who brings parcels to you"), ("charge", "ask money for a service")]
MIX = [[3, 0, 5, 1, 4, 2], [2, 5, 0, 4, 1, 3]]
s1 = FBC + HW23 + ('<div class="bsec">Vocabulary <span class="sub">Words from our lesson</span></div><p class="ins"><b class="x">1</b>Match the words (1–6) with the meanings (A–F). Write the letter. '
      + ua("Дві короткі частини по шість слів. Знайди значення і впиши літеру.") + '</p>')
for part, (P, pre, mix) in enumerate(((P1, "a", MIX[0]), (P2, "b", MIX[1]))):
    for qi in range(6): K["%s_%d" % (pre, qi + 1)] = [LET[mix.index(qi)]]
    left = "".join('<div class="mq">%d %s <b>%s</b>%s</div>' % (i + 1, inp("%s_%d" % (pre, i + 1), 46, "A–F"), w, fb("%s_%d" % (pre, i + 1))) for i, (w, _) in enumerate(P))
    right = "".join('<div class="ma"><b>%s</b> %s</div>' % (LET[n], P[qi][1]) for n, qi in enumerate(mix))
    s1 += ('<div class="ph">Part %d of 2</div><div class="match2"><div>%s</div><div>%s</div></div>' % (part + 1, left, right)) + ctl(pre)
H["a"] = H["b"] = "Усі ці слова — у словнику уроку (кнопка 📖 вгорі)."

# 2 fit / suit — the infographic Vale promised
INFO = ('<div class="fs"><div class="f1"><h4>📏 FIT</h4><b>підходить за розміром · влазить · вписується</b><ul>'
        '<li>size, shape, space: <i>The shoes don’t fit. The monitor doesn’t fit on my desk.</i></li>'
        '<li>rules, money, requirements: <i>It doesn’t fit our budget.</i></li><li>a group: <i>I don’t fit in.</i> — я не вписуюся</li></ul>'
        '<p style="margin:6px 0 0">Об’єктивно: можна виміряти, мало місця для спору.</p></div>'
        '<div class="f2"><h4>🎨 SUIT</h4><b>личить · пасує · влаштовує</b><ul>'
        '<li>colour, style: <i>Green doesn’t suit me.</i></li><li>time, plans: <i>Does Wednesday at 10 suit you?</i></li>'
        '<li>a job, a way of working: <i>This job doesn’t suit me.</i></li></ul>'
        '<p style="margin:6px 0 0">Суб’єктивно: «мені здається», можна посунути.</p></div></div>'
        '<div class="fsx">👗 <b>This dress fits, but it doesn’t suit her.</b> — Підходить за розміром, але не личить.</div>')
Q2 = [("These shoes are too small. They don’t ___ .", "fit"), ("I think green doesn’t ___ me.", "suit"), ("The new monitor doesn’t ___ on my desk.", "fit"),
      ("— Is Wednesday at 10 OK? — Yes, it ___ me.", "suits"), ("I don’t want to be a delivery person. This job doesn’t ___ me.", "suit"),
      ("This dress ___ , but it doesn’t suit her.", "fits"), ("Sorry, new features don’t ___ our budget this year.", "fit"), ("I’m new in the team, and I don’t ___ in yet.", "fit")]
for i, (_, a) in enumerate(Q2): K["c_%d" % (i + 1)] = [a]
H["c"] = "Розмір, місце, бюджет → fit. Колір, стиль, час, «мені підходить / влаштовує» → suit. It / this dress → -s."
s2 = ('<div class="bsec">Vocabulary <span class="sub">fit or suit?</span></div><p class="ins"><b class="x">2</b>Look at the picture card. Then choose <i>fit, fits, suit</i> or <i>suits</i>. '
      + ua("Спершу подивись картку. Розмір — fit, «личить / влаштовує» — suit.") + '</p>' + INFO +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", sel("c_%d" % (i + 1), ["fit", "fits", "suit", "suits"], 90)), fb("c_%d" % (i + 1))) for i, (q, _) in enumerate(Q2)) + ctl("c"))

# 3 back + charge / change
OPT3 = ["call you back", "send them back", "get your money back", "give it back", "took it back"]
Q3 = [("I’m in a meeting now. I’ll ___ in ten minutes.", "call you back"), ("The headphones don’t work. You can ___ to us free of charge.", "send them back"),
      ("Return the monitor and you ___ in five days.", "get your money back"), ("This is my pen! Please ___ .", "give it back"),
      ("I gave my son the tablet, but at 9 pm I ___ .", "took it back")]
for i, (_, a) in enumerate(Q3): K["d_%d" % (i + 1)] = [a]
R3 = ("<p><b>back</b> — «назад», як прийменник руху. Додаємо до дієслова і отримуємо нове значення:</p><ul>"
      "<li><b>give back</b> — віддати назад · <b>call back</b> — передзвонити (<i>You didn’t call me back.</i> — Ти мені не передзвонила.)</li>"
      "<li><b>send back</b> — відіслати назад · <b>get back</b> — отримати назад · <b>take back</b> — забрати назад</li></ul>"
      "<p>Займенник стає посередині: <i>call <b>you</b> back, send <b>them</b> back, give <b>it</b> back</i>.</p>"
      "<p class='en'>EN: back = to the place or person it came from. Pronoun in the middle: call you back.</p>")
OPT4 = ["change", "charge", "charges"]
Q4 = [("Can I ___ my order? I need a bigger size.", "change"), ("How much do you ___ for a lesson?", "charge"), ("There is a delivery ___ for orders under €200.", "charge"),
      ("Returns are free of ___ .", "charge"), ("There is some time to ___ or cancel your order.", "change"), ("The ATM ___ $5 when I take out money.", "charges")]
for i, (_, a) in enumerate(Q4): K["e_%d" % (i + 1)] = [a]
R4 = ("<ul><li><b>change</b> /tʃeɪndʒ/ «чейндж» — змінити: <i>change your order</i>.</li>"
      "<li><b>charge</b> /tʃɑːdʒ/ «ча:дж» — брати плату (дієслово) або плата (іменник): <i>How much do you charge?</i> — Скільки ви берете? Не <s>How much do you take?</s> · <i>There is a charge.</i> — Є плата.</li>"
      "<li><b>free of charge</b> — безкоштовно, дослівно «вільно від плати»: <i>Delivery is free of charge.</i></li>"
      "<li>Слова схожі на письмі — читай повільно: <b>n</b>ge = change, <b>r</b>ge = charge.</li></ul>"
      "<p class='en'>EN: change = make different. charge = ask money for something; a charge = the money. free of charge = you don’t pay.</p>")
s3 = ('<div class="bsec">Vocabulary <span class="sub">back · charge or change?</span></div><p class="ins"><b class="x">3</b>Choose the phrase with <i>back</i>. '
      + ua("Обери фразу з back.") + '</p>' + rule(R3) +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", sel("d_%d" % (i + 1), OPT3, 190)), fb("d_%d" % (i + 1))) for i, (q, _) in enumerate(Q3)) + ctl("d") +
      '<p class="ins" style="margin-top:18px"><b class="q">B</b>Now choose <i>change, charge</i> or <i>charges</i>. ' + ua("На уроці ти прочитала change як charge — тут потренуємо різницю.") + '</p>' + rule(R4) +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", sel("e_%d" % (i + 1), OPT4, 110)), fb("e_%d" % (i + 1))) for i, (q, _) in enumerate(Q4)) + ctl("e") +
      '<div class="card">🗣 <b>Say it aloud, three times, slowly then fast:</b> <i>Can I <b>change</b> my order? · How much do you <b>charge</b>? · Returns are free of <b>charge</b>. · There is some time to <b>change</b> or cancel your order.</i> '
      + ua("change — «чейндж», charge — «ча:дж». Читай повільно і дивись на літеру: n чи r.") + '</div>'
      '<div class="card">✉️ <b>Short forms in chats</b> (we talked about FAQ, FYI and ASAP): '
      '<i><b>FAQ</b> — frequently asked questions · <b>FYI</b> — for your information · <b>ASAP</b> — as soon as possible · <b>ETA</b> — estimated time of arrival (коли приїде / буде готово) · '
      '<b>EOD</b> — end of day (до кінця дня) · <b>BTW</b> — by the way (до речі)</i>. '
      + ua("Читаємо по літерах: F-A-Q, F-Y-I. Використай одне скорочення у відповіді Тайлеру (вправа 7).") + '</div>')
H["d"] = "Подивись, хто і що повертає: дзвінок → call back, товар поштою → send back, гроші → get back."
H["e"] = "Змінити → change. Гроші, плата → charge. Банкомат (it) → -s."

# 4 Listening (AI Studio audio) — GearHub support call
AUD = ('<div class="aud"><audio controls preload="metadata" src="../audio/hw-28-support.mp3" onerror="this.nextElementSibling.style.display=\'block\';this.style.display=\'none\'"></audio>'
       '<div class="pend" style="display:none">🎧 Аудіо зовсім скоро з’явиться тут. Поки зроби інші завдання.</div></div>')
K["f_1"] = ["b"]
Q5 = [("Megan’s laptop doesn’t fit in the bag.", "T"), ("There aren’t any bigger grey bags.", "F"), ("The monitor doesn’t work.", "F"),
      ("There is a charge for returns.", "F"), ("There’s a pick-up point on Main Street.", "T"), ("Megan takes her purchases to the pick-up point.", "F")]
for i, (_, a) in enumerate(Q5): K["g_%d" % (i + 1)] = [a]
F5 = [("Order number: GH ___", ["4517"]), ("Laptop bag: exchange or refund?", ["exchange", "an exchange"]), ("Monitor: exchange or refund?", ["refund", "a refund"]),
      ("How do the things go back? By ___", ["courier", "a courier"]), ("Money back in ___ working days", ["5", "five"])]
for i, (_, a) in enumerate(F5): K["h_%d" % (i + 1)] = a
def frow(i, q):
    k = "h_%d" % (i + 1)
    return '<div class="row">%s %s%s</div>' % (q.replace("___", inp(k, 110)) if "___" in q else q, "" if "___" in q else inp(k, 120), fb(k))
SCRIPT = [("Jake", "GearHub Support, Jake speaking. How can I help you?"),
 ("Megan", "Hi Jake. This is Megan Clark from Sunrise Design. I have an inquiry about my order."),
 ("Jake", "Sure. Can I have your order number, please?"),
 ("Megan", "Yes, it’s GH 4517."),
 ("Jake", "Thank you. OK, I can see two purchases here: a laptop bag and a monitor. What’s the problem?"),
 ("Megan", "The laptop bag is too small. My laptop doesn’t fit in it."),
 ("Jake", "Oh, I’m sorry about that. Would you like to exchange it for a bigger bag, or would you like a refund?"),
 ("Megan", "Hmm… Is there a bigger bag in the same colour? I really like the grey one."),
 ("Jake", "Let me check… Yes, there is. There are two bigger grey bags in stock."),
 ("Megan", "Great, then I’d like to exchange it. And the monitor… it works, but the colour doesn’t really suit my office. Everything is white, and the monitor is black."),
 ("Jake", "No problem. You have thirty days to return your online purchases."),
 ("Megan", "Is there a charge for returns?"),
 ("Jake", "No, there isn’t. Returns are free of charge."),
 ("Megan", "Perfect. So how can I send them back?"),
 ("Jake", "There are two ways. You can take them to a GearHub pick-up point. There’s one on Main Street. Or a courier can collect them from your office tomorrow."),
 ("Megan", "The courier, please. I’m very busy this week."),
 ("Jake", "OK. And for the monitor, would you like an exchange or a refund?"),
 ("Megan", "A refund, please. I want to look at some other monitors first."),
 ("Jake", "Sure. You get your money back in five working days."),
 ("Megan", "Thank you. Can you send me the details?"),
 ("Jake", "Of course. I’ll write to you in the chat now, and the courier booking is attached. Please contact us if you have any questions."),
 ("Megan", "Thanks a lot, Jake. Bye!")]
SCR = "".join('<p><b>%s:</b> %s</p>' % (w, t) for w, t in SCRIPT)
s4 = ('<div class="bsec">Listening <span class="sub">A call to GearHub Support</span></div><p class="ins"><b class="x">4</b>📞 Megan Clark from Sunrise Design calls GearHub Support. Listen. '
      + ua("Перший раз просто слухай: навіщо Меган дзвонить? Потім слухай ще раз для кожного завдання. Аудіо можна ставити на паузу і перемотувати.") + '</p>' + AUD +
      '<p class="ins"><b class="q">A</b>Why does Megan call? ' + ua("Головна ідея") + '</p><div class="row">' +
      radios("f_1", [("a", "a) to order a new monitor"), ("b", "b) to return two things she bought"), ("c", "c) to change her delivery address")]) + fb("f_1") + '</div>' + ctl("f", "chkRad") +
      '<p class="ins"><b class="q">B</b>True (T) or false (F)?</p>' +
      "".join('<div class="row">%d %s &nbsp; %s%s</div>' % (i + 1, q, radios("g_%d" % (i + 1), [("T", "T"), ("F", "F")]), fb("g_%d" % (i + 1))) for i, (q, _) in enumerate(Q5)) + ctl("g", "chkRad") +
      '<p class="ins"><b class="q">C</b>You are Jake. Fill in the support ticket. ' + ua("Заповни тікет так, як Джейк вносить його в систему. Слів-підказок немає.") + '</p>'
      '<div class="sys"><div class="sh">GEARHUB SUPPORT · Ticket</div><div style="padding:8px 12px">' + "".join(frow(i, q) for i, (q, _) in enumerate(F5)) + '</div></div>' + ctl("h") +
      '<p class="ins"><b class="q">D</b>Think and write. ' + ua("Тут немає однієї правильної відповіді — поясни свою думку 2–3 реченнями.") + '</p>'
      '<div class="row">1 The bag doesn’t <b>fit</b>, and the monitor doesn’t <b>suit</b> Megan’s office. Why is it <i>fit</i> for the bag and <i>suit</i> for the monitor?</div>' + ta("f_d1", "It’s fit for the bag because … It’s suit for the monitor because …", 60) +
      '<div class="row">2 Megan wants an exchange for the bag and a refund for the monitor. Why? What would you choose for the monitor, and why?</div>' + ta("f_d2", "She wants an exchange because … For the monitor I would choose … because …", 60) +
      '<div class="row">3 Is Jake a good support agent? Write two things he does well.</div>' + ta("f_d3", "Yes, I think he is. First, he … Second, he …", 60) +
      '<details class="rl scr"><summary>📄 Script — open it after A–D, then read along and shadow (repeat after the speakers)</summary><div class="rb">' + SCR + '</div></details>')
H["f"] = "Слухай початок: Меган каже, що в неї inquiry про замовлення — що з ним не так?"
H["g"] = "Слухай частину про сумку, про плату за повернення і про два способи."
H["h"] = "Номер замовлення — на початку. Гроші — в кінці дзвінка."

# 5 there is / there are — write, then say it aloud (Vale's homework)
NEGS = {"There isn’t": ["There isn’t", "There isn't", "There is not"], "There aren’t": ["There aren’t", "There aren't", "There are not"]}
Q6 = [("___ a charge for orders under €200.", ["There is", "There's", "There’s"]), ("___ two ways to return your order.", ["There are"]),
      ("___ any discounts for large orders?", ["Are there"]), ("— Yes, ___ . Please contact our business team.", ["there are"]),
      ("✗ ___ a store near my home.", NEGS["There isn’t"]), ("✗ ___ any delivery charges within the EU.", NEGS["There aren’t"]),
      ("___ a GearHub pick-up point in Kyiv?", ["Is there"]), ("— No, ___ . But a courier can come to your office.", ["there isn’t", "there isn't", "there is not"])]
for i, (_, a) in enumerate(Q6): K["i_%d" % (i + 1)] = a
R6 = ("<p><b>there is / there are</b> = «є, існує». Слово <i>there</i> не перекладаємо: <i>There is a charge.</i> — Є плата.</p>"
      "<ul><li>Одне → <b>there is</b> (there’s): <i>There is a delivery charge.</i> Багато → <b>there are</b>: <i>There are some discounts.</i></li>"
      "<li>Порядок: <b>there is / are</b> + <b>що</b> + <b>де</b> (у кінці): <i>There are not many cafés <b>in my city</b>.</i></li>"
      "<li>Перекладаємо з кінця: <i>There are not many cafés in my city.</i> → <b>У моєму місті</b> не так багато кафе.</li>"
      "<li>Заперечення: not іде до is / are — <b>there isn’t</b>, <b>there aren’t any</b>: <i>There isn’t a store near me.</i> — Біля мене немає магазину.</li>"
      "<li>Питання — is / are наперед: <b>Is there</b> …? <b>Are there any</b> …?</li>"
      "<li>Коротка відповідь: <i>Yes, there is. / Yeah, sure.</i> · <i>No, there isn’t. / No, not really.</i></li></ul>"
      "<p class='en'>EN: there is + one thing, there are + many. Place at the end. Not: there isn’t / aren’t. Question: Is there …? Are there any …?</p>")
SAY = ["Is there a store near your home?", "Are there any good cafés in your city?", "Is there a delivery charge at Nova Poshta?", "Are there any discounts in your favourite shop?",
       "Is there a pick-up point near your office?", "Are there many people in your team?", "Is there a coffee machine in your office?", "Are there any holidays this week?"]
s5 = ('<div class="bsec">Grammar <span class="sub">there is / there are</span></div><p class="ins"><b class="x">5</b>Write <i>there is, there are, is there, are there, there isn’t</i> or <i>there aren’t</i>. ✗ = negative. '
      + ua("Спершу напиши. Потім — найголовніше: скажи вголос.") + '</p>' + rule(R6) +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", inp("i_%d" % (i + 1), 130)), fb("i_%d" % (i + 1))) for i, (q, _) in enumerate(Q6)) + ctl("i") +
      '<p class="ins" style="margin-top:18px"><b class="q">B</b>🗣 Say it aloud. Answer each question in two sentences: a short answer + one more sentence. Say every answer twice. '
      + ua("Це твоя домашка з уроку: тренуємо говорити there is / there are вголос. Приклад: Is there a store near your home? — Yes, there is. There is a small supermarket next to my house.") + '</p>'
      '<ol class="sayq">' + "".join("<li>%s</li>" % q for q in SAY) + '</ol>' + ta("i_say", "Notes (optional): 1 Yes, there is. There is …", 70))
H["i"] = "Одне → is, багато / any → are. Питання — is / are на початку. ✗ → isn’t / aren’t."

# 6 Work with your mistakes — real lines from 28.12 (why in UA + EN)
MIST = [
 ("There are some discount for teams.", ["There are some discounts for teams."], "Після there are / some — іменник у множині: discounts.", "there are / some + plural: discounts."),
 ("Are there any discount for large orders?", ["Are there any discounts for large orders?"], "У питанні з any — множина: discounts.", "Are there any + plural: discounts."),
 ("There is some time to charge or cancel your order.", ["There is some time to change or cancel your order."], "charge = брати плату, а тут треба змінити — change.", "charge = ask money; here you need change = make different."),
 ("Standard delivery cost €9.90.", ["Standard delivery costs €9.90.", "Standard delivery costs 9.90 euros."], "Delivery = it → дієслово з -s: costs.", "delivery = it → costs (he / she / it + -s)."),
 ("For me, better to get a refund.", ["For me, it's better to get a refund.", "For me, it’s better to get a refund.", "For me, it is better to get a refund.", "It's better for me to get a refund.", "It’s better for me to get a refund."], "В англійському реченні потрібні підмет і дієслово: it’s better.", "An English sentence needs a subject and a verb: it’s better."),
 ("I can order anything things.", ["I can order another thing.", "I can order something different.", "I can order a different thing."], "another thing — інша річ (одна); something different — щось інше.", "another + one thing; or: something different."),
 ("Size doesn’t…", ["It doesn't fit.", "It doesn’t fit.", "The size doesn't fit.", "The size doesn’t fit."], "Не підходить за розміром = It doesn’t fit.", "Wrong size = it doesn’t fit."),
 ("My son has vacation.", ["My son is on holiday.", "My son's on holiday.", "My son’s on holiday.", "My son has holidays.", "My son is on holidays."], "Шкільні канікули — holiday(s): He is on holiday.", "School break = holiday(s): He’s on holiday."),
 ("See you on Mitvoch! 😊", ["See you on Wednesday!", "See you on Wednesday."], "Німецьке Mittwoch англійською — Wednesday, з on.", "Mittwoch in English is Wednesday: see you on Wednesday.")]
for i, (_, a, _, _) in enumerate(MIST): K["m_%d" % (i + 1)] = a
s6 = ('<div class="bsec">Your English <span class="sub">Work with mistakes</span></div><p class="ins"><b class="x">6</b>These sentences are from our lesson. Correct them. '
      + ua("Під кожним реченням — чому це помилка. Напиши правильний варіант.") + '</p>' +
      "".join('<div class="row">%d <s class="bad">%s</s><div class="why">🇺🇦 %s<br>🇬🇧 %s</div>%s%s</div>' % (i + 1, q, wu, we, inp("m_%d" % (i + 1), 420), fb("m_%d" % (i + 1))) for i, (q, _, wu, we) in enumerate(MIST)) + ctl("m"))
H["m"] = "Прочитай пояснення під реченням. Зміни тільки одне–два слова."

# 7 Your reply in the support chat — word box
BOX = ["Thank you for your inquiry.", "In response to your inquiry, …", "ASAP / FYI", "There are two ways …", "There is / isn’t a charge.", "free of charge", "You have 30 days to …",
       "exchange", "a refund", "send it back", "a pick-up point", "a courier", "Please find attached …", "Please contact us if you have any questions."]
s7 = ('<div class="bsec">Writing <span class="sub">Support chat</span></div><p class="ins"><b class="x">7</b>You work in GearHub Support. Answer Tyler in the support chat (4–6 sentences). '
      + ua("План: подякуй за запит → так, можна обміняти або повернути гроші (30 днів) → чи є плата → два способи повернути → фраза в кінці. Візьми фрази з рамки.") + '</p>'
      '<div class="slack"><b>GearHub Support chat</b> · Tyler Brooks: <i>Hi! I bought a keyboard last week. It works, but the keys are too small for me. Can I exchange it? Is there a charge? Thanks!</i></div>'
      '<div class="wbox"><b>Word box</b>' + "".join('<span>%s</span>' % w for w in BOX) + '</div>' + ta("w7", "Hi Tyler! Thank you for your inquiry. …", 140))

# 8 Voice message
AI = ('<div class="card" style="background:#eef4ff;border-left-color:#3b7dd8">🤖 Спершу напиши <b>свою</b> версію — помилки це нормально. Якщо потім перевіриш у ChatGPT, '
      '<b>залиш обидві</b>: <i>Моя версія: … / Виправлена (ChatGPT): …</i> Так я побачу, що потренувати на уроці. 💙</div>')
s8 = (AI + '<div class="bsec">Speaking <span class="sub">Voice message</span></div><p class="ins"><b class="x">8</b>Record a voice message in Telegram (about 1 minute). Answer four questions from Exercise 5B aloud — '
      'with <i>there is / there are</i>. Then tell me: what doesn’t <b>fit</b> you or doesn’t <b>suit</b> you (clothes, a colour, a time)? '
      + ua("Не читай з листка — говори своїми словами. Почни з there is / there are, «де» — у кінці речення.") + '</p>'
      '<div class="card">📌 Checklist: ☐ there is ☐ there are ☐ there isn’t / aren’t ☐ Is there / Are there …? ☐ fit ☐ suit</div>' +
      ta("v8", "I sent it ✅ / notes for my voice message …", 50) +
      '<div style="margin-top:20px">%s</div>' % (SELF % "I can understand an FAQ page and write a short reply to a customer’s inquiry. How well can you do this now?") + FBC)
XJS = VJS + ("window.HINTS=%s;" % json.dumps(H, ensure_ascii=False)) + r"""document.head.insertAdjacentHTML("beforeend",`<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}
.card{border:1px solid #d6dbe4;border-radius:10px;padding:10px 14px;background:#fff;margin:10px 0}.card ul{margin:6px 0 0 18px;padding:0}.row .fb{display:inline!important;margin:0 4px}
.ph{font-weight:600;color:#2a5fb0;margin:14px 0 4px}.match2{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:760px){.match2{grid-template-columns:1fr}}.mq,.ma{padding:7px 10px;margin:6px 0;border-radius:8px;background:#fff;border:1px solid #d6dbe4}.ma{background:#f3f7fd}.mq input{text-align:center;text-transform:uppercase;font-weight:700}
details.rl{margin:8px 0 12px;border:1.5px dashed #3b7dd8;border-radius:10px;background:#f6f9fe}details.rl summary{cursor:pointer;padding:8px 14px;color:#2a5fb0;font-weight:600}.rb{padding:2px 16px 10px;font-size:15.5px}.rb .en{color:#555;font-size:14.5px}.scr .rb p{margin:4px 0}
.why{font-size:14px;color:#5a5f6a;background:#fff8ec;border-left:3px solid #f0b44c;padding:4px 10px;margin:4px 0 6px;border-radius:4px}s.bad{color:#b03a2e}
.aud{margin:10px 0}.aud audio{width:100%;max-width:560px}.pend{background:#fff8ec;border:1px solid #f0c36d;border-radius:8px;padding:10px 14px}
.row .opt{display:inline-flex;align-items:center;gap:4px;margin:4px 14px 0 6px}.row .opt input{margin:0}
.who{display:inline-block;min-width:56px}.who.y{color:#2a5fb0}.who.t{color:#6d4bb0}
.sys{border:1px solid #c8d3e3;border-radius:10px;overflow:hidden;margin:10px 0;max-width:560px;background:#fff}.sh{background:#2a5fb0;color:#fff;padding:6px 12px;font-weight:600;font-size:14px}
.sys table{border-collapse:collapse;width:100%}.sys td{padding:6px 12px;border-top:1px solid #e3e8f0;font-size:15px}.sys td:first-child{color:#4d566d;width:220px}
.wbox{border:1.5px solid #c8d3e3;border-radius:10px;padding:8px 12px;margin:8px 0;background:#f8fafd}.wbox b{display:block;margin-bottom:4px;color:#2a5fb0}.wbox span{display:inline-block;background:#e3eefb;border-radius:12px;padding:2px 10px;margin:3px;font-size:14.5px}
.fbl{display:block;margin:0 0 14px;padding:10px 14px;border-radius:10px;background:#fff7e6;border:1.5px solid #f0c36d;color:#7a4b00;text-decoration:none}.fbl:hover{background:#ffefcc}
.fs{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:10px 0}@media(max-width:700px){.fs{grid-template-columns:1fr}}.fs>div{border-radius:12px;padding:12px 14px}.fs .f1{background:#e3eefb;border:1.5px solid #3b7dd8}.fs .f2{background:#fdeef6;border:1.5px solid #c2569b}.fs h4{margin:0 0 6px;font-size:20px}.fs ul{margin:4px 0 0 18px;padding:0}.fsx{text-align:center;background:#fff8ec;border:1px solid #f0c36d;border-radius:10px;padding:8px;margin:6px 0 12px}
.sayq li{margin:6px 0}.slack{border-left:4px solid #4a154b;background:#faf7fb;padding:8px 12px;border-radius:6px;margin:8px 0}</style>`);"""
secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6), ("7", s7), ("8", s8)]
SK = {"a": "vocabulary", "b": "vocabulary", "c": "vocabulary", "d": "vocabulary", "e": "vocabulary", "f": "listening", "g": "listening", "h": "listening", "i": "grammar:there is / there are", "m": "grammar:Review 28.12"}
h = page("2.3", "Enquiries · after our lesson", "HOMEWORK", "Understand an FAQ page, use fit / suit and there is / there are, and write a short reply to a customer’s inquiry.",
         "BP A2 2.3 Enquiries · Homework 28.12", CODE, secs, K, VOC, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2, extra_js=XJS, skills=SK)
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True); open(OUT, "w").write(h); print("ok hw-28", len(h))
if os.environ.get("SCRIPT"):
    print("\n".join("%s: %s" % (w, t) for w, t in SCRIPT))
