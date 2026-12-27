"""Kate · homework after the free-talk lesson on 17.12.2026 (day off, gas station story, Christmas plans). Page name hw-17 under 4.5.
1 words from the lesson · 2 her own mistakes with why (UA + EN) · 3 have something done · 4 I wish · 5 voice message about the holidays.
Usage: python3 build_b1_hw_17_kate.py OUT.html [STUDENT_CODE]"""
import sys, json
from bp_page import page, fb, sel, inp, ta, ctl, SELF
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
K = {}; WHY = {}
RULE = lambda body: '<details class="rule"><summary>📘 Відкрий, подивись правило</summary><div>%s</div></details>' % body
def v(*xs):
    out = []
    for x in xs:
        for a in (x, x.replace(",", ""), x.replace("’", "'"), x.replace(",", "").replace("’", "'")): out.append(a)
    return list(dict.fromkeys(out))
INTRO = ('<div class="card" style="background:linear-gradient(135deg,#eef4ff,#fdf3ff);border:0;margin-bottom:16px">'
         '<div style="font-size:12px;font-weight:700;letter-spacing:.06em;color:#5b6b8c">AFTER OUR LESSON ON 17.12 · ABOUT 25 MINUTES · BEFORE 29.12</div>'
         '<div style="font-size:18px;font-weight:700;margin-top:4px">Your words and your own sentences from the free talk: your day off, the gas station story and your holiday plans.</div>'
         '<div style="color:#6d6e70;font-size:14.5px;margin-top:6px">🇺🇦 Слова й твої речення з розмови 17 грудня. У кінці — голосове про свята: ми почнемо з цього урок 29 грудня.</div></div>')
# 1 words
W = [("a day off", "вихідний день"), ("dye my hair", "фарбувати волосся"), ("a canteen", "їдальня"), ("decorate the tree", "прикрашати ялинку"),
     ("a Christmas fair", "різдвяний ярмарок"), ("It’s not fair.", "Це нечесно."), ("a different vibe", "інша атмосфера"), ("fall asleep", "заснути")]
M = sorted(m for _, m in W)
r1 = []
for i, (w, m) in enumerate(W):
    k = "w1_%d" % (i + 1); K[k] = [m]
    r1.append('<div class="row"><span style="display:inline-block;width:190px;font-weight:500">%s</span>%s%s</div>' % (w, sel(k, M, 230), fb(k)))
s1 = (INTRO + '<div class="bsec">Words <span class="sub">from 17 December</span></div><p class="ins"><b class="x">1</b>Match the words with the Ukrainian meaning.</p>' + "".join(r1) + ctl("w1"))
# 2 mistakes
MS = [("My friend tell me a funny story.", v("My friend told me a funny story."), "past form of <i>tell</i> is <b>told</b> — 🇺🇦 минулий час: tell → <b>told</b>"),
      ("The cashier closed her eyes and sleeped.", v("The cashier closed her eyes and fell asleep."), "<i>sleeped</i> doesn’t exist; <b>fall asleep → fell asleep</b> = заснути — 🇺🇦 «заснула» = fell asleep"),
      ("Girl opened the eyes.", v("The girl opened her eyes."), "a singular noun needs <b>the</b>; eyes are <b>her</b> eyes — 🇺🇦 перед іменником в однині потрібен артикль; «свої очі» = her eyes"),
      ("It’s wrote on the box.", v("It’s written on the box.", "It is written on the box."), "passive = be + 3rd form: <b>written</b> — 🇺🇦 пасив: is + 3-тя форма (write → written)"),
      ("We visited gas station at the morning.", v("We went to a gas station in the morning.", "We stopped at a gas station in the morning.", "We visited a gas station in the morning."), "<b>a</b> gas station; <b>in</b> the morning — 🇺🇦 артикль a + «вранці» = in the morning"),
      ("Next year we want to go to vacation near the Bucharest.", v("Next year we want to go on vacation near Bucharest."), "go <b>on</b> vacation; cities have no <i>the</i> — 🇺🇦 у відпустку = on vacation; перед назвою міста артикля немає"),
      ("They will open our doors after 15 days.", v("They will open their doors after 15 days.", "They will open their doors in 15 days."), "they → <b>their</b> — 🇺🇦 «вони відкриють свої двері» = their doors, не our"),
      ("The holiday started 25th of December and end 15 of January.", v("The holiday starts on 25 December and ends on 15 January.", "The holiday started on 25 December and ends on 15 January.", "The holiday starts on 25 December and ends on 15 January"), "<b>on</b> + date; it → <b>starts / ends</b> with -s — 🇺🇦 перед датою on; після it дієслово з -s")]
r2 = []
for i, (bad, good, why) in enumerate(MS):
    k = "m2_%d" % (i + 1); K[k] = good
    r2.append('<div class="row"><span class="w">%d</span><s style="color:#b03a2e">%s</s><br><span class="hint">❓ %s</span><br>%s%s</div>' % (i + 1, bad, why, inp(k, 620, "Write the correct sentence"), fb(k)))
