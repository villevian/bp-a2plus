# -*- coding: utf-8 -*-
"""BP A2 8.3 Professional profiles (Pavlo, ShopFlow through-line). Built from the 8.2 lesson page shell.
Usage: python3 build_a2_8-3.py SRC_8-2_lesson.html OUT_lesson.html STUDENT_CODE"""
import sys, re, json
src, out, code = sys.argv[1:4]
s = open(src, encoding="utf-8").read()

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
 {"en": "a profile", "ip": "/ˈprəʊfaɪl/", "uk": "профіль", "df": "a short text about you and your work, e.g. on LinkedIn or the company website", "ex": "Karen asks every new employee to write a profile for the team page.", "co": ["write / update your profile", "a LinkedIn profile", "an employee profile"]},
 {"en": "a headline", "ip": "/ˈhedlaɪn/", "uk": "заголовок (під ім’ям у профілі)", "df": "one short line under your name: your job and what you do", "ex": "My headline is: Junior C# Developer at ShopFlow.", "co": ["write a headline", "a short headline"]},
 {"en": "a summary", "ip": "/ˈsʌməri/", "uk": "короткий опис, резюме", "df": "a few sentences about your experience and skills", "ex": "In the summary, tell people what you have done.", "co": ["a short summary", "write a summary"]},
 {"en": "experience", "ip": "/ɪkˈspɪəriəns/", "uk": "досвід", "df": "the work you have done and what you know from it", "ex": "I have two years of experience in tech support.", "co": ["experience in support", "two years of experience"]},
 {"en": "an achievement", "ip": "/əˈtʃiːvmənt/", "uk": "досягнення", "df": "something good that you did with a lot of work", "ex": "My first app was a big achievement for me.", "co": ["my biggest achievement", "a big achievement"]},
 {"en": "be responsible for", "ip": "/rɪˈspɒnsəbl fə/", "uk": "відповідати за", "df": "it is your job to do or look after something", "ex": "I was responsible for customer chats.", "co": ["be responsible for the database", "be responsible for a team"]},
 {"en": "join", "ip": "/dʒɔɪn/", "uk": "приєднатися (до компанії / команди)", "df": "start working in a company or a team", "ex": "Serhii joined ShopFlow last Monday.", "co": ["join a company", "join the team"]},
 {"en": "skills", "ip": "/skɪlz/", "uk": "навички", "df": "things you can do well", "ex": "My skills: C#, .NET, SQL and Git.", "co": ["technical skills", "soft skills", "language skills"]},
 {"en": "train (people)", "ip": "/treɪn/", "uk": "навчати (людей на роботі)", "df": "teach people how to do a job", "ex": "I trained three new colleagues last year.", "co": ["train new colleagues", "train a team"]},
 {"en": "build (an app)", "ip": "/bɪld/ – built – built", "uk": "створити, розробити", "df": "make an app, a website or a system", "ex": "I have built a small booking app.", "co": ["build an app", "build a website"]},
 {"en": "Have you ever …?", "ip": "/hæv ju ˈevə/", "uk": "Ти колись …?", "df": "a question about life or work experience, no time", "ex": "Have you ever worked with Azure? – No, I haven’t.", "co": ["Have you ever used …?", "I’ve never …"]},
 {"en": "since then", "ip": "/sɪns ðen/", "uk": "відтоді", "df": "from that time until now", "ex": "I left in 2025. Since then I have done a C# course.", "co": ["since then I have …"]},
]
def vw(i): return '<span><a class="vw" data-i="%d">%s</a></span>' % (i, VI[i]["en"])
VOC = ('<details class="voc" open><summary>📖 Vocabulary of this lesson — click to hide / show</summary><div class="vgs">'
       '<div class="vg"><h4>A professional profile</h4>' + "".join(vw(i) for i in (0, 1, 2, 7)) + '</div>'
       '<div class="vg"><h4>Your experience</h4>' + "".join(vw(i) for i in (3, 4, 5, 6)) + '</div>'
       '<div class="vg"><h4>What you have done</h4>' + "".join(vw(i) for i in (8, 9, 10, 11)) + '</div></div></details>')

