"""A2 2.3 Email enquiries — homework (Bloom from remember to create, ends with speaking). No added listening, no ready answers
for the open tasks (a checklist instead). Context: an IT studio onboarding new designers; a software shop's support. No student names.
Usage: python3 build_a2_hw_2-3.py OUT.html [STUDENT_CODE]
"""
import sys
from u2kit import *
import vcard
from vocab_a2 import lesson
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
VOC, VJS = vcard.build(lesson("2.3")[1], ACC, ACC2, DARK, show_uk=True)
K, H = {}, {}

# 1 Remember — words
W1 = [("You don’t like the colour of the headphones? You can ___ them for a different colour.", ["exchange"]),
      ("The keyboard doesn’t work. We can send you a new one or give you a ___.", ["refund"]),
      ("Delivery is free for orders over €200. Under €200 there is a delivery ___.", ["charge"]),
      ("Teams that order ten licences get a 10% ___.", ["discount"]),
      ("Thank you for your ___. Here is the information about prices.", ["enquiry", "inquiry"]),
      ("You have thirty days to ___ your order free of charge.", ["return"]),
      ("Did you make the ___ online or in the store? — Online.", ["purchase"]),
      ("Can I ___ my order? I need to change the address first. — Yes, before we send it.", ["cancel"])]
H["a"] = "Слова з уроку: exchange · refund · charge · discount · enquiry · return · purchase · cancel. Кожне — один раз."
s1 = (bsec("1 · Remember", "Words") + ins("1", "Complete the sentences with one word from the lesson.", "Впиши одне слово з уроку. Банк слів: exchange, refund, charge, discount, enquiry, return, purchase, cancel.") +
      card('<div class="words"><span>exchange</span><span>refund</span><span>charge</span><span>discount</span><span>enquiry</span><span>return</span><span>purchase</span><span>cancel</span></div>') +
      gaps("a", K, W1, 120))

# 2 Understand — new FAQ, T/F
FAQ = ["<b>Is there a free trial?</b> Yes, there is. You can use PixelDesk free of charge for 14 days. There isn’t any credit card information in the trial.",
       "<b>Are there any discounts for teams?</b> Yes, there are. There is a 20% discount for teams of five people or more.",
       "<b>Can I cancel my plan?</b> Yes, you can cancel at any time. There aren’t any cancellation charges.",
       "<b>Can I get a refund?</b> Yes, in the first 30 days. After 30 days, there aren’t any refunds.",
       "<b>Is there a phone number for support?</b> No, there isn’t. Please write to us in the chat. We answer in two hours, Monday to Friday."]
T2 = [("The free trial is 14 days.", "T"), ("You need a credit card for the trial.", "F"), ("A team of four designers gets a 20% discount.", "F"),
      ("You pay money when you cancel your plan.", "F"), ("You can get a refund after two months.", "F"), ("Support answers in the chat on weekdays.", "T")]
for i, (_, a) in enumerate(T2): K["b_%d" % (i + 1)] = [a]
H["b"] = "Перечитай рядок з потрібним словом: trial → 14 days; discount → five people or more; refund → first 30 days."
s2 = (bsec("2 · Understand", "Reading") + ins("2", "Read the FAQ page of PixelDesk, a design app. True (T) or false (F)?", "Прочитай FAQ дизайн-програми і познач T (правда) або F (неправда).") +
      '<div class="faq"><div class="fh">PixelDesk · FAQs</div>%s</div>' % "".join('<div class="fq"><span class="qn">%d</span>%s</div>' % (i + 1, t) for i, t in enumerate(FAQ)) +
      choose("b", K, [(q, ["T", "F"], a) for q, a in T2]))

# 3 Apply — there is / are (onboarding)
G3 = [("___ four new designers in the team this month.", ["There are"]), ("___ a laptop for each new designer? — Yes, there is.", ["Is there"]),
      ("___ any free desks near the window? — No, there aren’t.", ["Are there"]),
      ("___ a problem with one monitor. It doesn’t switch on.", ["There is", "There's", "There’s"]),
      ("Sorry, ___ any drawing tablets in stock. We can deliver them on Friday.", ["there aren’t", "there aren't", "there are no"]),
      ("___ any information about passwords in the welcome email? — Yes, there is some.", ["Is there"]),
      ("___ any software for the new designers yet. I need to order the licences.", ["There isn’t", "There isn't", "There is no", "There's no", "There’s no"]),
      ("___ some chairs in the meeting room. Take two.", ["There are"])]
H["c"] = "Одна річ або те, що не рахуємо (software, information) → is. Багато (designers, desks, tablets) → are. Питання: Is there / Are there. Заперечення: isn’t / aren’t any."
s3 = (bsec("3 · Apply", "there is / there are") + ins("3", "A team lead and an office manager get ready for four new designers. Complete with <i>there is, there are, is there, are there, there isn’t</i> or <i>there aren’t</i>.",
      "Підготовка робочих місць для нових дизайнерів. Встав правильну форму. Велика літера на початку речення не важлива.") + gaps("c", K, G3, 130))

# 4 Apply — reply phrases, word order
O4 = [("for|Thank|enquiry|you|your", ["Thank you for your enquiry"]), ("attached|find|price|Please|our|list", ["Please find attached our price list"]),
      ("enquiry|In|your|response|to", ["In response to your enquiry", "In response to your enquiry,"]),
      ("us|have|Please|you|if|questions|contact|any", ["Please contact us if you have any questions"]),
      ("there|discount|Is|a|large|for|orders", ["Is there a discount for large orders"]),
      ("any|There|delivery|aren’t|charges", ["There aren’t any delivery charges", "There aren't any delivery charges"])]
