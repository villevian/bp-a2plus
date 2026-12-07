"""B1 1.3 · Homework after lesson 07.12 (Taras). Usage: build_b1_1-3_hw.py OUTDIR CODE
What Vale asked: work on mistakes (07.12), present perfect, words he forgot (1.1), genuine vs authentic,
adjective after sounds/feel/look, rapport chunks (build / establish rapport, follow-up…), + finish Before class 1.3."""
import sys, os, json, random
from bp_page import fb, sel, inp, ta, ctl, SELF, tagged

OUTDIR = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
os.makedirs(OUTDIR, exist_ok=True)
K, WHY = {}, {}
R = random.Random(137)
L = "abcdefghij"
def X(n, l): return '<b class="x">%s</b><b>%s</b> ' % (n, l)
def GUIDE(en, ua): return '<div class="card" style="background:#f4f6ff;border-left:4px solid #5b5fc7;margin:6px 0 14px">🧭 %s<br><span class="hint">🇺🇦 %s</span></div>' % (en, ua)
def fix(prefix, items):
    items = list(items); R.shuffle(items); h = ""
    for i, (wrong, ans, why) in enumerate(items):
        k = "%s_%d" % (prefix, i + 1); K[k] = ans; WHY[k] = why
        h += '<div class="row">%s) <s style="color:#8a93a8">%s</s><br>%s%s</div>' % (L[i], wrong, inp(k, 360, "Correct sentence…"), fb(k))
    return h + ctl(prefix)
def typed(prefix, items, w=160):
    items = list(items); R.shuffle(items); h = ""
    for i, (t, a, why) in enumerate(items):
        k = "%s_%d" % (prefix, i + 1); K[k] = a if isinstance(a, list) else [a]; WHY[k] = why
        h += '<div class="row">%s) %s%s</div>' % (L[i], t.replace("___", inp(k, w, "…")), fb(k))
    return h + ctl(prefix)
def choose(prefix, items, w=170):
    items = list(items); R.shuffle(items); h = ""
    for i, (t, a, opts, why) in enumerate(items):
        k = "%s_%d" % (prefix, i + 1); K[k] = [a]; WHY[k] = why
        o = list(opts); R.shuffle(o)
        h += '<div class="row">%s) %s%s</div>' % (L[i], t.replace("___", sel(k, o, w)), fb(k))
    return h + ctl(prefix)
BQ = ('<div class="card" style="background:linear-gradient(135deg,#eef4ff,#fdf3ff);border:0;margin-bottom:16px">'
      '<div style="font-size:12px;font-weight:700;letter-spacing:.06em;color:#5b6b8c">AFTER OUR LESSON ON 07.12</div>'
      '<div style="font-size:18px;font-weight:700;margin-top:4px">Your mistakes from Monday, the present perfect, and phrases that help you build rapport.</div>'
      '<div class="hint" style="margin-top:6px">🇺🇦 Твої помилки з уроку, present perfect і фрази для знайомства з новою командою.</div></div>')

C1 = [("I use it several years.", ["I’ve been using it for several years.", "I have been using it for several years.", "I've been using it for several years."], "Started in the past and still true → <b>have been + -ing + for</b>."),
      ("I am not finished everything.", ["I haven’t finished everything.", "I have not finished everything.", "I haven't finished everything."], "Result now, not finished yet → <b>haven’t + V3</b>. Not <i>am</i>."),
      ("I plan finish with it tomorrow.", ["I plan to finish it tomorrow."], "<b>plan + to</b> + verb (a plan = future → to)."),
      ("I'm not hearing this word previous.", ["I haven’t heard this word before.", "I haven't heard this word before.", "I have not heard this word before."], "Life experience up to now → <b>haven’t heard … before</b>."),
      ("I never have MacBook.", ["I’ve never had a MacBook.", "I have never had a MacBook.", "I've never had a MacBook."], "Life experience → <b>have never + V3</b>; one MacBook → <b>a</b>."),
      ("You use $20 subscription only?", ["Do you only use the $20 subscription?", "Do you use only the $20 subscription?"], "A question needs <b>do</b> before you."),
      ("Not people can listen.", ["Not everyone can listen.", "Not everybody can listen."], "не всі = <b>not everyone</b>."),
      ("I put some fruits for my children.", ["I put some fruit for my children."], "<b>fruit</b> is usually uncountable: some fruit.")]
s1 = (BQ + GUIDE("Your own sentences from Monday. Write the whole correct sentence.", "Твої речення з понеділка. Напиши правильне речення повністю.") +
      '<p class="ins">' + X(1, "A") + '<b>Clean your English.</b> Correct the sentences.</p>' + fix("c1", C1))