KEY = {}
def gap(k, ans, w=140):
    KEY[k] = ans
    return '<input class="g" data-k="%s" style="width:%dpx" placeholder=""><div class="fb" id="fb_%s"><span class="h"></span></div>' % (k, w, k)
def sel(k, opts, ans, w=200):
    KEY[k] = [ans]
    o = "".join("<option>%s</option>" % x for x in opts)
    return '<select class="g" data-k="%s" style="width:%dpx"><option value="">—</option>%s</select><div class="fb" id="fb_%s"><span class="h"></span></div>' % (k, w, o, k)
def check(p): return '<div class="ctl"><button class="btn" onclick="chkSet(\'%s\')">Check</button><span class="res" id="r_%s"></span></div>' % (p, p)

S = []
# 1 Lead-in
S.append(('1', '<div class="bsec">Lead-in</div><p class="ins"><b class="x">1</b>Have you got a <b>profile</b> on LinkedIn, DOU or Djinni? What do people write in a professional profile? What do <b>you</b> read first in other people’s profiles?</p>'
 '<div class="gbox"><b>a photo · a headline · a summary · experience · skills · achievements · education</b></div>'
 '<textarea class="g" data-k="l1" placeholder="I’ve got a profile on … / I haven’t got a profile yet. People write … First I read …" style="min-height:60px"></textarea>'
 '<p class="hint">🇺🇦 У 8.2 ти обрав кандидатів для ShopFlow. Сьогодні Serhii Lysenko вже працює в ShopFlow і пише свій профіль для командної сторінки. А потім ти напишеш свій.</p>'))
# 2A guess from context
G = [("profile", "Karen asks every new employee to write a <b>profile</b> for the ShopFlow team page – a short text about you and your work.", "<b>profile</b> – профіль (короткий текст про тебе і твою роботу)"),
     ("headline", "Under his name and photo, Serhii writes one short line, his <b>headline</b>: “Junior C# Developer at ShopFlow”.", "<b>headline</b> – заголовок під ім’ям у профілі"),
     ("summary", "Then he writes a <b>summary</b> – four or five sentences about his experience and skills.", "<b>summary</b> – короткий опис досвіду й навичок"),
     ("joined", "Serhii <b>joined</b> ShopFlow last Monday. It was his first day in the team.", "<b>join</b> – приєднатися до компанії / команди, почати там працювати"),
     ("responsible for", "In tech support, he <b>was responsible for</b> customer chats – it was his job to answer them.", "<b>be responsible for</b> – відповідати за"),
     ("trained", "He also <b>trained</b> three new colleagues: he showed them how to do the job.", "<b>train</b> – навчати людей на роботі"),
     ("achievement", "His booking app was a big <b>achievement</b> – he built it alone in three months.", "<b>achievement</b> – досягнення"),
     ("skills", "His <b>skills</b>: C#, .NET, SQL and Git. He also speaks good English.", "<b>skills</b> – навички")]
rows = "".join('<div class="row">%d %s<br><input class="g" data-k="c2_%d" style="width:360px" placeholder="I think it means …"><details style="margin:2px 0 8px"><summary class="hint">Check</summary>%s</details></div>' % (i + 1, t, i, a) for i, (_, t, a) in enumerate(G))
S.append(('2A', '<div class="bsec">Vocabulary · Guess from context</div><p class="ins"><b class="x">2</b><b>A</b> Read about Serhii. What do the words in <b>bold</b> mean? Guess from the context – don’t translate yet. Then open the answer.</p>' + rows))
# 2B listening
L = [("Karen: Welcome to ShopFlow, Serhii! Can you write your ", gap("v2_1", ["profile"]), " for our team page today?"),
     ("Karen: Start with a short ", gap("v2_2", ["headline"]), " – your job and what you do."),
     ("Karen: Then write a ", gap("v2_3", ["summary"]), ". Tell people about your experience."),
     ("Serhii: Well, I ", gap("v2_4", ["worked"]), " in tech support at an online shop for two years."),
     ("Serhii: I ", gap("v2_5", ["left"]), " in 2025."),
     ("Serhii: Since then I’ve ", gap("v2_6", ["done"]), " a C# course"),
     ("Serhii: and I’ve ", gap("v2_7", ["built"]), " a small booking app."),
     ("Karen: Great – that’s an ", gap("v2_8", ["achievement"]), ". Put it in."),
     ("Serhii: In support I was ", gap("v2_9", ["responsible"]), " for customer chats."),
     ("Serhii: I ", gap("v2_10", ["trained"]), " three new colleagues last year."),
     ("Serhii: I’ve ", gap("v2_11", ["never"]), " used Azure, but I want to learn it.")]
