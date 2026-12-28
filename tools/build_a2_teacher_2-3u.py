"""Teacher's Book · A2 2.3 Email enquiries — UPDATED version (book.html: GearHub tech-shop support chat), word-for-word script, 60 minutes.
Every exercise is shown as the student sees it with the answers filled in, then the exact teacher lines (T), expected student answers (S),
and what to do if the student is stuck (👉). No student names.
Usage: python3 build_a2_teacher_2-3u.py TEACHER_DIR [BASE_URL]
"""
import sys
from tb_u2 import *
OUT = sys.argv[1]; B = (sys.argv[2] if len(sys.argv) > 2 else "https://villevian.github.io/bp-a2").rstrip("/")
P = B + "/lessons/2-3/all/book.html"


def lk(s, label=None): return L("%s#%s" % (P, s), label or "Open step " + s.upper())


def chat(head, who, body):
    return ('<div style="border:1px solid #d6dbe4;border-radius:10px;margin:8px 0;background:#fff"><div style="background:#eef2ff;padding:6px 12px;font-weight:600;color:#3558d4;font-size:14px">%s</div>'
            '<div style="padding:8px 14px"><b style="color:#2a5fb0">%s</b>%s</div></div>') % (head, who, body)


FAQ = ('<div style="border:1px solid #c8d3e3;border-radius:10px;background:#fff;margin:8px 0"><div style="background:#2a5fb0;color:#fff;padding:6px 12px;font-weight:600">GearHub Business · Orders and returns FAQs</div>'
       + "".join('<div style="padding:6px 12px;border-top:1px solid #e3e8f0"><b>%d %s</b><br>%s</div>' % (i + 1, A(q), t) for i, (q, t) in enumerate([
           ("Is there a delivery charge?", "Delivery is free of charge in the EU for orders of €200 and over. There is a charge for orders under €200. Click here for delivery charges."),
           ("Are there any discounts for large orders?", "Yes, there are some discounts for teams. Please contact our Business Team for information."),
           ("Can I exchange or cancel my order?", "Yes, there is some time to change or cancel your order before we send it. Please write to Support in the chat as soon as possible."),
           ("Can I return my order?", "Yes, you have thirty days to return your online purchases free of charge. There are two easy ways you can return your order. Click here for details.")])) + "</div>")

R1 = chat("🎫 GearHub Support · Ticket #48213 · “Return a drawing tablet” · Hannah Mayer, Studio Nord", "Ola (GearHub Support)",
          "<p>Dear Ms Mayer,</p><p>(1) %s there are two ways you can return your tablet. You can take it to a GearHub pick-up point and they can exchange it or refund your money. "
          "(2) %s a map of our pick-up points in Berlin. We can also collect the tablet from your office free of charge. Please click on this link to book a courier.</p><p>(3) %s if you have any questions.</p><p>Regards, Ola</p>"
          % (A("In response to your enquiry,"), A("Please find attached"), A("Please contact us")))
R2 = chat("💬 GearHub · Website chat · Jonas Weber, Weber &amp; Kim Apps", "Ola (GearHub Support)",
          "<p>Dear Mr Weber,</p><p>(4) %s There aren’t any delivery charges in the EU for orders of €200 and over. There is a charge for orders under €200. Standard delivery costs €9.90 and express delivery (next day) costs €14.90.</p>"
          "<p>Please contact us if you have any questions.</p><p>Regards, Ola</p>" % A("Thank you for your enquiry."))

secs = []

secs.append(sec("t0", "0 · Hello and warm-up", "3 min", L(P, "Open the lesson (Updated)"),
    "<p>Screen 1 is open on the student’s side, but don’t start the exercise yet.</p>",
    T("Hi! How are you today?") + S("I’m fine, thanks. And you?") +
    T("I’m good, thank you. How was your weekend? Did you buy anything online?") + S("Yes, I bought … / No, I didn’t.") +
    T("What did you buy? Was it OK, or was there a problem?") + S("It was OK. / The size was wrong.") +
    T("Today’s lesson is about this: a customer has a question, and you answer in writing. In IT companies we do it all the time — in a support chat, in a ticket, in Slack or in an email.") +
    T("Look at the green box: ‘You can write a short reply to a customer’s enquiry.’ An enquiry is a question to a company. Say it after me: enquiry.") + S("Enquiry.") +
    N("Stress: en-QUI-ry /ɪnˈkwaɪəri/. In American English: inquiry. Don’t explain more — the meaning becomes clear in the lesson.")))

