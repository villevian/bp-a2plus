# -*- coding: utf-8 -*-
"""Pavlo · Homework after 28 Dec: job interview phrases, clarifying phrases, tricky questions (written out as promised in the lesson).
Built from the 8.4 lesson page shell. No audio.
Usage: python3 build_pavlo_interview_hw.py SRC_8-4_lesson.html OUT_hw.html STUDENT_CODE"""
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
 {"en": "thrive in", "ip": "/θraɪv/", "uk": "процвітати, найкраще працювати в", "df": "do very well; the opposite of just surviving", "ex": "I don’t want to survive, I want to thrive.", "co": ["thrive in a team", "thrive under pressure"]},
 {"en": "pick up (a skill)", "ip": "/ˌpɪk ˈʌp/", "uk": "освоїти, підхопити (навичку, мову)", "df": "learn something without a long course", "ex": "I picked up React in about two months.", "co": ["pick up a language", "pick up a new skill"]},
 {"en": "take ownership of", "ip": "/ˈəʊnəʃɪp/", "uk": "брати на себе відповідальність за", "df": "treat a task as yours and finish it", "ex": "I take ownership of my tasks from start to finish.", "co": ["take ownership of a task", "take ownership of a project"]},
 {"en": "bring … to the table", "ip": "", "uk": "що я даю команді (досвід, ідеї)", "df": "the value you give a team", "ex": "I can bring valuable experience to the table.", "co": ["bring fresh ideas to the table", "What can you bring to the table?"]},
 {"en": "be keen to", "ip": "/kiːn/", "uk": "дуже хотіти, прагнути", "df": "really want to do something", "ex": "I’m keen to grow as a full-stack developer.", "co": ["keen to learn", "keen to join your team"]},
 {"en": "be open to discussing", "ip": "", "uk": "бути відкритим до обговорення", "df": "ready to talk about it and change it", "ex": "… but I’m open to discussing it.", "co": ["open to discussing it", "open to new ideas"]},
 {"en": "Could you rephrase that?", "ip": "/ˌriːˈfreɪz/", "uk": "Чи могли б ви сформулювати інакше?", "df": "please ask it in other words", "ex": "Sorry, could you rephrase the question, please?", "co": ["rephrase the question", "say that in another way"]},
 {"en": "a gap in your CV", "ip": "/ɡæp/", "uk": "перерва (проміжок) у резюме", "df": "a time when you didn’t have a job", "ex": "I see a gap in your CV. What did you do then?", "co": ["a gap in my CV", "explain a gap"]},
]
def vw(i): return '<span><a class="vw" data-i="%d">%s</a></span>' % (i, VI[i]["en"])
VOC = ('<details class="voc" open><summary>📖 Words and phrases from the lesson — click to hide / show</summary><div class="vgs">'
       '<div class="vg"><h4>About you</h4>' + "".join(vw(i) for i in (0, 1, 2, 3, 4)) + '</div>'
       '<div class="vg"><h4>Clarifying · tricky moments</h4>' + "".join(vw(i) for i in (5, 6, 7)) + '</div></div></details>')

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
# 1 choose + explain (as agreed in the lesson)
U = [("I like working with people.", ["I enjoy collaborating with different teams.", "I am liking people very much."], "I enjoy collaborating with different teams.",
      "<b>like / enjoy</b> про загальні вподобання – Present Simple + <b>-ing</b>: I enjoy collaborating. <i>I’m liking</i> – «прямо зараз», тут не підходить. / Likes in general: Present Simple + -ing."),
     ("I learn fast.", ["I’m a quick learner – for example, I picked up TypeScript in a month.", "I am fast learn."], "I’m a quick learner – for example, I picked up TypeScript in a month.",
      "<b>learner</b> – той, хто вчиться (learn + -er), а <i>fast learn</i> – дієслово замість іменника. / learner is a noun; “fast learn” has no noun."),
     ("I want this job because I need money.", ["I’m keen to join a product company where I can grow.", "I need a job, any job."], "I’m keen to join a product company where I can grow.",
      "Інтерв’юер хоче почути мотивацію і розвиток, а не «будь-яка робота». / Show motivation and growth."),
     ("I do my tasks.", ["I take ownership of my tasks and see them through.", "I am doing tasks always."], "I take ownership of my tasks and see them through.",
      "<i>always</i> + звичка → Present Simple, не Continuous; і <i>take ownership</i> звучить сильніше. / Habits: Present Simple."),
     ("I’m good for this job.", ["I believe I’m a good fit for this role because …", "This job is good for me."], "I believe I’m a good fit for this role because …",
      "<b>a good fit for</b> – я підходжу ролі; <i>This job is good for me</i> – про вашу вигоду, не про вашу цінність. / Talk about your value, not your benefit."),
     ("I was scared, but I did the presentation.", ["It was a chance to step out of my comfort zone, and it went well.", "I was very scary."], "It was a chance to step out of my comfort zone, and it went well.",
      "<b>scared</b> – мені страшно; <b>scary</b> – страшний для інших. / scared = I feel fear; scary = I make others afraid.")]
