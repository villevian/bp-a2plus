# -*- coding: utf-8 -*-
"""Outcomes Pre-Intermediate (2nd ed.) · Unit 9 · Under the weather — homework after the lesson of 15.12.2026.
Focus from the lesson: pronunciation of known words (spelling-based "inner voice"), ache vs pain, I've got + illness.
1 read & listen · 2 sounds (ch=[k], -ture, th) · 3 ache or pain · 4 say it in English · 5 what's wrong? · ★6 voice · 7 before class (track 53)
Usage: python3 build_out_9-1_hw.py OUT_FILE [STUDENT_CODE]
"""
import sys, json, html as H
from bp_page import page, fb, sel, inp, ta, ctl, SELF
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
K, HINT, WHY = {}, {}, {}
e = lambda s: H.escape(s, quote=True)
def say(text, label="▶ Listen"):
    return '<button class="tts" type="button" data-say="%s">%s</button>' % (e(text), label)

VOC = [("Health problems", ["an allergy", "asthma /ˈæsmə/", "the flu", "hay fever", "a headache /ˈhedeɪk/", "a nosebleed", "a sore throat /ˌsɔː ˈθrəʊt/", "a temperature /ˈtemprətʃə/", "an upset stomach /ˈstʌmək/"]),
       ("Pain", ["ache /eɪk/ — ниючий біль", "pain — будь-який біль", "sharp / severe / mild pain", "It aches. · It hurts."]),
       ("Phrases", ["I feel under the weather.", "I've got a runny / blocked nose.", "I get out of breath /breθ/.", "I've lost my appetite /ˈæpɪtaɪt/.", "cough /kɒf/ — кашель", "Get well soon!"])]

S = []
# ---------- 1 read & listen ----------
P1 = "On Monday morning I woke up and felt under the weather. I had a headache and a sore throat, and my nose was blocked."
P2 = "By lunchtime I had a temperature, too. My whole body ached, I had a terrible cough and I lost my appetite."
P3 = "My colleague said, \"It sounds like the flu. Go home, drink tea with honey and lemon, and stay in bed.\" So I did."
P4 = "Now I feel much better. My throat is not so sore, and my temperature is normal. Mind over matter!"
txt = "".join('<p class="rp">%s %s</p>' % (say(p, "▶"), e(p)) for p in [P1, P2, P3, P4])
Q1 = [("What problems did she have in the morning?", ["a headache, a sore throat and a blocked nose", "a nosebleed and an upset stomach", "hay fever and asthma"], "Перечитайте перший абзац.", "Headache, sore throat, blocked nose — перший абзац."),
      ("What did her colleague think it was?", ["the flu", "an allergy", "asthma"], "Що сказала колега: It sounds like…?", "It sounds like the flu."),
      ("What helped her?", ["tea with honey and lemon, and bed", "aspirin and work", "a thermometer and oysters"], "Що порадила колега?", "Honey and lemon + stay in bed.")]
rows = ""
for n, (q, opts, h, w) in enumerate(Q1, 1):
    k = "r1_%d" % n; K[k] = [opts[0]]; HINT[k] = h; WHY[k] = w
    rows += '<div class="row"><b>%d.</b> %s%s%s</div>' % (n, e(q), "".join('<label class="opt"><input type="radio" name="%s" data-k="%s" value="%s"> %s</label>' % (k, k, e(o), e(o)) for o in opts), fb(k))
S.append(("1", '<div class="bsec">Read and listen</div>'
 '<p class="ins"><b class="x">1</b><b>A</b> Press ▶ and read at the same time — eyes and ears together. Then press ▶ again and read <b>aloud</b> with the voice. '
 '<span class="ua">Натисніть ▶ і читайте одночасно — очима й вухами. Потім ще раз ▶ і читайте вголос разом із голосом. Так у голові «записується» правильна вимова слова, а не та, яку ми вигадуємо, коли читаємо по буквах.</span></p>'
 '<div class="card">' + say(" ".join([P1, P2, P3, P4]), "▶ Listen to the whole text") + ' <button class="tts slow" type="button" data-say="%s" data-rate="0.7">🐢 Slow</button>' % e(" ".join([P1, P2, P3, P4])) + txt + '</div>'
 '<p class="ins"><b>B</b> Answer the questions. <span class="ua">Дайте відповідь на питання.</span></p>' + rows + ctl("r1", "chkRad")))