secs.append(sec("t1", "1A · Lead-in: four words", "4 min", lk("s1"),
    "<ol><li>exchange — %s get something different for something you buy and don’t want</li><li>purchases — %s things you buy</li>"
    "<li>refund — %s get money back for something you buy but don’t want</li><li>return — %s take or send back something you buy in a shop or online</li></ol>" % tuple(A(x) for x in "cadb"),
    T("Exercise 1A. Here are four words: exchange, purchases, refund, return. And four definitions, a to d. Write the letter next to each word. Take one minute.") +
    N("Wait. Don’t help in the first minute.") +
    T("Let’s check. Number 1, exchange?") + S("c.") + T("Yes! Exchange — you give the headphones back and you get different headphones. Number 2, purchases?") + S("a — things you buy.") +
    T("Right. Number 3, refund?") + S("d.") + T("Good — money back. And return?") + S("b.") +
    T("Perfect. Now press Check.") +
    N("If she mixes refund / return: ‘Return — you send the thing back. Refund — the shop sends the money back. First return, then refund.’") +
    T("Say them after me: exchange — purchase — refund — return.") + S("Exchange — purchase — refund — return.")))

secs.append(sec("t1b", "1B · Discuss", "3 min", lk("s1"),
    "<ol><li>Do you sometimes return things you buy in shops or online? What was it — headphones, a phone case, a monitor?</li><li>Do you prefer to exchange your purchases or get a refund? Why?</li>"
    "<li>At work, who orders laptops and monitors for new people in your team?</li></ol><p><i>Free answers.</i></p>",
    T("1B. Let’s talk. Question 1: do you sometimes return things you buy online?") + S("Yes, sometimes. I returned a … because …") +
    T("Oh, why? Was it the wrong size, the wrong colour?") + S("It was the wrong size.") +
    T("Question 2: do you prefer to exchange your purchases or get a refund?") + S("I prefer a refund, because …") +
    T("I agree, a refund is easy. And question 3: at your work, who orders laptops and monitors for new people?") + S("The office manager / IT department / my team lead.") +
    T("OK, great. In today’s story, a design studio has four new designers, and they order monitors and tablets from a shop called GearHub. You work at GearHub support.") +
    N("Correct only one thing here, recast it: S: ‘I return it because it is small’ → T: ‘Ah, you returned it because it was too small.’ Move on.")))

secs.append(sec("t2", "2 · Reading: the FAQ page", "7 min", lk("s2"),
    FAQ + "<p>Answers: discounts — %s · exchange or cancel — %s · return — %s · delivery charge — %s</p>" % tuple(A(x) for x in "2341"),
    T("Exercise 2. This is the FAQ page of GearHub. What does FAQ mean?") + S("Frequently asked questions.") +
    T("Yes — questions customers ask a lot. On the page, the questions are missing. Read the four sections and write the number next to each question. Two minutes.") +
    N("Silent reading. If she starts translating every word, say: ‘Look for the key words only.’") +
    T("Let’s check. ‘Are there any discounts for large orders?’ Which section?") + S("Two.") +
    T("How do you know?") + S("It says ‘there are some discounts for teams’.") + T("Exactly. ‘Can I exchange or cancel my order?’") + S("Three.") +
    T("‘Can I return my order?’") + S("Four.") + T("And ‘Is there a delivery charge?’") + S("One.") + T("Great, press Check.") +
    T("Now a few quick questions. Is delivery free for an order of €150?") + S("No, it isn’t. It’s free for €200 and over.") +
    T("How many days do you have to return a purchase?") + S("Thirty days.") +
    T("Is there a discount for teams?") + S("Yes, there is.") +
    T("Who do you contact about discounts?") + S("The Business Team.") +
    N("If she answers ‘Yes’ only, push for a full answer: ‘Yes, there… ?’ — ‘Yes, there is.’ This prepares the grammar in exercise 4.")))

