"""Business Partner A2 — Teacher's Book (Ukrainian). 7.5 Business workshop: The big contract (Unit 7 review + online pitch).
Usage: python3 build_a2_teacher_7-4.py OUTDIR [LESSON_BASE_URL]  -> OUTDIR/7-5.html
"""
import sys, os
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
BASE = sys.argv[2] if len(sys.argv) > 2 else "../lessons/7-5/all/"
ACC, ACC2, DARK, GR2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_b1_teacher.py")).read()
src = src[src.index("def ul("):src.index("TPL = TPL.replace")]
ns = {}; exec(src, ns)
TPL = ns["TPL"].replace("студентці", "студенту").replace("#f2a66e", GR2).replace("ACC2", ACC2).replace("ACC", ACC).replace("DARK", DARK)
ul, blk, step = ns["ul"], ns["blk"], ns["step"]
def pagef(num, title, url, overview, steps):
    nav = '<button data-s="s0" class="on">Огляд</button>' + "".join('<button data-s="%s">%s</button>' % (sid, lab) for sid, lab, _ in steps)
    body = '<section id="s0" class="sec on">%s</section>' % overview + "".join(h for _, _, h in steps)
    return TPL.replace("__NUM__", num).replace("__TITLE__", title).replace("__URL__", url).replace("__NAV__", nav).replace("__BODY__", body)
