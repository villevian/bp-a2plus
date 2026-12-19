# -*- coding: utf-8 -*-
"""Outcomes Pre-int 9.1 · Trainer on Ex 1 + Ex 4 (lesson 19.12.2026) — words, symptom sentences, pronunciation from the board.
Usage: python3 build_out_9-1_practice.py OUT_FILE [STUDENT_CODE]"""
import sys, json, html as H, re
from bp_page import page, fb, sel, inp, ta, ctl, SELF
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
K, HINT, WHY = {}, {}, {}
e = lambda s: H.escape(s, quote=True)
def say(t, label="▶"): return '<button class="tts" type="button" data-say="%s">%s</button>' % (e(t), label)
IMG = "img/"
BOX = ["an allergy", "asthma", "the flu", "hay fever", "a headache", "a nosebleed", "a sore throat", "a temperature", "an upset stomach"]
VOC = [("Health problems", ["an allergy", "asthma /ˈæsmə/", "the flu", "hay fever", "a headache /ˈhedeɪk/", "a nosebleed", "a sore throat /ˌsɔː ˈθrəʊt/", "a temperature /ˈtemprətʃə/", "an upset /ˌʌpˈset/ stomach"]),
       ("Things", ["an inhaler /ɪnˈheɪlə/", "aspirin /ˈæsprɪn/", "honey /ˈhʌni/", "tissues /ˈtɪʃuːz/", "a thermometer", "oysters"]),
       ("Symptoms", ["my eyes get red and sore", "sneeze", "I was sick", "a red rash", "get out of breath", "cough /kɒf/", "can't concentrate on", "didn't work", "my whole body aches /eɪks/", "lose my appetite /ˈæpɪtaɪt/", "swallow", "lose my voice", "last", "sweat"]),
       ("From the board", ["has to do with = relate to", "complicated = difficult — складний", "nature (n) → natural (adj)"])]
S = []
# 0 our page
S.append(("0", '<div class="bsec">Our lesson · page 80</div>'
 '<p class="ins">This is our page from today\'s lesson with all the answers and notes. Look at it first, then do the trainer. '
 '<span class="ua">Це наша сторінка з уроку — з відповідями й нотатками. Спочатку подивіться на неї, потім виконуйте вправи.</span></p>'
 '<img class="bk" src="%sour-page-80.jpg" alt="Outcomes p.80 with answers">' % IMG))
# 1 pictures
PICS = [("a", "an inhaler", "asthma"), ("b", "a cat", "an allergy"), ("c", "flowers", "hay fever"), ("d", "a thermometer", "a temperature"), ("e", "some aspirin", "a headache"),
        ("f", "honey & lemon", "a sore throat"), ("g", "oysters", "an upset stomach"), ("h", "a bed", "the flu"), ("i", "tissues", "a nosebleed")]
grid = ""
for l, name, a in PICS:
    k = "p1_" + l; K[k] = [a]; HINT[k] = "Що лікує цей предмет або що він викликає?"; WHY[k] = "%s → %s" % (name, a)
    grid += '<div class="pic"><img src="%spic_%s.jpg" alt="%s"><div class="nm">%s %s</div>%s%s</div>' % (IMG, l, e(name), say(name), e(name), sel(k, BOX, 170), fb(k))
S.append(("1", '<div class="bsec">Pictures</div><p class="ins"><b class="x">1</b>What health problem does each picture relate to? <span class="ua">З якою проблемою пов\'язана кожна картинка?</span></p>'
 '<div class="pics">' + grid + '</div>' + ctl("p1")))
# 2 sentences -> problem
SYM = [("It happens every spring. It's horrible. My eyes get red and sore and I sneeze all the time.", "hay fever"),
       ("I think it's because of something I ate. I was sick three times last night – and I still feel awful today.", "an upset stomach"),
       ("If I eat any kind of chocolate, I get a horrible red rash all over my body.", "an allergy"),
       ("I get out of breath very easily and I cough a lot at night.", "asthma"),
       ("I've had it all morning. I can't concentrate on anything. I took some aspirin earlier, but they didn't work.", "a headache"),
       ("I feel awful. I've got a temperature, my whole body aches, I've got a horrible cough and I've lost my appetite.", "the flu"),
       ("It hurts when I swallow – and I'm losing my voice as well.", "a sore throat"),
       ("I sometimes just suddenly get them. I don't know why. On bad days, they can last for up to 20 minutes!", "a nosebleed"),
       ("It was 38 degrees the last time I checked. I feel hot and cold and I'm sweating a lot as well.", "a temperature")]
rows = ""
for n, (t, a) in enumerate(SYM, 1):
    k = "s2_%d" % n; K[k] = [a]; HINT[k] = "Знайдіть ключові слова: що болить, коли, що відбувається?"; WHY[k] = a
    rows += '<div class="row">%d %s <i>%s</i><br>%s%s</div>' % (n, say(t), e(t), sel(k, BOX, 200), fb(k))