secs.append(sec("t3", "3A · Two replies — which FAQ?", "4 min", lk("s3"),
    R1.replace(A("In response to your enquiry,"), "____").replace(A("Please find attached"), "____").replace(A("Please contact us"), "____") +
    R2.replace(A("Thank you for your enquiry."), "____") + "<p>Ms Mayer → FAQ %s · Mr Weber → FAQ %s</p>" % (A("4"), A("1")),
    T("Exercise 3A. Ola works at GearHub support. She answered two customers. Don’t fill the gaps now — just read. What did each customer ask about? Which FAQ?") +
    N("One minute reading.") +
    T("The first reply, to Ms Mayer. What was her question about?") + S("She wants to return a tablet.") + T("So which FAQ?") + S("Four.") +
    T("Yes. And Mr Weber?") + S("Delivery charges. FAQ one.") + T("Perfect. Click 4 and 1 and check.") +
    T("One more question: is Ms Mayer’s message a ticket, a chat or an email?") + S("A ticket.") +
    T("Right. In IT companies, customer questions often come as tickets or chats. But the language is the same as in an email.")))

secs.append(sec("t4", "3B · Four phrases for every reply", "7 min", lk("s4"),
    R1 + R2,
    T("3B. Here are four phrases. Read them aloud, please.") + S("In response to your enquiry. Please find attached. Please contact us. Thank you for your enquiry.") +
    T("These four phrases are in every good reply. Which one comes first in a message — the very first line?") + S("Thank you for your enquiry.") +
    T("Yes. And which one is at the end?") + S("Please contact us if you have any questions.") +
    T("Good. Now choose a phrase for each gap, 1 to 4.") + N("Two minutes. Then check together.") +
    T("Gap 1?") + S("In response to your enquiry.") + T("Why?") + S("Because there is a comma, and then the answer.") +
    T("Great. Gap 2?") + S("Please find attached.") + T("Attached what?") + S("A map of the pick-up points.") +
    T("Yes — a file in the message. Gap 3?") + S("Please contact us.") + T("And gap 4?") + S("Thank you for your enquiry.") + T("Check, please.") +
    T("Now repeat after me — with a nice, polite voice: Thank you for your enquiry.") + S("Thank you for your enquiry.") +
    T("Please find attached our price list.") + S("Please find attached our price list.") +
    T("Please contact us if you have any questions.") + S("Please contact us if you have any questions.") +
    N("Typical error: ‘Please find attach’. Ask: ‘The file is attached — is it -ed or not?’ Also: ‘contact us’, not ‘contact with us’.")))

G4 = [("There %s some problems in the warehouse.", "are"), ("There %s a problem with your order.", "is"), ("There %s some products that you can’t return.", "are"),
      ("There %s some food in this order.", "is"), ("There isn’t %s information on the website.", "any"), ("There aren’t %s discounts on orders.", "any"),
      ("There %s any white boxes in stock.", "aren’t"), ("There %s any space in the truck.", "isn’t")]
