GOAL = {"level": 5, "label": "B2+ by Dec 2027"}

U = lambda t: '<span class="ua">%s</span>' % t

LESSONS = [{
 "date": "2026-11-30", "datehuman": "30 November 2026",
 "title": "Transferable skills: building words",
 "points": ["Word building: flexible → flexibility", "Negative prefixes: in- / un- / dis- / ir-", "depend vs dependable vs addicted", "Homework check: -ing / to, advice, past simple", "Speaking speed: 112 words/min"],
 "lead": "A strong lesson. You guessed most new words from patterns you already know and fixed your homework mistakes almost without help. Your main focus now: verbs (past tense, “I am + verb”, “I’ll”).",
 "level": {"overall": 2.2, "label": "B1",
   "skills": [("Speaking with people", 3, "B1+"), ("Vocabulary", 3, "B1+"), ("Grammar accuracy", 1.7, "B1−"), ("Fluency", 2, "B1"), ("Pronunciation", 2, "B1")],
   "note": "AI estimate from the lesson recording (CEFR descriptors), checked by your teacher. The grey marks will show your earlier lessons, so you can see the line move."},
 "speed": {"wpm": 112, "fillers": 19, "fillgoal": 8, "real": 90, "share": 33,
   "note": "First measurement. A new bar appears after every lesson.",
   "tip": "<b>Speed is not your problem; pauses are.</b> About every 5th word was <i>uh</i> or <i>um</i>. For a B2 interview, 120–140 words a minute with short, quiet pauses sounds confident (approximate). Pause silently or use a thinking phrase: <i>Let me think… / The thing is… / What I mean is…</i>"},
 "better": [
   "You fixed <i>I like drink water</i> → <i>I like drinking water</i> by yourself.",
   "You explained why it’s <i>a meeting</i> but <i>long meetings</i> and <i>water</i> without <i>a</i>.",
   "You found <i>had</i> in <i>the meeting which I had yesterday</i> with one hint.",
   "You corrected yourself while speaking: <i>I try</i> → <i>I tried</i>.",
   "You did the shadowing, sent voice messages and gave clear feedback on the homework."],
 "well": [
   "<b>You see patterns:</b> you made <i>flexibility, confidence, ambition, motivated</i> yourself.",
   "<b>You explain words you don’t know:</b> no word <i>chameleon</i>? You described it. A key real-life skill.",
   "<b>You ask the right questions:</b> <i>depend</i> vs <i>addiction</i>, <i>passion</i> vs <i>passionate</i>.",
   "<b>B1+ grammar, correct:</b> <i>I haven’t really learned anything yet. It’s harder than I thought. Last week I added a new feature.</i>",
   "<b>You talk about real things:</b> your Alias site, a job for Anne."],
 "did": [
   "<b>Homework check:</b> to / -ing after verbs, articles, uncountable nouns, past simple, <i>too</i> vs <i>to</i>.",
   "<b>Your feedback on the homework:</b> Check showed answers too easily. Fixed today: now Check shows a hint and the rule.",
   "<b>Word building:</b> adjective → noun, <i>-able</i>, <i>-ed / -ing</i> adjectives, negative prefixes.",
   "<b>Word meaning:</b> depend / dependent / dependable / addicted, resourceful, passionate, wildlife.",
   "<b>Pronunciation:</b> <i>au</i>, <i>ch</i> = /k/, <i>-ate</i>."],
 "errors": [
   ("1. I am + verb <br>" + U("найважливіше"), "I am send it to you. I’m create some site. I am check it.", "I’ll send it to you. I’ve created a site. I’ll check it."),
   ("2. No past tense", "I click many buttons (yesterday). You fix pretty well. I choose in my first try.", "I clicked… You fixed… I chose it on my first try."),
   ("3. No <i>will</i> for promises", "I check it after our meeting and sent it to you.", "I’ll check it after our meeting and send it to you."),
   ("4. he / she + -s", "when he have some situation", "when he has"),
   ("5. Articles", "it’s not right way · from previous lesson", "it’s not the right way · from the previous lesson"),
   ("6. Prepositions", "in the bottom · depend of AI · in the threads", "at the bottom · depend on AI · on Threads"),
   ("7. -er vs -est", "Hardest way. Use shortest video.", "a harder way · shorter videos"),
   ("8. False friends", "some site with vacations · fauna world · the video spent 22 minutes", "job openings / vacancies " + U("(vacation = відпустка)") + " · wildlife · the video is 22 minutes long"),
   ("9. Missing words", "which we are not can count · think correct answers · try explain", "which we can’t count · think of the answers · try to explain")],
 "checktip": "Before you send a message, check every verb once: past? future (<i>I’ll</i>)? he/she + -s? Is there an <i>am</i> that doesn’t need to be there?",
 "rules": [
   ("1. Two verbs: -ing or to?", "<ul><li><b>start / begin</b> + -ing or to: <i>I started doing / to do my homework.</i></li><li><b>stop + -ing</b> = quit: <i>I stopped smoking.</i> " + U("кинув") + "</li><li><b>stop + to</b> = in order to: <i>I stopped to smoke.</i> " + U("зупинився, щоб") + "</li><li>Can you say «щоб»? Then it’s usually <b>to</b>.</li><li><b>like / enjoy / finish + -ing:</b> <i>I enjoy learning.</i></li></ul>"),
   ("2. Articles and uncountable nouns", "<ul><li><b>a / an</b> = one countable thing, first time: <i>a meeting, a team</i>.</li><li><b>No a</b> with plurals and uncountables: <i>long meetings, water</i>.</li><li>Uncountable in English (but not in Ukrainian): <b>advice, information, feedback, news, software, equipment, research, knowledge</b>. Never <i>an advice / advices</i>.</li><li>One: <i>a piece of advice</i>. Some: <i>some advice, more information</i>.</li><li><i>The news <b>is</b> good.</i></li></ul>"),
   ("3. Past simple", "<ul><li>Regular: <b>-ed</b> (worked, clicked). Irregular: 2nd form (have → had, write → wrote, choose → chose).</li><li>Negative / question: <b>did + verb</b>: <i>I didn’t use the table.</i></li><li>Not <i>the last day</i> but <b>yesterday</b> / <b>last week</b>.</li></ul>"),
   ("4. too vs to", "<p><b>too</b> = занадто: <i>The meeting was too long.</i> Sounds like <b>to</b>.</p>"),
   ("5. Adjective → noun", "<div class='tbl'><table><tr><th>Adjective</th><th>Noun</th><th>Pattern</th></tr>"
      + "".join("<tr><td>%s</td><td><b>%s</b></td><td class='muted'>%s</td></tr>" % r for r in [("adaptable", "adaptability", "-able → -ability"), ("dependable", "dependability", "-able → -ability"), ("flexible", "flexibility", "-ible → -ibility"), ("confident", "confidence", "-ent → -ence"), ("independent", "independence", "-ent → -ence"), ("motivated", "motivation", "verb + -ion"), ("ambitious", "ambition", "-ious → -ion"), ("enthusiastic", "enthusiasm", "-iastic → -iasm"), ("resourceful", "resourcefulness", "+ -ness"), ("honest", "honesty", "+ -y"), ("authentic", "authenticity", "-ic → -icity"), ("passionate", "passion", "-ate → –")])
      + "</table></div><ul><li><b>Stress moves</b> before -ity / -ion: FLEXible → flexiBILity, MOtivate → motiVAtion.</li><li><b>-ція = -tion</b> in most words: мотивація → motivation.</li><li><b>No verb?</b> Use a phrase: <i>be flexible, feel confident, show enthusiasm</i>. But <i>adapt, motivate</i> are verbs.</li></ul>"),
   ("6. -able = “can be done”", "<ul><li>verb + -able: <i>readable, washable, reusable, manageable</i>. " + U("те, що можна зробити") + "</li><li><b>dependable / reliable</b> = надійний.</li><li>Food: <b>edible</b> (eatable is rare).</li><li><b>independible doesn’t exist</b>: <i>independent</i> = depend + -ent.</li></ul>"),
   ("7. -ed vs -ing adjectives", "<ul><li><b>-ed</b> = how a person feels: <i>I’m interested, motivated, bored, tired.</i></li><li><b>-ing</b> = what a thing is like: <i>It’s interesting, motivating, boring, tiring.</i></li></ul>"),
   ("8. Negative prefixes", "<p>No universal rule: learn each word with its family.</p><ul><li><b>un-</b> (most common): unreliable, undependable, unmotivated, unambitious</li><li><b>in-</b>: inflexible (not <i>unflexible</i>), independent</li><li><b>dis-</b>: dishonest, disorganised</li><li><b>ir-</b> before r: irrelevant, irresponsible · <b>im-</b> before m/p: impatient · <b>il-</b> before l: illegal</li><li><i>unconfident</i> is rare: say <b>not confident</b>.</li></ul>"),
   ("9. depend, dependent, addicted", "<ul><li><b>depend on</b> = залежати від: <i>My job depends on AI.</i></li><li><b>dependent on</b> = needs it to work: <i>I’m dependent on AI for code reviews.</i></li><li><b>dependable</b> = надійний.</li><li><b>addicted to / addiction</b> = психологічна залежність: <i>addicted to games</i>.</li><li><b>overuse</b> = use too much: <i>I overuse the Check button.</i> · <b>abuse</b> = зловживати: <i>alcohol abuse</i>.</li></ul>"),
   ("10. Pronunciation", "<ul><li><b>au = /ɔː/</b>: fauna, Audi, authentic.</li><li><b>ch = /k/</b>: chameleon /kəˈmiːliən/, technology.</li><li><b>-ate</b>: verbs /eɪt/ (motivate, participate); adjectives /ət/ (passionate, private).</li></ul>"),
   ("11. Useful phrases", "<ul><li><b>job openings / vacancies</b> (vacation = відпустка)</li><li><b>she was laid off</b> (US) / made redundant (UK)</li><li><b>get through the first round</b> (not pass first iteration)</li><li><b>a game called Alias</b></li><li><b>I’m a perfectionist</b></li><li>online = <b>on</b>: on Threads, on Telegram</li><li><b>If she finds something, let me know.</b> · <b>You might find it useful.</b></li><li><b>wildlife / the animal kingdom</b> (not fauna world)</li></ul>")],
 "extra": [("Word card prompt for ChatGPT", "<p style=\"margin:0\">When you meet a new word, ask ChatGPT or Claude for a full word card. Copy the prompt and replace <b>[WORD]</b> with your word.</p><pre class=\"pr\">Створи для мене навчальну картку англійського слова. Мій рівень англійської — B1, мета — B2. Я працюю в IT: розробка, Slack, стендапи, співбесіди, LinkedIn. Пояснення пиши українською, приклади — англійською.\n\nСтруктура:\n1. Слово, частина мови і транскрипція (тільки міжнародна фонетична транскрипція IPA, не українськими літерами). Познач наголос.\n2. Переклад українською і нюанси перекладу: різні значення залежно від контексту. Для іменника: злічуване чи незлічуване (a / an, множина).\n3. Колокації: 5–7 найуживаніших словосполучень із перекладом.\n4. Прийменники, з якими вживається слово, і що йде після них (наприклад, dependent on + noun, responsible for + -ing).\n5. Сім&#x27;я слова: інші частини мови, префікси (un-, in-, dis-, ir-) і суфікси (-ity, -ence, -ness, -able, -ed / -ing). Наприклад: depend – dependent – independent – dependence – dependable.\n6. Слова, які легко сплутати з цим словом (наприклад, dependent / dependable / addicted), і хибні друзі перекладача (наприклад, vacation ≠ вакансія).\n7. 3 приклади речень із перекладом: робота в IT-команді, співбесіда або LinkedIn, small talk.\n8. Типова помилка українців із цим словом і як сказати правильно.\n\nСлово: [WORD]</pre><button class=\"cp\" onclick=\"cpy(this)\">Copy prompt</button><a href=\"word-card-prompt.md\" download>Download .md</a>")],
 "next": "<b>Thursday, 3 December.</b> You tell 3 short stories about your transferable skills (<i>I showed flexibility when…</i>), then we start 1.2 Careers advice."},
]
