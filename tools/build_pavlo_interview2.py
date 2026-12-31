# -*- coding: utf-8 -*-
"""Pavlo · Job interview 2: tricky questions, STAR stories and a full mock interview (31 Dec). Built from the 8.4 lesson page shell. No audio.
Usage: python3 build_pavlo_interview2.py SRC_8-4_lesson.html OUT.html STUDENT_CODE"""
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
 {"en": "the STAR method", "ip": "/stɑː/", "uk": "метод STAR: ситуація, задача, дія, результат", "df": "a way to tell a work story: Situation, Task, Action, Result", "ex": "Use the STAR method when they say “Tell me about a time…”.", "co": ["a STAR answer", "tell a STAR story"]},
 {"en": "handle criticism / feedback", "ip": "/ˈhændl/", "uk": "сприймати критику / відгук", "df": "react well when someone says what you did wrong", "ex": "I handle feedback well: I listen, ask questions and fix it.", "co": ["handle criticism", "take feedback on board"]},
 {"en": "learn from a mistake", "ip": "", "uk": "робити висновки з помилки", "df": "understand a mistake and not repeat it", "ex": "I made a mistake, but I learned from it.", "co": ["learn from my mistakes", "own a mistake"]},
 {"en": "proactive", "ip": "/prəʊˈæktɪv/", "uk": "ініціативний, діє на випередження", "df": "you act before a problem happens, you don’t wait", "ex": "I’m proactive: I report risks before they become problems.", "co": ["take a proactive approach", "be proactive"]},
 {"en": "reliable", "ip": "/rɪˈlaɪəbl/", "uk": "надійний", "df": "people can trust you to do what you say", "ex": "My last manager said I was very reliable.", "co": ["a reliable team member", "reliable and organised"]},
 {"en": "adaptable", "ip": "/əˈdæptəbl/", "uk": "гнучкий, швидко пристосовується", "df": "you change easily when the situation changes", "ex": "I’m adaptable – I moved from support to development.", "co": ["adaptable to change", "highly adaptable"]},
 {"en": "Why should we hire you?", "ip": "", "uk": "Чому ми маємо найняти саме вас?", "df": "a question about what makes you better than other candidates", "ex": "You should hire me because I understand both users and code.", "co": ["stand out from other candidates", "a unique mix of skills"]},
 {"en": "Is there any flexibility?", "ip": "/ˌfleksəˈbɪləti/", "uk": "Чи є можливість обговорити / змінити?", "df": "a polite way to ask if a number or condition can change", "ex": "Is there any flexibility on the salary?", "co": ["flexibility on salary", "flexible working hours"]},
 {"en": "a benefits package", "ip": "/ˈbenɪfɪts/", "uk": "соціальний пакет, бонуси", "df": "extra things you get with the salary: insurance, holidays, courses", "ex": "Could you tell me more about the benefits package?", "co": ["health insurance", "paid time off"]},
 {"en": "hear back", "ip": "/ˌhɪə ˈbæk/", "uk": "отримати відповідь", "df": "get an answer after an interview", "ex": "When can I expect to hear back from you?", "co": ["hear back from the company", "expect to hear back"]},
 {"en": "think it over", "ip": "", "uk": "обдумати", "df": "take time to decide", "ex": "I’d appreciate a couple of days to think it over.", "co": ["think the offer over", "sleep on it"]},
]
def vw(i): return '<span><a class="vw" data-i="%d">%s</a></span>' % (i, VI[i]["en"])
VOC = ('<details class="voc" open><summary>📖 New interview language — click to hide / show</summary><div class="vgs">'
       '<div class="vg"><h4>Stories and mistakes</h4>' + "".join(vw(i) for i in (0, 1, 2)) + '</div>'
       '<div class="vg"><h4>Describe yourself</h4>' + "".join(vw(i) for i in (3, 4, 5, 6)) + '</div>'
       '<div class="vg"><h4>The offer</h4>' + "".join(vw(i) for i in (7, 8, 9, 10)) + '</div></div></details>')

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
# 0 QUESTION RUN (focus 31.12)
QR = [("Tell me about yourself.", "who you are now → most recent experience → what you’re doing now → why this job. 60–90 seconds, no life story."),
      ("What’s your biggest weakness?", "a real weakness (not “perfectionist”) → what you do about it → how it’s getting better."),
      ("Why did you leave your last job?", "positive only: what you wanted to move <b>towards</b>, not away from. No criticism."),
      ("I see a gap in your CV. What did you do during that time?", "short and calm: what you did (course, projects, upskilling) → what you can do now because of it."),
      ("Tell me about a mistake you made at work.", "a short story: situation → what <b>I</b> did → result → what I learned (“Since then I always…”)."),
      ("Why should we hire you?", "2–3 strengths that match this job + one fact or example for each."),
      ("Where do you see yourself in five years?", "growth inside this company and this role, realistic, linked to the job."),
      ("What are your salary expectations?", "a range, not one number + you are open to discussing it."),
      ("Do you have any questions for us?", "always yes: two questions about the role, the team or the next steps.")]
