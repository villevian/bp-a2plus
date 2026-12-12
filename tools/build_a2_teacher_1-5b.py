"""Business Partner A2 — Teacher's Book (Ukrainian). 1.5 Business workshop — частина 2 (12.12): Марина веде дзвінок з Евою. Повний сценарій уроку.
Usage: python3 build_a2_teacher_1-4.py OUTDIR [LESSON_BASE_URL]  -> OUTDIR/1-5b.html (+ link in OUTDIR/index.html)
Same format as build_a2_teacher.py: сенс, як почати (фрази вчителя), як вести, додаткові питання, відповіді, на що звернути увагу.
"""
import sys, os, re
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
BASE = sys.argv[2] if len(sys.argv) > 2 else "../lessons/1-5/all/"
ACC, ACC2, DARK, GR2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_b1_teacher.py")).read()
src = src[src.index("def ul("):src.index("TPL = TPL.replace")]
ns = {}; exec(src, ns)
TPL = ns["TPL"].replace("#f2a66e", GR2).replace("ACC2", ACC2).replace("ACC", ACC).replace("DARK", DARK)
ul, blk, step = ns["ul"], ns["blk"], ns["step"]
def pagef(num, title, url, overview, steps):
    nav = '<button data-s="s0" class="on">Огляд</button>' + "".join('<button data-s="%s">%s</button>' % (sid, lab) for sid, lab, _ in steps)
    body = '<section id="s0" class="sec on">%s</section>' % overview + "".join(h for _, _, h in steps)
    return TPL.replace("__NUM__", num).replace("__TITLE__", title).replace("__URL__", url).replace("__NAV__", nav).replace("__BODY__", body)


overview = ('<div class="bsec">1.5 частина 2 · Марина веде дзвінок · 60 хв</div>'
  + blk("aim", "Мета уроку", "<p><b>Марина сама проводить перший відеодзвінок з клієнткою</b> (ви — Ewa): вітається, розповідає про себе й команду, ставить питання, домовляється про дедлайн і наступні кроки. Потім пише повідомлення після дзвінка (follow-up).</p>"
        "<p>Вона <b>зробила всю домашку 4A–4E</b> без помилок у виборі (4C — з 3-ї спроби). Її план дзвінка (4E) — нижче, у кроці 5. У 4A є кілька помилок — розбираємо їх на початку (крок 3).</p>")
  + blk("run", "План (60 хв)", ul(["1 Привітання і small talk — 5 хв", "2 Що робимо сьогодні і навіщо — 1 хв", "3 Помилки з домашки — 7 хв", "4 Швидкі фрази усно (UA → EN) — 6 хв",
        "5 Підготовка: план уголос + вимова — 5 хв", "6 Дзвінок, раунд 1 (веде Марина) — 12 хв", "7 Розбір + раунд 2 (сюрприз від Еви) — 12 хв", "8 Повідомлення після дзвінка (5 на сторінці) — 9 хв", "9 Підсумок і домашка — 3 хв"]))
  + blk("tgt", "Матеріали", ul(['<a href="%slesson.html" target="_blank">Воркшоп 1.5 (сторінка Марини)</a> — кроки 4F і 5' % BASE, '<a href="1-5.html">Teacher’s Book 1.5, частина 1</a>'])))

S = []
S.append(("s1", "1 Hi", step("s1", "1 · Привітання і small talk", "5 хв",
 "<p>Розігріваємо мову простими питаннями про сьогодні/тиждень. Слухаємо минулий час (<i>met, ate, went</i>) і <i>I’m</i>.</p>",
 ["Hi Maryna! How are you today?", "It’s Saturday! What are you doing this weekend?", "How was your week? Was it busy at work?", "Did you do anything nice on Thursday or Friday?"],
 "<p><b>Очікувані відповіді:</b> <i>I’m fine, thanks. · This weekend I’m meeting my friends / staying at home. · My week was busy. I had a lot of meetings.</i></p>"
 "<p>Якщо каже <i>I meet</i> про минуле → <i>In the past?</i> (цей сигнал вона вже знає) → чекаємо <i>I met</i>.</p>",
 ["Do you have any plans for Christmas?", "Is your work busy before the holidays?"], "", "<p>Не виправляйте все — тільки минулий час і <i>I’m</i>.</p>")))
S.append(("s2", "2 Today", step("s2", "2 · Що робимо сьогодні і навіщо", "1 хв",
 "<p>Студентка має розуміти, куди йде урок.</p>",
 ["Today is a big day: you lead the call with Ewa! You did great homework — your plan is ready.",
  "First, we fix a few small mistakes. Then we practise the phrases. Then — the call. At the end you write a short message to Ewa after the call.",
  "Why? Because in real work the first call with a client is very important. You want the client to say: ‘Yes, I want to work with BrightCode!’"],
 "<p>Можна одним реченням українською: «Сьогодні ти ведеш дзвінок з клієнткою — так, як це буває в реальній роботі PM».</p>", [], "", "")))
