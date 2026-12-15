# Builds maria/lessons/9a/all/places.html (9A ex 9-10 + recommending + voice message)
# Reuses the CSS and the JS engine of maria/lessons/9a/all/hw.html (hw.html itself is not changed).
import html, json, re, sys, os

REPO = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/outcomes-elementary-course"
D = os.path.join(REPO, "maria/lessons/9a/all")
src = open(os.path.join(D, "hw.html"), encoding="utf-8").read()

css = src[src.find("<style>") + 7:src.find("</style>")]
css += "\ninput.g,select.g{max-width:100%}.fr{display:grid;grid-template-columns:200px 190px 1fr;gap:6px 10px;align-items:start;padding:8px 0;border-bottom:1px solid #f0f0f2}.fr textarea.g{min-height:54px}@media(max-width:700px){.fr{grid-template-columns:1fr}}.mtab td,.mtab th{border:1px solid var(--line);padding:5px 10px;text-align:left;font-size:16px}.mtab{border-collapse:collapse;margin:8px 0;background:#fff}.steps li{margin:4px 0}\n"
js = src[src.rfind("<script>") + 8:src.rfind("</script>")]

E = lambda s: html.escape(s, quote=True)

WD = {
 "You should!": {"ua": "Тобі варто! / Раджу!", "ipa": "/juː ʃʊd/", "col": ["Oh, you should!", "You should go there.", "You should try the fish."], "ex": ["Have you been to St. Augustine? No? Oh, **you should!** It's beautiful.", "**You should go** in the morning."]},
 "Don't!": {"ua": "Не треба! / Не йди туди!", "ipa": "/dəʊnt/", "col": ["Don't! It's boring.", "Don't go there.", "Don't drive fast."], "ex": ["Have you visited the palace? — **Don't!** It's really boring.", "**Don't go** to the mall on Saturday."]},
 "You shouldn't …": {"ua": "Тобі не варто … (поради)", "ipa": "/juː ˈʃʊdnt/", "col": ["You shouldn't go there at night.", "You shouldn't eat there."], "ex": ["It's very expensive. **You shouldn't eat** there.", "**You shouldn't go** by car — there's no parking."]},
 "You must …": {"ua": "Ти мусиш … (дуже сильна порада або правило)", "ipa": "/juː mʌst/", "col": ["You must try it!", "You must have a ticket."], "ex": ["The ice cream is amazing. **You must try** it!", "**You must have** a ticket to go in."]},
 "You mustn't …": {"ua": "Не можна … (правило, заборонено)", "ipa": "/juː ˈmʌsnt/", "col": ["You mustn't swim here.", "You mustn't smoke inside."], "ex": ["There's a red flag. **You mustn't swim** today.", "**You mustn't park** here."]},
 "I recommend …": {"ua": "Я рекомендую …", "ipa": "/aɪ ˌrekəˈmend/", "col": ["I recommend this café.", "I really recommend it."], "ex": ["**I recommend** the coffee house near the river.", "**I don't recommend** going there at the weekend."]},
 "crowded": {"ua": "переповнений людьми", "ipa": "/ˈkraʊdɪd/", "col": ["very crowded", "crowded at the weekend"], "ex": ["The mall is **very crowded** on Saturday.", "The beach isn't **crowded** in the morning."]},
 "view": {"ua": "краєвид", "ipa": "/vjuː/", "col": ["a beautiful view", "a view of the river"], "ex": ["There's **a beautiful view** of the river.", "You should go up to **see the view**."]},
 "It's worth it.": {"ua": "Воно того варте.", "ipa": "/ɪts wɜːθ ɪt/", "col": ["It's really worth it.", "It's not worth it."], "ex": ["It's a long drive, but **it's worth it**.", "The queue is long — **it's not worth it**."]},
}
WD = {k: {"ua": v["ua"], "ipa": v["ipa"], "col": v["col"], "ex": [E(x) for x in v["ex"]]} for k, v in WD.items()}

KEY = {
 "p1_1": ["should"], "p1_2": ["shouldn't", "mustn't"], "p1_3": ["mustn't"], "p1_4": ["must"], "p1_5": ["should"], "p1_6": ["mustn't", "shouldn't"],
 "p2_1": ["You should!"], "p2_2": ["Don't!"], "p2_3": ["Don't!"], "p2_4": ["You should!"], "p2_5": ["You should!"], "p2_6": ["Don't!"],
}