rows = "".join('<div class="card" style="max-width:800px;margin:10px 0"><b>%d</b> <i>“%s”</i><br>%s<textarea class="g" data-k="e1_%d" style="min-height:44px;margin-top:6px" placeholder="Why is the other answer wrong? Write it yourself first (UA or EN)."></textarea><details style="margin:4px 0"><summary class="hint">Check: why</summary>%s</details></div>' % (i + 1, a, sel("u1_%d" % (i + 1), o, ans, 560), i, why) for i, (a, o, ans, why) in enumerate(U))
S.append(('1', '<div class="bsec">1 · Upgrade your answer + explain</div><p class="ins"><b class="x">1</b>Як ми домовилися на уроці: <b>спочатку</b> оберіть сильнішу відповідь, <b>потім</b> самі напишіть, чому інша неправильна, і тільки після цього перевірте (кнопка Check, а потім можна спитати GPT-чат: <i>Am I right? Why is the other one wrong?</i>).</p>' + rows + check("u1")))
# 2 clarifying / buying time – written out
PH = [("That’s a great question. Let me think about that for a second.", "Чудове питання. Дайте мені секунду подумати.", "вам треба час, щоб зібрати думки"),
      ("Could you rephrase the question, please?", "Чи могли б ви сформулювати питання інакше?", "ви не зрозуміли питання"),
      ("Sorry, could you repeat that, please?", "Вибачте, чи могли б ви повторити?", "погано чути або говорили швидко"),
      ("Just to make sure I understand – do you mean …?", "Щоб переконатися, що я правильно зрозумів, – ви маєте на увазі …?", "ви не впевнені, що зрозуміли"),
      ("Off the top of my head, I’d say …", "Навскидку я б сказав …", "відповідаєте без підготовки"),
      ("I haven’t worked with that yet, but I’m keen to learn it.", "Я ще з цим не працював, але дуже хочу навчитися.", "питають про технологію, якої ви не знаєте"),
      ("Let me give you an example.", "Дозвольте навести приклад.", "щоб відповідь була конкретною"),
      ("I’m not 100% sure, but I think …", "Я не на 100% впевнений, але думаю …", "відповідаєте, але не впевнені"),
      ("Does that answer your question?", "Чи це відповідає на ваше питання?", "щоб закінчити довгу відповідь")]
tbl = '<table class="tb"><tr><th>Phrase</th><th>Українською</th><th>Коли</th></tr>' + "".join('<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>' % p for p in PH) + '</table>'
G2 = [("That’s a great ", "c2_1", ["question"], ". Let me think about that for a second."), ("Could you ", "c2_2", ["rephrase"], " the question, please?"),
      ("Just to make sure I ", "c2_3", ["understand"], " – do you mean …?"), ("Off the top of my ", "c2_4", ["head"], ", I’d say …"),
      ("I haven’t worked with that yet, but I’m ", "c2_5", ["keen"], " to learn it."), ("I’m not 100% ", "c2_6", ["sure"], ", but I think …"),
      ("Does that ", "c2_7", ["answer"], " your question?")]
rows = "".join('<div class="row">%d %s%s%s</div>' % (i + 1, a, gap(k, ans, 120), b) for i, (a, k, ans, b) in enumerate(G2))
SIT = [("The interviewer speaks very fast and you didn’t hear the end.", "Sorry, could you repeat that, please?"),
       ("“Have you used Docker in production?” – you haven’t.", "I haven’t worked with that yet, but I’m keen to learn it."),
       ("You understood the words, but not what they want.", "Just to make sure I understand – do you mean …?"),
       ("You need five seconds to think.", "That’s a great question. Let me think about that for a second.")]