H["d"] = "Фрази-шаблони з вправи 3B уроку. Питання починається з Is there…"
s4 = (bsec("4 · Apply", "Phrases for a reply") + ins("4", "Put the words in the correct order.", "Склади фразу. Крапку і знак питання можна не ставити.") + order_words("d", K, O4))

# 5 Analyse — which reply line is correct
A5 = [("Opening", ["Thank you for your enquiry.", "Thank you for you enquiry."], "Thank you for your enquiry."),
      ("Discount", ["There is some discounts for teams.", "There are some discounts for teams."], "There are some discounts for teams."),
      ("Delivery", ["There aren’t any delivery charges in the EU.", "There isn’t any delivery charges in the EU."], "There aren’t any delivery charges in the EU."),
      ("File", ["Please find attached a list of our pick-up points.", "Please find attach a list of our pick-up points."], "Please find attached a list of our pick-up points."),
      ("Question", ["Is there any time to change my order?", "There is any time to change my order?"], "Is there any time to change my order?"),
      ("Ending", ["Please contact us if you have any questions.", "Please contact with us if you have some questions."], "Please contact us if you have any questions.")]
H["e"] = "Перевір: your (не you), are + discounts, aren’t + charges, find attached, питання — Is there…, contact us (без with), any у питаннях."
s5 = (bsec("5 · Analyse", "Find the correct line") + ins("5", "A new support agent wrote two versions of each line. Choose the correct one.", "Новий співробітник підтримки написав по два варіанти. Обери правильний і подумай, що не так в іншому.") +
      "".join('<div class="row"><b>%d %s:</b><br>%s%s</div>' % (i + 1, t, radios("e_%d" % (i + 1), [(o, o) for o in opts]), fb("e_%d" % (i + 1))) for i, (t, opts, a) in enumerate(A5)) + ctl("e", "chkRad"))
for i, (_, _, a) in enumerate(A5): K["e_%d" % (i + 1)] = [a]

# 6 Create — reply in Slack Connect
task = ('<div class="chat"><div class="ch">💬 Slack Connect · #gearhub-orders · shared with GearHub</div>'
        '<div class="cm"><span class="who">Marco Bellini (Ops, Brightline Apps)</span><span class="tm">16:20</span><p>Hi GearHub team! We have two new designers on 12 January. '
        'We’d like to order 2 laptops and 2 monitors. Is there a delivery charge to Milan? Are there any discounts for small companies? And can we exchange a monitor if the size is wrong?</p></div></div>')
notes = ("📝 <b>Your notes (GearHub):</b> delivery free in the EU for orders of €200 and over (this order is about €4,000) · discount 8% only for 5 devices or more (this order = 4 devices) · "
         "exchange in 30 days, free of charge · attach: business price list")
CHK = ("✅ <b>Checklist:</b> greeting · <i>Thank you for your enquiry.</i> · an answer to <b>all three</b> questions · at least <b>three</b> sentences with <i>there is / there are / there isn’t / there aren’t</i> · "
       "<i>Please find attached …</i> · <i>Please contact us if …</i> · your name and company")
s6 = (bsec("6 · Create", "Your reply") + ins("6", "You work in GearHub Business Support. Reply to Marco in Slack Connect (6–8 sentences).",
      "Ти — підтримка GearHub. Дай відповідь Марко на всі три питання. Дані — у нотатках. Одне питання з відповіддю «ні» — скажи ввічливо і запропонуй інше.") +
      task + card(notes, "notes") + card(CHK) + ta("w", "Hi Marco, …", 190))

# 7 Your turn to speak
s7 = (bsec("7 · Your turn to speak") + ins("7", "Record a voice message (40–60 seconds) and send it to your teacher.", "Запиши голосове (40–60 секунд) і надішли вчительці в Telegram.") +
      card("🎙 <b>Situation:</b> A customer calls GearHub and asks: <i>“Is there a discount for big orders? Are there any delivery charges? Can I return a tablet?”</i><br>"
           "Answer all three questions. Start: <i>“Thank you for your call. Yes, there is…”</i> End: <i>“Please contact us if you have any questions.”</i>") +
      card("💡 Before you record: say it two times without recording. Use <b>there is / there are</b> at least three times. Speak slowly — it’s OK.") +
      '<div class="row">Did you send the voice message? %s</div>' % radios("v_done", [("yes", "Yes, I did"), ("not yet", "Not yet")]) +
      '<div style="margin-top:18px">%s</div>' % (SELF % "I can answer a customer’s enquiry about delivery, discounts and returns. How well can you do this now?"))

secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6), ("7", s7)]
SK = {"a": "vocabulary", "b": "reading", "c": "grammar:there is / there are", "d": "vocabulary", "e": "grammar:there is / there are"}
build(OUT, "2.3", "Email enquiries", "HOMEWORK", "Reply to a customer’s enquiry about delivery, discounts and returns — in writing and in a voice message.",
      "BP A2 2.3 Email enquiries · Homework", CODE, secs, K, H, VOC, VJS, SK, footer="Business Partner A2, Unit 2, lesson 2.3 — homework written for this course. ")
