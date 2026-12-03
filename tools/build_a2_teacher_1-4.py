"""Business Partner A2 — Teacher's Book (Ukrainian). 1.4 Work skills: Talking about people and roles.
Usage: python3 build_a2_teacher_1-4.py OUTDIR [LESSON_BASE_URL]  -> OUTDIR/1-4.html (+ link in OUTDIR/index.html)
Same format as build_a2_teacher.py: сенс, як почати (фрази вчителя), як вести, додаткові питання, відповіді, на що звернути увагу.
"""
import sys, os, re
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
BASE = sys.argv[2] if len(sys.argv) > 2 else "../lessons/1-4/all/"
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

overview = ('<div class="bsec">1.4 Talking about people and roles · огляд</div>'
  + blk("aim", "До чого ведемо студентку", "<p>Наприкінці уроку студентка може <b>привітати нову людину, познайомити двох людей і розповісти, хто що робить у команді</b> (роль, відділ, менеджер, завдання). "
        "Soft skill: <b>добре знайомство</b> — не просто ім’я, а ім’я + роль + з чим ця людина допоможе. Граматика: <b>subject / object questions</b> (<i>Who manages…? / Which team does … manage?</i>).</p>"
        "<p>Для Марини (реально ≈ A1): говоримо короткими фразами, багато повторення за вами, табличка з фразами завжди відкрита. Помилки виправляємо після фрази, а не посередині.</p>")
  + blk("run", "План уроку (≈ 60 хв)", ul(["1 Lead-in — 7 хв", "2A–C Video 1.4.1 — 15 хв", "✦ Who? / ✦ Team — subject & object questions — 12 хв",
        "3A картка про себе — 5 хв", "3B–C рольова гра «Meet the team» — 15 хв", "Самооцінка + домашка — 3 хв"]))
  + blk("tgt", "Матеріали", ul(['<a href="%slesson.html" target="_blank">Lesson</a> · <a href="%sextra.html" target="_blank">Extra (Our team page)</a>' % (BASE, BASE),
        'Відео 1.4.1 (книжка): <a href="https://www.youtube.com/watch?v=T_7A4cKOslc" target="_blank">YouTube</a> — Maria (Sales Manager, Madrid) перший раз у лондонському офісі; Max знайомить її з Izabela (Office Manager), потім з Josie (Admin Assistant).'])))

S = []
S.append(("s1", "1", step("s1", "1 · Lead-in", "7 хв",
 "<p>Три міні-розмови: знайомство, питання про колегу з іншого офісу, питання про команду. Студентка бачить, як звучать <i>this is…, Nice to meet you, Do you know…?</i> ще до відео.</p>",
 ["Let’s look at three short conversations. They are mixed up. Can you put them in order?", "Who meets for the first time? Who talks about a colleague?"],
 ul(["Спочатку розмова 1 разом із вами (покажіть: <i>who speaks first?</i>), 2 і 3 — сама.", "Після Check прочитайте кожну розмову в ролях: ви — один, вона — другий; потім поміняйтесь.",
     "Картинки A–C описані словами — попросіть її сказати, де розмова: <i>They meet a visitor. They chat in the kitchen.</i>"]),
 ["Do you meet new people at work? Where — in the office or on Zoom?", "Do you know people in other offices / other cities?"],
 "<p>1: b – c – a (картинка A) · 2: d – a – c – b (B) · 3: b – c – a (C)</p>",
 "<p><i>Nice to meet you</i> → відповідь <i>Nice to meet you, <b>too</b></i>. Багато хто забуває <i>too</i>.</p>")))
S.append(("s2", "2A", step("s2", "2A · Video: gist", "5 хв",
 "<p>Перший перегляд — загальне розуміння: хто де і хто кого знає. Не зупиняємося на словах.</p>",
 ["Watch the video. Don’t worry about every word. Who are the people? Where are they?"],
 ul(["Перед переглядом прочитайте питання вголос разом, підкресліть ключові слова: <i>where, know</i>.", "Дивимося один раз повністю (≈3 хв). Субтитри — за потреби.",
     "Короткі відповіді: <i>Yes, they do / No, they don’t</i> — тренуємо разом."]),
 ["Who is Maria? Where does she work?", "Who is the Office Manager in London?"],
 "<p>1 in the London office · 2 No, they don’t · 3 Yes, she does · 4 No, she doesn’t</p>",
 "<p>Ключ складено за книжкою; якщо у відео почуєте інакше — скажіть, виправлю.</p>")))
