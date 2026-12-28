"""Maryna · HOMEWORK after the 28.12 lesson (2.2 Unit 2 review · Phone orders).
Lesson 28.12: Unit 2 words, in stock / out of stock, a phone order in order, can / can't, Roleplay 1 (customer), Roleplay 2 (Eco Boxes), Slack, final call without notes.
New contexts (not Eco Boxes again): Office Pro stock, City Courier can / can't, PrintHub call, Party Pack Supplies listening, Snack Box (her own call).
Bloom ↑: remember (match) → understand (stock) → apply (can / can't, call phrases) → analyse (listening, order form, mistakes) → evaluate (was it a good solution?) → create (own call, Slack, voice).
Listening audio from Google AI Studio (script: /mnt/project-files/maryna/maryna-hw28-ai-studio-script.txt) → bp-maryna/lessons/2-2/audio/hw-28-call.mp3.
Normal <audio controls> player (seek bar + pause); until the file exists the page shows "audio coming soon".
MIST = her mistakes from the 28.12 recording (UA + EN why). Edit MIST and rebuild when the transcript is read.
Usage: python3 build_a2_hw28_maryna.py OUT.html [STUDENT_CODE]
"""
import sys, os, json
from bp_page import page, fb, sel, inp, ta, ctl, radios, SELF
from vocab_a2 import lesson
import vcard
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
FB = "../../../feedback/2026-12-28.html"
ACC, ACC2, DARK, GR2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
G = lesson("2.1")[1] + lesson("2.2")[1]
VOC, VJS = vcard.build(G, ACC, ACC2, DARK, show_uk=True)
def ua(t): return '<span class="ua">🇺🇦 %s</span>' % t
def rule(html): return '<details class="rl"><summary>📘 Відкрий, подивись правило</summary><div class="rb">%s</div></details>' % html
K = {}; H = {}
FBC = '<a class="fbl" href="%s">📝 <b>Feedback on our lesson 28.12</b> — what you did well, your mistakes and the rules →</a>' % FB
LET = "ABCDEF"

# 1 Match — two short parts, six each
P1 = [("place an order", "ask a company to send you something"), ("a supplier", "a company that sells things to your business"), ("deliver", "bring something to a place"),
      ("a parcel locker", "a box in the street where you collect your parcel"), ("the quantity", "how many things you order"), ("the total", "all the money together")]
P2 = [("in stock", "the shop has it now"), ("out of stock", "the shop doesn’t have it now"), ("back in stock", "it wasn’t there, but now it is there again"),
      ("low in stock", "there are only a few left"), ("free of charge", "you don’t pay for it"), ("a reference number", "the code of a product in a catalogue")]
MIX = [[2, 5, 0, 4, 1, 3], [4, 0, 3, 1, 5, 2]]
s1 = FBC + ('<div class="bsec">Vocabulary <span class="sub">Unit 2 words</span></div><p class="ins"><b class="x">1</b>Match the words (1–6) with the meanings (A–F). Write the letter. '
      + ua("Дві короткі частини по шість слів. Знайди значення і впиши літеру.") + '</p>')
for part, (P, pre, mix) in enumerate(((P1, "a", MIX[0]), (P2, "b", MIX[1]))):
    for qi in range(6): K["%s_%d" % (pre, qi + 1)] = [LET[mix.index(qi)]]
    left = "".join('<div class="mq">%d %s <b>%s</b>%s</div>' % (i + 1, inp("%s_%d" % (pre, i + 1), 46, "A–F"), w, fb("%s_%d" % (pre, i + 1))) for i, (w, _) in enumerate(P))
    right = "".join('<div class="ma"><b>%s</b> %s</div>' % (LET[n], P[qi][1]) for n, qi in enumerate(mix))
    s1 += ('<div class="ph">Part %d of 2</div><div class="match2"><div>%s</div><div>%s</div></div>' % (part + 1, left, right)) + ctl(pre)
H["a"] = H["b"] = "Усі ці слова — у словнику уроку (кнопка 📖 вгорі): 2.1 і 2.2."

