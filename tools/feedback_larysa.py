GOAL = {"level": 2, "label": "B1 (next level)", "label_ua": "B1"}

FOCUS = [
 ("1. Past Simple in stories", "Finished actions: <i>came, met, said, asked, studied, answered, was late</i>. Not <i>she come / she meet</i>."),
 ("2. have to, not must", "Everyday duties: <i>I have to / I had to work with a client.</i> <i>must</i> = a law or a strong rule, and it has no past."),
 ("3. -ed or -ing", "<i>I'm tired / bored / interested</i> (how I feel) — <i>a tiring day, a boring talk, an interesting person</i> (what it is like).")]
FOCUS_UA = [
 ("1. Past Simple в історіях", "Завершені дії: <i>came, met, said, asked, studied, answered, was late</i>. Не <i>she come / she meet</i>."),
 ("2. have to, а не must", "Щоденні обов'язки: <i>I have to / I had to work with a client.</i> <i>must</i> — це закон або дуже суворе правило, і в нього немає минулого."),
 ("3. -ed чи -ing", "<i>I'm tired / bored / interested</i> (як я почуваюся) — <i>a tiring day, a boring talk, an interesting person</i> (яке воно).")]

U = lambda t: '<span class="ua">%s</span>' % t

PROMPT = """Створи для мене навчальну картку англійського слова. Мій рівень англійської — A2+/B1. Пояснення пиши українською, приклади — англійською.

Структура:
1. Слово, частина мови і транскрипція (тільки міжнародна фонетична транскрипція IPA, не українськими літерами). Познач наголос.
2. Переклад українською і нюанси перекладу: різні значення залежно від контексту. Для іменника: злічуване чи незлічуване.
3. Колокації: 5–7 найуживаніших словосполучень із перекладом.
4. Прийменники, з якими вживається слово, і що йде після них (наприклад, responsible for + -ing).
5. Для дієслова: що йде після нього — to do, doing чи дієслово без to.
6. Сім'я слова: інші частини мови, префікси й суфікси (наприклад, responsible – irresponsible – responsibly – responsibility).
7. 3 приклади речень із перекладом: робота, подорожі, small talk.

Слово: [WORD]"""

