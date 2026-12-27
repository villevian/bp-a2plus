"""A2 Business workshop 2: Planning a work party (book pp. 82–83 layout): Introduction 1 · Reading 2 (Carter-Villiers caterers, questions in
Anita Patterson's enquiry) · 3 write a reply · Speaking 4A–B (phone order, cost) · 5 roleplay (roles swapped).
Book texts kept (Benham Engineering, Emilia's 20th anniversary, Carter-Villiers). The caterer's answers (Student B, p. 119) are not in the
student's book pages here, so the teacher plays the caterer with the data in the Teacher's Book; the student gets them only for task 3.
Usage: python3 build_a2_2-5.py OUT.html [STUDENT_CODE]
"""
import sys
from u2kit import *
import vcard
from vocab_a2 import lesson
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
VOC, VJS = vcard.build(lesson("2.5")[1], ACC, ACC2, DARK, show_uk=True)
K, H = {}, {}

MAIL1 = ('<div class="mail"><div class="mh2"><b>Subject:</b> Emilia’s 20th Anniversary Party</div><div class="mb"><p>We’d like to celebrate Emilia’s twenty years with Benham Engineering. Can you organise a party for everyone? Here are the details:</p>'
         '<p>Date: Wednesday 14 March<br>Time: 12.00 to 14.00<br>Place: Conference room<br>Number of people: Sixty<br>Catering: a light buffet lunch with sandwiches, canapés, fruit and desserts</p>'
         '<p>Please arrange for a catering company to do the food service. We can buy the drinks. Can you also arrange the extra cleaning service with the cleaners after the party?</p><p>Best regards,</p></div></div>')
T1 = [("find a catering company", "yes"), ("buy the drinks", "no"), ("book a restaurant", "no"), ("arrange extra cleaning after the party", "yes"), ("order food for sixty people", "yes"), ("choose a date for the party", "no")]
for i, (_, a) in enumerate(T1): K["a_%d" % (i + 1)] = [a]
H["a"] = "Дата, час і місце вже є в листі. Напої купує компанія (We can buy the drinks)."
s1 = ('<div class="outc"><b>🎯 Workshop outcome:</b> you can make simple email enquiries and simple business arrangements on the phone and in person.'
      + ua("Після воркшопу ти зможеш написати простий запит, замовити послугу телефоном і перевірити деталі замовлення.") + '</div>' +
      bsec("Introduction") + ins("1", "You work in the human resources department at Benham Engineering. You receive this email. What do you need to do?",
      "Ти працюєш у відділі HR. Прочитай лист. Що тобі треба зробити? Yes — треба, No — не треба.") + MAIL1 +
      choose("a", K, [(t, ["yes", "no"], a) for t, a in T1]))

FLY = ('<div class="cat"><div><b>🥪 Sandwich platters — £16.50 per platter</b>Each platter serves six people. We provide a selection of sandwiches and baguettes on white and brown bread. Please select from the menu.</div>'
       '<div><b>🍤 Canapés — £9.95 per person</b>Please select from the menu.</div><div><b>🍰 Cake platters — £14.50</b></div><div><b>🍉 Cut fruit platter — £12.50</b></div></div>'
       '<p style="max-width:760px;font-size:15px">Please place your orders online before 1.30 p.m. for next-day deliveries. Minimum order is £30. If you have any questions, call 0938 965 0123 or email customerservice@carter-villiers.</p>')
M2 = ('<div class="mail"><div class="mh2"><b>To:</b> customerservice@carter-villiers · <b>From:</b> Anita Patterson · <b>Subject:</b> Enquiry about a catering order</div><div class="mb">'
      '<p>Dear Sir/Madam,</p><p>We would like to order food for lunch at Benham Engineering on Wednesday 14 March and I have some questions. Firstly, (1) a___ t___ any sandwiches for vegetarians? I couldn’t find any on the website.</p>'
      '<p>The selection of canapés is very good. (2) H___ m___ canapés are there per person? We also want to order cake and cut fruit platters. (3) H___ m___ people does each platter serve? '
      'Finally, (4) h___ m___ does delivery cost and (5) i___ t___ a discount for large orders? We want to order food for sixty people.</p><p>Regards,<br>Anita Patterson<br>Human Resources Assistant, Benham Engineering</p></div></div>')
Q2 = [("(1) ___ any sandwiches for vegetarians? <small>(a… t…)</small>", ["are there"]), ("(2) ___ canapés are there per person? <small>(H… m…)</small>", ["How many"]),
      ("(3) ___ people does each platter serve? <small>(H… m…)</small>", ["How many"]), ("(4) ___ does delivery cost? <small>(h… m…)</small>", ["how much"]),
      ("(5) ___ a discount for large orders? <small>(i… t…)</small>", ["is there"])]
