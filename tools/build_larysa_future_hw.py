# -*- coding: utf-8 -*-
"""Larysa · Homework after the 22.12.2026 lesson (Chatterbox): talking about the future.
Lesson: two colours (plans / decisions vs events / predictions), 4 forms (present continuous, going to, will, present simple),
dialogue Alex & Jane, herself / by herself, I promised I would. Homework is short (~30 min), Bloom ascending:
1 Understand (listening, AI Studio audio: Chloe & Ryan) · 2 Analyse (which meaning is it?) · 3 Apply (choose the form)
4 Apply (herself / by herself / alone / single) · 5 Analyse (her own mistakes, why shown in UA + EN) · 6 Create (voice message about plans).
Audio: ../audio/future-hw.mp3 — script in /mnt/project-files/larysa/larysa-hw22-ai-studio-script.txt (made by Vale in AI Studio).
Usage: python3 build_larysa_future_hw.py OUT_FILE [STUDENT_CODE]"""
import sys, json, html as H
from bp_page import page, fb, sel, inp, ta, ctl, SELF
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
K, HINT, WHY = {}, {}, {}
e = lambda s: H.escape(s, quote=True)
EX0 = lambda s: '<div class="row ex0"><span class="z">0</span> %s <span class="done">✓ example</span></div>' % s
BL = lambda lvl, help_: '<div class="bl"><span class="lv">%s</span><span class="hp">Help: %s</span></div>' % (lvl, help_)
RULE = lambda body: '<details class="rl"><summary>📘 Відкрий, подивись правило</summary>%s</details>' % body
VOC = [("Plans and arrangements", ["I'm meeting Sara for lunch on Sunday.", "I'm going to buy presents.", "I'm thinking of going…", "pick up my sister from the airport"]),
       ("Decisions and predictions", ["I'll book the tickets online.", "I promise I'll do it.", "I think it will be…", "It's going to rain / snow."]),
       ("Timetable", ["Her flight arrives at 7 pm.", "I'll text you as soon as I know."]),
       ("New words", ["an amusement park /əˈmjuːzmənt/", "an exhibition /ˌeksɪˈbɪʃn/", "find out", "mainstream", "a decade /ˈdekeɪd/", "an invention", "roller skates", "sci-fi /ˈsaɪ faɪ/"])]
S = []; D7 = []

FORMS_RULE = RULE(
    '<table class="rt"><tr><th>Form</th><th>When</th><th>Example</th></tr>'
    '<tr><td><b>present continuous</b></td><td>arrangement: time, place, other people — it\'s in the calendar<br><span class="ua">домовленість, стоїть у календарі</span></td><td><i>I\'m meeting Sara for lunch on Sunday.</i></td></tr>'
    '<tr><td><b>going to</b></td><td>① intention, decided before<br>② prediction: I see evidence now<br><span class="ua">① намір ② прогноз за ознаками</span></td><td><i>I\'m going to buy presents.</i><br><i>Look at those clouds! It\'s going to rain.</i></td></tr>'
    '<tr><td><b>will</b></td><td>decision now, offer, promise; opinion (I think, I believe, I hope)<br><span class="ua">рішення зараз, пропозиція, обіцянка, думка</span></td><td><i>I\'ll book the tickets.</i> · <i>I think it will be AI.</i></td></tr>'
    '<tr><td><b>present simple</b></td><td>timetable; after <i>when, as soon as, before, after, if</i><br><span class="ua">розклад; після when / as soon as…</span></td><td><i>Her flight arrives at 7 pm.</i> · <i>I\'ll call you when I arrive.</i></td></tr></table>')

# ---------- 1 UNDERSTAND: listening (AI Studio audio)
AUD = ('<div class="msg">📞 Chloe &amp; Ryan · 1:20<br><audio id="aud" controls preload="none" src="../audio/future-hw.mp3" style="width:100%;margin-top:6px"></audio>'
       '<p class="soon" id="soon" style="display:none">🎧 The audio is coming soon. For now, read the text below. <span class="ua">Аудіо скоро з\'явиться — поки прочитайте текст нижче.</span></p></div>')
