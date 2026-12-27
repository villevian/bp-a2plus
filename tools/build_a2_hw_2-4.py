"""A2 2.4 Making agreements — homework (Bloom ascending, ends with speaking). The video may be re-watched (it is the book's, no added listening).
Context: an IT office books services (cleaning, laptop set-up). No ready answers for open tasks. No student names.
Usage: python3 build_a2_hw_2-4.py OUT.html [STUDENT_CODE]
"""
import sys
from u2kit import *
import vcard
from vocab_a2 import lesson
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
VOC, VJS = vcard.build(lesson("2.4")[1], ACC, ACC2, DARK, show_uk=True)
K, H = {}, {}

C1 = [("empty the", "bins"), ("clean the", "desks"), ("vacuum the", "carpet"), ("wash the coffee", "cups"), ("send an", "invoice"), ("provide cleaning", "products")]
ORD = [2, 4, 0, 5, 1, 3]
H["a"] = "Згадай відео: empty the bins, vacuum the carpet, send an invoice."
s1 = (bsec("1 · Remember", "Collocations") + ins("1", "Match the beginnings (1–6) with the endings (A–F).", "З’єднай початок і кінець фрази.") +
      match2("a", K, C1, ORD, ("Verb", "Noun"), "A–F"))

TXT = ('<div class="mail"><div class="mh2"><b>From:</b> Daniel Osei, SetupPro · <b>To:</b> Office Manager, Kite Labs · <b>Subject:</b> Our agreement</div><div class="mb">'
       '<p>Hello,</p><p>Thank you for the meeting today. Here is our agreement. Our technician can set up your six new laptops next Wednesday. He can come at 10 a.m., after you start work. '
       'He needs about one hour for each laptop, so six hours in total. He can install the software, set up email accounts and connect the monitors. He can’t set up the printers — that is a different service.</p>'
       '<p>The price is £45 per laptop (£270). The price doesn’t include cables. We send an invoice at the end of the month.</p><p>Best regards,<br>Daniel</p></div></div>')
T2 = [("The technician comes next Wednesday.", "T"), ("He comes before the team starts work.", "F"), ("He needs six hours.", "T"),
      ("He can set up the printers.", "F"), ("The total price is £270.", "T"), ("The price includes cables.", "F")]
for i, (_, a) in enumerate(T2): K["b_%d" % (i + 1)] = [a]
H["b"] = "Читай уважно: after you start work, can’t set up the printers, doesn’t include cables."
s2 = (bsec("2 · Understand", "Reading") + ins("2", "Read the email. True (T) or false (F)?", "Прочитай лист-підтвердження домовленості. Правда чи ні?") + TXT + choose("b", K, [(q, ["T", "F"], a) for q, a in T2]))

Q3 = [("What do you ___ the technician to do, exactly?", ["want"]), ("How ___ laptops do you have?", ["many"]), ("How ___ time does he need?", ["much"]),
      ("___ the price include cables? — No, it doesn’t.", ["Does"]), ("How ___ next Tuesday? — That’s fine.", ["about"]), ("___ he come before 9 a.m.? — Sorry, he can’t.", ["Can"]),
      ("When ___ your team start? — On Monday.", ["can"]), ("___ there a place for the boxes? — Yes, there’s a room on the first floor.", ["Is"])]
H["c"] = "Фрази зі Speaking box: What do you want…? · How many / How much…? · Does the price include…? · How about…? · Can…? · Is there a place…?"
s3 = (bsec("3 · Apply", "Making agreements") + ins("3", "Complete the questions with one word.", "Встав одне слово в кожне питання.") + gaps("c", K, Q3, 100))

S4 = [("What time do you want the cleaner to come?", "S"), ("How much is that for fifteen hours a week?", "C"), ("Is there a place for the cleaning products?", "S"),
      ("Does the price include delivery?", "C"), ("How many days do you need the catering service?", "S"), ("When can your team start?", "C"), ("Can you provide the plates?", "C")]
for i, (_, a) in enumerate(S4): K["d_%d" % (i + 1)] = [a]
H["d"] = "Клієнт питає про ціну, старт і що компанія може дати. Компанія питає клієнта: що, коли, скільки днів, де місце."
s4 = (bsec("4 · Analyse", "Who asks?") + ins("4", "Who asks the question: the service company (S) or the client (C)?", "Хто питає: компанія, що надає послугу (S), чи клієнт (C)?") +
      choose("d", K, [(q, ["S", "C"], a) for q, a in S4]))

task = card("📌 <b>Situation:</b> You are the office manager at Kite Labs. Yesterday you agreed a cleaning service with “SparkClean”: "
            "Monday to Friday · before 9 a.m. · 2 hours a day · clean the desks, empty the bins, vacuum the carpet · £220 a week + £8 for cleaning products · start next Monday · cleaning products in the cupboard in the kitchen.")
CHK = ("✅ <b>Checklist:</b> greeting · <i>Thank you for…</i> · days and hours · three jobs · price (does it include cleaning products?) · start date · where the cleaning products are · a polite ending")
s5 = (bsec("5 · Create", "Confirm the agreement") + ins("5", "Write a Slack message to your team about the new cleaning service (6–8 sentences).",
      "Напиши повідомлення в Slack своїй команді: що домовились із клінінговою компанією. Використай дані з картки.") + task + card(CHK) +
      ta("w", "Hi team! Good news: …", 180))

s6 = (bsec("6 · Your turn to speak") + ins("6", "Record a voice message (40–60 seconds) and send it to your teacher.", "Запиши голосове 40–60 секунд і надішли вчительці.") +
      card("🎙 You call a company that sets up laptops. Your studio has <b>three new designers</b>. Ask four questions: what they can do, how much time they need, the price (does it include cables?), when they can start. "
           "Then say yes: <i>OK, we can agree to that.</i>") +
      card("💡 Say it two times before you record. Use <i>How about…? Can you…? Does the price include…?</i>") +
      '<div class="row">Did you send the voice message? %s</div>' % radios("v_done", [("yes", "Yes, I did"), ("not yet", "Not yet")]) +
      '<div style="margin-top:18px">%s</div>' % (SELF % "I can agree on a service: tasks, days, time, price and start date."))

secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6)]
build(OUT, "2.4", "Making agreements", "HOMEWORK", "Ask about a service, answer a client’s questions and confirm an agreement.", "BP A2 2.4 Making agreements · Homework",
      CODE, secs, K, H, VOC, VJS, {"a": "vocabulary", "b": "reading", "c": "vocabulary", "d": "vocabulary"},
      footer="Business Partner A2, Unit 2, lesson 2.4 — homework written for this course. ")
