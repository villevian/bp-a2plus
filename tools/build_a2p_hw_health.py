# -*- coding: utf-8 -*-
"""A2+ · Health (Chatter Box lesson 15.12.2026, Larysa) — Homework.
Lesson: ache or pain, illnesses and what helps (has to do with), nine short "guess the problem" texts,
under the weather, it doesn't matter, Get well soon!  Feedback focus: a / an / the with health words, hard sounds
(throat, breath, cough, temperature), Past Simple when you tell a story.
Scaffolding: listen & recognise -> sort -> match -> articles -> gap-fill texts -> Slack chat -> 30-second voice message.
Instructions: English + Ukrainian line (polite «ви»). Nothing about the student's own health: all situations are about colleagues.
Usage: python3 build_a2p_hw_health.py OUT_FILE [STUDENT_CODE]
"""
import sys, json, random
from bp_page import page, fb, sel, inp, ta, ctl, SELF
import vcard
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
random.seed(1512)
ACC, ACC2, DARK, GRAD2 = "#3fa9ad", "#e6f4f4", "#2b8185", "#5cc1c4"
K, HINT, WHY = {}, {}, {}

def ins(n, en, ua, sub=""):
    return '<p class="ins"><b class="x">%s</b>%s%s <span class="ua">%s</span></p>' % (n, "<b>%s</b> " % sub if sub else "", en, ua)

# ---------- vocabulary chips (click -> card with 🔊) ----------
G = [("Aches and pains", [
        ("a headache", "головний біль", "pain in your head", "I've got a headache, so I'm taking a short break.", ["a bad / strong headache", "have / have got a headache"]),
        ("a backache", "біль у спині", "pain in your back", "Sitting all day gives me a backache.", ["a terrible backache"]),
        ("a stomach ache", "біль у животі", "pain in your stomach", "He ate too fast and got a stomach ache.", ["have a stomach ache"]),
        ("a sore throat", "біль у горлі", "your throat hurts, especially when you swallow", "She has a sore throat and can't talk much.", ["have / have got a sore throat"]),
        ("a pain in my knee", "біль у коліні", "for most parts of the body we say 'a pain in my …'", "I have a little pain in my knee after the gym.", ["a pain in my back / leg / shoulder"]),
        ("a sharp pain", "гострий біль", "a sudden strong pain", "I felt a sharp pain in my foot.", ["a little pain", "severe pain"])]),
     ("Illnesses", [
        ("an allergy", "алергія", "your body reacts badly to food, animals or plants", "He has an allergy to cats.", ["an allergy to chocolate / cats"]),
        ("asthma", "астма", "an illness that makes it hard to breathe", "My colleague has asthma, so she always has an inhaler.", ["have asthma"]),
        ("the flu", "грип", "a common illness: temperature, cough, you feel weak", "Half of the team has the flu this week.", ["have / get the flu"]),
        ("hay fever", "сінна гарячка (алергія на пилок)", "an allergy to flowers and grass in spring", "Every spring my brother has hay fever.", ["suffer from hay fever"]),
        ("a nosebleed", "кровотеча з носа", "blood comes out of your nose", "He sometimes gets a nosebleed when it's very hot.", ["get a nosebleed"]),
        ("a temperature", "температура (підвищена)", "your body is too hot because you are ill", "She has a temperature of 38.", ["have / have got a temperature", "a high temperature"]),
        ("an upset stomach", "розлад шлунка", "your stomach feels bad after food", "I think the oysters gave him an upset stomach.", ["have an upset stomach"]),
        ("a cough", "кашель", "the noise when air comes out of your chest", "He has a horrible cough.", ["a bad cough", "cough a lot"]),
        ("a rash", "висип", "red spots on your skin", "She got a red rash all over her body.", ["a rash all over my body"])]),
     ("What helps", [
        ("an inhaler", "інгалятор", "a small thing you breathe medicine from", "Asthma has to do with an inhaler.", ["use an inhaler"]),
        ("a thermometer", "термометр", "you check your temperature with it", "Where is the thermometer?", ["check your temperature with a thermometer"]),
        ("aspirin", "аспірин", "a medicine for pain and temperature", "Take some aspirin and drink some water.", ["take some aspirin", "an aspirin tablet"]),
        ("honey and lemon", "мед і лимон", "people drink tea with them for a sore throat", "Drink tea with honey and lemon.", ["tea with honey and lemon"]),
        ("tissues", "серветки (паперові хустинки)", "soft paper for your nose", "Do you have any tissues?", ["a box / packet of tissues"]),
        ("blow your nose", "висякатися", "clear your nose with a tissue", "Sorry, I need to blow my nose.", ["blow my nose"]),
        ("stay in bed", "лежати в ліжку", "rest in bed when you are ill", "With the flu, you should stay in bed.", ["stay at home and rest"])]),
     ("Symptoms", [
        ("sneeze", "чхати", "air suddenly comes out of your nose: atchoo!", "I sneeze all the time in spring.", ["sneeze a lot"]),
        ("get out of breath", "задихатися", "you can't breathe well after you move a lot", "I get out of breath on the stairs.", ["get out of breath easily"]),
        ("swallow", "ковтати", "food or water goes down your throat", "It hurts when I swallow.", ["it hurts when I swallow"]),
        ("lose your voice", "втратити голос", "you can't speak because of your throat", "He's losing his voice.", ["I'm losing my voice"]),
        ("lose your appetite", "втратити апетит", "you don't want to eat", "She has lost her appetite.", ["I've lost my appetite"]),
        ("sweat", "пітніти", "water comes out of your skin when you are hot", "He's sweating a lot.", ["sweat a lot"]),
        ("feel awful", "почуватися жахливо", "feel very bad", "I feel awful today.", ["feel awful / terrible"])]),
     ("Phrases", [
        ("feel under the weather", "нездужати, почуватися не дуже", "feel a bit ill (not very serious)", "Tom is feeling a bit under the weather today.", ["a bit under the weather"]),
        ("Get well soon!", "Одужуйте!", "what you say or write to someone who is ill", "Get well soon! Take care.", ["Take care!"]),
        ("It doesn't matter.", "Неважливо. / Нічого страшного.", "it is not important", "You can't come? It doesn't matter.", ["it matters = це важливо"]),
        ("has to do with", "пов'язаний з", "there is a connection between two things", "Hay fever has to do with flowers.", ["X has to do with Y"]),
        ("mind over matter", "сила духу над тілом", "your mind can be stronger than your body", "It's mind over matter.", ["the power of mind over matter"])])]
