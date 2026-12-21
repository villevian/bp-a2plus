# -*- coding: utf-8 -*-
"""BP A2 8.4 Work skills: A job interview (Pavlo, ShopFlow through-line). Built from the 8.3 lesson page shell.
Usage: python3 build_a2_8-4.py SRC_8-3_lesson.html OUT_lesson.html STUDENT_CODE
Listening audio: ../audio/8-4-2b.mp3 (AI Studio, Tom + Emily). The player appears by itself once the file is there."""
import sys, re, json
src, out, code = sys.argv[1:4]
s = open(src, encoding="utf-8").read()
# drop the 8.3 browser-voice dialogue script
s = re.sub(r'<script>const DLG=.*?</script>', '', s, count=1, flags=re.S)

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

# ---------- vocabulary ----------
VI = [
 {"en": "apply for (a job)", "ip": "/əˈplaɪ fə/", "uk": "подаватися на (вакансію)", "df": "send your CV because you want a job", "ex": "Emily applied for the QA engineer job at ShopFlow.", "co": ["apply for a job", "apply for a position"]},
 {"en": "an interviewer", "ip": "/ˈɪntəvjuːə/", "uk": "інтерв’юер (той, хто проводить співбесіду)", "df": "the person who asks the questions in an interview", "ex": "Tom and Karen are the interviewers today.", "co": ["a friendly interviewer", "ask the interviewer"]},
 {"en": "a strength", "ip": "/streŋθ/", "uk": "сильна сторона", "df": "something you do very well", "ex": "My biggest strength is attention to detail.", "co": ["my biggest strength", "strengths and weaknesses"]},
 {"en": "a weakness", "ip": "/ˈwiːknəs/", "uk": "слабка сторона", "df": "something you don’t do very well and want to improve", "ex": "My weakness is that I’m sometimes too quiet in meetings.", "co": ["my weakness", "work on a weakness"]},
 {"en": "a challenge", "ip": "/ˈtʃælɪndʒ/", "uk": "складне завдання, виклик", "df": "a difficult situation or task", "ex": "The biggest challenge was a release with 200 bugs.", "co": ["a big challenge", "face a challenge"]},
 {"en": "deal with", "ip": "/ˈdiːl wɪð/ – dealt – dealt", "uk": "справлятися з, вирішувати", "df": "do something to solve a problem", "ex": "How did you deal with the problem?", "co": ["deal with a problem", "deal with customers"]},
 {"en": "a deadline", "ip": "/ˈdedlaɪn/", "uk": "дедлайн, кінцевий термін", "df": "the day or time when work must be finished", "ex": "We found the bugs one week before the deadline.", "co": ["meet a deadline", "a tight deadline"]},
 {"en": "be on mute", "ip": "/mjuːt/", "uk": "бути з вимкненим мікрофоном", "df": "your microphone is off, so people can’t hear you", "ex": "Sorry, I can’t hear you. I think you’re on mute.", "co": ["you’re on mute", "unmute yourself"]},
 {"en": "a connection", "ip": "/kəˈnekʃn/", "uk": "з’єднання (інтернет)", "df": "how well your internet works on a call", "ex": "My connection is bad. Can I call you back?", "co": ["a bad / good connection", "an internet connection"]},
 {"en": "break up", "ip": "/breɪk ˈʌp/", "uk": "перериватися (про звук у дзвінку)", "df": "when the sound on a call stops and starts and you can’t hear well", "ex": "Sorry, you’re breaking up. Can you say that again?", "co": ["your voice is breaking up", "you’re breaking up"]},
 {"en": "get back to (sb)", "ip": "/ɡet ˈbæk tə/", "uk": "повернутися з відповіддю, зв’язатися пізніше", "df": "call or write to someone later with an answer", "ex": "Karen will get back to you on Friday.", "co": ["get back to you on Friday", "I’ll get back to you"]},
 {"en": "the next step", "ip": "/ðə ˌnekst ˈstep/", "uk": "наступний крок", "df": "what happens after this", "ex": "Thank you. What’s the next step?", "co": ["the next step is …", "What’s the next step?"]},
]
def vw(i): return '<span><a class="vw" data-i="%d">%s</a></span>' % (i, VI[i]["en"])
VOC = ('<details class="voc" open><summary>📖 Vocabulary of this lesson — click to hide / show</summary><div class="vgs">'
       '<div class="vg"><h4>The interview</h4>' + "".join(vw(i) for i in (0, 1, 2, 3)) + '</div>'
       '<div class="vg"><h4>Your examples</h4>' + "".join(vw(i) for i in (4, 5, 6)) + '</div>'
       '<div class="vg"><h4>Online calls · after the interview</h4>' + "".join(vw(i) for i in (7, 8, 9, 10, 11)) + '</div></div></details>')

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
# 1 Lead-in
S.append(('1', '<div class="bsec">Lead-in</div><p class="ins"><b class="x">1</b>Have you ever had a job interview <b>online</b> – on Zoom, Google Meet or Teams? What was easy? What was difficult? Which of these questions is the most difficult for you?</p>'
 '<div class="gbox"><b>Tell me about yourself. · Why did you apply for this job? · What are your strengths? · What is your weakness? · Tell me about a challenge. · Do you have any questions for us?</b></div>'
 '<textarea class="g" data-k="l1" placeholder="I’ve had … online interviews. It was easy / difficult to … The most difficult question for me is … because …" style="min-height:60px"></textarea>'
 '<p class="hint">🇺🇦 У 8.2 ShopFlow шукала людей, у 8.3 Сергій уже почав там працювати. Тепер ShopFlow проводить онлайн-співбесіду на вакансію QA engineer. А в кінці уроку співбесіду на Junior C# Developer проходите ви.</p>'))
