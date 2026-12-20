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
def sec(sid, title, mins, student, script):
    return ('<section id="%s"><h2>%s <span class="tm">⏱ %s</span></h2><div class="sv"><div class="lab">Student’s page — answers filled in</div>%s</div>'
            '<div class="sc"><div class="lab">Script</div>%s</div></section>') % (sid, title, mins, student, script)

P = []
P.append(sec("s0", "0 · Hello + warm-up: your homework", "6 min",
  '<p>Maryna’s Slack message (homework 17.12, task 5) — correct together:</p><ul>'
  '<li>I placed an <s>oder</s> ' + A("order") + ' for the <s>patry</s> ' + A("party") + '.</li>'
  '<li>I <s>placed</s> ' + A("ordered") + ' a lot of pizza, a few cakes, a little juice and <s>much</s> ' + A("a lot of") + ' water.</li>'
  '<li>The courier will <s>delievers</s> ' + A("deliver") + ' everything on Friday.</li>'
  '<li>There <s>are</s> ' + A("is") + ' a piece of cheese. · There <s>are any</s> ' + A("aren’t any") + ' vegetables. · I need to buy <s>little</s> ' + A("a little / some") + '. · in <s>fridge</s> ' + A("my fridge") + '.</li></ul>',
  T("Hi Maryna! How are you? How was your weekend?") + S("Fine, thanks. I … ") +
  T("Great. Your homework was really good — all the exercises were correct! Let’s look at your Slack message about the party. I have six sentences. Find the mistake.") +
  N("Show one sentence at a time (share screen or read it). Let her find the mistake first; give a hint only after 10 seconds: <i>Is ‘much’ OK in a positive sentence?</i>") +
  T("‘The courier will delievers.’ — after <b>will</b>, do we need -s?") + S("No. The courier will deliver.") +
  T("Perfect. And ‘I placed a lot of pizza’ — we <b>place an order</b>, but we <b>order pizza</b>.") +
  T("Today we continue with BrightCode and the party. Today you call a company and order boxes on the phone. A phone call in English is difficult — so we learn the phrases first.")))

P.append(sec("s1", "1 · Lead-in: an order form", "6 min",
  '<table class="f"><tr><td>ORDER NUMBER</td><td>' + A("¹ DG-4471") + '</td></tr><tr><td>CUSTOMER NAME</td><td>Donaldson Group</td></tr>'
  '<tr><td>COMPANY ADDRESS</td><td>' + A("³ 25 Park Street, Manchester M1 4BT") + '</td></tr><tr><td>CUSTOMER REFERENCE NUMBER</td><td>CR88510765V</td></tr>'
  '<tr><td>PRODUCT</td><td>Green one-litre bottles</td></tr><tr><td>PRODUCT CODE NUMBER</td><td>' + A("⁵ GB-1000-G") + '</td></tr><tr><td>QUANTITY</td><td>250</td></tr></table>'
  '<p class="hint">You are Student B. The book’s page 118 is not in our files — use these values (spell them letter by letter).</p>',
  T("Look at the order form. Some information is missing — 1, 3 and 5. I have the information. Ask me questions.") +
  N("If she is stuck, point at the speech bubbles: <i>What’s the order number?</i>") + S("What’s the order number?") +
  T("It’s D-G, four-four-seven-one.") + S("Can you repeat, please?") +
  T("Sure. D — G — four, four, seven, one.") +
  N("Spell the address slowly: <i>twenty-five Park Street, P-A-R-K, Manchester, M-one, four-B-T.</i> Encourage <b>Can you spell that, please?</b> — she needs it in the listening.") +
  T("Good! Do you fill in forms like this at BrightCode? Who places orders in your company?")))

