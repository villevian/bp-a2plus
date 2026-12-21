"""Business Partner A2 — Teacher's Book (English) · 2.2 Placing orders on the phone · 60-minute script.
Format (Vale's standard): each exercise as the student sees it, already filled in with the correct answers, and under it a full teacher script
(what to say, where to ask, how to lead to the answer), timed to 60 minutes. Answers from the book audioscript 2.01 / 2.02.
Usage: python3 build_a2_teacher_2-2.py OUTDIR [LESSON_URL] -> OUTDIR/2-2.html (+ link in OUTDIR/index.html)
"""
import sys, os
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
URL = sys.argv[2] if len(sys.argv) > 2 else "../lessons/2-2/all/lesson.html"
A201 = "https://drive.google.com/file/d/1YmJxbYX_oUF6QHLwZjYbGEZYVbJwY2BO/view"; A202 = "https://drive.google.com/file/d/1IiegazNlAXi0P007hT3sQKRzwINybOnH/view"

def T(s): return '<div class="t"><b>T:</b> %s</div>' % s
def S(s): return '<div class="s"><b>M:</b> <i>%s</i></div>' % s
def N(s): return '<div class="n">👉 %s</div>' % s
def A(s): return '<span class="a">%s</span>' % s
BASE = "https://villevian.github.io/bp-maryna/"
def L(path, label): return '<a class="go" href="%s%s" target="_blank">▶ %s</a>' % (BASE, path, label)
LS = {"s0": L("feedback/2026-12-17.html", "Feedback 17.12 (focus)") + L("lessons/2-1/all/hw-17.html", "Her homework 17.12 (Slack, task 5)"),
      "s1": L("lessons/2-2/all/lesson.html#s1", "Lesson 2.2 · step 1"), "s2": L("lessons/2-2/all/lesson.html#s2", "Lesson · 2A"),
      "s3": L("lessons/2-2/all/lesson.html#s3", "Lesson · 2B"), "s4": L("lessons/2-2/all/lesson.html#s4", "Lesson · 3"),
      "s5": L("lessons/2-2/all/lesson.html#s5", "Lesson · 4"), "s6": L("lessons/2-2/all/lesson.html#s6", "Lesson · can / can’t"),
      "s7": L("lessons/2-2/all/lesson.html#s7", "Lesson · Roleplay 1"), "s8": L("lessons/2-2/all/lesson.html#s8", "Lesson · Roleplay 2"),
      "s9": L("lessons/2-2/all/hw.html", "Homework 2.2 (send after the lesson)")}
def sec(sid, title, mins, student, script):
    return ('<section id="%s"><h2>%s <span class="tm">⏱ %s</span></h2>' + '<div class="links">' + LS.get(sid, "") + '</div>' + '<div class="sv"><div class="lab">Student’s page — answers filled in</div>%s</div>'
            '<div class="sc"><div class="lab">Script</div>%s</div></section>') % (sid, title, mins, student, script)

