# -*- coding: utf-8 -*-
"""A2 · 1.3 A survey — Homework built around a READING TEXT (rule: every homework = video or text + lesson vocabulary + a soft skill).
Text: a team lead's post about the team survey. Soft skill: giving useful feedback (honest, specific, with an idea).
Lexical approach: chunks are noticed in the text, then remembered, understood, used and created (Bloom).
Checks never show the right answer — only where to look / why.
Usage: python3 build_a2_1-3_hw_reading.py OUT_FILE [STUDENT_CODE]
"""
import sys, json, random, re
from bp_page import page, fb, sel, inp, ta, ctl, SELF
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
random.seed(31)
K, HINT = {}, {}

VOC = [("From the text", ["send out a survey", "fill in a survey", "it takes about 5 minutes", "make … better", "give feedback", "Thank you for your feedback!"]),
       ("Useful feedback", ["be honest", "be specific", "have a problem with …", "suggest an idea", "think of a solution", "what works well"]),
       ("The office", ["book a meeting room", "a quiet room for calls", "the open space", "the kitchen area", "a monitor", "by Friday"])]

P = [("Hi team! 👋 Every three months we <c ua='розсилати коротке опитування'>send out a short survey</c>. <c ua='це займає приблизно 5 хвилин'>It takes about 5 minutes</c>, and it helps us to <c ua='зробити наш офіс і нашу роботу кращими'>make our office and our work better</c>. "
      "Last time, 12 people <c ua='заповнили опитування'>filled in the survey</c>, and we changed three things: we <c ua='забронювали другу переговорну'>booked a second meeting room</c>, we bought new monitors, and we started “No-meeting Fridays”."),
     ("<b>Tip 1: Be honest.</b> It’s OK to say what you don’t like. The survey is anonymous — we don’t see your name."),
     ("<b>Tip 2: Be specific.</b> “The office is bad” doesn’t help us. “I <c ua='маю проблему з шумом'>have a problem with noise</c> in <c ua='опен-спейс, спільний робочий простір'>the open space</c> in the morning” helps a lot!"),
     ("<b>Tip 3: Suggest an idea.</b> When you see a problem, <c ua='придумай рішення'>think of a solution</c>. For example: “We need <c ua='тиха кімната для дзвінків'>a quiet room for calls</c>.”"),
     ("<b>Tip 4: Say thank you, too.</b> Tell us <c ua='що працює добре'>what works well</c>. Maybe you love <c ua='кухня в офісі'>the kitchen area</c> or the free coffee — we want to know!"),
     ("Please fill in the survey <c ua='до п’ятниці (не пізніше)'>by Friday</c>. <c ua='Дякуємо за ваш відгук!'>Thank you for your feedback!</c><br>— <i>Kate, Team Lead</i>")]

def text_html(numbered=True, tips=False):
    out = ""
    for i, p in enumerate(P, 1):
        body = p.replace("<c ua=", '<span class="ch" tabindex="0" data-ua=').replace("</c>", "</span>") if tips else re.sub(r"<c ua='[^']*'>(.*?)</c>", lambda m: m.group(1), p)
        out += '<p class="tp">%s%s</p>' % ('<span class="pn">%d</span>' % i if numbered else "", body)
    return '<div class="post"><div class="ph">📋 Kate · Team news · <span style="font-weight:400">“Your opinion matters: 4 tips for our team survey”</span></div>%s</div>' % out

S = []
# 1 Before you read
S.append(("1", '<div class="bsec">Перед читанням</div><p class="ins"><b class="x">1</b>Подумай про свою роботу. Пиши англійською коротко, 1–2 речення.</p>'
          '<p class="ins"><span class="q">a</span>What do you like in your office or at home when you work?</p>' + ta("b1a", "I like …", 44) +
          '<p class="ins"><span class="q">b</span>What do you want to change?</p>' + ta("b1b", "I want …", 44)))
# 2A gist
GIST = [("how to answer the team survey and give useful feedback", True), ("new rules for meetings in the office", False), ("how to book a meeting room", False)]
K["g2_1"] = [GIST[0][0]]; HINT["g2_1"] = "Переглянь ще раз заголовок і 4 поради."
S.append(("2A", '<div class="bsec">Читаємо</div><p class="ins"><b class="x">2</b><b>A</b> Прочитай пост Kate один раз, не зупиняйся на кожному слові. Про що він? <span class="ua">Наведи або натисни на підкреслену фразу — побачиш переклад.</span></p>' + text_html(tips=True) +
          '<div class="tf">%s%s</div>' % ("".join('<label class="opt"><input type="radio" name="g2_1" data-k="g2_1" value="%s"> %s</label>' % (o, o) for o, _ in GIST), fb("g2_1")) + ctl("g2", "chkRad")))
# 2B T/F
TF = [("The survey is very long.", "F", 1), ("12 people filled in the survey last time.", "T", 1), ("Kate can see your name in the survey.", "F", 2),
      ("“The office is bad” is a useful comment.", "F", 3), ("Kate wants ideas, not only problems.", "T", 4), ("You need to fill in the survey by Monday.", "F", 6)]
