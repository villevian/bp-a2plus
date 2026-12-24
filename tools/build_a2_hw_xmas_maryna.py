"""Business Partner A2 · Christmas speaking lesson 24.12 (Maryna) — HOMEWORK after the lesson.
The lesson was an unprepared-speaking Christmas lesson (advent calendar of fun activities), not a book unit, so the homework lives next to 2.2 as hw-24.
What she set in class: an ABC of winter / Christmas words (one word for every letter, personal words are fine: D — dog).
Built from the recording: food and cooking (bake / roast / grill / fry), silent letters (salmon, walk, half, calm, would, dough),
word order (They played together), -ing after a preposition (for making gingerbread), it might be / I think it is / I guess,
would you rather, pros and cons, and her own mistakes with why (UA + EN).
Bloom ↑: remember (match, two short parts) → understand (cooking verbs, silent letters) → apply (word order, -ing) → analyse (listening + mistakes) → create (ABC, Slack, voice).
Listening audio comes from AI Studio (script in /mnt/project-files/maryna/maryna-hw24-ai-studio-script.txt) → bp-maryna/lessons/2-2/audio/hw-24-xmas.mp3.
Usage: python3 build_a2_hw_xmas_maryna.py OUT.html [STUDENT_CODE]
"""
import sys, os, json
from bp_page import page, fb, sel, inp, ta, ctl, radios, SELF
import vcard
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
FB = "../../../feedback/2026-12-24.html"
ACC, ACC2, DARK, GR2 = "#2e8b57", "#e3f3ea", "#1f6b42", "#5bbd86"
GROUPS = [
 ("Christmas food", [
  ("a main dish", "головна страва", "the most important food on the table", "Our main dish is kutya.", ["a side dish"]),
  ("cabbage pies", "пиріжки з капустою", "small pies with cabbage inside", "We make cabbage pies for Christmas Eve.", ["a cabbage pie"]),
  ("salmon /ˈsæmən/", "лосось, сьомга", "a pink-red fish; the l is silent", "I salted some salmon.", ["smoked salmon"]),
  ("dough /dəʊ/", "тісто", "flour + water (+ eggs) before you bake", "He is holding the dough.", ["roll the dough"]),
  ("gingerbread", "імбирні пряники", "sweet biscuits with ginger", "We are making gingerbread.", ["a gingerbread man"])]),
 ("Cooking", [
  ("bake", "випікати (в духовці)", "bread, cakes, biscuits in the oven", "We bake a cake.", ["bake bread"]),
  ("roast", "запікати (до скоринки)", "meat, chicken, vegetables in the oven at a high heat", "We are going to roast beef.", ["roast chicken"]),
  ("grill", "смажити на решітці (гриль)", "on a grill, over fire", "We grill steak and shashlik.", ["grilled meat"]),
  ("fry", "смажити на олії", "in a pan with oil", "Fry the onions.", ["fried eggs"])]),
 ("Winter fun", [
  ("have a snowball fight", "гратися в сніжки", "throw snowballs at friends", "I’d like to have a snowball fight with friends.", ["a snowball"]),
  ("go on a winter hike", "піти в зимовий похід", "a long walk in the snow", "Would you rather go on a winter hike?", ["go hiking"]),
  ("go sledding", "кататися на санках", "go down a hill on a sled", "Sledding from a high hill is fun.", ["a sled"]),
  ("pros and cons", "плюси і мінуси", "good and bad sides", "Two pros and two cons.", ["the pros"]),
  ("crash into a tree", "врізатися в дерево", "hit a tree by accident", "It’s fun until you crash into a tree.", ["crash into"])]),
 ("People & things", [
  ("a niece / a nephew", "племінниця / племінник", "your brother’s or sister’s daughter / son", "I babysat my five-year-old niece.", ["babysit"]),
  ("a tablet", "планшет", "a big flat screen gadget", "She was playing on her tablet.", ["a phone"]),
  ("a puppy", "цуценя", "a baby dog", "It might be a puppy.", ["a kitten"]),
  ("a Christmas tree decoration", "ялинкова іграшка", "a thing you hang on the tree", "It’s a Christmas tree decoration.", ["decorate the tree"]),
  ("sing carols", "колядувати", "sing Christmas songs", "We sing carols on Christmas Eve.", ["Carol of the Bells"])])]
