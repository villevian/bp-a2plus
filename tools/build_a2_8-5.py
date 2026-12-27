# -*- coding: utf-8 -*-
"""BP A2 8.5 Business workshop: The interviewer and the candidate (Pavlo, ShopFlow through-line). Built from the 8.4 lesson page shell.
Usage: python3 build_a2_8-5.py SRC_8-4_lesson.html OUT_lesson.html STUDENT_CODE
Listening audio: ../audio/8-5-2b.mp3 (AI Studio, Karen + Tom). The normal player appears by itself once the file is there."""
import sys, re, json
src, out, code = sys.argv[1:4]
s = open(src, encoding="utf-8").read()
s = re.sub(r'<script>window\.WHY=.*?</script>', '', s, count=1, flags=re.S)   # drop the 8.4 audio/why script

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
 {"en": "screen CVs", "ip": "/skriːn ˌsiːˈviːz/", "uk": "переглядати й відбирати резюме", "df": "look at many CVs quickly and choose the good ones", "ex": "An AI tool screens the CVs at ShopFlow.", "co": ["screen CVs", "screen candidates"]},
 {"en": "a shortlist", "ip": "/ˈʃɔːtlɪst/", "uk": "короткий список (найкращих кандидатів)", "df": "the few best candidates you invite to an interview", "ex": "Karen has a shortlist of three candidates.", "co": ["be on the shortlist", "a shortlist of three"]},
 {"en": "fair", "ip": "/feə/", "uk": "чесний, справедливий", "df": "the same rules for everyone", "ex": "Is the AI tool fair to every candidate?", "co": ["a fair process", "fair to everyone"]},
 {"en": "a bias", "ip": "/ˈbaɪəs/", "uk": "упередженість", "df": "when a person or a tool likes one group more than another, not for a good reason", "ex": "The AI tool can have a bias: it likes long CVs.", "co": ["have a bias", "a bias against"]},
 {"en": "reject", "ip": "/rɪˈdʒekt/", "uk": "відхиляти (кандидата)", "df": "say no to a candidate", "ex": "Last year the AI tool rejected some good people.", "co": ["reject a candidate", "reject an application"]},
 {"en": "a test task", "ip": "/ˈtest tɑːsk/", "uk": "тестове завдання", "df": "a small piece of work a candidate does to show their skills", "ex": "Jake’s test task was excellent.", "co": ["do a test task", "send a test task"]},
 {"en": "a red flag", "ip": "/ˌred ˈflæɡ/", "uk": "тривожний сигнал", "df": "a sign that something may be a problem", "ex": "Four jobs in two years is a red flag.", "co": ["a big red flag", "see a red flag"]},
 {"en": "a cover letter", "ip": "/ˈkʌvə ˌletə/", "uk": "супровідний лист", "df": "a short letter you send with your CV: why you want the job", "ex": "Her cover letter was short but very clear.", "co": ["write a cover letter", "send a CV and a cover letter"]},
 {"en": "a reference", "ip": "/ˈrefrəns/", "uk": "рекомендація (від колишнього керівника)", "df": "a person from your old job who says what kind of worker you are", "ex": "Let’s call their references too.", "co": ["call a reference", "give a reference"]},
 {"en": "a job offer", "ip": "/ˈdʒɒb ˌɒfə/", "uk": "пропозиція роботи", "df": "when a company says “We want you – here is the job”", "ex": "We’ll make one job offer by Friday.", "co": ["make a job offer", "accept a job offer"]},
 {"en": "hire", "ip": "/ˈhaɪə/", "uk": "наймати на роботу", "df": "give someone a job", "ex": "We hire people, not CVs.", "co": ["hire a developer", "hire the best person"]},
]
def vw(i): return '<span><a class="vw" data-i="%d">%s</a></span>' % (i, VI[i]["en"])
VOC = ('<details class="voc" open><summary>📖 Vocabulary of this lesson — click to hide / show</summary><div class="vgs">'
       '<div class="vg"><h4>Before the interview</h4>' + "".join(vw(i) for i in (0, 1, 7, 5)) + '</div>'
       '<div class="vg"><h4>AI in hiring</h4>' + "".join(vw(i) for i in (2, 3, 4)) + '</div>'
       '<div class="vg"><h4>The decision</h4>' + "".join(vw(i) for i in (6, 8, 9, 10)) + '</div></div></details>')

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
S.append(('1', '<div class="bsec">Lead-in · Change sides</div><p class="ins"><b class="x">1</b>In 8.4 you were the <b>candidate</b>. Today you are on both sides of the table. Think and answer:</p>'
 '<div class="gbox"><b>1</b> Have you ever been the interviewer – for example, when your team chose a new person? <br><b>2</b> Today many companies use AI tools to read CVs before a person reads them. Is that a good idea? Why? / Why not?</div>'
 '<textarea class="g" data-k="l1" placeholder="I’ve never … / I once … · I think AI tools are good for … but …" style="min-height:60px"></textarea>'
 '<p class="hint">🇺🇦 Наскрізний кейс юніту: у 8.2 ShopFlow шукала людей, у 8.3 Сергій почав там працювати, у 8.4 Том проводив співбесіду онлайн. Сьогодні ShopFlow шукає Junior Technical Support Engineer – саме вашу роль з Devart. Спочатку ви кандидат, потім інтерв’юер, і в кінці вирішуєте, кого найняти.</p>'))
