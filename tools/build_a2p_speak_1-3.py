# -*- coding: utf-8 -*-
"""A2+ · 1.3 Small talk — «Speaking practice: choose the better phrase» (after the lesson of 07.12.2026).
Built from lesson_analysis_0712 (patterns: questions without do/does, calques, tone, work vocabulary, country/adjective)
and homework_spec_0712. About 13 minutes, mobile-friendly, one task per screen. No Past Simple as a topic.
Usage: python3 build_a2p_speak_1-3.py OUT_FILE [STUDENT_CODE]
"""
import sys, json, random, html as H
from bp_page import page, fb, sel, inp, ta, ctl, SELF
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
random.seed(1207)
K, HINT, WHY = {}, {}, {}
e = lambda s: H.escape(s, quote=True)

VOC = [("Small talk", ["How did you find …?", "What's the weather like?", "I've got a lot of work", "in three weeks", "I'd recommend + -ing", "How long have you been here?", "for a couple of days"]),
       ("React and finish", ["Me too! / Same here!", "I agree", "I'd better go", "Let's keep in touch", "Catch you later", "It was nice talking to you"]),
       ("Words", ["before / earlier / used to", "spend", "save up", "tell me", "Portuguese / Portugal"])]

def mcq(items, prefix, start=1):
    rows = ""
    for n, (prompt, opts, hint, why) in enumerate(items, start):
        k = "%s_%d" % (prefix, n); K[k] = [opts[0]]; HINT[k] = hint; WHY[k] = why
        rows += '<div class="row"><b>%d.</b> <span class="sit">%s</span>%s%s</div>' % (
            n, prompt, "".join('<label class="opt"><input type="radio" name="%s" data-k="%s" value="%s"> %s</label>' % (k, k, e(o), e(o)) for o in opts), fb(k))
    return rows

def gaps(items, prefix, width=120, ua=False):
    rows = ""
    for n, it in enumerate(items, 1):
        k = "%s_%d" % (prefix, n)
        text, acc, hint, why = it[:4]; K[k] = acc; HINT[k] = hint; WHY[k] = why
        a, b = text.split("___")
        head = '🇺🇦 <b>%s</b><br>' % it[4] if ua else ""
        rows += '<div class="row">%d. %s%s %s %s%s</div>' % (n, head, a, inp(k, width, "…"), b, fb(k))
    return rows

S = []
# ---------- 1A ----------
A1 = [("You are the first two people in the meeting. Start the small talk.",
       ["Hi! I think we're the first ones. How's your day going?", "Hello. We have five minutes for speaking.", "Hello. I'm your accountant manager."],
       "Small talk починається з привітання і легкого питання до людини, а не з опису ситуації чи вашої посади. У якому варіанті є питання?",
       "Привітання + коментар до ситуації + легке питання How's your day going? — готовий старт із phrase bank."),
      ("The client says: “Busy, as always — it's the end of the year. How about you?”",
       ["Me too — I've got a lot of work at the moment. Where are you joining from?", "I have a lot of tasks in my job.", "Fine, thanks."],
       "Згадайте AAA: Answer → Add → Ask back. Який варіант робить усі три кроки? І про загальну завантаженість ми кажемо одним загальним словом, не «задачі».",
       "Me too = відповідь і спільне. I've got a lot of work = Add (work — загальна завантаженість, tasks — конкретні задачі). Where are you joining from? = Ask back."),
      ("The client is in Madrid. Ask about the weather there.",
       ["What's the weather like in Madrid?", "Which weather is in Madrid?", "What weather do you have in Madrid now?"],
       "Про погоду англійською питають готовою фразою-шаблоном. У ній наприкінці є маленьке слово, яке тут означає «який», а не «подобатися».",
       "What's the weather like? = «Яка там погода?». like тут означає «який»."),
      ("The client asks: “Have you ever been to Spain?” You haven't, but you'd like to go.",
       ["No, but I'd really like to. Which city would you recommend?", "No, I haven't been to there.", "No."],
       "Перед here / there слово to не ставимо. А одне «No» обриває розмову: додайте щось і запитайте у відповідь.",
       "No, but I'd really like to = Answer + Add. Which city would you recommend? = Ask back, і людина може розповісти про свою країну."),
      ("Now the others are joining. Finish the small talk politely.",
       ["Oh, I think the others are joining. It was nice talking to you!", "Hello all!", "OK, I must go."],
       "Спочатку ввічливо закінчіть розмову з цією людиною (Finish politely з phrase bank), а вже потім вітайтеся з усіма. І ви нікуди не йдете: зустріч починається.",
       "It was nice talking to you — ввічливе завершення. Після It was nice дієслово завжди з -ing.")]