VOC, VJS = vcard.build(GROUPS, ACC, ACC2, DARK, show_uk=True)
def ua(t): return '<span class="ua">🇺🇦 %s</span>' % t
def rule(html): return '<details class="rl"><summary>📘 Відкрий, подивись правило</summary><div class="rb">%s</div></details>' % html
K = {}; H = {}
FBC = '<a class="fbl" href="%s">📝 <b>Feedback on our lesson 24.12</b> — what you did well, your mistakes and the rules →</a>' % FB
LET = "ABCDEF"

# 1 Match — two short parts, six words each (A–F only)
P1 = [("a tablet", "a big flat screen gadget for games and videos"), ("a niece", "your sister’s or brother’s daughter"), ("dough", "flour and water before you bake it"),
      ("gingerbread", "sweet Christmas biscuits with ginger"), ("a puppy", "a baby dog"), ("cabbage pies", "small pies with a vegetable inside")]
P2 = [("a snowball fight", "a game: you throw snow at friends"), ("a winter hike", "a long walk in the mountains in the snow"), ("sledding", "going down a hill on a sled"),
      ("pros and cons", "good sides and bad sides"), ("dangerous", "it can hurt you"), ("useful", "it helps you; you need it")]
MIX = [[3, 0, 5, 1, 4, 2], [2, 5, 0, 4, 1, 3]]
s1 = FBC + ('<div class="bsec">Vocabulary <span class="sub">Words from our Christmas lesson</span></div><p class="ins"><b class="x">1</b>Match the words (1–6) with the meanings (A–F). Write the letter. '
      + ua("Дві короткі частини, по шість слів. Знайди значення і впиши літеру.") + '</p>')
for part, (P, pre, mix) in enumerate(((P1, "a", MIX[0]), (P2, "b", MIX[1]))):
    for qi in range(6): K["%s_%d" % (pre, qi + 1)] = [LET[mix.index(qi)]]
    left = "".join('<div class="mq">%d %s <b>%s</b>%s</div>' % (i + 1, inp("%s_%d" % (pre, i + 1), 46, "A–F"), w, fb("%s_%d" % (pre, i + 1))) for i, (w, _) in enumerate(P))
    right = "".join('<div class="ma"><b>%s</b> %s</div>' % (LET[n], P[qi][1]) for n, qi in enumerate(mix))
    s1 += ('<div class="ph">Part %d of 2</div><div class="match2"><div>%s</div><div>%s</div></div>' % (part + 1, left, right)) + ctl(pre)
H["a"] = H["b"] = "Подивись у словник уроку (кнопка 📖 вгорі): там є всі ці слова з перекладом."

# 2 bake / roast / grill / fry
Q2 = [("We ___ bread and cakes in the oven.", "bake"), ("On Sunday we ___ beef — it’s roast beef.", "roast"), ("You ___ steak and shashlik over a fire.", "grill"),
      ("I ___ eggs in a pan with oil.", "fry"), ("Can you ___ the onions, please?", "fry"), ("Let’s ___ gingerbread with the kids.", "bake"),
      ("We ___ a chicken in the oven, so it’s brown and crispy.", "roast"), ("In summer we ___ fish and vegetables in the garden.", "grill")]