# 2A guess from context
G = [("Emily Parker <b>applied for</b> the QA engineer job at ShopFlow. She sent her CV last week.", "<b>apply for</b> – подаватися на вакансію (надіслати CV, бо хочеш цю роботу)"),
     ("Tom, the team lead, is the <b>interviewer</b> today – he asks the questions.", "<b>interviewer</b> – той, хто проводить співбесіду"),
     ("Emily’s biggest <b>strength</b> is attention to detail: she always finds small bugs.", "<b>strength</b> – сильна сторона"),
     ("Her <b>weakness</b>? She sometimes spends too much time on small things.", "<b>weakness</b> – слабка сторона"),
     ("The biggest <b>challenge</b> in her last job: 200 bugs and only one week before the <b>deadline</b>.", "<b>challenge</b> – складне завдання · <b>deadline</b> – кінцевий термін"),
     ("She <b>dealt with</b> it: she made a list, talked to the developers and fixed the top bugs first.", "<b>deal with</b> – справитися з (проблемою), вирішити"),
     ("Tom can’t hear Emily. “Emily, I think you’re <b>on mute</b>!”", "<b>be on mute</b> – мікрофон вимкнений"),
     ("Her voice is <b>breaking up</b> – the internet <b>connection</b> is bad.", "<b>break up</b> – звук переривається · <b>connection</b> – з’єднання"),
     ("At the end Tom says: “Karen will <b>get back to</b> you on Friday.” Then Emily knows <b>the next step</b>.", "<b>get back to</b> – зв’язатися пізніше з відповіддю · <b>the next step</b> – наступний крок")]
rows = "".join('<div class="row">%d %s<br><input class="g" data-k="c2_%d" style="width:360px" placeholder="I think it means …"><details style="margin:2px 0 8px"><summary class="hint">Check</summary>%s</details></div>' % (i + 1, t, i, a) for i, (t, a) in enumerate(G))
S.append(('2A', '<div class="bsec">Vocabulary · Guess from context</div><p class="ins"><b class="x">2</b><b>A</b> Read about the interview at ShopFlow. What do the words in <b>bold</b> mean? Guess from the context – don’t translate yet. Then open the answer.</p>' + rows))
# 2B listening: gist
AUD = ('<div style="margin:10px 0"><b>🎧 8.4 · An online interview at ShopFlow: Tom and Emily</b><div id="aud2">'
       '<p class="hint">🎧 The audio will appear here very soon. If you don’t see a player, your teacher will read the dialogue.</p></div></div>')