S.append(("1A", '<div class="bsec">Card 1 · Before an online meeting</div>'
          '<p class="ins"><b class="x">1</b><b>A</b> You and a client are the first to join an online meeting. The others are late. Choose the best thing to say. '
          '<span class="ua">Ви з клієнткою першими зайшли на онлайн-зустріч, інші запізнюються. Оберіть найкращу репліку.</span></p>'
          '<div class="card">An online meeting starts in 5 minutes. You are an accountant. You work with Ukrainian and Portuguese companies. The client is from Madrid.</div>'
          + mcq(A1, "a1") + ctl("a1", "chkRad")))
# ---------- 1B ----------
B1 = [("Start a conversation with the stranger.",
       ["Hi! How did you find the first talk?", "Hi! Are you from the finance conference?", "Hi! What do you mean about the first talk?"],
       "Почніть із того, що у вас обох спільне саме зараз. Питання, відповідь на яке очевидна (ви обидва на конференції), розмову не відкриває. І mean — це «мати на увазі», а не «думати».",
       "How did you find …? = «Як вам …?». Ви обидва щойно слухали доповідь, тож це найкраща спільна тема для старту."),
      ("The stranger says: “To be honest, it was a bit boring.”",
       ["I agree — it was a bit long. But the next talk looks interesting!", "Yes, this conference is very long and very boring.", "Really? I don't think so."],
       "Small talk — про приємне і спільне. Погодьтеся щодо доповіді (не всієї конференції) і додайте щось позитивне. Сперечатися з незнайомою людиною тут теж не варто.",
       "I agree = ви знайшли спільне. A bit пом'якшує критику. Позитив про наступну доповідь не дає розмові згаснути."),
      ("The stranger says: “I'm from Paris.” You want to know how long they have been in Lisbon.",
       ["How long have you been here?", "When are you going to Lisbon?", "How many days you are here?"],
       "Ви питаєте про час від приїзду до цієї хвилини. Для цього є одна готова фраза: запам'ятайте її цілком, як Nice to meet you. When are you going …? — це про майбутню поїздку.",
       "How long have you been here? — готова фраза «Ви давно тут?». Типова відповідь: For a couple of days."),
      ("The stranger says: “It's my first time in Lisbon. Can you recommend a place for dinner?”",
       ["I'd recommend trying the seafood in the old town.", "I have recommendation for you: the old town.", "I recommend you to try the seafood in the old town."],
       "Після recommend одразу йде дієслово з -ing і без you to. А в «I have …» не вистачає маленького слова.",
       "I'd recommend + -ing — м'яка порада (I'd = I would). Те саме, що I'd recommend visiting Lisbon з уроку."),
      ("The coffee break is over. Finish politely.",
       ["I'd better go — the next talk is starting. Let's keep in touch!", "I would better go. Bye.", "I'd better to go. Bye."],
       "У I'd better скорочення I'd означає не would, а інше слово. Після нього дієслово без to.",
       "I'd better = I had better («мені краще …») + дієслово без to. Let's keep in touch — тепле завершення розмови.")]
S.append(("1B", '<div class="bsec">Card 2 · Coffee break at a conference</div>'
          '<p class="ins"><b class="x">1</b><b>B</b> A coffee break at a finance conference in Lisbon. The first talk was very boring. A stranger is standing next to you at the coffee machine. Choose the best thing to say. '
          '<span class="ua">Кава-брейк на фінансовій конференції в Лісабоні. Перша доповідь була дуже нудна. Поруч біля кавомашини стоїть незнайома людина. Оберіть найкращу репліку.</span></p>'
          + mcq(B1, "b1", 6) + ctl("b1", "chkRad")))
