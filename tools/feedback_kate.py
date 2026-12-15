GOAL = {"level": 3, "label": "B1+ / B2 next"}

# What we work on until it becomes automatic (shown on every feedback page; a lesson can override with "focus")
FOCUS = [
 ("1. The small words: a / an / the", "<i>the weather, a long trip, a different country, your warehouse</i>. A singular noun almost never stands alone."),
 ("2. The verb after the subject", "he / she / it + <b>-s</b>: <i>Mr Chahal understands</i>. Plural + <b>are</b>: <i>the printers are coming</i>. Negative with <b>don’t / doesn’t</b>: <i>the cat doesn’t go</i>."),
 ("3. The right word, not the Ukrainian one", "<i>miserable weather</i> (not embarrassed), <i>time to recover</i> (not renovation), <i>approval</i> (not approvement), <i>longer than I expected</i>.")]

U = lambda t: '<span class="ua">%s</span>' % t

LESSONS = [{
 "date": "2026-12-15", "datehuman": "15 December 2026",
 "title": "Confirming an order: a Slack message to a client",
 "points": ["Order confirmation in a Slack Connect channel", "Letter or chat: Dear vs Hi, We are writing vs Quick confirmation", "New words: hesitate, T&Cs, payment terms", "Your own confirmation for Ms Liang", "Speaking speed: about 78 words/min"],
 "lead": "A writing lesson: how to confirm an order in a shared Slack channel with a client. You already knew most of the business words (invoice, payment terms, discount, T&Cs), you filled in Anna’s message almost without help, and you built your own confirmation for Ms Liang with the right parts in the right order. The main thing to work on now is the small words: <i>the</i>, <i>a</i>, <i>to</i>, and the verb after <i>he / she / they</i>.",
 "level": {"overall": 2.0, "label": "B1",
   "skills": [("Speaking · accuracy", 1.7, "B1−"), ("Speaking · fluency", 2.0, "B1"), ("Listening", 2.5, "B1"), ("Vocabulary", 2.3, "B1"), ("Grammar", 1.7, "B1−"), ("Pronunciation", 2.0, "B1")],
   "note": "Starting point on this page. AI estimate from the lesson recording (CEFR descriptors), checked by your teacher. Part of the lesson was in Ukrainian, so the estimate is approximate."},
 "speed": {"wpm": 78, "fillers": 10, "fillgoal": 8, "real": 70, "share": 40,
   "note": "First measurement. Most of your speaking today was reading and building a message, which is always slower than free talk.",
   "tip": "<b>A good start for B1.</b> When you build a sentence, you often repeat the start: <i>It’s. It’s a. It’s…</i> Try to say the whole idea in your head first, then say it once. A thinking phrase helps too: <i>Let me think… / So…</i>"},
 "better": [
   "You corrected yourself: <i>Cat not go to the trash</i> → <i>Cat doesn’t like trash.</i>",
   "You fixed the order line by yourself: <i>Include in…</i> → <i>Including discount.</i>",
   "You took new words at once and used them: <i>Miserable. Oh, miserable weather.</i> · <i>Abbreviations. A lot of abbreviations.</i>",
   "You asked when you didn’t know a word: <i>What do you mean, hesitate?</i>"],
 "well": [
   "<b>Clear description:</b> <i>It was rainy, windy and snowy.</i>",
   "<b>A real if-sentence:</b> <i>If I go by car, it’s not traveling.</i>",
   "<b>You explain your reasons:</b> <i>It’s because it’s a long distance.</i>",
   "<b>A superlative, correct:</b> <i>my longest trip by car</i>.",
   "<b>Slack phrases you read and used well:</b> <i>Thank you for your business. If anything is unclear, don’t hesitate to message me here.</i> · <i>As agreed at our meeting last week.</i> · <i>Payment terms: 30 days after the invoice date.</i>",
   "<b>You know the business words:</b> invoice, payment terms, discount, unit price, T&Cs (terms and conditions).",
   "<b>Polite and natural:</b> <i>One second, please. · Yes, sure.</i>"],
 "did": [
   "<b>Small talk:</b> the weekend, weather words (<i>miserable weather</i>) and what counts as <i>travelling</i>.",
   "<b>Lead-in 1:</b> Anna’s order confirmation in a Slack Connect channel. What is she confirming? Then 8 gaps with the words in the box.",
   "<b>New word:</b> <i>hesitate</i>: <i>Don’t hesitate to message me here. I hesitated before answering.</i>",
   "<b>Functional language 2:</b> the parts of the message, and letter vs chat: <i>Dear Mr Chahal / Hi Mr Chahal</i>, <i>We are writing to confirm… / Quick confirmation of…</i>",
   "<b>Task 3:</b> Tom’s message is too informal for a client. You wrote a new confirmation for Ms Liang from the order form and compared it with the model answer.",
   "<b>Phrases for the call:</b> <i>Is now a good time? Let me read that back to you. …, is that right? Just to double-check… Sorry, I think there may be a small mistake.</i>"],
 "errors": [
   ("1. a / an / the", "But weather was not good. · it’s long trip · it was three days trip · Delivery on 5th of May to warehouse Felton business Park", "But the weather wasn’t good. · it’s a long trip · it was a three-day trip " + U("a + число-day, без -s") + " · Delivery on 5 May to your warehouse in Felton Business Park"),
   ("2. he / she / it + -s, plural + are " + U("найважливіше"), "Then Mr Chahal understand what will be and how it cost. · Printers which you ordered … coming soon.", "Then Mr Chahal understands what he will get and how much it costs. · The printers which you ordered are coming soon."),
   ("3. don’t / doesn’t", "Cat not go to the trash.", "The cat doesn’t go near the trash."),
   ("4. to + verb", "We are writing confirm your order. · can to confirm", "We are writing to confirm your order. · can confirm"),
   ("5. Wrong word", "it’s so embarrassed (about the weather) · I need more time for renovation. · Needs approvement · longer than I want and expanded · it’s just informed message", "It was miserable / awful weather. · I need more time to recover. " + U("renovation = ремонт") + " · She needs approval. · longer than I expected · it’s just for information"),
   ("6. Slack confirmation phrases", "Sent you in attachment. · Our terms and condition · Include the 10% discount · As agreed before at our meeting last week", "Our T&Cs are attached 📎 · Our terms and conditions · including the 10% discount " + U("incl. = including") + " · As agreed at our meeting last week"),
   ("7. then or when", "Then I go to different country by plane, it’s traveling.", "When I go to a different country by plane, it’s travelling. " + U("when = коли, then = потім")),
   ("8. go on vacation, like + -ing", "If I go to vacation, I prefer plane. · I like travel by car.", "When I go on vacation, I prefer to fly. · I like travelling by car.")],
 "checktip": "Before you send a Slack message, check the small words: <i><b>the</b> weather, <b>a</b> long trip, writing <b>to</b> confirm, the printers <b>are</b>, Mr Chahal understand<b>s</b></i>.",
 "rules": [
   ("1. An order confirmation in Slack", "<div class='tbl'><table><tr><th>Part</th><th>Phrase</th></tr>"
      + "".join("<tr><td>%s</td><td><i>%s</i></td></tr>" % r for r in [("Greeting", "Hi Ms Liang 👋"), ("Opening", "Quick confirmation of your order #WT3488, received this morning ✅"), ("Order details", "As agreed at our meeting last week: 100 × PR765 printers at €230/unit"), ("Delivery", "delivery on 5 May to your warehouse in Felton Business Park"), ("Payment terms", "Payment terms: 30 days after the invoice date."), ("Enclosures", "Our T&Cs are attached 📎"), ("Ending", "Thanks for your business! If anything is unclear, don’t hesitate to message me here."), ("Closing", "Best regards, Kate")])
      + "</table></div><p>Short lines, numbers in bold, full information, no slang, 1–2 emoji at most.</p>"),
   ("2. Letter or chat?", "<div class='tbl'><table><tr><th>Letter (formal)</th><th>Chat (semi-formal)</th></tr><tr><td><i>Dear Mr Chahal,</i></td><td><i>Hi Mr Chahal 👋 / Hi Mei</i></td></tr><tr><td><i>We are writing to confirm your order…</i></td><td><i>Quick confirmation of your order #…</i></td></tr><tr><td><i>We enclose…</i></td><td><i>… attached 📎 / in the thread 🧵</i></td></tr><tr><td><i>Please do not hesitate to contact us.</i></td><td><i>Don’t hesitate to message me here.</i></td></tr><tr><td><i>Yours sincerely,</i></td><td><i>Best regards, / Thanks,</i></td></tr></table></div><p>A new client: <b>Mr / Ms + surname</b>. A client you know well: first name.</p>"),
   ("3. hesitate", "<ul><li><b>hesitate</b> = вагатися, не наважуватися</li><li><i>Don’t hesitate to message me here.</i> = Пишіть, якщо щось треба.</li><li><i>I hesitated before answering.</i></li></ul>"),
   ("4. a / an / the", "<ul><li><b>the</b> = we both know which: <i>the weather, the invoice, the printers you ordered</i>.</li><li><b>a / an</b> = one of many: <i>a long trip, a different country, a small mistake</i>.</li><li>Before a place, often <b>your / our</b>: <i>to your warehouse, to your factory</i>.</li></ul>"),
   ("5. The verb after the subject", "<ul><li>he / she / it + <b>-s</b>: <i>Mr Chahal understands. It costs €230.</i></li><li>Plural + <b>are</b>: <i>The printers are coming. Our T&Cs are attached.</i></li><li>Negative: <b>don’t / doesn’t + verb</b>: <i>The cat doesn’t go there.</i> Never <s>cat not go</s>.</li><li>Question inside a sentence: <i>how much it costs</i> (not <s>how it cost</s>).</li></ul>"),
   ("6. to + verb, or no to", "<ul><li><b>to</b> = щоб: <i>We are writing <b>to</b> confirm your order. I need time <b>to</b> recover.</i></li><li><b>can / should / will + verb</b>, no <i>to</i>: <i>We can confirm.</i></li><li><b>like / enjoy + -ing</b>: <i>I like travelling by car.</i></li></ul>"),
   ("7. then or when", "<ul><li><b>when</b> = коли: <i>When I go by plane, it’s travelling.</i></li><li><b>then</b> = потім / тоді: <i>First we check the order, then we send the confirmation.</i></li></ul>"),
   ("8. The right word", "<ul><li><b>miserable / awful weather</b> = жахлива погода. <b>embarrassed</b> = ніяково (about people).</li><li><b>recover / rest</b> = відновитися. <b>renovation</b> = ремонт.</li><li><b>approval</b> / <b>approve</b>. There is no <i>approvement</i>.</li><li><b>longer than I expected</b> = довше, ніж я думала.</li><li><b>just for information</b> = просто для інформації.</li></ul>"),
   ("9. Small phrases", "<ul><li><b>terms and conditions</b> (T&Cs), always plural</li><li><b>as agreed at</b> our meeting / <b>on</b> our call last week</li><li><b>including</b> the 10% discount</li><li><b>30 days after the invoice date</b></li><li><b>go on vacation</b> (not go to vacation)</li></ul>"),
   ("10. Phrases for the call (next time)", "<ul><li><i>Thanks for taking the time. Is now a good time?</i></li><li><i>I’d just like to confirm the details of your order.</i></li><li><i>Let me read that back to you. So that’s …, is that right?</i></li><li><i>Just to double-check, …</i></li><li><i>Sorry, I think there may be a small mistake. In my notes it says …</i></li><li><i>So, to sum up, … I’ll send you a quick confirmation in our Slack channel today.</i></li></ul>")],
 "extra": [("This week, before Thursday", "<ol><li><b>Homework 4.5</b> (about 30 minutes): <a href='../lessons/4-5/all/hw.html'>open it here</a>. Read-back phrases, your own sentences from Monday, a professional Slack message.</li>"
   "<li><b>Voice message</b> in Telegram, 45 seconds: confirm the Baltic Freight order (part 4 of the homework). Don’t read, just talk.</li>"
   "<li><b>Say the call phrases aloud</b> once a day: <i>Is now a good time? Let me read that back to you. …, is that right? Just to double-check… Sorry, I think there may be a small mistake. In my notes it says…</i></li>"
   "<li><b>Before you send a Slack message at work</b>, check the small words: <i>the, a, to, are, -s</i>.</li></ol>")],
 "next": "<b>Thursday, 17 December.</b> We finish 4.5: first Task 3C (your message for Ms Liang next to the model: which phrases did you use?), then part 4: you check the CRM record, practise the read-back, call Mei (I play her), write the Slack confirmation and give your manager a 45-second update."},
]
