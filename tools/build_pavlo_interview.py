# -*- coding: utf-8 -*-
"""Pavlo · Job interview: phrases that work (28 Dec). Wider interview vocabulary, not only support/C#. Built from the 8.4 lesson page shell. No audio.
Usage: python3 build_pavlo_interview.py SRC_8-4_lesson.html OUT_lesson.html STUDENT_CODE"""
import sys, re, json
src, out, code = sys.argv[1:4]
s = open(src, encoding="utf-8").read()
s = re.sub(r'<script>window\.WHY=.*?</script>', '', s, count=1, flags=re.S)

def rep(pat, new, flags=0):
    global s
    s2, n = re.subn(pat, lambda m: new, s, count=1, flags=flags)
    assert n == 1, pat
    s = s2

def rep_json(name, val):
    global s
    i = s.index("const %s=" % name) + len("const %s=" % name)
    _, end = json.JSONDecoder().raw_decode(s, i)
    s = s[:i] + json.dumps(val, ensure_ascii=False) + s[end:]

VI = [
 {"en": "I’m passionate about …", "ip": "/ˈpæʃənət/", "uk": "мене дуже захоплює …", "df": "you love doing it and it gives you energy", "ex": "I’m passionate about building products people actually use.", "co": ["passionate about learning", "passionate about clean code"]},
 {"en": "a quick learner", "ip": "/kwɪk ˈlɜːnə/", "uk": "людина, яка швидко вчиться", "df": "a person who learns new things fast", "ex": "I’m a quick learner – I picked up React in two months.", "co": ["I’m a quick learner", "pick up a new skill"]},
 {"en": "take ownership of", "ip": "/ˈəʊnəʃɪp/", "uk": "брати відповідальність за", "df": "treat a task as yours and finish it", "ex": "I take ownership of my tasks from start to finish.", "co": ["take ownership of a problem", "take ownership of a project"]},
 {"en": "thrive in", "ip": "/θraɪv/", "uk": "почуватися як риба у воді, найкраще працювати в", "df": "do very well in a certain situation", "ex": "I thrive in teams where people share ideas openly.", "co": ["thrive in a fast-paced environment", "thrive under pressure"]},
 {"en": "bring to the table", "ip": "/ˌbrɪŋ tə ðə ˈteɪbl/", "uk": "що я можу дати компанії", "df": "the skills and value you give a team", "ex": "What I bring to the table is a mix of support and coding experience.", "co": ["What can you bring to the table?", "bring a lot to the table"]},
 {"en": "be keen to", "ip": "/kiːn/", "uk": "дуже хотіти, прагнути", "df": "really want to do something", "ex": "I’m keen to grow as a full-stack developer.", "co": ["keen to learn", "keen to join your team"]},
 {"en": "a good fit", "ip": "/ˌɡʊd ˈfɪt/", "uk": "добре підходити (до ролі, команди)", "df": "the right person for this job and team", "ex": "I think I’m a good fit for this role because …", "co": ["a good fit for the role", "a cultural fit"]},
 {"en": "career goals", "ip": "/kəˈrɪə ɡəʊlz/", "uk": "кар’єрні цілі", "df": "what you want to achieve in your work in the future", "ex": "My career goal is to become a senior engineer in five years.", "co": ["long-term career goals", "short-term goals"]},
 {"en": "salary expectations", "ip": "/ˈsæləri/", "uk": "очікування щодо зарплати", "df": "how much money you want to earn", "ex": "My salary expectations are in the range of … to …", "co": ["in the range of", "negotiable"]},
 {"en": "a career change / switch", "ip": "/kəˈrɪə tʃeɪndʒ/", "uk": "зміна професії", "df": "moving from one type of job to another", "ex": "I made a career switch from support to development.", "co": ["make a career switch", "a career change"]},
 {"en": "step out of my comfort zone", "ip": "/ˈkʌmfət zəʊn/", "uk": "вийти із зони комфорту", "df": "do something new and a bit difficult", "ex": "Leading the demo meant stepping out of my comfort zone.", "co": ["step out of my comfort zone", "push myself"]},
 {"en": "Let me think about that for a second.", "ip": "", "uk": "Дайте мені секунду подумати.", "df": "a polite phrase to get time before you answer", "ex": "That’s a great question. Let me think about that for a second.", "co": ["That’s a great question.", "Could you rephrase that?"]},
]
def vw(i): return '<span><a class="vw" data-i="%d">%s</a></span>' % (i, VI[i]["en"])
VOC = ('<details class="voc" open><summary>📖 Interview phrases of this lesson — click to hide / show</summary><div class="vgs">'
       '<div class="vg"><h4>About you</h4>' + "".join(vw(i) for i in (0, 1, 2, 3)) + '</div>'
       '<div class="vg"><h4>Why you, why us</h4>' + "".join(vw(i) for i in (4, 5, 6, 7)) + '</div>'
       '<div class="vg"><h4>Tricky moments</h4>' + "".join(vw(i) for i in (8, 9, 10, 11)) + '</div></div></details>')

