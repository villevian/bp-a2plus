# -*- coding: utf-8 -*-
"""Outcomes Pre-Intermediate (2nd ed.) · 9.1 Under the weather — student lesson page for 19.12.2026 (continuation).
Plan = teacher/outcomes-9-1.html. Usage: python3 build_out_9-1_lesson.py OUT_FILE [STUDENT_CODE]
"""
import sys, json, html as H
from bp_page import page, fb, sel, inp, ta, ctl, SELF
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
K, HINT, WHY = {}, {}, {}
e = lambda s: H.escape(s, quote=True)
HW = "hw.html"
AUD = ('<div class="card" style="margin:10px 0"><p style="margin:4px 0"><b>Conversation 1</b></p><audio controls preload="none" src="../audio/track53-1.mp3" style="width:100%"></audio>'
       '<p style="margin:10px 0 4px"><b>Conversation 2</b></p><audio controls preload="none" src="../audio/track53-2.mp3" style="width:100%"></audio></div>')

VOC = [("Health problems", ["an allergy /ˈælədʒi/", "asthma /ˈæsmə/", "the flu /fluː/", "hay fever /ˈheɪ ˌfiːvə/", "a headache /ˈhedeɪk/", "a nosebleed /ˈnəʊzbliːd/", "a sore throat /ˌsɔː ˈθrəʊt/", "a temperature /ˈtemprətʃə/", "an upset stomach /ˌʌpset ˈstʌmək/"]),
       ("Symptoms", ["sneeze /sniːz/", "a rash /ræʃ/", "get out of breath /breθ/", "cough /kɒf/", "my whole body aches /eɪks/", "lose my appetite /ˈæpɪtaɪt/", "swallow /ˈswɒləʊ/", "lose my voice", "sweat /swet/"]),
       ("Feeling ill", ["You poor thing!", "I feel weak and tired.", "My muscles ache.", "Take it easy.", "Get well soon!", "Bless you!"]),
       ("Giving advice", ["You should + verb", "You ought to + verb", "Why don't you + verb?", "Maybe you should…", "That's not a bad idea.", "It might work for you."]),
       ("Questions", ["Are you OK?", "Have you been to the doctor's?", "Are you taking anything for it?"])]

def gaps(prefix, items, w=150):
    rows = ""
    for n, (t, acc, h, why) in enumerate(items, 1):
        k = "%s_%d" % (prefix, n); K[k] = acc; HINT[k] = h; WHY[k] = why
        parts = t.split("___")
        rows += '<div class="row">%s%s</div>' % (parts[0] + inp(k, w, "…") + parts[1], fb(k))
    return rows

S = []
IMG = "img/"
PICS = [("a", "an inhaler"), ("b", "a cat"), ("c", "flowers"), ("d", "a thermometer"), ("e", "some aspirin"), ("f", "honey & lemon"), ("g", "oysters"), ("h", "a bed"), ("i", "tissues")]
BOX = ["an allergy", "asthma", "the flu", "hay fever", "a headache", "a nosebleed", "a sore throat", "a temperature", "an upset stomach"]
ANS1 = {"a": ["asthma"], "b": ["an allergy", "asthma"], "c": ["hay fever", "an allergy"], "d": ["a temperature"], "e": ["a headache"], "f": ["a sore throat"], "g": ["an upset stomach"], "h": ["the flu"], "i": ["a nosebleed", "hay fever", "the flu"]}
WHY1 = {"a": "an inhaler helps you breathe → asthma", "b": "cats often cause allergies", "c": "flowers / pollen cause hay fever", "d": "a thermometer measures temperature", "e": "aspirin helps with the pain", "f": "honey and lemon help a sore throat", "g": "oysters can cause an upset stomach", "h": "you stay in bed when you have the flu", "i": "tissues help you clean the blood from a nosebleed"}
grid = ""
for l, name in PICS:
    k = "v1_" + l; K[k] = ANS1[l]; HINT[k] = "З чим пов'язаний цей предмет? Що лікує або що викликає?"; WHY[k] = WHY1[l]
    EMO = {"a": "🫁", "b": "🐈", "c": "🌸", "d": "🌡️", "e": "💊", "f": "🍯🍋", "g": "🦪", "h": "🛏️", "i": "🤧"}
    grid += '<div class="pic"><div style="font-size:44px;line-height:1.2">%s</div><div style="font-weight:600;margin-bottom:4px">%s) %s</div>%s%s</div>' % (EMO[l], l, e(name), sel(k, BOX, 170), fb(k))
