"""Pavlo · 8.4 homework (after the 23 Dec interview game) + Unit 8 workshop info page.
python3 pavlo_8-4_hw.py <bp-pavlo repo dir>
Writes lessons/8-4/all/hw.html and lessons/8-5/all/workshop.html.
Listening audio: lessons/8-4/audio/8-4-hw-interview.mp3 (made in Google AI Studio; the player appears when the file is there)."""
import sys, os, json, html as H

REPO = sys.argv[1]
SB_URL = "https://zuegojpfhgigsvyrnymt.supabase.co"
SB_KEY = "sb_publishable__Xn8xRhne9Hp2ckaXu6xCQ_MOe52bng"
CODE = "76e103a569cff597b89e8cc6018a8640"
LESSON = "BP A2 8.4 Work skills: A job interview · Homework"

CSS = """*{box-sizing:border-box}body{margin:0;font-family:"Fira Sans",system-ui,sans-serif;font-weight:300;color:#231f20;background:#fff;font-size:17px;line-height:1.55}
header{display:flex;border-bottom:3px solid #3b7dd8}header .n{background:linear-gradient(120deg,#2a5fb0,#4f9be8);color:#fff;font-weight:500;font-size:34px;padding:10px 24px}
header h1{margin:0;align-self:center;padding:0 18px;font-weight:500;font-size:28px;color:#4d4d4f}header .tag{margin-left:auto;align-self:center;margin-right:16px;background:#3b7dd8;color:#fff;font-weight:600;font-size:12px;padding:6px 10px;border-radius:4px}
.out1{display:flex;align-items:center;gap:14px;background:#e6e7e8;padding:8px 22px;font-size:15px}.out1 b{background:#3b7dd8;color:#fff;font-weight:600;padding:3px 10px;border-radius:3px;font-size:13px;white-space:nowrap}
.wrap{max-width:1000px;margin:0 auto;padding:0 20px 40px}
.top{display:flex;justify-content:space-between;align-items:center;margin-top:12px;flex-wrap:wrap;gap:8px}
.home{display:inline-flex;align-items:center;gap:6px;background:#fff;border:1.5px solid #d0d5e2;border-radius:12px;padding:9px 16px;min-height:44px;font-weight:600;text-decoration:none;color:#2a5fb0;box-shadow:0 1px 3px rgba(20,30,60,.08)}
.bsec{font-weight:600;color:#2a5fb0;font-size:24px;margin:34px 0 6px;border-top:3px solid #3b7dd8;padding-top:10px}.bsec small{display:block;color:#77787b;font-size:15px;font-weight:400}
.ins{font-weight:500;margin:18px 0 8px}.ins b.x{color:#3b7dd8;font-size:20px;margin-right:6px}
.hint{color:#5b6b8c;font-size:15px;margin:4px 0}
.ws{border:2px solid #f2b631;background:#fffaf0;border-radius:14px;padding:14px 18px;margin:16px 0}.ws h2{margin:0 0 6px;font-size:20px;font-weight:600;color:#8a5a00}.ws p{margin:6px 0}.ws a{color:#2a5fb0;font-weight:600}
.steps{display:grid;gap:10px;margin:10px 0}.step{display:grid;grid-template-columns:46px 1fr;gap:12px;background:#f3f7ff;border:1px solid #cfdcf5;border-radius:12px;padding:12px 14px}
.step .k{width:40px;height:40px;border-radius:50%;background:#3b7dd8;color:#fff;font-weight:600;display:flex;align-items:center;justify-content:center;font-size:19px}
.step h3{margin:0 0 4px;font-size:17px;font-weight:600}.step p{margin:2px 0}.ua{color:#6a7590;font-size:14.5px}
.row{padding:9px 0;border-bottom:1px solid #f0f0f2}
input.g,select.g{max-width:100%;font:inherit;font-size:16px;border:1.5px solid #c8c9cb;border-radius:6px;padding:5px 8px;background:#fff}input.g{width:150px}input.w{width:100%;margin-top:6px}
textarea.g{width:100%;min-height:96px;font:inherit;font-size:16px;border:1.5px solid #c8c9cb;border-radius:8px;padding:8px 10px;margin-top:6px}
.right{border-color:#3a9d5d!important;background:#eaf7ee!important}.wrong{border-color:#d9534f!important;background:#fdecec!important}
.ctl{display:flex;gap:10px;align-items:center;margin-top:12px;flex-wrap:wrap}.btn{background:#3b7dd8;color:#fff;border:0;border-radius:8px;padding:10px 18px;min-height:44px;font:500 15px "Fira Sans",system-ui,sans-serif;cursor:pointer}.btn.l{background:#fff;color:#2a5fb0;border:1.5px solid #3b7dd8}.res{font-weight:500;color:#2a5fb0}
.model{display:none;background:#f6f6f7;border-left:4px solid #8a8b8d;padding:8px 14px;margin-top:8px;font-size:15.5px;white-space:pre-wrap}.model.show{display:block}
.mist{display:grid;grid-template-columns:1fr 1fr;gap:14px;padding:12px 0;border-bottom:1px solid #f0f0f2}@media(max-width:760px){.mist{grid-template-columns:1fr}header h1{font-size:22px}}
.mist .bad{color:#b3261e;background:#fff5f4;border-radius:6px;padding:4px 8px;display:inline-block}.mist .why{background:#f4f0ff;border-radius:10px;padding:8px 12px;font-size:15px}.mist .why b{color:#5b3fb0}
.ok{display:none;color:#1e7a45;font-weight:500;margin-top:6px}.ok.show{display:block}
details.rule{margin:10px 0;background:#f3f7ff;border:1px solid #cfdcf5;border-radius:10px;padding:6px 14px;max-width:760px}details.rule summary{cursor:pointer;font-weight:500;color:#2a5fb0;padding:6px 0}details.rule p{margin:6px 0}
details.scr{margin:10px 0;border:1px solid #e0e2e8;border-radius:10px;padding:6px 14px}details.scr summary{cursor:pointer;color:#2a5fb0;font-weight:500;padding:6px 0}
.aud{background:#e3eefb;padding:10px 14px;border-radius:8px;margin:8px 0}
.vgs{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px}.vg h4{margin:4px 0 6px;color:#2a5fb0;font-weight:600;font-size:14px;text-transform:uppercase}.vg span{display:inline-block;background:#e3eefb;border-radius:12px;padding:2px 10px;margin:2px;font-size:14.5px}
.chk label{display:flex;gap:10px;align-items:flex-start;padding:8px 0;border-bottom:1px solid #f0f0f2;cursor:pointer}.chk input{width:22px;height:22px;margin-top:2px}
.box{border:1.5px solid #c8c9cb;border-radius:8px;padding:6px 12px;display:inline-block;margin:4px 0;font-weight:500}
.slack{background:#f8f8fa;border:1px solid #e3e3e8;border-radius:10px;padding:10px 14px;margin:8px 0;font-size:15.5px}.slack b{color:#1d1c1d}
.st.ok2{color:#2e7d4f}.st.err{color:#c0392b}.done{display:none;margin-top:10px;color:#1e7a45;font-weight:500}
footer{text-align:center;color:#8a93a8;font-size:13px;margin-top:34px}"""