SCRIPT = [("Ryan", "Hey, Chloe! Busy weekend?"),
          ("Chloe", "Super busy. On Saturday morning I'm meeting my sister at the airport. Her flight arrives at nine, so I need to leave at eight."),
          ("Ryan", "At eight on a Saturday? Ouch."),
          ("Chloe", "I know. And after that I'm going to buy presents. I promised my nephew I would get him roller skates last summer, and I still haven't done it."),
          ("Ryan", "Then you're going to have a crazy day. I think the mall will be full of people."),
          ("Chloe", "Probably. What about you? Any plans?"),
          ("Ryan", "Nothing fixed. I'm thinking of going to the new car exhibition downtown. Electric cars, mostly. I believe they will become really mainstream in the next decade."),
          ("Chloe", "That sounds fun! Wait, is it the one near the amusement park?"),
          ("Ryan", "Yes, that's the one."),
          ("Chloe", "Hmm. My sister loves cars. Maybe we can all go on Sunday?"),
          ("Ryan", "Great idea. I'll book the tickets online tonight, so we don't have to wait in line."),
          ("Chloe", "Perfect. Can you find out what time it opens?"),
          ("Ryan", "Sure. I'll text you as soon as I know."),
          ("Chloe", "Oh, and look at the sky. Those clouds are so dark. It's going to snow tonight."),
          ("Ryan", "Then I'll drive us on Sunday. No walking in the snow."),
          ("Chloe", "Deal. Thanks, Ryan!")]
G1 = [("What is the call mostly about?", ["plans for the weekend", "a problem at work", "a trip abroad"], "plans for the weekend", "Послухайте початок: Busy weekend?"),
      ("Where are they all going on Sunday?", ["to the car exhibition", "to the amusement park", "to the mall"], "to the car exhibition", "Послухайте середину розмови: Maybe we can all go on Sunday?"),
      ("What time does the sister's flight arrive?", ["at nine", "at eight", "at seven"], "at nine", "Her flight arrives at…"),
      ("What does Chloe still have to buy?", ["roller skates", "an umbrella", "tickets"], "roller skates", "Вона пообіцяла племіннику ще влітку."),
      ("Why will Ryan drive on Sunday?", ["because it's going to snow", "because the exhibition is far", "because Chloe asked him"], "because it's going to snow", "Послухайте кінець розмови.")]
rows = ""
for i, (q, opts, a, h) in enumerate(G1, 1):
    k = "l1_%d" % i; K[k] = [a]; HINT[k] = h; WHY[k] = a
    rows += '<div class="row">%d. %s %s%s</div>' % (i, e(q), sel(k, opts, 280), fb(k))
txt = "".join('<p style="margin:4px 0"><b>%s:</b> %s</p>' % (w, e(t)) for w, t in SCRIPT)
S.append(("1", '<div class="bsec">A phone call before the holidays</div>' + BL("1 · Understand", "listen first, then the text")
 + '<p class="ins"><b class="x">1</b>Chloe and Ryan talk about their weekend. ① Listen once to the end and answer 1–2. ② Listen again and answer 3–5. ③ Only then open the text. '
 '<span class="ua">Хлоя і Райан говорять про вихідні. ① Прослухайте до кінця й дайте відповідь на 1–2. ② Прослухайте ще раз — 3–5. ③ Лише потім відкрийте текст.</span></p>'
 + AUD + rows + ctl("l1") + '<details class="txt"><summary>📄 Open the text (after listening)</summary>%s</details>' % txt))

# ---------- 2 ANALYSE: which meaning?
CAT = ["arrangement", "intention", "decision now / promise", "prediction: I see it", "opinion", "timetable"]
N2 = [("I'm meeting my sister at the airport.", "arrangement", "Є час (Saturday morning), місце і людина — домовленість."),
      ("Her flight arrives at nine.", "timetable", "Рейс — це розклад."),
      ("I'm going to buy presents.", "intention", "Вона вирішила раніше, але про час і місце ні з ким не домовлялася."),
      ("I think the mall will be full of people.", "opinion", "I think + will — думка, доказів немає."),
      ("I'll book the tickets online tonight.", "decision now / promise", "Райан вирішив саме зараз, у розмові."),
      ("It's going to snow tonight.", "prediction: I see it", "Вона бачить темні хмари — є докази.")]