# 2 Stock — Office Pro
STOCK = ('<div class="sys"><div class="sh">OFFICE PRO · Stock today</div><table>'
         '<tr><td>Coffee capsules</td><td>⚠️ only 2 boxes left</td></tr><tr><td>Printer paper</td><td>✅ 300 packs</td></tr>'
         '<tr><td>Notebooks with a logo</td><td>❌ 0</td></tr><tr><td>Whiteboard markers</td><td>🔄 0 yesterday · 500 today</td></tr>'
         '<tr><td>Paper cups</td><td>✅ 2,000 cups</td></tr><tr><td>Desk calendars 2027</td><td>❌ 0 · new ones in January</td></tr></table></div>')
Q2 = [("Coffee capsules are ___ .", "low in stock"), ("Printer paper is ___ .", "in stock"), ("Notebooks with a logo are ___ .", "out of stock"),
      ("Whiteboard markers are ___ .", "back in stock"), ("Paper cups are ___ .", "in stock"), ("Desk calendars are ___ .", "out of stock")]
OPT2 = ["in stock", "out of stock", "back in stock", "low in stock"]
for i, (_, a) in enumerate(Q2): K["c_%d" % (i + 1)] = [a]
H["c"] = "✅ є · ❌ немає · 🔄 не було, тепер знову є · ⚠️ лишилося мало."
s2 = ('<div class="bsec">Vocabulary <span class="sub">in stock · out of stock</span></div><p class="ins"><b class="x">2</b>BrightCode buys things for the office from Office Pro. Look at the stock. Choose the phrase. '
      + ua("Подивись на склад Office Pro і обери фразу.") + '</p>' + STOCK +
      "".join('<div class="row">%d %s<br>%s%s</div>' % (i + 1, q.replace("___", "____"), radios("c_%d" % (i + 1), [(o, o) for o in OPT2]), fb("c_%d" % (i + 1))) for i, (q, _) in enumerate(Q2)) + ctl("c", "chkRad") +
      '<p class="ins">Now answer like the Office Pro manager. Two sentences: say <i>sorry</i> and offer something else. ' + ua("Клієнт хоче 10 коробок капсул і 50 блокнотів з логотипом. Що відповіси? I’m very sorry, … We can …") + '</p>'
      + ta("c_x", "I’m very sorry, we only have … We can …", 60))

# 3 can / can't — City Courier
CARD = ('<div class="card info"><b>📋 City Courier — delivery rules</b><ul><li>✅ delivery Monday–Saturday · ❌ delivery on Sunday</li>'
        '<li>✅ parcels up to 30 kg · ❌ parcels over 30 kg</li><li>✅ delivery to a parcel locker · ❌ delivery to another country</li>'
        '<li>✅ same-day delivery before 12:00 · ❌ same-day delivery after 12:00</li></ul></div>')
CANT = ["can’t", "can't", "cannot", "can not"]
Q3 = [("Can you deliver on Sunday?", "I’m very sorry, we ___ . We ___ deliver on Saturday.", [CANT, ["can"]]),
      ("Can you deliver to a parcel locker?", "Yes, we ___ .", [["can"]]),
      ("Can you take a parcel of 40 kg?", "Sorry, we ___ . We ___ take parcels up to 30 kg.", [CANT, ["can"]]),
      ("It’s 2 pm. Can you deliver today?", "I’m sorry, we ___ deliver today. We ___ deliver tomorrow morning.", [CANT, ["can"]]),
      ("___ you deliver to Poland?", "No, we ___ . We only deliver in Ukraine.", [["Can"], CANT]),
      ("Can I ___ (track) my parcel online?", "Yes, you ___ . Here is the tracking number.", [["track"], ["can"]])]
rows = ""; n = 0
for i, (q, a, keys) in enumerate(Q3):
    parts = (q + " — " + a).split("___"); t = parts[0]
    for j, k in enumerate(keys):
        n += 1; kk = "d_%d" % n; K[kk] = k; t += inp(kk, 80) + fb(kk) + parts[j + 1]
    rows += '<div class="row">%d %s</div>' % (i + 1, t.replace(" — ", "<br>— "))