HEAD = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>@@TITLE@@</title><link href="https://fonts.googleapis.com/css2?family=Fira+Sans:wght@300;400;500;600&display=swap" rel="stylesheet"><style>' + CSS + '</style></head><body>')

def rule(title, body):
    return '<details class="rule"><summary>📌 Відкрий, подивись правило: %s</summary>%s</details>' % (title, body)

def sel(id_, opts):
    return '<select class="g" id="%s"><option value="">…</option>%s</select>' % (id_, "".join('<option>%s</option>' % H.escape(o) for o in opts))

KEY = {}   # id -> list of accepted answers (lowercase, normalised)
WHYS = {}  # id -> feedback shown after Check

def gap(id_, ans, w=150):
    KEY[id_] = ans if isinstance(ans, list) else [ans]
    return '<input class="g" id="%s" autocomplete="off" style="width:%dpx">' % (id_, w)

def drop(id_, opts, ans):
    KEY[id_] = [ans]
    return sel(id_, opts)

def ctl(sec, model=None):
    m = '<div class="model" id="m_%s">%s</div>' % (sec, model) if model else ""
    b = '<button class="btn l" onclick="showM(\'%s\')">Show a model answer</button>' % sec if model else ""
    return '<div class="ctl"><button class="btn" onclick="check(\'%s\')">Check</button>%s<span class="res" id="r_%s"></span></div>%s' % (sec, b, sec, m)

# ---------------------------------------------------------------- 1. My job in 5 steps
STEPS = [
 ("A customer reports an issue.", "Users contacted us when they had a problem with our database access components. My main responsibilities included technical support for these users.",
  "Користувачі писали нам, коли мали проблему з компонентами доступу до баз даних. Моїм основним завданням була технічна підтримка цих користувачів."),
 ("I ask for more details.", "First, I asked the user for more information: the error message, the version and the steps before the error. Sometimes I asked them to send a small sample project.",
  "Спочатку я просив у користувача більше інформації: текст помилки, версію і кроки до помилки. Іноді просив надіслати невеликий тестовий проєкт."),
 ("I reproduce the issue.", "Then I wrote code to reproduce the issue. I worked with databases and SQL queries and analysed how the component behaved.",
  "Потім я писав код, щоб відтворити проблему. Працював з базами даних і SQL-запитами й аналізував, як поводиться компонент."),
 ("I check if it is a product bug.", "I investigated the issue to check whether it was a product bug or a problem in the user’s code or settings.",
  "Я досліджував проблему, щоб перевірити, чи це баг продукту, чи проблема в коді або налаштуваннях користувача."),
 ("I solve it or send it to the developers.", "If I could solve the problem myself, I sent the user a solution. If it was a confirmed bug, I sent the details to the developer team and asked them for help.",
  "Якщо я міг розв’язати проблему сам, я надсилав користувачу рішення. Якщо це був підтверджений баг, я передавав деталі команді розробників і просив їх про допомогу."),
]
steps_html = "".join('<div class="step"><div class="k">%d</div><div><h3>%s</h3><p>%s</p><p class="ua">🇺🇦 %s</p></div></div>' % (i + 1, t, e, u) for i, (t, e, u) in enumerate(STEPS))

ORDER = ["I check if it is a product bug.", "A customer reports an issue.", "I solve it or send it to the developers.", "I reproduce the issue.", "I ask for more details."]
order_html = "".join('<div class="row">%s &nbsp; %s</div>' % (drop("o%d" % i, ["1", "2", "3", "4", "5"], str([s[0] for s in STEPS].index(t) + 1)), t) for i, t in enumerate(ORDER))

