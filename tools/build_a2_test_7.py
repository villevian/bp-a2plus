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
# 1
I1 = [("Our new laptops have a long ", ["product", "design"], " life — about five years.", "product"),
      ("I chose this laptop because of the ", ["value", "weight"], " — it’s only 1.1 kg.", "weight"),
      ("This Figma plan is ", ["unique", "value for money"], ": it’s cheap and it has all the features we need.", "value for money"),
      ("After the redesign, the ", ["user", "use"], " experience of our app is better — customers say it’s easier to use.", "user"),
      ("Two-factor login is one of the best security ", ["points", "features"], " of the app.", "features")]
for i, (_, o, _, a) in enumerate(I1): K["t1_%d" % (i + 1)] = [a]
s1 = (h("Language · 7.1 Vocabulary", "1", "Choose the correct word.") + '<div class="row"><i>0 The <b>speed</b> of our office wi-fi is great.</i></div>' +
      "".join('<div class="row">%d %s%s%s%s</div>' % (i + 1, a, sel("t1_%d" % (i + 1), o, 150), b, fb("t1_%d" % (i + 1))) for i, (a, o, b, _) in enumerate(I1)) + ctl("t1") + pts(5))
# 2
L2 = ["You have to pay the fees", "The fixed monthly", "If you cancel after three months,", "The app does not charge a", "For an additional fee, we can"]
R2 = {"A": "fee for online payments.", "B": "there’s a cancellation fee.", "C": "set up your account within 24 hours.", "D": "fee for the conference ticket.", "E": "fee doesn’t change.", "F": "before 1 July."}
A2 = ["F", "E", "B", "A", "C"]
for i, a in enumerate(A2): K["t2_%d" % (i + 1)] = [a + " " + R2[a]]
OPT2 = [k + " " + v for k, v in R2.items() if k != "D"]
s2 = (h("Language · 7.2 Vocabulary", "2", "Match 1–5 with A–F.") + '<div class="row"><i>0 There’s a booking … → <b>D fee for the conference ticket.</b></i></div>' +
      "".join('<div class="row">%d %s … %s%s</div>' % (i + 1, l, sel("t2_%d" % (i + 1), OPT2, 330), fb("t2_%d" % (i + 1))) for i, l in enumerate(L2)) + ctl("t2") + pts(5))
# 3
TAB3 = ('<table class="tb" style="max-width:520px"><tr><th></th><th>ByteBook 15</th><th>Nova Air 13</th></tr><tr><td>Camera</td><td>★★★★★</td><td>★★</td></tr>'
        '<tr><td>Charging time</td><td>2 hours</td><td>1.5 hours</td></tr><tr><td>Battery life</td><td>12 hours</td><td>9 hours</td></tr><tr><td>Weight</td><td>1.9 kg</td><td>1.1 kg</td></tr>'
        '<tr><td>Security</td><td>★★★</td><td>★★★★★</td></tr><tr><td>Price</td><td>€€€€€</td><td>€€€</td></tr></table>')
M = ["ByteBook", "Nova Air"]
I3 = [("The charging time of the ", "Nova Air", " is ", "shorter", "short", "."), ("The battery of the ", "ByteBook", " is ", "more powerful", "powerful", "."),
      ("The ", "ByteBook", " is ", "heavier", "heavy", "."), ("The security system of the ", "Nova Air", " is ", "more secure", "secure", "."),
      ("The ", "ByteBook", " is ", "more expensive", "expensive", " than the Nova Air.")]
for i, (_, m, _, c, _, _) in enumerate(I3): K["t3m_%d" % (i + 1)] = [m]; K["t3c_%d" % (i + 1)] = [c]
s3 = (h("Language · 7.1 Grammar", "3", "Complete the sentences with the laptop model and the comparative form of the word in brackets. Use the information in the table.") + TAB3 +
      '<div class="row"><i>0 The camera of the <b>ByteBook</b> is <b>better</b> (good) than the Nova Air’s.</i></div>' +
      "".join('<div class="row">%d %s%s%s%s (%s)%s%s%s</div>' % (i + 1, a, sel("t3m_%d" % (i + 1), M, 120), b, inp("t3c_%d" % (i + 1), 140), w, e, fb("t3m_%d" % (i + 1)), fb("t3c_%d" % (i + 1)))
              for i, (a, _, b, _, w, e) in enumerate(I3)) +
      '<div class="ctl"><button class="btn" onclick="chkSet(\'t3m\');chkSet(\'t3c\')">Check</button><span class="res" id="r_t3m"></span> <span class="res" id="r_t3c"></span></div>' +
      '<p class="hint">Model + comparative = 1 point together (5 points).</p>' + pts(5))