OPT = [x[1] for x in SIT]
rows2 = "".join('<div class="row">%d %s<br>%s</div>' % (i + 1, q, sel("d2_%d" % (i + 1), OPT, a, 520)) for i, (q, a) in enumerate(SIT))
S.append(('2', '<div class="bsec">2 · Clarifying and buying time</div><p class="ins"><b class="x">2</b><b>A</b> Фрази, які рятують, коли ви не зрозуміли питання або вам треба час. Прочитайте вголос кожну фразу 3 рази.</p>' + tbl +
 '<p class="ins"><b class="x">2</b><b>B</b> Закрийте таблицю. Допишіть фрази по пам’яті – <b>без списку слів</b>.</p>' + rows + check("c2") +
 '<p class="ins"><b class="x">2</b><b>C</b> Яку фразу скажете в цій ситуації?</p>' + rows2 + check("d2")))
# 3 tricky questions written out
TQ = [("What’s your biggest weakness?", "Чи можете ви чесно себе оцінити і що ви робите зі слабкими сторонами. / Can you see yourself honestly, and do you work on it?",
       "A real but not critical weakness → what you do about it.", "Sometimes I … , so now I …",
       "Sometimes I spend too long on small details, so now I set a time limit for each task and ask for feedback earlier."),
      ("Why did you leave your last job?", "Чи ви не конфліктна людина і що вас мотивує. Ніколи не критикуйте колишню компанію. / Never criticise your old company; talk about growth.",
       "Positive reason → what you did next → why this job.", "I wanted to … , so I … Now I’m looking for …",
       "I wanted to move from technical support into development, so I completed a C# course and built my own projects. Now I’m looking for a junior developer role."),
      ("There’s a gap in your CV. What did you do?", "Чи ви не стояли на місці. / Were you learning and growing?",
       "Be honest → what you learned or built → you are ready now.", "During that time I focused on … I completed … and built …",
       "During that time I focused on upskilling: I completed a C# course and built a full-stack stock management system with .NET and React."),
      ("What are your salary expectations?", "Чи ваші очікування реальні і чи ви гнучкі. / Are you realistic and flexible?",
       "Research → a range → open to discussing it.", "Based on my research, I’m looking for something in the range of … to … , but I’m open to discussing it.",
       "Based on my research, I’m looking for something in the range of 1,000 to 1,400 dollars a month, but I’m open to discussing it."),
      ("Where do you see yourself in five years?", "Чи ви плануєте залишитися і рости в компанії. / Will you stay and grow with them?",
       "A realistic goal linked to this job.", "In five years I see myself as … My career goal is to …",
       "In five years I see myself as a strong full-stack developer. My career goal is to lead a small product team and mentor juniors."),
      ("Tell me about a time you stepped out of your comfort zone.", "Чи ви не боїтеся нового. / Are you OK with new and difficult things?",
       "Situation → what was new for you → what you did → result (Past Simple).", "When I … , it meant stepping out of my comfort zone. I … and in the end …",
       "When I started my full-stack project, I had never used React. It meant stepping out of my comfort zone, but I picked it up in about two months and finished the first version.")]
cards = "".join(('<div class="card" style="max-width:820px;margin:12px 0"><b>%d “%s”</b><br><span class="hint">🔎 Що насправді перевіряють: %s</span><br>'
                 '<b>Plan:</b> %s<br><b>Start:</b> <i>%s</i><details style="margin:6px 0"><summary class="hint">Відкрий, подивись приклад відповіді</summary><i>%s</i></details>'
                 '<textarea class="g" data-k="t3_%d" style="min-height:60px" placeholder="My answer: key words or 2–3 sentences"></textarea></div>') % (i + 1, q, what, plan, start, model, i) for i, (q, what, plan, start, model) in enumerate(TQ))