S.append(("2", '<div class="bsec">What\'s the problem?</div><p class="ins"><b class="x">2</b>Listen and read. Choose the health problem. <span class="ua">Послухайте й прочитайте. Оберіть проблему.</span></p>' + rows + ctl("s2")))
# 3 bold phrases gaps
G3 = [("My eyes get red and sore and I ___ all the time.", ["sneeze"], "Апчхи! — чхати.", "sneeze — чхати."),
      ("I ___ sick three times last night.", ["was"], "Минулий час від be: I …", "I was sick — мене нудило / рвало."),
      ("I get a horrible red ___ all over my body.", ["rash"], "Червоні плями на шкірі.", "a rash — висип."),
      ("I get out of ___ very easily.", ["breath"], "Задихаюся: out of …", "get out of breath /breθ/ — задихатися."),
      ("I ___ a lot at night.", ["cough"], "Кахи-кахи.", "cough /kɒf/ — кашляти."),
      ("I can't concentrate ___ anything.", ["on"], "Прийменник після concentrate.", "concentrate on — зосередитися на."),
      ("I took some aspirin, but they didn't ___.", ["work"], "Не допомогли = не …", "didn't work — не подіяли."),
      ("My whole body ___.", ["aches"], "Ниє, болить. Не забудьте -s.", "aches /eɪks/ — ниє."),
      ("I've lost my ___.", ["appetite"], "Не хочу їсти.", "appetite /ˈæpɪtaɪt/ — апетит."),
      ("It hurts when I ___.", ["swallow"], "Ковтати.", "swallow — ковтати."),
      ("I'm losing my ___ as well.", ["voice"], "Голос.", "lose my voice — втрачати голос."),
      ("They can ___ for up to 20 minutes.", ["last"], "Тривати.", "last — тривати."),
      ("I'm ___ a lot as well.", ["sweating"], "Пітнію: sweat + ing.", "sweating — пітнію.")]
rows = ""
for n, (t, acc, h, w) in enumerate(G3, 1):
    k = "g3_%d" % n; K[k] = acc; HINT[k] = h; WHY[k] = w
    a, b = t.split("___")
    rows += '<div class="row">%d. %s%s%s%s %s</div>' % (n, e(a), inp(k, 130, "…"), e(b), fb(k), say(t.replace("___", acc[0])))
S.append(("3", '<div class="bsec">Phrases in bold</div><p class="ins"><b class="x">3</b>Write the missing word from Exercise 4. Then press ▶ and say the sentence aloud. '
 '<span class="ua">Допишіть слово з вправи 4. Потім натисніть ▶ і скажіть речення вголос.</span></p>' + rows + ctl("g3")))
# 4 pronunciation
PR = [("headache", ["/ˈhedeɪk/ — хедейк", "/ˈhedætʃ/ — хедеч", "/ˈhiːdeɪtʃ/ — хідейч"], "ache = /eɪk/."),
      ("throat", ["/θrəʊt/ — язик між зубами", "/trəʊt/ — троут", "/θruːt/ — срут"], "th = /θ/, oa = /əʊ/."),
      ("temperature", ["/ˈtemprətʃə/ — темпречє", "/ˈtempəreɪtjuə/ — темперейтюе", "/ˈtempəratuːr/ — температур"], "-ture = /tʃə/, середина зникає."),
      ("upset", ["/ˌʌpˈset/ — апсЕт", "/ˈuːpset/ — упсет", "/ˈʌpsɪt/ — Апсіт"], "u = /ʌ/, наголос на set."),
      ("inhaler", ["/ɪnˈheɪlə/ — інхЕйле", "/ˈɪnhɑːlə/ — Інхале", "/ɪnˈhælər/ — інхЕлер"], "a = /eɪ/, як у name."),
      ("aspirin", ["/ˈæsprɪn/ — Еспрін", "/ˈɑːspiːriːn/ — аспірин", "/əˈspaɪrɪn/ — еспАйрін"], "Два склади: ASP-rin."),
      ("honey", ["/ˈhʌni/ — хАні", "/ˈhəʊni/ — хоуні", "/ˈhɒnɪ/ — хоні"], "o = /ʌ/, як у money."),
      ("tissues", ["/ˈtɪʃuːz/ — тІшуз", "/ˈtɪsjuːs/ — тісюс", "/ˈtaɪsuːz/ — тайсуз"], "ss = /ʃ/."),
      ("aches", ["/eɪks/ — ейкс", "/ˈeɪtʃɪz/ — ейчіз", "/ˈɑːtʃes/ — ачес"], "ache = /eɪk/ + s."),
      ("appetite", ["/ˈæpɪtaɪt/ — Епітайт", "/ˈæpetɪt/ — Епетит", "/əˈpiːtaɪt/ — епІтайт"], "Кінець -tite = /taɪt/.")]
