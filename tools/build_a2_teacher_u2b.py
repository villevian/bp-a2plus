"""Teacher's Books (English, 60 minutes) for A2 Unit 2 pages built 27.12: 2.3 book lesson (Classic + Updated), 2.4, Business workshop 2, Review 2.
Usage: python3 build_a2_teacher_u2b.py TEACHER_DIR [BASE_URL]
"""
import sys
from tb_u2 import *
OUT = sys.argv[1]; B = (sys.argv[2] if len(sys.argv) > 2 else "https://villevian.github.io/bp-a2").rstrip("/")


def lk(path, s, label=None): return L("%s/lessons/%s#%s" % (B, path, s), label or "Open step " + s.upper())


# ---------------- Review 2 ----------------
def review():
    p = "2-5/all/urev.html"
    secs = [
        sec("r0", "0 · Warm-up: Unit 2 in one minute", "4 min", L("%s/lessons/%s" % (B, p), "Open Review 2"),
            "<p>—</p>", T("Hi! How are you today? … Today is our Unit 2 review: orders, deliveries, much and many, there is and there are, and agreements.") +
            T("Quick question: what can you order for a new office? Tell me five things in 30 seconds.") + S("Laptops, monitors, desks, chairs, paper…") +
            T("Great. Is there any paper in your office now? Are there any new people in your team?") + N("Warm-up only: don’t correct; note mistakes with there is / are for task 5.")),
        sec("r1", "1 · Vocabulary: deliveries, orders, suppliers", "5 min", lk(p, "s1"),
            "<ol><li>make %s</li><li>%s their food</li><li>%s printers</li><li>%s the products</li><li>hundreds of %s</li><li>placed a big %s</li></ol>" %
            tuple(A(x) for x in ["deliveries", "order", "supplies", "delivered", "suppliers", "order"]),
            T("Look at the three words: deliver, order, supply. Who delivers? Who orders? Who supplies?") + S("A transport company delivers, a customer orders, a supplier supplies.") +
            T("Do 1–6. Then tell me: who are your company’s suppliers?") + N("Concept check: <i>a supplier</i> = a company; <i>supplies</i> = a verb here (3). <i>place an order</i> is a collocation.")),
        sec("r2", "2A · Questions in order", "6 min", lk(p, "s2"),
            "<ol>" + "".join("<li>%s</li>" % A(x) for x in ["How can I help you?", "I’d like to order some office desks.", "Do you have the product reference number?",
                                                             "How many small boxes do you need?", "How much are the large boxes?", "How much does delivery cost?", "Can you deliver by Monday morning?"]) + "</ol>",
            T("These are questions from a phone order, like Eco Boxes in 2.2. Put the words in order.") + T("Now read them aloud — like a real call. Who says question 1?") + S("The supplier.") +
            N("If she builds 'How much the large boxes are?', ask: <i>Is it a question? What comes after How much?</i>")),
        sec("r3", "2B · Match questions and responses", "4 min", lk(p, "s3"),
            "1 %s · 2 %s · 3 %s · 4 %s · 5 %s · 6 %s · 7 %s" % tuple(A(x) for x in "dgcbafe"),
            T("Match the answers. Then we do the call: I ask, you answer with a–g, then we swap.") + N("Swap roles once: she asks the seven questions from 2A without looking.")),
        sec("r4", "3 · much / many", "5 min", lk(p, "s4"), " · ".join("%d %s" % (i + 1, A(x)) for i, x in enumerate(["many", "much", "much", "much", "many", "many", "many", "much"])),
            T("Rule check first: many with…?") + S("With things we can count: orders, people.") + T("And much?") + S("Time, work, food… and the price: How much does it cost?") +
            T("Do 1–8.") + N("Item 4: <i>How much does this smartphone cost?</i> — price, not uncountable noun. Ask: <i>What do we ask about here?</i>")),
        sec("r5", "4 · a / any / some / a lot", "4 min", lk(p, "s5"), " · ".join("%d %s" % (i + 1, A(x)) for i, x in enumerate(["some", "a lot", "any", "some", "any", "a lot"])),
            T("some in…?") + S("Positive sentences.") + T("any in…?") + S("Negatives and questions.") + T("And a lot needs one more word…") + S("of.") + T("Do 1–6.")),
        sec("r6", "5 · there is / there are", "6 min", lk(p, "s6"),
            "<ol>" + "".join("<li>%s</li>" % A(x) for x in ["Is there", "There are", "There isn’t", "Is there", "There aren’t", "There is / There’s", "Are there", "There isn’t"]) + "</ol>",
            T("Look at the end of each sentence: a question mark? any or much? Then choose +, − or ?.") +
            T("After the task, ask me three questions about my office with Is there / Are there.") + S("Is there a printer in your office? …") +
            N("Typical A1 error: <i>Is a printer?</i> → <i>Is there a printer?</i> Repeat the correct question, she repeats.")),
        sec("r7", "6A–B · Making agreements: who asks?", "8 min", lk(p, "s7", "Open 6A") + lk(p, "s8", "Open 6B"),
            "<ol>" + "".join("<li>%s — %s</li>" % (q, A(sc)) for q, sc in [("How <u>many</u> offices are <u>there</u>?", "S"), ("How <u>many</u> days <u>do</u> you need a cleaner?", "S"),
                                                                         ("What <u>do</u> you want the designer to do?", "S"), ("How <u>much</u> time does the engineer need?", "C"),
                                                                         ("What time <u>do</u> you want the consultant to come?", "S"), ("How <u>much</u> is that?", "C"),
                                                                         ("<u>Does</u> the price include VAT?", "C"), ("<u>Is there</u> a place for the equipment?", "S"), ("When <u>can</u> the caterers start?", "C")]) + "</ol>",
            T("Remember Izabela and Robert from the video? Robert sells a service, Izabela is the client. Who asks: How much is that?") + S("Izabela — the client.") +
            T("Complete 6A, then mark S or C.") + N("Then a 1-minute mini-dialogue: you are the service company, I am the client — use questions 1, 2, 5, 8; I use 4, 6, 7, 9.")),
        sec("r8", "7 · Your turn to speak: Unit 2 in four calls", "15 min", lk(p, "s9"),
            '<div class="card">1 Order monitors and tablets · 2 Answer an enquiry (discounts, delivery, returns) · 3 Agree a cleaning service · 4 Order food for a team lunch</div>',
            T("Now four short calls. No notes. Call 1: you order 4 monitors and 4 drawing tablets from me. I’m the supplier. Ready? — Good morning, Tech Supplies, how can I help you?") +
            N("Call 1 data for you: monitors £180, tablets £95, free delivery over £500, monitors in stock, tablets only on Thursday → she must react: <i>OK, can you deliver the monitors on Monday?</i>") +
            T("Call 2: I’m a customer, you work in a tech shop. — Hi, is there a discount for large orders? Are there any delivery charges? Can I return a tablet?") +
            N("Accept any logical shop rules; push for full sentences with there is / there are.") +
            T("Call 3: you need a cleaner for your office. I’m the cleaning company.") + N("Answer: one cleaner, before 9 a.m., 2 hours a day, £200 a week + £10 products, start Monday.") +
            T("Call 4: order food for 15 people for a team lunch. I’m the caterer.") + N("Data: sandwich platter £16.50 (serves 6), fruit £12.50, vegetarian yes, 5% discount over £100.") +
            T("Great work! What was easy today? What was difficult?") + S("…") + T("Homework is on your page. See you next time, bye!") +
            N("Note 3–5 errors for the feedback page; the self-check at the end of the page is hers."))]
    nav = [("r0", "0"), ("r1", "1"), ("r2", "2A"), ("r3", "2B"), ("r4", "3"), ("r5", "4"), ("r6", "5"), ("r7", "6"), ("r8", "7")]
    ov = ("<b>Aim:</b> check and recycle Unit 2 — orders and deliveries, much / many, some / any, there is / there are, making agreements — and finish with free speaking in four short calls."
          "<br><b>Timing:</b> 4 + 5 + 6 + 4 + 5 + 4 + 6 + 8 + 15 = 57 min (+3 min buffer). <b>Materials:</b> Review 2 page (book items 1–6) + final speaking round.")
    write(OUT, "2-r.html", "Review 2", "Unit 2 review · book Review 2 + four calls", ov, secs, nav, "Review 2 — book Review 2 page + four calls (English, 60-min script)")