S.append(("1", 
 '<div class="bsec">Vocabulary · Illnesses and health problems</div>'
 '<p class="ins"><b class="x">1</b>Match the health problems in the box to the things (a–i) they relate to. <span class="ua">До кожної речі (a–i) виберіть проблему зі здоров\'я, з якою вона пов\'язана.</span></p>'
 '<div class="box">' + " · ".join(BOX) + '</div><div class="pics">' + grid + '</div>' + ctl("v1")))
S.append(("2", '<div class="bsec">Explain your choices</div>'
 '<p class="ins"><b class="x">2</b>Work in pairs. Compare your answers and explain your choices. <span class="ua">Поясніть свій вибір учительці.</span></p>'
 '<div class="card">💬 <i>The inhaler <b>has to do with</b> asthma, because… · Flowers <b>relate to</b> hay fever, because…</i></div>' + ta("x2", "a — asthma, because…", 60)))
S.append(("3", '<div class="bsec">Discuss</div>'
 '<p class="ins"><b class="x">3</b>Discuss the questions with your teacher. <span class="ua">Обговоріть питання з учителькою.</span></p>'
 '<p class="ins">• Which of the health problems in Exercise 1 do you think is the most / least serious? Why?</p>' + ta("x3a", "", 44) +
 '<p class="ins">• Do you know anyone who suffers from hay fever, asthma or an allergy? How does it affect them?</p>' + ta("x3b", "", 44) +
 '<p class="ins">• Can you remember the last time you had any of the other health problems in the box?</p>' + ta("x3c", "", 44)))
SYM = [("It happens every spring. It's horrible. <b>My eyes get red and sore</b> and I <b>sneeze</b> all the time.", "hay fever"),
       ("I think it's because of something I ate. <b>I was sick</b> three times last night – and I still feel awful today.", "an upset stomach"),
       ("If I eat any kind of chocolate, I <b>get a horrible red rash</b> all over my body.", "an allergy"),
       ("I <b>get out of breath</b> very easily and I <b>cough</b> a lot at night.", "asthma"),
       ("I've had it all morning. I <b>can't concentrate on</b> anything. I took some aspirin earlier, but they <b>didn't work</b>.", "a headache"),
       ("I feel awful. I've got a temperature, my <b>whole body aches</b>, I've got a horrible cough and I've <b>lost my appetite</b>.", "the flu"),
       ("It hurts when I <b>swallow</b> – and I'm <b>losing my voice</b> as well.", "a sore throat"),
       ("I sometimes just suddenly get them. I don't know why. On bad days, they can <b>last</b> for up to 20 minutes!", "a nosebleed"),
       ("It was 38 degrees the last time I checked. I feel hot and cold and I'm <b>sweating</b> a lot as well.", "a temperature")]
rows = ""
for n, (t, a) in enumerate(SYM, 1):
    k = "v4_%d" % n; K[k] = [a]; HINT[k] = "Знайдіть ключові слова, виділені жирним."; WHY[k] = a
    rows += '<div class="row">%d %s<br>%s%s</div>' % (n, t, sel(k, BOX, 190), fb(k))
S.append(("4", '<div class="bsec">Symptoms</div>'
 '<p class="ins"><b class="x">4</b>Check you understand the words and phrases in bold. Then match the symptoms to a health problem in Exercise 1. <span class="ua">Перевірте, чи розумієте слова, виділені жирним. Потім виберіть, до якої проблеми з вправи 1 належать симптоми.</span></p>' + rows + ctl("v4")))