PP = [("I ___ Claude for three years. (use – and I still use it)", "’ve been using", ["’ve been using", "use", "used"], "Started in the past, still going → <b>have been + -ing</b>."),
      ("This week I ___ two tasks. (the week isn’t over)", "’ve finished", ["’ve finished", "finished", "finish"], "Unfinished time (this week) → <b>present perfect</b>."),
      ("I ___ two tasks yesterday.", "finished", ["finished", "’ve finished", "have finish"], "Finished time (yesterday) → <b>past simple</b>."),
      ("I ___ to Belgium. Maybe one day!", "’ve never been", ["’ve never been", "never was", "didn’t go never"], "Life experience → <b>have never been</b>."),
      ("Oh no! I ___ my keys. I can’t get into my flat.", "’ve lost", ["’ve lost", "lost", "lose"], "Result now (I can’t get in) → <b>have lost</b>."),
      ("I ___ my keys last week, but I found them.", "lost", ["lost", "’ve lost", "have been losing"], "Finished story in the past → <b>past simple</b>."),
      ("Good news! We ___ the release. (just now)", "’ve just shipped", ["’ve just shipped", "just ship", "shipped just"], "Recent news → <b>have just + V3</b>."),
      ("In 2021 I ___ an offer from EasyPay.", "got", ["got", "’ve got", "have been getting"], "In 2021 = finished time → <b>past simple</b>.")]
s2 = ('<div class="card" style="background:#fbfbfd"><b>Present perfect = past + now.</b> Use it when:'
      '<ul style="margin:6px 0 0;padding-left:20px;line-height:1.7"><li><b>unfinished time</b>: today, this week, this year → <i>I’ve finished two tasks this week.</i></li>'
      '<li><b>life experience</b>: ever, never → <i>I’ve never had a MacBook.</i></li>'
      '<li><b>result now</b> → <i>I’ve lost my keys</i> (I can’t get in).</li>'
      '<li><b>recent news</b>: just, already, yet → <i>I’ve just started.</i></li>'
      '<li><b>still going</b> + for / since → <i>I’ve been using it for years.</i></li></ul>'
      '<p style="margin:8px 0 0">Finished time (yesterday, in 2021, last week) → <b>past simple</b>.</p>'
      '<span class="hint">🇺🇦 Present perfect — коли минуле пов’язане з «зараз». Якщо час закінчився (вчора, у 2021) — past simple.</span></div>' +
      '<p class="ins">' + X(2, "A") + 'Choose the right form.</p>' + choose("p2", PP, 170) +
      '<p class="ins" style="margin-top:20px">' + X(2, "B") + 'Write 3 true sentences about you: one with <b>this week</b>, one with <b>never</b>, one with <b>for … years</b>.</p>' +
      ta("c2", "This week I’ve … · I’ve never … · I’ve been … for … years.", 70))

W3 = [("Hiding a bug from the client shows a lack of ___ (доброчесність).", "integrity", "integrity = being honest and having strong principles."),
      ("She never gives up. She has real ___ (цілеспрямованість).", "determination", "determined → <b>determination</b>."),
      ("Nobody wanted the project, but he said “I’ll do it!” That’s a can-do ___ .", "attitude", "<b>a can-do attitude</b> = «все можливо, зроблю»."),
      ("No budget, no time, but she found a way. She’s very ___ (винахідлива).", "resourceful", "resource + <b>-ful</b>."),
      ("After the meetup I felt really ___ (натхненний) and started a new project.", "inspired", "inspire → <b>inspired</b> (how you feel → -ed)."),
      ("My small Telegram bot is my ___ (підробіток, свій проєкт).", ["side hustle", "a side hustle"], "<b>a side hustle</b> = свій проєкт крім основної роботи.")]
G3 = [("She asked about my trip and really listened. Her interest was ___ .", "genuine", ["genuine", "authentic", "fake"], "<b>genuine</b> = real, sincere (about feelings, people). Opposite: fake."),
      ("This is an ___ Italian recipe from Naples.", "authentic", ["authentic", "genuine", "fake"], "<b>authentic</b> = original, traditional (recipes, places, art)."),
      ("He kept asking about my salary. It felt a bit ___ .", "intrusive", ["intrusive", "genuine", "confident"], "<b>intrusive</b> = занадто особисте, нав’язливе."),
      ("She told the CEO his strategy was wrong on her first day. She came across as ___ .", "arrogant", ["arrogant", "confident", "genuine"], "Criticising before you know people → <b>arrogant</b>."),
      ("He spoke calmly about his experience and asked questions. He seemed ___ , not arrogant.", "confident", ["confident", "intrusive", "arrogant"], "Calm + interested in others → <b>confident</b>.")]
s3 = ('<p class="ins">' + X(3, "A") + '<b>Words you forgot on Monday.</b> Write the word from memory.</p>' + typed("w3", W3, 170) +
      '<p class="ins" style="margin-top:20px">' + X(3, "B") + '<b>genuine, authentic, arrogant…</b> Choose the best word.</p>' + choose("g3", G3, 150))

A4 = [("Your plan sounds ___ .", "good", ["good", "well"], "After <b>sound, look, feel, taste, smell, seem</b> → adjective (good), not adverb."),
      ("You speak English really ___ .", "well", ["well", "good"], "How you <b>do</b> something → adverb: speak <b>well</b>."),
      ("I feel ___ today, thanks!", "great", ["great", "greatly"], "feel + adjective."),
      ("This coffee tastes ___ .", "amazing", ["amazing", "amazingly"], "taste + adjective."),
      ("She looked ___ before the interview.", "nervous", ["nervous", "nervously"], "look (= seem) + adjective."),
      ("He answered the questions ___ .", "confidently", ["confidently", "confident"], "answered <b>how</b>? → adverb (-ly).")]
