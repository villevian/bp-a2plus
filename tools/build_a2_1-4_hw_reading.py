# -*- coding: utf-8 -*-
"""A2 · 1.4 Talking about people and roles — Homework built around a READING TEXT (rule: every homework = video or text + lesson vocabulary + a soft skill).
Text: a team lead's Slack post welcoming a new colleague. Soft skill: a useful introduction (name + role + how this person can help).
Lexical approach: chunks are noticed in the text, then remembered, understood, used and created (Bloom).
Checks never show the right answer — only where to look / why.
Usage: python3 build_a2_1-3_hw_reading.py OUT_FILE [STUDENT_CODE]
"""
import sys, json, random, re
from bp_page import page, fb, sel, inp, ta, ctl, SELF
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
random.seed(41)
K, HINT = {}, {}

VOC = [("From the text", ["Please welcome …", "meet the team", "works in the mobile team", "designs the app screens", "tests new features", "finds bugs", "helps new employees"]),
       ("Introductions", ["…, this is …", "Nice to meet you.", "Nice to meet you, too.", "What do you do?", "Which team do you work in?", "Who’s your manager?"]),
       ("A good introduction", ["name + job", "what he / she does", "ask him / her about …", "tell us a little about yourself"])]

P = [("Hi everyone! 👋 <c ua='Будь ласка, привітайте Анну!'>Please welcome Anna</c> to our team! Anna is our new <c ua='проєктна менеджерка'>project manager</c>. She <c ua='працює в мобільній команді'>works in the mobile team</c>, and <c ua='її керівник — я'>her manager is me</c>. 🙂"),
     ("Anna, <c ua='знайомся з командою'>meet the team</c>! <b>Iryna</b> is our UX designer. She <c ua='розробляє екрани застосунку'>designs the app screens</c>. Do you have a question about the design? <c ua='запитай Ірину'>Ask Iryna</c>."),
     ("<b>Andrii</b> is a back-end developer. He <c ua='працює над платіжною системою'>works on the payment system</c>. You <c ua='працюватимеш з ним багато (часто)'>work with him a lot</c>."),
     ("<b>Sofiia</b> <c ua='тестує нові функції'>tests new features</c> and <c ua='знаходить баги (помилки)'>finds bugs</c>. <c ua='Вона керує QA-командою'>She manages the QA team</c> — three people."),
     ("<b>Kateryna</b> <c ua='працює у відділі кадрів (HR)'>works in HR</c>. She <c ua='допомагає новим працівникам'>helps new employees</c> in their first weeks. Questions about your laptop or holidays? Kateryna is your person!"),
     ("We usually have a <c ua='короткий щоденний дзвінок'>short daily call</c> at 10:00. Tomorrow, please <c ua='розкажи нам трохи про себе'>tell us a little about yourself</c>: what you do and what you like about your job.<br>— <i>Oleh, Product Manager</i>"),
     ("<b>Anna:</b> Thank you, Oleh! <c ua='Приємно познайомитися з усіма!'>Nice to meet you, everyone!</c> 😊 See you at the daily call.")]

def text_html(numbered=True, tips=False):
    out = ""
    for i, p in enumerate(P, 1):
        body = p.replace("<c ua=", '<span class="ch" tabindex="0" data-ua=').replace("</c>", "</span>") if tips else re.sub(r"<c ua='[^']*'>(.*?)</c>", lambda m: m.group(1), p)
        out += '<p class="tp">%s%s</p>' % ('<span class="pn">%d</span>' % i if numbered else "", body)
    return '<div class="post"><div class="ph">💬 Slack · #mobile-team · <span style="font-weight:400">Oleh: “Please welcome Anna! 👋”</span></div>%s</div>' % out

AI = ('<div class="card" style="background:#eef4ff;border:1.5px solid #3b7dd8">🤖 <b>А давай зробимо так:</b> спершу напиши <b>свою</b> версію — як вийде, помилки — це нормально. '
      'Якщо потім захочеш перевірити в ChatGPT — супер, тільки <b>залиш обидві</b> одна під одною:<br><i>Моя версія: …<br>Виправлена (ChatGPT): …</i><br>'
      'Тоді я побачу, що саме варто потренувати, і на уроці пояснимо це разом. 💙</div>')
