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
FOCUS_F = [
 ("1. Plans 🟢 or events 🩷?", "First decide: is it <b>my plan / decision</b> or <b>a prediction</b>? Then choose: <i>I'll …</i> (decision now), <i>I'm going to …</i> (decided before), <i>I'm meeting …</i> (arranged), <i>It's going to …</i> (I can see it)."),
 ("2. No will after when / if / until", "<i>I'll call you <b>when I arrive</b>.</i> Not <i>when I will arrive</i>."),
 ("3. going to + verb", "<i>I<b>'m</b> going to <b>cook</b>.</i> Don't forget <i>am / is / are</i>, and no <i>-ing</i> after <i>going to</i>.")]
FOCUS_F_UA = [
 ("1. План 🟢 чи подія 🩷?", "Спочатку визначте: це <b>моє рішення / план</b> чи <b>прогноз</b>? Потім форма: <i>I'll …</i> (вирішила зараз), <i>I'm going to …</i> (вирішила раніше), <i>I'm meeting …</i> (домовилися), <i>It's going to …</i> (бачу ознаки)."),
 ("2. Після when / if / until — без will", "<i>I'll call you <b>when I arrive</b>.</i> Не <i>when I will arrive</i>."),
 ("3. going to + дієслово", "<i>I<b>'m</b> going to <b>cook</b>.</i> Не забувайте <i>am / is / are</i>, і після <i>going to</i> — без <i>-ing</i>.")]