# 2A guess from context
G = [("ShopFlow has a new job: <b>Junior Technical Support Engineer</b>. More than 200 people have applied. An AI tool <b>screens the CVs</b> first.", "<b>screen CVs</b> – швидко переглянути багато резюме й відібрати хороші"),
     ("After the AI tool, Karen from HR has a <b>shortlist</b> of three candidates. She invites them to an interview.", "<b>shortlist</b> – короткий список найкращих кандидатів"),
     ("Tom asks: “Is the AI tool <b>fair</b>? Does it use the same rules for everyone?”", "<b>fair</b> – чесний, однакові правила для всіх"),
     ("The AI tool can have a <b>bias</b>: it likes long CVs with lots of key words, and it doesn’t like short ones.", "<b>bias</b> – упередженість (любить одну групу більше без причини)"),
     ("Last year the AI tool <b>rejected</b> some good people. They never got an interview.", "<b>reject</b> – відхилити, сказати кандидату «ні»"),
     ("Every candidate does a small <b>test task</b>: they read a customer’s message and find the problem.", "<b>test task</b> – тестове завдання"),
     ("One candidate has changed jobs four times in two years. Karen thinks it’s a <b>red flag</b>.", "<b>red flag</b> – тривожний сигнал, можлива проблема"),
     ("With the CV, each candidate sends a short <b>cover letter</b>: why they want this job.", "<b>cover letter</b> – супровідний лист до резюме"),
     ("Before the decision, Tom calls the candidates’ <b>references</b> – their old managers.", "<b>reference</b> – людина з попередньої роботи, яка дає рекомендацію"),
     ("Then ShopFlow <b>hires</b> one person and <b>makes a job offer</b> by Friday.", "<b>hire</b> – найняти · <b>make a job offer</b> – запропонувати роботу")]
rows = "".join('<div class="row">%d %s<br><input class="g" data-k="c2_%d" style="width:360px" placeholder="I think it means …"><details style="margin:2px 0 8px"><summary class="hint">Check</summary>%s</details></div>' % (i + 1, t, i, a) for i, (t, a) in enumerate(G))
S.append(('2A', '<div class="bsec">Vocabulary · Guess from context</div><p class="ins"><b class="x">2</b><b>A</b> Read about the new job at ShopFlow. What do the words in <b>bold</b> mean? Guess from the context – don’t translate yet. Then open the answer.</p>' + rows))
# 2B listening gist
AUD = ('<div style="margin:10px 0"><b>🎧 8.5 · Karen and Tom talk about the shortlist</b><div id="aud2">'
       '<p class="hint">🎧 Аудіо з’явиться тут. Якщо плеєра немає, викладач прочитає діалог.</p></div></div>')
