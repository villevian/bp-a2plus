"""Business Partner A2 · Unit 7 TEST — the coursebook test (BP_A2_Tests_Unit_7) adapted to our IT version of Unit 7.
Same structure and points as the book: Language 1–5 (30) · Listening 6–7 (10, own audio test7-01/02.mp3, Piper voices) · Writing 8 (10, teacher marks).
Usage: python3 build_a2_test_7.py ROOT_LESSON_DIR(7-5) [STUDENT_CODE]  -> ROOT/all/test.html
"""
import sys, os
from bp_page import page, fb, sel, inp, ta, ctl, SELF
ROOT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
ACC, ACC2, DARK, GR2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
K = {}
def pts(n): return '<p class="hint" style="text-align:right;margin:4px 0 0">— / %d points</p>' % n
def h(sec, num, txt): return '<div class="bsec">%s</div><p class="ins"><b class="x">%s</b>%s</p>' % (sec, num, txt)
def aud(src, label): return '<div class="aud" style="margin:10px 0"><b>🔊 %s</b><br><audio controls preload="none" src="../audio/%s" style="width:100%%;max-width:520px"></audio></div>' % (label, src)
def gap(k, w=150): return inp(k, w)
def tc(p): return ('<div class="tctl"><input type="hidden" class="g" data-k="lock_%s"><button class="btn" id="tb_%s" onclick="tChk(\'%s\')">Check</button>'
                   '<span class="res" id="r_%s"></span><span class="hint" id="tw_%s" style="margin-left:10px">One try only: after Check you can’t change your answers.</span></div>') % (p, p, p, p, p)
# 1 — typed, Ukrainian hint instead of the first letter
I1 = [("The ", "(дизайн, зовнішній вигляд)", " of the new laptop is beautiful, but it gets very hot.", ["design"]),
      ("I travel a lot, so ", "(вага — скільки важить ноутбук)", " is the most important thing for me — I need a light laptop.", ["weight"]),
      ("The app is cheap and has all the features we need. It’s real ", "(вигідна покупка: гарна якість за свою ціну — 3 слова)", ".", ["value for money"]),
      ("Users say the new menu is confusing. We need to improve the ", "(користувацький досвід: наскільки зручно людям користуватися застосунком — 2 слова)", " of our app.", ["user experience"]),
      ("Face ID and two-factor login are the main ", "(функції безпеки — 2 слова)", " of this phone.", ["security features", "security feature"])]
for i, (_, _, _, a) in enumerate(I1): K["t1_%d" % (i + 1)] = a
s1 = (h("Language · 7.1 Vocabulary", "1", "Complete the sentences. The Ukrainian hint tells you the meaning. Write the English word or phrase.") +
      '<div class="row"><i>0 The <b>speed</b> <span class="hint">(швидкість)</span> of our office wi-fi is great — 500 megabits.</i></div>' +
      "".join('<div class="row">%d %s%s <span class="hint">%s</span>%s</div>' % (i + 1, a, gap("t1_%d" % (i + 1), 190), u, c) for i, (a, u, c, _) in enumerate(I1)) + tc("t1") + pts(5))
# 2 — what kind of fee? typed
I2 = [("Netflix takes €15.99 from my card on the 1st of every month.", ["monthly fee", "monthly", "a monthly fee", "subscription fee"]),
      ("I stopped my gym contract after three months and had to pay €50.", ["cancellation fee", "cancellation", "a cancellation fee", "early termination fee", "termination fee"]),
      ("The website costs €38,000, and this price won’t change.", ["fixed fee", "fixed", "a fixed fee"]),
      ("The hotel is €90 a night, plus €5 when you reserve a room online.", ["booking fee", "booking", "a booking fee", "reservation fee"]),
      ("The plan looked cheap, but there was a €6 ‘service charge’ in the small print.", ["hidden fee", "hidden", "a hidden fee"])]
for i, (_, a) in enumerate(I2): K["t2_%d" % (i + 1)] = a
s2 = (h("Language · 7.2 Vocabulary", "2", "What kind of fee is it? Write <b>two words</b>: … fee.") +
      '<div class="row"><i>0 You pay €3 extra if you want delivery in 24 hours. → <b>additional fee</b></i></div>' +
      "".join('<div class="row">%d %s → %s</div>' % (i + 1, q, gap("t2_%d" % (i + 1), 210)) for i, (q, _) in enumerate(I2)) + tc("t2") + pts(5))