def resc(rows): return "<p><b>🆘 Якщо він не знає, що сказати, або каже неправильно</b></p>" + tbl([["<b>Якщо він…</b>", "<b>…ви кажете / питаєте</b>"]] + rows)
def tbl(rows): return '<table class="tt">' + "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows) + "</table>"
overview = (
 blk("big", "Сенс уроку", "<p>Це <b>повторення всього Unit 7</b> в одній реальній ситуації. Книжковий воркшоп 7.5 «The big contract» (виставка + презентація) ми робимо онлайн: "
     "IT-студія Павла <b>BrightCode</b> бореться за контракт з <b>GreenBox</b> (онлайн-доставка продуктів) проти двох конкурентів. Павло порівнює три пропозиції і презентує свою за 5 хвилин, а ви граєте клієнтку.</p>"
     "<p><b>Що повторюємо:</b> 7.1 порівняння (<i>cheaper than, faster than</i>) · 7.2 fees (<i>the fee includes, additional / monthly / hidden fee, early termination fee, the small print</i>) · "
     "7.3 superlatives і критерії вибору провайдера (<i>the fastest, the best value for money, satisfied customers</i>) · 7.4 фрази презентації.</p>"
     "<p><b>Куди ведемо:</b> Павло не читає текст, а <b>сам будує мову</b>: під кожним слайдом є завдання і підказка «Compare: …». Сценарію немає, є кнопка 💡 Example, якщо він застряг. "
     "Ви відмічаєте в чек-листі під слайдами слова, які він вжив, а сірі слова він використовує на етапі запитань.</p>") +
 blk("say", "🎬 Як почати урок: ваш скрипт (англійською)", "<p><i>Hi Pavlo! How are you? How was your weekend?</i></p>"
     "<p><i>Last lesson you learnt how to give a presentation. Today you're going to use it in a real situation. It's the last lesson of Unit 7, so we'll also review all the words from the unit: fees, providers, comparing.</i></p>"
     "<p><i>Here's the situation: you work for BrightCode, an IT studio. A big client, GreenBox, wants a new app. Three companies want this contract — you and two competitors. "
     "At the end of the lesson you'll give a five-minute online presentation, and I'll be the client. Your goal is to win the contract!</i></p>"
     "<p><i>Our plan for today: first, we'll remember the phrases for presentations. Then we'll review the words from Unit 7. After that, we'll look at the three offers and prepare. Finally — your presentation and my questions. Ready?</i></p>"
     "<p>👉 Нехай Павло повторить план своїми словами: <i>So, what are we going to do today?</i> Це вже перша мініпрезентація.</p>") +
 blk("run", "Тайминг (60 хв)", tbl([["<b>Крок</b>", "<b>Що</b>", "<b>Час</b>"], ["1A–1B", "Фрази презентації (Speaking box книги) + мова порівняння; вправа «яку фразу сказати»", "10 хв"],
     ["2", "Слова Unit 7: лист від клієнтки, 12 пропусків + коротка розмова", "8 хв"], ["3A–3B", "Кейс і таблиця трьох пропозицій, підготовка: порівнюємо", "12 хв"],
     ["4", "Презентація онлайн (слайди із завданнями) — 5 хв + швидкий фідбек", "12 хв"], ["5", "Q&A: ви — клієнтка Olena, тиснете запитаннями", "10 хв"], ["—", "Підсумок, сірі слова, самооцінка, домашка", "8 хв"]])) +
 blk("tgt", "Матеріали", ul(["Урок: <a href='%slesson.html' target='_blank'>lesson.html</a> (7 екранів)" % BASE, "Слайди: <a href='%spresent.html' target='_blank'>present.html</a>. Павло шерить екран із цією сторінкою. Під слайдом: завдання, Compare, слова, 💡 Example. Нижче — ваш чек-лист слів Unit 7 і список запитань Q&A.",
                         "Компанії вигадані: BrightCode (Павло), GreenBox (клієнт), AppNova (дешево на папері, приховані платежі), WebGiant (найбільший, найдорожчий, найповільніший)."])) +
 blk("tgt", "⏳ Якщо залишається час (щоб розтягнути на 60 хв)", ul([
   "<b>Друга спроба (5–7 хв):</b> після фідбеку Павло ще раз презентує слайди 5–8, але вже без 💡 Example і обов’язково з 3 сірими словами з чек-листа.",
   "<b>Конкурент (5–7 хв):</b> поміняйтесь ролями. Павло тепер AppNova і має переконати, що AppNova краща: <i>We are the cheapest… We are a young and flexible company…</i> Ви — Olena — питаєте про приховані платежі.",
   "<b>Elevator pitch (3 хв):</b> <i>The client has only 30 seconds. Why BrightCode? Go!</i> — три superlatives за 30 секунд.",
   "<b>Його реальна компанія (5–10 хв):</b> <i>Now tell me about your real company the same way: what do you provide, what is your best argument, what is your weak point?</i>",
   "<b>Рішення клієнта (3 хв):</b> ви оголошуєте рішення: <i>We’ve decided to choose… because…</i> — хай Павло відповість: подякує або спитає, що покращити.",
   "<b>Домашка-розминка (якщо зовсім рано):</b> разом почніть рекомендацію в Slack: <i>Hi team, I recommend … because …</i>"])) +
 blk("aim", "📝 Тест Unit 7: ключі (сторінка test.html поруч з уроком 7.5)", "<p>Тест книги BP A2 Unit 7, адаптований під наш IT-контекст: та сама структура і бали (Language 30 · Listening 10 · Writing 10 = 50). Аудіо записане заново (Piper).</p>"
     "<p><b>Тест:</b> студент усе вписує сам (без варіантів, крім 5 і 7), Check є, але одна спроба: після перевірки відповіді блокуються (Try again немає, блок зберігається і після перезавантаження). Варіанти написання (з/без the, €/euros) приймаються.</p>"
     "<p><b>1</b> design · weight · value for money · user experience · security features &nbsp; <b>2</b> monthly fee · cancellation fee · fixed fee · booking fee · hidden fee &nbsp; "
     "<b>3</b> 1 ByteBook, bigger · 2 Nova Air, thinner · 3 worse · 4 Nova Air, lighter · 5 cheaper, more secure (в адмінці 9 полів; рахуйте 1 бал за речення = 5) &nbsp; "
     "<b>4</b> the worst · the easiest · the most expensive · the biggest · the most reliable · the best (6 полів → на 5 балів) &nbsp; "
     "<b>5</b> I’m · aim of · I’ll explain · First · Then · Finally · provider · based · range · offices (дистрактори: purpose, I explain, I, Last, provide, base) &nbsp; "
     "<b>6</b> €1,200 (не 1,000) · weekend work (не evenings) · month (не three months) · €200 · remote support (не hardware) &nbsp; <b>7</b> F · T · F · T · F</p>"
     "<p><b>Частина 2 — з уроку 30.11 (презентації):</b> <b>9</b> attending · briefly · shortly · hard · hardly · complete · Let me · its &nbsp; <b>10</b> allows · includes · submitting · I’m not · at / during · develop &nbsp; <b>11</b> Who is the app designed for? · What is your presentation about? · Who did you work with? · What does the report include? &nbsp; <b>12 Speaking (10):</b> голосове в Telegram 2–3 хв: структура (2) · фрази презентації (2) · слова Unit 7 (2) · it + -s і точність (2) · плавність, без читання (2). Разом: книга 50 + урок 18 + speaking 10 = 78.</p>"
     "<p><b>8 Writing (10):</b> зміст — порівняв усі 5 критеріїв (3) · comparatives/superlatives (3) · лексика Unit 7 (2) · структура: привітання → результати → висновок/рекомендація (2). Зразок: <i>Hi Olena, here are the results of our customer service survey. "
     "We are the most reliable company, and we answer messages faster than AppNova and WebGiant. We are also better at problem solving. However, our staff are less friendly than AppNova’s, "
     "and WebGiant offers the best prices and discounts. I recommend training our support team and thinking about discounts for regular clients. Best, Pavlo</i></p>") +
 blk("big", "🏁 Що далі: закриваємо Unit 7", "<p>Після цього уроку юніт закривається тестом Unit 7 (fees · providers · comparatives/superlatives · фрази презентації). "
     "Тест робимо інтерактивним на сайті Павла, з автоматичною перевіркою і балами в адмінці. Скажіть Павлу: <i>Next time you’ll do a short test on Unit 7 — review the words in the vocabulary trainer.</i></p>"))
