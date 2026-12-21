"""Business Partner A2 · 2.2 Placing orders on the phone — HOMEWORK (Maryna, after the 21 Dec lesson).
Through-line: December at BrightCode. Maryna orders food boxes for the New Year office party from Eco Boxes (Laura), then tells Kateryna (HR) in Slack.
Scaffolding (Bloom ↑): remember (word order) → understand (question ↔ answer) → apply (a new call, first letters) → apply (can / can't from an info card)
→ analyse (order on the system, true / false) → create (Slack + voice message). Hints guide, never give the answer. No model answers for her own texts.
Usage: python3 build_a2_hw_2-2.py OUT.html [STUDENT_CODE]
"""
import sys, os, json
from bp_page import page, fb, sel, inp, ta, ctl, radios, SELF
from vocab_a2 import lesson
import vcard
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
FB = os.environ.get("FB_URL", "../../../feedback/2026-12-21.html")   # feedback of the lesson this homework follows
ACC, ACC2, DARK, GR2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
_, GROUPS = lesson("2.2")
VOC, VJS = vcard.build(GROUPS, ACC, ACC2, DARK, show_uk=True)
def ua(t): return '<span class="ua">🇺🇦 %s</span>' % t
K = {}; H = {}
AI = ('<div class="card" style="background:#eef4ff;border:1.5px solid #3b7dd8">🤖 <b>А давай зробимо так:</b> спершу напиши <b>свою</b> версію — як вийде, помилки — це нормально. '
      'Якщо потім захочеш перевірити в ChatGPT — супер, тільки <b>залиш обидві</b> одна під одною:<br><i>Моя версія: …<br>Виправлена (ChatGPT): …</i><br>'
      'Тоді я побачу, що саме варто потренувати, і на уроці пояснимо це разом. 💙</div>')

# 1 Word order (remember)
W1 = [("help / I / How / you / can / ?", "How can I help you?"), ("like / some / I’d / boxes / to / order / .", "I’d like to order some boxes."),
      ("boxes / How / you / do / need / many / ?", "How many boxes do you need?"), ("delivery / How / cost / does / much / ?", "How much does delivery cost?"),
      ("deliver / you / Friday / by / Can / ?", "Can you deliver by Friday?"), ("that / How / is / much / total / in / ?", "How much is that in total?")]
for i, (_, a) in enumerate(W1): K["a_%d" % (i + 1)] = [a, a.rstrip("?.")]
H["a"] = "Питання починається з <b>How</b> або <b>Can</b>. Подивись у словник уроку (кнопка 📖) — там ці фрази є."
FBC = ('<a class="fbl" href="%s">📝 <b>Feedback on our lesson 21.12</b> — your mistakes, focus and progress →</a>' % FB)
s1 = (FBC + '<div class="bsec">Vocabulary <span class="sub">Phrases for a phone order</span></div><p class="ins"><b class="x">1</b>Put the words in the correct order. Write the phrases. '
      + ua("Склади фразу з уроку. Пиши повністю, з великої літери.") + '</p>' +
      "".join('<div class="row">%d <span class="mix">%s</span><br>%s%s</div>' % (i + 1, q, inp("a_%d" % (i + 1), 360), fb("a_%d" % (i + 1))) for i, (q, _) in enumerate(W1)) + ctl("a"))

# 2 Question ↔ answer (understand) — two columns, write the letter (no dropdown)
Q2 = [("Eco Boxes. Laura speaking. How can I help you?", "Hello, this is Maryna from BrightCode. I’d like to order some boxes."),
      ("Do you have the product reference numbers?", "Yes, SUB01 and SUB02."), ("How much are the small boxes?", "£20 per hundred."),
      ("How many boxes do you need?", "100 small boxes and 200 big boxes."), ("How much does delivery cost?", "It’s free for orders over £50."),
      ("Can you deliver by Wednesday?", "I’m very sorry, we can’t. Delivery is three working days.")]
ORDER2 = [3, 5, 0, 4, 1, 2]                       # answers shown A–F in this (mixed) order
LET = "ABCDEF"
for qi in range(len(Q2)): K["b_%d" % (qi + 1)] = [LET[ORDER2.index(qi)]]
H["b"] = "Питання <b>How much</b> → відповідь з ціною (£). <b>How many</b> → відповідь з числом коробок. <b>Can you…?</b> → we can / we can’t. Впиши тільки літеру."
LEFT = "".join('<div class="mq">%d %s <b>%s</b>%s</div>' % (i + 1, inp("b_%d" % (i + 1), 46, "A–F"), q, fb("b_%d" % (i + 1))) for i, (q, _) in enumerate(Q2))
RIGHT = "".join('<div class="ma"><b>%s</b> %s</div>' % (LET[n], Q2[qi][1]) for n, qi in enumerate(ORDER2))
s2 = ('<div class="bsec">Vocabulary</div><p class="ins"><b class="x">2</b>Match the questions (1–6) with the answers (A–F). Write the letter. '
      + ua("Знайди відповідь до кожного питання і впиши її літеру: 1 → …") + '</p>'
      '<div class="match2"><div><div class="mh">Questions</div>' + LEFT + '</div><div><div class="mh">Answers</div>' + RIGHT + '</div></div>' + ctl("b"))

