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

# 17.12 — its page was built in another session (feedback/2026-12-17.html, kept as is). Entry here for the calendar, the level marks and the speed history only.
FOCUS17 = [
 ("1. How many…? / How much…?", "<i>How <b>many</b> apples? (you can count) · How <b>much</b> milk / bread / time? (you can’t count)</i>"),
 ("2. a few / a little = some, enough", "<i><b>a few</b> minutes · <b>a little</b> sugar.</i> Without <i>a</i> = not enough: <i>little time, few people</i>."),
 ("3. there is + milk / cheese / fish", "<i>There <b>is</b> milk. There <b>is</b> a lot of cheese. · There <b>are</b> six eggs.</i>")]
_L17 = dict(LESSONS[1]); _L17.update({"date": "2026-12-17", "datehuman": "17 December 2026", "focus": FOCUS17, "title": "How many? How much? Food, fridges and little words on / off",
 "points": ["How many…? / How much…?", "a few / a little vs few / little", "there is milk · there are eggs", "rest · a day off · on / off"],
 "level": {"overall": 1.5, "label": "A1+ → A2", "skills": [("Understanding (listening, reading)", 2, "A2"), ("Vocabulary", 1.5, "A1+ → A2"), ("Grammar: many / much / a few / a little", 2, "A2"), ("Speaking (own ideas)", 1, "A1+"), ("Fluency", 1, "A1+")], "note": ""},
 "speed": {"wpm": 45, "fillers": "6", "fillgoal": 8, "real": 42, "share": 39, "note": "", "tip": ""}})
_L17["ua"] = dict(LESSONS[1]["ua"]); _L17["ua"].update({"datehuman": "17 грудня 2026", "focus": FOCUS17, "level": _L17["level"], "speed": _L17["speed"]})
LESSONS.append(_L17)

FOCUS21 = [
 ("1. the + one thing we know", "<i><b>The</b> order number is S342091BE. · I need <b>the</b> product code number. · I drove my son to <b>the</b> swimming pool.</i>"),
 ("2. A polite “no” on the phone", "<i>I’m very <b>sorry</b>, we <b>can’t</b>. We don’t have any in stock. We <b>can</b> deliver on Thursday.</i>"),
 ("3. Dates and letters on the phone", "<i>Monday <b>the twenty-sixth</b> · H-<b>I</b>-G-H · G /dʒiː/ · E /iː/ · I /aɪ/</i>")]
FOCUS21_UA = [
 ("1. the + конкретна річ", "<i><b>The</b> order number is S342091BE. · I need <b>the</b> product code number. · I drove my son to <b>the</b> swimming pool.</i>"),
 ("2. Ввічливе «ні» по телефону", "<i>I’m very <b>sorry</b>, we <b>can’t</b>. We don’t have any in stock. We <b>can</b> deliver on Thursday.</i>"),
 ("3. Дати й літери по телефону", "<i>Monday <b>the twenty-sixth</b> · H-<b>I</b>-G-H · G /dʒiː/ · E /iː/ · I /aɪ/</i>")]
