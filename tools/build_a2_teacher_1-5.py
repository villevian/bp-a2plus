"""Business Partner A2 — Teacher's Book (Ukrainian). 1.5 Business workshop: We want to meet you.
Usage: python3 build_a2_teacher_1-4.py OUTDIR [LESSON_BASE_URL]  -> OUTDIR/1-5.html (+ link in OUTDIR/index.html)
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

overview = ('<div class="bsec">1.5 Business workshop · огляд</div>'
  + blk("aim", "До чого ведемо студентку", "<p>Воркшоп збирає весь Unit 1 в одну робочу ситуацію: <b>нова клієнтка хоче познайомитися з командою</b>. Студентка читає сторінку компанії, домовляється про відеодзвінок (з різницею в часі), проводить перший дзвінок — розповідає про свою роботу й команду — і пише повідомлення після дзвінка.</p>"
        "<p>Повторюємо: 1.1 щоденні задачі (<i>I usually…</i>), 1.2 плани (<i>This week I’m working on…</i>), 1.3 питання, 1.4 люди й ролі (<i>She designs… Who manages…?</i>). Нове — фрази домовленості: <i>Are you free on…? How about…? Does … work for you? That works for me. Sorry, I’m busy then.</i></p>"
        "<p>Soft skill: <b>професійно домовитися про зустріч</b> — запропонувати час, ввічливо відмовити, уточнити часовий пояс, підсумувати наступні кроки.</p>"
        "<p>IT-сюжет (варіант A): BrightCode — невелика IT-агенція з Києва; Ewa з варшавського стартапу Zdrowo (доставка здорових обідів) хоче мобільний застосунок. Марина = Project Manager у BrightCode. Без поїздок — усе онлайн.</p>")
  + blk("run", "План уроку (≈ 60 хв)", ul(["1A–B сторінка компанії — 8 хв", "2A–B лист Еви — 8 хв", "3A календар і часові пояси — 7 хв", "3B чат + усна домовленість — 10 хв",
        "4A підготовка до дзвінка — 7 хв", "4B–4E вирази з уроку в історії (Slack) + план дзвінка — вдома", "4F відеодзвінок, веде Марина — 12 хв", "5 повідомлення після дзвінка — 5 хв / вдома + самооцінка"]))
  + blk("tgt", "Матеріали", ul(['<a href="%slesson.html" target="_blank">Lesson</a>' % BASE, "Якщо пришлеш сторінки воркшопу з книжки — звірю нумерацію і завдання з оригіналом."])))

S = []
S.append(("s1", "1A", step("s1", "1A · Сторінка компанії", "5 хв",
 "<p>Background: знайомимося з компанією, у якій «працює» Марина. Читання на загальне і детальне розуміння; повторення ролей з 1.4.</p>",
 ["Today you work at BrightCode, a small IT company in Kyiv. You are the project manager. Let’s read our company webpage.", "What does BrightCode do?"],
 ul(["Перше читання — мовчки, 2 хв. Потім 5 питань (вибір).", "Після Check попросіть розповісти про компанію 2–3 реченнями: <i>BrightCode is… It builds… 25 people…</i>"]),
 ["Is your company big or small?", "Who are your clients?"],
 "<p>1 in Kyiv · 2 25 · 3 apps and websites · 4 Maryna · 5 at 10:00</p>", "")))
S.append(("s2", "1B", step("s2", "1B · Хто що робить", "3 хв",
 "<p>Subject questions з 1.4 на новій команді: <i>Who manages…? Who designs…?</i> Потім вона ставить вам ще одне питання.</p>",
 ["Now ask me about the team: Who…? What does … do?"],
 ul(["Відповідь — одне слово в полі; усно — повним реченням: <i>Oleh manages the company.</i>", "Її питання до вас: стежте, щоб у <i>Who…?</i> не було <i>does</i>."]), [],
 "<p>1 Oleh · 2 Iryna · 3 Sofiia · 4 Kraków</p>", "<p><i>*Who does manage…?</i> — типова помилка.</p>")))
S.append(("s3", "2A", step("s3", "2A · Лист Еви", "5 хв",
 "<p>Тригер ситуації: клієнтка пише «We want to meet you!». Розуміємо, хто вона, що їй треба і коли вона пропонує дзвінок.</p>",
 ["You have a new message from a client. Read it. What does she want?"],
 ul(["Читає сама, потім 5 питань.", "Запитайте: <i>Is it a good client for BrightCode? Why?</i>"]),
 ["What is Zdrowo?", "When is Ewa free?"],
 "<p>1 a start-up in Warsaw · 2 a mobile app · 3 a short video call · 4 30 minutes · 5 the project manager</p>", "")))
S.append(("s4", "2B", step("s4", "2B · Фрази з листа", "3 хв",
 "<p>Помічаємо готові фрази домовленості в тексті (лексичний підхід).</p>",
 ["Find these phrases in Ewa’s message."],
 ul(["Після Check — повторити кожну фразу вголос з інтонацією питання: <i>Are you free on Tuesday?↗</i>"]), [],
 "<p>1 We want to meet you! · 2 Are you free on Tuesday at 11:00? · 3 How about Thursday (morning)? · 4 Warsaw time</p>", "")))
S.append(("s5", "3A", step("s5", "3A · Календар і часові пояси", "7 хв",
 "<p>Реальна навичка віддаленої роботи: <b>Kyiv = Warsaw + 1 година</b>. Знайти час, коли обидві вільні.</p>",
 ["Look at your calendar. Ewa says Tuesday at 11 Warsaw time. Can you meet?", "What time is it in Kyiv?"],
 ul(["Намалюйте/покажіть: Warsaw 11:00 → Kyiv 12:00.", "Питання 3–4 — вона сама шукає вільний слот у четвер."]),
 ["What time is it now in Kyiv? And in Warsaw?", "Do you have calls with people in other countries?"],
 "<p>1 12:00 · 2 No — she has sprint planning · 3 Thursday at 11:00 Kyiv time · 4 10:00</p>",
 "<p>Четвер 12:00 Kyiv теж вільний — якщо назве його, це теж правильно усно (але це вже не «ранок» для Еви: 11:00 Warsaw — ок).</p>")))
S.append(("s6", "3B", step("s6", "3B · Чат і усна домовленість", "10 хв",
 "<p>Спершу письмовий чат (вибір фраз), потім те саме <b>усно</b>: ви — Ewa, пропонуєте інші дні.</p>",
 ["Now I am Ewa. I write to you. Answer me. Use your calendar."],
 "<p><b>Ваші репліки (Ewa):</b><br>• <i>Are you free on Wednesday at 10 Warsaw time?</i> (= 11:00 Kyiv → зайнята) → чекаємо <i>Sorry, I’m busy then. How about…?</i><br>"
 "• <i>How about Tuesday at 13:00 Warsaw time?</i> (= 14:00 Kyiv → вільна) → <i>That works for me!</i><br>• <i>Great. Can you send an invite?</i> → <i>Yes, I’ll send a Google Meet invite.</i></p>"
 "<p><b>Якщо вона…</b> плутає час → <i>Wait — 10 in Warsaw is what time in Kyiv?</i>; каже просто «yes» → <i>Say: That works for me.</i>; мовчить → покажіть на рамку з фразами.</p>",
 ["Do you prefer calls in the morning or in the afternoon?"],
 "<p>1 We want to meet you, too · 2 Sorry, I’m busy then · 3 How about · 4 That works for me · 5 send an invite · 6 Talk soon</p>", "")))
S.append(("s7", "4A", step("s7", "4A · Підготовка до дзвінка", "7 хв",
 "<p>Короткі відповіді-«шпаргалка» про себе й команду — повторення всього Unit 1.</p>",
 ["Before the call, let’s prepare. What do you do? What do you usually do every day?"],
 ul(["Можна про BrightCode або про її справжню роботу.", "Перевірте 3-тю особу (<i>She designs</i>) і Present Continuous для цього тижня (<i>I’m working on…</i>)."]), [], "", "")))
S.append(("s7b", "4B–4E", step("s7b", "4B–4E · Вирази з уроку в контексті → план дзвінка", "вдома + 5 хв перевірка",
 "<p>Вирази з уроку 7.12 (<i>meet / miss / set / agree on a deadline, hire ≠ fire, test new features, find bugs, plan a meeting, organize the work in my team, track tasks, It works / doesn’t work for me, team player</i>) — не окремими вправами, а <b>в одній історії</b>: Ева хоче демо раніше, і команда BrightCode обговорює це в Slack. "
 "4B — читає тред і відповідає на питання (розуміння через фрази, з тултипами) → 4C — шукає ці фрази в чаті вже без підказок (UA→EN) → 4D — сама стає Мариною: усі їй пишуть, вона обирає правильну відповідь (фраза + форма: ‑s, I’m) → 4E — план дзвінка.</p>",
 ["Big news: Ewa wants the demo on Friday! Read the team chat. What’s the problem?"],
 ul(["На уроці: попросіть переказати тред 3–4 реченнями: <i>Ewa wants… Andrii thinks we can miss… Kateryna will hire… I will…</i>", "У 4F (дзвінок) як Ева спитайте про новий дедлайн: <i>So, can you meet the deadline on Thursday?</i> → чекаємо <i>Yes, we agreed on Thursday. I track tasks every day.</i>"]),
 ["Do you often miss deadlines? What do you do then?"],
 "<p>4B: 1 Ewa wants the demo earlier · 2 They can miss the deadline · 3 hire a freelance QA · 4 set new deadlines and agree on a deadline with Ewa · 5 track tasks in Jira · 6 She’s off<br>"
 "4C: meet the deadline · miss the deadline · hire · set new deadlines · agree on a deadline · track tasks · doesn’t work for me · works for me<br>"
 "4D: у кожному — відповідь з правильною фразою і формою (it doesn’t work for me because… / That works for me / We agreed on a deadline / She tests… / I’m sure)</p>", "")))
S.append(("s8", "4F", step("s8", "4F · Відеодзвінок: веде Марина", "12 хв",
 "<p>Головна мовленнєва частина: перший дзвінок із клієнткою. <b>Марина веде дзвінок за своїм планом 4E</b>, ви — Ewa: відповідаєте і ставите прості уточнення.</p>",
 ["Hi, I’m Ewa from Zdrowo. Nice to meet you!"],
 "<p><b>Ваш сценарій (Ewa):</b><br>1 <i>Nice to meet you, Maryna. Thank you for your time.</i><br>2 <i>So, what do you do at BrightCode?</i><br>3 <i>What do you usually do every day?</i><br>"
 "4 <i>Who works in your team? Who designs the apps?</i><br>5 <i>What are you working on this week?</i><br>6 Відповідайте на її питання: <i>12 people work at Zdrowo. Our clients are offices in Warsaw. We need the app in March.</i><br>"
 "7 <i>So what are the next steps?</i> → чекаємо: <i>I send you our prices by Friday.</i></p>"
 "<p><b>Якщо вона…</b> не ставить вам питань → <i>Do you have any questions for me?</i>; відповідає одним словом → <i>Can you tell me more?</i></p>",
 ["How many people work at Zdrowo?", "When do you need the app?"], "", "<p>Наприкінці — 1–2 короткі нотатки в поле (видно в адмінці).</p>")))
S.append(("s9", "5", step("s9", "5 · Повідомлення після дзвінка", "5 хв / вдома",
 "<p>Follow-up на 40–60 слів: подяка → про що говорили → наступні кроки (що + коли) → Talk soon!</p>",
 ["After the call, we always write a short message. Let’s write to Ewa."],
 ul(["План з 4 пунктів є на сторінці; лічильник слів.", "Приклад відкривається кнопкою — після її власного тексту."]), [],
 "<p>Модель: Hi Ewa, Thank you for the call today. It was nice to meet you! We talked about the Zdrowo app and our team. Next steps: Iryna sends you some app designs on Monday, and I send you our prices by Friday. Talk soon! Maryna</p>", "")))

open(os.path.join(OUT, "1-5.html"), "w").write(pagef("1.5", "Business workshop: We want to meet you", BASE + "lesson.html", overview, S))
ip = os.path.join(OUT, "index.html")
s = open(ip).read()
if "1-5.html" not in s:
    s = s.replace("· Lesson · Homework · Extra</li></ul>", '· Lesson · Homework · Extra</li><li><a href="1-5.html">1.5 Business workshop: We want to meet you — BrightCode × Zdrowo, arranging a video call</a> · Lesson</li></ul>', 1)
    open(ip, "w").write(s)
print("ok", OUT)
