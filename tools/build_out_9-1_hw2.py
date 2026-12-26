# -*- coding: utf-8 -*-
"""Outcomes Pre-int 9.1 · Homework after 19.12.2026 (Larysa) — third step of the health topic.
Already done: 15.12 lesson (words introduced, matched) + 15.12 hw (recognition, sounds) + 19.12 (recall without help, NEW: might have + 3rd form, should).
This homework: one storyline (Ann's husband Mark is ill), Bloom ascending, scaffolding fades step by step:
1 Remember (sound → word → chunk → sentence) · 2 Understand (notice the form in a message) · 3 Apply, guided (cues + 3rd form given, then not)
4 Apply, independent (reply to friends: key words → nothing) · 5 Analyse (her own typical mistakes) · 6 Evaluate (good / bad advice + why)
7 Create (picture stories, checklist only) · 8 Create, speaking (voice reply to Ann) → prepares the doctor/advice role-play in the next lesson.
Usage: python3 build_out_9-1_hw2.py OUT_FILE [STUDENT_CODE]"""
import sys, json, html as H
from bp_page import page, fb, sel, inp, ta, ctl, SELF
from accent_switch import ACC_JS
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
K, HINT, WHY = {}, {}, {}
e = lambda s: H.escape(s, quote=True)
def say(t, label="▶", rate=None):
    return '<button class="tts" type="button" data-say="%s"%s>%s</button>' % (e(t), (' data-rate="%s"' % rate) if rate else "", label)
EX0 = lambda s: '<div class="row ex0"><span class="z">0</span> %s <span class="done">✓ example</span></div>' % s
BL = lambda lvl, help_: '<div class="bl"><span class="lv">%s</span><span class="hp">Help: %s</span></div>' % (lvl, help_)
VOC = [("Symptoms", ["a toothache /ˈtuːθeɪk/", "an earache /ˈɪəreɪk/", "a sore throat /ˌsɔː ˈθrəʊt/", "a high fever /ˈfiːvə/", "a runny nose", "a rash /ræʃ/", "a cough /kɒf/", "feel chilly /ˈtʃɪli/", "shiver /ˈʃɪvə/"]),
       ("Guess why", ["She might have eaten… /ˈiːtn/", "He may have caught… /kɔːt/", "She might have drunk… /drʌŋk/", "He might have forgotten… /fəˈɡɒtn/"]),
       ("Give advice", ["You should + verb", "take a painkiller /ˈpeɪnkɪlə/", "make an appointment /əˈpɔɪntmənt/", "stay in bed", "drink herbal tea /ˈhɜːbl/", "Get well soon!"]),
       ("In Ann's message", ["freezing /ˈfriːzɪŋ/", "exhausted /ɪɡˈzɔːstɪd/", "half of his office"])]
S = []

# ---------- 1 REMEMBER: from sound
L1 = [("A · words", [("earache", "ear + ache."), ("throat", "th + roat."), ("cough", "Кінець -ough = /ɒf/."), ("painkiller", "pain + killer.")], "toothache"),
      ("B · word + little word", [("a sore throat", "Не забудьте a."), ("an upset stomach", "Перед голосним звуком — an."), ("a high fever", "Не забудьте a."), ("a runny nose", "Не забудьте a.")], "a headache"),
      ("C · sentences", [("She might have eaten something bad.", "might + have + 3-тя форма від eat."), ("He should make an appointment.", "should + дієслово без to.")], "It hurts when I swallow.")]
body = ""; n = 0
for title, items, ex in L1:
    body += '<h4 class="sub">%s</h4>' % title + EX0('%s → <b>%s</b>' % (say(ex), e(ex)))
    for w, h in items:
        n += 1; k = "d1_%d" % n; K[k] = [w]; HINT[k] = h + " Натисніть ▶ ще раз."; WHY[k] = w
        body += '<div class="row">%d. %s %s%s</div>' % (n, say(w), inp(k, 300 if " " in w else 170, "write what you hear"), fb(k))
S.append(("1", '<div class="bsec">Sound first</div>' + BL("1 · Remember", "you hear it — and write it yourself")
 + '<p class="ins"><b class="x">1</b>Press ▶. Don\'t look at anything. Say it aloud 2 times, as you heard it. Only then write. Words → short phrases → sentences. '
 '<span class="ua">Натисніть ▶, нічого не підглядайте. Скажіть уголос двічі так, як почули, і лише потім пишіть. Від слів — до фраз — до речень: так ми налаштовуємо «внутрішній голос» на правильне звучання.</span></p>'
 + body + ctl("d1")))