# 3 Listening — 2.01 again, new task: details you check on the phone (spelling, numbers, the problem)
A201 = "1YmJxbYX_oUF6QHLwZjYbGEZYVbJwY2BO"
AUD = ('<div class="aud"><b>🔊 2.01</b> An order by phone (from our lesson)<br><audio controls preload="metadata" src="../audio/2-01.mp3" style="width:100%%;max-width:520px;margin-top:6px" '
       'onerror="this.outerHTML=this.dataset.f" data-f="%s"></audio></div>') % ('<iframe src="https://drive.google.com/file/d/%s/preview" allow="autoplay" style="width:100%%;max-width:520px;height:96px;border:0;border-radius:8px"></iframe>' % A201).replace('"', "&quot;")
L3 = [("The customer’s surname: ", ["Mazur"], 120), ("The name of the café: ", ["Polka", "Polka Café", "Polka Cafe"], 120),
      ("His customer reference number (CRN): ", ["19-00-01-36-78", "1900013678", "19 00 01 36 78", "19-00-01-36-78."], 170), ("The total cost: £", ["115", "115.00"], 70)]
for i, (_, a, _) in enumerate(L3): K["l_%d" % (i + 1)] = a
H["l"] = "Laura просить <b>spell</b> — слухай літери. Номер — це 5 пар цифр. Сума — у кінці дзвінка."
LR = [("Why does Laura ask him to spell his name?", [("a", "Because she can’t hear him."), ("b", "Because she wants to write it correctly."), ("c", "Because he is new.")], "b"),
      ("What is the problem with the order?", [("a", "The boxes are expensive."), ("b", "They don’t have any white boxes in stock."), ("c", "They can’t deliver to cafés.")], "b"),
      ("What does Igor order in the end?", [("a", "only the natural boxes"), ("b", "only the white boxes"), ("c", "all three boxes")], "a")]
for i, (_, _, a) in enumerate(LR): K["lr_%d" % (i + 1)] = [a]
H["lr"] = "Послухай другу половину дзвінка: що Laura каже після <i>I’m very sorry, we can’t</i>?"
s3l = ('<div class="bsec">Listening <span class="sub">Check the details</span></div><p class="ins"><b class="x">3</b>Listen to the call from our lesson again. '
       'On the phone we check details: names, numbers, problems. Write the details (A) and choose the correct answer (B). '
       + ua("Послухай дзвінок з уроку ще раз. A — впиши ім’я, назву, номер і суму. B — обери відповідь.") + '</p>' + AUD +
       '<p class="ins"><b>A</b></p>' + "".join('<div class="row">%d %s%s%s</div>' % (i + 1, t, inp("l_%d" % (i + 1), w), fb("l_%d" % (i + 1))) for i, (t, _, w) in enumerate(L3)) + ctl("l") +
       '<p class="ins" style="margin-top:14px"><b>B</b></p>' + "".join('<div class="row"><b>%d %s</b><br>%s%s</div>' % (i + 1, q, radios("lr_%d" % (i + 1), o), fb("lr_%d" % (i + 1))) for i, (q, o, _) in enumerate(LR)) + ctl("lr", "chkRad"))

# 3 A new call (apply) — first letters
CALL = [("Laura", "Eco Boxes. Laura s", "peaking", ". How can I help you?", ["peaking", "speaking"]),
        ("Maryna", "Hi, this is Maryna from BrightCode. I’d like to o", "rder", " some salad and sushi boxes for our New Year party.", ["rder", "order"]),
        ("Laura", "Of course. Do you h", "ave", " the product reference numbers?", ["ave", "have"]),
        ("Maryna", "Yes, SUB01 and SUB02. How m", "uch", " are the boxes?", ["uch", "much"]),
        ("Laura", "SUB01 is £20 per hundred and SUB02 is £30 per hundred. How m", "any", " boxes do you need?", ["any", "many"]),
        ("Maryna", "100 small boxes and 200 big boxes, white, please. Can you d", "eliver", " by Wednesday?", ["eliver", "deliver"]),
        ("Laura", "I’m very s", "orry", ", we can’t. We only have yellow boxes in stock, and delivery is three working days. We can deliver on Thursday.", ["orry", "sorry"]),
        ("Maryna", "OK, yellow is fine. How much does d", "elivery", " cost?", ["elivery", "delivery"]),
        ("Laura", "Orders over £50 are free of c", "harge", ".", ["harge", "charge"]),
        ("Maryna", "Great. And how much is that in t", "otal", "?", ["otal", "total"]),
        ("Laura", "£80. Certainly, I’ll p", "ut", " your order on the system.", ["ut", "put"])]