def fb(k): return '<span class="fb" id="fb_%s"><span class="h"></span></span>' % k
def sel(k, opts, w=150): return '<select class="g" data-k="%s" style="width:%dpx"><option value="">—</option>%s</select>' % (k, w, "".join("<option>%s</option>" % E(o) for o in opts))
def inp(k, w, ph=""): return '<input class="g" data-k="%s" style="width:%dpx" placeholder="%s" autocomplete="off">' % (k, w, E(ph))
def ta(k, ph="", h=60): return '<textarea class="g" data-k="%s" placeholder="%s" style="min-height:%dpx"></textarea>' % (k, E(ph), h)
def say(t): return '<button class="say" data-t="%s" title="Listen">🔊</button>' % E(t)
def dlg(lines, label="▶ Listen"): return '<button class="say big" data-d="%s">%s</button>' % (E(json.dumps(lines)), label)
def ins(n, en, ua): return '<div class="ins"><b class="x">%s</b>%s</div><div class="ua">🇺🇦 %s</div>' % (n, en, ua)
def row(n, body): return '<div class="row"><span class="w">%s</span>%s</div>' % (n, body)
def ctl(p): return '<div class="ctl"><button class="btn" onclick="chkSet(\'%s\')">Check</button><span class="res" id="r_%s"></span></div>' % (p, p)

# ---------- s1: recognise ----------
s1 = ('<div class="sh">Developing conversations <span>Recommending</span></div>'
 '<div class="dcbox"><div class="gh">You should! / Don\'t!</div>'
 '<p>When someone hasn\'t been somewhere, we say <b>You should!</b> (it\'s good) or <b>Don\'t!</b> (it\'s bad). Then we say <b>why</b>.</p>'
 '<p><i>A: Have you been to St. Augustine?<br>B: No, I haven\'t.<br>A: Oh, <b>you should!</b> It\'s a beautiful old city.</i> %s</p>'
 '<p><i>A: Have you been to the big mall on Saturday?<br>B: No, I haven\'t.<br>A: <b>Don\'t!</b> It\'s very crowded.</i> %s</p></div>'
 % (dlg([["A", "Have you been to St. Augustine?"], ["B", "No, I haven't."], ["A", "Oh, you should! It's a beautiful old city."]], "▶"),
    dlg([["A", "Have you been to the big mall on Saturday?"], ["B", "No, I haven't."], ["A", "Don't! It's very crowded."]], "▶"))
 + '<div class="gbox"><div class="gh">should · shouldn\'t · must · mustn\'t + verb</div>'
 '<table class="mtab"><tr><th></th><th>meaning</th><th>example</th></tr>'
 '<tr><td><b>should</b></td><td>a good idea ' + '<span class="hint">варто</span></td><td><i>You <b>should go</b> in the morning.</i></td></tr>'
 '<tr><td><b>shouldn\'t</b></td><td>not a good idea <span class="hint">не варто</span></td><td><i>You <b>shouldn\'t eat</b> there. It\'s expensive.</i></td></tr>'
 '<tr><td><b>must</b></td><td>very important / a rule <span class="hint">обов’язково</span></td><td><i>You <b>must try</b> the ice cream! You <b>must have</b> a ticket.</i></td></tr>'
 '<tr><td><b>mustn\'t</b></td><td>a rule: it\'s not allowed <span class="hint">не можна</span></td><td><i>You <b>mustn\'t swim</b> when there\'s a red flag.</i></td></tr>'
 '<tr><td><b>Don\'t + verb</b></td><td>a short, friendly warning</td><td><i><b>Don\'t go</b> by car on Saturday.</i></td></tr></table>'
 '<p class="hint">🇺🇦 Після should / must — дієслово без to і без -ing: <i>You should <b>go</b></i>, не <i>should to go / should going</i>.</p></div>'
 + ins("A", "Choose <b>should</b>, <b>shouldn't</b>, <b>must</b> or <b>mustn't</b>.", "Обери слово. Подумай: це порада чи правило?")
 + row(1, "It's a beautiful old city. You %s go there!%s" % (sel("p1_1", ["should", "shouldn't", "must", "mustn't"], 130), fb("p1_1")))
 + row(2, "The restaurant is very expensive and the food isn't good. You %s eat there.%s" % (sel("p1_2", ["should", "shouldn't", "must", "mustn't"], 130), fb("p1_2")))
 + row(3, "There's a red flag on the beach. You %s swim today.%s" % (sel("p1_3", ["should", "shouldn't", "must", "mustn't"], 130), fb("p1_3")))
 + row(4, "They check tickets at the door. You %s have a ticket.%s" % (sel("p1_4", ["should", "shouldn't", "must", "mustn't"], 130), fb("p1_4")))
 + row(5, "The river walk is lovely in the evening. You %s go after dinner.%s" % (sel("p1_5", ["should", "shouldn't", "must", "mustn't"], 130), fb("p1_5")))
 + row(6, "It's a school zone. You %s drive fast here.%s" % (sel("p1_6", ["should", "shouldn't", "must", "mustn't"], 130), fb("p1_6")))
 + ctl("p1")
 + ins("B", "Read the reason. Is the answer <b>You should!</b> or <b>Don't!</b>?", "Прочитай причину і обери відповідь.")
 + row(1, "Have you tried the coffee there? — No. — %s It's really good.%s" % (sel("p2_1", ["You should!", "Don't!"]), fb("p2_1")))
 + row(2, "Have you been to that shop? — No. — %s It's very expensive.%s" % (sel("p2_2", ["You should!", "Don't!"]), fb("p2_2")))
 + row(3, "Have you been to the museum? — No. — %s It's really boring.%s" % (sel("p2_3", ["You should!", "Don't!"]), fb("p2_3")))
 + row(4, "Have you been to the beach in the morning? — No. — %s It's quiet and beautiful.%s" % (sel("p2_4", ["You should!", "Don't!"]), fb("p2_4")))
 + row(5, "Have you seen the view from the bridge? — No. — %s It's amazing at night.%s" % (sel("p2_5", ["You should!", "Don't!"]), fb("p2_5")))
 + row(6, "Have you driven in Miami? — No. — %s There are crazy drivers.%s" % (sel("p2_6", ["You should!", "Don't!"]), fb("p2_6")))
 + ctl("p2"))