H["d"] = "✅ = can, ❌ = can’t (або cannot). Після can — дієслово без to і без -s."
R3 = ("<ul><li><b>can / can’t (cannot) + дієслово</b> без <i>to</i> і без <i>-s</i>: <i>We <b>can deliver</b>.</i> Не <s>We can to deliver</s>, не <s>She can delivers</s>.</li>"
      "<li>Питання: <b>Can</b> you + дієслово? — <i>Can you deliver on Saturday?</i></li>"
      "<li>Коротка відповідь: <i>Yes, we <b>can</b>. / No, we <b>can’t</b>.</i></li>"
      "<li>Ввічливе «ні» в бізнесі: <b>I’m very sorry, we can’t.</b> + що можна: <b>We can …</b> — <i>We can deliver on Monday.</i></li>"
      "<li><i>can’t</i> = <i>cannot</i> (пишемо разом). <i>cannot</i> звучить повніше і чіткіше по телефону.</li></ul>"
      "<p class='en'>EN: can / can’t + verb (no to, no -s). Can you …? Yes, we can. / No, we can’t. Polite no: I’m very sorry, we can’t. We can …</p>")
s3 = ('<div class="bsec">Communicative grammar <span class="sub">can / can’t</span></div><p class="ins"><b class="x">3</b>You work for City Courier. A customer asks. Answer with <i>can</i> or <i>can’t</i>. '
      + ua("✅ — can, ❌ — can’t. Після «ні» запропонуй, що можна.") + '</p>' + rule(R3) + CARD + rows + ctl("d"))

# 4 The customer's phrases — PrintHub call
PH = ["I’d like to order", "How much are they", "How much does delivery cost", "Can you deliver", "How much is that in total", "Can you repeat that, please", "Can you spell that, please"]
C4 = [("Tyler", "PrintHub, Tyler speaking. How can I help you?"),
      ("You", "Hello, this is Olivia Brooks from BrightCode. ___ some notebooks with our logo."),
      ("Tyler", "Sure. The reference number is NB20. They’re $3.40 each."),
      ("You", "Sorry, $3.40? ___ ?"),
      ("Tyler", "Yes, three dollars forty, each. How many do you need?"),
      ("You", "Two hundred, please. And pens with the logo — ___ ?"),
      ("Tyler", "The pens are $1 each."),
      ("You", "OK, two hundred pens too. ___ by Friday?"),
      ("Tyler", "Yes, we can. What’s your company name?"),
      ("You", "BrightCode."),
      ("Tyler", "Bright… ___ ?" ),
      ("You", "B-R-I-G-H-T-C-O-D-E. ___ ?"),
      ("Tyler", "It’s free of charge for orders over $500."),
      ("You", "Great. ___ ?"),
      ("Tyler", "It’s $880 in total. I’ll put your order on the system.")]
# Tyler asks "Can you spell that, please?" — so that gap is his line
A4 = ["I’d like to order", "Can you repeat that, please", "How much are they", "Can you deliver", "Can you spell that, please", "How much does delivery cost", "How much is that in total"]
rows = ""; n = 0
for who, line in C4:
    if "___" in line:
        n += 1; kk = "e_%d" % n; K[kk] = [A4[n - 1]]
        line = line.replace("___", sel(kk, PH, 250)) + fb(kk)
    rows += '<div class="row"><b class="who %s">%s:</b> %s</div>' % ("y" if who == "You" else "t", who, line)
H["e"] = "Ціна → How much are they? Не почула число → Can you repeat that? Назва компанії → Can you spell that? Доставка → How much does delivery cost? Уся сума → in total."
s4 = ('<div class="bsec">Speaking <span class="sub">The customer’s phrases</span></div><p class="ins"><b class="x">4</b>Olivia from BrightCode orders notebooks and pens for the new team. Choose the phrase for each gap. Then read the call aloud — both roles. '
      + ua("Обери фразу. Потім прочитай дзвінок уголос за обидві ролі. Перевір ціну: 200 × $3.40 + 200 × $1 = ?") + '</p>' + rows + ctl("e"))

# 5 Listening (AI Studio audio) — Party Pack Supplies
AUD = ('<div class="aud"><audio controls preload="metadata" src="../audio/hw-28-call.mp3" onerror="this.nextElementSibling.style.display=\'block\';this.style.display=\'none\'"></audio>'
       '<div class="pend" style="display:none">🎧 Аудіо зовсім скоро з’явиться тут. Поки зроби інші завдання.</div></div>')
K["f_1"] = ["b"]
Q5 = [("Ashley works for Party Pack Supplies.", "F"), ("The blue plates are out of stock.", "T"), ("There are twenty plates in a pack.", "T"),
      ("Kevin can deliver the rest of the cups next week.", "F"), ("The party is on Tuesday.", "F"), ("In the end, Ashley doesn’t pay for delivery.", "T")]