# ---------- 2 sounds ----------
SND = {"k": "[k] — як «к»", "ture": "/tʃə/ — як «чє»", "th": "/θ/ — язик між зубами"}
W2 = [("stomach", "k", "ch у кінці слова грецького походження читається як [k].", "stomach /ˈstʌmək/ — ch = [k]."),
      ("temperature", "ture", "Як закінчується слово: «-туре» чи інакше?", "temperature /ˈtemprətʃə/ — -ture = /tʃə/, а другий склад майже зникає."),
      ("throat", "th", "Звук, якого немає в українській: кінчик язика між зубами.", "throat /θrəʊt/ — th = /θ/, oa = /əʊ/."),
      ("headache", "k", "ache — це не «аче».", "headache /ˈhedeɪk/ — ache = /eɪk/."),
      ("nature", "ture", "Закінчення як у temperature.", "nature /ˈneɪtʃə/."),
      ("thermometer", "th", "Перша буква — th.", "thermometer /θəˈmɒmɪtə/."),
      ("chemistry", "k", "Як у technology і stomach.", "chemistry /ˈkemɪstri/ — ch = [k]."),
      ("picture", "ture", "-ture в кінці.", "picture /ˈpɪktʃə/."),
      ("breath", "th", "Не brave! Подивіться на останні букви.", "breath /breθ/ — th у кінці."),
      ("toothache", "k", "Два слова: tooth + ache. Подумайте про кінець.", "toothache /ˈtuːθeɪk/ — і /θ/, і [k] = ache.")]
rows = ""
for n, (w, s, h, why) in enumerate(W2, 1):
    k = "s2_%d" % n; K[k] = [SND[s]]; HINT[k] = h; WHY[k] = why
    rows += '<div class="row">%d. %s <b class="w">%s</b> %s%s</div>' % (n, say(w, "▶"), w, sel(k, list(SND.values()), 230), fb(k))
S.append(("2", '<div class="bsec">Sounds</div>'
 '<p class="ins"><b class="x">2</b>Press ▶, listen and repeat each word 3 times. Then choose the <b>special sound</b> in it. '
 '<span class="ua">Натисніть ▶, послухайте й повторіть слово 3 рази. Потім оберіть, який «особливий» звук у ньому є.</span></p>'
 '<div class="card">💡 <b>ch</b> часто = [k]: <i>stomach, ache, chemistry, technology</i> · <b>-ture</b> = /tʃə/: <i>temperature, nature</i> · <b>th</b> = /θ/: <i>throat, breath</i></div>' + rows + ctl("s2")))

# ---------- 3 ache or pain ----------
A3 = [("I've got a terrible head___. I need some aspirin.", ["ache"], "Голова — одне з п'яти слів, з якими буває ache.", "headache — так, з ache."),
      ("I've got a ___ in my kidney.", ["pain"], "Kidney ache не кажуть. Що тоді?", "a pain in my kidney — kidney ache не буває."),
      ("She can't eat anything. She's got stomach___.", ["ache"], "Шлунок — з ache.", "stomachache."),
      ("Ouch! I've got a sharp ___ in my knee.", ["pain"], "sharp (різкий) — це характер болю. Ache — ниючий.", "sharp pain — різкий біль."),
      ("I sat at my desk all day and now I've got back___.", ["ache"], "Спина — з ache.", "backache."),
      ("My hand hurts. I've got a ___ in my hand.", ["pain"], "hand ache не кажуть.", "a pain in my hand."),
      ("I'm going to the dentist — I've got tooth___.", ["ache"], "Зуб — з ache.", "toothache."),
      ("My whole body ___s. I think it's the flu.", ["ache"], "Тут потрібне дієслово «нити, боліти».", "ache — ще й дієслово: my body aches.")]
