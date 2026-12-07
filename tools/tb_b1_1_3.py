"""Teacher's Book B1 · 1.3 Building rapport (UA) — повний скрипт уроку 1:1 (Тарас, 07.12), 60 хв."""

def build(blk, ul, say, step):
    def T(*xs): return blk("start", "🗣 Ти кажеш", say(xs))
    def A(h): return blk("ans", "✅ Очікувана відповідь Тараса", h)
    def F(xs): return blk("watch", "✏️ Якщо каже так — виправ", ul(xs))
    def D(h): return blk("run", "👉 Що він робить", h)
    def G(t): return blk("aim", "🎯 Outcome — навіщо цей крок", "<p>%s</p>" % t)
    def Q(h): return blk("tgt", "📄 Завдання (як у студента на екрані)", h)
    def sec(sid, title, time, *parts):
        return '<section id="%s" class="sec"><div class="bsec">%s <span class="time">⏱ %s</span></div>%s</section>' % (sid, title, time, "".join(parts))

    O = ('<div class="bsec">Урок 1.3 Building rapport · як урок іде від початку до кінця</div>' +
     blk("big", "Сенс уроку одним реченням",
      "<p><b>У 1.2 він навчився доводити навички історіями. Сьогодні — перші хвилини з новою командою: як налагодити контакт і звучати впевнено, а не зарозуміло.</b></p>"
      "<p>Для його цілі (робота в американській компанії): перший дзвінок з новою командою, знайомство з CTO, мітап. Ключ — <b>питати про них, слухати, ставити уточнюючі питання, шукати спільне</b>.</p>"
      "<p>Наприкінці уроку він уміє: ставити відкриті питання з правильним порядком слів (do/did/have!) і провести 3–5-хвилинну розмову-знайомство.</p>") +
     blk("run", "План (60 хв)", ul([
      "<b>0–3</b> Привітання", "<b>3–5</b> Що сьогодні і навіщо",
      "<b>5–15</b> Warm-up: його історія для співбесіди (не встигли 3.12)",
      "<b>15–20</b> 1 Lead-in: що таке rapport",
      "<b>20–30</b> 2–3 Відео: Beata, Option A і B (він дивився вдома — тільки обговорення)",
      "<b>30–40</b> 4 Питання для rapport + порядок слів",
      "<b>40–55</b> 5 Рольові ігри (головна частина)",
      "<b>55–60</b> Помилки, домашка, до побачення"])) +
     blk("watch", "Правило виправлень", ul([
      "<b>Одразу</b> — тільки: речення без дієслова (<i>I still alone</i>), час, питання без do/did/have. Повтори початок фрази з інтонацією питання — він виправляє сам.",
      "Усе інше записуй і розбери в кінці.", "Після свого питання — 5 секунд мовчки."])))

    S = []
    S.append(("b1", "0–3 Привіт", sec("b1", "Привітання", "3 хв",
      G("Розігрів: він говорить англійською з першої хвилини."),
      T("Hi Taras! How are you?", "How was your weekend?", "Did you manage to do the homework? What was easy, what was hard?"),
      A("<p><i>I’m fine, thanks. At the weekend I … The homework was OK, the video was a bit fast.</i></p>"),
      F(["<i>At weekend I go</i> → <b>At the weekend I went</b>", "<i>It not difficult</i> → <b>It wasn’t difficult</b>", "<i>The video very fast</i> → <b>The video was very fast</b>"]))))
    S.append(("b2", "3–5 Мета", sec("b2", "Що сьогодні робимо і навіщо", "2 хв",
      G("Він розуміє, навіщо урок: перші хвилини з новою командою — це теж частина співбесіди і роботи."),
      T("Last lesson you learned to prove your skills with stories.",
        "But people decide what they think of you in the first few minutes – at an interview, on your first call with a new team.",
        "So today: <b>building rapport</b> – how to connect with new people and sound confident, not arrogant.",
        "First, your interview story. Then Beata’s first day, questions that build rapport, and role-plays. OK?"),
      blk("run", "🇺🇦 Якщо не зрозумів", "<p>«Минулого разу ти вчився доводити навички історіями. Сьогодні — як налагодити контакт з новою командою в перші хвилини і звучати впевнено, а не зарозуміло.»</p>"))))
    S.append(("b3", "5–15 Історія", sec("b3", "Warm-up · його історія для співбесіди (екран Warm-up)", "10 хв",
      G("Він розповідає історію за 2 хв без тексту — те, що ми не встигли 3.12. Це тренування співбесіди."),
      Q("<p>Tell one story from your story bank in 2 minutes. No notes. 4 steps: What was at stake? → What did I decide, and why? → What happened? (+ a number) → What did I learn? ✅ Past tense · I, not we · every sentence has a verb.</p>"),
      T("Before we start the new topic – your interview story. I’m the interviewer. No notes, two minutes.",
        "<b>Tell me about a time you had a conflict with a colleague.</b>"),
      A("<p><i>Three weeks before a release, a colleague wanted to rewrite the whole module. Comments in code review didn’t work, so I decided to talk to him one-to-one. We agreed to refactor only two classes. As a result, we released on time. I learned that a short talk is better than ten comments.</i></p>"
        "<p>Або історія про помилку: <i>We spent two hours on manual testing every day. I decided to automate everything with UI tests. But 20% of the tests failed randomly, and nobody trusted them. Now I always start with a small pilot.</i></p>"),
      T("Why did you decide that?", "What exactly did <b>you</b> do?", "What would you do differently today?",
        "Good. One thing that was strong: … One thing to improve: …"),
      F(["<i>We decided</i> → <b>I decided</b>", "<i>Colleague want</i> → <b>A colleague wanted</b>", "<i>I am talk with him</i> → <b>I talked to him</b>", "<i>We release in time</i> → <b>We released on time</b>", "Немає числа → «Give me a number.»"]))))
    S.append(("b4", "15–20 Lead-in", sec("b4", "1 Lead-in (екран 1)", "5 хв",
      G("Він розуміє, що таке rapport, і називає способи його будувати, зокрема онлайн."),
      Q("<p><b>1A</b> Read the definition: <i>Building rapport is about developing a shared understanding with another person or group of people that makes communication easier.</i> How can you build rapport with someone you meet for the first time?</p>"
        "<p><b>1B</b> Think of two spoken and two non-verbal (body language) ways to build rapport with new colleagues. What changes on a video call?</p>"),
      T("Read the definition. How can you build rapport with someone you meet for the first time?",
        "Two things you <b>say</b>, two things you <b>do</b> – body language. And what changes on a video call?"),
      A("<p><b>Spoken:</b> ask about them, ask follow-up questions, find common ground, use their name, small talk.<br>"
        "<b>Non-verbal:</b> smile, eye contact, nod, open body language, don’t check your phone.<br>"
        "<b>Video call:</b> camera on, look at the camera, don’t multitask, react (nod), say people’s names.</p>"),
      F(["<i>rapport</i> /ræˈpɔːt/ → <b>/ræˈpɔː/</b>, t не читається", "<i>to make contact</i> → <b>to build rapport / to connect with people</i></b>"]))))
    S.append(("b5", "20–30 Відео", sec("b5", "2–3 Відео: Beata (екрани 2 і 3)", "10 хв",
      G("Він аналізує, чому Option A працює, а Option B — ні: слухати й питати vs показувати свої знання. Він дивився відео вдома, тут тільки обговорюємо (за потреби — перегляд фрагмента)."),
      Q("<p><b>2</b> (video 1.3.1) a) What is Jessica looking for in an employee? b) What do we learn about Alex? c) What does Alex do to try to build rapport with Beata?</p>"
        "<p><b>3A</b> Option A: Beata builds rapport by listening. Option B: by showing her knowledge. Which is better? Why?<br><b>3B</b> For each option: how does Beata try to build rapport with Alex and Jessica? Is it successful?<br><b>3C</b> You were a team lead. Which new people made a good first impression on you? Why?</p>"),
      T("You watched the videos at home. What is Jessica looking for in an employee?", "What do we learn about Alex?", "What does Alex do to build rapport with Beata?"),
      A("<p><b>2a</b> Confidence, but not arrogance — overconfidence can come across as arrogance.<br>"
        "<b>2b</b> He has worked at EvroMed for about a year; he was nervous on his first day; he’s a bit of a joker; he lived in Tokyo and taught English there.<br>"
        "<b>2c</b> He jokes, asks where she lived in Tokyo, finds common ground (Japan).</p>"),
      T("Which option worked better – A or B? Why?", "Would it be the same in an American company? In a Ukrainian IT company?", "You were a team lead. Which new people made a good first impression on you?"),
      A("<p><b>3B Option A:</b> with Alex — talks about Tokyo, listens, common ground; with Jessica — formal first (Ms Scott), then uses her first name when invited; says she’s <i>eager to learn even more</i>. Jessica: <i>confident, not arrogant</i>. ✓<br>"
        "<b>Option B:</b> talks about her experience at MediLink and offers her ideas for the project too early. Jessica: <i>enthusiastic, but a bit arrogant</i>; Daniel: she should work on her communication skills. ✗</p>"
        "<p><b>3C</b> (його досвід): <i>One junior asked a lot of questions and listened. Another one said in the first week that our architecture was bad – it was a bad impression.</i></p>"),
      F(["<i>She was listen</i> → <b>She listened</b>", "<i>Jessica think she arrogant</i> → <b>Jessica thought she was arrogant</b>", "<i>In American company</i> → <b>In an American company</b>"]))))
    S.append(("b6", "30–40 Питання", sec("b6", "4 Питання для rapport (екран 4)", "10 хв",
      G("Він має набір фраз для знайомства і ставить питання з правильним порядком слів (do / did / have — його типова помилка)."),
      Q("<p><b>4A</b> Phrases: <b>Background</b> How long have you been working here? · What did you do before you joined? · Where are you based? · What are you working on at the moment? <b>Showing interest</b> Really? What was that like? · That sounds interesting. How did you get into that? · Oh, I know what you mean. · Same here! <b>Common ground</b> Oh, you lived in Tokyo? I’ve always wanted to go there. · We have something in common – I also… · Have you ever been to…? <b>Closing</b> It was great talking to you. · Let’s catch up after the stand-up.</p>"
        "<p><b>4B</b> Complete: How long have you ___ working here? · What did you do before you ___ the company? · How did you get ___ data science? · Really? What ___ it like? · It was great ___ to you. · Let’s catch ___ next week.</p>"
        "<p><b>4C</b> Make open: Do you like your job? · Was the move to Kyiv difficult? · Is the project interesting?</p>"),
      T("Look at the phrases. Which ones did Beata or Alex use?", "Do 4B on your own and press Check.", "Now 4C: make the questions open – so the person can tell you more."),
      A("<p><b>4A</b> Alex: <i>Where did you live in Tokyo? How long were you in Japan?</i> Beata (A): <i>I’m eager to learn even more.</i></p>"
        "<p><b>4B:</b> been · joined · into · was · talking · up</p>"
        "<p><b>4C:</b> What do you like about your job? · How did you find the move to Kyiv? / What was the move to Kyiv like? · What’s the most interesting part of the project?</p>"),
      T("Quick check: ask me three questions about my job. Go!"),
      F(["<i>How long you work here?</i> → <b>How long have you worked / been working here?</b>", "<i>Where you lived?</i> → <b>Where did you live?</b>", "<i>What you do exactly?</i> → <b>What do you do exactly?</b>", "<i>Can you tell me what is your role?</i> → <b>what your role is</b>"]))))
    S.append(("b6b", "Фрази з відео", sec("b6b", "4D–4F Фрази з відео (екран «4 Video phrases»)", "5–7 хв",
      G("Він бере готові фрази з відео (Option A) і одразу використовує їх у розмові: спершу як Beata, потім про реальне життя."),
      Q("<p><b>4D</b> Complete: I ___ you lived in Tokyo. · Oh, really? ___ in Tokyo? · How long ___ you in Japan? · Please, ___ me Jessica. · You must have ___ a lot at MediLink. · I’m ___ to learn even more here. · Let’s meet in a couple of weeks to catch ___. · He’s just a bit of a ___.</p>"
        "<p><b>4E</b> Act out Option A: he is Beata, you are Alex, then Jessica. Then swap: he is Alex.<br><b>4F</b> You say a fact about yourself — he answers with a 4D phrase + a follow-up question.</p>"),
      T("Complete the phrases from the video and press Check. Then read each one aloud.",
        "Now let’s act out Option A. You are Beata. I’m Alex. <i>Hi Beata! I hear you lived in Tokyo.</i>",
        "Now I’m Jessica. <i>Hello, I’m Jessica Scott. You worked at MediLink, didn’t you?</i>",
        "Swap: you are Alex. Ask about my life. Fact: <i>I lived in Italy for four years.</i>"),
      A("<p><b>4D:</b> hear · Whereabouts · were · call · learned · eager · up · joker</p>"
        "<p><b>4E (він — Beata):</b> <i>Yes, in Suidobashi. Have you been there? — Nice to meet you, Ms Scott. — Thank you, Jessica. Yes, I learned a lot there, and I’m eager to learn even more here.</i></p>"
        "<p><b>4F:</b> <i>Oh, really? Whereabouts? — How long were you there? — What was it like? Do you miss it?</i></p>"),
      F(["<i>How long you were</i> → <b>How long were you</b>", "<i>Where about?</i> → <b>Whereabouts?</b> (одне слово)", "Після «Please call me Jessica» знову «Ms Scott» → тільки <b>Jessica</b>", "<i>I’m eager for learn</i> → <b>eager to learn</b>"]))))
    S.append(("b7", "40–55 Рольові ігри", sec("b7", "5 Task: рольові ігри (екран 5)", "15 хв",
      G("Головна частина: він веде розмову-знайомство 3–5 хв — питає, слухає, ставить уточнюючі питання, знаходить спільне. Ти говориш мало."),
      Q("<p><b>Situation 1 · First video call.</b> You have just joined a US product company as a senior .NET engineer. Your onboarding buddy calls you for 5 minutes before the stand-up. Get to know each other.</p>"
        "<p><b>Situation 2 · Tech meetup.</b> During the coffee break you meet a CTO from a company you’d like to work for. Keep the conversation going for 3 minutes. Don’t ask for a job!</p>"
        "<p><b>Situation 3 · Your new team.</b> You are the team lead. A new junior developer joins. Make them feel welcome.</p>"
        "<p><b>5B</b> After each role-play: what worked? What would you do differently?</p>"),
      T("Situation 1. I’m your onboarding buddy, Sarah, from Austin. <i>Hi Taras! Welcome to the team! How are you settling in?</i>"),
      D("<p>Ти — Sarah: відповідаєш коротко, щоб <b>він</b> питав. Дай йому зачіпки для спільного: <i>I moved to Austin from Chicago last year · I have a dog · I used to work in fintech</i>. Якщо він тільки відповідає і не питає — мовчи 5 секунд.</p>"),
      A("<p><i>Thanks, Sarah! I’m fine, a bit nervous. How long have you been working here? — Really? What was the move like? — Oh, I also worked in fintech! What did you do there? — It was great talking to you. Let’s catch up after the stand-up.</i></p>"),
      T("Situation 2. I’m Mark, CTO of a US start-up, at a meetup in Kyiv. <i>Hi, great talk, wasn’t it?</i>"),
      A("<p><i>Yes, really interesting! I’m Taras, I’m a .NET engineer. What brings you to Kyiv? — How did you get into AI? — What are you working on at the moment?</i> (без «Do you have a vacancy?» 😉)</p>"),
      T("Situation 3. Now you’re the team lead, I’m a new junior. <i>Hi… I’m Olha, it’s my first day.</i>"),
      A("<p><i>Hi Olha, welcome! Nice to meet you. Where are you based? What did you do before you joined? If you have any questions, just ask me – I’ll show you around.</i></p>"),
      T("What worked? What would you do differently next time?"),
      F(["Тільки відповідає, не питає → «Ask me a question back.»", "Закриті питання (Do you like…?) → «Make it open: What do you like about…?»", "Говорить про свої досягнення в перші хвилини → «Remember Beata, Option B.»", "<i>Nice to meet you too</i> на «Welcome!» → <b>Thanks! Great to be here.</b>"]))))
    S.append(("b8", "55–60 Кінець", sec("b8", "Помилки, домашка, до побачення", "5 хв",
      G("Він сам виправляє свої помилки з уроку і знає, що далі."),
      T("Let’s look at some sentences from today. Can you find the mistake?"),
      D("<p>Покажи 3–4 його речення з помилками (з твоїх записів). Він виправляє сам.</p>"),
      T("What was easy today? What was hard?",
        "Next time: 1.4 Networking – how to talk to a recruiter at a careers event. I’ll put the homework in your Assignments.",
        "Great job today, Taras! See you on Thursday. Bye!"),
      blk("watch", "Після уроку", ul(["Fireflies: мова Multi-Language → Reprocess.", "Скажи мені — заберу транскрипт, зроблю фідбек і поставлю домашку того ж дня."])))))
    return O, S
