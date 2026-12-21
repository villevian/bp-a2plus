"""Business Partner A2 · 2.2 Placing orders on the phone — LESSON.
Mirrors the coursebook pages 20–21 one to one: Lead-in 1 · Listening 2A–B (original audio 2.01, Drive preview) · Vocabulary 3 (audio 2.02) · 4 ·
CAN / CAN'T box · Speaking 5 Roleplay 1 + Roleplay 2. Unit 2 through-line (December at BrightCode) only in the framing of the roleplays.
Answers follow the book audioscript (Igor Mazur, Polka Café). UA hints for Maryna (≈ A1+).
Usage: python3 build_a2_2-2.py LESSON_DIR [STUDENT_CODE] -> LESSON_DIR/all/lesson.html
"""
import sys, os
from bp_page import page, fb, sel, inp, ta, ctl, radios, SELF
from vocab_a2 import lesson
import vcard
ROOT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
ACC, ACC2, DARK, GR2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
_, GROUPS = lesson("2.2")
VOC, VJS = vcard.build(GROUPS, ACC, ACC2, DARK, show_uk=True)
def ua(t): return '<span class="ua">🇺🇦 %s</span>' % t
K = {}
A201 = "1YmJxbYX_oUF6QHLwZjYbGEZYVbJwY2BO"; A202 = "1IiegazNlAXi0P007hT3sQKRzwINybOnH"
def aud(fid, n, title):
    loc = "../audio/%s.mp3" % n.replace(".", "-")
    ifr = ('<iframe src="https://drive.google.com/file/d/%s/preview" allow="autoplay" style="width:100%%;max-width:520px;height:96px;border:0;border-radius:8px"></iframe>' % fid).replace('"', "&quot;")
    return ('<div class="aud"><b>🔊 %s</b> %s<br><audio controls preload="metadata" src="%s" style="width:100%%;max-width:520px;margin-top:6px" '
            'onerror="this.outerHTML=this.dataset.f" data-f="%s"></audio></div>') % (n, title, loc, ifr)

# 1 Lead-in — order form (Student A); teacher = Student B (info in Teacher's Book)
FORM = [("ORDER NUMBER", None), ("CUSTOMER NAME", "Donaldson Group"), ("COMPANY ADDRESS", None), ("CUSTOMER REFERENCE NUMBER", "CR88510765V"),
        ("PRODUCT", "Green one-litre bottles"), ("PRODUCT CODE NUMBER", None), ("QUANTITY", "250")]
rows = ""; n = 0
for lab, val in FORM:
    if val is None:
        n += 1; cell = '<sup>%d</sup> ' % ([1, 3, 5][n - 1]) + inp("f1_%d" % n, 260)
    else:
        cell = val
    rows += '<tr><td class="fl">%s</td><td>%s</td></tr>' % (lab, cell)
s1 = ('<div class="bsec">Lead-in</div><p class="ins"><b class="x">1</b>Work in pairs. Student A: Look at the order form below. Ask student B questions to complete the information. '
      'Student B (your teacher) has the information. '
      + ua("Ти — Student A. Постав вчительці питання і заповни пропуски 1, 3, 5. Перепитай, якщо не почула: Can you spell that, please? Can you repeat that, please?") + '</p>'
      '<div class="card">💬 <i>What’s the order number? · What’s the company address? · What’s the product code number?</i></div>'
      '<table class="form">' + rows + '</table>')

# 2A Listening — what information does the customer need?
ECO = ('<div class="eco"><div class="eh">ECO<span>BOXES</span>: Takeaway boxes</div><table class="cat"><tr><th>Product</th><th>Reference number</th><th>Size</th><th>Colour</th><th>Quantity</th></tr>'
       '<tr><td>Small box</td><td>TGB01</td><td>57 x 115 x 75 mm</td><td>Two colours</td><td>25 units</td></tr>'
       '<tr><td>Medium box</td><td>TGB02</td><td>62 x 145 x 95 mm</td><td>Two colours</td><td>20 units</td></tr>'
       '<tr><td>Big box</td><td>TGB03</td><td>70 x 225 x 95 mm</td><td>Two colours</td><td>10 units</td></tr></table></div>')
I2 = [("the prices of the boxes", "Yes"), ("the sizes of the boxes", "No"), ("the two colours", "Yes"), ("the delivery cost", "Yes"),
      ("delivery by Monday 26th", "Yes"), ("the address of Eco Boxes", "No")]
