# Builds maria/lessons/9b/all/hw.html: homework after the 17 Dec lesson (9B start + places to recommend / skip).
# Reuses the CSS and the JS engine of maria/lessons/9a/all/places.html (its first <script> is the engine,
# the second one marks finished sections in the nav). places.html itself is not changed.
import html, json, re, sys, os

REPO = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/outcomes-elementary-course"
SRC = os.path.join(REPO, "maria/lessons/9a/all/places.html")
OUT = os.path.join(REPO, "maria/lessons/9b/all/hw.html")
src = open(SRC, encoding="utf-8").read()

css = src[src.find("<style>") + 7:src.find("</style>")]
css += "\n.wo{font-family:'Barlow Condensed',sans-serif;font-size:18px;letter-spacing:.02em;color:#555}\n"
scripts = re.findall(r"<script>(.*?)</script>", src, re.S)
js, navjs = scripts[0], scripts[-1]

E = lambda s: html.escape(s, quote=True)

WD = {
 "been to": {"ua": "бувати в / їздити до", "ipa": "/biːn tuː/", "col": ["Have you ever been to France?", "I've been to Miami twice.", "I've never been to Rome."], "ex": ["**Have you ever been to** New York? — No, I haven't.", "**I've been to** St. Augustine. It's beautiful."]},
 "visit": {"ua": "відвідати (без in!)", "ipa": "/ˈvɪzɪt/", "col": ["visit New York", "visit my friends", "visit a museum"], "ex": ["We want to **visit New York** next year.", "You should **visit** the Old Town."]},
 "I would recommend …": {"ua": "Я б порадила …", "ipa": "/aɪ wʊd ˌrekəˈmend/", "col": ["I would recommend the Old Town.", "I wouldn't recommend the market."], "ex": ["**I would recommend** the mountain trail. It's quiet.", "**I wouldn't go** to the street market."]},
 "You really should!": {"ua": "Тобі обов'язково варто!", "ipa": "/juː ˈrɪəli ʃʊd/", "col": ["You really should go.", "Oh, you really should!"], "ex": ["Have you been to the Old Town? No? **You really should!**"]},
 "crowds": {"ua": "натовп, юрба", "ipa": "/kraʊdz/", "col": ["big crowds", "I don't like crowds.", "crowded"], "ex": ["There are **big crowds** at the market on Saturday.", "**I don't like crowds.**"]},
 "noisy": {"ua": "галасливий", "ipa": "/ˈnɔɪzi/", "col": ["very noisy", "a noisy street", "quiet ≠ noisy"], "ex": ["The street market is **very noisy**.", "The Old Town is quiet, not **noisy**."]},
 "get robbed": {"ua": "бути пограбованим", "ipa": "/ɡet rɑːbd/", "col": ["You can get robbed.", "I got robbed."], "ex": ["Be careful there. **You can get robbed.**", "My friend **got robbed** in the metro."]},
 "a few / very few": {"ua": "кілька / дуже мало", "ipa": "/ə fjuː/ /ˈveri fjuː/", "col": ["a few people", "very few people", "a few cafés"], "ex": ["There are **very few people** on the trail. It's quiet.", "There are **a few** nice cafés in the Old Town."]},
 "the historical center": {"ua": "історичний центр", "ipa": "/hɪˈstɒrɪkl ˈsentər/", "col": ["the historical center", "old buildings"], "ex": ["**The historical center** is small and beautiful."]},
 "fresh air": {"ua": "свіже повітря", "ipa": "/freʃ eər/", "col": ["breathe fresh air", "go for a long walk"], "ex": ["On the trail you can **breathe fresh air** and **go for a long walk**."]},
}
WD = {k: {"ua": v["ua"], "ipa": v["ipa"], "col": v["col"], "ex": [E(x) for x in v["ex"]]} for k, v in WD.items()}