DR = "<li>🎯 <a href='../lessons/2-2/all/drill.html'>Drill: your mistakes from 21.12</a> — the / a, past simple, a polite “no”, dates and letters (10 min)</li>"
LESSONS.append({
 "date": "2026-12-21", "datehuman": "21 December 2026", "focus": FOCUS21,
 "title": "2.2 Placing orders on the phone",
 "points": ["Order form: ask and spell", "Eco Boxes call (2.01): prices, colours, total", "Phrases for an order (2.02)", "in stock · out of stock · back in stock", "can / can’t · Could you…?"],
 "lead": "A strong phone lesson. You asked for the missing information yourself — <i>What’s the order number? What’s the company address? Can you spell that, please?</i> — and gave it back in full sentences: <i>The order number is S342091BE.</i> In the listening you heard all the numbers easily — prices, quantities and the total, £115. That was hard for you before.",
 "level": {"overall": 1.6, "label": "A1+ → A2",
   "skills": [("Understanding (listening, reading)", 2.2, "A2"), ("Vocabulary", 1.7, "A1+ → A2"), ("Grammar accuracy", 1.3, "A1+"), ("Speaking (own ideas)", 1.2, "A1+"), ("Fluency", 1.2, "A1+")],
   "note": "AI estimate from the lesson recording (CEFR descriptors), checked by your teacher. Listening is up: numbers and details on the phone are now A2. Grammar accuracy moves slowly — the small words (the, a) are the next step."},
 "speed": {"wpm": 65, "fillers": "4", "fillgoal": 8, "real": 62, "share": 29,
   "note": "A rough number: only your longer own sentences (the weekend story), not reading or spelling. Short answers on the phone were quick and clear. You spoke about 29% of the lesson — today I explained more (new phrases and can / could).",
   "tip": "<b>Your own sentences are faster now.</b> Next step: the full phone answer in one go, without a stop in the middle — <i>I’m very sorry, we can’t. We don’t have any in stock.</i> Say it three times before our next lesson."},
 "better": [
   "You corrected yourself in the past tense: <i>I dried… I <b>drove</b> with my son to the swimming pool.</i>",
   "Listening for numbers: you found the prices, the quantities and the total (£115) without help.",
   "You asked for help in English on the phone: <i>Can you repeat, please? · Can you spell that, please?</i>",
   "Our 17.12 focus in use: <i>There are three types. · How many boxes do you need? · How much is it in total?</i>"],
 "well": [
   "<b>Correct and natural:</b> <i>Yesterday we relaxed and we went for a walk.</i>",
   "<b>You led the form exercise:</b> <i>What’s the order number? What’s the company address? And what’s the product code number?</i>",
   "<b>Full answers:</b> <i>The order number is S342091BE.</i> — exactly how we answer on the phone.",
   "<b>You understood the call:</b> <i>The man needs takeaway boxes.</i> — Igor from Polka Café, natural boxes, free delivery."],
 "did": [
   "<b>Small talk:</b> your Sunday — relax, go for a walk <i>on foot</i>, a bike, the swimming pool with your son.",
   "<b>1 Lead-in:</b> an order form — ask, spell and check: S342091BE · 187 High Street, Burham · GB100463Y.",
   "<b>2A–B Listening 2.01:</b> Igor Mazur orders takeaway boxes from Eco Boxes — prices, colours, quantity, delivery, total.",
   "<b>3–4 Phrases 2.02:</b> customer or salesperson; <i>in stock · out of stock · back in stock</i>; <i>Can you…? / Could you deliver…?</i>"],
 "errors": [
   ("1. the <br>" + U("найважливіше"), "Company address is 187 High Street. · Code is GB100463Y. · I need product code number. · to swimming pool", "<b>The</b> company address is 187 High Street. · <b>The</b> product code is GB100463Y. · I need <b>the</b> product code number. · to <b>the</b> swimming pool"),
   ("2. A polite “no”", "I’m very, uh, we don’t have any in stock.", "I’m very <b>sorry</b>, we <b>can’t</b>. We don’t have any in stock."),
   ("3. Dates", "delivery by Monday 26", "delivery by Monday <b>the twenty-sixth</b>"),
   ("4. Letters on the phone", "H-G-H · 99191B?", "<b>H-I-G-H</b> · <b>S-3-4-2-0-9-1-B-E</b> (G /dʒiː/ · I /aɪ/ · E /iː/)"),
   ("5. Words", "I want to sleep yet. · a basin · I’d like someone to take away.", "I <b>still</b> want to sleep. · <b>a swimming pool</b> · I’d like to order some <b>takeaway boxes</b>."),
   ("6. Pronunciation", "on food · Echo boxes", "on <b>foot</b> /fʊt/ · <b>Eco</b> /ˈiːkəʊ/ boxes")],
 "checktip": "Answering a question about a number, an address or a code? Start with <b>The</b>: <i>The order number is… · The address is…</i>",
 "rules": [
   ("1. An order by phone", "<ul><li><b>Eco Boxes. Laura speaking.</b> How can I help you?</li><li><b>I’d like to order</b> some takeaway boxes.</li><li><b>How much</b> are the boxes? · <b>How many</b> boxes do you need? · <b>How much</b> does delivery cost?</li><li><b>Can you deliver by</b> Monday the twenty-sixth?</li><li><b>Certainly, I’ll put your order on the system.</b> · <b>How much is that in total?</b></li></ul>"),
   ("2. in stock", "<ul><li><b>in stock</b> — the supplier has it · <b>out of stock</b> — they don’t have it now · <b>back in stock</b> — they have it again</li><li><i>We don’t have any white boxes in stock.</i></li></ul>"),
   ("3. can / can’t · could", "<ul><li>We <b>can</b> deliver on Monday. · They <b>can’t</b> deliver today. · <b>Can</b> you…? — Yes, we <b>can</b>. / Sorry, we <b>can’t</b>.</li><li><b>Could</b> you deliver by Monday? — more polite.</li><li>can + verb: <i>she can deliver</i> (not <s>cans</s>, not <s>can to</s>)</li></ul>"),
   ("4. On the phone", "<ul><li><b>Can you spell that, please?</b> · <b>Can you repeat that, please?</b></li><li>Dates: <i>Monday <b>the</b> twenty-<b>sixth</b></i> · <i>the 21<b>st</b>, 22<b>nd</b>, 23<b>rd</b>, 24<b>th</b></i></li><li>Hard letters: <b>G</b> /dʒiː/ · <b>J</b> /dʒeɪ/ · <b>E</b> /iː/ · <b>I</b> /aɪ/ · <b>H</b> /eɪtʃ/</li></ul>")],
 "extra": [
   ("Materials", "<ul>" + DR + "<li>📞 <a href='../lessons/2-2/all/lesson.html'>2.2 Placing orders on the phone</a> — the lesson (Roleplays 1 and 2 are for Thursday)</li><li>🏠 <a href='../lessons/2-2/all/hw.html'>2.2 Homework</a> — phrases, the call, can / can’t, Slack and a voice message</li><li>📚 <a href='../vocab.html'>My vocabulary</a></li></ul>")],
 "next": "<b>Thursday — we finish 2.2:</b> Roleplay 1 (you order boxes for the BrightCode party) and Roleplay 2 (you work for Eco Boxes). Before it: the <b>drill</b> (10 min) and the <b>2.2 homework</b>, and send me your <b>voice message</b> in Telegram.",
 "ua": {
 "datehuman": "21 грудня 2026", "focus": FOCUS21_UA,
 "lead": "Сильний «телефонний» урок. Ти сама питала відсутню інформацію — <i>What’s the order number? What’s the company address? Can you spell that, please?</i> — і відповідала повними реченнями: <i>The order number is S342091BE.</i> В аудіюванні ти легко почула всі числа — ціни, кількість і суму £115. Раніше це було складно.",
 "level": {"overall": 1.6, "label": "A1+ → A2",
   "skills": [("Розуміння (аудіювання, читання)", 2.2, "A2"), ("Словник", 1.7, "A1+ → A2"), ("Граматика", 1.3, "A1+"), ("Говоріння (свої думки)", 1.2, "A1+"), ("Плавність", 1.2, "A1+")],
   "note": "Оцінка ШІ за записом уроку (за дескрипторами CEFR), перевірена вчителькою. Аудіювання виросло: числа й деталі по телефону — вже A2. Граматика рухається повільніше — наступний крок це маленькі слова (the, a)."},
 "speed": {"wpm": 65, "fillers": "4", "fillgoal": 8, "real": 62, "share": 29,
   "note": "Число приблизне: тільки твої довші власні речення (розповідь про неділю), без читання і спелінгу. Короткі відповіді по телефону — швидкі й чіткі. Ти говорила близько 29% уроку — сьогодні я більше пояснювала (нові фрази і can / could).",
   "tip": "<b>Свої речення ти вже кажеш швидше.</b> Наступний крок — повна відповідь по телефону за один раз, без зупинки посередині: <i>I’m very sorry, we can’t. We don’t have any in stock.</i> Скажи її тричі до наступного уроку."},
 "better": [
   "Сама виправила себе в минулому часі: <i>I dried… I <b>drove</b> with my son to the swimming pool.</i>",
   "Аудіювання чисел: знайшла ціни, кількість і суму (£115) без допомоги.",
   "Просила допомоги англійською по телефону: <i>Can you repeat, please? · Can you spell that, please?</i>",
   "Наш фокус 17.12 у дії: <i>There are three types. · How many boxes do you need? · How much is it in total?</i>"],
 "well": [
   "<b>Правильно і природно:</b> <i>Yesterday we relaxed and we went for a walk.</i>",
   "<b>Ти вела вправу з бланком:</b> <i>What’s the order number? What’s the company address? And what’s the product code number?</i>",
   "<b>Повні відповіді:</b> <i>The order number is S342091BE.</i> — саме так відповідають по телефону.",
   "<b>Зрозуміла дзвінок:</b> <i>The man needs takeaway boxes.</i> — Ігор з Polka Café, натуральні коробки, безкоштовна доставка."],
 "did": [
   "<b>Small talk:</b> твоя неділя — relax, go for a walk <i>on foot</i>, велосипед, басейн із сином.",
   "<b>1 Вступ:</b> бланк замовлення — питаємо, диктуємо по літерах і перевіряємо: S342091BE · 187 High Street, Burham · GB100463Y.",
   "<b>2A–B Аудіо 2.01:</b> Igor Mazur замовляє коробки в Eco Boxes — ціни, кольори, кількість, доставка, сума.",
   "<b>3–4 Фрази 2.02:</b> клієнт чи продавець; <i>in stock · out of stock · back in stock</i>; <i>Can you…? / Could you deliver…?</i>"],
 "errors": [
   ("1. the <br>" + U("найважливіше"), "Company address is 187 High Street. · Code is GB100463Y. · I need product code number. · to swimming pool", "<b>The</b> company address is 187 High Street. · <b>The</b> product code is GB100463Y. · I need <b>the</b> product code number. · to <b>the</b> swimming pool"),
   ("2. Ввічливе «ні»", "I’m very, uh, we don’t have any in stock.", "I’m very <b>sorry</b>, we <b>can’t</b>. We don’t have any in stock."),
   ("3. Дати", "delivery by Monday 26", "delivery by Monday <b>the twenty-sixth</b>"),
   ("4. Літери по телефону", "H-G-H · 99191B?", "<b>H-I-G-H</b> · <b>S-3-4-2-0-9-1-B-E</b> (G /dʒiː/ · I /aɪ/ · E /iː/)"),
   ("5. Слова", "I want to sleep yet. · a basin · I’d like someone to take away.", "I <b>still</b> want to sleep. · <b>a swimming pool</b> · I’d like to order some <b>takeaway boxes</b>."),
   ("6. Вимова", "on food · Echo boxes", "on <b>foot</b> /fʊt/ (пішки) · <b>Eco</b> /ˈiːkəʊ/ boxes")],
 "checktip": "Відповідаєш про номер, адресу чи код? Починай з <b>The</b>: <i>The order number is… · The address is…</i>",
 "rules": [
   ("1. Замовлення по телефону", "<ul><li><b>Eco Boxes. Laura speaking.</b> How can I help you? — <i>так відповідають на дзвінок</i></li><li><b>I’d like to order</b> … — <i>я хотіла б замовити</i></li><li><b>How much</b> are the boxes? · <b>How many</b> boxes do you need? · <b>How much</b> does delivery cost?</li><li><b>Can you deliver by</b> Monday the twenty-sixth?</li><li><b>Certainly, I’ll put your order on the system.</b> — <i>внесу замовлення в систему</i> · <b>How much is that in total?</b> — <i>скільки разом?</i></li></ul>"),
   ("2. in stock", "<ul><li><b>in stock</b> — <i>є в наявності</i> · <b>out of stock</b> — <i>немає зараз</i> · <b>back in stock</b> — <i>знову в наявності</i></li><li><i>We don’t have any white boxes in stock.</i></li></ul>"),
   ("3. can / can’t · could", "<ul><li>We <b>can</b> deliver on Monday. · They <b>can’t</b> deliver today. · <b>Can</b> you…? — Yes, we <b>can</b>. / Sorry, we <b>can’t</b>.</li><li><b>Could</b> you deliver by Monday? — <i>ввічливіше</i></li><li>can + дієслово: <i>she can deliver</i> (не <s>cans</s>, не <s>can to</s>)</li></ul>"),
   ("4. По телефону", "<ul><li><b>Can you spell that, please?</b> — <i>продиктуйте по літерах</i> · <b>Can you repeat that, please?</b></li><li>Дати: <i>Monday <b>the</b> twenty-<b>sixth</b></i> · <i>the 21<b>st</b>, 22<b>nd</b>, 23<b>rd</b>, 24<b>th</b></i></li><li>Складні літери: <b>G</b> /dʒiː/ · <b>J</b> /dʒeɪ/ · <b>E</b> /iː/ · <b>I</b> /aɪ/ · <b>H</b> /eɪtʃ/</li></ul>")],
 "extra": [
   ("Матеріали", "<ul><li>🎯 <a href='../lessons/2-2/all/drill.html'>Дріл: твої помилки з 21.12</a> — the / a, минулий час, ввічливе «ні», дати й літери (10 хв)</li><li>📞 <a href='../lessons/2-2/all/lesson.html'>2.2 Placing orders on the phone</a> — урок (рольові ігри 1 і 2 — у четвер)</li><li>🏠 <a href='../lessons/2-2/all/hw.html'>Домашка 2.2</a> — фрази, дзвінок, can / can’t, Slack і голосове</li><li>📚 <a href='../vocab.html'>Мої слова</a></li></ul>")],
 "next": "<b>Четвер — завершуємо 2.2:</b> рольова гра 1 (ти замовляєш коробки для вечірки BrightCode) і рольова гра 2 (ти працюєш в Eco Boxes). До уроку: <b>дріл</b> (10 хв) і <b>домашка 2.2</b>, і надішли мені <b>голосове</b> в Telegram."
 }
})

