"""Business Partner A2 · 2.2 Placing orders on the phone — HOMEWORK (Maryna, after the 21 Dec lesson).
Through-line: December at BrightCode. Maryna orders food boxes for the New Year office party from Eco Boxes (Laura), then tells Kateryna (HR) in Slack.
Scaffolding (Bloom ↑): remember (word order) → understand (question ↔ answer) → apply (a new call, first letters) → apply (can / can't from an info card)
→ analyse (order on the system, true / false) → create (Slack + voice message). Hints guide, never give the answer. No model answers for her own texts.
Usage: python3 build_a2_hw_2-2.py OUT.html [STUDENT_CODE]
"""
import sys, os, json
from bp_page import page, fb, sel, inp, ta, ctl, SELF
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

# 2 Question ↔ answer (understand)
Q2 = [("Eco Boxes. Laura speaking. How can I help you?", "Hello, this is Maryna from BrightCode. I’d like to order some boxes."),
      ("Do you have the product reference numbers?", "Yes, SUB01 and SUB02."), ("How much are the small boxes?", "£5 for twenty-five."),
      ("How many boxes do you need?", "200 small boxes and 100 big boxes."), ("How much does delivery cost?", "It’s free for orders over £50."),
      ("Can you deliver by Monday?", "I’m very sorry, we can’t. Delivery is three working days.")]
OPT2 = sorted(a for _, a in Q2)
for i, (_, a) in enumerate(Q2): K["b_%d" % (i + 1)] = [a]
H["b"] = "Питання <b>How much</b> → відповідь з ціною (£). <b>How many</b> → відповідь з числом коробок. <b>Can you…?</b> → we can / we can’t."
s2 = ('<div class="bsec">Vocabulary</div><p class="ins"><b class="x">2</b>Match the questions and answers. '
      + ua("Знайди відповідь до кожного питання.") + '</p>' +
      "".join('<div class="row">%d <b>%s</b><br>→ %s%s</div>' % (i + 1, q, sel("b_%d" % (i + 1), OPT2, 430), fb("b_%d" % (i + 1))) for i, (q, _) in enumerate(Q2)) + ctl("b"))

# 3 A new call (apply) — first letters
CALL = [("Laura", "Eco Boxes. Laura s", "peaking", ". How can I help you?", ["peaking"]),
        ("Maryna", "Hi, this is Maryna from BrightCode. I’d like to o", "rder", " some salad boxes for our New Year party.", ["rder"]),
        ("Laura", "Of course. Do you h", "ave", " the product reference number?", ["ave"]),
        ("Maryna", "Yes, it’s SUB01. How m", "uch", " are the boxes?", ["uch"]),
        ("Laura", "£5 for twenty-five. How m", "any", " boxes do you need?", ["any"]),
        ("Maryna", "One hundred, please. Can you d", "eliver", " by Wednesday?", ["eliver"]),
        ("Laura", "I’m very s", "orry", ", we can’t. Delivery is three working days. We can deliver on Thursday.", ["orry"]),
        ("Maryna", "OK, Thursday is fine. How much does d", "elivery", " cost?", ["elivery"]),
        ("Laura", "It’s £5. Orders over £50 are free of c", "harge", ".", ["harge"]),
        ("Maryna", "And how much is that in t", "otal", "?", ["otal"]),
        ("Laura", "£25. Certainly, I’ll p", "ut", " your order on the system.", ["ut"])]
rows = ""
for i, (who, a, _, b, k) in enumerate(CALL):
    K["c_%d" % (i + 1)] = k
    rows += '<div class="ln"><b class="%s">%s:</b> %s%s%s%s</div>' % ("la" if who == "Laura" else "ma", who, a, inp("c_%d" % (i + 1), 90), b, fb("c_%d" % (i + 1)))