rows = "".join('<div class="row">%d %s%s%s</div>' % (i + 1, a, b, c) for i, (a, b, c) in enumerate(L))
S.append(('2B', '<div class="bsec">Listening</div><p class="ins"><b class="x">2</b><b>B</b> 🎧 Karen (HR) helps Serhii with his profile. Listen <b>twice</b>. First just listen. Then complete the sentences from memory – <b>no word box</b>. One word in each gap.</p>'
 '<div style="margin:10px 0"><b>🎧 8.3 · Karen and Serhii: a profile for the team page</b><br>'
 '<button class="btn" onclick="playDlg()">▶ Play</button> <button class="btn l" onclick="stopDlg()">■ Stop</button> <span class="hint" id="dlgst"></span>'
 '<p class="hint">Listen twice. No script this time.</p></div>' + rows + check("v2") +
 '<p class="ins"><b class="x">2</b><b>C</b> Which sentences say <b>when</b> (a finished time)? Which sentences don’t say when?</p>'
 '<textarea class="g" data-k="v2c" placeholder="Sentences with a time: … · Sentences with no time: …" style="min-height:50px"></textarea>'))
# 3 grammar box + choose
GR = [("1 I ", ["worked", "have worked"], "worked", " in tech support from 2023 to 2025."),
      ("2 Serhii ", ["joined", "has joined"], "joined", " ShopFlow last Monday."),
      ("3 ", ["Did you ever work", "Have you ever worked"], "Have you ever worked", " with Azure?"),
      ("4 No, I ", ["never used", "have never used"], "have never used", " it."),
      ("5 We ", ["launched", "have launched"], "launched", " the new ShopFlow app in May."),
      ("6 She ", ["trained", "has trained"], "trained", " three new colleagues last year."),
      ("7 I ", ["did", "have done"], "have done", " two online C# courses so far."),
      ("8 I ", ["worked", "have worked"], "have worked", " in this team for two months, and I like it."),
      ("9 When ", ["did you join", "have you joined"], "did you join", " ShopFlow?"),
      ("10 He ", ["built", "has built"], "has built", " three apps – and he wants to build more.")]
rows = "".join('<div class="row">%s%s%s</div>' % (a, sel("g3_%d" % (i + 1), o, k, 230), b) for i, (a, o, k, b) in enumerate(GR))
S.append(('3', '<div class="bsec">Grammar · Present Perfect or Past Simple?</div>'
 '<div class="gbox"><div class="gh">Present Perfect or Past Simple</div>'
 '<p><b>Past Simple</b> – we say <b>when</b> (a finished time): <i>in 2023 · last year · two years ago · from 2023 to 2025 · when I was at university</i><br>I <b>worked</b> in tech support from 2023 to 2025. · I <b>left</b> in 2025. · When <b>did</b> you <b>join</b> ShopFlow?</p>'
 '<p><b>Present Perfect</b> – we <b>don’t</b> say when; experience up to now: <i>ever · never · so far · since then · for two months (and still)</i><br>I’<b>ve done</b> a C# course. · I’<b>ve never used</b> Azure. · <b>Have</b> you ever <b>worked</b> in a team?</p>'
 '<p>💬 A typical chat: <b>Have you ever</b> trained people? – Yes, I have. – <b>When did</b> you do that? – I <b>trained</b> three colleagues last year.</p></div>'
 '<p class="hint">🇺🇦 Є конкретний час у минулому — Past Simple. Часу немає або «досі / за весь час» — Present Perfect. У профілі потрібні обидва.</p>'
 '<p class="ins"><b class="x">▶</b><b>Video</b> Watch the beginning of the video (about 5 minutes). Teacher Rebecca explains the same rule. Then answer the questions.</p>'
 '<div style="max-width:720px;margin:8px 0"><iframe src="https://www.youtube-nocookie.com/embed/UmdGwttUfKU?rel=0" title="Learn English Tenses: PRESENT PERFECT or PAST SIMPLE? (engVid)" style="width:100%;aspect-ratio:16/9;border:0;border-radius:10px" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen></iframe>'
 '<p class="hint">Video doesn’t play? <a href="https://www.youtube.com/watch?v=UmdGwttUfKU" target="_blank" rel="noopener">Open it on YouTube</a> · engVid, Rebecca</p></div>'
 '<p>1 Which word tells us to use the Past Simple? 2 Which words go with the Present Perfect? 3 Write one sentence about your work with each tense.</p>'
 '<textarea class="g" data-k="vid" placeholder="1 … 2 … 3 Past Simple: I … in … · Present Perfect: I’ve …" style="min-height:60px"></textarea>'
 '<p class="ins"><b class="x">3</b>Choose the correct form.</p>' + rows + check("g3")))