P = []
def R(x): return '<div class="r">🔁 <b>Recycle 17.12:</b> %s</div>' % x
P.append(sec("s0", "0 · Hello + revision of 17.12 (rest · on/off · How many/much · a few/a little · there is)", "10 min",
  '<p><b>Focus from the 17.12 feedback:</b> 1) How many…? / How much…? 2) a few / a little (= enough) vs few / little (= not enough) 3) there <b>is</b> + milk / cheese / fish.</p>'
  '<ol><li>Weekend: Did you have a <b>rest</b>? Do you have a <b>day off</b> this week? — ' + A("I had a rest on Sunday. · I have a day off on …") + '</li>'
  '<li>on / off: ' + A("switch on / switch off the light · put on / take off a coat · a day off") + '</li>'
  '<li>How ' + A("much") + ' coffee do you drink? · How ' + A("many") + ' cups? · How ' + A("much") + ' time do you have for lunch?</li>'
  '<li>I have ' + A("a few") + ' minutes (= enough) · I have ' + A("little") + ' time (= not enough) · ' + A("a little") + ' sugar, please.</li>'
  '<li>Fridge frames: In my fridge there ' + A("is") + ' milk / cheese / fish. There ' + A("are") + ' six eggs. There ' + A("isn’t much") + ' meat. There ' + A("aren’t any") + ' vegetables.</li></ol>'
  '<p><b>Her homework 17.12 (Slack) — fix together:</b> I placed an <s>oder</s> ' + A("order") + ' for the <s>patry</s> ' + A("party") + ' · I <s>placed</s> ' + A("ordered") + ' a lot of pizza · <s>much</s> ' + A("a lot of") + ' water · will <s>delievers</s> ' + A("deliver") + ' · There <s>are</s> ' + A("is") + ' a piece of cheese · There <s>are any</s> ' + A("aren’t any") + ' vegetables · buy <s>little</s> ' + A("a little / some") + ' · in <s>fridge</s> ' + A("my fridge") + '</p>',
  T("Hi Maryna! How are you? How was your weekend? Did you have a rest?") + S("Yes, I had a rest on Sunday.") +
  T("Great. Do you have a day off this week — before New Year?") + S("I have a day off on …") +
  N("2 min chat. Listen for <i>have a rest / a day off</i>. If she says <i>*I rested day off</i>, recast: <i>Ah, you had a day off!</i>") +
  T("Quick game — I say a word, you make a question with <b>How many</b> or <b>How much</b>. Coffee!") + S("How much coffee do you drink?") +
  T("Cups!") + S("How many cups…?") + T("Time! … Emails! … Water! … Meetings!") +
  N("Fast, 6–8 words. She already explained the rule herself on 17.12 — ask <i>Why much?</i> once: <i>Because we can’t count it.</i>") +
  T("Now: <b>a few</b> or <b>little</b>? ‘I can’t go for lunch, I have … time.’") + S("little time") +
  T("Yes — not enough. ‘Wait, I need … minutes.’") + S("a few minutes") + T("Perfect — enough.") +
  T("Last thing — your fridge. Start with the frame: <i>In my fridge there is…</i>") + S("In my fridge there is milk and there are six eggs…") +
  N("Her 17.12 focus: she stops after ‘There are…’. Make her say the <b>whole</b> sentence first, then correct. Insist on <b>there is + milk/cheese/fish</b>.") +
  T("Great. Your homework was really good — all the exercises were correct! Let’s look at your Slack message. I have six sentences. Find the mistake.") +
  N("Show one at a time. ‘The courier will delievers’ → after <b>will</b>, no -s. ‘I placed a lot of pizza’ → we <b>place an order</b>, we <b>order pizza</b>. ‘much water’ → in + sentences <b>a lot of</b>.") +
  T("Today we continue with BrightCode and the party. You call a company and order boxes on the phone.")))
P.append(sec("s1", "1 · Lead-in: an order form", "5 min",
  '<table class="f"><tr><td>ORDER NUMBER</td><td>' + A("¹ S342091BE") + '</td></tr><tr><td>CUSTOMER NAME</td><td>Donaldson Group</td></tr>'
  '<tr><td>COMPANY ADDRESS</td><td>' + A("³ 187 High Street, Burham") + '</td></tr><tr><td>CUSTOMER REFERENCE NUMBER</td><td>CR88510765V</td></tr>'
  '<tr><td>PRODUCT</td><td>Green one-litre bottles</td></tr><tr><td>PRODUCT CODE NUMBER</td><td>' + A("⁵ GB100463Y") + '</td></tr><tr><td>QUANTITY</td><td>250</td></tr></table>'
  '<p class="hint">You are Student B (book p. 118). Your form also has gaps 2, 4, 6 — ask her: <i>What’s the customer name? What’s the customer reference number? How many do you need?</i> → Donaldson Group · CR88510765V · 250.</p>',
  T("Look at the order form. Some information is missing — 1, 3 and 5. I have the information. Ask me questions.") +
  N("If she is stuck, point at the speech bubbles: <i>What’s the order number?</i>") + S("What’s the order number?") +
  T("It’s S-3-4-2-0-9-1-B-E.") + S("Can you repeat, please?") +
  T("Sure. S — three, four, two, oh, nine, one — B — E.") +
  N("Spell the address slowly: <i>one-eight-seven High Street, Burham — B-U-R-H-A-M.</i> Code: <i>G-B-one-zero-zero-four-six-three-Y</i>. Encourage <b>Can you spell that, please?</b> — she needs it in the listening.") +
  T("Now I ask you: What’s the customer name? What’s the customer reference number? How many do you need?") + S("Donaldson Group… CR88510765V… 250.") + T("Good! Do you fill in forms like this at BrightCode? Who places orders in your company?")))

