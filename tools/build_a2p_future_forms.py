# -*- coding: utf-8 -*-
"""A2+ · Grammar · Talking about the future (will / going to / present continuous / present simple).
After the lesson of 11.12.2026 (ENG HUB rules card + «Let's practice» exercise done together in class).
1 rules recap · 2 practice like the class exercise (new sentences) · 3 present simple: timetables and after when
· 4 future in films and series (real lines) · 5 why? · ★6 your week.
Usage: python3 build_a2p_future_forms.py OUT_FILE [STUDENT_CODE]
"""
import sys, json, html as H
from bp_page import page, fb, sel, inp, ta, ctl, SELF
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
K, HINT, WHY = {}, {}, {}
e = lambda s: H.escape(s, quote=True)

def forms(*xs):
    """accepted answers incl. contractions: 'will be' -> also "'ll be"; 'are going to' -> "'re going to"."""
    out = set()
    for x in xs:
        out.add(x)
        for full, short in [("will ", "'ll "), ("are ", "'re "), ("am ", "'m "), ("is ", "'s "), ("will not ", "won't ")]:
            if x.startswith(full): out.add(short + x[len(full):])
    out |= {y.replace("going to", "gonna") for y in out}
    return sorted(out)

def with_subj(text, acc):
    """also accept the answer typed together with the subject before the gap: 'I'll be', 'we're having'."""
    words = text.split("___")[0].strip().split()
    if not words: return acc
    sj = words[-1].lower(); out = set(acc)
    for a in acc:
        out.add(sj + (a if a.startswith("'") else " " + a))
    return sorted(out)

R = {"dec": "will · рішення зараз / пропозиція",
     "prom": "will · обіцянка",
     "pred": "will · думка, прогноз (I think, I'm sure)",
     "plan": "going to · план, намір (вирішили раніше)",
     "evid": "going to · бачу ознаки зараз",
     "arr": "present continuous · домовленість, є в календарі",
     "tt": "present simple · розклад або після when / before / until"}

VOC = [("will", ["I'll … (decision now)", "I'll … (promise / offer)", "I think … will", "I'm sure … will", "won't = will not"]),
       ("going to", ["I'm going to … (plan)", "Look! It's going to … (evidence)", "gonna = going to (speech)"]),
       ("Present", ["I'm meeting … at 10 (arrangement)", "The train leaves at 6 (timetable)", "I'll call you when I arrive"])]

S = []
# ---------- 1 rules ----------
S.append(("1", '<div class="bsec">Let\'s talk about the future</div>'
 '<p class="ins"><b class="x">1</b>Read the rules from our lesson. <span class="ua">Прочитайте правила з уроку. Наступні вправи — саме на них.</span></p>'
 '<div class="rules">'
 '<div class="rb"><h4>will</h4><p><b>Decision or offer now:</b> <i>Are you hot? I\'ll open the window.</i></p><p><b>Promise:</b> <i>I\'ll send it today, I promise.</i></p><p><b>Opinion / prediction</b> (I think, I\'m sure, probably): <i>I think it will rain tomorrow.</i></p></div>'
 '<div class="rb"><h4>going to</h4><p><b>Plan, decided before:</b> <i>We\'re going to organise a party this weekend.</i></p><p><b>Prediction — I can see it now:</b> <i>Look at those clouds! It\'s going to rain.</i></p><p class="m">In speech: <b>gonna</b> = going to</p></div>'
 '<div class="rb"><h4>present continuous</h4><p><b>Arrangement</b> — time, place, other people, it\'s in the calendar: <i>We\'re meeting at the coffee shop at 3 pm. I\'m flying to Paris tomorrow.</i></p></div>'
 '<div class="rb"><h4>present simple</h4><p><b>Timetable:</b> <i>The train leaves at 6 pm.</i></p><p><b>After when, as soon as, before, after, until:</b> <i>I\'ll call you when I arrive.</i> (not <s>when I will arrive</s>)</p></div>'
 '</div>'
 '<div class="card">🔑 <b>Signal words</b> · <span class="ua">слова-підказки</span>: <i>I think / I\'m sure / probably</i> → will · <i>Look! / Listen!</i> → going to · <i>has decided / already discussed / booked</i> → going to або present continuous · <i>I promise / OK, …</i> → will</div>'))

