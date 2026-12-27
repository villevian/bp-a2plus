"""A2 2.4 Work skills: Making agreements — the video lesson as in the book (pp. 24–25): Lead-in 1 · Video 2.4.1 (2, 3, 4) ·
Speaking box · 5 roleplay · 6 flowchart roleplay. The video stays the book's (Izabela Nowak and Robert Harris, a cleaning service).
Roleplays: 5 is moved to IT — a laptop set-up service for new employees (same language: tasks, days, hours, price, start date);
6 is the book's catering-for-an-office-party flowchart. The teacher has the other role card in the Teacher's Book.
Usage: python3 build_a2_2-4.py OUT.html [STUDENT_CODE]
"""
import sys
from u2kit import *
import vcard
from vocab_a2 import lesson
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
VOC, VJS = vcard.build(lesson("2.4")[1], ACC, ACC2, DARK, show_uk=True)
VID = "1doMAWSEJnx-n6VHO1zXB2F9_tpepMLZ4"
K, H = {}, {}

s1 = ('<div class="outc"><b>🎯 Lesson outcome:</b> you can make a simple business agreement: ask about a service, answer a client’s questions, say yes or no and agree on the price and the start date.'
      + ua("Після уроку ти зможеш домовитися про послугу: розпитати, відповісти на питання клієнта, погодитися або відмовити, узгодити ціну і дату початку.") + '</div>' +
      bsec("Lead-in") + ins("1", "Look at the phrases. Do you have a cleaning service at work? Is your office clean or untidy? What do cleaners do?", "Поговоримо: хто прибирає у вас в офісі? Що саме робить прибиральник?") +
      card('<div class="words"><span>🧽 clean the desks</span><span>🗑 empty the bins</span><span>🧹 clean the floor</span><span>🌀 vacuum the carpet</span><span>☕ wash the cups</span></div>') +
      card("💬 <ol><li>Who cleans your office? How often?</li><li>Do you work from home? Who cleans your home office? 🙂</li><li>Which job do you never want to do: empty the bins or wash the cups?</li></ol>"))

TOP = [("cost", "5"), ("working days", "3"), ("cleaning tasks", "2"), ("description of the office", "1"), ("working hours", "4")]
for i, (_, a) in enumerate(TOP): K["a_%d" % (i + 1)] = [a]
H["a"] = "Спочатку Роберт перевіряє, які кімнати є в офісі; ціна — в самому кінці."
s2 = (bsec("Video", "2.4.1 Agreeing contract details") + ins("2", "Izabela, the office manager, meets Robert from a cleaning company. Watch the video and put the topics in the order they talk about them (1–5).",
      "Ізабела (офіс-менеджерка) домовляється з Робертом про прибирання. Подивись відео і пронумеруй теми 1–5 у тому порядку, як вони про них говорять.") +
      video(VID, "2.4.1", "Izabela Nowak and Robert Harris") + "".join('<div class="row">%s %s%s</div>' % (inp("a_%d" % (i + 1), 46, "1–5"), t, fb("a_%d" % (i + 1))) for i, (t, _) in enumerate(TOP)) + ctl("a"))

N3 = ("<b>ROBERT’S CLEANING SERVICES</b><br><b>Places to clean:</b> reception area, one big office, two (1) ___, a staff kitchen on the first floor; one big office, four individual (2) ___ on the second floor; two staff toilets (one on each floor) and the stairs.<br>"
      "<b>Jobs to do:</b> clean the desks; empty the bins and (3) ___, clean the toilets, the kitchen area and wash the coffee cups.<br><b>Days of work:</b> (4) ___<br><b>Hours of work:</b> before (5) ___ a.m.<br>"
      "<b>Total hours of contract:</b> (6) ___ (per day), (7) ___ (per week).<br><b>Agreed price:</b> £(8) ___ including charge for the cleaning products.<br><b>Cleaning equipment</b> in the cupboard in the (9) ___.")