LESSONS.append({
 "date": "2026-12-11", "datehuman": "11 December 2026",
 "title": "Talking about the future · bear",
 "points": ["will, going to, present continuous, present simple", "Plans 🟢 vs events 🩷", "when / if / until + present", "bear, unbearable, bear responsibility", "missile, evidence, since"],
 "lead": "A hard morning for both of us, and still a strong lesson. You told me about February 2022 in Kharkiv region in English — a difficult story, and you found the words. Then we split the future into two branches: <b>plans</b> and <b>events</b>. You argued, asked and checked every rule — and at the very end you said, absolutely correctly: <i>I'm going to do it.</i>",
 "focus": FOCUS_F,
 "level": {"overall": 1.2, "label": "A2+",
   "skills": [("Speaking with people", 1.3, "A2+"), ("Vocabulary", 2, "B1"), ("Grammar accuracy", 0.8, "A2"), ("Fluency", 1.3, "A2+"), ("Listening (native speed)", 1, "A2+")],
   "note": "AI estimate from the lesson recording (CEFR descriptors), checked by your teacher. Today was mostly a grammar lesson, so you spoke less English than usual; the level is the same as last time."},
 "speed": {"wpm": 88, "fillers": 9, "fillgoal": 8, "real": 80, "share": 25,
   "note": "Approximate: today you spoke English mostly in short sentences from the exercise and in your story at the start.",
   "tip": "<b>Fewer <i>uh</i> than before</b> — about 1 in 11 words. Keep the quiet pause instead of <i>uh</i>: <i>Let me think…</i>"},
 "better": [
   "<b>A long story in the past:</b> <i>we could see Russian military planes above our house… I could see it from the window of my house.</i>",
   "<b>You built a new sentence yourself:</b> <i>He will bear responsibility for this agreement.</i>",
   "<b>You found the key word:</b> <i>John <b>has decided</b></i> → <i>he is going to start</i>. That is exactly how to choose.",
   "<b>A perfect ending:</b> <i>I'm going to do it.</i> — a plan, said with going to."],
 "well": [
   "<b>You don't accept a rule without a reason:</b> «I have a reason to cook — so why not going to?» This is how a lawyer reads grammar 🙂",
   "<b>Your own word for it:</b> <i>волевиявлення</i> — an offer made at the moment of speaking. Exactly!",
   "<b>Precise questions:</b> <i>will</i> or <i>can</i> in a meeting? <i>I'm not doing</i> or <i>I don't do</i>? What happens with <i>if</i> in the past?",
   "<b>You think in examples from your life:</b> the court, the market, the meeting."],
 "did": [
   "<b>Warm-up:</b> the attack on Cherkasy region; your story about the first days of the war; <i>I can't imagine what you felt.</i>",
   "<b>bear:</b> <i>a bear</i> (ведмідь) and <i>to bear</i> (терпіти, нести): <i>it's unbearable, unbearably cold, I can't bear that noise, bear responsibility.</i>",
   "<b>Future forms:</b> the rules card «Let's talk about future» — plans in green, predictions in pink.",
   "<b>when, as soon as, after, before, until, if</b> + present simple; a first look at <i>would</i>: <i>I would call you if I came.</i>",
   "<b>Exercise «Let's practice»:</b> sentences 1–5 together; <i>I'm not doing that</i> vs <i>I don't do that, and I'm not going to start</i>."],
 "errors": [
   ("1. Prediction with evidence <br>" + U("найважливіше"), "Look at the sky! It is raining any minute now.", "Look at the sky! <b>It's going to rain</b> any minute now."),
   ("2. Offer at the moment of speaking", "Since you are not feeling well, I am going to cook dinner tonight.", "Since you're not feeling well, <b>I'll cook</b> dinner tonight."),
   ("3. promise + will", "I will promise to do it, but…", "<b>I promise I'll</b> do it. · I'm <b>not going to</b> do it."),
   ("4. am / is / are", "And I not going to do it in future.", "I don't do that, and I<b>'m not going to</b> start."),
   ("5. Past Simple", "planes flied very near ground", "the planes <b>flew</b> very low, just <b>above</b> the ground"),
   ("6. news (uncountable)", "I saw a news in Telegram.", "I saw <b>the news</b> on Telegram."),
   ("7. Word order", "Are you now in Cherkasy?", "Are you in Cherkasy <b>now</b>?"),
   ("8. Little words", "any minutes now · condition sentences", "any <b>minute</b> now · <b>conditional</b> sentences")],
 "checktip": "Before you say a future sentence, ask yourself: is it my plan or a prediction? Did I decide now or before?",
 "rules": [
   ("1. Two branches: plans 🟢 and events 🩷", "<ul><li><b>🟢 Plans, decisions, arrangements:</b> <i>I'll open the window</i> (now) · <i>I'm going to start</i> (decided before) · <i>I'm meeting a client at 10</i> (arranged) · <i>The train leaves at 6</i> (timetable).</li><li><b>🩷 Events, predictions:</b> <i>I think it will rain</i> (opinion) · <i>Look at the clouds — it's going to rain</i> (evidence) · <i>I'll call you when I arrive</i>.</li><li>Present continuous is <b>never</b> for predictions.</li><li>Full rules: <a href='https://villevian.github.io/bp-a2plus/grammar/future.html'>Grammar · Talking about the future</a></li></ul>"),
   ("2. will is not «the universal future»", "<ul><li>With <i>will</i> everywhere people understand you, but it sounds like a promise or a sudden decision.</li><li><i>I'll send you an email</i> = I promise, you can count on it. · <i>I'm going to send you an email after the meeting</i> = it's my plan / our usual routine.</li><li><b>Will you do that?</b> — No, <b>I'll do that.</b> (a meeting: who finds the document?)</li></ul>"),
   ("3. when / if / until + present", "<ul><li><i>I'll call you <b>when / as soon as / after / if</b> I <b>arrive</b>.</i></li><li>No <i>will</i> after these words — the same rule as in conditional sentences (умовні речення).</li><li><b>would</b> = the past form of <i>will</i>: <i>I would call you if I came</i> — about something imaginary. We'll study it separately.</li></ul>"),
   ("4. Saying no", "<ul><li><b>I'm not doing that.</b> — Я цього не робитиму, не розраховуйте (refusing a plan): <i>A party all night? I'm not doing that, I need sleep.</i></li><li><b>I don't do that, and I'm not going to start.</b> — Я цього взагалі не роблю і не збираюся.</li><li><b>I won't</b> = I will not.</li></ul>"),
   ("5. bear", "<ul><li><b>a bear</b> — <i>ведмідь</i> · <b>to bear</b> — <i>терпіти; нести</i></li><li><b>unbearable</b> — <i>нестерпний</i>: <i>It's unbearable.</i> · <b>unbearably</b> — <i>нестерпно</i>: <i>It's unbearably cold today.</i></li><li><b>I can't bear</b> that noise. — <i>Не витримую цього шуму.</i></li><li><b>bear responsibility for</b> — <i>нести відповідальність за</i>: <i>He will bear responsibility for this agreement.</i></li></ul>"),
   ("6. Useful words", "<ul><li><b>evidence</b> — <i>докази, підстави</i> (uncountable): <i>I have no evidence.</i></li><li><b>since</b> = <i>так як</i>: <i>Since you're not feeling well…</i> · <b>since</b> = <i>з (якогось часу)</i>: <i>I haven't smoked since morning.</i></li><li><b>any minute now</b> — <i>ось-ось</i> · <b>in a minute</b> — <i>за хвилину</i></li><li><b>a missile</b> — <i>ракета</i> (AmE /ˈmɪsəl/, BrE /ˈmɪsaɪl/) · <b>a cruise / ballistic missile</b> · <b>a missile strike</b> · <b>shoot down</b> — <i>збити</i></li><li><b>just above the ground</b> · <b>I can't imagine what you felt.</b></li></ul>")],
 "extra": [
   ("Materials", "<ul><li>📐 <a href='https://villevian.github.io/bp-a2plus/grammar/future.html'>Grammar: Talking about the future</a></li><li>✏️ <a href='../lessons/grammar/all/future-forms.html'>Practice: will or going to? + dialogues</a></li></ul>")],
 "next": "<b>Monday.</b> We finish «Let's practice» (sentences 6–15) and continue with the future and conditional sentences.",
 "ua": {
 "datehuman": "11 грудня 2026",
 "lead": "Важкий ранок для нас обох, і все одно сильний урок. Ви розповіли англійською про лютий 2022-го на Харківщині — складна історія, і ви знайшли слова. Потім ми розділили майбутнє на дві гілки: <b>плани</b> і <b>події</b>. Ви сперечалися, питали й перевіряли кожне правило — а в самому кінці сказали абсолютно правильно: <i>I'm going to do it.</i>",
 "focus": FOCUS_F_UA,
 "level": {"overall": 1.2, "label": "A2+",
   "skills": [("Розмова з людьми", 1.3, "A2+"), ("Словниковий запас", 2, "B1"), ("Граматика", 0.8, "A2"), ("Плавність", 1.3, "A2+"), ("Аудіювання (носії)", 1, "A2+")],
   "note": "Оцінка ШІ за записом уроку (за дескрипторами CEFR), перевірена вчителем. Сьогодні урок був переважно граматичний, тож англійською ви говорили менше, ніж зазвичай; рівень такий самий, як минулого разу."},
 "speed": {"wpm": 88, "fillers": 9, "fillgoal": 8, "real": 80, "share": 25,
   "note": "Приблизно: сьогодні англійською ви говорили переважно короткими реченнями з вправи та в історії на початку.",
   "tip": "<b>«Е-е» менше, ніж раніше</b> — приблизно 1 на 11 слів. Тримайте тиху паузу замість «е-е»: <i>Let me think…</i>"},
 "better": [
   "<b>Довга історія в минулому:</b> <i>we could see Russian military planes above our house… I could see it from the window of my house.</i>",
   "<b>Нове речення — самостійно:</b> <i>He will bear responsibility for this agreement.</i>",
   "<b>Ви знайшли ключове слово:</b> <i>John <b>has decided</b></i> → <i>he is going to start</i>. Саме так і обирають.",
   "<b>Ідеальне завершення:</b> <i>I'm going to do it.</i> — план, сказаний через going to."],
 "well": [
   "<b>Ви не приймаєте правило без обґрунтування:</b> «У мене є підстава приготувати — чому ж не going to?» Так граматику читає юрист 🙂",
   "<b>Своє слово для цього:</b> <i>волевиявлення</i> — пропозиція в момент розмови. Саме так!",
   "<b>Точні питання:</b> <i>will</i> чи <i>can</i> на мітингу? <i>I'm not doing</i> чи <i>I don't do</i>? Що з <i>if</i> у минулому?",
   "<b>Думаєте прикладами зі свого життя:</b> суд, ринок, мітинг."],
 "did": [
   "<b>Розминка:</b> атака на Черкащину; ваша історія про перші дні війни; <i>I can't imagine what you felt.</i>",
   "<b>bear:</b> <i>a bear</i> (ведмідь) і <i>to bear</i> (терпіти, нести): <i>it's unbearable, unbearably cold, I can't bear that noise, bear responsibility.</i>",
   "<b>Майбутнє:</b> картка «Let's talk about future» — плани зеленим, прогнози рожевим.",
   "<b>when, as soon as, after, before, until, if</b> + present simple; перший погляд на <i>would</i>: <i>I would call you if I came.</i>",
   "<b>Вправа «Let's practice»:</b> речення 1–5 разом; <i>I'm not doing that</i> і <i>I don't do that, and I'm not going to start</i>."],
 "errors": [
   ("1. Прогноз за ознаками <br>" + U("найважливіше"), "Look at the sky! It is raining any minute now.", "Look at the sky! <b>It's going to rain</b> any minute now."),
   ("2. Пропозиція в момент розмови", "Since you are not feeling well, I am going to cook dinner tonight.", "Since you're not feeling well, <b>I'll cook</b> dinner tonight."),
   ("3. promise + will", "I will promise to do it, but…", "<b>I promise I'll</b> do it. · I'm <b>not going to</b> do it."),
   ("4. am / is / are", "And I not going to do it in future.", "I don't do that, and I<b>'m not going to</b> start."),
   ("5. Past Simple", "planes flied very near ground", "the planes <b>flew</b> very low, just <b>above</b> the ground"),
   ("6. news (незлічуване)", "I saw a news in Telegram.", "I saw <b>the news</b> on Telegram."),
   ("7. Порядок слів", "Are you now in Cherkasy?", "Are you in Cherkasy <b>now</b>?"),
   ("8. Дрібниці", "any minutes now · condition sentences", "any <b>minute</b> now · <b>conditional</b> sentences")],
 "checktip": "Перед реченням про майбутнє спитайте себе: це мій план чи прогноз? Я вирішила зараз чи раніше?",
 "rules": [
   ("1. Дві гілки: плани 🟢 і події 🩷", "<ul><li><b>🟢 Плани, рішення, домовленості:</b> <i>I'll open the window</i> (зараз) · <i>I'm going to start</i> (вирішила раніше) · <i>I'm meeting a client at 10</i> (домовилися) · <i>The train leaves at 6</i> (розклад).</li><li><b>🩷 Події, прогнози:</b> <i>I think it will rain</i> (думка) · <i>Look at the clouds — it's going to rain</i> (є ознаки) · <i>I'll call you when I arrive</i>.</li><li>Present continuous для прогнозів <b>не</b> вживаємо.</li><li>Усі правила: <a href='https://villevian.github.io/bp-a2plus/grammar/future.html'>Grammar · Talking about the future</a></li></ul>"),
   ("2. will — не «універсальне майбутнє»", "<ul><li>З <i>will</i> вас зрозуміють завжди, але звучатиме як обіцянка або раптове рішення.</li><li><i>I'll send you an email</i> — обіцяю, можете на це розраховувати. · <i>I'm going to send you an email after the meeting</i> — це мій план / наша звичайна рутина.</li><li><b>Will you do that?</b> — No, <b>I'll do that.</b> (мітинг: хто знайде документ?)</li></ul>"),
   ("3. when / if / until + present", "<ul><li><i>I'll call you <b>when / as soon as / after / if</b> I <b>arrive</b>.</i></li><li>Після цих слів <i>will</i> не ставимо — те саме правило, що в умовних реченнях (conditional sentences).</li><li><b>would</b> — це <i>will</i> у минулій формі: <i>I would call you if I came</i> — про уявне. Розберемо окремо.</li></ul>"),
   ("4. Як сказати «ні»", "<ul><li><b>I'm not doing that.</b> — Я цього не робитиму, не розраховуйте: <i>A party all night? I'm not doing that, I need sleep.</i></li><li><b>I don't do that, and I'm not going to start.</b> — Я цього взагалі не роблю і не збираюся.</li><li><b>I won't</b> = I will not.</li></ul>"),
   ("5. bear", "<ul><li><b>a bear</b> — <i>ведмідь</i> · <b>to bear</b> — <i>терпіти; нести</i></li><li><b>unbearable</b> — <i>нестерпний</i>: <i>It's unbearable.</i> · <b>unbearably</b> — <i>нестерпно</i>: <i>It's unbearably cold today.</i></li><li><b>I can't bear</b> that noise. — <i>Не витримую цього шуму.</i></li><li><b>bear responsibility for</b> — <i>нести відповідальність за</i>: <i>He will bear responsibility for this agreement.</i></li></ul>"),
   ("6. Корисні слова", "<ul><li><b>evidence</b> — <i>докази, підстави</i> (незлічуване): <i>I have no evidence.</i></li><li><b>since</b> = <i>так як</i>: <i>Since you're not feeling well…</i> · <b>since</b> = <i>з (якогось часу)</i>: <i>I haven't smoked since morning.</i></li><li><b>any minute now</b> — <i>ось-ось</i> · <b>in a minute</b> — <i>за хвилину</i></li><li><b>a missile</b> — <i>ракета</i> (амер. /ˈmɪsəl/, брит. /ˈmɪsaɪl/) · <b>a cruise / ballistic missile</b> · <b>a missile strike</b> · <b>shoot down</b> — <i>збити</i></li><li><b>just above the ground</b> — <i>над самою землею</i> · <b>I can't imagine what you felt.</b> — <i>Не можу уявити, що ви відчували.</i></li></ul>")],
 "extra": [
   ("Матеріали", "<ul><li>📐 <a href='https://villevian.github.io/bp-a2plus/grammar/future.html'>Граматика: Talking about the future</a></li><li>✏️ <a href='../lessons/grammar/all/future-forms.html'>Практика: will чи going to? + діалоги</a></li></ul>")],
 "next": "<b>Понеділок.</b> Закінчуємо «Let's practice» (речення 6–15) і продовжуємо майбутнє та умовні речення."
 }
})
FOCUS_H = [
 ("1. a / an with health problems", "<i>I've got <b>a</b> headache, <b>a</b> sore throat, <b>a</b> temperature, <b>an</b> upset stomach.</i> But <i><b>the</b> flu</i>, and no article with <i>asthma, hay fever</i>."),
 ("2. Hard sounds", "<i>throat</i> /θrəʊt/, <i>breath</i> /breθ/, <i>cough</i> /kɒf/, <i>temperature</i> /ˈtemprətʃə/. Say them slowly, then at normal speed."),
 ("3. Past Simple when you tell or read", "<i>the last time I <b>checked</b></i>, <i>I <b>took</b> some aspirin</i>, <i>it <b>didn't</b> work</i>.")]