rows = ""
for i, (who, a, _, b, k) in enumerate(CALL):
    K["c_%d" % (i + 1)] = k
    rows += '<div class="ln"><b class="%s">%s:</b> %s%s%s%s</div>' % ("la" if who == "Laura" else "ma", who, a, inp("c_%d" % (i + 1), 90), b, fb("c_%d" % (i + 1)))
H["c"] = "Перша літера вже є — допиши слово. Це фрази з вправи 3 уроку."
s3 = ('<div class="bsec">Reading <span class="sub">Maryna calls Eco Boxes</span></div><p class="ins"><b class="x">4</b>🎄 BrightCode needs salad boxes for the New Year party. '
      'Maryna calls Eco Boxes. Complete the call — the first letter is there. ' + ua("Допиши слова в дзвінку. Потім прочитай дзвінок уголос двічі — один раз за Марину, один раз за Лору.") + '</p>'
      '<div class="call">' + rows + '</div>' + ctl("c"))

# 4 can / can't (apply) — info card
CARD = ('<div class="card info"><b>📋 Eco Boxes — this week</b><ul><li>✅ white boxes · ❌ black boxes (not in stock)</li><li>✅ delivery in Kyiv · ❌ delivery to other countries</li>'
        '<li>✅ delivery on Thursday · ❌ delivery tomorrow</li><li>✅ payment by card · ❌ payment in cash</li></ul></div>')
Q4 = [("We ___ send white boxes.", ["can"]), ("We ___ send black boxes. We don’t have any in stock.", ["can’t", "can't", "cannot"]),
      ("___ you deliver to Poland? — No, we ___ .", ["Can"], ["can’t", "can't"]), ("Can you deliver on Thursday? — Yes, we ___ .", ["can"]),
      ("Customers ___ pay by card, but they ___ pay in cash.", ["can"], ["can’t", "can't", "cannot"])]
rows = ""; n = 0
for i, it in enumerate(Q4):
    q = it[0]; t = q
    for a in it[1:]:
        n += 1; k = "d_%d" % n; K[k] = a; t = t.replace("___", inp(k, 70) + fb(k), 1)
    rows += '<div class="row">%d %s</div>' % (i + 1, t)
H["d"] = "Подивись на картку: ✅ = can, ❌ = can’t. У питанні <b>Can</b> стоїть на початку."
s4 = ('<div class="bsec">Communicative grammar <span class="sub">can / can’t</span></div><p class="ins"><b class="x">5</b>Look at the Eco Boxes information. Complete with <i>can</i> or <i>can’t</i>. '
      + ua("✅ — можна, ❌ — не можна. can + дієслово без to і без -s.") + '</p>' + CARD + rows + ctl("d"))

# 5 The order on the system (analyse) — true / false
SYS = ('<div class="sys"><div class="sh">ECO BOXES · Order on the system</div><table>'
       '<tr><td>Customer</td><td>Maryna, BrightCode (Kyiv)</td></tr><tr><td>Product</td><td>SUB01 small salad and sushi box · SUB02 big salad and sushi box</td></tr>'
       '<tr><td>Quantity</td><td>SUB01 × 100 · SUB02 × 200</td></tr><tr><td>Colour</td><td>yellow <span class="nt">(white not in stock)</span></td></tr>'
       '<tr><td>Price</td><td>SUB01 £20 per 100 · SUB02 £30 per 100</td></tr><tr><td>Delivery</td><td>Thursday 24 December · free of charge (order over £50)</td></tr>'
       '<tr><td>Total</td><td><b>£80</b></td></tr></table></div>')
Q5 = [("Maryna orders 300 boxes.", "T"), ("The boxes are white.", "F"), ("100 big boxes cost £30.", "T"),
      ("Maryna pays for delivery.", "F"), ("The boxes arrive on 24 December.", "T")]
for i, (_, a) in enumerate(Q5): K["e_%d" % (i + 1)] = [a]
H["e"] = "Порахуй: 100 + 200. Подивись рядки <b>Colour</b>, <b>Price</b>, <b>Delivery</b>."
s5 = ('<div class="bsec">Reading</div><p class="ins"><b class="x">6</b>Read the order on the Eco Boxes system. True (T) or false (F)? '
      + ua("Прочитай замовлення в системі. Правда (T) чи ні (F)?") + '</p>' + SYS +
      "".join('<div class="row">%d %s &nbsp; %s%s</div>' % (i + 1, q, radios("e_%d" % (i + 1), [("T", "T"), ("F", "F")]), fb("e_%d" % (i + 1))) for i, (q, _) in enumerate(Q5)) + ctl("e", "chkRad"))