for i, (_, a) in enumerate(Q5): K["g_%d" % (i + 1)] = [a]
F5 = [("Customer name: Ashley ___", ["Turner"]), ("Plates — colour:", ["white"]), ("Plates — quantity: ___ packs", ["3", "three"]),
      ("Cups — white: ___ cups", ["60", "sixty"]), ("Delivery day:", ["Wednesday", "Wednesday morning", "on Wednesday"]), ("Total: $", ["54", "fifty-four", "54.00"])]
for i, (_, a) in enumerate(F5): K["h_%d" % (i + 1)] = a
def frow(i, q):
    k = "h_%d" % (i + 1)
    return '<div class="row">%s %s%s</div>' % (q.replace("___", inp(k, 110)) if "___" in q else q, "" if "___" in q else inp(k, 120), fb(k))
SCRIPT = [("Kevin", "Party Pack Supplies, Kevin speaking. How can I help you?"),
 ("Ashley", "Hi Kevin. This is Ashley Turner from Bluebird Apps. I’d like to order some paper plates and cups for our New Year party."),
 ("Kevin", "Great! Do you have the product reference numbers?"),
 ("Ashley", "Yes. The plates are PP12, and the cups are PC07."),
 ("Kevin", "Let me check… OK, the plates first. What colour would you like?"),
 ("Ashley", "Blue, please. Blue is our company colour."),
 ("Kevin", "I’m very sorry, the blue plates are out of stock. But the white plates are back in stock — we got them this morning."),
 ("Ashley", "Hmm… OK, white is fine. How much are they?"),
 ("Kevin", "They’re eight dollars a pack. There are twenty plates in a pack."),
 ("Ashley", "We’re forty people, so… two packs. No, three packs, please. People always want more cake!"),
 ("Kevin", "Ha, that’s true. Three packs of white plates. And how many cups do you need?"),
 ("Ashley", "A hundred cups, please. White."),
 ("Kevin", "Hmm, the white cups are low in stock. We only have sixty."),
 ("Ashley", "Only sixty? Can you deliver the other forty next week?"),
 ("Kevin", "I’m sorry, we can’t. Next week is a holiday. But we have a lot of green cups."),
 ("Ashley", "Fine. Sixty white cups and forty green cups. How much are the cups?"),
 ("Kevin", "They’re five dollars for twenty cups."),
 ("Ashley", "OK. Can you deliver by Tuesday? The party is on Wednesday, the thirtieth."),
 ("Kevin", "I’m sorry, we can’t deliver on Tuesday. We can deliver on Wednesday morning, before ten."),
 ("Ashley", "That’s OK. How much does delivery cost?"),
 ("Kevin", "It’s free of charge for orders over fifty dollars. Your order is three packs of plates, that’s twenty-four dollars, and five packs of cups, that’s twenty-five dollars. So… forty-nine dollars."),
 ("Ashley", "Forty-nine! So I pay for delivery?"),
 ("Kevin", "Delivery is seven dollars. Or you can order one more pack of cups."),
 ("Ashley", "One more pack of green cups, please! So that’s fifty-four dollars in total, right?"),
 ("Kevin", "Yes, fifty-four dollars, and delivery is free. Can I have your name again, please?"),
 ("Ashley", "Ashley Turner. That’s T-U-R-N-E-R."),
 ("Kevin", "Thank you, Ashley. I’ll put your order on the system. Have a great party!"),
 ("Ashley", "Thanks, Kevin. Bye!")]