MEM = [
 ("Users ", "contacted", " us when they had a problem with our database access components."),
 ("My main responsibilities ", "included", " technical support for these users."),
 ("First, I asked the user ", "for", " more information: the error message, the version and the steps."),
 ("Then I ", "wrote", " code to reproduce the issue."),
 ("I worked with databases and SQL ", "queries", " and analysed how the component behaved."),
 ("I investigated the issue to check ", "whether", " it was a product bug or a problem in the user’s code."),
 ("If I could solve the problem myself, I sent the user a ", "solution", "."),
 ("If it was a confirmed bug, I sent the details to the developer team and asked them ", "for", " help."),
]
mem_html = "".join('<div class="row">%d. %s%s%s</div>' % (i + 1, a, gap("m%d" % i, [b, "if"] if b == "whether" else b), c) for i, (a, b, c) in enumerate(MEM))

R_ASK = rule("ask somebody for something · Past Simple в історії про роботу",
 '<p><b>ask</b> + кого + <b>for</b> + що: I asked the user <b>for</b> more information. I asked the developer team <b>for help</b>.</p>'
 '<p><b>ask</b> + кого + <b>to do</b>: I asked them <b>to send</b> a sample project.</p>'
 '<p>Коли розповідаєте про минулу роботу, весь час тримайтеся <b>Past Simple</b>: I <b>wrote</b>… I <b>reproduced</b>… I <b>asked</b>… I <b>sent</b>…</p>'
 '<p>«Не вдалося відтворити» = I <b>couldn’t</b> reproduce it (а не <i>didn’t</i>).</p>'
 '<p class="hint">EN: ask somebody FOR something, ask somebody TO do something. A story about your old job stays in the Past Simple.</p>')

SEC1 = ('<div class="bsec">1 · My job as a Technical Support Engineer: 5 steps<small>Ваша роль у Devart покроково: один крок — одне-два речення. Так процес не плутається.</small></div>'
 '<p class="hint">🇺🇦 На уроці ви сказали, що важко запам’ятати процес, коли він стоїть суцільним абзацом. Тому розбиваємо його на 5 кроків. Спочатку вивчіть заголовок кроку (він короткий), потім речення під ним.</p>'
 + steps_html +
 '<div class="ins"><b class="x">1a</b>Put the steps in the right order (1–5).</div>' + order_html + ctl("s1a") +
 R_ASK +
 '<div class="ins"><b class="x">1b</b>Close the text above and complete your story from memory. One word in each gap.</div>' + mem_html + ctl("s1b") +
 '<div class="ins"><b class="x">1c</b>Say it aloud. Record a voice message (about 1 minute) and send it to Valentyna in Telegram.</div>'
 '<p>Question: <b>“What were your main responsibilities at Devart, and what did you do when a customer reported an issue?”</b></p>'
 '<p class="hint">🇺🇦 Говоріть за кроками, не за абзацом. Підказки-початки: <i>My main responsibilities included… · First, I asked… · Then I wrote code… · I investigated… · If I could… / If it was a bug…</i></p>'
 '<textarea class="g" id="t1c" placeholder="Optional: write your answer here first, then record it."></textarea>')