for i, (_, a) in enumerate(I2): K["l2a_%d" % (i + 1)] = [a]
s2 = ('<div class="bsec">Listening <span class="sub">An order by phone</span></div><p class="ins"><b class="x">2</b><b>A</b> Look at the catalogue for Eco Boxes and listen to a phone call. '
      'What information does the customer need from Eco Boxes? ' + ua("Подивись каталог і послухай дзвінок. Що клієнт хоче дізнатися в Eco Boxes? Yes — питає, No — не питає.") + '</p>'
      + ECO + aud(A201, "2.01", "An order by phone") +
      "".join('<div class="row">%d %s %s%s</div>' % (i + 1, t, radios("l2a_%d" % (i + 1), [("Yes", "Yes"), ("No", "No")]), fb("l2a_%d" % (i + 1))) for i, (t, _) in enumerate(I2)) + ctl("l2a", "chkRad"))

# 2B Listen again — choose the correct option
P2 = [("Small Box", "TGB01", ["£2.50", "£2.60"], "£2.50"), ("Medium Box", "TGB02", ["£2.00", "£3.00"], "£3.00"), ("Big Box", "TGB03", ["£2.00", "£3.00"], "£2.00"),
      ("Colours", "", ["natural and white", "black and white", "white and beige"], "natural and white"), ("Quantity", "TGB01", ["400", "500"], "400"),
      ("Quantity", "TGB02", ["400", "500"], "500"), ("Delivery date", "", ["Monday 25th", "Monday 26th"], "Monday 26th"), ("Total cost", "", ["£115", "£150"], "£115")]
rows = ""
for i, (a, b, o, ans) in enumerate(P2):
    K["l2b_%d" % (i + 1)] = [ans]
    rows += '<tr><td><i>%s</i></td><td><i>%s</i> <sup>%d</sup> %s%s</td></tr>' % (a, b, i + 1, radios("l2b_%d" % (i + 1), [(x, x) for x in o]), fb("l2b_%d" % (i + 1)))
rows += '<tr><td><i>Delivery</i></td><td><i>free of charge</i></td></tr>'
s3 = ('<div class="bsec">Listening</div><p class="ins"><b class="x">2</b><b>B</b> Listen again. Choose the correct option (1–8) below. '
      + ua("Послухай ще раз і обери правильний варіант: ціна, кольори, кількість, дата, сума.") + '</p>' + aud(A201, "2.01", "An order by phone") +
      '<table class="price"><tr><th colspan="2">PRODUCT PRICES</th></tr>' + rows + '</table>' + ctl("l2b", "chkRad"))

# 3 Vocabulary — complete the phrases (audio 2.02)
Q3 = [("Eco Boxes. Laura ___ . How can I help you?", ["speaking"]), ("I’d like to ___ some of your new takeaway boxes.", ["order"]),
      ("Do you ___ the product reference numbers?", ["have"]), ("How ___ are the three boxes?", ["much"]), ("How much does ___ cost?", ["delivery"]),
      ("How ___ boxes do you need?", ["many"]), ("Can you ___ by Monday 26th?", ["deliver"]), ("I’m very ___ , we can’t. We don’t have any in stock*.", ["sorry"]),
      ("Certainly, I’ll ___ your order on the system.", ["put"]), ("How ___ is that in total?", ["much"])]
for i, (_, a) in enumerate(Q3): K["v3_%d" % (i + 1)] = a
s4 = ('<div class="bsec">Vocabulary <span class="sub">An order by phone</span></div><p class="ins"><b class="x">3</b>Complete the phrases from the dialogue. Then listen and check. '
      + ua("Встав одне слово в кожну фразу. Потім послухай 2.02 і перевір.") + '</p>'
      '<div class="card hint">*<b>in stock</b> = the product is in the shop / the supplier has the product you want to buy</div>' +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", inp("v3_%d" % (i + 1), 110)), fb("v3_%d" % (i + 1))) for i, (q, _) in enumerate(Q3)) +
      aud(A202, "2.02", "Check your answers") + ctl("v3"))

# 4 Categorise C / S
A4 = ["S", "C", "S", "C", "C", "S", "C", "S", "S", "C"]
PH4 = ["Eco Boxes. Laura speaking. How can I help you?", "I’d like to order some of your new takeaway boxes.", "Do you have the product reference numbers?",
       "How much are the three boxes?", "How much does delivery cost?", "How many boxes do you need?", "Can you deliver by Monday 26th?",
       "I’m very sorry, we can’t. We don’t have any in stock.", "Certainly, I’ll put your order on the system.", "How much is that in total?"]