# ---------------- Workshop 2 ----------------
def workshop():
    p = "2-5/all/lesson.html"
    secs = [
        sec("w1", "1 · Introduction: what do you need to do?", "7 min", lk(p, "s1"),
            "find a catering company — %s · buy the drinks — %s · book a restaurant — %s · arrange extra cleaning — %s · order food for sixty — %s · choose a date — %s" % tuple(A(x) for x in ["yes", "no", "no", "yes", "yes", "no"]),
            T("Hi! Have you ever organised a party at work? A birthday, a New Year party?") + S("Yes, … / No, …") +
            T("Today you work in HR at Benham Engineering. Read the email. What do you need to do? Yes or no.") +
            N("Point to the details already given (date, time, place) and 'We can buy the drinks'. Ask: <i>Who buys the drinks?</i>")),
        sec("w2", "2 · Reading: questions in Anita’s email", "10 min", lk(p, "s2"),
            "(1) %s (2) %s (3) %s (4) %s (5) %s" % tuple(A(x) for x in ["are there", "How many", "How many", "how much", "is there"]),
            T("This is a flyer from Carter-Villiers, a catering company. What food is there?") + S("Sandwich platters, canapés, cake platters, fruit platters.") +
            T("What’s a platter?") + S("A big plate for many people.") + T("Anita has five questions. Look at the arrows and complete her email.") +
            N("Concept check: <i>per person</i> vs <i>per platter</i>. Then ask her the questions back: 'How many people does one platter serve?' — 'Six.'")),
        sec("w3", "3 · Writing: reply to Anita", "12 min", lk(p, "s3"),
            '<div class="card">Model: Dear Ms Patterson, Thank you for your enquiry. Yes, there are vegetarian sandwiches — please choose them on the menu (V). There are six canapés per person, and each platter serves six people. '
            'Delivery is £15, but it is free for orders over £300. There is a 5% discount for orders over £500. Please find attached our price list. Please contact us if you have any questions. Regards, …</div>',
            T("Now you are Carter-Villiers. Answer all five questions — the manager’s notes are on the page. Use the phrases from 2.3.") +
            N("8–10 minutes writing, 2 minutes feedback. Check: answers to all 5 questions, there is/are ×2, the 2.3 phrases. Do not give the model before she writes.")),
        sec("w4", "4A–B · Speaking: phone order and the cost", "15 min", lk(p, "s4"),
            "60 × £9.95 = £597 · 10 × £16.50 = £165 · 10 × £14.50 = £145 · 8 × £12.50 = £100 → £1,007 − 5%% = %s (delivery free)" % A("£956.65"),
            T("You are Anita. Phone me — I’m Carter-Villiers. Order the food on your card and write the total.") +
            N("<b>Your role (caterer, Student B p. 119 data used here):</b> answer the phone: <i>Good morning, Carter-Villiers, how can I help you?</i> Vegetarian sandwiches: yes. Six canapés per person. "
              "Delivery at 11.30: fine. Delivery free over £300. 5% discount over £500. Confirm the order back with ONE mistake (say 'three vegetarian platters') — in 4B she must notice it.") +
            T("Let’s compare: ten sandwich platters — five meat, three fish and three vegetarian?") + S("No, sorry, two vegetarian.") + T("You’re right, thank you! And the total?") + S("£956.65.")),
        sec("w5", "5 · Roleplay: swap roles", "13 min", lk(p, "s5"),
            '<div class="card">Her order form filled with your order: Pixel Garden Studio, Friday 12.30, 18 people, canapés for 18, 3 sandwich platters (1 meat, 1 fish, 1 vegetarian), 2 fruit platters → 18 × £9.95 = £179.10 + £49.50 + £25 = £253.60 + £15 delivery = %s</div>' % A("£268.60"),
            T("Now you work at Carter-Villiers. I call you. Take my order and write it in the form.") +
            N("<b>Your role (client):</b> 'Hello, this is (any name) from Pixel Garden Studio, a design studio. We have a team lunch on Friday at 12.30 for 18 people.' Order the items above. Ask: delivery cost? discount? (she should say: delivery £15, no discount under £500).") +
            T("What’s the total?") + S("£268.60.") + T("Great work today! Homework is on your page — you plan a team event in your company. Bye!") +
            N("Feedback: 3 good phrases + 3 corrections. Homework: 2.5 homework page."))]
    nav = [("w1", "1"), ("w2", "2"), ("w3", "3"), ("w4", "4"), ("w5", "5")]
    ov = ("<b>Aim:</b> the student uses Unit 2 language in one real task: reads an enquiry, writes a reply, orders by phone and checks the details and the cost. Text as in the book (Benham Engineering, Carter-Villiers)."
          "<br><b>Timing:</b> 7 + 10 + 12 + 15 + 13 = 57 min (+3 buffer). The caterer’s answers (book p. 119) are given to you here; the student sees only the flyer and her order card.")
    write(OUT, "2-5.html", "Business workshop 2: Planning a work party", "Workshop · book texts · phone order and cost", ov, secs, nav,
          "2.5 Business workshop: Planning a work party — Carter-Villiers, phone order (English, 60-min script)")