S.append(('3', '<div class="bsec">3 · Tricky questions</div><p class="ins"><b class="x">3</b>Ці питання ми почали на уроці. Для кожного: що насправді перевіряє інтерв’юер, план відповіді, початок фрази і приклад. Напишіть <b>свою</b> відповідь (ключові слова або 2–3 речення), а приклад відкривайте вже після.</p>'
 '<details style="margin:10px 0"><summary><b>📌 Відкрий, подивись правило: після прийменника – дієслово з -ing</b></summary><div class="gbox">'
 '<p>Після прийменника (about, to у значенні «до», in, for) дієслово стоїть з <b>-ing</b>: <i>I’m passionate about build<b>ing</b> … · I’m open to discuss<b>ing</b> it. · I’m interested in learn<b>ing</b> …</i></p>'
 '<p>Тут <b>to</b> – не частина інфінітива, а прийменник «до»: open <b>to</b> something → open to discussing.</p>'
 '<p><b>EN:</b> after a preposition, use the -ing form: passionate about building, open to discussing.</p></div></details>' + cards))
# 4 voice message
S.append(('4', '<div class="bsec">4 · Say it aloud</div><p class="ins"><b class="x">4</b>Запишіть голосове (1–2 хвилини) і надішліть Валентині в Telegram. Дайте відповідь на <b>три</b> питання з вправи 3 на вибір. У кожній відповіді: одна нова фраза + приклад. Якщо треба час – почніть з фрази з вправи 2.</p>'
 '<div class="ext"><i>That’s a great question. · Sometimes I … , so now I … · I wanted to … · Based on my research … , but I’m open to discussing it.</i></div>'
 '<textarea class="g" data-k="v4" placeholder="Which three questions did you answer?" style="min-height:44px"></textarea>'
 '<div style="margin-top:20px"><div class="selfa"><div class="l">Self-assessment</div><div class="r">I can answer tricky interview questions and ask for clarification politely. How well can you do this now? 0 = I need more practice, 5 = I know this well.<div class="score" id="score"><button data-v="0">0</button><button data-v="1">1</button><button data-v="2">2</button><button data-v="3">3</button><button data-v="4">4</button><button data-v="5">5</button></div><textarea class="g" data-k="q" style="min-height:60px;margin-top:8px" placeholder="Questions for your teacher (optional)"></textarea></div></div></div>'))

nav = "<nav>" + "".join('<button data-s="s%d"%s>%s</button>' % (i + 1, ' class="on"' if i == 0 else "", lab) for i, (lab, _) in enumerate(S)) + "</nav><main>\n"
secs = "".join('<section id="s%d" class="sec%s">%s</section>\n' % (i + 1, " on" if i == 0 else "", body) for i, (_, body) in enumerate(S))
AJS = '<script>window.WHY=%s;</script>' % json.dumps(WHY, ensure_ascii=False)
i = s.index("<nav>"); j = s.index('<div class="ctl" style="margin-top:26px">')
s = s[:i] + nav + secs + s[j:]
rep(r'<title>.*?</title>', '<title>Homework: job interview phrases and tricky questions — HOMEWORK</title>')
rep(r'<header>.*?</header>', '<header><div class="n">💼</div><h1>Homework: interview phrases and tricky questions</h1><div class="tag">HOMEWORK · before Wed 30.12</div></header>')
rep(r'<div class="out1">.*?</div>', '<div class="out1"><b>Outcome</b><span>Learners can choose and explain strong interview answers, ask for clarification or time politely, and answer tricky interview questions with a clear plan.</span></div>')
rep(r'<details class="voc" open>.*?</details>', VOC, re.S)
rep(r'<footer>.*?</footer>', '<footer>Valentyna Hordiienko · Middle Learning Architect</footer>')
rep(r'const SKILLS=\{.*?\},STAGE', 'const SKILLS={"u1": "vocabulary:interview phrases", "c2": "speaking:clarifying", "d2": "speaking:clarifying"},STAGE')
rep(r'const LESSON="[^"]*"', 'const LESSON="Pavlo · Homework after 28.12: interview phrases"')
rep(r'const STUDENT_CODE="[^"]*"', 'const STUDENT_CODE="%s"' % code)
rep_json("KEY", KEY)
rep_json("VI", VI)
k = s.rfind("</body>"); s = s[:k] + AJS + s[k:]
open(out, "w", encoding="utf-8").write(s)
print("ok", len(S), "sections", len(KEY), "keys")
