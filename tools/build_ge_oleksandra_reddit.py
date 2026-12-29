"""Oleksandra (ge-oleksandra): the Reddit-stories set Vale did with Anna (ge-anna), adapted for her (29.12, Vale: "добавь то что мы
проходили с Аней - у нас там редит истории были для прохождения").
Usage: python3 build_ge_oleksandra_reddit.py GE_ANNA_LESSONS_DIR GE_OLEKSANDRA_LESSONS_DIR
Source pages (Anna): gerund-infinitive.html (Reddit Drama), gerund-infinitive-2.html (Group chat & talk), homework-gerund-infinitive.html (r/UXJobHunt).
Changes: all instructions and feedback in English (Oleksandra's pages are English-only, B1+), her student code and own lesson keys,
"Anna" in the group chat renamed, the homework stories rewritten from UX designers to project managers (her goal: PM English),
grammar table link goes to the shared grammar hub. Nothing else from Anna's cabinet.
Output: reddit-drama.html, reddit-drama-2.html, reddit-homework-pm.html
"""
import sys, os, re

SRC, OUT = sys.argv[1], sys.argv[2]
A_CODE, O_CODE = "2e1bfecb13d88ed771d4b108fa75cdd3", "3e061dfcc13d446e1a520aea337670be"
GRAMMAR = "https://villevian.github.io/bp-a2plus/grammar/gerund-infinitive.html"

