"""Maryna · BP A2 · a separate topic promised on 24.12 (Fireflies 53:16–56:11): be / get / feel (+ look, sound, taste, smell).
Her explanation from the lesson: get = the road from point A to point B, in space and in states (I get to work by bus · I got so tired, I need a vacation ·
When I see Johnny Depp in person, I will get red). I am tired = state; I got tired = I became tired; I'm getting tired = it's starting; I feel tired = how I feel.
Sounds great · it tastes sour · it's getting sour. "Окремо тема: to be, to feel, to get. Це хороша тема."
Bloom ↑: remember (match) → understand (be / get / feel) → apply (senses + adjective) → analyse (mistakes with why, listening) → evaluate → create (dialogue with a word box, voice).
Listening: AI Studio (script /mnt/project-files/maryna/maryna-be-get-feel-ai-studio-script.txt) → bp-maryna/lessons/2-2/audio/be-get-feel.mp3.
Usage: python3 build_maryna_be_get_feel.py OUT.html [STUDENT_CODE]"""
import sys, os, json
from bp_page import page, fb, sel, inp, ta, ctl, radios, SELF
import vcard
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
ACC, ACC2, DARK, GR2 = "#2e8b57", "#e3f3ea", "#1f6b42", "#5bbd86"
FB = "../../../feedback/2026-12-24.html"
GROUPS = [
 ("Be · get · feel", [
  ("be tired", "бути втомленою (стан)", "this is how I am now", "I am tired.", ["be hungry", "be cold"]),
  ("get tired", "втомитися (став/стала)", "change: I was OK, now I’m tired", "I got so tired, I need a vacation.", ["get hungry", "get cold"]),
  ("be getting tired", "починати втомлюватися", "the change is happening now", "I’m getting tired. Let’s stop.", ["it’s getting dark"]),
  ("feel tired", "почуватися втомленою", "how my body or mind feels", "I feel tired today.", ["feel better", "feel sick"]),
  ("get wet / get red", "змокнути / почервоніти", "become wet / red", "After sledding you get wet.", ["get red in the face"])]),
 ("Senses + adjective", [
  ("look", "виглядати (бачу)", "what I see", "You look happy!", ["look tired", "look great"]),
  ("sound", "звучати (чую)", "what I hear or what I think about an idea", "That sounds great!", ["sounds good", "sounds strange"]),
  ("taste", "смакувати, бути на смак", "what I feel in my mouth", "The borscht tastes a bit sour.", ["taste sweet", "taste delicious"]),
  ("smell", "пахнути", "what I feel with my nose", "The gingerbread smells amazing.", ["smell good", "smell bad"])]),
 ("Useful adjectives", [
  ("sour", "кислий", "like a lemon", "This milk tastes sour.", ["go sour"]),
  ("delicious", "дуже смачний", "very, very tasty", "The cake looks delicious.", []),
  ("nervous", "схвильований, нервовий", "a bit afraid before something", "I get nervous before a call.", []),
  ("bored", "якому нудно", "nothing interesting to do", "The kids got bored.", []),
  ("sleepy", "сонний", "you want to sleep", "I feel sleepy after lunch.", [])])]
VOC, VJS = vcard.build(GROUPS, ACC, ACC2, DARK, show_uk=True)
def ua(t): return '<span class="ua">🇺🇦 %s</span>' % t
def rule(html): return '<details class="rl"><summary>📘 Відкрий, подивись правило</summary><div class="rb">%s</div></details>' % html
K = {}; H = {}; LET = "ABCDEF"
FBC = '<a class="fbl" href="%s">📝 <b>Feedback on our lesson 24.12</b> — what you did well, your mistakes and the rules →</a>' % FB
INTRO = ('<div class="card" style="background:#f3faf6;border-color:#cfe6d8">🎯 <b>As I promised on 24.12:</b> a separate topic about <b>be, get, feel</b> — and their friends <b>look, sound, taste, smell</b>. '
         'Remember sledding? <i>You can get wet</i> 😄 That’s our topic. About 40–50 minutes.</div>')

# 1 Match — two parts of six
P1 = [("I am tired.", "this is how I am now"), ("I got tired.", "I was OK, then I became tired"), ("I’m getting tired.", "it is starting now, little by little"),
      ("I feel tired.", "this is how my body feels"), ("I get to work by bus.", "the road from point A to point B"), ("I got wet.", "I became wet (after the snow)")]
