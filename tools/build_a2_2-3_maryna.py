"""Maryna · lesson 31.12 = 2.3 Enquiries (after the 28.12 Unit 2 review + 2.2 roleplays).
Book plan for 2.3 (contents page): Reading: FAQs · Pronunciation /tʃ/ and /dʒ/ · Communicative grammar: saying something exists (there is / there are)
· Writing: a response to an enquiry. The coursebook PDF on Drive is a scan that can't be read from here, so the texts are my own, in the book's plan.
Vale's rules: written practice as Slack / website chat (no email); no student name in texts; American names; ends with speaking; 60 min.
Through-line: Eco Boxes (the supplier from 2.2) and BrightCode. Maryna answers questions from customers, like in Roleplay 2.
Timing: hello 4 · 1 lead-in 3 · 2 words 5 · 3 FAQ read 7 · 4 T/F 4 · 5 there is/are 7 · 6 /tʃ/ /dʒ/ 4 · 7 answer from the FAQ 5 · 8 chat reply 8 · 9 final 10 · goodbye 3.
Teacher's Book: make_tbook.py lessons/2-3/all/lesson.html tools/scripts/maryna_2-3_tb.txt lessons/2-3/all/tb.html "Maryna"
Usage: python3 build_a2_2-3_maryna.py OUT.html [STUDENT_CODE]
"""
import sys, os, json
from bp_page import page, fb, inp, ta, ctl, radios, SELF
from vocab_a2 import lesson
import vcard
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
ACC, ACC2, DARK, GR2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
G = lesson("2.2")[1]
VOC, VJS = vcard.build(G, ACC, ACC2, DARK, show_uk=True)
def ua(t): return '<span class="ua">🇺🇦 %s</span>' % t
def rule(title, body): return '<details class="rule"><summary>📘 Відкрий, подивись правило: %s</summary>%s</details>' % (title, body)
K = {}; H = {}

# 1 Lead-in (speaking, no key)
s1 = ('<div class="outc"><b>🎯 Today:</b> you read a company’s FAQ page, say what there is and what there isn’t (<i>there is / there are</i>), and answer a customer’s question in a website chat. '
      'At the end you answer questions from customers with no notes.' + ua("Сьогодні: читаємо сторінку FAQ (часті питання) компанії, говоримо, що є і чого немає (there is / there are), і відповідаємо клієнту в чаті на сайті. В кінці — відповідаєш на питання клієнтів без нотаток.") + '</div>'
      '<div class="bsec">Lead-in</div><p class="ins"><b class="x">1</b>Answer the questions. ' + ua("Відповідай усно, повними реченнями.") + '</p>'
      '<div class="card">💬 <ol><li>You have a question about an order. What do you do: call, write in a chat or read the FAQ page?</li>'
      '<li>What does <b>FAQ</b> mean?</li><li>What questions do customers often ask an online shop?</li></ol></div>')

# 2 Words for an FAQ page — match
W2 = [("to track an order", "to see where your parcel is now"), ("a refund", "money you get back"), ("to return", "to send a product back to the shop"),
      ("to cancel an order", "to stop an order before it comes"), ("a discount", "a lower price"), ("a minimum order", "the smallest order you can place"),
      ("payment methods", "ways to pay: card, bank transfer…"), ("an enquiry", "a question to a company")]