TR = {
 # ---- lesson 1 ----
 "Отношения, драмы и глаголы": "Relationships, drama and verbs",
 "📌 Шпаргалка": "📌 Cheat sheet", "⚡ Быстрая сортировка": "⚡ Quick sort", "🔥 Reddit-драмы": "🔥 Reddit drama",
 "💬 Комментарии": "💬 Comments", "← Мои уроки": "← My dashboard", "📖 Таблица": "📖 Grammar table", "Загрузка…": "Loading…",
 "📨 Отправить учителю": "📨 Send to my teacher", "✓ Отправлено": "✓ Sent", "💬 Комментарий учителя:": "💬 Teacher's comment:",
 "Перед тренировкой: что ставим после какого глагола. Каждый правильный ответ дальше = +1 karma.":
   "Before you practise: which form comes after which verb. Every correct answer from now on = +1 karma.",
 "⚠️ Ловушки:": "⚠️ Traps:",
 "+ doing, но": "+ doing, but",
 "= перестать делать ·": "= quit doing it ·",
 "= остановиться, <i>чтобы</i> сделать": "= stop <i>in order to</i> do something",
 "+ кого-то + глагол без to:": "+ somebody + verb without to:",
 "Выбери правильную форму в каждом пропуске и нажми «Проверить». Глагол-подсказка выделен жёлтым.":
   "Choose the correct form in each gap and press “Check”. The verb that decides the form is in yellow.",
 "Комментаторы на Reddit пишут быстро и с ошибками. Решай: всё правильно или есть ошибка?":
   "People on Reddit write fast and make mistakes. Decide: is it all correct, or is there a mistake?",
 "+ do (без to)": "+ do (no to)",
 "stop doing = перестать. stop to do = остановиться, ЧТОБЫ сделать. Она не остановилась поболтать — она объявила бойкот 😅":
   "stop doing = quit. stop to do = stop IN ORDER TO do something. She didn’t stop to chat — she started a boycott 😅",
 "would + like/love/prefer → всегда to!": "would + like/love/prefer → always to!",
 "make/let/help + кого-то + глагол БЕЗ to (как в «I will make you cry»).": "make/let/help + somebody + verb WITHOUT to (as in “I will make you cry”).",
 "make/let/help + кого-то + глагол БЕЗ to (как в «I will let you cry»).": "make/let/help + somebody + verb WITHOUT to (as in “I will let you cry”).",
 "make/let/help + кого-то + глагол БЕЗ to.": "make/let/help + somebody + verb WITHOUT to.",
 "expect + кого-то + to do.": "expect + somebody + to do.", "ask + кого-то + to do.": "ask + somebody + to do.",
 "like без would → doing. А вот would like → to do!": "like without would → doing. But would like → to do!",
 "prefer без would → doing. А вот would prefer → to do!": "prefer without would → doing. But would prefer → to do!",
 "— после make без to": "— after make, no to", "— после let без to": "— after let, no to",
 "V без to (do)": "V without to (do)",
 "Все ${dTotal} глаголов разобраны!": "All ${dTotal} verbs done!", "Ошибок: ${dErr}": "Mistakes: ${dErr}",
 "Повтори эти:": "Review these:", "Без единой ошибки. Легенда r/grammar 👑": "Not a single mistake. r/grammar legend 👑",
 "Ещё раз": "Again", "Осталось: ${dq.length}": "Left: ${dq.length}", "…и что дальше?": "…and what comes next?",
 "do (без to)": "do (no to)", "Этот глагол вернётся в конце 😉": "This verb will come back at the end 😉",
 "Проверить": "Check", "Следующий пост →": "Next post →",
 "🏁 Это был последний пост! Загляни в «Комментарии».": "🏁 That was the last post! Now open “Comments”.",
 "Пройти заново": "Try again", "Заполни все пропуски 🙂": "Fill in all the gaps 🙂",
 "+ to ${g.base} — тоже возможно, но по нашей таблице учим": "+ to ${g.base} is also possible, but in our table we learn",
 "— идеально! 🔥": "— perfect! 🔥",
 "Ты официальный грамматический модератор Reddit 🛡️": "You are an official Reddit grammar moderator 🛡️",
 "Неплохо! Ещё кружок — и бан для всех ошибок 😎": "Not bad! One more round and every mistake gets banned 😎",
 "Загляни в шпаргалку и попробуй ещё раз 💪": "Look at the cheat sheet and try again 💪",
 "Комментарий ${ci+1} из ${COMMENTS.length}": "Comment ${ci+1} of ${COMMENTS.length}",
 "✅ Всё правильно": "✅ All correct", "❌ Есть ошибка": "❌ There’s a mistake", "Дальше →": "Next →",
 "✔ Верно!": "✔ Right!", "✘ Не совсем.": "✘ Not quite.", "Тут всё правильно:": "It’s all correct:", "Правильно:": "Correct:",
 "Предпросмотр — результаты сохраняются только на этом устройстве.": "Preview: results are saved on this device only.",
 "Сохранено ✓": "Saved ✓", "Нет интернета — результаты сохранены на этом устройстве.": "No internet: results are saved on this device.",
 "Прошлый результат:": "Last result:", "С возвращением! Твои результаты загружены.": "Welcome back! Your results are loaded.",
 "Результаты сохраняются автоматически.": "Your results save automatically.",
 "После предлога → всегда doing.": "After a preposition → always doing.",
 # ---- lesson 2 ----
 "Когда смысл меняется · групповой чат · говорим": "When the meaning changes · group chat · speaking",
 "📌 Новое": "📌 New", "🔀 Два смысла": "🔀 Two meanings", "💬 Групповой чат": "💬 Group chat", "🗣 Говорим": "🗣 Speaking", "✍️ Про меня": "✍️ About me",
 "В первой части ты учила: после одних глаголов <b>to do</b>, после других <b>doing</b>. Но есть глаголы, где можно и так и так — <b>и смысл меняется</b>.":
   "In part 1 you learnt: some verbs take <b>to do</b>, others take <b>doing</b>. But some verbs can take both — <b>and the meaning changes</b>.",
 "💡 Подсказка:": "💡 Tip:",
 "<b>doing</b> смотрит <b>назад</b> (это уже было), <b>to do</b> смотрит <b>вперёд</b> (это надо сделать).":
   "<b>doing</b> looks <b>back</b> (it already happened), <b>to do</b> looks <b>forward</b> (it still needs to happen).",
 ": try to open = пытаться (сложно); try opening = попробовать как вариант («а если так?»).":
   ": try to open = make an effort (it’s hard); try opening = test it as an option (“what if I do this?”).",
 "И ещё: <b>doing</b> может быть подлежащим:": "And one more: <b>doing</b> can be the subject:",
 "Прочитай ситуацию. Какое предложение ей подходит? Каждый правильный ответ = ⭐": "Read the situation. Which sentence fits it? Every correct answer = ⭐",
 "Друзья планируют поездку в Лиссабон. Впиши правильную форму глагола в скобках: <b>to do</b>, <b>doing</b> или <b>do</b>. Потом «Проверить».":
   "Friends are planning a trip to Lisbon. Write the correct form of the verb in brackets: <b>to do</b>, <b>doing</b> or <b>do</b>. Then press “Check”.",
 "🃏 Карточки: 60 секунд": "🃏 Cards: 60 seconds",
 "Вытяни карточку и говори минуту. Обязательно используй глагол в рамке. Учитель задаёт follow-up вопросы.":
   "Draw a card and speak for one minute. Use the verb in the box. Your teacher asks follow-up questions.",
 "Нажми «Новая карточка»": "Press “New card”", "🎲 Новая карточка": "🎲 New card", "⏱ Старт": "⏱ Start",
 "Выбери и объясни:": "Choose and explain:", "Ещё →": "More →",
 "🚩 Red flags: первое свидание / новая работа": "🚩 Red flags: a first date / a new job",
 "Расставь от самого ужасного (1) до «ну, терпимо». Потом обсудите:": "Rank them from the worst (1) to “well, I can live with it”. Then discuss:",
 "Добавь свой флаг!": "Add your own flag!", "💘 Свидание": "💘 Date", "💼 Работа": "💼 Job", "+ Добавить": "+ Add",
 "Закончи предложения про себя — правда или почти правда 🙂 Это потом обсудим на уроке.":
   "Finish the sentences about yourself — true or almost true 🙂 We’ll talk about them in class.",
 "помню, как это было (прошлое)": "I remember it happening (past)", "не забудь сделать (будущее)": "don’t forget to do it (future)",
 "не забуду, как это было": "I won’t forget how it was", "забыла сделать": "I didn’t do it — it slipped my mind",
 "перестала": "I quit", "остановилась, чтобы купить": "I stopped in order to buy",
 "жалею, что сделала": "I’m sorry I did it", "с сожалением сообщаем (официально)": "we are sorry to tell you (formal)",
 "попробуй как вариант": "test it as an option", "пытаюсь (это сложно)": "I make an effort (it’s hard)",
 "🔑 Ты точно закрыла дверь утром — и прямо помнишь этот момент.": "🔑 You locked the door this morning — you clearly remember that moment.",
 "📞 Мама просила позвонить врачу. Ты не забыла и позвонила.": "📞 Your mum asked you to call the doctor. You didn’t forget, and you called.",
 "🚬 Твой брат больше не курит. Уже год.": "🚬 Your brother doesn’t smoke any more. For a year now.",
 "⛽ По дороге в Лиссабон вы остановились на заправке выпить кофе.": "⛽ On the way to Lisbon you stopped at a petrol station for a coffee.",
 "🖨 Принтер не работает. Коллега советует: «А выключи и включи!»": "🖨 The printer isn’t working. A colleague says: “Turn it off and on again!”",
 "😴 Сосед сверху делает ремонт. Ты лежишь и не можешь уснуть.": "😴 Your upstairs neighbour is renovating. You’re lying in bed and can’t fall asleep.",
 "🛒 Пришла домой без хлеба, хотя он был в списке.": "🛒 You came home without bread, but it was on your list.",
 "🗼 Первый раз в Париже, 2015. Ты до сих пор помнишь этот вид.": "🗼 Your first time in Paris, 2015. You still remember the view.",
 "😬 Ты сказала начальнику, что его идея скучная. Теперь тебе стыдно.": "😬 You told your boss his idea was boring. Now you feel bad about it.",
 "✈️ Сообщение авиакомпании: рейс отменён.": "✈️ A message from the airline: the flight is cancelled.",
 "💬 Подруга перед свиданием: «Только не говори про бывшего!»": "💬 Your friend before a date: “Just don’t talk about your ex!”",
 "🏋️ Ты раньше ходила в спортзал, но уже месяц не ходишь.": "🏋️ You used to go to the gym, but you haven’t been for a month.",
 "Отлично чувствуешь разницу!": "You really feel the difference!", "Посмотри ещё раз вкладку «Новое» 💪": "Look at the “New” tab again 💪",
 "· у тебя:": "· you wrote:", "Карточка ${cn} / ${cq.length}": "Card ${cn} / ${cq.length}",
 # ---- homework ----
 "💼 Истории": "💼 Stories", "✍️ Твой пост": "✍️ Your post",
 "Все правила — в таблице. Открой её в соседней вкладке и подглядывай, если сомневаешься 🙂": "All the rules are in the table. Open it in another tab and check it when you’re not sure 🙂",
 "📖 Открыть таблицу «to do or doing?»": "📖 Open the table “to do or doing?”", "В этой домашке встретятся:": "In this homework you’ll meet:",
 "глаголы из урока 1 · remember / forget / stop / try / regret · предлоги + doing (good at, afraid of, used to, look forward to…) · too / enough + to do · to do = «чтобы» · doing как подлежащее · It is important to…":
   "verbs from lesson 1 · remember / forget / stop / try / regret · prepositions + doing (good at, afraid of, used to, look forward to…) · too / enough + to do · to do = “in order to” · doing as the subject · It is important to…",
 "Напиши свой пост (80–120 слов) на одну тему:": "Write your own post (80–120 words) on one topic:",
 ". Можно немного придумать 😉 Используй минимум": ". You can invent a little 😉 Use at least", "6 конструкций": "6 patterns",
 "из списка — они отмечаются сами, когда ты их пишешь.": "from the list — they get ticked by themselves when you write them.",
 "0 слов": "0 words",
 "forget to do = забыть сделать · forget doing = забыть (или «никогда не забуду»), как это было.": "forget to do = not do something you needed to do · forget doing = forget (or “I’ll never forget”) how it was.",
 "remember doing = помню, как было (прошлое) · remember to do = не забыть сделать.": "remember doing = I remember how it was (past) · remember to do = don’t forget to do it.",
 "try doing = попробовать как вариант · try to do = пытаться (это сложно).": "try doing = test it as an option · try to do = make an effort (it’s hard).",
 "regret doing = жалею, что сделала · regret to inform = с сожалением сообщаем (официально).": "regret doing = I’m sorry I did it · regret to inform = we are sorry to tell you (formal).",
 "Зачем? Чтобы… → to do (цель).": "Why? In order to… → to do (purpose).", "Подлежащее в начале предложения → doing.": "Subject at the start of a sentence → doing.",
 "be used to + doing (to — предлог!).": "be used to + doing (to is a preposition here!).", "look forward to + doing (to — предлог!).": "look forward to + doing (to is a preposition here!).",
 "— be used to + doing (to здесь предлог)": "— be used to + doing (to is a preposition here)", "forget + to do = забыть сделать ✔": "forget + to do = not do something you needed to ✔",
 "doing как подлежащее ✔": "doing as the subject ✔", "— после предлога → doing": "— after a preposition → doing",
 "try + doing = попробуй как вариант ✔": "try + doing = test it as an option ✔", "remember + doing = помню, как было ✔": "remember + doing = I remember how it was ✔",
 "— цель (чтобы) → to do": "— purpose (in order to) → to do",
 "🏁 Последняя история! Дальше — «Комментарии» и «Твой пост».": "🏁 That was the last story! Next: “Comments” and “Your post”.",
 "Грамматика как у senior-дизайнера 🛡️": "Grammar of a senior PM 🛡️", "предлог + doing": "preposition + doing", "to do = чтобы": "to do = in order to",
 "doing как подлежащее": "doing as the subject", "Конструкций:": "Patterns:", " слов'": " words'",
}