# ---------- 2 practice like the class exercise ----------
P = [("I think the meeting ___ (be) short today.", forms("will be"), "I think = моя думка, а не те, що я бачу.", "I think + will: прогноз-думка."),
     ("Look at the traffic! We ___ (be) late for the conference.", forms("are going to be"), "Look! — ви бачите ознаки прямо зараз.", "Look! + going to: прогноз, бо бачимо ознаки (пробка)."),
     ("You look busy. I ___ (answer) the phone for you.", forms("will answer"), "Ви вирішили допомогти щойно, у момент розмови.", "Пропозиція, вирішена зараз → I'll."),
     ("Maria has decided she ___ (learn) Portuguese next year.", forms("is going to learn"), "has decided — рішення вже прийняте раніше.", "Вирішила раніше → going to (план)."),
     ("I ___ (send) you the report by Friday, I promise.", forms("will send"), "I promise — що це?", "Обіцянка → will."),
     ("We ___ (have) a team dinner on Friday — we booked a table yesterday.", forms("are going to have", "are having"), "Столик уже заброньовано — це план або домовленість, не рішення зараз.", "Заброньовано → are having (домовленість) або are going to have (план). Обидва правильні."),
     ("My daughter got 100 euros for her birthday. She ___ (buy) presents for the family with it.", forms("is going to buy"), "Вона вже вирішила, на що витратить гроші.", "Намір, вирішений раніше → going to."),
     ("I'm sure the client ___ (like) your presentation.", forms("will like"), "I'm sure — це впевненість, думка.", "I'm sure + will: прогноз-думка."),
     ("He didn't sleep last night. Look at him! He ___ (fall) asleep in the meeting.", forms("is going to fall"), "Look at him! — бачимо ознаки зараз.", "Бачимо ознаки (втомлений) → going to."),
     ("They ___ (move) to a new office next month; they've already signed the contract.", forms("are going to move", "are moving"), "Контракт уже підписано — це не спонтанне рішення.", "Підписано → are moving (домовленість) або are going to move (план)."),
     ("It's so dark in here! I ___ (turn) on the light.", forms("will turn"), "Вирішили щойно, побачивши темряву.", "Рішення в момент розмови → I'll."),
     ("Wait, I ___ (call) the hotel and ask about a room for you.", forms("will call"), "Wait — рішення приходить зараз.", "Спонтанне рішення / пропозиція → I'll."),
     ("I ___ (meet) a new client at 10 tomorrow — it's in my calendar.", forms("am meeting", "am going to meet"), "Є час і людина, і це вже в календарі.", "Домовленість у календарі → I'm meeting (найприродніше)."),
     ("Look at that glass on the edge of the table! It ___ (fall)!", forms("is going to fall"), "Look! — ви бачите, що станеться.", "Бачимо ознаки → going to."),
     ("I think AI ___ (change) the way accountants work.", forms("will change"), "I think — це ваша думка про майбутнє.", "I think + will: прогноз-думка.")]
rows = ""
for n, (t, acc, h, w) in enumerate(P, 1):
    k = "p2_%d" % n; K[k] = with_subj(t, acc); HINT[k] = h; WHY[k] = w
    a, b = t.split("___")
    rows += '<div class="row">%d. %s %s %s%s</div>' % (n, a, inp(k, 190, "…"), b, fb(k))
S.append(("2", '<div class="bsec">Practice · will or going to?</div>'
 '<p class="ins"><b class="x">2</b>Fill in the blanks with the correct form of the verb in brackets. Use <b>will</b> or <b>going to</b> (sometimes the present continuous is possible too). '
 '<span class="ua">Як у вправі на уроці, але нові речення. Можна писати скорочено: I\'ll, we\'re going to.</span></p>' + rows + ctl("p2")))

# ---------- 3 present simple ----------
T = [("My flight ___ (leave) at 7:15 tomorrow morning.", ["leaves"], "Це розклад рейсів.", "Розклад → present simple: leaves."),
     ("The conference ___ (start) at 9:30 on Monday.", ["starts"], "Це програма конференції — розклад.", "Розклад, програма → starts."),
     ("I'll call you when I ___ (arrive) in Lisbon.", ["arrive"], "Після when — не will.", "Після when → present simple: when I arrive."),
     ("Let's wait until the client ___ (send) the documents.", ["sends"], "Після until — не will. І не забудьте про he / she / it.", "Після until → present simple: sends."),
     ("As soon as I ___ (finish) the report, I'll email it to you.", ["finish"], "Після as soon as — не will.", "Після as soon as → present simple: finish."),
     ("Before you ___ (go) home, please check your emails.", ["go"], "Після before — не will.", "Після before → present simple: go.")]
