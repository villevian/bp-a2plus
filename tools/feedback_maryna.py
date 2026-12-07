# Lesson feedback data for Maryna (Business Partner A2; real level ≈ A1+). Bilingual EN / UA (below B1).
# Level scale for this student starts at A1 (LV override is read by build_feedback.py).
LV = ["A1", "A1+", "A2", "A2+", "B1", "B1+", "B2"]
GOAL = {"level": 2, "label": "A2 (next step)", "label_ua": "A2 (наступний крок)"}

FOCUS = [
 ("1. he / she / it + -s", "<i>She <b>tests</b> new features. That <b>works</b> for me. It <b>doesn’t work</b> for me.</i>"),
 ("2. a / an before jobs and things", "<i>She’s <b>a</b> marketing manager. We are <b>a</b> small start-up. I have <b>a</b> daily call.</i>"),
 ("3. am / is / are", "<i>I<b>’m</b> free on Thursday. I<b>’m</b> busy then.</i> Not <i>I free</i>.")]
FOCUS_UA = [
 ("1. he / she / it + -s", "<i>She <b>tests</b> new features. That <b>works</b> for me. It <b>doesn’t work</b> for me.</i>"),
 ("2. a / an перед професією і предметом", "<i>She’s <b>a</b> marketing manager. We are <b>a</b> small start-up. I have <b>a</b> daily call.</i>"),
 ("3. am / is / are", "<i>I<b>’m</b> free on Thursday. I<b>’m</b> busy then.</i> Не <i>I free</i>.")]

U = lambda t: '<span class="ua">%s</span>' % t