s4 = ('<div class="card" style="background:#fbfbfd"><b>sound / look / feel / taste / seem + adjective</b>: <i>Sounds good! You look tired. I feel great.</i><br>'
      '<b>action verb + adverb</b>: <i>speak well, answer confidently, work quickly</i>. <span class="hint">🇺🇦 Звучить добре = sounds <b>good</b> (не well).</span></div>' +
      '<p class="ins">' + X(4, "A") + 'Adjective or adverb?</p>' + choose("a4", A4, 140))

C5 = [("On my first day I want to make a good first ___ .", "impression", "<b>make a good first impression</b>."),
      ("Asking questions helps you build or ___ rapport with new colleagues.", ["establish"], "<b>build / establish rapport</b>."),
      ("Ask a ___-up question to show you’re listening.", ["follow"], "<b>a follow-up question</b> (also: a follow-up email / call / task)."),
      ("Don’t just answer. Ask something back to keep the conversation ___ .", ["going"], "<b>keep the conversation going</b>."),
      ("People like you more when you show genuine ___ in them.", ["interest"], "<b>show genuine interest in</b> someone."),
      ("Talking only about your achievements can come ___ as arrogant.", ["across"], "<b>come across as</b> = справляти враження."),
      ("Let’s catch ___ after the stand-up.", ["up"], "<b>catch up</b> = поговорити, обмінятися новинами.")]
s5 = ('<p class="ins">' + X(5, "A") + '<b>Rapport chunks.</b> Complete the phrases.</p>' + typed("r5", C5, 130) +
      '<p class="ins" style="margin-top:20px">' + X(5, "B") + 'A new developer from the US team writes to you in Slack: <i>“Hi Taras! I’m Mike, I’ve just joined the platform team. Nice to e-meet you!”</i> Reply in 4–5 sentences: welcome him, ask 2 questions (one follow-up), use 2 chunks from 5A.</p>' +
      ta("c5", "Hi Mike, welcome to the team! …", 90))

s6 = ('<p class="ins">' + X(6, "A") + '<b>Finish Before class 1.3.</b> You didn’t do these parts yet:</p>'
      '<div class="card" style="background:#fbfbfd"><a href="flip.html" target="_blank"><b>Open Before class 1.3 →</b></a><ul style="margin:6px 0 0;padding-left:20px;line-height:1.7">'
      '<li><b>1A</b> Clean your English (4 sentences left)</li><li><b>5B</b> Question word order</li><li><b>5C</b> Your 5 questions for a first video call</li>'
      '<li><b>6A</b> Voice message: one interview story, 2 minutes, no reading</li></ul></div>' +
      '<p class="ins" style="margin-top:20px">' + X(6, "B") + '<b>Voice message</b> (Telegram, about 1 minute): tell me about something you’ve wanted for years (like your PlayStation 😉). Use <b>I’ve wanted / I’ve been thinking about / I’ve never had</b>.</p>' +
      inp("c6", 300, "Sent? What did you say?") +
      '<div style="margin-top:20px">%s</div>' % (SELF % "How confident are you with the present perfect now?"))

VOC = [("Building rapport", ["build rapport", "establish rapport", "make a good first impression", "keep the conversation going", "show genuine interest in", "a follow-up question", "come across as", "catch up"]),
       ("People", [("genuine", "щирий, справжній"), ("authentic", "автентичний, оригінальний"), ("arrogant", "зарозумілий"), ("confident", "впевнений"), ("intrusive", "нав’язливий"), ("pushy", "настирливий")]),
       ("From 1.1", [("integrity", "доброчесність"), ("determination", "цілеспрямованість"), ("a can-do attitude", "«все зроблю»"), ("resourceful", "винахідливий"), ("inspired", "натхненний"), ("side hustle", "підробіток, свій проєкт")])]
for _g in VOC: R.shuffle(_g[1])
XJS = "window.WHY=" + json.dumps(WHY, ensure_ascii=False) + ";"
html = tagged({"c1": "grammar:Review 07.12", "p2": "grammar:Present perfect", "w3": "vocabulary", "g3": "vocabulary", "a4": "grammar:Adjective or adverb", "r5": "vocabulary"})(
    "1.3", "Building rapport", "HOMEWORK",
    "After the lesson: correct your mistakes, practise the present perfect and the phrases that build rapport.",
    "BP B1 1.3 Building rapport · Homework", CODE,
    [("1 Mistakes", s1), ("2 Present perfect", s2), ("3 Words", s3), ("4 Sounds good", s4), ("5 Rapport", s5), ("6 Finish & voice", s6)], K, VOC, extra_js=XJS)
open(os.path.join(OUTDIR, "hw.html"), "w").write(html)
print("ok", OUTDIR)