GIST = [("What job is the interview for?", ["a QA engineer", "a C# developer", "a project manager"], "a QA engineer"),
        ("What is the problem at the start of the call?", ["Emily is late.", "Tom’s voice is breaking up.", "Emily’s camera doesn’t work."], "Tom’s voice is breaking up."),
        ("What is Emily’s biggest strength?", ["She works very fast.", "attention to detail", "She speaks three languages."], "attention to detail"),
        ("Did Emily’s team finish the big release on time?", ["Yes, they released on time.", "No, they were one week late.", "She doesn’t say."], "Yes, they released on time."),
        ("What is the next step for Emily?", ["Tom gives her the job today.", "Karen will get back to her on Friday.", "She has a technical interview tomorrow."], "Karen will get back to her on Friday.")]
rows = "".join('<div class="row">%d %s %s</div>' % (i + 1, q, sel("v2a_%d" % (i + 1), o, a, 330)) for i, (q, o, a) in enumerate(GIST))
S.append(('2B', '<div class="bsec">Listening · The interview</div><p class="ins"><b class="x">2</b><b>B</b> 🎧 Tom, the team lead at ShopFlow, interviews Emily on a video call. Listen <b>once</b>, without stopping. Choose the answers.</p>'
 + AUD + rows + check("v2a")))
# 2C listening: gaps, no word box
L = [("Emily: Sorry, can you say that again? Your voice is ", gap("v2_1", ["breaking"]), " up."),
     ("Tom: Thanks for ", gap("v2_2", ["joining"]), " the call."),
     ("Emily: I’ve ", gap("v2_3", ["worked"]), " in testing for four years."),
     ("Emily: I’m ", gap("v2_4", ["responsible"]), " for testing the mobile app."),
     ("Tom: Why did you ", gap("v2_5", ["apply"]), " for this job?"),
     ("Emily: I think my biggest ", gap("v2_6", ["strength"]), " is attention to detail."),
     ("Emily: Sometimes I ", gap("v2_7", ["spend"]), " too much time on small things."),
     ("Tom: Tell me about a challenge. How did you ", gap("v2_8", ["deal"]), " with it?"),
     ("Emily: We fixed the most important bugs ", gap("v2_9", ["first"]), "."),
     ("Tom: Sorry, I can’t hear you. I think you’re on ", gap("v2_10", ["mute"]), "."),
     ("Emily: Thank you. And what’s the next ", gap("v2_11", ["step"]), "?"),
     ("Tom: Karen from HR will get ", gap("v2_12", ["back"]), " to you on Friday.")]
rows = "".join('<div class="row">%d %s%s%s</div>' % (i + 1, a, b, c) for i, (a, b, c) in enumerate(L))
S.append(('2C', '<div class="bsec">Listening · Exact words</div><p class="ins"><b class="x">2</b><b>C</b> 🎧 Listen again. Complete the sentences from memory – <b>no word box</b>. One word in each gap.</p>'
 '<p class="hint">🇺🇦 Можна ставити на паузу. Спочатку пишіть по пам’яті, потім перевіряйте.</p>' + rows + check("v2")))
# 3 interview questions -> answers
OPTS3 = ["I’m a … I’ve worked in … for … years.", "Because I want to … and I like your …", "My biggest strength is … For example, last year I …",
         "Sometimes I … , so now I …", "Last year we had a problem with … I … and we …", "Yes. What does a typical day look like? And what’s the next step?"]