# ---------- 2 questions ----------
Q = [("___ your family live in Madrid too?", ["Does"], "does", "your family = it → Does, а головне дієслово без -s (live)."),
     ("___ you have any plans for the New Year holidays?", ["Do"], "do", "you → Do."),
     ("___ your company work with Portuguese clients?", ["Does"], "does", "your company = it → Does, а work без -s."),
     ("Where ___ you joining from?", ["are"], "are", "Далі стоїть joining (-ing) → потрібне are."),
     ("What ___ you think of the conference?", ["do"], "do", "you → do."),
     ("___ you ever been to Lisbon?", ["Have"], "have", "Далі стоїть been → Have: питаємо про досвід."),
     ("How long ___ you been here?", ["have"], "have", "Далі стоїть been → have: питаємо «як довго»."),
     ("___ your colleague speak Portuguese?", ["Does"], "does", "your colleague = she / he → Does, а speak без -s.")]
Q = [(t, a, h, w) for (t, a, h, w) in [(x[0], x[1], "Подивіться на того, хто робить дію. He / she / it, your family, your company, your colleague → один помічник; I / you / we / they → інший. Якщо далі є been — помічник інший. Якщо дієслово з -ing — теж інший.", x[3]) for x in Q]]
S.append(("2", '<div class="bsec">Ask back · Questions</div>'
          '<p class="ins"><b class="x">2</b>Write ONE word to complete each small talk question. <span class="ua">Допишіть ОДНЕ слово, щоб вийшло питання для small talk.</span></p>'
          + gaps(Q, "q2", 100) + ctl("q2")))
# ---------- 3 say it in English ----------
T = [("What do you ___ of the conference?", ["think"], "mean = «мати на увазі». Нам потрібне дієслово «думати».", "What do you think of …? — питаємо думку.", "Що ви думаєте про конференцію?"),
     ("What's the weather ___ in Madrid?", ["like"], "Готова фраза про погоду: маленьке слово в кінці означає «який».", "What's … like? = «Який / яка …?»", "Яка погода в Мадриді?"),
     ("New Year's ___ three weeks.", ["in"], "«Через» (якийсь час від зараз) — не after.", "in + час = через: in three weeks, in five minutes.", "Новий рік через три тижні."),
     ("I've got a lot of ___ at the moment.", ["work"], "Не «задачі» (tasks), а загальне слово про завантаженість.", "a lot of work — загалом зайнята; tasks — конкретні задачі на день.", "У мене зараз багато роботи."),
     ("She doesn't ___ her money.", ["spend"], "pay = платити (комусь, за щось). Нам треба «витрачати».", "spend money / time = витрачати.", "Вона не витрачає свої гроші."),
     ("I'd recommend ___ Lisbon.", ["visiting"], "Після recommend дієслово в одній формі — як після enjoy.", "recommend + -ing: I'd recommend visiting / trying.", "Я б порадила відвідати Лісабон."),
     ("I've been here for a ___ of days.", ["couple"], "Слово «пара» з уроку (пара бананів, пара днів).", "a couple of = 2–3: a couple of days.", "Я тут уже пару днів."),
     ("She ___ me that she keeps her money.", ["tells"], "say не любить «мені» одразу після себе. Інше дієслово, і не забудьте про she.", "tell + людина: She tells me …; say + що: She says that …", "Вона каже мені, що зберігає свої гроші.")]
S.append(("3", '<div class="bsec">Say it in English</div>'
          '<p class="ins"><b class="x">3</b>Read the Ukrainian sentence. Write ONE missing word in English. <span class="ua">Прочитайте речення українською. Допишіть ОДНЕ слово англійською.</span></p>'
          + gaps(T, "s3", 130, ua=True) + ctl("s3")))
# ---------- 4 countries ----------
C = [("___ people say their oranges are the best. <b>(Portugal)</b>", ["Portuguese"], "Країна — одна форма; «який, чий» (люди, апельсини, їжа) — інша.", "Країна — Portugal; «який» — Portuguese."),
     ("They say very sour oranges come from ___. <b>(Spanish)</b>", ["Spain"], "Тут потрібна країна: звідки?", "Країна — Spain; «який» — Spanish."),
     ("I'm from ___, but I live in Portugal now. <b>(Ukrainian)</b>", ["Ukraine"], "Тут потрібна країна: звідки?", "Країна — Ukraine; «який» — Ukrainian."),
     ("Thiago has a Brazilian name, but he's ___. <b>(Italy)</b>", ["Italian"], "Він який? Не країна, а «італійський».", "he's + «який»: he's Italian. Країна — Italy."),
     ("It's warm and sunny — ___ weather! <b>(beauty)</b>", ["beautiful"], "Beauty — це «краса», а перед weather потрібне «який».", "beauty → beautiful (-ful = «повний чогось»).")]