ORD2 = [3, 6, 0, 7, 2, 5, 1, 4]
LET = "ABCDEFGH"
for i in range(len(W2)): K["a_%d" % (i + 1)] = [LET[ORD2.index(i)]]
H["a"] = "Почни з тих, які знаєш. <i>refund</i> — гроші, <i>return</i> — товар назад. <i>enquiry</i> — питання (американці часто пишуть <i>inquiry</i>)."
LEFT = "".join('<div class="mq">%d %s <b>%s</b>%s</div>' % (i + 1, inp("a_%d" % (i + 1), 46, "A–H"), w, fb("a_%d" % (i + 1))) for i, (w, _) in enumerate(W2))
RIGHT = "".join('<div class="ma"><b>%s</b> %s</div>' % (LET[n], W2[i][1]) for n, i in enumerate(ORD2))
s2 = ('<div class="bsec">Vocabulary <span class="sub">Words for an FAQ page</span></div><p class="ins"><b class="x">2</b>Match the words (1–8) with the meanings (A–H). Write the letter. '
      + ua("Слова, які будуть у тексті. Впиши літеру значення: 1 → …") + '</p>'
      '<div class="match2"><div><div class="mh">Words</div>' + LEFT + '</div><div><div class="mh">Meanings</div>' + RIGHT + '</div></div>' + ctl("a"))

# 3 Reading — the FAQ page; match questions to answers
FAQ = [("A", "Is there a minimum order?", "Yes, there is. The minimum order is 100 boxes. There isn’t a minimum order for paper cups."),
       ("B", "How much does delivery cost?", "Delivery is £5 for orders under £50. For orders over £50, delivery is free of charge."),
       ("C", "When do you deliver?", "We deliver Monday to Friday. Delivery time is two or three working days. There are no deliveries at the weekend."),
       ("D", "Can I track my order?", "Yes, you can. There is a tracking number in your order email. Click on it to see where your parcel is."),
       ("E", "Can I return a product?", "Yes, you can return boxes in 14 days. We give you a full refund. There is no refund for boxes with your logo."),
       ("F", "Are there any discounts?", "Yes, there are. There is a 10% discount on orders over 1,000 boxes."),
       ("G", "What payment methods are there?", "There are three payment methods: card, bank transfer and PayPal. We don’t take cash."),
       ("H", "Can I cancel my order?", "Yes, you can cancel your order on the same day. Write to us in the chat.")]
PAGE = ('<div class="faq"><div class="fh">ECO<span>BOXES</span> · Frequently Asked Questions (FAQs)</div>' +
        "".join('<div class="fq"><b>%s</b> <span class="qq">%s</span>%s</div>' % (L, "____", '<p>%s</p>' % a) for L, _, a in FAQ) + '</div>')
QS = ["How much does delivery cost?", "Can I cancel my order?", "Is there a minimum order?", "What payment methods are there?",
      "Can I return a product?", "When do you deliver?", "Are there any discounts?", "Can I track my order?"]
ans = {q: L for L, q, _ in FAQ}
for i, q in enumerate(QS): K["b_%d" % (i + 1)] = [ans[q]]
H["b"] = "Шукай у відповіді ключове слово з питання: <i>delivery → £5</i>, <i>cancel → same day</i>, <i>return → refund</i>, <i>discount → 10%</i>."
s3 = ('<div class="bsec">Reading <span class="sub">An FAQ page</span></div><p class="ins"><b class="x">3</b>Read the Eco Boxes FAQ page. The questions are missing. Which answer (A–H) goes with each question? '
      + ua("Прочитай сторінку FAQ. Питання зникли — знайди, до якої відповіді (A–H) підходить кожне питання.") + '</p>' + PAGE +
      "".join('<div class="row">%d %s %s%s</div>' % (i + 1, inp("b_%d" % (i + 1), 46, "A–H"), q, fb("b_%d" % (i + 1))) for i, q in enumerate(QS)) + ctl("b"))

# 4 True / false
Q4 = [("You can order 50 boxes.", "F"), ("Delivery for a £60 order is free.", "T"), ("Eco Boxes delivers on Saturday.", "F"),
      ("You can see where your parcel is.", "T"), ("You get a refund for boxes with your logo.", "F"), ("You can pay in cash.", "F")]