P.append(sec("s2", "2A · Listening: an order by phone (2.01)", "6 min",
  '<p>Eco Boxes catalogue: Small box TGB01 · Medium box TGB02 · Big box TGB03 — two colours.</p><ol>'
  '<li>the prices of the boxes — ' + A("Yes") + '</li><li>the sizes of the boxes — ' + A("No") + '</li><li>the two colours — ' + A("Yes") + '</li>'
  '<li>the delivery cost — ' + A("Yes") + '</li><li>delivery by Monday 26th — ' + A("Yes") + '</li><li>the address of Eco Boxes — ' + A("No") + '</li></ol>'
  '<p><a href="%s" target="_blank">▶ 2.01 on Drive</a> (the player is also on her page)</p>' % A201,
  T("Look at the catalogue. Eco Boxes sells takeaway boxes — for food. What three boxes are there?") + S("Small, medium and big.") +
  T("A man from a café calls Eco Boxes. What does he want to know? Listen and choose Yes or No.") +
  N("Play 2.01 once. Don’t stop. Then she clicks Check.") +
  T("What’s his name? Where is he from?") + S("Igor … from Polka Café.") +
  T("Yes, Igor Mazur. Why does Laura ask him to spell his name?") + S("Because it’s difficult.") +
  T("Exactly — on the phone we often spell names.")))

P.append(sec("s3", "2B · Listen again: prices and details", "6 min",
  '<table class="f"><tr><td>Small Box TGB01</td><td>' + A("£2.50") + '</td></tr><tr><td>Medium Box TGB02</td><td>' + A("£3.00") + '</td></tr>'
  '<tr><td>Big Box TGB03</td><td>' + A("£2.00") + '</td></tr><tr><td>Colours</td><td>' + A("natural and white") + '</td></tr>'
  '<tr><td>Quantity TGB01</td><td>' + A("400") + '</td></tr><tr><td>Quantity TGB02</td><td>' + A("500") + '</td></tr>'
  '<tr><td>Delivery date</td><td>' + A("Monday 26th") + '</td></tr><tr><td>Total cost</td><td>' + A("£115") + '</td></tr><tr><td>Delivery</td><td>free of charge</td></tr></table>',
  T("Now listen again and choose the correct option — prices, colours, quantity, date and total.") +
  N("Play 2.01 again. If she misses numbers, play the middle part a third time (prices start at about 0:55).") +
  T("Why is the total only £115? He orders 400 small boxes and 500 medium boxes…") + S("Because … no white boxes?") +
  T("Yes! They don’t have any white boxes in stock. So he only orders the natural ones now — and the total is £115, including tax.") +
  N("Not important for her to calculate — the key idea is <b>not in stock</b>. Ask: <i>What does ‘in stock’ mean?</i>") + R("<i>Are there any white boxes?</i> — <i>No, there aren’t any.</i> · <i>How many boxes does he order? How much is it?</i>")))