rows = ""
for n, (t, a, h, w) in enumerate(C, 1):
    k = "c4_%d" % n; K[k] = a; HINT[k] = h; WHY[k] = w
    a1, b1 = t.split("___")
    rows += '<div class="row">%d. %s %s %s%s</div>' % (n, a1, inp(k, 150, "…"), b1, fb(k))
S.append(("4", '<div class="bsec">Countries and word forms</div>'
          '<p class="ins"><b class="x">4</b>Change the word in brackets so it fits the sentence. <span class="ua">Змініть слово в дужках, щоб воно підходило до речення.</span></p>' + rows + ctl("c4")))
# ---------- 5 before/earlier/used to ----------
U = [("Have you ever been to Lisbon ___?", "before", "Досвід «до цього моменту» (часто з ever / never).", "before: до цього моменту, досвід."),
     ("I ___ go running, but now I don't have time.", "used to", "Колись робила, а тепер ні (звичка минула) — після цього слова дієслово.", "used to + дієслово: раніше так було, тепер ні."),
     ("You start work at 9? I start ___ — at 8.", "earlier", "Раніше за часом, ніж хтось.", "earlier: раніше за часом."),
     ("I've never tried pastel de nata ___.", "before", "Досвід «до цього моменту» (never).", "before: до цього моменту, досвід."),
     ("My colleague ___ work in Kyiv, but now she works in Lisbon.", "used to", "Колись було, а тепер ні — після цього слова дієслово.", "used to + дієслово: раніше так було, тепер ні."),
     ("Can we start the meeting ten minutes ___ tomorrow?", "earlier", "Раніше за часом, ніж зазвичай.", "earlier: раніше за часом.")]
rows = ""
for n, (t, a, h, w) in enumerate(U, 1):
    k = "u5_%d" % n; K[k] = [a]; HINT[k] = "Українське «раніше» — три різні слова. До цього моменту, досвід → одне. Раніше за часом, ніж хтось → друге. Колись робила, а тепер ні → третє, і після нього дієслово. " + h; WHY[k] = w
    a1, b1 = t.split("___")
    rows += '<div class="row">%d. %s %s %s%s</div>' % (n, a1, sel(k, ["before", "earlier", "used to"], 130), b1, fb(k))
S.append(("5", '<div class="bsec">before · earlier · used to</div>'
          '<p class="ins"><b class="x">5</b>Complete each sentence with <b>before</b>, <b>earlier</b> or <b>used to</b>. <span class="ua">Допишіть before, earlier або used to.</span></p>' + rows + ctl("u5")))
# ---------- ★6 cards 2–9 ----------
CARDS = [("2", "Coffee break at a conference", "A coffee break at a finance conference in Lisbon. The first talk was very boring.<br><b>Talk only about the first talk. Keep it positive. Find one thing in common.</b>"),
         ("3", "Hotel breakfast in Barcelona", "There are no free tables. One person is sitting alone at a table for two."),
         ("4", "A new colleague in the office kitchen", "A new trainee started today. She doesn't know anyone."),
         ("5", "Meeting a client at the airport", "You meet a client at Lisbon airport. He travelled from Kyiv via Warsaw."),
         ("6", "Welcome dinner for new staff", "You arrived 15 minutes late. You sit down next to someone."),
         ("7", "Bumping into a former client", "On Saturday in Cascais you unexpectedly meet a former client."),
         ("8", "After the meeting: ending small talk", "You walk to the lift with a very talkative colleague. You have another meeting in 5 minutes."),
         ("9", "Bridge to 1.4", "Hotel reception in Barcelona. The Wi-Fi in your room doesn't work.")]
rows = ""
for n, t, sit in CARDS:
    rows += '<div class="card"><b>Card %s · %s</b><br>%s%s%s</div>' % (n, t, sit, ta("x6_%sa" % n, "My first line…", 48), ta("x6_%sb" % n, "My question…", 48))
S.append(("★6", '<div class="bsec">★ If you have time</div>'
          '<p class="ins"><b class="x">6</b>Optional. Read the situation cards 2–9. For each card, write your first line and one question you can ask. Start with card 2: we begin with it in our next lesson. '
          '<span class="ua">Необов\'язково. Прочитайте картки 2–9. Для кожної напишіть свою першу фразу і одне питання. Почніть із картки 2: з неї почнемо наступний урок.</span></p>'
          '<p class="ins">📌 <a href="cards.html" target="_blank">Phrase bank and cards</a></p>' + rows))