rows = ""
for n, (t, acc, h, w) in enumerate(T, 1):
    k = "t3_%d" % n; K[k] = acc; HINT[k] = h; WHY[k] = w
    a, b = t.split("___")
    rows += '<div class="row">%d. %s %s %s%s</div>' % (n, a, inp(k, 120, "…"), b, fb(k))
S.append(("3", '<div class="bsec">Present simple for the future</div>'
 '<p class="ins"><b class="x">3</b>Timetables, and after <b>when, as soon as, before, until</b>. Write ONE word. '
 '<span class="ua">Розклад і речення після when / before / until — тут майбутнє, але без will.</span></p>' + rows + ctl("t3")))

# ---------- 4 films ----------
F = [("The Terminator", "1984", "film", "The Terminator can't get into the police station. Before he leaves, he tells the officer:", "I ___ (be) back.", forms("will be"), "prom", "I'll be back."),
     ("Jaws", "1975", "film", "Chief Brody sees the giant shark for the first time. He walks back to the captain and says:", "You ___ (need) a bigger boat.", forms("are going to need"), "evid", "You're gonna need a bigger boat."),
     ("The Godfather", "1972", "film", "Don Corleone already has a plan to help his godson. He says:", "I ___ (make) him an offer he can't refuse.", forms("am going to make"), "plan", "I'm gonna make him an offer he can't refuse."),
     ("When Harry Met Sally…", "1989", "film", "In a café, a woman watches Sally at the next table. The waiter comes, and she decides:", "I ___ (have) what she's having.", forms("will have"), "dec", "I'll have what she's having."),
     ("The Lord of the Rings: The Fellowship of the Ring", "2001", "film", "Everybody at the meeting is arguing. Suddenly Frodo stands up and decides:", "I ___ (take) the Ring to Mordor.", forms("will take"), "dec", "I will take the Ring to Mordor."),
     ("Titanic", "1997", "film", "In the cold water, Rose holds Jack's hand and promises:", "I ___ (never / let) go, Jack.", forms("will never let"), "prom", "I'll never let go, Jack."),
     ("Star Wars: The Empire Strikes Back", "1980", "film", "Darth Vader asks Luke to join him. Luke answers immediately:", "I ___ (never / join) you!", forms("will never join"), "dec", "I'll never join you!"),
     ("E.T. the Extra-Terrestrial", "1982", "film", "E.T. is going home. He touches Elliott's head and promises:", "I ___ (be) right here.", forms("will be"), "prom", "I'll be right here."),
     ("Mean Girls", "2004", "film", "The popular girls stop their car next to Cady. They already have plans for the afternoon:", "Get in, loser. We ___ (go) shopping.", forms("are going"), "arr", "Get in, loser. We're going shopping."),
     ("The Hobbit: An Unexpected Journey", "2012", "film", "Bilbo has signed the contract. He runs out of his house and shouts to his neighbours:", "I ___ (go) on an adventure!", forms("am going"), "arr", "I'm going on an adventure!"),
     ("Back to the Future", "1985", "film", "Doc explains how his time machine works:", "When this car ___ (hit) 88 miles per hour… (the rest of the line is not for class 🙂)", ["hits"], "tt", "When this baby hits 88 miles per hour… («baby» = his car)"),
     ("Back to the Future", "1985", "film", "At the end of the film, Marty says they need a road to fly. Doc answers:", "Roads? Where we ___ (go), we don't need roads.", forms("are going"), "arr", "Roads? Where we're going, we don't need roads."),
     ("Casablanca", "1942", "film", "Rick says goodbye to Ilsa at the airport. They will not be together, but he believes:", "We ___ (always / have) Paris.", forms("will always have"), "pred", "We'll always have Paris."),
     ("Game of Thrones", "2011–2019", "series", "The motto of the Stark family. Everyone in the North knows that the cold, dangerous season is near — they can feel it:", "Winter ___ (come).", forms("is coming"), "evid", "Winter is coming.")]