KEY = {}
WHY = {}
def gap(k, ans, w=140):
    KEY[k] = ans
    return '<input class="g" data-k="%s" style="width:%dpx" placeholder=""><div class="fb" id="fb_%s"><span class="h"></span></div>' % (k, w, k)
def sel(k, opts, ans, w=200, why=None):
    KEY[k] = [ans]
    if why: WHY[k] = why
    o = "".join("<option>%s</option>" % x for x in opts)
    return '<select class="g" data-k="%s" style="width:%dpx"><option value="">—</option>%s</select><div class="fb" id="fb_%s"><span class="h"></span></div>' % (k, w, o, k)
def check(p): return '<div class="ctl"><button class="btn" onclick="chkSet(\'%s\')">Check</button><span class="res" id="r_%s"></span></div>' % (p, p)

S = []
# 1 lead-in
S.append(('1', '<div class="bsec">Lead-in · Your next interview</div><p class="ins"><b class="x">1</b>Think about your next real job interview in English.</p>'
 '<div class="gbox"><b>1</b> Which question are you most afraid of? <br><b>2</b> What do you usually do when you don’t know what to say? <br><b>3</b> Which of these do you want to sound like: <i>“I like coding.”</i> or <i>“I’m passionate about building things people actually use.”</i>?</div>'
 '<textarea class="g" data-k="l1" placeholder="The question I’m most afraid of is … because … · When I don’t know what to say, I …" style="min-height:60px"></textarea>'
 '<p class="hint">🇺🇦 Сьогодні не про один тип вакансії, а про фрази, які працюють на будь-якій співбесіді в IT: розповісти про себе, свої сильні сторони, чому ця компанія, складні питання (зарплата, слабкі сторони, чому змінюєте роботу) і питання до інтерв’юера.</p>'))
# 2A phrases in context
G = [("“I’m <b>passionate about</b> building products that people actually use.”", "<b>passionate about</b> – мене захоплює, люблю це робити"),
     ("“I’m a <b>quick learner</b>. I picked up React in about two months.”", "<b>quick learner</b> – швидко вчуся"),
     ("“When I get a task, I <b>take ownership of</b> it from start to finish.”", "<b>take ownership of</b> – беру відповідальність, доводжу до кінця"),
     ("“I <b>thrive in</b> teams where people share ideas and help each other.”", "<b>thrive in</b> – найкраще працюю в (таких умовах)"),
     ("“What I <b>bring to the table</b> is a mix of customer support and coding experience.”", "<b>bring to the table</b> – що я даю команді, моя цінність"),
     ("“I’m <b>keen to</b> grow as a full-stack developer.”", "<b>be keen to</b> – дуже хочу, прагну"),
     ("“I think I’m <b>a good fit</b> for this role because I understand both users and code.”", "<b>a good fit</b> – добре підходжу"),
     ("“My <b>career goal</b> is to lead a small product team in five years.”", "<b>career goal</b> – кар’єрна ціль"),
     ("“My <b>salary expectations</b> are <b>in the range of</b> … to … , but I’m open to discussing it.”", "<b>salary expectations</b> – очікування щодо зарплати · <b>in the range of</b> – у межах"),
     ("“Presenting the demo to the client meant <b>stepping out of my comfort zone</b>.”", "<b>step out of my comfort zone</b> – вийти із зони комфорту")]