FOCUS_H_UA = [
 ("1. a / an з проблемами здоров'я", "<i>I've got <b>a</b> headache, <b>a</b> sore throat, <b>a</b> temperature, <b>an</b> upset stomach.</i> Але <i><b>the</b> flu</i>, а з <i>asthma, hay fever</i> артикля немає."),
 ("2. Складні звуки", "<i>throat</i> /θrəʊt/, <i>breath</i> /breθ/, <i>cough</i> /kɒf/, <i>temperature</i> /ˈtemprətʃə/. Скажіть повільно, потім у звичайному темпі."),
 ("3. Past Simple, коли розповідаєте чи читаєте", "<i>the last time I <b>checked</b></i>, <i>I <b>took</b> some aspirin</i>, <i>it <b>didn't</b> work</i>.")]
LESSONS.append({
 "date": "2026-12-15", "datehuman": "15 December 2026",
 "title": "Health: symptoms and remedies · under the weather",
 "points": ["ache or pain: headache, backache, sore throat", "Illnesses and what helps: inhaler, thermometer, honey and lemon", "Guess the problem: 9 short texts", "under the weather, has to do with, get well soon", "Speaking speed: ≈76 words/min"],
 "lead": "A vocabulary lesson about health: symptoms, illnesses and what helps. You read nine short texts aloud and found the right problem every time. You worked hard on difficult sounds like <i>throat, breath, temperature</i>, and you picked up a new phrase on the spot and kept using it: <i>Maybe oysters have to do with an upset stomach.</i>",
 "focus": FOCUS_H,
 "level": {"overall": 1.2, "label": "A2+",
   "skills": [("Speaking with people", 1.3, "A2+"), ("Vocabulary", 2, "B1"), ("Grammar accuracy", 0.8, "A2"), ("Fluency", 1.3, "A2+"), ("Listening (native speed)", 1, "A2+")],
   "note": "AI estimate from the lesson recording (CEFR descriptors), checked by your teacher. Today was a vocabulary and reading lesson, so there was less free speaking than usual; the level is the same as last time."},
 "speed": {"wpm": 76, "fillers": "—", "fillgoal": 8, "real": 76, "share": 30,
   "note": "Approximate: today you mostly read short texts aloud and said single new words, so this is your reading pace, not free speech. The <i>uh</i> count was not measured today.",
   "tip": "<b>Reading aloud is great practice for speed.</b> Read each short text twice: first slowly for the sounds, then at normal speed, as if you are telling a friend."},
 "better": [
   "<b>A new phrase, used again and again:</b> <i>Maybe oysters have to do with an upset stomach.</i> · <i>A thermometer has to do with a temperature.</i> · <i>The flu maybe has to do with some aspirin.</i>",
   "<b>You built the idiom yourself:</b> <i>A person is feeling under the weather.</i>",
   "<b>You corrected yourself:</b> <i>an allergy… oh no, hay fever.</i> Exactly right.",
   "<b>Long sentences read clearly:</b> <i>If I eat any kind of chocolate, I get a horrible red rash all over my body.</i> · <i>I was sick three times last night and I still feel awful today.</i>"],
 "well": [
   "<b>You give a reason for your answer:</b> <i>I think it is the flu. Because…</i> high fever and a strong headache.",
   "<b>You guess politely with I think and maybe:</b> <i>I think it is an allergy.</i> · <i>Maybe it is a sore throat.</i>",
   "<b>You agree in natural English:</b> <i>You are right.</i> · <i>Maybe you're right.</i>",
   "<b>You don't give up on a hard word:</b> you repeated <i>throat, temperature, appetite, awful</i> until they sounded right."],
 "did": [
   "<b>Warm-up:</b> <i>How are you?</i> and how to say how someone feels: <i>I have a headache. / I've got a headache. She has a sore throat.</i>",
   "<b>ache or pain:</b> <i>headache, backache, stomach ache</i>; <i>a little pain, a sharp pain, severe pain</i>; <i>It doesn't matter, mind over matter, under the weather</i>.",
   "<b>Illnesses and what helps:</b> <i>an allergy, asthma, the flu, hay fever, a nosebleed, a sore throat, a temperature, an upset stomach</i> matched with <i>an inhaler, a thermometer, aspirin, honey and lemon, tissues, oysters, a bed</i>; <i>blow your nose</i>.",
   "<b>Which is the most serious?</b> The flu, because of a high fever and possible <i>complications</i>; <i>totally, completely, absolutely, naturally, definitely</i>.",
   "<b>Guess the problem:</b> nine short texts; <i>sneeze, a rash all over my body, get out of breath, cough, it hurts when I swallow, lose my voice, lose my appetite, sweat, up to 20 minutes, as well</i>; <i>Get well soon!</i>"],
 "errors": [
   ("1. a / an / the <br>" + U("найважливіше"), "Is flu. It is a flu. · Tissues have to do with nosebleed.", "It's <b>the</b> flu. · Tissues have to do with <b>a</b> nosebleed.<br><small>the flu always has <i>the</i>; most other health problems take <i>a / an</i>.</small>"),
   ("2. Giving a reason", "Because with disease has high fever and … hard headache.", "Because <b>with the flu you have a high</b> fever and a <b>strong</b> headache.<br><small>after <i>because</i> you need a full sentence: subject + verb.</small>"),
   ("3. under the weather", "All under weather.", "A person <b>is feeling under the</b> weather.<br><small>it's a fixed phrase: <i>feel / be under the weather</i>, always with <i>the</i>.</small>"),
   ("4. Past Simple", "it was 40 degrees the last time I check it", "it was 40 degrees the last time I <b>checked</b><br><small>a finished action in the past, so the verb takes <i>-ed</i>.</small>"),
   ("5. Word choice", "It hot when I swallow. · some pills of aspirin", "It <b>hurts</b> when I swallow. · some <b>aspirin</b> / some aspirin <b>tablets</b><br><small><i>hurt</i> is the verb for pain; <i>aspirin</i> is usually uncountable.</small>"),
   ("6. Pronunciation", "throw · brave · I called · temperate temperature", "<b>throat</b> /θrəʊt/ · <b>breath</b> /breθ/ · I <b>cough</b> /kɒf/ · <b>temperature</b> /ˈtemprətʃə/<br><small>these sounds change the word: <i>throw</i> is «кидати», <i>brave</i> is «сміливий».</small>")],
 "checktip": "Before a health word, add the little word: <i>a headache, a sore throat, a temperature, an upset stomach, the flu</i>.",
 "rules": [
   ("1. ache or pain?", "<ul><li><b>-ache</b> for a few parts of the body: <i>a headache, a backache, a stomach ache, a toothache, an earache</i>.</li><li><b>pain</b> for everything else: <i>a pain in my back, a pain in my knee</i>.</li><li>How strong: <i>a little pain, a sharp pain</i> " + U("гострий") + ", <i>severe pain</i> " + U("сильний") + ", <i>a strong / bad headache</i>.</li><li><b>I have / I've got</b> a headache. · She <b>has / has got</b> a sore throat.</li></ul>"),
   ("2. Illnesses and articles", "<ul><li><b>a / an:</b> <i>a headache, a sore throat, a temperature, a cough, a rash, a nosebleed, an upset stomach, an allergy</i>.</li><li><b>the:</b> <i>the flu</i> " + U("грип") + ".</li><li><b>No article:</b> <i>asthma, hay fever</i> " + U("сінна гарячка, алергія на пилок") + ".</li></ul>"),
   ("3. What helps", "<ul><li><b>an inhaler</b> — <i>інгалятор</i> (asthma) · <b>a thermometer</b> /θəˈmɒmɪtə/ — <i>термометр</i></li><li><b>aspirin</b> /ˈæsprɪn/ · <b>honey and lemon</b> for a sore throat · <b>tissues</b> — <i>серветки</i></li><li><b>blow your nose</b> — <i>висякатися</i>: <i>I need to blow my nose.</i> · <b>stay in bed</b></li></ul>"),
   ("4. Describing symptoms", "<ul><li><b>sneeze</b> — <i>чхати</i> · <b>cough</b> /kɒf/ — <i>кашляти; кашель</i></li><li><b>a rash all over my body</b> — <i>висип по всьому тілу</i></li><li><b>get out of breath</b> — <i>задихатися</i> · breath /breθ/ (noun), breathe /briːð/ (verb)</li><li><b>It hurts when I swallow</b> — <i>боляче ковтати</i> · <b>lose my voice</b> — <i>втрачати голос</i> · <b>lose my appetite</b> /ˈæpɪtaɪt/</li><li><b>sweat</b> /swet/ — <i>пітніти</i> · <b>feel hot and cold</b> · <b>feel awful</b> /ˈɔːfəl/</li></ul>"),
   ("5. Useful phrases", "<ul><li><b>feel under the weather</b> — <i>нездужати</i>: <i>I'm feeling a bit under the weather.</i></li><li><b>It doesn't matter</b> — <i>неважливо</i> · <b>It matters</b> — <i>це важливо</i> · <b>mind over matter</b> — <i>сила духу над тілом</i></li><li><b>has to do with</b> — <i>пов'язаний з</i>: <i>Asthma has to do with an inhaler.</i></li><li><b>complications</b> — <i>ускладнення</i>: <i>After the flu, a person might have complications.</i></li><li><b>up to 20 minutes</b> — <i>до 20 хвилин</i> · <b>as well</b> = also, at the end: <i>I'm losing my voice as well.</i></li><li><b>Get well soon!</b> — <i>Одужуйте!</i> · <b>Thank you very much.</b></li></ul>"),
   ("6. -ly words", "<ul><li><i>total → <b>totally</b>, complete → <b>completely</b>, absolute → <b>absolutely</b>, natural → <b>naturally</b>, normal → <b>normally</b>, definite → <b>definitely</b></i>.</li><li><b>-ly</b> works like <i>-mente</i> in Portuguese and Spanish.</li><li><i>I totally agree.</i> · <i>Definitely, it's an allergy.</i></li></ul>")],
 "extra": [("Homework", "<ul><li>🩺 <a href='../lessons/health/all/hw.html'>Health: feeling under the weather</a> — about 25 minutes</li></ul>")],
 "next": "<b>This week:</b><ol><li>Do the <a href='../lessons/health/all/hw.html'>Health homework</a>: listen to the hard words, ache or pain, <i>has to do with</i>, <i>a / an / the</i>, the nine texts and a Slack chat with a colleague.</li><li>Read the nine texts aloud twice: first slowly for <i>throat, breath, cough, temperature</i>, then at normal speed.</li><li>Record a <b>30-second voice message in Telegram</b>: a colleague is ill — say you're sorry, wish them well and offer help (the plan is in step 7 of the homework).</li><li>Before every health word, add the little word: <i>a headache, an upset stomach, the flu</i>.</li></ol><b>Next lesson:</b> your teacher will confirm the day.",
 "ua": {
 "datehuman": "15 грудня 2026",
 "lead": "Урок лексики про здоров'я: симптоми, хвороби і що допомагає. Ви прочитали вголос дев'ять коротких текстів і щоразу правильно визначили проблему. Ви старанно працювали над складними звуками, як-от <i>throat, breath, temperature</i>, а ще одразу підхопили нову фразу і вживали її знову й знову: <i>Maybe oysters have to do with an upset stomach.</i>",
 "focus": FOCUS_H_UA,
 "level": {"overall": 1.2, "label": "A2+",
   "skills": [("Розмова з людьми", 1.3, "A2+"), ("Словниковий запас", 2, "B1"), ("Граматика", 0.8, "A2"), ("Плавність", 1.3, "A2+"), ("Аудіювання (носії)", 1, "A2+")],
   "note": "Оцінка ШІ за записом уроку (за дескрипторами CEFR), перевірена вчителем. Сьогодні урок був про лексику й читання, тож вільного мовлення було менше, ніж зазвичай; рівень такий самий, як минулого разу."},
 "speed": {"wpm": 76, "fillers": "—", "fillgoal": 8, "real": 76, "share": 30,
   "note": "Приблизно: сьогодні ви переважно читали короткі тексти вголос і повторювали нові слова, тож це темп читання, а не вільного мовлення. «Е-е» сьогодні не рахували.",
   "tip": "<b>Читання вголос добре тренує темп.</b> Читайте кожен короткий текст двічі: спершу повільно, стежачи за звуками, потім у звичайному темпі, ніби розповідаєте подрузі."},
 "better": [
   "<b>Нова фраза, яку ви вживали знову й знову:</b> <i>Maybe oysters have to do with an upset stomach.</i> · <i>A thermometer has to do with a temperature.</i> · <i>The flu maybe has to do with some aspirin.</i>",
   "<b>Ви самі склали ідіому:</b> <i>A person is feeling under the weather.</i>",
   "<b>Ви виправили себе:</b> <i>an allergy… oh no, hay fever.</i> Саме так.",
   "<b>Довгі речення, прочитані чітко:</b> <i>If I eat any kind of chocolate, I get a horrible red rash all over my body.</i> · <i>I was sick three times last night and I still feel awful today.</i>"],
 "well": [
   "<b>Ви пояснюєте свою відповідь:</b> <i>I think it is the flu. Because…</i> висока температура і сильний головний біль.",
   "<b>Ви ввічливо припускаєте через I think і maybe:</b> <i>I think it is an allergy.</i> · <i>Maybe it is a sore throat.</i>",
   "<b>Ви погоджуєтеся природною англійською:</b> <i>You are right.</i> · <i>Maybe you're right.</i>",
   "<b>Ви не здаєтеся на складному слові:</b> повторювали <i>throat, temperature, appetite, awful</i>, поки не зазвучало правильно."],
 "did": [
   "<b>Розминка:</b> <i>How are you?</i> і як сказати, як хтось почувається: <i>I have a headache. / I've got a headache. She has a sore throat.</i>",
   "<b>ache чи pain:</b> <i>headache, backache, stomach ache</i>; <i>a little pain, a sharp pain, severe pain</i>; <i>It doesn't matter, mind over matter, under the weather</i>.",
   "<b>Хвороби і що допомагає:</b> <i>an allergy, asthma, the flu, hay fever, a nosebleed, a sore throat, a temperature, an upset stomach</i> разом з <i>an inhaler, a thermometer, aspirin, honey and lemon, tissues, oysters, a bed</i>; <i>blow your nose</i>.",
   "<b>Що найсерйозніше?</b> Грип, бо висока температура і можливі <i>complications</i> (ускладнення); <i>totally, completely, absolutely, naturally, definitely</i>.",
   "<b>Вгадайте проблему:</b> дев'ять коротких текстів; <i>sneeze, a rash all over my body, get out of breath, cough, it hurts when I swallow, lose my voice, lose my appetite, sweat, up to 20 minutes, as well</i>; <i>Get well soon!</i>"],
 "errors": [
   ("1. a / an / the <br>" + U("найважливіше"), "Is flu. It is a flu. · Tissues have to do with nosebleed.", "It's <b>the</b> flu. · Tissues have to do with <b>a</b> nosebleed.<br><small>з грипом завжди <i>the</i>; більшість інших проблем — з <i>a / an</i>.</small>"),
   ("2. Пояснення причини", "Because with disease has high fever and … hard headache.", "Because <b>with the flu you have a high</b> fever and a <b>strong</b> headache.<br><small>після <i>because</i> потрібне повне речення: підмет + дієслово.</small>"),
   ("3. under the weather", "All under weather.", "A person <b>is feeling under the</b> weather.<br><small>це сталий вираз: <i>feel / be under the weather</i>, завжди з <i>the</i>.</small>"),
   ("4. Past Simple", "it was 40 degrees the last time I check it", "it was 40 degrees the last time I <b>checked</b><br><small>завершена дія в минулому, тому дієслово з <i>-ed</i>.</small>"),
   ("5. Вибір слова", "It hot when I swallow. · some pills of aspirin", "It <b>hurts</b> when I swallow. · some <b>aspirin</b> / some aspirin <b>tablets</b><br><small><i>hurt</i> — дієслово «боліти»; <i>aspirin</i> зазвичай незлічуване.</small>"),
   ("6. Вимова", "throw · brave · I called · temperate temperature", "<b>throat</b> /θrəʊt/ · <b>breath</b> /breθ/ · I <b>cough</b> /kɒf/ · <b>temperature</b> /ˈtemprətʃə/<br><small>ці звуки змінюють слово: <i>throw</i> — «кидати», <i>brave</i> — «сміливий».</small>")],
 "checktip": "Перед словом про здоров'я додайте маленьке слово: <i>a headache, a sore throat, a temperature, an upset stomach, the flu</i>.",
 "rules": [
   ("1. ache чи pain?", "<ul><li><b>-ache</b> для кількох частин тіла: <i>a headache, a backache, a stomach ache, a toothache, an earache</i>.</li><li><b>pain</b> для всього іншого: <i>a pain in my back, a pain in my knee</i>.</li><li>Наскільки сильно: <i>a little pain</i> (трохи болить), <i>a sharp pain</i> (гострий), <i>severe pain</i> (сильний), <i>a strong / bad headache</i>.</li><li><b>I have / I've got</b> a headache. · She <b>has / has got</b> a sore throat.</li></ul>"),
   ("2. Хвороби та артиклі", "<ul><li><b>a / an:</b> <i>a headache, a sore throat, a temperature, a cough, a rash, a nosebleed, an upset stomach, an allergy</i>.</li><li><b>the:</b> <i>the flu</i> (грип).</li><li><b>Без артикля:</b> <i>asthma, hay fever</i> (сінна гарячка, алергія на пилок).</li></ul>"),
   ("3. Що допомагає", "<ul><li><b>an inhaler</b> — <i>інгалятор</i> (астма) · <b>a thermometer</b> /θəˈmɒmɪtə/ — <i>термометр</i></li><li><b>aspirin</b> /ˈæsprɪn/ · <b>honey and lemon</b> — <i>мед і лимон</i> від болю в горлі · <b>tissues</b> — <i>серветки</i></li><li><b>blow your nose</b> — <i>висякатися</i>: <i>I need to blow my nose.</i> · <b>stay in bed</b> — <i>лежати в ліжку</i></li></ul>"),
   ("4. Як описати симптоми", "<ul><li><b>sneeze</b> — <i>чхати</i> · <b>cough</b> /kɒf/ — <i>кашляти; кашель</i></li><li><b>a rash all over my body</b> — <i>висип по всьому тілу</i></li><li><b>get out of breath</b> — <i>задихатися</i> · breath /breθ/ (іменник), breathe /briːð/ (дієслово)</li><li><b>It hurts when I swallow</b> — <i>боляче ковтати</i> · <b>lose my voice</b> — <i>втрачати голос</i> · <b>lose my appetite</b> /ˈæpɪtaɪt/ — <i>втратити апетит</i></li><li><b>sweat</b> /swet/ — <i>пітніти</i> · <b>feel hot and cold</b> — <i>кидає то в жар, то в холод</i> · <b>feel awful</b> /ˈɔːfəl/ — <i>почуватися жахливо</i></li></ul>"),
   ("5. Корисні фрази", "<ul><li><b>feel under the weather</b> — <i>нездужати</i>: <i>I'm feeling a bit under the weather.</i></li><li><b>It doesn't matter</b> — <i>неважливо</i> · <b>It matters</b> — <i>це важливо</i> · <b>mind over matter</b> — <i>сила духу над тілом</i></li><li><b>has to do with</b> — <i>пов'язаний з</i>: <i>Asthma has to do with an inhaler.</i></li><li><b>complications</b> — <i>ускладнення</i>: <i>After the flu, a person might have complications.</i></li><li><b>up to 20 minutes</b> — <i>до 20 хвилин</i> · <b>as well</b> = also, у кінці речення: <i>I'm losing my voice as well.</i></li><li><b>Get well soon!</b> — <i>Одужуйте!</i> · <b>Thank you very much.</b> — <i>Дуже дякую.</i></li></ul>"),
   ("6. Слова на -ly", "<ul><li><i>total → <b>totally</b>, complete → <b>completely</b>, absolute → <b>absolutely</b>, natural → <b>naturally</b>, normal → <b>normally</b>, definite → <b>definitely</b></i>.</li><li><b>-ly</b> працює як <i>-mente</i> у португальській та іспанській.</li><li><i>I totally agree.</i> · <i>Definitely, it's an allergy.</i></li></ul>")],
 "extra": [("Домашнє завдання", "<ul><li>🩺 <a href='../lessons/health/all/hw.html'>Health: feeling under the weather</a> — приблизно 25 хвилин</li></ul>")],
 "next": "<b>Цього тижня:</b><ol><li>Виконайте <a href='../lessons/health/all/hw.html'>домашнє завдання Health</a>: складні слова на слух, ache чи pain, <i>has to do with</i>, <i>a / an / the</i>, дев'ять текстів і чат у Slack з колегою.</li><li>Прочитайте дев'ять текстів уголос двічі: спершу повільно, стежачи за <i>throat, breath, cough, temperature</i>, потім у звичайному темпі.</li><li>Запишіть <b>голосове на 30 секунд у Telegram</b>: колега захворів — скажіть, що вам шкода, побажайте одужати й запропонуйте допомогу (план — у кроці 7 домашнього завдання).</li><li>Перед кожним словом про здоров'я додавайте маленьке слово: <i>a headache, an upset stomach, the flu</i>.</li></ol><b>Наступний урок:</b> день підтвердить вчитель."
 }
})