HW_HEAD = {
 "Как дизайнеры ищут работу · повторяем to do / doing": "How project managers find jobs · to do / doing review",
 "6 историй дизайнеров о поиске работы — советы и смешные случаи. Выбери правильную форму в каждом пропуске и нажми «Проверить». Подсказка выделена жёлтым: это глагол, предлог или конструкция, от которой зависит форма.":
   "6 stories from project managers about finding a job — tips and funny moments. Choose the correct form in each gap and press “Check”. The yellow word is the verb, preposition or pattern that decides the form.",
 "Дизайнеры оставили комментарии — некоторые с ошибками. Решай: всё правильно или есть ошибка?": "Project managers left comments — some with mistakes. Decide: is it all correct, or is there a mistake?",
 "как ты нашла свою работу": "how you found your job", "смешной случай на собеседовании или работе": "a funny moment at an interview or at work",
 "3 совета junior-дизайнеру": "3 tips for a junior project manager", "r/UXJobHunt": "r/PMJobHunt",
}

POSTS_PM = r'''const POSTS = [
 {sub:'projectmanagement', user:'from_spreadsheets_to_pm', ups:'4.2k',
  title:'How I became a project manager (after 97 applications)',
  text:"I **decided** {change|changing|to|decide} my career at 31. I was an office administrator, and I **enjoyed** {organise|organising|ing|enjoy} everybody's chaos in one spreadsheet. I **spent** six months {learn|learning|ing|spend time} Jira and Scrum on YouTube. Then I **started** {send|sending|ing|start} applications. 97 of them! I still **remember** {get|getting|ing|remember} my first «no». But I **refused** {give up|giving up|to|refuse}. My tip: **stop** {apply|applying|ing|stop} everywhere. Choose 10 companies you really like and **try** {write|writing|ing|try} a short personal message to each one. That's how I **managed** {get|getting|to|manage} my job.",
  top:{u:'senior_pm_mentor', t:'Love this. Admin work is real project work: deadlines, people, budgets.'}},
 {sub:'careerguidance', user:'my_dog_runs_standups', ups:'11.7k',
  title:'My dog joined my job interview. I got the job.',
  text:"Last week I had an online interview for a project coordinator job. I **was looking forward to** {show|showing|ing|look forward to} my project plan. I **remembered** {charge|charging|to|remember} my laptop, but I **forgot** {close|closing|to|forget} the door. In the middle of my presentation, my dog jumped on the sofa and **started** {bark|barking|ing|start} at the screen. I **couldn't help** {laugh|laughing|ing|can't help}. The head of delivery smiled and **asked** me {introduce|introducing|to|ask} «my stakeholder». Two days later they called with an offer. {be|being|ing|subject} yourself really works!",
  top:{u:'delivery_lead_with_cat', t:'The dog is now Head of Stakeholder Happiness.'}},
 {sub:'projectmanagement', user:'hires_pms_for_a_living', ups:'6.9k',
  title:'CV tips from a hiring manager (I read 50 PM CVs a week)',
  text:"1. **It's important** {show|showing|to|it + adj} results, not only a list of tools. 2. **Avoid** {add|adding|ing|avoid} ten projects: three good ones are **enough** {show|showing|to|enough} your skills. 3. **Don't forget** {write|writing|to|forget} your role. What did YOU do? 4. Many juniors **are afraid of** {talk|talking|ing|be afraid of} about failed projects. Don't be! 5. Use real numbers {explain|explaining|to|purpose} your results: «We delivered two weeks early». 6. **Practise** {present|presenting|ing|practice} one project in five minutes. 7. **It's worth** {ask|asking|ing|be worth} a friend for honest feedback before you send it.",
  top:{u:'junior_pm_kyiv', t:'Saving this! Point 4 is so true, I always hide the project that went wrong.'}},
 {sub:'jobs', user:'asked_200_pms', ups:'15.3k',
  title:'I asked 200 project managers how they got their first PM job. The best answers:',
  text:"• «I **offered** {organise|organising|to|offer} my friend's wedding. Her brother was a COO.» • «I **stopped** {scroll|scrolling|ing|stop} LinkedIn and went to a local meetup. I **happened** {sit|sitting|to|happen} next to my future boss.» • «I **suggested** {fix|fixing|ing|suggest} a messy process at my old job. My manager gave me the whole project.» • «My mum **made** me {go|going|bare|make} to my cousin's birthday party. The cousin was a delivery director.» • «I'm **good at** {make|making|ing|be good at} people agree. A start-up **let** me {run|running|bare|let} one small launch, and later all their launches.» Conclusion: there's **no point in** {wait|waiting|ing|no point in} for the perfect job ad.",
  top:{u:'birthday_networking_pro', t:'Note to self: go to more family parties 😂'}},
 {sub:'projectmanagement', user:'week_one_junior_pm', ups:'3.8k',
  title:'My first week as a junior PM: what nobody tells you',
  text:"I **expected** {plan|planning|to|expect} big projects all day. Reality: I **spend** most of my time {sit|sitting|ing|spend time} in meetings. I'm **not used to** {get|getting|ing|be used to} 40 Slack messages before lunch. My lead **asked** me {update|updating|to|ask} 300 tickets in Jira. Fun! But I **don't mind** {do|doing|ing|mind} boring tasks, because I **want** {learn|learning|to|want}. On Tuesday I was **too nervous** {ask|asking|to|too} a question in the stand-up, so I asked ChatGPT instead 😅 Now I **regret** {not ask|not asking|ing|regret} the team. Seniors actually love questions!",
  top:{u:'pmo_lead_kate', t:'As a lead: please ask! A 2-minute question saves 2 days of work.'}},
 {sub:'careerguidance', user:'perfectionist_in_recovery', ups:'9.1k',
  title:'My worst (and funniest) interview answer ever',
  text:"I **prepared** {answer|answering|to|prepare} every possible question. I **practised** {say|saying|ing|practice} «My biggest weakness is perfectionism» in the mirror. At the interview HR asked: «Do you **enjoy** {work|working|ing|enjoy} in a team?» I said: «Yes, I love perfectionism!» Silence. I **tried** {explain|explaining|to|try}, but it only got worse. On the way home I **stopped** {buy|buying|to|stop} ice cream (therapy 🍦). Two days later they called: they **would like** {invite|inviting|to|would like} me to the second round. They said they **appreciated** {have|having|ing|appreciate} a good laugh.",
  top:{u:'hr_with_humour', t:'As an HR person: honest and funny beats perfect every time.'}}
];
'''
COMMENTS_PM = r'''const COMMENTS = [
 {u:'rejected_but_ok', a:'📭', t:"I'm used to get rejections. It's part of the game.", ok:false, fix:"used to <b>getting</b> — be used to + doing (to is a preposition here)"},
 {u:'linkedin_coach', a:'💼', t:"Don't forget to update your LinkedIn headline!", ok:true, fix:'forget + to do = not do something you needed to ✔'},
 {u:'curious_recruiter', a:'👀', t:"I'd love seeing your project plan! Can you share it?", ok:false, fix:"I'd love <b>to see</b> — would love + to do"},
 {u:'side_project_fan', a:'🛠️', t:"It's worth running a small project for a local charity.", ok:true, fix:'be worth + doing ✔'},
 {u:'self_taught_pm', a:'📚', t:'I spent two months to learn Jira before my first job.', ok:false, fix:'spent two months <b>learning</b> — spend time + doing'},
 {u:'risk_nerd', a:'🔍', t:'Learning risk management changed my career.', ok:true, fix:'doing as the subject ✔'},
 {u:'agency_dreams', a:'🏢', t:"I'm thinking of to apply to a big IT company.", ok:false, fix:'thinking of <b>applying</b> — after a preposition → doing'},
 {u:'demo_tip', a:'🎬', t:'Try adding a one-page project summary to your CV.', ok:true, fix:'try + doing = test it as an option ✔'},
 {u:'dog_owner_2', a:'🐕', t:'My dog also enjoys to join my Zoom calls.', ok:false, fix:'enjoys <b>joining</b> — enjoy + doing'},
 {u:'shy_coordinator', a:'🙈', t:"I'm too shy to post my achievements on LinkedIn.", ok:true, fix:'too + adjective + to do ✔'},
 {u:'follow_up_fan', a:'📨', t:'My mentor suggested to send a follow-up message after three days.', ok:false, fix:'suggested <b>sending</b> — suggest + doing'},
 {u:'numbers_person', a:'📊', t:'I remember sending 200 applications and getting only 3 answers.', ok:true, fix:'remember + doing = I remember how it was ✔'},
 {u:'cv_police', a:'📄', t:'Recruiters avoid to read long CVs. Keep it to two pages!', ok:false, fix:'avoid <b>reading</b> — avoid + doing'},
 {u:'meetup_lover', a:'🍕', t:'I went to a PM meetup for meeting new people.', ok:false, fix:'went to a meetup <b>to meet</b> — purpose (in order to) → to do'},
 {u:'no_free_work', a:'💸', t:"I can't afford working for free anymore.", ok:false, fix:"can't afford <b>to work</b> — afford + to do"},
 {u:'monday_newbie', a:'🎉', t:"I'm really looking forward to starting my new job on Monday!", ok:true, fix:'look forward to + doing ✔'}
];
'''

