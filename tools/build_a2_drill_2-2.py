"""Maryna · drill after the 21.12 lesson (2.2 Placing orders on the phone) — built from her own mistakes in the lesson recording.
1 the / a / – (The order number is… · to the swimming pool) · 2 past simple of her weekend (drove, went, rode) · 3 a polite "no" (I'm very sorry, we can't…)
4 dates on the phone (Monday the twenty-sixth) · 5 letters on the phone (H / G / E / I) · 6 foot / food. Hints guide, never give the answer.
Usage: python3 build_a2_drill_2-2.py OUT.html [STUDENT_CODE]
"""
import sys, os, json
from bp_page import page, fb, inp, ctl, radios, SELF
from vocab_a2 import lesson
import vcard
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
ACC, ACC2, DARK, GR2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
_, GROUPS = lesson("2.2")
VOC, VJS = vcard.build(GROUPS, ACC, ACC2, DARK, show_uk=True)
def ua(t): return '<span class="ua">🇺🇦 %s</span>' % t
K = {}; H = {}
FB = '<a class="fbl" href="../../../feedback/2026-12-21.html">📝 <b>Feedback on our lesson 21.12</b> — why these exercises →</a>'

# 1 the / a / –
Q1 = [("___ order number is S342091BE.", "The"), ("I need ___ product code number.", "the"), ("I drove my son to ___ swimming pool.", "the"),
      ("Yesterday we went for ___ walk.", "a"), ("___ company address is 187 High Street, Burham.", "The"), ("We went there on ___ foot.", "–")]
for i, (_, a) in enumerate(Q1): K["a_%d" % (i + 1)] = [a.lower()]
H["a"] = "Одна конкретна річ, про яку ми вже знаємо (номер цього замовлення, наш басейн) → <b>the</b>. Одна з багатьох (якась прогулянка) → <b>a</b>. <i>on foot</i> — стійкий вираз."
s1 = (FB + '<div class="bsec">Grammar <span class="sub">the / a / –</span></div><p class="ins"><b class="x">1</b>From our lesson. Choose <i>the</i>, <i>a</i> or <i>–</i> (nothing). '
      + ua("На уроці ти казала <i>Company address is…</i> і <i>to swimming pool</i>. Обери правильне маленьке слово.") + '</p>' +
      "".join('<div class="row">%d %s &nbsp; %s%s</div>' % (i + 1, q.replace("___", "____"), radios("a_%d" % (i + 1), [("the", "the"), ("a", "a"), ("–", "–")]), fb("a_%d" % (i + 1))) for i, (q, _) in enumerate(Q1)) + ctl("a", "chkRad"))

# 2 past simple — her weekend
Q2 = [("Yesterday we ___ (relax) at home.", ["relaxed"]), ("Then we ___ (go) for a walk.", ["went"]), ("My husband ___ (ride) a bike.", ["rode"]),
      ("In the evening I ___ (drive) my son to the swimming pool.", ["drove"]), ("He ___ (swim) for an hour.", ["swam"]), ("I ___ (not / sleep) much. I want to sleep now!", ["didn't sleep", "didn’t sleep", "did not sleep"])]