rows = "".join('<div class="card" style="max-width:820px;margin:10px 0"><b>Q%d “%s”</b><br><span style="color:#555">A strong answer: %s</span><br><input class="g" data-k="q0_%d" style="width:100%%;margin-top:6px" placeholder="my key words"></div>' % (i + 1, q, a, i + 1) for i, (q, a) in enumerate(QR))
S.append(('Q', '<div class="bsec">Today’s focus · The interview questions</div><p class="ins"><b class="x">Q</b>These are the questions you will hear in almost every interview. Your teacher asks them one by one. You answer <b>aloud</b>, about <b>you</b>. After each answer, write 2–3 key words you want to keep. Then we make the answer stronger together.</p>' + rows +
 '<p class="hint">🇺🇦 Слабкість, причина звільнення і пауза в CV – це ті питання, про які ми домовились на минулому уроці.</p>'))
# 1 warm-up recall: finish the phrase (spoken)
F = [("I’m passionate about …", "building products people actually use"), ("What I bring to the table is …", "a mix of support and coding experience"),
     ("I thrive in …", "teams where people share ideas"), ("I’m keen to …", "grow as a full-stack developer"),
     ("I take ownership of …", "my tasks from start to finish"), ("My salary expectations are in the range of … to … , but …", "I’m open to discussing it"),
     ("That’s a great question. Let me …", "think about that for a second"), ("I haven’t worked with that yet, but …", "I’m keen to learn it")]
rows = "".join('<div class="row">%d <b>%s</b> <input class="g" data-k="f1_%d" style="width:340px" placeholder="my key words"></div>' % (i + 1, a, i + 1) for i, (a, b) in enumerate(F))
S.append(('1', '<div class="bsec">Warm-up · Finish the phrase about YOU</div><p class="ins"><b class="x">1</b>Your teacher says the start. You finish it <b>aloud</b> with something true about <b>you</b> – your work, your projects, your plans. Then write 2–3 key words for the endings you want to keep for real interviews.</p>' + rows +
 '<p class="hint">🇺🇦 Це фрази з уроку 28.12 і домашки. Сьогодні додаємо складні питання, історії за методом STAR і розмову про пропозицію роботи.</p>'))
# 2 spot the red flag
C = [("What’s your biggest weakness?", "“Honestly? I’m a perfectionist. I work too hard. That’s my only weakness.”", "a fake weakness"),
     ("Why did you leave your last job?", "“My manager was terrible and the team was lazy, so I quit.”", "criticises the old company"),
     ("What are your salary expectations?", "“I want 2,000 dollars. Not less.”", "one number, no flexibility"),
     ("Tell me about a challenge.", "“I had many challenges. I always solve them. I’m very good at problems.”", "no real example"),
     ("Why do you want to work for us?", "“I need a job, and you were the first company that answered.”", "sounds desperate, no interest in the company"),
     ("Do you have any questions for us?", "“No, I think that’s all. Can I go now?”", "no questions, no interest")]
FL = ["a fake weakness", "criticises the old company", "one number, no flexibility", "no real example", "sounds desperate, no interest in the company", "no questions, no interest"]
rows = "".join('<div class="card" style="max-width:800px;margin:10px 0"><b>%d “%s”</b><br>Josh: <i>%s</i><br><input class="g" data-k="f2_%d" style="width:100%%;margin-top:6px" placeholder="What would the interviewer think? Why?"></div>' % (i + 1, q, a, i + 1) for i, (q, a, f) in enumerate(C))
S.append(('2', '<div class="bsec">Spot the red flag</div><p class="ins"><b class="x">2</b><b>A</b> Josh had an interview yesterday and didn’t get the job. Read his answers. You are the interviewer: what do you think about Josh after each answer, and why? Say it aloud, then write a few words.</p>' + rows + '<div id="a2"></div>' +
 '<p class="ins"><b class="x">2</b><b>B</b> Be Josh’s coach. Choose <b>two</b> answers and say them <b>better</b> aloud – as if it was <b>your</b> interview, with your real experience. Use the phrases from Exercise 1.</p>'
 '<textarea class="g" data-k="w2" placeholder="Better answer to question … : …" style="min-height:50px"></textarea>'))