# ---------------- 2.4 ----------------
def l24():
    p = "2-4/all/lesson.html"
    secs = [
        sec("a1", "1 · Lead-in", "5 min", lk(p, "s1"), "<p>clean the desks · empty the bins · clean the floor · vacuum the carpet · wash the cups</p>",
            T("Hi! Who cleans your office? How often?") + S("A cleaner comes every evening.") + T("What does the cleaner do?") + S("Cleans the desks, empties the bins…") +
            T("Which job do you never want to do?") + N("Model the collocations; drill 'empty the bins' /ˈempti/.")),
        sec("a2", "2 · Video 2.4.1: order of topics", "7 min", lk(p, "s2"),
            "description of the office %s · cleaning tasks %s · working days %s · working hours %s · cost %s" % tuple(A(x) for x in "12345"),
            T("Izabela is an office manager. Robert is from a cleaning company. What do they talk about? Watch and number the topics.") +
            N("Play the whole video once (≈3 min). If the Drive player is slow, open it from the page in a new tab.")),
        sec("a3", "3 · Robert’s notes", "10 min", lk(p, "s3"),
            "(1) %s (2) %s (3) %s (4) %s (5) %s (6) %s (7) %s (8) £%s (9) %s" % tuple(A(x) for x in ["meeting rooms", "offices", "clean the floors", "Monday to Friday", "8.30", "three hours", "fifteen hours", "310", "kitchen"]),
            T("Read the notes first. What kind of word is missing in 5? A number. In 8? A price.") + T("Watch again and complete.") +
            N("Price: £300 + £10 for products = £310 a week. Ask: <i>Why 310, not 300?</i>")),
        sec("a4", "4 · Match questions and answers", "6 min", lk(p, "s4"), "1 %s · 2 %s · 3 %s · 4 %s · 5 %s · 6 %s · 7 %s · 8 %s" % tuple(A(x) for x in "fdeabghc"),
            T("Match, then we read it as a dialogue: you are Izabela, I am Robert.") + N("Focus: <i>Does the price include…? — No, it doesn’t.</i> <i>How about next Monday?</i>")),
        sec("a5", "Speaking box: making agreements", "7 min", lk(p, "s5"),
            "1 %s · 2 %s · 3 %s · 4 %s" % tuple(A(x) for x in ["Yes, the cleaner can do that.", "No, it doesn’t. There’s a small charge.", "That’s fine.", "I’m sorry, we can’t."]),
            T("Look at the box: three parts. Who asks the first group of questions? The client. The second? The company.") + T("Now choose the best answer.") +
            T("Quick drill: I ask, you answer yes or no politely. Can your team start at 7 a.m.?") + S("Yes, we can. / I’m sorry, we can’t.")),
        sec("a6", "5 · Roleplay: SetupPro IT Services", "13 min", lk(p, "s6"),
            '<div class="card">Her card: SetupPro — laptops for new employees: software, email accounts, monitors and printers, 20-min training; 1 technician up to 6 laptops; ~1 hour per laptop; 9–6 Mon–Fri; £45 per laptop + £10 cables; start next Tuesday.</div>',
            T("You work for SetupPro. You set up laptops for new people. I’m a client — a design studio. Use the Speaking box.") +
            N("<b>Your role (client):</b> 5 new designers start next Monday; you want software + email + monitors; you’d like Saturday (→ she must say no and offer a weekday); "
              "ask the price (5 × £45 = £225 + £50 cables = £275); ask if the price includes cables; agree: 'OK, we can agree to that.'") +
            T("Now swap: you are the client with four new designers.") + N("Your answers as SetupPro: same card. Total for four: £180 + £40 = £220.")),
        sec("a7", "6 · Flowchart: catering for an office party", "10 min", lk(p, "s7"), "<p>Free roleplay — no fixed answers.</p>",
            T("Last task. Your office has a party for 25 people on Friday at 6 p.m. Call me, I’m the caterer. Follow the flowchart.") +
            N("<b>Your data (caterer):</b> hot buffet £14 per person, vegetarian option yes, two staff, plates and glasses included, delivery £20, start setting up at 5 p.m., need a table near a socket.") +
            T("Well done! What’s one new question you can use at work?") + S("Does the price include…?") + T("Homework is on your page. Bye!"))]
    nav = [("a1", "1"), ("a2", "2"), ("a3", "3"), ("a4", "4"), ("a5", "Box"), ("a6", "5"), ("a7", "6")]
    ov = ("<b>Aim:</b> the student can make a simple business agreement: ask about a service, answer the client’s questions, say yes / no politely, agree on price and start date. "
          "Video 2.4.1 as in the book; roleplay 5 is moved to an IT service (laptop set-up for new employees), roleplay 6 as in the book.<br><b>Timing:</b> 5 + 7 + 10 + 6 + 7 + 13 + 10 = 58 min.")
    write(OUT, "2-4.html", "2.4 Work skills: Making agreements", "Video 2.4.1 · Speaking box · two roleplays", ov, secs, nav,
          "2.4 Making agreements — video 2.4.1, SetupPro roleplay, catering flowchart (English, 60-min script)")