S = []
S.append(("1", '<div class="bsec">Перед читанням</div><p class="ins"><b class="x">1</b>Подумай про свою роботу. Пиши англійською коротко, 1–2 речення.</p>'
          '<p class="ins"><span class="q">a</span>Who do you work with? What do they do?</p>' + ta("b1a", "I work with … He / She …", 44) +
          '<p class="ins"><span class="q">b</span>Who helps you when you have a problem at work?</p>' + ta("b1b", "When I have a problem, I ask …", 44)))
GIST = [("Oleh introduces a new colleague to the team", True), ("Oleh asks the team to book a meeting room", False), ("Oleh writes about a new app for clients", False)]
K["g2_1"] = [GIST[0][0]]; HINT["g2_1"] = "Переглянь ще раз перше речення."
S.append(("2A", '<div class="bsec">Читаємо</div><p class="ins"><b class="x">2</b><b>A</b> Прочитай повідомлення Олега в Slack один раз, не зупиняйся на кожному слові. Про що воно? <span class="ua">Наведи або натисни на підкреслену фразу — побачиш переклад.</span></p>' + text_html(tips=True) +
          '<div class="tf">%s%s</div>' % ("".join('<label class="opt"><input type="radio" name="g2_1" data-k="g2_1" value="%s"> %s</label>' % (o, o) for o, _ in GIST), fb("g2_1")) + ctl("g2", "chkRad")))
TF = [("Anna is a new designer.", "F", 1), ("Iryna designs the app screens.", "T", 2), ("Andrii manages the QA team.", "F", 3),
      ("Sofiia finds bugs.", "T", 4), ("Kateryna helps new employees.", "T", 5), ("The daily call is at 11:00.", "F", 6)]
rows = ""
for i, (t, a, par) in enumerate(TF, 1):
    k = "t2_%d" % i; K[k] = [a]; HINT[k] = "Подивись ще раз на абзац %d." % par
    rows += '<div class="tf"><span class="q">%d. %s</span>%s%s</div>' % (i, t, "".join('<label class="opt" style="display:inline;margin:0 10px 0 0"><input type="radio" name="%s" data-k="%s" value="%s"> %s</label>' % (k, k, v, v) for v in "TF"), fb(k))
S.append(("2B", '<div class="bsec">Читаємо</div><p class="ins"><b>B</b> Прочитай ще раз. Правда (T) чи неправда (F)?</p><details class="ad"><summary>💬 Показати текст</summary>' + text_html() + '</details>' + rows + ctl("t2", "chkRad")))
FIND = [("працює в мобільній команді", "works in the mobile team", 1, ["works in the mobile team", "work in the mobile team"]), ("знайомся з командою", "meet the team", 2, ["meet the team"]),
        ("розробляє екрани застосунку", "designs the app screens", 2, ["designs the app screens", "design the app screens"]), ("тестує нові функції", "tests new features", 4, ["tests new features", "test new features"]),
        ("знаходить баги", "finds bugs", 4, ["finds bugs", "find bugs"]), ("вона керує QA-командою", "she manages the QA team", 4, ["she manages the qa team", "manages the qa team"]),
        ("допомагає новим працівникам", "helps new employees", 5, ["helps new employees", "help new employees"]), ("розкажи нам трохи про себе", "tell us a little about yourself", 6, ["tell us a little about yourself"]),
        ("приємно познайомитися з усіма", "nice to meet you, everyone", 7, ["nice to meet you, everyone", "nice to meet you everyone", "nice to meet you, everyone!"])]
rows = ""
order = list(range(len(FIND))); random.shuffle(order)
for n, i in enumerate(order, 1):
    ua, en, par, acc = FIND[i]; k = "f3_%d" % (i + 1); K[k] = acc; HINT[k] = "Пошукай в абзаці %d." % par
    rows += '<div class="row">%d. 🇺🇦 <b>%s</b><br>%s%s</div>' % (n, ua, inp(k, 330, en.split()[0][0] + "…"), fb(k))