VOC, VJS = vcard.build(G, ACC, ACC2, DARK)
# British / American switch (Vale, 16.12): replace vcard's say1 on this page only
OLD_SAY = 'function say1(t){try{speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t);u.lang="en-GB";u.rate=.9;const v=speechSynthesis.getVoices().find(x=>/^en/i.test(x.lang));if(v)u.voice=v;speechSynthesis.speak(u)}catch(e){}}'
assert VJS.count(OLD_SAY) == 1
NEW_SAY = r"""let voxLang=(()=>{try{return localStorage.getItem("bp_accent")||"en-GB"}catch(e){return "en-GB"}})();
function accVoice(){const vs=(window.speechSynthesis?speechSynthesis.getVoices():[])||[];const n=x=>(x.lang||"").replace("_","-").toLowerCase();const want=voxLang.toLowerCase();
const exact=vs.filter(x=>n(x)===want);if(exact.length)return {v:exact.find(x=>x.localService)||exact[0],ok:true};
const en=vs.filter(x=>/^en/.test(n(x)));return {v:en[0]||null,ok:false,none:!vs.length}}
function accNote(){const e=document.getElementById("accnote");if(!e)return;const r=accVoice();
e.textContent=(r.ok||r.none)?"":(voxLang==="en-GB"?"На цьому пристрої немає британського голосу, тому звучить інший англійський.":"На цьому пристрої немає американського голосу, тому звучить інший англійський.")}
function setAccent(a){voxLang=a;try{localStorage.setItem("bp_accent",a)}catch(e){}document.querySelectorAll("#accsw button").forEach(b=>b.classList.toggle("on",b.dataset.a===a));accNote()}
function say1(t){try{speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t);u.lang=voxLang;u.rate=.9;const r=accVoice();if(r.v)u.voice=r.v;speechSynthesis.speak(u)}catch(e){}}
document.head.insertAdjacentHTML("beforeend",`<style>
#accsw{position:fixed;right:14px;bottom:14px;z-index:60;background:#fff;border:1px solid #e3e6ea;border-radius:12px;box-shadow:0 2px 10px rgba(0,0,0,.08);padding:6px 8px;font-size:13.5px;max-width:250px}
#accsw .t{color:#5f6b72;margin-right:4px}#accsw button{border:1px solid #d6dbe0;background:#f7f8fa;color:#333;border-radius:8px;padding:4px 10px;margin:0 2px;cursor:pointer;font:inherit}
#accsw button.on{background:#e6f5f5;border-color:#3fa9ad;color:#16696c;font-weight:600}#accnote{display:block;color:#8a8b8d;font-size:12px;margin-top:4px}#accnote:empty{display:none}
</style>`);
document.body.insertAdjacentHTML("beforeend",'<div id="accsw"><span class="t">🔊 Accent:</span><button type="button" data-a="en-GB" onclick="setAccent(\'en-GB\')">British</button><button type="button" data-a="en-US" onclick="setAccent(\'en-US\')">American</button><span id="accnote"></span></div>');
setAccent(voxLang);if(window.speechSynthesis)speechSynthesis.addEventListener("voiceschanged",accNote);"""
VJS = VJS.replace(OLD_SAY, NEW_SAY)

