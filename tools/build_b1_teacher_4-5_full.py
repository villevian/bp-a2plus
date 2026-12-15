# -*- coding: utf-8 -*-
"""Teacher's book for the whole B1 4.5 Updated lesson (Kate, course case Clearline x Lynx).
Usage: python3 build_b1_teacher_4-5_full.py OUT_HTML"""
import sys, os
HEAD = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "teacher_head_4-5.html")).read()
HEAD = HEAD.replace("<title>4.5 Speaking — Teacher’s script</title>", "<title>4.5 Confirming an order — Teacher’s book</title>")
CSS = ('<style>.key{background:#f3f8f4;border-left:4px solid #4caf7a;padding:6px 14px;border-radius:4px;margin:8px 0;font-size:15px}'
       '.pit{background:#fff4f2;border-left:4px solid #e06a50;padding:6px 14px;border-radius:4px;margin:8px 0;font-size:15px}'
       '.say{background:#f4f7fc;border-left:4px solid #3a7bd5;padding:6px 14px;border-radius:4px;margin:8px 0;font-size:15px}'
       '.tm{float:right;background:#f3f4f5;border-radius:12px;padding:1px 10px;font-size:13.5px;color:#4d4d4f}'
       'table.pl{border-collapse:collapse;width:100%;font-size:15px}table.pl td{border-top:1px solid #e3e3e3;padding:5px 8px;vertical-align:top}table.pl td:first-child{width:70px;font-weight:500}'
       '.sit ul{margin:4px 0;padding-left:20px}.sit li{margin:3px 0}</style>')
def block(n, title, tm, what, say, does, key="", pit=""):
    return ('<div class="sit"><h2><span>%s</span>%s<span class="tm">%s</span></h2>'
            '<p class="set"><b>Що це:</b> %s</p>'
            '<div class="say"><b>Як пояснити Кейт</b><br>%s</div>'
            '<p class="g"><b>Що вона робить:</b></p><ul>%s</ul>%s%s</div>') % (
        n, title, tm, what, say, "".join("<li>%s</li>" % d for d in does),
        ('<div class="key"><b>Ключі</b><br>%s</div>' % key) if key else "",
        ('<div class="pit"><b>На що звернути увагу</b><ul>%s</ul></div>' % "".join("<li>%s</li>" % p for p in pit)) if pit else "")