rows = ""
for n, (t, acc, h, w) in enumerate(A3, 1):
    k = "a3_%d" % n; K[k] = acc; HINT[k] = h; WHY[k] = w
    a, b = t.split("___")
    rows += '<div class="row">%d. %s %s %s%s</div>' % (n, e(a), sel(k, ["ache", "pain"], 110), e(b), fb(k))
S.append(("3", '<div class="bsec">ache or pain?</div>'
 '<p class="ins"><b class="x">3</b>Choose <b>ache</b> or <b>pain</b>. <span class="ua">Оберіть ache чи pain.</span></p>'
 '<div class="card">🔹 <b>ache</b> — ниючий, несильний біль. Тільки з 5 словами: <i>head, stomach, back, tooth, ear</i> + ache. Ще й дієслово: <i>it aches</i>.<br>'
 '🔹 <b>pain</b> — будь-який біль, з будь-якою частиною тіла: <i>a pain in my kidney / hand / knee</i>; <i>sharp, severe, mild pain</i>.</div>' + rows + ctl("a3")))

# ---------- 4 say it in English ----------
T4 = [("I've got a ___ throat.", ["sore"], "Не sick! Слово, яке йде разом із throat.", "a sore throat — хворе, запалене горло.", "У мене болить горло."),
      ("I've got a ___ nose.", ["blocked", "stuffy"], "Ніс не тече, а «закритий».", "a blocked nose — закладений ніс (a runny nose — коли тече).", "У мене закладений ніс."),
      ("I've got a ___ nose.", ["runny"], "Тече — від слова run.", "a runny nose — нежить, тече з носа.", "У мене тече з носа."),
      ("I've got a ___ in my back.", ["pain"], "Не I have pain — потрібен артикль a і слово «біль».", "I've got a pain in my back.", "У мене болить спина."),
      ("I've got a ___ headache.", ["strong", "severe", "terrible", "bad"], "Сильний — strong, severe, terrible або bad.", "a strong / severe / bad headache.", "У мене сильно болить голова."),
      ("I've got a ___. It was 38 degrees this morning.", ["temperature", "fever"], "Не «it is fever» — I've got a …", "I've got a temperature / a fever.", "У мене температура."),
      ("I think it's ___ flu.", ["the"], "Перед flu — особливий артикль.", "the flu — завжди з the.", "Думаю, це грип."),
      ("I feel under the ___.", ["weather"], "Ідіома з уроку.", "under the weather — нездужаю.", "Я погано почуваюся.")]
rows = ""
for n, (t, acc, h, w, ua) in enumerate(T4, 1):
    k = "t4_%d" % n; K[k] = acc; HINT[k] = h; WHY[k] = w
    a, b = t.split("___")
    rows += '<div class="row">%d. 🇺🇦 <b>%s</b><br>%s %s %s%s</div>' % (n, ua, e(a), inp(k, 140, "…"), e(b), fb(k))
S.append(("4", '<div class="bsec">Say it in English</div>'
 '<p class="ins"><b class="x">4</b>Read the Ukrainian sentence. Write ONE word in English. These are your sentences from the lesson — now say them like a native speaker. '
 '<span class="ua">Прочитайте речення українською і допишіть ОДНЕ слово англійською. Це ваші фрази з уроку — тепер так, як скаже носій.</span></p>' + rows + ctl("t4")))

# ---------- 5 what's wrong ----------
DX = ["hay fever", "an allergy", "asthma", "the flu", "a sore throat", "an upset stomach", "a nosebleed", "a headache"]
C5 = [("My head hurts so much that I can't look at my computer screen.", "a headache", "Що болить — head?", "Head hurts → a headache."),
      ("Every April, when the trees are green, I start sneezing and my eyes get red.", "hay fever", "Весна, дерева, чхання, очі — що це?", "Spring + sneezing + red eyes → hay fever."),
      ("I ate fish at a new restaurant. In the night I was sick twice.", "an upset stomach", "Щось з'їла — і погано в животі.", "Bad food → an upset stomach."),
      ("When I run for the bus, I get out of breath and I can't stop coughing.", "asthma", "Важко дихати + кашель.", "Out of breath + cough → asthma."),
      ("I've got a temperature, my whole body aches and I can't get out of bed.", "the flu", "Температура + все тіло болить + ліжко.", "Temperature + aches + bed → the flu."),
      ("It hurts when I swallow, and I'm losing my voice.", "a sore throat", "Болить, коли ковтаєш, — що?", "Swallow + voice → a sore throat."),
      ("I touched the cat and now I've got a red rash on my hands.", "an allergy", "Кіт + висип — реакція організму.", "Cat + rash → an allergy."),
      ("There's blood on my tissue again. It sometimes lasts for ten minutes.", "a nosebleed", "blood — кров. Звідки?", "Blood + tissue → a nosebleed.")]
