# -*- coding: utf-8 -*-
"""BP A2 Unit 8 review · My year in review (Pavlo, ShopFlow through-line, Thu 31 Dec). Built from the 8.4 lesson page shell. No audio.
Usage: python3 build_a2_8-urev.py SRC_8-4_lesson.html OUT_urev.html STUDENT_CODE"""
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
 {"en": "apply for (a job)", "ip": "/əˈplaɪ fə/", "uk": "подаватися на (вакансію)", "df": "send your CV because you want a job", "ex": "I’m applying for a junior developer role.", "co": ["apply for a job", "apply for a role"]},
 {"en": "have experience in", "ip": "/ɪkˈspɪəriəns/", "uk": "мати досвід у", "df": "you have done this kind of work before", "ex": "I have experience in technical support.", "co": ["commercial experience", "experience in programming"]},
 {"en": "be responsible for", "ip": "/rɪˈspɒnsəbl/", "uk": "відповідати за", "df": "it is your job to do something", "ex": "I was responsible for technical support for our users.", "co": ["be responsible for testing", "be responsible for a team"]},
 {"en": "deal with", "ip": "/ˈdiːl wɪð/", "uk": "справлятися з", "df": "do something to solve a problem", "ex": "How did you deal with the problem?", "co": ["deal with a problem", "deal with customers"]},
 {"en": "meet a deadline", "ip": "/ˈdedlaɪn/", "uk": "вкластися в дедлайн", "df": "finish the work on time", "ex": "We met the deadline and released on time.", "co": ["meet a deadline", "a tight deadline"]},
 {"en": "reproduce an issue", "ip": "/ˌriːprəˈdjuːs/", "uk": "відтворити проблему", "df": "make the same problem happen again to find the cause", "ex": "I wrote code to reproduce the issue.", "co": ["reproduce a bug", "reproduce an issue"]},
 {"en": "a strength / a weakness", "ip": "/streŋθ/ /ˈwiːknəs/", "uk": "сильна / слабка сторона", "df": "something you do very well / not very well", "ex": "My biggest strength is problem solving.", "co": ["my biggest strength", "work on a weakness"]},
 {"en": "a shortlist", "ip": "/ˈʃɔːtlɪst/", "uk": "короткий список кандидатів", "df": "the few best candidates", "ex": "Olivia was on the shortlist.", "co": ["be on the shortlist", "a shortlist of three"]},
 {"en": "make a job offer", "ip": "/ˈdʒɒb ˌɒfə/", "uk": "запропонувати роботу", "df": "a company says “We want you”", "ex": "ShopFlow made Olivia a job offer.", "co": ["make a job offer", "accept a job offer"]},
 {"en": "transferable skills", "ip": "/trænsˈfɜːrəbl/", "uk": "навички, які можна перенести в нову роботу", "df": "skills you can use in many different jobs", "ex": "Communication is a transferable skill.", "co": ["transferable skills", "soft skills"]},
]
def vw(i): return '<span><a class="vw" data-i="%d">%s</a></span>' % (i, VI[i]["en"])
VOC = ('<details class="voc" open><summary>📖 Key language of Unit 8 — click to hide / show</summary><div class="vgs">'
       '<div class="vg"><h4>Your experience</h4>' + "".join(vw(i) for i in (1, 2, 9, 6)) + '</div>'
       '<div class="vg"><h4>At work</h4>' + "".join(vw(i) for i in (3, 4, 5)) + '</div>'
       '<div class="vg"><h4>Hiring</h4>' + "".join(vw(i) for i in (0, 7, 8)) + '</div></div></details>')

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
S.append(('1', '<div class="bsec">Lead-in · The end of the year</div><p class="ins"><b class="x">1</b>It’s the last day of the year! Think and answer:</p>'
 '<div class="gbox"><b>1</b> What have you done this year that you are proud of? <br><b>2</b> What was the most difficult thing this year? <br><b>3</b> What do you want to do in 2027?</div>'
 '<textarea class="g" data-k="l1" placeholder="This year I’ve … · The most difficult thing was … · In 2027 I want to …" style="min-height:60px"></textarea>'
 '<p class="hint">🇺🇦 Сьогодні повторюємо весь Unit 8 – останній юніт книжки A2. Наскрізний кейс ShopFlow закриваємо: Сергій, який прийшов у компанію в 8.3, підбиває підсумки свого року. А в кінці про свій рік і свій пошук роботи розповідаєте ви.</p>'))