LESSONS = [{
 "date": "2026-12-07", "datehuman": "7 December 2026", "focus": FOCUS,
 "title": "Workshop 1.5: We want to meet you",
 "points": ["BrightCode: who does what", "Eva’s message: a new client", "Time zones: Kyiv = Warsaw + 1", "Are you free…? How about…? It works for me", "Your real job: plan, organize, set deadlines"],
 "lead": "A very good working lesson. You read the company page and Eva’s message aloud in English, explained who does what in the team, and agreed on a call with a client — with a real reason: <i>It doesn’t work for me because I have sprint planning with my team.</i> Your focus now: small words — <i>-s</i> after he / she / it, <i>a / an</i>, and <i>I’m</i>.",
 "level": {"overall": 1.3, "label": "A1+",
   "skills": [("Reading & understanding", 2, "A2"), ("Vocabulary", 1.5, "A1+ → A2"), ("Grammar accuracy", 1, "A1+"), ("Speaking (own ideas)", 1, "A1+"), ("Fluency", 0.9, "A1+")],
   "note": "AI estimate from the lesson recording (CEFR descriptors), checked by your teacher. You understand and read at A2 already; speaking your own ideas is catching up. The grey marks will show your next lessons, so you can see the line move."},
 "speed": {"wpm": 48, "fillers": "—", "fillgoal": 8, "real": 48, "share": 22,
   "note": "First measurement, only from your own answers (not reading aloud). Reading aloud was ≈80 words a minute.",
   "tip": "<b>Your own speaking is slow (under 60 words a minute) — that is normal for now.</b> When you read, you are fast. So: say the phrase from the page first, then change one word: <i>I’m busy then → I’m free then.</i>"},
 "better": [
   "After one hint you switched to the past: <i>I <b>met</b> my friends and we <b>ate</b> very delicious food.</i>",
   "You said a long sentence with a reason: <i>It doesn’t work for me <b>because</b> I have sprint planning with my team.</i>",
   "You used the new chunks in the chat: <i>Sorry, I’m busy then. · How about Thursday? · I’ll send an invite for Google Meet.</i>",
   "You described the team in full sentences: <i>He manages the company and talks to new clients. She designs the app screens. He works on the payment system.</i>"],
 "well": [
   "<b>You read with confidence:</b> the whole company page and Eva’s message, almost without stops.",
   "<b>You understand the main idea:</b> who Eva is, what she needs (a mobile app), how long the call is (30 minutes).",
   "<b>You know the IT words:</b> <i>features</i> = functions, <i>payment platform</i>, <i>sprint planning</i>.",
   "<b>You talked about your real job:</b> I plan meetings, organize the work in my team, talk to clients, plan the budget."],
 "did": [
   "<b>Small talk:</b> St Nicholas Day gifts (a soft toy), your weekend with friends and a steak burger.",
   "<b>1A–B BrightCode:</b> the company page; who does what — <i>manages, designs, works on, tests, finds bugs, hires</i> (≠ <i>fires</i>).",
   "<b>2A–B Eva’s message:</b> a start-up in Warsaw needs a mobile app; <i>We want to meet you · We’d love to meet you</i>.",
   "<b>3A Time zones:</b> 11:00 Warsaw = 12:00 Kyiv; your calendar; when you are free.",
   "<b>3B LinkedIn chat:</b> <i>Are you free on…? How about…? Does it work for you? It works / doesn’t work for me.</i>",
   "<b>4A Your job:</b> <i>I work in the IT department. I plan meetings, organize the work, set deadlines.</i>"],
 "errors": [
   ("1. he / she / it + -s <br>" + U("найважливіше"), "She test new features. · That work for me.", "She <b>tests</b> new features. · That <b>works</b> for me."),
   ("2. a / an", "She is market manager. · We are small startup. · I have daily call.", "She is <b>a marketing</b> manager. · We are <b>a</b> small start-up. · I have <b>a</b> daily call."),
   ("3. am / is / are", "Yes, I free on Thursday.", "Yes, <b>I’m free</b> on Thursday."),
   ("4. her / their (about Eva)", "Our company needs a mobile app for our clients.", "<b>Her</b> company needs a mobile app for <b>their</b> clients."),
   ("5. Past for the weekend", "On Saturday I meet with my friends.", "On Saturday I <b>met</b> my friends."),
   ("6. Word order and form", "We want you to meet you too. · I plan meets.", "We want to meet you, <b>too</b>. · I plan <b>meetings</b>."),
   ("7. Pronunciation", "fry · plane · spring planning", "<b>free</b> /friː/ · <b>plan</b> /plæn/ · <b>sprint</b> planning")],
 "checktip": "Talking about another person (Eva, Sofiia, Oleh)? Check the verb: <i>she test<b>s</b>, he work<b>s</b>, it work<b>s</b></i>.",
 "rules": [
   ("1. Arranging a call", "<ul><li><b>Are you free on</b> Tuesday at 11? / <b>Are you available</b> on Thursday?</li><li><b>How about</b> Thursday at 10?</li><li><b>Does</b> Thursday <b>work for you</b>?</li><li>Yes: <b>That works for me.</b> / <b>Perfect!</b></li><li>No: <b>Sorry, I’m busy then.</b> / <b>It doesn’t work for me because</b> I have sprint planning.</li><li><b>I’ll send an invite</b> for Google Meet.</li></ul>"),
   ("2. Time zones", "<ul><li>Kyiv = Warsaw <b>+ 1 hour</b>: 11:00 Warsaw time = 12:00 Kyiv time.</li><li>Always say the city: <i>at 10 <b>Warsaw time</b> (11 <b>Kyiv time</b>)</i>.</li></ul>"),
   ("3. Who does what", "<ul><li>He <b>manages</b> the company. · She <b>designs</b> the app screens. · He <b>works on</b> the payment system. · She <b>tests</b> new features and <b>finds bugs</b>.</li><li><b>hire</b> = взяти на роботу · <b>fire</b> = звільнити.</li><li><b>a feature</b> = функція застосунку.</li></ul>"),
   ("4. Deadlines", "<ul><li><b>set</b> a deadline · <b>meet</b> a deadline · <b>miss</b> a deadline · <b>agree on</b> a deadline</li><li><b>set goals</b> · <b>track</b> tasks</li></ul>"),
   ("5. Useful phrases", "<ul><li><b>work in teams</b> / <b>I’m a team player</b></li><li><b>I work in the IT department.</b></li><li><b>We’d love to meet you.</b> (softer than <i>We want to</i>)</li><li><b>a soft toy</b> = м’яка іграшка</li></ul>")],
 "extra": [
   ("Materials", "<ul><li>🧩 <a href='../lessons/1-5/all/lesson.html'>Workshop 1.5: We want to meet you</a> — 4A–4E: words from our lesson + your call plan</li><li>📚 <a href='../vocab.html'>My vocabulary</a> — practise the 1.5 phrases</li></ul>")],
 "next": "<b>Thursday, 10 December — you lead the call with Eva!</b> Before the lesson, on the workshop page: <b>4A</b> short answers, <b>4B–4D</b> words from our lesson (deadlines, hire / fire, It doesn’t work for me because…), and <b>4E your call plan</b>. In class: the video call (4F) and the message after the call (5).",
 "ua": {
 "datehuman": "7 грудня 2026", "focus": FOCUS_UA,
 "lead": "Дуже добрий робочий урок. Ти прочитала сторінку компанії й лист Еви англійською, пояснила, хто що робить у команді, і домовилася з клієнткою про дзвінок — ще й з причиною: <i>It doesn’t work for me because I have sprint planning with my team.</i> Головне зараз: маленькі слова — <i>-s</i> після he / she / it, <i>a / an</i> і <i>I’m</i>.",
 "level": {"overall": 1.3, "label": "A1+",
   "skills": [("Читання і розуміння", 2, "A2"), ("Словник", 1.5, "A1+ → A2"), ("Граматика", 1, "A1+"), ("Говоріння (свої думки)", 1, "A1+"), ("Плавність", 0.9, "A1+")],
   "note": "Оцінка ШІ за записом уроку (за дескрипторами CEFR), перевірена вчителькою. Розумієш і читаєш ти вже на рівні A2; говоріння своїми словами наздоганяє. Сірі позначки покажуть наступні уроки — буде видно, як рухається лінія."},
 "speed": {"wpm": 48, "fillers": "—", "fillgoal": 8, "real": 48, "share": 22,
   "note": "Перший вимір, тільки за твоїми власними відповідями (без читання вголос). Читала ти ≈80 слів на хвилину.",
   "tip": "<b>Своїми словами ти поки говориш повільно (менше 60 слів на хвилину) — для початку це нормально.</b> Коли читаєш — швидко. Тож: спершу скажи фразу зі сторінки, потім заміни одне слово: <i>I’m busy then → I’m free then.</i>"},
 "better": [
   "Після однієї підказки перейшла в минулий час: <i>I <b>met</b> my friends and we <b>ate</b> very delicious food.</i>",
   "Сказала довге речення з причиною: <i>It doesn’t work for me <b>because</b> I have sprint planning with my team.</i>",
   "Використала нові фрази в чаті: <i>Sorry, I’m busy then. · How about Thursday? · I’ll send an invite for Google Meet.</i>",
   "Описала команду повними реченнями: <i>He manages the company and talks to new clients. She designs the app screens. He works on the payment system.</i>"],
 "well": [
   "<b>Впевнено читаєш:</b> усю сторінку компанії й лист Еви — майже без зупинок.",
   "<b>Розумієш головне:</b> хто така Ева, що їй потрібно (мобільний застосунок), скільки триває дзвінок (30 хвилин).",
   "<b>Знаєш IT-слова:</b> <i>features</i> = функції, <i>payment platform</i>, <i>sprint planning</i>.",
   "<b>Розповіла про свою справжню роботу:</b> I plan meetings, organize the work in my team, talk to clients, plan the budget."],
 "did": [
   "<b>Small talk:</b> подарунки на Миколая (м’яка іграшка), вихідні з друзями і стейк-бургер.",
   "<b>1A–B BrightCode:</b> сторінка компанії; хто що робить — <i>manages, designs, works on, tests, finds bugs, hires</i> (≠ <i>fires</i>).",
   "<b>2A–B Лист Еви:</b> стартап у Варшаві хоче мобільний застосунок; <i>We want to meet you · We’d love to meet you</i>.",
   "<b>3A Часові пояси:</b> 11:00 у Варшаві = 12:00 у Києві; твій календар; коли ти вільна.",
   "<b>3B Чат у LinkedIn:</b> <i>Are you free on…? How about…? Does it work for you? It works / doesn’t work for me.</i>",
   "<b>4A Твоя робота:</b> <i>I work in the IT department. I plan meetings, organize the work, set deadlines.</i>"],
 "errors": [
   ("1. he / she / it + -s <br>" + U("найважливіше"), "She test new features. · That work for me.", "She <b>tests</b> new features. · That <b>works</b> for me."),
   ("2. a / an", "She is market manager. · We are small startup. · I have daily call.", "She is <b>a marketing</b> manager. · We are <b>a</b> small start-up. · I have <b>a</b> daily call."),
   ("3. am / is / are", "Yes, I free on Thursday.", "Yes, <b>I’m free</b> on Thursday."),
   ("4. her / their (про Еву)", "Our company needs a mobile app for our clients.", "<b>Her</b> company needs a mobile app for <b>their</b> clients."),
   ("5. Минулий час про вихідні", "On Saturday I meet with my friends.", "On Saturday I <b>met</b> my friends."),
   ("6. Порядок слів і форма", "We want you to meet you too. · I plan meets.", "We want to meet you, <b>too</b>. · I plan <b>meetings</b>."),
   ("7. Вимова", "fry · plane · spring planning", "<b>free</b> /friː/ · <b>plan</b> /plæn/ · <b>sprint</b> planning")],
 "checktip": "Говориш про іншу людину (Ева, Софія, Олег)? Перевір дієслово: <i>she test<b>s</b>, he work<b>s</b>, it work<b>s</b></i>.",
 "rules": [
   ("1. Домовляємося про дзвінок", "<ul><li><b>Are you free on</b> Tuesday at 11? / <b>Are you available</b> on Thursday? — <i>ти вільна…?</i></li><li><b>How about</b> Thursday at 10? — <i>як щодо…?</i></li><li><b>Does</b> Thursday <b>work for you</b>? — <i>тобі підходить?</i></li><li>Так: <b>That works for me.</b> / <b>Perfect!</b></li><li>Ні: <b>Sorry, I’m busy then.</b> / <b>It doesn’t work for me because</b> I have sprint planning.</li><li><b>I’ll send an invite</b> for Google Meet. — <i>надішлю запрошення</i></li></ul>"),
   ("2. Часові пояси", "<ul><li>Київ = Варшава <b>+ 1 година</b>: 11:00 Warsaw time = 12:00 Kyiv time.</li><li>Завжди називай місто: <i>at 10 <b>Warsaw time</b> (11 <b>Kyiv time</b>)</i>.</li></ul>"),
   ("3. Хто що робить", "<ul><li>He <b>manages</b> the company. · She <b>designs</b> the app screens. · He <b>works on</b> the payment system. · She <b>tests</b> new features and <b>finds bugs</b>.</li><li><b>hire</b> — <i>взяти на роботу</i> · <b>fire</b> — <i>звільнити</i>.</li><li><b>a feature</b> — <i>функція застосунку</i>.</li></ul>"),
   ("4. Дедлайни", "<ul><li><b>set</b> a deadline — <i>поставити</i> · <b>meet</b> a deadline — <i>вкластися</i> · <b>miss</b> a deadline — <i>зірвати</i> · <b>agree on</b> a deadline — <i>домовитися про</i></li><li><b>set goals</b> — <i>ставити цілі</i> · <b>track</b> tasks — <i>відстежувати задачі</i></li></ul>"),
   ("5. Корисні фрази", "<ul><li><b>work in teams</b> / <b>I’m a team player</b> — <i>працюю в команді</i></li><li><b>I work in the IT department.</b> — <i>я працюю в ІТ-відділі</i></li><li><b>We’d love to meet you.</b> — <i>м’якше, ніж We want to</i></li><li><b>a soft toy</b> — <i>м’яка іграшка</i></li></ul>")],
 "extra": [
   ("Матеріали", "<ul><li>🧩 <a href='../lessons/1-5/all/lesson.html'>Воркшоп 1.5: We want to meet you</a> — 4A–4E: слова з уроку + твій план дзвінка</li><li>📚 <a href='../vocab.html'>Мої слова</a> — потренуй фрази з 1.5</li></ul>")],
 "next": "<b>Четвер, 10 грудня — ти ведеш дзвінок з Евою!</b> До уроку на сторінці воркшопу: <b>4A</b> короткі відповіді, <b>4B–4D</b> слова з нашого уроку (дедлайни, hire / fire, It doesn’t work for me because…) і <b>4E твій план дзвінка</b>. На уроці — відеодзвінок (4F) і повідомлення після дзвінка (5)."
 }
}]