for i, a in enumerate(A4): K["c4_%d" % (i + 1)] = [a]
s5 = ('<div class="bsec">Vocabulary</div><p class="ins"><b class="x">4</b>Categorise the phrases in Exercise 3. Write <i>customer</i> (C) or <i>salesperson</i> (S). '
      + ua("Хто це каже: клієнт (C) чи продавець (S)?") + '</p>' +
      "".join('<div class="row">%d %s %s%s</div>' % (i + 1, radios("c4_%d" % (i + 1), [("C", "C"), ("S", "S")]), p, fb("c4_%d" % (i + 1))) for i, p in enumerate(PH4)) + ctl("c4", "chkRad") +
      '<p class="hint" style="margin-top:10px">🔤 Pronunciation bank, page 96: /iː/, /ɪ/ and /aɪ/ — <i>need · deliver · price</i></p>')

# CAN / CAN'T box (book page 21)
s6 = ('<div class="bsec">Communicative grammar</div><div class="gbox"><div class="gh">CAN / CAN’T</div>'
      '<p>We use <i>can</i> to say something is possible. We use <i>can’t</i> when something is not possible.</p>'
      '<p><b>+/−</b> We <b>can</b> deliver the order on Monday. &nbsp; They <b>can’t</b> deliver today.<br><b>?</b> <b>Can</b> you deliver the order on Monday? &nbsp; Yes, we <b>can</b>. / Sorry, we <b>can’t</b>.</p>'
      '<p class="ua">🇺🇦 can + дієслово без to і без -s: She can deliver (не <s>cans</s>, не <s>can to deliver</s>). Питання: Can you …? Коротка відповідь: Yes, I can. / Sorry, I can’t.</p></div>'
      '<p class="hint">→ Grammar reference: page 104</p>')

# 5 Speaking — Roleplay 1 (Maryna = customer) and Roleplay 2 (Maryna = Eco Boxes)
SUSHI = ('<div class="eco"><div class="eh">ECO<span>BOXES</span>: Salad and sushi boxes</div><table class="cat"><tr><th>Product</th><th>Reference number</th><th>Size</th><th>Colour</th><th>Quantity</th><th>Price</th><th>Price per 100</th></tr>'
         '<tr><td>Small salad and sushi box</td><td>SUB01</td><td>57 x 115 x 75 mm</td><td>Two colours – ____ , ____</td><td>25 units</td><td>____</td><td>£20</td></tr>'
         '<tr><td>Big salad and sushi box</td><td>SUB02</td><td>70 x 225 x 95 mm</td><td>Two colours – ____ , ____</td><td>20 units</td><td>____</td><td>£30</td></tr></table></div>')
SAND = ('<div class="eco"><div class="eh">ECO<span>BOXES</span>: Sandwich and burger boxes</div><table class="cat"><tr><th>Product</th><th>Reference number</th><th>Size</th><th>Colour</th><th>Quantity</th><th>Price</th><th>Price per 100</th></tr>'
        '<tr><td>Sandwich box</td><td>SAB01</td><td>57 x 115 x 75 mm</td><td>Two colours – blue and white</td><td>20 units</td><td>£4</td><td>£17.50</td></tr>'
        '<tr><td>Burger box</td><td>BBB03</td><td>70 x 225 x 95 mm</td><td>Two colours – blue and white</td><td>20 units</td><td>£6</td><td>£22.50</td></tr></table></div>')
s7 = ('<div class="bsec">Speaking</div><p class="ins"><b class="x">5</b>Work in pairs. Student A: Read the instructions below. Student B (your teacher) has the information. '
      + ua("Рольова гра 1. Ти — клієнтка. Подзвони вчительці (Eco Boxes) і зроби замовлення. Використовуй фрази з вправи 3.") + '</p>'
      '<div class="role r1"><b>Roleplay 1:</b> You are the customer. 🎄 It’s December. You are Maryna from BrightCode, and you order food boxes for the New Year office party '
      '<span class="hint">(in the book: the Super Sun sushi restaurant)</span>.<ul><li>Look at the catalogue.</li><li>Phone your partner and order some boxes.</li>'
      '<li>You want to know: the colours, prices and delivery costs.</li><li>You would like: 100 small white boxes and 200 big white boxes; to know the total cost of the order; delivery tomorrow.</li>'
      '<li>Use the phrases in Exercise 3 to help you.</li></ul></div>' + SUSHI +
      '<p class="ins" style="margin-top:10px">Your notes: colours, prices, delivery, total</p>' + ta("rp1", "Colours: …  Price: …  Delivery: …  Total: …", 70))