Q3 = ["Tell me about yourself.", "Why did you apply for this job?", "What are your strengths?", "What is your weakness?", "Tell me about a challenge. How did you deal with it?", "Do you have any questions for us?"]
sh = [OPTS3[i] for i in (3, 0, 5, 2, 4, 1)]
rows = "".join('<div class="row">%d <b>%s</b><br>%s</div>' % (i + 1, q, sel("f3_%d" % (i + 1), sh, OPTS3[i], 520)) for i, q in enumerate(Q3))
S.append(('3', '<div class="bsec">Interview language · Questions and answers</div><p class="ins"><b class="x">3</b>Match each interview question with the best way to start the answer.</p>' + rows + check("f3") +
 '<div class="gbox"><div class="gh">Which tense in an interview?</div>'
 '<p><b>About you now</b> – Present Simple: <i>I’m a C# developer. I work with SQL every day.</i></p>'
 '<p><b>Your experience up to now</b> – Present Perfect: <i>I’ve worked in IT for two years. I’ve built two apps.</i></p>'
 '<p><b>A story with a time</b> (a challenge, an example) – Past Simple: <i>Last year we had a bug in the payment page. I found it in the logs and fixed it.</i></p>'
 '<p><b>The future</b> – want to / will: <i>I want to learn Azure. Karen will get back to you.</i></p></div>'
 '<p class="hint">🇺🇦 Те саме, що в 8.3: є «коли» (last year, in May) – Past Simple; досвід до сьогодні – Present Perfect.</p>'))
# 4 online call
W4 = [("Can you ", "o4_1", ["hear"], " me OK?"), ("Sorry, you’re ", "o4_2", ["breaking"], " up. Can you say that again?"),
      ("I can’t hear you. I think you’re on ", "o4_3", ["mute"], "."), ("Sorry, could you ", "o4_4", ["repeat"], " the question, please?"),
      ("My ", "o4_5", ["connection"], " is bad. Can I call you back in a minute?"), ("I’ll ", "o4_6", ["share"], " my screen and show you my project."),
      ("Sorry, my ", "o4_7", ["camera"], " isn’t working. You can hear me, but you can’t see me.")]
rows = "".join('<div class="row">%d %s%s%s</div>' % (i + 1, a, gap(k, ans, 130), b) for i, (a, k, ans, b) in enumerate(W4))
TIPS = [("Test your camera and microphone 15 minutes before the call.", "Do", "щоб не витрачати час на технічні проблеми / no time lost on tech problems"),
        ("Sit with a bright window behind you.", "Don’t", "вас не буде видно, тільки темний силует / they see only a dark shape"),
        ("Look at the camera when you speak, not at your own face.", "Do", "так виглядає як зоровий контакт / it looks like eye contact"),
        ("Join the call five minutes late – it’s online, so it’s OK.", "Don’t", "онлайн теж треба вчасно / online, be on time too"),
        ("Keep your CV and short notes next to the laptop.", "Do", "можна подивитися на ключові слова / you can look at key words"),
        ("Leave Telegram and Slack notifications on.", "Don’t", "звуки відволікають вас і інтерв’юера / sounds distract you both"),
        ("Prepare one or two questions for the interviewer.", "Do", "це показує інтерес до компанії / it shows interest in the company")]
rows2 = "".join('<div class="row">%d %s %s</div>' % (i + 1, t, sel("d4_%d" % (i + 1), ["Do", "Don’t"], a, 110, w)) for i, (t, a, w) in enumerate(TIPS))
S.append(('4', '<div class="bsec">Online interviews · Problems on a call</div><p class="ins"><b class="x">4</b><b>A</b> What do people say when something goes wrong on a video call? Complete the phrases.</p>'
 '<div class="gbox"><b>hear · breaking · mute · repeat · connection · share · camera</b></div>' + rows + check("o4") +
 '<p class="ins"><b class="x">4</b><b>B</b> Tips for an online interview. <b>Do</b> or <b>Don’t</b>?</p>' + rows2 + check("d4")))
# 5 good or weak answer
A5 = [("What are your strengths?", "I’m a hard worker. I’m friendly. I’m good at everything.", "I learn fast. For example, last year I learned SQL in two months and used it in my finance app.", "B",
       "B: є приклад і результат / B has an example and a result"),
      ("Tell me about a challenge.", "Last month our app crashed for 500 users. I found the problem in the logs, fixed it in two hours and wrote a test for it.", "I have a lot of challenges. Every day is a challenge. I always deal with them.", "A",
       "A: конкретна історія в Past Simple / A tells a real story in the Past Simple"),
      ("What is your weakness?", "I don’t have any weaknesses.", "Sometimes I’m too quiet in meetings, so now I prepare one question before every meeting.", "B",
       "B: чесно + що ви з цим робите / B is honest and shows what you do about it")]