# ---------- s2: ex 9 list ----------
s2 = (ins(9, "Write a list of eight places in your city or country.", "Напиши 8 місць у своєму місті чи країні: парк, кафе, пляж, музей, торговий центр, місто поруч …")
 + '<div class="wbox"><span>a park</span><span>a café / coffee house</span><span>a beach</span><span>a museum</span><span>a mall</span><span>a market</span><span>a small town</span><span>a big city</span><span>a river walk</span><span>a concert hall</span></div>'
 + '<div class="two">' + "".join(row(i, inp("e9_%d" % i, 300, "place " + str(i))) for i in range(1, 9)) + '</div>'
 + '<p class="ins" style="font-size:16.5px">Now write two questions for a visitor. ' + say("Have you been to Downtown Jacksonville?") + '</p>'
 + '<p class="exm">Have you been to …? · Have you ever tried …? · Have you seen …?</p>'
 + row(1, inp("e9_q1", 520, "Have you been to …?")) + row(2, inp("e9_q2", 520, "Have you ever tried …?")))

# ---------- s3: ex 10 frame ----------
MODEL10 = [
 ("👍", "St. Augustine", "You should go there! It's a small, old city — the oldest city in the USA. The streets are really beautiful."),
 ("👍", "Downtown Jacksonville", "You should walk by the river in the evening. The views are beautiful, and it's free."),
 ("👍", "Jacksonville Beach", "You should go early in the morning, because it's quiet. But you mustn't swim when there's a red flag."),
 ("👍", "a local coffee house", "You must try the coffee there! It's small and cosy, and the cakes are great."),
 ("👎", "the big mall on Saturday", "Don't go! It's very crowded and there are long queues."),
 ("👎", "Miami by car", "You shouldn't drive there in the evening. There are crazy drivers and the traffic is terrible."),
]
fr = '<div class="fr hint"><b>place</b><b>👍 / 👎</b><b>sentence + why (because …)</b></div>'
for i in range(1, 5):
    fr += '<div class="fr">%s%s%s</div>' % (inp("e10_g%d" % i, 190, "good place " + str(i)), sel("e10_g%dm" % i, ["You should …", "You must …"], 180), ta("e10_g%dw" % i, "You should go there! It's … because …", 54))
