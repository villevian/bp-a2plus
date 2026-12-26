"""Maryna · homework after the 24.12 Christmas lesson = Unit 2 review + getting ready for the 28.12 lesson (2.2 Roleplays 1 and 2).
Vale (26.12): no homework from the Christmas lesson; homework = Unit 2 review and preparation for the next Unit 2 lesson.
Through-line: BrightCode New Year party → Maryna orders food boxes from Eco Boxes; on Monday she is also Eco Boxes (Roleplay 2).
Bloom ↑: remember (Unit 2 words, match) → understand (in stock / out of stock … from the 21.12 lesson) → apply (How many / How much …)
→ apply (you are Eco Boxes: a call with first letters) → apply (prices and totals on the phone) → create (Slack to your manager).
Hints guide, never give the answer. No model answer for her own text. No new listening (book audio 2.01 to shadow).
Usage: python3 build_a2_prep28_maryna.py OUT.html [STUDENT_CODE]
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
def rule(title, body): return '<details class="rule"><summary>📘 Відкрий, подивись правило: %s</summary>%s</details>' % (title, body)
K = {}; H = {}
FBC = '<a class="fbl" href="../../../feedback/2026-12-24.html">📝 <b>Feedback on our lesson 24.12</b> — you talked a lot! →</a>'
AUD = ('<div class="aud"><b>🔊 2.01</b> An order by phone (the call from our lesson 21.12)<br><audio controls preload="metadata" src="../audio/2-01.mp3" '
       'style="width:100%;max-width:520px;margin-top:6px"></audio></div>')

# 1 Unit 2 words — match (two columns, write the letter)
W1 = [("to place an order", "to ask a company to send you something"), ("a supplier", "a company that sells you things for your business"),
      ("to deliver", "to bring something to a place"), ("a parcel locker", "a box near your house where you collect a parcel"),
      ("a courier", "a person who brings parcels to your door"), ("free of charge", "you don’t pay for it"),
      ("the quantity", "how many things you order"), ("the total", "all the money together")]
ORD1 = [4, 0, 6, 2, 7, 1, 5, 3]
LET = "ABCDEFGH"
for i in range(len(W1)): K["a_%d" % (i + 1)] = [LET[ORD1.index(i)]]
H["a"] = "Почни з тих, які знаєш точно, — і викреслюй. Усі слова є в словнику уроку (кнопка 📖)."
LEFT = "".join('<div class="mq">%d %s <b>%s</b>%s</div>' % (i + 1, inp("a_%d" % (i + 1), 46, "A–H"), w, fb("a_%d" % (i + 1))) for i, (w, _) in enumerate(W1))
RIGHT = "".join('<div class="ma"><b>%s</b> %s</div>' % (LET[n], W1[i][1]) for n, i in enumerate(ORD1))
s1 = (FBC + '<div class="bsec">Vocabulary <span class="sub">Unit 2 words</span></div><p class="ins"><b class="x">1</b>Match the words (1–8) with the meanings (A–H). Write the letter. '
      + ua("Повторюємо слова Unit 2 (2.1 і 2.2). Впиши літеру значення: 1 → …") + '</p>'
      '<div class="match2"><div><div class="mh">Words</div>' + LEFT + '</div><div><div class="mh">Meanings</div>' + RIGHT + '</div></div>' + ctl("a"))

# 2 in stock / out of stock / back in stock / low in stock (from the 21.12 lesson)
STOCK = ('<div class="sys"><div class="sh">ECO BOXES · Stock today</div><table>'
         '<tr><td>Small white box</td><td>✅ 2,000 boxes</td></tr><tr><td>Big white box</td><td>❌ 0 boxes</td></tr>'
         '<tr><td>Pizza box</td><td>🔄 0 last week · 800 today</td></tr><tr><td>Blue burger box</td><td>⚠️ only 30 boxes left</td></tr>'
         '<tr><td>Paper cups</td><td>⚠️ only 15 cups left</td></tr><tr><td>Sushi box</td><td>🔄 0 yesterday · 500 today</td></tr></table></div>')
Q2 = [("Small white boxes are ___ .", "in stock"), ("Big white boxes are ___ . We don’t have any.", "out of stock"),
      ("Good news! Pizza boxes are ___ .", "back in stock"), ("Blue burger boxes are ___ . Order today!", "low in stock"),
      ("Paper cups are ___ .", "low in stock"), ("Sushi boxes are ___ .", "back in stock")]
OPT2 = ["in stock", "out of stock", "back in stock", "low in stock"]
for i, (_, a) in enumerate(Q2): K["b_%d" % (i + 1)] = [a]
H["b"] = "✅ є → <b>in stock</b> · ❌ немає → <b>out of stock</b> · 🔄 не було, а тепер знову є → <b>back in stock</b> · ⚠️ лишилося мало → <b>low in stock</b>."
R2 = rule("in stock · out of stock", '<ul><li><b>stock</b> — запас товару, склад магазину.</li><li><b>in stock</b> — є в наявності: <i>Small boxes are in stock.</i></li>'
          '<li><b>out of stock</b> — немає (<i>out of</i> = «нема»): <i>Big boxes are out of stock.</i> = <i>We don’t have any in stock.</i></li>'
          '<li><b>back in stock</b> — знову є: <i>Maryna, it’s back in stock!</i></li><li><b>low in stock</b> — мало залишилося.</li></ul><p>Так ми говорили на уроці 21.12.</p>')
s2 = ('<div class="bsec">Vocabulary <span class="sub">in stock · out of stock</span></div><p class="ins"><b class="x">2</b>Look at the Eco Boxes stock. Choose the right phrase. '
      + ua("Подивись на склад Eco Boxes і обери фразу. Ці фрази ми розбирали на уроці 21.12.") + '</p>' + R2 + STOCK +
      "".join('<div class="row">%d %s<br>%s%s</div>' % (i + 1, q.replace("___", "____"), radios("b_%d" % (i + 1), [(o, o) for o in OPT2]), fb("b_%d" % (i + 1))) for i, (q, _) in enumerate(Q2)) + ctl("b", "chkRad"))

# 3 How many / How much / a lot of / some / any (2.1)
Q3 = [("___ boxes do you need?", ["How many"], ["How many", "How much"]), ("___ does delivery cost?", ["How much"], ["How many", "How much"]),
      ("___ is that in total?", ["How much"], ["How many", "How much"]), ("We get ___ deliveries in December.", ["a lot of"], ["a lot of", "much"]),
      ("I’d like to order ___ pizza boxes.", ["some"], ["some", "any"]), ("Sorry, we don’t have ___ white boxes in stock.", ["any"], ["some", "any"]),
      ("Do you have ___ paper cups?", ["any"], ["some", "any"])]
for i, it in enumerate(Q3): K["c_%d" % (i + 1)] = it[1]
H["c"] = "Можна порахувати (boxes, deliveries) → <b>How many</b>. Гроші, ціна → <b>How much</b>. У питанні і з <i>don’t</i> → <b>any</b>, у звичайному реченні → <b>some</b>."
R3 = rule("How many · How much · some · any", '<ul><li><b>How many</b> + те, що рахуємо: <i>How many boxes?</i></li><li><b>How much</b> + те, що не рахуємо, і ціна: <i>How much does it cost? How much is that in total?</i></li>'
          '<li><b>a lot of</b> — багато (і для boxes, і для water).</li><li><b>some</b> у ствердженні: <i>I’d like some boxes.</i> · <b>any</b> у питанні й запереченні: <i>Do you have any? We don’t have any.</i></li></ul>')
s3 = ('<div class="bsec">Grammar <span class="sub">How many · How much · some · any</span></div><p class="ins"><b class="x">3</b>Choose the right word. '
      + ua("Повторюємо 2.1: злічувані й незлічувані, some / any.") + '</p>' + R3 +
      "".join('<div class="row">%d %s &nbsp; %s%s</div>' % (i + 1, it[0].replace("___", "____"), radios("c_%d" % (i + 1), [(o, o) for o in it[2]]), fb("c_%d" % (i + 1))) for i, it in enumerate(Q3)) + ctl("c", "chkRad"))

# 4 Get ready for Roleplay 2: you are Eco Boxes (first letters)
CALL = [("You", "Eco Boxes. Maryna s", "peaking", ". How can I help you?", ["peaking", "speaking"]),
        ("Customer", "Hello! I’d like to order some sandwich boxes and burger boxes, please.", None, "", None),
        ("You", "Of course. Can I have your n", "ame", " and company, please?", ["ame", "name"]),
        ("Customer", "Rachel Moore, from Green Leaf Café.", None, "", None),
        ("You", "Can you s", "pell", " that, please?", ["pell", "spell"]),
        ("Customer", "M-O-O-R-E. How much are the boxes?", None, "", None),
        ("You", "Sandwich boxes are £17.50 per hundred. Burger boxes are £22.50 per h", "undred", ".", ["undred", "hundred"]),
        ("Customer", "Great. I need 500 sandwich boxes and 1,000 burger boxes. White, please.", None, "", None),
        ("You", "I’m very s", "orry", ", we only have blue boxes in s", ["orry", "sorry"]),
        ("You2", "", "tock", ". Is blue OK?", ["tock", "stock"]),
        ("Customer", "Blue is fine. How much does delivery cost?", None, "", None),
        ("You", "It’s free of c", "harge", " for orders over £40.", ["harge", "charge"]),
        ("Customer", "Can you deliver in two days?", None, "", None),
        ("You", "Yes, we c", "an", ". Delivery time is two working days.", ["an", "can"]),
        ("Customer", "Perfect. How much is that in total?", None, "", None),
        ("You", "It’s £312.50 in t", "otal", ". Certainly, I’ll put your order on the s", ["otal", "total"]),
        ("You2", "", "ystem", ". Thank you for calling!", ["ystem", "system"])]
rows = ""; n = 0; buf = ""
for who, a, _, b, k in CALL:
    if k is None:
        rows += '<div class="ln"><b class="la">Customer:</b> %s</div>' % a; continue
    n += 1; kk = "d_%d" % n; K[kk] = k
    piece = a + inp(kk, 80) + b + fb(kk)
    if who == "You2": rows = rows[:-6] + piece + "</div>"
    else: rows += '<div class="ln"><b class="ma">You (Eco Boxes):</b> %s</div>' % piece
H["d"] = "Перша літера вже є — допиши слово. Це фрази продавця з вправи 3 уроку 2.2 (Eco Boxes. Laura speaking…)."
s4 = ('<div class="bsec">Get ready for Monday <span class="sub">You are Eco Boxes</span></div><p class="ins"><b class="x">4</b>On Monday you work for Eco Boxes and take a customer’s order (Roleplay 2). '
      'Complete what you say — the first letter is there. Then read the call aloud twice. '
      + ua("Тренуємося до понеділка: ти — продавчиня Eco Boxes. Допиши слова, потім прочитай дзвінок уголос двічі.") + '</p>'
      '<div class="call">' + rows + '</div>' + ctl("d") +
      '<div class="card">🎧 Listen to the call from our lesson once more and repeat Laura’s lines after her (pause the audio after each line). '
      + ua("Послухай дзвінок з уроку 21.12 і повторюй за Лорою — став на паузу після кожної її фрази.") + AUD + '</div>')

# 5 Prices and totals on the phone
Q5 = [("£17.50", ["seventeen pounds fifty", "seventeen fifty"], ["seventeen pounds fifty", "seventy pounds fifty", "seventeen pounds fifteen"]),
      ("£22.50", ["twenty-two pounds fifty"], ["twenty-two pounds fifty", "twenty pounds two fifty", "two hundred twenty-five pounds"]),
      ("£312.50", ["three hundred and twelve pounds fifty"], ["three hundred and twelve pounds fifty", "thirty-one pounds twenty-five", "three hundred and twenty pounds fifty"]),
      ("1,000 boxes", ["a thousand boxes", "one thousand boxes"], ["a thousand boxes", "a hundred boxes", "ten hundred boxes"]),
      ("Monday 28th", ["Monday the twenty-eighth"], ["Monday the twenty-eighth", "Monday twenty-eight", "Monday the eighty-second"])]
for i, it in enumerate(Q5): K["e_%d" % (i + 1)] = it[1]
H["e"] = "Ціну кажемо так: число + <b>pounds</b> + пенси (<i>£17.50 = seventeen pounds fifty</i>). <b>1,000</b> = a thousand. Дата — порядковий числівник з <b>the</b>."
s5 = ('<div class="bsec">Numbers <span class="sub">Prices and totals</span></div><p class="ins"><b class="x">5</b>How do you say it on the phone? Choose. Then say each one aloud. '
      + ua("На уроці 21.12 числа на слух були найважчі. Обери, як це сказати, і промов уголос.") + '</p>' +
      "".join('<div class="row">%d <b>%s</b><br>%s%s</div>' % (i + 1, it[0], radios("e_%d" % (i + 1), [(o, o) for o in it[2]]), fb("e_%d" % (i + 1))) for i, it in enumerate(Q5)) + ctl("e", "chkRad") +
      '<div class="card">🧮 <b>Count it:</b> 100 small boxes (£20 per hundred) + 200 big boxes (£30 per hundred) = ' + inp("f_1", 90, "£ …") + fb("f_1") + ctl("f") + '</div>')
K["f_1"] = ["£80", "80", "£80.00", "80 pounds", "eighty pounds"]
H["f"] = "100 маленьких = 1 × £20. 200 великих = 2 × £30. Додай."

# 6 Slack to your manager (create)
AI = ('<div class="card" style="background:#eef4ff;border:1.5px solid #3b7dd8">🤖 Спершу напиши <b>свою</b> версію — як вийде, помилки — це нормально. '
      'Якщо потім захочеш перевірити в ChatGPT, <b>залиш обидві</b> одна під одною: <i>Моя версія: … / Виправлена (ChatGPT): …</i> Тоді я побачу, що потренувати на уроці. 💙</div>')
s6 = ('<div class="bsec">Writing <span class="sub">Slack</span></div><p class="ins"><b class="x">6</b>You work for Eco Boxes. You took Rachel Moore’s order (Exercise 4). '
      'Write to your manager, Jason, in <b>#orders</b>: who called, what she ordered, the colour, the delivery and the total. 4–5 sentences. '
      + ua("Напиши менеджеру Джейсону: 1) хто подзвонив; 2) що і скільки замовила; 3) якого кольору (білих немає в наявності); 4) коли доставка і скільки разом. Дані — у вправі 4.") + '</p>'
      '<div class="slack"><b>#orders</b> · Jason: <i>Hi Maryna! Any new orders today?</i></div>' + ta("g6", "Hi Jason! Rachel Moore from Green Leaf Café called today …", 120) + AI +
      '<div style="margin-top:20px">%s</div>' % (SELF % "I remember the Unit 2 words and I can take an order on the phone. How well can you do this now?") + FBC)

XJS = VJS + ("window.HINTS=%s;" % json.dumps(H, ensure_ascii=False)) + r"""document.head.insertAdjacentHTML("beforeend",`<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}
.card{border:1px solid #d6dbe4;border-radius:10px;padding:10px 14px;background:#fff;margin:10px 0}.row .fb{display:inline!important;margin:0 4px}
.row .opt{display:inline-flex;align-items:center;gap:4px;margin:4px 14px 0 6px}.row .opt input{margin:0}
.call{border:1px solid #d6dbe4;border-radius:12px;padding:10px 16px;background:#fff;line-height:2.2}.ln .la{color:#2a5fb0}.ln .ma{color:#1e7a46}
.sys{border:1px solid #c8d3e3;border-radius:10px;overflow:hidden;margin:10px 0;max-width:560px}.sh{background:#2a5fb0;color:#fff;padding:6px 12px;font-weight:600;font-size:14px}
.sys table{border-collapse:collapse;width:100%}.sys td{padding:6px 12px;border-top:1px solid #e3e8f0;font-size:15px}.sys td:first-child{color:#4d566d;width:170px}
.match2{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:760px){.match2{grid-template-columns:1fr}}.mh{font-size:12px;text-transform:uppercase;letter-spacing:.5px;color:#6d6e70;margin:4px 0}.mq,.ma{padding:7px 10px;margin:6px 0;border-radius:8px;background:#fff;border:1px solid #d6dbe4}.ma{background:#f4f8fd}.mq input{text-align:center;text-transform:uppercase;font-weight:700}
.rule{border:1.5px solid #c9dcf5;border-radius:10px;background:#f5f9ff;padding:8px 14px;margin:10px 0}.rule summary{cursor:pointer;font-weight:600;color:#2a5fb0}.rule ul{margin:8px 0 4px 18px;padding:0}
.fbl{display:block;margin:0 0 14px;padding:10px 14px;border-radius:10px;background:#fff7e6;border:1.5px solid #f0c36d;color:#7a4b00;text-decoration:none}.fbl:hover{background:#ffefcc}
.slack{border-left:4px solid #4a154b;background:#faf7fb;padding:8px 12px;border-radius:6px;margin:8px 0}.aud{margin:10px 0}</style>`);"""
secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6)]
SK = {"a": "vocabulary", "b": "vocabulary", "c": "grammar:How many / How much", "d": "vocabulary", "e": "listening", "f": "vocabulary"}
h = page("2.2", "Unit 2 review · get ready for 28.12", "HOMEWORK", "Review the Unit 2 words and get ready to take an order on the phone (Roleplays 1 and 2 on Monday).",
         "BP A2 2.2 Unit 2 review · Homework before 28.12", CODE, secs, K, VOC, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2, extra_js=XJS, skills=SK)
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True); open(OUT, "w").write(h); print("ok prep-28", len(h))