for i, (_, a) in enumerate(Q4): K["c_%d" % (i + 1)] = [a]
H["c"] = "Перечитай відповіді A, B, C, D, E і G. Мінімальне замовлення — 100 коробок."
s4 = ('<div class="bsec">Reading</div><p class="ins"><b class="x">4</b>True (T) or false (F)? Say why. ' + ua("Правда чи ні? Скажи чому, словами з тексту.") + '</p>' +
      "".join('<div class="row">%d %s &nbsp; %s%s</div>' % (i + 1, q, radios("c_%d" % (i + 1), [("T", "T"), ("F", "F")]), fb("c_%d" % (i + 1))) for i, (q, _) in enumerate(Q4)) + ctl("c", "chkRad"))

# 5 there is / there are
GBOX = ('<div class="gbox"><div class="gh">SAYING SOMETHING EXISTS</div>'
        '<p><b>+</b> <b>There is</b> a minimum order. · <b>There are</b> three payment methods.</p>'
        '<p><b>−</b> <b>There isn’t</b> a minimum order for cups. · <b>There aren’t any</b> deliveries at the weekend. (= There are no deliveries.)</p>'
        '<p><b>?</b> <b>Is there</b> a minimum order? — Yes, <b>there is</b>. / No, <b>there isn’t</b>. · <b>Are there</b> any discounts? — Yes, <b>there are</b>. / No, <b>there aren’t</b>.</p></div>')
R5 = rule("there is · there are", '<ul><li><b>there is</b> + одна річ або те, що не рахуємо: <i>There is a tracking number. There is some information.</i></li>'
          '<li><b>there are</b> + багато речей: <i>There are three payment methods.</i></li><li>Питання — міняємо місцями: <b>Is there…? Are there…?</b></li>'
          '<li>Заперечення: <b>There isn’t a…</b> / <b>There aren’t any…</b> (= <b>There are no…</b>)</li><li>Українською «є»: <i>У нас є знижка</i> → <i>There is a discount.</i> Не <s>Is a discount</s>.</li></ul><p>Ми вже говорили так 17.12 про холодильник: <i>There is some milk. There are many eggs.</i></p>')
Q5 = [("___ a discount for big orders.", ["There is", "There's"]), ("___ three payment methods.", ["There are"]),
      ("___ a minimum order? — Yes, there is.", ["Is there"]), ("___ any deliveries on Sunday? — No, there aren’t.", ["Are there"]),
      ("___ a refund for boxes with your logo.", ["There isn’t", "There isn't", "There is no", "There's no"]),
      ("___ any black boxes in stock. We only have white ones.", ["There aren’t", "There aren't"]),
      ("___ a tracking number in your order email.", ["There is", "There's"]), ("___ any problems with my order? — No, there aren’t.", ["Are there"])]
