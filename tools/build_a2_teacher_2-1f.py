"""Business Partner A2 — Teacher's Book (Ukrainian). 1.5 Business workshop — частина 2 (12.12): Марина веде дзвінок з Евою. Повний сценарій уроку.
Usage: python3 build_a2_teacher_1-4.py OUTDIR [LESSON_BASE_URL]  -> OUTDIR/2-1f.html (+ link in OUTDIR/index.html)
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




overview = ('<div class="bsec">2.1 · перевернутий клас: Before class → In class · 60 хв</div>'
  + blk("aim", "Як це працює", "<p><b>Вдома</b> (<a href=\'%sflip.html\' target=\'_blank\'>Before class</a>): студентка читає реальний текст про Нову пошту в грудні і глибоко працює з фразами (Bloom: впізнати → зрозуміти → знайти в тексті → з пам’яті → помітити граматику → використати в зв’язному тексті → оцінити → створити свої питання). "
        "<b>На уроці</b> (<a href=\'%sfclass.html\' target=\'_blank\'>In class</a>) — тільки говоріння: слова повертаються, вона переказує історію, питає How many / How much, info gap і замовлення подарунків.</p>"
        "<p>Звичайний урок (<a href=\'%slesson.html\' target=\'_blank\'>Lesson</a>) лишається для студентів без перевернутого класу.</p>" % (BASE, BASE, BASE))
  + blk("run", "План уроку (60 хв)", ul(["Перед уроком: подивіться в адмінці її відповіді Before class (кроки 3B, 8, 9) — 5 хв", "1 Warm-up — 5 хв", "2 Words back (картки) — 8 хв", "3 Переказ: Нова пошта — 10 хв",
        "4 How many / How much: її 5 питань + ваші — 8 хв", "5 Info gap: Giftly — 8 хв", "6 Замовлення подарунків — 12 хв", "7 Думка + самооцінка — 7 хв"])))
S = []
S.append(("s1", "1", step("s1", "1 · Warm-up", "5 хв", "<p>Розігрів на темі грудня, повторюємо much / many вже в живій мові.</p>",
 ["Hi Maryna! You read about Nova Poshta at home — great. Today we only speak.", "Did you buy anything on Black Friday?", "How many gifts do you need this year?"],
 "<p>Очікуємо: <i>I need about ten gifts. I don’t spend much money…</i></p>", ["What was the best gift you got?"], "", "")))
S.append(("s2", "2", step("s2", "2 · Words back", "8 хв", "<p>Фрази з домашки — тепер вона їх <b>каже</b>. Картки перемішані, після кожної — речення про себе.</p>",
 ["You see Ukrainian — say it in English. Then a sentence about you: ‘I usually track my parcel in the app.’"],
 ul(["Другий круг — швидко, без речень.", "Помилки з домашки (адмінка, крок 4) — дайте ці картки двічі."]), [], "", "<p>Слухайте <i>collect a parcel <b>from</b> a parcel locker</i>, <i>out <b>of</b> stock</i>.</p>")))
S.append(("s3", "3", step("s3", "3 · Переказ: Нова пошта", "10 хв", "<p>Вона переказує реальну історію за опорами (без тексту). Потім — думка про традицію з офісними працівниками.</p>",
 ["Tell me about Nova Poshta in December. Look only at the boxes."],
 "<p>Очікуємо: <i>Nova Poshta is Ukraine’s leading delivery company. Every evening online shops send their orders… On 22 December 2025 it processed over 2.4 million parcels… It has over 34,000 parcel lockers — the most in Europe… In December office workers help at branches…</i></p>",
 ["Would you like this tradition in your company? Why?"], "", "<p>Виправляйте після переказу: 3 помилки максимум.</p>")))
S.append(("s4", "4", step("s4", "4 · How many / How much", "8 хв", "<p>Її 5 питань з домашки (крок 9) — вона питає вас; потім ви питаєте її.</p>",
 ["Ask me your five questions from homework."],
 "<p>Ваші відповіді: <i>I get a lot of parcels in December — about 20. I don’t spend much money on cards. I don’t have much time for shopping, so I order online.</i></p><p>Ваші питання: <i>How many parcels do you get a month? How much time do you spend on shopping? How many people are in your team?</i></p>",
 [], "", "")))
S.append(("s5", "5", step("s5", "5 · Info gap: Giftly", "8 хв", "<p>У вас інформація магазину — вона питає і заповнює таблицю.</p>",
 ["You want to order gifts from Giftly. Ask me questions and complete the table."],
 "<p><b>Ваша інформація (Giftly):</b> gift boxes — 40 in stock · chocolate sets — a lot of · mugs — only 5 · red boxes — out of stock (only blue and white) · delivery by 19 December — yes, to the office or a parcel locker.</p>",
 [], "", "<p>Чекаємо: <i>How many gift boxes do you have? Do you have any red boxes? Is it in stock?</i></p>")))
S.append(("s6", "6", step("s6", "6 · Замовлення подарунків (роль)", "12 хв", "<p>Вільна рольова гра з проблемою: частини товару немає — вона реагує і домовляється.</p>",
 ["Now call Giftly and place your order. I’m the shop."],
 "<p><b>Ваші репліки:</b> <i>Giftly, good morning! How can I help you? · How many boxes do you need? · Sorry, the red boxes are out of stock. We have blue and white. · A box is 850 hryvnias. · Delivery to the office or a parcel locker? · I can deliver on Thursday, 18 December.</i></p>"
 "<p><b>Якщо вона…</b> не знає, що сказати на «out of stock» → підкажіть <i>OK, how about …? / Do you have any …?</i></p>", [], "", "")))
S.append(("s7", "7", step("s7", "7 · Думка + підсумок", "7 хв", "<p>Обговорення: як отримати 25 коробок (її відповідь з домашки, крок 8). Самооцінка.</p>",
 ["You wrote about delivery for 25 boxes. Tell me again — and I will disagree! 😉", "What can you do now?"], "<p>Ви: <i>I think a parcel locker is better — it’s cheap!</i> → чекаємо аргумент: <i>But 25 boxes are a lot of parcels…</i></p>", [], "", "")))
open(os.path.join(OUT, "2-1f.html"), "w").write(pagef("2.1", "Orders and deliveries · flipped", BASE + "fclass.html", overview, S))
ip = os.path.join(OUT, "index.html"); s = open(ip).read()
if "2-1f.html" not in s:
    s = s.replace('· countable / uncountable</a> · Lesson', '· countable / uncountable</a> · Lesson · <a href="2-1f.html">перевернутий клас (Before class + In class)</a>', 1); open(ip, "w").write(s)
print("ok")