S.append(("3", '<div class="bsec">Фрази з тексту</div><p class="ins"><b class="x">3</b>Знайди ці фрази в тексті і напиши їх англійською — усю фразу повністю.</p>'
          '<details class="ad"><summary>💬 Показати текст</summary>' + text_html() + '</details>' + rows + ctl("f3")))
COL = [("manage", "a team"), ("test", "new features"), ("find", "bugs"), ("design", "the app screens"), ("help", "new employees"), ("visit", "clients"), ("work in", "HR")]
ends = [b for _, b in COL]
rows = ""
for i, (a, b) in enumerate(COL, 1):
    k = "c4_%d" % i; K[k] = [b]; HINT[k] = "Які слова ходять разом? Згадай текст і урок 1.4."
    rows += '<div class="row"><b class="w" style="min-width:150px">%s</b> %s%s</div>' % (a, sel(k, ends, 220), fb(k))
S.append(("4", '<div class="bsec">Слова, які ходять разом</div><p class="ins"><b class="x">4</b>Склади фрази. Спробуй з пам’яті — не підглядай у текст!</p>' + rows + ctl("c4")))
GAPS = [("Anna:", "", " manages the QA team? — Sofiia.", "Who", ["Who"]),
        ("Anna:", "Which team", " Oleh manage? — The mobile team.", "does", ["does"]),
        ("", "Iryna", " in the design team.", "works", ["works"]),
        ("Anna: Nice to meet you, Iryna.", "Iryna:", " 😊", "Nice to meet you, too!", ["Nice to meet you, too!"]),
        ("Andrii:", "", ", Anna? — I’m a project manager.", "What do you do", ["What do you do"]),
        ("", "Kateryna", " new employees in their first weeks.", "helps", ["helps"])]
OPTS = ["Who", "does", "works", "Nice to meet you, too!", "What do you do", "helps"]
rows = ""
for i, (q, a, b, _, acc) in enumerate(GAPS, 1):
    k = "u5_%d" % i; K[k] = acc; HINT[k] = "Прочитай усе речення. Питання про людину (Who…?) — без does; про команду — з does."
    rows += '<div class="row">%s%s %s%s%s</div>' % ('<span class="mutq">%s</span><br>' % q if q else "", a, sel(k, OPTS, 200), b, fb(k))
S.append(("5", '<div class="bsec">Використай фрази</div><p class="ins"><b class="x">5</b>Перший день Анни. Доповни її розмови з командою.</p>' + rows + ctl("u5")))
SK = [("Anna wants to talk about the design:", ["Anna, this is Iryna. She’s our UX designer — ask her about the app screens.", "This is Iryna.", "Iryna is here. She’s very nice."]),
      ("Anna needs a new laptop:", ["Kateryna works in HR. She helps new employees — ask her about your laptop.", "Ask somebody.", "Kateryna. HR."]),
      ("A new tester joins the team:", ["Max, meet Sofiia. She manages the QA team, so you work with her every day.", "Max, Sofiia.", "Sofiia is in the office."])]
rows = ""
for i, (t, opts) in enumerate(SK, 1):
    k = "s6_%d" % i; K[k] = [opts[0]]; HINT[k] = "Добре знайомство: ім’я + роль + чим людина може допомогти."
    rows += '<div class="row"><b>%s</b>%s%s</div>' % (t, "".join('<label class="opt"><input type="radio" name="%s" data-k="%s" value="%s"> “%s”</label>' % (k, k, o, o) for o in opts), fb(k))
S.append(("6", '<div class="bsec">Soft skill · Добре знайомство</div><p class="ins"><b class="x">6</b><b>A</b> Яке знайомство найкорисніше для новенької? Подумай: ім’я, роль, чим людина допоможе.</p>' + rows + ctl("s6", "chkRad") +
          '<p class="ins" style="margin-top:18px"><b>B</b> Чому воно корисне? Обери одне і поясни (можна українською).</p>' + ta("s6b", "Воно корисне, бо …", 56)))