# 3 STAR: improve a weak story
S.append(('3', '<div class="bsec">The STAR method</div><p class="ins"><b class="x">3</b><b>A</b> Questions that start with <i>“Tell me about a time when…”</i> need a short story. Interviewers like the <b>STAR</b> structure:</p>'
 '<div class="gbox"><b>S</b>ituation – where and when · <b>T</b>ask – what had to be done · <b>A</b>ction – the steps · <b>R</b>esult – how it ended</div>'
 '<p class="ins">Olivia answered <i>“Tell me about a time you solved a difficult problem.”</i> The interviewer wasn’t impressed. Read her answer. Which STAR parts are there? What is missing or weak? Why?</p>'
 '<div class="card" style="max-width:800px"><i>“We had a release in two days, and a customer reported that reports were exporting with the wrong totals. Our job was to find the cause quickly. We looked at the problem, we checked some things and we talked to the developers a lot. It was a very stressful week, to be honest.”</i></div>'
 '<textarea class="g" data-k="w3a" placeholder="She has … · She doesn’t have … · The weak part is … because …" style="min-height:50px"></textarea><div id="a3"></div>'
 '<p class="ins"><b class="x">3</b><b>B</b> Make Olivia’s answer strong. Say the <b>Action</b> again with clear steps, and add a <b>Result</b> and what she learned. Invent the details – she is a QA engineer.</p>'
 '<textarea class="g" data-k="w3" placeholder="Action: I … · Result: … · Since then I always …" style="min-height:60px"></textarea>'))
# 4 my STAR story
QS = ["Tell me about a mistake you made at work. What did you learn?", "Tell me about a time you received critical feedback. How did you handle it?", "Tell me about a time you disagreed with a colleague."]
S.append(('4', '<div class="bsec">Your STAR story</div><p class="ins"><b class="x">4</b>Choose <b>one</b> question. Write <b>key words</b> for each STAR part, then tell the story aloud in about one minute.</p>'
 '<div class="card" style="max-width:800px">' + "".join('<p>%d %s</p>' % (i + 1, q) for i, q in enumerate(QS)) + '</div>'
 '<table class="tb"><tr><th>S – Situation</th><td><input class="g" data-k="p4s" style="width:420px"></td></tr><tr><th>T – Task</th><td><input class="g" data-k="p4t" style="width:420px"></td></tr>'
 '<tr><th>A – Action (I …)</th><td><input class="g" data-k="p4a" style="width:420px"></td></tr><tr><th>R – Result + what I learned</th><td><input class="g" data-k="p4r" style="width:420px"></td></tr></table>'
 '<details style="margin:10px 0"><summary><b>📌 Відкрий, подивись правило: STAR і часи</b></summary><div class="gbox">'
 '<p><b>S, T, A</b> – Past Simple: <i>We had… My job was… I reproduced… I sent…</i></p><p><b>R</b> – Past Simple + висновок на сьогодні: <i>They fixed it… Since then I always…</i></p>'
 '<p>У Action кажіть <b>I</b>, а не <b>we</b>: інтерв’юер хоче почути, що зробили саме ви.</p>'
 '<p><b>EN:</b> S, T, A, R in the Past Simple; say “I”, not “we”, in the Action; finish with what you learned.</p></div></details>'
 '<div class="ext"><i>Useful: I made a mistake when … · I owned the mistake and … · My manager gave me some critical feedback about … · I took it on board and … · We had different opinions about … · In the end we agreed to … · Since then I always …</i></div>'))
