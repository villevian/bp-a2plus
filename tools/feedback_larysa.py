GOAL = {"level": 2, "label": "B1 (next level)", "label_ua": "B1 (наступний рівень)"}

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
 "date": "2026-11-30", "datehuman": "30 November 2026",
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
}]
