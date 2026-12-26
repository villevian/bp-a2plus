"""Maryna · lesson 28.12 = Unit 2 vocabulary review + 2.2 Speaking (Roleplays 1 and 2, book p. 21 / p. 116) + Slack + final call.
Where we stopped: 21.12 the lesson reached the CAN / CAN'T box; 24.12 was a Christmas speaking lesson. Vale (26.12): go on with Unit 2, review the words.
Through-line: BrightCode New Year party (30 December) → food boxes from Eco Boxes. Written practice as Slack (no email).
Timing (60): hello 4 · 1 words 6 · 2 stock 5 · 3 call in order 7 · 4 can/can't 5 · 5 roleplay 1 8 · 6 roleplay 2 8 · 7 Slack 6 · 8 final call 8 · goodbye 3.
Teacher's Book: make_tbook.py lessons/2-2/all/lesson-28.html /mnt/project-files/maryna/maryna_28-12_tb.txt lessons/2-2/all/tb-28.html "Maryna"
Usage: python3 build_a2_lesson28_maryna.py OUT.html [STUDENT_CODE]
"""
import sys, os, json
from bp_page import page, fb, inp, ta, ctl, radios, SELF
from vocab_a2 import lesson
import vcard
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
ACC, ACC2, DARK, GR2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
G = lesson("2.1")[1] + lesson("2.2")[1]
VOC, VJS = vcard.build(G, ACC, ACC2, DARK, show_uk=True)
def ua(t): return '<span class="ua">🇺🇦 %s</span>' % t
K = {}; H = {}

# 1 Unit 2 word race — definition → word
D1 = [("to ask a company to send you something (2 words: p… an o…)", ["place an order", "to place an order", "order", "to order"]),
      ("a company that sells you things for your business", ["supplier", "a supplier"]),
      ("to bring something to a place", ["deliver", "to deliver"]),
      ("a box near your house where you collect your parcel", ["parcel locker", "a parcel locker"]),
      ("the shop has the product now", ["in stock"]),
      ("you don’t pay for it", ["free of charge", "free"]),
      ("how many things you order", ["quantity", "the quantity"]),
      ("all the money together", ["total", "the total", "total cost", "the total cost"])]
for i, (_, a) in enumerate(D1): K["a_%d" % (i + 1)] = a
H["a"] = "Усі слова — у словнику уроку (📖): 2.1 Orders and deliveries і 2.2 An order by phone."
s1 = ('<div class="outc"><b>🎯 Today:</b> you review the Unit 2 words and make two phone orders in English — first you are the customer, then you are Eco Boxes. '
      'At the end you lead a real call for the BrightCode party with no notes.' + ua("Сьогодні: повторюємо слова Unit 2 і робимо два замовлення телефоном — спершу ти клієнтка, потім ти Eco Boxes. В кінці ти сама ведеш дзвінок для вечірки BrightCode без нотаток.") + '</div>'
      '<div class="bsec">Vocabulary <span class="sub">Unit 2 word race</span></div><p class="ins"><b class="x">1</b>Your teacher reads the meaning. Say the word fast, then write it. '
      + ua("Вчителька читає значення — швидко скажи слово, потім запиши.") + '</p>' +
      "".join('<div class="row">%d %s<br>%s%s</div>' % (i + 1, d, inp("a_%d" % (i + 1), 220), fb("a_%d" % (i + 1))) for i, (d, _) in enumerate(D1)) + ctl("a"))

# 2 Stock today
STOCK = ('<div class="sys"><div class="sh">ECO BOXES · Stock today</div><table>'
         '<tr><td>Salad and sushi box, white</td><td>❌ 0 boxes</td></tr><tr><td>Salad and sushi box, yellow</td><td>✅ 3,000 boxes</td></tr>'
         '<tr><td>Pizza box</td><td>🔄 0 last week · 600 today</td></tr><tr><td>Paper cups</td><td>⚠️ only 40 cups left</td></tr>'
         '<tr><td>Sandwich box, blue</td><td>✅ 5,000 boxes</td></tr></table></div>')
Q2 = [("White salad and sushi boxes are ___ .", "out of stock"), ("Yellow salad and sushi boxes are ___ .", "in stock"),
      ("Pizza boxes are ___ .", "back in stock"), ("Paper cups are ___ .", "low in stock"), ("Blue sandwich boxes are ___ .", "in stock")]