SCR = "".join('<p><b>%s:</b> %s</p>' % (w, t) for w, t in SCRIPT)
s5 = ('<div class="bsec">Listening <span class="sub">An order for a New Year party</span></div><p class="ins"><b class="x">5</b>🎉 Ashley Turner from Bluebird Apps calls Party Pack Supplies. Listen. '
      + ua("Перший раз просто слухай: про що дзвінок? Потім слухай ще раз для кожного завдання. Аудіо можна ставити на паузу і перемотувати.") + '</p>' + AUD +
      '<p class="ins"><b class="q">A</b>What is the call about? ' + ua("Головна ідея") + '</p><div class="row">' +
      radios("f_1", [("a", "a) a problem with a delivery"), ("b", "b) plates and cups for a New Year party"), ("c", "c) a birthday cake")]) + fb("f_1") + '</div>' + ctl("f", "chkRad") +
      '<p class="ins"><b class="q">B</b>True (T) or false (F)?</p>' +
      "".join('<div class="row">%d %s &nbsp; %s%s</div>' % (i + 1, q, radios("g_%d" % (i + 1), [("T", "T"), ("F", "F")]), fb("g_%d" % (i + 1))) for i, (q, _) in enumerate(Q5)) + ctl("g", "chkRad") +
      '<p class="ins"><b class="q">C</b>You are Kevin. Put the order on the system. ' + ua("Заповни замовлення так, як Кевін вносить його в систему. Слів-підказок немає.") + '</p>'
      '<div class="sys"><div class="sh">PARTY PACK SUPPLIES · New order</div><div style="padding:8px 12px">' + "".join(frow(i, q) for i, (q, _) in enumerate(F5)) + '</div></div>' + ctl("h") +
      '<p class="ins"><b class="q">D</b>Think and write. ' + ua("Тут немає однієї правильної відповіді — поясни свою думку 2–3 реченнями.") + '</p>'
      '<div class="row">1 Kevin had two problems with stock. What were they? How did he help Ashley?</div>' + ta("f_d1", "The blue plates were … Kevin offered … The white cups were …", 70) +
      '<div class="row">2 Why did Ashley order one more pack of cups? Was it a good idea? Why?</div>' + ta("f_d2", "She ordered one more pack because … I think it was a good / bad idea because …", 60) +
      '<div class="row">3 You are Ashley’s manager. Is the order OK for forty people? What can go wrong at the party?</div>' + ta("f_d3", "I think the order is OK / not OK because … ", 60) +
      '<details class="rl scr"><summary>📄 Script — open it after A–D, then read along and shadow (repeat after the speakers)</summary><div class="rb">' + SCR + '</div></details>')
H["f"] = "Слухай початок: Ashley каже, що вона хоче замовити і для чого."
H["g"] = "Слухай частину про кольори і про доставку."
H["h"] = "Прізвище Ashley вона сама спелінгує в кінці. Сума — в кінці дзвінка."

# 6 Work with your mistakes — from the 28.12 lesson (why in UA + EN beside each)
MIST = [
 ("We can to deliver on Monday.", ["We can deliver on Monday."], "Після can дієслово без to.", "After can → verb without to."),
 ("How much cost the delivery?", ["How much does delivery cost?", "How much does the delivery cost?"], "Питання з дієсловом cost: How much does … cost?", "Questions with cost need does: How much does delivery cost?"),
 ("How much is the boxes?", ["How much are the boxes?"], "Boxes — багато → are, не is.", "boxes = plural → are."),
 ("I would like order 100 boxes.", ["I would like to order 100 boxes.", "I'd like to order 100 boxes.", "I’d like to order 100 boxes."], "would like + to + дієслово.", "would like + to + verb."),
 ("Sorry, we haven't white boxes.", ["Sorry, we don't have white boxes.", "Sorry, we don’t have white boxes.", "Sorry, white boxes are out of stock.", "Sorry, we do not have white boxes."], "Заперечення з have: don’t have. Або: out of stock.", "Negative of have: don’t have — or say: out of stock."),
 ("Can you deliver it in Wednesday?", ["Can you deliver it on Wednesday?"], "Дні тижня — з on: on Wednesday.", "Days → on: on Wednesday.")]
MIST_FROM_REC = False
for i, (_, a, _, _) in enumerate(MIST): K["m_%d" % (i + 1)] = a
s6 = ('<div class="bsec">Your English <span class="sub">Work with mistakes</span></div><p class="ins"><b class="x">6</b>'
      + ("These sentences are from our lesson. " if MIST_FROM_REC else "Typical mistakes in a phone order. ") + 'Correct them. '
      + ua("Під кожним реченням — чому це помилка. Напиши правильний варіант.") + '</p>' +
      "".join('<div class="row">%d <s class="bad">%s</s><div class="why">🇺🇦 %s<br>🇬🇧 %s</div>%s%s</div>' % (i + 1, q, wu, we, inp("m_%d" % (i + 1), 420), fb("m_%d" % (i + 1))) for i, (q, _, wu, we) in enumerate(MIST)) + ctl("m"))