s8 = ('<div class="bsec">Speaking</div><p class="ins"><b class="x">5</b>Roleplay 2. Now you work for Eco Boxes. Your teacher is the customer. '
      + ua("Рольова гра 2. Тепер ти — Eco Boxes. Відповідай на дзвінок і прийми замовлення. Спитай ім’я та компанію, кількість і кольори. Скажи клієнту три важливі речі (нижче).") + '</p>'
      '<div class="role r2"><b>Roleplay 2:</b> You work for Eco Boxes.<ul><li>Look at the catalogue.</li><li>Answer the phone and take the customer’s order.</li>'
      '<li>You need to know: the customer’s name and company name; details of the order (quantities and colours).</li><li>Use the phrases in Exercise 3 to help you.</li>'
      '<li>You need to tell the customer: You only have blue boxes in stock. · Delivery cost: £6 all orders under £40, free of charge over £40. · Delivery time: two working days.</li></ul></div>' + SAND +
      '<p class="ins" style="margin-top:10px">The order (write it like on the system):</p>' + ta("rp2", "Name: …  Company: …  Product: …  Quantity: …  Colour: …  Total: …", 70) +
      '<div style="margin-top:20px">%s</div>' % (SELF % "I can place a simple order on the phone. How well can you do this now?"))

XJS = r"""document.head.insertAdjacentHTML("beforeend",`<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}
.card{border:1px solid #d6dbe4;border-radius:10px;padding:10px 14px;background:#fff;margin:10px 0}.row .fb{display:inline!important;margin:0 4px}
.row .opt,.price .opt{display:inline-flex;align-items:center;gap:4px;margin:0 14px 0 6px}.row .opt input,.price .opt input{margin:0}
.role{border-radius:8px;padding:10px 14px;margin:8px 0}.role ul{margin:6px 0 0 18px;padding:0}.r1{background:#e3eefb}.r2{background:#eaf7ee}.aud{margin:10px 0}
.form{border-collapse:collapse;margin:10px 0;background:#f4f8fd;border-top:3px solid #3b7dd8;min-width:min(560px,100%)}.form td{padding:6px 12px;border-bottom:1px solid #dde5f0}.form .fl{color:#3b7dd8;font-size:13px;letter-spacing:.3px}
.eco{margin:10px 0;overflow-x:auto}.eh{font-weight:700;font-size:17px;margin-bottom:4px}.eh span{color:#e6a817}
.cat{border-collapse:collapse;font-size:14.5px;background:#fbfbe9}.cat th{background:#e9ecc8;font-size:12px;text-transform:uppercase;padding:5px 8px;border:1px solid #888}.cat td{padding:5px 8px;border:1px solid #888}
.price{border-collapse:collapse;margin:10px 0;border:2px solid #4f9be8}.price th{text-align:left;color:#2a5fb0;padding:6px 12px}.price td{padding:5px 12px;border-top:1px solid #dde5f0}</style>`);"""
XJS = XJS + r"""(function(){function go(){var h=(location.hash||"").slice(1);if(!h)return;var b=document.querySelector('[data-s="'+h+'"]');if(b&&typeof goStep==="function")goStep(b);else if(b)b.click();}
if(document.readyState!=="loading")setTimeout(go,300);else document.addEventListener("DOMContentLoaded",function(){setTimeout(go,300)});window.addEventListener("hashchange",go);})();"""
secs =[("1", s1), ("2A", s2), ("2B", s3), ("3", s4), ("4", s5), ("can", s6), ("5·1", s7), ("5·2", s8)]
SK = {"l2a": "listening", "l2b": "listening", "v3": "vocabulary", "c4": "vocabulary"}
h_ = page("2.2", "Placing orders on the phone", "LESSON", "Learners can place a simple order on the phone.", "BP A2 2.2 Placing orders on the phone · Lesson", CODE, secs, K, VOC,
          acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2, footer="Business Partner A2, Unit 2 (pp. 20–21) · audio 2.01, 2.02 © Pearson 2020. ", extra_js=VJS + XJS, skills=SK)
d = os.path.join(ROOT, "all"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "lesson.html"), "w").write(h_); print("ok", d, len(h_))
