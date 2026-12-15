# -*- coding: utf-8 -*-
"""Word-for-word teacher script for the whole B1 4.5 Updated lesson (Kate, course case Clearline x Lynx).
Usage: python3 build_b1_teacher_4-5_full.py OUT_HTML"""
import sys, os
HEAD = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "teacher_head_4-5.html")).read()
HEAD = HEAD.replace('lang="uk"', 'lang="en"').replace("<title>4.5 Speaking — Teacher’s script</title>", "<title>4.5 Confirming an order — Teacher’s book</title>")
CSS = ('<style>.say{background:#f4f7fc;border-left:4px solid #3a7bd5;padding:6px 14px;border-radius:4px;margin:6px 0;font-size:15.5px;font-weight:400}.say:before{content:"SAY  ";font-weight:600;color:#3a7bd5;font-size:12.5px}'
       '.do{margin:6px 0;font-size:15px;color:#4d4d4f}.do:before{content:"KATE  ";font-weight:600;color:#c4642a;font-size:12.5px}'
       '.you{margin:6px 0;font-size:15px;color:#4d4d4f}.you:before{content:"YOU  ";font-weight:600;color:#6d6e70;font-size:12.5px}'
       '.ccq{background:#fbf7ec;border-left:4px solid #f2b631;padding:6px 14px;border-radius:4px;margin:6px 0;font-size:15px}.ccq:before{content:"CHECK  ";font-weight:600;color:#a77a0c;font-size:12.5px}'
       '.key{background:#f3f8f4;border-left:4px solid #4caf7a;padding:6px 14px;border-radius:4px;margin:6px 0;font-size:15px}.key:before{content:"KEY  ";font-weight:600;color:#2e7d50;font-size:12.5px}'
       '.pit{background:#fff4f2;border-left:4px solid #e06a50;padding:6px 14px;border-radius:4px;margin:6px 0;font-size:15px}.pit:before{content:"WATCH  ";font-weight:600;color:#b4472f;font-size:12.5px}'
       '.tr{margin:10px 0 0;font-size:15px;font-style:italic;color:#3a7bd5}.tr:before{content:"→ NEXT  ";font-style:normal;font-weight:600;font-size:12.5px}'
       '.tm{float:right;background:#f3f4f5;border-radius:12px;padding:1px 10px;font-size:13.5px;color:#4d4d4f}h3{font-size:16.5px;font-weight:500;color:#c4642a;margin:14px 0 4px}'
       '.dlg{background:#fffaf6;border:1.5px solid #e8894a;border-radius:6px;padding:6px 14px;margin:6px 0;font-size:15px;line-height:1.9}.dlg b{color:#c4642a}'
       'table.pl{border-collapse:collapse;width:100%;font-size:15px}table.pl td{border-top:1px solid #e3e3e3;padding:5px 8px;vertical-align:top}table.pl td:first-child{width:70px;font-weight:500}'
       'nav.toc{font-size:14.5px;margin:8px 0}nav.toc a{margin-right:12px}</style>')
def S(t): return '<div class="say">%s</div>' % t
def D(t): return '<div class="do">%s</div>' % t
def Y(t): return '<div class="you">%s</div>' % t
def C(t): return '<div class="ccq">%s</div>' % t
def K(t): return '<div class="key">%s</div>' % t
def W(t): return '<div class="pit">%s</div>' % t
def T(t): return '<div class="tr">%s</div>' % t
def H(t): return '<h3>%s</h3>' % t
def sec(id_, n, title, tm, *parts): return '<div class="sit" id="%s"><h2><span>%s</span>%s<span class="tm">%s</span></h2>%s</div>' % (id_, n, title, tm, "".join(parts))
def dlg(lines): return '<div class="dlg">%s</div>' % "<br>".join("<b>%s:</b> %s" % l for l in lines)