S.append(("s3", "2B", step("s3", "2B · Video: one word", "5 хв",
 "<p>Детальне слухання: ключові фрази знайомства і розповіді про роботу. Саме ці фрази потім знадобляться у 3B.</p>",
 ["Now watch again. Write one word in each gap."],
 ul(["Перед переглядом нехай спробує вгадати слова (у рамці є підказка).", "Зупиняйте відео після кожної репліки (пауза → «What did you hear?»).",
     "Після Check — повторіть речення хором, особливо 1 і 2."]),
 ["What does Maria do at work?", "Who often visits the London office?"],
 "<p>1 this · from · 2 Which · work · 3 know · visits · 4 visit · sales · 5 presentation · update</p>",
 "<p>Ключ п. 5 (presentation / update) — найменш певний; звірте з відео. <i>She often <b>visits</b></i> — 3-тя особа -s.</p>")))
S.append(("s4", "2C", step("s4", "2C · Video: match", "5 хв",
 "<p>Пари «питання – відповідь» з відео. Це готовий скелет діалогу знайомства.</p>",
 ["Match the questions and the answers. Then we read the dialogue together."],
 ul(["Після Check — читаєте діалог у ролях: вона Maria, ви Josie; потім навпаки.", "Третій раз — закрийте відповіді (прокрутіть) і нехай відповідає з пам’яті."]),
 ["What do you do?", "Which department do you work in?", "Who manages your team?"],
 "<p>1 No, I don’t. · 2 Nice to meet you, Josie. · 3 I’m an Admin Assistant. · 4 I work in office facilities. · 5 Pietro Russo. Do you know Pietro? · 6 I’m a Sales Manager with the Madrid team.</p>",
 "<p><i>I’m <b>an</b> Admin Assistant / <b>a</b> Sales Manager</i> — артикль перед професією (українською його немає, часто пропускають).</p>")))
S.append(("s5", "✦ Who?", step("s5", "✦ Who can help me? · subject / object questions", "7 хв",
 "<p>Граматика уроку на IT-команді. <b>Subject question</b> — питаємо про людину, без <i>does</i>: <i>Who manages the team?</i> <b>Object question</b> — людину знаємо, питаємо про інше, з <i>does</i>: <i>Which team does Oleh manage?</i></p>",
 ["You are new in this team. You have a question. Who can help you?", "Look: Who manages the team? — Oleh. No ‘does’! But: Which team does Oleh manage?"],
 ul(["Покажіть на табличці два речення і поставте питання: «Ми знаємо, хто? Ні → Who + дієслово-s».", "Вправа — вибір із двох варіантів; після Check нехай прочитає всі 6 питань уголос.",
     "Українською можна пояснити: «Якщо Who — це той, хто робить дію, does не потрібен»."]),
 ["Who manages your team at work?", "Which team do you work in?"],
 "<p>1 Who manages · 2 does Oleh manage · 3 Who tests · 4 does Sofiia · 5 Who looks after · 6 does Andrii</p>",
 "<p>Типова помилка: <i>*Who does manage…?</i> і <i>*Which team Oleh manages?</i></p>")))
S.append(("s6", "✦ Team", step("s6", "✦ Team · хто що робить", "5 хв",
 "<p>Студентка відповідає на питання про команду, а потім <b>сама ставить питання вам</b> — це головне. Наприкінці — «проблема → хто допоможе».</p>",
 ["Now you ask me. Ask about the team: Who…? What does … do?", "My laptop is very slow. Who can help me?"],
 ul(["Ви відповідаєте повними реченнями: <i>Nazar looks after the servers.</i>", "Проблеми для неї: <i>I can’t open the app. / I need a new laptop. / I have a question about the design.</i> → <i>Ask Andrii / Kateryna / Iryna. He / She …</i>"]),
 ["Who do you ask when you have a problem with your computer?"],
 "<p>1 Iryna · 2 Kateryna · 3 the mobile team · 4 the servers · 5 Sofiia · 6 Oleh and Iryna</p>", "")))
S.append(("s7", "3A", step("s7", "3A · Картка про себе", "5 хв",
 "<p>Готуємо особисту інформацію для рольової гри. Можна про справжню роботу або вигадану IT-роль.</p>",
 ["Complete the card about you. Look at Miguel’s card first.", "What’s your job? Which team? What do you usually do?"],
 ul(["Спершу прочитайте картку Miguel разом.", "ACTIVITIES — 2 речення з Present Simple (1.1): <i>I work with… I usually… I sometimes…</i>", "Якщо не знає, як сказати свою роботу — дайте слово, вона записує."]),
 ["Do you travel for work?", "Who’s your manager?"], "", "<p>3-тя особа і <i>I work <b>with</b> / <b>in</b></i> — головні помилки.</p>")))