# ---------- 2 UNDERSTAND: notice the form in a message
MSG = ("Hi Larysa! Sorry, I can't come on Saturday. Mark is ill. He's got a high fever and a terrible cough, and he feels chilly all the time. "
       "I think he might have caught the flu at work. Half of his office is ill! Or he might have got cold on Sunday. We walked in the park for three hours and it was freezing! "
       "The doctor says he should stay in bed and drink a lot of water. And I'm exhausted. Any advice?")
G2 = [("Who is ill?", ["Mark, Ann's husband", "Ann", "Ann's son"], "Mark, Ann's husband"),
      ("What's wrong with him?", ["a high fever and a cough", "a toothache and a rash", "an upset stomach"], "a high fever and a cough")]
gist = ""
for i, (q, opts, a) in enumerate(G2, 1):
    k = "g2_%d" % i; K[k] = [a]; HINT[k] = "Послухайте ще раз початок повідомлення."; WHY[k] = a
    gist += '<div class="row">%s %s%s</div>' % (e(q), sel(k, opts, 260), fb(k))
CAT = ["guess about the past", "advice", "how he feels now"]
N2 = [("He might have caught the flu at work.", "guess about the past"), ("He's got a high fever and a terrible cough.", "how he feels now"),
      ("He might have got cold on Sunday.", "guess about the past"), ("He should stay in bed.", "advice"), ("He should drink a lot of water.", "advice")]
srt = EX0("He feels chilly all the time. → <b>how he feels now</b>")
for i, (t, a) in enumerate(N2, 1):
    k = "n2_%d" % i; K[k] = [a]; HINT[k] = "Це вже сталося (минуле), це порада, чи це те, що він відчуває зараз?"; WHY[k] = a
    srt += '<div class="row">%d. <i>%s</i> %s%s</div>' % (i, e(t), sel(k, CAT, 210), fb(k))
k = "n2_6"; K[k] = ["have"]; HINT[k] = "Подивіться на речення 1 і 3: he might …"; WHY[k] = "might / may + have — завжди have, навіть з he / she."
srt += '<div class="row">6. After <b>might</b>, with <b>he / she</b>, we say %s caught. %s</div>' % (inp(k, 80, "…"), fb(k))
S.append(("2", '<div class="bsec">Ann\'s voice message</div>' + BL("2 · Understand", "the message shows you how the grammar works")
 + '<p class="ins"><b class="x">2</b>Your friend Ann sends you a voice message. <span class="ua">Подруга Анна надіслала вам голосове.</span></p>'
 '<div class="card">🎧 <b>How to listen:</b> ① Listen once to the end, don\'t stop, and answer A. ② Listen again in parts — stop after each sentence. ③ Only then open the text. '
 '<span class="ua">① Прослухайте до кінця без зупинок — і дайте відповідь на A. ② Слухайте ще раз частинами, зупиняючись після кожного речення. ③ Лише потім відкрийте текст.</span></div>'
 '<div class="msg">🎤 Ann · voice message<audio id="annAud" controls preload="metadata" src="../audio/ann-gb.mp3" style="width:100%;margin-top:8px"></audio>'
 '<div class="spd">Speed: <button type="button" data-r="0.75">0.75×</button><button type="button" data-r="0.9">0.9×</button><button type="button" data-r="1" class="on">1×</button></div></div>'
 + '<h4 class="sub">A · The main idea</h4>' + gist + ctl("g2")
 + '<details class="txt"><summary>📄 Open the text (after listening)</summary><p>%s</p></details>' % e(MSG)
 + '<h4 class="sub">B · What is each sentence about?</h4>' + srt + ctl("n2")
 + '<div class="rule">🔎 <b>The rule — you found it yourself:</b><br>Guess about the past: <b>he / she + might / may + have + 3rd form</b> → <i>He might have caught the flu.</i><br>'
 'Advice: <b>should + verb</b> → <i>He should stay in bed.</i><br><span class="ua">Завжди <b>have</b>, ніколи has. І без maybe: might вже означає «можливо».</span></div>'))