P.append(sec("s4", "3 · Vocabulary: phrases for an order by phone (2.02)", "7 min",
  '<ol><li>Eco Boxes. Laura ' + A("speaking") + '. How can I help you?</li><li>I’d like to ' + A("order") + ' some of your new takeaway boxes.</li>'
  '<li>Do you ' + A("have") + ' the product reference numbers?</li><li>How ' + A("much") + ' are the three boxes?</li><li>How much does ' + A("delivery") + ' cost?</li>'
  '<li>How ' + A("many") + ' boxes do you need?</li><li>Can you ' + A("deliver") + ' by Monday 26th?</li><li>I’m very ' + A("sorry") + ', we can’t. We don’t have any in stock.</li>'
  '<li>Certainly, I’ll ' + A("put") + ' your order on the system.</li><li>How ' + A("much") + ' is that in total?</li></ol>'
  '<p><a href="%s" target="_blank">▶ 2.02 on Drive</a></p>' % A202,
  T("Here are ten phrases from the call. One word is missing in each. Try first — then we listen and check.") +
  N("Give her 3 minutes. Then play 2.02 and she clicks Check.") +
  R("4 and 6 are exactly our 17.12 rule.") + T("Number 4 and 6: How <b>much</b> are the boxes? How <b>many</b> boxes? Why different?") + S("Boxes — we can count. Much — the price.") +
  T("Yes — <b>How much</b> is for price, <b>How many</b> is for things we count. You know this from last lesson!") +
  T("Now repeat after me — like on the phone: <i>Eco Boxes. Laura speaking. How can I help you?</i>") +
  N("Drill 1, 2, 7, 8, 10 for intonation. Rising tone on <i>Can you deliver by Monday?</i>")))

P.append(sec("s5", "4 · Customer or salesperson? + pronunciation", "3 min",
  '<p>1 ' + A("S") + ' · 2 ' + A("C") + ' · 3 ' + A("S") + ' · 4 ' + A("C") + ' · 5 ' + A("C") + ' · 6 ' + A("S") + ' · 7 ' + A("C") + ' · 8 ' + A("S") + ' · 9 ' + A("S") + ' · 10 ' + A("C") + '</p>'
  '<p>Pronunciation: /iː/ n<b>ee</b>d · /ɪ/ del<b>i</b>ver · /aɪ/ pr<b>i</b>ce, wh<b>i</b>te</p>',
  T("Who says it — the customer or the salesperson? Write C or S.") +
  T("Which phrases do <b>you</b> need when you call a supplier for BrightCode?") + S("I’d like to order… How much… Can you deliver by…") +
  T("Say these words: need — deliver — price. Need — long /iː/. Deliver — short /ɪ/. Price, white — /aɪ/.")))

P.append(sec("s6", "CAN / CAN’T", "4 min",
  '<p>+ We <b>can</b> deliver the order on Monday. − They <b>can’t</b> deliver today. ? <b>Can</b> you deliver the order on Monday? — Yes, we <b>can</b>. / Sorry, we <b>can’t</b>.</p>',
  T("Look at the box. We use can for possible, can’t for not possible. ‘Can you deliver by Monday 26th?’ — what does Laura say?") + S("I’m very sorry, we can’t.") +
  T("Ask me about BrightCode’s party. Use Can you…?") + S("Can you order pizza? Can you come on Friday?") + T("Yes, I can! / Sorry, I can’t.") +
  N("Watch for <i>*She cans</i>, <i>*can to deliver</i> — can + verb, no -s, no to.")))