secs.append(sec("t5", "4 · Grammar: there is / there are", "10 min", lk("s5"),
    "<ol>%s</ol>" % "".join("<li>%s</li>" % (s % A(a)) for s, a in G4),
    T("Let’s look at the replies again. Find a sentence with ‘there are’.") + S("There are two ways you can return your tablet.") +
    T("And with ‘there aren’t’?") + S("There aren’t any delivery charges in the EU.") +
    T("And ‘there is’?") + S("There is a charge for orders under €200.") +
    T("Good. In Ukrainian it’s ‘є’ or ‘немає’. Look at the box. When do we say ‘there is’?") + S("For one thing.") +
    T("Yes — one thing, or things we can’t count: some time, some food, information. And ‘there are’?") + S("For many things.") +
    T("In negatives and questions we use…?") + S("Any.") +
    T("Exactly. Questions: Is there…? Are there any…? Answers: Yes, there is. No, there isn’t. Now do exercise 4, eight sentences.") +
    N("Two minutes. Then check aloud: she reads the whole sentence.") +
    T("Read number 1, please.") + S("There are some problems in the warehouse.") + T("Why ‘are’?") + S("Problems — many.") +
    T("Number 4.") + S("There is some food in this order.") + T("Why ‘is’? Food is…?") + S("We can’t count it.") +
    T("Perfect. Number 7.") + S("There aren’t any white boxes in stock.") + T("And 8.") + S("There isn’t any space in the truck.") +
    T("Great. Now ask me about my office. Start with ‘Is there…’ or ‘Are there any…’.") + S("Is there a printer in your office?") +
    T("Yes, there is. But there isn’t any paper! Ask me one more.") + S("Are there any plants?") + T("Yes, there are some plants. Now I ask you: is there a big monitor on your desk?") +
    S("Yes, there is. / No, there isn’t.") +
    N("Typical error: ‘Is a printer?’ → say ‘Is there a printer?’ and she repeats. Short answer: ‘Yes, there is’ (not ‘Yes, there’s’).")))

D5 = ["Is there", "there’s", "Is there", "there isn’t", "Are there", "there’s", "Is there", "there isn’t"]
secs.append(sec("t6", "5A–B · Dialogues (audio 2.03) and the new designers", "9 min", lk("s6"),
    "<p>A: (1) %s any photocopy paper in the office?<br>B: Yes, (2) %s some pink A4 paper. Here you are.<br>A: No, I need white paper. (3) %s any white paper?<br>B: Sorry! No, (4) %s. I’ll order some now.</p>"
    "<p>C: Three new employees start work today. (5) %s any desks and computer chairs for them?<br>D: Yes, (6) %s some new furniture in the warehouse.<br>C: (7) %s any office equipment for them?<br>"
    "D: No, (8) %s. What exactly do they need?<br>C: Three phones, three computers and a printer.</p>" % tuple(A(x) for x in D5),
    T("Exercise 5A. Two short dialogues in an office. Complete them with there is, isn’t, are or aren’t. Then we listen.") +
    N("Two minutes writing. Then she plays audio 2.03 (0:51) on her page and checks.") +
    T("Now press play and check your answers.") + N("After listening: ‘Was everything correct? Which one was different?’") +
    T("Number 5: ‘Are there any desks’ — why ‘are’?") + S("Desks and chairs — many.") + T("And number 6: ‘there’s some new furniture’ — why ‘is’?") + S("Furniture — we can’t count it.") +
    T("Excellent. 5B: let’s read the dialogues. I’m A, you’re B.") + N("Read dialogue 1; swap roles; then dialogue 2, she is C (the questions).") +
    T("Now our story. Four new designers start work on Monday. You are the office manager, I’m the team lead. I ask you questions. Ready? Are there any desks for them?") +
    S("Yes, there are four desks.") + T("Is there a monitor for each designer?") + S("No, there isn’t. There are only two monitors.") +
    T("Oh no! Are there any drawing tablets?") + S("No, there aren’t any tablets.") + T("OK, so we need to order some. Now you ask me — about software, about chairs.") +
    S("Is there any software for them? / Are there any chairs?") + T("There isn’t any software yet, but there are some chairs.") +
    N("This is the bridge to the writing task: they will order monitors and tablets — and a customer asks GearHub about prices.")))