GIST = [("What job are Karen and Tom talking about?", ["Junior Technical Support Engineer", "QA engineer", "Junior C# Developer"], "Junior Technical Support Engineer"),
        ("How many applications have they had?", ["three", "more than two hundred", "about twenty"], "more than two hundred"),
        ("What problem can the AI tool have?", ["It can have a bias.", "It is very slow.", "It doesn’t read English."], "It can have a bias."),
        ("Who has worked in technical support?", ["Maya Lopez", "Jake Turner", "Olivia Chen"], "Olivia Chen"),
        ("What will they do by Friday?", ["reject all three candidates", "make one job offer", "buy a new AI tool"], "make one job offer")]
rows = "".join('<div class="row">%d %s %s</div>' % (i + 1, q, sel("v2a_%d" % (i + 1), o, a, 330)) for i, (q, o, a) in enumerate(GIST))
S.append(('2B', '<div class="bsec">Listening · The shortlist</div><p class="ins"><b class="x">2</b><b>B</b> 🎧 Karen from HR and Tom, the team lead, talk about the candidates for the support job. Listen <b>once</b>, without stopping. Choose the answers.</p>'
 + AUD + rows + check("v2a")))
# 2C exact words, no word box
L = [("Karen: Our AI tool ", gap("v2_1", ["screened"]), " the CVs."),
     ("Karen: Now we have a ", gap("v2_2", ["shortlist"]), " of three candidates."),
     ("Tom: But is the AI tool ", gap("v2_3", ["fair"]), "?"),
     ("Tom: Last year it ", gap("v2_4", ["rejected"]), " some good people."),
     ("Karen: The AI tool can have a ", gap("v2_5", ["bias"]), "."),
     ("Karen: But she hasn’t worked with ", gap("v2_6", ["databases"]), "."),
     ("Karen: His test ", gap("v2_7", ["task"]), " was excellent."),
     ("Karen: But there’s one red ", gap("v2_8", ["flag"]), "."),
     ("Karen: Her cover ", gap("v2_9", ["letter"]), " was short but very clear."),
     ("Tom: Let’s call their ", gap("v2_10", ["references"]), " too."),
     ("Karen: Then we’ll make one job ", gap("v2_11", ["offer"]), " by Friday."),
     ("Tom: We ", gap("v2_12", ["hire"]), " people, not CVs.")]
rows = "".join('<div class="row">%d %s%s%s</div>' % (i + 1, a, b, c) for i, (a, b, c) in enumerate(L))
S.append(('2C', '<div class="bsec">Listening · Exact words</div><p class="ins"><b class="x">2</b><b>C</b> 🎧 Listen again. Complete the sentences from memory – <b>no word box</b>. One word in each gap.</p>'
 '<p class="hint">🇺🇦 Можна ставити на паузу. Спочатку пишіть по пам’яті, потім перевіряйте.</p>' + rows + check("v2")))
# 3 reading: job ad + three candidates
AD = ('<div class="card" style="max-width:780px;background:#f3f8ff;border:1px solid #cfe0f7"><b>ShopFlow · Junior Technical Support Engineer</b> · remote · full-time<br>'
      '<b>Essential:</b> 1+ year in technical support or customer service · basic SQL · good English<br>'
      '<b>Useful:</b> C# / .NET · experience with bug reports · calm with angry customers<br>'
      '<b>You will:</b> answer customers’ questions, reproduce problems, check if it is a bug, send the details to the developers</div>')
C = [("Maya Lopez", "Phoenix, AZ", "I’ve worked in a call center for an internet company for three years. I talk to 40–50 customers a day, and I’m very calm with angry people. I haven’t worked with databases, but I started an online SQL course this month. I want to move into IT."),
     ("Jake Turner", "Denver, CO", "I finished a C# bootcamp last year, and since then I’ve built two apps: a to-do app and a weather bot. I’ve had four jobs in two years – barista, delivery driver, intern and freelancer. I want a job where I can learn fast. My test task: 10/10."),
     ("Olivia Chen", "Seattle, WA", "I worked in technical support for a software company for two years. I reproduced customers’ problems, wrote SQL queries and sent bug reports to the developers. Customers gave me 4.8 out of 5. I know some C#. I haven’t done the test task yet – it’s on Monday.")]