S = []
S.append(("s1", "1A Фрази", step("s1", "1A · Phrases for presenting", "5 хв",
 "<p>Спершу знайомимося з фразами, які будуть потрібні: Speaking box книги <i>Presenting</i> (7.4) + мова порівняння з 7.1–7.3. Павло слухає 🔊 і повторює.</p>",
 ["Today you’re going to give a presentation to win a big contract.", "First, let’s look at the phrases. Listen and repeat.", "Which phrases do you remember from last lesson?"],
 ul(["Ідіть блоками: Starting → Aim and plan → Main part → Online → Ending.", "Перевірка розуміння: <i>When do you say «Let’s move on to…»? What’s the Ukrainian for it?</i>", "Після кожного блоку питайте: <i>When do you say this? At the start or at the end?</i>", "Блок Comparing: попросіть одразу скласти 1 речення про реальні компанії (Kyivstar vs lifecell, Zoom vs Meet)."]) + resc([["каже <i>more cheaper</i>, <i>more fast</i>", "<i>Cheap — cheaper. Fast — …?</i> (чекайте <i>faster</i>). Короткий прикметник → -er, довге → more."], ["каже <i>the most fast</i>, <i>the most cheap</i>", "<i>Short words: the cheapest, the fastest. Long words: the most expensive, the most reliable.</i>"], ["не може придумати речення", "<i>Which is cheaper: Netflix or YouTube Premium? Which mobile operator is the best in Ukraine?</i>"], ["читає фрази без розуміння", "<i>Say it without looking. Now say it to me like I’m a client.</i>"]]),
 ["What’s the difference between <i>cheaper</i> and <i>the cheapest</i>?", "How do you start a presentation in Ukrainian? And in English?"], "<p>Ключа немає — це введення.</p>")))
S.append(("s2", "1B", step("s2", "1B · Which phrase?", "5 хв",
 "<p>Перевіряємо, чи Павло знає функцію кожної фрази. Після вибору він каже фразу з кінцем про свою компанію.</p>",
 ["Which phrase do you use when you want to change the topic?", "Now finish the phrase about your company."],
 ul(["Студент обирає з випадного списку, натискає Check.", "Друге коло — усно: <i>We’re based in … We provide a range of …</i> про свою реальну роботу."]) + resc([["обрав не ту фразу", "<i>Imagine you are at the start / at the end. What do you say first?</i>"], ["<i>We based in …</i>", "<i>We ARE based in … — We’re based in Kyiv.</i>"], ["<i>We provide a range of service</i>", "<i>a range of serviceS — many things, so plural.</i>"], ["не знає, що сказати про свою компанію", "<i>Where is your company? What does it do? How many people work there?</i> — потім: <i>Now say it with the phrases.</i>"]]), [],
 "<p>1 Thank you for attending this presentation. · 2 The aim of today’s presentation is to … · 3 Let’s move on to … · 4 As you can see on this slide, … · 5 We’re based in … · 6 Does anyone have any questions? · 7 We provide a range of … · 8 We offer the best value for money. · 9 There’s an additional fee for … · 10 So, let’s start with …</p>")))
S.append(("s3", "2 Слова", step("s3", "2 · Unit 7 words: the client’s email", "8 хв",
 "<p>Лист від клієнтки Olena — це і повторення слів 7.2–7.4, і вхід у кейс. Слова в рамці навмисно не в порядку словника.</p>",
 ["You got an email from the client. Read it and choose the missing words.", "Which words are from 7.2? Which are from 7.3?"],
 ul(["Після Check: <i>What is an early termination fee? What is the small print?</i> — нехай пояснить англійською простими словами.", "Розмова в кінці екрана: що важливо для його компанії при виборі провайдера."]) + resc([["не пам’ятає <i>small print / termination fee</i>", "<i>What’s the small print? The text in very small letters at the end of a contract. Have you ever read it?</i>"], ["плутає <i>fee</i> і <i>price</i>", "<i>A fee is money you pay for a service: a monthly fee for Netflix, a booking fee for tickets.</i>"], ["відповідає одним словом", "<i>Full sentence, please: For us, … is the most important because …</i>"], ["немає ідей для розмови", "<i>What do you pay for every month? Do you know about any hidden fees in your subscriptions?</i>"]]),
 ["Have you ever paid a hidden fee?", "Do you read the small print?"],
 "<p>additional · small print · fee · monthly · termination · provider · value · coverage · payment · trial · aim · attending</p>")))