def common(t, lesson_old, lesson_new):
    t = t.replace(A_CODE, O_CODE).replace('LESSON="%s"' % lesson_old, 'LESSON="%s"' % lesson_new)
    t = t.replace('href="grammar-gerund-infinitive.html"', 'href="%s"' % GRAMMAR)
    return t

def tr(t, extra=None):
    d = dict(TR); d.update(extra or {})
    for k in sorted(d, key=len, reverse=True):
        t = t.replace(k, d[k])
    return t

def finish(t, name):
    t = re.sub(r'<html lang="ru"', '<html lang="en"', t)
    left = sorted(set(re.findall(r'[^<>"`\'\n]*[А-Яа-яЁёІіЇїЄє][^<>"`\'\n]*', t)))
    if left: print("LEFT in", name, left)
    assert A_CODE not in t
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(t)
    print("ok", name)

src = lambda f: open(os.path.join(SRC, f), encoding="utf-8").read()
# lesson 1
t = common(src("gerund-infinitive.html"), "GE B1 Gerund vs Infinitive: Reddit Drama", "GE Oleksandra Gerund vs Infinitive: Reddit Drama")
finish(tr(t), "reddit-drama.html")
# lesson 2
t = common(src("gerund-infinitive-2.html"), "GE B1 Gerund vs Infinitive 2: Group Chat", "GE Oleksandra Gerund vs Infinitive 2: Group Chat")
t = tr(t)
t = re.sub(r"\bAnna\b", "Emma", t)
finish(t, "reddit-drama-2.html")
# homework (project managers)
t = common(src("homework-gerund-infinitive.html"), "GE B1 Gerund vs Infinitive: Homework UX", "GE Oleksandra Gerund vs Infinitive: Homework PM")
t = re.sub(r"const POSTS = \[.*?\n\];\n", lambda m: POSTS_PM, t, count=1, flags=re.S)
t = re.sub(r"const COMMENTS = \[.*?\n\];\n", lambda m: COMMENTS_PM, t, count=1, flags=re.S)
t = tr(t, HW_HEAD)
t = t.replace("Homework UX", "Homework PM")
finish(t, "reddit-homework-pm.html")