S.append(("7", '<div class="bsec wr">Пишемо · Твоє знайомство</div><p class="ins"><b class="x">7</b>Ти в новій команді. Напиши в Slack англійською, використовуй фрази з тексту.</p>' +
          AI + '<p class="ins"><span class="q">a</span>👋 Tell us a little about yourself: your job, your team, what you do. <span class="ua">Розкажи про себе: робота, команда, що ти робиш.</span></p>' + ta("w7a", "Hi everyone! I’m … I’m a … I work in …", 56) +
          '<p class="ins"><span class="q">b</span>🤝 Introduce one colleague to Anna: name + job + what he / she does + “ask him / her about …”. <span class="ua">Познайом Анну з колегою.</span></p>' + ta("w7b", "Anna, this is … He / She …", 56) +
          '<p class="hint" id="w7n">0 слів</p><button class="btn l" id="w7btn" disabled onclick="model(\'w7m\')">Показати приклад (після 20 слів)</button>'
          '<div class="model" id="w7m">👋 Hi everyone! I’m Maryna. I’m a project manager and I work in the web team. I usually plan the work and I talk to clients.\n🤝 Anna, this is Taras. He’s a front-end developer. He builds new pages for our website. Do you have a question about the website? Ask Taras!</div>'))
S.append(("★8", '<div class="bsec">★ Якщо хочеш більше</div><p class="ins"><b class="x">8</b>Напиши 3 питання для Анни на завтрашній daily call. Використай урок: <i>What do you do? · Which team…? · Who…?</i></p>'
          + ta("x8a", "1. …\n2. …\n3. …", 70) +
          '<div class="card">🎙 Прочитай повідомлення Олега вголос і надішли мені голосове в Telegram.</div>'
          '<div style="margin-top:20px">%s</div>' % (SELF % "Я розумію коротке робоче повідомлення і можу познайомити людей. Наскільки добре в тебе це виходить зараз?")))

JS = r"""document.head.insertAdjacentHTML("beforeend",`<style>
.post{background:#fff;border:1px solid #e1e3e8;border-radius:12px;padding:12px 18px;margin:10px 0;font-size:17px;line-height:1.65}.post .ph{font-weight:600;color:#4d4d4f;margin-bottom:6px}
.tp{margin:8px 0}.pn{display:inline-block;width:22px;height:22px;border-radius:50%;background:#f3f4f6;color:#8a8b8d;font-size:12.5px;text-align:center;line-height:22px;margin-right:8px}
.ch{border-bottom:2px solid #f2a66e;cursor:pointer;position:relative}.ch:hover::after,.ch:focus::after,.ch.on::after{content:attr(data-ua);position:absolute;left:0;bottom:calc(100% + 6px);background:#fff8e6;color:#231f20;border:1px solid #f2b631;border-radius:8px;padding:4px 10px;font-size:14.5px;line-height:1.35;white-space:nowrap;z-index:20;box-shadow:0 4px 12px rgba(0,0,0,.1)}
.card{background:#fff7e0;border:1.5px dashed #f2b631;border-radius:8px;padding:10px 14px;margin:12px 0}.mutq{color:#8a8b8d;font-size:14.5px}
textarea.g{overflow:hidden;resize:vertical}
</style>`);
const HINT=__HINT__;
new MutationObserver(()=>{const h=document.querySelector(".vk-hint");if(h&&!h.dataset.ua){h.dataset.ua=1;h.innerHTML="👆 Натисни на слово — побачиш переклад, приклад і почуєш вимову. Виділи будь-який текст і натисни <b>＋</b>, щоб зберегти."}
 document.querySelectorAll(".vk-plus,.vk-fab").forEach(b=>{if(b.textContent.includes("My vocabulary"))b.textContent=b.textContent.replace("My vocabulary","Мої слова")})}).observe(document.body,{childList:true,subtree:true});
document.addEventListener("click",e=>{const c=e.target.closest(".ch");document.querySelectorAll(".ch.on").forEach(x=>{if(x!==c)x.classList.remove("on")});if(c)c.classList.toggle("on")});
// never show the right answer: only where to look
function fbk(k,ok,txt){const f=$("fb_"+k);if(!f)return;f.className="fb show "+(ok?"ok":"no");f.querySelector(".h").innerHTML=ok?"✓":"✗ "+(HINT[k]||"Спробуй ще раз.")}
document.querySelectorAll("main select.g").forEach(s=>{const o=[...s.options].slice(1);o.sort(()=>Math.random()-.5);o.forEach(x=>s.appendChild(x))});
document.querySelectorAll("main .row,main .tf").forEach(r=>{const L=[...r.querySelectorAll(":scope>label.opt")];if(L.length>2){const f=r.querySelector(".fb");L.sort(()=>Math.random()-.5).forEach(l=>r.insertBefore(l,f))}});
function grow(t){t.style.height="auto";t.style.height=Math.max(t.scrollHeight+2,48)+"px"}
function wc(){const n=["w7a","w7b"].map(k=>(document.querySelector(`.g[data-k="${k}"]`)||{}).value||"").join(" ").trim().match(/\S+/g)||[];$("w7n").textContent=n.length+" слів";$("w7btn").disabled=n.length<20}
document.addEventListener("input",e=>{if(e.target.tagName==="TEXTAREA")grow(e.target);wc()});
window.afterFill=()=>{document.querySelectorAll("textarea.g").forEach(grow);wc()};
(()=>{const b=$("submit");if(!b)return;const orig=b.onclick;let warned=false;
 b.onclick=async()=>{const ks=[...new Set([...document.querySelectorAll("main [data-k]")].map(x=>x.dataset.k))].filter(k=>k!=="q"&&!/^x8/.test(k));
  const empty=ks.filter(k=>{const el=document.querySelector(`[data-k="${k}"]`);return el.type==="radio"?!document.querySelector(`[data-k="${k}"]:checked`):!el.value}).length;
  if(empty&&!warned){warned=true;b.textContent="Без відповіді: "+empty+". Все одно надіслати?";return}
  await orig();b.textContent="Надіслано ✓ · Надіслати ще раз";warned=false}})();
""".replace("__HINT__", json.dumps(HINT, ensure_ascii=False))