# ---------- ★7 voice ----------
S.append(("★7", '<div class="bsec">★ Speaking</div>'
          '<p class="ins"><b class="x">7</b>Optional. Card 2 again. Record ONE voice message in Telegram (about 1 minute). Say only your lines, in this order:</p>'
          '<div class="card"><ol style="margin:0;padding-left:20px"><li>Start: ask the stranger about the first talk.</li><li>Agree and keep it positive (a bit …, but …).</li>'
          '<li>Say one thing you have in common.</li><li>Ask how long they have been in Lisbon.</li><li>Finish politely.</li></ol></div>'
          '<p class="ua">Необов\'язково. Знову картка 2. Запишіть ОДНЕ голосове в Telegram (близько 1 хвилини): тільки ваші репліки, по порядку. Не пишіть текст заздалегідь — говоріть, помилки можна.</p>'
          '<p class="hint">No time for a voice message? Tell me, and I will send you three questions from the stranger — you answer each in 15–20 seconds. / Немає часу на голосове? Напишіть, я надішлю три питання незнайомця — відповісте на кожне за 15–20 секунд.</p>'
          '<div style="margin-top:20px">%s</div>' % (SELF % "Я можу почати, підтримати й ввічливо закінчити small talk готовими фразами за моделлю AAA. Наскільки добре в мене це виходить зараз?")))

JS = r"""document.head.insertAdjacentHTML("beforeend",`<style>
.sit{display:block;margin:2px 0 6px;color:#33434d}.row .opt{display:block;margin:6px 0;padding:10px 12px;min-height:44px}
.card{background:#effafa;border:1.5px dashed #3fa9ad;border-radius:8px;padding:10px 14px;margin:12px 0}
textarea.g{overflow:hidden;resize:vertical}
</style>`);
const HINT=__HINT__;const WHY=__WHY__;
function fbk(k,ok,txt){const f=$("fb_"+k);if(!f)return;f.className="fb show "+(ok?"ok":"no");f.querySelector(".h").innerHTML=ok?"✓ "+(WHY[k]||""):"✗ "+(HINT[k]||"Спробуйте ще раз.")}
document.querySelectorAll("main select.g").forEach(s=>{const o=[...s.options].slice(1);o.sort(()=>Math.random()-.5);o.forEach(x=>s.appendChild(x))});
document.querySelectorAll("main .row").forEach(r=>{const L=[...r.querySelectorAll(":scope>label.opt")];if(L.length>2){const f=r.querySelector(".fb");L.sort(()=>Math.random()-.5).forEach(l=>r.insertBefore(l,f))}});
function grow(t){t.style.height="auto";t.style.height=Math.max(t.scrollHeight+2,48)+"px"}
document.addEventListener("input",e=>{if(e.target.tagName==="TEXTAREA")grow(e.target)});
window.afterFill=()=>{document.querySelectorAll("textarea.g").forEach(grow)};
(()=>{const b=$("submit");if(!b)return;const orig=b.onclick;let warned=false;
 b.onclick=async()=>{const ks=[...new Set([...document.querySelectorAll("main [data-k]")].map(x=>x.dataset.k))].filter(k=>k!=="q"&&!/^x6/.test(k));
  const empty=ks.filter(k=>{const el=document.querySelector(`[data-k="${k}"]`);return el.type==="radio"?!document.querySelector(`[data-k="${k}"]:checked`):!el.value}).length;
  if(empty&&!warned){warned=true;b.textContent="Без відповіді: "+empty+". Все одно надіслати?";return}
  await orig();b.textContent="Надіслано ✓ · Надіслати ще раз";warned=false}})();
""".replace("__HINT__", json.dumps(HINT, ensure_ascii=False)).replace("__WHY__", json.dumps(WHY, ensure_ascii=False))

SK = {"a1": "vocabulary", "b1": "vocabulary", "q2": "grammar:Questions", "s3": "vocabulary", "c4": "vocabulary", "u5": "vocabulary"}
html = page("1.3", "Small talk: practice", "HOMEWORK", "Я можу почати, підтримати й ввічливо закінчити small talk готовими фразами.",
            "BP A2+ 1.3 Small talk · Speaking practice: choose the better phrase", CODE,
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