# 2A collocations
C2 = [("apply ", "k2_1", ["for"], " a junior developer job"), ("meet a ", "k2_2", ["deadline"], " – finish on time"),
      ("deal ", "k2_3", ["with"], " an angry customer"), ("", "k2_4", ["reproduce"], " an issue (r……… – make the problem happen again)"),
      ("be responsible ", "k2_5", ["for"], " technical support"), ("Karen will get ", "k2_6", ["back"], " to you on Friday."),
      ("Sorry, you’re ", "k2_7", ["breaking"], " up. Can you say that again?"), ("make a job ", "k2_8", ["offer"], ""),
      ("screen ", "k2_9", ["CVs", "cvs", "the CVs"], " with an AI tool"), ("a team ", "k2_10", ["worker", "player"], " – you work well with other people"),
      ("transferable ", "k2_11", ["skills"], " – you can use them in many jobs"), ("commercial ", "k2_12", ["experience"], " – real paid work for a company")]
rows = "".join('<div class="row">%d %s%s%s</div>' % (i + 1, a, gap(k, ans, 110), b) for i, (a, k, ans, b) in enumerate(C2))
S.append(('2A', '<div class="bsec">Vocabulary · Collocations from Unit 8</div><p class="ins"><b class="x">2</b><b>A</b> Complete the collocations from memory – <b>no word box</b>. One word in each gap.</p>'
 '<p class="hint">🇺🇦 Усе це було в 8.1–8.5. Не пам’ятаєте – подивіться у My vocabulary вже після спроби.</p>' + rows + check("k2")))
# 2B definitions
W = ["a vacancy", "a shortlist", "a strength", "a weakness", "a red flag", "a cover letter", "a reference", "upskill"]
D2 = [("a job that is free and the company is looking for a person", "a vacancy"), ("the few best candidates for an interview", "a shortlist"),
      ("something you do very well", "a strength"), ("something you want to do better", "a weakness"),
      ("a sign that something may be a problem", "a red flag"), ("a short letter with your CV: why you want the job", "a cover letter"),
      ("a person from your old job who says what kind of worker you are", "a reference"), ("learn new skills for your job", "upskill")]
rows = "".join('<div class="row">%d %s %s</div>' % (i + 1, d, sel("d2_%d" % (i + 1), W, a, 170)) for i, (d, a) in enumerate(D2))
S.append(('2B', '<div class="bsec">Vocabulary · What’s the word?</div><p class="ins"><b class="x">2</b><b>B</b> Choose the word for each definition.</p>' + rows + check("d2")))
# 3 reading: Serhii's Slack post
def o(k, a, b, ans, w=150): return sel(k, [a, b], ans, w)
POST = ('<div class="card" style="max-width:800px;background:#fbfaff;border:1px solid #e1dcf3;line-height:2.1"><b>#shopflow-team</b> · <b>Serhii</b> · 31 Dec, 10:14<br>'
 'Hi team! 🎄 What a year! I ' + o("p3_1", "joined", "have joined", "joined") + ' ShopFlow in October, so I ' + o("p3_2", "worked", "’ve worked", "’ve worked") + ' here for almost three months now. '
 'In my first week I ' + o("p3_3", "fixed", "’ve fixed", "fixed") + ' my first bug on the payment page – I was so nervous! '
 'Since then I ' + o("p3_4", "closed", "’ve closed", "’ve closed") + ' 46 tickets, and I ' + o("p3_5", "learned", "’ve learned", "’ve learned") + ' a lot about our stock system. '
 'Last month Tom ' + o("p3_6", "asked", "has asked", "asked") + ' me to help with the new support process, and we ' + o("p3_7", "launched", "’ve launched", "launched") + ' it on 15 December. '
 'I ' + o("p3_8", "never worked", "’ve never worked", "’ve never worked", 170) + ' with such a friendly team. Thank you all, and happy New Year! 🎉</div>')