S = []
# ---------- 1 Listen and choose (recognise; the hard sounds from the lesson) ----------
L1 = [("throat", ["throat", "throw", "through"]), ("breath", ["breath", "brave", "bread"]), ("cough", ["cough", "called", "cuff"]),
      ("temperature", ["temperature", "temperate", "literature"]), ("thermometer", ["thermometer", "kilometre", "temperature"]),
      ("appetite", ["appetite", "apartment", "application"]), ("awful", ["awful", "often", "office"]), ("swallow", ["swallow", "follow", "yellow"]),
      ("sweating", ["sweating", "sweeting", "setting"]), ("asthma", ["asthma", "aspirin", "atmosphere"])]
rows = ""
order = list(range(len(L1))); random.shuffle(order)
for n, i in enumerate(order, 1):
    w, opts = L1[i]; k = "l1_%d" % (i + 1); K[k] = [w]; HINT[k] = "Натисніть 🔊 ще раз і послухайте початок і кінець слова."
    WHY[k] = "Say it: /%s/" % {"throat": "θrəʊt", "breath": "breθ", "cough": "kɒf", "temperature": "ˈtemprətʃə", "thermometer": "θəˈmɒmɪtə", "appetite": "ˈæpɪtaɪt",
                              "awful": "ˈɔːfəl", "swallow": "ˈswɒləʊ", "sweating": "ˈswetɪŋ", "asthma": "ˈæsmə"}[w]
    rows += '<div class="row">%d. <button type="button" class="btn l say" data-say="%s">🔊 Listen</button> %s%s</div>' % (n, w, sel(k, sorted(opts), 200), fb(k))
S.append(("1", '<div class="bsec">Listen · Hard sounds</div>' +
          ins(1, "Press 🔊, listen and choose the word you hear. Then say it aloud twice: slowly, then at normal speed.",
              "Натисніть 🔊, послухайте й оберіть слово, яке чуєте. Потім скажіть його вголос двічі: повільно, а потім у звичайному темпі.") +
          '<p class="hint">Tip: tap any word in “Vocabulary of this lesson” at the top to see its card and hear it. · Натисніть на будь-яке слово вгорі — побачите картку й почуєте вимову.</p>' + rows + ctl("l1")))

# ---------- 2 ache or pain? (sort) + 2B write ----------
A2 = [("head", "-ache"), ("back", "-ache"), ("stomach", "-ache"), ("tooth", "-ache"), ("ear", "-ache"), ("knee", "a pain in my …"), ("shoulder", "a pain in my …"), ("leg", "a pain in my …"), ("foot", "a pain in my …")]
rows = ""
order = list(range(len(A2))); random.shuffle(order)
for n, i in enumerate(order, 1):
    w, a = A2[i]; k = "a2_%d" % (i + 1); K[k] = [a]; HINT[k] = "-ache — тільки для кількох частин тіла: head, back, stomach, tooth, ear. Для інших — a pain in my …"
    rows += '<div class="row">%d. <b class="w" style="min-width:110px;display:inline-block">%s</b> %s%s</div>' % (n, w, sel(k, ["-ache", "a pain in my …"], 180), fb(k))