S.append(("s3", "3 Errors", step("s3", "3 · Помилки з домашки (4A)", "7 хв",
 "<p>Її власні речення з 4A — вона сама шукає й виправляє помилку. Мета: точність у фразах, які вона скаже на дзвінку.</p>",
 ["Look, these are your sentences from homework. Very good! But every sentence has one small problem. Can you find it?"],
 "<p>Показуйте по одному (екран / чат), вона читає вголос і виправляє:</p>"
 "<p>1 <i>I am a <b>product</b> manager.</i> → у BrightCode вона <b>project</b> manager. Спитайте: <i>Product or project? What’s the difference?</i> (product = що робимо; project = як і коли робимо)<br>"
 "2 <i>I work in <b>a product team</b>.</i> → <i>I work in <b>the web team</b> / a small team.</i> (ок, якщо узгоджено з ролью)<br>"
 "3 <i>I usually plan meetings, analyze competitors and organize the work <b>in team</b>.</i> → <i>in <b>my</b> team</i><br>"
 "4 <i>I often <b>call to</b> clients.</i> → <i>I often <b>call</b> clients.</i> / <i>I <b>talk to</b> clients.</i> (call — без to!)<br>"
 "5 <i>This week I am working with <b>a new our</b> clients from Warsaw.</i> → <i>with <b>our new</b> client from Warsaw</i> (наш + новий: our new)<br>"
 "6 (4E) <i>I talk to <b>cleints</b>.</i> → <b>clients</b> /ˈklaɪənts/ — скажіть уголос 3 рази</p>",
 ["Is it ‘call to my mum’ or ‘call my mum’?"],
 "<p>1 project manager · 3 in my team · 4 call clients / talk to clients · 5 our new client · 6 clients</p>",
 "<p>Похваліть: <i>analyze competitors</i> і <i>They help me improve the product</i> — вона написала це сама, це вже A2!</p>")))
S.append(("s4", "4 Phrases", step("s4", "4 · Швидкі фрази усно (UA → EN)", "6 хв",
 "<p>Перевіряємо, чи фрази з 4B–4D вона може <b>сказати</b>, а не лише впізнати (4C було з 3-ї спроби). Темп — швидко, як гра.</p>",
 ["Let’s play a fast game. I say it in Ukrainian — you say it in English. Ready?"],
 "<p>Ви кажете → вона відповідає:</p><p>вкластися в дедлайн → <i>meet the deadline</i><br>зірвати дедлайн → <i>miss the deadline</i><br>домовитися про дедлайн → <i>agree on a deadline</i><br>"
 "відстежувати задачі → <i>track tasks</i><br>взяти на роботу → <i>hire</i><br>мені підходить → <i>That works for me.</i><br>мені не підходить, бо в мене daily call → <i>It doesn’t work for me because I have a daily call.</i><br>"
 "я вільна в четвер → <i>I’m free on Thursday.</i><br>як щодо п’ятниці? → <i>How about Friday?</i><br>я надішлю запрошення → <i>I’ll send an invite.</i></p>"
 "<p>Другий круг — у іншому порядку і швидше. Помилку — повторіть правильно один раз і йдіть далі.</p>", [], "", "<p>Слухайте <i>-s</i> у <i>That work<b>s</b></i> і <i>I<b>’m</b> free</i>.</p>")))
S.append(("s5", "5 Plan", step("s5", "5 · План дзвінка вголос + вимова", "5 хв",
 "<p>Вона читає свій план (4E) один раз уголос. Ви правите тільки вимову: <i>free, plan, sprint, clients, designs, Andrii</i>.</p>",
 ["Open 4E — your call plan. Read it to me, please. Slowly."],
 "<p><b>Її план (з домашки):</b><br>1 <i>Hi Ewa, nice to meet you! Thank you for your time.</i><br>2 <i>I’m a project manager at BrightCode. I plan the work and talk to clients every week. I plan meetings and set deadlines.</i><br>"
 "3 <i>Iryna is our designer. She designs the app screens. Andrii is our back-end developer. He works on the payment systems.</i><br>4 <i>How many people work at Zdrowo? What do your clients need? When do you need the app?</i><br>"
 "5 <i>Next steps: Iryna sends you the demo app designs on Thursday and I send you the prices by Friday. Thank you for the call.</i></p>"
 "<p>План чудовий — нічого не переписуємо. Додайте одну фразу в кінець: <i>Talk soon!</i></p>", [], "", "")))