P.append(sec("s2", "2A · Listening: an order by phone (2.01)", "8 min",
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

P.append(sec("s3", "2B · Listen again: prices and details", "7 min",
  '<table class="f"><tr><td>Small Box TGB01</td><td>' + A("£2.50") + '</td></tr><tr><td>Medium Box TGB02</td><td>' + A("£3.00") + '</td></tr>'
  '<tr><td>Big Box TGB03</td><td>' + A("£2.00") + '</td></tr><tr><td>Colours</td><td>' + A("natural and white") + '</td></tr>'
  '<tr><td>Quantity TGB01</td><td>' + A("400") + '</td></tr><tr><td>Quantity TGB02</td><td>' + A("500") + '</td></tr>'
  '<tr><td>Delivery date</td><td>' + A("Monday 26th") + '</td></tr><tr><td>Total cost</td><td>' + A("£115") + '</td></tr><tr><td>Delivery</td><td>free of charge</td></tr></table>',
  T("Now listen again and choose the correct option — prices, colours, quantity, date and total.") +
  N("Play 2.01 again. If she misses numbers, play the middle part a third time (prices start at about 0:55).") +
  T("Why is the total only £115? He orders 400 small boxes and 500 medium boxes…") + S("Because … no white boxes?") +
  T("Yes! They don’t have any white boxes in stock. So he only orders the natural ones now — and the total is £115, including tax.") +
  N("Not important for her to calculate — the key idea is <b>not in stock</b>. Ask: <i>What does ‘in stock’ mean?</i>")))

P.append(sec("s4", "3 · Vocabulary: phrases for an order by phone (2.02)", "8 min",
  '<ol><li>Eco Boxes. Laura ' + A("speaking") + '. How can I help you?</li><li>I’d like to ' + A("order") + ' some of your new takeaway boxes.</li>'
  '<li>Do you ' + A("have") + ' the product reference numbers?</li><li>How ' + A("much") + ' are the three boxes?</li><li>How much does ' + A("delivery") + ' cost?</li>'
  '<li>How ' + A("many") + ' boxes do you need?</li><li>Can you ' + A("deliver") + ' by Monday 26th?</li><li>I’m very ' + A("sorry") + ', we can’t. We don’t have any in stock.</li>'
  '<li>Certainly, I’ll ' + A("put") + ' your order on the system.</li><li>How ' + A("much") + ' is that in total?</li></ol>'
  '<p><a href="%s" target="_blank">▶ 2.02 on Drive</a></p>' % A202,
  T("Here are ten phrases from the call. One word is missing in each. Try first — then we listen and check.") +
  N("Give her 3 minutes. Then play 2.02 and she clicks Check.") +
  T("Number 4 and 6: How <b>much</b> are the boxes? How <b>many</b> boxes? Why different?") + S("Boxes — we can count. Much — the price.") +
  T("Yes — <b>How much</b> is for price, <b>How many</b> is for things we count. You know this from last lesson!") +
  T("Now repeat after me — like on the phone: <i>Eco Boxes. Laura speaking. How can I help you?</i>") +
  N("Drill 1, 2, 7, 8, 10 for intonation. Rising tone on <i>Can you deliver by Monday?</i>")))

P.append(sec("s5", "4 · Customer or salesperson? + pronunciation", "4 min",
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
  '<p><b>Your information (Eco Boxes) — page 116 is not in our files, use this:</b></p><ul>'
  '<li>SUB01 small salad and sushi box: colours <b>black and clear</b>, price <b>£5</b> (25 units) · £20 per 100</li>'
  '<li>SUB02 big salad and sushi box: colours <b>black and clear</b>, price <b>£6</b> (20 units) · £30 per 100</li>'
  '<li>No white boxes. Delivery £6 under £40, free over £40. Delivery tomorrow — <b>no</b>, Wednesday is possible.</li>'
  '<li>Her order (black instead of white): 100 small = 4 × £5 = £20 · 200 big = 10 × £6 = £60 → <b>total £80, delivery free</b>.</li></ul>',
  T("Now it’s real. You are Maryna from BrightCode. You need food boxes for the New Year party. Phone Eco Boxes — I am Eco Boxes. Ring ring!") +
  T("Eco Boxes. Valentyna speaking. How can I help you?") + S("Hello, this is Maryna from BrightCode. I’d like to order some salad and sushi boxes.") +
  T("Of course. Do you have the product reference numbers?") + S("Yes, SUB01 and SUB02. How much are…?") +
  N("Let her lead. Give the information only when she asks. Make her ask about colours, price, delivery, total. Then say: <i>I’m very sorry, we can’t deliver tomorrow. We can deliver on Wednesday.</i>") +
  T("So that’s 100 small black boxes and 200 big black boxes. Certainly, I’ll put your order on the system.") +
  N("After: she reads her notes. Praise 2 good phrases, correct 1–2 mistakes only.")))

P.append(sec("s8", "5 · Roleplay 2: Maryna works for Eco Boxes (she = salesperson)", "7 min",
  '<p><b>You are the customer:</b> Oksana, Kyiv Coffee Lab. You want <b>200 white sandwich boxes (SAB01)</b> and <b>100 white burger boxes (BBB03)</b>, delivery <b>tomorrow</b>.</p>'
  '<p>She must tell you: only <b>blue</b> in stock · delivery £6 under £40, free over £40 · two working days.</p>'
  '<p>Sample total: 200 sandwich = 10 × £4 = £40 · 100 burger = 5 × £6 = £30 → £70, delivery free.</p>',
  T("Now we change. You work for Eco Boxes. I am the customer. Answer the phone!") + S("Eco Boxes. Maryna speaking. How can I help you?") +
  T("Hello! I’d like to order some sandwich boxes and burger boxes. White, please.") +
  N("She needs to ask your name and company (make her spell: <i>Can you spell that, please?</i>), quantities and colours — and say <b>Sorry, we only have blue boxes in stock</b> and <b>We can’t deliver tomorrow, delivery is two working days.</b>") +
  T("How much is that in total?") + S("It’s £70. Delivery is free of charge.") + T("Great, thank you. Goodbye!")))

P.append(sec("s9", "Wrap-up + homework", "2 min",
  '<p>Self-assessment: I can place a simple order on the phone. 🙂 / ☹️</p>',
  T("What can you do now?") + S("I can order on the phone!") +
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
.f{border-collapse:collapse}.f td{padding:4px 10px;border-bottom:1px solid #dde5f0}.hint{color:#6d6e70;font-size:14px}.ov{background:#fff;border:1px solid #dde3ec;border-radius:12px;padding:12px 18px}
footer{text-align:center;color:#77787b;font-size:12px;padding:20px}</style></head><body>
<header><h1>2.2 Placing orders on the phone · Teacher’s Book</h1><p>Business Partner A2 · 60 minutes · <a style="color:#fff" href="__URL__" target="_blank">open the student’s lesson ↗</a></p></header>
<nav>__NAV__</nav><main><div class="ov"><b>Aim:</b> by the end Maryna can <b>place a simple order on the phone</b>: say what she wants, ask about prices, colours, delivery and the total, and react to “Sorry, we can’t”.
Grammar: <b>can / can’t</b>; recycling How much / How many. Soft skill: <b>check details on the phone</b> (spell names, repeat numbers).<br>
<b>Plan:</b> warm-up homework 6 · 1 Lead-in 6 · 2A 8 · 2B 7 · 3 8 · 4 4 · can 4 · Roleplay 1 8 · Roleplay 2 7 · wrap-up 2 = 60 min.<br>
<b>Audio:</b> original book tracks 2.01 and 2.02 (Drive players on her page). <b>Not in our files:</b> book pages 116 and 118 (Student B) — the values below are ours.</div>
__BODY__</main><footer>Valentyna Hordiienko · Middle Learning Architect</footer></body></html>"""
open(os.path.join(OUT, "2-2.html"), "w").write(HTML.replace("__URL__", URL).replace("__NAV__", nav).replace("__BODY__", "".join(P)))
ip = os.path.join(OUT, "index.html")
if os.path.exists(ip):
    s = open(ip).read()
    if "2-2.html" not in s:
        s = s.replace('<li><a href="2-1.html">', '<li><a href="2-2.html">2.2 Placing orders on the phone — Eco Boxes, can / can’t, two roleplays (English, 60-min script)</a> · Lesson</li><li><a href="2-1.html">', 1)
        open(ip, "w").write(s)
print("ok")