rows = ""
for i, (t, a, par) in enumerate(TF, 1):
    k = "t2_%d" % i; K[k] = [a]; HINT[k] = "Подивись ще раз на абзац %d." % par
    rows += '<div class="tf"><span class="q">%d. %s</span>%s%s</div>' % (i, t, "".join('<label class="opt" style="display:inline;margin:0 10px 0 0"><input type="radio" name="%s" data-k="%s" value="%s"> %s</label>' % (k, k, v, v) for v in "TF"), fb(k))
S.append(("2B", '<div class="bsec">Читаємо</div><p class="ins"><b>B</b> Прочитай ще раз. Правда (T) чи неправда (F)?</p><details class="ad"><summary>📋 Показати текст</summary>' + text_html() + '</details>' + rows + ctl("t2", "chkRad")))
# 3 Notice chunks (Remember): UA -> EN, typed, find in the text
FIND = [("заповнити опитування", "fill in the survey", 1, ["fill in the survey", "fill in a survey", "filled in the survey"]), ("це займає приблизно 5 хвилин", "it takes about 5 minutes", 1, ["it takes about 5 minutes"]),
        ("зробити (щось) кращим", "make … better", 1, ["make better", "make our office better", "make our work better", "make our office and our work better", "make … better"]),
        ("будь чесним", "be honest", 2, ["be honest"]), ("будь конкретним", "be specific", 3, ["be specific"]),
        ("мати проблему з шумом", "have a problem with noise", 3, ["have a problem with noise"]), ("запропонувати ідею", "suggest an idea", 4, ["suggest an idea"]),
        ("придумати рішення", "think of a solution", 4, ["think of a solution"]), ("що працює добре", "what works well", 5, ["what works well"])]
rows = ""
order = list(range(len(FIND))); random.shuffle(order)
for n, i in enumerate(order, 1):
    ua, en, par, acc = FIND[i]; k = "f3_%d" % (i + 1); K[k] = acc; HINT[k] = "Пошукай в абзаці %d." % par
    rows += '<div class="row">%d. 🇺🇦 <b>%s</b><br>%s%s</div>' % (n, ua, inp(k, 330, en.split()[0][0] + "…"), fb(k))
S.append(("3", '<div class="bsec">Фрази з тексту</div><p class="ins"><b class="x">3</b>Знайди ці фрази в тексті і напиши їх англійською — усю фразу повністю.</p>'
          '<details class="ad"><summary>📋 Показати текст</summary>' + text_html() + '</details>' + rows + ctl("f3")))
# 4 Understand: collocations (no text visible)
COL = [("fill in", "a survey"), ("give", "feedback"), ("book", "a meeting room"), ("suggest", "an idea"), ("think of", "a solution"), ("have a problem", "with noise"), ("send out", "the agenda")]
ends = [b for _, b in COL]
rows = ""
for i, (a, b) in enumerate(COL, 1):
    k = "c4_%d" % i; K[k] = [b]; HINT[k] = "Які слова ходять разом? Згадай текст і уроки 1.2–1.3."
    rows += '<div class="row"><b class="w" style="min-width:150px">%s</b> %s%s</div>' % (a, sel(k, ends, 220), fb(k))
S.append(("4", '<div class="bsec">Слова, які ходять разом</div><p class="ins"><b class="x">4</b>Склади фрази. Спробуй з пам’яті — не підглядай у текст!</p>' + rows + ctl("c4")))
# 5 Apply: Maryna-like survey answers
GAPS = [("Q: How long is the survey? — A: Not long.", "It takes about", " 5 minutes.", "takes about", ["takes about"]),
        ("Q: What do you want to change?", "I often", " with noise in the morning. 😩", "have a problem", ["have a problem"]),
        ("", "Can I", " an idea? We need a quiet room for calls.", "suggest", ["suggest"]),
        ("Q: What works well?", "I love", " — the coffee is great!", "the kitchen area", ["the kitchen area"]),
        ("", "Our team often can’t", " a meeting room on Mondays.", "book", ["book"]),
        ("Kate:", "Thank you for your", "! We read every comment.", "feedback", ["feedback"])]
OPTS = ["takes about", "have a problem", "suggest", "the kitchen area", "book", "feedback"]
rows = ""
for i, (q, a, b, _, acc) in enumerate(GAPS, 1):
    k = "u5_%d" % i; K[k] = acc; HINT[k] = "Прочитай усе речення. Яка фраза з тексту тут підходить?"
    rows += '<div class="row">%s%s %s%s%s</div>' % ('<span class="mutq">%s</span><br>' % q if q else "", a, sel(k, OPTS, 170), b, fb(k))