LESSONS = [{
 "date": "2026-11-30", "datehuman": "30 November 2026", "focus": [],
 "title": "to do or doing? · play, do, go",
 "points": ["Gerund or infinitive: pink and blue verbs", "make / let / help + verb", "Advice: should, you'd better, why don't you", "play / do / go for hobbies", "Speaking speed: ≈69 words/min"],
 "lead": "A short but very full lesson. You asked many smart questions (<i>let's</i> vs <i>let me</i>, why <i>What happened?</i> has no <i>did</i>) and you remembered the Present Perfect for experience yourself. Your main focus now: past tense in stories and the right form after the first verb.",
 "level": {"overall": 1.1, "label": "A2+",
   "skills": [("Speaking with people", 1, "A2+"), ("Vocabulary", 2, "B1"), ("Grammar accuracy", 0.6, "A2"), ("Fluency", 1, "A2+"), ("Understanding", 2, "B1")],
   "note": "AI estimate from the lesson recording (CEFR descriptors), checked by your teacher. Your vocabulary and understanding are already B1; grammar in speaking is catching up. The grey marks will show your earlier lessons, so you can see the line move."},
 "speed": {"wpm": 69, "fillers": "—", "fillgoal": 8, "real": 69, "share": 29,
   "note": "First measurement, from about 170 English words. A new bar appears after every lesson.",
   "tip": "<b>Your speed is A2+ → B1 (60–100 words a minute).</b> You speak more when you are not afraid of mistakes. Finish the sentence in English, even with a mistake, and switch to Ukrainian only for a word you don't know: <i>How do you say…?</i>"},
 "better": [
   "You remembered yourself: experience = <b>have / has + 3rd form</b>.",
   "You corrected <i>she have</i> → <i>she has</i> with one hint.",
   "You used new words from last time: <i>my youngest daughter</i>, <i>together</i>.",
   "You told a full story about your weekend in English: Cascais, the New Year tree, the café, the ice rink."],
 "well": [
   "<b>You ask exact questions:</b> <i>let's</i> vs <i>let me</i>, <i>suggestion</i> vs <i>offer</i>, why <i>What happened?</i> has no <i>did</i>.",
   "<b>You test the rule yourself:</b> <i>I'm going to go dancing</i> — is it OK? Yes, it is.",
   "<b>You collect rules on paper:</b> a printed grammar folder is a great habit.",
   "<b>Your passive vocabulary is strong:</b> <i>staff, report, confidential, intention</i>."],
 "did": [
   "<b>Small talk:</b> your weekend in Cascais, a busy day at work, people who got made redundant.",
   "<b>play / do / go:</b> how to say «займаюся», «граю», «ходжу на…».",
   "<b>Advice and ideas:</b> <i>should, you'd better, why don't you…?, let's, let me</i>; <i>suggestion</i> vs <i>offer</i>.",
   "<b>Gerund or infinitive:</b> pink verbs + <i>-ing</i>, blue verbs + <i>to</i>, modals and <i>make / let / help</i> without <i>to</i>.",
   "<b>Questions without <i>did</i>:</b> <i>Who called you?</i> vs <i>Who did you call?</i>"],
 "errors": [
   ("1. Past tense in stories <br>" + U("найважливіше"), "My spend, I went to Cascais. · We take a lot of photos.", "I <b>spent</b> the weekend in Cascais. · We <b>took</b> a lot of photos."),
   ("2. Experience: have / has + 3rd form", "She haven't any time go to ice skating.", "She <b>has never gone</b> ice skating."),
   ("3. Wanted in the past", "My daughter would like to ski on the ice rink.", "My daughter <b>wanted to go ice skating</b>."),
   ("4. Form after the first verb", "I am able dance. · Let's you read this book.", "I'm able <b>to dance</b>. · <b>Why don't you</b> read this book?"),
   ("5. Word choice", "very hardly · co-workers (of a company) · kept waiting a lot of time", "a very <b>hard</b> day · <b>staff / employees</b> · we <b>couldn't wait</b> so long"),
   ("6. Articles", "I have suggestion to walk.", "I have <b>a</b> suggestion: let's <b>go for a walk</b>.")],
 "checktip": "When you tell a story about yesterday or the weekend, check every verb: is it in the past? <i>went, took, spent, wanted, couldn't</i>.",
 "rules": [
   ("1. to do or doing?", "<ul><li><b style='color:#d63b7f'>Pink + -ing</b> (emotions, start / finish): <i>like, love, enjoy, hate, can't stand, feel like, miss, imagine, start, finish, stop, avoid</i>.</li><li><b style='color:#2f63d6'>Blue + to</b> (plans, decisions): <i>want, would like, plan, decide, offer, agree, refuse, manage, be able, hope, pretend, intend</i>.</li><li><b>No to:</b> <i>can, should, will, must</i> + <i>make / let / help</i>: <i>I made my son clean his room.</i></li><li><b>like + -ing</b>, but <b>would like + to</b>: <i>I like travelling. I'd like to travel to Japan.</i></li><li>After a preposition, always <b>-ing</b>: <i>good at dancing, interested in learning.</i></li></ul>"),
   ("2. play / do / go", "<ul><li><b>play</b> + game: <i>play tennis, play football, play chess</i>.</li><li><b>do</b> + activity: <i>do yoga, do karate, do pilates, do boxing</i>.</li><li><b>go</b> + -ing: <i>go swimming, go cycling, go hiking, go ice skating, go dancing</i>.</li><li>Dance: <i>I dance. / I go dancing. / I take dance classes.</i></li></ul>"),
   ("3. Advice and ideas", "<ul><li><b>You should…</b> " + U("варто, звичайна порада") + "</li><li><b>You'd better…</b> = you had better " + U("порада з тиском") + ": <i>You'd better brush your teeth!</i></li><li><b>Why don't you…?</b> " + U("м'яка пропозиція") + ": <i>Why don't you read this book?</i></li><li><b>Let's…</b> = давайте (ми разом): <i>Let's get started.</i></li><li><b>Let me…</b> = дозвольте мені: <i>Let me introduce myself.</i> (never <i>let's me</i>)</li><li><b>suggestion</b> = ідея, можна обговорити; <b>offer</b> = конкретна пропозиція: <i>a job offer, I offer my help</i>.</li></ul>"),
   ("4. Experience: Present Perfect", "<ul><li><b>have / has + 3rd form</b>: <i>She has never gone ice skating. I have been to Lisbon.</i></li><li>go – went – <b>gone</b>.</li></ul>"),
   ("5. Questions without did", "<ul><li>When <b>who / what</b> is the subject, no <i>did</i>: <i>Who called you? What happened?</i></li><li>When <b>you</b> is the subject, use <i>did</i>: <i>Who did you call?</i></li></ul>"),
   ("6. Useful phrases", "<ul><li><b>get made redundant</b> = скоротили: <i>Three people I know got made redundant today.</i></li><li><b>get fired</b> = звільнили (за щось погане): <i>He got fired for stealing a printer.</i></li><li><b>staff</b> (uncountable) = персонал: <i>all their staff</i></li><li><b>a very hard day</b> (not <i>hardly</i>)</li><li><b>ice rink</b> = ковзанка</li><li><b>I can't help laughing</b> = не можу не сміятися</li><li><b>I feel like eating ice cream</b> = хочеться</li><li><b>Did you happen to see my phone?</b> = ти випадково не бачила?</li><li><b>be able to</b> = могти: <i>I'm able to dance.</i></li></ul>")],
 "extra": [
   ("Materials", "<ul><li>📄 <a href='../files/Larysa_Gerund-Infinitive_play-do-go.pdf'>PDF to print: to do or doing? + play / do / go</a></li><li>🔥 <a href='../lessons/gerund-infinitive.html'>Practice: Gerund vs Infinitive — Reddit Drama</a></li><li>📐 <a href='https://villevian.github.io/bp-a2plus/grammar/gerund-infinitive.html'>Grammar: to do or doing? (with search)</a></li><li>📄 <a href='../files/Larysa_1.3_Small_talk.pdf'>PDF: 1.3 Small talk — notes and homework</a></li></ul>"),
   ("Word card prompt for ChatGPT", "<p style='margin:0'>When you meet a new word, ask ChatGPT or Claude for a full word card. Copy the prompt and replace <b>[WORD]</b> with your word.</p><pre class='pr'>" + PROMPT.replace("'", "&#x27;") + "</pre><button class='cp' onclick='cpy(this)'>Copy prompt</button>")],
 "next": "<b>Thursday, 3 December.</b> Before the lesson: do the Reddit Drama practice and the 1.3 Small talk videos (Before class). In class we talk about your hobbies and plans with <i>play / do / go</i> and pink and blue verbs."
,
 "ua": {
 "datehuman": "30 листопада 2026",
 "lead": "Короткий, але дуже насичений урок. Ви поставили багато точних питань (<i>let's</i> чи <i>let me</i>, чому в <i>What happened?</i> немає <i>did</i>) і самі згадали Present Perfect для досвіду. Головне зараз: минулий час в історіях і правильна форма після першого дієслова.",
 "level": {"overall": 1.1, "label": "A2+",
   "skills": [("Розмова з людьми", 1, "A2+"), ("Словниковий запас", 2, "B1"), ("Граматика", 0.6, "A2"), ("Плавність", 1, "A2+"), ("Розуміння", 2, "B1")],
   "note": "Оцінка ШІ за записом уроку (за дескрипторами CEFR), перевірена вчителем. Словник і розуміння у вас уже на рівні B1, граматика в мовленні наздоганяє. Сірі позначки покажуть попередні уроки, щоб було видно, як рухається лінія."},
 "speed": {"wpm": 69, "fillers": "—", "fillgoal": 8, "real": 69, "share": 29,
   "note": "Перший вимір, приблизно за 170 англійськими словами. Після кожного уроку з'являтиметься новий стовпчик.",
   "tip": "<b>Ваш темп — A2+ → B1 (60–100 слів на хвилину).</b> Ви говорите більше, коли не боїтеся помилок. Договорюйте речення англійською, навіть із помилкою, а українською питайте лише слово, якого не знаєте: <i>How do you say…?</i>"},
 "better": [
   "Ви самі згадали: досвід = <b>have / has + 3-тя форма</b>.",
   "Виправили <i>she have</i> → <i>she has</i> з однією підказкою.",
   "Використали слова з минулого уроку: <i>my youngest daughter</i>, <i>together</i>.",
   "Розповіли цілу історію про вихідні англійською: Кашкайш, ялинка, кафе, ковзанка."],
 "well": [
   "<b>Ставите точні питання:</b> <i>let's</i> чи <i>let me</i>, <i>suggestion</i> чи <i>offer</i>, чому в <i>What happened?</i> немає <i>did</i>.",
   "<b>Перевіряєте правило самі:</b> <i>I'm going to go dancing</i> — так можна? Так, можна.",
   "<b>Збираєте правила на папері:</b> роздрукована папка з граматикою — чудова звичка.",
   "<b>Сильний пасивний словник:</b> <i>staff, report, confidential, intention</i>."],
 "did": [
   "<b>Small talk:</b> ваші вихідні в Кашкайші, напружений день на роботі, людей, яких скоротили.",
   "<b>play / do / go:</b> як сказати «займаюся», «граю», «ходжу на…».",
   "<b>Поради та ідеї:</b> <i>should, you'd better, why don't you…?, let's, let me</i>; <i>suggestion</i> чи <i>offer</i>.",
   "<b>Герундій чи інфінітив:</b> рожеві дієслова + <i>-ing</i>, сині + <i>to</i>, модальні та <i>make / let / help</i> без <i>to</i>.",
   "<b>Питання без <i>did</i>:</b> <i>Who called you?</i> чи <i>Who did you call?</i>"],
 "errors": [
   ("1. Минулий час в історіях <br>" + U("найважливіше"), "My spend, I went to Cascais. · We take a lot of photos.", "I <b>spent</b> the weekend in Cascais. · We <b>took</b> a lot of photos."),
   ("2. Досвід: have / has + 3-тя форма", "She haven't any time go to ice skating.", "She <b>has never gone</b> ice skating."),
   ("3. «Хотіла» в минулому", "My daughter would like to ski on the ice rink.", "My daughter <b>wanted to go ice skating</b>."),
   ("4. Форма після першого дієслова", "I am able dance. · Let's you read this book.", "I'm able <b>to dance</b>. · <b>Why don't you</b> read this book?"),
   ("5. Вибір слова", "very hardly · co-workers (компанії) · kept waiting a lot of time", "a very <b>hard</b> day · <b>staff / employees</b> · we <b>couldn't wait</b> so long"),
   ("6. Артиклі", "I have suggestion to walk.", "I have <b>a</b> suggestion: let's <b>go for a walk</b>.")],
 "checktip": "Коли розповідаєте про вчора чи вихідні, перевірте кожне дієслово: воно в минулому? <i>went, took, spent, wanted, couldn't</i>.",
 "rules": [
   ("1. to do чи doing?", "<ul><li><b style='color:#d63b7f'>Рожеві + -ing</b> (емоції, почати / закінчити): <i>like, love, enjoy, hate, can't stand, feel like, miss, imagine, start, finish, stop, avoid</i>.</li><li><b style='color:#2f63d6'>Сині + to</b> (плани, рішення): <i>want, would like, plan, decide, offer, agree, refuse, manage, be able, hope, pretend, intend</i>.</li><li><b>Без to:</b> <i>can, should, will, must</i> + <i>make / let / help</i>: <i>I made my son clean his room.</i></li><li><b>like + -ing</b>, але <b>would like + to</b>: <i>I like travelling. I'd like to travel to Japan.</i></li><li>Після прийменника завжди <b>-ing</b>: <i>good at dancing, interested in learning.</i></li></ul>"),
   ("2. play / do / go", "<ul><li><b>play</b> + гра: <i>play tennis, play football, play chess</i>.</li><li><b>do</b> + заняття: <i>do yoga, do karate, do pilates, do boxing</i>.</li><li><b>go</b> + -ing: <i>go swimming, go cycling, go hiking, go ice skating, go dancing</i>.</li><li>Танці: <i>I dance. / I go dancing. / I take dance classes.</i></li></ul>"),
   ("3. Поради та ідеї", "<ul><li><b>You should…</b> — варто, звичайна порада.</li><li><b>You'd better…</b> = you had better — порада з тиском: <i>You'd better brush your teeth!</i></li><li><b>Why don't you…?</b> — м'яка пропозиція: <i>Why don't you read this book?</i></li><li><b>Let's…</b> — давайте (ми разом): <i>Let's get started.</i></li><li><b>Let me…</b> — дозвольте мені: <i>Let me introduce myself.</i> (ніколи не <i>let's me</i>)</li><li><b>suggestion</b> — ідея, можна обговорити; <b>offer</b> — конкретна пропозиція: <i>a job offer, I offer my help</i>.</li></ul>"),
   ("4. Досвід: Present Perfect", "<ul><li><b>have / has + 3-тя форма</b>: <i>She has never gone ice skating. I have been to Lisbon.</i></li><li>go – went – <b>gone</b>.</li></ul>"),
   ("5. Питання без did", "<ul><li>Коли <b>who / what</b> — це той, хто робить дію, <i>did</i> не потрібне: <i>Who called you? What happened?</i></li><li>Коли дію робите <b>ви</b>, потрібне <i>did</i>: <i>Who did you call?</i></li></ul>"),
   ("6. Корисні фрази", "<ul><li><b>get made redundant</b> — <i>скоротили</i>: <i>Three people I know got made redundant today.</i></li><li><b>get fired</b> — <i>звільнили (за щось погане)</i>: <i>He got fired for stealing a printer.</i></li><li><b>staff</b> — <i>персонал</i> (незлічуване): <i>all their staff</i></li><li><b>a very hard day</b> — <i>дуже важкий день</i> (не <i>hardly</i>)</li><li><b>ice rink</b> — <i>ковзанка</i></li><li><b>I can't help laughing</b> — <i>не можу не сміятися</i></li><li><b>I feel like eating ice cream</b> — <i>хочеться</i></li><li><b>Did you happen to see my phone?</b> — <i>ви випадково не бачили?</i></li><li><b>be able to</b> — <i>могти</i>: <i>I'm able to dance.</i></li></ul>")],
 "extra": [
   ("Матеріали", "<ul><li>📄 <a href='../files/Larysa_Gerund-Infinitive_play-do-go.pdf'>PDF для друку: to do or doing? + play / do / go</a></li><li>🔥 <a href='../lessons/gerund-infinitive.html'>Тренажер: Gerund vs Infinitive — Reddit Drama</a></li><li>📐 <a href='https://villevian.github.io/bp-a2plus/grammar/gerund-infinitive.html'>Граматика: to do or doing? (з пошуком)</a></li><li>📄 <a href='../files/Larysa_1.3_Small_talk.pdf'>PDF: 1.3 Small talk — нотатки і домашнє завдання</a></li></ul>"),
   ("Промпт для картки слова", "<p style='margin:0'>Коли зустрічаєте нове слово, попросіть ChatGPT або Claude зробити повну картку слова. Скопіюйте промпт і замініть <b>[WORD]</b> на своє слово.</p><pre class='pr'>" + PROMPT.replace("'", "&#x27;") + "</pre><button class='cp' onclick='cpy(this)'>Copy prompt</button>")],
 "next": "<b>Четвер, 3 грудня.</b> До уроку: пройдіть тренажер Reddit Drama і подивіться відео 1.3 Small talk (Before class). На уроці говоримо про ваші хобі та плани з <i>play / do / go</i> і рожевими та синіми дієсловами."
 }
},
{
 "date": "2026-12-02", "datehuman": "2 December 2026",
 "title": "Small talk videos · -ed or -ing?",
 "points": ["-ed or -ing: tired vs tiring", "must vs have to", "Videos 1.3.1–1.3.3: Jasmine, Shaun, Thiago", "trainee, stuck in traffic, advise on, agree on", "Speaking speed: ≈82 words/min"],
 "lead": "A hard day for you, but a good lesson. You watched three real videos with native speakers and retold all of them in English — long stories, not single words. You were honest that some tasks were difficult: that is exactly the zone where we grow. Focus now: Past Simple in stories and <i>have to</i> instead of <i>must</i>.",
 "focus": FOCUS,
 "level": {"overall": 1.2, "label": "A2+",
   "skills": [("Speaking with people", 1.3, "A2+"), ("Vocabulary", 2, "B1"), ("Grammar accuracy", 0.7, "A2"), ("Fluency", 1.3, "A2+"), ("Listening (native speed)", 1, "A2+")],
   "note": "AI estimate from the lesson recording (CEFR descriptors), checked by your teacher. New today: listening to real native-speed video — about 30% on the first watch, almost everything after the second. That is normal for A2+ and grows fast with practice."},
 "speed": {"wpm": 82, "fillers": 17, "fillgoal": 8, "real": 68, "share": 35,
   "note": "Second measurement: faster than last time (≈69). The speaker labels in the recording are partly mixed, so the numbers are approximate.",
   "tip": "<b>You speak faster and longer now.</b> About every 6th word is <i>uh</i>. Instead of <i>uh</i>, pause quietly or use a thinking phrase: <i>Let me think… / How can I say it… / I mean…</i>"},
 "better": [
   "<b>Longer answers:</b> you retold all three videos in English with details (Jasmine's job, Shaun's trips, Thiago's father from Brazil).",
   "You corrected yourself: <i>today I can't</i> → <i>I couldn't</i>.",
   "You remembered <i>thought</i> (past of <i>think</i>) and that <i>I'm stuck</i> uses the 3rd form.",
   "You used <i>three years ago</i> and <i>there are</i> correctly after one hint."],
 "well": [
   "<b>You ask exact questions:</b> <i>agree with</i> or <i>agree on</i>? <i>amount</i>, <i>number</i> or <i>quantity</i>? <i>let's stick</i> or <i>let's stuck</i>?",
   "<b>You guess from context:</b> <i>uphill</i>, <i>hike</i>, <i>right away</i>.",
   "<b>You see the point of the lesson:</b> <i>the second video is better because they are speaking to each other</i>.",
   "<b>You are honest about difficulty</b> — this helps me give you the right level of tasks."],
 "did": [
   "<b>Warm-up:</b> a hard morning at work; <i>get used to something</i>.",
   "<b>Your dashboard:</b> My progress, My vocabulary, Lesson feedback.",
   "<b>must vs have to:</b> <i>I had to work with my client</i> (not <i>must</i>); <i>unexpectedly</i>.",
   "<b>-ed / -ing adjectives:</b> tired / tiring, bored / boring, motivated / motivating, confused / confusing, surprised / surprising; <i>amount / number</i>, <i>manage to</i>.",
   "<b>Videos 1.3.1–1.3.3:</b> Jasmine is late, Shaun's long sad stories, the good small talk with Thiago, Azra and Alex; <i>trainee, HR consultancy, advise on, agree on / with, stuck in traffic, stick to the plan</i>."],
 "errors": [
   ("1. Past Simple <br>" + U("найважливіше"), "Jasmine come to the restaurant. · she meet her coworker · she say · she study in Boston", "Jasmine <b>came</b> to the restaurant. · she <b>met</b> · she <b>said</b> · she <b>studied</b> in Boston"),
   ("2. must in the past", "I must job with my client.", "I <b>had to work</b> with my client."),
   ("3. who / which", "two women which speak each other", "two women <b>who</b> were speaking <b>to</b> each other"),
   ("4. there is / there are", "In Los Angeles was very big traffic.", "<b>There were</b> big traffic jams in Los Angeles."),
   ("5. -ing form now", "she is stay in the traffic · all people speak each other", "she is <b>stuck</b> in traffic · they <b>are speaking to</b> each other"),
   ("6. Countries", "from the Turkey · he is from Italian", "from <b>Turkey</b> · he's from <b>Italy</b> / he's <b>Italian</b>"),
   ("7. -ed or -ing", "it was a tired hike · his feedback was motivated", "a <b>tiring</b> hike · his feedback was <b>motivating</b>")],
 "checktip": "Retelling a video or a story? Check every verb: is it in the past? <i>came, met, said, was, were</i>.",
 "rules": [
   ("1. -ed or -ing?", "<ul><li><b>-ed</b> = how I feel: <i>I'm tired, bored, interested, confused, surprised, motivated.</i></li><li><b>-ing</b> = what it is like: <i>a tiring hike, a boring presentation, an interesting person, confusing instructions.</i></li><li><i>I'm boring</i> = I am a boring person 😅 · <i>I'm bored</i> = мені нудно.</li><li>More: <a href='https://villevian.github.io/bp-a2plus/grammar/word-building.html'>Grammar · Prefixes &amp; suffixes</a></li></ul>"),
   ("2. must or have to?", "<ul><li><b>have to</b> — everyday duties: <i>I have to go. I have to start work at 10.</i></li><li>Past: <b>had to</b>: <i>I had to work with my client.</i></li><li><b>must</b> — laws and strong rules: <i>You must drive sober.</i> No past form.</li></ul>"),
   ("3. who or which?", "<ul><li><b>who</b> — people: <i>two women who were talking</i>.</li><li><b>which</b> — things and animals: <i>the video which we watched</i>.</li></ul>"),
   ("4. There is / there are", "<ul><li>«В Лос-Анджелесі великі пробки» → <i><b>There are</b> big traffic jams in Los Angeles.</i></li><li>Past: <i>There <b>was</b> a long line. There <b>were</b> a lot of people.</i></li></ul>"),
   ("5. amount, number, manage to", "<ul><li><b>the number of</b> + countable: <i>the number of people</i>.</li><li><b>the amount of</b> + uncountable: <i>the amount of food, time, money</i>.</li><li><b>quality</b> = якість · <b>quantity</b> = кількість (formal).</li><li><b>manage to do</b> = змогти: <i>He managed to cook it in 20 minutes.</i> · <b>manage a team</b> = керувати.</li></ul>"),
   ("6. Useful phrases", "<ul><li><b>get used to</b> something — звикнути: <i>You can't get used to it.</i></li><li><b>unexpectedly</b> — неочікувано: <i>My friend came to Lisbon unexpectedly.</i></li><li><b>a trainee</b> — стажер (≠ <b>a trainer</b> — тренер) · <b>employee</b> / <b>employer</b></li><li><b>an HR consultancy</b> · they <b>advise companies on</b> recruitment</li><li><b>agree on</b> something — домовитися про · <b>agree with</b> someone — погодитися з</li><li><b>be stuck in traffic</b> — застрягти в пробці · stick – stuck – stuck · <b>stick to the plan</b></li><li><b>right away</b> — одразу · <b>uphill</b> — вгору · <b>a hike</b> — похід</li></ul>")],
 "extra": [
   ("Materials", "<ul><li>📐 <a href='https://villevian.github.io/bp-a2plus/grammar/word-building.html'>Grammar: Prefixes &amp; suffixes (-ed / -ing, un-, -able)</a></li><li>🎬 <a href='../lessons/1-3/all/flip.html'>1.3 Before class: the videos</a> (Step 5 — Conclusions)</li><li>💬 <a href='../lessons/1-3/all/lesson.html'>1.3 Lesson</a> (exercises 6–8)</li></ul>")],
 "next": "<b>Friday evening.</b> We start with your small talk: questions from exercise 7 and the AAA model (Answer — Add — Ask), then exercises 9–10.",
 "ua": {
 "datehuman": "2 грудня 2026",
 "lead": "Важкий день для вас, але хороший урок. Ви подивилися три справжні відео з носіями мови і переказали кожне англійською — цілі історії, а не окремі слова. Ви чесно сказали, що деякі завдання були складні: саме в цій зоні ми й ростемо. Фокус зараз: Past Simple в історіях і <i>have to</i> замість <i>must</i>.",
 "focus": FOCUS_UA,
 "level": {"overall": 1.2, "label": "A2+",
   "skills": [("Розмова з людьми", 1.3, "A2+"), ("Словниковий запас", 2, "B1"), ("Граматика", 0.7, "A2"), ("Плавність", 1.3, "A2+"), ("Аудіювання (носії)", 1, "A2+")],
   "note": "Оцінка ШІ за записом уроку (за дескрипторами CEFR), перевірена вчителем. Нове сьогодні: справжнє відео в темпі носіїв — приблизно 30% з першого перегляду і майже все після другого. Для A2+ це нормально, і з практикою росте швидко."},
 "speed": {"wpm": 82, "fillers": 17, "fillgoal": 8, "real": 68, "share": 35,
   "note": "Другий вимір: швидше, ніж минулого разу (≈69). У записі частково переплутані мовці, тому цифри приблизні.",
   "tip": "<b>Ви говорите швидше й довше.</b> Приблизно кожне 6-те слово — «е-е». Замість «е-е» зробіть тиху паузу або скажіть фразу-«подумати»: <i>Let me think… / How can I say it… / I mean…</i>"},
 "better": [
   "<b>Довші відповіді:</b> ви переказали всі три відео англійською з деталями (робота Jasmine, поїздки Shaun, батько Thiago з Бразилії).",
   "Ви самі виправили себе: <i>today I can't</i> → <i>I couldn't</i>.",
   "Згадали <i>thought</i> (минуле від <i>think</i>) і що в <i>I'm stuck</i> — третя форма.",
   "Правильно вжили <i>three years ago</i> і <i>there are</i> після однієї підказки."],
 "well": [
   "<b>Ставите точні питання:</b> <i>agree with</i> чи <i>agree on</i>? <i>amount</i>, <i>number</i> чи <i>quantity</i>? <i>let's stick</i> чи <i>let's stuck</i>?",
   "<b>Здогадуєтесь із контексту:</b> <i>uphill</i>, <i>hike</i>, <i>right away</i>.",
   "<b>Бачите суть уроку:</b> <i>the second video is better because they are speaking to each other</i>.",
   "<b>Чесно кажете, коли складно</b> — так я можу давати завдання саме вашого рівня."],
 "did": [
   "<b>Розминка:</b> важкий ранок на роботі; <i>get used to something</i> — звикнути.",
   "<b>Ваш кабінет:</b> My progress, My vocabulary, Lesson feedback.",
   "<b>must чи have to:</b> <i>I had to work with my client</i> (не <i>must</i>); <i>unexpectedly</i> — неочікувано.",
   "<b>Прикметники на -ed / -ing:</b> tired / tiring, bored / boring, motivated / motivating, confused / confusing, surprised / surprising; <i>amount / number</i>, <i>manage to</i>.",
   "<b>Відео 1.3.1–1.3.3:</b> Jasmine запізнюється, довгі сумні історії Shaun, вдалий small talk Thiago, Azra й Alex; <i>trainee, HR consultancy, advise on, agree on / with, stuck in traffic, stick to the plan</i>."],
 "errors": [
   ("1. Past Simple <br>" + U("найважливіше"), "Jasmine come to the restaurant. · she meet her coworker · she say · she study in Boston", "Jasmine <b>came</b> to the restaurant. · she <b>met</b> · she <b>said</b> · she <b>studied</b> in Boston"),
   ("2. must у минулому", "I must job with my client.", "I <b>had to work</b> with my client."),
   ("3. who чи which", "two women which speak each other", "two women <b>who</b> were speaking <b>to</b> each other"),
   ("4. there is / there are", "In Los Angeles was very big traffic.", "<b>There were</b> big traffic jams in Los Angeles."),
   ("5. Дія зараз (-ing)", "she is stay in the traffic · all people speak each other", "she is <b>stuck</b> in traffic · they <b>are speaking to</b> each other"),
   ("6. Країни", "from the Turkey · he is from Italian", "from <b>Turkey</b> · he's from <b>Italy</b> / he's <b>Italian</b>"),
   ("7. -ed чи -ing", "it was a tired hike · his feedback was motivated", "a <b>tiring</b> hike · his feedback was <b>motivating</b>")],
 "checktip": "Переказуєте відео чи історію? Перевірте кожне дієслово: воно в минулому? <i>came, met, said, was, were</i>.",
 "rules": [
   ("1. -ed чи -ing?", "<ul><li><b>-ed</b> — як я почуваюся: <i>I'm tired, bored, interested, confused, surprised, motivated.</i></li><li><b>-ing</b> — яке воно: <i>a tiring hike, a boring presentation, an interesting person, confusing instructions.</i></li><li><i>I'm boring</i> = я нудна людина 😅 · <i>I'm bored</i> = мені нудно.</li><li>Детальніше: <a href='https://villevian.github.io/bp-a2plus/grammar/word-building.html'>Grammar · Prefixes &amp; suffixes</a></li></ul>"),
   ("2. must чи have to?", "<ul><li><b>have to</b> — щоденні обов'язки: <i>I have to go. I have to start work at 10.</i></li><li>Минуле: <b>had to</b>: <i>I had to work with my client.</i></li><li><b>must</b> — закони й суворі правила: <i>You must drive sober.</i> Минулої форми немає.</li></ul>"),
   ("3. who чи which?", "<ul><li><b>who</b> — про людей: <i>two women who were talking</i>.</li><li><b>which</b> — про речі й тварин: <i>the video which we watched</i>.</li></ul>"),
   ("4. There is / there are", "<ul><li>«В Лос-Анджелесі великі пробки» → <i><b>There are</b> big traffic jams in Los Angeles.</i></li><li>Минуле: <i>There <b>was</b> a long line. There <b>were</b> a lot of people.</i></li></ul>"),
   ("5. amount, number, manage to", "<ul><li><b>the number of</b> + те, що можна порахувати: <i>the number of people</i>.</li><li><b>the amount of</b> + те, що не рахується: <i>the amount of food, time, money</i>.</li><li><b>quality</b> — якість · <b>quantity</b> — кількість (офіційно).</li><li><b>manage to do</b> — змогти: <i>He managed to cook it in 20 minutes.</i> · <b>manage a team</b> — керувати.</li></ul>"),
   ("6. Корисні фрази", "<ul><li><b>get used to</b> something — <i>звикнути</i>: <i>You can't get used to it.</i></li><li><b>unexpectedly</b> — <i>неочікувано</i>: <i>My friend came to Lisbon unexpectedly.</i></li><li><b>a trainee</b> — <i>стажер</i> (≠ <b>a trainer</b> — <i>тренер</i>) · <b>employee</b> / <b>employer</b></li><li><b>an HR consultancy</b> · they <b>advise companies on</b> recruitment — <i>консультують компанії щодо</i></li><li><b>agree on</b> something — <i>домовитися про</i> · <b>agree with</b> someone — <i>погодитися з</i></li><li><b>be stuck in traffic</b> — <i>застрягти в пробці</i> · stick – stuck – stuck · <b>stick to the plan</b> — <i>дотримуватися плану</i></li><li><b>right away</b> — <i>одразу</i> · <b>uphill</b> — <i>вгору</i> · <b>a hike</b> — <i>похід</i></li></ul>")],
 "extra": [
   ("Матеріали", "<ul><li>📐 <a href='https://villevian.github.io/bp-a2plus/grammar/word-building.html'>Граматика: Prefixes &amp; suffixes (-ed / -ing, un-, -able)</a></li><li>🎬 <a href='../lessons/1-3/all/flip.html'>1.3 Before class: відео</a> (крок 5 — Conclusions)</li><li>💬 <a href='../lessons/1-3/all/lesson.html'>1.3 Lesson</a> (вправи 6–8)</li></ul>")],
 "next": "<b>П'ятниця, вечір.</b> Починаємо з вашого small talk: питання з вправи 7 і модель AAA (Answer — Add — Ask), далі вправи 9–10."
 }
}
]
