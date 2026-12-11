# -*- coding: utf-8 -*-
"""A2+ · Grammar · Talking about the future (will / going to / present continuous / present simple).
After the lesson of 11.12.2026 (ENG HUB rules card + «Let's practice» exercise done together in class).
1 rules recap · 2 practice like the class exercise (new sentences) · 3 present simple: timetables and after when
· 4 dialogues (plans 🟢 / events 🩷) · ★5 your week.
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
 '<div class="leg"><span class="pl">🟢 Plans, decisions, arrangements · <i>плани, рішення, домовленості</i></span><span class="evt">🩷 Events and predictions · <i>події, прогнози</i></span></div>'
 '<div class="rules">'
 '<div class="rb"><h4>will</h4><p class="pl"><b>Decision or offer now:</b> <i>Are you hot? I\'ll open the window.</i></p><p class="pl"><b>Promise:</b> <i>I\'ll send it today, I promise.</i></p><p class="evt"><b>Opinion / prediction</b> (I think, I\'m sure, probably): <i>I think it will rain tomorrow.</i></p></div>'
 '<div class="rb"><h4>going to</h4><p class="pl"><b>Plan, decided before:</b> <i>We\'re going to organise a party this weekend.</i></p><p class="evt"><b>Prediction — I can see it now:</b> <i>Look at those clouds! It\'s going to rain.</i></p><p class="m">In speech: <b>gonna</b> = going to</p></div>'
 '<div class="rb"><h4>present continuous</h4><p class="pl"><b>Arrangement</b> — time, place, other people, it\'s in the calendar: <i>We\'re meeting at the coffee shop at 3 pm. I\'m flying to Paris tomorrow.</i></p></div>'
 '<div class="rb"><h4>present simple</h4><p class="pl"><b>Timetable:</b> <i>The train leaves at 6 pm.</i></p><p class="evt"><b>Event after when, as soon as, before, after, until:</b> <i>I\'ll call you when I arrive.</i> (not <s>when I will arrive</s>)</p></div>'
 '<p class="m">📘 Full explanation: <a href="https://villevian.github.io/bp-a2plus/grammar/future.html" target="_blank">Grammar · Talking about the future</a></p>'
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

# ---------- 4 dialogues ----------
G, P_ = "🟢", "🩷"
DLG = [
 ("A", "Planning the week", "Larysa and her colleague Marta, at the office", [
  ("Marta", "Are you free on Thursday afternoon?", []),
  ("Larysa", "No, sorry. I ___ (meet) a client at 3. It's in my calendar.", [(forms("am meeting", "am going to meet"), G, "Час, людина, календар — це не рішення зараз і не прогноз.", "🟢 Домовленість у календарі → I'm meeting.")]),
  ("Marta", "And on Friday?", []),
  ("Larysa", "Friday is fine. Oh, wait — the court hearing ___ (start) at 10.", [(["starts"], G, "Це розклад суду.", "🟢 Розклад → present simple: starts.")]),
  ("Marta", "OK, then I ___ (send) you an invitation for Friday at 2.", [(forms("will send"), G, "Марта вирішує прямо зараз, під час розмови.", "🟢 Рішення в момент розмови → I'll send.")]),
  ("Larysa", "Great. I ___ (call) you as soon as the hearing ___ (finish).", [(forms("will call"), G, "Це обіцянка зараз.", "🟢 Обіцянка → I'll call."), (["finishes"], P_, "Після as soon as — не will. І не забудьте про it.", "🩷 Після as soon as → present simple: finishes.")])]),
 ("B", "An evening at home", "Larysa and her daughter", [
  ("Daughter", "Mum, look at those black clouds! It ___ (rain).", [(forms("is going to rain"), P_, "Look! — є ознаки прямо зараз.", "🩷 Прогноз за ознаками → it's going to rain.")]),
  ("Larysa", "Oh no, the car windows are open! I ___ (go) and close them.", [(forms("will go"), G, "Вирішила щойно, побачивши хмари.", "🟢 Спонтанне рішення → I'll go.")]),
  ("Daughter", "What are your plans for the weekend?", []),
  ("Larysa", "I ___ (clean) the flat on Saturday. I decided this morning.", [(forms("am going to clean"), G, "I decided this morning — рішення вже було раніше.", "🟢 Вирішила раніше → I'm going to clean.")]),
  ("Daughter", "Don't forget: we ___ (have) lunch with Grandma on Sunday at one!", [(forms("are having", "are going to have"), G, "Час, людина, домовилися заздалегідь.", "🟢 Домовленість → we're having.")]),
  ("Larysa", "Of course! I think she ___ (love) the cake.", [(forms("will love"), P_, "I think — це думка, доказів немає.", "🩷 I think + will: прогноз-думка.")])]),
 ("C", "A call with a client", "Larysa and her client, Mr Silva", [
  ("Mr Silva", "Can you prepare the contract by Monday?", []),
  ("Larysa", "Yes, I ___ (prepare) it by Monday, I promise.", [(forms("will prepare"), G, "I promise — що це?", "🟢 Обіцянка → I'll prepare.")]),
  ("Mr Silva", "Do you think the court ___ (accept) our documents?", [(forms("will accept"), P_, "Do you think — питаємо думку про майбутнє.", "🩷 Думка-прогноз → will accept.")]),
  ("Larysa", "I'm sure it ___ (accept) them. Everything is correct.", [(forms("will accept"), P_, "I'm sure — впевненість, думка.", "🩷 I'm sure + will.")]),
  ("Mr Silva", "Good. Please call me when you ___ (get) the decision.", [(["get"], P_, "Після when — не will.", "🩷 Після when → present simple: get.")]),
  ("Larysa", "Of course. And just so you know: I ___ (not / take) any new cases this month — I've already decided.", [(forms("am not going to take"), G, "I've already decided — рішення вже прийняте. Не забудьте am.", "🟢 Вирішила раніше → I'm not going to take.")])]),
 ("D", "Saying no", "Larysa and her friend Ana", [
  ("Ana", "We ___ (go) to a party tonight — the table is booked. Come with us!", [(forms("are going"), G, "Столик заброньовано — домовленість.", "🟢 Домовленість → we're going.")]),
  ("Larysa", "A party all night? No, I ___ (not / do) that. I need sleep.", [(forms("am not doing", "am not going to do", "will not do"), G, "Як на уроці: «я цього не робитиму, не розраховуй».", "🟢 Відмова від плану → I'm not doing that (як на уроці). Також можна I'm not going to do / I won't do.")]),
  ("Ana", "OK… Will you come next time?", []),
  ("Larysa", "Maybe. I ___ (tell) you on Friday.", [(forms("will tell"), G, "Вирішує й обіцяє зараз.", "🟢 Обіцянка / рішення зараз → I'll tell.")]),
  ("Ana", "Shall we have coffee tomorrow instead?", []),
  ("Larysa", "Good idea! I ___ (finish) work at 5 every day, so let's meet at 5:30.", [(["finish"], G, "every day — це розклад, рутина.", "🟢 Розклад, рутина → present simple: finish.")])])]
rows = ""; n = 0
for letter, title, who, lines in DLG:
    body = ""
    for sp, text, gaps in lines:
        parts = text.split("___"); html_line = parts[0]
        for gi, (acc, cat, h, w) in enumerate(gaps):
            n += 1; k = "d4_%d" % n
            K[k] = with_subj(parts[gi] + "___", acc)
            HINT[k] = h; WHY[k] = w
            html_line += inp(k, 170, "…") + parts[gi + 1]
        fbs = "".join(fb("d4_%d" % (n - len(gaps) + j + 1)) for j in range(len(gaps)))
        body += '<div class="dl%s"><b class="sp">%s</b><span>%s</span>%s</div>' % (" me" if sp == "Larysa" else "", e(sp), html_line, fbs)
    rows += '<div class="dlg"><div class="dh"><b>Dialogue %s · %s</b> <span>%s</span></div>%s</div>' % (letter, title, e(who), body)
S.append(("4", '<div class="bsec">Future in real conversations</div>'
 '<p class="ins"><b class="x">4</b>Read the dialogues. Write the verb in the right future form. After checking, read each dialogue aloud — you are Larysa. '
 '<span class="ua">Прочитайте діалоги й напишіть дієслово в потрібній формі майбутнього. Після перевірки прочитайте кожен діалог уголос — ви Лариса. 🟢 — план чи рішення, 🩷 — подія чи прогноз: так буде в поясненні після перевірки.</span></p>'
 + rows + ctl("d4")))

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
.rb{background:#fff;border:1px solid #dfe8e8;border-radius:14px;padding:10px 14px}.rb p.pl,.rb p.evt{border-radius:8px;padding:6px 9px}.pl{background:#dff6ee}.evt{background:#fde8f1}.leg{display:flex;gap:8px;flex-wrap:wrap;margin:8px 0}.leg span{border-radius:10px;padding:6px 12px;font-weight:600;font-size:15px}.rb h4{margin:0 0 4px;font-size:20px;color:#2b8185;text-transform:uppercase}.rb p{margin:4px 0}.rb .m{color:#4d5a62;font-size:14.5px}
.card{background:#effafa;border:1.5px dashed #3fa9ad;border-radius:8px;padding:10px 14px;margin:12px 0}
.dlg{background:#fff;border:1px solid #dfe8e8;border-radius:14px;padding:10px 14px;margin:14px 0}.dh{margin-bottom:6px}.dh span{color:#6b7780;font-size:14px}.dl{margin:8px 0;padding:8px 10px;border-radius:12px;background:#f6f8f8}.dl.me{background:#eef8f8}.sp{display:block;font-size:13px;color:#2b8185}.film{background:#fff;border:1px solid #dfe8e8;border-radius:14px;padding:12px 16px;margin:12px 0}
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

SK = {"p2": "grammar:Future forms", "t3": "grammar:Future forms", "d4": "grammar:Future forms"}
html = page("G", "Talking about the future", "GRAMMAR", "Я розумію, коли кажу will, going to, present continuous або present simple про майбутнє, і впізнаю це в живих діалогах.",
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