rows = EX0("<i>I'll text you as soon as I know.</i> → <b>decision now / promise</b>")
for i, (t, a, h) in enumerate(N2, 1):
    k = "n2_%d" % i; K[k] = [a]; HINT[k] = h; WHY[k] = h
    rows += '<div class="row">%d. <i>%s</i> %s%s</div>' % (i, e(t), sel(k, CAT, 230), fb(k))
k = "n2_7"; K[k] = ["know"]; HINT[k] = "Після as soon as — present simple, без will."; WHY[k] = "as soon as + present simple: as soon as I know."
rows += '<div class="row">7. Look at the example again: <i>I\'ll text you as soon as I</i> %s. Why not <i>will know</i>? %s</div>' % (inp(k, 90, "…"), fb(k))
S.append(("2", '<div class="bsec">Why this form?</div>' + BL("2 · Analyse", "the text shows the rule")
 + '<p class="ins"><b class="x">2</b>Sentences from the call. What does each one mean? <span class="ua">Речення з розмови. Що кожне з них означає?</span></p>'
 + FORMS_RULE + rows + ctl("n2")))

# ---------- 3 APPLY: choose the form (situations from our lesson)
P3 = [("Look at those dark clouds! It ___ any minute now.", ["is going to rain", "will rain", "rains"], "is going to rain", "Бачу хмари зараз — прогноз за ознаками."),
      ("I can't come on Sunday. I ___ Sara for lunch.", ["am meeting", "will meet", "meet"], "am meeting", "Є час і людина — домовленість."),
      ("— I don't have an umbrella! — Don't worry, I ___ you mine.", ["'ll give", "'m giving", "give"], "'ll give", "Пропозиція в момент розмови — will."),
      ("The train to Lisbon ___ at 6:15 tomorrow.", ["leaves", "is going to leave", "will leaving"], "leaves", "Розклад — present simple."),
      ("I believe electric cars ___ more mainstream in the next decade.", ["will become", "are becoming", "become"], "will become", "I believe + will — думка."),
      ("I've decided. I ___ jogging next week.", ["'m going to go", "'m going to", "will going"], "'m going to go", "going to + дієслово: going to go jogging."),
      ("Before you ___, I'll make some tea.", ["come", "will come", "are going to come"], "come", "Після before — present simple."),
      ("Don't worry, I'll send you the PDF. I promise I ___ it.", ["'ll do", "'m doing", "do"], "'ll do", "Обіцянка — will.")]
rows = EX0("<i>Since you're not feeling well, I ___ dinner tonight.</i> → <b>'ll cook</b> (an offer right now)")
for i, (s, opts, a, h) in enumerate(P3, 1):
    k = "c3_%d" % i; K[k] = [a]; HINT[k] = h; WHY[k] = h
    rows += '<div class="row">%d. %s %s%s</div>' % (i, e(s).replace("___", "_____"), sel(k, opts, 200), fb(k))
S.append(("3", '<div class="bsec">Choose the form</div>' + BL("3 · Apply", "three options — you choose")
 + '<p class="ins"><b class="x">3</b>Choose the best form. Ask yourself: is it a plan or a prediction? Decided before or right now? <span class="ua">Оберіть найкращу форму. Спитайте себе: це план чи прогноз? Вирішено раніше чи просто зараз?</span></p>'
 + rows + ctl("c3")))

# ---------- 4 APPLY: herself / by herself / alone / single
P4 = [("My daughter made the gingerbread ___ — nobody helped her.", "by herself", "Ніхто не допомагав — by herself."),
      ("She painted the room ___. She didn't call a painter.", "herself", "Акцент на тому, хто зробив, — herself."),
      ("He's ___. He doesn't have a girlfriend.", "single", "single — про стосунки."),
      ("She lives ___ in a small flat.", "alone", "Живе сама — alone (або by herself)."),
      ("She bought ___ a new phone.", "herself", "Купила собі — herself."),
      ("I always do my homework ___, without a dictionary.", "by myself", "Без допомоги — by myself.")]
