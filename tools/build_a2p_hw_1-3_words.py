# -*- coding: utf-8 -*-
"""A2+ · 1.3 Small talk — Homework «Building words» around a READING TEXT (rule: text + lesson vocabulary + a soft skill).
Text: “An unexpected week” — a Ukrainian accountant in Lisbon, an unexpected visit, a conference, small talk at the coffee break.
Grammar focus from the lesson of 02.12: prefixes (un-/in-/im-/ir-/dis-), suffixes (-ful/-less, -able, -ly), -ed / -ing adjectives.
Soft skill: small talk with the AAA model (Answer — Add — Ask). Instructions in Ukrainian, polite «ви» (Larysa).
Usage: python3 build_a2p_hw_1-3_words.py OUT_FILE [STUDENT_CODE]
"""
import sys, json, random, re
from bp_page import page, fb, sel, inp, ta, ctl, SELF
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
random.seed(1203)
K, HINT, WHY = {}, {}, {}

VOC = [("From the text", ["be stuck in traffic", "had to", "an unexpected call", "unexpectedly", "advise companies on", "a trainee", "the amount of food", "manage to", "get used to"]),
       ("-ed / -ing", ["tired / tiring", "bored / boring", "confused / confusing", "interested / interesting", "surprised / surprising", "motivated / motivating"]),
       ("Prefixes & suffixes", ["un- / in- / im- / ir- / dis-", "-ful / -less", "-able", "-ly"])]

P = [("Last Tuesday was a very hard day. I <c ua='мала (мусила) закінчити'>had to finish</c> reports for three clients, and in the evening I <c ua='застрягла в пробці'>got stuck in traffic</c> for an hour. It was so tiring! When I got home, I was really tired."),
     ("Then my phone rang. It was my old friend from Kharkiv: “Guess where I am? In Lisbon!” It was a totally <c ua='неочікуваний дзвінок'>unexpected call</c>. She came to Lisbon <c ua='неочікувано'>unexpectedly</c>, for a conference, so I had to change my plans."),
     ("On Wednesday I went to the conference with her. The first talk was boring: the speaker read every word from his slides, and the slides were confusing. I was bored and a bit confused."),
     ("But at the coffee break I met <c ua='стажерку'>a trainee</c> from a consulting firm. They <c ua='консультують компанії щодо'>advise companies on</c> taxes and HR. She asked me: “Where are you from?” I didn’t just say “Ukraine”. I answered, added something and asked a question back: “I’m from Ukraine, but I live in Portugal now. Do you know Ukraine?” She was really interested, and our small talk was interesting and useful."),
     ("At lunch I was surprised by <c ua='кількість їжі'>the amount of food</c> — it was unbelievable! And I <c ua='змогла дістатися додому'>managed to get home</c> before the traffic."),
     ("In the evening my friend said: “Your English is so much better now!” I’m still <c ua='звикаю до'>getting used to</c> small talk in English, and sometimes I feel uncomfortable. But this week was very motivating.")]

def text_html(numbered=True, tips=False):
    out = ""
    for i, p in enumerate(P, 1):
        body = p.replace("<c ua=", '<span class="ch" tabindex="0" data-ua=').replace("</c>", "</span>") if tips else re.sub(r"<c ua='[^']*'>(.*?)</c>", r"\1", p)
        out += '<p class="tp">%s%s</p>' % ('<span class="pn">%d</span>' % i if numbered else "", body)
    return '<div class="post"><div class="ph">✍️ Larysa’s blog · <span style="font-weight:400">“An unexpected week”</span></div>%s</div>' % out

S = []
# 1 Before you read
S.append(("1", '<div class="bsec">Перед читанням</div><p class="ins"><b class="x">1</b>Напишіть англійською 1–2 речення.</p>'
          '<p class="ins"><span class="q">a</span>Have you ever had an unexpected guest or an unexpected call? What happened?</p>' + ta("b1a", "Last year…", 48)))