s2 = ('<div class="bsec">Work with your mistakes</div><p class="ins"><b class="x">2</b>These are your sentences from the lesson. Write each sentence correctly. The note under each line shows why it is wrong.</p>' +
      "".join(r2) + ctl("m2") +
      RULE('<p><b>Irregular past forms:</b> tell → told · fall asleep → fell asleep · get → got · pay → paid · go → went · take → took · write → wrote → <b>written</b> (3rd form)</p>'
           '<p><b>Small words:</b> <b>in</b> the morning · <b>on</b> 25 December · go <b>on</b> vacation · go <b>to</b> a gas station · near Bucharest (no <i>the</i>) · they → <b>their</b></p>'
           '<p>🇺🇦 Історію розповідаємо в минулому часі; неправильні дієслова мають свою форму. Іменник в однині — з a / the / my / her.</p>'))
# 3 have something done
H = [("I didn’t cut my hair myself. I %s my hair %s at the salon.", [["had"], ["cut"]]),
     ("Before Christmas I %s my roots %s.", [["had"], ["done"]]),
     ("I’ve %s my hair %s, do you like the colour?", [["had"], ["dyed"]]),
     ("Our car is old, so we %s it %s every year.", [["have", "get"], ["checked", "serviced", "repaired"]])]
r3 = []; n = 0
for i, (s, ans) in enumerate(H):
    gaps = []
    for a in ans:
        n += 1; k = "h3_%d" % n; K[k] = a; gaps.append(inp(k, 90))
    r3.append('<div class="row"><span class="w">%d</span>%s%s</div>' % (i + 1, s % tuple(gaps), "".join(fb("h3_%d" % j) for j in range(n - len(ans) + 1, n + 1))))
s3 = ('<div class="bsec">Grammar <span class="sub">Have something done</span></div><p class="ins"><b class="x">3</b>Someone else does it for you. Complete with <b>have / had</b> + the 3rd form.</p>' +
      "".join(r3) + ctl("h3") +
      RULE('<p><b>have + thing + 3rd form</b> = someone else does it for you: I <b>had</b> my roots <b>done</b>. I’ve <b>had</b> my hair <b>dyed</b>. We <b>have</b> the car <b>checked</b>.</p>'
           '<p>Compare: I <b>dyed</b> my hair = I did it myself.</p><p>🇺🇦 «Мені пофарбували волосся» = I had my hair dyed (не «my hair renovate»).</p>'))
# 4 I wish
IW = [("I wish I %s (have) more free time.", ["had"]), ("I wish I %s (live) near the sea.", ["lived"]), ("I wish I %s (can) go to Bucharest more often.", ["could"])]
r4 = []
for i, (s, a) in enumerate(IW):
    k = "i4_%d" % (i + 1); K[k] = a
    r4.append('<div class="row"><span class="w">%d</span>%s%s</div>' % (i + 1, s % inp(k, 90), fb(k)))
s4 = ('<div class="bsec">Grammar <span class="sub">I wish</span></div><p class="ins"><b class="x">4</b>Put the verb one step back.</p>' + "".join(r4) + ctl("i4") +
      RULE('<p>After <b>I wish</b>, the verb goes one step back: have → <b>had</b>, live → <b>lived</b>, can → <b>could</b>.</p><p>🇺🇦 «Шкода, що в мене немає часу / як би я хотіла…» = I wish I had more time.</p>') +
      '<p class="ins">Now write one sentence about yourself with <i>I wish</i>.</p>' + ta("i4b", "I wish I …", 50))
# 5 voice
s5 = ('<div class="bsec wr">SPEAKING</div><p class="ins"><b class="x">5</b>A 45-second voice message in Telegram to your teacher: your holidays.</p>'
      '<div class="gbox"><div class="gh">Plan</div><p>1 Where did you go / what did you do? · 2 One funny or nice moment (like the gas station story) · 3 What are you planning for New Year’s Eve?</p>'
      '<p>Use at least <b>five past forms</b> (went, had, took, spent, got…), <b>in the morning / on 25 December</b> and, if you can, <b>I had my … done</b> or <b>I wish …</b>.</p></div>' +
      ta("v5", "Notes for your voice message (not the full text): went to … · spent … · the best moment …", 80) +
      '<p class="hint">🇺🇦 Запиши голосове в Telegram і надішли мені до уроку 29 грудня. Ми почнемо з цього урок.</p>' +
      '<div style="margin-top:20px">%s</div>' % (SELF % "How well can you tell a short story about your holidays in the past?"))
VOC = [("Words from 17 December", ["a day off", "dye my hair", "have my roots done", "a canteen", "decorate the tree", "a Christmas fair", "a different vibe", "fall asleep → fell asleep"]),
       ("Past forms", ["told", "fell asleep", "got", "paid", "went", "took", "had", "spent"])]
JS = ('const st=document.createElement("style");st.textContent="details.rule{margin:10px 0;border:1.5px dashed #e8894a;border-radius:6px;background:#fffaf6;max-width:860px}details.rule summary{cursor:pointer;padding:6px 12px;color:#c4642a;font-weight:500}details.rule div{padding:2px 14px 8px}details.rule p{margin:5px 0}";document.head.appendChild(st);'
      'window.WHY=%s;' % json.dumps(WHY, ensure_ascii=False))
html = page("4.5", "Homework after 17 December", "HOMEWORK", "Your words, your stories and your mistakes from the free talk on 17 December, and a voice message about your holidays.",
            "BP B1 4.5 Homework after 17 Dec · hw-17", CODE, [("1 Words", s1), ("2 Mistakes", s2), ("3 Have sth done", s3), ("4 I wish", s4), ("5 Voice", s5)], K, VOC, extra_js=JS)
open(OUT, "w").write(html)
print("ok", len(K))
