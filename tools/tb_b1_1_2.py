"""Teacher's Book B1 · 1.2 Careers advice (UA) — сценарій уроку 1:1 для Тараса, 60 хв, максимум його мовлення.
Imported by build_b1_teacher.py: O12, S12 = build(blk, ul, say, step)."""

def build(blk, ul, say, step):
    O = ('<div class="bsec">Огляд уроку · сценарій на 60 хвилин</div>' +
     blk("big", "Сенс уроку — до чого ведемо студента",
      "<p><b>1.1 — назвати свої навички → 1.2 — показати їх фактами і дати пораду іншим.</b> "
      "Головна ідея: <i>Show, don’t tell</i>. Не «I’m a team player», а «I talked to my colleague one-to-one and we released on time».</p>"
      "<p><b>Навіщо Тарасу:</b> його ціль — технічні співбесіди англійською на початку 2028. На співбесіді він має <b>розповісти історію</b> "
      "про свій досвід за 2 хвилини. Сьогодні він це тренує вголос.</p>"
      "<p><b>Головне правило уроку: говорить він, а не ви.</b> Ціль — він говорить ~60% часу (30.11 було 33%). "
      "Ваша роль — ставити питання, мовчати 5 секунд після питання і записувати помилки.</p>") +
     blk("aim", "Результат уроку", ul([
      "Розповідає 2 історії зі свого досвіду за схемою «що було на кону → що я вирішив → результат → чого навчився».",
      "Дає поради: <i>Why don’t you… / How about + -ing / You should… / You ought to…</i> і не плутає форму дієслова після них.",
      "Пояснює, як покращити онлайн-профіль (LinkedIn) — свій і чужий."])) +
     blk("start", "Що він зробив у домашці Before class 1.2 (подивитися перед уроком)", ul([
      "Здав усе, «Show answer» не натискав.",
      "<b>Крок 5D — три його історії</b> (це матеріал для 2-го етапу уроку):"
      "<br>① <b>Конфлікт з колегою:</b> за 3 тижні до релізу колега хотів переписати весь модуль. Тарас поговорив з ним наодинці, домовились переробити лише 2 класи, випустили вчасно. Висновок: коротка розмова краща за 10 коментарів у code review."
      "<br>② <b>Помилка (failure):</b> хотів швидко автоматизувати все UI-тестами, 20% тестів падали випадково, їм ніхто не довіряв. Тепер спочатку робить маленький пілот."
      "<br>③ <b>Складне рішення:</b> демо голосового MVP за 4 тижні, швидко вибрав один варіант і зменшив обсяг (cut the scope).",
      "<b>Увага:</b> письмово він пише набагато краще, ніж говорить (скоріш за все з допомогою AI). Це нормально — сьогодні він розказує те саме <b>усно, без тексту</b>. Так ми побачимо, що з цього вже його."])) +
     blk("run", "План по хвилинах", ul([
      "<b>0–5</b> · Small talk — він говорить, ви не виправляєте.",
      "<b>5–10</b> · Warm-up: швидке повторення 1.1 (6 речень) + 5 навичок з фактами.",
      "<b>10–22</b> · Його історії вголос — тренування співбесіди.",
      "<b>22–25</b> · Lead-in: LinkedIn і поради щодо кар’єри (упр. 1–2).",
      "<b>25–35</b> · Listening 1: радіо-шоу Tech Careers Live (упр. 3–6).",
      "<b>35–42</b> · Граматика порад (упр. 7–8) — правила пояснює він.",
      "<b>42–55</b> · Speaking: профіль Олени + рольова гра про його LinkedIn (упр. 12–13).",
      "<b>55–60</b> · Розбір помилок + самооцінка + домашка.",
      "<b>Якщо не встигаєте:</b> Listening 2 (упр. 9–11) і ★ Advanced переносимо в домашку. Відео про LinkedIn пропускаємо."])) +
     blk("watch", "Як виправляти, щоб не забирати в нього час", ul([
      "<b>Одразу</b> виправляємо тільки 3 помилки з фокусу («Our focus now» у його фідбеку): ① час дієслова (минуле для того, що було; не «I am + verb»), ② -ing чи to після дієслова, ③ a / an / the.",
      "Як: <b>не пояснюєте</b>, а даєте сигнал — піднятий палець або повторюєте початок фрази з питанням: «Yesterday I… ?» — він сам виправляє.",
      "<b>Усе інше</b> записуєте (окремий документ або папірець) і розбираєте в останні 5 хвилин.",
      "Повний розбір — у фідбеку після уроку (Fireflies → мені транскрипт)."])) +
     blk("tgt", "Фрази, які допомагають йому говорити більше", ul([
      "Why? · Why do you think so? · Give me an example. · Give me a number.",
      "What would you do differently? · What did <b>you</b> do — not the team?",
      "Tell me more. · And then? · How did your colleague react?",
      "Після питання — <b>5 секунд мовчки</b>. Не підказуйте, не перекладайте одразу."])))

    S = []
    S.append(("t1", "0–5 Small talk", step("t1", "Small talk", "5 хв",
      "<p>Розігрів. Він говорить вільно про своє життя, ви слухаєте і записуєте помилки. Нічого не виправляєте.</p>",
      ["Hi Taras! How was your week? What are you working on at the moment?",
       "Did you do anything interesting since Monday?"],
      ul(["Ставте 2–3 питання і слухайте.",
          "Якщо відповідає коротко — «Tell me more» або «Why?».",
          "Звертайте увагу на минулий час: він часто каже «I am watching» замість «I watched». Поки тільки записуйте."]),
      ["What was the hardest thing at work this week?", "Did you use English at work this week? When?"],
      "")))
    S.append(("t2", "5–10 Warm-up", step("t2", "Warm-up · повторення 1.1 (екран Warm-up)", "5 хв",
      "<p>Швидко перевіряємо граматику й слова з минулих уроків. У домашці він уже робив словотворення, тому тут — тільки усне повторення.</p>",
      ["Let’s start with a quick recap. Read each sentence and choose the answer. Say it aloud, please."],
      ul(["<b>R A</b>: 6 речень — він читає вголос і вибирає варіант. Якщо помилився — «Why?», нехай сам знайде правило.",
          "<b>R B</b>: «Name 5 transferable skills you have. Give one fact for each.» Він говорить, ви мовчите.",
          "Правило словотворення (картка українською) — тільки якщо він сам питає."]),
      ["Which of these skills will you mention at an interview? Why?"],
      "<p>R A: 1 interested <b>in</b> · 2 enjoy <b>learning</b> · 3 decided <b>to update</b> · 4 work in <b>a</b> distributed team · 5 Right now I<b>’m working</b> · 6 I usually <b>review</b> code.</p>"
      "<p>Пояснення, якщо питає: 1 interested in — прийменник · 2 enjoy + -ing · 3 decide + to · 4 a — одна команда з багатьох · 5 right now → Continuous · 6 usually → Simple.</p>")))
    S.append(("t3", "10–22 Історії", step("t3", "Його історії вголос — тренування співбесіди", "12 хв",
      "<p>У домашці (крок 5D) він <b>написав</b> 3 короткі історії зі свого досвіду для співбесіди. Тепер він їх <b>розповідає усно, без тексту</b>. "
      "Ви — інтерв’юер з американської компанії. Це найважливіша частина уроку: так він говорить на реальній співбесіді.</p>"
      "<p><b>Схема історії</b> (була в домашці): 1 What was at stake? (що було на кону) → 2 What I decided and why → 3 What happened (+ число) → 4 What I learned.</p>",
      ["Let’s practise for an interview. I’m the interviewer. Please close your homework – no notes.",
       "Tell me about a time you had a conflict with a colleague. You have two minutes.",
       "Next one: tell me about a time something went wrong. What did you learn?"],
      ul(["Увімкніть таймер на 2 хвилини і покажіть його йому. Під час розповіді <b>не перебивайте</b>.",
          "Історія ①, конфлікт з колегою (переписати модуль перед релізом). Після неї 2–3 питання з «Додаткових питань».",
          "Потім історія ②, помилка з UI-тестами. Те саме.",
          "Якщо лишається час — історія ③, складне рішення (MVP за 4 тижні).",
          "Між історіями 30 секунд фідбеку: одна похвала і одна річ, яку покращити. Наприклад: «Good – you gave a number. Next time say <i>I decided</i>, not <i>we decided</i>.»"]),
      ["Why did you decide to talk to him one-to-one?",
       "What exactly did <b>you</b> do – not the team?",
       "Give me a number. How much time did you save?",
       "What would you do differently today?",
       "How did your colleague react?"],
      "",
      "<p>Слухаємо: чи каже він <b>I</b> (не <i>we</i>) про своє рішення · чи є число в результаті · минулий час (<i>I decided, we released, I learned</i>) · чи вкладається у 2 хв. "
      "Якщо історія дуже коротка — це нормально, питання інтерв’юера витягнуть деталі.</p>")))
    S.append(("t4", "22–25 Lead-in", step("t4", "Lead-in · упр. 1–2 (екран Lead-in)", "3 хв",
      "<p>Переходимо до теми книги: професійні платформи і поради щодо кар’єри.</p>",
      ["What platforms do people in IT use to find a job?",
       "Has anyone ever given you advice about your career? Was it useful?"],
      ul(["Не всі питання — 2–3 найцікавіші.", "Говорить він; ви тільки «Why?» і «Give me an example»."]),
      ["What should you never put in your LinkedIn profile?"],
      "<p>Відкриті відповіді. Очікувано: LinkedIn, GitHub, Djinni, DOU, X.</p>")))
    S.append(("t5", "25–35 Listening 1", step("t5", "Listening 1 · Tech Careers Live, упр. 3–6 (екран Listening)", "10 хв",
      "<p>Радіо-шоу: молодий розробник Dan дзвонить рекрутерці Jenny — його LinkedIn ніхто не помічає. Порада Jenny: <b>не описуй себе прикметниками, покажи приклади</b> — те саме, що він робив в історіях.</p>",
      ["Before we listen: what advice do you think the recruiter gives him? And what would you say?",
       "Now listen. Were your ideas mentioned?"],
      ul(["<b>3</b> — спочатку він прогнозує (1 хв).",
          "<b>4</b> — слухаєте аудіо 1.01 один раз. Питаєте: «What advice did she give?»",
          "<b>5</b> — True/False: він робить сам, натискає Check. Якщо є помилки — слухаєте ще раз потрібне місце.",
          "<b>6</b> — «What do you do that shows transferable skills?» — він дає 2–3 приклади зі своєї роботи."]),
      ["Do you agree with Jenny? Why?", "Which of your skills is the hardest to show with an example?"],
      "<p>4: Don’t use over-used adjectives (hard-working, team player). Show, don’t tell — give real examples and results.</p>"
      "<p>5: 1 F · 2 F · 3 F · 4 T · 5 T · 6 T · 7 F · 8 T.</p>")))
    S.append(("t6", "35–42 Граматика", step("t6", "Граматика порад · упр. 7–8 (екрани Grammar)", "7 хв",
      "<p>Як давати пораду і яка форма дієслова після кожної фрази. Його фокусна тема (-ing чи to), тому важливо. <b>Правила пояснює він, а не ви.</b></p>",
      ["Do exercise 7 on your own, then tell me: why is it <i>How about setting</i> but <i>Why don’t you send</i>?",
       "Now exercise 8. Read each sentence, find the mistake and explain why."],
      ul(["<b>7A–7C</b> — він робить сам, натискає Check. Ви питаєте тільки «Why?» на 2–3 пунктах.",
          "<b>7B</b> — нехай сам сформулює правило: після яких фраз -ing, після яких просто дієслово, а після якої — to.",
          "<b>8</b> — читає речення вголос, виправляє і пояснює. Ви мовчите, поки він не закінчить.",
          "Якщо плутається — покажіть рамку 📘 під вправою, але нехай прочитає її він."]),
      ["Give me one piece of advice for a junior developer. Use <i>How about…</i>",
       "Now the same advice with <i>You ought to…</i>"],
      "<p><b>7A:</b> 1 Why not try · 2 Why don’t you · 3 How · 4 should · 5 could · 6 ought.</p>"
      "<p><b>7B:</b> How about / What about / Why not try → <b>-ing</b> · Why don’t you / Why not / should / could → <b>дієслово без to</b> · ought → <b>to + дієслово</b>.</p>"
      "<p><b>7C:</b> 1 send · 2 setting up · 3 research · 4 making · 5 to spend · 6 think · 7 asking.</p>"
      "<p><b>8:</b> 1 shouldn’t <s>to</s> use · 2 Why don’t you <b>try</b> giving · 3 <b>You should</b> show (не питання) · 4 What about <b>joining</b> · 5 Why not <s>to</s> try · 6 could <b>do</b> · 7 How about <b>including</b> · 8 ought <b>to</b> give.</p>")))
    S.append(("t7", "Listening 2 (якщо є час)", step("t7", "Listening 2 · Dan дзвонить знову, упр. 9–11", "якщо є час, інакше — домашка",
      "<p>Dan змінив профіль за порадою Jenny, отримав дві пропозиції роботи і не може вибрати.</p>",
      ["Dan calls again. Was Jenny’s advice useful? What’s his problem now?"],
      ul(["9 — слухаєте 1.02, він відповідає на 2 питання.",
          "10 — з’єднати половинки питань — робить сам, Check.",
          "Якщо часу немає — скажіть: «Exercises 9–11 are for homework.»"]),
      ["Money or excitement — what would you choose? Why?"],
      "<p>9: 1 Так — змінив профіль, рекрутери почали писати, 4 співбесіди, 2 пропозиції. 2 Не може вибрати: цікавий, але погано оплачуваний AI-стартап або нудний, але добре оплачуваний банк.</p>"
      "<p>10A: 1 help you with today? · 2 what was your problem? · 3 about the two jobs? · 4 right? · 5 no kids? · 6 which is more important: money or excitement?</p>")))
    S.append(("t8", "42–55 Speaking", step("t8", "Speaking · профіль Олени + його LinkedIn, упр. 12–13", "13 хв",
      "<p>Він використовує поради з граматики в живій розмові. Ви говорите мало — <b>тільки сперечаєтесь</b>, щоб він мусив пояснювати.</p>",
      ["Look at Olena’s profile. I’m Olena. Give me advice – how can I make my profile better?",
       "Now let’s talk about your real LinkedIn. I’m a tech recruiter. Tell me about your profile."],
      ul(["<b>12 — ви Олена.</b> Захищайте свій профіль: «But I really am hard-working!», «Why should I write about the meetup? It’s not work.» Він має переконати вас порадами.",
          "Нагадайте: у Олени є факти, які вона не написала (300 автотестів, тестування з 2 днів до 4 годин, мітап у Львові на 40 людей, навчає підлітків кодити) — нехай він порадить їх додати.",
          "<b>13 — ви рекрутер.</b> Розпитуєте про його реальний профіль: «What projects…? What results…? What do you do outside work?» Він відповідає реальними прикладами.",
          "<b>13B — міняєтесь ролями:</b> тепер він рекрутер і розпитує вас."]),
      ["What’s the first thing you will change in your LinkedIn this week?",
       "Which of your three stories would you put in your About section?"],
      "<p>Відкриті відповіді. Очікувані поради Олені: <i>Why don’t you delete «hard-working»? How about adding the 300 tests? You should mention the meetup – it shows leadership.</i></p>",
      "<p>★ Якщо він дуже швидкий — картка <b>Advanced</b>: м’якші поради (<i>If I were you, I’d… / It might be worth + -ing</i>).</p>")))
    S.append(("t9", "55–60 Фінал", step("t9", "Розбір помилок + самооцінка + домашка", "5 хв",
      "<p>Він сам виправляє свої помилки з уроку. Так ми закриваємо фідбек, не перебиваючи його під час розмови.</p>",
      ["Let’s look at some sentences from today. Can you find the mistake?",
       "What was easy today? What was hard?",
       "For homework: exercises 9–11, if we didn’t finish, and your LinkedIn About section – show, don’t tell."],
      ul(["Покажіть на екрані 3–4 його фрази з уроку з помилками (з ваших записів). Він виправляє сам.",
          "Самооцінка: 2 питання вголос — легко / важко.",
          "Скажіть, що фідбек буде на сторінці <b>Lesson feedback</b>, а домашку ви поставите в <b>Assignments</b>.",
          "Після уроку: Fireflies → транскрипт мені → фідбек і домашка 1.2."]),
      [],
      "",
      "<p>Не забудьте: після уроку перейменувати зустріч у Fireflies на ім’я студента і переставити мову на Multi-Language.</p>")))
    return O, S