# ---------------------------------------------------------------- 2. Work with mistakes
MIST = [
 ("I asked users additional information about the issue.", ["i asked users for more information about the issue", "i asked users for additional information about the issue", "i asked the users for more information about the issue", "i asked the users for additional information about the issue"],
  "I asked users <b>for</b> more information about the issue.", "Після <b>ask + кого</b> перед тим, що просимо, потрібне <b>for</b>.", "ask somebody <b>for</b> something."),
 ("I ask to help me to the developer team.", ["i asked the developer team for help", "i asked the developers for help"],
  "I <b>asked</b> the developer team <b>for help</b>.", "Порядок: ask + <b>кого</b> + for help. І це історія про минуле: <b>asked</b>.", "ask + person + for help; a past story needs the Past Simple."),
 ("If I didn't reproduce the issue, I ask the developers.", ["if i couldn't reproduce the issue i asked the developers", "if i could not reproduce the issue i asked the developers", "if i couldnt reproduce the issue i asked the developers"],
  "If I <b>couldn’t</b> reproduce the issue, I <b>asked</b> the developers.", "«Не вдалося» = <b>couldn’t</b>. Друга частина теж у минулому: <b>asked</b>.", "“not able” = couldn’t; keep the whole story in the Past Simple."),
 ("I write, wrote code and reproduce the issues.", ["i wrote code to reproduce the issues", "i wrote code to reproduce the issue", "i wrote code and reproduced the issues"],
  "I <b>wrote</b> code <b>to reproduce</b> the issue.", "Минуле: <b>wrote</b> (не write). Мета дії = <b>to + дієслово</b>: щоб відтворити.", "Past Simple: wrote. Purpose = to + verb."),
 ("The app allows manage my finance.", ["the app allows users to manage their finances", "the app allows me to manage my finances", "the app allows users to manage their finance", "the app allows me to manage my finance"],
  "The app allows users <b>to</b> manage their finances.", "<b>allow</b> + кого + <b>to do</b>: allows users to manage.", "allow somebody <b>to</b> do something."),
 ("It records my incomes and expenses.", ["it records my income and expenses"],
  "It records my <b>income</b> and expenses.", "<b>income</b> — незлічуване слово, без -s (як і money, information).", "<b>income</b> is uncountable: no -s."),
 ("It helped to employees speed up registration.", ["it helped employees speed up registration", "it helped employees to speed up registration"],
  "It helped employees (to) speed up registration.", "<b>help</b> + кого — без to перед людиною. Перед дієсловом to можна ставити або ні.", "help somebody (to) do: no “to” before the person."),
 ("My commercial experience not enough.", ["my commercial experience is not enough", "my commercial experience isn't enough", "my commercial experience isnt enough"],
  "My commercial experience <b>is</b> not enough.", "В англійському реченні завжди є дієслово. Тут потрібне <b>is</b>.", "Every English sentence needs a verb: <b>is</b>."),
 ("Difficult for me was started working with people.", ["the most difficult thing was to start working with people", "the most difficult thing for me was to start working with people"],
  "<b>The most difficult thing was to start</b> working with people.", "«Найважче було…» = The most difficult thing was <b>to do</b>. <i>was started</i> — це пасив («було почато»).", "The most difficult thing was + to-infinitive; “was started” is passive."),
 ("This project was in program school.", ["this project was part of the course", "this project was a part of the course"],
  "This project was <b>part of the course</b>.", "«Було в програмі курсу» природно звучить як <b>part of the course</b>.", "The natural phrase is “part of the course”."),
 ("JavaScript is non-type language.", ["javascript is not statically typed", "javascript isn't statically typed", "javascript is not a statically typed language", "javascript is a dynamically typed language", "javascript is dynamically typed"],
  "JavaScript is <b>not statically typed</b>.", "Правильний термін — <b>statically typed</b>, тому: not statically typed (або dynamically typed).", "The term is “statically typed”."),
]
mist_html = ""
for i, (bad, ok, show, ua, en) in enumerate(MIST):
    KEY["x%d" % i] = ok
    mist_html += ('<div class="mist"><div><b>%d.</b> <span class="bad">%s</span><input class="g w" id="x%d" autocomplete="off" placeholder="Write the correct sentence"><div class="ok" id="ok_x%d">✓ %s</div></div>'
                  '<div class="why"><b>Чому помилка:</b> %s<br><b>Why:</b> %s</div></div>') % (i + 1, H.escape(bad), i, i, show, ua, en)

SEC2 = ('<div class="bsec">2 · Work with mistakes<small>Ці речення ви сказали на уроці. Поруч з кожним — чому це помилка.</small></div>'
 '<p class="hint">🇺🇦 Прочитайте пояснення праворуч, напишіть правильне речення і натисніть Check. Після перевірки побачите правильний варіант.</p>'
 + mist_html + ctl("s2"))

# ---------------------------------------------------------------- 3. Grammar: -ing or to? used to
R_ING = rule("-ing чи to після дієслова",
 '<p>Коли два дієслова стоять поруч, групуємо перше дієслово:</p>'
 '<p>🔵 <b>Початок і кінець</b> → <b>-ing</b>: start, begin, stop, finish. I <b>started working</b> in support. I <b>finished writing</b> the API.</p>'
 '<p>🔵 <b>Емоції</b> → <b>-ing</b>: like, love, enjoy, prefer, hate, can’t stand, don’t mind, feel like. I <b>enjoy solving</b> problems.</p>'
 '<p>🌸 Але з <b>would</b> → <b>to do</b>: would like, would love, would prefer. I <b>would like to work</b> as a junior developer.</p>'
 '<p>«Найважче було…» → The most difficult thing was <b>to start</b>…</p>'
 '<p class="hint">EN: start / stop / finish / emotions + -ing. would like / would love / would prefer + to do.</p>')
R_USED = rule("used to",
 '<p><b>used to + дієслово</b> = «раніше було, а тепер ні». Як на уроці: I <b>used to live</b> in Italy. Now I live in Ukraine.</p>'
 '<p>I <b>used to work</b> in technical support. Now I’m learning full-stack development.</p>'
 '<p>Питання і заперечення — через <b>did</b>, і тоді <b>use to</b> без -d: <b>Did</b> you <b>use to</b> work with Delphi? I <b>didn’t use to</b> write tests.</p>'
 '<p>What <b>used to be</b> difficult for you at work? = Що раніше було важким?</p>'
 '<p class="hint">EN: used to = a past habit or situation that is not true now. With did: use to.</p>')
GR = [
 ("I started ", "learning", " C# two years ago.", ["learning", "to learn"], "learning"),
 ("I enjoy ", "solving", " problems with code.", ["solving", "to solve"], "solving"),
 ("I would like ", "to work", " as a junior developer.", ["working", "to work"], "to work"),
 ("I stopped ", "using", " the finance app after the course.", ["using", "to use"], "using"),
 ("I’d love ", "to show", " you my stock management system.", ["showing", "to show"], "to show"),
 ("I can’t stand ", "waiting", " for a slow build.", ["waiting", "to wait"], "waiting"),
 ("Would you prefer ", "to start", " in January?", ["starting", "to start"], "to start"),
 ("The most difficult thing was ", "to start", " working with people.", ["started", "to start"], "to start"),
 ("I ", "used to", " work in technical support. Now I’m learning full-stack development.", ["used to", "use to", "am used to"], "used to"),
 ("What ", "used to", " be difficult for you at work?", ["used to", "did used to", "uses to"], "used to"),
 ("Did you ", "use to", " work with Delphi?", ["use to", "used to"], "use to"),
]
gr_html = "".join('<div class="row">%d. %s%s%s</div>' % (i + 1, a, drop("g%d" % i, opts, ans), c) for i, (a, _, c, opts, ans) in enumerate(GR))
SEC3 = ('<div class="bsec">3 · Grammar: -ing or to? used to<small>Те, що ми розібрали в кінці уроку.</small></div>'
 + R_ING + R_USED + '<div class="ins"><b class="x">3</b>Choose the correct form.</div>' + gr_html + ctl("s3"))