# ---------- 3 APPLY, guided: build the sentence (3rd form given → not given)
P3 = [("Lucy has a toothache.", "she / might / eat → eaten / too many sweets", "She might have eaten too many sweets.", "Порядок: she + might + have + eaten…"),
      ("Peter has an earache.", "he / may / swim → swum / in cold water", "He may have swum in cold water.", "he + may + have + swum…"),
      ("Sarah has a sore throat.", "she / might / drink → drunk / cold juice", "She might have drunk cold juice.", "she + might + have + drunk…"),
      ("Jack has an upset stomach.", "he / may / eat / bad fish", "He may have eaten bad fish.", "3-тя форма від eat: eat – ate – …"),
      ("Emily has the flu.", "she / might / catch / it from her son", "She might have caught it from her son.", "3-тя форма від catch: catch – caught – …"),
      ("Mark is soaking wet.", "he / might / forget / his umbrella", "He might have forgotten his umbrella.", "3-тя форма від forget: forget – forgot – …")]
rows = EX0("Tom has a rash. <span class=\"cue\">(he / might / touch / the cat)</span> → <b>He might have touched the cat.</b>")
for i, (sit, cue, a, h) in enumerate(P3, 1):
    k = "m3_%d" % i; K[k] = [a]; HINT[k] = h; WHY[k] = a
    if i == 4: rows += '<p class="fade">⬇️ Now the 3rd form is not given — you know it. <span class="ua">Тепер 3-тю форму не підказуємо.</span></p>'
    rows += '<div class="row">%d. %s <span class="cue">(%s)</span><br>%s%s</div>' % (i, e(sit), e(cue), inp(k, 420, "Write the whole sentence"), fb(k))
S.append(("3", '<div class="bsec">Why is he ill?</div>' + BL("3 · Apply (with help)", "the words are given — you build the sentence")
 + '<p class="ins"><b class="x">3</b>Write the whole sentence: a guess about the past. <span class="ua">Напишіть усе речення — припущення про минуле.</span></p>' + rows + ctl("m3")))

# ---------- 4 APPLY, independent: reply to friends (key words → nothing)
R4 = [("My throat hurts when I swallow 😣", "ice cream outside · tea with honey", "You might have eaten ice cream outside. You should drink tea with honey."),
      ("My son has a toothache!", "a lot of sweets · make an appointment with a dentist", "He might have eaten a lot of sweets. He should make an appointment with a dentist."),
      ("My eyes are red and I sneeze all the time 🤧", "play with the neighbours' cat · stay away from cats", "You might have played with the neighbours' cat. You should stay away from cats."),
      ("My daughter has a high fever and she's shivering.", None, "She might have caught the flu at school. She should stay in bed and drink a lot of water.")]
rows = ('<div class="row ex0"><span class="z">0</span> <span class="bub">I\'ve got a terrible headache 😩</span> <span class="cue">(computer all day · painkiller)</span><br>'
        '<b>You might have worked at the computer all day. You should take a painkiller and have a rest.</b> <span class="done">✓ example</span></div>')
for i, (m, keyw, model) in enumerate(R4, 1):
    if keyw is None: rows += '<p class="fade">⬇️ Last one: no key words. Use your own ideas. <span class="ua">Останнє — без підказок, ваші ідеї.</span></p>'
    rows += ('<div class="row">%d. <span class="bub">%s</span> %s %s<br>%s<details class="model"><summary>Compare with a model answer</summary><i>%s</i><br><small>Your answer can be different — check: <b>might have + 3rd form</b>? <b>should + verb</b>?</small></details></div>'
             % (i, e(m), say(m), ('<span class="cue">(%s)</span>' % e(keyw)) if keyw else "", ta("r4_%d" % i, "You might have… You should…", 50), e(model)))
S.append(("4", '<div class="bsec">Reply to your friends</div>' + BL("4 · Apply (less help)", "only key words — then nothing")
 + '<p class="ins"><b class="x">4</b>Your friends write to you. Reply with 2 sentences: <b>why</b> (might have…) and <b>what to do</b> (should…). Then compare with the model. '
 '<span class="ua">Друзі пишуть вам. Дайте відповідь двома реченнями: чому (might have…) і що робити (should…). Потім порівняйте зі зразком.</span></p>' + rows))

# ---------- 5 ANALYSE: her own typical mistakes
E5 = [("Maybe she might have eaten bad food.", ["She might have eaten bad food."], "Зайве слово: might вже означає «можливо»."),
      ("Peter has a earache.", ["Peter has an earache."], "Маленьке слово перед голосним звуком."),
      ("She need take a painkiller.", ["She needs to take a painkiller."], "Дві помилки: she + дієслово-s, і need + to."),
      ("He should to make an appointment.", ["He should make an appointment."], "Після should — без to."),
      ("Lucy has fever.", ["Lucy has a fever.", "Lucy has a high fever."], "fever злічуване — потрібне маленьке слово."),
      ("He might have walk outside without a hat.", ["He might have walked outside without a hat."], "Після have — 3-тя форма."),
      ("She has throat ache.", ["She has a sore throat."], "Для горла — інша колокація, не ache.")]