rows = ""
for n, (t, a, h, w) in enumerate(C5, 1):
    k = "c5_%d" % n; K[k] = [a]; HINT[k] = h; WHY[k] = w
    rows += '<div class="row">%d. %s <i>%s</i><br>%s%s</div>' % (n, say(t, "▶"), e(t), sel(k, DX, 200), fb(k))
S.append(("5", '<div class="bsec">What\'s wrong with them?</div>'
 '<p class="ins"><b class="x">5</b>Listen and read. What\'s the health problem? <span class="ua">Послухайте й прочитайте. Що за проблема зі здоров\'ям?</span></p>' + rows + ctl("c5")))

# ---------- ★6 voice ----------
S.append(("6", '<div class="bsec">★ Speaking</div>'
 '<p class="ins"><b class="x">6</b>Optional. Record ONE voice message in Telegram (about 1 minute). Start with: <i>I\'m feeling a bit under the weather…</i> '
 'Say what\'s wrong, how long you\'ve had it and what you\'re doing to get better. Use 5 words from the lesson.</p>'
 '<p class="ua">Необов\'язково. Запишіть одне голосове в Telegram (≈1 хвилина). Почніть з «I\'m feeling a bit under the weather…». Що болить, як давно й що робите, щоб одужати. Використайте 5 слів з уроку. Помилки можна!</p>'
 + ta("x6", "My 5 words: …", 44)))


D7 = [[('A', 'Hi, how are you?'), ('B', 'Not very well, actually. I think I have the flu.'), ('A', "Oh no! You poor thing! Are you sure it's not just a cold?"), ('B', "It might be, I suppose, but it doesn't feel like it. I've had it for a few days now. I just feel really weak and tired all the time and my muscles ache a lot."), ('A', 'That sounds horrible. Maybe you should go home and get some rest.'), ('B', "Yes, maybe you're right."), ('A', 'No-one will thank you if you stay and spread it!'), ('B', "That's true. Could you tell Mr Einhoff I'm sick?"), ('A', 'Yes, of course.'), ('B', 'Oh, and could you give him my homework?'), ('A', 'Yeah, of course.'), ('B', 'Thanks.'), ('A', 'No problem. Well, you take it easy and get well soon.'), ('B', "I'll try! Bye."), ('A', 'Bye. See you.')], [('D', 'Atchoo!'), ('C', 'Bless you!'), ('D', "Oh! I am sorry! That's the fifth time in as many minutes!"), ('C', "That's OK."), ('D', "I always get like this at this time of year! It's awful, because I hate winter, but then as soon as the sun comes out, I can't stop sneezing! And my eyes get really sore as well. I really want to rub them, but that just makes them worse!"), ('C', 'Oh, that sounds horrible. Are you taking anything for it?'), ('D', "Yes, I went to the chemist's last year and they recommended these pills so I take four of these every day, and they help, but they don't stop it completely."), ('C', "Well, why don't you get some sunglasses to protect your eyes a bit?"), ('D', "That's not a bad idea, actually … but I think I might feel a bit funny walking round in sunglasses all day!"), ('C', 'Yeah, I know what you mean, but maybe you ought to try it. You never know. It might work for you.'), ('D', 'Well, maybe if things get really bad.')]]
def dlg_html(n, lines):
    return '<div class="dlg7"><button class="tts2" type="button" data-d="%d">▶ Conversation %d</button></div>' % (n, n)