OPT4 = ["herself", "by herself", "by myself", "alone", "single"]
rows = EX0("<i>She's a big girl now. She can cook syrniki ___.</i> → <b>herself</b> / <b>by herself</b>")
for i, (s, a, h) in enumerate(P4, 1):
    k = "h4_%d" % i; K[k] = [a] + (["by herself"] if a == "alone" else []); HINT[k] = h; WHY[k] = h
    rows += '<div class="row">%d. %s %s%s</div>' % (i, e(s).replace("___", "_____"), sel(k, OPT4, 150), fb(k))
S.append(("4", '<div class="bsec">herself or by herself?</div>' + BL("4 · Apply", "five options — you choose")
 + '<p class="ins"><b class="x">4</b>Choose the best word. <span class="ua">Оберіть найкраще слово.</span></p>'
 + RULE('<ul><li><b>herself</b> — she did it personally (not someone else): <i>She made it herself.</i> Also «собі»: <i>She bought herself a present.</i><br><span class="ua">сама особисто, а не хтось інший; або «собі»</span></li>'
        '<li><b>by herself</b> — without help or company: <i>She did it by herself. She lives by herself.</i><br><span class="ua">самостійно, без допомоги; наодинці</span></li>'
        '<li><b>alone</b> — with nobody: <i>She lives alone.</i> · <b>single</b> — not in a relationship: <i>He\'s single.</i> Not <s>she lives single</s>.<br><span class="ua">alone — сама, без нікого; single — не в стосунках</span></li></ul>')
 + rows + ctl("h4")))

# ---------- 5 ANALYSE: her own mistakes, the reason shown beside each item in Ukrainian and English
E5 = [("I'm agree with you.", ["I agree with you."], "agree — це вже дієслово, am не потрібне.", "agree is a verb — no am."),
      ("I'm going to jogging next week.", ["I'm going to go jogging next week.", "I am going to go jogging next week."], "Після going to — дієслово: go jogging.", "After going to we need a verb: going to go jogging."),
      ("I have plans at the weekend.", ["I have plans for the weekend."], "Плани «на» вихідні — for the weekend.", "Plans for the weekend (not at)."),
      ("Her flight is arriving at seven.", ["Her flight arrives at seven.", "Her flight arrives at 7.", "Her flight arrives at seven pm.", "Her flight arrives at 7 pm."], "Рейс — це розклад, тому present simple.", "A flight is a timetable — present simple."),
      ("I believe electric cars become more mainstream.", ["I believe electric cars will become more mainstream."], "Думка про майбутнє після I believe — will.", "An opinion about the future after I believe — will."),
      ("Last summer I promised her I will buy roller skates.", ["Last summer I promised her I would buy roller skates."], "Обіцянка в минулому (promised) — will стає would.", "A promise in the past (promised) — will becomes would."),
      ("Her older sister studied her to cook.", ["Her older sister taught her to cook.", "Her older sister taught her how to cook."], "study — вчитися самому; teach – taught — вчити когось.", "study = learn yourself; teach – taught = help someone learn."),
      ("Are you schedule an appointment?", ["Have you booked an appointment?", "Have you scheduled an appointment?"], "Питаємо про результат зараз — have you booked / scheduled?", "We ask about the result now — Present Perfect: have you booked?")]
rows = EX0("<s class=\"wrong\">She is alone at the kitchen.</s> <span class=\"why\">Кухня — in the kitchen; самостійно — by herself. · <i>in the kitchen; without help — by herself.</i></span><br>→ <b>She is in the kitchen by herself.</b>")
for i, (w, acc, ua, en) in enumerate(E5, 1):
    k = "e5_%d" % i; K[k] = acc; HINT[k] = ua + " · " + en; WHY[k] = acc[0]
    rows += ('<div class="row">%d. <s class="wrong">%s</s> <span class="why">%s · <i>%s</i></span><br>%s%s</div>'
             % (i, e(w), e(ua), e(en), inp(k, 440, "Write the correct sentence"), fb(k)))
S.append(("5", '<div class="bsec">Mistake clinic</div>' + BL("5 · Analyse", "the reason is next to each sentence")
 + '<p class="ins"><b class="x">5</b>These are real mistakes from our lesson. Read why it\'s a mistake and write the correct sentence. '
 '<span class="ua">Це справжні помилки з нашого уроку. Прочитайте, чому це помилка, і напишіть правильне речення.</span></p>' + rows + ctl("e5")))