rows = EX0("She may has worked a lot. → <b>She may have worked a lot.</b>")
for i, (w, acc, h) in enumerate(E5, 1):
    k = "e5_%d" % i; K[k] = acc; HINT[k] = h; WHY[k] = acc[0]
    rows += '<div class="row">%d. <s class="wrong">%s</s><br>%s%s</div>' % (i, e(w), inp(k, 420, "Write the correct sentence"), fb(k))
S.append(("5", '<div class="bsec">Mistake clinic</div>' + BL("5 · Analyse", "you find the mistake yourself")
 + '<p class="ins"><b class="x">5</b>These are real mistakes from our lessons. Find the mistake and write the correct sentence. '
 '<span class="ua">Це справжні помилки з наших уроків. Знайдіть помилку й напишіть правильне речення.</span></p>' + rows + ctl("e5")))

# ---------- 6 EVALUATE: good or bad advice for Mark + justify
A6 = [("He should go to the gym — sport is good for you.", "bad advice"), ("He should drink a lot of water.", "good advice"),
      ("He should eat ice cream for his throat.", "bad advice"), ("He should take a painkiller for the fever.", "good advice"),
      ("He should go to work. It's only a cold.", "bad advice")]
rows = EX0("He should stay in bed. → <b>good advice</b>")
for i, (t, a) in enumerate(A6, 1):
    k = "a6_%d" % i; K[k] = [a]; HINT[k] = "Подумайте: Mark має грип — високу температуру й кашель."; WHY[k] = a
    rows += '<div class="row">%d. <i>%s</i> %s%s</div>' % (i, e(t), sel(k, ["good advice", "bad advice"], 150), fb(k))
S.append(("6", '<div class="bsec">Is it good advice?</div>' + BL("6 · Evaluate", "you decide and explain")
 + '<p class="ins"><b class="x">6</b>Remember Mark from Ann\'s message (the flu, a high fever, a cough). Other friends gave advice. Is it good or bad? '
 '<span class="ua">Пам\'ятаєте Марка з голосового Анни? Інші друзі дали поради. Добра порада чи погана?</span></p>' + rows
 + '<p class="ins">Now choose <b>the worst</b> advice and explain why — with <b>because</b>. <span class="ua">Оберіть найгіршу пораду і поясніть чому.</span></p>'
 + ta("a6_why", "The worst advice is … because …", 50) + ctl("a6")))

# ---------- 7 CREATE: picture stories (checklist only)
PICS = [("👧🍦❄️", "minus 20 outside"), ("👨‍💼💻🌙", "all night"), ("🧒🍬🍬🍬", "a big bag"), ("👩🌧️☂️❌", "a long walk")]
cards = "".join('<div class="pc"><div class="em">%s</div><p class="cue">%s</p>%s</div>' % (em, e(d), ta("p7_%d" % i, "", 100)) for i, (em, d) in enumerate(PICS, 1))
S.append(("7", '<div class="bsec">★ Picture stories</div>' + BL("7 · Create", "only a checklist — the story is yours")
 + '<p class="ins"><b class="x">7</b>Write a short story for each picture. Write as much as you like and add your opinion! '
 '<span class="ua">Напишіть коротку історію до кожної картинки — скільки завгодно, і додайте свою думку!</span></p>'
 '<div class="card"><b>✅ Checklist</b> — in every story: ☐ what\'s wrong (<i>a / an / the</i>) ☐ why: <i>might / may have + 3rd form</i> ☐ advice: <i>should</i> ☐ your opinion<br>'
 '<b>0 Example</b> 🧑⛷️🥶 <i>He has the flu. He feels chilly and he\'s shivering. He might have skied all day in freezing weather. Now he should stay in bed and drink herbal tea. Eight hours at minus 15? Really?!</i></div>'
 '<div class="pcs">' + cards + '</div>'))