rows = "".join('<div class="row">%d %s<br><input class="g" data-k="c2_%d" style="width:360px" placeholder="I think it means …"><details style="margin:2px 0 8px"><summary class="hint">Check</summary>%s</details></div>' % (i + 1, t, i, a) for i, (t, a) in enumerate(G))
S.append(('2A', '<div class="bsec">Phrases · Guess from context</div><p class="ins"><b class="x">2</b><b>A</b> These are answers from real IT interviews. What do the phrases in <b>bold</b> mean? Guess first, then open the answer.</p>' + rows))
# 2B gap-fill from memory, no word box
L = [("I’m passionate ", "v2_1", ["about"], " building useful products."), ("I’m a quick ", "v2_2", ["learner"], " – I picked up React fast."),
     ("I take ", "v2_3", ["ownership"], " of my tasks from start to finish."), ("I ", "v2_4", ["thrive"], " in teams where people share ideas."),
     ("What I bring to the ", "v2_5", ["table"], " is support and coding experience."), ("I’m ", "v2_6", ["keen"], " to grow as a full-stack developer."),
     ("I think I’m a good ", "v2_7", ["fit"], " for this role."), ("My salary expectations are in the ", "v2_8", ["range"], " of … to …"),
     ("It meant stepping out of my comfort ", "v2_9", ["zone"], ".")]
rows = "".join('<div class="row">%d %s%s%s</div>' % (i + 1, a, gap(k, ans, 110), b) for i, (a, k, ans, b) in enumerate(L))
S.append(('2B', '<div class="bsec">Phrases · From memory</div><p class="ins"><b class="x">2</b><b>B</b> Close 2A. Complete the phrases from memory – <b>no word box</b>. One word in each gap.</p>' + rows + check("v2")))
# 3 upgrade
U = [("I like working with people.", ["I enjoy collaborating with different teams.", "I am liking people very much."], "I enjoy collaborating with different teams."),
     ("I learn fast.", ["I’m a quick learner – for example, I picked up TypeScript in a month.", "I am fast learn."], "I’m a quick learner – for example, I picked up TypeScript in a month."),
     ("I want this job because I need money.", ["I’m keen to join a product company where I can grow.", "I need a job, any job."], "I’m keen to join a product company where I can grow."),
     ("I do my tasks.", ["I take ownership of my tasks and see them through.", "I am doing tasks always."], "I take ownership of my tasks and see them through."),
     ("I’m good for this job.", ["I believe I’m a good fit for this role because …", "This job is good for me."], "I believe I’m a good fit for this role because …"),
     ("I was scared, but I did the presentation.", ["It was a chance to step out of my comfort zone, and it went well.", "I was very scary."], "It was a chance to step out of my comfort zone, and it went well.")]
rows = "".join('<div class="row">%d <i>“%s”</i> → %s</div>' % (i + 1, a, sel("u3_%d" % (i + 1), o, ans, 520)) for i, (a, o, ans) in enumerate(U))
S.append(('3', '<div class="bsec">Upgrade your answer</div><p class="ins"><b class="x">3</b>These answers are correct but very simple. Choose the stronger interview version.</p>' + rows + check("u3") +
 '<p class="hint">🇺🇦 Інтерв’юер чує сотні «I like coding». Одна сильна фраза + конкретний приклад запам’ятовується.</p>'))
# 4 buying time / clarifying
B = [("That’s a great ", "b4_1", ["question"], ". Let me think about that for a second."), ("Could you ", "b4_2", ["rephrase"], " the question, please?"),
     ("Just to make sure I ", "b4_3", ["understand"], " – do you mean …?"), ("Off the top of my ", "b4_4", ["head"], ", I’d say …"),
     ("I haven’t worked with that yet, but I’m ", "b4_5", ["keen"], " to learn it."), ("Let me give you an ", "b4_6", ["example"], ".")]
rows = "".join('<div class="row">%d %s%s%s</div>' % (i + 1, a, gap(k, ans, 120), b) for i, (a, k, ans, b) in enumerate(B))
S.append(('4', '<div class="bsec">When you need time · Clarifying</div><p class="ins"><b class="x">4</b>Phrases that save you when you don’t know what to say. Complete them.</p>'
 '<div class="gbox"><b>question · rephrase · understand · head · keen · example</b></div>' + rows + check("b4") +
 '<p class="hint">🇺🇦 Пауза з такою фразою виглядає впевнено. Тиша або «uh… uh…» – ні.</p>'))