# ---------------------------------------------------------------- 4. Words of the lesson
WORDS = [
 ("inventory", "the goods and materials a company has in stock"),
 ("a stock management system", "an app that tracks goods in a warehouse or shop"),
 ("a wrapper", "code or a tool that goes around other code"),
 ("a superset", "a bigger set that includes everything from a smaller one"),
 ("statically typed", "the types of variables are checked before the code runs"),
 ("accurately", "correctly, with no mistakes"),
 ("as far as I know", "I think this is true, but I’m not 100% sure"),
 ("for boosting my skills", "to make my skills stronger"),
 ("a ceasefire", "an agreement to stop fighting"),
 ("a sonic boom", "a very loud noise when something flies faster than sound"),
 ("supersonic", "faster than the speed of sound"),
]
defs = sorted(d for _, d in WORDS)
w_html = "".join('<div class="row"><b>%s</b> — %s</div>' % (w, drop("v%d" % i, defs, d)) for i, (w, d) in enumerate(WORDS))
PROJ = [
 ("I’m working on a custom full-stack project for ", "boosting", " my skills."),
 (" It’s a stock ", "management", " system: it helps a small shop manage its "),
 ("", "inventory", "."),
 (" I’ve ", "just", " started it, so it’s at the beginning."),
 (" The back end is C# and .NET, and the front end is TypeScript and ", "React", "."),
 (" TypeScript is a ", "superset", " of JavaScript."),
 (" It is statically ", "typed", ", so it helps me write code more "),
 ("", "accurately", "."),
]
proj_html = '<p style="line-height:2.3">' + "".join('%s%s%s' % (a, gap("p%d" % i, b, 130), c) for i, (a, b, c) in enumerate(PROJ)) + '</p>'
SEC4 = ('<div class="bsec">4 · Words of the lesson<small>Нові слова з уроку 23.12 — це ваш vocabulary drill до 8.4.</small></div>'
 '<div class="ins"><b class="x">4a</b>Match each word with its meaning.</div>' + w_html + ctl("s4a") +
 '<div class="ins"><b class="x">4b</b>Your new project. Complete the answer with one word in each gap.</div>'
 '<div class="box">accurately · boosting · inventory · just · management · React · superset · typed</div>' + proj_html + ctl("s4b"))

# ---------------------------------------------------------------- 5. Listening
SCRIPT = [
 ("Rachel", "Hi Kevin, I’m Rachel Moore, the team lead at CloudBase. Thanks for joining the call. Can you hear me well?"),
 ("Kevin", "Yes, I can hear you fine. Thanks for inviting me."),
 ("Rachel", "Great. So, I see that you used to work in technical support. What were your main responsibilities?"),
 ("Kevin", "My main responsibilities included helping customers with our reporting tool. Customers wrote to us when something didn’t work."),
 ("Rachel", "OK. And what did you do when a customer reported an issue?"),
 ("Kevin", "I had five steps. First, I asked the customer for more details: the error message, the version and what they did before the error."),
 ("Rachel", "That makes sense."),
 ("Kevin", "Then I tried to reproduce the issue. I wrote a small test project and ran the same SQL query on a test database."),
 ("Rachel", "And if you couldn’t reproduce it?"),
 ("Kevin", "Then I asked the customer to send me a sample project or a screenshot. Usually that helped."),
 ("Rachel", "OK. What was the next step?"),
 ("Kevin", "Next, I checked whether it was a product bug or a mistake in the customer’s code. About half of the time, it was a setting on the customer’s side."),
 ("Rachel", "Interesting. And then?"),
 ("Kevin", "If I could solve the problem myself, I sent the customer a solution and an example. If it was a real bug, I sent all the details to the developer team and asked them for help. I always added the steps to reproduce it."),
 ("Rachel", "Nice. What used to be difficult for you in that job?"),
 ("Kevin", "At first, the most difficult thing was to explain technical things in simple words. Some customers weren’t developers. So I started writing short step-by-step answers, and it helped a lot."),
 ("Rachel", "Good. And why do you want to move to development now?"),
 ("Kevin", "Because I enjoy writing code more than answering tickets. I’ve just finished a course in C#, and I’m working on my own project, a small booking app."),
 ("Rachel", "Great. Do you have any questions for me?"),
 ("Kevin", "Yes. Would a junior developer here work with the support team too?"),
 ("Rachel", "Yes, sometimes. You’d fix bugs that support finds. That’s a good start for juniors."),
 ("Kevin", "That sounds great. Thank you."),
 ("Rachel", "Thank you, Kevin. Our HR manager will get back to you next week."),
]
LORDER = ["He checked whether it was a product bug.", "He asked the customer for more details.", "He sent a solution or sent the details to the developers.", "He tried to reproduce the issue on a test database.", "A customer reported an issue."]
LCORRECT = {"A customer reported an issue.": "1", "He asked the customer for more details.": "2", "He tried to reproduce the issue on a test database.": "3", "He checked whether it was a product bug.": "4", "He sent a solution or sent the details to the developers.": "5"}
lo_html = "".join('<div class="row">%s &nbsp; %s</div>' % (drop("lo%d" % i, ["1", "2", "3", "4", "5"], LCORRECT[t]), t) for i, t in enumerate(LORDER))
TF = [("Kevin helped customers with a reporting tool.", "True"), ("Kevin always reproduced the issue on the first try.", "False"),
      ("About half of the problems were settings on the customer’s side.", "True"), ("Kevin worked in support for three years.", "Not said"),
      ("At first, it was hard for Kevin to explain technical things simply.", "True"), ("Kevin wants to stay in technical support.", "False")]