rows = "".join('<div class="card" style="max-width:760px;margin:10px 0"><b>%d “%s”</b><br><b>A</b> %s<br><b>B</b> %s<br>Better answer: %s</div>' % (i + 1, q, a, b, sel("a5_%d" % (i + 1), ["A", "B"], ans, 90, w)) for i, (q, a, b, ans, w) in enumerate(A5))
S.append(('5', '<div class="bsec">Speaking skills · A good answer</div><p class="ins"><b class="x">5</b><b>A</b> Read two answers to each question. Which answer is better? Why?</p>' + rows + check("a5") +
 '<div class="gbox"><div class="gh">A good interview answer</div><p><b>1 Answer</b> – <i>My biggest strength is …</i> → <b>2 Example</b> (Past Simple: when, what you did) – <i>For example, last year I …</i> → <b>3 Result</b> – <i>So we released on time. / It saved a lot of time.</i></p></div>'
 '<p class="ins"><b class="x">5</b><b>B</b> This answer is weak. Make it better: answer + example + result.</p>'
 '<div class="card" style="max-width:760px"><b>“Why did you apply for this job?”</b> – <i>Because I need a job.</i></div>'
 '<textarea class="g" data-k="w5" placeholder="Because I want to … I’ve … For example, … " style="min-height:70px;margin-top:8px"></textarea>'))
# 6 prepare
S.append(('6', '<div class="bsec">Prepare · Your answers</div><p class="ins"><b class="x">6</b>Get ready for your interview at ShopFlow for the <b>Junior C# Developer</b> job. Write <b>key words only</b> – not full sentences. Use your “About myself” text from the homework.</p>'
 '<div class="two"><div class="gbox" style="margin:0"><div class="gh">Tell me about yourself</div><p>1 who I am and what I’m looking for</p><p>2 my most recent job</p><p>3 before that</p><p>4 since then: course and projects</p><p>5 what I want now</p></div>'
 '<div class="gbox" style="margin:0"><div class="gh">Useful phrases</div><p>I’m looking for a junior C# developer role.</p><p>In my most recent role, I …</p><p>Before that, I worked at … where I …</p><p>Since then, I’ve completed … and I’ve built …</p><p>Now I want to focus on …</p></div></div>'
 '<textarea class="g" data-k="p6a" placeholder="Tell me about yourself: key words" style="min-height:70px;margin-top:12px"></textarea>'
 '<textarea class="g" data-k="p6b" placeholder="My strength + an example (when? what did I do? result?)" style="min-height:50px;margin-top:8px"></textarea>'
 '<textarea class="g" data-k="p6c" placeholder="A challenge: what happened? how did I deal with it? result?" style="min-height:50px;margin-top:8px"></textarea>'
 '<input class="g" data-k="p6d" style="width:100%;margin-top:8px" placeholder="My question for the interviewer: …">'
 '<p class="hint">🇺🇦 Ключові слова, а не текст: на співбесіді ви не читаєте, а розповідаєте.</p>'))