P.append(sec("s7", "5 · Roleplay 1: Maryna orders boxes (she = customer)", "8 min",
  '<p><b>Your information — Student B, book p. 116 (you are Eco Boxes):</b></p><ul>'
  '<li>SUB01 small salad and sushi box: two colours — <b>white and yellow</b>, price <b>£5</b> (25 units) · £20 per 100</li>'
  '<li>SUB02 big salad and sushi box: two colours — <b>white and yellow</b>, price <b>£7</b> (20 units) · £30 per 100</li>'
  '<li>Tell her: you only have <b>yellow</b> boxes in stock · delivery <b>£5</b> for orders under £50, <b>free</b> over £50 · delivery time <b>three working days</b> (so: not tomorrow).</li>'
  '<li>Ask: her name and company name; quantities and colours.</li>'
  '<li>Her order (yellow instead of white): 100 small = £20 · 200 big = £60 → <b>total £80, delivery free</b>.</li></ul>',
  T("Now it’s real. You are Maryna from BrightCode. You need food boxes for the New Year party. Phone Eco Boxes — I am Eco Boxes. Ring ring!") +
  T("Eco Boxes. Valentyna speaking. How can I help you?") + S("Hello, this is Maryna from BrightCode. I’d like to order some salad and sushi boxes.") +
  T("Of course. Do you have the product reference numbers?") + S("Yes, SUB01 and SUB02. How much are…?") +
  N("Let her lead. Give the information only when she asks. Make her ask about colours, price, delivery, total. Then say: <i>I’m very sorry, we only have yellow boxes in stock.</i> and <i>I’m very sorry, we can’t deliver tomorrow. Delivery time is three working days.</i>") +
  T("So that’s 100 small yellow boxes and 200 big yellow boxes. That’s £80 in total, and delivery is free of charge. Certainly, I’ll put your order on the system.") +
  N("After: she reads her notes. Praise 2 good phrases, correct 1–2 mistakes only.") + R("Ask after the call: <i>How many boxes did you order? How much is it in total? Are there any white boxes?</i> — she answers with <i>there aren’t any / a lot of / a few</i>.")))

P.append(sec("s8", "5 · Roleplay 2: Maryna works for Eco Boxes (she = salesperson)", "7 min",
  '<p><b>You are the customer (book p. 116):</b> invent a name and company, e.g. <b>Oksana, Kyiv Coffee Lab</b>. You would like <b>500 white sandwich boxes</b> and <b>1,000 white burger boxes</b>.</p>'
  '<p>You want to know: the prices, colours and delivery cost · the total cost · if you can have the delivery <b>in two days</b>.</p>'
  '<p>She must tell you: only <b>blue</b> boxes in stock · delivery £6 under £40, free over £40 · delivery time two working days (→ yes, in two days).</p>'
  '<p>Total (price per 100): 500 sandwich = 5 × £17.50 = £87.50 · 1,000 burger = 10 × £22.50 = £225 → <b>£312.50, delivery free</b>.</p>',
  T("Now we change. You work for Eco Boxes. I am the customer. Answer the phone!") + S("Eco Boxes. Maryna speaking. How can I help you?") +
  T("Hello! I’d like to order 500 sandwich boxes and 1,000 burger boxes. White, please. Can I have the delivery in two days?") +
  N("She needs to ask your name and company (make her spell: <i>Can you spell that, please?</i>), quantities and colours — and say <b>Sorry, we only have blue boxes in stock</b> and <b>We can’t deliver tomorrow, delivery is two working days.</b>") +
  T("How much is that in total?") + S("It’s £312.50. Delivery is free of charge.") + T("Great, thank you. Goodbye!")))

P.append(sec("s9", "Wrap-up + homework", "4 min",
  '<p>Self-assessment: I can place a simple order on the phone. 🙂 / ☹️</p>',
  T("What can you do now?") + S("I can order on the phone!") +
  T("Three quick questions — answer in full sentences. How much is a small box? How many big boxes did you order? Are there any white boxes in stock?") + S("It’s £5. I ordered 200 big boxes. No, there aren’t any white boxes.") +
  N("Exit check of both lessons: 2.2 phrases + 17.12 focus (How many/much, there aren’t any).") +
  T("Yes! Which phrase is most useful for you at work?") +
  T("For homework: please record your voice message from last time if you didn’t send it. See you on Thursday. Bye!")))