S.append(("5", '<div class="bsec">Explain, act or draw</div>'
 '<p class="ins"><b class="x">5</b>Your teacher explains, acts or draws five words / phrases in bold from Exercise 4. Close Exercise 4 and guess. Then change roles: you explain, your teacher guesses. <span class="ua">Учителька пояснює, показує або малює п\'ять виразів з вправи 4, а ви вгадуєте (вправу 4 не підглядайте). Потім навпаки.</span></p>'
 '<div class="card">B: <i>This means you don\'t want to eat, you don\'t feel hungry.</i><br>A: <i>I\'ve lost my appetite.</i><br>B: <i>Right.</i></div>'))
# Ex 6
qs = ["What problems do they have?", "What extra information do you hear about the problems?", "What advice are they given?", "Do they take the advice?"]
rows = '<table class="t6"><tr><th></th><th>Conversation 1</th><th>Conversation 2</th></tr>' + "".join(
    '<tr><td>%d %s</td><td>%s</td><td>%s</td></tr>' % (i, e(q), ta("l6_%da" % i, "", 40), ta("l6_%db" % i, "", 40)) for i, q in enumerate(qs, 1)) + '</table>'
S.append(("6", '<div class="bsec">Listening</div>'
 '<p class="ins"><b class="x">6</b>🎧 Listen to two conversations where people talk about how they are feeling. Answer the questions for each conversation. Short notes are OK. '
 '<span class="ua">Послухайте два діалоги. Коротко дайте відповідь для кожного діалогу.</span></p>' + AUD + rows))
# Ex 7
L7 = [("Oh no! ___. Are you sure it's not just a cold?", ["you poor thing"], "Співчуття: «бідненька!» — три слова, перше you.", "You poor thing! — Бідненька!"),
      ("I just feel really ___ all the time.", ["weak and tired"], "Два прикметники через and: слабка і…", "weak and tired."),
      ("No-one will thank you if you ___ it.", ["stay and spread"], "Залишишся і… поширюватимеш (вірус).", "stay and spread — залишитися й поширювати."),
      ("Well, you take it easy and ___.", ["get well soon"], "Побажання хворому.", "Get well soon! — Одужуй!"),
      ("I always get like this at this ___.", ["time of year"], "У цю пору…", "at this time of year — у цю пору року."),
      ("I really want to rub them, but that just ___.", ["makes them worse", "make them worse"], "Робить їх (очі) гіршими.", "makes them worse."),
      ("That's not ___, actually.", ["a bad idea"], "Непогана…", "That's not a bad idea. — Непогана ідея."),
      ("You never know. It might ___.", ["work for you"], "Може, тобі допоможе: …для тебе.", "It might work for you.")]
rows = "".join('<p class="sub">%s</p>' % s + gaps("l7", L7[i:i + 4], 200).replace('class="row"', 'class="row"') if False else "" for i, s in [])
K7 = {}
r1 = gaps("l7", L7, 200)
S.append(("7", '<div class="bsec">Listen again</div>'
 '<p class="ins"><b class="x">7</b>🎧 Listen again and complete the sentences with <b>three words</b> in each space. Contractions like <i>don\'t</i> count as one word. '
 '<span class="ua">Послухайте ще раз і допишіть по три слова. Речення 1–4 — діалог 1, 5–8 — діалог 2.</span></p>' + AUD + r1 + ctl("l7")))
# Ex 8
S.append(("8", '<div class="bsec">Grammar · Giving advice</div>'
 '<div class="card"><b>Giving advice</b><br>We use three main structures to give advice — to say what we think is the best thing to do. They all mean basically the same thing.<br><br>'
 '🔹 <b>You should</b> + verb · 🔹 <b>You ought to</b> + verb · 🔹 <b>Why don\'t you</b> + verb?<br><span class="ua">should — без to · ought — з to · Maybe… робить пораду м\'якшою</span></div>'
 '<p class="ins"><b class="x">8</b>Complete the sentences from the conversations with one word in each space. The first letters are given. <span class="ua">Допишіть по одному слову. Перші літери вже є.</span></p>'
 + gaps("g8", [("1 Maybe you s___ go home and get some rest.", ["should", "hould"], "Пізніше в боксі: you s… + verb.", "should + verb, без to."),
               ("2 W___ get some sunglasses to protect your eyes a bit?", ["why don't you", "hy don't you", "why do not you"], "Три слова: W… d… y…?", "Why don't you…? — м'яка порада."),
               ("3 Maybe you o___ try it.", ["ought to", "ught to"], "Два слова: o… t…", "ought to + verb.")], 170) + ctl("g8")))
