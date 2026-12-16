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

FOCUS14 = [
 ("1. busy → the busiest", "<i>December is <b>the busiest</b> month.</i> (busy → busier → the busiest)"),
 ("2. the internet · on the website", "<i>I order things <b>from the internet</b> / <b>on websites</b> / <b>on Telegram</b>.</i>"),
 ("3. Do you…? → Yes, I do.", "<i>Do you use any apps? — Yes, I <b>do</b>.</i> Not <i>Yes, I have.</i>")]
FOCUS14_UA = [
 ("1. busy → the busiest", "<i>December is <b>the busiest</b> month.</i> (busy → busier → the busiest — найзавантаженіший)"),
 ("2. the internet · on the website", "<i>I order things <b>from the internet</b> / <b>on websites</b> / <b>on Telegram</b>.</i>"),
 ("3. Do you…? → Yes, I do.", "<i>Do you use any apps? — Yes, I <b>do</b>.</i> Не <i>Yes, I have.</i>")]

LESSONS.append({
 "date": "2026-12-14", "datehuman": "14 December 2026", "focus": FOCUS14,
 "title": "2.1 Orders and deliveries",
 "points": ["Do you order things online?", "DHL, Amazon, Hermes, Deutsche Post", "Nova Poshta text: verb or noun", "place an order · supplier · checkout", "busy → the busiest"],
 "lead": "A good start to Unit 2. You told me how you shop online in full sentences — <i>I order clothing, shoes, cosmetics, things for home</i> — and you read the whole Nova Poshta text aloud with the new words: <i>place your order, supplier, courier, parcel locker</i>. Your focus now: <i>the busiest</i>, <i>the internet</i>, and short answers <i>Yes, I do</i>.",
 "level": {"overall": 1.3, "label": "A1+",
   "skills": [("Reading & understanding", 2, "A2"), ("Vocabulary", 1.6, "A1+ → A2"), ("Grammar accuracy", 1, "A1+"), ("Speaking (own ideas)", 1, "A1+"), ("Fluency", 0.9, "A1+")],
   "note": "AI estimate from the first part of the lesson (the rest was on Zoom), checked by your teacher. The level stays where it was on 7 December — a short part of a lesson is not enough to move it. New words are growing: delivery vocabulary is already yours."},
 "speed": {"wpm": 40, "fillers": "—", "fillgoal": 8, "real": 40, "share": 20,
   "note": "A rough number: today you gave only a few short answers of your own. Reading aloud was ≈100 words a minute — faster than on 7 December.",
   "tip": "<b>You read fast and clearly — use that.</b> Read one sentence from the text, then say it about yourself: <i>Nova Poshta delivers parcels to your door → I order things online, and DHL delivers them to my door.</i>"},
 "better": [
   "You answered in full sentences, not single words: <i>I order things online. I order clothing, shoes, cosmetics.</i>",
   "You asked for the word you needed: <i>Things for home — чи як правильно сказати?</i> That is exactly how to grow your English.",
   "After the teacher’s hint you read the collocations correctly: <i>Choose your gifts and <b>place your order</b>.</i>",
   "You found the right form after <i>the</i>: <i>December is <b>the busiest</b> month.</i>"],
 "well": [
   "<b>You read the whole text with confidence:</b> <i>It delivers parcels from online shops to you, to your door, to a branch or to a parcel locker.</i>",
   "<b>You understand the new words:</b> <i>supplier</i> = постачальник, <i>courier</i>, <i>branch</i>, <i>at checkout</i>.",
   "<b>You talk from real life:</b> you use DHL, Amazon, Hermes and Deutsche Post — great material for this unit.",
   "<b>You read longer sentences without stopping:</b> <i>The supplier packs your parcel and a courier delivers it.</i>"],
 "did": [
   "<b>Small talk:</b> Mondays and a perfect week — <i>4 days to work and 3 days to rest</i>.",
   "<b>1 Lead-in:</b> Do you order things online? What do you order? What apps do you use?",
   "<b>2A Nova Poshta text:</b> one word — two jobs: <i>order</i> (verb) / <i>an order</i> (noun), <i>deliver / a delivery</i>, <i>last</i>.",
   "<b>2B Words:</b> <i>place an order</i> (not <i>make an order</i>), <i>supplier</i>, <i>courier</i>, <i>branch</i>, <i>parcel locker</i>, <i>at checkout</i>, <i>the busiest</i>."],
 "errors": [
   ("1. busy → the busiest <br>" + U("найважливіше"), "December is the busy month.", "December is <b>the busiest</b> month."),
   ("2. the internet / on websites", "Things for home. From internet sites.", "Things for home <b>from the internet</b> / <b>from websites</b>."),
   ("3. Short answers", "Do you use any apps? — Yes, I have.", "Do you use any apps? — Yes, I <b>do</b>."),
   ("4. Pronunciation", "supplier (hard to say)", "<b>supplier</b> /səˈplaɪə/ — stress on <b>-pli-</b>")],
 "checktip": "Question with <i>Do you…?</i> Answer with <i>do</i>: <i>Yes, I <b>do</b>. / No, I <b>don’t</b>.</i>",
 "rules": [
   ("1. Ordering online", "<ul><li><b>order</b> things online · <b>place an order</b> (better than <i>make an order</i>)</li><li>choose Nova Poshta <b>at checkout</b></li><li>a <b>supplier</b> packs the parcel · a <b>courier</b> delivers it</li><li>to your door · to a <b>branch</b> · to a <b>parcel locker</b></li></ul>"),
   ("2. One word — two jobs", "<ul><li>I <b>order</b> gifts (verb) · I place <b>an order</b> (noun)</li><li>They <b>deliver</b> parcels (verb) · <b>a delivery</b> / <b>deliveries</b> (noun)</li><li><b>last</b> Saturday (= минулої) · The lesson <b>lasts</b> 55 minutes (= триває)</li><li>Tip: after <b>a / an / the</b> — usually a noun.</li></ul>"),
   ("3. busy → busier → the busiest", "<ul><li>busy → bus<b>ier</b> → the bus<b>iest</b> (y → i)</li><li><i>December is <b>the busiest</b> month for couriers.</i></li></ul>"),
   ("4. Small words", "<ul><li><b>the</b> internet — always with <i>the</i>: <i>from the internet</i></li><li><b>on</b> Telegram · <b>on</b> the website · <b>at</b> checkout</li></ul>")],
 "extra": [
   ("Materials", "<ul><li>📦 <a href='../lessons/2-1/all/lesson.html'>2.1 Orders and deliveries</a> — the lesson</li><li>🎧 <a href='../lessons/2-1/all/hw.html'>2.1 Homework</a> — two audios, Slack and a voice message</li><li>📚 <a href='../vocab.html'>My vocabulary</a></li></ul>")],
 "next": "<b>Next lesson: we continue 2.1</b> — <i>How many…? How much…? a lot of, some, any</i>. Before it, do the <b>2.1 homework</b> and send me your <b>voice message</b> in Telegram.",
 "ua": {
 "datehuman": "14 грудня 2026", "focus": FOCUS14_UA,
 "lead": "Добрий старт Unit 2. Ти розповіла, як купуєш онлайн, повними реченнями — <i>I order clothing, shoes, cosmetics, things for home</i> — і прочитала вголос увесь текст про Нову пошту з новими словами: <i>place your order, supplier, courier, parcel locker</i>. Головне зараз: <i>the busiest</i>, <i>the internet</i> і короткі відповіді <i>Yes, I do</i>.",
 "level": {"overall": 1.3, "label": "A1+",
   "skills": [("Читання і розуміння", 2, "A2"), ("Словник", 1.6, "A1+ → A2"), ("Граматика", 1, "A1+"), ("Говоріння (свої думки)", 1, "A1+"), ("Плавність", 0.9, "A1+")],
   "note": "Оцінка ШІ за першою частиною уроку (далі ми були в Zoom), перевірена вчителькою. Рівень лишається таким, як 7 грудня — короткої частини уроку замало, щоб його зрушити. Словник росте: слова про доставку вже твої."},
 "speed": {"wpm": 40, "fillers": "—", "fillgoal": 8, "real": 40, "share": 20,
   "note": "Число приблизне: сьогодні твоїх власних відповідей було небагато і вони короткі. Читала ти ≈100 слів на хвилину — швидше, ніж 7 грудня.",
   "tip": "<b>Ти швидко і чітко читаєш — використовуй це.</b> Прочитай речення з тексту, а потім скажи його про себе: <i>Nova Poshta delivers parcels to your door → I order things online, and DHL delivers them to my door.</i>"},
 "better": [
   "Відповідала повними реченнями, а не окремими словами: <i>I order things online. I order clothing, shoes, cosmetics.</i>",
   "Спитала потрібне слово: <i>Things for home — чи як правильно сказати?</i> Саме так і росте англійська.",
   "Після підказки правильно прочитала словосполучення: <i>Choose your gifts and <b>place your order</b>.</i>",
   "Знайшла правильну форму після <i>the</i>: <i>December is <b>the busiest</b> month.</i>"],
 "well": [
   "<b>Впевнено прочитала весь текст:</b> <i>It delivers parcels from online shops to you, to your door, to a branch or to a parcel locker.</i>",
   "<b>Розумієш нові слова:</b> <i>supplier</i> = постачальник, <i>courier</i>, <i>branch</i>, <i>at checkout</i>.",
   "<b>Говориш зі свого життя:</b> DHL, Amazon, Hermes, Deutsche Post — чудовий матеріал для цього юніту.",
   "<b>Читаєш довгі речення без зупинок:</b> <i>The supplier packs your parcel and a courier delivers it.</i>"],
 "did": [
   "<b>Small talk:</b> понеділки і ідеальний тиждень — <i>4 days to work and 3 days to rest</i>.",
   "<b>1 Вступ:</b> Чи замовляєш ти онлайн? Що саме? Якими застосунками користуєшся?",
   "<b>2A Текст про Нову пошту:</b> одне слово — дві ролі: <i>order</i> (дієслово) / <i>an order</i> (іменник), <i>deliver / a delivery</i>, <i>last</i>.",
   "<b>2B Слова:</b> <i>place an order</i> (а не <i>make an order</i>), <i>supplier</i>, <i>courier</i>, <i>branch</i>, <i>parcel locker</i>, <i>at checkout</i>, <i>the busiest</i>."],
 "errors": [
   ("1. busy → the busiest <br>" + U("найважливіше"), "December is the busy month.", "December is <b>the busiest</b> month."),
   ("2. the internet / on websites", "Things for home. From internet sites.", "Things for home <b>from the internet</b> / <b>from websites</b>."),
   ("3. Короткі відповіді", "Do you use any apps? — Yes, I have.", "Do you use any apps? — Yes, I <b>do</b>."),
   ("4. Вимова", "supplier (важко вимовити)", "<b>supplier</b> /səˈplaɪə/ — наголос на <b>-pli-</b>")],
 "checktip": "Питання з <i>Do you…?</i> Відповідай з <i>do</i>: <i>Yes, I <b>do</b>. / No, I <b>don’t</b>.</i>",
 "rules": [
   ("1. Замовляємо онлайн", "<ul><li><b>order</b> things online — <i>замовляти</i> · <b>place an order</b> — <i>оформити замовлення</i> (краще, ніж <i>make an order</i>)</li><li>choose Nova Poshta <b>at checkout</b> — <i>під час оформлення</i></li><li>a <b>supplier</b> — <i>постачальник</i> пакує посилку · a <b>courier</b> — <i>кур’єр</i> доставляє</li><li>to your door · to a <b>branch</b> — <i>відділення</i> · to a <b>parcel locker</b> — <i>поштомат</i></li></ul>"),
   ("2. Одне слово — дві ролі", "<ul><li>I <b>order</b> gifts (дієслово) · I place <b>an order</b> (іменник)</li><li>They <b>deliver</b> parcels (дієслово) · <b>a delivery</b> / <b>deliveries</b> (іменник)</li><li><b>last</b> Saturday — <i>минулої суботи</i> · The lesson <b>lasts</b> 55 minutes — <i>триває</i></li><li>Підказка: після <b>a / an / the</b> — зазвичай іменник.</li></ul>"),
   ("3. busy → busier → the busiest", "<ul><li>busy → bus<b>ier</b> → the bus<b>iest</b> (y → i)</li><li><i>December is <b>the busiest</b> month for couriers.</i> — <i>найзавантаженіший місяць</i></li></ul>"),
   ("4. Маленькі слова", "<ul><li><b>the</b> internet — завжди з <i>the</i>: <i>from the internet</i></li><li><b>on</b> Telegram · <b>on</b> the website · <b>at</b> checkout</li></ul>")],
 "extra": [
   ("Матеріали", "<ul><li>📦 <a href='../lessons/2-1/all/lesson.html'>2.1 Orders and deliveries</a> — урок</li><li>🎧 <a href='../lessons/2-1/all/hw.html'>Домашка 2.1</a> — два аудіо, Slack і голосове</li><li>📚 <a href='../vocab.html'>Мої слова</a></li></ul>")],
 "next": "<b>Наступний урок: продовжуємо 2.1</b> — <i>How many…? How much…? a lot of, some, any</i>. До нього зроби <b>домашку 2.1</b> і надішли мені <b>голосове</b> в Telegram."
 }
})