for i, (_, a) in enumerate(Q5): K["d_%d" % (i + 1)] = a
H["d"] = "Одна річ (a …) → <b>There is / Is there / There isn’t</b>. Багато (… -s, any …) → <b>There are / Are there / There aren’t</b>. Питання — дієслово першим."
s5 = ('<div class="bsec">Communicative grammar <span class="sub">there is / there are</span></div>' + GBOX + R5 +
      '<p class="ins"><b class="x">5</b>Complete with <i>there is, there are, is there, are there, there isn’t</i> or <i>there aren’t</i>. '
      + ua("Встав правильну форму. Подивись, одна річ чи багато, і чи це питання.") + '</p>' +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", inp("d_%d" % (i + 1), 130)), fb("d_%d" % (i + 1))) for i, (q, _) in enumerate(Q5)) + ctl("d"))

# 6 Pronunciation /tʃ/ and /dʒ/
W6 = [("charge", "tʃ"), ("job", "dʒ"), ("check", "tʃ"), ("large", "dʒ"), ("chat", "tʃ"), ("manager", "dʒ"), ("cheap", "tʃ"), ("package", "dʒ"), ("change", "tʃ"), ("July", "dʒ")]
for i, (_, a) in enumerate(W6): K["e_%d" % (i + 1)] = [a]
H["e"] = "<b>/tʃ/</b> — як українське «ч»: <i>check, cheap</i>. <b>/dʒ/</b> — як «дж»: <i>job, large</i>. Літери <i>g, j, -ge</i> часто дають /dʒ/."
s6 = ('<div class="bsec">Pronunciation <span class="sub">/tʃ/ and /dʒ/</span></div><p class="ins"><b class="x">6</b>Say each word. Is the sound /tʃ/ (like <i>ч</i>) or /dʒ/ (like <i>дж</i>)? '
      + ua("Скажи слово вголос: «ч» чи «дж»? Тоді обери.") + '</p>' +
      "".join('<div class="row">%d <b>%s</b> &nbsp; %s%s</div>' % (i + 1, w, radios("e_%d" % (i + 1), [("tʃ", "/tʃ/ ч"), ("dʒ", "/dʒ/ дж")]), fb("e_%d" % (i + 1))) for i, (w, _) in enumerate(W6)) + ctl("e", "chkRad") +
      '<div class="card">🗣 <b>Say it:</b> <i>Delivery is free of <b>ch</b>arge for <b>l</b>ar<b>ge</b> orders. Please <b>ch</b>eck your <b>p</b>acka<b>ge</b> and <b>ch</b>at with our mana<b>ge</b>r.</i></div>')

# 7 Speaking — answer customers from the FAQ (no key)
s7 = ('<div class="bsec">Speaking <span class="sub">Answer from the FAQ</span></div><p class="ins"><b class="x">7</b>You work for Eco Boxes. Your teacher is a customer. Answer her questions. Use the FAQ page and <i>there is / there are</i>. '
      + ua("Ти — Eco Boxes. Вчителька — клієнтка. Відповідай за сторінкою FAQ, повними реченнями з there is / there are.") + '</p>'
      '<div class="card">💬 Useful phrases: <i>Yes, there is. / No, there isn’t. · Yes, you can. · I’m sorry, we don’t… · There is a… · There are…</i></div>')

# 8 Writing — reply in the website chat
s8 = ('<div class="bsec">Writing <span class="sub">Website chat</span></div><p class="ins"><b class="x">8</b>A customer writes in the Eco Boxes website chat. Reply in 4–5 sentences. Use the FAQ page and <i>there is / there are</i>. '
      + ua("Клієнтка пише в чат на сайті Eco Boxes. Дай відповідь на всі її питання (4–5 речень). Дані — на сторінці FAQ. Почни з привітання, закінчи «Have a nice day!».") + '</p>'
      '<div class="chat"><div class="ch">💬 Eco Boxes · Chat</div><div class="cm"><b>Jessica Hill, Bean & Leaf Coffee:</b> Hi! We are a small coffee shop. '
      'Is there a minimum order for paper cups? Are there any discounts for big orders? Can I pay by card? And can you deliver on Saturday? Thanks!</div></div>' +
      ta("ch", "Hi Jessica! Thank you for your message. …", 130))

# 9 Final speaking
s9 = ('<div class="bsec">Speaking <span class="sub">Final task — no notes</span></div><p class="ins"><b class="x">9</b>Two short calls. Close the FAQ page. '
      + ua("Фінальне завдання: два короткі дзвінки, сторінку FAQ закрий. Спершу ти питаєш, потім відповідаєш.") + '</p>'
      '<div class="role r1"><b>Call 1 — you are the customer.</b> BrightCode needs boxes for a team lunch in January. Call Eco Boxes and ask 4 questions: '
      'a minimum order? discounts? delivery days? payment methods? (<i>Is there…? Are there…? Can I…?</i>)</div>'
      '<div class="role r2"><b>Call 2 — you work for Eco Boxes.</b> Answer the phone. Your teacher is a new customer with questions. Answer with <i>there is / there are</i>. One thing you don’t have: say sorry and give a solution.</div>'
      '<div class="card">✅ <b>After this lesson you can:</b> read an FAQ page · say what there is and what there isn’t · ask <i>Is there…? Are there…?</i> · answer a customer’s enquiry in a chat · say /tʃ/ and /dʒ/ clearly.</div>'
      '<div style="margin-top:20px">%s</div>' % (SELF % "I can answer a customer’s question about an order (in a chat and on the phone). How well can you do this now?"))

XJS = VJS + ("window.HINTS=%s;" % json.dumps(H, ensure_ascii=False)) + r"""document.head.insertAdjacentHTML("beforeend",`<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}
.card{border:1px solid #d6dbe4;border-radius:10px;padding:10px 14px;background:#fff;margin:10px 0}.card ol,.card ul{margin:6px 0 0 18px;padding:0}.row .fb{display:inline!important;margin:0 4px}
.row .opt{display:inline-flex;align-items:center;gap:4px;margin:4px 14px 0 6px}.row .opt input{margin:0}.row input.g[placeholder="A–H"],.mq input{text-align:center;text-transform:uppercase;font-weight:700}
.outc{border:1.5px solid #bfe5cf;background:#f1faf5;border-radius:10px;padding:10px 14px;margin:0 0 14px}
.match2{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:760px){.match2{grid-template-columns:1fr}}.mh{font-size:12px;text-transform:uppercase;letter-spacing:.5px;color:#6d6e70;margin:4px 0}.mq,.ma{padding:7px 10px;margin:6px 0;border-radius:8px;background:#fff;border:1px solid #d6dbe4}.ma{background:#f4f8fd}
.faq{border:1px solid #c8d3e3;border-radius:12px;overflow:hidden;margin:10px 0;max-width:760px;background:#fff}.fh{background:#2a5fb0;color:#fff;padding:8px 14px;font-weight:700}.fh span{color:#ffd166}
.fq{padding:8px 14px;border-top:1px solid #e3e8f0}.fq .qq{color:#9aa4bb;letter-spacing:2px}.fq p{margin:4px 0 0}
.gbox{border:2px solid #4f9be8;border-radius:10px;padding:8px 14px;margin:10px 0;background:#f7fbff}.gh{font-weight:700;color:#2a5fb0;margin-bottom:4px}.gbox p{margin:4px 0}
.rule{border:1.5px solid #c9dcf5;border-radius:10px;background:#f5f9ff;padding:8px 14px;margin:10px 0}.rule summary{cursor:pointer;font-weight:600;color:#2a5fb0}.rule ul{margin:8px 0 4px 18px;padding:0}
.chat{border:1px solid #d6dbe4;border-radius:12px;overflow:hidden;margin:10px 0;max-width:640px}.ch{background:#eef2ff;padding:6px 12px;font-weight:600;color:#3558d4}.cm{padding:10px 14px;background:#fff}
.role{border-radius:8px;padding:10px 14px;margin:8px 0}.r1{background:#e3eefb}.r2{background:#eaf7ee}</style>`);"""
XJS += r"""(function(){function go(){var h=(location.hash||"").slice(1);if(!h)return;var b=document.querySelector('[data-s="'+h+'"]');if(b&&typeof goStep==="function")goStep(b);else if(b)b.click();}
if(document.readyState!=="loading")setTimeout(go,300);else document.addEventListener("DOMContentLoaded",function(){setTimeout(go,300)});window.addEventListener("hashchange",go);})();"""
secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6), ("7", s7), ("8", s8), ("9", s9)]
SK = {"a": "vocabulary", "b": "reading", "c": "reading", "d": "grammar:there is / there are", "e": "pronunciation"}
h = page("2.3", "Enquiries", "LESSON", "Read an FAQ page, say what there is and isn’t, and answer a customer’s enquiry in a chat and on the phone.",
         "BP A2 2.3 Enquiries · Lesson", CODE, secs, K, VOC, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2,
         footer="In the plan of Business Partner A2, Unit 2, lesson 2.3 (Pearson 2020); texts written for this course. ", extra_js=XJS, skills=SK)
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True); open(OUT, "w").write(h); print("ok 2.3", len(h))