body = ('<body><header><div class="n">4.5</div><h1>Confirming an order — teacher’s book</h1><div class="tag">TEACHER</div></header>'
 '<div class="wrap"><p><a href="lesson.html">← Сторінка Кейт</a> · <a href="teacher-speak.html">Детальний скрипт ролей для секції 4 →</a></p>'
 '<div class="rules"><b>Урок одним реченням</b><ul>'
 '<li>Тема: як підтвердити замовлення клієнту письмово. У книжці це лист; у нас замість листа повідомлення в Slack Connect (спільний канал з клієнтом).</li>'
 '<li><b>Outcome:</b> Kate can confirm order details with a client on a call and write an order confirmation message in Slack.</li>'
 '<li>Логіка юніту 4 (Going global): компанія виходить на новий ринок → з’являються нові клієнти → перше замовлення треба підтвердити так, щоб не було помилок у цифрах.</li>'
 '<li>Секції 1–3 з книжки (Gadget Office Supplies), секція 4 наш кейс: Clearline × Lynx Logistics.</li></ul></div>'
 '<div class="sit"><h2><span>⏱</span>План на 60 хвилин</h2><table class="pl">'
 '<tr><td>5 хв</td><td>Розігрів: <i>When did you last confirm something important in writing at work? What went wrong?</i></td></tr>'
 '<tr><td>7 хв</td><td><b>1</b> Lead-in: Slack-повідомлення з пропусками</td></tr>'
 '<tr><td>8 хв</td><td><b>2</b> Functional language: частини повідомлення + таблиця «лист → чат»</td></tr>'
 '<tr><td>12 хв</td><td><b>3A</b> погане повідомлення Тома (усно) + <b>3B</b> своє повідомлення Ms Liang. 3C пропускаємо</td></tr>'
 '<tr><td>25 хв</td><td><b>4</b> Speaking: підготовка, дзвінок Mei, Slack, апдейт Олегу</td></tr>'
 '<tr><td>3 хв</td><td>Підсумок і самооцінка внизу сторінки</td></tr></table>'
 '<p class="g">Якщо часу мало: <b>3B робить вдома</b> (там є модель), бо в 4D вона все одно пише Slack. Секцію 4 не скорочуй: урок має закінчитися її говорінням.</p></div>'
 + block("1", "Lead-in · Slack message", "7 хв",
   "Готове повідомлення-підтвердження в спільному Slack-каналі з клієнтом. 8 пропусків, слова в рамці. Вона бачить, як виглядає хороше підтвердження, ще до правил.",
   "<i>This is a real situation: Anna from a supplier confirms an order in a Slack channel shared with the client. Read it first, then fill in the gaps with the words in the box.</i><br>"
   "Поясни одним реченням: Slack Connect — це канал, який спільний з людьми з іншої компанії. Підказка є під вправою.",
   ["читає повідомлення повністю, без вписування", "вписує 8 слів, натискає Check", "ти питаєш: <i>What information is in this message? Is anything missing?</i> (номер, кількість, ціна, доставка, оплата, документи)"],
   "1 order · 2 received · 3 agreed · 4 Payment · 5 attached · 6 Thanks · 7 hesitate · 8 regards",
   ["<b>As agreed</b> (не <i>as we agree</i>) — минула домовленість.", "<b>don’t hesitate to</b> + дієслово: <i>don’t hesitate to message me</i>.", "<b>Payment terms</b> з великої, бо початок речення."])
 + block("2", "Functional language", "8 хв",
   "16 фраз, для кожної треба обрати, яка це частина повідомлення: Greeting, Opening, Order details, Delivery details, Payment terms, Enclosures, Ending, Closing. Під вправою таблиця «лист → чат» і рамка з дієсловами з прийменниками.",
   "<i>A good confirmation always has the same parts, in the same order. Which part is each phrase?</i><br>"
   "Після Check відкрийте таблицю «Letter → chat» і пройдіться по ній: що в листі, що в чаті. Головна думка: <b>чат коротший, але інформація та сама і так само точна</b>.",
   ["обирає функцію в кожному рядку, Check", "з таблицею: ти питаєш <i>Which one would you use with Mei, a new client? Which with a colleague?</i>", "рамка з дієсловами: швидко вголос, вона складає речення з 2–3 з них"],
   "Hi Mr Chahal / Hi team → Greeting · Quick confirmation… / Just confirming… → Opening · 1,000 × 123/XC… / Order #01: 5 chairs → Order details · delivery every Monday… / ETA: 5 May… → Delivery details · Payment terms… / paid by card on delivery → Payment terms · T&amp;Cs are attached / invoice is in the thread → Enclosures · Thanks for your business! / If anything is unclear… → Ending · Best regards / Cheers → Closing",
   ["<b>Cheers</b> — тільки з тими, кого добре знаєш; з новим клієнтом ні.", "<b>attached</b> (файл у повідомленні) vs <b>in the thread</b> (окремо у треді).", "Emoji: максимум 1–2, і не замість слів.", "Новий клієнт — <i>Mr / Ms + прізвище</i>; знайомий — ім’я."])
 + block("3", "Task · write a confirmation", "12 хв",
   "<b>A:</b> дуже погане повідомлення Тома (сленг, нема цифр, «pay whenever»). <b>B:</b> по бланку замовлення й рукописних нотатках вона пише своє підтвердження Ms Liang, 60–90 слів. <b>C:</b> обмін з партнером, у нас пропускаємо.",
   "<b>3A:</b> <i>Imagine you are Ms Liang and you get this message. How do you feel? What’s wrong with it?</i> Обговорюєте усно, писати не обов’язково. Потім кнопка <b>Show ideas</b>.<br>"
   "<b>3B:</b> <i>Now write it properly. Use the order form and the handwritten notes. Check the counter under the box: it shows which parts are still missing.</i>",
   ["3A: називає 5–7 проблем (тон, цифри, дата, знижка, оплата, документи)", "3B: пише, лічильник під полем показує слова і 8 частин; галочка ✓, коли 60–90 слів і всі частини є", "після 3B: ти читаєш, виправляєш 2–3 речі, вона відкриває модель і порівнює"],
   "3A: занадто неформально (hey!!, ur, lol) · нема номера замовлення, товару, кількості, ціни · coming soon → дата й місце · discount is ok → 8% for orders over 80 units · pay whenever → 30 days after the invoice date · some docs → T&amp;Cs attached · немає ввічливого завершення.<br>"
   "3B: модель відкривається кнопкою Show model answer.",
   ["Рукописні нотатки на бланку теж частина завдання: знижка «agreed at our meeting last week», «order received this morning», «send T&amp;Cs», «thank her».", "Типові помилки: <i>deliver to</i> + місце; <i>thank you for</i> + іменник; <i>look forward to supplying</i> (-ing).", "Якщо пише довше 10 хв, зупини й перенеси дописування додому."])
 + block("4", "Speaking · Clearline × Lynx", "25 хв",
   "Кінцеве завдання уроку на нашому кейсі. Кейт — Team Lead у Clearline, клієнт Lynx Logistics, контакт Mei Liang. Перед тим як надіслати підтвердження, вона дзвонить Mei й зачитує деталі (read-back). Mei плутає 2 цифри, Кейт має помітити й ввічливо виправити. Потім пише Slack і дає 45-секундний апдейт керівнику Олегу.",
   "<i>In real life we don’t just send a confirmation. First we call the client and read the details back, because numbers get mixed up. Today you call Mei, then write the Slack message, then give Oleh a quick update.</i><br>"
   "Покажи рамку «This speaking task» вгорі секції: що практикуємо, навіщо, що вона забирає з собою.",
   ["<b>4A (2 хв):</b> читає CRM-запис, відмічає 7 деталей, які треба підтвердити", "<b>4B (4 хв):</b> заповнює діалог фразами, Check; читаєте вголос, потім вона повторює початок без тексту", "<b>4C (8 хв):</b> дзвінок. Ти Mei. Твої 2 помилки й 1 прохання дивись у <a href=\"teacher-speak.html\">скрипті ролей</a>. Вона відмічає використані фрази", "<b>4D (6 хв):</b> пише Slack з тим, на що домовились (120 місць, 10%, старт 12 січня, тренінги 13 і 14 січня, окрема пропозиція для Варшави)", "<b>4E (3 хв):</b> ти Олег, вона говорить 45 секунд під таймер на сторінці"],
   "4B: 1 confirm · 2 let me read that back to you · 3 is that right? · 4 Sorry, I think there may be a small mistake. · 5 Just to double-check · 6 So, to sum up<br>"
   "4C: правильні цифри: 120 seats (не 150), 10% (не 15%), старт 12 January, invoice 5 January, €23,328 на рік.",
   ["Не підказуй на дзвінку: чекай, поки вона сама помітить помилку. Якщо не помітила, після дзвінка спитай: <i>Did Mei say anything that’s not in your notes?</i>", "Виправляти клієнта треба ввічливо: <i>In my notes it says…</i>, а не <i>You are wrong</i>.", "У 4D лічильник показує частини; головне — цифри після дзвінка, а не з CRM.", "Останнє слово уроку — її усний апдейт у 4E."])
 + '<div class="sit"><h2><span>✓</span>Підсумок і домашка</h2>'
 '<p class="set">Спитай: <i>What three phrases will you use at work this week?</i> Вона ставить самооцінку внизу сторінки.</p>'
 '<p class="g"><b>Домашка:</b> 3B, якщо не встигли, і за бажанням підтвердити в Slack реальну домовленість зі своєї роботи (зустріч, дедлайн, передачу задачі) за тим самим шаблоном.</p></div>'
 '</div></body></html>')
open(sys.argv[1], "w").write(HEAD.replace("</head>", CSS + "</head>") + body)
print("ok")