# 6 Slack (create)
s6 = ('<div class="bsec">Writing <span class="sub">Slack</span></div><p class="ins"><b class="x">7</b>You are Maryna. Write to Kateryna in <b>#office-party</b>: you called Eco Boxes and ordered the boxes. Write 4–5 sentences. '
      + ua("Напиши Катерині: 1) що ти подзвонила в Eco Boxes; 2) що замовила і скільки; 3) що вони <b>can’t</b> (колір / доставка завтра); 4) коли доставка і скільки разом. Дані — у вправах 4 і 6.") + '</p>'
      '<div class="slack"><b>#office-party</b> · Kateryna: <i>Hi Maryna! Any news about the food boxes for the party? 🎄</i></div>' + ta("f6", "Hi Kateryna! I called Eco Boxes today …", 120) + AI)

# 7 Voice message (create)
s7 = ('<div class="bsec">Speaking <span class="sub">Voice message</span></div><p class="ins"><b class="x">8</b>Record a voice message (about 1 minute) and send it to your teacher in Telegram: '
      'you are calling a shop to order something for the New Year (gifts, food, decorations…). Say what you would like, how many, and ask about the price, the delivery and the total. '
      + ua("Не читай з листка — говори своїми словами. Використай мінімум 4 фрази з уроку: I’d like to order… · How much…? · How many…? · Can you deliver by…? · How much is that in total?") + '</p>'
      '<div class="card">📌 Checklist: ☐ I’d like to order … ☐ How much …? ☐ Can you deliver by …? ☐ How much is that in total? ☐ Thank you. Goodbye!</div>' +
      ta("g7", "I sent it ✅ / notes for my voice message …", 50) +
      '<div style="margin-top:20px">%s</div>' % (SELF % "I can place a simple order on the phone. How well can you do this now?") + FBC)

XJS = VJS + ("window.HINTS=%s;" % json.dumps(H, ensure_ascii=False)) + r"""document.head.insertAdjacentHTML("beforeend",`<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}
.card{border:1px solid #d6dbe4;border-radius:10px;padding:10px 14px;background:#fff;margin:10px 0}.card ul{margin:6px 0 0 18px;padding:0}.row .fb{display:inline!important;margin:0 4px}
.mix{display:inline-block;background:#f1f3f7;border-radius:6px;padding:2px 8px;font-family:ui-monospace,monospace;font-size:15px}
.call{border:1px solid #d6dbe4;border-radius:12px;padding:10px 16px;background:#fff;line-height:2.2}.ln .la{color:#2a5fb0}.ln .ma{color:#1e7a46}
.sys{border:1px solid #c8d3e3;border-radius:10px;overflow:hidden;margin:10px 0;max-width:640px}.sh{background:#2a5fb0;color:#fff;padding:6px 12px;font-weight:600;font-size:14px}
.sys table{border-collapse:collapse;width:100%}.sys td{padding:6px 12px;border-top:1px solid #e3e8f0;font-size:15px}.sys td:first-child{color:#6d6e70;width:110px}.nt{color:#b45309;font-size:13px}
.row .opt{display:inline-flex;align-items:center;gap:4px;margin:0 14px 0 6px}.row .opt input{margin:0}
.match2{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:760px){.match2{grid-template-columns:1fr}}.mh{font-size:12px;text-transform:uppercase;letter-spacing:.5px;color:#6d6e70;margin:4px 0}.mq,.ma{padding:7px 10px;margin:6px 0;border-radius:8px;background:#fff;border:1px solid #d6dbe4}.ma{background:#f4f8fd}.mq input{text-align:center;text-transform:uppercase;font-weight:700}
.fbl{display:block;margin:0 0 14px;padding:10px 14px;border-radius:10px;background:#fff7e6;border:1.5px solid #f0c36d;color:#7a4b00;text-decoration:none}.fbl:hover{background:#ffefcc}
.slack{border-left:4px solid #4a154b;background:#faf7fb;padding:8px 12px;border-radius:6px;margin:8px 0}</style>`);"""
secs = [("1", s1), ("2", s2), ("3", s3l), ("4", s3), ("5", s4), ("6", s5), ("7", s6), ("8", s7)]
SK = {"a": "vocabulary", "b": "vocabulary", "l": "listening", "lr": "listening", "c": "vocabulary", "d": "grammar:can / can’t", "e": "reading"}
h = page("2.2", "Placing orders on the phone", "HOMEWORK", "Place an order on the phone and tell your team about it (Slack + voice message).",
         "BP A2 2.2 Placing orders on the phone · Homework", CODE, secs, K, VOC, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2, extra_js=XJS, skills=SK)
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True); open(OUT, "w").write(h); print("ok hw", len(h))