S.append(("s8", "3B", step("s8", "3B · Meet the team — рольова гра", "10 хв",
 "<p>Перший відеодзвінок з новою командою (замість візиту в інший офіс). У книжці три ролі; на уроці вдвох — <b>ви граєте A і C</b>, Марина — B (новенька).</p>",
 ["Let’s imagine: it’s your first video call with a new team. I am the team lead and the Office Manager. You are new."],
 "<p><b>Ваші репліки (A — team lead, C — Olena, Office Manager):</b></p>"
 "<p>A: <i>Hi everyone! Maryna, do you know Olena?</i> → вона: <i>No, I don’t.</i><br>"
 "A: <i>Maryna, this is Olena. She’s our Office Manager.</i> → вона: <i>Nice to meet you, Olena.</i><br>"
 "C: <i>Nice to meet you, too. Welcome to the team! What do you do, Maryna?</i> → <i>I’m a …</i><br>"
 "C: <i>Which department do you work in?</i> → <i>I work in …</i><br>C: <i>And who’s your manager?</i> → <i>…</i><br>C: <i>What do you usually do?</i> → <i>I usually … I work with …</i></p>"
 "<p><b>Якщо вона…</b><br>• мовчить → дайте початок: <i>I’m a pro…</i> / покажіть на картку 3A.<br>"
 "• каже лише слово (<i>«Sales»</i>) → <i>Ah, you work in Sales? Say the full sentence: I work in…</i><br>"
 "• забула <i>too</i> → повторіть з наголосом: <i>Nice to meet you, TOO!</i><br>"
 "• питає вас у відповідь (<i>And you?</i>) → чудово, відповідайте: <i>I’m the Office Manager. I look after the office.</i></p>",
 ["Who do you work with every day?", "What do you like about your team?"],
 "<p>Приклад діалогу — кнопка <i>Show an example</i> на сторінці 3B.</p>",
 "<p>Спершу усно, потім (за бажанням) записати діалог у поле — його видно в адмінці.</p>")))
S.append(("s9", "3C", step("s9", "3C · Міняємось ролями", "5 хв",
 "<p>Тепер Марина — team lead: вона знайомить вас з «Andrii, a new developer» і ставить питання. Тренуємо активну роль: <i>…, this is … / What do you do? / Which team…? / Who’s your manager?</i></p>",
 ["Now you are the team lead. Introduce me to Andrii. Then ask Andrii three questions."],
 ul(["Ви граєте Andrii: <i>I’m a back-end developer. I work in the mobile team. My manager is Oleh. I work on the payment system.</i>", "★ Раунд 3 — її справжня команда: <i>Who manages…? What does … do?</i>",
     "Наприкінці — самооцінка 0–5 на сторінці."]), [],
 "", "<p>Похваліть за повні питання з <i>do</i>: <i>Which team <b>do</b> you work in?</i></p>")))
S.append(("s10", "HW", step("s10", "Homework · Extra", "",
 "<p><b>Домашка</b> (після вашого «публікуй»): текст — повідомлення тімліда в Slack, що знайомить команду з новою колегою Анною. Слова уроку + soft skill «добре знайомство». "
 "<b>Extra</b> — Our team page: читання, питання (does / без does), коротке письмо про себе і колегу.</p>",
 ["For homework, read Oleh’s message in Slack. Learn the phrases and write your own introduction."],
 ul(["Закриті завдання перевіряються автоматично (без показу відповіді); письмо (7) прокоментуйте в адмінці.", "Голосове (★8) — у Telegram."]), [],
 "<p><b>Домашка:</b> 2A Oleh introduces a new colleague · 2B 1 F · 2 T · 3 F · 4 T · 5 T · 6 F · 4: manage a team · test new features · find bugs · design the app screens · help new employees · visit clients · work in HR · "
 "5: 1 Who · 2 does · 3 works · 4 Nice to meet you, too! · 5 What do you do · 6 helps · 6A: перший варіант у кожному.<br>"
 "<b>Extra:</b> 1: 1 F · 2 T · 3 T · 4 F · 5 T · 2: 1 manages · 2 does · 3 tests · 4 does · 5 hires</p>")))

open(os.path.join(OUT, "1-4.html"), "w").write(pagef("1.4", "Talking about people and roles", BASE + "lesson.html", overview, S))
ip = os.path.join(OUT, "index.html")
if os.path.exists(ip):
    s = open(ip).read()
    if "1-4.html" not in s:
        u1 = blk("aim", "Unit 1 Working day", ul(['<a href="1-3.html">1.3 A survey</a>', '<a href="1-4.html">1.4 Talking about people and roles — video 1.4.1, Meet the team, subject / object questions</a> · Lesson · Homework · Extra']))
        i = s.index('<div class="blk aim">'); s = s[:i] + u1 + s[i:]
        open(ip, "w").write(s)
print("ok", OUT)