# 2A gist
GIST = ["a hard week, an unexpected visit and good small talk at a conference", "how to write reports for clients", "the best restaurants in Lisbon"]
K["g2_1"] = [GIST[0]]; HINT["g2_1"] = "Подивіться ще раз на перше речення кожного абзацу."
S.append(("2A", '<div class="bsec">Читаємо</div><p class="ins"><b class="x">2</b><b>A</b> Прочитайте текст один раз, не зупиняйтеся на кожному слові. Про що він? <span class="ua">Наведіть або натисніть на підкреслену фразу — побачите переклад.</span></p>' + text_html(tips=True) +
          '<div class="tf">%s%s</div>' % ("".join('<label class="opt"><input type="radio" name="g2_1" data-k="g2_1" value="%s"> %s</label>' % (o, o) for o in GIST), fb("g2_1")) + ctl("g2", "chkRad")))
# 2B T/F
TF = [("On Tuesday she got stuck in traffic.", "T", 1), ("Her friend told her about the trip a month before.", "F", 2), ("The first talk at the conference was interesting.", "F", 3),
      ("She only said “Ukraine” to the trainee.", "F", 4), ("There wasn’t much food at lunch.", "F", 5), ("She feels comfortable with small talk in English now.", "F", 6)]
rows = ""
for i, (t, a, par) in enumerate(TF, 1):
    k = "t2_%d" % i; K[k] = [a]; HINT[k] = "Подивіться ще раз на абзац %d." % par
    rows += '<div class="tf"><span class="q">%d. %s</span>%s%s</div>' % (i, t, "".join('<label class="opt" style="display:inline;margin:0 10px 0 0"><input type="radio" name="%s" data-k="%s" value="%s"> %s</label>' % (k, k, v, v) for v in "TF"), fb(k))
S.append(("2B", '<div class="bsec">Читаємо</div><p class="ins"><b>B</b> Прочитайте ще раз. Правда (T) чи неправда (F)?</p><details class="ad"><summary>📋 Показати текст</summary>' + text_html() + '</details>' + rows + ctl("t2", "chkRad")))
# 3 Find chunks (Remember)
FIND = [("застрягти в пробці (минулий час)", "got stuck in traffic", 1, ["got stuck in traffic", "got stuck in the traffic"]), ("мусила закінчити", "had to finish", 1, ["had to finish"]),
        ("неочікуваний дзвінок", "an unexpected call", 2, ["an unexpected call", "unexpected call", "a totally unexpected call"]), ("неочікувано", "unexpectedly", 2, ["unexpectedly"]),
        ("консультують компанії щодо", "advise companies on", 4, ["advise companies on"]), ("поставила питання у відповідь", "asked a question back", 4, ["asked a question back"]),
        ("змогла дістатися додому", "managed to get home", 5, ["managed to get home"]), ("звикаю до", "getting used to", 6, ["getting used to", "i'm getting used to", "i am getting used to"])]
rows = ""
order = list(range(len(FIND))); random.shuffle(order)
for n, i in enumerate(order, 1):
    ua, en, par, acc = FIND[i]; k = "f3_%d" % (i + 1); K[k] = acc; HINT[k] = "Пошукайте в абзаці %d." % par
    rows += '<div class="row">%d. 🇺🇦 <b>%s</b><br>%s%s</div>' % (n, ua, inp(k, 330, en[0] + "…"), fb(k))
S.append(("3", '<div class="bsec">Фрази з тексту</div><p class="ins"><b class="x">3</b>Знайдіть ці фрази в тексті й напишіть їх англійською — усю фразу повністю.</p>'
          '<details class="ad"><summary>📋 Показати текст</summary>' + text_html() + '</details>' + rows + ctl("f3")))
