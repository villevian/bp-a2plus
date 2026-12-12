"""Business Partner A2 — Teacher's Book (Ukrainian). 1.5 Business workshop — частина 2 (12.12): Марина веде дзвінок з Евою. Повний сценарій уроку.
Usage: python3 build_a2_teacher_1-4.py OUTDIR [LESSON_BASE_URL]  -> OUTDIR/2-1.html (+ link in OUTDIR/index.html)
Same format as build_a2_teacher.py: сенс, як почати (фрази вчителя), як вести, додаткові питання, відповіді, на що звернути увагу.
"""
import sys, os, re
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
BASE = sys.argv[2] if len(sys.argv) > 2 else "../lessons/2-1/all/"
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



overview = ('<div class="bsec">2.1 Orders and deliveries · 60 хв · повний сценарій</div>'
  + blk("aim", "До чого ведемо", "<p>Наприкінці уроку Марина може <b>говорити про замовлення, доставки і кількість</b>: <i>How many laptops do you need? We don’t have much time. We sell a lot of laptops.</i> "
        "Граматика: злічувані / незлічувані (a / an / some / any / much / many / a lot of). Soft skill: <b>точно уточнити замовлення</b> — скільки, що саме, до коли.</p>"
        "<p>Наскрізна історія Unit 2: <b>BrightCode замовляє техніку в TechBox</b> для нових людей. Марина — PM.</p>")
  + blk("run", "План (60 хв)", ul(["0 Привітання + що сьогодні і навіщо — 4 хв", "1 Lead-in — 4 хв", "2A–B слова — 7 хв", "3 Reading: склад TechBox — 6 хв", "4A–B граматика — 9 хв",
        "5 a / an / some — 4 хв", "6 many / much + відповіді — 6 хв", "7A–C Listening — 10 хв", "8A–B Task: замовлення для нових людей — 9 хв", "Підсумок — 1 хв"]))
  + blk("tgt", "Аудіо", "<p>7A–C — аудіо 2-1-1.mp3 (Google AI Studio, сценарій у <a href='../lessons/2-1/audio/2-1-1-script.md'>2-1-1-script.md</a>). Поки файлу немає — прочитайте текст сценарію самі в ролі Olha.</p>"))

S = []
S.append(("s0", "0 Hi", step("s0", "0 · Привітання і мета", "4 хв", "<p>Small talk + пояснюємо, куди йде урок.</p>",
 ["Hi Maryna! How was your weekend? Did you order anything online?", "Today we start Unit 2 — Doing business. Your company BrightCode needs new laptops for new people. You order them from a company called TechBox.",
  "Today you learn to talk about orders, deliveries and quantities: How many? How much? A lot of… Why? Because PMs order things and ask about quantities all the time."],
 "<p>Очікуємо: <i>I ordered … from Rozetka / Nova Poshta.</i> Минулий час — <i>ordered</i>.</p>", [], "", "")))
S.append(("s1", "1", step("s1", "1 · Lead-in", "4 хв", "<p>Особистий досвід онлайн-замовлень → активуємо order / delivery.</p>",
 ["Do you order things for work online? Which apps or websites?", "How often do you get deliveries?", "What do you usually order?"],
 "<p>Очікуємо: <i>I order … from Rozetka. I usually get a delivery every week.</i></p>", ["Did you have a problem with a delivery? What happened?"], "", "")))
S.append(("s2", "2A–B", step("s2", "2A–B · Слова: order / deliver / supplier", "7 хв", "<p>Одне слово — дієслово і іменник (<i>order</i>), пара deliver / delivery.</p>",
 ["Read about TechBox. Is ‘delivers’ a verb or a noun? And ‘order’ — number 2 and number 3?"],
 ul(["Після 2A покажіть: <i>to order</i> (дія) / <i>an order</i> (річ); <i>to deliver / a delivery</i>.", "2B вона пише сама; після Check — читає речення вголос."]),
 ["Who is your supplier at work?", "How many deliveries do you get a week?"],
 "<p>2A: 1 verb · 2 verb · 3 noun · 4 noun · 5 verb · 6 noun<br>2B: 1 order · 2 delivers · 3 deliveries · 4 supplier · 5 order</p>", "<p>3-тя особа: <i>TechBox deliver<b>s</b></i>.</p>")))
S.append(("s3", "3", step("s3", "3 · Reading: склад TechBox", "6 хв", "<p>Читання на загальне розуміння; у тексті жирним — злічувані й незлічувані (для 4A).</p>",
 ["Read about the TechBox warehouse. Match the questions a–d with the paragraphs. You have 3 minutes."],
 ul(["Читає мовчки, потім Check.", "Питання на розуміння усно: <i>How many people work there? What’s their top product? What do start-ups order?</i>"]),
 ["Do you work with a warehouse or a supplier?"],
 "<p>1 b · 2 d · 3 a · 4 c<br>Усно: sixty workers and twelve drivers · laptops · a laptop and some headphones for every new employee</p>", "")))