S.append(("s4", "3A Кейс", step("s4", "3A · The case", "4 хв",
 "<p>Павло розуміє ситуацію і таблицю. Важливо, щоб він побачив пастку: AppNova дешева лише на папері.</p>",
 ["You are Pavlo from BrightCode. GreenBox wants an app, an online shop and a payment system.", "Look at the table. What do you notice?"],
 ul(["Читає вголос кейс, ви перепитуєте деталі: <i>What’s their budget? When do they need it?</i>", "Не підказуйте про приховані платежі — нехай знайде сам на 3B."]) + resc([["не розуміє таблицю", "<i>Let’s read one line together. BrightCode: €38,000. AppNova? WebGiant?</i>"], ["не розуміє, хто він", "<i>You are Pavlo from BrightCode. GreenBox is your client. AppNova and WebGiant are your competitors.</i>"]]),
 ["Which company would you choose if you were GreenBox?"], "<p>Бюджет ~€40,000 · перша версія за 10 тижнів (до весняного розпродажу).</p>")))
S.append(("s5", "3B Порівняння", step("s5", "3B · Prepare: compare", "8 хв",
 "<p>Підготовка аргументів. Тут уся граматика юніту: comparatives + superlatives + fees.</p>",
 ["Let’s compare the offers. Which company looks the cheapest?", "Is it really the cheapest? Let’s count."],
 ul(["Порахуйте разом AppNova за рік: 29,000 + 6,000 + 900×12 = <b>€45,800</b>.", "Вимагайте повні речення: <i>AppNova is cheaper than BrightCode, but …</i>", "Пункт 5 (слабке місце) — найважливіший для Q&A: <i>We aren’t the biggest, but …</i>"]) + resc([["каже «AppNova is the cheapest» і все", "<i>Look at the payment system and support. How much does AppNova really cost in a year?</i> — рахуйте разом."], ["не бачить проблему WebGiant", "<i>When does GreenBox need the app? How many weeks does WebGiant need?</i>"], ["не може назвати аргументи", "<i>What is BrightCode the best at? Price? Speed? Customers?</i>"], ["пише фрагменти, без речень", "<i>Say it as a sentence: We are … than … / We are the … .</i>"]]),
 ["Is the biggest company always the best?", "What is more important for GreenBox: price or speed?"],
 "<p>Див. кнопку Show possible answers на екрані: AppNova €45,800 за перший рік; BrightCode найшвидша (8 тижнів); WebGiant не встигне (16 тижнів); аргументи — best value for money, the fastest, the most satisfied customers.</p>")))
S.append(("s6", "4 Презентація", step("s6", "4 · The presentation (5 min)", "12 хв",
 "<p>Павло шерить екран (present.html) і веде 9 слайдів. Сценарію немає: під кожним слайдом — завдання, що порівняти, які слова вжити. Ви слухаєте як клієнтка і ведете чек-лист.</p>",
 ["Please share your screen. Can I see your slides?", "You have five minutes. I’m Olena from GreenBox. Go ahead!"],
 ul(["<b>Ваша роль:</b> Olena Bondar, Head of Digital у GreenBox. Під час презентації <b>не перебивайте</b> — лише кивайте, нотуйте помилки.",
     "Клікайте слова в чек-листі під слайдами, коли Павло їх вживає. Лічильник покаже, скільки слів юніту прозвучало.",
     "Якщо Павло мовчить понад 10 секунд — скажіть: <i>Click 💡 Example, read it, then say it in your own words.</i>",
     "Після презентації — 2 хв фідбеку: 2 речі добре, 1 виправити (найчастіше: <i>more cheaper</i>, <i>the most fast</i>, <i>include</i> без -s)."]) + resc([["мовчить на слайді", "<i>Read the task under the slide. What does it ask you to do?</i> → потім <i>Click 💡 Example, read it, close it, say it your way.</i>"], ["читає Example дослівно", "Нехай після презентації повторить цей слайд <b>без</b> Example."], ["забуває переходи", "Покажіть жестом «далі» і скажіть одними губами: <i>Let’s move on…</i>"], ["закінчив за 2 хвилини", "<i>Great! Now go back to slide 6 and tell me more about the hidden fees.</i>"], ["говорить 10 хвилин", "<i>Sorry, Pavlo, we have one minute left.</i> — реальна ситуація, хай закругляється фразою <i>So, that’s the end…</i>"]]),
 ["Which slide was the easiest? Which was the most difficult?"],
 tbl([["<b>Слайд</b>", "<b>Що має прозвучати (орієнтир)</b>"], ["1 Title", "Good morning, everyone. My name is Pavlo, I’m a project manager at BrightCode. Thank you for attending."],
      ["2 Agenda", "The aim of today’s presentation is to … First … Then … Finally, a question and answer session."],
      ["3 About us", "We’re based in Kyiv … We aren’t the biggest provider, but we have more experience than AppNova."],
      ["4 Services", "Let’s move on to … We provide a range of e-commerce services … payment system … secure database."],
      ["5 Price", "As you can see, AppNova looks the cheapest, WebGiant is the most expensive. Our fee is fixed."],
      ["6 What’s included", "Our fee includes … AppNova charges an additional fee … a monthly fee … the small print … early termination fee → best value for money."],
      ["7 Speed & quality", "We are the fastest … AppNova is slower … WebGiant can’t finish before the sale … the most satisfied customers."],
      ["8 Why us", "the best value for money · the fastest · the most satisfied customers · guarantee"], ["9 End", "That’s the end of my presentation. Thank you for listening. Any questions?"]]))))