OPT2 = ["in stock", "out of stock", "back in stock", "low in stock"]
for i, (_, a) in enumerate(Q2): K["b_%d" % (i + 1)] = [a]
H["b"] = "✅ є · ❌ немає · 🔄 не було, тепер знову є · ⚠️ лишилося мало."
s2 = ('<div class="bsec">Vocabulary <span class="sub">in stock · out of stock</span></div><p class="ins"><b class="x">2</b>Look at the Eco Boxes stock today. Choose the phrase. Then answer your teacher’s questions. '
      + ua("Подивись на склад і обери фразу. Потім відповідай на питання вчительки як працівниця Eco Boxes: Can I order 100 paper cups?") + '</p>' + STOCK +
      "".join('<div class="row">%d %s<br>%s%s</div>' % (i + 1, q.replace("___", "____"), radios("b_%d" % (i + 1), [(o, o) for o in OPT2]), fb("b_%d" % (i + 1))) for i, (q, _) in enumerate(Q2)) + ctl("b", "chkRad"))

# 3 Put the call in order
CALL = ["Eco Boxes. Daniel speaking. How can I help you?",
        "Hello, this is Rachel Moore from Green Leaf Café. I’d like to order some pizza boxes.",
        "Of course. Do you have the product reference number?",
        "Yes, it’s PZB04. How much are they?",
        "They’re £25 per hundred. How many boxes do you need?",
        "Three hundred, please. Can you deliver by Wednesday?",
        "I’m very sorry, we can’t. We can deliver on Thursday.",
        "Thursday is fine. How much does delivery cost?",
        "It’s free of charge for orders over £50. So that’s £75 in total.",
        "Great, thank you. — Certainly, I’ll put your order on the system. Goodbye!"]
SHOW = [4, 0, 8, 2, 6, 1, 9, 3, 7, 5]     # displayed order (indexes into CALL)
LET = "ABCDEFGHIJ"
for n, ci in enumerate(SHOW): K["c_%s" % LET[n].lower()] = [str(ci + 1)]
H["c"] = "Дзвінок починає продавець (Eco Boxes. … speaking). Далі: хто дзвонить і що хоче → номер товару → ціна → кількість → доставка → сума → прощання."
s3 = ('<div class="bsec">Speaking <span class="sub">A phone order</span></div><p class="ins"><b class="x">3</b>Put the phone call in order (1–10). Then read it aloud with your teacher. '
      + ua("Розстав дзвінок по порядку: впиши номер 1–10. Потім прочитаємо вголос по ролях — і помінялися.") + '</p>' +
      "".join('<div class="row"><b>%s</b> %s %s%s</div>' % (LET[n], inp("c_%s" % LET[n].lower(), 46, "1–10"), CALL[ci], fb("c_%s" % LET[n].lower())) for n, ci in enumerate(SHOW)) + ctl("c"))

# 4 can / can't — Eco Boxes this week
CARD = ('<div class="card info"><b>📋 Eco Boxes — this week</b><ul><li>✅ delivery Monday–Friday · ❌ delivery on Saturday or Sunday</li>'
        '<li>✅ your logo on the boxes (200 boxes or more) · ❌ a logo on fewer than 200 boxes</li><li>✅ payment by card or bank transfer · ❌ payment in cash</li>'
        '<li>✅ delivery in the UK and Poland · ❌ delivery to the USA</li></ul></div>')
Q4 = [("Can you deliver on Saturday?", "I’m very sorry, we ___ . We ___ deliver on Monday.", [["can’t", "can't", "cannot"], ["can"]]),
      ("Can you put our logo on 300 boxes?", "Yes, we ___ .", [["can"]]),
      ("Can I pay in cash?", "Sorry, you ___ . You ___ pay by card or bank transfer.", [["can’t", "can't", "cannot"], ["can"]]),
      ("Can you deliver to the USA?", "I’m very sorry, we ___ . We ___ deliver to the UK and Poland.", [["can’t", "can't", "cannot"], ["can"]]),
      ("___ you deliver to Poland?", "Yes, we ___ .", [["Can"], ["can"]])]
rows = ""; n = 0
for i, (q, a, keys) in enumerate(Q4):
    parts = (q + " — " + a).split("___"); t = parts[0]
    for j, k in enumerate(keys):
        n += 1; kk = "d_%d" % n; K[kk] = k; t += inp(kk, 80) + fb(kk) + parts[j + 1]
    rows += '<div class="row">%d %s</div>' % (i + 1, t.replace(" — ", "<br>— "))
H["d"] = "Подивись на картку: ✅ = can, ❌ = can’t. Після «Sorry» — can’t, а потім що можна: We can…"
s4 = ('<div class="bsec">Communicative grammar <span class="sub">can / can’t</span></div><p class="ins"><b class="x">4</b>You work for Eco Boxes. A customer asks. Answer with <i>can</i> or <i>can’t</i>. '
      + ua("Ти — Eco Boxes. ✅ — can, ❌ — can’t. Після «ні» запропонуй, що можна: We can…") + '</p>' + CARD + rows + ctl("d"))