rows = ""
for n, (w, opts, h) in enumerate(PR, 1):
    k = "r4_%d" % n; K[k] = [opts[0]]; HINT[k] = h + " Натисніть ▶ ще раз."; WHY[k] = w + " " + opts[0]
    rows += '<div class="row">%d. %s <b class="w">%s</b> %s%s</div>' % (n, say(w), w, sel(k, opts, 270), fb(k))
S.append(("4", '<div class="bsec">Say it right</div><p class="ins"><b class="x">4</b>Press ▶, listen and repeat 3 times. Choose how we say the word. '
 '<span class="ua">Натисніть ▶, послухайте й повторіть 3 рази. Оберіть, як вимовляється слово.</span></p>'
 '<div class="card">💡 <b>ache</b> = /eɪk/ · <b>-ture</b> = /tʃə/ · <b>th</b> = /θ/ · <b>ss</b> in tissues = /ʃ/</div>' + rows + ctl("r4")))
# 5 board words
B5 = [("The inhaler ___ asthma.", ["has to do with", "relates to"], ["has to do with", "has to do of", "relates with"], "has to do WITH · relate TO.", "has to do with = relates to."),
      ("Flowers ___ hay fever.", ["relate to"], ["relate to", "relate with", "relate about"], "relate + який прийменник?", "relate to."),
      ("This exercise is very ___ — I need help.", ["complicated"], ["complicated", "complication", "complicate"], "Прикметник: складний.", "complicated = difficult."),
      ("Grammar isn't ___ for me.", ["difficult"], ["difficult", "difficulty", "difficultly"], "Прикметник: складний.", "difficult."),
      ("I like ___ medicine: honey, lemon, tea.", ["natural"], ["natural", "nature", "naturally"], "Перед іменником — прикметник.", "natural (adj) medicine."),
      ("In Portugal I love walking in ___.", ["nature"], ["nature", "natural", "naturally"], "Іменник: природа.", "nature (n).")]
rows = ""
for n, (t, acc, opts, h, w) in enumerate(B5, 1):
    k = "b5_%d" % n; K[k] = acc; HINT[k] = h; WHY[k] = w
    a, b = t.split("___")
    rows += '<div class="row">%d. %s%s%s%s</div>' % (n, e(a), sel(k, opts, 170), e(b), fb(k))
S.append(("5", '<div class="bsec">Words from the board</div><p class="ins"><b class="x">5</b>Choose the right word. <span class="ua">Оберіть правильне слово.</span></p>' + rows + ctl("b5")))
# 6 speak
S.append(("6", '<div class="bsec">★ Speaking</div><p class="ins"><b class="x">6</b>Choose 3 health problems. For each one, say 2 symptoms aloud: <i>When I have hay fever, my eyes get red and sore and I sneeze all the time.</i> '
 'Then write them here or send a voice message in Telegram.</p><p class="ua">Оберіть 3 проблеми. Для кожної скажіть вголос 2 симптоми. Потім напишіть тут або надішліть голосове в Telegram.</p>'
 + ta("x6", "When I have …, I …", 70) + '<div style="margin-top:20px">%s</div>' % (SELF % "Я знаю 9 проблем зі здоров'ям і можу описати симптоми. Наскільки впевнено?")))

src = open("build_out_9-1_hw.py").read()
JS = src[src.index('JS = r"""'):src.index('SK = {')]
exec(JS)
JS += """
document.head.insertAdjacentHTML("beforeend",`<style>.bk{width:100%;display:block;border:1px solid #e6e6e6;border-radius:8px}.pics{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}@media(max-width:640px){.pics{grid-template-columns:repeat(2,1fr)}}.pic{background:#fff;border:1px solid #e3e8e8;border-radius:8px;padding:6px;text-align:center}.pic img{width:100%;max-height:140px;object-fit:contain}.pic select{width:100%!important}.nm{margin:4px 0}</style>`);"""
SK = {"p1": "vocabulary", "s2": "vocabulary", "g3": "vocabulary", "r4": "pronunciation", "b5": "vocabulary"}
html = page("9.1", "Under the weather · Trainer", "PRACTICE", "Я знаю слова про хвороби й симптоми та правильно їх вимовляю.",
            "Outcomes Pre-int 9.1 Under the weather · Practice", CODE, S, K, VOC, acc="#3fa9ad", acc2="#e6f4f4", dark="#2b8185", grad2="#5cc1c4", footer="", extra_js=JS, skills=SK)
open(OUT, "w").write(html); print("ok", OUT)