script7 = "".join('<p style="margin:2px 0"><b>%s:</b> %s</p>' % (w, e(t)) for w, t in D7[0]) + '<hr>' + "".join('<p style="margin:2px 0"><b>%s:</b> %s</p>' % (w, e(t)) for w, t in D7[1])
AUD7 = ('<div class="card">'
        '<p style="margin:4px 0"><b>Conversation 1</b></p><audio controls preload="none" src="../audio/track53-1.mp3" style="width:100%"></audio>'
        '<p style="margin:10px 0 4px"><b>Conversation 2</b></p><audio controls preload="none" src="../audio/track53-2.mp3" style="width:100%"></audio>'
        '<label style="font-size:14px;display:block;margin-top:8px">speed <select id="r7" onchange="document.querySelectorAll(\'audio\').forEach(x=>x.playbackRate=+this.value)" style="font:inherit;font-size:14px"><option value="0.85">slow</option><option value="1" selected>normal</option></select></label></div>')
ANS7 = ("<b>Conversation 1:</b> flu (maybe a cold) · has had it for a few days, feels weak and tired, muscles ache · advice: go home and get some rest · yes, she’ll go home.<br>"
        "<b>Conversation 2:</b> hay fever (an allergy) · every year when the sun comes out, keeps sneezing, eyes are sore · takes pills from the chemist’s; advice: wear sunglasses · maybe — only if things get really bad.")
# ---------- 7 before class ----------
L7 = ["What problems do they have?", "What extra information do you hear about the problems?", "What advice are they given?", "Do they take the advice?"]
rows = "".join('<p class="ins"><span class="q">%d</span>%s</p>%s' % (i, e(q), ta("l7_%d" % i, "Conversation 1: …  Conversation 2: …", 52)) for i, q in enumerate(L7, 1))
S.append(("7", '<div class="bsec">Before our next lesson</div>'
 '<p class="ins"><b class="x">7</b>Listen to two conversations where people talk about how they are feeling (Outcomes, track 53). Answer the questions for each conversation. Short notes are OK. '
 '<span class="ua">Послухайте два діалоги про самопочуття (Outcomes, трек 53). Натисніть ▶. Слухайте двічі; текст відкривайте лише після відповідей. Дайте короткі відповіді для кожного діалогу. З цього почнемо наступний урок: listening і як давати поради.</span></p>'
 + AUD7 + rows + '<button class="btn l" onclick="model(\'m7s\')" style="margin-top:8px">📄 Open the text (after listening)</button><div class="model" id="m7s">' + script7 + '</div>'
 + ' <button class="btn l" onclick="model(\'m7a\')" style="margin-top:8px">Show answers</button><div class="model" id="m7a">' + ANS7 + '</div>'
 + '<div style="margin-top:20px">%s</div>' % (SELF % "Я можу розказати, що в мене болить, і правильно вимовляю слова headache, throat, temperature, stomach. Наскільки впевнено?")))