body = ('<body><header><div class="n">4.5</div><h1>Confirming an order — teacher’s script</h1><div class="tag">TEACHER</div></header>'
 '<div class="wrap"><p><a href="lesson.html">← Kate’s page</a> · <a href="teacher-speak.html">Short role cards for section 4</a></p>'
 '<nav class="toc"><a href="#w">Warm-up</a><a href="#s1">1 Lead-in</a><a href="#s2">2 Functional language</a><a href="#s3">3 Task</a><a href="#s4">4 Speaking</a><a href="#end">Wrap-up</a></nav>'
 '<div class="rules"><b>Lesson at a glance · 60 min</b><ul>'
 '<li><b>Outcome:</b> Kate can confirm order details with a client on a call and write an order confirmation message in Slack.</li>'
 '<li>The book teaches a confirmation <i>letter</i>; we practise the same functions as a <b>Slack Connect</b> message (a channel shared with a client).</li>'
 '<li>Sections 1–3: book context (Gadget Office Supplies). Section 4: our course case, Clearline × Lynx Logistics.</li>'
 '<li>Timing: warm-up 5 · section 1 7 · section 2 8 · section 3 12 · section 4 25 · wrap-up 3. Short on time? Move 3B to homework, never cut section 4.</li></ul></div>'

 + sec("w", "0", "Warm-up", "5 min",
   S("Hi Kate! Before we start, a quick question. When did you last confirm something important in writing at work: a deadline, a meeting, a decision?"),
   D("answers. Listen, react naturally."),
   S("And has it ever happened that you agreed one thing on a call, and then the email or message said something different?"),
   D("tells a story, or says no."),
   S("That’s exactly what today is about. Today’s topic is <b>confirming an order</b>. By the end of the lesson you’ll be able to confirm order details with a client on a call, and then write a short, clear confirmation in Slack. In the book it’s a letter, but in real life people use Slack or Teams, so we’ll do it as a Slack message."),
   C("Why do we confirm an order in writing? <i>(so both sides have a record; so there are no mistakes with numbers)</i>"),
   T("Open section 1 on your page."))

 + sec("s1", "1", "Lead-in · the Slack message", "7 min",
   S("Look at section 1. This is a message in a shared Slack channel. Anna works for a supplier, Gadget, and her client is Mr Chahal from a steel company in Mumbai. Slack Connect means the channel is shared between two companies."),
   S("First, just read the message. Don’t fill in anything yet. Tell me: what is Anna confirming, and what information is in the message?"),
   D("reads silently (about 1 min) and answers."),
   K("an order, #674190 · 1,000 units a week for 12 weeks · delivery every Monday to the factory in Mumbai, first delivery 5 Nov · $4.40 a unit with a 10% discount = $4,000 a month · payment 30 days after the invoice · T&amp;Cs attached"),
   S("Good. Now fill in the gaps with the words in the box. There are 8 gaps and 8 words. Use each word once. When you finish, click Check."),
   D("fills in the gaps, clicks Check. Wrong answers show a hint."),
   K("1 order · 2 received · 3 agreed · 4 Payment · 5 attached · 6 Thanks · 7 hesitate · 8 regards"),
   S("Let’s look at three phrases. <i>As agreed on our call last week.</i>"),
   C("Did they agree on the call, or are they agreeing now? <i>(on the call, before)</i> · So is it <i>as agreed</i> or <i>as we agree</i>? <i>(as agreed)</i>"),
   S("<i>Our T&amp;Cs are attached.</i>"),
   C("What does T&amp;Cs mean? <i>(terms and conditions)</i> · Where are they? <i>(in a file with the message)</i>"),
   S("<i>Don’t hesitate to message me here.</i>"),
   C("Does Anna want him to message her or not? <i>(yes, she wants him to)</i> · What comes after <i>hesitate to</i>? <i>(a verb: to message, to contact)</i>"),
   W("<i>Payment</i> takes a capital letter here because it starts a sentence. Mr Chahal is a client, but Anna writes <i>Hi Mr Chahal</i>: in Slack that is polite enough; in a letter it would be <i>Dear Mr Chahal</i>."),
   T("“So a good confirmation has a clear structure. Let’s look at the parts.” Go to section 2."))

 + sec("s2", "2", "Functional language", "8 min",
   S("A good confirmation always has the same parts in the same order: Greeting, Opening, Order details, Delivery details, Payment terms, Enclosures, Ending, Closing. Enclosures means documents you send with it."),
   C("What part is <i>Hi Mr Chahal</i>? <i>(Greeting)</i> · And <i>Best regards</i>? <i>(Closing)</i>"),
   S("In section 2, read each phrase and choose its part from the list. Then click Check."),
   D("chooses the function for 16 phrases, clicks Check."),
   K("Hi Mr Chahal 👋 / Hi team → Greeting · Quick confirmation of your order #674190 / Just confirming your order → Opening · 1,000 × 123/XC units… / Order #01: 5 chairs → Order details · delivery every Monday… / ETA: 5 May, warehouse… → Delivery details · Payment terms: 30 days… / paid by card on delivery → Payment terms · Our T&amp;Cs are attached / The invoice is in the thread → Enclosures · Thanks for your business! / If anything is unclear… → Ending · Best regards / Cheers → Closing"),
   S("Now look at the table under the exercise: <i>Letter → chat: what changes?</i> Read it with me. On the left is a formal letter, on the right a Slack message."),
   Y("go through the table row by row. Kate reads the right-hand column aloud."),
   S("So what changes and what stays the same?"),
   K("changes: shorter sentences, bullet points, <i>Hi</i> instead of <i>Dear</i>, <i>attached</i> instead of <i>we enclose</i>, maybe one emoji · stays: all the information, exact numbers, polite tone"),
   C("Mei is a new client. Would you write <i>Cheers</i> to her? <i>(no)</i> · <i>Hi Mei</i> or <i>Hi Ms Liang</i>? <i>(Ms Liang if you don’t know her well; Mei if you already use first names)</i> · What’s the difference between <i>attached</i> and <i>in the thread</i>? <i>(a file in this message vs. a reply under the message)</i>"),
   S("Last box: verbs with prepositions from the letter. Make a sentence about your work with two of them. For example: <i>I’m writing to my client about the deadline.</i>"),
   D("makes 2–3 sentences."),
   W("<i>deliver <b>to</b></i> a place · <i>thank sb <b>for</b> sth</i> · <i>look forward <b>to</b> working</i> (-ing, not infinitive). Correct these on the spot."),
   T("“Now you know the parts. Let’s see a message that gets them all wrong.” Go to section 3."))

 + sec("s3", "3", "Task · write a confirmation", "12 min",
   H("3A · What’s wrong with Tom’s message? (3 min)"),
   S("Tom works for the same supplier. He’s writing to Ms Liang, a new client from Lynx Logistics. Read his message. Imagine you’re Ms Liang. How do you feel when you get this?"),
   D("reads and reacts."),
   S("What exactly is wrong? Tell me, and how would you say it better?"),
   D("talks; no need to type. Then clicks Show ideas and compares."),
   K("too informal: hey!!, ur, lol, smth, too many emoji · no order number, product, quantity or price · <i>coming soon</i> → the exact date and place · <i>discount is ok</i> → 8% for orders over 80 units · <i>pay whenever</i> → 30 days after the invoice date · <i>some docs</i> → Our T&amp;Cs are attached · no polite ending"),
   H("3B · Write the confirmation (8 min)"),
   S("Now you write the message Tom should have written. Look at the order form and the handwritten notes in blue: they’re part of the task. Write 60 to 90 words. Under the box there’s a counter: it shows your word count and which parts of the message you already have. Try to get all eight."),
   C("What does the note <i>agreed at our meeting last week</i> tell you to write? <i>(As agreed at our meeting last week…)</i> · When did we get the order? <i>(this morning)</i> · What do we send with the message? <i>(our terms and conditions)</i>"),
   D("writes. Don’t interrupt; answer questions only."),
   Y("when she finishes, read it aloud or on screen. Praise one thing, correct 2–3 things."),
   S("Now click Show model answer and compare. What did you do differently? Is there a phrase in the model you want to steal?"),
   K("model: Hi Ms Liang 👋 Quick confirmation of your order #WT3488 — received this morning ✅ As agreed at our meeting last week: • 100 × PR765 printers at €230/unit • 8% discount (orders over 80 units) • delivery on 5 May to your warehouse in Felton Business Park. Payment terms: 30 days after the invoice date. Our terms &amp; conditions are attached 📎 Thanks for your business — we look forward to supplying you again! If anything is unclear, don’t hesitate to message me here. Best regards, Kate"),
   W("If she is still writing after 8–10 minutes, stop: <i>“Let’s finish this at home. Now the most important part.”</i> 3C (swap with a partner) is for groups; skip it."),
   T("“In real life, before you send this, you often call the client first. That’s our final task, with your own company.” Go to section 4."))

 + sec("s4", "4", "Speaking · Clearline × Lynx Logistics", "25 min",
   S("This is our course case. You are Kate, Team Lead, Quality and Delivery, at Clearline. Your client is Lynx Logistics in Gdańsk, and your contact is Mei Liang, Head of Operations. Look at the box <i>This speaking task</i>: today we practise confirming an order live on a call, reading back the details and politely correcting a mistake. Why? Because numbers get mixed up between the call and the invoice, and a three-minute call saves a wrong invoice."),
   H("4A · Prepare (2 min)"),
   S("Before the call you check the order in your CRM. Read the record and tick the details you must confirm with Mei."),
   D("reads the CRM record and ticks 7 details."),
   K("seats (120) · price per seat (€18) · discount (10%) · start date (12 January) · onboarding dates · payment terms (invoice 5 January, 30 days) · documents (T&amp;Cs, DPA)"),
   S("What could go wrong between the call and the invoice?"),
   D("answers: wrong number of seats, wrong discount, wrong date…"),
   S("And look at the handwritten note: <i>Mei asked about adding the Warsaw team later.</i> Keep that in mind."),
   H("4B · How a read-back call starts (4 min)"),
   S("Read how the call starts. Complete it with the phrases in the box, each phrase once. Then Check."),
   D("fills 6 gaps, clicks Check."),
   K("1 confirm · 2 let me read that back to you · 3 is that right? · 4 Sorry, I think there may be a small mistake. · 5 Just to double-check · 6 So, to sum up"),
   S("Let’s read it aloud. I’m Mei, you’re Kate."),
   Y("read the dialogue together once."),
   S("Now cover the text. Start the call yourself, just the first three lines."),
   C("Mei says something that isn’t in your notes. What do you say? <i>(Sorry, I think there may be a small mistake. In my notes it says…)</i> · Is <i>You are wrong</i> OK? <i>(no, too direct)</i> · You don’t know the answer to her question. What do you say? <i>(Let me check and come back to you.)</i>"),
   S("Look at the phrase bank: open, read back and check, correct politely, close. You’ll need all four groups on the call."),
   H("4C · The call (8 min) · you are Mei Liang"),
   S("Now the real call. I’m Mei. You call me on Google Meet. Your goals: confirm all seven details, notice if I get anything wrong and correct me politely, and close the call. Tick the phrases you use. Ready? Call me."),
   W("Play Mei: friendly but busy, another meeting in 10 minutes. Don’t prompt Kate. Wait for her to notice your mistakes."),
   dlg([("Mei", "Hi Kate! Yes, I have ten minutes. Go ahead."),
        ("Mei · mistake 1", "<i>(when she reads back 120 seats)</i> Hmm, 150, right? We’re adding the Warsaw team."),
        ("Expect", "Sorry, I think there may be a small mistake. In my notes it says 120…"),
        ("Mei", "<i>(if she offers to add Warsaw now)</i> How much more is that? … OK, let’s keep 120 now and add the 30 Warsaw seats in March. Can you send me a separate quote?"),
        ("Mei · mistake 2", "And the discount was 15%, I think?"),
        ("Expect", "Actually, we agreed on 10% on our call on 9 December."),
        ("Mei", "Ah yes, you’re right. 10% for annual payment."),
        ("Mei · request", "The training on 15 January is difficult for us. Can we do 13 and 14?"),
        ("Expect", "Let me check and come back to you."),
        ("Mei", "<i>(confirm the rest: €18 per seat, start 12 January, invoice 5 January, 30 days, T&amp;Cs + DPA. If she skips something:)</i> And what about the documents?"),
        ("Mei · close", "Great, thanks Kate. Send me everything in Slack, please."),
        ("Expect", "So, to sum up… I’ll send you a quick confirmation in our Slack channel today.")]),
   S("<i>(out of role)</i> OK, let’s stop. How did it go? Which phrases did you tick? Did you notice my two mistakes?"),
   Y("1-minute debrief: did all 7 details come up · did she catch both mistakes · did it sound polite · write down 2–3 language mistakes for feedback."),
   H("4D · Slack confirmation (6 min)"),
   S("Read the note under 4D: what happened after the call. Now write the confirmation to Mei in your Slack channel, 60 to 100 words. Use the details we agreed on the call, not the ones in the CRM. The counter shows which parts you still need."),
   C("How many seats? <i>(120 now)</i> · What about Warsaw? <i>(30 seats in March, separate quote)</i> · Training dates? <i>(13 and 14 January)</i> · Discount? <i>(10%)</i>"),
   D("writes, then clicks Show model answer and compares."),
   K("model: Hi Mei 👋 Quick confirmation of your order #CL-2412, as agreed on our call today: • Clearline Pro, annual plan, 120 seats at €18/seat/month • 10% discount for annual payment → €23,328/year • start date: 12 January • 2 live onboarding sessions for your team leads: 13 and 14 January. Payment terms: invoice on 5 January, 30 days. Our T&amp;Cs and the DPA are attached 📎 I’ll send a separate quote for the 30 Warsaw seats in the thread. Thanks for your business! Don’t hesitate to message me here. Best regards, Kate"),
   H("4E · Report back (3 min) · you are Oleh, Head of Sales"),
   S("Last step. I’m Oleh, your Head of Sales. We have a quick Slack huddle. Give me a 45-second update: what the client ordered, what changed on the call, and the next steps. Use the three-part box. Press the timer when you start."),
   dlg([("Oleh", "Hi Kate, quick update on Lynx? I’ve got a minute."),
        ("Kate", "<i>(45 seconds: Quick update on Lynx Logistics… There was a mix-up about…, but we sorted it out… Next steps…)</i>"),
        ("Oleh · one question", "So what’s the total for this year? / When will Warsaw join? / Did they sign the DPA?"),
        ("Oleh · if over 45 s", "Sorry, Kate, in one sentence: what’s the next step?")]),
   K("model update: Quick update on Lynx Logistics. Mei has confirmed the order: Clearline Pro, 120 seats, €18 a seat with a 10% discount, so about €23,000 a year. There was a mix-up about the number of seats and the discount, but we sorted it out: 120 seats now, and the Warsaw team, 30 more seats, in March. We start on 12 January, onboarding is on 13 and 14 January. Next steps: I’ve sent the confirmation in Slack, and I’ll send the quote for Warsaw by Friday."),
   T("Out of role: wrap-up."))

 + sec("end", "✓", "Wrap-up and homework", "3 min",
   S("Great work. Let’s look back at the outcome: can you confirm order details on a call and in Slack? What three phrases will you use at work this week?"),
   D("names three phrases."),
   S("Scroll to the bottom of your page and rate yourself: how well can you confirm an order on a call and in Slack?"),
   Y("give 1–2 pieces of feedback from your notes: one thing she did well, one thing to fix."),
   S("For homework: if you didn’t finish 3B, finish it. And if you like, write a Slack confirmation of a real agreement from your work this week: a meeting, a deadline, or a task handover. Use the same structure."))
 + '</div></body></html>')
open(sys.argv[1], "w").write(HEAD.replace("</head>", CSS + "</head>") + body)
print("ok")