S.append(('3', '<div class="bsec">Reading · Serhii’s year at ShopFlow</div><p class="ins"><b class="x">3</b><b>A</b> Serhii joined ShopFlow in 8.3. Read his Slack post on the last day of the year. Choose the right form: <b>Past Simple</b> or <b>Present Perfect</b>.</p>' + POST + check("p3") +
 '<p class="ins"><b class="x">3</b><b>B</b> Answer: How long has Serhii worked at ShopFlow? What did he do in his first week? What has he done since then?</p>'
 '<textarea class="g" data-k="r3" placeholder="He has worked … · In his first week he … · Since then he has …" style="min-height:50px"></textarea>'))
# 4 grammar PP vs PS
G4 = [("Olivia ", "g4_1", ["worked"], " (work) in support for two years, from 2023 to 2025."),
      ("Jake ", "g4_2", ["has built", "’s built", "'s built"], " (build) two apps since the bootcamp."),
      ("When ", "g4_3", ["did"], " you start your C# course?"),
      ("I ", "g4_4", ["have never been", "’ve never been", "'ve never been"], " (never / be) to a job interview in English."),
      ("Karen ", "g4_5", ["called"], " (call) the references yesterday."),
      ("", "g4_6", ["Have"], " you ever written a cover letter?"),
      ("We ", "g4_7", ["have just made", "’ve just made", "'ve just made"], " (just / make) a job offer to Olivia."),
      ("How long ", "g4_8", ["did"], " you work at Devart? (it’s your old job)")]
rows = "".join('<div class="row">%d %s%s%s</div>' % (i + 1, a, gap(k, ans, 150), b) for i, (a, k, ans, b) in enumerate(G4))
S.append(('4', '<div class="bsec">Grammar · Present Perfect or Past Simple?</div><p class="ins"><b class="x">4</b>Complete the sentences. Use the verb in brackets or one word (<b>have</b> / <b>did</b>).</p>' + rows + check("g4") +
 '<details style="margin:10px 0"><summary><b>📌 Відкрий, подивись правило: Present Perfect чи Past Simple</b></summary><div class="gbox">'
 '<p><b>Present Perfect</b> (have / has + V3) – досвід до сьогодні, без конкретного часу; <i>ever, never, just, since, for</i> (і досі триває): <i>I’ve built two apps. I’ve worked here for three months. Have you ever …?</i></p>'
 '<p><b>Past Simple</b> (V2 / did) – конкретний час у минулому або закінчена історія; <i>yesterday, last year, in October, when …?</i> Стара робота – теж Past Simple: <i>I worked at Devart. How long did you work there?</i></p>'
 '<p><b>EN:</b> experience up to now, no time → Present Perfect. A finished time or a finished job → Past Simple. Never use Present Perfect with <i>when</i> or <i>yesterday</i>.</p></div></details>'))
# 5 -ing / to / used to
F5 = [("I enjoy", ["solve", "solving"], "solving", "problems."), ("I’d like", ["to work", "working"], "to work", "as a junior developer."),
      ("I stopped", ["to work", "working"], "working", "at Devart last year."), ("I want", ["to learn", "learning"], "to learn", "Azure next year."),
      ("I used to", ["work", "working"], "work", "in technical support."), ("Did you use to", ["live", "living"], "live", "in another city?"),
      ("The app allows users", ["manage", "to manage"], "to manage", "their finances."), ("I’m interested in", ["to build", "building"], "building", "web apps.")]
WHY5 = ["enjoy + -ing (почуття) / feelings + -ing", "would like + to do", "stop + -ing = перестати робити / stop doing", "want + to do",
        "used to + інфінітив без to (минула звичка) / used to + base verb", "did you use to + base verb", "allow somebody to do", "після прийменника (in) → -ing / after a preposition → -ing"]
rows = "".join('<div class="row">%d %s %s %s</div>' % (i + 1, a, sel("f5_%d" % (i + 1), op, ans, 130, WHY5[i]), b) for i, (a, op, ans, b) in enumerate(F5))
S.append(('5', '<div class="bsec">Grammar · -ing or to? · used to</div><p class="ins"><b class="x">5</b>Choose the right form. These are the patterns from your 8.4 homework.</p>' + rows + check("f5") +
 '<details style="margin:10px 0"><summary><b>📌 Відкрий, подивись правило: -ing чи to · used to</b></summary><div class="gbox">'
 '<p><b>-ing:</b> після start / stop / finish, після почуттів (like, love, enjoy, hate) і після прийменників (interested in, good at): <i>I enjoy solving problems.</i></p>'
 '<p><b>to do:</b> після want, would like, decide, plan, allow somebody: <i>I’d like to work … It allows users to manage …</i></p>'
 '<p><b>used to + дієслово:</b> минула звичка або ситуація, якої вже немає: <i>I used to work in support. Now I’m a developer.</i></p></div></details>'))