A3 = [["meeting rooms"], ["offices"], ["clean the floors", "clean the floor"], ["Monday to Friday", "Monday-Friday", "five days", "5 days", "Monday – Friday"],
      ["8.30", "8:30", "half past eight"], ["three hours", "3 hours", "3"], ["fifteen hours", "15 hours", "15"], ["310", "310 a week", "310 per week"], ["kitchen", "the kitchen"]]
parts = N3.split("___")
h3 = parts[0]
for j in range(1, len(parts)):
    K["b_%d" % j] = A3[j - 1]; h3 += inp("b_%d" % j, 120) + fb("b_%d" % j) + parts[j]
H["b"] = "Слухай числа: 8.30, три години на день, п’ятнадцять на тиждень, £300 + £10 за засоби."
s3 = (bsec("Video") + ins("3", "Watch the video again and complete Robert’s notes with a word, number or phrase.", "Подивись ще раз і доповни нотатки Роберта словом, числом або фразою.") +
      video(VID, "2.4.1") + '<div class="notes">%s</div>' % h3 + ctl("b"))

P4 = [("What do you want the cleaner to do, exactly?", "Clean the desks, empty the bins and clean the floors."), ("Can the cleaner wash the coffee cups?", "Yes, of course."),
      ("Do you want us to clean the windows?", "No, we have a specialist company to clean the windows."), ("How many cleaners are there?", "It’s usually one cleaner for an office this size."),
      ("How much time does the cleaner need?", "About three hours a day."), ("Does the price include cleaning products?", "No, it doesn’t. There’s a small charge for those."),
      ("How much is that?", "It’s ten pounds a week."), ("When can the cleaner start?", "How about next Monday?")]
ORD4 = [3, 4, 7, 1, 2, 0, 5, 6]   # a=4 one cleaner, b=5 three hours, c=8 next Monday, d=2 yes of course, e=3 windows, f=1 desks, g=6 no it doesn't, h=7 ten pounds
H["c"] = "Питання «How much time» → відповідь з годинами; «How much is that» → ціна; «When» → день."
s4 = (bsec("Video") + ins("4", "Match the questions with the answers. Watch the video again and check your answers.", "З’єднай питання з відповідями, потім перевір по відео.") +
      match2("c", K, P4, ORD4, ("Questions", "Answers")).replace('placeholder="A–H"', 'placeholder="a–h"'))
for k in [x for x in K if x.startswith("c_")]: K[k] = [K[k][0], K[k][0].lower()]

BOX = ('<div class="gbox"><div class="gh">MAKING AGREEMENTS</div><table>'
       '<tr><th>Asking about the company’s service</th><td>How many [workers / chefs] are there?<br>How about [coming] [before / after] [8 o’clock / we start work]?<br>Can [you / your team] do that?<br>'
       'How much time do you need?<br>Can [you / your team] provide the [materials / plates / cleaning products]?<br>How much is that [for fifteen / twenty hours a week]?<br>'
       'Does the price include [materials / cleaning products / delivery]?<br>When can [you / your team] start?</td></tr>'
       '<tr><th>Asking the client questions</th><td>What do you want [the cleaner / us] to do (exactly)?<br>How many [days / hours] do you need the [cleaning / catering] service?<br>'
       'What time do you want the [cleaner / chef] to come?<br>Is there a place for the [cleaning products / materials]?<br>How about [on Monday / on the 14th]?</td></tr>'
       '<tr><th>Saying yes / no</th><td>Yes, we can. / Yes, it does. / Yes, that’s fine. / Yes, of course. / OK, we can agree to that.<br>No, we can’t. (I’m sorry.) / No, it doesn’t. / I’m afraid that’s not possible.</td></tr></table></div>')
