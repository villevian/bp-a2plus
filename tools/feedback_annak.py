"""Feedback data for Anna K. (cabinet villevian/ge-annak). Build:
python3 build_feedback.py annak /home/claude/ge-annak/feedback
First lesson 22 Dec 2026, Fireflies 01MAF486DHQNM1G162AMB3EP9K (speaker labels swap after ~35:00: from there the lines marked
"Valentyna" are mostly Anna's answers)."""

GOAL = {"level": 5, "label": "B2+: precise English with partners"}

# What we work on until it becomes automatic (shown on every feedback page)
FOCUS = [
 ("1. Phrases, not single words", "Learn and use whole collocations: <i>mitigate the risk, handle an urgent issue, follow up on a request, reach an agreement</i>. This is the gap you named yourself: you can explain everything, but you look for the precise word."),
 ("2. a / an with one thing or a job", "<i>a team lead, an international company, a business trip, a really intense day</i>. You know it; in fast speech it disappears."),
 ("3. usually ≠ as usual", "<i>I <b>usually</b> speak fast.</i> (most of the time) · <i><b>As usual</b>, the call started late.</i> (the same as always, in one situation).")]

PROMPT = """Створи для мене навчальну картку англійського слова або словосполучення. Мій рівень англійської — B1+, мета — B2+: точна, впевнена англійська в розмовах із партнерами. Я тімлід у міжнародній IT-компанії (команда робить сайти; щодня спілкуюся з партнерами з різних країн, з фінансовим відділом, вирішую термінові питання), а також бізнес-коуч і тренерка: проводжу стратегічні сесії, працюю з цілями, мотивацією, тайм-менеджментом і конфліктами в командах. Навесні їду у відрядження до Іспанії. Пояснення пиши українською, приклади — англійською.

Структура:
1. Слово, частина мови і транскрипція (тільки міжнародна фонетична транскрипція IPA, не українськими літерами). Познач наголос.
2. Переклад українською і нюанси перекладу: різні значення залежно від контексту. Для іменника: злічуване чи незлічуване (a / an, множина). Регістр: розмовне, нейтральне чи формальне.
3. Колокації: 5–7 найуживаніших словосполучень із перекладом, одразу з прийменником (наприклад, mitigate the impact of something).
4. Прийменники, з якими вживається слово, і що йде після них (наприклад, depend on + noun, responsible for + -ing).
5. Сім'я слова: інші частини мови, префікси і суфікси. Наприклад: mitigate – mitigation – mitigating.
6. Слова, які легко сплутати з цим словом (наприклад, mitigate / reduce / prevent), і хибні друзі перекладача.
7. 3 приклади речень із перекладом: дзвінок або повідомлення в Slack партнеру, робота з командою, коучинг-сесія.
8. Як сказати це простіше і як сказати сильніше (рівень B1 → B2+).
9. Типова помилка українців із цим словом і як сказати правильно.

Слово: [WORD]"""

HOWTO = """<ol style="margin:6px 0 12px;padding-left:22px">
<li><b>Copy the prompt</b> (button below) and open ChatGPT or Claude.</li>
<li><b>Paste it</b> and replace <b>[WORD]</b> with your word or phrase, for example <i>mitigate the risk</i> or <i>follow up on</i>.</li>
<li><b>Read the collocations first</b> (point 3), not only the translation. Choose 2–3 that you really need at work.</li>
<li><b>Write the whole chunk</b> in your notes, with its preposition: <i>mitigate the impact <b>of</b> something</i>, not just <i>mitigate</i>.</li>
<li><b>Use it three times this week:</b> in a Slack message, in a call with a partner and in our lesson.</li>
<li>Too much information? Add at the end: <i>«Дай тільки пункти 1, 3, 7 і 9»</i>. The prompt is yours: remove what you don’t need.</li></ol>"""