# ---------- 6 CREATE: voice message about her plans
Q6 = ["What are you doing this weekend? Is it in your calendar? (present continuous)",
      "What are you going to buy or do before New Year? (going to)",
      "Look outside. What's the weather going to be like today? (going to — what do you see?)",
      "What do you think will be the most important invention of the next decade? Why? (I think… will)",
      "Promise something to a friend for next week. (I promise I'll…)"]
S.append(("6", '<div class="bsec">★ Your plans</div>' + BL("6 · Create (speaking)", "only questions — the answers are yours")
 + '<p class="ins"><b class="x">6</b>Answer the questions in a voice message in Telegram (about 1 minute). Use a different form in each answer. You can write key words first. '
 '<span class="ua">Дайте відповідь на питання голосовим у Telegram (≈1 хв). У кожній відповіді — інша форма. Можна спершу записати ключові слова.</span></p>'
 '<ol>' + "".join("<li>%s</li>" % e(q) for q in Q6) + '</ol>'
 '<div class="card"><b>0 Example</b> <i>This weekend I\'m meeting my friend for coffee on Saturday. I\'m going to buy some presents. Look at the sky — it\'s going to rain. I think AI will change medicine. I promise I\'ll call you on Monday!</i></div>'
 + ta("x6", "My key words: …", 70) + '<div style="margin-top:20px">%s</div>' % (SELF % "Я можу розповісти про свої плани й домовленості та зробити прогноз, обираючи правильну форму майбутнього. Наскільки впевнено?")))

src = open("build_out_9-1_hw.py").read()
exec(src[src.index('JS = r"""'):src.index('SK = {')])
JS += """
document.head.insertAdjacentHTML("beforeend",`<style>.ex0{background:#f4fbfb;border-radius:8px;padding:8px 10px}.z{display:inline-block;min-width:22px;font-weight:700;color:#2b8185}.done{color:#2b8185;font-size:13px;margin-left:6px}
.bl{display:flex;gap:8px;flex-wrap:wrap;margin:2px 0 8px}.bl .lv{background:#2b8185;color:#fff;border-radius:999px;padding:3px 10px;font-size:13px;font-weight:700}.bl .hp{background:#fff4e0;color:#8a5a00;border-radius:999px;padding:3px 10px;font-size:13px}
.msg{background:#fff;border:1px solid #cfe3e3;border-radius:14px;padding:10px 14px;margin:8px 0;font-weight:600}.soon{font-weight:400;background:#fff4e0;border-radius:8px;padding:6px 10px;margin:8px 0 0}
.txt{margin:10px 0}.txt summary,.rl summary{cursor:pointer;color:#1450c8;min-height:36px;padding:6px 0;font-weight:500}
.rl{background:#effafa;border-left:4px solid #3fa9ad;border-radius:6px;padding:4px 14px;margin:10px 0}.rl ul{margin:4px 0 10px}.rt{border-collapse:collapse;width:100%;font-size:15px;margin:6px 0 10px}.rt td,.rt th{border-bottom:1px solid #d7ebeb;padding:6px;text-align:left;vertical-align:top}
.why{display:block;font-size:14.5px;color:#7a5a00;background:#fff8e8;border-radius:6px;padding:3px 8px;margin:4px 0}.wrong{color:#b23a48}.ua{color:#6b7a7a;font-size:14.5px}</style>`);
(function(){const a=document.getElementById("aud"),s=document.getElementById("soon");if(!a)return;fetch(a.getAttribute("src"),{method:"HEAD"}).then(r=>{if(!r.ok){a.style.display="none";s.style.display="block"}}).catch(()=>{a.style.display="none";s.style.display="block"})})();"""
SK = {"l1": "listening", "n2": "grammar:Future forms", "c3": "grammar:Future forms", "h4": "vocabulary", "e5": "grammar:Future forms"}
html = page("22.12", "Talking about the future", "HOMEWORK", "Я можу розповісти про плани, домовленості й рішення та зробити прогноз, обираючи правильну форму майбутнього.",
            "Larysa · Future forms · Homework (22.12)", CODE, S, K, VOC, acc="#3fa9ad", acc2="#e6f4f4", dark="#2b8185", grad2="#5cc1c4", footer="", extra_js=JS, skills=SK)
open(OUT, "w").write(html); print("ok", OUT)