# 4 profile gap-fill (reading + grammar)
P = [("Hi! I’m Serhii. I ", "g4_1", ["joined"], " (join) ShopFlow in December 2026. Before that, I "),
     ("", "g4_2", ["worked"], " (work) in tech support at an online shop for two years. I "),
     ("", "g4_3", ["was"], " (be) responsible for customer chats, and in 2025 I "),
     ("", "g4_4", ["trained"], " (train) three new colleagues. Since then I "),
     ("", "g4_5", ["have done", "’ve done", "'ve done"], " (do) a C# course, and I "),
     ("", "g4_6", ["have built", "’ve built", "'ve built"], " (build) a small booking app – my first big achievement. I "),
     ("", "g4_7", ["have used", "’ve used", "'ve used", "use"], " (use) C#, .NET, SQL and Git, but I "),
     ("", "g4_8", ["have never worked", "’ve never worked", "'ve never worked"], " (never / work) with Azure. I’d like to learn it here!")]
txt = "".join('%s<b>%d</b> %s%s' % (a, i + 1, gap(k, ans, 150), b) for i, (a, k, ans, b) in enumerate(P))
S.append(('4', '<div class="bsec">Reading · Serhii’s profile</div><p class="ins"><b class="x">4</b><b>A</b> Read Serhii’s profile on the ShopFlow team page. Put the verbs in brackets in the <b>Past Simple</b> or the <b>Present Perfect</b>.</p>'
 '<div class="card" style="font-size:17px;line-height:2.2"><b style="font-size:20px">Serhii Lysenko</b><br><i>Junior C# Developer at ShopFlow · Kyiv</i><br>' + txt + '</div>' + check("g4") +
 '<p class="ins"><b class="x">4</b><b>B</b> Find in the profile: the <b>headline</b>, one <b>achievement</b>, two <b>skills</b>, one thing he was <b>responsible for</b>.</p>'
 '<textarea class="g" data-k="r4b" placeholder="Headline: … · Achievement: … · Skills: … · Responsible for: …" style="min-height:50px"></textarea>'))
# 5 speaking: Have you ever ...? -> When did you ...?
QS = ["worked in a team of more than ten people", "trained a new colleague", "fixed a really bad bug on a Friday", "worked with customers", "built an app or a website alone", "used Azure, AWS or Docker", "worked in another country", "done an online course"]
rows = "".join('<div class="row">%d Have you ever %s? → <i>When / where / how did you …?</i></div>' % (i + 1, q) for i, q in enumerate(QS))
S.append(('5', '<div class="bsec">Speaking · Have you ever …?</div><p class="ins"><b class="x">5</b>Ask and answer with your teacher. Start with <b>Have you ever …?</b> If the answer is <b>yes</b>, ask one more question in the <b>Past Simple</b>.</p>'
 '<div class="ext"><i>Have you ever trained a new colleague? – Yes, I have. – When did you do that? – Last year. I showed a junior developer our code.</i></div>' + rows +
 '<p class="ins">Write two of your answers here – one in the Present Perfect, one in the Past Simple.</p>'
 '<textarea class="g" data-k="s5" placeholder="I’ve … · I … last year / in 2024 / two years ago." style="min-height:60px"></textarea>'))