S.append(("s4", "4A–B", step("s4", "4A–B · Злічувані / незлічувані", "9 хв", "<p>Граматика уроку. Ключ: <b>equipment, software, information, money, time</b> — незлічувані (без a/an, без -s).</p>",
 ["Can you count laptops? One laptop, two laptops — yes! Can you count software? One software, two softwares? — No!", "So: How many laptops? But: How much software?"],
 ul(["Табличка з граматикою — прочитайте разом приклади.", "4A — вона ставить C / U; 4B — пише сама.", "Після 4B — швидке усне: ви кажете слово, вона — <i>How many…? / How much…?</i>: money, monitors, time, cables, equipment, emails."]),
 [], "<p>4A: time U · order C · warehouse C · software U · laptops C · headphones C · companies C · equipment U<br>4B: 1 a lot of · 2 any / many · 3 a lot of · 4 much · 5 much · 6 many</p>",
 "<p>Типові помилки: <i>*softwares, *equipments, *an information</i>; <i>much</i> у стверджувальних реченнях — краще <i>a lot of</i>.</p>")))
S.append(("s5", "5", step("s5", "5 · a / an / some", "4 хв", "<p>a / an — одна річ; an перед голосним <b>звуком</b> (an hour, an email); some — кілька або незлічуване.</p>",
 ["One mouse — a mouse. One hour — an hour, because we say /aʊə/. Two or more cables — some cables."],
 ul(["Після Check — нехай пояснить, чому <i>an hour</i>."]), [], "<p>1 an · some · 2 a · some · 3 an · some · 4 an · a</p>", "")))
S.append(("s6", "6", step("s6", "6 · How many / How much + відповіді", "6 хв", "<p>Питання про кількість + природні короткі відповіді (<i>Not many. A lot. About…</i>).</p>",
 ["Complete the questions with many or much. Then find the answer."],
 ul(["Після Check — ви ставите їй ці питання, вона відповідає про себе (це підготовка до 8A)."]), [],
 "<p>1 many → Not many… · 2 much → A lot. About 2,000 euros · 3 many → On some days… · 4 much → Not much… · 5 much → A lot! · 6 many → About forty…</p>", "")))
S.append(("s7", "7A–C", step("s7", "7A–C · Listening: TechBox", "10 хв", "<p>Аудіо замість відео з книжки: інтерв’ю з Olha (Warehouse Manager). Числа і факти про компанію.</p>",
 ["Listen to the start. What does TechBox do?", "Now listen to everything and write the numbers.", "Listen again and choose the correct option."],
 ul(["7A — перші 20 секунд.", "7B — повністю; дайте ще раз, якщо треба.", "7C — третій раз. Якщо аудіо ще немає — читаєте текст Olha самі (сценарій за посиланням в огляді)."]),
 ["Which number was difficult?"],
 "<p>7A It sells and delivers equipment to IT companies.<br>7B: 1 200 · 2 60 · 3 3,000 · 4 500 · 5 15 · 6 400 · 7 150<br>7C: 1 Warehouse Manager · 2 Lviv · 3 laptops · 4 don’t sell many · 5 local · 6 suppliers · 7 evening · 8 start-ups</p>",
 "<p>Вимова чисел: <i>fifteen / fifty, three thousand, a hundred and fifty</i>.</p>")))
S.append(("s8", "8A–B", step("s8", "8A–B · Task: замовлення для нових людей", "9 хв", "<p>Вільне говоріння: питання про кількість у реальній ситуації PM. Вона питає, ви — TechBox.</p>",
 ["8A: Ask me the questions from Exercise 6. Then I ask you.", "8B: New people start at BrightCode next month — two developers, a designer and a QA. Call TechBox and make your order. I’m TechBox."],
 "<p><b>Ваші відповіді (TechBox):</b> <i>We have a lot of laptops. · Sorry, we don’t have any 27-inch monitors, only 24-inch. · We have some headphones — about ten. · We don’t have many docking stations — only three. · A laptop is 1,200 euros. · We can deliver on Monday.</i></p>"
 "<p>Чекаємо від неї: <i>How many laptops do you have? Do you have any monitors? How much is a laptop? Can you deliver by Monday?</i> → вона записує список замовлення.</p>",
 [], "", "<p>Головне: <i>How many</i> vs <i>How much</i>, <i>any</i> у питаннях.</p>")))
S.append(("s9", "Bye", step("s9", "Підсумок", "1 хв", "", ["What can you do now? — I can ask about quantities and make an order!", "Great job! See you next time. Bye!"], "<p>Самооцінка внизу 8B.</p>", [], "", "")))

open(os.path.join(OUT, "2-1.html"), "w").write(pagef("2.1", "Orders and deliveries", BASE + "lesson.html", overview, S))
ip = os.path.join(OUT, "index.html"); s = open(ip).read()
if "2-1.html" not in s:
    u2 = blk("aim", "Unit 2 Doing business", ul(['<a href="2-1.html">2.1 Orders and deliveries — BrightCode × TechBox, countable / uncountable</a> · Lesson']))
    i = s.index('<div class="blk aim">'); s = s[:i] + u2 + s[i:]; open(ip, "w").write(s)
print("ok")
