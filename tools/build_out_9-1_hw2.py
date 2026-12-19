# -*- coding: utf-8 -*-
"""Outcomes Pre-int 9.1 · Homework after lessons 15.12 + 19.12.2026 (Larysa).
1 words by ear (her inner-voice problem) · 2 what's wrong + a/an · 3 might have + 3rd form (controlled) · 4 should + appointments
5 connected text (Christmas) · ★6 picture stories (free writing) · ★7 voice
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
VOC = [("Symptoms", ["a toothache /ˈtuːθeɪk/", "an earache /ˈɪəreɪk/", "a high fever /ˈfiːvə/", "a rash /ræʃ/", "a runny nose", "a dripping nose", "feel chilly /ˈtʃɪli/", "shiver /ˈʃɪvə/", "skin turns red"]),
       ("What helps", ["a painkiller /ˈpeɪnkɪlə/", "drops /drɒps/", "herbal tea /ˈhɜːbl/", "tissues /ˈtɪʃuːz/", "make / book an appointment /əˈpɔɪntmənt/", "reschedule /ˌriːˈʃedjuːl/", "miss an appointment"]),
       ("Grammar", ["She might have eaten…", "He may have walked…", "She should + verb", "I want them to be…"]),
       ("Extreme adjectives", ["huge /hjuːdʒ/", "tiny /ˈtaɪni/", "furious /ˈfjʊəriəs/", "exhausted /ɪɡˈzɔːstɪd/", "starving /ˈstɑːvɪŋ/", "freezing /ˈfriːzɪŋ/", "soaking wet"]),
       ("Christmas & money", ["wrap (up) presents /ræp/", "wrapping paper", "family members", "spend a fortune /ˈfɔːtʃuːn/", "wealth /welθ/", "Hold your horses!", "work / a job"])]
S = []
# 1 words by ear
W1 = [("earache", "Біль у вусі: ear + ache."), ("headache", "head + ache."), ("throat", "Починається з th."), ("cough", "Кінець -ough звучить як /ɒf/."),
      ("rash", "4 букви."), ("tissues", "Подвійне s звучить як /ʃ/."), ("honey", "Як money, але з h."), ("painkiller", "pain + killer."),
      ("appointment", "Подвійне p, кінець -ment."), ("temperature", "Пишеться довше, ніж звучить: tem-per-a-ture."), ("shiver", "sh на початку."), ("chilly", "Як chilli, але з -y.")]
rows = EX0('%s → <b>toothache</b>' % say("toothache"))
for n, (w, h) in enumerate(W1, 1):
    k = "d1_%d" % n; K[k] = [w]; HINT[k] = h + " Натисніть ▶ ще раз."; WHY[k] = w
    rows += '<div class="row">%d. %s %s%s</div>' % (n, say(w), inp(k, 170, "write the word"), fb(k))
S.append(("1", '<div class="bsec">Words by ear</div>'
 '<p class="ins"><b class="x">1</b>Press ▶ and listen. Say the word aloud. Then write it. <span class="ua">Натисніть ▶ і послухайте. Скажіть слово вголос — і лише тоді напишіть.</span></p>'
 '<div class="card">👂 <b>How to do it:</b> listen first, don\'t look at anything. Say the word 2 times, as you heard it. Only then write. '
 '<span class="ua">Так у голові закріплюється правильне звучання, а не «буквене». Це саме те, про що ми говорили: спочатку звук, потім написання.</span></div>' + rows + ctl("d1")))
# 2 what's wrong + article
BX = ["a toothache", "an earache", "a high fever", "a rash", "a sore throat", "the flu", "an upset stomach", "a runny nose", "a headache"]
P2 = [("Peter's ear hurts whenever he touches it. He's got ___.", "an earache", "Вухо + ache. Перед голосним звуком — an."),
      ("Lucy feels very hot. It's 39 degrees. She's got ___.", "a high fever", "Дуже гаряча, 39 градусів."),
      ("Tom's skin is turning red and it's itchy. He's got ___.", "a rash", "Червоні плями на шкірі."),
      ("It hurts when Sarah swallows. She's got ___.", "a sore throat", "Боляче ковтати — що болить?"),
      ("Emily feels chilly, her body is shivering and her muscles ache. She's got ___.", "the flu", "Озноб + все болить. Тут особливий артикль."),
      ("Jack doesn't feel well after eating something. He's got ___.", "an upset stomach", "Після їжі — живіт."),
      ("Tim's nose is constantly dripping. He's got ___.", "a runny nose", "З носа капає — тече."),
      ("Lisa has a pain in her head. She's got ___.", "a headache", "Голова + ache.")]
rows = EX0("Alex went to the dentist yesterday. He had <b>a toothache</b>.")
for n, (t, a, h) in enumerate(P2, 1):
    k = "w2_%d" % n; K[k] = [a]; HINT[k] = h; WHY[k] = a
    x, y = t.split("___")
    rows += '<div class="row">%d. %s %s%s%s %s</div>' % (n, e(x), sel(k, BX, 170), e(y), fb(k), say(t.replace("___", a)))
S.append(("2", '<div class="bsec">What\'s wrong?</div>'
 '<p class="ins"><b class="x">2</b>Choose the problem — with the right little word (a / an / the). Then press ▶ and read the sentence aloud. '
 '<span class="ua">Оберіть проблему разом із маленьким словом. Потім ▶ і прочитайте речення вголос.</span></p>' + rows + ctl("w2")))
# 3 might have + 3rd form
P3 = [("She has a sore throat. She might have ___ (drink) cold water.", ["drunk"], "drink – drank – …", "might have drunk"),
      ("He has a runny nose. He might have ___ (walk) outside without a hat.", ["walked"], "Правильне дієслово: + -ed.", "might have walked"),
      ("She has a headache. She may have ___ (work) a lot.", ["worked"], "Правильне дієслово: + -ed.", "may have worked"),
      ("He has a toothache. He might have ___ (eat) a lot of sweets.", ["eaten"], "eat – ate – …", "might have eaten"),
      ("She has a rash. She may have ___ (touch) the cat.", ["touched"], "Правильне дієслово: + -ed.", "may have touched"),
      ("He has the flu. He might have ___ (catch) it from a colleague.", ["caught"], "catch – caught – …", "might have caught"),
      ("She is soaking wet. She might have ___ (forget) her umbrella.", ["forgotten"], "forget – forgot – …", "might have forgotten"),
      ("He feels chilly. He may have ___ (sleep) with the window open.", ["slept"], "sleep – slept – …", "may have slept")]
rows = EX0("She has an upset stomach. She might have <b>eaten</b> (eat) something bad.")
for n, (t, acc, h, w) in enumerate(P3, 1):
    k = "m3_%d" % n; K[k] = acc + ["have " + a for a in acc]; HINT[k] = "3-тя форма дієслова. " + h; WHY[k] = w + " — might / may + have + 3-тя форма"
    x, y = t.split("___")
    rows += '<div class="row">%d. %s%s%s%s</div>' % (n, e(x), inp(k, 120, "…"), e(y), fb(k))
S.append(("3", '<div class="bsec">Why are they ill?</div>'
 '<div class="card">🔎 <b>A guess about the past:</b> she + <b>might / may</b> + <b>have</b> + 3rd form<br><i>She might have eaten… · He may have walked…</i><br>'
 '<span class="ua">Завжди <b>have</b>, ніколи has. І без maybe: might вже означає «можливо».</span></div>'
 '<p class="ins"><b class="x">3</b>Write the 3rd form of the verb. <span class="ua">Напишіть 3-тю форму дієслова в дужках.</span></p>' + rows + ctl("m3")))
# 4 should + appointments
B4 = ["make", "reschedule", "miss", "take", "use", "drink", "stay"]
P4 = [("She has a toothache. She should ___ an appointment with a dentist.", ["make", "book"], "Записатися на прийом: … an appointment.", "make / book an appointment"),
      ("He has a terrible headache. He should ___ a painkiller.", ["take"], "Ліки ми «беремо».", "take a painkiller"),
      ("Her nose is dripping. She should ___ special drops.", ["use"], "Краплі — використовувати.", "use drops"),
      ("I can't come on Monday. Can I ___ my appointment for Wednesday?", ["reschedule"], "Перенести на інший день.", "reschedule"),
      ("He was ill and didn't go to the doctor. He had to ___ his appointment.", ["miss"], "Пропустити.", "miss an appointment"),
      ("She has a sore throat. She should ___ herbal tea with honey.", ["drink"], "Чай — пити.", "drink herbal tea"),
      ("He has the flu. He should ___ in bed for a few days.", ["stay"], "Залишатися в ліжку.", "stay in bed")]
rows = EX0("She has an upset stomach. She should <b>see</b> a doctor.")
for n, (t, acc, h, w) in enumerate(P4, 1):
    k = "s4_%d" % n; K[k] = acc; HINT[k] = h; WHY[k] = w
    x, y = t.split("___")
    rows += '<div class="row">%d. %s%s%s%s</div>' % (n, e(x), inp(k, 120, "…"), e(y), fb(k))
S.append(("4", '<div class="bsec">What should they do?</div>'
 '<p class="ins"><b class="x">4</b>Write one verb from the box. <span class="ua">Напишіть одне дієслово з рамки.</span></p>'
 '<div class="box">' + " · ".join(B4) + ' · book</div>' + rows + ctl("s4")))
# 5 connected text
T5 = [("Last Saturday Linda went Christmas shopping with her daughter. They wanted to buy presents for all the family ", "members", ["members"], "Члени родини: family …", "family members"),
      (". The shops were full and Linda spent a ", "fortune", ["fortune"], "Витратити цілий статок: spend a …", "spend a fortune"),
      (". When they got home, it was raining and they were ", "soaking", ["soaking"], "Дуже мокрі: … wet.", "soaking wet"),
      (" wet. They were tired too — no, they were ", "exhausted", ["exhausted"], "Дуже втомлені.", "exhausted"),
      ("! And very hungry — they were ", "starving", ["starving"], "Дуже голодні.", "starving"),
      (". In the evening they started to ", "wrap", ["wrap"], "Загортати подарунки в папір.", "wrap (up) presents"),
      (" up the presents. The next morning Linda felt chilly and had a headache. Her daughter said: \"You might have ", "caught", ["caught"], "catch – caught – … (3-тя форма)", "might have caught"),
      (" a cold in the rain. You should ", "stay", ["stay"], "should + дієслово без to: залишитися.", "should stay"),
      (" at home today.\" But Linda had a lot of ", "work", ["work"], "Обсяг роботи — work чи job?", "a lot of work"),
      (" to do. \"Hold your ", "horses", ["horses"], "Не гони коней: Hold your …!", "Hold your horses!"),
      ("!\" said her daughter. \"I want you ", "to", ["to"], "I want you … rest.", "I want you to rest"),
      (" rest. The work can wait.\"", None, None, None, None)]
txt = ""; n = 0
for pre, ans, acc, h, w in T5:
    txt += e(pre)
    if ans:
        n += 1; k = "t5_%d" % n; K[k] = acc; HINT[k] = h; WHY[k] = w
        txt += '<sup>%d</sup>%s%s' % (n, inp(k, 110, "…"), fb(k))
story = "".join(p + (a or "") for p, a, *_ in T5)
S.append(("5", '<div class="bsec">A Christmas story</div>'
 '<p class="ins"><b class="x">5</b>Read the story and write one word in each gap. Then press ▶ and listen to the full story. '
 '<span class="ua">Прочитайте історію і впишіть по одному слову. Потім натисніть ▶ і послухайте всю історію — перевірте себе на слух.</span></p>'
 '<div class="row ex0"><span class="z">0</span> Linda went <b>shopping</b> with her daughter. <span class="done">✓ example</span></div>'
 '<div class="story">' + txt + '</div><p>' + say(story, "▶ Listen to the story") + ' ' + say(story, "🐢 Slow", "0.7") + '</p>' + ctl("t5")))
# 6 picture stories
PICS = [("👧🍦❄️", "A girl ate ice cream outside. It was minus 20."), ("👨‍💼💻🌙", "A man worked at his computer all night."),
        ("🧒🍬🍬🍬", "A boy ate a big bag of sweets."), ("👩🌧️☂️❌", "A woman walked in the rain without an umbrella.")]
cards = "".join('<div class="pc"><div class="em">%s</div><p class="ins">%s</p>%s</div>' % (em, e(d), ta("p6_%d" % i, "What's wrong? → She has… · Why? → She might have… · What should she do? → She should…", 90)) for i, (em, d) in enumerate(PICS, 1))
S.append(("6", '<div class="bsec">★ Picture stories</div>'
 '<p class="ins"><b class="x">6</b>Look at each picture. Write 3 sentences or more: <b>what\'s wrong</b>, <b>why</b> (might have + 3rd form) and <b>what they should do</b>. You can write as much as you like — and add your opinion! '
 '<span class="ua">Подивіться на картинку і напишіть щонайменше 3 речення: що болить, чому (might have + 3-тя форма) і що робити (should). Можна писати скільки завгодно — і додати свою думку!</span></p>'
 '<div class="card"><b>0 Example</b> 🧑⛷️🥶<br><i>He has the flu. He feels chilly and his body is shivering. He might have skied all day in freezing weather. Now he should stay in bed and drink herbal tea. How could he ski for eight hours at minus 15?!</i></div>'
 '<div class="pcs">' + cards + '</div>'))
# 7 voice
S.append(("7", '<div class="bsec">★ Speaking</div>'
 '<p class="ins"><b class="x">7</b>Optional. Choose one picture from Exercise 6 and record a voice message in Telegram (about 1 minute). Tell the story aloud — don\'t read it. '
 '<span class="ua">Необов\'язково. Оберіть одну картинку з вправи 6 і запишіть голосове в Telegram (≈1 хв). Розкажіть історію своїми словами, не читаючи.</span></p>'
 + ta("x7", "My picture: … Key words: …", 44) + '<div style="margin-top:20px">%s</div>' % (SELF % "Я можу сказати, що в людини болить, припустити чому (might have…) і дати пораду (should…). Наскільки впевнено?")))

src = open("build_out_9-1_hw.py").read()
exec(src[src.index('JS = r"""'):src.index('SK = {')])
JS += """
document.head.insertAdjacentHTML("beforeend",`<style>.ex0{background:#f4fbfb;border-radius:8px;padding:8px 10px}.z{display:inline-block;min-width:22px;font-weight:700;color:#2b8185}.done{color:#2b8185;font-size:13px;margin-left:6px}
.story{line-height:2.3;font-size:16.5px;background:#fff;border:1px solid #e3e8e8;border-radius:10px;padding:12px 14px}.story .fb{display:inline-block}.story sup{color:#2b8185;font-weight:700}
.pcs{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}@media(max-width:640px){.pcs{grid-template-columns:1fr}}.pc{background:#fff;border:1px solid #e3e8e8;border-radius:10px;padding:10px}.em{font-size:44px;text-align:center}
.box{border:1.5px solid #c8c9cb;border-radius:6px;padding:8px 12px;margin:8px 0}</style>`);"""
SK = {"d1": "pronunciation", "w2": "vocabulary", "m3": "grammar", "s4": "vocabulary", "t5": "grammar"}
JS += ACC_JS
html = page("9.1", "Why are they ill?", "HOMEWORK", "Я можу сказати, що в людини болить, припустити чому (might have…) і дати пораду (should…).",
            "Outcomes Pre-int 9.1 · Homework 2 (19.12)", CODE, S, K, VOC, acc="#3fa9ad", acc2="#e6f4f4", dark="#2b8185", grad2="#5cc1c4", footer="", extra_js=JS, skills=SK)
open(OUT, "w").write(html); print("ok", OUT)