html = page("1.4", "Talking about people and roles", "HOMEWORK", "Читаємо повідомлення про нову колегу, вчимо фрази про людей і ролі і вчимося добре знайомити людей.", "BP A2 1.4 Talking about people and roles · Homework (reading)", CODE,
            S, K, VOC, acc="#e8894a", acc2="#fbeadb", dark="#c4642a", grad2="#f2a66e", footer="", extra_js=JS)
UA = [(">Check<", ">Перевірити<"), ("Next step", "Наступний крок"), ("Send to my teacher", "Надіслати вчительці"), ("Well done", "Чудово"),
      ("Vocabulary of this lesson", "Слова цього уроку"), ("click to hide / show", "натисни, щоб сховати / показати"), ("Try again", "Спробуй ще раз"),
      ("Lesson outcome", "Мета"), ("← Contents", "← Мій курс"), ("Self-assessment", "Самооцінка"),
      ("0 = I need more practice, 5 = I know this well.", "0 = треба ще потренуватися, 5 = знаю це добре."), ("Questions for your teacher (optional)", "Питання до вчительки (якщо є)"),
      ("✓ Sent to your teacher. You can still change your answers — they save automatically.", "✓ Надіслано вчительці. Відповіді можна змінювати — вони зберігаються автоматично."),
      ("Teacher’s comment", "Коментар вчительки"), (">HOMEWORK<", ">ДОМАШКА<"), ("Template preview — answers are not sent anywhere.", "Попередній перегляд — відповіді нікуди не надсилаються."),
      ("Saving…", "Зберігаю…"), ('"Saved ✓ "', '"Збережено ✓ "'), ("Not saved online — check your internet. Your answers are kept on this device.", "Не збережено онлайн — перевір інтернет. Відповіді збережені на цьому пристрої."),
      ('"Hi, "+student+"! Your answers save automatically."', '"Привіт, "+student+"! Відповіді зберігаються автоматично."'), ('"Your answers save automatically."', '"Відповіді зберігаються автоматично."'), ("Loading…", "Завантаження…")]
for a, b in UA: html = html.replace(a, b)
open(OUT, "w").write(html); print("ok", OUT, len(html))