# 24.12 — Christmas speaking lesson (advent calendar of fun activities), unprepared speaking. Built from Fireflies 01MAKMN16QF6VDDVH1RCH3VM04.
FOCUS24 = [
 ("1. Word order: who → action → the rest", "<i><b>They played</b> together.</i> Not <i>They together played</i>."),
 ("2. Now or always?", "Picture, now → <i>The kid <b>is drinking</b>. People <b>are going</b> on foot.</i> · Tradition, always → <i>We <b>eat</b> kutya. We <b>cook</b> twelve dishes.</i>"),
 ("3. a / some", "<i>It’s <b>a</b> Christmas tree decoration. · <b>some</b> milk · <b>a</b> surprise</i>")]
FOCUS24_UA = [
 ("1. Порядок слів: хто → що робить → решта", "<i><b>They played</b> together.</i> Не <i>They together played</i>."),
 ("2. Зараз чи завжди?", "Картинка, зараз → <i>The kid <b>is drinking</b>. People <b>are going</b> on foot.</i> · Традиція, завжди → <i>We <b>eat</b> kutya. We <b>cook</b> twelve dishes.</i>"),
 ("3. a / some", "<i>It’s <b>a</b> Christmas tree decoration. · <b>some</b> milk · <b>a</b> surprise</i>")]
HW24 = "<li>🎄 <a href='../lessons/2-2/all/hw-24.html'>Homework after 24.12 · Christmas</a> — your ABC game, cooking words, silent letters, word order, -ing, a listening, your mistakes, Slack and a voice message</li>"
HW24_UA = "<li>🎄 <a href='../lessons/2-2/all/hw-24.html'>Домашка після 24.12 · Різдво</a> — твоя гра ABC, слова про готування, німі літери, порядок слів, -ing, аудіювання, твої помилки, Slack і голосове</li>"
HW28 = "<li>📞 <a href='../lessons/2-2/all/prep-28.html'>Homework: Unit 2 review + get ready for 28.12</a> — Unit 2 words, in stock / out of stock, How many / How much, you as Eco Boxes on the phone, prices and totals, Slack</li>"
HW28_UA = "<li>📞 <a href='../lessons/2-2/all/prep-28.html'>Домашка: повторення Unit 2 + підготовка до 28.12</a> — слова юніту, in stock / out of stock, How many / How much, ти — Eco Boxes на телефоні, ціни і суми, Slack</li>"
RULES24 = [
 ("1. Word order", "<ul><li>English shows meaning by <b>word order</b>: <b>who</b> → <b>action</b> → the rest. <i>They played together. · She was playing almost all the time.</i></li><li>Ukrainian can move words (<i>вони разом грали</i>), English can’t: not <s>They together played</s>.</li></ul>"),
 ("2. bake · roast · grill · fry", "<ul><li><b>bake</b> — bread, cakes, gingerbread in the oven</li><li><b>roast</b> — meat, chicken, vegetables in a hot oven: <i>roast beef</i></li><li><b>grill</b> — on a grill, over fire: <i>grilled meat, shashlik, steak</i></li><li><b>fry</b> — in a pan with oil: <i>fry eggs, fry onions</i></li></ul>"),
 ("3. Silent letters", "<ul><li><b>salmon</b> /ˈsæmən/ · <b>walk</b> · <b>talk</b> · <b>half</b> · <b>calm</b> · <b>would</b> — we don’t say the <b>l</b>.</li><li><b>dough</b> /dəʊ/ — we don’t say the <b>gh</b>.</li></ul>"),
 ("4. for making · good at cooking", "<ul><li>After a preposition (<i>for, at, in, about, of</i>) → verb + <b>-ing</b>: <i>things <b>for making</b> gingerbread · good <b>at cooking</b> · interested <b>in learning</b> · let’s talk <b>about going</b> there · I’m thinking <b>of making</b> gingerbread</i>.</li><li>This rule isn’t logical — just remember it. We’ll come back to it often.</li></ul>"),
 ("5. Guessing: it might be…", "<ul><li><b>It might be</b> a puppy. · <b>I think it is</b> a phone. · <b>I guess it can / could be</b> some food.</li><li>Not sure at all? <b>It can be anything.</b></li></ul>"),
 ("6. Would you rather…? · pros and cons", "<ul><li><b>Would you rather</b> have a snowball fight or go on a winter hike? — <b>I’d rather</b> have a snowball fight.</li><li><b>pros and cons</b> — good and bad sides: <i>It’s fun, but it’s dangerous.</i></li></ul>"),
 ("7. be · get · feel (a topic for later)", "<ul><li><b>I am tired</b> — a state. <b>I got tired</b> — I changed from A to B. <b>I’m getting tired</b> — it’s happening now. <b>I feel tired</b> — my feeling.</li><li>Senses: <i>It <b>sounds</b> great. It <b>tastes</b> sour. The borscht <b>is getting</b> sour.</i></li></ul>")]