# 6 write your profile
S.append(('6', '<div class="bsec">Writing · Your ShopFlow profile</div><p class="ins"><b class="x">6</b>You have joined ShopFlow too. Write your profile for the team page: a <b>headline</b> and a <b>summary</b> (5–6 sentences). Use the Past Simple (with a time) and the Present Perfect (no time).</p>'
 '<div class="two"><div class="gbox" style="margin:0"><div class="gh">Your plan</div><p>· headline: your job at ShopFlow</p><p>· when you joined / what you did before</p><p>· what you were responsible for</p><p>· what you have done since then</p><p>· an achievement · your skills</p><p>· something you have never done but want to learn</p></div>'
 '<div class="gbox" style="margin:0"><div class="gh">Useful phrases</div><p>I joined ShopFlow in …</p><p>Before that, I worked as … for … years.</p><p>I was responsible for …</p><p>Since then I’ve …</p><p>My biggest achievement is …</p><p>I’ve never …, but I’d like to learn it.</p></div></div>'
 '<input class="g" data-k="w6h" style="width:100%;margin-top:12px" placeholder="Headline: … at ShopFlow">'
 '<textarea class="g" data-k="w6" placeholder="Hi! I’m … I joined ShopFlow in … Before that, I …" style="min-height:120px;margin-top:8px"></textarea>'
 '<p class="hint">🇺🇦 Це не лист і не email — це профіль на сторінці команди. Пізніше його можна перенести в LinkedIn.</p>'))
# 7 final speaking
S.append(('7', '<div class="bsec">Speaking · Meet the team</div><p class="ins"><b class="x">7</b>It’s the Monday stand-up at ShopFlow. Your teacher is Tom, your team lead. Introduce yourself to the team in 1 minute – use your profile, but <b>don’t read it</b>. Then answer Tom’s questions.</p>'
 '<div class="ext"><i>Hi everyone, I’m … I joined ShopFlow on Monday as … Before that, I worked … I was responsible for … Since then I’ve … I’ve never …, so I’d like to learn it here.</i></div>'
 '<div class="card" style="max-width:760px"><b>Tom’s questions</b><br>When did you start working in IT? · Have you ever worked in e-commerce? · What was your biggest achievement in your last job? · What have you learned this year? · What do you want to learn at ShopFlow?</div>'
 '<textarea class="g" data-k="s7" placeholder="Notes for your 1-minute intro (key words only)" style="min-height:70px"></textarea>'
 '<div class="card" style="max-width:760px;background:#f3f8ff;border:1px solid #cfe0f7"><b>Why we do this</b><br>What we practise: talking about your experience – the Past Simple when you say <b>when</b>, the Present Perfect when you don’t. Why: in a profile, a stand-up or a job interview people ask exactly these questions. What you take away: your own ShopFlow profile and a 1-minute introduction you can use in real life. Next: 8.4–8.5 — your job interview at ShopFlow.<p class="hint" style="margin:6px 0 0">🇺🇦 Твій профіль із сьогоднішнього уроку — це основа відповіді на перше питання співбесіди «Tell me about yourself».</p></div>'
 '<div style="margin-top:20px"><div class="selfa"><div class="l">Self-assessment</div><div class="r">I can talk about my work experience with the Past Simple and the Present Perfect and write a short professional profile. How well can you do this now? 0 = I need more practice, 5 = I know this well.<div class="score" id="score"><button data-v="0">0</button><button data-v="1">1</button><button data-v="2">2</button><button data-v="3">3</button><button data-v="4">4</button><button data-v="5">5</button></div><textarea class="g" data-k="q" style="min-height:60px;margin-top:8px" placeholder="Questions for your teacher (optional)"></textarea></div></div></div>'))