# 5 tricky questions
T = [("What’s your biggest weakness?", ["I don’t have any weaknesses.", "Sometimes I spend too long on details, so now I set time limits for each task.", "I’m lazy."], "Sometimes I spend too long on details, so now I set time limits for each task.",
      "чесно + що ви з цим робите / honest + what you do about it"),
     ("Why did you leave your last job?", ["My boss was terrible.", "I wanted to move from support into development, so I took a course and started building my own projects.", "I don’t know."], "I wanted to move from support into development, so I took a course and started building my own projects.",
      "позитивно, про ваш розвиток / positive, about your growth"),
     ("There’s a gap in your CV. What did you do?", ["Nothing special.", "I focused on upskilling: I completed a C# course and built three projects.", "It’s a secret."], "I focused on upskilling: I completed a C# course and built three projects.",
      "покажіть, що ви вчилися / show you were learning"),
     ("What are your salary expectations?", ["As much as possible.", "Based on my research, I’m looking for something in the range of … to … , but I’m open to discussing it.", "Whatever you give me."], "Based on my research, I’m looking for something in the range of … to … , but I’m open to discussing it.",
      "діапазон + гнучкість / a range + flexibility"),
     ("Where do you see yourself in five years?", ["In your chair.", "I see myself as a strong full-stack developer, maybe mentoring juniors.", "On a beach."], "I see myself as a strong full-stack developer, maybe mentoring juniors.",
      "реалістична ціль, пов’язана з роботою / a realistic goal linked to the job")]
rows = "".join('<div class="card" style="max-width:780px;margin:10px 0"><b>%d “%s”</b><br>%s</div>' % (i + 1, q, sel("t5_%d" % (i + 1), o, a, 640, w)) for i, (q, o, a, w) in enumerate(T))
S.append(('5', '<div class="bsec">Tricky questions</div><p class="ins"><b class="x">5</b>Choose the best answer to each tricky question.</p>' + rows + check("t5") +
 '<details style="margin:10px 0"><summary><b>📌 Відкрий, подивись правило: як відповідати на складні питання</b></summary><div class="gbox">'
 '<p><b>Weakness:</b> справжня, але не критична + що ви вже робите: <i>Sometimes I …, so now I …</i></p>'
 '<p><b>Why did you leave:</b> ніколи не критикуйте колишню компанію; говоріть про розвиток: <i>I wanted to …</i></p>'
 '<p><b>Salary:</b> діапазон + <i>I’m open to discussing it.</i> Не називайте одну цифру першими, якщо можна.</p>'
 '<p><b>EN:</b> be honest, be positive, show growth, give a range.</p></div></details>'))
# 6 questions to ask
Q6 = ["What does a typical day look like for this role?", "How do you measure success in the first three months?", "What technologies is the team using right now?",
      "What are the next steps in the process?", "How much will I earn in my first week?", "Can I work from the beach every day?"]
rows = "".join('<div class="row">%d %s %s</div>' % (i + 1, q, sel("q6_%d" % (i + 1), ["Good to ask", "Better not"], "Good to ask" if i < 4 else "Better not", 150)) for i, q in enumerate(Q6))
S.append(('6', '<div class="bsec">Your questions to the interviewer</div><p class="ins"><b class="x">6</b><b>A</b> At the end they always ask: <i>“Do you have any questions for us?”</i> Which questions are good to ask?</p>' + rows + check("q6") +
 '<p class="ins"><b class="x">6</b><b>B</b> Write <b>two</b> questions you want to ask in your next interview.</p>'
 '<input class="g" data-k="w6a" style="width:100%" placeholder="Question 1"><input class="g" data-k="w6b" style="width:100%;margin-top:8px" placeholder="Question 2">'))
# 7 prepare
S.append(('7', '<div class="bsec">Prepare · Your answers with the new phrases</div><p class="ins"><b class="x">7</b>Write <b>key words only</b> for each question. Use at least <b>one new phrase</b> in each answer.</p>'
 '<table class="tb"><tr><th>Question</th><th>My key words + new phrase</th></tr>' +
 "".join('<tr><td><b>%s</b></td><td><input class="g" data-k="p7_%d" style="width:420px"></td></tr>' % (q, i) for i, q in enumerate(["Tell me about yourself.", "What are your strengths?", "Why do you want to work for us?", "Tell me about a time you stepped out of your comfort zone.", "What’s your biggest weakness?", "What are your salary expectations?"])) + '</table>'))