for i in range(1, 3):
    fr += '<div class="fr">%s%s%s</div>' % (inp("e10_b%d" % i, 190, "bad place " + str(i)), sel("e10_b%dm" % i, ["Don't …", "You shouldn't …", "You mustn't …"], 180), ta("e10_b%dw" % i, "Don't go! It's … / You shouldn't … because …", 54))
s3 = (ins(10, "Think of <b>four good places</b> to visit and <b>two bad places</b> (or bad ideas). Write why.", "Чотири місця, куди варто піти 👍, і два, куди не варто 👎. Напиши речення з should / must / mustn't / don't і поясни чому (because …).")
 + '<p class="hint">Use: <b>You should …</b> · <b>You must try …</b> · <b>You shouldn\'t …</b> · <b>You mustn\'t …</b> · <b>Don\'t …!</b> + <b>because it\'s …</b> (beautiful, quiet, cheap, expensive, crowded, boring)</p>'
 + fr
 + '<div class="ctl"><button class="btn l" onclick="model(\'m10\')">Show a model: Jacksonville</button></div>'
 + '<div class="model" id="m10">' + "".join('<p>%s <b>%s</b> — %s %s</p>' % (a, E(b), E(c), say(c)) for a, b, c in MODEL10)
 + '<p class="hint">Check your sentences: is there a verb? <i>It <b>is</b> beautiful. There <b>are</b> crazy drivers.</i></p></div>')

# ---------- s4: ex 11 conversations ----------
M11 = [["A", "Have you been to St. Augustine?"], ["B", "No, I haven't."], ["A", "Oh, you should! It's a beautiful old city. You must try the ice cream there."],
       ["B", "Have you been to the big mall on Saturday?"], ["A", "No, but I'd like to go."], ["B", "Don't! It's very crowded."]]
s4 = (ins(11, "Write two mini-conversations about your places: one with <b>You should!</b> and one with <b>Don't!</b>", "Склади дві міні-розмови. Потім прочитай їх уголос, двома голосами.")
 + row(1, "A: Have you been to %s? &nbsp;B: No, I haven't. &nbsp;A: Oh, you should! %s" % (inp("e11_1p", 200, "place"), inp("e11_1w", 320, "It's … You must …")))
 + row(2, "A: Have you been to %s? &nbsp;B: No, but I'd like to go. &nbsp;A: Don't! %s" % (inp("e11_2p", 200, "place"), inp("e11_2w", 320, "It's very …")))
 + '<div class="ctl"><button class="btn l" onclick="model(\'m11\')">Show a model</button>' + dlg(M11, "▶ Listen to the model") + '</div>'
 + '<div class="model" id="m11">' + "".join("<p><b>%s:</b> %s</p>" % (w, E(t)) for w, t in M11) + '</div>')

# ---------- s5: voice ----------
VOICE = ("Hi! Welcome to Florida! Have you been to St. Augustine? No? Oh, you should go! It's about an hour from Jacksonville by car. "
         "It's a small, old city — the oldest city in the USA. The streets are very beautiful, and there are nice cafés. "
         "You should go in the morning, because in the afternoon it's crowded. And you must try the ice cream there! "
         "Don't go by car on Saturday — parking is a problem. Have a great trip! Bye!")
s5 = ('<div class="sh">Speaking <span>Voice message</span></div>'
 + ins("🎙", "Record a <b>40-second voice message in Telegram</b> for your teacher. A friend is visiting your city. Recommend <b>one place</b>.", "Запиши голосове в Telegram (≈40 секунд). Друг/подруга приїжджає у твоє місто — порадь одне місце.")
 + '<ol class="steps"><li><b>Hello</b> — <i>Hi! Welcome to …!</i></li><li><b>Question</b> — <i>Have you been to …?</i></li><li><b>Recommend</b> — <i>Oh, you should go! It\'s …</i></li><li><b>Two reasons</b> — <i>because it\'s … / there are …</i></li><li><b>A tip</b> — <i>You must try … / You mustn\'t … / Don\'t …</i></li><li><b>Goodbye</b> — <i>Have a great trip! Bye!</i></li></ol>'
 + '<p class="hint">🇺🇦 Спершу напиши план (ключові слова, не текст). Говори повільно. Одна помилка — не страшно, головне: <b>is / are</b> у кожному реченні.</p>'
 + row("", ta("v_plan", "My plan: place … / why … / tip …", 70))
 + '<div class="ctl"><button class="btn l" onclick="model(\'m12\')">Show a model message</button>' + '<button class="say big" data-t="%s">▶ Listen to the model</button></div>' % E(VOICE)
 + '<div class="model" id="m12"><p>%s</p></div>' % E(VOICE)
 + row("", "My voice message in Telegram: " + sel("v_sent", ["sent ✅", "not yet"], 140))
 + '<div class="selfa"><div class="l">My outcomes</div><div class="r">How well can you recommend a place now? 0 = I need more practice, 5 = I can do it well.<div class="score" id="score">'
 + "".join('<button data-v="%d">%d</button>' % (i, i) for i in range(6))
 + '</div><textarea class="g" data-k="q" style="min-height:60px;margin-top:8px" placeholder="Questions for your teacher (optional) / Питання до вчительки"></textarea></div></div>')