# 4 -ed or -ing (Understand / Apply), her life
EDI = [("After a day with three clients’ reports I’m always", "tired", "tiring", "Як ви почуваєтеся? → -ed."),
       ("Waiting for the bus in the rain is so", "boring", "bored", "Яке воно (очікування)? → -ing."),
       ("My daughter was", "disappointed", "disappointing", "Як вона почувалася? → -ed."),
       ("The line at the ice rink was very long. It was", "disappointing", "disappointed", "Яка була ситуація? → -ing."),
       ("The new tax rules are", "confusing", "confused", "Які правила? → -ing."),
       ("I was", "surprised", "surprising", "Як ви почувалися? → -ed."),
       ("She is an", "interesting", "interested", "Яка вона людина? → -ing."),
       ("My teacher’s feedback was really", "motivating", "motivated", "Який був фідбек? → -ing.")]
TAILS = [".", " in the rain.", " — the line was too long.", ".", " — nobody understands them.", " to see my friend in Lisbon.", " person to talk to.", "."]
TAILS = ["", "", " — the line was too long.", "", " — nobody understands them", " to see my friend in Lisbon.", " person to talk to.", ""]
rows = ""
order = list(range(len(EDI))); random.shuffle(order)
for n, i in enumerate(order, 1):
    a, good, bad, h = EDI[i]; k = "e4_%d" % (i + 1); K[k] = [good]; WHY[k] = h; HINT[k] = "Тут про те, як людина почувається, чи про те, яке щось або хтось? Згадайте: -ed — я відчуваю, -ing — воно таке."
    opts = sorted([good, bad])
    rows += '<div class="row">%d. %s %s%s.%s</div>' % (n, a, sel(k, opts, 170), TAILS[i].rstrip(".") if TAILS[i] else "", fb(k))
S.append(("4", '<div class="bsec">-ed чи -ing?</div><p class="ins"><b class="x">4</b>Оберіть правильне слово. <span class="ua">-ed — як я почуваюся; -ing — яке воно (людина, річ, ситуація).</span></p>' + rows + ctl("e4")))
# 5 Opposites with prefixes (Remember/Apply), typed
OPP = [("important", ["unimportant"], "un-"), ("expected", ["unexpected"], "un-"), ("comfortable", ["uncomfortable"], "un-"), ("believable", ["unbelievable"], "un-"),
       ("correct", ["incorrect"], "in-"), ("possible", ["impossible"], "im- (перед p)"), ("responsible", ["irresponsible"], "ir- (перед r)"), ("honest", ["dishonest"], "dis-")]
rows = ""
order = list(range(len(OPP))); random.shuffle(order)
for n, i in enumerate(order, 1):
    w, acc, h = OPP[i]; k = "o5_%d" % (i + 1); K[k] = acc; HINT[k] = "Подивіться на першу літеру слова: перед p — im-, перед r — ir-, деякі слова мають in- або dis-, а найчастіше — un-. Перевірте в Grammar · Prefixes & suffixes."
    rows += '<div class="row">%d. <b class="w" style="min-width:130px;display:inline-block">%s</b> → %s%s</div>' % (n, w, inp(k, 200, "…" + w[:3]), fb(k))
S.append(("5", '<div class="bsec">Префікси «не-»</div><p class="ins"><b class="x">5</b>Напишіть протилежне слово: <b>un- / in- / im- / ir- / dis-</b>. Не знаєте — загляньте в <a href="https://villevian.github.io/bp-a2plus/grammar/word-building.html" target="_blank">Grammar · Prefixes &amp; suffixes</a>.</p>' + rows + ctl("o5")))
# 6 -ful / -less / -able / -ly in context (Apply)
WB = [("This app is really", "useful", ["useful", "useless", "usable"], "Додаток допомагає → сповнений користі."),
      ("Sorry, it was a", "careless", ["careful", "careless", "caring"], "Помилка через неуважність → без уваги."),
      ("My friend came to Lisbon", "unexpectedly", ["unexpected", "unexpectedly", "expected"], "Як вона приїхала? Потрібне слово на -ly."),
      ("The price of the course is", "affordable", ["affordable", "afforded", "unaffordable"], "Ціну можна собі дозволити → -able."),
      ("Please drive", "carefully", ["careful", "carefully", "careless"], "Як їхати? Потрібне слово на -ly."),
      ("He was", "hopeful", ["hopeful", "hopeless", "hoping"], "Він вірив, що все буде добре → сповнений надії.")]