# 3 — comparatives, typed model + form (spelling, irregulars)
TAB3 = ('<table class="tb" style="max-width:520px"><tr><th></th><th>ByteBook 15</th><th>Nova Air 13</th></tr><tr><td>Screen</td><td>15.6 inches</td><td>13.3 inches</td></tr>'
        '<tr><td>Thickness</td><td>18 mm</td><td>11 mm</td></tr><tr><td>Battery life</td><td>12 hours</td><td>7 hours</td></tr><tr><td>Weight</td><td>1.9 kg</td><td>1.1 kg</td></tr>'
        '<tr><td>Security</td><td>★★★</td><td>★★★★★</td></tr><tr><td>Price</td><td>€1,900</td><td>€1,100</td></tr></table>')
MODELS = ["ByteBook", "the ByteBook", "ByteBook 15", "the ByteBook 15"]; NOVA = ["Nova Air", "the Nova Air", "Nova Air 13", "the Nova Air 13"]
I3 = [("The %s has a %s (big) screen.", [("m", MODELS), ("c", ["bigger"])]), ("The %s is %s (thin).", [("m", NOVA), ("c", ["thinner"])]),
      ("The battery of the Nova Air is %s (bad) than the ByteBook’s.", [("c", ["worse"])]), ("The %s is %s (light).", [("m", NOVA), ("c", ["lighter"])]),
      ("The Nova Air is %s (cheap) and %s (secure) than the ByteBook.", [("c", ["cheaper"]), ("c", ["more secure"])])]
n3 = 0; rows = []
for i, (t, parts) in enumerate(I3):
    fs = []
    for kind, ans in parts:
        n3 += 1; k = "t3_%d" % n3; K[k] = ans; fs.append(gap(k, 130))
    rows.append('<div class="row">%d %s</div>' % (i + 1, t % tuple(fs)))
s3 = (h("Language · 7.1 Grammar", "3", "Look at the table. Write the laptop model and the comparative form of the word in brackets. Be careful with spelling!") + TAB3 +
      '<div class="row"><i>0 The <b>ByteBook</b> has a <b>longer</b> (long) battery life.</i></div>' + "".join(rows) + tc("t3") + pts(5))
# 4 — superlatives incl. irregular and spelling
SUP = [("bad", ["the worst"]), ("easy", ["the easiest"]), ("expensive", ["the most expensive"]), ("big", ["the biggest"]), ("reliable", ["the most reliable"]), ("good", ["the best"])]
for i, (_, a) in enumerate(SUP): K["t4_%d" % (i + 1)] = a
g4 = [gap("t4_%d" % (i + 1), 170) for i in range(6)]
s4 = (h("Language · 7.3 Grammar", "4", "Complete the review with the superlative form of the words in brackets. Don’t forget <b>the</b>.") +
      ('<div class="card" style="max-width:720px;line-height:2.3"><b>⭐ We tested three cloud providers</b><br>CloudDesk has ¹%s (bad) support of the three — they answer emails after three days! '
       'FastNet is ²%s (easy) to use, but it’s also ³%s (expensive). SkyLink has ⁴%s (big) number of users in Europe and ⁵%s (reliable) service — it never stops working. '
       'In my opinion, SkyLink is ⁶%s (good) choice for a small IT company.</div>') % tuple(g4) + tc("t4") + pts(5))
# 5 — one box with distractors
BOX5 = ["aim of", "purpose", "I’ll explain", "I explain", "I’m", "I", "First", "Then", "Finally", "Last", "provider", "provide", "based", "base", "range", "offices"]
A5 = ["I’m", "aim of", "I’ll explain", "First", "Then", "Finally", "provider", "based", "range", "offices"]
for i, a in enumerate(A5): K["t5_%d" % (i + 1)] = [a] + (["I'm"] if a == "I’m" else []) + (["I'll explain"] if a == "I’ll explain" else [])
o5 = sorted(BOX5, key=str.lower)
g5 = [sel("t5_%d" % (i + 1), o5, 140) for i in range(10)]
s5 = (h("Language · 7.4 Speaking", "5", "Complete the presentation with words from the box. There are <b>six extra words</b> you don’t need.") +
      '<p class="hint">Box: <b>%s</b></p>' % " · ".join(o5) +
      ('<div class="card" style="max-width:720px;line-height:2.3">So, <b>⁰good morning</b>, everyone. Some of you know me. ¹%s Olha Koval, the Product Manager here at BrightCode. The ²%s today’s presentation is to tell you about our company. ³%s all you need to know about our new apps.<br><br>'
       'So, ⁴%s, I’ll tell you about our company. ⁵%s, we’ll go on to talk about our new apps for next year. ⁶%s, I’ll tell you about our marketing ideas.<br><br>'
       'So, about our company. We are the number one ⁷%s of mobile apps for online shops in Ukraine. We’re ⁸%s in Lviv. We offer a ⁹%s of apps for shops, cafés and restaurants. We also have ¹⁰%s in Warsaw and in Berlin.</div>') % tuple(g5) + tc("t5") + pts(10))