# 5 / 6 Roleplays (book p. 21, Student B info p. 116 — in the Teacher's Book)
SUSHI = ('<div class="eco"><div class="eh">ECO<span>BOXES</span>: Salad and sushi boxes</div><table class="cat"><tr><th>Product</th><th>Reference number</th><th>Size</th><th>Colour</th><th>Quantity</th><th>Price</th><th>Price per 100</th></tr>'
         '<tr><td>Small salad and sushi box</td><td>SUB01</td><td>57 x 115 x 75 mm</td><td>Two colours – ____ , ____</td><td>25 units</td><td>____</td><td>£20</td></tr>'
         '<tr><td>Big salad and sushi box</td><td>SUB02</td><td>70 x 225 x 95 mm</td><td>Two colours – ____ , ____</td><td>20 units</td><td>____</td><td>£30</td></tr></table></div>')
SAND = ('<div class="eco"><div class="eh">ECO<span>BOXES</span>: Sandwich and burger boxes</div><table class="cat"><tr><th>Product</th><th>Reference number</th><th>Size</th><th>Colour</th><th>Quantity</th><th>Price</th><th>Price per 100</th></tr>'
        '<tr><td>Sandwich box</td><td>SAB01</td><td>57 x 115 x 75 mm</td><td>Two colours – blue and white</td><td>20 units</td><td>£4</td><td>£17.50</td></tr>'
        '<tr><td>Burger box</td><td>BBB03</td><td>70 x 225 x 95 mm</td><td>Two colours – blue and white</td><td>20 units</td><td>£6</td><td>£22.50</td></tr></table></div>')
s5 = ('<div class="bsec">Speaking <span class="sub">Roleplay 1</span></div><p class="ins"><b class="x">5</b>Student A: Read the instructions below. Student B (your teacher) has the information. '
      + ua("Рольова гра 1. Ти — клієнтка. Подзвони вчительці (Eco Boxes) і зроби замовлення. Записуй відповіді в нотатки.") + '</p>'
      '<div class="role r1"><b>Roleplay 1:</b> You are the customer. 🎄 You are Maryna from BrightCode, and you order food boxes for the New Year office party on 30 December '
      '<span class="hint">(in the book: the Super Sun sushi restaurant)</span>.<ul><li>Look at the catalogue.</li><li>Phone your partner and order some boxes.</li>'
      '<li>You want to know: the colours, prices and delivery costs.</li><li>You would like: 100 small white boxes and 200 big white boxes; to know the total cost of the order; delivery tomorrow.</li>'
      '<li>Use the phrases from 2.2 Exercise 3: <i>I’d like to order… · How much are…? · How much does delivery cost? · Can you deliver…? · How much is that in total?</i></li></ul></div>' + SUSHI +
      '<p class="ins" style="margin-top:10px">Your notes: colours, prices, delivery, total</p>' + ta("rp1", "Colours: …  Price: …  Delivery: …  Total: …", 70))
s6 = ('<div class="bsec">Speaking <span class="sub">Roleplay 2</span></div><p class="ins"><b class="x">6</b>Now you work for Eco Boxes. Your teacher is the customer. '
      + ua("Рольова гра 2. Тепер ти — Eco Boxes. Відповідай на дзвінок і прийми замовлення. Спитай ім’я і компанію, кількість і кольори. Скажи клієнтці три важливі речі (нижче).") + '</p>'
      '<div class="role r2"><b>Roleplay 2:</b> You work for Eco Boxes.<ul><li>Look at the catalogue.</li><li>Answer the phone and take the customer’s order.</li>'
      '<li>You need to know: the customer’s name and company name; details of the order (quantities and colours).</li>'
      '<li>You need to tell the customer: You only have blue boxes in stock. · Delivery cost: £6 all orders under £40, free of charge over £40. · Delivery time: two working days.</li></ul></div>' + SAND +
      '<p class="ins" style="margin-top:10px">The order (write it like on the system):</p>' + ta("rp2", "Name: …  Company: …  Product: …  Quantity: …  Colour: …  Total: …", 70))

# 7 Slack after the call
s7 = ('<div class="bsec">Writing <span class="sub">Slack</span></div><p class="ins"><b class="x">7</b>You are Maryna from BrightCode again. Megan, the office manager, asks about the boxes in <b>#office-party</b>. '
      'Answer in 3–4 sentences: what you ordered, the colour, the delivery and the total (use your notes from Roleplay 1). '
      + ua("Напиши Меган у Slack: що замовила, якого кольору (білих немає), коли доставка і скільки разом. Дані — твої нотатки з рольової гри 1.") + '</p>'
      '<div class="slack"><b>#office-party</b> · Megan: <i>Hi Maryna! Did you order the food boxes for the party? 🎄</i></div>' + ta("sl", "Hi Megan! Yes, I called Eco Boxes …", 110))