# 5 clarifying in action (spoken cards)
K = [("⚡ The interviewer speaks very fast and you lose the end of the question.", "Sorry, could you repeat the last part, please?"),
     ("🤔 “How would you approach observability in a distributed system?” – you are not sure what they mean.", "Just to make sure I understand – do you mean logging and monitoring?"),
     ("🐳 “Have you used Kubernetes in production?” – you haven’t.", "I haven’t used it in production yet, but I’ve read about it and I’m keen to learn it."),
     ("⏳ “What’s the most important quality of a good developer?” – you need a few seconds.", "That’s a great question. Let me think about that for a second."),
     ("🌀 You gave a long answer and you’re not sure it was what they wanted.", "Does that answer your question?"),
     ("🔇 The interviewer’s sound is breaking up.", "Sorry, you’re breaking up. Could you say that again?")]
rows = "".join('<div class="card" style="max-width:800px;margin:8px 0">%d %s</div>' % (i + 1, a) for i, (a, b) in enumerate(K))
S.append(('5', '<div class="bsec">Interview chaos · React fast</div><p class="ins"><b class="x">5</b>Your teacher plays a difficult interviewer. React <b>aloud</b> in 3 seconds with a phrase that saves the situation, then answer the question.</p>' + rows +
 '<p class="hint">🇺🇦 Не пишемо – тренуємо реакцію вголос. Головне: не мовчати і не казати «uh… uh…».</p>'))
# 6 the offer
O = [("You want to know if the salary can be a bit higher.", ["Is there any flexibility on the salary?", "Give me more money.", "Salary is bad."], "Is there any flexibility on the salary?"),
     ("You want to know about insurance, holidays and courses.", ["What else do I get?", "Could you tell me more about the benefits package?", "Benefits?"], "Could you tell me more about the benefits package?"),
     ("You want to know when they will decide.", ["When can I expect to hear back from you?", "Answer me fast.", "When you call?"], "When can I expect to hear back from you?"),
     ("They make you an offer, but you want two days to decide.", ["I’d appreciate a couple of days to think it over.", "Maybe. I don’t know.", "Wait."], "I’d appreciate a couple of days to think it over."),
     ("They ask when you can start.", ["Tomorrow, any time, please!", "I can start on Monday, or in two weeks if you need the handover time.", "Never."], "I can start on Monday, or in two weeks if you need the handover time."),
     ("You accept the offer.", ["OK.", "Thank you, I’m happy to accept the offer. I’m really looking forward to joining the team.", "Fine, whatever."], "Thank you, I’m happy to accept the offer. I’m really looking forward to joining the team.")]
rows = "".join('<div class="row">%d %s<br><input class="g" data-k="f6_%d" style="width:560px" placeholder="What do you say?"></div>' % (i + 1, q, i + 1) for i, (q, o, a) in enumerate(O))
S.append(('6', '<div class="bsec">The offer · Salary and next steps</div><p class="ins"><b class="x">6</b><b>A</b> The interview went well and you are talking about the offer. What do you say in each situation? Sound polite and professional. The words in “The offer” box at the top can help.</p>' + rows + '<div id="a6"></div>' +
 '<details style="margin:10px 0"><summary><b>📌 Відкрий, подивись правило: looking forward to + -ing</b></summary><div class="gbox">'
 '<p>Після <b>look forward to</b> – іменник або дієслово з <b>-ing</b>, бо <b>to</b> тут прийменник: <i>I’m looking forward to <b>meeting</b> everyone.</i> Те саме правило, що й <i>open to discussing</i> з минулого уроку.</p>'
 '<p><b>EN:</b> look forward to + -ing (to is a preposition here).</p></div></details>'
 '<p class="ins"><b class="x">6</b><b>B</b> Role-play: <b>the offer call</b>. Your teacher is Megan from HR.</p>'
 '<div class="card" style="max-width:800px"><b>Your role card</b><br>Megan offers you the job: <b>1,800 dollars</b> a month, start <b>next Monday</b>.<br>You would like <b>2,000</b> and <b>two weeks</b> to finish things at your current place.<br>Find out about the benefits. Ask for time to think. Agree on when you will give your answer.</div>'))