RULES24_UA = [
 ("1. Порядок слів", "<ul><li>Англійська — <b>аналітична</b> мова: зв’язки показує <b>порядок слів</b>. Спочатку <b>хто</b>, потім <b>що робить</b>, потім решта: <i>They played together.</i></li><li>Українська — синтетична, слова можна переставляти (<i>вони разом грали, разом вони грали</i>). В англійській ні: не <s>They together played</s>.</li></ul>"),
 ("2. bake · roast · grill · fry", "<ul><li><b>bake</b> — випікати в духовці: хліб, торти, пряники</li><li><b>roast</b> — запікати до рум’яної скоринки: м’ясо, птиця, овочі. <i>roast beef</i> = запечена яловичина</li><li><b>grill</b> — на решітці (grill = решітка), над вогнем: <i>grilled meat</i>, шашлик, стейк</li><li><b>fry</b> — смажити на олії: <i>fry eggs, fry onions</i>, картопля фрі</li></ul>"),
 ("3. Німі літери", "<ul><li><b>salmon</b> /ˈsæmən/ (лосось) · <b>walk</b> · <b>talk</b> · <b>half</b> · <b>calm</b> · <b>would</b> — <b>l</b> не читаємо.</li><li><b>dough</b> /dəʊ/ (тісто) — <b>gh</b> не читаємо.</li></ul>"),
 ("4. for making · good at cooking", "<ul><li>Після прийменника (<i>for, at, in, about, of</i>) дієслово з <b>-ing</b>: <i><b>for making</b> gingerbread</i> — для виготовлення пряників · <i>good <b>at cooking</b></i> · <i>interested <b>in learning</b></i> · <i>talk <b>about going</b></i> · <i>thinking <b>of making</b></i>.</li><li>Це правило нелогічне — його треба просто запам’ятати. Ми будемо до нього повертатися потрошки, а не довбати тижнями.</li></ul>"),
 ("5. Припущення: it might be…", "<ul><li><b>It might be</b> a puppy. — може, там цуценя. · <b>I think it is</b> a phone. — я думаю, це телефон. · <b>I guess it can / could be</b> some food. — мабуть, це їжа.</li><li>Зовсім не знаєш? <b>It can be anything.</b> — це може бути що завгодно.</li></ul>"),
 ("6. Would you rather…? · pros and cons", "<ul><li><b>Would you rather</b>…? — ти б краще…? <b>I’d rather</b> have a snowball fight. — я б краще погралася в сніжки.</li><li><b>pros and cons</b> — плюси і мінуси: <i>It’s fun, but it’s dangerous.</i></li></ul>"),
 ("7. be · get · feel (окрема тема потім)", "<ul><li><b>I am tired</b> — я втомлена (стан). <b>I got tired</b> — я втомилася (перехід з А в Б). <b>I’m getting tired</b> — я починаю втомлюватися. <b>I feel tired</b> — я почуваюся втомленою.</li><li>Відчуття: <i>It <b>sounds</b> great. It <b>tastes</b> sour. The borscht <b>is getting</b> sour</i> — борщ кисне.</li></ul>")]