H["b"] = "Подивись на стрілки біля флаєра: vegetarian options? number of canapés? number of people? cost of delivery? discount? Перші літери вже дані."
s2 = (bsec("Reading") + ins("2", "Look at the information from a catering company and complete the questions in the email.", "Подивись флаєр кейтерингу і доповни питання в листі (по 2 слова, перші літери підказані).") +
      '<div style="font-family:Georgia,serif;font-size:22px;color:#2f6b3a;margin:8px 0">Carter-Villiers <span style="font-size:15px;letter-spacing:2px">CATERERS</span></div>' + FLY + M2 + gaps("b", K, Q2, 130, num=False))

NOTES3 = card("📝 <b>Carter-Villiers — answers for Anita</b> (from the manager): yes, vegetarian sandwiches — choose them on the menu (code V) · six canapés per person · "
              "each platter serves six people · delivery £15, free for orders over £300 · 5% discount for orders over £500 · price list attached", "notes")
CHK3 = ("✅ <b>Checklist:</b> <i>Dear Ms Patterson,</i> · <i>Thank you for your enquiry.</i> · answers to all five questions · <i>there is / there are</i> at least twice · "
        "<i>Please find attached …</i> · <i>Please contact us if …</i> · <i>Regards,</i> + name")
s3 = (bsec("Writing") + ins("3", "Write a reply to the email in Exercise 2. You work for Carter-Villiers.", "Ти — Carter-Villiers. Напиши відповідь Аніті на всі 5 питань (дані — у нотатках).") +
      NOTES3 + card(CHK3) + ta("w3", "Dear Ms Patterson, …", 170))

ORDER = card("<b>BENHAM ENGINEERING</b><br><i>Lunch order for 14 March</i><br>Order details:<ul><li>Selection of canapés for sixty people</li>"
             "<li>Ten sandwich platters: five meat, three fish, two vegetarian</li><li>Ten cake platters</li><li>Eight cut fruit platters</li></ul>Delivery time: 11.30 a.m.<br>Total cost with five percent discount? ____", "notes")
K["c_1"] = ["956.65", "£956.65", "956,65", "£956,65"]
H["c"] = "Канапе: 60 × £9.95. Сендвічі: 10 × £16.50. Торти: 10 × £14.50. Фрукти: 8 × £12.50. Разом мінус 5%. Доставка безкоштовна (понад £300)."
s4 = (bsec("Speaking") + ins("4A", "You are Anita Patterson from Benham Engineering. Read the information and phone Carter-Villiers caterers to order food for the party. Your teacher is the caterer. Write the cost of the order in your notes.",
      "Ти — Аніта. Подзвони в кейтеринг (вчителька) і зроби замовлення. Запиши загальну вартість зі знижкою 5%.") + ORDER +
      card("💬 <i>Hello, this is Anita Patterson from Benham Engineering. I’d like to place an order for 14 March. · Is there a … ? · How much is that in total? · Can you deliver at 11.30?</i>") +
      '<div class="row">Total cost (£): %s%s</div>' % (inp("c_1", 120, "£"), fb("c_1")) + ctl("c") +
      ins("B", "Compare your information. Are all the details of the order correct?", "Звір із вчителькою: усі деталі замовлення правильні? Якщо ні — виправ: Sorry, it’s three fish platters, not two."))

ROLE5 = ('<div class="role r1"><b>Now you are Carter-Villiers customer service.</b> Your teacher is a new client (an IT company, a team lunch). Answer the phone, take the order and write it down. '
         'Use the flyer prices. Delivery £15, free over £300 · 5% discount over £500 · no deliveries on Sunday.</div>' +
         '<table class="tbl"><tr><th>Order form</th><th></th></tr>' + "".join('<tr><td>%s</td><td>%s</td></tr>' % (f, inp("o_%d" % i, 260)) for i, f in enumerate(
             ["Company / name", "Date and time of delivery", "Number of people", "Canapés", "Sandwich platters (meat / fish / vegetarian)", "Cake / fruit platters", "Total cost"])) + '</table>')
s5 = (bsec("Speaking") + ins("5", "Work in pairs. Swap roles: take an order on the phone.", "Міняємось ролями: тепер ти приймаєш замовлення по телефону і заповнюєш форму. Перепитуй: Can you repeat that, please?") +
      ROLE5 + '<div style="margin-top:18px">%s</div>' % (SELF % "I can write a simple enquiry and make a simple arrangement on the phone. How well can you do this now?"))

secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5)]
build(OUT, "2.5", "Business workshop 2: Planning a work party", "WORKSHOP", "Learners can make simple email enquiries and simple business arrangements on the phone and in person.",
      "BP A2 2.5 Planning a work party · Lesson", CODE, secs, K, H, VOC, VJS, {"a": "reading", "b": "grammar:there is / there are", "c": "listening"},
      footer="Business Partner A2, Business workshop 2 (texts as in the book) © Pearson 2020. ")