# 8 Final speaking task
s8 = ('<div class="bsec">Speaking <span class="sub">Final call — no notes</span></div><p class="ins"><b class="x">8</b>Your real BrightCode party. You decide what you need. Close your notes and call Eco Boxes. You start and you lead. '
      + ua("Фінальний дзвінок: ти сама вирішуєш, що потрібно для вечірки BrightCode. Без нотаток. Ти починаєш і ведеш розмову. Одна річ піде не так — зреагуй.") + '</p>'
      '<div class="role r1"><b>Your call:</b><ul><li>You need: pizza boxes and paper cups for 40 people (party on 30 December).</li>'
      '<li>Ask: the price, the colours, the delivery cost and date, the total.</li><li>One thing will go wrong (not in stock / a late delivery). React and find a solution.</li>'
      '<li>Check numbers: <i>Can you repeat that, please?</i> · Spell names: <i>Can you spell that, please?</i></li></ul></div>'
      '<div class="card">✅ <b>After this lesson you can:</b> remember the Unit 2 words · say <i>in stock / out of stock</i> · place an order on the phone · take an order on the phone · say what you can and can’t do · tell your team about it in Slack.</div>'
      '<div style="margin-top:20px">%s</div>' % (SELF % "I can place and take a simple order on the phone. How well can you do this now?"))

XJS = VJS + ("window.HINTS=%s;" % json.dumps(H, ensure_ascii=False)) + r"""document.head.insertAdjacentHTML("beforeend",`<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}
.card{border:1px solid #d6dbe4;border-radius:10px;padding:10px 14px;background:#fff;margin:10px 0}.card ul{margin:6px 0 0 18px;padding:0}.row .fb{display:inline!important;margin:0 4px}
.row .opt{display:inline-flex;align-items:center;gap:4px;margin:4px 14px 0 6px}.row .opt input{margin:0}.row input.g[placeholder="1–10"]{text-align:center;font-weight:700}
.outc{border:1.5px solid #bfe5cf;background:#f1faf5;border-radius:10px;padding:10px 14px;margin:0 0 14px}
.role{border-radius:8px;padding:10px 14px;margin:8px 0}.role ul{margin:6px 0 0 18px;padding:0}.r1{background:#e3eefb}.r2{background:#eaf7ee}
.eco{margin:10px 0;overflow-x:auto}.eh{font-weight:700;font-size:17px;margin-bottom:4px}.eh span{color:#e6a817}
.cat{border-collapse:collapse;font-size:14.5px;background:#fbfbe9}.cat th{background:#e9ecc8;font-size:12px;text-transform:uppercase;padding:5px 8px;border:1px solid #888}.cat td{padding:5px 8px;border:1px solid #888}
.sys{border:1px solid #c8d3e3;border-radius:10px;overflow:hidden;margin:10px 0;max-width:560px}.sh{background:#2a5fb0;color:#fff;padding:6px 12px;font-weight:600;font-size:14px}
.sys table{border-collapse:collapse;width:100%}.sys td{padding:6px 12px;border-top:1px solid #e3e8f0;font-size:15px}.sys td:first-child{color:#4d566d;width:220px}
.slack{border-left:4px solid #4a154b;background:#faf7fb;padding:8px 12px;border-radius:6px;margin:8px 0}</style>`);"""
XJS += r"""(function(){function go(){var h=(location.hash||"").slice(1);if(!h)return;var b=document.querySelector('[data-s="'+h+'"]');if(b&&typeof goStep==="function")goStep(b);else if(b)b.click();}
if(document.readyState!=="loading")setTimeout(go,300);else document.addEventListener("DOMContentLoaded",function(){setTimeout(go,300)});window.addEventListener("hashchange",go);})();"""
secs = [("1", s1), ("2", s2), ("3", s3), ("can", s4), ("RP1", s5), ("RP2", s6), ("Slack", s7), ("Final", s8)]
SK = {"a": "vocabulary", "b": "vocabulary", "c": "vocabulary", "d": "grammar:can / can’t"}
h = page("2.2", "Unit 2 review · Phone orders", "LESSON", "Review the Unit 2 words, place and take a simple order on the phone, and tell your team in Slack.",
         "BP A2 2.2 Unit 2 review · Lesson 28.12", CODE, secs, K, VOC, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2,
         footer="Business Partner A2, Unit 2 (pp. 20–21, 116) © Pearson 2020. ", extra_js=XJS, skills=SK)
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True); open(OUT, "w").write(h); print("ok lesson-28", len(h))