import html as _h
PROMPT_CARD = ("Word card prompt for ChatGPT / Claude",
  "<p style=\"margin:0 0 4px\">I promised you the prompt I showed you in the lesson. Here is how to work with it:</p>" + HOWTO +
  "<pre class=\"pr\">" + _h.escape(PROMPT) + "</pre><button class=\"cp\" onclick=\"cpy(this)\">Copy prompt</button><a href=\"word-card-prompt.md\" download>Download .md</a>"
  " <a href=\"../prompt.html\" style=\"margin-left:12px;color:#4a78e0;font-weight:600\">Open the prompt page</a>")

WORDS = [
 ("on a daily basis", "every day <span class=\"ua\">щодня</span>", "I talk to our partners on a daily basis."),
 ("mitigate the risk / mitigate risks", "make a risk smaller in advance <span class=\"ua\">знижувати ризик, «підстелити подушку»</span>", "We started the longreads early to mitigate the risk of delays."),
 ("mitigate the impact of something", "make the bad effect softer <span class=\"ua\">пом’якшити вплив</span>", "How can we mitigate the impact of the delay on the client?"),
 ("be in the loop / keep someone in the loop", "know what is happening <span class=\"ua\">бути в курсі / тримати в курсі</span>", "Please keep me in the loop about the finance team’s answer."),
 ("human-in-the-loop", "a person checks everything AI does <span class=\"ua\">людина в контурі ухвалення рішення</span>", "We use AI, but with a human-in-the-loop approach."),
 ("from point A to point B", "the clear way from where you are to your goal <span class=\"ua\">з точки А в точку Б</span>", "I need to see the way from point A to point B."),
 ("revisit / go over a topic again", "come back to it and repeat it <span class=\"ua\">повертатися до теми, повторювати</span>", "We never revisited the topics, so I forgot them."),
 ("keep up my English", "not lose my level, practise regularly <span class=\"ua\">підтримувати англійську</span>", "I haven’t kept up my English this year."),
 ("no fluff / straight to the point", "only what matters <span class=\"ua\">без води</span>", "I like trainers who explain things with no fluff."),
 ("outside the organization", "not inside your company <span class=\"ua\">поза компанією</span>", "Now I also coach people outside the organization."),
 ("every day feels like Groundhog Day", "every day is the same <span class=\"ua\">день бабака</span>", "Session, café, hotel: every day feels like Groundhog Day."),
 ("an invitation from my partner", "they asked me to come <span class=\"ua\">запрошення</span>", "I have an invitation from our partner in Spain."),
 ("sweet and sour sauce", "<span class=\"ua\">кисло-солодкий соус</span> (in English: <i>sweet</i> first)", "I love cooking chicken in sweet and sour sauce."),
]
WORDS_CARD = ("Words and phrases from our lesson",
  "<p class=\"muted\" style=\"margin-top:-4px\">The words you asked for, plus the phrases we looked at. Learn the whole phrase, not only the word.</p><div class=\"tbl\"><table><tr><th>Phrase</th><th>Meaning</th><th>Example</th></tr>" +
  "".join('<tr><td class="p">%s</td><td>%s</td><td><i>%s</i></td></tr>' % w for w in WORDS) + "</table></div>")