# 7 final speaking
S.append(('7', '<div class="bsec">Speaking · Your online interview at ShopFlow</div><p class="ins"><b class="x">7</b>ShopFlow needs one more <b>Junior C# Developer</b>. Your teacher is Tom, the team lead. It’s a video call. Start the call, answer Tom’s questions with an <b>example</b>, ask your question, and finish the call politely. Look at your key words, but <b>don’t read</b>.</p>'
 '<div class="card" style="max-width:760px"><b>Tom’s questions</b><br>Can you hear me OK? · Tell me about yourself. · Why did you apply for this job? · What are your strengths? · What is your weakness? · Tell me about a challenge in your last job. How did you deal with it? · Have you ever worked in a team? · Do you have any questions for us?</div>'
 '<div class="ext"><i>Start: Hi Tom, yes, I can hear you well. Thank you for inviting me. · Finish: Thank you for your time. What’s the next step? · Have a nice day!</i></div>'
 '<textarea class="g" data-k="s7" placeholder="After the interview: one answer I gave well, one answer I want to make better" style="min-height:60px"></textarea>'
 '<div class="card" style="max-width:760px;background:#f3f8ff;border:1px solid #cfe0f7"><b>Why we do this</b><br><b>What we practise:</b> answering the six typical interview questions with an answer, an example and a result, and phrases for problems on a video call. <b>Why:</b> you are looking for a junior C# role, and most first interviews in IT are online and in English. <b>What you take away:</b> your own answers to “Tell me about yourself”, “strengths”, “weakness” and “a challenge”, and the call phrases you can use in a real interview this week. <b>Next:</b> in 8.5 you change sides – you are the interviewer and choose the best candidate. After unit 8 we have the big A2 test.<p class="hint" style="margin:6px 0 0">🇺🇦 Після уроку ви можете пройти таку саму співбесіду ще раз із ChatGPT (промпт у домашці 8.3).</p></div>'
 '<div style="margin-top:20px"><div class="selfa"><div class="l">Self-assessment</div><div class="r">I can answer typical job interview questions with examples and deal with problems on a video call. How well can you do this now? 0 = I need more practice, 5 = I know this well.<div class="score" id="score"><button data-v="0">0</button><button data-v="1">1</button><button data-v="2">2</button><button data-v="3">3</button><button data-v="4">4</button><button data-v="5">5</button></div><textarea class="g" data-k="q" style="min-height:60px;margin-top:8px" placeholder="Questions for your teacher (optional)"></textarea></div></div></div>'))

nav = "<nav>" + "".join('<button data-s="s%d"%s>%s</button>' % (i + 1, ' class="on"' if i == 0 else "", lab) for i, (lab, _) in enumerate(S)) + "</nav><main>\n"
secs = "".join('<section id="s%d" class="sec%s">%s</section>\n' % (i + 1, " on" if i == 0 else "", body) for i, (_, body) in enumerate(S))

AJS = ('<script>window.WHY=%s;(function(){const src="../audio/8-4-2b.mp3";try{fetch(src,{method:"HEAD",cache:"no-store"}).then(r=>{if(r.ok){'
       'document.getElementById("aud2").innerHTML=\'<audio controls preload="none" style="width:100%%;max-width:560px" src="\'+src+\'"></audio><p class="hint">Listen once for 2B, then again for 2C (you can pause).</p>\'}}).catch(()=>{})}catch(e){}})();</script>') % json.dumps(WHY, ensure_ascii=False)

i = s.index("<nav>"); j = s.index('<div class="ctl" style="margin-top:26px">')
s = s[:i] + nav + secs + s[j:]
rep(r'<title>.*?</title>', '<title>8.4 Work skills: A job interview — LESSON · SPEAKING</title>')
rep(r'<header>.*?</header>', '<header><div class="n">8.4</div><h1>Work skills: A job interview</h1><div class="tag">LESSON · SPEAKING</div></header>')
rep(r'<div class="out1">.*?</div>', '<div class="out1"><b>Lesson outcome</b><span>Learners can answer typical job interview questions with examples and deal with problems on an online call.</span></div>')
rep(r'<details class="voc" open>.*?</details>', VOC, re.S)
rep(r'<footer>.*?</footer>', '<footer>Adapted for IT. The ShopFlow interview is an original scene recorded with AI voices; Tom and Emily are invented. Valentyna Hordiienko · Middle Learning Architect</footer>')
rep(r'const SKILLS=\{.*?\},STAGE', 'const SKILLS={"v2a": "listening", "v2": "listening", "f3": "vocabulary:interview questions", "o4": "vocabulary:online calls", "d4": "reading:online interview tips", "a5": "speaking:interview answers"},STAGE')
rep(r'const LESSON="[^"]*"', 'const LESSON="BP A2 8.4 Work skills: A job interview · Lesson"')
rep(r'const STUDENT_CODE="[^"]*"', 'const STUDENT_CODE="%s"' % code)
rep_json("KEY", KEY)
rep_json("VI", VI)
k = s.rfind("</body>"); s = s[:k] + AJS + s[k:]
open(out, "w", encoding="utf-8").write(s)
print("ok", len(S), "sections", len(KEY), "keys")