B2 = [("My head hurts. → I’ve got a", "headache", ["headache", "a headache"], "."), ("My knee hurts. → I’ve got a pain in my", "knee", ["knee"], "."),
      ("Her back hurts. → She has a", "backache", ["backache", "back ache"], "."), ("His tooth hurts. → He’s got", "a toothache", ["a toothache", "toothache"], "."),
      ("It’s not a big pain. → I have a", "little", ["little"], " pain in my shoulder."), ("It’s a sudden, strong pain. → I felt a", "sharp", ["sharp"], " pain in my foot.")]
rows2 = ""
for n, (a, ex, acc, tail) in enumerate(B2, 1):
    k = "b2_%d" % n; K[k] = acc; HINT[k] = "Подивіться на таблицю вище: -ache чи a pain in my …? Сила болю: a little pain, a sharp pain, severe pain."
    rows2 += '<div class="row">%d. %s %s%s%s</div>' % (n, a, inp(k, 150, "…"), tail, fb(k))
S.append(("2", '<div class="bsec">ache or pain?</div>' +
          ins(2, "Which do we use with this part of the body: <b>-ache</b> (a headache) or <b>a pain in my …</b> (a pain in my knee)?",
              "Що вживаємо з цією частиною тіла: -ache (a headache) чи a pain in my … (a pain in my knee)?", "A") + rows + ctl("a2") +
          ins("", "Complete the sentences. Write one word (or <i>a</i> + word).", "Допишіть речення одним словом (або a + слово).", "B") + rows2 + ctl("b2")))

# ---------- 3 has to do with (illness -> what helps / what causes it) ----------
M3 = [("Asthma", "an inhaler"), ("Hay fever", "flowers"), ("An allergy", "a cat"), ("A temperature", "a thermometer"), ("The flu", "a bed"),
      ("A headache", "aspirin"), ("A sore throat", "honey and lemon"), ("A nosebleed", "tissues"), ("An upset stomach", "oysters")]
TAIL3 = {"a bed": " — you need to stay in bed.", "oysters": " — maybe they weren’t fresh.", "a cat": " — some people sneeze near cats."}
opts3 = sorted(b for _, b in M3)
rows = ""
order = list(range(len(M3))); random.shuffle(order)
for n, i in enumerate(order, 1):
    a, b = M3[i]; k = "m3_%d" % (i + 1); K[k] = [b]; HINT[k] = "Згадайте картинки з уроку: що допомагає або що спричиняє цю проблему?"
    WHY[k] = TAIL3.get(b, "")
    rows += '<div class="row">%d. <b>%s</b> has to do with %s%s</div>' % (n, a, sel(k, opts3, 200), fb(k))
S.append(("3", '<div class="bsec">Illnesses and what helps</div>' +
          ins(3, "Match like in class: one illness — one thing. Then read each sentence aloud: <i>Asthma has to do with an inhaler.</i>",
              "З'єднайте, як на уроці: одна хвороба — одна річ. Потім прочитайте кожне речення вголос.") + rows + ctl("m3")))

# ---------- 4 a / an / the / — (feedback focus no. 1) ----------
R4 = [("I’ve got", "a", "headache."), ("She has", "a", "sore throat and a cough."), ("He’s got", "an", "upset stomach."), ("Half of the team has", "the", "flu."),
      ("My colleague has", "—", "asthma, so she always has an inhaler."), ("Every spring my brother has", "—", "hay fever."), ("He has", "a", "temperature of 38."),
      ("Tissues have to do with", "a", "nosebleed."), ("She has", "an", "allergy to cats.")]