# 4
SUP = [("satisfied", ["the most satisfied", "most satisfied"]), ("friendly", ["the friendliest", "friendliest"]), ("knowledgeable", ["the most knowledgeable", "most knowledgeable"]),
       ("high", ["the highest", "highest"]), ("good", ["the best", "best"])]
for i, (_, a) in enumerate(SUP): K["t4_%d" % (i + 1)] = a
g = lambda i: inp("t4_%d" % i, 190) + fb("t4_%d" % i)
s4 = (h("Language · 7.3 Grammar", "4", "Complete the advert with the superlative form of the words in brackets.") +
      '<div class="card" style="max-width:720px;line-height:2.3"><b>☁️ Try CloudDesk today!</b><br>We have <b>⁰the biggest</b> (big) data centres in Ukraine. We have ¹%s (satisfied) customers because our support team is ²%s (friendly). '
      'Our engineers are ³%s (knowledgeable) on all cloud issues. We offer ⁴%s (high) levels of security, and you’ll get ⁵%s (good) value for money with us.</div>' % tuple(g(i) for i in range(1, 6)) + ctl("t4") + pts(5))
# 5
B5 = [(["aim of", "I’ll explain", "I’m"], "So, <b>⁰good morning</b>, everyone. Some of you know me. ¹%s Olha Koval, the Product Manager here at BrightCode. The ²%s today’s presentation is to tell you about our company. ³%s all you need to know about our new apps.", ["I’m", "aim of", "I’ll explain"]),
      (["Finally", "First", "Then"], "So, ⁴%s, I’ll tell you about our company. ⁵%s, we’ll go on to talk about our new apps for next year. ⁶%s, I’ll tell you about our marketing ideas.", ["First", "Then", "Finally"]),
      (["based", "offices", "provider", "range"], "So, about our company. We are the number one ⁷%s of mobile apps for online shops in Ukraine. We’re ⁸%s in Lviv. We offer a ⁹%s of apps for shops, cafés and restaurants. We also have ¹⁰%s in Warsaw and in Berlin.", ["provider", "based", "range", "offices"])]
n = 0; parts = []
for box, txt, ans in B5:
    gs = []
    for a in ans:
        n += 1; K["t5_%d" % n] = [a]; gs.append(sel("t5_%d" % n, sorted(box), 140) + fb("t5_%d" % n))
    parts.append('<p class="hint" style="margin:14px 0 4px">Box: <b>%s</b></p><div class="card" style="max-width:720px;line-height:2.3">%s</div>' % (" · ".join(sorted(box)), txt % tuple(gs)))
s5 = (h("Language · 7.4 Speaking", "5", "Complete the extracts from a presentation with the words in the boxes.") + "".join(parts) + ctl("t5") + pts(10))
# 6
A6 = [("Fixed annual contract", ["€1,200", "1200", "1,200", "€1200", "1200 euros", "1,200 euros", "1 200", "one thousand two hundred euros"]), ("Additional fee for", ["weekend work", "weekends", "weekend", "work at the weekend", "working at weekends"]),
      ("Pay the fee every", ["month", "month (€100)", "month, €100"]), ("Cancellation fee", ["€200", "200", "200 euros", "€ 200"]), ("All fees include", ["remote support", "remote support by chat and phone", "support by chat and phone", "remote help"])]
for i, (_, a) in enumerate(A6): K["t6_%d" % (i + 1)] = a
s6 = (h("Skills · Listening", "6", "Listen to a phone call and complete the information. Write a number or 1–3 words.") + aud("test7-01.mp3", "Track 7.01 — CloudSafe IT Support (1 min)") +
      '<table class="tb" style="max-width:560px"><tr><th colspan="2">CloudSafe IT Support</th></tr><tr><td>Support fee — one visit</td><td><i>⁰ €40 per hour</i></td></tr>' +
      "".join('<tr><td>%s</td><td>%s %s%s</td></tr>' % (l, "¹²³⁴⁵"[i], inp("t6_%d" % (i + 1), 200), fb("t6_%d" % (i + 1))) for i, (l, _) in enumerate(A6)) + '</table>' + ctl("t6") + pts(5))