tf_html = "".join('<div class="row">%d. %s &nbsp; %s</div>' % (i + 1, q, drop("tf%d" % i, ["True", "False", "Not said"], a)) for i, (q, a) in enumerate(TF))
LG = [("My main responsibilities ", "included", " helping customers with our reporting tool."), ("First, I asked the customer ", "for", " more details."),
      ("I checked ", "whether", " it was a product bug."), ("I sent all the details to the developer team and asked them ", "for", " help."),
      ("The most difficult thing was ", "to", " explain technical things in simple words."), ("I enjoy ", "writing", " code more than answering tickets."),
      ("I’ve just ", "finished", " a course in C#."), ("Our HR manager will get back ", "to", " you next week.")]
lg_html = "".join('<div class="row">%d. %s%s%s</div>' % (i + 1, a, gap("lg%d" % i, [b, "if"] if b == "whether" else b, 110), c) for i, (a, b, c) in enumerate(LG))
script_html = "".join('<p><b>%s:</b> %s</p>' % (s, t) for s, t in SCRIPT)
SEC5 = ('<div class="bsec">5 · Listening: an interview for a junior role<small>Кандидат розповідає про свою роботу в підтримці кроками, як ми тренували.</small></div>'
 '<p class="hint">🇺🇦 Rachel — тімлід у компанії CloudBase. Kevin раніше працював у технічній підтримці, а тепер іде в розробку. Послухайте двічі: спершу загальний зміст, потім деталі.</p>'
 '<div class="aud" id="aud5">🎧 The audio is coming soon. Valentyna will add it here.</div>'
 '<div class="ins"><b class="x">5a</b>Listen. In what order did Kevin do these things? (1–5)</div>' + lo_html + ctl("s5a") +
 '<div class="ins"><b class="x">5b</b>True, False or Not said?</div>' + tf_html + ctl("s5b") +
 '<div class="ins"><b class="x">5c</b>Listen again and complete what Kevin and Rachel say. No word list: write what you hear.</div>' + lg_html + ctl("s5c") +
 '<div class="ins"><b class="x">5d</b>Think and answer in 2–3 sentences.</div>'
 '<div class="row">1. In step 3, Kevin added one small idea that made his answer stronger. What was it, and why does an interviewer like it?<textarea class="g" id="t5d1"></textarea></div>'
 '<div class="row">2. Compare Kevin’s five steps with your five steps from part 1. Which step is the same? Which detail from Kevin’s answer could you add to yours?<textarea class="g" id="t5d2"></textarea></div>'
 '<div class="row">3. Why is Kevin’s question to Rachel a good one? Write one question <i>you</i> would ask an interviewer.<textarea class="g" id="t5d3"></textarea></div>'
 '<div class="ctl"><button class="btn l" onclick="showM(\'s5d\')">Show model answers</button></div><div class="model" id="m_s5d">'
 '1. He said what he did when he couldn’t reproduce the issue: he asked the customer for a sample project or a screenshot. An interviewer likes it because it shows he has a plan B and doesn’t give up.\n'
 '2. Step 2 is the same: we both asked the customer for more details. I could add that I always sent the developers the steps to reproduce the bug.\n'
 '3. It shows he’s thinking about the real work in the team, not only about the salary. My question: “What does a typical day look like for a junior developer in your team?”</div>'
 '<details class="scr"><summary>📄 Open the script after you finish</summary>' + script_html + '</details>')

# ---------------------------------------------------------------- 6. Slack
SEC6 = ('<div class="bsec">6 · Writing: a Slack reply to a recruiter<small>Пишемо коротке повідомлення в Slack, як у реальній роботі.</small></div>'
 '<div class="slack"><b>Ashley Carter</b> · Recruiter<br>Hi Pavlo! Thanks for applying for the Junior .NET Developer role 🙂 Before we book a call, could you tell me in 3–4 sentences what you did in your last job and what you’re working on now?</div>'
 '<p class="hint">🇺🇦 Напишіть відповідь на 3–4 речення: одне про обов’язки в Devart, одне про те, що ви робили з проблемами користувачів, одне про ваш проєкт зараз (I’m working on…), і коротке закінчення.</p>'
 '<textarea class="g" id="t6" placeholder="Hi Ashley, thanks for your message!…"></textarea>'
 '<div class="ctl"><button class="btn l" onclick="showM(\'s6\')">Show a model answer</button></div><div class="model" id="m_s6">'
 'Hi Ashley, thanks for your message! In my last job at Devart, I worked as a Technical Support Engineer: I helped users with our database access components, reproduced their issues in C# and SQL and sent confirmed bugs to the developers. Now I’m working on my own full-stack project for boosting my skills, a stock management system with .NET on the back end and TypeScript and React on the front end. I’m happy to tell you more on a call.</div>')