secs = [("s1", "A–B"), ("s2", "9"), ("s3", "10"), ("s4", "11"), ("s5", "🎙")]
bodies = [s1, s2, s3, s4, s5]
nav = "<nav>" + "".join('<button data-s="%s"%s>%s</button>' % (s, ' class="on"' if i == 0 else "", l) for i, (s, l) in enumerate(secs)) + "</nav>"
main = "<main>" + "".join('<section id="%s" class="sec%s">%s</section>' % (s, " on" if i == 0 else "", b) for i, ((s, _), b) in enumerate(zip(secs, bodies)))
main += ('<div class="ctl" style="margin-top:28px"><button class="btn" id="submit">Send to my teacher</button><span class="st" id="st2"></span></div>'
         '<div class="done" id="done">✓ Sent to your teacher. You can still change your answers — they save automatically.</div></main>')

chips = "".join('<span data-t="%s" class="sw">%s</span>' % (E(k), E(k)) for k in WD)

# engine: same as hw.html, own lesson id, words and answer key; checkbox support added to collect/fill
js = re.sub(r"const WD=\{.*?\};\n", lambda m: "const WD=" + json.dumps(WD, ensure_ascii=False) + ";\n", js, count=1, flags=re.S)
js = re.sub(r'const LESSON="[^"]*";', 'const LESSON="oa1-9a-places";', js, count=1)
js = re.sub(r"const KEY=\{.*?\};", lambda m: "const KEY=" + json.dumps(KEY, ensure_ascii=False) + ";", js, count=1, flags=re.S)
assert 'oa1-9a-places' in js and '"p1_1"' in js and '"You should!"' in js
out = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
 '<title>9A My places — You should! Don\'t!</title>\n'
 '<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&display=swap" rel="stylesheet">\n'
 '<style>' + css + '</style></head>\n<body>\n'
 '<header><div class="n">9A</div><h1>My places: You should! Don\'t!</h1><div class="tag">Homework 2</div></header>\n'
 '<div class="aims"><div class="bar"></div><div class="box"><b>IN THIS PAGE, YOU:</b><ul><li>recommend places with should / shouldn\'t / must / mustn\'t / don\'t</li><li>write about places in your city and say why</li><li>record a voice message for a visitor</li></ul></div></div>\n'
 '<div class="wrap"><details class="voc" open><summary>📖 Useful phrases — натисни: переклад, транскрипція, приклади</summary><div class="vgs"><div class="vg"><h4>Recommending</h4>' + chips + '</div></div></details>\n'
 '<div class="top"><a href="../../../index.html">← Contents</a><a href="hw.html">Homework 9A (ex 3–8)</a><div class="stb"><span class="st" id="st">Loading…</span></div></div>\n'
 '<div class="tcom" id="tcom"><b>💬 Teacher’s comment</b><div id="tcomt"></div></div>\n'
 + nav + main + '</div>\n'
 '<div class="wcov" id="wcov"><div class="wc"><button class="x" onclick="closeW()">×</button><div id="wcb"></div></div></div>\n'
 '<footer>Outcomes A1 · interactive version for private lessons · Valentyna Hordiienko · Middle Learning Architect</footer>\n'
 '<script>' + js + '</script></body></html>')
open(os.path.join(D, "places.html"), "w", encoding="utf-8").write(out)
print("ok", len(out))