FOCUS_I = [
 ("1. might / may have + 3rd form (new)", "Why is she ill? <i>She <b>might have eaten</b> ice cream outside.</i> · <i>She <b>may have worked</b> a lot.</i> Always <b>have</b> (never <i>has</i>) after <i>might / may</i>."),
 ("2. Advice with should", "<i>She <b>should</b> take a painkiller.</i> · <i>He <b>should</b> make an appointment.</i> After <i>should</i> — verb without <i>to</i>."),
 ("3. a / an with health problems", "<i>a headache, an earache, a sore throat, a high fever, a rash, an upset stomach</i> — but <i><b>the</b> flu</i>.")]
FOCUS_I_UA = [
 ("1. might / may have + 3-тя форма (нове)", "Чому вона захворіла? <i>She <b>might have eaten</b> ice cream outside.</i> · <i>She <b>may have worked</b> a lot.</i> Після <i>might / may</i> завжди <b>have</b> (ніколи <i>has</i>)."),
 ("2. Порада з should", "<i>She <b>should</b> take a painkiller.</i> · <i>He <b>should</b> make an appointment.</i> Після <i>should</i> — дієслово без <i>to</i>."),
 ("3. a / an з проблемами здоров'я", "<i>a headache, an earache, a sore throat, a high fever, a rash, an upset stomach</i> — але <i><b>the</b> flu</i>.")]