nav = "".join('<a href="#s%d">%s</a>' % (i, t) for i, t in enumerate(["0 Hi", "1", "2A", "2B", "3", "4", "can", "5·1", "5·2", "Bye"]))
HTML = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Teacher’s Book · A2 2.2 Placing orders on the phone</title>
<style>body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#f6f8fb;color:#222;line-height:1.55}
header{background:linear-gradient(120deg,#2a5fb0,#4f9be8);color:#fff;padding:18px 24px}header h1{margin:0;font-size:24px}header p{margin:4px 0 0;opacity:.9}
nav{position:sticky;top:0;background:#fff;border-bottom:1px solid #dde3ec;padding:8px 16px;display:flex;flex-wrap:wrap;gap:6px;z-index:5}nav a{padding:4px 10px;border-radius:14px;background:#e3eefb;color:#2a5fb0;text-decoration:none;font-size:14px}
main{max-width:980px;margin:0 auto;padding:16px}section{background:#fff;border:1px solid #dde3ec;border-radius:12px;padding:14px 18px;margin:16px 0}
h2{margin:0 0 10px;font-size:20px;color:#2a5fb0}.tm{font-size:14px;color:#6d6e70;font-weight:400}.lab{font-size:12px;text-transform:uppercase;letter-spacing:.5px;color:#6d6e70;margin-bottom:6px}
.sv{background:#f4f8fd;border-left:4px solid #3b7dd8;padding:10px 14px;border-radius:6px}.sc{margin-top:12px}.a{background:#d9f2e1;color:#14532d;font-weight:600;padding:0 5px;border-radius:4px}
.t{margin:6px 0}.s{margin:4px 0 4px 18px;color:#2a5fb0}.n{margin:8px 0;padding:6px 10px;background:#fff8e1;border-radius:6px;font-size:14.5px}
.f{border-collapse:collapse}.f td{padding:4px 10px;border-bottom:1px solid #dde5f0}.hint{color:#6d6e70;font-size:14px}.links{margin:0 0 10px}.go{display:inline-block;margin:0 8px 6px 0;padding:6px 12px;border-radius:16px;background:#2a5fb0;color:#fff;text-decoration:none;font-size:14px}.go:hover{background:#3b7dd8}.r{margin:8px 0;padding:6px 10px;background:#eaf7ee;border-radius:6px;font-size:14.5px}.ov{background:#fff;border:1px solid #dde3ec;border-radius:12px;padding:12px 18px}
footer{text-align:center;color:#77787b;font-size:12px;padding:20px}</style></head><body>
<header><h1>2.2 Placing orders on the phone · Teacher’s Book</h1><p>Business Partner A2 · 60 minutes · <a style="color:#fff" href="__URL__" target="_blank">open the student’s lesson ↗</a></p></header>
<nav>__NAV__</nav><main><div class="ov"><b>Aim:</b> by the end Maryna can <b>place a simple order on the phone</b>: say what she wants, ask about prices, colours, delivery and the total, and react to “Sorry, we can’t”.
Grammar: <b>can / can’t</b>; recycling How much / How many. Soft skill: <b>check details on the phone</b> (spell names, repeat numbers).<br>
<b>Plan:</b> revision 17.12 + homework 10 · 1 Lead-in 5 · 2A 6 · 2B 6 · 3 7 · 4 3 · can 4 · Roleplay 1 8 · Roleplay 2 7 · wrap-up 4 = 60 min. 🔁 = recycling the 17.12 focus inside today’s tasks.<br>
<b>Audio:</b> original book tracks 2.01 and 2.02 (Drive players on her page). Student B information: book pp. 116 and 118 (in the steps below).</div>
__BODY__</main><footer>Valentyna Hordiienko · Middle Learning Architect</footer></body></html>"""
open(os.path.join(OUT, "2-2.html"), "w").write(HTML.replace("__URL__", URL).replace("__NAV__", nav).replace("__BODY__", "".join(P)))
ip = os.path.join(OUT, "index.html")
if os.path.exists(ip):
    s = open(ip).read()
    if "2-2.html" not in s:
        s = s.replace('<li><a href="2-1.html">', '<li><a href="2-2.html">2.2 Placing orders on the phone — Eco Boxes, can / can’t, two roleplays (English, 60-min script)</a> · Lesson</li><li><a href="2-1.html">', 1)
        open(ip, "w").write(s)
print("ok")