H["m"] = "Прочитай пояснення під реченням. Зміни тільки одне–два слова."

# 7 Your own call — word box
BOX = ["Snack Box, … speaking.", "I’d like to order …", "a reference number", "How much is / are …?", "in stock / out of stock", "I’m very sorry, we can’t.",
       "We can …", "Can you deliver by …?", "How much does delivery cost?", "free of charge", "How much is that in total?", "Can you repeat that, please?", "Can you spell that, please?", "put the order on the system"]
s7 = ('<div class="bsec">Writing <span class="sub">Your own phone call</span></div><p class="ins"><b class="x">7</b>BrightCode has a team day on 15 January. You call Snack Box and order fruit, snacks and drinks for 25 people. '
      'Write the whole call: 10–14 lines, both people. One thing goes wrong (something is out of stock or they can’t deliver on time) — find a solution. '
      + ua("Напиши дзвінок повністю, за обох людей. План: привітання → що хочеш замовити → ціна і кількість → одна проблема і рішення → доставка → сума → прощання. Візьми фрази з рамки.") + '</p>'
      '<div class="wbox"><b>Word box</b>' + "".join('<span>%s</span>' % w for w in BOX) + '</div>' +
      ta("w7", "Snack Box: Snack Box, Emma speaking. How can I help you?\nYou: Hello, this is … from BrightCode. I’d like to order …", 220))

# 8 Slack + voice message
AI = ('<div class="card" style="background:#eef4ff;border-left-color:#3b7dd8">🤖 Спершу напиши <b>свою</b> версію — помилки це нормально. Якщо потім перевіриш у ChatGPT, '
      '<b>залиш обидві</b>: <i>Моя версія: … / Виправлена (ChatGPT): …</i> Так я побачу, що потренувати на уроці. 💙</div>')
s8 = ('<div class="bsec">Writing <span class="sub">Slack</span></div><p class="ins"><b class="x">8</b>After your Snack Box call, tell the team in <b>#team-day</b>. Write 3–4 sentences: what you ordered, what went wrong and what you did, the delivery day, the total. '
      + ua("Коротко, як у Slack: що замовила, що пішло не так і яке рішення, коли доставка, скільки разом.") + '</p>'
      '<div class="slack"><b>#team-day</b> · Ryan: <i>Hi! Any news about the food for the team day? 🍎</i></div>' + ta("s8", "Hi Ryan! I called Snack Box …", 110) + AI +
      '<div class="bsec">Speaking <span class="sub">Voice message</span></div><p class="ins"><b class="x">9</b>Record a voice message in Telegram (about 1 minute): read your call from Exercise 7 aloud — both roles. Then say it once more <b>without</b> looking. '
      + ua("Спершу прочитай свій дзвінок, потім скажи його ще раз своїми словами, без листка — як фінальний дзвінок на уроці.") + '</p>'
      '<div class="card">📌 Checklist: ☐ I’d like to order … ☐ How much …? ☐ one can / can’t ☐ in stock / out of stock ☐ How much is that in total?</div>' +
      ta("v9", "I sent it ✅ / notes for my voice message …", 50) +
      '<div style="margin-top:20px">%s</div>' % (SELF % "I can place and take a simple order on the phone. How well can you do this now?") + FBC)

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
.slack{border-left:4px solid #4a154b;background:#faf7fb;padding:8px 12px;border-radius:6px;margin:8px 0}</style>`);"""
secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6), ("7", s7), ("8", s8)]
SK = {"a": "vocabulary", "b": "vocabulary", "c": "vocabulary", "d": "grammar:can / can’t", "e": "vocabulary", "f": "listening", "g": "listening", "h": "listening", "m": "grammar:Review 28.12"}
h = page("2.2", "Phone orders", "HOMEWORK", "Place and take a simple order on the phone, say what you can and can’t do, and tell your team in Slack.",
         "BP A2 2.2 Phone orders · Homework 28.12", CODE, secs, K, VOC, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2, extra_js=XJS, skills=SK)
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True); open(OUT, "w").write(h); print("ok hw-28", len(h))
if os.environ.get("SCRIPT"):
    print("\n".join("%s: %s" % (w, t) for w, t in SCRIPT))