# 6
A6 = [("Fixed annual contract", ["€1,200", "1200", "1,200", "€1200", "1200 euros", "1,200 euros", "1 200", "€1 200", "one thousand two hundred euros"]),
      ("Additional fee for", ["weekend work", "weekends", "weekend", "work at the weekend", "working at weekends", "work at weekends", "weekend working"]),
      ("Pay the fee every", ["month", "1 month", "one month"]), ("Cancellation fee (after the first month)", ["€200", "200", "200 euros", "€ 200", "two hundred euros"]),
      ("All fees include", ["remote support", "remote support by chat and phone", "support by chat and phone", "remote support by phone and chat"])]
for i, (_, a) in enumerate(A6): K["t6_%d" % (i + 1)] = a
s6 = (h("Skills · Listening", "6", "Listen to a phone call and complete the information. Write a number or 1–3 words. Listen carefully: the speakers say some wrong numbers too! You can listen twice.") +
      aud("test7-01.mp3", "Track 7.01 — CloudSafe IT Support (1 min 10 sec)") +
      '<table class="tb" style="max-width:600px"><tr><th colspan="2">CloudSafe IT Support</th></tr><tr><td>Support fee — one visit</td><td><i>⁰ €40 per hour</i></td></tr>' +
      "".join('<tr><td>%s</td><td>%s %s</td></tr>' % (l, "¹²³⁴⁵"[i], gap("t6_%d" % (i + 1), 210)) for i, (l, _) in enumerate(A6)) + '</table>' + tc("t6") + pts(5))
# 7
T7 = [("HireTech has offices in only one city.", "F"), ("You can see all HireTech’s jobs on its website.", "T"), ("Most of HireTech’s work is short projects.", "F"),
      ("A client pays a bigger percentage for a senior developer than for a junior.", "T"), ("Like some other agencies, HireTech charges extra for background checks.", "F")]
for i, (_, a) in enumerate(T7): K["t7_%d" % (i + 1)] = [a]
s7 = (h("Skills · Listening", "7", "Listen to a talk and decide if the sentences are true (T) or false (F). You can listen twice.") + aud("test7-02.mp3", "Track 7.02 — HireTech Recruitment (40 sec)") +
      '<div class="row"><i>0 HireTech has one speciality. → <b>T</b></i></div>' +
      "".join('<div class="row">%d %s %s</div>' % (i + 1, q, sel("t7_%d" % (i + 1), ["T", "F"], 70)) for i, (q, _) in enumerate(T7)) + tc("t7") + pts(5))

# ===== Part 2: from our lesson (presentations) =====
I9 = [("Thank you for ", ["attending", "visiting"], " this presentation.", "attending"),
      ("I’ll explain ", ["shortly", "briefly"], " how the app works — in two minutes.", "briefly"),
      ("Please wait, the meeting will start ", ["briefly", "shortly"], ".", "shortly"),
      ("I work ", ["hard", "hardly"], " — every day until 8 p.m.", "hard"),
      ("I ", ["hard", "hardly"], " work on Fridays — only one hour.", "hardly"),
      ("You need to ", ["do", "finish", "complete"], " the registration to start using the app.", "complete"),
      ("", ["Let me", "Let’s me", "Let’s"], " tell you about our new app.", "Let me"),
      ("Users love the app thanks to ", ["it’s", "its"], " user-friendly interface.", "its")]
for i, (_, _, _, a) in enumerate(I9): K["t9_%d" % (i + 1)] = [a]
s9 = (h("From our lesson · Presenting", "9", "Choose the correct word.") +
      "".join('<div class="row">%d %s%s%s</div>' % (i + 1, a, sel("t9_%d" % (i + 1), o, 120), b) for i, (a, o, b, _) in enumerate(I9)) + tc("t9") + pts(8))
I10 = [("It allow users to keep track of their spending.", ["allows"]), ("The report include all expenses for the past month.", ["includes"]),
       ("I tested the app before submit it.", ["submitting"]), ("I don’t ready for the presentation.", ["I’m not", "I am not", "am not", "'m not", "im not"]),
       ("Tell me more about the project on the interview.", ["at", "during", "at the interview", "during the interview"]),
       ("I created this app to get my .NET skills.", ["develop", "improve", "to develop"])]