WS_BOX = ('<div class="ws"><h2>🗓 Coming next: the Unit 8 workshop</h2>'
 '<p>A short mini-meeting where we practise the <b>whole Unit 8</b>: all the texts and all the vocabulary from 8.1–8.4, and then a real interview role-play.</p>'
 '<p class="ua">🇺🇦 Воркшоп — це міні-зустріч, на якій ми відпрацюємо весь текст і всю лексику восьмого юніту. Ця домашка — перший крок підготовки.</p>'
 '<p><a href="../../8-5/all/workshop.html">How to prepare for the workshop →</a></p></div>')

BODY = ('<header><div class="n">8.4</div><h1>Homework: My support job in 5 steps</h1><div class="tag">HOMEWORK</div></header>'
 '<div class="out1"><b>Lesson outcome</b><span>Learners can describe their past job step by step, answer interview questions without mixing up the steps, and use -ing / to after verbs and used to.</span></div>'
 '<div class="wrap"><div class="top"><a class="home" href="../../../index.html">🏠 My dashboard</a><span class="st" id="st"></span></div>'
 + WS_BOX + SEC1 + SEC2 + SEC3 + SEC4 + SEC5 + SEC6 +
 '<div class="ctl" style="margin-top:30px"><button class="btn" id="submit">Send to my teacher</button></div>'
 '<div class="done" id="done">✓ Sent to your teacher. You can still change your answers — they save automatically.</div>'
 '<footer>The listening uses synthetic voices; Rachel, Kevin and Ashley are invented. Valentyna Hordiienko · Middle Learning Architect</footer></div>')

SECS = {"s1a": "o", "s1b": "m", "s2": "x", "s3": "g", "s4a": "v", "s4b": "p", "s5a": "lo", "s5b": "tf", "s5c": "lg"}

JS = """<script>
const SB=%s,SK=%s,CODE=%s,LESSON=%s,KEY=%s,SECS=%s;
const $=id=>document.getElementById(id);
const norm=s=>String(s||"").toLowerCase().replace(/[’‘`]/g,"'").replace(/[^a-z0-9#' ]+/g," ").replace(/\\s+/g," ").trim();
function idsOf(sec){const p=SECS[sec];return Object.keys(KEY).filter(k=>k.replace(/\\d+$/,"")===p);}
function check(sec){let ok=0;const ids=idsOf(sec);ids.forEach(k=>{const el=$(k);const v=norm(el.value);const good=KEY[k].map(norm).includes(v);
 el.classList.remove("right","wrong");if(v)el.classList.add(good?"right":"wrong");if(good)ok++;const o=$("ok_"+k);if(o&&v)o.classList.add("show");});
 $("r_"+sec).textContent=ok+" / "+ids.length+(ok===ids.length?" 🎉":"");save();}
function showM(sec){const m=$("m_"+sec);if(m)m.classList.toggle("show");}
function collect(){const o={};document.querySelectorAll("input.g,select.g,textarea.g").forEach(e=>{if(e.value)o[e.id]=e.value});return o;}
function scores(){const s={};Object.keys(SECS).forEach(sec=>{const ids=idsOf(sec);let ok=0;ids.forEach(k=>{if(KEY[k].map(norm).includes(norm($(k).value)))ok++});s[sec]=ok+"/"+ids.length});return s;}
const LS="hw:"+LESSON+":"+CODE;let submitted=false,timer=null;
try{const d=JSON.parse(localStorage.getItem(LS)||"{}");Object.keys(d.a||{}).forEach(k=>{if($(k))$(k).value=d.a[k]});submitted=!!d.sent;if(submitted)$("done").style.display="block";}catch(e){}
const rpc=(f,b)=>fetch(SB+"/rest/v1/rpc/"+f,{method:"POST",headers:{apikey:SK,"Content-Type":"application/json"},body:JSON.stringify(b)}).then(r=>{if(!r.ok)throw new Error(r.status);return r.text()});
function st(t,c){$("st").textContent=t;$("st").className="st "+(c||"")}
async function save(){try{localStorage.setItem(LS,JSON.stringify({a:collect(),sent:submitted}))}catch(e){}
 st("Saving…");try{await rpc("save_hw",{p_code:CODE,p_lesson:LESSON,p_answers:collect(),p_score:scores(),p_submitted:submitted});st("Saved ✓ "+new Date().toLocaleTimeString().slice(0,5),"ok2")}
 catch(e){st("Not saved online — check your internet. Your answers are kept on this device.","err")}}
document.addEventListener("input",()=>{clearTimeout(timer);timer=setTimeout(save,1500)});
document.addEventListener("change",()=>{clearTimeout(timer);timer=setTimeout(save,800)});
$("submit").onclick=async()=>{submitted=true;await save();$("done").style.display="block";$("submit").textContent="Sent ✓ · Send again";};
(function(){const src="../audio/8-4-hw-interview.mp3";fetch(src,{method:"HEAD",cache:"no-store"}).then(r=>{if(r.ok)$("aud5").innerHTML='🎧 <b>Rachel and Kevin</b><br><audio controls preload="none" style="width:100%%;margin-top:6px" src="'+src+'"></audio>'}).catch(()=>{})})();
</script>"""