P2 = [("It looks delicious.", "I see it"), ("It sounds great!", "I hear it / I like the idea"), ("It tastes sour.", "I have it in my mouth"),
      ("It smells amazing.", "I feel it with my nose"), ("It’s getting dark.", "it is becoming dark now"), ("I feel better today.", "my health is better")]
MIX = [[3, 0, 5, 1, 4, 2], [2, 4, 0, 5, 1, 3]]
s1 = FBC + INTRO + ('<div class="bsec">Vocabulary <span class="sub">be, get, feel and the senses</span></div><p class="ins"><b class="x">1</b>Match the sentences (1–6) with the meanings (A–F). Write the letter. '
      + ua("Дві короткі частини по шість. Словник 📖 вгорі допоможе.") + '</p>')
for part, (P, pre, mix) in enumerate(((P1, "a", MIX[0]), (P2, "b", MIX[1]))):
    for qi in range(6): K["%s_%d" % (pre, qi + 1)] = [LET[mix.index(qi)]]
    left = "".join('<div class="mq">%d %s <b>%s</b>%s</div>' % (i + 1, inp("%s_%d" % (pre, i + 1), 46, "A–F"), w, fb("%s_%d" % (pre, i + 1))) for i, (w, _) in enumerate(P))
    right = "".join('<div class="ma"><b>%s</b> %s</div>' % (LET[n], P[qi][1]) for n, qi in enumerate(mix))
    s1 += ('<div class="ph">Part %d of 2</div><div class="match2"><div>%s</div><div>%s</div></div>' % (part + 1, left, right)) + ctl(pre)
H["a"] = H["b"] = "Стан → be. Зміна, «стала» → get. Як я почуваюся → feel. Бачу / чую / смак / запах → look / sound / taste / smell."

# 2 be / get / feel
R2 = ("<p>На уроці я казала: <b>get — це шлях від точки А до точки Б</b>. І у просторі, і в станах:</p><ul>"
      "<li><b>place:</b> <i>I <b>get</b> to work by bus.</i> — я добираюся (від дому до роботи)</li>"
      "<li><b>state:</b> <i>I <b>got</b> so tired, I need a vacation.</i> — я втомилася (була бадьора → стала втомлена)</li>"
      "<li><i>When I see Johnny Depp in person, I will <b>get</b> red.</i> — обличчя звичайне → червоне 😄</li></ul>"
      "<div class='tbl'><table><tr><th>Скажу</th><th>Що це значить</th></tr>"
      "<tr><td><b>I am</b> tired.</td><td>я втомлена — це стан зараз</td></tr>"
      "<tr><td><b>I got</b> tired.</td><td>я втомилася — перейшла з одного стану в інший</td></tr>"
      "<tr><td><b>I’m getting</b> tired.</td><td>я починаю втомлюватися — ще не дійшла до кінцевої точки</td></tr>"
      "<tr><td><b>I feel</b> tired.</td><td>я почуваюся втомленою — моє відчуття</td></tr></table></div>"
      "<p class='en'>EN: be = a state · get = a change (A → B) · be getting = the change is happening now · feel = how I feel.</p>")
Q2 = [("Don’t worry, I ___ fine now. (стан зараз)", ["am", "'m", "’m"]), ("After an hour of sledding, we ___ wet. (стали мокрими)", ["got"]),
      ("It’s 9 pm. The kids ___ sleepy. (починають, зараз)", ["are getting"]), ("I ___ a bit sick today. Can we move our lesson? (відчуття)", ["feel"]),
      ("How do you ___ to work? — By bus.", ["get"]), ("When I speak English on the phone, I ___ nervous. (стаю, кожного разу)", ["get"]),
      ("Yesterday I cooked and cleaned all day, and I ___ so tired!", ["got"]), ("Thank you, I ___ much better after the tea. (відчуття)", ["feel"])]
