# -*- coding: utf-8 -*-
"""Teacher's book for the whole B1 4.5 Updated lesson (Kate, course case Clearline x Lynx).
Usage: python3 build_b1_teacher_4-5_full.py OUT_HTML"""
import sys, os
HEAD = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "teacher_head_4-5.html")).read()
HEAD = HEAD.replace('lang="uk"', 'lang="en"').replace("<title>4.5 Speaking — Teacher’s script</title>", "<title>4.5 Confirming an order — Teacher’s book</title>")
CSS = ('<style>.key{background:#f3f8f4;border-left:4px solid #4caf7a;padding:6px 14px;border-radius:4px;margin:8px 0;font-size:15px}'
       '.pit{background:#fff4f2;border-left:4px solid #e06a50;padding:6px 14px;border-radius:4px;margin:8px 0;font-size:15px}'
       '.say{background:#f4f7fc;border-left:4px solid #3a7bd5;padding:6px 14px;border-radius:4px;margin:8px 0;font-size:15px}'
       '.tm{float:right;background:#f3f4f5;border-radius:12px;padding:1px 10px;font-size:13.5px;color:#4d4d4f}'
       'table.pl{border-collapse:collapse;width:100%;font-size:15px}table.pl td{border-top:1px solid #e3e3e3;padding:5px 8px;vertical-align:top}table.pl td:first-child{width:70px;font-weight:500}'
       '.sit ul{margin:4px 0;padding-left:20px}.sit li{margin:3px 0}</style>')
def block(n, title, tm, what, say, does, key="", pit=""):
    return ('<div class="sit"><h2><span>%s</span>%s<span class="tm">%s</span></h2>'
            '<p class="set"><b>What it is:</b> %s</p>'
            '<div class="say"><b>How to explain it to Kate</b><br>%s</div>'
            '<p class="g"><b>What she does:</b></p><ul>%s</ul>%s%s</div>') % (
        n, title, tm, what, say, "".join("<li>%s</li>" % d for d in does),
        ('<div class="key"><b>Answer key</b><br>%s</div>' % key) if key else "",
        ('<div class="pit"><b>Watch out for</b><ul>%s</ul></div>' % "".join("<li>%s</li>" % p for p in pit)) if pit else "")