_ERR19 = [
 ("1. work or job", "in ending of year, we have a lot of job", "<b>At the end of the year</b> we have a lot of <b>work</b>.<br><small>EN_WORK</small>"),
 ("2. might / may have + 3rd form", "Maybe she ate bad food. · she may has… · Maybe she might…", "She <b>might have eaten</b> something bad. · She <b>may have worked</b> a lot.<br><small>EN_MIGHT</small>"),
 ("3. want + person + to", "I want that my children will be people of the world.", "I want <b>them to be</b> people of the world.<br><small>EN_WANT</small>"),
 ("4. a / an", "Peter has a earache. · Lucy has fever. · She has throat ache.", "Peter has <b>an</b> earache. · Lucy has <b>a (high)</b> fever. · She has <b>a sore throat</b>.<br><small>EN_ART</small>"),
 ("5. -s with he / she", "she need take a pill · whenever he touch it", "she <b>needs to</b> take a pill · whenever he <b>touches</b> /ˈtʌtʃɪz/ it<br><small>EN_S</small>"),
 ("6. Word choice", "for family's members · we plan to packet presents · herb tea · take an appointment · a good songer · I can't teach my children myself very good", "for <b>family members</b> · we're <b>planning to wrap (up)</b> presents · <b>herbal</b> tea · <b>make</b> an appointment · a good <b>singer</b> · very <b>well</b><br><small>EN_WORD</small>")]