rows = ""
order = list(range(len(R4))); random.shuffle(order)
for n, i in enumerate(order, 1):
    a, good, tail = R4[i]; k = "r4_%d" % (i + 1); K[k] = [good]
    HINT[k] = "a — перед приголосним звуком, an — перед голосним (an upset, an allergy), the flu, а asthma і hay fever — без артикля (—)."
    WHY[k] = {"the": "the flu — завжди з the.", "—": "asthma / hay fever — без артикля.", "an": "an — бо далі голосний звук."}.get(good, "")
    rows += '<div class="row">%d. %s %s %s%s</div>' % (n, a, sel(k, ["a", "an", "the", "—"], 80), tail, fb(k))
S.append(("4", '<div class="bsec">a / an / the</div>' +
          ins(4, "Choose <b>a</b>, <b>an</b>, <b>the</b> or <b>—</b> (no article). This was your main point in the feedback.",
              "Оберіть a, an, the або — (без артикля). Це головна порада з фідбеку.") +
          '<div class="card">a headache · a sore throat · a temperature · a cough · a nosebleed · <b>an</b> upset stomach · <b>an</b> allergy · <b>the</b> flu · — asthma · — hay fever</div>' + rows + ctl("r4")))

# ---------- 5 Guess the problem: gap-fill from the lesson texts + choose the problem ----------
T5 = [("It starts every spring. It’s horrible! My eyes get red and sore, and I", "sneeze", " all the time.", "hay fever"),
      ("I think it’s because of something I ate. I was sick three times last night, and I still feel", "awful", " today.", "an upset stomach"),
      ("If I eat any kind of chocolate, I get a horrible red", "rash", " all over my body.", "an allergy"),
      ("I get out of", "breath", " very easily, and I cough a lot at night.", "asthma"),
      ("I’ve had it all morning and I can’t concentrate on anything. I took some aspirin", "earlier", ", but it didn’t work.", "a headache"),
      ("I feel awful. I’ve got a temperature, a horrible cough, and I’ve lost my", "appetite", ".", "the flu"),
      ("It hurts when I", "swallow", ", and I’m losing my voice as well.", "a sore throat"),
      ("Sometimes I just suddenly get one. I don’t know why. On bad days it can last for", "up to", " 20 minutes.", "a nosebleed"),
      ("It was 40 degrees the last time I checked. I feel hot and cold, and I’m", "sweating", " a lot as well.", "a temperature")]
bank = sorted(t[1] for t in T5)
probs = sorted(t[3] for t in T5)
rows, rows2 = "", ""
for n, (a, gap, tail, pr) in enumerate(T5, 1):
    k = "g5_%d" % n; K[k] = [gap]; HINT[k] = "Візьміть слово з рамки. Прочитайте все речення вголос — чи звучить природно?"
    rows += '<div class="row txt"><span class="pn">%d</span>%s %s%s%s</div>' % (n, a, inp(k, 120, "…"), tail, fb(k))
    k2 = "p5_%d" % n; K[k2] = [pr]; HINT[k2] = "Знайдіть у тексті головний симптом: чхання навесні, висип, задишка, біль при ковтанні…"
    rows2 += '<div class="row"><span class="pn">%d</span><i>%s %s%s</i><br>I think it’s %s%s</div>' % (n, a, gap, tail, sel(k2, probs, 190), fb(k2))
S.append(("5", '<div class="bsec">Guess the problem · 9 short texts</div>' +
          ins(5, "These are the nine texts from the lesson. Complete each text with a word from the box.", "Це дев'ять текстів з уроку. Допишіть кожен текст словом із рамки.", "A") +
          '<div class="chips">%s</div>' % "".join("<span>%s</span>" % b for b in bank) + rows + ctl("g5") +
          ins("", "What is the problem in each text? Choose, then say your answer aloud with a reason: <i>I think it’s hay fever, because she sneezes every spring.</i>",
              "Яка проблема в кожному тексті? Оберіть і скажіть відповідь уголос із причиною.", "B") + rows2 + ctl("p5") +
          '<div class="card">🎙 Read the nine texts aloud twice: first slowly for the sounds <i>throat, breath, cough, temperature</i>, then at normal speed. · Прочитайте тексти вголос двічі: спершу повільно, потім у звичайному темпі.</div>'))