body = ('<body><header><div class="n">4.5</div><h1>Confirming an order — teacher’s book</h1><div class="tag">TEACHER</div></header>'
 '<div class="wrap"><p><a href="lesson.html">← Kate’s page</a> · <a href="teacher-speak.html">Role-play script for section 4 →</a></p>'
 '<div class="rules"><b>The lesson in brief</b><ul>'
 '<li>Topic: confirming a client’s order in writing. The book uses a letter; we use a message in Slack Connect (a channel shared with the client) instead.</li>'
 '<li><b>Outcome:</b> Kate can confirm order details with a client on a call and write an order confirmation message in Slack.</li>'
 '<li>Unit 4 logic (Going global): the company enters a new market → new clients → the first order must be confirmed with no mistakes in the numbers.</li>'
 '<li>Sections 1–3 come from the book (Gadget Office Supplies); section 4 is our course case: Clearline × Lynx Logistics.</li></ul></div>'
 '<div class="sit"><h2><span>⏱</span>60-minute plan</h2><table class="pl">'
 '<tr><td>5 min</td><td>Warm-up: <i>When did you last confirm something important in writing at work? What went wrong?</i></td></tr>'
 '<tr><td>7 min</td><td><b>1</b> Lead-in: Slack message with gaps</td></tr>'
 '<tr><td>8 min</td><td><b>2</b> Functional language: parts of the message + the “letter → chat” table</td></tr>'
 '<tr><td>12 min</td><td><b>3A</b> Tom’s bad message (orally) + <b>3B</b> her own message to Ms Liang. Skip 3C</td></tr>'
 '<tr><td>25 min</td><td><b>4</b> Speaking: prepare, call Mei, Slack message, update to Oleh</td></tr>'
 '<tr><td>3 min</td><td>Wrap-up and self-assessment at the bottom of the page</td></tr></table>'
 '<p class="g">Short on time? <b>Set 3B as homework</b> (it has a model answer): she writes a Slack message in 4D anyway. Don’t cut section 4: the lesson must end with her speaking.</p></div>'
 + block("1", "Lead-in · Slack message", "7 min",
   "A ready-made order confirmation in a Slack channel shared with the client. 8 gaps, words in the box. She sees what a good confirmation looks like before any rules.",
   "<i>This is a real situation: Anna from a supplier confirms an order in a Slack channel shared with the client. Read it first, then fill in the gaps with the words in the box.</i><br>"
   "Explain in one sentence: <i>Slack Connect is a channel shared with people from another company.</i> There’s a hint under the exercise.",
   ["reads the whole message first, without filling in", "fills in the 8 words and clicks Check", "you ask: <i>What information is in this message? Is anything missing?</i> (order number, quantity, price, delivery, payment, documents)"],
   "1 order · 2 received · 3 agreed · 4 Payment · 5 attached · 6 Thanks · 7 hesitate · 8 regards",
   ["<b>As agreed</b> (не <i>as we agree</i>) — a past agreement.", "<b>don’t hesitate to</b> + verb: <i>don’t hesitate to message me</i>.", "<b>Payment terms</b> with a capital letter: it starts the sentence."])
 + block("2", "Functional language", "8 min",
   "16 phrases; for each she chooses which part of the message it is: Greeting, Opening, Order details, Delivery details, Payment terms, Enclosures, Ending, Closing. Under the exercise: the “letter → chat” table and a box of verbs + prepositions.",
   "<i>A good confirmation always has the same parts, in the same order. Which part is each phrase?</i><br>"
   "After Check, go through the “Letter → chat” table: what’s in the letter, what’s in the chat. Key point: <b>the chat is shorter, but the information is the same and just as precise</b>.",
   ["chooses the function for each line, then Check", "with the table, you ask: <i>Which one would you use with Mei, a new client? Which with a colleague?</i>", "verbs + prepositions box: quickly aloud, she makes sentences with 2–3 of them"],
   "Hi Mr Chahal / Hi team → Greeting · Quick confirmation… / Just confirming… → Opening · 1,000 × 123/XC… / Order #01: 5 chairs → Order details · delivery every Monday… / ETA: 5 May… → Delivery details · Payment terms… / paid by card on delivery → Payment terms · T&amp;Cs are attached / invoice is in the thread → Enclosures · Thanks for your business! / If anything is unclear… → Ending · Best regards / Cheers → Closing",
   ["<b>Cheers</b> — only with people you know well; not with a new client.", "<b>attached</b> (file in the message) vs <b>in the thread</b> (separately, in the thread).", "Emoji: 1–2 max, and never instead of words.", "New client → <i>Mr / Ms + surname</i>; a client you know → first name."])
 + block("3", "Task · write a confirmation", "12 min",
   "<b>A:</b> Tom’s very bad message (slang, no numbers, “pay whenever”). <b>B:</b> using the order form and handwritten notes, she writes her own confirmation to Ms Liang, 60–90 words. <b>C:</b> swap with a partner; skip it in a 1:1.",
   "<b>3A:</b> <i>Imagine you are Ms Liang and you get this message. How do you feel? What’s wrong with it?</i> Discuss orally; no need to write. Then click <b>Show ideas</b>.<br>"
   "<b>3B:</b> <i>Now write it properly. Use the order form and the handwritten notes. Check the counter under the box: it shows which parts are still missing.</i>",
   ["3A: she names 5–7 problems (tone, numbers, date, discount, payment, documents)", "3B: she writes; the counter under the box shows words and the 8 parts; ✓ when it’s 60–90 words with all parts", "after 3B: you read it and correct 2–3 things, then she opens the model and compares"],
   "3A: too informal (hey!!, ur, lol) · no order number, product, quantity or price · coming soon → exact date and place · discount is ok → 8% for orders over 80 units · pay whenever → 30 days after the invoice date · some docs → T&amp;Cs attached · no polite ending.<br>"
   "3B: the model opens with the Show model answer button.",
   ["The handwritten notes on the form are part of the task: “agreed at our meeting last week”, “order received this morning”, “send T&amp;Cs”, “thank her”.", "Typical mistakes: <i>deliver to</i> + place; <i>thank you for</i> + noun; <i>look forward to supplying</i> (-ing).", "If she’s still writing after 10 min, stop and let her finish at home."])
 + block("4", "Speaking · Clearline × Lynx", "25 min",
   "The final task, on our course case. Kate is Team Lead at Clearline; the client is Lynx Logistics, contact Mei Liang. Before sending the confirmation she calls Mei and reads the details back. Mei gets 2 numbers wrong; Kate must notice and correct them politely. Then she writes the Slack message and gives her manager Oleh a 45-second update.",
   "<i>In real life we don’t just send a confirmation. First we call the client and read the details back, because numbers get mixed up. Today you call Mei, then write the Slack message, then give Oleh a quick update.</i><br>"
   "Show the “This speaking task” box at the top of the section: what we practise, why, and what she takes away.",
   ["<b>4A (2 хв):</b> reads the CRM record and ticks the 7 details to confirm", "<b>4B (4 хв):</b> completes the dialogue with the phrases, Check; you read it aloud together, then she says the opening without the text", "<b>4C (8 хв):</b> the call. You are Mei. Your 2 mistakes and 1 request are in the <a href=\"teacher-speak.html\">role-play script</a>. She ticks the phrases she used", "<b>4D (6 хв):</b> writes the Slack message with what you agreed on the call (120 seats, 10%, start 12 January, training 13 and 14 January, separate quote for Warsaw)", "<b>4E (3 хв):</b> you are Oleh; she speaks for 45 seconds with the timer on her page"],
   "4B: 1 confirm · 2 let me read that back to you · 3 is that right? · 4 Sorry, I think there may be a small mistake. · 5 Just to double-check · 6 So, to sum up<br>"
   "4C correct figures: 120 seats (not 150), 10% (not 15%), start 12 January, invoice 5 January, €23,328 a year.",
   ["Don’t prompt during the call: wait for her to notice the mistake herself. If she doesn’t, ask after the call: <i>Did Mei say anything that’s not in your notes?</i>", "Correcting a client must be polite: <i>In my notes it says…</i>, not <i>You are wrong</i>.", "In 4D the counter shows the parts; what matters is the figures agreed on the call, not the CRM ones.", "The last word of the lesson is her spoken update in 4E."])
 + '<div class="sit"><h2><span>✓</span>Wrap-up and homework</h2>'
 '<p class="set">Ask: <i>What three phrases will you use at work this week?</i> She does the self-assessment at the bottom of the page.</p>'
 '<p class="g"><b>Homework:</b> 3B if you didn’t finish it, and optionally a Slack confirmation of a real agreement from her own work (a meeting, a deadline, a task handover) using the same template.</p></div>'
 '</div></body></html>')
open(sys.argv[1], "w").write(HEAD.replace("</head>", CSS + "</head>") + body)
print("ok")