# 8 mock interview
S.append(('8', '<div class="bsec">Speaking · Mock interview</div><p class="ins"><b class="x">8</b>Your teacher is the interviewer at a product company. It’s a video call. Answer every question with a <b>new phrase</b> + an <b>example</b>. If you need time, use a phrase from Exercise 4. At the end, ask your two questions.</p>'
 '<div class="card" style="max-width:780px"><b>The interviewer’s questions</b><br>Tell me about yourself. · What can you bring to the table? · Why do you want to work for us? · Tell me about a time you stepped out of your comfort zone. · What’s your biggest weakness? · Why did you leave your last job? · Where do you see yourself in five years? · What are your salary expectations? · Do you have any questions for us?</div>'
 '<textarea class="g" data-k="f8" placeholder="After the interview: three new phrases I used / one I want to use next time" style="min-height:60px"></textarea>'
 '<div class="card" style="max-width:760px;background:#f3f8ff;border:1px solid #cfe0f7"><b>Why we do this</b><br><b>What we practise:</b> ready-made phrases for any IT interview – talking about yourself and your strengths, why this company, tricky questions (weakness, leaving a job, a gap in your CV, salary, five years), buying time, and questions for the interviewer. <b>Why:</b> you are preparing for real interviews. Strong phrases and a clear plan for each question help you sound confident, even when you need time to think. <b>What you take away:</b> about 20 interview phrases, your own answers to nine typical questions, and two questions to ask the interviewer.</div>'
 '<div style="margin-top:20px"><div class="selfa"><div class="l">Self-assessment</div><div class="r">I can answer typical and tricky job interview questions with strong phrases and examples. How well can you do this now? 0 = I need more practice, 5 = I know this well.<div class="score" id="score"><button data-v="0">0</button><button data-v="1">1</button><button data-v="2">2</button><button data-v="3">3</button><button data-v="4">4</button><button data-v="5">5</button></div><textarea class="g" data-k="q" style="min-height:60px;margin-top:8px" placeholder="Questions for your teacher (optional)"></textarea></div></div></div>'))

nav = "<nav>" + "".join('<button data-s="s%d"%s>%s</button>' % (i + 1, ' class="on"' if i == 0 else "", lab) for i, (lab, _) in enumerate(S)) + "</nav><main>\n"
secs = "".join('<section id="s%d" class="sec%s">%s</section>\n' % (i + 1, " on" if i == 0 else "", body) for i, (_, body) in enumerate(S))
AJS = '<script>window.WHY=%s;</script>' % json.dumps(WHY, ensure_ascii=False)
i = s.index("<nav>"); j = s.index('<div class="ctl" style="margin-top:26px">')
s = s[:i] + nav + secs + s[j:]
rep(r'<title>.*?</title>', '<title>Job interview: phrases that work — LESSON · SPEAKING</title>')
rep(r'<header>.*?</header>', '<header><div class="n">💼</div><h1>Job interview: phrases that work</h1><div class="tag">LESSON · SPEAKING</div></header>')
rep(r'<div class="out1">.*?</div>', '<div class="out1"><b>Lesson outcome</b><span>Learners can answer typical and tricky job interview questions with strong, natural phrases, buy time politely and ask the interviewer good questions.</span></div>')
rep(r'<details class="voc" open>.*?</details>', VOC, re.S)
rep(r'<footer>.*?</footer>', '<footer>Valentyna Hordiienko · Middle Learning Architect</footer>')
rep(r'const SKILLS=\{.*?\},STAGE', 'const SKILLS={"v2": "vocabulary:interview phrases", "u3": "vocabulary:interview phrases", "b4": "speaking:buying time", "t5": "speaking:tricky questions", "q6": "speaking:questions to the interviewer"},STAGE')
rep(r'const LESSON="[^"]*"', 'const LESSON="Pavlo · Job interview: phrases that work"')
rep(r'const STUDENT_CODE="[^"]*"', 'const STUDENT_CODE="%s"' % code)
rep_json("KEY", KEY)
rep_json("VI", VI)
k = s.rfind("</body>"); s = s[:k] + AJS + s[k:]
open(out, "w", encoding="utf-8").write(s)
print("ok", len(S), "sections", len(KEY), "keys")