# ---------- 6 Slack chat: under the weather, it doesn't matter, get well soon ----------
C6 = [("Marco", "Morning! Sorry, I can’t come to the office today. I’m feeling a bit under the", "weather", "."),
      ("You", "Oh no! I’m sorry to", "hear", " that. What’s wrong?"),
      ("Marco", "I’ve got a sore throat and a", "temperature", ". I checked it with a thermometer: 38."),
      ("You", "Stay at home and rest. And drink lots of tea with", "honey", " and lemon."),
      ("Marco", "Thanks. But I have to send the report to the client today…", None, ""),
      ("You", "It doesn’t", "matter", ". I can send it for you. Is it in our shared folder?"),
      ("Marco", "Yes, it is. Thank you very", "much", "!"),
      ("You", "No problem. Get well", "soon", "! Take care. 🌿")]
rows = ""; n = 0
for who, a, gap, tail in C6:
    if gap is None:
        rows += '<div class="msg"><b>%s</b><span class="t">9:%02d</span><br>%s</div>' % (who, 11 + n, a); continue
    n += 1; k = "c6_%d" % n; K[k] = [gap]; HINT[k] = "Згадайте фрази з уроку: under the weather, It doesn't matter, Get well soon, Thank you very much."
    rows += '<div class="msg"><b>%s</b><span class="t">9:%02d</span><br>%s %s%s%s</div>' % (who, 10 + n, a, inp(k, 120, "…"), tail, fb(k))
S.append(("6", '<div class="bsec">Phrases · A Slack chat</div>' +
          ins(6, "Your colleague Marco writes to you in Slack. Complete the chat with ONE word in each gap.", "Колега Марко пише вам у Slack. Допишіть по ОДНОМУ слову в кожен пропуск.") +
          '<div class="slack">' + rows + '</div>' + ctl("c6") +
          '<div class="card">💡 <b>under the weather</b> = a bit ill, not serious · <b>It doesn’t matter</b> = it’s not important · <b>Get well soon!</b> = what we say to someone who is ill</div>'))

# ---------- 7 Voice message (free speaking, Telegram) ----------
S.append(("7", '<div class="bsec wr">Speaking · Voice message</div>' +
          ins(7, "A colleague from your team is ill and is not at work today. Record a <b>30-second voice message</b> in Telegram and send it to your teacher. "
              "Say: you are sorry to hear it, wish them well, give one piece of advice and offer help with one work task.",
              "Колега з вашої команди захворів і сьогодні не на роботі. Запишіть голосове на 30 секунд у Telegram і надішліть вчительці. "
              "Скажіть, що вам шкода це чути, побажайте одужати, дайте одну пораду й запропонуйте допомогу з одним робочим завданням.") +
          '<div class="card">✅ Use: <b>I’m sorry to hear that</b> · <b>under the weather</b> · <b>a / an / the</b> + illness · <b>Stay in bed / Drink tea with honey and lemon</b> · <b>It doesn’t matter, I can …</b> · <b>Get well soon!</b></div>'
          '<p class="ins">Plan first: write a few words for each part. <span class="ua">Спершу план: кілька слів до кожної частини (не треба писати весь текст).</span></p>' +
          ta("v7", "1) sorry… 2) advice… 3) help with… 4) Get well soon!", 90) +
          '<button class="btn l" onclick="model(\'v7m\')">Show an example</button>'
          '<div class="model" id="v7m">Hi Anna! I heard you’re feeling under the weather today. I’m so sorry to hear that. Do you have a temperature? Please stay in bed and drink lots of tea with honey and lemon. Don’t worry about the client report — it doesn’t matter, I can send it today. Just rest. Get well soon! Take care.</div>'
          '<div class="card">🎙 Record it twice. Listen to the first one: did you say <i>a temperature, the flu</i>? Then send the better one to your teacher in Telegram. · Запишіть двічі, послухайте перше й надішліть краще.</div>'
          '<div style="margin-top:20px">%s</div>' % (SELF % "I can talk about common health problems and wish a colleague well. How well can you do this now?")))