LESSONS.append({
 "date": "2026-12-24", "datehuman": "24 December 2026", "focus": FOCUS24,
 "title": "Christmas talk: speaking without preparation",
 "points": ["Christmas food: kutya, cabbage pies, salmon", "bake · roast · grill · fry", "Advent calendar: a present, a prediction, five illogical things", "It might be… · I think it is…", "Would you rather…? · pros and cons"],
 "lead": "A Christmas lesson with no preparation — the hardest kind of speaking — and <b>you talked a lot</b>. The whole lesson was speaking: every task was a talk, and you kept going in English. You told me about babysitting your five-year-old niece, your main dish (kutya), cabbage pies and salted salmon. You found the illogical things in the winter picture, guessed what was behind the presents with <i>I think it is…</i>, and chose a snowball fight over a winter hike. That is how it worked: you know more words than you think, and today you pulled them out in a live talk with no notes. When a word was missing, you asked for it and went on with your sentence — this is the big step forward from this lesson.",
 "level": {"overall": 1.6, "label": "A1+ → A2",
   "skills": [("Understanding (listening, reading)", 2.2, "A2"), ("Vocabulary", 1.7, "A1+ → A2"), ("Grammar accuracy", 1.3, "A1+"), ("Speaking (own ideas)", 1.4, "A1+ → A2"), ("Fluency", 1.2, "A1+")],
   "note": "AI estimate from the lesson recording (CEFR descriptors), checked by your teacher. Speaking your own ideas is up: today nothing was prepared, you talked a lot, and you still answered in English sentences."},
 "speed": {"wpm": 50, "fillers": "5", "fillgoal": 8, "real": 47, "share": 24,
   "note": "A rough number: only your own English sentences. Unprepared speaking is slower for everyone — you looked for words, asked <i>як буде…?</i> and then said the sentence in English. You talked a lot today. The recording mixed up our voices (some of your sentences went under my name), so your real speaking time is higher than the number here.",
   "tip": "<b>Next step:</b> when a word is missing, say a simple version and go on — <i>a small pie with cabbage</i> instead of stopping. Then ask for the exact word."},
 "better": [
   "<b>You talked a lot, with no preparation.</b> You asked for the one word you needed, then used it in your own sentence: <i>useful → This present is useful. · I always have potatoes.</i>",
   "Full sentences with no preparation: <i>Yesterday I cooked and cleaned, and I was a babysitter for my five-year-old niece.</i>",
   "You fixed the word order at once: <i>They together played</i> → <i>They played together.</i>",
   "Our 17.12 focus in use: <i>There are different things on the table. · There are two presents.</i>",
   "Present Continuous for pictures, after one hint: <i>The kid is drinking. · He is holding the dough.</i>"],
 "well": [
   "<b>A great natural sentence:</b> <i>Yesterday I cooked and cleaned, and I was a babysitter for my five-year-old niece.</i>",
   "<b>Your reason, in English:</b> <i>I always wanted to travel to the Maldives because there is wonderful weather and warm sea.</i>",
   "<b>-ing after a preposition, right:</b> <i>There are different things on the table for making gingerbread.</i>",
   "<b>A collocation, the full chunk:</b> <i>I would like to have a snowball fight with friends.</i>",
   "<b>A joke in English:</b> <i>It’s funny until you hit the tree</i> — we all laughed, and you told your own story."],
 "did": [
   "<b>Small talk:</b> babysitting your niece, the tablet, your Christmas table — kutya, cabbage pies, salmon.",
   "<b>Food and cooking:</b> <i>bake · roast · grill · fry</i>; silent letters: <i>salmon, walk, half, calm, would, dough</i>.",
   "<b>Advent calendar:</b> react to a present (a sack of potatoes — <i>useful!</i>), a prediction (a trip), three Christmas traditions, five illogical things in a picture.",
   "<b>Guess what’s behind the present:</b> <i>it might be · I think it is · I guess it can be</i>; <i>would you rather</i>; pros and cons of sledding."],
 "errors": [
   ("1. Word order <br>" + U("найважливіше"), "They together played.", "They <b>played together</b>.", "Who → action → the rest.<br>" + U("Хто → що робить → решта; переставляти, як в українській, не можна.")),
   ("2. Past for yesterday", "(yesterday) she is playing almost time", "she <b>was playing almost all the time</b>", "Yesterday = past: was playing. Keep “all the”.<br>" + U("Учора → минулий час. «Майже весь час» = almost all the time.")),
   ("3. Traditions = Present Simple", "We also eating kutya. · We cooked twelve dishes (every year).", "We also <b>eat</b> kutya. · On Christmas Eve we <b>cook</b> twelve dishes.", "In general, every year → Present Simple, no -ing.<br>" + U("Традиція, «взагалі» → Present Simple, без -ing і без минулого.")),
   ("4. Pictures, now = am / is / are + -ing", "People going on foot. · The kid drinks.", "People <b>are going</b> on foot. · The kid <b>is drinking</b>.", "Describing a picture → Present Continuous; don’t lose are / is.<br>" + U("Описуємо картинку → Present Continuous: are / is + -ing.")),
   ("5. a / some", "It’s surprise. Very surprise for me. · I think it is Christmas tree decoration. · drinking a milk", "It’s <b>a</b> surprise. <b>I’m very surprised.</b> · It’s <b>a</b> Christmas tree decoration. · drinking <b>some</b> milk", "One thing you can count → a. Milk can’t be counted → some.<br>" + U("Одну річ можна порахувати → a. Молоко не рахуємо → some. «Я здивована» = I’m surprised.")),
   ("6. Negative", "I have not often eat potatoes.", "I <b>don’t often eat</b> potatoes.", "A habit → don’t + verb.<br>" + U("Звичка → Present Simple: don’t + дієслово.")),
   ("7. Words", "travel on Maldives · hit in the tree · a snowball fight (without a verb)", "travel <b>to the</b> Maldives · <b>crash into</b> a tree · <b>have</b> a snowball fight", "to = direction; crash into; have a snowball fight.<br>" + U("to показує напрямок; врізатися = crash into; гратися в сніжки = have a snowball fight."))],
 "checktip": "Before you speak, think: <b>who</b> → <b>action</b>. And: is it <b>now</b> (is / are + -ing) or <b>always</b> (eat, cook)?",
 "rules": RULES24,
 "extra": [("Materials", "<ul>" + HW28 + "<li>🎯 <a href='../lessons/2-2/all/drill.html'>Drill: your mistakes from 21.12</a></li><li>📞 <a href='../lessons/2-2/all/lesson.html'>2.2 Placing orders on the phone</a> — Roleplays 1 and 2 are still waiting for us</li><li>📚 <a href='../vocab.html'>My vocabulary</a></li></ul>")],
 "next": "<b>Monday, 28 December, 10:00.</b> We go on with Unit 2: a quick review of the Unit 2 words, then the two phone calls from 2.2 (Roleplays 1 and 2) and a short Slack message. Before it: <a href='../lessons/2-2/all/prep-28.html'><b>your homework — Unit 2 review and getting ready for the calls</b></a>.",
 "ua": {
 "datehuman": "24 грудня 2026", "focus": FOCUS24_UA,
 "lead": "Різдвяний урок без підготовки — найскладніший вид говоріння — і <b>ти дуже багато говорила</b>. Весь урок був говорінням: кожне завдання — розмова, і ти трималася англійської. Ти розповіла, як няньчилася з п’ятирічною племінницею, про головну страву (кутю), пиріжки з капустою і засолену сьомгу. Знайшла нелогічні речі на зимовій картинці, вгадувала, що за подарунками, з <i>I think it is…</i>, і вибрала сніжки замість зимового походу. Ось як це спрацювало: ти знаєш більше слів, ніж думаєш, і сьогодні діставала їх у живій розмові, без нотаток. Коли бракувало слова, ти питала його і продовжувала своє речення — це і є великий крок уперед на цьому уроці.",
 "level": {"overall": 1.6, "label": "A1+ → A2",
   "skills": [("Розуміння (аудіювання, читання)", 2.2, "A2"), ("Словник", 1.7, "A1+ → A2"), ("Граматика", 1.3, "A1+"), ("Говоріння (свої думки)", 1.4, "A1+ → A2"), ("Плавність", 1.2, "A1+")],
   "note": "Оцінка ШІ за записом уроку (за дескрипторами CEFR), перевірена вчителькою. Говоріння своїми словами виросло: сьогодні нічого не було підготовлено, ти багато говорила і все одно відповідала англійськими реченнями."},
 "speed": {"wpm": 50, "fillers": "5", "fillgoal": 8, "real": 47, "share": 24,
   "note": "Число приблизне: тільки твої власні англійські речення. Говорити без підготовки повільніше всім — ти шукала слова, питала «як буде…?», а потім казала речення англійською. Сьогодні ти багато говорила. Запис переплутав наші голоси (частина твоїх речень пішла під моїм ім’ям), тож насправді ти говорила більше, ніж показує це число.",
   "tip": "<b>Наступний крок:</b> коли бракує слова, скажи простіше і йди далі — <i>a small pie with cabbage</i> замість зупинки. А тоді спитай точне слово."},
 "better": [
   "<b>Ти багато говорила без підготовки.</b> Питала одне потрібне слово і одразу вживала його у своєму реченні: <i>useful → This present is useful. · I always have potatoes.</i>",
   "Повні речення без підготовки: <i>Yesterday I cooked and cleaned, and I was a babysitter for my five-year-old niece.</i>",
   "Одразу виправила порядок слів: <i>They together played</i> → <i>They played together.</i>",
   "Наш фокус 17.12 у дії: <i>There are different things on the table. · There are two presents.</i>",
   "Present Continuous для картинок після однієї підказки: <i>The kid is drinking. · He is holding the dough.</i>"],
 "well": [
   "<b>Чудове природне речення:</b> <i>Yesterday I cooked and cleaned, and I was a babysitter for my five-year-old niece.</i>",
   "<b>Своя причина англійською:</b> <i>I always wanted to travel to the Maldives because there is wonderful weather and warm sea.</i>",
   "<b>-ing після прийменника — правильно:</b> <i>There are different things on the table for making gingerbread.</i>",
   "<b>Колокація повністю:</b> <i>I would like to have a snowball fight with friends.</i>",
   "<b>Жарт англійською:</b> <i>It’s funny until you hit the tree</i> — ми сміялися, і ти розповіла свою історію."],
 "did": [
   "<b>Small talk:</b> племінниця, планшет, твій різдвяний стіл — кутя, пиріжки з капустою, сьомга.",
   "<b>Їжа і готування:</b> <i>bake · roast · grill · fry</i>; німі літери: <i>salmon, walk, half, calm, would, dough</i>.",
   "<b>Адвент-календар:</b> реакція на подарунок (мішок картоплі — <i>useful!</i>), передбачення (подорож), три різдвяні традиції, п’ять нелогічних речей на картинці.",
   "<b>Що за подарунком:</b> <i>it might be · I think it is · I guess it can be</i>; <i>would you rather</i>; плюси і мінуси санок."],
 "errors": [
   ("1. Порядок слів <br>" + U("найважливіше"), "They together played.", "They <b>played together</b>.", "Хто → що робить → решта; переставляти, як в українській, не можна.<br>" + U("EN: who → action → the rest.")),
   ("2. Учора = минулий час", "(yesterday) she is playing almost time", "she <b>was playing almost all the time</b>", "Учора → минулий час: was playing. «Майже весь час» = almost all the time.<br>" + U("EN: yesterday = past; keep “all the”.")),
   ("3. Традиції = Present Simple", "We also eating kutya. · We cooked twelve dishes (every year).", "We also <b>eat</b> kutya. · On Christmas Eve we <b>cook</b> twelve dishes.", "Традиція, «взагалі» → Present Simple, без -ing і без минулого.<br>" + U("EN: in general, every year → Present Simple.")),
   ("4. Картинка, зараз = am / is / are + -ing", "People going on foot. · The kid drinks.", "People <b>are going</b> on foot. · The kid <b>is drinking</b>.", "Описуємо картинку → Present Continuous: are / is + -ing.<br>" + U("EN: describing a picture → Present Continuous.")),
   ("5. a / some", "It’s surprise. Very surprise for me. · I think it is Christmas tree decoration. · drinking a milk", "It’s <b>a</b> surprise. <b>I’m very surprised.</b> · It’s <b>a</b> Christmas tree decoration. · drinking <b>some</b> milk", "Одну річ можна порахувати → a. Молоко не рахуємо → some. «Я здивована» = I’m surprised.<br>" + U("EN: countable → a; milk → some.")),
   ("6. Заперечення", "I have not often eat potatoes.", "I <b>don’t often eat</b> potatoes.", "Звичка → Present Simple: don’t + дієслово.<br>" + U("EN: a habit → don’t + verb.")),
   ("7. Слова", "travel on Maldives · hit in the tree · a snowball fight (без дієслова)", "travel <b>to the</b> Maldives · <b>crash into</b> a tree · <b>have</b> a snowball fight", "to показує напрямок; врізатися = crash into; гратися в сніжки = have a snowball fight.<br>" + U("EN: to = direction; crash into; have a snowball fight."))],
 "checktip": "Перед тим як говорити, подумай: <b>хто</b> → <b>що робить</b>. І: це <b>зараз</b> (is / are + -ing) чи <b>завжди</b> (eat, cook)?",
 "rules": RULES24_UA,
 "extra": [("Матеріали", "<ul>" + HW28_UA + "<li>🎯 <a href='../lessons/2-2/all/drill.html'>Дріл: твої помилки з 21.12</a></li><li>📞 <a href='../lessons/2-2/all/lesson.html'>2.2 Placing orders on the phone</a> — рольові ігри 1 і 2 ще чекають на нас</li><li>📚 <a href='../vocab.html'>Мої слова</a></li></ul>")],
 "next": "<b>Понеділок, 28 грудня, 10:00.</b> Ідемо далі по Unit 2: швидко повторимо слова юніту, потім два телефонні дзвінки з 2.2 (рольові ігри 1 і 2) і коротке повідомлення в Slack. До уроку: <a href='../lessons/2-2/all/prep-28.html'><b>домашка — повторення Unit 2 і підготовка до дзвінків</b></a>."
 }
})