LESSONS = [{
 "date": "2026-12-22", "datehuman": "22 December 2026",
 "title": "First lesson: fluent already, now precise",
 "points": ["Your English at work: partners, urgent situations", "Your goals and how we will learn", "Collocations: mitigate the risk", "Your coaching story", "Speaking speed: about 137 words/min"],
 "lead": "Our first lesson. You told me about your two jobs, your English with partners and your coaching practice, and you asked me real questions back. Your English is fluent: you speak fast, keep going and understood me at natural speed for the whole lesson. Your grammar base is good. The gap is exactly what you named yourself: the precise word and the strong phrase. So our course will be built around collocations that we use again and again until they become active, with general and business English together.",
 "better_title": "Strong moments today",
 "level": {"overall": 3.4, "label": "B1+ / B2",
   "skills": [("Speaking · fluency", 4, "B2"), ("Speaking · accuracy", 3, "B1+"), ("Listening", 3.6, "B1+ / B2"), ("Vocabulary · active", 3, "B1+"), ("Grammar", 3.3, "B1+"), ("Pronunciation", 3.3, "B1+")],
   "note": "Starting point. AI estimate from the lesson recording (CEFR descriptors), checked by your teacher. Fluency and listening are ahead; the words come a little behind your speed. That is a very good place to start."},
 "speed": {"wpm": 137, "fillers": 13, "fillgoal": 8, "real": 119, "share": 35,
   "note": "First measurement: your longer answers about your work, your learning and your coaching.",
   "tip": "<b>Your speed is high, and that is a strength.</b> The <i>uh</i>s come when you look for a word, not when you think about grammar. Two things help: ready phrases for thinking time (<i>Let me put it this way… · The thing is…</i>) and more collocations in your active vocabulary, so the word comes as fast as you speak. (Today I talked a lot because I was showing you the platform. From next time, you talk more.)"},
 "better": [
   "<i>I have team members <b>who</b> build sites.</i> A relative clause, used naturally.",
   "<i>Sometimes it really <b>depends on</b> the accent.</i> The right preposition, which many people get wrong (<s>depend from</s>).",
   "<i>My second job <b>allows me to</b> visit different cities.</i> allow + person + to: exactly right.",
   "<i>I conduct strategic sessions with different businesses: we create goals and <b>build a plan</b> for next year.</i> Real business collocations.",
   "<i>I’m not sure <b>if</b> it’s called that in English.</i> A polite indirect question: a B2 structure.",
   "<i>Sometimes I think and I say, and then I think.</i> A very precise picture in simple words.",
   "<i>a small blog in Instagram… <b>on</b> Instagram.</i> You heard your own mistake and fixed it straight away."],
 "well": [
   "<b>Fluency:</b> your coaching story was more than two minutes in a row: why you started, the course, practice, clients inside and outside the company.",
   "<b>Listening:</b> you followed fast, natural speech for the whole lesson and never lost the thread.",
   "<b>Strategy:</b> when a word didn’t come, you asked for it and used it at once: <i>Let me find this word… invitation.</i>",
   "<b>Clear goals:</b> precise English for daily partner communication, urgent situations and negotiations, and a business trip to Spain in spring.",
   "<b>You know what didn’t work before:</b> no clear way from point A to point B, and topics that never came back. We will build the course against exactly that."],
 "did": [
   "<b>Small talk:</b> how was your day, your two jobs.",
   "<b>Your English at work:</b> partners from different countries, urgent situations, speaking fast.",
   "<b>How we will learn:</b> flipped classroom. Words, texts and listening before the lesson; in the lesson we speak, discuss and practise real work situations.",
   "<b>Human-in-the-loop:</b> what it means in AI, and <i>be in the loop</i> in everyday English.",
   "<b>Collocations:</b> phrases instead of single words: <i>reduce risks → mitigate risks, mitigate the impact of something</i>, and how to learn them with the word card prompt.",
   "<b>Feedback:</b> after every lesson you get a page like this one: speed, strong moments, mistakes, rules and progress.",
   "<b>Your coaching practice:</b> goals, motivation, time management, team situations, your blog."],
 "errors": [
   ("1. a / an with one thing or a job", "It was really intensive day. · I am team lead at international company. · I am coach. · It will be business trip.", "It was a really intense day. · I’m a team lead at an international company. · I’m a coach. · It will be a business trip.",
    "One countable thing or a job needs <i>a / an</i>; <i>an</i> before a vowel sound. <span class=\"ua\">Одна злічувана річ або професія → a / an; перед голосним звуком → an.</span>"),
   ("2. usually ≠ as usual", "I speak, as usual, really quick. · As usual, I work with business owners.", "I usually speak really fast. · I usually work with business owners.",
    "<i>usually</i> = most of the time; <i>as usual</i> = the same as always, in one situation. <i>Fast / quickly</i> describe how you speak. <span class=\"ua\">usually = зазвичай; as usual = як завжди (в одній ситуації). Як говориш — fast / quickly.</span>"),
   ("3. Past or present perfect", "I learned English a lot of times. · Then I buy a next course. · This year I don’t support my English.", "I’ve studied English many times. · Then I bought another course. · I haven’t kept up my English this year.",
    "Finished moment (<i>then</i>) → past simple; life experience or <i>this year</i> → present perfect. <span class=\"ua\">Закінчений момент → past simple; досвід або «цього року» → present perfect.</span>"),
   ("4. Words with a fixed partner", "explain me · deep dive within this topic · put this goal to your routine · I do it extent of my organization", "explain to me · deep dive into this topic · build this goal into your routine · I do it outside my organization",
    "These words always come with the same preposition: learn them as one chunk. <span class=\"ua\">Ці слова завжди йдуть з тим самим прийменником: вчимо одним шматком.</span>"),
   ("5. more + better", "to create more better sentences", "to build better sentences / stronger sentences",
    "<i>better</i> already means «more good», so no <i>more</i>. <span class=\"ua\">better вже означає «більш добрий», тому more не потрібне.</span>"),
   ("6. like + -ing", "I like cook chicken.", "I like cooking chicken. / I like to cook chicken.",
    "After <i>like</i> the verb takes <i>-ing</i> (or <i>to</i>). <span class=\"ua\">Після like дієслово з -ing або з to.</span>"),
   ("7. Ukrainian word in English clothes", "I don’t support my English. · owners of business · a lot of parts, finance team · see each other offline", "I haven’t kept up my English. · business owners · many departments, like finance · meet in person / face to face",
    "Word-for-word translation; English uses another phrase. <span class=\"ua\">Дослівний переклад з української; англійською кажуть інакше.</span>")],
 "h_ua": {"worknote": "Patterns that came up several times, not single slips. Your grammar is good: these are habits of fast speech, not gaps in knowledge."},
 "checktip": "Before a job title or one thing, check for <b>a / an</b>: <i>a team lead, a coach, a business trip</i>. You know it in writing; in fast speech it disappears.",
 "rules": [
   ("1. a / an / no article", "<ul><li>One countable thing or a job → <b>a / an</b>: <i>I’m a team lead and a coach. It was an intense day.</i></li><li>Plural or general idea → no article: <i>Partners call me every day. Training is important.</i></li><li><b>an</b> before a vowel sound: <i>an international company, an hour</i>.</li></ul>"),
   ("2. usually / as usual", "<ul><li><b>usually</b> = most of the time: <i>I usually speak fast.</i></li><li><b>as usual</b> = the same as always, for one situation: <i>As usual, the meeting started late.</i></li></ul>"),
   ("3. Past simple or present perfect", "<ul><li>Finished time (last year, at university, then) → past simple: <i>Then I <b>bought</b> another course.</i></li><li>Life experience, no time given → present perfect: <i>I’<b>ve studied</b> English many times.</i></li><li>Up to now (this year, recently) → present perfect: <i>I <b>haven’t kept up</b> my English this year.</i></li></ul>"),
   ("4. Collocations: learn the whole phrase", "<ul><li>Write down the phrase with its preposition: <i>deep dive <b>into</b>, explain <b>to</b> someone, <b>on</b> Instagram, build something <b>into</b> your routine, mitigate the impact <b>of</b></i>.</li><li>Stronger work verbs: <i>reduce → <b>mitigate</b> a risk · solve → <b>handle</b> an urgent issue · ask again → <b>follow up on</b> a request</i>.</li><li>Use a new phrase three times in the first week: in a message, in a call and in our lesson.</li></ul>"),
   ("5. Phrases for thinking time", "<ul><li><i>Let me put it this way…</i></li><li><i>The thing is…</i></li><li><i>How can I say it… / What’s the word…</i></li><li><i>In other words…</i></li></ul>")],
 "extra": [WORDS_CARD, PROMPT_CARD],
 "next": "<b>Next lesson:</b> we agree on the day and time in Telegram. <b>Before it:</b> your homework with today’s mistakes and the business collocations practice in your cabinet. Then in the lesson we use them in real work situations: a call with a partner, an urgent issue and planning your trip to Spain."}]