TL = [" — I use it every day.", " mistake: I forgot the attachment.", " for a conference.", ".", " — the roads are wet.", " that the meeting would go well."]
rows = ""
order = list(range(len(WB))); random.shuffle(order)
for n, i in enumerate(order, 1):
    a, good, opts, h = WB[i]; k = "w6_%d" % (i + 1); K[k] = [good]; HINT[k] = h
    rows += '<div class="row">%d. %s %s%s%s</div>' % (n, a, sel(k, opts, 170), TL[i], fb(k))
S.append(("6", '<div class="bsec">-ful · -less · -able · -ly</div><p class="ins"><b class="x">6</b>Оберіть правильну форму слова.</p>' + rows + ctl("w6")))
# 7 Soft skill: AAA (Evaluate)
AAA = [("“Where are you from?”", ["I’m from Ukraine, but I live in Portugal now. Do you know Ukraine?", "Ukraine.", "I’m from Ukraine. Ukraine is a big country, and my city is very old, and the traffic is terrible, and the weather in winter is so bad, and…"]),
       ("“How was your trip?”", ["Tiring! I got stuck in traffic for an hour. How was yours?", "OK.", "Terrible. Everything was terrible. I hate traffic. I hate airports. I never travel again."]),
       ("“What do you do?”", ["I’m an accountant. I help companies with their reports. And what about you?", "Accountant.", "I work a lot. My clients are always late with documents, the tax rules are confusing, nobody understands them…"])]
rows = ""
for i, (q, opts) in enumerate(AAA, 1):
    k = "s7_%d" % i; K[k] = [opts[0]]; HINT[k] = "Згадайте модель AAA: відповісти, додати інформацію, поставити питання у відповідь. Не як Shaun!"
    rows += '<div class="row"><b>%s</b>%s%s</div>' % (q, "".join('<label class="opt"><input type="radio" name="%s" data-k="%s" value="%s"> “%s”</label>' % (k, k, o, o) for o in opts), fb(k))
S.append(("7", '<div class="bsec">Soft skill · Small talk</div><p class="ins"><b class="x">7</b><b>A</b> Яка відповідь найкраща для small talk? <span class="ua">Answer → Add → Ask.</span></p>' + rows + ctl("s7", "chkRad") +
          '<p class="ins" style="margin-top:18px"><b>B</b> Чому інші дві відповіді гірші? Напишіть коротко (можна українською).</p>' + ta("s7b", "Перша гірша, бо …", 52)))
# 8 Create
S.append(("8", '<div class="bsec wr">Пишемо · Ваш small talk</div><p class="ins"><b class="x">8</b>Дайте відповідь на три питання за моделлю AAA. У кожній відповіді вживіть одне слово на <b>-ed</b> або <b>-ing</b> (tired, interesting, surprised…).</p>'
          '<p class="ins"><span class="q">a</span>How was your week?</p>' + ta("w8a", "", 48) +
          '<p class="ins"><span class="q">b</span>What do you do in your free time?</p>' + ta("w8b", "", 48) +
          '<p class="ins"><span class="q">c</span>What do you think about Lisbon?</p>' + ta("w8c", "", 48) +
          '<p class="hint" id="w8n">0 слів</p><button class="btn l" id="w8btn" disabled onclick="model(\'w8m\')">Показати приклад (після 20 слів)</button>'
          '<div class="model" id="w8m">a) It was really tiring — I had three reports to finish. But on Friday I’m relaxing with my family. How was yours?<br>b) I love walking by the ocean. It’s so relaxing! Do you like walking?<br>c) I think it’s a very interesting city, but the hills are tiring! Have you been there?</div>'))