# 7 final mock interview
S.append(('7', '<div class="bsec">Speaking · The final mock interview</div><p class="ins"><b class="x">7</b>A full interview at a product company, about 12 minutes. Your teacher is the hiring manager. Use your phrases, one STAR story and at least one clarifying phrase. At the end, ask about the next steps.</p>'
 '<div class="card" style="max-width:800px"><b>The hiring manager’s questions</b><br>Tell me about yourself. · Describe yourself in three words. · Why should we hire you? · Tell me about a mistake you made and what you learned. · What’s your biggest weakness? · Why did you leave your last job? · I see a gap in your CV – what did you do? · What are your salary expectations? · Do you have any questions for us?</div>'
 '<div class="ext"><i>Three words: reliable · proactive · adaptable · curious · detail-oriented</i></div>'
 '<div class="card" style="max-width:800px"><b>Self-check after the interview</b><br>'
 + "".join('<label style="display:block"><input type="checkbox"> %s</label>' % t for t in ["I didn’t criticise my old company.", "I gave one STAR story with “I”, not “we”.", "I used a clarifying phrase instead of “uh…”.", "I gave a salary range and said I’m open to discussing it.", "I asked two questions at the end."]) +
 '</div><textarea class="g" data-k="f7" placeholder="My best answer today was … · Next time I want to …" style="min-height:60px"></textarea>'
 '<div class="card" style="max-width:760px;background:#f3f8ff;border:1px solid #cfe0f7"><b>Why we do this</b><br><b>What we practise:</b> answering tricky and “Tell me about a time…” questions with the STAR method, spotting red flags, reacting when you don’t understand a question, and talking about the offer – salary, benefits, start date and next steps. <b>Why:</b> you are preparing for real interviews; most candidates fail on the tricky questions, not on technical ones. <b>What you take away:</b> your own STAR story, six phrases for difficult moments, the language of an offer, and a full mock interview you can repeat with ChatGPT.</div>'
 '<div style="margin-top:20px"><div class="selfa"><div class="l">Self-assessment</div><div class="r">I can answer tricky interview questions with a STAR story and talk about a job offer. How well can you do this now? 0 = I need more practice, 5 = I know this well.<div class="score" id="score"><button data-v="0">0</button><button data-v="1">1</button><button data-v="2">2</button><button data-v="3">3</button><button data-v="4">4</button><button data-v="5">5</button></div><textarea class="g" data-k="q" style="min-height:60px;margin-top:8px" placeholder="Questions for your teacher (optional)"></textarea></div></div></div>'))

nav = "<nav>" + "".join('<button data-s="s%d"%s>%s</button>' % (i + 1, ' class="on"' if i == 0 else "", lab) for i, (lab, _) in enumerate(S)) + "</nav><main>\n"
secs = "".join('<section id="s%d" class="sec%s">%s</section>\n' % (i + 1, " on" if i == 0 else "", body) for i, (_, body) in enumerate(S))
HASH = r"""(function(){function go(){var h=(location.hash||"").slice(1);if(!h)return;var b=document.querySelector('[data-s="'+h+'"]');if(b&&typeof goStep==="function")goStep(b);else if(b)b.click();}
if(document.readyState!=="loading")setTimeout(go,300);else document.addEventListener("DOMContentLoaded",function(){setTimeout(go,300)});window.addEventListener("hashchange",go);})();"""
AJS = '<script>window.WHY=%s;%s</script>' % (json.dumps(WHY, ensure_ascii=False), HASH)
i = s.index("<nav>"); j = s.index('<div class="ctl" style="margin-top:26px">')
s = s[:i] + nav + secs + s[j:]
rep(r'<title>.*?</title>', '<title>Job interview 2: tricky questions and the offer — LESSON · SPEAKING</title>')
rep(r'<header>.*?</header>', '<header><div class="n">💼 2</div><h1>Job interview 2: tricky questions and the offer</h1><div class="tag">LESSON · SPEAKING</div></header>')
rep(r'<div class="out1">.*?</div>', '<div class="out1"><b>Lesson outcome</b><span>Learners can answer tricky and “Tell me about a time…” questions with the STAR method, react when they don’t understand a question, and talk about a job offer.</span></div>')
rep(r'<details class="voc" open>.*?</details>', VOC, re.S)
rep(r'<footer>.*?</footer>', '<footer>Josh and Olivia are invented candidates. Valentyna Hordiienko · Middle Learning Architect</footer>')
rep(r'const SKILLS=\{.*?\},STAGE', 'const SKILLS={},STAGE')
rep(r'const LESSON="[^"]*"', 'const LESSON="Pavlo · Job interview 2: tricky questions and the offer"')
rep(r'const STUDENT_CODE="[^"]*"', 'const STUDENT_CODE="%s"' % code)
rep_json("KEY", KEY)
rep_json("VI", VI)
k = s.rfind("</body>"); s = s[:k] + AJS + s[k:]
open(out, "w", encoding="utf-8").write(s)
print("ok", len(S), "sections", len(KEY), "keys")