# ---------------- 2.3 book ----------------
def l23():
    p = "2-3/all/book.html"; pc = "2-3/all/book-classic.html"
    secs = [
        sec("b1", "1A–B · Lead-in", "7 min", lk(p, "s1", "Updated") + lk(pc, "s1", "Classic"),
            "1 exchange — %s · 2 purchases — %s · 3 refund — %s · 4 return — %s" % tuple(A(x) for x in "cadb"),
            T("Hi! When did you last buy something online? Did you keep it or send it back?") + S("…") + T("Today: answering customers’ questions in writing. First, four words.") +
            T("Match 1–4 with a–d.") + T("Now 1B: do you prefer to exchange your purchases or get a refund?") +
            N("Choose the version before class: <b>Classic</b> = book email texts; <b>Updated</b> = the same exercises in a tech shop’s support chat. The keys are the same.")),
        sec("b2", "2 · Reading: FAQ", "7 min", lk(p, "s2", "Updated") + lk(pc, "s2", "Classic"),
            "discounts — %s · exchange or cancel — %s · return — %s · delivery charge — %s" % tuple(A(x) for x in "2341"),
            T("FAQ means…?") + S("Frequently asked questions.") + T("The questions are missing. Find the section for each one.") +
            N("Ask detail questions after: <i>Is delivery free for €100? (Classic: yes, €50+; Updated: no, €200+)</i>")),
        sec("b3", "3A · Which FAQ?", "4 min", lk(p, "s3", "Updated") + lk(pc, "s3", "Classic"), "Ms Mayer → FAQ %s · Mr Weber → FAQ %s" % (A("4"), A("1")),
            T("Read the two replies — don’t fill the gaps yet. What did Ms Mayer ask about? And Mr Weber?") + S("Returns. Delivery charges.")),
        sec("b4", "3B · Phrases for a reply", "7 min", lk(p, "s4", "Updated") + lk(pc, "s4", "Classic"),
            "(1) %s (2) %s (3) %s (4) %s" % tuple(A(x) for x in ["In response to your enquiry,", "Please find attached", "Please contact us", "Thank you for your enquiry."]),
            T("Four phrases every reply needs. Which one starts the reply? Which one ends it?") + T("Complete 1–4.") +
            N("Drill the four phrases aloud; note the comma after <i>In response to your enquiry</i> and <i>attached</i> (not <s>attach</s>).")),
        sec("b5", "4 · Grammar: there is / there are", "10 min", lk(p, "s5"),
            " · ".join("%d %s" % (i + 1, A(x)) for i, x in enumerate(["are", "is", "are", "is", "any", "any", "aren’t", "isn’t"])),
            T("Find two sentences with there is / there are in the replies.") + S("There are two ways… There aren’t any delivery charges…") +
            T("When is, when are?") + S("is — one thing or uncountable; are — many.") + T("Do 1–8.") +
            T("Now ask me about my office: Is there…? Are there any…?") + N("Typical error: <i>Is a printer?</i> → elicit <i>Is there a printer?</i>")),
        sec("b6", "5A–B · Dialogues (audio 2.03)", "8 min", lk(p, "s6"),
            "(1) %s (2) %s (3) %s (4) %s (5) %s (6) %s (7) %s (8) %s" % tuple(A(x) for x in ["Is there", "there’s", "Is there", "there isn’t", "Are there", "there’s", "Is there", "there isn’t"]),
            T("Complete the dialogues, then listen and check.") + T("Now read them with me — you are B and D, then swap.") +
            T("(Updated) Four new designers start on Monday. Ask me: Are there any desks? Is there a monitor for each designer?") +
            N("Audio is the book track 2.03 (0:51) on the page.")),
        sec("b7", "6 · Writing: reply to Liudvika", "15 min", lk(p, "s7", "Updated") + lk(pc, "s7", "Classic"),
            '<div class="card"><b>Classic model:</b> Dear Ms Kuliešienė, Thank you for your enquiry. Please find attached our price list for photocopy paper. In response to your enquiry, there are some discounts for large orders. '
            'Please contact Customer Services for information. There aren’t any delivery charges in the EU for orders of €50 and over… Please contact us if you have any questions. Regards, …<br>'
            '<b>Updated model:</b> … there is a discount of 8% for teams that order five devices or more, so there is a discount for your order of eight devices. There aren’t any delivery charges to Lithuania for orders of €200 and over…</div>',
            T("Last task: a customer asks two questions. Write a reply, 5–6 sentences. Use the phrases from 3B and there is / there are.") +
            N("10 minutes writing, then she reads it aloud; you correct 2–3 things. The model is hidden on her page — open it only after she writes.") +
            T("Great! Today you can answer a customer in writing. Homework: on your page — a reply in Slack and a voice message. Bye!"))]
    nav = [("b1", "1"), ("b2", "2"), ("b3", "3A"), ("b4", "3B"), ("b5", "4"), ("b6", "5"), ("b7", "6")]
    ov = ("<b>Aim:</b> the student can write a short reply to a customer’s enquiry (thank, answer with there is / there are, attach, offer help). "
          "Two versions with the same keys: <b>Classic</b> (book emails) and <b>Updated</b> (tech shop support chat, an IT studio with four new designers). "
          "A separate lesson for 31.12 with Eco Boxes also exists on the student page (its own Teacher’s Book).<br><b>Timing:</b> 7 + 7 + 4 + 7 + 10 + 8 + 15 = 58 min.")
    write(OUT, "2-3.html", "2.3 Email enquiries (book · Classic + Updated)", "Book lesson 1:1 · FAQ · replies · there is / there are · audio 2.03", ov, secs, nav,
          "2.3 Email enquiries — book lesson, Classic (email) + Updated (tech support chat) (English, 60-min script)")


review(); workshop(); l24(); l23()