nav = "<nav>" + "".join('<button data-s="s%d"%s>%s</button>' % (i + 1, ' class="on"' if i == 0 else "", lab) for i, (lab, _) in enumerate(S)) + "</nav><main>\n"
secs = "".join('<section id="s%d" class="sec%s">%s</section>\n' % (i + 1, " on" if i == 0 else "", body) for i, (_, body) in enumerate(S))

DLG = [("K", "Welcome to ShopFlow, Serhii! Can you write your profile for our team page today?"),
       ("S", "Sure. What do I put in it?"),
       ("K", "Start with a short headline – your job and what you do."),
       ("S", "OK. Junior C# Developer at ShopFlow."),
       ("K", "Good. Then write a summary. Tell people about your experience."),
       ("S", "Well, I worked in tech support at an online shop for two years. I left in 2025."),
       ("K", "And what have you done since then?"),
       ("S", "Since then I've done a C# course, and I've built a small booking app."),
       ("K", "Great – that's an achievement. Put it in. Were you responsible for anything in support?"),
       ("S", "Yes. In support I was responsible for customer chats. And I trained three new colleagues last year."),
       ("K", "Perfect. And your skills?"),
       ("S", "C#, .NET, SQL and Git. I've never used Azure, but I want to learn it."),
       ("K", "Fine. Keep it short and friendly. People read it before they meet you.")]
DJS = ('<script>const DLG=%s;let _dlg=0,_dstop=false;'
       'function _sayLine(){if(_dstop||_dlg>=DLG.length){document.getElementById("dlgst").textContent=_dstop?"":"✓ Finished. Press Play to listen again.";return}'
       'const [w,t]=DLG[_dlg++];const u=new SpeechSynthesisUtterance(t.replace(/C#/g,"C sharp").replace(/\\.NET/g,"dot net"));u.lang="en-GB";u.rate=.85;u.pitch=w==="K"?1.25:.8;u.onend=()=>setTimeout(_sayLine,350);'
       'document.getElementById("dlgst").textContent=(w==="K"?"Karen":"Serhii")+" is speaking…";speechSynthesis.speak(u)}'
       'function playDlg(){if(!window.speechSynthesis){alert("Your browser cannot play this audio");return}speechSynthesis.cancel();_dstop=false;_dlg=0;setTimeout(_sayLine,200)}'
       'function stopDlg(){_dstop=true;try{speechSynthesis.cancel()}catch(e){}document.getElementById("dlgst").textContent=""}</script>') % json.dumps(DLG, ensure_ascii=False)

i = s.index("<nav>"); j = s.index('<div class="ctl" style="margin-top:26px">')
s = s[:i] + nav + secs + s[j:]
rep(r'<title>.*?</title>', '<title>8.3 Professional profiles — LESSON · SPEAKING</title>')
rep(r'<header>.*?</header>', '<header><div class="n">8.3</div><h1>Professional profiles</h1><div class="tag">LESSON · SPEAKING</div></header>')
rep(r'<div class="out1">.*?</div>', '<div class="out1"><b>Lesson outcome</b><span>Learners can talk about their work experience and write a short professional profile.</span></div>')
rep(r'<details class="voc" open>.*?</details>', VOC, re.S)
rep(r'<footer>.*?</footer>', '<footer>Adapted for IT. The ShopFlow dialogue is an original scene read by your browser’s voice. Valentyna Hordiienko · Middle Learning Architect</footer>')
rep(r'const SKILLS=\{.*?\},STAGE', 'const SKILLS={"v2": "listening", "g3": "grammar:Present Perfect vs Past Simple", "g4": "grammar:Present Perfect vs Past Simple"},STAGE')
rep(r'const LESSON="[^"]*"', 'const LESSON="BP A2 8.3 Professional profiles · Lesson"')
rep(r'const STUDENT_CODE="[^"]*"', 'const STUDENT_CODE="%s"' % code)
rep_json("KEY", KEY)
rep_json("VI", VI)
k = s.rfind("</body>"); s = s[:k] + DJS + s[k:]
open(out, "w", encoding="utf-8").write(s)
print("ok", len(S), "sections", len(KEY), "keys")