cards = "".join('<div class="card" style="max-width:780px;margin:8px 0"><b>%s</b> · %s<br><i>“%s”</i></div>' % c for c in C)
NAMES = ["Maya Lopez", "Jake Turner", "Olivia Chen"]
R3 = [("has worked with SQL in a real job?", "Olivia Chen"), ("has built apps?", "Jake Turner"), ("talks to the most customers every day?", "Maya Lopez"),
      ("has changed jobs a lot?", "Jake Turner"), ("hasn’t done the test task yet?", "Olivia Chen"), ("has just started learning SQL?", "Maya Lopez")]
rows = "".join('<div class="row">%d Who %s %s</div>' % (i + 1, q, sel("r3_%d" % (i + 1), NAMES, a, 190)) for i, (q, a) in enumerate(R3))
S.append(('3', '<div class="bsec">Reading · Three candidates</div><p class="ins"><b class="x">3</b><b>A</b> Read the job ad and the three candidates’ profiles from the shortlist.</p>' + AD + cards +
 '<p class="ins"><b class="x">3</b><b>B</b> Who …?</p>' + rows + check("r3") +
 '<p class="ins"><b class="x">3</b><b>C</b> For each candidate write one <b>strength</b> and one <b>red flag</b> (or question). Key words only.</p>'
 '<table class="tb"><tr><th></th><th>Strength</th><th>Red flag / question</th></tr>' +
 "".join('<tr><td><b>%s</b></td><td><input class="g" data-k="t3_%da" style="width:220px"></td><td><input class="g" data-k="t3_%db" style="width:220px"></td></tr>' % (n, i, i) for i, n in enumerate(NAMES)) + '</table>'))
# 4 interviewer questions
Q4 = [("", "q4_1", ["Have"], " you ever worked with SQL?"), ("How long ", "q4_2", ["have"], " you worked in customer service?"),
      ("When ", "q4_3", ["did"], " you finish the bootcamp?"), ("What ", "q4_4", ["did"], " you do when a customer was angry?"),
      ("Why ", "q4_5", ["did"], " you change jobs so often?"), ("What ", "q4_6", ["are"], " you working on now?"),
      ("", "q4_7", ["Have"], " you ever written a bug report?"), ("Why do you want to work ", "q4_8", ["for"], " ShopFlow?")]
rows = "".join('<div class="row">%d %s%s%s</div>' % (i + 1, a, gap(k, ans, 80), b) for i, (a, k, ans, b) in enumerate(Q4))
S.append(('4', '<div class="bsec">Interviewer language · Questions</div><p class="ins"><b class="x">4</b><b>A</b> Karen wrote questions for the interviews. Complete them with <b>have</b>, <b>did</b>, <b>are</b> or <b>for</b>.</p>'
 + rows + check("q4") +
 '<div class="gbox"><div class="gh">Questions in an interview</div>'
 '<p><b>Experience up to now</b> – Present Perfect: <i>Have you ever worked with SQL? How long have you worked in support?</i></p>'
 '<p><b>A finished time or a story</b> – Past Simple: <i>When did you finish the bootcamp? What did you do when …?</i></p>'
 '<p><b>Now, this period</b> – Present Continuous: <i>What are you working on now?</i></p></div>'
 '<p class="hint">🇺🇦 Те саме правило, що у ваших відповідях з 8.3–8.4, тільки тепер у питаннях: досвід до сьогодні → have you…?; конкретний момент у минулому → did you…?</p>'
 '<p class="ins"><b class="x">4</b><b>B</b> Write <b>two more</b> questions for the candidates: one with <i>Have you ever …?</i> and one with <i>When / What did you …?</i></p>'
 '<input class="g" data-k="w4a" style="width:100%" placeholder="Have you ever …?"><input class="g" data-k="w4b" style="width:100%;margin-top:8px" placeholder="When / What did you …?">'))