for i, (_, a) in enumerate(I10): K["t10_%d" % (i + 1)] = a
s10 = (h("From our lesson · Correct the mistakes", "10", "Each sentence has <b>one</b> mistake. Write only the <b>correct word(s)</b>.") +
       '<div class="row"><i>0 Let’s me tell you about it. → <b>Let me</b></i></div>' +
       "".join('<div class="row">%d %s → %s</div>' % (i + 1, q, gap("t10_%d" % (i + 1), 170)) for i, (q, _) in enumerate(I10)) + tc("t10") + pts(6))
I11 = [("designed / who / the app / is / for", ["Who is the app designed for?"]), ("about / what / your presentation / is", ["What is your presentation about?"]),
       ("did / work / who / you / with", ["Who did you work with?"]), ("does / what / the report / include", ["What does the report include?"])]
for i, (_, a) in enumerate(I11): K["t11_%d" % (i + 1)] = a
s11 = (h("From our lesson · Questions", "11", "Put the words in order to make questions. Remember: the preposition goes to the <b>end</b>.") +
       '<div class="row"><i>0 from / are / where / you → <b>Where are you from?</b></i></div>' +
       "".join('<div class="row">%d <i>%s</i><br>%s</div>' % (i + 1, q, gap("t11_%d" % (i + 1), 380)) for i, (q, _) in enumerate(I11)) + tc("t11") + pts(4))
CL12 = ["Good morning, everyone. My name is … and I’m a …", "The aim of today’s presentation is to …", "First, … Then, … Finally, …", "Let me tell you about …",
        "It allows users to … / It helps users to …", "keep track of · generate reports · user-friendly", "So, that’s the end of my presentation. Thank you for listening.",
        "Answer 2 questions: Who is it designed for? How did you test it?"]
s12 = (h("Speaking · Your presentation", "12", "Record a <b>voice message (2–3 minutes)</b> and send it to your teacher in <b>Telegram</b>: present your app (or your company / a product you like). Don’t read every word — look at your notes only. Tick what you used.") +
       '<p class="hint">Запишіть голосове повідомлення (2–3 хв) і надішліть викладачу в Telegram. Не читайте текст — дивіться лише на ключові слова.</p>' +
       "".join('<label class="row" style="display:block;cursor:pointer"><input type="checkbox" class="c12" data-i="%d" onchange="c12()"> %s</label>' % (i + 1, c) for i, c in enumerate(CL12)) + '<input type="hidden" class="g" data-k="t12_used">' +
       '<p class="hint">Your teacher marks the speaking task (10 points): structure, presenting phrases, Unit 7 words, it + -s, fluency.</p>' + pts(10))

# 8
TAB8 = ('<table class="tb" style="max-width:600px"><tr><th></th><th>BrightCode (us)</th><th>AppNova</th><th>WebGiant</th></tr>'
        '<tr><td>Service reliability</td><td>★★★★★</td><td>★★</td><td>★★★</td></tr><tr><td>Staff friendliness</td><td>★★</td><td>★★★★</td><td>★★★</td></tr>'
        '<tr><td>Time to answer messages</td><td>★★★★</td><td>★</td><td>★★</td></tr><tr><td>Problem solving</td><td>★★★★</td><td>★★★</td><td>★★</td></tr>'
        '<tr><td>Prices and discounts</td><td>★★</td><td>★★★</td><td>★★★★</td></tr></table>')
s8 = (h("Skills · Writing", "8", "The CEO of your IT company, <b>BrightCode</b>, wants to know how your customer service compares with two other companies. Look at the survey results and write a <b>Slack message</b> (or an email) to the CEO summarising them. Write <b>80–100 words</b>.") +
      TAB8 + '<p class="hint">Include: all five results · at least 3 comparatives and 3 superlatives · a recommendation at the end.</p>' +
      ta("t8_text", "Hi Olena, here are the results of our customer service survey. …", 180) + '<p class="hint" id="wc8">0 words</p>' +
      '<p class="hint">Your teacher marks this task (10 points): task — content, comparatives & superlatives, vocabulary, organisation.</p>' + pts(10))