JS = VJS + r"""document.head.insertAdjacentHTML("beforeend",`<style>
.ins .ua{display:block;font-weight:300;color:#5f6b72;font-size:15px;margin-top:2px}
.card{background:#effafa;border:1.5px dashed #3fa9ad;border-radius:8px;padding:10px 14px;margin:12px 0;font-size:16px}
.pn{display:inline-block;width:22px;height:22px;border-radius:50%;background:#f3f4f6;color:#8a8b8d;font-size:12.5px;text-align:center;line-height:22px;margin-right:8px}
.row.txt{line-height:2}.slack .msg{padding:8px 0;border-bottom:1px solid #f0f0f2;line-height:1.9}.slack .msg:last-child{border-bottom:0}
.btn.say{padding:4px 12px;margin-right:6px}textarea.g{overflow:hidden;resize:vertical}
</style>`);
const HINT=__HINT__;const WHY=__WHY__;
function fbk(k,ok,txt){const f=$("fb_"+k);if(!f)return;f.className="fb show "+(ok?"ok":"no");let h=f.querySelector(".h");if(!h){h=document.createElement("span");h.className="h";f.prepend(h)}h.innerHTML=ok?"✓ "+(WHY[k]||""):"✗ "+(HINT[k]||"Спробуйте ще раз.")}
document.addEventListener("click",e=>{const b=e.target.closest("button.say");if(b){e.preventDefault();say1(b.dataset.say)}});
document.querySelectorAll("main select.g").forEach(s=>{if(s.options.length<5)return;const o=[...s.options].slice(1);o.sort(()=>Math.random()-.5);o.forEach(x=>s.appendChild(x))});
function grow(t){t.style.height="auto";t.style.height=Math.max(t.scrollHeight+2,48)+"px"}
document.addEventListener("input",e=>{if(e.target.tagName==="TEXTAREA")grow(e.target)});
window.afterFill=()=>{document.querySelectorAll("textarea.g").forEach(grow)};
""".replace("__HINT__", json.dumps(HINT, ensure_ascii=False)).replace("__WHY__", json.dumps(WHY, ensure_ascii=False))

SK = {"l1": "pronunciation", "a2": "vocabulary", "b2": "vocabulary", "m3": "vocabulary", "r4": "grammar:Articles", "g5": "reading", "p5": "reading", "c6": "vocabulary"}
html = page("H", "Health: feeling under the weather", "HOMEWORK",
            "Health words: ache or pain, illnesses and what helps, the nine texts from class, and a voice message to a colleague who is ill. About 25 minutes.",
            "BP A2+ Health · Homework", CODE, S, K, VOC, acc=ACC, acc2=ACC2, dark=DARK, grad2=GRAD2, footer="", extra_js=JS, skills=SK)
UA = [(">Check<", ">Перевірити<"), ("Send to my teacher", "Надіслати вчительці"), ("Well done", "Чудово"),
      ("Vocabulary of this lesson", "Слова цього уроку"), ("click to hide / show", "натисніть, щоб сховати / показати"),
      ("Lesson outcome", "Мета"), ("Self-assessment", "Самооцінка"),
      ("0 = I need more practice, 5 = I know this well.", "0 = треба ще потренуватися, 5 = знаю це добре."), ("Questions for your teacher (optional)", "Питання до вчительки (якщо є)"),
      ("✓ Sent to your teacher. You can still change your answers — they save automatically.", "✓ Надіслано вчительці. Відповіді можна змінювати — вони зберігаються автоматично."),
      ("Teacher’s comment", "Коментар вчительки"), (">HOMEWORK<", ">ДОМАШКА<"), ("Template preview — answers are not sent anywhere.", "Попередній перегляд — відповіді нікуди не надсилаються."),
      ("Saving…", "Зберігаю…"), ('"Saved ✓ "', '"Збережено ✓ "'), ("Not saved online — check your internet. Your answers are kept on this device.", "Не збережено онлайн — перевірте інтернет. Відповіді збережені на цьому пристрої."),
      ('"Hi, "+student+"! Your answers save automatically."', '"Вітаю, "+student+"! Відповіді зберігаються автоматично."'), ('"Your answers save automatically."', '"Відповіді зберігаються автоматично."'), ("Loading…", "Завантаження…")]
for a, b in UA: html = html.replace(a, b)
open(OUT, "w").write(html); print("ok", OUT, len(html))
