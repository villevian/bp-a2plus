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
{
 "date": "2026-12-17", "datehuman": "17 December 2026",
 "title": "Free talk: a day off, a sleepy cashier and Christmas plans",
 "points": ["Free conversation, no textbook today", "A story in the past: the gas station", "Have something done: I’ve had my hair dyed", "Holidays in Bulgaria and a trip to Bucharest", "New words: day off, dye, canteen, decorate, fair", "Speaking speed: about 85 words/min"],
 "lead": "A conversation lesson. You talked for most of the English part: your day off, your hair, a funny story about a sleepy cashier at a gas station, why so many places close for the holidays in Bulgaria, and your plan to go to Bucharest. Your story was easy to follow: you kept it in the past, gave the time (<i>5 or 6 AM, really early</i>), the people’s words and the ending. You spoke faster and more freely than on Tuesday. The things to work on are the same small ones: past forms of irregular verbs (<i>told, fell asleep, got</i>), <i>in the morning</i>, <i>go on vacation</i>.",
 "level": {"overall": 2.0, "label": "B1",
   "skills": [("Speaking · accuracy", 1.8, "B1−"), ("Speaking · fluency", 2.3, "B1"), ("Listening", 2.5, "B1"), ("Vocabulary", 2.2, "B1"), ("Grammar", 1.8, "B1−"), ("Pronunciation", 2.0, "B1")],
   "note": "AI estimate from the English part of the lesson (about 19 minutes), checked by your teacher. Free talk shows your real speaking better than reading, and it looks like a solid B1."},
 "speed": {"wpm": 85, "fillers": 15, "fillgoal": 8, "real": 71, "share": 44, "kind": "free talk",
   "note": "Faster than on Tuesday (78), because today was free talk, not building a written message. You spoke for almost half of the English part.",
   "tip": "<b>Good flow in your story.</b> The <i>uh</i> mostly comes before a verb in the past: <i>she, uh, took… she said, uh…</i>. Learn the past forms you need most as a set (<i>told, fell asleep, got, paid, waited</i>), and the story will run without stops."},
 "better": [
   "You took Vale’s correction at once: <i>I have had my hair colored.</i> → <i>Dyed.</i>",
   "You fixed yourself in the middle of a sentence: <i>it’s wrote in, it’s written in…</i>",
   "You picked up new words and repeated them: <i>Day off. · Canteen. · Decorate it. · Fair.</i>",
   "You told a whole story in English from start to finish, not in Russian."],
 "well": [
   "<b>A story in the past, well built:</b> <i>It was maybe 5 or 6 AM, really early. … This girl opened her eyes… She waited maybe 10 minutes. After that, she said, “Give me my coffee, please. I paid for it.”</i>",
   "<b>Have something done:</b> <i>I have had my hair colored.</i> (very natural: <i>I’ve had my hair dyed.</i>)",
   "<b>Linking words:</b> <i>firstly, we need to… after that, we could…</i> · <i>because a lot of people stay at home or go … to different countries</i>.",
   "<b>Future plans with hope:</b> <i>I hope we will go to Bucharest for 3 days. We will visit a spa.</i>",
   "<b>Superlatives, correct:</b> <i>It’s the biggest spa in Romania.</i> · <i>the biggest Christmas market</i>.",
   "<b>A nice expression:</b> <i>In Bulgaria, it’s a different vibe.</i>",
   "<b>Natural short answers:</b> <i>Yes, sure, because it’s Christmas holidays. A lot of people will be there.</i>",
   "<b>A possibility with could:</b> <i>If they have enough time, they could go to…</i>"],
 "did": [
   "<b>Small talk:</b> your day off yesterday and your new hair colour. New: <i>a day off</i>, <i>dye my hair</i>, <i>have my roots done</i>.",
   "<b>Your story:</b> your friend at a gas station early in the morning, a cashier who fell asleep, and the coffee that came 10 minutes later. We compared it with service in Italy and Bulgaria.",
   "<b>Holidays in Bulgaria:</b> why cafés and canteens close from 25 December to the middle of January. New: <i>canteen</i>, <i>vacation</i>.",
   "<b>Christmas plans:</b> the tree (<i>decorate</i>), a trip to Bucharest, a big spa, Christmas fairs in Romania. New: <i>fair</i> (ярмарка) vs <i>it’s not fair</i> (нечесно), <i>I wish I went there</i>."],
 "errors": [
   ("1. Past forms " + U("найважливіше"), "my friend tell me a story · she closed her eyes and sleeped · She telling coffee my friend took only after 5 or 10 minutes", "my friend told me a story · she closed her eyes and fell asleep " + U("fall asleep = заснути, past: fell asleep") + " · My friend got her coffee only 5 or 10 minutes later."),
   ("2. Have something done", "my roots renovate, and hair a little cut it", "I had my roots done and my hair cut a little. " + U("have + річ + 3-тя форма = мені зробили")),
   ("3. Passive", "it’s wrote in (on the box)", "it’s written on the box"),
   ("4. Prepositions", "at the morning · go to vacation · visited gas station", "in the morning · go on vacation · went to a gas station"),
   ("5. a / an / the", "Girl opened the eyes · near the Bucharest", "The girl opened her eyes · near Bucharest " + U("місто без the")),
   ("6. Dates and verbs", "Почивен started 25th of December and end 10 or 15 of January · they will open our doors after 15 days", "The holiday starts on 25 December and ends on 10 or 15 January. · They will open their doors after 15 days."),
   ("7. our or their", "they will open our doors", "they will open their doors " + U("they → their"))],
 "checktip": "When you tell a story, check the verbs: <i>she <b>told</b> me, she <b>fell</b> asleep, she <b>got</b> her coffee, she <b>paid</b> for it</i>.",
 "rules": [
   ("1. Irregular past forms for stories", "<div class='tbl'><table><tr><th>Now</th><th>Past</th><th>Example</th></tr>"
      + "".join("<tr><td>%s</td><td><b>%s</b></td><td><i>%s</i></td></tr>" % r for r in [("tell", "told", "My friend told me a funny story."), ("fall asleep", "fell asleep", "She closed her eyes and fell asleep."), ("get", "got", "She got her coffee 10 minutes later."), ("pay", "paid", "I paid for it."), ("go", "went", "She went to a gas station."), ("take", "took", "I took a day off.")])
      + "</table></div>"),
   ("2. Have something done", "<ul><li>Someone else does it for you: <b>have + thing + 3rd form</b>.</li><li><i>I’ve had my hair dyed. I had my roots done. I had my hair cut a little.</i></li><li>Compare: <i>I dyed my hair</i> = I did it myself.</li></ul>"),
   ("3. Small prepositions", "<ul><li><b>in</b> the morning / <b>at</b> 6 AM / <b>on</b> 25 December</li><li><b>go on</b> vacation / <b>go to</b> Bucharest</li><li><b>go to</b> a gas station (not visit)</li><li>near Bucharest (cities have no <i>the</i>)</li></ul>"),
   ("4. Words from today", "<ul><li><b>a day off</b> = вихідний: <i>I took a day off yesterday.</i></li><li><b>dye</b> my hair = фарбувати волосся</li><li><b>a canteen</b> = їдальня</li><li><b>decorate</b> the tree = прикрасити ялинку</li><li><b>a fair</b> = ярмарок: <i>a Christmas fair</i>. Also fine: <i>a Christmas market</i>. <b>It’s not fair</b> = це нечесно.</li><li><b>a different vibe</b> = інша атмосфера</li></ul>"),
   ("5. I wish", "<ul><li><b>I wish I went there.</b> = Шкода, що я туди не їду / як би я хотіла туди поїхати.</li><li><i>I wish I had more time. I wish I lived near the sea.</i></li><li>After <b>I wish</b>, the verb goes one step back: <i>go → went, have → had</i>.</li></ul>")],
 "extra": [],
 "next": "<b>Next lesson.</b> We go back to 4.5: Task 3C (your message for Ms Liang next to the model), then part 4: the CRM record, the read-back, a call with Mei (I play her), the Slack confirmation and a 45-second update for your manager."},
{
 "date": "2026-12-29", "datehuman": "29 December 2026",
 "title": "Free talk: Romania vs Varna, a Christmas market and Harry Potter",
 "points": ["Free conversation, no textbook today", "Your trip: Craiova, Bucharest, Ruse", "Why Romania is better for tourists than Varna", "The new Harry Potter TV show: the Dursleys, Snape, Bellatrix", "Main focus: never miss is / are", "Speaking speed: about 80 words/min"],
 "lead": "A conversation lesson before the holidays. You compared Varna and Romania for tourists, told me about your family trip to Craiova, Bucharest and Ruse (one night in each city, and you were the driver), described the Christmas market in Craiova with Santa Claus flying over it, and we talked about the new Harry Potter TV show. You gave reasons and examples, and you were easy to follow. One thing came up again and again: the verb <i>is / are</i> was missing (<i>Romania more beautiful</i>, <i>local food not tasty</i>). That is your main focus now.",
 "level": {"overall": 2.0, "label": "B1",
   "skills": [("Speaking · accuracy", 1.8, "B1−"), ("Speaking · fluency", 2.2, "B1"), ("Listening", 2.5, "B1"), ("Vocabulary", 2.2, "B1"), ("Grammar", 1.8, "B1−"), ("Pronunciation", 2.0, "B1")],
   "note": "AI estimate from the English part of the lesson (about 30 minutes; the rest was in Russian), checked by your teacher. Free talk shows your real speaking, and it is a steady B1."},
 "speed": {"wpm": 80, "fillers": 14, "fillgoal": 8, "real": 68, "share": 40, "kind": "free talk",
   "note": "About the same as on 17 December. Part of the lesson was in Russian, so the numbers are approximate.",
   "tip": "<b>You keep talking even when you look for a word</b>, and that is good. The <i>uh</i> often comes before an adjective: <i>Romania, uh, more beautiful</i>. Put <b>is</b> there instead: <i>Romania <b>is</b> more beautiful</i>. It gives you a second to think and makes the sentence correct."},
 "better": [
   "You corrected yourself after a hint: <i>who flied</i> → <i>who flew twice a day in the evening</i>.",
   "You took the phrase at once: <i>He did a lot of strange things.</i>",
   "You took <i>very cramped</i> and used it straight away.",
   "You told the whole trip in English, city by city, with the days and the nights."],
 "well": [
   "<b>A clear comparison:</b> <i>It’s a beautiful country with beautiful nature, but Varna is a very dirty city.</i>",
   "<b>A recommendation with could:</b> <i>I could recommend Romania for tourism in general.</i>",
   "<b>A real if-sentence:</b> <i>If you visit Romania, you will be happier than if you visit Bulgaria.</i>",
   "<b>Past Simple, correct and clear:</b> <i>They visited Craiova and stayed there for one night. They visited Bucharest and stayed there for one night.</i>",
   "<b>Description:</b> <i>It was really amazing. There was a lot of space.</i>",
   "<b>Reasons with because:</b> <i>You understand the Dursleys because they work, work, work, and Harry does something again.</i>",
   "<b>Advice:</b> <i>You should check how much it costs.</i> (after the correction)"],
 "did": [
   "<b>Varna or Romania?</b> Why Romania is more beautiful, cheaper and the food is tastier; Bulgaria and the euro. New: <i>get more expensive</i>, <i>a Soviet-style city</i>.",
   "<b>Your trip:</b> Craiova, Bucharest, Ruse, one night in each city; the Christmas market in Craiova with the arches and Santa Claus on a sled in the sky. New: <i>cramped</i>, <i>fly → flew</i>.",
   "<b>Harry Potter:</b> the new TV show, the illustrated books, the Dursleys (why they are so mean to Harry), Snape, Helena Bonham Carter as Bellatrix. New: <i>mean to sb</i>, <i>jealous of</i>, <i>did strange things</i>.",
   "<b>Plans:</b> Thursday 31 December we continue 4.5, then a break until 12 January."],
 "errors": [
   ("1. is / are is missing " + U("найважливіше"), "Romania more beautiful, cheaper · Bulgarian local food not tasty · Dursley not worst people · people who scary · a person who jealous her sister", "Romania <b>is</b> more beautiful and cheaper. · Bulgarian local food <b>isn’t</b> tasty. · The Dursleys <b>aren’t</b> the worst people. · people who <b>are</b> scared · a person who <b>is</b> jealous <b>of</b> her sister " + U("в англійській дієслово is / are не пропускається")),
   ("2. How much", "check how it costs · how it much", "check <b>how much</b> it costs " + U("ціна = how much")),
   ("3. Past forms", "Santa Claus who flied · Harry Potter make a lot of strange things · they returning to Varna", "Santa Claus <b>flew</b> · Harry <b>did</b> a lot of strange things · they <b>returned</b> / <b>were driving back</b> to Varna"),
   ("4. tell or say", "I said you it’s the most beautiful market", "I <b>told</b> you it’s the most beautiful market " + U("tell + кому: told you; say + що: said that")),
   ("5. start + -ing", "they started use euro", "they started <b>using</b> the euro"),
   ("6. Comparatives", "more happy · more easy · most of beautiful · the second most of biggest city", "<b>happier</b> · <b>easier</b> · <b>the most beautiful</b> · <b>the second biggest</b> city " + U("коротке прикметник + -er / the -est"))],
 "checktip": "Before you finish a sentence about a place or a person, check: is there <b>is</b> or <b>are</b>? <i>Romania <b>is</b> beautiful. The Dursleys <b>are</b> mean.</i>",
 "rules": [
   ("1. Never miss is / are", "<ul><li><i>Romania <b>is</b> more beautiful.</i> <i>The food <b>isn’t</b> tasty.</i> <i>They <b>aren’t</b> the worst people.</i></li><li>After <b>who</b>: <i>a person who <b>is</b> jealous <b>of</b> her sister</i>, <i>people who <b>are</b> scared</i>.</li><li>🇺🇦 «Румунія красивіша» — без дієслова, але англійською завжди <b>is</b>.</li></ul>"),
   ("2. Comparatives", "<div class='tbl'><table><tr><th>Word</th><th>More</th><th>The most</th></tr>"
      + "".join("<tr><td>%s</td><td><b>%s</b></td><td><b>%s</b></td></tr>" % r for r in [("happy", "happier", "the happiest"), ("easy", "easier", "the easiest"), ("big", "bigger", "the biggest"), ("cheap", "cheaper", "the cheapest"), ("beautiful", "more beautiful", "the most beautiful"), ("expensive", "more expensive", "the most expensive")])
      + "</table></div><p>Second / third + the -est: <i>the second biggest city</i>.</p>"),
   ("3. tell or say", "<ul><li><b>tell</b> + person: <i>I <b>told</b> you about the market.</i></li><li><b>say</b> + words: <i>I <b>said</b> that it was beautiful.</i></li></ul>"),
   ("4. Words from today", "<ul><li><b>cramped</b> = тісно, мало місця</li><li><b>get more expensive</b> = дорожчати</li><li><b>be mean to sb</b> = погано ставитися до когось</li><li><b>be jealous of sb</b> = заздрити комусь</li><li><b>fly → flew → flown</b></li></ul>")],
 "extra": [],
 "next": "<b>Thursday, 31 December.</b> As we agreed, we go over what we missed: 4.5 part 2. Your sentences from today, Task 3C, then a call with our client Mei (I play her), a Slack confirmation and a 45-second update for your manager. After that, a break until 12 January."},
]