XJS = '\nconst _hv=k=>{const e=document.querySelector(\'.g[data-k="\'+k+\'"]\');return e?e.value:""};\nfunction tShow(p){let n=0,t=0;for(const k in KEY){if(k.replace(/_[^_]+$/,"")!==p)continue;const el=document.querySelector(\'.g[data-k="\'+k+\'"]\');if(!el)continue;t++;const ok=okv(k,el.value);if(ok)n++;\n el.classList.remove("right","wrong");el.classList.add(ok?"right":"wrong");el.disabled=true;let m=el.nextElementSibling&&el.nextElementSibling.classList.contains("tans")?el.nextElementSibling:null;\n if(!ok&&!m&&typeof TEACH!=="undefined"&&TEACH){m=document.createElement("span");m.className="tans";m.style.cssText="color:#15803d;font-weight:600;margin:0 6px";m.textContent="✓ "+KEY[k][0];el.after(m)}}\n const r=document.getElementById("r_"+p);if(r)r.textContent=n+" / "+t;const b=document.getElementById("tb_"+p);if(b){b.disabled=true;b.textContent="Checked";b.style.opacity=".55"}\n const w=document.getElementById("tw_"+p);if(w)w.textContent="🔒 Done — answers are locked."}\nconst _arm={};function tChk(p){if(_hv("lock_"+p)==="1")return;const b=document.getElementById("tb_"+p);\n if(!_arm[p]){_arm[p]=1;b.textContent="Sure? Tap again";setTimeout(()=>{if(_hv("lock_"+p)!=="1"){_arm[p]=0;b.textContent="Check"}},4000);return}\n document.querySelector(\'.g[data-k="lock_\'+p+\'"]\').value="1";tShow(p);if(typeof later==="function")later();if(typeof save==="function")save()}\n(()=>{const _af=window.afterFill;window.afterFill=()=>{_af&&_af();document.querySelectorAll(\'.g[data-k^="lock_"]\').forEach(e=>{if(e.value==="1")tShow(e.dataset.k.slice(5))})}})();\n' + 'document.head.insertAdjacentHTML("beforeend","<style>table.tb{border-collapse:collapse;margin:10px 0;background:#fff}table.tb th,table.tb td{border:1px solid #d5d6d7;padding:7px 12px;text-align:left}table.tb th{background:#e3eefb}.aud audio{margin-top:6px}</style>");(()=>{const t=document.querySelector(\'.g[data-k="t8_text"]\'),o=document.getElementById("wc8");const f=()=>{const n=(t.value.match(/\\S+/g)||[]).length;o.textContent=n+" words"+(n>=80&&n<=100?" ✓":n>100?" — too long":"")};t.addEventListener("input",f);window.afterFill=f;f()})();'
XJS += """
function c12(){const h=document.querySelector('.g[data-k="t12_used"]');h.value=[...document.querySelectorAll('.c12:checked')].map(x=>x.dataset.i).join(',');if(typeof later==='function')later()}
(()=>{const _af=window.afterFill;window.afterFill=()=>{_af&&_af();const u=(_hv('t12_used')||'').split(',');document.querySelectorAll('.c12').forEach(x=>x.checked=u.includes(x.dataset.i))}})();
"""
s12 = s12 + '<p class="ins" style="margin-top:16px">✅ When you finish all 12 tasks and send your voice message, press <b>Send to my teacher</b>. Your teacher will mark the writing and the speaking and write your final score.</p>' + '<div style="margin-top:20px">%s</div>' % (SELF % "How did the test go? How well do you know Unit 7 now?")
OUT = "Unit 7 test: fees, comparing products and providers, presentations. Check each task when you finish it — but you have only ONE try: after Check, you can’t change your answers. Book test: Language 30 · Listening 10 · Writing 10. From our lesson: 18 + speaking 10. Total 78."
SK = {"t1": "vocabulary", "t2": "vocabulary", "t3": "grammar:Comparatives", "t4": "grammar:Superlatives", "t5": "speaking", "t6": "listening", "t7": "listening", "t9": "vocabulary", "t10": "grammar:Accuracy", "t11": "grammar:Questions"}
secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6), ("7", s7), ("8", s8), ("9", s9), ("10", s10), ("11", s11), ("12", s12)]
h_ = page("7", "Unit 7 Test", "TEST · UNIT 7", OUT, "BP A2 Unit 7 · Test", CODE, secs, K, None, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2,
          footer="CloudSafe, HireTech, CloudDesk, BrightCode, AppNova and WebGiant are invented companies. ", extra_js=XJS, skills=SK)
d = os.path.join(ROOT, "all"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "test.html"), "w").write(h_); print("ok", d, len(h_))