rows = ""
OPTS = list(R.values())
for n, (title, yr, kind, ctx, line, acc, rule, real) in enumerate(F, 1):
    k = "f4_%d" % n; kw = "w5_%d" % n
    K[k] = with_subj(line, acc); K[kw] = [R[rule]]
    HINT[k] = "Прочитайте ситуацію ще раз: це рішення зараз, обіцянка, план, ознаки чи домовленість? Подивіться правила в кроці 1."
    WHY[k] = "У фільмі: «%s»" % e(real)
    HINT[kw] = "Що відбувається в ситуації? Людина вирішує зараз, обіцяє, має план, бачить ознаки чи вже домовилася?"
    WHY[kw] = "✓"
    parts = line.split("___")
    gap = parts[0] + inp(k, 170, "…") + parts[1]
    q = "%s %s" % (title, yr)
    rows += ('<div class="film"><div class="ft">🎬 <b>%s</b> <span class="yr">(%s, %s)</span> <a class="yt" href="https://www.youtube.com/results?search_query=%s" target="_blank">▶ find the scene</a></div>'
             '<p class="ctx">%s</p><p class="line">%d. “%s”</p>%s'
             '<p class="why">Why? %s</p>%s</div>') % (e(title), kind, yr, e((q + " " + real.split("…")[0]).replace(" ", "+")), e(ctx), n, gap, fb(k), sel(kw, OPTS, 330), fb(kw))
S.append(("4", '<div class="bsec">The future in films and series</div>'
 '<p class="ins"><b class="x">4</b>These are real lines from famous films and one series. Read the situation, write the verb in the right future form, then choose <b>why</b>. '
 '<span class="ua">Це справжні фрази з відомих фільмів і серіалу. Прочитайте ситуацію, напишіть дієслово в потрібній формі майбутнього і оберіть, чому саме так. Після перевірки побачите, як звучить фраза у фільмі. Сцену можна знайти на YouTube.</span></p>'
 '<div class="card">🗣 In films people often say <b>gonna</b> = going to: <i>You\'re gonna need a bigger boat.</i> In the exercise you can write <b>going to</b> or <b>gonna</b>.</div>'
 + rows + ctl("f4") + '<div style="margin-top:8px">' + ctl("w5") + '</div>'))

# ---------- ★5 your week ----------
S.append(("★5", '<div class="bsec">★ Your week</div>'
 '<p class="ins"><b class="x">5</b>Optional. Write about YOUR next week — one sentence for each. '
 '<span class="ua">Необов\'язково. Напишіть про свій наступний тиждень — по одному реченню.</span></p>'
 '<p class="ins"><span class="q">a</span>A plan (going to)</p>' + ta("x5a", "Next week I'm going to …", 44) +
 '<p class="ins"><span class="q">b</span>An arrangement in your calendar (present continuous)</p>' + ta("x5b", "On Tuesday I'm …", 44) +
 '<p class="ins"><span class="q">c</span>A timetable (present simple)</p>' + ta("x5c", "", 44) +
 '<p class="ins"><span class="q">d</span>A promise or an offer to someone (will)</p>' + ta("x5d", "", 44) +
 '<p class="ins"><span class="q">e</span>A prediction: what do you think will happen? (I think … will)</p>' + ta("x5e", "", 44) +
 '<div style="margin-top:20px">%s</div>' % (SELF % "Я розумію, коли вживати will, going to, present continuous і present simple для майбутнього. Наскільки впевнено я це вживаю?")))