# ★9
S.append(("★9", '<div class="bsec">★ Якщо хочете більше</div><p class="ins"><b class="x">9</b>Сім’я слова. Напишіть по одному реченню про себе з кожним словом.</p>'
          '<div class="fam"><span>interest</span>→<span>interested</span>·<span>interesting</span>·<span>uninteresting</span></div>' + ta("x9a", "I’m interested in …", 48) +
          '<div class="fam"><span>expect</span>→<span>expected</span>·<span>unexpected</span>·<span>unexpectedly</span></div>' + ta("x9b", "", 48) +
          '<div class="card">🎙 Прочитайте текст вголос і надішліть мені голосове в Telegram.</div>'
          '<div style="margin-top:20px">%s</div>' % (SELF % "Я розумію, як працюють un- / -ful / -able / -ly і -ed / -ing, і можу вести small talk за моделлю AAA. Наскільки добре в мене це виходить зараз?")))

JS = r"""document.head.insertAdjacentHTML("beforeend",`<style>
.post{background:#fff;border:1px solid #e1e3e8;border-radius:12px;padding:12px 18px;margin:10px 0;font-size:17px;line-height:1.65}.post .ph{font-weight:600;color:#4d4d4f;margin-bottom:6px}
.tp{margin:8px 0}.pn{display:inline-block;width:22px;height:22px;border-radius:50%;background:#f3f4f6;color:#8a8b8d;font-size:12.5px;text-align:center;line-height:22px;margin-right:8px}
.ch{border-bottom:2px solid #5cc1c4;cursor:pointer;position:relative}.ch:hover::after,.ch:focus::after,.ch.on::after{content:attr(data-ua);position:absolute;left:0;bottom:calc(100% + 6px);background:#effafa;color:#231f20;border:1px solid #3fa9ad;border-radius:8px;padding:4px 10px;font-size:14.5px;line-height:1.35;white-space:nowrap;z-index:20;box-shadow:0 4px 12px rgba(0,0,0,.1)}
.card{background:#effafa;border:1.5px dashed #3fa9ad;border-radius:8px;padding:10px 14px;margin:12px 0}
.fam{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:10px 0 6px}.fam span{background:#e6f4f4;border-radius:6px;padding:2px 9px;font-weight:500}
textarea.g{overflow:hidden;resize:vertical}
</style>`);
const HINT=__HINT__;const WHY=__WHY__;
new MutationObserver(()=>{const h=document.querySelector(".vk-hint");if(h&&!h.dataset.ua){h.dataset.ua=1;h.innerHTML="👆 Натисніть на слово — побачите переклад, приклад і почуєте вимову. Виділіть будь-який текст і натисніть <b>＋</b>, щоб зберегти."}
 document.querySelectorAll(".vk-plus,.vk-fab").forEach(b=>{if(b.textContent.includes("My vocabulary"))b.textContent=b.textContent.replace("My vocabulary","Мої слова")})}).observe(document.body,{childList:true,subtree:true});
document.addEventListener("click",e=>{const c=e.target.closest(".ch");document.querySelectorAll(".ch.on").forEach(x=>{if(x!==c)x.classList.remove("on")});if(c)c.classList.toggle("on")});
function fbk(k,ok,txt){const f=$("fb_"+k);if(!f)return;f.className="fb show "+(ok?"ok":"no");f.querySelector(".h").innerHTML=ok?"✓ "+(WHY[k]||""):"✗ "+(HINT[k]||"Спробуйте ще раз.")}
document.querySelectorAll("main select.g").forEach(s=>{const o=[...s.options].slice(1);o.sort(()=>Math.random()-.5);o.forEach(x=>s.appendChild(x))});
document.querySelectorAll("main .row,main .tf").forEach(r=>{const L=[...r.querySelectorAll(":scope>label.opt")];if(L.length>2){const f=r.querySelector(".fb");L.sort(()=>Math.random()-.5).forEach(l=>r.insertBefore(l,f))}});
function grow(t){t.style.height="auto";t.style.height=Math.max(t.scrollHeight+2,48)+"px"}
function wc(){const n=["w8a","w8b","w8c"].map(k=>(document.querySelector(`.g[data-k="${k}"]`)||{}).value||"").join(" ").trim().match(/\S+/g)||[];$("w8n").textContent=n.length+" слів";$("w8btn").disabled=n.length<20}
document.addEventListener("input",e=>{if(e.target.tagName==="TEXTAREA")grow(e.target);wc()});
window.afterFill=()=>{document.querySelectorAll("textarea.g").forEach(grow);wc()};
(()=>{const b=$("submit");if(!b)return;const orig=b.onclick;let warned=false;
 b.onclick=async()=>{const ks=[...new Set([...document.querySelectorAll("main [data-k]")].map(x=>x.dataset.k))].filter(k=>k!=="q"&&!/^x9/.test(k));
  const empty=ks.filter(k=>{const el=document.querySelector(`[data-k="${k}"]`);return el.type==="radio"?!document.querySelector(`[data-k="${k}"]:checked`):!el.value}).length;
  if(empty&&!warned){warned=true;b.textContent="Без відповіді: "+empty+". Все одно надіслати?";return}
  await orig();b.textContent="Надіслано ✓ · Надіслати ще раз";warned=false}})();
""".replace("__HINT__", json.dumps(HINT, ensure_ascii=False)).replace("__WHY__", json.dumps(WHY, ensure_ascii=False))