for i, (_, a) in enumerate(Q2): K["c_%d" % (i + 1)] = a
s2 = ('<div class="bsec">Grammar <span class="sub">be · get · feel</span></div><p class="ins"><b class="x">2</b>Write <i>be, get</i> or <i>feel</i> in the correct form. '
      + ua("Підказка в дужках: стан, зміна чи відчуття? Спершу відкрий правило — там моє пояснення з уроку.") + '</p>' + rule(R2) +
      '<div class="chips"><span>am / is / are</span><span>get / got / are getting</span><span>feel</span></div>' +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", inp("c_%d" % (i + 1), 120)), fb("c_%d" % (i + 1))) for i, (q, _) in enumerate(Q2)) + ctl("c"))
H["c"] = "Стан → am / is / are. Стали → got. Починають зараз → are getting. Відчуття → feel."

# 3 Senses
OPT3 = ["looks", "sounds", "tastes", "smells"]
Q3 = [("Mmm! Your kitchen ___ like gingerbread.", "smells"), ("— Let’s go sledding! — That ___ fun!", "sounds"), ("Wow, your Christmas tree ___ beautiful!", "looks"),
      ("Try the borscht. Does it ___ sour to you?", "taste"), ("You ___ tired. Did you sleep?", "look"), ("This song ___ really sad.", "sounds"),
      ("The milk ___ bad. Don’t drink it!", "smells"), ("Salmon with lemon ___ delicious.", "tastes")]
for i, (_, a) in enumerate(Q3): K["d_%d" % (i + 1)] = [a]
OPT3 = ["look", "looks", "sound", "sounds", "taste", "tastes", "smell", "smells"]
R3 = ("<p>Як ми сприймаємо щось органами чуття — замість <b>be</b> ставимо:</p><ul>"
      "<li>👀 <b>look</b> — <i>You look happy.</i> (бачу)</li><li>👂 <b>sound</b> — <i>Sounds great!</i> (чую; або подобається ідея)</li>"
      "<li>👅 <b>taste</b> — <i>It tastes sour.</i> (на смак)</li><li>👃 <b>smell</b> — <i>It smells amazing.</i> (пахне)</li><li>🤍 <b>feel</b> — <i>I feel tired.</i> (відчуваю)</li></ul>"
      "<p>І з ними теж працює get: борщ спробували — <i>it <b>tastes</b> sour</i>, а якщо він стоїть кілька днів — <i>it’s <b>getting</b> sour</i> (стає кислим).</p>"
      "<p>⚠️ Не забувай <b>-s</b> з he / she / it: <i>it smell<b>s</b>, she look<b>s</b></i>. Але після <b>does</b> — без -s: <i>Does it taste…?</i></p>"
      "<p class='en'>EN: look / sound / taste / smell / feel + adjective. it looks, it sounds (with -s), but Does it taste…? (no -s).</p>")
s3 = ('<div class="bsec">Vocabulary <span class="sub">look · sound · taste · smell</span></div><p class="ins"><b class="x">3</b>Choose the right verb. '
      + ua("Бачу, чую, смак чи запах? Подумай про -s.") + '</p>' + rule(R3) +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", sel("d_%d" % (i + 1), OPT3, 110)), fb("d_%d" % (i + 1))) for i, (q, _) in enumerate(Q3)) + ctl("d"))
H["d"] = "Пісня → sounds. Запах → smells. Ялинка → looks. Після does і you — без -s."

# 4 Adjective, not adverb + mistakes with why
M4 = [("You can become wet after sledding.", ["You can get wet after sledding."], "Стати мокрим (зміна стану) = get wet. Become тут звучить дуже книжно.", "A change of state: get wet."),
      ("It tastes very well.", ["It tastes very good.", "It tastes really good."], "Після taste / look / sound / smell / feel — прикметник: good, не well.", "After taste, look, sound… use an adjective: good."),
      ("You look tiredly.", ["You look tired."], "Look + прикметник: tired, а не tiredly.", "look + adjective: tired."),
      ("The soup smell bad.", ["The soup smells bad."], "The soup = it → -s: smells.", "it → smells (add -s)."),
      ("I’m feel sick today.", ["I feel sick today.", "I'm sick today.", "I’m sick today."], "Або I feel, або I am — разом не можна.", "Use I feel or I am, not both."),
      ("Yesterday I get very tired.", ["Yesterday I got very tired."], "Вчора → минуле: got.", "Yesterday → past: got."),
      ("That sounds like great!", ["That sounds great!"], "Sound + прикметник без like. Like — тільки перед іменником: sounds like a plan.", "sound + adjective (no like); sound like + noun."),
      ("When I see him, I get a red.", ["When I see him, I get red."], "Get red — це колір обличчя, прикметник, без a.", "get red: red is an adjective here, no a.")]
for i, (_, a, _, _) in enumerate(M4): K["m_%d" % (i + 1)] = a
R4 = ("<p>Після <b>be, get, feel, look, sound, taste, smell</b> ставимо <b>прикметник</b> (яка? який?), а не прислівник (як?):</p>"
      "<p><i>It tastes <b>good</b></i> ✓ — не <s>tastes well</s> · <i>You look <b>tired</b></i> ✓ — не <s>tiredly</s>.</p>"
      "<p>Але! <b>I feel well</b> = я здорова 🙂 (well тут — «здоровий»).</p>"
      "<p class='en'>EN: these verbs take adjectives: tastes good, looks tired. (I feel well = I’m healthy.)</p>")
s4 = ('<div class="bsec">Your English <span class="sub">Work with mistakes</span></div><p class="ins"><b class="x">4</b>Correct the sentences. The first one is from our lesson 😉 '
      + ua("Під кожним реченням — чому це помилка, українською й англійською.") + '</p>' + rule(R4) +
      "".join('<div class="row">%d <s class="bad">%s</s><div class="why">🇺🇦 %s<br>🇬🇧 %s</div>%s%s</div>' % (i + 1, q, wu, we, inp("m_%d" % (i + 1), 380), fb("m_%d" % (i + 1))) for i, (q, _, wu, we) in enumerate(M4)) + ctl("m"))
H["m"] = "Зміни одне слово: get замість become, good замість well, додай -s або прибери зайве."

# 5 Listening
AUD = ('<div class="aud"><audio controls preload="none" src="../audio/be-get-feel.mp3" onerror="this.nextElementSibling.style.display=\'block\';this.style.display=\'none\'"></audio>'
       '<div class="pend" style="display:none">🎧 Аудіо зовсім скоро з’явиться тут. Поки зроби інші завдання.</div></div>')
Q5 = [("Emma is cooking for a family dinner.", "T"), ("Emma feels great today.", "F"), ("The soup tastes too sweet.", "F"),
      ("Josh says the cake looks delicious.", "T"), ("Emma always gets nervous when guests come.", "T"), ("Josh is going to bring some bread.", "F")]
for i, (_, a) in enumerate(Q5): K["g_%d" % (i + 1)] = [a]
Q5b = [("I’m ___ really tired.", ["getting"]), ("Mmm, your kitchen ___ amazing!", ["smells"]), ("Hmm, it ___ a bit sour.", ["tastes"]),
       ("Wow, the cake ___ delicious!", ["looks"]), ("I always ___ nervous before guests come.", ["get"]), ("A salad? That ___ perfect!", ["sounds"])]
for i, (_, a) in enumerate(Q5b): K["h_%d" % (i + 1)] = a
s5 = ('<div class="bsec">Listening <span class="sub">Cooking before the guests come</span></div><p class="ins"><b class="x">5</b>🎧 Emma is cooking for her family. Her friend Josh comes in. Listen. '
      + ua("Слухай двічі. Перший раз — що вона готує і як почувається?") + '</p>' + AUD +
      '<p class="ins"><b class="q">A</b>True (T) or false (F)?</p>' +
      "".join('<div class="row">%d %s &nbsp; %s%s</div>' % (i + 1, q, radios("g_%d" % (i + 1), [("T", "T"), ("F", "F")]), fb("g_%d" % (i + 1))) for i, (q, _) in enumerate(Q5)) + ctl("g", "chkRad") +
      '<p class="ins"><b class="q">B</b>Listen again. Write the word you hear. ' + ua("Слів-підказок немає: пиши те, що почула.") + '</p>' +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", inp("h_%d" % (i + 1), 120)), fb("h_%d" % (i + 1))) for i, (q, _) in enumerate(Q5b)) + ctl("h") +
      '<p class="ins"><b class="q">C</b>Your opinion. Emma gets nervous before guests come. What can she do so she doesn’t get so tired and nervous? Give her 2 ideas. And you: when do <b>you</b> get nervous or tired? '
      + ua("Почни так: She should … I get nervous when …") + '</p>' + ta("h_c", "She should … I get nervous when …", 90))
H["g"] = "Слухай ще раз частину про суп і про те, що принесе Josh."
H["h"] = "Це слова з вправ 2 і 3: getting, get, smells, tastes, looks, sounds."

# 6 Own dialogue with a word box + voice
BOX = ["I’m getting…", "I got…", "I feel…", "It looks…", "It smells…", "It tastes…", "That sounds…", "I get nervous / tired when…"]
AI = ('<div class="card" style="background:#eef4ff;border-left:4px solid #3b7dd8">🤖 Спершу напиши <b>свою</b> версію — помилки це нормально. Якщо потім перевіриш у ChatGPT, '
      '<b>залиш обидві</b>: <i>Моя версія: … / Виправлена (ChatGPT): …</i> Так я побачу, що потренувати на уроці. 💙</div>')
s6 = ('<div class="bsec">Writing <span class="sub">Your dialogue</span></div><p class="ins"><b class="x">6</b>Write a short dialogue (8 lines) between you and Kateryna from HR. '
      'It’s the office party: you try the food and talk about how you feel after a long year. Use at least <b>6</b> phrases from the box. '
      + ua("Ти пишеш і за себе, і за Катерину. Наприклад: салат виглядає..., торт пахне..., я починаю втомлюватися..., ідея звучить...") + '</p>'
      '<div class="chips">' + "".join("<span>%s</span>" % b for b in BOX) + '</div>' + ta("s6", "Kateryna: Hi, Maryna! Try the cake!\nMaryna: Mmm, it looks …", 160) + AI +
      '<div class="bsec">Speaking <span class="sub">Voice message</span></div><p class="ins"><b class="x">7</b>Record a voice message in Telegram (about 1 minute): describe your kitchen on a holiday. '
      'What do you cook? How does it look, smell and taste? When do you get tired? How do you feel at the end of the day? '
      + ua("Говори своїми словами, не читай. Використай look, smell, taste і get.") + '</p>'
      '<div class="card">📌 Checklist: ☐ it looks / smells / tastes + adjective ☐ I got tired ☐ I’m getting… ☐ I feel… ☐ -s with it</div>' + ta("v7", "I sent it ✅", 50) +
      '<div style="margin-top:20px">%s</div>' % (SELF % "I know when to say I am, I got, I’m getting and I feel, and I can describe food with look, smell and taste. How well can you do this now?") + FBC)

XJS = VJS + ("window.HINTS=%s;" % json.dumps(H, ensure_ascii=False)) + r"""document.head.insertAdjacentHTML("beforeend",`<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}
.card{border:1px solid #d6dbe4;border-radius:10px;padding:10px 14px;background:#fff;margin:10px 0}.row .fb{display:inline!important;margin:0 4px}
.ph{font-weight:600;color:#1f6b42;margin:14px 0 4px}.match2{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:760px){.match2{grid-template-columns:1fr}}.mq,.ma{padding:7px 10px;margin:6px 0;border-radius:8px;background:#fff;border:1px solid #d6dbe4}.ma{background:#f3faf6}.mq input{text-align:center;text-transform:uppercase;font-weight:700}
details.rl{margin:8px 0 12px;border:1.5px dashed #2e8b57;border-radius:10px;background:#f7fcf9}details.rl summary{cursor:pointer;padding:8px 14px;color:#1f6b42;font-weight:600}.rb{padding:2px 16px 10px;font-size:15.5px}.rb .en{color:#555;font-size:14.5px}
.tbl{overflow-x:auto}.tbl table{border-collapse:collapse;width:100%;font-size:15px}.tbl th,.tbl td{border:1px solid #d5e9dd;padding:6px 8px;text-align:left}.tbl th{background:#e3f3ea;color:#1f6b42}
.why{font-size:14px;color:#5a5f6a;background:#fff8ec;border-left:3px solid #f0b44c;padding:4px 10px;margin:4px 0 6px;border-radius:4px}s.bad{color:#b03a2e}
.aud{margin:10px 0}.aud audio{width:100%;max-width:560px}.pend{background:#fff8ec;border:1px solid #f0c36d;border-radius:8px;padding:10px 14px}
.row .opt{display:inline-flex;align-items:center;gap:4px;margin:0 14px 0 6px}.row .opt input{margin:0}
.fbl{display:block;margin:0 0 14px;padding:10px 14px;border-radius:10px;background:#fff7e6;border:1.5px solid #f0c36d;color:#7a4b00;text-decoration:none}.fbl:hover{background:#ffefcc}</style>`);"""
secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6)]
SK = {"a": "vocabulary", "b": "vocabulary", "c": "grammar:be / get / feel", "d": "vocabulary:senses", "m": "grammar:be / get / feel", "g": "listening", "h": "listening"}
h = page("🌡", "Be, get, feel", "TOPIC · promised 24.12", "Say how you are, how you change and how you feel (be / get / feel), and describe things with look, sound, taste, smell.",
         "BP A2 2.2 · be / get / feel", CODE, secs, K, VOC, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2, extra_js=XJS, skills=SK)
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True); open(OUT, "w").write(h); print("ok", len(h))