# 28.12 — the lesson was 2.3 Enquiries from the book page (GearHub), not the planned 2.2 roleplays. Built from Fireflies 01MAXTTSC2YWB5YHC1Q8EE6858 (Multi-Language).
FOCUS28 = [
 ("1. there is / there are", "One → <i><b>There is</b> a charge.</i> Many → <i><b>There are</b> two ways.</i> The place goes at the end: <i>There isn’t a store <b>near my home</b>.</i>"),
 ("2. many = -s", "<i>some <b>discounts</b> · any <b>discounts</b> · two <b>ways</b> · online <b>purchases</b></i>"),
 ("3. it + -s", "<i>Standard delivery <b>costs</b> €9.90. · The ATM <b>charges</b> $5.</i>")]
FOCUS28_UA = [
 ("1. there is / there are", "Одне → <i><b>There is</b> a charge.</i> Багато → <i><b>There are</b> two ways.</i> Місце — в кінці: <i>There isn’t a store <b>near my home</b>.</i>"),
 ("2. багато = -s", "<i>some <b>discounts</b> · any <b>discounts</b> · two <b>ways</b> · online <b>purchases</b></i>"),
 ("3. it + -s", "<i>Standard delivery <b>costs</b> €9.90. · The ATM <b>charges</b> $5.</i>")]
HW28B = ("<li>📝 <a href='../lessons/2-3/all/hw-28.html'>Homework after 28.12</a> — fit / suit and <i>back</i>, a call to GearHub Support (listening), there is / there are, your mistakes, a reply to a client in Slack, speaking (Telegram or ChatGPT)</li>"
         "<li>🏠 <a href='../lessons/2-3/all/hw.html'>Homework 2.3</a> — the one we opened at the end of the lesson</li>")
HW28B_UA = ("<li>📝 <a href='../lessons/2-3/all/hw-28.html'>Домашка після 28.12</a> — fit / suit і <i>back</i>, дзвінок у підтримку GearHub (аудіювання), there is / there are, твої помилки, відповідь клієнту в Slack, говоріння (Telegram або ChatGPT)</li>"
            "<li>🏠 <a href='../lessons/2-3/all/hw.html'>Homework 2.3</a> — та, яку ми відкрили в кінці уроку</li>")
FITSUIT = ("<ul><li><b>fit</b> — підходить за розміром, влазить, вписується. Об’єктивно, можна виміряти: <i>The shoes don’t fit. · The monitor doesn’t fit on my desk. · It doesn’t fit our budget. · I don’t fit in.</i></li>"
           "<li><b>suit</b> — личить, пасує, влаштовує. Суб’єктивно, «мені здається»: <i>Green doesn’t suit me. · Does Wednesday suit you? · This job doesn’t suit me.</i></li>"
           "<li>👗 <b>This dress fits, but it doesn’t suit her.</b> — підходить за розміром, але не личить. Картка з картинкою — у домашці, вправа 2.</li></ul>")
RULES28 = [
 ("1. fit or suit", "<ul><li><b>fit</b> — the right size or shape, there is space; also a budget, rules, a team: <i>The shoes don’t fit. · It doesn’t fit our budget. · I don’t fit in.</i></li><li><b>suit</b> — it looks good on you or it is right for you: <i>Green doesn’t suit me. · Does Wednesday suit you? · This job doesn’t suit me.</i></li><li>👗 <b>This dress fits, but it doesn’t suit her.</b></li></ul>"),
 ("2. … back", "<ul><li><b>give back · call back · send back · get back · take back</b> — back = to the place or person it came from.</li><li><i>You didn’t call me back.</i> The pronoun goes in the middle: <i>call <b>you</b> back, send <b>it</b> back</i>.</li></ul>"),
 ("3. charge · change · free of charge", "<ul><li><b>change</b> /tʃeɪndʒ/ — make different: <i>change your order</i>.</li><li><b>charge</b> /tʃɑːdʒ/ — ask money: <i>How much do you charge?</i> (not <i>How much do you take?</i>) · <b>a charge</b> — the money: <i>There is a delivery charge.</i></li><li><b>free of charge</b> — you don’t pay: <i>Returns are free of charge.</i></li></ul>"),
 ("4. there is / there are", "<ul><li>We don’t translate <i>there</i>: <i>There is a charge</i> — Є плата.</li><li>One → <b>there is</b>; many → <b>there are</b>. The place goes at the end: <i>There are not many cafés <b>in my city</b>.</i></li><li>Negative: <b>there isn’t / there aren’t any</b>. Question: <b>Is there …? Are there any …?</b> Short answers: <i>Yes, there is. / Sure. · No, there isn’t. / Not really.</i></li></ul>"),
 ("5. Replying to an inquiry", "<ul><li><i>Thank you for your inquiry.</i> — at the start or at the end · <i>In response to your inquiry, …</i></li><li><i>Please find attached …</i> (attach = add a file) · <i>Please contact us if you have any questions.</i></li><li><b>a response</b> — an answer or a reaction (no answer is a response too).</li></ul>"),
 ("6. Little words", "<ul><li><b>FAQ</b> — frequently asked questions · <b>FYI</b> — for your information · <b>ASAP</b> — as soon as possible.</li><li><b>a way</b> — a road and a method: <i>There are two ways to return it.</i> · <b>pick up</b> — collect: <i>a pick-up point · I pick my son up from school.</i></li></ul>")]
RULES28_UA = [
 ("1. fit чи suit", FITSUIT),
 ("2. … back", "<ul><li><b>back</b> — «назад», прийменник руху: <b>give back</b> — віддати назад · <b>call back</b> — передзвонити (<i>You didn’t call me back.</i> — Ти мені не передзвонила.) · <b>send back</b> — відіслати назад · <b>get back</b> — отримати назад · <b>take back</b> — забрати назад.</li><li>Займенник посередині: <i>call <b>you</b> back, send <b>it</b> back</i>.</li></ul>"),
 ("3. charge · change · free of charge", "<ul><li><b>change</b> /tʃeɪndʒ/ «чейндж» — змінити: <i>change your order</i>.</li><li><b>charge</b> /tʃɑːdʒ/ «ча:дж» — брати плату: <i>How much do you charge?</i> — Скільки ти береш? (не <i>How much do you take?</i>) · <b>a charge</b> — плата, можна порахувати: <i>There is a delivery charge.</i></li><li><b>free of charge</b> — безкоштовно, дослівно «вільно від плати»: <i>Returns are free of charge.</i></li><li>На письмі схожі: <b>n</b>ge = change, <b>r</b>ge = charge — читай повільно.</li></ul>"),
 ("4. there is / there are", "<ul><li><i>there</i> не перекладаємо: <i>There is a charge</i> — Є плата.</li><li>Одне → <b>there is</b>, багато → <b>there are</b>. Порядок: there is / are + що + <b>де</b> (у кінці). Тому перекладаємо з кінця: <i>There are not many cafés in my city</i> — <b>У моєму місті</b> не так багато кафе.</li><li>Заперечення: not до is / are — <b>there isn’t / there aren’t any</b>. Питання — is / are наперед: <b>Is there …? Are there any …?</b> Відповідь: <i>Yes, there is. / Yeah, sure. · No, there isn’t. / No, not really.</i></li><li>А просто «там» — <i>it’s over there · up there · down there</i>.</li></ul>"),
 ("5. Відповідь на запит", "<ul><li><b>an inquiry</b> — запит, звернення за інформацією · <b>make an inquiry</b> — зробити запит · <b>inquire</b> — запитувати.</li><li><i>Thank you for your inquiry.</i> — на початку або в кінці · <i>In response to your inquiry, …</i> — у відповідь на ваш запит.</li><li><i>Please find attached …</i> — у вкладенні (attach = прикріпити файл, і в Slack теж) · <i>Please contact us if you have any questions.</i></li><li><b>a response</b> — відповідь, реакція; навіть ігнор — теж response.</li></ul>"),
 ("6. Маленькі слова", "<ul><li><b>FAQ</b> — часті питання · <b>FYI</b> — до відома (у нас кажуть «фуй» 😊) · <b>ASAP</b> — якомога швидше.</li><li><b>a way</b> — шлях і спосіб (Френк Сінатра, <i>My Way</i>): <i>There are two ways to return it.</i> · <b>pick up</b> — забирати: <i>a pick-up point · I have to pick him up.</i></li></ul>")]