# 5 Pavlo = candidate
S.append(('5', '<div class="bsec">Role-play 1 · You are the candidate</div><p class="ins"><b class="x">5</b>You apply for the same job: <b>Junior Technical Support Engineer</b> at ShopFlow. Your teacher is Karen from HR. Answer her questions. Use your <b>5 support steps</b> from the 8.4 homework, an <b>example</b> and a <b>result</b>. Don’t read – look at the key words.</p>'
 '<div class="two"><div class="gbox" style="margin:0"><div class="gh">My 5 support steps</div><p>1 A customer reported an issue.</p><p>2 I asked for more details.</p><p>3 I wrote code to reproduce it.</p><p>4 I checked if it was a product bug.</p><p>5 I solved it or sent the details to the developers.</p></div>'
 '<div class="gbox" style="margin:0"><div class="gh">Karen’s questions</div><p>Tell me about yourself.</p><p>Have you ever worked in technical support?</p><p>What did you do when a customer reported an issue?</p><p>Have you ever worked with SQL?</p><p>What are you working on now?</p><p>Why do you want to work for ShopFlow?</p></div></div>'
 '<div class="ext"><i>Start: Hi Karen, yes, I can hear you well. Thank you for inviting me. · Finish: Thank you for your time. What’s the next step?</i></div>'
 '<textarea class="g" data-k="p5" placeholder="After the role-play: my best answer was … / next time I want to say …" style="min-height:50px"></textarea>'))
# 6 Pavlo = interviewer
CR = ["Tech skills", "Experience with customers", "Communication", "Motivation"]
S.append(('6', '<div class="bsec">Role-play 2 · You are the interviewer</div><p class="ins"><b class="x">6</b>Now change sides. You are Tom, the team lead. Your teacher is one of the candidates from Exercise 3. Choose <b>five</b> questions from Exercise 4, ask them, listen and take notes. Give a score from 1 to 5.</p>'
 '<p class="hint">🇺🇦 Слухайте відповіді й ставте уточнювальне питання: <i>Can you give me an example? · What happened next? · How long did it take?</i></p>'
 '<table class="tb"><tr><th>Candidate</th>' + "".join("<th>%s</th>" % c for c in CR) + '<th>Notes</th></tr>' +
 "".join('<tr><td><b>%s</b></td>%s<td><input class="g" data-k="n6_%d" style="width:180px"></td></tr>' % (n, "".join('<td><input class="g" data-k="s6_%d_%d" style="width:52px" placeholder="1–5"></td>' % (i, j) for j in range(4)), i) for i, n in enumerate(NAMES)) + '</table>'
 '<div class="ext"><i>Start the interview: Hi …, thanks for joining the call. I’m Tom, the team lead. · Finish: Thank you for your time. Karen will get back to you by Friday.</i></div>'))
# 7 Slack decision
S.append(('7', '<div class="bsec">Writing · Your decision in Slack</div><p class="ins"><b class="x">7</b>Write a short Slack message to Karen (HR). Who should ShopFlow <b>hire</b>? Give two reasons and say why not the others. 4–6 sentences.</p>'
 '<div class="card" style="max-width:780px"><b>Useful language</b><br>I’ve interviewed the three candidates. · I think we should hire … because she / he has … · She’s worked in … for … years. · … has great tech skills, but … is a red flag. · Can we make … a job offer by Friday? · Let’s call … references first.</div>'
 '<textarea class="g" data-k="w7" placeholder="Hi Karen! I’ve interviewed the three candidates for the support job. I think we should hire …" style="min-height:110px;margin-top:8px"></textarea>'
 '<p class="hint">🇺🇦 Пишемо як у Slack: коротко, по-дружньому, без «Dear» і підписів.</p>'))