def _err(lang):
    t = {"en": {"EN_WORK": "<i>work</i> is uncountable — the amount of work; <i>a job</i> is a position or one task: <i>I have a job. You did a great job!</i>",
                "EN_MIGHT": "a guess about the past: <i>might / may + have + 3rd form</i>; don't add <i>maybe</i>.",
                "EN_WANT": "<i>want / expect someone <b>to do</b></i> — not <i>want that…</i>",
                "EN_ART": "<i>an</i> before a vowel sound: <i>an earache, an upset stomach</i>; <i>fever</i> is countable: <i>a high fever</i>.",
                "EN_S": "he / she / it + verb<b>-s</b>; after <i>sh, ch, s</i> it's <i>-es</i> /ɪz/: <i>touches, washes</i>.",
                "EN_WORD": "<i>pack</i> = suitcases; <i>wrap</i> = presents in paper. <i>sing → singer</i>."},
         "ua": {"EN_WORK": "<i>work</i> незлічуване — обсяг роботи; <i>a job</i> — посада або одне завдання: <i>I have a job. You did a great job!</i>",
                "EN_MIGHT": "припущення про минуле: <i>might / may + have + 3-тя форма</i>; <i>maybe</i> не додаємо.",
                "EN_WANT": "<i>want / expect someone <b>to do</b></i> — а не <i>want that…</i>",
                "EN_ART": "<i>an</i> перед голосним звуком: <i>an earache, an upset stomach</i>; <i>fever</i> злічуване: <i>a high fever</i>.",
                "EN_S": "he / she / it + дієслово<b>-s</b>; після <i>sh, ch, s</i> — <i>-es</i> /ɪz/: <i>touches, washes</i>.",
                "EN_WORD": "<i>pack</i> — валізи; <i>wrap</i> — подарунки в папір. <i>sing → singer</i>."}}[lang]
    out = []
    for a, b, c in _ERR19:
        for k, v in t.items(): c = c.replace(k, v)
        out.append((a if lang == "en" else a.replace("work or job", "work чи job").replace("Word choice", "Вибір слова").replace("want + person + to", "want + людина + to").replace("3rd form", "3-тя форма").replace("-s with he / she", "-s з he / she"), b, c))
    return out