KEY = {
 # A been to / France
 "p1_1": ["been to"], "p1_2": ["France"], "p1_3": ["been to"], "p1_4": ["Italian"], "p1_5": ["Italy"], "p1_6": ["Ukrainian"],
 # B short answers
 "p2_1": ["No, I haven't."], "p2_2": ["Yes, I have."], "p2_3": ["Yes, I have."], "p2_4": ["No, I haven't."],
 # C visit / go to / in
 "p3_1": ["visit"], "p3_2": ["go to"], "p3_3": ["in"], "p3_4": ["visit"], "p3_5": ["go to"], "p3_6": ["after buying"],
 # D recommend / skip words
 "p4_1": ["historical"], "p4_2": ["quiet"], "p4_3": ["crowds"], "p4_4": ["noisy"], "p4_5": ["get robbed"], "p4_6": ["fresh air"], "p4_7": ["view"], "p4_8": ["go for a long walk"],
 # E a lot of / a few / very few
 "p5_1": ["a lot of"], "p5_2": ["very few"], "p5_3": ["a few"], "p5_4": ["a lot of"], "p5_5": ["very few"],
 # F word order
 "p6_1": ["I would recommend the Old Town", "I would recommend Old Town"],
 "p6_2": ["There are quiet streets in the Old Town"],
 "p6_3": ["Have you ever been to New York"],
 "p6_4": ["You can get robbed there"],
 "p6_5": ["We want to visit New York next year"],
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

# ---------- s1: been to + country / language ----------
s1 = ('<div class="sh">From our lesson <span>Have you ever been to …?</span></div>'
 '<div class="gbox"><div class="gh">been to + place</div>'
 '<p><i>Have you ever <b>been to</b> France? — No, I haven\'t.</i> %s<br><i>I\'ve <b>been to</b> Miami twice. I\'ve never <b>been to</b> Rome.</i></p>'
 '<table class="mtab"><tr><th>country</th><th>language / adjective</th></tr>'
 '<tr><td>France</td><td>French</td></tr><tr><td>Italy</td><td>Italian</td></tr><tr><td>Ukraine</td><td>Ukrainian</td></tr><tr><td>the USA</td><td>American (English)</td></tr></table>'
 '<p class="hint">🇺🇦 Після <b>been</b> кажемо <b>to</b>, а не in: <i>been <b>to</b> France</i>. <b>France</b> = Франція, <b>French</b> = французька мова.</p></div>'
 % say("Have you ever been to France? No, I haven't.")
 + ins("A", "Choose the right word.", "Обери правильне слово: країна чи мова, to чи in.")
 + row(1, "Have you ever %s France?%s" % (sel("p1_1", ["been in", "been to", "visited in"], 130), fb("p1_1")))
 + row(2, "I'd like to go to %s. I love Paris.%s" % (sel("p1_2", ["French", "France"], 120), fb("p1_2")))
 + row(3, "My teacher has %s Venice and Verona.%s" % (sel("p1_3", ["been in", "been to", "be to"], 130), fb("p1_3")))
 + row(4, "Do you speak %s? — A little. Ciao!%s" % (sel("p1_4", ["Italy", "Italian"], 120), fb("p1_4")))
 + row(5, "Rome is the capital of %s.%s" % (sel("p1_5", ["Italy", "Italian"], 120), fb("p1_5")))
 + row(6, "My first language is %s.%s" % (sel("p1_6", ["Ukraine", "Ukrainian"], 130), fb("p1_6")))
 + ctl("p1")
 + ins("B", "Read and choose the short answer.", "Прочитай і обери коротку відповідь.")
 + row(1, "Have you ever been to New York? — %s We want to go next year.%s" % (sel("p2_1", ["Yes, I have.", "No, I haven't.", "No, I don't."], 160), fb("p2_1")))
 + row(2, "Have you ever run a race? — %s I've run a 5K three times.%s" % (sel("p2_2", ["Yes, I have.", "Yes, I do.", "No, I haven't."], 160), fb("p2_2")))
 + row(3, "Have you ever been to Miami? — %s It's a beautiful city.%s" % (sel("p2_3", ["Yes, I have.", "No, I haven't.", "Yes, I was."], 160), fb("p2_3")))
 + row(4, "Have you ever tried snails? — %s And I don't want to!%s" % (sel("p2_4", ["Yes, I have.", "No, I haven't.", "No, I didn't."], 160), fb("p2_4")))
 + ctl("p2"))

# ---------- s2: visit / go to / in ----------
s2 = ('<div class="gbox"><div class="gh">visit · go to · be in</div>'
 '<ul><li><b>visit</b> + place, no preposition: <i>We want to <b>visit New York</b>.</i></li>'
 '<li><b>go to</b> + place: <i>We want to <b>go to</b> New York.</i></li>'
 '<li><b>in</b> + place where you are: <i>I live <b>in</b> Jacksonville.</i></li>'
 '<li><b>after + -ing</b>: <i><b>after buying</b> a Tesla</i></li></ul>'
 '<p class="hint">🇺🇦 Не кажемо <i>visit in New York</i>. Visit — одразу місце.</p></div>'
 + ins("C", "Choose the right words.", "Обери правильний варіант.")
 + row(1, "We want to %s New York next year.%s" % (sel("p3_1", ["visit", "visit in", "go"], 120), fb("p3_1")))
 + row(2, "We want to %s New York by car.%s" % (sel("p3_2", ["go to", "visit in", "go in"], 120), fb("p3_2")))
 + row(3, "I live %s Jacksonville, Florida.%s" % (sel("p3_3", ["in", "to", "at"], 90), fb("p3_3")))
 + row(4, "You should %s the Old Town. It's beautiful.%s" % (sel("p3_4", ["visit", "visit to", "go"], 120), fb("p3_4")))
 + row(5, "Have you ever wanted to %s Europe?%s" % (sel("p3_5", ["go to", "go in", "visit in"], 120), fb("p3_5")))
 + row(6, "We'll drive to New York %s a Tesla.%s" % (sel("p3_6", ["after buy", "after buying", "after we buying"], 160), fb("p3_6")))
 + ctl("p3"))

# ---------- s3: recommend / skip words ----------
WB = ["historical", "quiet", "crowds", "noisy", "get robbed", "fresh air", "view", "go for a long walk"]
s3 = ('<div class="sh">Places <span>Recommend or skip?</span></div>'
 '<div class="wbox">' + "".join("<span>%s</span>" % E(w) for w in WB) + '</div>'
 + ins("D", "Complete the recommendations with the words in the box.", "Заповни пропуски словами з рамки. Це твої фрази з уроку.")
 + '<p class="hint">👍 <b>The Old Town</b></p>'
 + row(1, "I would recommend the Old Town. It's the %s center of the city.%s" % (sel("p4_1", WB, 180), fb("p4_1")))
 + row(2, "There are %s streets and beautiful buildings.%s" % (sel("p4_2", WB, 180), fb("p4_2")))
 + '<p class="hint">👎 <b>The street market</b></p>'
 + row(3, "I wouldn't go to the street market. I don't like big %s.%s" % (sel("p4_3", WB, 180), fb("p4_3")))
 + row(4, "It's very %s. You can't hear your friend.%s" % (sel("p4_4", WB, 180), fb("p4_4")))
 + row(5, "Be careful with your bag. You can %s there.%s" % (sel("p4_5", WB, 180), fb("p4_5")))
 + '<p class="hint">👍 <b>The mountain trail</b></p>'
 + row(6, "You really should go! It's good for you to walk, and there's %s.%s" % (sel("p4_6", WB, 180), fb("p4_6")))
 + row(7, "At the top there's a beautiful %s.%s" % (sel("p4_7", WB, 180), fb("p4_7")))
 + row(8, "You can %s and think about life.%s" % (sel("p4_8", WB, 180), fb("p4_8")))
 + ctl("p4")
 + '<div class="gbox"><div class="gh">a lot of · a few · very few</div>'
 '<ul><li><b>a lot of</b> people = багато людей</li><li><b>a few</b> people = кілька людей</li><li><b>very few</b> people = дуже мало людей</li></ul>'
 '<p class="hint">🇺🇦 Ти єдина з шести студентів того дня згадала <b>few</b>. Закріпимо!</p></div>'
 + ins("E", "Choose <b>a lot of</b>, <b>a few</b> or <b>very few</b>.", "Обери: багато, кілька чи дуже мало.")
 + row(1, "The market is crowded. There are %s people there.%s" % (sel("p5_1", ["a lot of", "a few", "very few"], 130), fb("p5_1")))
 + row(2, "The trail is very quiet. There are %s people there.%s" % (sel("p5_2", ["a lot of", "a few", "very few"], 130), fb("p5_2")))
 + row(3, "There are %s nice cafés in the Old Town: two or three.%s" % (sel("p5_3", ["a lot of", "a few", "very few"], 130), fb("p5_3")))
 + row(4, "%s people at my work are sick this week.%s" % (sel("p5_4", ["A lot of", "A few", "Very few"], 130).replace('data-k="p5_4"', 'data-k="p5_4"'), fb("p5_4")))
 + row(5, "It's early in the morning, so there are %s cars on the road.%s" % (sel("p5_5", ["a lot of", "a few", "very few"], 130), fb("p5_5")))
 + ctl("p5"))
KEY["p5_4"] = ["A lot of"]

# ---------- s4: word order ----------
WO = [("p6_1", "recommend · the Old Town · would · I"), ("p6_2", "quiet streets · in the Old Town · There are"),
      ("p6_3", "been to · Have · New York · you ever"), ("p6_4", "can · there · You · get robbed"),
      ("p6_5", "next year · want to · New York · We · visit")]
s4 = ('<div class="sh">Sentences <span>Word order</span></div>'
 '<div class="gbox"><div class="gh">who – does – what – where – when</div>'
 '<p><i><b>I</b> / <b>would recommend</b> / <b>the Old Town</b>.</i><br><i><b>We</b> / <b>want to visit</b> / <b>New York</b> / <b>next year</b>.</i><br>Question: <i><b>Have</b> you ever <b>been to</b> …?</i></p></div>'
 + ins("F", "Put the words in order and write the sentence.", "Склади речення в правильному порядку: хто – що робить – що – де – коли.")
 + "".join(row(i + 1, '<span class="wo">%s</span><br>%s%s' % (E(w), inp(k, 460, "Write the sentence"), fb(k))) for i, (k, w) in enumerate(WO))
 + ctl("p6"))

# ---------- s5: fix my sentences ----------
FIX = [("f1", "Have you ever been in French?", "Have you ever been to France?"),
       ("f2", "We want to visit in New York.", "We want to visit New York."),
       ("f3", "Yesterday I have is a very headache.", "Yesterday I had a bad headache."),
       ("f4", "I recommended Old Town. It's a beautiful buildings.", "I would recommend the Old Town. There are beautiful buildings."),
       ("f5", "I don't like grooves. You rob.", "I don't like crowds. You can get robbed."),
       ("f6", "Maybe very more.", "Maybe much more.")]
s5 = (ins("G", "These are your sentences from the lesson. Write them correctly.", "Це твої речення з уроку. Напиши їх правильно, потім перевір себе.")
 + "".join(row(i + 1, '<i>%s</i><br>%s' % (E(bad), inp(k, 520, "Write it correctly"))) for i, (k, bad, _) in enumerate(FIX))
 + '<div class="ctl"><button class="btn l" onclick="model(\'mfix\')">Show the answers</button></div>'
 + '<div class="model" id="mfix">' + "".join("<p>%d. %s %s</p>" % (i + 1, E(good), say(good)) for i, (_, _, good) in enumerate(FIX)) + '</div>')

# ---------- s6: voice ----------
VOICE = ("Hi! Welcome to Jacksonville! Have you ever been to the Old Town? No? Oh, you really should go! "
         "There are quiet streets and beautiful old buildings, and the coffee is very tasty. "
         "I wouldn't go to the street market on Saturday. There are big crowds, it's very noisy, and you can get robbed. "
         "And if you like nature, I would recommend the mountain trail. There's fresh air and very few people. Have a great trip!")
s6 = ('<div class="sh">Speaking <span>Voice message</span></div>'
 + ins("🎙", "Record a <b>40-second voice message in Telegram</b> for your teacher. A friend is visiting your city. Recommend <b>one place</b> and tell them about <b>one place to skip</b>. Say why.", "Запиши голосове в Telegram (≈40 секунд): одне місце, яке ти радиш, і одне, куди не варто йти. Поясни чому.")
 + '<ol class="steps"><li><b>Hello</b>: <i>Hi! Welcome to …!</i></li><li><b>Question</b>: <i>Have you ever been to …?</i></li><li><b>Recommend</b>: <i>I would recommend … / You really should go!</i> + why: <i>There are … / It\'s …</i></li><li><b>Skip</b>: <i>I wouldn\'t go to … There are big crowds. / It\'s very noisy.</i></li><li><b>Goodbye</b>: <i>Have a great trip!</i></li></ol>'
 + '<p class="hint">🇺🇦 Спершу напиши план ключовими словами. Перевір порядок слів: хто – що робить – що – де.</p>'
 + row("", ta("v_plan", "My plan: recommend … because … / skip … because …", 70))
 + '<div class="ctl"><button class="btn l" onclick="model(\'mv\')">Show a model message</button>' + '<button class="say big" data-t="%s">▶ Listen to the model</button></div>' % E(VOICE)
 + '<div class="model" id="mv"><p>%s</p></div>' % E(VOICE)
 + row("", "My voice message in Telegram: " + sel("v_sent", ["sent ✅", "not yet"], 140))
 + '<div class="selfa"><div class="l">My outcomes</div><div class="r">How well can you recommend a place and say why? 0 = I need more practice, 5 = I can do it well.<div class="score" id="score">'
 + "".join('<button data-v="%d">%d</button>' % (i, i) for i in range(6))
 + '</div><textarea class="g" data-k="q" style="min-height:60px;margin-top:8px" placeholder="Questions for your teacher (optional) / Питання до вчительки"></textarea></div></div>')

secs = [("s1", "A–B"), ("s2", "C"), ("s3", "D–E"), ("s4", "F"), ("s5", "G"), ("s6", "🎙")]
bodies = [s1, s2, s3, s4, s5, s6]
nav = "<nav>" + "".join('<button data-s="%s"%s>%s</button>' % (s, ' class="on"' if i == 0 else "", l) for i, (s, l) in enumerate(secs)) + "</nav>"
main = "<main>" + "".join('<section id="%s" class="sec%s">%s</section>' % (s, " on" if i == 0 else "", b) for i, ((s, _), b) in enumerate(zip(secs, bodies)))
main += ('<div class="ctl" style="margin-top:28px"><button class="btn" id="submit">Send to my teacher</button><span class="st" id="st2"></span></div>'
         '<div class="done" id="done">✓ Sent to your teacher. You can still change your answers — they save automatically.</div></main>')

chips = "".join('<span data-t="%s" class="sw">%s</span>' % (E(k), E(k)) for k in WD)

js = re.sub(r"const WD=\{.*?\};\n", lambda m: "const WD=" + json.dumps(WD, ensure_ascii=False) + ";\n", js, count=1, flags=re.S)
js = re.sub(r'const LESSON="[^"]*";', 'const LESSON="oa1-9b-hw";', js, count=1)
js = re.sub(r"const KEY=\{.*?\};", lambda m: "const KEY=" + json.dumps(KEY, ensure_ascii=False) + ";", js, count=1, flags=re.S)
assert 'oa1-9b-hw' in js and '"p6_5"' in js and '"crowds"' in js
out = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
 '<title>9B Homework — Have you ever been to …? Places to recommend</title>\n'
 '<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&display=swap" rel="stylesheet">\n'
 '<style>' + css + '</style></head>\n<body>\n'
 '<header><div class="n">9B</div><h1>Have you ever been to …? Recommend or skip</h1><div class="tag">Homework</div></header>\n'
 '<div class="aims"><div class="bar"></div><div class="box"><b>IN THIS PAGE, YOU:</b><ul><li>say <i>been to</i> + a place and answer <i>Yes, I have. / No, I haven\'t.</i></li><li>use <i>visit</i> and <i>go to</i> correctly</li><li>recommend a place or tell a friend to skip it, and say why</li><li>build sentences in the right order</li><li>record a voice message for a visitor</li></ul></div></div>\n'
 '<div class="wrap"><details class="voc" open><summary>📖 Words from our lesson — натисни: переклад, транскрипція, приклади</summary><div class="vgs"><div class="vg"><h4>17 December</h4>' + chips + '</div></div></details>\n'
 '<div class="top"><a href="../../../index.html">← Contents</a><a href="lesson.html">Lesson 9B</a><div class="stb"><span class="st" id="st">Loading…</span></div></div>\n'
 '<div class="tcom" id="tcom"><b>💬 Teacher’s comment</b><div id="tcomt"></div></div>\n'
 + nav + main + '</div>\n'
 '<div class="wcov" id="wcov"><div class="wc"><button class="x" onclick="closeW()">×</button><div id="wcb"></div></div></div>\n'
 '<footer>Outcomes A1 · interactive version for private lessons · Valentyna Hordiienko · Middle Learning Architect</footer>\n'
 '<script>' + js + '</script>\n<script>' + navjs + '</script></body></html>')
open(OUT, "w", encoding="utf-8").write(out)
print("ok", OUT, len(out))