QAT = [("Why should we pay more than AppNova’s price?", "Our fee includes the payment system and support. AppNova has additional fees, so in the first year they are more expensive.", "«Because we are better» без цифр", "<i>Better how? Show me the numbers.</i>"),
       ("WebGiant is the biggest provider in Europe. Why are you better?", "They are the biggest, but we are faster and cheaper. They can’t finish before the sale.", "погоджується, що WebGiant кращі", "<i>So maybe we should choose them?</i> — дайте шанс виправитись"),
       ("What does your fee include exactly?", "The fee includes design, the app, the online shop, the payment system and six months of support.", "забуває support або payment system", "<i>And support? Do we pay extra for support?</i>"),
       ("Are there any hidden fees?", "No, there are no hidden fees. It’s a fixed fee.", "«No» і все", "<i>What about after six months? How much is support then?</i> (хай імпровізує: a monthly fee of …)"),
       ("What happens if you are late?", "We give a guarantee: if we are late, support is free for one more year.", "не знає", "підкажіть слово <i>guarantee</i> з 7.2"),
       ("Can we cancel the contract?", "Yes, you can cancel for free in the first 14 days. There is no cancellation fee.", "«Yes» без деталей", "<i>Is there a cancellation fee? What about AppNova?</i>"),
       ("Can you give us a free trial or a discount?", "We can give you a free trial of the AI chat assistant for two weeks.", "одразу дає знижку 30%", "<i>Wow, why was the price so high then?</i> 😄 — урок переговорів"),
       ("Who will be our contact person?", "I will be your contact person. I’ll send you the details in an email.", "—", "Завершіть: <i>Thank you, Pavlo. We’ll let you know on Monday.</i>")]
S.append(("s7", "5 Q&A", step("s7", "5 · Question and answer session — ви клієнтка", "10 хв",
 "<p>Найживіша частина: ви тиснете як справжній клієнт, Павло захищає пропозицію. Мета — щоб він використав <b>сірі слова</b> з чек-листа.</p>",
 ["Thank you, Pavlo. I have some questions.", "Let’s start with the price."],
 ul(["Ставте запитання по одному (список є і в уроці, і під слайдами). Не ставте всі 8 — оберіть 5–6, залежно від часу.",
     "Перед запитанням подивіться на чек-лист: якщо сіре <i>hidden fee</i> — питайте №4; сіре <i>guarantee</i> — №5.",
     "Тримайте роль: будьте ввічливо-скептичною. Посміхайтесь, але не погоджуйтесь одразу."]) +
 "<p><b>Якщо він каже X → ви кажете Y</b></p>" + tbl([["<b>Ви питаєте</b>", "<b>Хороша відповідь</b>", "<b>Якщо він…</b>", "<b>…ви кажете</b>"]] + [[a, b, c, d] for a, b, c, d in QAT]),
 ["Which question was the most difficult for you?"], "<p>Наприкінці: Павло записує найкращу відповідь на найважче запитання (поле на екрані), самооцінка, Send to my teacher.</p>")))
open(os.path.join(OUT, "7-5.html"), "w").write(pagef("7.5", "Business workshop: The big contract", BASE + "lesson.html", overview, S).replace("студентці", "студенту"))
print("ok", OUT)