for i, (_, a) in enumerate(Q2): K["c_%d" % (i + 1)] = [a]
R2 = ("<ul><li><b>bake</b> — випікати в духовці: тісто, хліб, торти, печиво. <i>bake bread, bake a cake, bake gingerbread</i></li>"
      "<li><b>roast</b> — запікати до рум’яної скоринки, сильний жар, мало олії: м’ясо, птиця, овочі. <i>roast beef, roast chicken, roast potatoes</i></li>"
      "<li><b>grill</b> — на решітці (grill = решітка), над вогнем: <i>grill steak, grill fish, grilled meat</i>. Шашлик — <i>grilled meat</i>.</li>"
      "<li><b>fry</b> — смажити на олії в сковорідці: <i>fry eggs, fry onions, fry potatoes</i> (картопля фрі = <i>French fries</i>).</li>"
      "<li>Potatoes can be all four 😊: baked, roasted, grilled, fried.</li></ul>"
      "<p class='en'>EN: <b>bake</b> = cakes and bread in the oven · <b>roast</b> = meat or vegetables in a hot oven · <b>grill</b> = on a grill, over fire · <b>fry</b> = in a pan with oil.</p>")
s2 = ('<div class="bsec">Vocabulary <span class="sub">Cooking methods</span></div><p class="ins"><b class="x">2</b>Choose <i>bake, roast, grill</i> or <i>fry</i>. '
      + ua("Як готуємо: у духовці (тісто чи м’ясо), на решітці чи на олії?") + '</p>' + rule(R2) +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", sel("c_%d" % (i + 1), ["bake", "roast", "grill", "fry"], 100)), fb("c_%d" % (i + 1))) for i, (q, _) in enumerate(Q2)) + ctl("c"))
H["c"] = "Тісто → bake. М’ясо в духовці → roast. Решітка, вогонь → grill. Сковорідка з олією → fry."

# 3 Silent letters
Q3 = [("salmon", "l", "s a l m o n"), ("walk", "l", "w a l k"), ("half", "l", "h a l f"), ("calm", "l", "c a l m"), ("would", "l", "w o u l d"), ("dough", "gh", "d o u gh")]
for i, (_, a, _) in enumerate(Q3): K["d_%d" % (i + 1)] = [a]
R3 = ("<p><b>Silent letter</b> — німа літера: пишемо, але не вимовляємо.</p><ul><li><b>salmon</b> /ˈsæmən/ — «семен», без L. Одна з найчастіших помилок!</li>"
      "<li><b>walk</b> /wɔːk/ · <b>talk</b> /tɔːk/ · <b>half</b> /hɑːf/ · <b>calm</b> /kɑːm/ · <b>would</b> /wʊd/ — L не читаємо.</li><li><b>dough</b> /dəʊ/ — «доу», gh не читаємо.</li></ul>"
      "<p class='en'>EN: we write the letter, but we don’t say it.</p>")
s3 = ('<div class="bsec">Pronunciation <span class="sub">Silent letters</span></div><p class="ins"><b class="x">3</b>Which letter is silent? Choose it. Then say each word out loud three times. '
      + ua("Яку літеру пишемо, але не вимовляємо?") + '</p>' + rule(R3) +
      "".join('<div class="row">%d <b>%s</b> → silent: %s%s</div>' % (i + 1, w, sel("d_%d" % (i + 1), sorted(set(opts.split())), 70), fb("d_%d" % (i + 1))) for i, (w, _, opts) in enumerate(Q3)) + ctl("d"))
H["d"] = "У п’яти словах це одна й та сама літера. А в «тісті» — дві літери в кінці."

# 4 Word order
W4 = [("played / together / They / .", "They played together."), ("almost / She / playing / all the time / was / .", "She was playing almost all the time."),
      ("dish / main / Our / kutya / is / .", "Our main dish is kutya."), ("go sledding / We / often / in winter / .", "We often go sledding in winter."),
      ("on the table / different things / There are / .", "There are different things on the table."), ("is / a puppy / It / might / be / ?", "Is it a puppy?")]
W4[5] = ("be / a puppy / It / might / .", "It might be a puppy.")
for i, (_, a) in enumerate(W4): K["e_%d" % (i + 1)] = [a, a.rstrip(".?")]
R4 = ("<p>В українській можна сказати «вони грали разом», «вони разом грали», «разом вони грали» — це <b>синтетична</b> мова: зв’язки показують закінчення.</p>"
      "<p>Англійська — <b>аналітична</b> мова: зв’язки показує <b>порядок слів</b>. Спочатку <b>хто</b>, потім <b>що робить</b>, потім усе інше:</p>"
      "<p><b>They</b> · <b>played</b> · together. — не <s>They together played</s>.</p><p>Слова <i>often, always, usually</i> — перед головним дієсловом: <i>We <b>often</b> go…</i></p>"
      "<p class='en'>EN: English shows meaning by word order: who → action → the rest.</p>")
s4 = ('<div class="bsec">Grammar <span class="sub">Word order</span></div><p class="ins"><b class="x">4</b>Put the words in the correct order. Write the sentence. '
      + ua("Спочатку хто, потім що робить, потім усе інше.") + '</p>' + rule(R4) +
      "".join('<div class="row">%d <span class="mix">%s</span><br>%s%s</div>' % (i + 1, q, inp("e_%d" % (i + 1), 380), fb("e_%d" % (i + 1))) for i, (q, _) in enumerate(W4)) + ctl("e"))
H["e"] = "Перше слово — з великої літери, це підмет (хто). Потім дієслово."

# 5 -ing after a preposition
Q5 = [("There are things on the table for ___ gingerbread. (make)", ["making"]), ("I’m good at ___ cabbage pies. (cook)", ["cooking"]),
      ("Let’s talk about ___ to the Maldives. (travel)", ["travelling", "traveling"]), ("I’m interested in ___ English. (learn)", ["learning"]),
      ("I’m thinking of ___ a winter hike. (go on)", ["going on"]), ("Thank you for ___ me with the dough. (help)", ["helping"]),
      ("On Christmas Eve we ___ twelve dishes. (cook)", ["cook"]), ("I always wanted ___ the sea. (see)", ["to see"])]
for i, (_, a) in enumerate(Q5): K["f_%d" % (i + 1)] = a
R5 = ("<p><b>Після прийменника</b> (for, at, in, about, of…) дієслово завжди з <b>-ing</b>. Це правило треба просто запам’ятати — ми будемо до нього повертатися.</p>"
      "<ul><li>for <b>making</b> gingerbread — для виготовлення пряників</li><li>be good <b>at</b> / bad <b>at</b> + -ing · be interested <b>in</b> + -ing</li>"
      "<li>talk <b>about</b> + -ing · think <b>of</b> + -ing · thank you <b>for</b> + -ing</li></ul>"
      "<p>Але! Немає прийменника — немає -ing: <i>On Christmas Eve we <b>cook</b> twelve dishes</i> (взагалі, традиція → Present Simple). Після <b>want</b> — <b>to</b>: <i>I always wanted <b>to</b> travel.</i></p>"
      "<p class='en'>EN: after a preposition (for, at, in, about, of) → verb + -ing. Traditions → Present Simple. want → to + verb.</p>")
s5 = ('<div class="bsec">Grammar <span class="sub">for making · good at cooking</span></div><p class="ins"><b class="x">5</b>Write the verb in the correct form. '
      + ua("Є прийменник перед дієсловом? Тоді -ing. Обережно з двома останніми.") + '</p>' + rule(R5) +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", inp("f_%d" % (i + 1), 120)), fb("f_%d" % (i + 1))) for i, (q, _) in enumerate(Q5)) + ctl("f"))
H["f"] = "Знайди слово перед пропуском: for, at, about, in, of → -ing. Традиція «взагалі» → просте дієслово. want → to."

# 6 Listening (AI Studio audio)
AUD = ('<div class="aud"><audio controls preload="none" src="../audio/hw-24-xmas.mp3" onerror="this.nextElementSibling.style.display=\'block\';this.style.display=\'none\'"></audio>'
       '<div class="pend" style="display:none">🎧 Аудіо зовсім скоро з’явиться тут. Поки зроби інші завдання.</div></div>')
Q6 = [("Brandon is going to bake a cake.", "F"), ("Olivia’s niece is five.", "T"), ("The dough is on the table.", "T"),
      ("Olivia thinks sledding is only fun.", "F"), ("Brandon would rather have a snowball fight.", "T"), ("Brandon’s present is useful.", "T")]
for i, (_, a) in enumerate(Q6): K["g_%d" % (i + 1)] = [a]
Q6b = [("Brandon is going to ___ a chicken", ["roast"]), ("and ___ some potatoes.", ["fry"]), ("Olivia is ___ gingerbread with her niece.", ["baking"]),
       ("Last year Olivia ___ into a tree.", ["crashed"]), ("Brandon’s mom gave him a big box of ___ .", ["tea"]), ("Olivia’s brother got a ___ .", ["puppy"])]
for i, (_, a) in enumerate(Q6b): K["h_%d" % (i + 1)] = a
s6 = ('<div class="bsec">Listening <span class="sub">Christmas Eve plans</span></div><p class="ins"><b class="x">6</b>🎄 Olivia and Brandon talk on Christmas Eve. Listen. '
      + ua("Слухай двічі. Перший раз — просто зрозумій, про що вони говорять.") + '</p>' + AUD +
      '<p class="ins"><b class="q">A</b>True (T) or false (F)?</p>' +
      "".join('<div class="row">%d %s &nbsp; %s%s</div>' % (i + 1, q, radios("g_%d" % (i + 1), [("T", "T"), ("F", "F")]), fb("g_%d" % (i + 1))) for i, (q, _) in enumerate(Q6)) + ctl("g", "chkRad") +
      '<p class="ins"><b class="q">B</b>Listen again. Write the word you hear. ' + ua("Слів-підказок немає: пиши те, що почула.") + '</p>' +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", inp("h_%d" % (i + 1), 110)), fb("h_%d" % (i + 1))) for i, (q, _) in enumerate(Q6b)) + ctl("h") +
      '<p class="ins"><b class="q">C</b>Your opinion. Why does Brandon want a snowball fight, not sledding? And you: <i>Would you rather</i> go sledding or have a snowball fight? Why? Write 2–3 sentences. '
      + ua("Почни так: I’d rather … because …") + '</p>' + ta("h_c", "Brandon wants a snowball fight because … I’d rather … because …", 90))
H["g"] = "Слухай ще раз частину про санки й подарунок."
H["h"] = "Це дієслова приготування з вправи 2 і слова з вправи 1."

# 7 Work with your mistakes (why in UA + EN beside each item)
M7 = [("They together played.", ["They played together."], "Порядок слів: хто → що робить → решта.", "Word order: who → action → the rest."),
      ("Yesterday she is playing almost time.", ["Yesterday she was playing almost all the time.", "She was playing almost all the time yesterday."], "Вчора → минулий час (was playing). «Майже весь час» = almost all the time.", "Yesterday → past: was playing. almost all the time — don’t lose “all the”."),
      ("I have not often eat potatoes.", ["I don't often eat potatoes.", "I do not often eat potatoes.", "I don’t often eat potatoes."], "Звичка → Present Simple: заперечення через don’t + дієслово.", "A habit → Present Simple: don’t + verb (not have not)."),
      ("We also eating kutya.", ["We also eat kutya."], "Традиція, взагалі → Present Simple без -ing.", "A tradition, in general → Present Simple, no -ing."),
      ("We cooked twelve dishes (every year).", ["We cook twelve dishes.", "On Christmas Eve we cook twelve dishes.", "We cook twelve dishes every year."], "Щороку, взагалі → Present Simple: cook, не cooked.", "Every year, in general → Present Simple: cook."),
      ("The kid is drinking a milk.", ["The kid is drinking some milk.", "The kid is drinking milk."], "Milk не рахуємо → без a, можна some.", "milk is uncountable → no a; use some."),
      ("I think it is Christmas tree decoration.", ["I think it is a Christmas tree decoration.", "I think it's a Christmas tree decoration.", "I think it’s a Christmas tree decoration."], "Одну іграшку можна порахувати → a.", "One decoration is countable → a."),
      ("People going on foot.", ["People are going on foot."], "Present Continuous: are + -ing. Без are речення немає.", "Present Continuous needs are: people are going."),
      ("I would like a snowball fight with friends.", ["I would like to have a snowball fight with friends.", "I'd like to have a snowball fight with friends.", "I’d like to have a snowball fight with friends."], "Колокація: have a snowball fight (гратися в сніжки). would like + to.", "Collocation: have a snowball fight. would like + to + verb."),
      ("It’s funny until you hit in the tree.", ["It's fun until you crash into a tree.", "It’s fun until you crash into a tree.", "It's funny until you crash into a tree.", "It’s funny until you crash into a tree.", "It's fun until you crash into the tree.", "It’s fun until you crash into the tree."], "Врізатися = crash into (без in).", "We say crash into a tree, not hit in.")]
for i, (_, a, _, _) in enumerate(M7): K["m_%d" % (i + 1)] = a
s7 = ('<div class="bsec">Your English <span class="sub">Work with mistakes</span></div><p class="ins"><b class="x">7</b>These sentences are from our lesson. Correct them. '
      + ua("Під кожним реченням — чому це помилка. Напиши правильний варіант.") + '</p>' +
      "".join('<div class="row">%d <s class="bad">%s</s><div class="why">🇺🇦 %s<br>🇬🇧 %s</div>%s%s</div>' % (i + 1, q, wu, we, inp("m_%d" % (i + 1), 420), fb("m_%d" % (i + 1))) for i, (q, _, wu, we) in enumerate(M7)) + ctl("m"))
H["m"] = "Прочитай пояснення під реченням. Зміни тільки одне–два слова."

# 8 ABC of Christmas (the homework from the lesson)
ABC = "".join('<div class="abc"><b>%s</b>%s</div>' % (c, inp("abc_%s" % c, 150)) for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ")
s8 = ('<div class="bsec">Vocabulary <span class="sub">ABC game</span></div><p class="ins"><b class="x">8</b>🎄 Our ABC game: write a winter or Christmas word for every letter of the alphabet. '
      'It can be about <b>you</b> — like <i>D — dog</i>: our Christmas dog with her Christmas hat. '
      + ua("Слово на кожну літеру. Можна свої, особисті слова. На складні літери (Q, X, Z) — будь-яке слово, яке нагадує тобі зиму.") + '</p>'
      '<div class="card">💡 Ideas: <i>C — Christmas, carols · G — gingerbread · K — kutya · S — snowman, salmon, sledding · T — tablet, tree</i></div><div class="abcg">' + ABC + '</div>'
      '<p class="ins">Now choose <b>5</b> of your words and write one sentence with each. ' + ua("Наприклад: D — dog: Our dog has a Christmas hat.") + '</p>' + ta("abc_s", "1 … 2 … 3 … 4 … 5 …", 110))

# 9 Slack + voice message
AI = ('<div class="card" style="background:#eef4ff;border-left-color:#3b7dd8">🤖 Спершу напиши <b>свою</b> версію — помилки це нормально. Якщо потім перевіриш у ChatGPT, '
      '<b>залиш обидві</b>: <i>Моя версія: … / Виправлена (ChatGPT): …</i> Так я побачу, що потренувати на уроці. 💙</div>')
s9 = ('<div class="bsec">Writing <span class="sub">Slack</span></div><p class="ins"><b class="x">9</b>You are Maryna at BrightCode. Kateryna (HR) writes in <b>#office-party</b>. Answer her in 4–5 sentences. '
      + ua("Напиши: 1) головна страва і що ти готуєш (bake / roast / fry); 2) дві українські традиції (sing carols, eat kutya, cook twelve dishes); 3) що ти б краще робила взимку: I’d rather …") + '</p>'
      '<div class="slack"><b>#office-party</b> · Kateryna: <i>Hi all! 🎄 Tell us about Christmas in your family. What’s on your table?</i></div>' + ta("s9", "Hi Kateryna! Our main dish is …", 120) + AI +
      '<div class="bsec">Speaking <span class="sub">Voice message</span></div><p class="ins"><b class="x">10</b>Record a voice message in Telegram (about 1 minute): your Christmas. Use <b>5 words from your ABC</b> and one <i>I’d rather …</i>. '
      + ua("Не читай з листка — говори своїми словами, як на уроці. Спочатку хто, потім що робить 😊") + '</p>'
      '<div class="card">📌 Checklist: ☐ 5 ABC words ☐ a cooking verb (bake / roast / grill / fry) ☐ I’d rather … ☐ for + -ing (for making …)</div>' +
      ta("v10", "I sent it ✅ / notes for my voice message …", 50) +
      '<div style="margin-top:20px">%s</div>' % (SELF % "I can speak about Christmas without preparation. How well can you do this now?") + FBC)

XJS = VJS + ("window.HINTS=%s;" % json.dumps(H, ensure_ascii=False)) + r"""document.head.insertAdjacentHTML("beforeend",`<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}
.card{border:1px solid #d6dbe4;border-radius:10px;padding:10px 14px;background:#fff;margin:10px 0}.row .fb{display:inline!important;margin:0 4px}
.mix{display:inline-block;background:#f1f3f7;border-radius:6px;padding:2px 8px;font-family:ui-monospace,monospace;font-size:15px}
.ph{font-weight:600;color:#1f6b42;margin:14px 0 4px}.match2{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:760px){.match2{grid-template-columns:1fr}}.mq,.ma{padding:7px 10px;margin:6px 0;border-radius:8px;background:#fff;border:1px solid #d6dbe4}.ma{background:#f3faf6}.mq input{text-align:center;text-transform:uppercase;font-weight:700}
details.rl{margin:8px 0 12px;border:1.5px dashed #2e8b57;border-radius:10px;background:#f7fcf9}details.rl summary{cursor:pointer;padding:8px 14px;color:#1f6b42;font-weight:600}.rb{padding:2px 16px 10px;font-size:15.5px}.rb .en{color:#555;font-size:14.5px}
.why{font-size:14px;color:#5a5f6a;background:#fff8ec;border-left:3px solid #f0b44c;padding:4px 10px;margin:4px 0 6px;border-radius:4px}s.bad{color:#b03a2e}
.aud{margin:10px 0}.aud audio{width:100%;max-width:560px}.pend{background:#fff8ec;border:1px solid #f0c36d;border-radius:8px;padding:10px 14px}
.row .opt{display:inline-flex;align-items:center;gap:4px;margin:0 14px 0 6px}.row .opt input{margin:0}
.abcg{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:6px 14px;margin:8px 0 14px}.abc{display:flex;align-items:center;gap:8px}.abc b{width:22px;color:#1f6b42;font-size:18px}
.fbl{display:block;margin:0 0 14px;padding:10px 14px;border-radius:10px;background:#fff7e6;border:1.5px solid #f0c36d;color:#7a4b00;text-decoration:none}.fbl:hover{background:#ffefcc}
.slack{border-left:4px solid #4a154b;background:#faf7fb;padding:8px 12px;border-radius:6px;margin:8px 0}</style>`);"""
secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6), ("7", s7), ("8", s8), ("9", s9)]
SK = {"a": "vocabulary", "b": "vocabulary", "c": "vocabulary", "d": "pronunciation", "e": "grammar:Word order", "f": "grammar:-ing after prepositions", "g": "listening", "h": "listening", "m": "grammar:Review 24.12"}
h = page("🎄", "Christmas talk", "HOMEWORK", "Speak about Christmas without preparation: food, traditions, winter fun (ABC game, Slack, voice message).",
         "BP A2 Christmas speaking 24.12 · Homework", CODE, secs, K, VOC, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2, extra_js=XJS, skills=SK)
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True); open(OUT, "w").write(h); print("ok hw", len(h))