# 7
T7 = [("The company has offices in different cities.", "T"), ("HireTech advertises jobs online.", "T"), ("They only recruit people for permanent jobs.", "F"),
      ("They charge a fixed fee for all jobs.", "F"), ("There is an additional fee for background checks.", "F")]
for i, (_, a) in enumerate(T7): K["t7_%d" % (i + 1)] = [a]
s7 = (h("Skills · Listening", "7", "Listen to a talk and decide if the sentences are true (T) or false (F).") + aud("test7-02.mp3", "Track 7.02 — HireTech Recruitment (35 sec)") +
      '<div class="row"><i>0 HireTech has one speciality. → <b>T</b></i></div>' +
      "".join('<div class="row">%d %s %s%s</div>' % (i + 1, q, sel("t7_%d" % (i + 1), ["T", "F"], 70), fb("t7_%d" % (i + 1))) for i, (q, _) in enumerate(T7)) + ctl("t7") + pts(5))
# 8
TAB8 = ('<table class="tb" style="max-width:600px"><tr><th></th><th>BrightCode (us)</th><th>AppNova</th><th>WebGiant</th></tr>'
        '<tr><td>Service reliability</td><td>★★★★★</td><td>★★</td><td>★★★</td></tr><tr><td>Staff friendliness</td><td>★★</td><td>★★★★</td><td>★★★</td></tr>'
        '<tr><td>Time to answer messages</td><td>★★★★</td><td>★</td><td>★★</td></tr><tr><td>Problem solving</td><td>★★★★</td><td>★★★</td><td>★★</td></tr>'
        '<tr><td>Prices and discounts</td><td>★★</td><td>★★★</td><td>★★★★</td></tr></table>')
s8 = (h("Skills · Writing", "8", "The CEO of your IT company, <b>BrightCode</b>, wants to know how your customer service compares with two other companies. Look at the survey results and write a <b>Slack message</b> (or an email) to the CEO summarising them. Write <b>80–100 words</b>.") +
      TAB8 + '<p class="hint">Use: <i>Here are the results of our customer survey. · We are the most reliable … · Our staff are less friendly than … · AppNova is the slowest … · WebGiant offers the best prices … · I recommend …</i></p>' +
      ta("t8_text", "Hi Olena, here are the results of our customer service survey. …", 180) + '<p class="hint" id="wc8">0 words</p>' +
      '<p class="hint">Your teacher marks this task (10 points): task — content, comparatives & superlatives, vocabulary, organisation.</p>' + pts(10) +
      '<div style="margin-top:20px">%s</div>' % (SELF % "How did the test go? How well do you know Unit 7 now?"))
XJS = 'document.head.insertAdjacentHTML("beforeend","<style>table.tb{border-collapse:collapse;margin:10px 0;background:#fff}table.tb th,table.tb td{border:1px solid #d5d6d7;padding:7px 12px;text-align:left}table.tb th{background:#e3eefb}.aud audio{margin-top:6px}</style>");(()=>{const t=document.querySelector(\'.g[data-k="t8_text"]\'),o=document.getElementById("wc8");const f=()=>{const n=(t.value.match(/\\S+/g)||[]).length;o.textContent=n+" words"+(n>=80&&n<=100?" ✓":n>100?" — too long":"")};t.addEventListener("input",f);window.afterFill=f;f()})();'
OUT = "Unit 7 test: fees, comparing products and providers, presentations. Language 30 points · Listening 10 · Writing 10 (total 50)."
SK = {"t1": "vocabulary", "t2": "vocabulary", "t3m": "grammar:Comparatives", "t3c": "grammar:Comparatives", "t4": "grammar:Superlatives", "t5": "speaking", "t6": "listening", "t7": "listening"}
secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6), ("7", s7), ("8", s8)]
h_ = page("7", "Unit 7 Test", "TEST · UNIT 7", OUT, "BP A2 Unit 7 · Test", CODE, secs, K, None, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2,
          footer="CloudSafe, HireTech, CloudDesk, BrightCode, AppNova and WebGiant are invented companies. ", extra_js=XJS, skills=SK)
d = os.path.join(ROOT, "all"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "test.html"), "w").write(h_); print("ok", d, len(h_))