R5 = [("Can the cleaner come before 8.30?", ["Yes, the cleaner can do that.", "Yes, it does."], "Yes, the cleaner can do that."),
      ("Does the price include cleaning products?", ["No, it doesn’t. There’s a small charge.", "No, we can’t."], "No, it doesn’t. There’s a small charge."),
      ("How about next Monday?", ["That’s fine.", "Yes, it does."], "That’s fine."),
      ("Can your team clean the windows?", ["I’m sorry, we can’t.", "No, it doesn’t."], "I’m sorry, we can’t.")]
H["d"] = "Does…? → Yes, it does / No, it doesn’t. Can…? → Yes, we can / Sorry, we can’t. How about…? → That’s fine."
s5 = (bsec("Speaking", "Making agreements") + BOX + ins("", "Choose the best answer.", "Обери відповідь, яка підходить до питання.") + choose("d", K, R5))

RA = ('<div class="role r1"><b>You are Student A — SetupPro IT Services.</b> You set up laptops for new employees. Answer the client’s questions and ask your questions.<ul>'
      '<li>Ask: How many laptops? What do you want the technician to do, exactly? What day / time do you want the technician to come? Is there a place for the boxes?</li>'
      '<li>Your service: install software and email accounts, connect monitors and printers, a short 20-minute training for each new person.</li>'
      '<li>One technician for up to 6 laptops · about 1 hour per laptop · working hours 9 a.m.–6 p.m., Monday to Friday (no weekends).</li>'
      '<li>Price: £45 per laptop. The price doesn’t include cables and adapters (+£10 per laptop). Invoice at the end of the month.</li>'
      '<li>Start: next Tuesday or later.</li></ul></div>')
s6 = (bsec("Speaking") + ins("5", "Work in pairs. Your teacher is a client: a design studio with new designers. Use the Speaking box. Agree on the details and the price.",
      "Рольова гра: ти — компанія SetupPro (налаштування ноутбуків для нових працівників), вчителька — клієнтка. Домовтеся про деталі та ціну. Потім міняємось ролями.") + RA +
      card("📝 <b>Your notes:</b> number of laptops ___ · jobs ___ · day and time ___ · price per week / total ___ · start date ___") +
      card("🔁 <b>Swap:</b> now you are the client. Your studio has <b>four new designers</b>. Ask about the service, the price and the start date. Say yes or no."))

FLOW = ('<div class="role r2"><b>You are the client — an office party for 25 people (Friday, 6 p.m.).</b> Your teacher is a catering company. Follow the flowchart:<ol>'
        '<li>Say why you call: <i>We need a catering service for our office party.</i></li><li>Answer: How many people? Which day and time?</li>'
        '<li>Ask: What food can you provide? Is there a vegetarian option?</li><li>Ask: How many staff are there? Can they bring plates and glasses?</li>'
        '<li>Ask the price: How much is that? Does the price include delivery?</li><li>Agree or say no: <i>OK, we can agree to that.</i> / <i>I’m sorry, that’s too expensive.</i></li>'
        '<li>Ask: When can your team start? Is there a place for the food? → finish politely.</li></ol></div>')
s7 = (bsec("Speaking") + ins("6", "Work in pairs. Plan a catering service for an office party. Use the flowchart and the Speaking box.",
      "Ти — клієнтка: замовляєш кейтеринг на офісну вечірку. Вчителька — кейтерингова компанія. Йди за пунктами по черзі.") + FLOW +
      '<div style="margin-top:18px">%s</div>' % (SELF % "I can make a simple business agreement (service, days, time, price, start date). How well can you do this now?"))

secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("Box", s5), ("5", s6), ("6", s7)]
build(OUT, "2.4", "Work skills: Making agreements", "LESSON", "Learners can make a simple business agreement.", "BP A2 2.4 Making agreements · Lesson",
      CODE, secs, K, H, VOC, VJS, {"a": "listening", "b": "listening", "c": "listening", "d": "vocabulary"},
      footer="Business Partner A2, Unit 2, lesson 2.4 · video 2.4.1 © Pearson 2020. Roleplay 5 adapted to IT. ")