SK = {"g2": "reading", "t2": "reading", "f3": "vocabulary", "e4": "grammar:-ed / -ing adjectives", "o5": "grammar:Prefixes & suffixes", "w6": "grammar:Prefixes & suffixes", "s7": "speaking"}
html = page("1.3", "Building words", "HOMEWORK", "Читаємо історію про неочікуваний тиждень, будуємо слова з префіксами й суфіксами і тренуємо small talk за моделлю AAA.", "BP A2+ 1.3 Small talk · Homework: building words", CODE,
            S, K, VOC, acc="#3fa9ad", acc2="#e6f4f4", dark="#2b8185", grad2="#5cc1c4", footer="", extra_js=JS, skills=SK)
UA = [(">Check<", ">Перевірити<"), ("Next step", "Наступний крок"), ("Send to my teacher", "Надіслати вчительці"), ("Well done", "Чудово"),
      ("Vocabulary of this lesson", "Слова цього уроку"), ("click to hide / show", "натисніть, щоб сховати / показати"), ("Try again", "Спробуйте ще раз"),
      ("Lesson outcome", "Мета"), ("Self-assessment", "Самооцінка"),
      ("0 = I need more practice, 5 = I know this well.", "0 = треба ще потренуватися, 5 = знаю це добре."), ("Questions for your teacher (optional)", "Питання до вчительки (якщо є)"),
      ("✓ Sent to your teacher. You can still change your answers — they save automatically.", "✓ Надіслано вчительці. Відповіді можна змінювати — вони зберігаються автоматично."),
      ("Teacher’s comment", "Коментар вчительки"), (">HOMEWORK<", ">ДОМАШКА<"), ("Template preview — answers are not sent anywhere.", "Попередній перегляд — відповіді нікуди не надсилаються."),
      ("Saving…", "Зберігаю…"), ('"Saved ✓ "', '"Збережено ✓ "'), ("Not saved online — check your internet. Your answers are kept on this device.", "Не збережено онлайн — перевірте інтернет. Відповіді збережені на цьому пристрої."),
      ('"Hi, "+student+"! Your answers save automatically."', '"Вітаю, "+student+"! Відповіді зберігаються автоматично."'), ('"Your answers save automatically."', '"Відповіді зберігаються автоматично."'), ("Loading…", "Завантаження…")]
for a, b in UA: html = html.replace(a, b)
open(OUT, "w").write(html); print("ok", OUT, len(html))