_RULES19 = {
 "en": [
  ("1. Guessing why: might / may have + 3rd form", "<ul><li><b>Now / future:</b> <i>She <b>might have</b> a cold. We <b>might have</b> coffee after the lesson.</i></li><li><b>Past:</b> <i>She <b>might have eaten</b> something bad. He <b>may have walked</b> outside without a hat.</i></li><li>Order: <b>she + might + have + 3rd form</b>. <i>have</i> never changes to <i>has</i>.</li><li>Then advice: <i>Now she <b>should</b> take a painkiller / see a dentist / stay in bed.</i></li></ul>"),
  ("2. More health words", "<ul><li><b>a toothache</b> /ˈtuːθeɪk/ · <b>an earache</b> /ˈɪəreɪk/ · <b>a rash</b> · <b>a high fever</b> · <b>a runny / dripping nose</b></li><li><b>feel chilly</b> — <i>it's a bit cold, I'm shivering</i> · <b>shiver</b> — shake from cold, fear or fever</li><li><b>skin turns / gets red</b> · <b>a painkiller</b> · <b>drops</b> · <b>a special spray</b> · <b>tissues</b> /ˈtɪʃuːz/ · <b>herbal tea</b></li><li><b>drip</b> → <i>The tap is dripping. You're dripping wet.</i></li></ul>"),
  ("3. Appointments", "<ul><li><b>make / book / schedule</b> an appointment · <b>reschedule</b> — move it · <b>miss</b> an appointment</li><li><i>She should make an appointment with a dentist.</i></li><li><b>a rehearsal</b> /rɪˈhɜːsl/ — a practice before a show · <b>an audition</b> — a test for a role</li></ul>"),
  ("4. Extreme adjectives", "<ul><li>very big → <b>huge</b> · very small → <b>tiny</b> · very angry → <b>furious</b> · very tired → <b>exhausted</b></li><li>very hungry → <b>starving</b> · very cold → <b>freezing</b> · very wet → <b>soaking wet</b></li><li>No <i>very</i> and no <i>more</i> with them: <i>It's freezing in here!</i> · <i>I'm starving!</i></li></ul>"),
  ("5. work or job · want someone to", "<ul><li><b>work</b> (uncountable): <i>I have a lot of work to do.</i> · <b>a job</b> (countable): <i>I'm looking for a job. You did a great job!</i></li><li><i>I want <b>you to</b> dress quickly.</i> · <i>I expect <b>them to</b> be people of the world.</i></li><li><b>memorize</b> numbers, pictures · <b>teach</b> my children <b>myself</b></li></ul>"),
  ("6. Christmas and money", "<ul><li><b>wrap (up)</b> presents · <b>wrapping paper</b> · presents for <b>every</b> person / for all the <b>family members</b></li><li><b>spend / make / cost a fortune</b> — a very big amount of money · <b>inherit</b> a fortune</li><li><b>wealth</b> — everything a person owns; <b>a wealthy person</b>; <b>build wealth</b> · <b>fortunate</b> — lucky</li><li><b>Hold your horses!</b> / <b>Don't rush things.</b> — «не гони коней» · <b>Easy, tiger!</b> — calm down (joking)</li></ul>"),
  ("7. Same spelling, different sound", "<ul><li><b>wind</b> /wɪnd/ — <i>Gone with the Wind</i> · <b>wind</b> /waɪnd/ — <i>wind a clock</i></li><li><b>domestic violence</b> — домашнє насильство</li></ul>")],
 "ua": [
  ("1. Припущення «чому»: might / may have + 3-тя форма", "<ul><li><b>Зараз / в майбутньому:</b> <i>She <b>might have</b> a cold. We <b>might have</b> coffee after the lesson.</i></li><li><b>Про минуле:</b> <i>She <b>might have eaten</b> something bad.</i> (можливо, з'їла щось погане) · <i>He <b>may have walked</b> outside without a hat.</i></li><li>Порядок: <b>she + might + have + 3-тя форма</b>. <i>have</i> ніколи не стає <i>has</i>.</li><li>Потім порада: <i>Now she <b>should</b> take a painkiller / see a dentist / stay in bed.</i></li></ul>"),
  ("2. Ще слова про здоров'я", "<ul><li><b>a toothache</b> /ˈtuːθeɪk/ — <i>зубний біль</i> · <b>an earache</b> /ˈɪəreɪk/ — <i>біль у вусі</i> · <b>a rash</b> — <i>висип</i> · <b>a high fever</b> — <i>висока температура</i> · <b>a runny / dripping nose</b> — <i>нежить</i></li><li><b>feel chilly</b> — <i>морозить, холоднувато</i> · <b>shiver</b> — <i>тремтіти</i> від холоду, страху чи гарячки</li><li><b>skin turns / gets red</b> — <i>шкіра червоніє</i> · <b>a painkiller</b> — <i>знеболювальне</i> · <b>drops</b> — <i>краплі</i> · <b>herbal tea</b> — <i>трав'яний чай</i></li><li><b>drip</b> — <i>капати</i>: <i>The tap is dripping. You're dripping wet.</i> (мокрий до нитки)</li></ul>"),
  ("3. Запис на прийом", "<ul><li><b>make / book / schedule</b> an appointment — <i>записатися на прийом</i> · <b>reschedule</b> — <i>перенести</i> · <b>miss</b> — <i>пропустити</i></li><li><i>She should make an appointment with a dentist.</i></li><li><b>a rehearsal</b> /rɪˈhɜːsl/ — <i>репетиція</i> · <b>an audition</b> — <i>прослуховування</i></li></ul>"),
  ("4. Екстремальні прикметники", "<ul><li>very big → <b>huge</b> · very small → <b>tiny</b> · very angry → <b>furious</b> (лютий) · very tired → <b>exhausted</b> (виснажений)</li><li>very hungry → <b>starving</b> · very cold → <b>freezing</b> · very wet → <b>soaking wet</b></li><li>Без <i>very</i> і без <i>more</i>: <i>It's freezing in here!</i> · <i>I'm starving!</i></li></ul>"),
  ("5. work чи job · want someone to", "<ul><li><b>work</b> (незлічуване, обсяг роботи): <i>I have a lot of work to do.</i> · <b>a job</b> (посада, завдання): <i>I'm looking for a job. You did a great job!</i></li><li><i>I want <b>you to</b> dress quickly.</i> (хочу, щоб ти…) · <i>I expect <b>them to</b> be people of the world.</i></li><li><b>memorize</b> — <i>запам'ятовувати</i> · <b>teach</b> my children <b>myself</b> — <i>сама вчити дітей</i></li></ul>"),
  ("6. Різдво і гроші", "<ul><li><b>wrap (up)</b> presents — <i>загортати подарунки</i> · <b>wrapping paper</b> · presents for <b>every</b> person / for all the <b>family members</b></li><li><b>spend / make / cost a fortune</b> — <i>витратити / заробити / коштувати цілий статок</i> · <b>inherit</b> — <i>успадкувати</i></li><li><b>wealth</b> — <i>статки, багатство</i>; <b>a wealthy person</b> — <i>заможна людина</i> · <b>fortunate</b> — <i>щасливий, везучий</i></li><li><b>Hold your horses!</b> / <b>Don't rush things.</b> — <i>«не гони коней»</i> · <b>Easy, tiger!</b> — <i>спокійніше</i> (жартома)</li></ul>"),
  ("7. Однаково пишуться, по-різному звучать", "<ul><li><b>wind</b> /wɪnd/ — <i>вітер</i> (Gone with the Wind) · <b>wind</b> /waɪnd/ — <i>заводити (годинник)</i></li><li><b>domestic violence</b> — <i>домашнє насильство</i></li></ul>")]}