# Ex 9
N9 = [("1 That leg looks really bad! I think you ___ see a doctor about that.", ["should"], "Після пропуску дієслово без to.", "should see."),
      ("2 Maybe you ___ to just go to bed early tonight and get some rest.", ["ought"], "Після пропуску стоїть to.", "ought to go."),
      ("3a You really ___ make an appointment.", ["should"], "Дієслово без to.", "should make."),
      ("3b ___ don't you call the doctor now and see if you can go in tomorrow?", ["why"], "… don't you…? — питання-порада.", "Why don't you…?"),
      ("4 I don't think you ___ go out if you're not feeling very well.", ["should"], "Дієслово без to.", "I don't think you should…"),
      ("5 It's a big decision. Why ___ you think about it for a few days?", ["don't"], "Why … you…?", "Why don't you…?"),
      ("6a What ___ we do about the cat?", ["should"], "Питання: що нам слід зробити?", "What should we do?"),
      ("6b If you have an allergy to him, maybe we ___ think about finding him another home.", ["should"], "Дієслово без to.", "we should think."),
      ("7 That cough doesn't sound good. Maybe you ought ___ take something for it.", ["to"], "ought + ?", "ought to."),
      ("8a A: It's not right, the way he talks to you. You ___ to complain about it.", ["ought"], "Далі стоїть to.", "ought to complain."),
      ("8b B: I know I ___, but I'm worried everything will just take longer if I do.", ["should"], "«Я знаю, що мені слід».", "I know I should."),
      ("8c A: Well, if you feel like that, why don't ___ just change your doctor?", ["you"], "Why don't … ?", "why don't you…?")]
S.append(("9", '<div class="bsec">Practice · advice</div>'
 '<p class="ins"><b class="x">9</b>Complete the sentences with one word in each space. <span class="ua">Підказка: дивіться, що стоїть праворуч від пропуску. «__ to» → ought; «__ + дієслово» → should; «__ you…?» → why don\'t.</span></p>'
 + gaps("g9", N9, 110) + ctl("g9")))
# Ex 10
P10 = ["I'm really unfit.", "I'm really tired. I'm not sleeping well at the moment.", "I feel quite depressed for some reason.", "My knee really hurts.", "I'm really worried about my exams.", "My parents don't give me enough money."]
S.append(("10", '<div class="bsec">You are the doctor</div>'
 '<p class="ins"><b class="x">10</b>Decide what advice to give in each situation. Use a different structure each time. <span class="ua">Дайте пораду в кожній ситуації — щоразу іншою конструкцією.</span></p>'
 + "".join('<p class="ins"><span class="q">%d</span>%s</p>%s' % (i, e(p), ta("a10_%d" % i, "You should… / Why don't you…?", 44)) for i, p in enumerate(P10, 1))))
# Ex 11–12
AN = {"a": "Yes. The doctor gave me some tablets the other day.", "b": "No, not really. I've got a terrible headache.", "c": "No, not yet, but I've got an appointment this afternoon.",
      "d": "No, not really. I'm just drinking lots of water. That's all.", "e": "Yes, I went yesterday. He just told me to go home and take it easy.", "f": "No, not really. I've got a bit of a cold."}
M11 = [("a", "3 Are you taking anything for it?"), ("b", "1 Are you OK?"), ("c", "2 Have you been to the doctor's about it?"), ("d", "3 Are you taking anything for it?"), ("e", "2 Have you been to the doctor's about it?"), ("f", "1 Are you OK?")]
Q11 = ["1 Are you OK?", "2 Have you been to the doctor's about it?", "3 Are you taking anything for it?"]
rows = ""
for letter, q in M11:
    k = "m11_" + letter; K[k] = [q]; HINT[k] = "Подумайте: це відповідь про самопочуття, про лікаря чи про ліки?"; WHY[k] = "✓ " + q
    rows += '<div class="row"><b>%s</b> %s<br>%s%s</div>' % (letter, e(AN[letter]), sel(k, Q11, 300), fb(k))