page = HEAD.replace("@@TITLE@@", "8.4 Homework: My support job in 5 steps") + BODY + JS % tuple(json.dumps(x, ensure_ascii=False) for x in (SB_URL, SB_KEY, CODE, LESSON, KEY, SECS)) + "</body></html>"
os.makedirs(os.path.join(REPO, "lessons/8-4/all"), exist_ok=True)
open(os.path.join(REPO, "lessons/8-4/all/hw.html"), "w").write(page)

# ---------------------------------------------------------------- workshop info page
VOC = [
 ("8.1 Work experience", "good communication skills, IT skills, language skills, analytical, solve problems, meet deadlines, organised, team worker, motivated, hard-working, reliable, a positive attitude, decisive, hard skills, soft skills, transferable skills, critical thinking, creativity, collaboration, self-management, leadership, digital skills, upskill, lifelong learning, a certificate, a bootcamp, employable"),
 ("8.2 The best person for the job", "a vacancy, a candidate, essential, useful, a degree in, experience in, qualifications, choose, the best person for the job, interview, work for, travel for work"),
 ("8.3 Professional profiles", "a profile, a headline, a summary, skills, experience, an achievement, be responsible for, join, train (people), build (an app), since then, commercial experience, reproduce a problem"),
 ("8.4 A job interview", "apply for (a job), an interviewer, a strength, a weakness, a challenge, deal with, a deadline, be on mute, a connection, break up, get back to (sb), the next step, inventory, a stock management system, statically typed, accurately"),
]
voc_html = '<div class="vgs">' + "".join('<div class="vg"><h4>%s</h4>%s</div>' % (t, "".join("<span>%s</span>" % w.strip() for w in ws.split(","))) for t, ws in VOC) + "</div>"
CHK = [
 'Reread the lesson pages: <a href="../../8-1/all/lesson.html">8.1</a> · <a href="../../8-2/all/lesson.html">8.2</a> · <a href="../../8-3/all/lesson.html">8.3</a> · <a href="../../8-4/all/lesson.html">8.4</a>.',
 'Train the Unit 8 words in <a href="../../../vocab.html">My vocabulary</a>.',
 'Do the <a href="../../8-4/all/hw.html">8.4 homework</a> and learn your 5 support steps.',
 'Prepare short answers (2–3 sentences) to the interview questions below.',
 'Prepare two questions for the interviewer.',
]
chk_html = '<div class="chk">' + "".join('<label><input type="checkbox" data-c="%d"><span>%s</span></label>' % (i, c) for i, c in enumerate(CHK)) + "</div>"
QS = ["Tell me about yourself.", "What were your main responsibilities in your last job?", "What did you do when a customer reported an issue?",
      "Why are you applying for a junior role?", "What are your strengths? What is your weakness?", "Tell me about a challenge. How did you deal with it?",
      "What are you working on now?", "Do you have any questions for us?"]
WBODY = ('<header><div class="n">8.5</div><h1>Workshop: The interviewer and the candidate</h1><div class="tag">WORKSHOP</div></header>'
 '<div class="out1"><b>What it is</b><span>A short mini-meeting to practise the whole Unit 8: all the texts and all the vocabulary from 8.1–8.4, then an online interview role-play.</span></div>'
 '<div class="wrap"><div class="top"><a class="home" href="../../../index.html">🏠 My dashboard</a></div>'
 '<div class="ws"><h2>🗓 When</h2><p>Valentyna will send you the day and time in Telegram.</p>'
 '<p class="ua">🇺🇦 Воркшоп — це міні-зустріч: проходимо весь текст і всю лексику восьмого юніту, а потім робимо співбесіду онлайн. Спочатку ви кандидат, потім — інтерв’юер.</p></div>'
 '<div class="bsec">What we will do<small>Що буде на зустрічі</small></div>'
 '<ol><li><b>Vocabulary round:</b> quick games with the words from 8.1–8.4.</li>'
 '<li><b>Texts of the unit:</b> we go back to the job ads, the LinkedIn profile and the interview from the lessons.</li>'
 '<li><b>Your role step by step:</b> you describe your Technical Support Engineer job in 5 steps.</li>'
 '<li><b>Interview role-play:</b> first you are the candidate, then you are the interviewer and choose the best candidate.</li></ol>'
 '<div class="bsec">How to prepare<small>Як підготуватися — позначайте, що вже зробили</small></div>' + chk_html +
 '<div class="bsec">Interview questions to prepare<small>Підготуйте 2–3 речення на кожне</small></div><ol>' + "".join("<li>%s</li>" % q for q in QS) + '</ol>'
 '<div class="bsec">Unit 8 vocabulary<small>Уся лексика юніту на одній сторінці</small></div>' + voc_html +
 '<footer>Valentyna Hordiienko · Middle Learning Architect</footer></div>'
 '<script>const K="ws8:"+location.pathname;let S={};try{S=JSON.parse(localStorage.getItem(K)||"{}")}catch(e){}'
 'document.querySelectorAll("input[data-c]").forEach(c=>{c.checked=!!S[c.dataset.c];c.onchange=()=>{S[c.dataset.c]=c.checked;try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}}});</script>')
os.makedirs(os.path.join(REPO, "lessons/8-5/all"), exist_ok=True)
open(os.path.join(REPO, "lessons/8-5/all/workshop.html"), "w").write(HEAD.replace("@@TITLE@@", "8.5 Workshop: how to prepare") + WBODY + "</body></html>")
print("ok", len(KEY), "keys")