# ---------- 8 CREATE, speaking
S.append(("8", '<div class="bsec">★ Reply to Ann</div>' + BL("8 · Create (speaking)", "no text — you speak")
 + '<p class="ins"><b class="x">8</b>Record a voice message for Ann in Telegram (about 1 minute). Don\'t write it first — just speak. Plan: '
 '① say you\'re sorry ② guess why Mark is ill (<i>He might have…</i>) ③ give 2 pieces of advice (<i>He should…</i>) ④ <i>Get well soon!</i></p>'
 '<p class="ua">Запишіть Анні голосове в Telegram (≈1 хв). Не пишіть текст заздалегідь — просто говоріть за планом. Це підготовка до наступного уроку: там ми будемо давати поради в діалозі.</p>'
 + ta("x8", "My key words (optional): …", 44) + '<div style="margin-top:20px">%s</div>' % (SELF % "Я можу сказати, що болить, припустити чому (might have…) і дати пораду (should…). Наскільки впевнено?")))

src = open("build_out_9-1_hw.py").read()
D7 = []
exec(src[src.index('JS = r"""'):src.index('SK = {')])
JS += """
document.head.insertAdjacentHTML("beforeend",`<style>.ex0{background:#f4fbfb;border-radius:8px;padding:8px 10px}.z{display:inline-block;min-width:22px;font-weight:700;color:#2b8185}.done{color:#2b8185;font-size:13px;margin-left:6px}
.bl{display:flex;gap:8px;flex-wrap:wrap;margin:2px 0 8px}.bl .lv{background:#2b8185;color:#fff;border-radius:999px;padding:3px 10px;font-size:13px;font-weight:700}.bl .hp{background:#fff4e0;color:#8a5a00;border-radius:999px;padding:3px 10px;font-size:13px}
.sub{margin:14px 0 4px;color:#2b8185}.cue{color:#6b7a7a;font-size:14.5px}.fade{background:#fff4e0;border-radius:8px;padding:6px 10px;font-size:14.5px}
.msg{background:#fff;border:1px solid #cfe3e3;border-radius:14px;padding:10px 14px;margin:8px 0;font-weight:600}.txt,.model{margin:6px 0}.txt summary,.model summary{cursor:pointer;color:#1450c8;min-height:36px;padding:6px 0}
.rule{background:#effafa;border-left:4px solid #3fa9ad;border-radius:6px;padding:10px 14px;margin:14px 0}.bub{display:inline-block;background:#e9f1ff;border-radius:14px 14px 14px 4px;padding:6px 12px;margin:2px 0}
.wrong{color:#b23a48}.pcs{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}@media(max-width:640px){.pcs{grid-template-columns:1fr}}.pc{background:#fff;border:1px solid #e3e8e8;border-radius:10px;padding:10px}.em{font-size:44px;text-align:center}.pc .cue{text-align:center;margin:2px 0 6px}</style>`);"""
JS += ACC_JS
JS += r'''
(function(){const a=document.getElementById("annAud");if(!a)return;
 function src(){let v="";try{v=(window.bpAccent||localStorage.getItem("bp_accent")||"")+""}catch(e){}const us=/us|am/i.test(v);const want="../audio/ann-"+(us?"us":"gb")+".mp3";if(!a.src.endsWith(want.slice(2))){const r=a.playbackRate;a.src=want;a.playbackRate=r}}
 src();document.addEventListener("click",e=>{const b=e.target.closest(".spd button");if(b){a.playbackRate=parseFloat(b.dataset.r);a.defaultPlaybackRate=a.playbackRate;document.querySelectorAll(".spd button").forEach(x=>x.classList.toggle("on",x===b));return}setTimeout(src,50)});})();
document.head.insertAdjacentHTML("beforeend","<style>.spd{margin-top:6px;font-size:14px;font-weight:400}.spd button{font:inherit;border:1.5px solid #3fa9ad;background:#fff;color:#2b8185;border-radius:999px;padding:4px 10px;margin-left:6px;min-height:34px;cursor:pointer}.spd button.on{background:#3fa9ad;color:#fff}</style>");
'''
SK = {"d1": "pronunciation", "g2": "listening", "n2": "grammar", "m3": "grammar", "e5": "grammar", "a6": "vocabulary"}
html = page("9.1", "Why is he ill? What should he do?", "HOMEWORK", "Я можу сказати, що в людини болить, припустити чому (might have…) і дати пораду (should…).",
            "Outcomes Pre-int 9.1 · Homework 2 (19.12)", CODE, S, K, VOC, acc="#3fa9ad", acc2="#e6f4f4", dark="#2b8185", grad2="#5cc1c4", footer="", extra_js=JS, skills=SK)
open(OUT, "w").write(html); print("ok", OUT)