S.append(("11", '<div class="bsec">Developing conversations · Common questions about illness</div>'
 '<div class="card">When someone isn\'t very well, we often ask them common fixed questions. Usually the answers people give are also quite fixed.</div>'
 '<p class="ins"><b class="x">11</b>Match each question (1–3) with two possible answers (a–f). <span class="ua">До кожного питання — дві відповіді.</span></p>'
 + rows + ctl("m11") +
 '<p class="ins"><b class="x">12</b>Think of one more possible answer to each question. <span class="ua">Придумайте ще одну відповідь до кожного питання — про себе.</span></p>'
 + "".join('<p class="ins">%s</p>%s' % (e(q), ta("b12_%d" % i, "", 40)) for i, q in enumerate(Q11, 1))))
# Ex 13–14
S.append(("13", '<div class="bsec">Conversation practice</div>'
 '<p class="ins"><b class="x">13–14</b>Imagine you have a health problem. Decide how serious it is, what the symptoms are, if you\'ve been to the doctor\'s or taken anything for it. Then role-play with your teacher. Start with: <i>Are you OK?</i> Then change roles. '
 '<span class="ua">Уявіть, що у вас проблема зі здоров\'ям. Подумайте: наскільки серйозно, які симптоми, чи були в лікаря, чи щось приймаєте. Потім рольова гра з учителькою, а далі міняємося ролями.</span></p>'
 '<div class="card"><b>Plan</b><br>A: <i>Are you OK?</i> → B: problem + symptoms<br>A: <i>Have you been to the doctor\'s? Are you taking anything for it?</i><br>A: advice — <i>should / ought to / why don\'t you</i> → B: <i>That\'s not a bad idea… / Maybe you\'re right.</i><br>A: <i>Take it easy. Get well soon!</i></div>'
 + ta("r13", "My problem: … Symptoms: … Doctor? … Taking anything? …", 70)
 + '<div style="margin-top:20px">%s</div>' % (SELF % "Я можу розпитати, що в людини болить, і дати пораду: should, ought to, why don't you.")))

KEYS = {"1","4","6","7","8","9","10","11-12"}
BK = {"1": "1", "2": "2-3", "3": "2-3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9", "10": "10", "11": "11-12", "13": "13-14"}
S2 = []
for key, body in S:
    if False and key in BK:  # 28.12 Vale: no coursebook screenshots, everything typed out
        i = body.index('<div class="bsec">'); j = body.index('</div>', i) + 6
        body = body[:j] + '<div class="bkw"><img class="bk" src="%sex_%s.jpg" alt="Outcomes p.80-81, exercise %s"></div>' % (IMG, BK[key], key) + (('<details class="key"><summary>✅ Answers</summary><img class="bk" src="%skey_ex_%s.jpg" alt="answers"></details>' % (IMG, BK[key])) if BK[key] in KEYS else '') + '<p class="ans">✏️ Your answers ↓</p>' + body[j:]
    S2.append((key, body))