_HW19 = "../lessons/outcomes-9-1/all/hw2.html"
LESSONS.append({
 "date": "2026-12-19", "datehuman": "19 December 2026",
 "title": "Health review · might have done · should",
 "points": ["Symptoms without help: toothache, earache, a rash, a sore throat", "Why are they ill? might / may have + 3rd form", "Advice: should, make an appointment", "Extreme adjectives: huge, freezing, starving", "work or job · want them to be · wrap up presents"],
 "lead": "A review lesson: you named symptoms from memory, without any word lists, and then learned a new B2 structure for guessing why someone is ill: <i>She might have eaten ice cream outside.</i> By the end you used it on your own and added advice with <i>should</i>. We also talked a lot: your daughter's memory classes, Christmas shopping and wrapping presents.",
 "focus": FOCUS_I,
 "level": {"overall": 1.3, "label": "A2+",
   "skills": [("Speaking with people", 1.4, "A2+"), ("Vocabulary", 2, "B1"), ("Grammar accuracy", 0.9, "A2"), ("Fluency", 1.3, "A2+"), ("Listening (native speed)", 1.1, "A2+")],
   "note": "AI estimate from the lesson recording (CEFR descriptors), checked by your teacher. More free talk today (family, Christmas plans), and you tried a B2 structure."},
 "speed": {"wpm": 70, "fillers": "many", "fillgoal": 8, "real": 70, "share": 35,
   "note": "Approximate. In free talk you often stopped to find a word (<i>uh… uh…</i>), mostly before nouns: <i>presents, family members, memorize</i>.",
   "tip": "<b>Don't stop for one word.</b> If a word doesn't come, say it another way: <i>the paper for presents</i> instead of waiting for <i>wrapping paper</i>."},
 "better": [
   "<b>A new structure on your own:</b> <i>She might have eaten ice cream outside.</i> · <i>He might have walked outside without a hat.</i>",
   "<b>Symptoms from memory:</b> <i>toothache, an upset stomach, an allergy, the flu, a rash, tissues</i> — with no list on the screen.",
   "<b>You asked about articles yourself:</b> <i>He has an upset stomach — do I need an?</i> Great attention to grammar.",
   "<b>You corrected yourself:</b> <i>they help him… them, them.</i> · <i>very good… very well.</i>"],
 "well": [
   "<b>You tell long stories:</b> your daughter can <i>memorize 70 or 80 pictures from 100</i>.",
   "<b>You talk about plans:</b> <i>I'm going to go shopping with my little girl. We're going to buy presents for all members of our family.</i>",
   "<b>You give advice:</b> <i>She should use a special spray and drink tea with honey. And should see a dentist.</i>",
   "<b>You ask about new words in context:</b> <i>dripping, chilly, shivering, wet</i>."],
 "did": [
   "<b>Warm-up:</b> planning meetings for next week; <i>work</i> or <i>job</i>; <i>How's your sore throat? — It's got better. For sure.</i>",
   "<b>Family and dreams:</b> memory classes, <i>memorize, numbers</i>; <i>I want them to be people of the world</i>; <i>I expect you to…</i>",
   "<b>Christmas:</b> <i>wrap up presents, wrapping paper, family members, every person</i>; <i>spend / make a fortune, wealth, wealthy</i>; <i>Hold your horses! Easy, tiger!</i>",
   "<b>Health review without help:</b> <i>toothache, a runny / dripping nose, an allergy, an upset stomach, a high fever, a headache, an earache, a sore throat, feel chilly, shiver, a rash, skin turns red</i>; extreme adjectives <i>huge, furious, exhausted, starving, freezing, tiny, soaking wet</i>.",
   "<b>Why are they ill? What should they do?</b> Pictures: <i>She might have eaten…</i> + <i>She should take a painkiller / make an appointment / use drops</i>; <i>book, schedule, reschedule, miss an appointment; rehearsal</i>; <i>wind / wind</i>."],
 "errors": _err("en"),
 "checktip": "Guessing about the past? <i>She <b>might have</b> + 3rd form</i>: <i>might have eaten, may have worked</i>.",
 "rules": _RULES19["en"],
 "extra": [("Homework", "<ul><li>🩺 <a href='" + _HW19 + "'>Health: why is he ill? What should he do?</a> — about 35 minutes</li><li>📖 <a href='../lessons/outcomes-9-1/all/practice.html'>Trainer: Outcomes 9.1, page 80</a></li><li>🇵🇹 <a href='../lessons/words/all/en-pt.html'>English – Portuguese – Ukrainian: word patterns</a></li></ul>")],
 "next": "<b>By Monday:</b><ol><li>Do the <a href='" + _HW19 + "'>homework</a>: Ann's voice message, <i>might have + 3rd form</i> and <i>should</i> step by step — from building sentences to your own stories and a voice reply to Ann.</li><li>Do the <a href='../lessons/outcomes-9-1/all/practice.html'>page 80 trainer</a> and say the sentences aloud.</li><li>Look through the <a href='../lessons/words/all/en-pt.html'>English – Portuguese word patterns</a> and find 5 words you can guess.</li></ol><b>Next lesson:</b> Monday at 18:00.",
 "ua": {
 "datehuman": "19 грудня 2026",
 "lead": "Урок-повторення: ви називали симптоми з пам'яті, без жодних списків слів, а потім вивчили нову конструкцію рівня B2, щоб припускати, чому людина захворіла: <i>She might have eaten ice cream outside.</i> Під кінець ви вже вживали її самостійно і додавали пораду з <i>should</i>. А ще ми багато говорили: про заняття вашої доньки з тренування пам'яті, різдвяні покупки й пакування подарунків.",
 "focus": FOCUS_I_UA,
 "level": {"overall": 1.3, "label": "A2+",
   "skills": [("Розмова з людьми", 1.4, "A2+"), ("Словниковий запас", 2, "B1"), ("Граматика", 0.9, "A2"), ("Плавність", 1.3, "A2+"), ("Аудіювання (носії)", 1.1, "A2+")],
   "note": "Оцінка ШІ за записом уроку (за дескрипторами CEFR), перевірена вчителем. Сьогодні було більше вільної розмови (сім'я, плани на Різдво), і ви спробували конструкцію рівня B2."},
 "speed": {"wpm": 70, "fillers": "багато", "fillgoal": 8, "real": 70, "share": 35,
   "note": "Приблизно. У вільній розмові ви часто зупинялися, щоб знайти слово (<i>uh… uh…</i>), здебільшого перед іменниками: <i>presents, family members, memorize</i>.",
   "tip": "<b>Не зупиняйтеся через одне слово.</b> Якщо слово не приходить, скажіть інакше: <i>the paper for presents</i> замість того, щоб чекати на <i>wrapping paper</i>."},
 "better": [
   "<b>Нова конструкція — самостійно:</b> <i>She might have eaten ice cream outside.</i> · <i>He might have walked outside without a hat.</i>",
   "<b>Симптоми з пам'яті:</b> <i>toothache, an upset stomach, an allergy, the flu, a rash, tissues</i> — без списку на екрані.",
   "<b>Ви самі запитали про артикль:</b> <i>He has an upset stomach — чи потрібен an?</i> Чудова увага до граматики.",
   "<b>Ви виправили себе:</b> <i>they help him… them, them.</i> · <i>very good… very well.</i>"],
 "well": [
   "<b>Ви розповідаєте довгі історії:</b> ваша донька може <i>memorize 70 or 80 pictures from 100</i>.",
   "<b>Ви розповідаєте про плани:</b> <i>I'm going to go shopping with my little girl. We're going to buy presents for all members of our family.</i>",
   "<b>Ви даєте поради:</b> <i>She should use a special spray and drink tea with honey. And should see a dentist.</i>",
   "<b>Ви питаєте про нові слова в контексті:</b> <i>dripping, chilly, shivering, wet</i>."],
 "did": [
   "<b>Розминка:</b> планування зустрічей на наступний тиждень; <i>work</i> чи <i>job</i>; <i>How's your sore throat? — It's got better. For sure.</i>",
   "<b>Сім'я і мрії:</b> заняття з тренування пам'яті, <i>memorize, numbers</i>; <i>I want them to be people of the world</i>; <i>I expect you to…</i>",
   "<b>Різдво:</b> <i>wrap up presents, wrapping paper, family members, every person</i>; <i>spend / make a fortune, wealth, wealthy</i>; <i>Hold your horses! Easy, tiger!</i>",
   "<b>Повторення без підказок:</b> <i>toothache, a runny / dripping nose, an allergy, an upset stomach, a high fever, a headache, an earache, a sore throat, feel chilly, shiver, a rash, skin turns red</i>; екстремальні прикметники <i>huge, furious, exhausted, starving, freezing, tiny, soaking wet</i>.",
   "<b>Чому вони захворіли? Що їм робити?</b> Картинки: <i>She might have eaten…</i> + <i>She should take a painkiller / make an appointment / use drops</i>; <i>book, schedule, reschedule, miss an appointment; rehearsal</i>; <i>wind / wind</i>."],
 "errors": _err("ua"),
 "checktip": "Припускаєте про минуле? <i>She <b>might have</b> + 3-тя форма</i>: <i>might have eaten, may have worked</i>.",
 "rules": _RULES19["ua"],
 "extra": [("Домашнє завдання", "<ul><li>🩺 <a href='" + _HW19 + "'>Health: чому він захворів? Що йому робити?</a> — приблизно 35 хвилин</li><li>📖 <a href='../lessons/outcomes-9-1/all/practice.html'>Тренажер: Outcomes 9.1, сторінка 80</a></li><li>🇵🇹 <a href='../lessons/words/all/en-pt.html'>Англійська – португальська – українська: закономірності в словах</a></li></ul>")],
 "next": "<b>До понеділка:</b><ol><li>Виконайте <a href='" + _HW19 + "'>домашнє завдання</a>: голосове від Анни, <i>might have + 3-тя форма</i> і <i>should</i> крок за кроком — від побудови речень до власних історій і голосової відповіді Анні.</li><li>Пройдіть <a href='../lessons/outcomes-9-1/all/practice.html'>тренажер за сторінкою 80</a> і промовте речення вголос.</li><li>Перегляньте <a href='../lessons/words/all/en-pt.html'>англо-португальські закономірності</a> і знайдіть 5 слів, які можна вгадати.</li></ol><b>Наступний урок:</b> понеділок о 18:00."
 }
})