S.append(("s6", "6 Call 1", step("s6", "6 · Дзвінок, раунд 1 — веде Марина", "12 хв",
 "<p>Головне завдання уроку. Марина веде дзвінок за планом (можна підглядати). Ви — Ewa: відповідаєте коротко й природно, ставите 2–3 питання.</p>",
 ["OK, I’m Ewa now. You start the call. Go!"],
 "<p><b>Ваші репліки (Ewa) і що чекаємо:</b></p>"
 "<p>— Вона: <i>Hi Ewa, nice to meet you!…</i> → Ви: <i>Hi Maryna! Nice to meet you, too. Thanks for the invite.</i><br>"
 "— Вона розповідає про себе → Ви: <i>Great. And what do you usually do every day?</i> → чекаємо <i>I usually plan meetings… I track tasks in Jira…</i><br>"
 "— Вона про команду → Ви: <i>Who tests the app?</i> → <i>Sofiia. She tests new features and finds bugs.</i> (підкажіть, якщо забула про Софію)<br>"
 "— Її питання → ваші відповіді: <i>12 people work at Zdrowo. · Our clients are offices in Warsaw — they need to order lunch in two clicks. · We need the app in March.</i><br>"
 "— Ви: <i>Can you meet the deadline in March?</i> → чекаємо <i>Yes, we can meet the deadline. I track tasks every day.</i><br>"
 "— Вона: next steps → Ви: <i>Perfect. Thursday and Friday work for me. Talk soon!</i></p>"
 "<p><b>Якщо вона…</b><br>• зупинилася → <i>So, Maryna, tell me about your team.</i> / покажіть на пункт плану<br>• відповідає одним словом → <i>Can you tell me more?</i><br>"
 "• забула поставити питання → <i>Do you have any questions for me?</i><br>• переходить на українську → <i>In English, please — slowly is OK.</i></p>",
 [], "", "<p>Під час дзвінка <b>не виправляйте</b>. Записуйте 3–4 помилки для розбору (крок 7). Чекаємо помилок з <i>-s</i> (She design), <i>a/an</i>, <i>I free</i>.</p>")))
S.append(("s7", "7 Call 2", step("s7", "7 · Розбір + раунд 2: сюрприз від Еви", "12 хв",
 "<p>Спершу 3 хв — похвала + 3 помилки з раунду 1 (вона виправляє сама). Потім раунд 2: Ева <b>змінює плани</b> — Марина має відреагувати фразами з 4B–4D.</p>",
 ["Very good call! Three things were perfect: … And three small things — can you fix them?", "Now round 2. This time Ewa has a surprise. Listen carefully!"],
 "<p><b>Раунд 2 — ваші «сюрпризи» (Ewa):</b></p>"
 "<p>1 <i>Maryna, sorry — we need the demo earlier, on Friday this week. Can you meet the deadline?</i> → чекаємо: <i>Hmm, Friday is difficult. We can miss the deadline. How about next Wednesday?</i> або <i>Let’s agree on a deadline.</i><br>"
 "2 <i>Can we have the next call on Monday at 9 Warsaw time?</i> (= 10 Kyiv → daily call) → чекаємо: <i>Sorry, it doesn’t work for me because I have a daily call. How about 11 Kyiv time?</i><br>"
 "3 <i>We need one more designer. Can BrightCode help?</i> → чекаємо: <i>Yes, our HR manager Kateryna can hire a designer.</i><br>"
 "4 <i>OK, so what are the next steps?</i> → <i>I’ll send you a new plan and an invite for Google Meet.</i></p>"
 "<p>Якщо легко — поміняйтеся: вона Ева і ставить ці питання вам.</p>",
 [], "", "<p>Головне тут — швидко реагувати готовими фразами, а не будувати речення з нуля.</p>")))
S.append(("s8", "8 Message", step("s8", "8 · Повідомлення після дзвінка (крок 5)", "9 хв",
 "<p>Письмо: follow-up на 40–60 слів за планом із 4 пунктів (є на сторінці, крок 5). Підсумовує все, що домовилися в раунді 2.</p>",
 ["After a call we always write a short message. Open step 5. Write to Ewa: thank you, what we talked about, next steps, goodbye."],
 "<p>Вона пише 6–7 хв (ви мовчите або допомагаєте словом). Потім читає вголос; ви виправляєте 2–3 речі.</p>"
 "<p><b>Зразок (кнопка Show an example — тільки після її тексту):</b> <i>Hi Ewa, Thank you for the call today. It was nice to meet you! We talked about the Zdrowo app and our team. Next steps: Iryna sends you some app designs on Monday, and I send you our prices by Friday. Talk soon! Maryna</i></p>",
 [], "", "<p>Перевірте: <i>Thank you <b>for</b> the call</i>, <i>We talked <b>about</b></i>, <i>I send you… <b>by</b> Friday</i>.</p>")))
S.append(("s9", "9 Bye", step("s9", "9 · Підсумок і домашка", "3 хв",
 "<p>Вона сама називає, що вміє сьогодні; домовляємося про наступний крок — Unit 2.</p>",
 ["What can you do now? — I can lead a call with a client!", "What was easy? What was difficult?", "Great job today, Maryna! See you on Monday. Bye!"],
 "<p>Самооцінка 0–5 внизу кроку 5. Домашка: якщо не дописала — закінчити повідомлення (5); прочитати свій фідбек. Наступний урок — Unit 2 (сторінки книжки надішліть мені).</p>", [], "", "")))

open(os.path.join(OUT, "1-5b.html"), "w").write(pagef("1.5 ч.2", "Workshop: Maryna leads the call", BASE + "lesson.html", overview, S))
ip = os.path.join(OUT, "index.html"); s = open(ip).read()
if "1-5b.html" not in s:
    s = s.replace('· Lesson</li></ul>', '· Lesson</li><li><a href="1-5b.html">1.5 частина 2 — Марина веде дзвінок (повний сценарій, 12.12)</a></li></ul>', 1); open(ip, "w").write(s)
print("ok")