LESSONS.append({
 "date": "2026-12-28", "datehuman": "28 December 2026", "focus": FOCUS28,
 "title": "Enquiries: returns, refunds and a support reply",
 "points": ["exchange · purchase · refund · return", "fit or suit?", "give · call · send · get · take back", "GearHub FAQ: free of charge, there is a charge", "there is / there are", "In response to your inquiry…"],
 "lead": "A reading lesson with a lot of new business words, and you did it well. You read the whole GearHub FAQ and two replies to customers aloud, and you translated them correctly: <i>доставка безкоштовна в Європейському Союзі для замовлень 200 євро і вище</i>. When I closed the text, you still answered my questions in full English sentences: <i>Yes, you have 30 days to return your online purchase free of charge.</i> You also caught your own mistake — <i>а, це change, а я читаю charge</i> — and you asked the right questions: <i>what is ways?</i>, <i>there — це як там?</i> You even found the there is / there are rule yourself: <i>перекладати теж краще з кінця, так?</i>",
 "level": {"overall": 1.6, "label": "A1+ → A2",
   "skills": [("Understanding (listening, reading)", 2.3, "A2"), ("Vocabulary", 1.8, "A1+ → A2"), ("Grammar accuracy", 1.3, "A1+"), ("Speaking (own ideas)", 1.3, "A1+"), ("Fluency", 1.2, "A1+")],
   "note": "AI estimate from the lesson recording (CEFR descriptors), checked by your teacher. Reading and understanding moved up: a real FAQ page and business replies. Today was more reading than free speaking, so your own speaking stays where it was."},
 "speed": {"wpm": 45, "fillers": "6", "fillgoal": 8, "real": 45, "share": 24,
   "note": "A rough number. Today you mostly read aloud — reading was about 90 words a minute, which is good. Your own sentences (answers and opinions) were about 45 words a minute: you looked for words and then said them in English.",
   "tip": "<b>Next step:</b> say <i>there is / there are</i> aloud every day for a minute — about your street, your office, your city. When it comes out without thinking, your speaking gets faster."},
 "better": [
   "<b>Answers with the text closed.</b> <i>Yes, there are some discounts for teams. · Yes, you have 30 days to return your online purchase free of charge.</i>",
   "<b>You caught your own mistake:</b> you read <i>change</i> as <i>charge</i>, saw it, and fixed it.",
   "<b>You worked out a rule yourself:</b> <i>there is / there are</i> → translate from the end.",
   "<b>Your opinion with a reason:</b> <i>For me, better to get a refund … I can order another thing.</i>"],
 "well": [
   "<b>Confident reading of a business reply:</b> <i>Dear Mrs Meyer, there are two ways you can return your tablet … We can also collect the tablet from your office free of charge. Please click on this link to book a courier.</i>",
   "<b>Prices on the phone way:</b> <i>Standard delivery … nine ninety euros, express delivery … fourteen ninety.</i>",
   "<b>You knew the new words:</b> <i>exchange — обмін, purchase — покупка, FAQ — поширені питання.</i>",
   "<b>A clear answer from the FAQ:</b> <i>You can write to support in the chat as soon as possible.</i>",
   "<b>Small talk in English:</b> <i>I don’t drink coffee. I have a problem with my pressure.</i>"],
 "did": [
   "<b>Small talk:</b> Monday, coffee, your son on holiday, Brawl Stars.",
   "<b>Returns:</b> match <i>exchange, purchase, refund, return</i>; <i>give / call / send / get / take back</i>; why people exchange things — <i>it doesn’t fit</i>; <b>fit</b> vs <b>suit</b>.",
   "<b>GearHub FAQ:</b> read, translate, match the questions; <i>free of charge, there is a charge, charge vs change, discounts, cancel, 30 days, two ways</i>; <i>FAQ, FYI, ASAP</i>.",
   "<b>Two replies to customers</b> (Mrs Meyer, Mr Weber) and the phrases <i>In response to your inquiry · Please find attached · Please contact us · Thank you for your inquiry</i>.",
   "<b>Grammar:</b> <i>there is / there are</i> — no translation of <i>there</i>, the place at the end, negative, question, short answers."],
 "errors": [
   ("1. many = -s <br>" + U("найважливіше"), "There are some discount for teams. · Are there any discount for large orders?", "There are some <b>discounts</b> for teams. · Are there any <b>discounts</b> for large orders?", "there are / some / any + plural.<br>" + U("Після there are / some / any — множина: discounts.")),
   ("2. change ≠ charge", "There is some time to charge or cancel your order.", "There is some time to <b>change</b> or cancel your order.", "change = make different; charge = ask money.<br>" + U("change — змінити; charge — брати плату.")),
   ("3. it + -s", "Standard delivery cost €9.90.", "Standard delivery <b>costs</b> €9.90.", "delivery = it → costs.<br>" + U("Delivery = it → дієслово з -s.")),
   ("4. A sentence needs a verb", "For me, better to get a refund.", "For me, <b>it’s better</b> to get a refund.", "Subject + verb: it’s better.<br>" + U("Підмет і дієслово: it’s better.")),
   ("5. another / different", "I can order anything things.", "I can order <b>another thing</b>. · I can order <b>something different</b>.", "another + one thing; something different.<br>" + U("another — інша (одна) річ; something different — щось інше.")),
   ("6. Words", "Size doesn’t… · He has vacation. · there is a charge (for large orders → discounts)", "<b>It doesn’t fit.</b> · He’s <b>on holiday</b>. · There are some <b>discounts</b> for large orders.", "Wrong size → it doesn’t fit; school break → holiday; a lower price → a discount.<br>" + U("Не той розмір → it doesn’t fit; канікули → holiday; нижча ціна → discount, а charge — плата.")),
   ("7. Pronunciation", "рефунд · EU as «A» · курьєр", "<b>refund</b> /ˈriːfʌnd/ · <b>EU</b> /ˌiː ˈjuː/ · <b>courier</b> /ˈkʊriə/ · <b>purchase</b> /ˈpɜːtʃəs/", "Say these four words aloud three times.<br>" + U("Скажи ці чотири слова вголос тричі."))],
 "checktip": "Before <i>there is / there are</i>, ask: <b>one</b> or <b>many</b>? And put the place <b>at the end</b>.",
 "rules": RULES28,
 "extra": [("Materials", "<ul>" + HW28B + "<li>📖 <a href='../lessons/2-3/all/book.html'>2.3 GearHub — our lesson page</a></li><li>📘 <a href='../lessons/2-3/all/grammar.html'>Grammar reference: there is / there are</a></li><li>📚 <a href='../vocab.html'>My vocabulary</a></li></ul>")],
 "next": "<b>Wednesday, 30 December, 10:00.</b> Before it: <a href='../lessons/2-3/all/hw-28.html'><b>homework after 28.12</b></a> and <a href='../lessons/2-3/all/hw.html'><b>Homework 2.3</b></a>, and send me a <b>voice message</b> in Telegram with <i>there is / there are</i>.",
 "ua": {
 "datehuman": "28 грудня 2026", "focus": FOCUS28_UA,
 "lead": "Урок читання з великою кількістю нових бізнес-слів, і ти добре впоралася. Ти прочитала вголос усю сторінку FAQ GearHub і дві відповіді клієнтам і правильно їх переклала: <i>доставка безкоштовна в Європейському Союзі для замовлень 200 євро і вище</i>. Коли я закрила текст, ти все одно відповідала на мої питання повними англійськими реченнями: <i>Yes, you have 30 days to return your online purchase free of charge.</i> Ти сама впіймала свою помилку — <i>а, це change, а я читаю charge</i> — і ставила правильні питання: <i>що таке ways?</i>, <i>there — це як там?</i> А правило there is / there are ти навіть знайшла сама: <i>перекладати теж краще з кінця, так?</i>",
 "level": {"overall": 1.6, "label": "A1+ → A2",
   "skills": [("Розуміння (аудіювання, читання)", 2.3, "A2"), ("Словник", 1.8, "A1+ → A2"), ("Граматика", 1.3, "A1+"), ("Говоріння (свої думки)", 1.3, "A1+"), ("Плавність", 1.2, "A1+")],
   "note": "Оцінка ШІ за записом уроку (за дескрипторами CEFR), перевірена вчителькою. Читання і розуміння пішли вгору: справжня сторінка FAQ і бізнесові відповіді. Сьогодні було більше читання, ніж вільного говоріння, тож говоріння своїми словами лишається на тому ж рівні."},
 "speed": {"wpm": 45, "fillers": "6", "fillgoal": 8, "real": 45, "share": 24,
   "note": "Число приблизне. Сьогодні ти здебільшого читала вголос — це було близько 90 слів на хвилину, і це добре. Твої власні речення (відповіді й думки) — близько 45 слів на хвилину: ти шукала слова, а потім казала їх англійською.",
   "tip": "<b>Наступний крок:</b> щодня хвилину кажи вголос <i>there is / there are</i> — про свою вулицю, офіс, місто. Коли воно піде без роздумів, говоріння стане швидшим."},
 "better": [
   "<b>Відповіді з закритим текстом.</b> <i>Yes, there are some discounts for teams. · Yes, you have 30 days to return your online purchase free of charge.</i>",
   "<b>Ти впіймала свою помилку:</b> прочитала <i>change</i> як <i>charge</i>, побачила і виправила.",
   "<b>Ти сама вивела правило:</b> <i>there is / there are</i> → перекладаємо з кінця.",
   "<b>Своя думка з причиною:</b> <i>For me, better to get a refund … I can order another thing.</i>"],
 "well": [
   "<b>Впевнене читання бізнесової відповіді:</b> <i>Dear Mrs Meyer, there are two ways you can return your tablet … We can also collect the tablet from your office free of charge. Please click on this link to book a courier.</i>",
   "<b>Ціни так, як кажуть уголос:</b> <i>nine ninety euros, fourteen ninety</i>.",
   "<b>Ти знала нові слова:</b> <i>exchange — обмін, purchase — покупка, FAQ — поширені питання.</i>",
   "<b>Чітка відповідь з FAQ:</b> <i>You can write to support in the chat as soon as possible.</i>",
   "<b>Small talk англійською:</b> <i>I don’t drink coffee. I have a problem with my pressure.</i>"],
 "did": [
   "<b>Small talk:</b> понеділок, кава, син на канікулах, Brawl Stars.",
   "<b>Повернення:</b> <i>exchange, purchase, refund, return</i>; <i>give / call / send / get / take back</i>; чому люди міняють речі — <i>it doesn’t fit</i>; <b>fit</b> чи <b>suit</b>.",
   "<b>FAQ GearHub:</b> читали, перекладали, з’єднували питання з розділами; <i>free of charge, there is a charge, charge і change, discounts, cancel, 30 днів, two ways</i>; <i>FAQ, FYI, ASAP</i>.",
   "<b>Дві відповіді клієнтам</b> (Mrs Meyer, Mr Weber) і фрази <i>In response to your inquiry · Please find attached · Please contact us · Thank you for your inquiry</i>.",
   "<b>Граматика:</b> <i>there is / there are</i> — <i>there</i> не перекладаємо, місце в кінці, заперечення, питання, короткі відповіді."],
 "errors": [
   ("1. багато = -s <br>" + U("найважливіше"), "There are some discount for teams. · Are there any discount for large orders?", "There are some <b>discounts</b> for teams. · Are there any <b>discounts</b> for large orders?", "Після there are / some / any — множина: discounts.<br>" + U("EN: there are / some / any + plural.")),
   ("2. change ≠ charge", "There is some time to charge or cancel your order.", "There is some time to <b>change</b> or cancel your order.", "change — змінити; charge — брати плату.<br>" + U("EN: change = make different; charge = ask money.")),
   ("3. it + -s", "Standard delivery cost €9.90.", "Standard delivery <b>costs</b> €9.90.", "Delivery = it → дієслово з -s.<br>" + U("EN: delivery = it → costs.")),
   ("4. У реченні потрібне дієслово", "For me, better to get a refund.", "For me, <b>it’s better</b> to get a refund.", "Підмет і дієслово: it’s better.<br>" + U("EN: subject + verb.")),
   ("5. another / different", "I can order anything things.", "I can order <b>another thing</b>. · I can order <b>something different</b>.", "another — інша (одна) річ; something different — щось інше.<br>" + U("EN: another + one thing.")),
   ("6. Слова", "Size doesn’t… · He has vacation. · there is a charge (для великих замовлень → знижки)", "<b>It doesn’t fit.</b> · He’s <b>on holiday</b>. · There are some <b>discounts</b> for large orders.", "Не той розмір → it doesn’t fit; канікули → holiday; нижча ціна → discount, а charge — плата.<br>" + U("EN: wrong size → it doesn’t fit; a lower price → a discount.")),
   ("7. Вимова", "рефунд · EU як «A» · курьєр", "<b>refund</b> /ˈriːfʌnd/ · <b>EU</b> /ˌiː ˈjuː/ · <b>courier</b> /ˈkʊriə/ · <b>purchase</b> /ˈpɜːtʃəs/", "Скажи ці чотири слова вголос тричі.<br>" + U("EN: say them aloud three times."))],
 "checktip": "Перед <i>there is / there are</i> спитай себе: <b>одне</b> чи <b>багато</b>? І місце — <b>в кінець</b>.",
 "rules": RULES28_UA,
 "extra": [("Матеріали", "<ul>" + HW28B_UA + "<li>📖 <a href='../lessons/2-3/all/book.html'>2.3 GearHub — сторінка нашого уроку</a></li><li>📘 <a href='../lessons/2-3/all/grammar.html'>Граматика: there is / there are</a></li><li>📚 <a href='../vocab.html'>Мої слова</a></li></ul>")],
 "next": "<b>Середа, 30 грудня, 10:00.</b> До уроку: <a href='../lessons/2-3/all/hw-28.html'><b>домашка після 28.12</b></a> і <a href='../lessons/2-3/all/hw.html'><b>Homework 2.3</b></a>, і надішли мені <b>голосове</b> в Telegram з <i>there is / there are</i>."
 }
})

# 28.12 — Vale's own vocabulary sheet from the lesson (words she looked up for Maryna during the class), added as a section.
import os as _os, md_vocab as _mdv
_VS = _mdv.render(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "data", "maryna_vocab_28-12.md"), encoding="utf-8").read())
LESSONS[-1]["extra"] = [("📒 Words from our lesson — from your teacher", "<p class='muted'>Your teacher found these words and phrases for you during the lesson: fit, suit, FYI, enquiry, attached, response, Please find attached. Open each one. They are also in <a href='../vocab.html'>My vocabulary</a> (2.3 · From our lesson 28.12).</p>" + _VS)] + LESSONS[-1]["extra"]
LESSONS[-1]["ua"]["extra"] = [("📒 Слова з уроку — від вчительки", "<p class='muted'>Ці слова й фрази я знайшла для тебе під час уроку: fit, suit, FYI, enquiry, attached, response, Please find attached. Відкривай кожне. Вони також є в <a href='../vocab.html'>Моїх словах</a> (2.3 · From our lesson 28.12).</p>" + _VS)] + LESSONS[-1]["ua"]["extra"]