# 6 work with mistakes
M6 = [("My last job is technical support engineer.", "My last job <b>was</b> technical support engineer.", "Стара робота – це минуле: <b>was</b>, не is.", "Your old job is in the past: was."),
      ("I am working for a software development role.", "I’m <b>applying for</b> a software development role.", "Подаватися на вакансію = <b>apply for</b>. Work for = працювати в компанії.", "Apply for a role; work for a company."),
      ("I feel experience in programming.", "I <b>have experience</b> in programming.", "Досвід ми <b>маємо</b>: have experience.", "In English you have experience."),
      ("It’s DVART company.", "I worked <b>at</b> Devart.", "Про місце роботи: <b>work at</b> + назва компанії, слово company не потрібне.", "Work at + company name."),
      ("My commercial experience not enough.", "My commercial experience <b>is</b> not enough for a middle role.", "В англійському реченні потрібне дієслово: <b>is</b>.", "An English sentence needs a verb: is."),
      ("It records my incomes and expenses.", "It records my <b>income</b> and expenses.", "<b>income</b> – незлічуване, без -s (як money).", "Income is uncountable: no -s."),
      ("Difficult for me was started working with people.", "<b>The most difficult thing was to start</b> working with people.", "Починаємо з підмета: The most difficult thing was + to do.", "Start with a subject: The most difficult thing was to …"),
      ("I asked users additional information.", "I asked users <b>for</b> more information.", "ask + кого + <b>for</b> + що.", "Ask somebody for something.")]
mist = "".join('<div class="mist"><div><b>%d.</b> <span class="bad">%s</span><input class="g" data-k="m6_%d" style="width:100%%;margin-top:6px" placeholder="Write the correct sentence"><details style="margin:4px 0"><summary class="hint">Check</summary>✓ %s</details></div><div class="why"><b>Чому помилка:</b> %s<br><b>Why:</b> %s</div></div>' % (i + 1, b, i, g, ua, en) for i, (b, g, ua, en) in enumerate(M6))
MCSS = ('<style>.mist{display:grid;grid-template-columns:1fr 1fr;gap:14px;padding:12px 0;border-bottom:1px solid #f0f0f2}@media(max-width:760px){.mist{grid-template-columns:1fr}}'
        '.mist .bad{color:#b3261e;background:#fff5f4;border-radius:6px;padding:4px 8px;display:inline-block}.mist .why{background:#f4f0ff;border-radius:10px;padding:8px 12px;font-size:15px}.mist .why b{color:#5b3fb0}</style>')
S.append(('6', MCSS + '<div class="bsec">Work with mistakes · Your sentences</div><p class="ins"><b class="x">6</b>You said these sentences in our lessons on 21 and 23 December. Read why each one is a mistake, write the correct sentence, then open <b>Check</b>.</p>' + mist))
# 7 slack
S.append(('7', '<div class="bsec">Writing · Your year in Slack</div><p class="ins"><b class="x">7</b>Write a short end-of-year Slack post for your team or your study group, like Serhii. 5–6 sentences:</p>'
 '<div class="gbox"><p><b>1</b> What you’ve done this year (Present Perfect): <i>This year I’ve …</i></p><p><b>2</b> One moment with a time (Past Simple): <i>In May I … / Last month I …</i></p><p><b>3</b> What you’re working on now: <i>Now I’m working on …</i></p><p><b>4</b> One plan for 2027: <i>Next year I want to …</i></p><p><b>5</b> Thank people and wish them a happy New Year.</p></div>'
 '<textarea class="g" data-k="w7" placeholder="Hi everyone! What a year! This year I’ve …" style="min-height:120px"></textarea>'
 '<p class="hint">🇺🇦 Пишемо як у Slack: коротко, по-дружньому, можна емодзі, без «Dear» і підписів.</p>'))
