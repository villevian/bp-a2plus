"""A2 2.3 Email enquiries — the coursebook lesson one to one (pp. 22–23: Lead-in 1A–B · Reading 2 · 3A–B · Communicative grammar 4 ·
5A–B with audio 2.03 · Writing 6), in two versions:
  Updated (book.html) — same exercises, texts moved to a tech retailer's business support (FAQ page, support tickets, a chat reply):
    an IT studio hires four new designers and orders monitors and drawing tablets.
  Classic (book-classic.html) — the book texts (Orders and returns FAQs, Ms Mayer / Mr Weber, Liudvika Kuliešienė's email).
Exercise 4 and 5A are the book's in both versions (5A is the audio). Keys from the book. No student names in texts.
Usage: python3 build_a2_2-3_book.py OUTDIR [STUDENT_CODE] -> OUTDIR/book.html + OUTDIR/book-classic.html
"""
import sys, os
from u2kit import *
import vcard
from vocab_a2 import lesson
OUTD = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
G = lesson("2.3")[1]
VOC, VJS = vcard.build(G, ACC, ACC2, DARK, show_uk=True)


def make(classic):
    K, H = {}, {}
    ver = ('<div class="ver"><a href="book.html"%s>Updated · tech support chat</a><a href="book-classic.html"%s>Classic · email (as in the book)</a></div>'
           % ("" if classic else ' class="on"', ' class="on"' if classic else ""))
    # 1 Lead-in
    P1 = [("exchange", "get something different for something you buy and don’t want"), ("purchases", "things you buy"),
          ("refund", "get money back for something you buy but don’t want"), ("return", "take or send back something you buy in a shop or online")]
    ORD1 = [1, 3, 0, 2]   # a things you buy, b take or send back, c get something different, d get money back
    H["a"] = "<i>purchase</i> — те, що купуєш. <i>refund</i> — гроші назад. <i>exchange</i> — обмін на інше. <i>return</i> — віддати назад."
    q1b = ("<ol><li>Do you sometimes return things you buy in shops or online?</li><li>Do you prefer to exchange your purchases or get a refund?</li></ol>" if classic else
           "<ol><li>Do you sometimes return things you buy in shops or online? What was it — headphones, a phone case, a monitor?</li>"
           "<li>Do you prefer to exchange your purchases or get a refund? Why?</li><li>At work, who orders laptops and monitors for new people in your team?</li></ol>")
    s1 = (ver + '<div class="outc"><b>🎯 Lesson outcome:</b> you can write a short reply to a customer’s enquiry'
          + (" by email." if classic else " — in a support chat, a ticket or an email.") +
          ua("Після уроку ти зможеш коротко і ввічливо відповісти клієнту на запит (питання) письмово.") + '</div>'
          + bsec("Lead-in") + ins("1A", "Match the words (1–4) with the definitions (a–d). Write the letter.", "Впиши літеру визначення біля кожного слова.")
          + match2("a", K, P1, ORD1, ("Words", "Definitions"), "a–d").replace(">A<", ">a<").replace(">B<", ">b<").replace(">C<", ">c<").replace(">D<", ">d<")
          + ins("B", "Discuss the questions.", "Поговоримо: відповідай повними реченнями.") + card("💬 " + q1b))
    for k in list(K):
        K[k] = [K[k][0], K[k][0].lower()]
    # 2 Reading — FAQ
    if classic:
        head = "Orders and returns FAQs"
        F = ["Delivery is free of charge in the EU for orders of €50 and over. There is a charge for orders under €50. Click here for delivery charges.",
             "Yes, there are some discounts. Please contact Customer Services for information.",
             "Yes, there is some time to change or cancel your order before delivery. Please contact Customer Services as soon as possible.",
             "Yes, you have thirty days to return your online purchases free of charge. There are two easy ways you can return your order. Click here for details."]
    else:
        head = "GearHub Business · Orders and returns FAQs"
        F = ["Delivery is free of charge in the EU for orders of €200 and over. There is a charge for orders under €200. Click here for delivery charges.",
             "Yes, there are some discounts for teams. Please contact our Business Team for information.",
             "Yes, there is some time to change or cancel your order before we send it. Please write to Support in the chat as soon as possible.",
             "Yes, you have thirty days to return your online purchases free of charge. There are two easy ways you can return your order. Click here for details."]
    QS = [("Are there any discounts for large orders?", "2"), ("Can I exchange or cancel my order?", "3"), ("Can I return my order?", "4"), ("Is there a delivery charge?", "1")]
    for i, (_, a) in enumerate(QS): K["b_%d" % (i + 1)] = [a]
    H["b"] = "Шукай ключові слова: <i>delivery → charge</i>, <i>discounts</i>, <i>change or cancel</i>, <i>return … thirty days</i>."
    page2 = '<div class="faq"><div class="fh">%s</div>%s</div>' % (head, "".join('<div class="fq"><span class="qn">%d</span> ______________ ?<p>%s</p></div>' % (i + 1, t) for i, t in enumerate(F)))
    s2 = (bsec("Reading") + ins("2", ("Read a company’s Frequently Asked Questions (FAQs) about orders." if classic else
          "Read the FAQ page of GearHub, an online shop for laptops, monitors and tablets.") + " Match the questions with the correct section (1–4) on the webpage.",
          "Прочитай сторінку FAQ (часті питання). Питання зникли: до якого розділу 1–4 підходить кожне питання? Впиши номер.") + page2 +
          "".join('<div class="row">%s %s%s</div>' % (inp("b_%d" % (i + 1), 46, "1–4"), q, fb("b_%d" % (i + 1))) for i, (q, _) in enumerate(QS)) + ctl("b"))
    # 3A/B — the replies
    PH = ["In response to your enquiry,", "Please find attached", "Please contact us", "Thank you for your enquiry."]
    if classic:
        r1 = ('<div class="mail"><div class="mh2"><b>To:</b> Ms Mayer · <b>Subject:</b> Re: Returning my order</div><div class="mb"><p>Dear Ms Mayer,</p>'
              '<p>(1) ____ there are two ways you can return your order. You can go to one of our stores and they can exchange the goods or refund your money. '
              '(2) ____ a list of our stores. We can also collect the goods from your home address free of charge. Please click on this link to complete the return form.</p>'
              '<p>(3) ____ if you have any questions.</p><p>Regards,</p></div></div>')
        r2 = ('<div class="mail"><div class="mh2"><b>To:</b> Mr Weber · <b>Subject:</b> Re: Delivery</div><div class="mb"><p>Dear Mr Weber,</p>'
              '<p>(4) ____ There aren’t any delivery charges in the EU for orders over €50. There is a charge for orders €50 and under. Standard delivery costs €4.50 and express delivery costs €6.50.</p>'
              '<p>Please contact us if you have any questions.</p><p>Regards,</p></div></div>')
    else:
        r1 = ('<div class="chat"><div class="ch">🎫 GearHub Support · Ticket #48213 · “Return a drawing tablet” · Hannah Mayer, Studio Nord</div>'
              '<div class="cm me"><span class="who">Ola (GearHub Support)</span><span class="tm">10:42</span><p>Dear Ms Mayer,</p>'
              '<p>(1) ____ there are two ways you can return your tablet. You can take it to a GearHub pick-up point and they can exchange it or refund your money. '
              '(2) ____ a map of our pick-up points in Berlin. We can also collect the tablet from your office free of charge. Please click on this link to book a courier.</p>'
              '<p>(3) ____ if you have any questions.</p><p>Regards, Ola</p></div></div>')
        r2 = ('<div class="chat"><div class="ch">💬 GearHub · Website chat · Jonas Weber, Weber &amp; Kim Apps</div>'
              '<div class="cm me"><span class="who">Ola (GearHub Support)</span><span class="tm">11:05</span><p>Dear Mr Weber,</p>'
              '<p>(4) ____ There aren’t any delivery charges in the EU for orders of €200 and over. There is a charge for orders under €200. Standard delivery costs €9.90 and express delivery (next day) costs €14.90.</p>'
              '<p>Please contact us if you have any questions.</p><p>Regards, Ola</p></div></div>')
    K["c_1"] = ["4"]; K["c_2"] = ["1"]
    H["c"] = "Перша відповідь — про повернення (return), друга — про доставку (delivery charges)."
    s3 = (bsec("Reading") + ins("3A", "Read the replies to two customers’ enquiries. Which FAQ (1–4) does each enquiry refer to?",
          "Прочитай дві відповіді клієнтам. Про яке питання з FAQ (1–4) питав кожен клієнт? Пропуски поки не заповнюй.") + r1 + r2 +
          '<div class="row">Reply to %s → FAQ %s%s</div>' % ("Ms Mayer", radios("c_1", [(x, x) for x in "1234"]), fb("c_1")) +
          '<div class="row">Reply to %s → FAQ %s%s</div>' % ("Mr Weber", radios("c_2", [(x, x) for x in "1234"]), fb("c_2")) + ctl("c", "chkRad"))
    KEY3 = [PH[0], PH[1], PH[2], PH[3]]
    for i, a in enumerate(KEY3): K["d_%d" % (i + 1)] = [a]
    H["d"] = "(1) починає речення і має кому. (2) + список / мапа — це файл. (3) + if you have any questions. (4) — окреме речення-подяка на початку."
    s4 = (bsec("Reading") + ins("3B", "Complete the replies with the phrases below.", "Обери фразу для кожного пропуску (1–4). Кожна фраза — один раз.") +
          card(" · ".join("<b>%s</b>" % p for p in PH)) + r1 + r2 +
          "".join('<div class="row">(%d) %s%s</div>' % (i + 1, radios("d_%d" % (i + 1), [(p, p) for p in PH]), fb("d_%d" % (i + 1))) for i in range(4)) + ctl("d", "chkRad"))
    # 4 Grammar — book items
    GB = ('<div class="gbox"><div class="gh">SAYING SOMETHING EXISTS</div><table>'
          '<tr><th>+</th><td><b>There is (There’s)</b> a delivery charge.<br><b>There is (There’s) some</b> time to change your order.<br><b>There are some</b> discounts on large orders.</td></tr>'
          '<tr><th>−</th><td><b>There is not (isn’t)</b> a store near me.<br><b>There are not (aren’t) any</b> delivery charges within the EU.<br><b>There is not (isn’t) any</b> information on the website.</td></tr>'
          '<tr><th>?</th><td><b>Is there</b> a discount for a large order? — Yes, there is. / No, there isn’t.<br><b>Are there any</b> deliveries at the weekend? — Yes, there are. / No, there aren’t.<br>'
          '<b>Is there any</b> time to cancel my order? — Yes, there is. / No, there isn’t.</td></tr></table></div>')
    RU = rule("Відкрий: як це працює українською", "<ul><li><b>there is</b> + одна річ (<i>a problem</i>) або те, що не рахуємо (<i>some food, some time, information</i>).</li>"
              "<li><b>there are</b> + багато (<i>some problems, two ways</i>).</li><li>У запереченнях і питаннях — <b>any</b>: <i>There aren’t any discounts. Is there any space?</i></li>"
              "<li>Українське «є / немає» → <i>There is … / There isn’t …</i>. Не кажемо <s>Is a discount</s>.</li></ul>")
    G4 = [("There ___ some problems in the warehouse.", ["is", "are"], "are"), ("There ___ a problem with your order.", ["is", "are"], "is"),
          ("There ___ some products that you can’t return.", ["is", "are"], "are"), ("There ___ some food in this order.", ["is", "are"], "is"),
          ("There isn’t ___ information on the website.", ["any", "some"], "any"), ("There aren’t ___ discounts on orders.", ["any", "some"], "any"),
          ("There ___ any white boxes in stock.", ["isn’t", "aren’t"], "aren’t"), ("There ___ any space in the truck.", ["isn’t", "aren’t"], "isn’t")]
    H["e"] = "Дивись на слово після пропуску: <i>problems, products, boxes</i> — багато → are / aren’t. <i>food, information, space</i> — не рахуємо → is / isn’t. У запереченні — any."
    s5 = (bsec("Communicative grammar", "Saying something exists") + GB + RU + ins("4", "Choose the correct option to complete the sentences.", "Обери правильний варіант.") +
          choose("e", K, [(s.replace("___", "____"), o, a) for s, o, a in G4]))
    # 5A dialogues (audio 2.03)
    D5 = [("A: ___ any photocopy paper in the office?", ["Is there"]), ("B: Yes, ___ some pink A4 paper. Here you are.", ["there’s", "there is", "there's"]),
          ("A: No, I need white paper. ___ any white paper?", ["Is there"]), ("B: Sorry! No, ___. I’ll order some now.", ["there isn’t", "there isn't", "there is not"]),
          ("C: Three new employees start work today. ___ any desks and computer chairs for them?", ["Are there"]),
          ("D: Yes, ___ some new furniture in the warehouse.", ["there’s", "there is", "there's"]),
          ("C: ___ any office equipment for them?", ["Is there"]), ("D: No, ___. What exactly do they need?", ["there isn’t", "there isn't", "there is not"])]
    H["f"] = "Питання — Is there / Are there на початку. Furniture, paper, equipment — не рахуємо → is. Desks and chairs — багато → are."
    pers = ("" if classic else card("🧑‍💻 <b>Now your office:</b> Four new designers start work on Monday. Ask and answer about them: "
            "<i>Are there any desks for them? Is there a monitor for each designer? Are there any drawing tablets? Is there any software for them?</i>"))
    s6 = (bsec("Communicative grammar") + ins("5A", "Complete the two dialogues with the correct form of <i>there is/isn’t</i> or <i>there are/aren’t</i>. Listen and check your answers.",
          "Заповни діалоги, потім послухай аудіо 2.03 і перевір.") + gaps("f", K, D5, 120, num=True) + aud("../audio/2-03.mp3", "2.03", None, "Two dialogues") +
          ins("B", "In pairs, practise the dialogues.", "Читаємо діалоги в ролях, потім міняємось.") + pers)
    # 6 Writing
    if classic:
        task = ('<div class="mail"><div class="mh2"><b>From:</b> Liudvika Kuliešienė · <b>To:</b> Customer Services · <b>Subject:</b> Prices and discounts for large orders</div>'
                '<div class="mb"><p>I’d like to place a large order for photocopy paper. I can’t find any prices on the website. Is there a discount for a large order? Are there any delivery charges?</p>'
                '<p>Regards,<br>Liudvika Kuliešienė</p></div></div>')
        notes = "Use the FAQ in Exercise 2: discounts → contact Customer Services; delivery free in the EU for orders of €50 and over. Attach a price list."
        model = ("<p>Dear Ms Kuliešienė,</p><p>Thank you for your enquiry. Please find attached our price list for photocopy paper. In response to your enquiry, there are some discounts for large orders. "
                 "Please contact Customer Services for information. There aren’t any delivery charges in the EU for orders of €50 and over. There is a charge for orders under €50.</p>"
                 "<p>Please contact us if you have any questions.</p><p>Regards,<br>(your name), Customer Services</p>")
        intro = "Look at an email from another customer. Write a response to her enquiry. Use phrases from Exercise 3B to help you."
    else:
        task = ('<div class="chat"><div class="ch">💬 GearHub Business · chat · Liudvika Kuliešienė, Office Manager, Linas Studio (Vilnius)</div>'
                '<div class="cm"><span class="who">Liudvika Kuliešienė</span><span class="tm">09:15</span><p>Hi! We have four new designers. They start in January. '
                'I’d like to order 4 monitors (27") and 4 drawing tablets. I can’t find business prices on the website. Is there a discount for a large order? Are there any delivery charges to Lithuania?</p></div></div>')
        notes = "Your notes (GearHub): business price list → attach it; a discount of 8% for teams that order 5 devices or more (8 devices → yes!); delivery free in the EU for orders of €200 and over."
        model = ("<p>Dear Ms Kuliešienė,</p><p>Thank you for your enquiry. Please find attached our business price list. In response to your enquiry, there is a discount of 8% for teams that order five devices or more, "
                 "so there is a discount for your order of eight devices. There aren’t any delivery charges to Lithuania for orders of €200 and over.</p>"
                 "<p>Please contact us if you have any questions.</p><p>Regards,<br>(your name), GearHub Business Support</p>")
        intro = "A customer writes in the GearHub chat. Write a response to her enquiry (5–6 sentences). Use phrases from Exercise 3B to help you."
    s7 = (bsec("Writing") + ins("6", intro, "Напиши відповідь: привітання → подяка за запит → відповідь на кожне питання (there is / there are) → файл у вкладенні → «Please contact us…» → підпис.") + task +
          card("📝 " + notes, "notes") + card("Exercise 3B: <b>Thank you for your enquiry.</b> · <b>In response to your enquiry, …</b> · <b>Please find attached …</b> · <b>Please contact us …</b>") +
          ta("w", "Dear Ms Kuliešienė, …", 170) + model_box("m6", model) +
          '<div style="margin-top:18px">%s</div>' % (SELF % "I can write a short reply to a customer’s enquiry. How well can you do this now?"))
    secs = [("1", s1), ("2", s2), ("3A", s3), ("3B", s4), ("4", s5), ("5", s6), ("6", s7)]
    SK = {"a": "vocabulary", "b": "reading", "c": "reading", "d": "vocabulary", "e": "grammar:there is / there are", "f": "grammar:there is / there are"}
    name = "book-classic.html" if classic else "book.html"
    build(os.path.join(OUTD, name), "2.3", "Email enquiries", "LESSON · " + ("CLASSIC" if classic else "UPDATED"),
          "Learners can write a short email responding to an enquiry.", "BP A2 2.3 Email enquiries · Lesson (book%s)" % (", classic" if classic else ""),
          CODE, secs, K, H, VOC, VJS, SK, footer="Business Partner A2, Unit 2, lesson 2.3 · audio 2.03 © Pearson 2020. " + ("Book texts." if classic else "Texts updated for a tech-retail context."))


make(False); make(True)