JS = r"""document.head.insertAdjacentHTML("beforeend",`<style>
.sit{display:block}.row .opt{display:block;margin:6px 0;padding:10px 12px;min-height:44px}
.card{background:#effafa;border:1.5px dashed #3fa9ad;border-radius:8px;padding:10px 14px;margin:12px 0}
.tts{border:1.5px solid #3fa9ad;background:#fff;color:#2b8185;border-radius:999px;padding:6px 12px;min-height:36px;font:600 14px inherit;font-family:inherit;cursor:pointer}
.tts.on{background:#3fa9ad;color:#fff}.rp{margin:10px 0;line-height:1.7}.w{font-size:18px;margin:0 6px}
textarea.g{overflow:hidden;resize:vertical}
</style>`);
const HINT=__HINT__;const D7=__D7__;let V7=[];function pick7(){const v=speechSynthesis.getVoices().filter(x=>/^en/i.test(x.lang));const gb=v.filter(x=>/en-GB/i.test(x.lang));const pool=gb.length>1?gb:v;V7=[pool[0]||null,pool[1]||pool[0]||null]}
try{pick7();speechSynthesis.addEventListener("voiceschanged",pick7)}catch(e){}
document.addEventListener("click",ev=>{const b=ev.target.closest(".tts2");if(!b)return;try{speechSynthesis.cancel();if(!V7.length)pick7();const L=D7[+b.dataset.d-1];const who=[...new Set(L.map(x=>x[0]))];const r=parseFloat((document.getElementById("r7")||{}).value||"0.9");let i=0;b.classList.add("on");
 const next=()=>{if(i>=L.length){b.classList.remove("on");return}const [w,t]=L[i++];const u=new SpeechSynthesisUtterance(t);u.lang="en-GB";const vv=V7[who.indexOf(w)%2];if(vv)u.voice=vv;u.pitch=who.indexOf(w)?0.85:1.1;u.rate=r;u.onend=next;u.onerror=()=>b.classList.remove("on");speechSynthesis.speak(u)};next()}catch(e){alert("Audio is not supported in this browser")}});
document.head.insertAdjacentHTML("beforeend","<style>.dlg7{display:inline-block;margin:4px 6px 4px 0}.tts2{border:1.5px solid #3fa9ad;background:#fff;color:#2b8185;border-radius:999px;padding:8px 16px;font:600 15px inherit;font-family:inherit;cursor:pointer}.tts2.on{background:#3fa9ad;color:#fff}</style>");
const WHY=__WHY__;
function fbk(k,ok,txt){const f=$("fb_"+k);if(!f)return;f.className="fb show "+(ok?"ok":"no");f.querySelector(".h").innerHTML=ok?"✓ "+(WHY[k]||""):"✗ "+(HINT[k]||"Спробуйте ще раз.")}
let VOICE=null;function pickVoice(){const v=speechSynthesis.getVoices();VOICE=v.find(x=>/en-GB/i.test(x.lang)&&/female|Libby|Sonia|Serena|Kate|Martha/i.test(x.name))||v.find(x=>/en-GB/i.test(x.lang))||v.find(x=>/^en/i.test(x.lang))||null}
try{pickVoice();speechSynthesis.onvoiceschanged=pickVoice}catch(e){}
document.addEventListener("click",ev=>{const b=ev.target.closest(".tts");if(!b)return;try{speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(b.dataset.say);u.lang="en-GB";if(VOICE)u.voice=VOICE;u.rate=parseFloat(b.dataset.rate||"0.9");b.classList.add("on");u.onend=u.onerror=()=>b.classList.remove("on");speechSynthesis.speak(u)}catch(e){alert("Audio is not supported in this browser")}});
document.querySelectorAll("main select.g").forEach(s=>{const o=[...s.options].slice(1);o.sort(()=>Math.random()-.5);o.forEach(x=>s.appendChild(x))});
document.querySelectorAll("main .row").forEach(r=>{const L=[...r.querySelectorAll(":scope>label.opt")];if(L.length>2){const f=r.querySelector(".fb");L.sort(()=>Math.random()-.5).forEach(l=>r.insertBefore(l,f))}});
function grow(t){t.style.height="auto";t.style.height=Math.max(t.scrollHeight+2,44)+"px"}
document.addEventListener("input",e=>{if(e.target.tagName==="TEXTAREA")grow(e.target)});
window.afterFill=()=>{document.querySelectorAll("textarea.g").forEach(grow)};
""".replace("__HINT__", json.dumps(HINT, ensure_ascii=False)).replace("__WHY__", json.dumps(WHY, ensure_ascii=False)).replace("__D7__", json.dumps(D7, ensure_ascii=False))

SK = {"r1": "listening", "s2": "pronunciation", "a3": "vocabulary", "t4": "vocabulary", "c5": "vocabulary"}
html = page("9.1", "Under the weather", "HOMEWORK", "Я можу розказати, що в мене болить, і правильно вимовляю слова про здоров'я.",
            "Outcomes Pre-int 9.1 Under the weather · Homework", CODE, S, K, VOC, acc="#3fa9ad", acc2="#e6f4f4", dark="#2b8185", grad2="#5cc1c4", footer="", extra_js=JS, skills=SK)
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