for i, (_, a) in enumerate(Q2): K["b_%d" % (i + 1)] = a
H["b"] = "relax — правильне дієслово (+ed). go, ride, drive, swim — неправильні: згадай, як ти сама виправила <i>dried</i> на уроці. Заперечення: did + not + дієслово."
s2 = ('<div class="bsec">Grammar <span class="sub">Past simple · your weekend</span></div><p class="ins"><b class="x">2</b>Complete the story about your Sunday. '
      + ua("На уроці: <i>I dried, dried… I drove!</i> — ти сама себе виправила. Допиши форму минулого часу.") + '</p>' +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", inp("b_%d" % (i + 1), 120)), fb("b_%d" % (i + 1))) for i, (q, _) in enumerate(Q2)) + ctl("b"))

# 3 a polite "no" — word order
Q3 = [("sorry / I’m / very / , / can’t / we / .", "I’m very sorry, we can’t."), ("have / don’t / any / we / in stock / .", "We don’t have any in stock."),
      ("deliver / we / on Thursday / can / .", "We can deliver on Thursday.")]
for i, (_, a) in enumerate(Q3): K["c_%d" % (i + 1)] = [a, a.rstrip(".")]
H["c"] = "Почни з <b>I’m very sorry</b>. Далі: хто + can’t / don’t have. Альтернатива: We can + дієслово + коли."
s3 = ('<div class="bsec">Phrases <span class="sub">Saying “no” politely</span></div><p class="ins"><b class="x">3</b>A customer asks: <i>Can you deliver by Monday?</i> Put the words in order. '
      + ua("На уроці ти сказала <i>I’m very, uh, we don’t have any in stock</i> — бракувало слова. Склади повну ввічливу відповідь: вибачення → причина → альтернатива.") + '</p>' +
      "".join('<div class="row">%d <span class="mix">%s</span><br>%s%s</div>' % (i + 1, q, inp("c_%d" % (i + 1), 340), fb("c_%d" % (i + 1))) for i, (q, _) in enumerate(Q3)) + ctl("c"))

# 4 dates on the phone — ordinals
Q4 = [("Monday 26", ["the twenty-sixth", "the 26th"], "Monday ___"), ("Friday 21", ["the twenty-first", "the 21st"], "Friday ___"),
      ("Tuesday 22", ["the twenty-second", "the 22nd"], "Tuesday ___"), ("Wednesday 23", ["the twenty-third", "the 23rd"], "Wednesday ___"), ("Thursday 24", ["the twenty-fourth", "the 24th"], "Thursday ___")]
for i, (_, a, _) in enumerate(Q4): K["d_%d" % (i + 1)] = a
H["d"] = "Дату кажемо порядковим числівником: <b>the</b> + …<b>st</b> / …<b>nd</b> / …<b>rd</b> / …<b>th</b>. Подивись на останню цифру: 1, 2, 3 чи інша?"
s4 = ('<div class="bsec">Numbers <span class="sub">Dates on the phone</span></div><p class="ins"><b class="x">4</b>How do we say the date? Write it in words. '
      + ua("На уроці: <i>delivery by Monday 26</i>. Кажемо <i>Monday the twenty-sixth</i>. Напиши словами (можна й так: the 26th).") + '</p>' +
      "".join('<div class="row">%d <b>%s</b> → %s%s</div>' % (i + 1, d, t.replace("___", inp("d_%d" % (i + 1), 190)), fb("d_%d" % (i + 1))) for i, (d, _, t) in enumerate(Q4)) + ctl("d"))

# 5 letters on the phone
Q5 = [("/eɪtʃ/ — as in High Street", "H"), ("/dʒiː/ — as in GB100463Y", "G"), ("/iː/ — as in S342091BE (the last letter)", "E"), ("/aɪ/ — as in H-I-G-H", "I"), ("/eɪ/ — as in B-U-R-H-A-M", "A")]
for i, (_, a) in enumerate(Q5): K["e_%d" % (i + 1)] = [a]
H["e"] = "Найчастіше плутаємо: <b>G</b> /dʒiː/ ↔ <b>J</b> /dʒeɪ/, <b>E</b> /iː/ ↔ <b>I</b> /aɪ/, <b>H</b> /eɪtʃ/. На уроці було <i>H-G-H</i> замість <i>H-I-G-H</i>."
s5 = ('<div class="bsec">Spelling <span class="sub">Letters on the phone</span></div><p class="ins"><b class="x">5</b>Which letter is it? '
      + ua("На уроці ти записувала адресу й номер на слух. Обери літеру за звучанням.") + '</p>' +
      "".join('<div class="row">%d %s &nbsp; %s%s</div>' % (i + 1, q, radios("e_%d" % (i + 1), [(x, x) for x in ["A", "E", "G", "H", "I", "J"]]), fb("e_%d" % (i + 1))) for i, (q, _) in enumerate(Q5)) + ctl("e", "chkRad"))

# 6 foot / food + say it
Q6 = [("We went for a walk — on ___ .", "foot"), ("We ordered ___ boxes for the party.", "food"), ("Takeaway boxes are for ___ .", "food")]
for i, (_, a) in enumerate(Q6): K["f_%d" % (i + 1)] = [a]
H["f"] = "<b>foot</b> /fʊt/ — коротке «у», нога. <b>food</b> /fuːd/ — довге «у:», їжа. На уроці було <i>on food</i>."
s6 = ('<div class="bsec">Pronunciation <span class="sub">foot /fʊt/ · food /fuːd/</span></div><p class="ins"><b class="x">6</b>Choose the word. Then say all three sentences aloud. '
      + ua("Скажи вголос: коротке /ʊ/ у <i>foot</i>, довге /uː/ у <i>food</i>.") + '</p>' +
      "".join('<div class="row">%d %s &nbsp; %s%s</div>' % (i + 1, q.replace("___", "____"), radios("f_%d" % (i + 1), [("foot", "foot"), ("food", "food")]), fb("f_%d" % (i + 1))) for i, (q, _) in enumerate(Q6)) + ctl("f", "chkRad") +
      '<div class="card">🗣 <b>Say it aloud (3 times):</b> <i>Eco Boxes, Laura speaking. How can I help you? — I’d like to order some takeaway boxes. — I’m very sorry, we can’t deliver by Monday the twenty-sixth. We don’t have any in stock.</i><br>'
      '<span class="ua">🇺🇦 <b>Eco</b> /ˈiːkəʊ/ — «ікоу», не «echo».</span></div>' +
      '<div style="margin-top:20px">%s</div>' % (SELF % "I can say the date, spell a word and say ‘no’ politely on the phone. How well can you do this now?") + FB)

XJS = VJS + ("window.HINTS=%s;" % json.dumps(H, ensure_ascii=False)) + r"""document.head.insertAdjacentHTML("beforeend",`<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}
.card{border:1px solid #d6dbe4;border-radius:10px;padding:10px 14px;background:#fff;margin:10px 0}.row .fb{display:inline!important;margin:0 4px}
.row .opt{display:inline-flex;align-items:center;gap:4px;margin:0 12px 0 4px}.row .opt input{margin:0}
.mix{display:inline-block;background:#f1f3f7;border-radius:6px;padding:2px 8px;font-family:ui-monospace,monospace;font-size:15px}
.fbl{display:block;margin:0 0 14px;padding:10px 14px;border-radius:10px;background:#fff7e6;border:1.5px solid #f0c36d;color:#7a4b00;text-decoration:none}</style>`);"""
secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6)]
SK = {"a": "grammar:the / a", "b": "grammar:past simple", "c": "vocabulary", "d": "vocabulary", "e": "listening", "f": "pronunciation"}
h = page("2.2", "Drill: your mistakes from 21.12", "DRILL", "Fix the mistakes from our lesson: the, past simple, a polite ‘no’, dates and letters on the phone.",
         "BP A2 2.2 Placing orders on the phone · Drill 21.12", CODE, secs, K, VOC, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2, extra_js=XJS, skills=SK)
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True); open(OUT, "w").write(h); print("ok drill", len(h))