S.append(("5", '<div class="bsec">Використай фрази</div><p class="ins"><b class="x">5</b>Ольга з команди дизайнерів заповнює опитування. Доповни її відповіді фразами з тексту.</p>' + rows + ctl("u5")))
# 6 Soft skill: evaluate feedback
SK = [("Comments about meetings:", ["I spend 6 hours a week in meetings. Can we have one day with no meetings?", "Meetings are terrible.", "I don’t like meetings and I don’t like the office."]),
      ("Comments about the office:", ["In the open space it’s very noisy before 11. A quiet room for calls would help.", "The office is bad.", "Noise. Noise. Noise!"]),
      ("Comments about the kitchen:", ["I love the kitchen area — the free coffee is great. Thank you!", "Kitchen OK.", "Why is there no free lunch?"])]
rows = ""
for i, (t, opts) in enumerate(SK, 1):
    k = "s6_%d" % i; K[k] = [opts[0]]; HINT[k] = "Згадай поради Kate: чесно, конкретно, ідея, подяка."
    rows += '<div class="row"><b>%s</b>%s%s</div>' % (t, "".join('<label class="opt"><input type="radio" name="%s" data-k="%s" value="%s"> “%s”</label>' % (k, k, o, o) for o in opts), fb(k))
S.append(("6", '<div class="bsec">Soft skill · Корисний відгук</div><p class="ins"><b class="x">6</b><b>A</b> Який коментар найкорисніший для Kate? Згадай її 4 поради.</p>' + rows + ctl("s6", "chkRad") +
          '<p class="ins" style="margin-top:18px"><b>B</b> Чому він корисний? Обери один і поясни (можна українською).</p>' + ta("s6b", "Він корисний, бо …", 56)))
# 7 Create
S.append(("7", '<div class="bsec wr">Пишемо · Твоє опитування</div><p class="ins"><b class="x">7</b>Тепер заповни опитування про <b>свою</b> роботу. Напиши англійською три коментарі, використовуй фрази з тексту.</p>'
          '<p class="ins"><span class="q">a</span>👍 What works well? <span class="ua">Що працює добре?</span></p>' + ta("w7a", "", 44) +
          '<p class="ins"><span class="q">b</span>🤔 What is a problem for you? Be specific. <span class="ua">Що для тебе проблема? Конкретно.</span></p>' + ta("w7b", "", 44) +
          '<p class="ins"><span class="q">c</span>💡 Suggest an idea. <span class="ua">Запропонуй ідею.</span></p>' + ta("w7c", "", 44) +
          '<p class="hint" id="w7n">0 слів</p><button class="btn l" id="w7btn" disabled onclick="model(\'w7m\')">Показати приклад (після 15 слів)</button>'
          '<div class="model" id="w7m">👍 I love our Slack channel for designers — people answer fast. 🤔 I have a problem with noise in the open space after lunch, so I can’t focus. 💡 Can we book a meeting room for “quiet hours” from 2 to 4 p.m.?</div>'))
# 8 optional ★
S.append(("★8", '<div class="bsec">★ Якщо хочеш більше</div><p class="ins"><b class="x">8</b>Зроби ці коментарі корисними: конкретно + ідея. Пиши англійською.</p>'
          '<p class="ins"><span class="q">a</span>“The meetings are long.”</p>' + ta("x8a", "", 44) + '<p class="ins"><span class="q">b</span>“My laptop is slow.”</p>' + ta("x8b", "", 44) +
          '<div class="card">🎙 Прочитай пост Kate вголос і надішли мені голосове в Telegram.</div>'
          '<div style="margin-top:20px">%s</div>' % (SELF % "Я розумію короткий робочий текст і можу дати корисний відгук. Наскільки добре в тебе це виходить зараз?")))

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
function wc(){const n=["w7a","w7b","w7c"].map(k=>(document.querySelector(`.g[data-k="${k}"]`)||{}).value||"").join(" ").trim().match(/\S+/g)||[];$("w7n").textContent=n.length+" слів";$("w7btn").disabled=n.length<15}
document.addEventListener("input",e=>{if(e.target.tagName==="TEXTAREA")grow(e.target);wc()});
window.afterFill=()=>{document.querySelectorAll("textarea.g").forEach(grow);wc()};
(()=>{const b=$("submit");if(!b)return;const orig=b.onclick;let warned=false;
 b.onclick=async()=>{const ks=[...new Set([...document.querySelectorAll("main [data-k]")].map(x=>x.dataset.k))].filter(k=>k!=="q"&&!/^x8/.test(k));
  const empty=ks.filter(k=>{const el=document.querySelector(`[data-k="${k}"]`);return el.type==="radio"?!document.querySelector(`[data-k="${k}"]:checked`):!el.value}).length;
  if(empty&&!warned){warned=true;b.textContent="Без відповіді: "+empty+". Все одно надіслати?";return}
  await orig();b.textContent="Надіслано ✓ · Надіслати ще раз";warned=false}})();
""".replace("__HINT__", json.dumps(HINT, ensure_ascii=False))

html = page("1.3", "A survey", "HOMEWORK", "Читаємо пост про опитування в команді, вчимо фрази і вчимося давати корисний відгук.", "BP A2 1.3 A survey · Homework (reading)", CODE,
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