# 8 final speaking
S.append(('8', '<div class="bsec">Speaking · The hiring meeting</div><p class="ins"><b class="x">8</b>Mini-meeting with Tom and Karen (your teacher). Present your decision in about one minute: <b>who</b>, <b>why</b>, <b>why not the others</b>. Then answer their questions. At the end, say what you think about AI tools in hiring.</p>'
 '<div class="card" style="max-width:780px"><b>Questions in the meeting</b><br>So who should we hire? · Why not Jake? His test task was the best. · Is Maya’s customer experience important for this job? · Do you think our AI tool is fair? · Would you like an AI tool to screen your CV? Why? / Why not?</div>'
 '<div class="ext"><i>I’d like to start with … · In my opinion, … is the best person for the job because … · On the other hand, … · To sum up, I think we should …</i></div>'
 '<textarea class="g" data-k="s8" placeholder="After the meeting: one thing I said well, one thing I want to say better" style="min-height:60px"></textarea>'
 '<div class="card" style="max-width:760px;background:#f3f8ff;border:1px solid #cfe0f7"><b>Why we do this</b><br><b>What we practise:</b> all the Unit 8 language in one real situation – reading CVs, asking interview questions (Have you ever …? When did you …?), answering as a candidate, and explaining a decision in Slack and in a meeting. <b>Why:</b> you are looking for a junior role in IT. When you know what the interviewer looks for and how they choose, your own answers become stronger. <b>What you take away:</b> the interviewer’s questions, your 5 support steps said aloud as a real answer, and phrases to give your opinion and reasons. <b>Next:</b> on Thursday we review the whole Unit 8 and you talk about your year.</div>'
 '<div style="margin-top:20px"><div class="selfa"><div class="l">Self-assessment</div><div class="r">I can ask and answer job interview questions and explain who is the best person for a job. How well can you do this now? 0 = I need more practice, 5 = I know this well.<div class="score" id="score"><button data-v="0">0</button><button data-v="1">1</button><button data-v="2">2</button><button data-v="3">3</button><button data-v="4">4</button><button data-v="5">5</button></div><textarea class="g" data-k="q" style="min-height:60px;margin-top:8px" placeholder="Questions for your teacher (optional)"></textarea></div></div></div>'))

nav = "<nav>" + "".join('<button data-s="s%d"%s>%s</button>' % (i + 1, ' class="on"' if i == 0 else "", lab) for i, (lab, _) in enumerate(S)) + "</nav><main>\n"
secs = "".join('<section id="s%d" class="sec%s">%s</section>\n' % (i + 1, " on" if i == 0 else "", body) for i, (_, body) in enumerate(S))

AJS = ('<script>window.WHY=%s;(function(){const src="../audio/8-5-2b.mp3";try{fetch(src,{method:"HEAD",cache:"no-store"}).then(r=>{if(r.ok){'
       'document.getElementById("aud2").innerHTML=\'<audio controls preload="metadata" style="width:100%%;max-width:560px" src="\'+src+\'"></audio><p class="hint">Listen once for 2B, then again for 2C (you can pause).</p>\'}}).catch(()=>{})}catch(e){}})();</script>') % json.dumps(WHY, ensure_ascii=False)

i = s.index("<nav>"); j = s.index('<div class="ctl" style="margin-top:26px">')
s = s[:i] + nav + secs + s[j:]
rep(r'<title>.*?</title>', '<title>8.5 Business workshop: The interviewer and the candidate — LESSON · WORKSHOP</title>')
rep(r'<header>.*?</header>', '<header><div class="n">8.5</div><h1>Business workshop: The interviewer and the candidate</h1><div class="tag">LESSON · WORKSHOP</div></header>')
rep(r'<div class="out1">.*?</div>', '<div class="out1"><b>Lesson outcome</b><span>Learners can ask and answer job interview questions, compare candidates and explain who is the best person for the job.</span></div>')
rep(r'<details class="voc" open>.*?</details>', VOC, re.S)
rep(r'<footer>.*?</footer>', '<footer>Adapted for IT. ShopFlow, Karen, Tom and the candidates are invented; the audio is an original scene recorded with AI voices. Valentyna Hordiienko · Middle Learning Architect</footer>')
rep(r'const SKILLS=\{.*?\},STAGE', 'const SKILLS={"v2a": "listening", "v2": "listening", "r3": "reading:candidate profiles", "q4": "grammar:interview questions"},STAGE')
rep(r'const LESSON="[^"]*"', 'const LESSON="BP A2 8.5 Business workshop: The interviewer and the candidate · Lesson"')
rep(r'const STUDENT_CODE="[^"]*"', 'const STUDENT_CODE="%s"' % code)
rep_json("KEY", KEY)
rep_json("VI", VI)
k = s.rfind("</body>"); s = s[:k] + AJS + s[k:]
open(out, "w", encoding="utf-8").write(s)
print("ok", len(S), "sections", len(KEY), "keys")