S = S2
JS = r"""document.head.insertAdjacentHTML("beforeend",`<style>
.bkw{background:#fff;border:1px solid #e6e6e6;border-radius:8px;padding:6px;margin:6px 0 4px;box-shadow:0 1px 4px rgba(0,0,0,.06)}.bk{width:100%;display:block}.key{margin:4px 0 8px}.key summary{cursor:pointer;font-weight:700;color:#1450c8;padding:8px 0;min-height:36px}.ans{font-weight:600;color:#2b8185;margin:10px 0 4px}.hero{width:100%;border-radius:10px;margin:0 0 10px}.box{border:1.5px solid #c8c9cb;border-radius:6px;padding:8px 12px;margin:8px 0;font-size:15.5px}.pics{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}@media(max-width:640px){.pics{grid-template-columns:repeat(2,1fr)}}.pic{background:#fff;border:1px solid #e3e8e8;border-radius:8px;padding:6px;text-align:center}.pic img{width:100%;max-height:150px;object-fit:contain}.pic select{width:100%!important}.card{background:#effafa;border:1.5px dashed #3fa9ad;border-radius:8px;padding:10px 14px;margin:12px 0}
table.t6{width:100%;border-collapse:collapse;margin:8px 0}table.t6 td,table.t6 th{border:1px solid #dfe8e8;padding:6px;vertical-align:top;font-size:15px}table.t6 th{background:#e6f4f4}
textarea.g{overflow:hidden;resize:vertical;width:100%}
</style>`);
const HINT=__HINT__;const WHY=__WHY__;
function fbk(k,ok,txt){const f=$("fb_"+k);if(!f)return;f.className="fb show "+(ok?"ok":"no");f.querySelector(".h").innerHTML=ok?(WHY[k]&&WHY[k].startsWith("✓")?WHY[k]:"✓ "+(WHY[k]||"")):"✗ "+(HINT[k]||"Спробуйте ще раз.")}
document.querySelectorAll("main select.g").forEach(s=>{const o=[...s.options].slice(1);if(o.length>2){o.sort(()=>Math.random()-.5);o.forEach(x=>s.appendChild(x))}});
function grow(t){t.style.height="auto";t.style.height=Math.max(t.scrollHeight+2,40)+"px"}
document.addEventListener("input",e=>{if(e.target.tagName==="TEXTAREA")grow(e.target)});
window.afterFill=()=>{document.querySelectorAll("textarea.g").forEach(grow)};
""".replace("__HINT__", json.dumps(HINT, ensure_ascii=False)).replace("__WHY__", json.dumps(WHY, ensure_ascii=False))
SK = {"v1": "vocabulary", "v4": "vocabulary", "l7": "listening", "g8": "grammar:Giving advice", "g9": "grammar:Giving advice", "m11": "speaking"}
html = page("9.1", "Under the weather", "LESSON", "Я можу описати проблеми зі здоров'ям, розпитати, як людина почувається, і дати пораду.",
            "Outcomes Pre-int 9.1 Under the weather · Lesson 19.12", CODE, S, K, VOC, acc="#3fa9ad", acc2="#e6f4f4", dark="#2b8185", grad2="#5cc1c4", footer="", extra_js=JS, skills=SK)
UA = [(">Check<", ">Перевірити<"), ("Next step", "Наступний крок"), ("Send to my teacher", "Надіслати вчительці"), ("Well done", "Чудово"),
      ("Vocabulary of this lesson", "Слова цього уроку"), ("click to hide / show", "натисніть, щоб сховати / показати"), ("Try again", "Спробуйте ще раз"),
      ("Lesson outcome", "Мета"), ("Self-assessment", "Самооцінка"), ("0 = I need more practice, 5 = I know this well.", "0 = треба ще потренуватися, 5 = знаю це добре."),
      ("Questions for your teacher (optional)", "Питання до вчительки (якщо є)"), ("Teacher’s comment", "Коментар вчительки"), (">LESSON<", ">УРОК<"),
      ("Saving…", "Зберігаю…"), ('"Saved ✓ "', '"Збережено ✓ "'), ('"Your answers save automatically."', '"Відповіді зберігаються автоматично."'), ("Loading…", "Завантаження…")]
for a, b in UA: html = html.replace(a, b)
from oa_pre_9_1_scripts import T53_1, T53_2
_dl = lambda L: "".join('<p style="margin:2px 0"><b>%s:</b> %s</p>' % (w, e(t)) for w, t in L)
_SCR = ('<details class="ascr" style="margin:8px 0;border:1.5px solid #3fa9ad;border-radius:8px;padding:6px 12px;background:#f7fcfc"><summary style="cursor:pointer;font-weight:600;color:#2b8185;min-height:36px;padding:4px 0">📄 Audio script — open after you listen · Скрипт аудіо (відкрийте після прослуховування)</summary>'
        '<p style="margin:6px 0 2px"><b>Conversation 1</b> (A and B — the flu)</p>' + _dl(T53_1) + '<p style="margin:10px 0 2px"><b>Conversation 2</b> (C and D — hay fever)</p>' + _dl(T53_2) + '</details>')
_M = 'track53-2.mp3" style="width:100%"></audio></div>'
html = html.replace(_M, _M + _SCR)
open(OUT, "w").write(html); print("ok", OUT, len(html))
