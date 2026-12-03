"""Teacher's Book B1 · 1.2 Careers advice (UA) — повний скрипт уроку 1:1 (Тарас), 60 хв.
Формат: що кажеш ти → що робить / відповідає він (очікувано) → що виправляти.
Imported by build_b1_teacher.py: O12, S12 = build(blk, ul, say, step)."""

def build(blk, ul, say, step):
    def T(*xs):   # teacher lines
        return blk("start", "🗣 Ти кажеш", say(xs))
    def A(html):  # expected student answer
        return blk("ans", "✅ Очікувана відповідь Тараса", html)
    def F(xs):    # what to correct
        return blk("watch", "✏️ Якщо каже так — виправ", ul(xs))
    def D(html):  # what he does
        return blk("run", "👉 Що він робить", html)
    def G(t):    # outcome
        return blk("aim", "🎯 Outcome — навіщо цей крок", "<p>%s</p>" % t)
    def Q(h):    # task as the student sees it
        return blk("tgt", "📄 Завдання (як у студента на екрані)", h)
    def ol(xs): return "<ol>" + "".join("<li>%s</li>" % x for x in xs) + "</ol>"
    def sec(sid, title, time, *parts):
        return '<section id="%s" class="sec"><div class="bsec">%s <span class="time">⏱ %s</span></div>%s</section>' % (sid, title, time, "".join(parts))

    O = ('<div class="bsec">Урок 1.2 Careers advice · як урок іде від початку до кінця</div>' +
     blk("big", "Сенс уроку одним реченням",
      "<p><b>Минулого разу він назвав свої навички словами. Сьогодні вчиться доводити їх фактами — історіями, як на співбесіді.</b></p>"
      "<p>Не «I’m a team player», а «A colleague wanted to rewrite the module before the release. I talked to him, and we released on time».</p>"
      "<p>Наприкінці уроку в нього є 2 готові історії для співбесіди і він знає, що змінити у своєму LinkedIn.</p>") +
     blk("run", "План (60 хв)", ul([
      "<b>0–3</b> Привітання",
      "<b>3–5</b> Що сьогодні робимо і навіщо",
      "<b>5–10</b> Warm-up: повторення 1.1",
      "<b>10–25</b> Його історії вголос (співбесіда)",
      "<b>25–28</b> Lead-in: LinkedIn",
      "<b>28–35</b> Video: 5 порад для LinkedIn (Jeff Su)",
      "<b>35–42</b> Listening: радіо-шоу з рекрутеркою (тільки 4 і 5)",
      "<b>42–48</b> Граматика порад (7A і 8)",
      "<b>48–55</b> Speaking: профіль Олени і його LinkedIn",
      "<b>55–60</b> Помилки, домашка, до побачення",
      "Listening 2 (упр. 9–11) і ★ Advanced → домашка."])) +
     blk("watch", "Правило виправлень на весь урок", ul([
      "<b>Одразу</b> — тільки: минулий час (<i>I talked</i>, не <i>I am talk</i>), -ing / to, a / the. Не пояснюй — повтори початок фрази з інтонацією питання: «Three weeks ago I… ?» — він сам виправить.",
      "<b>Усе інше</b> записуй собі і розбери в кінці (55–60).",
      "Після кожного свого питання — 5 секунд мовчки."])))

    S = []
    S.append(("a1", "0–3 Привіт", sec("a1", "Привітання", "3 хв",
      G("Розігрів: він говорить англійською з першої хвилини, ти чуєш, з якими помилками він сьогодні прийшов."),
      T("Hi Taras! How are you?", "How’s your day going?", "Did you do anything interesting since Monday?"),
      A("<p>Вільна відповідь, 2–4 речення. Наприклад: <i>I’m fine, thanks. Today I’m working from home. On Tuesday I had a long meeting…</i></p>"),
      F(["<i>Yesterday I am work</i> → <b>Yesterday I worked</b>",
         "<i>I not have time</i> → <b>I didn’t have time</b>",
         "<i>in this week</i> → <b>this week</b>"]))))
    S.append(("a2", "3–5 Мета", sec("a2", "Що сьогодні робимо і навіщо", "2 хв",
      G("Він розуміє, до чого ми йдемо: від «я маю навички» до «я доводжу навички фактами, як на співбесіді»."),
      T("Last time you named your skills: flexible, team player, can-do attitude.",
        "But at an interview everybody says “I’m a team player”. Recruiters don’t remember it.",
        "So today you’ll learn to <b>prove</b> your skills – with real stories, with facts. Like at an interview in an American company.",
        "Rule of the day: <b>show, don’t tell</b>.",
        "First we’ll practise your stories from the homework. Then we’ll listen to a recruiter, learn how to give advice, and fix a LinkedIn profile.",
        "OK? Any questions?"),
      blk("run", "🇺🇦 Якщо не зрозумів — коротко українською",
        "<p>«Минулого разу ти назвав свої навички. Але на співбесіді всі кажуть ‘я командний гравець’, і рекрутер це не запам’ятовує. Сьогодні вчимося доводити навички фактами — короткими історіями. Це те, що в тебе спитають на співбесіді.»</p>"))))
    S.append(("a3", "5–10 Warm-up", sec("a3", "Warm-up · повторення 1.1 (екран Warm-up)", "5 хв",
      G("Повторюємо граматику й навички з 1.1, щоб використати їх сьогодні в історіях."),
      Q("<p><b>R A</b> Quick recap of last lesson. Choose the correct option.</p>" + ol([
        "I’m interested ___ AI tools. <i>(in / to)</i>", "I enjoy ___ new things. <i>(to learn / learning)</i>",
        "I decided ___ my profile. <i>(to update / updating)</i>", "I work in ___ distributed team. <i>(a / the)</i>",
        "Right now I ___ on a new feature. <i>(work / ’m working)</i>", "I usually ___ code in the morning. <i>(review / am reviewing)</i>"]) +
        "<p><b>R B</b> Name 5 transferable skills from 1.1 you have. Give one fact for each.</p>"),
      T("Let’s start with a quick recap. Open the lesson, Warm-up, exercise R A.",
        "Read each sentence aloud and choose the answer."),
      D("<p>Читає 6 речень, вибирає варіант, натискає Check. Якщо помиляється — питаєш «Why?», правило каже він.</p>"),
      A("<p>1 I’m interested <b>in</b> AI tools. · 2 I enjoy <b>learning</b> new things. · 3 I decided <b>to update</b> my profile. · "
        "4 I work in <b>a</b> distributed team. · 5 Right now I<b>’m working</b> on a new feature. · 6 I usually <b>review</b> code in the morning.</p>"
        "<p><b>Чому:</b> 1 interested + in · 2 enjoy + -ing · 3 decide + to · 4 a = одна команда з багатьох · 5 right now → be + -ing · 6 usually → Present Simple.</p>"),
      T("Good. Now R B: name three transferable skills you have. Give one fact for each."),
      A("<p><i>I’m flexible – last month I changed my plan when the client changed the requirements.<br>"
        "I’m dependable – I always finish my tasks before the deadline.<br>"
        "I have a can-do attitude – I took a project nobody wanted and finished it.</i></p>"),
      F(["<i>I am flexibility</i> → <b>I’m flexible</b> / <b>I showed flexibility</b>",
         "<i>last month I change</i> → <b>last month I changed</b>"]))))
    S.append(("a4", "10–25 Історії", sec("a4", "Його історії вголос — співбесіда", "15 хв",
      G("Він розповідає 2 історії зі свого досвіду за 2 хвилини, без тексту, за схемою: на кону → рішення → результат з числом → висновок. Це головна навичка для співбесіди."),
      Q("<p>Його домашка, крок <b>5D Story bank</b>: <i>Write 3 short stories from your work (4–5 sentences each): a conflict, a failure, a hard decision. Use the 4 steps: what was at stake · what I decided and why · what happened (+ a number) · what I learned.</i></p>"
        "<p>На уроці він їх <b>не читає</b> — розповідає з пам’яті.</p>"),
      blk("big", "Що це таке",
        "<p>У домашці (крок 5D) він <b>написав</b> 3 короткі історії зі своєї роботи. Зараз ти — інтерв’юер, а він розповідає їх <b>усно, без тексту</b>, по 2 хвилини. "
        "Схема кожної історії: <b>що було на кону → що я вирішив → що сталося (число) → чого навчився</b>.</p>"),
      T("Now let’s practise for a real interview. I’m the interviewer from an American company.",
        "Please close your homework – no notes. You have two minutes for each story. I won’t interrupt you.",
        "Remember the four steps: what was at stake, what you decided, what happened, what you learned.",
        "First question: <b>Tell me about a time you had a conflict with a colleague.</b>"),
      A("<p><b>Історія 1 — конфлікт з колегою</b> (з його домашки):</p>"
        "<p><i>Three weeks before a release, a colleague wanted to rewrite the whole module. Comments in code review didn’t work, so I decided to talk to him one-to-one. "
        "We agreed to refactor only two classes. As a result, we released on time. I learned that a short talk is better than ten comments.</i></p>"),
      T("Thank you. A few questions:",
        "Why did you decide to talk to him one-to-one?",
        "What exactly did <b>you</b> do – not the team?",
        "How did your colleague react?"),
      A("<p><i>Because comments in code review took too much time. / I suggested refactoring only two classes. / At first he wasn’t happy, but then he agreed.</i></p>"),
      T("Good. One thing that was strong, one thing to improve: … (наприклад: “You gave a clear result. Next time say <i>I decided</i>, not <i>we decided</i>.”)",
        "Second question: <b>Tell me about a time something went wrong. What did you learn?</b>"),
      A("<p><b>Історія 2 — помилка:</b></p>"
        "<p><i>Our team spent two hours on manual testing every day. I decided to automate everything with UI tests, because I wanted full coverage fast. "
        "But 20% of the tests failed randomly, and nobody trusted them. Now I always start with a small pilot.</i></p>"),
      T("What would you do differently today?", "Give me a number – how much time do you save now?"),
      A("<p><i>I would start with ten stable tests, not all of them. / Now we save about an hour a day.</i> (число — будь-яке реальне, головне щоб було)</p>"),
      T("★ If we have time: <b>Tell me about a hard decision you made.</b>"),
      A("<p><b>Історія 3 — складне рішення:</b> <i>We had four weeks to prepare a demo of a voice MVP. There were two options. I chose one quickly and cut the scope, so we showed the demo on time.</i></p>"),
      F(["<i>We decided…</i> (про своє рішення) → <b>I decided…</b> — інтерв’юер наймає його, не команду",
         "<i>Colleague want to rewrite</i> → <b>A colleague wanted to rewrite</b> (минулий час + a)",
         "<i>I am talk with him</i> → <b>I talked to him</b>",
         "<i>We release in time</i> → <b>We released on time</b> (on time = вчасно)",
         "<i>Tests failed random</i> → <b>failed randomly</b>",
         "<i>I learn that</i> → <b>I learned that</b>",
         "Немає числа в результаті → питай «Give me a number.»"]))))
    S.append(("a5", "25–28 Lead-in", sec("a5", "Lead-in · упр. 1–2 (екран Lead-in)", "3 хв",
      G("Переходимо до теми книги: онлайн-профіль — перше, що бачить рекрутер."),
      Q("<p><b>1</b> Discuss the questions.</p>" + ol([
        "Can you name three or four different professional or social platforms that people in IT use?",
        "What role does LinkedIn (or GitHub, Djinni, X…) play in finding a new job in tech?",
        "What information does a profile on a professional networking site usually have?",
        "Is there anything you should avoid putting in an online profile? What? Why?"]) +
        "<p><b>2</b> Have you ever received any advice about your career? Talk about: who gave it to you · what he/she said · if the advice was useful.</p>"),
      T("Great. Now let’s move to the book. You told me stories – but recruiters often see you first on LinkedIn.",
        "What platforms do people in IT use to find a job?",
        "What should you never put in your LinkedIn profile?",
        "Has anyone ever given you advice about your career? Was it useful?"),
      A("<p><i>LinkedIn, GitHub, Djinni, DOU. / You shouldn’t put your salary or personal problems. Old photos. / Yes, my team lead told me to learn English – it was useful.</i></p>"),
      F(["<i>advices</i> → <b>advice</b> (без -s) / <b>a piece of advice</b>",
         "<i>He told me learn</i> → <b>He told me to learn</b>"]))))
    S.append(("av", "28–35 Video", sec("av", "Video · 5 must-know LinkedIn profile tips (екран Video)", "7 хв",
      G("Він бачить конкретні, перевірені даними поради для LinkedIn і вирішує, що змінить у своєму профілі. Це готує ґрунт для Speaking у кінці уроку."),
      Q("<p><b>V A</b> Watch the video. Write down the tips. Which tip surprised you?</p>"
        "<p><b>V B</b> Look at your own LinkedIn. Which tip will you follow first? Why?</p>"
        "<p>Відео: Jeff Su, <a href='https://www.youtube.com/watch?v=B4OhuzwLc9o' target='_blank'>5 MUST-KNOW LinkedIn Profile Tips for Job Seekers</a> (~8 хв, можна 0.9 швидкості, субтитри CC). "
        "Якщо часу мало — дивіться до 4-ї поради.</p>"),
      T("Recruiters find you on LinkedIn first. Let’s watch a short video with five tips. Write down the tips while you watch.",
        "OK, what are the five tips?",
        "Which tip surprised you?",
        "Look at your own LinkedIn. Which tip will you follow first? Why?"),
      A("<p><b>5 порад з відео:</b></p><ol>"
        "<li><b>Photo and banner</b> — професійне фото (усмішка, голова і плечі) і фон-банер.</li>"
        "<li><b>Headline</b> — не тільки посада, а посада + одне речення про те, яку цінність ти даєш.</li>"
        "<li><b>About section keywords</b> — взяти ключові слова з 10+ вакансій: LinkedIn шукає як Google.</li>"
        "<li><b>Skills</b> — додати 5 навичок і отримати хоча б одне endorsement на кожну.</li>"
        "<li><b>Custom URL</b> — короткий власний лінк; CV з лінком на LinkedIn отримують відповідь на 71% частіше.</li></ol>"
        "<p>Цифра з відео: All-Star профілі в <b>40 разів</b> частіше отримують повідомлення від рекрутерів.</p>"
        "<p>Очікувано від нього: <i>The headline tip surprised me – my headline is just “.NET Developer”. I’ll add one sentence about what I do. / I should add keywords from job descriptions to my About section.</i></p>"),
      F(["<i>It surprised me that…</i> ✓, але <i>I was surprising</i> → <b>I was surprised</b>",
         "<i>I will follow the tip about headline</i> → <b>the tip about the headline</b>",
         "<i>I should to add</i> → <b>I should add</b>"]))))
    S.append(("a6", "35–42 Listening", sec("a6", "Listening · Tech Careers Live, упр. 3–6 (екран Listening)", "7 хв (якщо мало часу — тільки 4 і 5)",
      G("Він чує від справжньої рекрутерки ту саму ідею — show, don’t tell — і тренує розуміння на слух."),
      Q("<p><b>3</b> A junior developer has called <i>Tech Careers Live</i>, a phone-in show with a tech recruiter, to ask how he can make his LinkedIn profile more noticeable. 1 What advice do you think he gets? 2 What advice would you give?</p>"
        "<p><b>4</b> Listen (🎧 1.01). Were any of your ideas mentioned? What advice did the host give?</p>"
        "<p><b>5</b> Listen again. True or false?</p>" + ol([
        "Dan has recently had a job interview.", "He doesn’t know how to make contacts in his industry.",
        "Jenny doesn’t recommend using professional networking sites.", "Dan wants advice about how to improve his online profile.",
        "Jenny asks Dan for specific examples that show his qualities.", "Dan has experience in web design.",
        "At weekends he teaches adults how to climb.", "He liked Jenny’s advice."]) +
        "<p><b>6</b> How could you follow Jenny’s advice? What do you do that shows transferable skills?</p>"
        "<p><b>Про що аудіо:</b> Dan — junior-розробник, розсилає CV, ніхто не відповідає. Jenny: прибери «hard-working, team player», дай приклади. Виявляється, він зробив сайт (web design) і по вихідних вчить <b>дітей</b> лазити по скелях (не дорослих). Порада йому подобається.</p>"),
      T("Now we’ll listen to a radio show. A junior developer, Dan, calls a tech recruiter, Jenny. Nobody notices his LinkedIn profile.",
        "Before we listen: what advice do you think she gives him? What would you say to him?"),
      A("<p><i>She probably says he should add projects. / I would tell him to add numbers and results.</i></p>"),
      T("Let’s listen. Were your ideas mentioned?"),
      D("<p>Слухаєте аудіо 1.01 один раз (кнопка ▶ на екрані).</p>"),
      T("What advice did Jenny give?"),
      A("<p><i>Don’t use words like hard-working and team player. Show, don’t tell – give real examples and results.</i></p>"),
      T("Now exercise 5: true or false. Do it on your own, then press Check."),
      A("<p>1 F · 2 F · 3 F · 4 T · 5 T · 6 T · 7 F · 8 T</p>"
        "<p>Якщо помилився — «Why?» і переслухайте потрібне місце.</p>"),
      T("Exercise 6: what do you do at work that shows a transferable skill? Give me two examples."),
      A("<p><i>I review my colleagues’ pull requests every day – that shows critical thinking. / I explain tasks to junior developers – that shows communication.</i></p>"),
      F(["<i>She said him</i> → <b>She told him</b> / <b>She said that…</b>",
         "<i>that shows I’m good in</i> → <b>good at</b>"]))))
    S.append(("a7", "42–48 Граматика", sec("a7", "Граматика порад · упр. 7–8 (екрани Grammar)", "6 хв (7A і 8; 7C — якщо є час)",
      G("Він дає поради правильними фразами і не плутає форму дієслова після них (його фокус: -ing чи to)."),
      Q("<p><b>7A</b> Complete with: <i>could · How · ought · should · Why don’t you · Why not try</i></p>" + ol([
        "___ deleting everything you’ve written about yourself?",
        "___ take your description of yourself and for each word, think of an example from your own experience?",
        "___ about telling me about something creative that you’ve done?",
        "You really ___ put that on your profile – you designed and built a website.",
        "You ___ consider putting something about that on your profile.",
        "You ___ to think outside the box."]) +
        "<p><b>7B</b> What verb form follows: How about · Why not try · Why don’t you · should · could · ought? (-ing / verb / to + verb)</p>"
        "<p><b>7C</b> Choose the correct option.</p>" + ol([
        "Why don’t you (send / to send) your CV to a few start-ups?", "How about (to set up / setting up) a GitHub portfolio?",
        "You should (to research / research) the companies you’re interested in.", "Why not try (make / making) a short demo video of your project?",
        "You ought (to spend / spending) some time improving your LinkedIn profile.", "You could (think / to think) about meeting some people who work in AI.",
        "What about (asking / to ask) your team lead for a recommendation?"]) +
        "<p><b>8</b> Correct the errors.</p>" + ol([
        "You shouldn’t to use words that explain the obvious – like hard-working.", "Why don’t you trying giving more details about your IT skills?",
        "Should you show your transferable skills rather than explaining them.", "What about join some online communities to make more contacts?",
        "Why not to try writing a blog about your experience?", "You could doing some open-source work, then add it to your profile.",
        "How about to include more information about your side projects?", "You ought give some information about the languages you speak."])),
      T("Jenny gives advice in different ways. Let’s look at how.",
        "Do exercise 7 A, B and C on your own and press Check."),
      A("<p><b>7A:</b> 1 Why not try · 2 Why don’t you · 3 How · 4 should · 5 could · 6 ought</p>"
        "<p><b>7C:</b> 1 send · 2 setting up · 3 research · 4 making · 5 to spend · 6 think · 7 asking</p>"),
      T("Now explain to me: why is it <i>How about <b>setting</b></i>, but <i>Why don’t you <b>send</b></i>?"),
      A("<p><i>After How about, What about and Why not try we use -ing. After Why don’t you, should and could – just the verb. After ought – to + verb.</i></p>"
        "<p>Якщо не може сформулювати — нехай прочитає рамку 📘 під вправою.</p>"),
      T("Exercise 8. Read each sentence aloud, find the mistake and tell me why."),
      A("<p>1 You shouldn’t <s>to</s> use · 2 Why don’t you <b>try</b> giving · 3 <b>You should</b> show (це не питання) · 4 What about <b>joining</b> · "
        "5 Why not <s>to</s> try · 6 You could <b>do</b> · 7 How about <b>including</b> · 8 You ought <b>to</b> give</p>"),
      T("Now give me one piece of advice for Dan. Use <i>How about…</i>"),
      A("<p><i>How about adding his web design project to his profile?</i></p>"),
      F(["<i>How about add</i> → <b>How about adding</b>",
         "<i>You should to</i> → <b>You should</b>",
         "<i>Why don’t you adding</i> → <b>Why don’t you add</b>"]))))
    S.append(("a8", "48–55 Speaking", sec("a8", "Speaking · профіль Олени і його LinkedIn, упр. 12–13", "7 хв",
      G("Він використовує поради в живій розмові: спершу для чужого профілю, потім — для свого LinkedIn."),
      Q("<p><b>12</b> Read the profile and give advice to Olena.</p>"
        "<p><b>Olena Koval · QA Engineer</b><br><i>“Hard-working and detail-oriented QA engineer with 3 years of experience. Team player with good communication skills. Passionate about quality. Looking for new opportunities.”</i><br>Skills: testing, Jira, SQL</p>"
        "<p><b>What Olena didn’t write:</b> she automated 300 regression tests and cut release testing from 2 days to 4 hours · she runs a monthly QA meetup in Lviv (40 people) · at weekends she teaches teenagers the basics of coding.</p>"
        "<p><b>13</b> Roleplay: A — backend developer, 6 years, LinkedIn has only job titles and technologies; B — knows tech recruiting, asks <i>What projects…? What results…? What do you do outside work?</i> and gives advice. Then change roles — A is you, with your real profile.</p>"),
      T("Now you are the recruiter. Look at Olena’s profile, exercise 12. I’m Olena.",
        "Hi! My profile isn’t working. Nobody writes to me. What should I change?"),
      D("<p>Він дає поради Олені. <b>Ти граєш Олену і сперечаєшся</b>, щоб він пояснював:</p>"
        "<p>🗣 <i>But I really am hard-working!</i><br>🗣 <i>Why should I write about the meetup? It’s not work.</i><br>🗣 <i>Teaching teenagers? That’s just a hobby.</i></p>"),
      A("<p><i>Why don’t you delete “hard-working”? Everybody writes it.<br>"
        "How about writing that you automated 300 tests? You cut testing from two days to four hours – that’s a great result.<br>"
        "You should mention the meetup – 40 people, it shows leadership.<br>"
        "You could add the teaching – it shows communication skills.</i></p>"),
      T("Great advice! Now let’s talk about <b>your</b> LinkedIn. I’m a tech recruiter.",
        "What’s in your profile now?",
        "What projects can you add? What results?",
        "What do you do outside work?"),
      A("<p>Його реальні відповіді. Чекаємо факти з числами: проєкти, команда, результати. Можна підказати: «Your conflict story – can it go in your About section?»</p>"),
      T("So, what’s the first thing you will change in your LinkedIn this week?"),
      A("<p><i>I’ll delete the list of adjectives and add two projects with results.</i></p>"),
      F(["<i>I will to add</i> → <b>I’ll add</b>",
         "<i>in my LinkedIn</i> → <b>on my LinkedIn</b> / <b>in my LinkedIn profile</b>"]))))
    S.append(("a9", "55–60 Кінець", sec("a9", "Помилки, домашка, до побачення", "5 хв",
      G("Він сам виправляє свої помилки з уроку, оцінює, що було легко/важко, і знає домашку."),
      T("Let’s look at some sentences from today. Can you find the mistake?"),
      D("<p>Покажи на екрані 3–4 його речення з уроку з помилками (з твоїх записів). Він виправляє сам.</p>"),
      T("What was easy today? What was hard?"),
      A("<p><i>The grammar was easy. Telling the stories without notes was hard.</i></p>"),
      T("For homework: exercises 9 to 11 – Dan calls Jenny again. And update one thing in your LinkedIn – show, don’t tell.",
        "I’ll put the homework in your Assignments, and your feedback will be on the Lesson feedback page.",
        "Great job today, Taras! See you on Monday. Bye!"),
      blk("watch", "Після уроку", ul([
        "Fireflies: перейменуй зустріч на «Taras», мова Multi-Language.",
        "Скинь мені транскрипт → зроблю фідбек і поставлю домашку в Assignments."])))))
    return O, S