# 8 final speaking
S.append(('8', '<div class="bsec">Speaking · My year in review + quick interview</div><p class="ins"><b class="x">8</b><b>A</b> Talk for 1–2 minutes about your year. Use your Slack post, but <b>don’t read</b> – look at the key words.</p>'
 '<div class="ext"><i>This year has been … for me. · I’ve … · In … I … · The most difficult thing was … · Now I’m working on … · In 2027 I want to …</i></div>'
 '<p class="ins"><b class="x">8</b><b>B</b> Quick interview. Your teacher asks Unit 8 questions. Answer each one in 2–3 sentences with an example.</p>'
 '<div class="card" style="max-width:780px"><b>Questions</b><br>Tell me about yourself. · What were your main responsibilities in your last job? · What did you do when a customer reported an issue? · Have you ever worked in a team? · What are your strengths? · What is your weakness? · What are you working on now? · Why are you applying for a junior role?</div>'
 '<textarea class="g" data-k="s8" placeholder="After the talk: my best answer was … / next year I want to practise …" style="min-height:60px"></textarea>'
 '<div class="card" style="max-width:760px;background:#f3f8ff;border:1px solid #cfe0f7"><b>Why we do this</b><br><b>What we practise:</b> all the key language of Unit 8 – job and interview vocabulary, Present Perfect vs Past Simple, -ing / to and used to, and your own typical mistakes. <b>Why:</b> this is the last unit of Business Partner A2. Before the final A2 test and your real interviews, you need these words and tenses to come quickly and without mistakes. <b>What you take away:</b> a clear story about your year and your experience, and fast answers to the eight typical interview questions. <b>Next:</b> the final A2 test – your teacher will tell you the day.</div>'
 '<div style="margin-top:20px"><div class="selfa"><div class="l">Self-assessment</div><div class="r">I can talk about my experience and my year using Present Perfect and Past Simple, and answer typical interview questions. How well can you do this now? 0 = I need more practice, 5 = I know this well.<div class="score" id="score"><button data-v="0">0</button><button data-v="1">1</button><button data-v="2">2</button><button data-v="3">3</button><button data-v="4">4</button><button data-v="5">5</button></div><textarea class="g" data-k="q" style="min-height:60px;margin-top:8px" placeholder="Questions for your teacher (optional)"></textarea></div></div></div>'))

nav = "<nav>" + "".join('<button data-s="s%d"%s>%s</button>' % (i + 1, ' class="on"' if i == 0 else "", lab) for i, (lab, _) in enumerate(S)) + "</nav><main>\n"
secs = "".join('<section id="s%d" class="sec%s">%s</section>\n' % (i + 1, " on" if i == 0 else "", body) for i, (_, body) in enumerate(S))
AJS = '<script>window.WHY=%s;</script>' % json.dumps(WHY, ensure_ascii=False)

i = s.index("<nav>"); j = s.index('<div class="ctl" style="margin-top:26px">')
s = s[:i] + nav + secs + s[j:]
rep(r'<title>.*?</title>', '<title>Unit 8 review: My year in review — UNIT REVIEW</title>')
rep(r'<header>.*?</header>', '<header><div class="n">8 R</div><h1>Unit 8 review: My year in review</h1><div class="tag">UNIT REVIEW · SPEAKING</div></header>')
rep(r'<div class="out1">.*?</div>', '<div class="out1"><b>Lesson outcome</b><span>Learners can use the key language of Unit 8 to talk about their experience, their year and their plans, and answer typical job interview questions.</span></div>')
rep(r'<details class="voc" open>.*?</details>', VOC, re.S)
rep(r'<footer>.*?</footer>', '<footer>Adapted for IT. ShopFlow and its people are invented. Valentyna Hordiienko · Middle Learning Architect</footer>')
rep(r'const SKILLS=\{.*?\},STAGE', 'const SKILLS={"k2": "vocabulary:collocations", "d2": "vocabulary:definitions", "p3": "grammar:present perfect vs past simple", "g4": "grammar:present perfect vs past simple", "f5": "grammar:-ing / to, used to"},STAGE')
rep(r'const LESSON="[^"]*"', 'const LESSON="BP A2 Unit 8 review · My year in review"')
rep(r'const STUDENT_CODE="[^"]*"', 'const STUDENT_CODE="%s"' % code)
rep_json("KEY", KEY)
rep_json("VI", VI)
k = s.rfind("</body>"); s = s[:k] + AJS + s[k:]
open(out, "w", encoding="utf-8").write(s)
print("ok", len(S), "sections", len(KEY), "keys")
