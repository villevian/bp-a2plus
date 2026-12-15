# -*- coding: utf-8 -*-
"""Teacher's script for the B1 4.5 speaking ending (Kate's course case Clearline x Lynx Logistics).
Usage: python3 build_b1_teacher_4-5.py OUT_HTML"""
import sys, os
HEAD = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "teacher_head_4-5.html")).read()
def sit(n, title, setting, goals, script, ph, extra=""):
    return ('<div class="sit"><h2><span>%s</span>%s</h2><p class="set">%s</p><p class="g"><b>Цілі Кейт:</b> %s</p>'
            '<div class="scr"><div class="h">🎭 Твій скрипт</div><ol>%s</ol></div><p class="ph"><b>Добиваємося фраз:</b> %s</p>%s</div>') % (n, title, setting, goals, "".join("<li>%s</li>" % s for s in script), ph, extra)
body = ('<body><header><div class="n">4.5</div><h1>Speaking — teacher’s script</h1><div class="tag">TEACHER</div></header>'
 '<div class="wrap"><p><a href="lesson.html">← Сторінка Кейт (4.5, секція 4)</a> · літери кроків збігаються з її сторінкою</p>'
 '<div class="rules"><b>Наскрізний кейс курсу</b><ul>'
 '<li><b>Clearline</b> — київська SaaS-компанія, інструмент перевіряє задачі перед передачею продуктовій команді. Кейт — Team Lead, Quality &amp; Delivery.</li>'
 '<li>Клієнт на весь курс: <b>Lynx Logistics</b> (Гданськ), <b>Mei Liang</b>, Head of Operations. Керівник Кейт у кейсі: <b>Oleh</b>, Head of Sales.</li>'
 '<li>U1 знайомство на networking · U2 сектор, voicemail · U3 пілот, апдейти · <b>U4 вихід на польський ринок, 4.5 підтвердження замовлення</b> · U5 AI-функція · U6 безпека даних · U7 скарга після збою · U8 звіт і продовження контракту.</li></ul></div>'
 '<div class="rules" style="margin-top:12px"><b>Як вести (≈20 хв)</b><ul>'
 '<li><b>4A (2 хв)</b> Кейт читає CRM-запис і ставить галочки: 7 деталей. Спитай: <i>What could go wrong between the call and the invoice?</i></li>'
 '<li><b>4B (4 хв)</b> Діалог з пропусками, Check. Потім читаєте вголос, далі вона закриває текст і веде початок сама.</li>'
 '<li><b>4C (6–8 хв)</b> Ти Mei. Кейт дзвонить і веде розмову. Ти робиш 2 помилки й 1 прохання (нижче). Не підказуй: чекай, поки вона сама помітить.</li>'
 '<li><b>4D (5 хв)</b> Кейт пише Slack з деталями, на які ви домовились. Лічильник частин на сторінці показує, чого бракує.</li>'
 '<li><b>4E (2 хв)</b> Ти Oleh. 45 секунд, таймер на її сторінці. Останнє слово уроку — її усний апдейт.</li></ul></div>'
 + sit("C", "The call · ти Mei Liang",
       "Ти Mei, Head of Operations у Lynx Logistics. Привітна, але поспішаєш: через 10 хвилин інша зустріч. Говориш коротко, трохи плутаєш цифри.",
       "підтвердити 7 деталей · помітити 2 твої помилки й ввічливо виправити · відповісти на прохання · закрити дзвінок.",
       ["Hi Kate! Yes, I have ten minutes. Go ahead.",
        "<b>Помилка 1 (місця):</b> коли вона читає 120 seats — <i>“Hmm, 150, right? We’re adding the Warsaw team.”</i> → чекаємо: <i>Sorry, I think there may be a small mistake. In my notes it says 120…</i> Якщо вона пропонує додати Варшаву зараз, спитай: <i>“How much more is that?”</i> Тоді домовляєтесь: 120 зараз, 30 місць для Варшави в березні, вона надішле окрему пропозицію (quote).",
        "<b>Помилка 2 (знижка):</b> <i>“And the discount was 15%, I think?”</i> → чекаємо: <i>Actually, we agreed on 10% on our call on 9 December.</i> Погоджуєшся: <i>“Ah, yes, you’re right. 10% for annual payment.”</i>",
        "<b>Прохання:</b> <i>“The training on 15 January is difficult for us. Can we do 13 and 14?”</i> → чекаємо: <i>Let me check and come back to you.</i> (На сторінці після дзвінка: тренерка Iryna може 13 і 14.)",
        "Решту підтверджуєш: €18 за місце, старт 12 January, invoice 5 January, 30 days, T&amp;Cs + DPA. Якщо вона щось пропустила, наприкінці спитай: <i>“And what about the documents?”</i>",
        "Кінець: <i>“Great, thanks Kate. Send me everything in Slack, please.”</i> → чекаємо: <i>So, to sum up… I’ll send you a quick confirmation in our Slack channel today.</i>"],
       "Is now a good time? · Let me read that back to you · …, is that right? · Just to double-check · Sorry, I think there may be a small mistake · In my notes it says … · Let me check and come back to you · So, to sum up",
       '<p class="g"><b>Розбір після дзвінка (1 хв):</b> чи всі 7 деталей прозвучали · чи помітила обидві помилки · чи звучало ввічливо, а не «you are wrong» · 2–3 її помилки в англійській, запиши в нотатки для фідбеку.</p>')
 + sit("E", "Report back · ти Oleh, Head of Sales",
       "Короткий Slack huddle. Ти зайнятий, слухаєш 45 секунд. Після апдейту став одне уточнювальне питання.",
       "за 45 секунд: що замовили (цифри) · що змінилося на дзвінку · наступні кроки.",
       ["Hi Kate, quick update on Lynx? I’ve got a minute.",
        "Після її апдейту одне питання на вибір: <i>“So what’s the total for this year?”</i> / <i>“When will Warsaw join?”</i> / <i>“Did they sign the DPA?”</i>",
        "Якщо вона говорить довше 45 секунд, перебий: <i>“Sorry, Kate, in one sentence: what’s the next step?”</i>"],
       "Quick update on … · They’ve confirmed … · There was a mix-up about …, but we sorted it out · Next steps: I’ve sent … / I’ll send … by …")
 + '<div class="sit"><h2><span>✓</span>Outcomes для Кейт</h2><p class="set">Can confirm order details on a call with checking phrases · can notice and politely correct a wrong detail · can write a clear 60–100-word Slack confirmation · can give a manager a 45-second update.</p>'
 '<p class="g"><b>Домашка (за бажанням):</b> підтвердити в Slack реальну домовленість зі своєї роботи (зустріч, дедлайн, передачу задачі) за тим самим шаблоном.</p></div>'
 '</div></body></html>')
open(sys.argv[1], "w").write(HEAD + body)
print("ok")