H["c"] = "Перша літера вже є — допиши слово. Це фрази з вправи 3 уроку."
s3 = ('<div class="bsec">Listening &amp; Reading <span class="sub">Maryna calls Eco Boxes</span></div><p class="ins"><b class="x">3</b>🎄 BrightCode needs salad boxes for the New Year party. '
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
s4 = ('<div class="bsec">Communicative grammar <span class="sub">can / can’t</span></div><p class="ins"><b class="x">4</b>Look at the Eco Boxes information. Complete with <i>can</i> or <i>can’t</i>. '
      + ua("✅ — можна, ❌ — не можна. can + дієслово без to і без -s.") + '</p>' + CARD + rows + ctl("d"))

# 5 The order on the system (analyse) — true / false
SYS = ('<div class="sys"><div class="sh">ECO BOXES · Order on the system</div><table>'
       '<tr><td>Customer</td><td>Maryna, BrightCode (Kyiv)</td></tr><tr><td>Product</td><td>SUB01 small salad and sushi box · SUB02 big salad and sushi box</td></tr>'
       '<tr><td>Quantity</td><td>SUB01 × 100 · SUB02 × 200</td></tr><tr><td>Colour</td><td>yellow <span class="nt">(white not in stock)</span></td></tr>'
       '<tr><td>Price</td><td>SUB01 £20 per 100 · SUB02 £30 per 100</td></tr><tr><td>Delivery</td><td>Thursday 24 December · free of charge (order over £50)</td></tr>'
       '<tr><td>Total</td><td><b>£80</b></td></tr></table></div>')
Q5 = [("Maryna orders 300 boxes.", "T"), ("The boxes are white.", "F"), ("The big boxes are more expensive than the small boxes.", "T"),
      ("Maryna pays for delivery.", "F"), ("The boxes arrive before Christmas Eve.", "T")]
for i, (_, a) in enumerate(Q5): K["e_%d" % (i + 1)] = [a]
H["e"] = "Порахуй: 100 + 200. Подивись рядки <b>Colour</b>, <b>Price</b>, <b>Delivery</b>. Christmas Eve = 24 грудня ввечері."
s5 = ('<div class="bsec">Reading</div><p class="ins"><b class="x">5</b>Read the order on the Eco Boxes system. True (T) or false (F)? '
      + ua("Прочитай замовлення в системі. Правда (T) чи ні (F)?") + '</p>' + SYS +
      "".join('<div class="row">%d %s %s%s</div>' % (i + 1, q, sel("e_%d" % (i + 1), ["T", "F"], 60), fb("e_%d" % (i + 1))) for i, (q, _) in enumerate(Q5)) + ctl("e"))

# 6 Slack (create)
s6 = ('<div class="bsec">Writing <span class="sub">Slack</span></div><p class="ins"><b class="x">6</b>You are Maryna. Write to Kateryna in <b>#office-party</b>: you called Eco Boxes and ordered the boxes. Write 4–5 sentences. '
      + ua("Напиши Катерині: 1) що ти подзвонила в Eco Boxes; 2) що замовила і скільки; 3) що вони <b>can’t</b> (колір / доставка завтра); 4) коли доставка і скільки разом. Дані — у вправі 5.") + '</p>'
      '<div class="slack"><b>#office-party</b> · Kateryna: <i>Hi Maryna! Any news about the food boxes for the party? 🎄</i></div>' + ta("f6", "Hi Kateryna! I called Eco Boxes today …", 120) + AI)

# 7 Voice message (create)
s7 = ('<div class="bsec">Speaking <span class="sub">Voice message</span></div><p class="ins"><b class="x">7</b>Record a voice message (about 1 minute) and send it to your teacher in Telegram: '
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
.fbl{display:block;margin:0 0 14px;padding:10px 14px;border-radius:10px;background:#fff7e6;border:1.5px solid #f0c36d;color:#7a4b00;text-decoration:none}.fbl:hover{background:#ffefcc}
.slack{border-left:4px solid #4a154b;background:#faf7fb;padding:8px 12px;border-radius:6px;margin:8px 0}</style>`);"""
secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6), ("7", s7)]
SK = {"a": "vocabulary", "b": "vocabulary", "c": "vocabulary", "d": "grammar:can / can’t", "e": "reading"}
h = page("2.2", "Placing orders on the phone", "HOMEWORK", "Place an order on the phone and tell your team about it (Slack + voice message).",
         "BP A2 2.2 Placing orders on the phone · Homework", CODE, secs, K, VOC, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2, extra_js=XJS, skills=SK)
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True); open(OUT, "w").write(h); print("ok hw", len(h))