JS = r"""document.head.insertAdjacentHTML("beforeend",`<style>
.rules{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:10px 0}@media(max-width:640px){.rules{grid-template-columns:1fr}}
.rb{background:#e6f4f4;border-radius:14px;padding:10px 14px}.rb h4{margin:0 0 4px;font-size:20px;color:#2b8185;text-transform:uppercase}.rb p{margin:4px 0}.rb .m{color:#4d5a62;font-size:14.5px}
.card{background:#effafa;border:1.5px dashed #3fa9ad;border-radius:8px;padding:10px 14px;margin:12px 0}
.film{background:#fff;border:1px solid #dfe8e8;border-radius:14px;padding:12px 16px;margin:12px 0}
.ft{font-size:16.5px}.yr{color:#6b7780;font-size:14px}.yt{float:right;font-size:13.5px;color:#2b8185;text-decoration:none;border:1px solid #3fa9ad;border-radius:999px;padding:3px 10px}
.ctx{margin:6px 0;color:#33434d}.line{margin:6px 0;font-size:18px}.why{margin:10px 0 4px;font-size:14.5px;color:#2b8185;font-weight:600}
select.g{max-width:100%}textarea.g{overflow:hidden;resize:vertical}
</style>`);
const HINT=__HINT__;const WHY=__WHY__;
function fbk(k,ok,txt){const f=$("fb_"+k);if(!f)return;f.className="fb show "+(ok?"ok":"no");f.querySelector(".h").innerHTML=ok?"✓ "+(WHY[k]&&WHY[k]!=="✓"?WHY[k]:""):"✗ "+(HINT[k]||"Спробуйте ще раз.")}
document.querySelectorAll("main select.g").forEach(s=>{const o=[...s.options].slice(1);o.sort(()=>Math.random()-.5);o.forEach(x=>s.appendChild(x))});
function grow(t){t.style.height="auto";t.style.height=Math.max(t.scrollHeight+2,44)+"px"}
document.addEventListener("input",e=>{if(e.target.tagName==="TEXTAREA")grow(e.target)});
window.afterFill=()=>{document.querySelectorAll("textarea.g").forEach(grow)};
(()=>{const b=$("submit");if(!b)return;const orig=b.onclick;let warned=false;
 b.onclick=async()=>{const ks=[...new Set([...document.querySelectorAll("main [data-k]")].map(x=>x.dataset.k))].filter(k=>k!=="q"&&!/^x5/.test(k));
  const empty=ks.filter(k=>{const el=document.querySelector(`[data-k="${k}"]`);return !el.value}).length;
  if(empty&&!warned){warned=true;b.textContent="Без відповіді: "+empty+". Все одно надіслати?";return}
  await orig();b.textContent="Надіслано ✓ · Надіслати ще раз";warned=false}})();
""".replace("__HINT__", json.dumps(HINT, ensure_ascii=False)).replace("__WHY__", json.dumps(WHY, ensure_ascii=False))

SK = {"p2": "grammar:Future forms", "t3": "grammar:Future forms", "f4": "grammar:Future forms", "w5": "grammar:Future forms"}
html = page("G", "Talking about the future", "GRAMMAR", "Я розумію, коли кажу will, going to, present continuous або present simple про майбутнє, і чую це в живій мові.",
            "BP A2+ Grammar · Future forms (will / going to)", CODE, S, K, VOC, acc="#3fa9ad", acc2="#e6f4f4", dark="#2b8185", grad2="#5cc1c4", footer="", extra_js=JS, skills=SK)
UA = [(">Check<", ">Перевірити<"), ("Next step", "Наступний крок"), ("Send to my teacher", "Надіслати вчительці"), ("Well done", "Чудово"),
      ("Vocabulary of this lesson", "Головне з теми"), ("click to hide / show", "натисніть, щоб сховати / показати"), ("Try again", "Спробуйте ще раз"),
      ("Lesson outcome", "Мета"), ("Self-assessment", "Самооцінка"),
      ("0 = I need more practice, 5 = I know this well.", "0 = треба ще потренуватися, 5 = знаю це добре."), ("Questions for your teacher (optional)", "Питання до вчительки (якщо є)"),
      ("✓ Sent to your teacher. You can still change your answers — they save automatically.", "✓ Надіслано вчительці. Відповіді можна змінювати — вони зберігаються автоматично."),
      ("Teacher’s comment", "Коментар вчительки"), (">GRAMMAR<", ">ГРАМАТИКА<"), ("Template preview — answers are not sent anywhere.", "Попередній перегляд — відповіді нікуди не надсилаються."),
      ("Saving…", "Зберігаю…"), ('"Saved ✓ "', '"Збережено ✓ "'), ("Not saved online — check your internet. Your answers are kept on this device.", "Не збережено онлайн — перевірте інтернет. Відповіді збережені на цьому пристрої."),
      ('"Hi, "+student+"! Your answers save automatically."', '"Вітаю, "+student+"! Відповіді зберігаються автоматично."'), ('"Your answers save automatically."', '"Відповіді зберігаються автоматично."'), ("Loading…", "Завантаження…")]
for a, b in UA: html = html.replace(a, b)
open(OUT, "w").write(html); print("ok", OUT, len(html))