secs.append(sec("t7", "6 · Writing: reply to Liudvika in the chat", "11 min", lk("s7"),
    chat("💬 GearHub Business · chat · Liudvika Kuliešienė, Office Manager, Linas Studio (Vilnius)", "Liudvika Kuliešienė",
         "<p>Hi! We have four new designers. They start in January. I’d like to order 4 monitors (27\") and 4 drawing tablets. I can’t find business prices on the website. "
         "Is there a discount for a large order? Are there any delivery charges to Lithuania?</p>") +
    '<div class="card">Model answer (hidden on her page): Dear Ms Kuliešienė, Thank you for your enquiry. Please find attached our business price list. In response to your enquiry, there is a discount of 8% '
    'for teams that order five devices or more, so there is a discount for your order of eight devices. There aren’t any delivery charges to Lithuania for orders of €200 and over. '
    'Please contact us if you have any questions. Regards, (name), GearHub Business Support</div>',
    T("Last task. Liudvika is an office manager in Vilnius. She writes in the GearHub chat. Read her message. What does she want to order?") + S("Four monitors and four drawing tablets.") +
    T("How many questions does she ask?") + S("Two — about a discount and about delivery charges.") +
    T("Look at your notes from GearHub. Is there a discount for her?") + S("Yes — eight percent for five devices or more, and she orders eight.") +
    T("And delivery to Lithuania?") + S("It’s free, because the order is over €200.") +
    T("Great. Now write a reply, five or six sentences. Plan: Dear… → thank you for your enquiry → the price list is attached → answer the discount question → answer the delivery question → please contact us → your name. Use there is and there aren’t. You have eight minutes.") +
    N("Don’t interrupt. If she asks for a word, give it. Don’t show the model.") +
    T("Finished? Read it to me, please.") + S("(reads her reply)") +
    T("Very good! I like ‘…’ (praise one exact phrase). Let’s make one thing better: … (correct max. 2–3 things, she corrects them in the text).") +
    T("Now open the model answer and compare. What is different?") + S("…") +
    N("Most frequent problems: ‘There is discount’ → ‘There is a discount’; no greeting / no ending; ‘delivery is free’ is fine too — accept it.")))

secs.append(sec("t8", "Goodbye", "2 min", lk("s7", "Self-check at the end"),
    "<p>Self-check stars at the bottom of screen 6.</p>",
    T("We’re finished! Look at the stars at the bottom: how well can you write a reply to a customer now? Choose.") + S("Four stars.") +
    T("I think so too. What phrase from today will you use at work?") + S("Thank you for your enquiry. / Please find attached.") +
    T("Great. Your homework is on your page, ‘2.3 Homework’: a reply in Slack and a voice message at the end. Send me the voice message in Telegram.") +
    T("Thank you, you did a great job today. Have a nice evening, bye!") + S("Thank you, bye!") +
    N("After the lesson: Fireflies → feedback page; note 3–5 errors for the drill.")))

nav = [("t0", "0"), ("t1", "1A"), ("t1b", "1B"), ("t2", "2"), ("t3", "3A"), ("t4", "3B"), ("t5", "4"), ("t6", "5"), ("t7", "6"), ("t8", "Bye")]
ov = ("<b>What this lesson is for:</b> the student learns to answer a customer’s written question in a short, polite reply — the way IT and e-commerce support do it in a chat, a ticket or an email. "
      "We lead her from four key words (exchange, refund, return, purchase) through reading an FAQ and two real replies to the four standard phrases and <i>there is / there are</i>, and she finishes by writing her own reply."
      "<br><b>Version:</b> Updated (GearHub, an online tech shop; an IT studio orders monitors and tablets for four new designers). Same exercises and keys as the book. "
      "Classic version: <a href=\"2-3.html\">short Teacher’s Book 2.3</a>."
      "<br><b>Timing:</b> 3 + 4 + 3 + 7 + 4 + 7 + 10 + 9 + 11 + 2 = 60 min — if you are short of time, cut the ‘new designers’ questions in 5."
      "<br><b>Audio:</b> book track 2.03 is on the student’s page (exercise 5). <b>Homework:</b> 2.3 Homework page (Slack reply + voice message).")
write(OUT, "2-3-updated.html", "2.3 Email enquiries · Updated", "Word-for-word script · GearHub support chat · 60 minutes", ov, secs, nav,
      "2.3 Email enquiries — UPDATED, word-for-word script (GearHub tech support) (English, 60 min)")
