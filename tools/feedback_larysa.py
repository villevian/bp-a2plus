GOAL = {"level": 2, "label": "B1 (next level)"}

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
}]
