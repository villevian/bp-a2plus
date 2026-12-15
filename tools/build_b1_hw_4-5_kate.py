"""B1 4.5 · Homework after the lesson on 15.12 (Kate). Usage: python3 build_b1_hw_4-5_kate.py OUTDIR [STUDENT_CODE]
Prepares Thursday 17.12 (4.5 part 4: read-back call -> Slack confirmation -> 45-second update).
1 read-back phrases (match + order a call) · 2 her own sentences from 15.12 (fix it) · 3 Slack: informal -> professional
· 4 a 45-second Telegram voice message (read-back + one polite correction). Uses a NEW deal, so Thursday's CL-2412 is not spoiled.
Kate-only (not in make_b1.sh, which builds for Kate and Taras)."""
import sys, os, json, random
from bp_page import tagged, fb, sel, inp, ta, ctl, SELF

OUTDIR = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
os.makedirs(OUTDIR, exist_ok=True)
K, WHY = {}, {}
R = random.Random(1512)
L = "abcdefghij"
def X(n, l): return '<b class="x">%s</b><b>%s</b> ' % (n, l)
def GUIDE(en, ua): return '<div class="card" style="background:#f4f6ff;border-left:4px solid #5b5fc7;margin:6px 0 14px;font-size:16px">🧭 %s<br><span style="color:#6d6e70;font-size:14.5px">🇺🇦 %s</span></div>' % (en, ua)
def vv(*xs):
    """accepted variants: with / without commas, travelling / traveling, short / full forms"""
    out = []
    for x in xs:
        for a in (x, x.replace(",", "")):
            for b in (a, a.replace("travelling", "traveling")):
                for c in (b, b.replace("wasn’t", "was not"), b.replace("doesn’t", "does not")):
                    out += [c, c.replace("’", "'")]
    return list(dict.fromkeys(out))

BQ = ('<div class="card" style="background:linear-gradient(135deg,#eef4ff,#fdf3ff);border:0;margin-bottom:16px">'
      '<div style="font-size:12px;font-weight:700;letter-spacing:.06em;color:#5b6b8c">AFTER OUR LESSON ON 15.12 · ABOUT 30 MINUTES</div>'
      '<div style="font-size:18px;font-weight:700;margin-top:4px">Get ready for Thursday: the read-back call, your own sentences from Monday, a professional Slack message and a short voice message.</div>'
      '<div style="color:#6d6e70;font-size:14.5px;margin-top:6px">🇺🇦 Підготовка до четверга: фрази для дзвінка, твої речення з уроку, повідомлення в Slack і голосове.</div></div>')

# ---------- 1 READ-BACK (about 7 min) ----------
STAGES = ["Open", "Read back & check", "Correct politely", "Close"]
RB1 = [("Thanks for taking the time. Is now a good time?", "Open", "You start the call politely and check the client can talk."),
       ("I’d just like to confirm the details of your order.", "Open", "You say why you are calling."),
       ("Let me read that back to you.", "Read back & check", "<b>read back</b> = прочитати вголос, щоб перевірити."),
       ("So that’s 60 seats at €14 per seat, is that right?", "Read back & check", "<b>…, is that right?</b> turns a detail into a question."),
       ("Just to double-check, the start date is 19 January?", "Read back & check", "<b>Just to double-check</b> = ще раз уточню."),
       ("Sorry, I think there may be a small mistake.", "Correct politely", "Soft words: <b>Sorry, I think, may be, small</b>."),
       ("In my notes it says 5%, not 10%.", "Correct politely", "You show the source: <b>In my notes it says …</b>"),
       ("So, to sum up, … I’ll send you a quick confirmation in our Slack channel today.", "Close", "<b>to sum up</b> + the next step.")]
rb1 = ""
for i, (p, a, why) in enumerate(RB1):
    k = "rb1_%d" % (i + 1); K[k] = [a]; WHY[k] = why
    rb1 += '<div class="row">%s) <i>%s</i><br>%s%s</div>' % (L[i], p, sel(k, STAGES, 210), fb(k))
CALL = [("Kate", "Hi Mr Nowak, thanks for taking the time. Is now a good time?"),
        ("Mr Nowak", "Sure, go ahead."),
        ("Kate", "I’d just like to confirm the details of your order before I send the confirmation."),
        ("Kate", "Let me read that back to you: Clearline Basic, 60 seats at €14 per seat per month. Is that right?"),
        ("Mr Nowak", "Yes. And the discount is 10%, yes?"),
        ("Kate", "Sorry, I think there may be a small mistake. In my notes it says 5% for annual payment."),
        ("Mr Nowak", "Ah, yes, you’re right. 5%."),
        ("Kate", "So, to sum up: 60 seats, start on 19 January, payment 30 days after the invoice. I’ll send you a quick confirmation in our Slack channel today.")]
order = list(range(len(CALL))); R.shuffle(order)
rb2 = ""
for j, idx in enumerate(order):
    who, line = CALL[idx]
    k = "rb2_%d" % (j + 1); K[k] = [str(idx + 1)]; WHY[k] = "Line %d of the call." % (idx + 1)
    rb2 += '<div class="row">%s %s <b>%s:</b> %s%s</div>' % (sel(k, [str(n) for n in range(1, len(CALL) + 1)], 70), "", who, line, fb(k))
s1 = (BQ + GUIDE("The phrases from the end of our lesson. On Thursday you will make this call with me.", "Фрази з кінця уроку. У четвер ти зробиш такий дзвінок зі мною.") +
      '<p class="ins">' + X(1, "A") + '<b>What is the job of each phrase?</b> Choose the part of the call.</p>' + rb1 + ctl("rb1") +
      '<p class="ins" style="margin-top:22px">' + X(1, "B") + '<b>Put the call in order.</b> Kate calls a new client, Mr Nowak (Nordwave Shipping), before she sends the confirmation. Choose 1–8.</p>' +
      rb2 + ctl("rb2") +
      '<p class="ins" style="margin-top:18px">' + X(1, "C") + '<b>Say it.</b> When the order is right, read Kate’s lines aloud twice. The second time, look away from the screen for the phrases in <b>bold</b> in 1A.</p>')

# ---------- 2 YOUR SENTENCES (about 9 min) ----------
FX = [("But weather was not good.", vv("But the weather wasn’t good."), "We both know which weather → <b>the</b> weather."),
      ("My longest trip by car, it was three days trip.", vv("My longest trip by car was a three-day trip.", "My longest trip by car was three days.", "My longest trip by car was a three-day trip"), "No double subject (<s>trip… it</s>). <b>a three-day trip</b>: a + number-day, no -s."),
      ("Mr Chahal understand how it cost.", vv("Mr Chahal understands how much it costs.", "Then Mr Chahal understands how much it costs."), "he / she → <b>understands</b>. Price → <b>how much it costs</b>."),
      ("Printers which you ordered coming soon.", vv("The printers which you ordered are coming soon.", "The printers that you ordered are coming soon.", "The printers you ordered are coming soon."), "<b>The</b> printers (we know which) + plural → <b>are</b> coming."),
      ("We are writing confirm your order.", vv("We are writing to confirm your order.", "We’re writing to confirm your order."), "<b>to</b> + verb = щоб: writing <b>to</b> confirm."),
      ("Our terms and condition sent you in attachment.", vv("Our terms and conditions are attached.", "Our T&Cs are attached.", "Our T&Cs are attached 📎", "Our terms and conditions are attached 📎"), "Always plural: terms and condition<b>s</b>. In Slack: <b>… are attached</b>."),
      ("I need more time for renovation.", vv("I need more time to recover.", "I need more time to rest.", "I need more time for recovery.", "I need more time to relax."), "<b>renovation</b> = ремонт. Відпочити, відновитися = <b>recover / rest</b>."),
      ("Then I go to different country by plane, it’s traveling.", vv("When I go to a different country by plane, it’s travelling.", "When I go to another country by plane, it’s travelling.", "When I travel to a different country by plane, it’s travelling."), "<b>when</b> = коли, <b>then</b> = потім. One of many countries → <b>a</b> different country.")]
fx = ""
for i, (wrong, ans, why) in enumerate(FX):
    k = "fx_%d" % (i + 1); K[k] = ans; WHY[k] = why
    fx += '<div class="row">%s) <s style="color:#8a93a8">%s</s><br>%s%s</div>' % (L[i], wrong, inp(k, 440, "Correct sentence…"), fb(k))
WC = [("Our trip was longer than I ___.", "expected", ["expected", "wanted", "expanded"], "<b>longer than I expected</b> = довше, ніж я думала."),
      ("If I go ___ vacation, I prefer to fly.", "on", ["on", "to", "in"], "<b>go on vacation</b> (not go to vacation)."),
      ("I like ___ by car.", "travelling", ["travelling", "travel", "travels"], "<b>like + -ing</b>: I like travelling."),
      ("Anna needs Mr Chahal’s ___ for the order.", "approval", ["approval", "approvement", "approve"], "There is no <i>approvement</i>. Noun: <b>approval</b>, verb: <b>approve</b>."),
      ("It’s not an order. It’s just ___ information.", "for", ["for", "informed", "an"], "<b>just for information</b> = просто для інформації."),
      ("The weather was ___: rainy, windy and snowy.", "miserable", ["miserable", "embarrassed", "embarrassing"], "Weather → <b>miserable / awful</b>. <i>embarrassed</i> = ніяково (people).")]
wc = ""
for i, (t, a, opts, why) in enumerate(WC):
    k = "wc_%d" % (i + 1); K[k] = [a]; WHY[k] = why
    o = list(opts); R.shuffle(o)
    wc += '<div class="row">%s) %s%s</div>' % (L[i], t.replace("___", sel(k, o, 150)), fb(k))
s2 = (GUIDE("These are your own sentences from Monday. Write the whole correct sentence. If Check says “Not yet”, read the hint and try again.", "Це твої речення з понеділка. Напиши правильне речення повністю. Якщо «Not yet» — прочитай підказку і спробуй ще.") +
      '<p class="ins">' + X(2, "A") + '<b>Fix it.</b> Look at the small words first: <i>the / a / to</i> and the verb after the subject.</p>' + fx + ctl("fx") +
      '<p class="ins" style="margin-top:22px">' + X(2, "B") + '<b>The right word.</b> Choose.</p>' + wc + ctl("wc") +
      '<p class="ins" style="margin-top:18px">' + X(2, "C") + '<b>Say it.</b> Read 2A aloud, correct version only. Then say two true sentences about your last trip with <i>the weather</i> and <i>a … trip</i>.</p>')

# ---------- 3 SLACK: INFORMAL -> PROFESSIONAL (about 10 min) ----------
ORDER = ('<div class="ordf"><div class="oh">CLEARLINE CRM · Deal #CL-2405 · Nordwave Shipping</div><table>'
         '<tr><td>Contact</td><td>Mr Tomasz Nowak, IT Director · <b>new client</b></td></tr>'
         '<tr><td>Product</td><td><b>Clearline Basic</b> · annual plan</td></tr>'
         '<tr><td>Seats</td><td><b>60</b> users</td></tr>'
         '<tr><td>Price</td><td><b>€14</b> per seat per month</td></tr>'
         '<tr><td>Discount</td><td><b>5%</b> for annual payment <span class="hw">✍ confirmed on the call today</span></td></tr>'
         '<tr><td>Start date</td><td><b>19 January</b></td></tr>'
         '<tr><td>Onboarding</td><td>1 live online session · 20 January</td></tr>'
         '<tr><td>Payment</td><td>invoice on 12 January · 30 days after the invoice date</td></tr>'
         '<tr><td>Documents</td><td>T&amp;Cs</td></tr></table></div>')
BAD = ('<div class="chat"><div class="ch"># clearline-nordwave · Slack Connect · draft by Max</div><span class="who">Max</span><span class="tm">17:20</span><br>'
       'hey Tomasz!! got ur order 👍👍 60 seats, price like we said 😎 we start somewhere in jan. pay whenever u can. sending docs. ping me if smth lol</div>')
PRO = ["Hi Mr Nowak 👋", "Quick confirmation of your order #CL-2405", "start date: 19 January", "Payment terms: 30 days after the invoice date.", "Our T&Cs are attached 📎", "If anything is unclear, don’t hesitate to message me here."]
SL = [("hey Tomasz!!", PRO[0], "A new client → <b>Mr + surname</b>, no “hey”."),
      ("got ur order 👍👍", PRO[1], "Opening with the <b>order number</b>, no “ur”."),
      ("we start somewhere in jan", PRO[2], "An exact date, not “somewhere”."),
      ("pay whenever u can", PRO[3], "Clear <b>payment terms</b>."),
      ("sending docs", PRO[4], "Name the document: <b>T&amp;Cs</b> + <b>attached</b>."),
      ("ping me if smth lol", PRO[5], "The polite ending from Anna’s message.")]
sl = ""
for i, (bad, good, why) in enumerate(SL):
    k = "sl_%d" % (i + 1); K[k] = [good]; WHY[k] = why
    o = list(PRO); R.shuffle(o)
    sl += '<div class="row">%s) <s style="color:#8a93a8">%s</s> → %s%s</div>' % (L[i], bad, sel(k, o, 380).replace("T&Cs", "T&amp;Cs"), fb(k))
MODEL = ("Hi Mr Nowak 👋\nQuick confirmation of your order #CL-2405, as agreed on our call today:\n"
         "• Clearline Basic, annual plan, 60 seats at €14/seat/month\n• 5% discount for annual payment\n"
         "• start date: 19 January\n• 1 live onboarding session on 20 January\n"
         "Payment terms: invoice on 12 January, 30 days after the invoice date. Our T&amp;Cs are attached 📎\n"
         "Thanks for your business! If anything is unclear, don’t hesitate to message me here.\nBest regards,\nKate")
s3 = (GUIDE("Your colleague Max wrote this message to a new client. It is too informal. Fix the parts first, then write the full message.", "Колега Макс написав надто неформально новому клієнту. Спочатку виправ частини, потім напиши повідомлення повністю.") +
      BAD +
      '<p class="ins">' + X(3, "A") + '<b>Informal → professional.</b> Choose the better line for each part.</p>' + sl + ctl("sl") +
      '<p class="ins" style="margin-top:22px">' + X(3, "B") + '<b>Write the message</b> to Mr Nowak in your shared Slack channel (60–100 words). Use the CRM record. Short lines, numbers in bold if you like, 1–2 emoji at most.</p>' + ORDER +
      ta("sw", "Hi Mr Nowak 👋\nQuick confirmation of your order #CL-2405, …", 200) + '<div class="res" id="wc_sw"></div><div class="chk2" id="chk_sw"></div>' +
      '<p class="hint" style="font-size:14.5px;color:#6d6e70">Before you open the model: check <i><b>the</b> …, <b>a</b> …, writing <b>to</b> …, our T&amp;Cs <b>are</b> attached</i>.</p>' +
      '<button class="btn l" onclick="model(\'msw\')" style="margin-top:8px">Show model answer</button><div class="model" id="msw">' + MODEL + '</div>')

# ---------- 4 VOICE MESSAGE (about 6 min) ----------
REC = ('<div class="ordf"><div class="oh">CLEARLINE CRM · Deal #CL-2398 · Baltic Freight (Riga)</div><table>'
       '<tr><td>Contact</td><td>Ms Laura Ozola, Operations Manager</td></tr>'
       '<tr><td>Product</td><td><b>Clearline Pro</b> · annual plan</td></tr>'
       '<tr><td>Seats</td><td><b>40</b> users</td></tr>'
       '<tr><td>Price</td><td><b>€18</b> per seat per month · <b>10%</b> off for annual payment</td></tr>'
       '<tr><td>Start date</td><td><b>2 February</b></td></tr>'
       '<tr><td>Payment</td><td>invoice on 26 January · 30 days after the invoice date</td></tr>'
       '<tr><td>Next step</td><td><span class="hw">✍ send the confirmation in our Slack channel today</span></td></tr></table></div>')
LAURA = ('<div class="chat"><div class="ch"># clearline-baltic-freight · Slack Connect</div><span class="who">Laura Ozola</span><span class="tm">09:05</span><br>'
         'Hi Kate! Can you confirm our order in a quick voice message? 40 seats, and we start on 1 February, right?</div>')
FRAME = ('<div class="gbox"><div class="gh">Your 45 seconds</div>'
         '<p><b>1 Open</b> · <i>Hi Laura, it’s Kate from Clearline. Thanks for your message. I’d just like to confirm the details of your order.</i></p>'
         '<p><b>2 Read back</b> · <i>Let me read that back to you: Clearline Pro, … seats at … per seat per month, with … off for annual payment.</i></p>'
         '<p><b>3 Correct politely</b> · <i>Sorry, I think there may be a small mistake. In my notes it says …</i></p>'
         '<p><b>4 Payment</b> · <i>The invoice goes out on …, and payment terms are … days after the invoice date.</i></p>'
         '<p><b>5 Close</b> · <i>So, to sum up, … I’ll send you a quick confirmation in our Slack channel today. Thanks for your business!</i></p></div>')
s4 = (GUIDE("A real task for your hands and voice. I play Laura. Send me the voice message in Telegram before Thursday.", "Я — Лаура. Надішли мені голосове в Telegram до четверга.") +
      '<p class="ins">' + X(4, "A") + '<b>Read.</b> Look at the CRM record and Laura’s message. One detail in her message is wrong. Which one?</p>' + REC + LAURA +
      '<div class="row">Laura’s mistake: ' + sel("vm_1", ["the start date", "the number of seats", "the price"], 220) + fb("vm_1") + '</div>' + ctl("vm") +
      '<p class="ins" style="margin-top:22px">' + X(4, "B") + '<b>Plan.</b> Read the frame aloud once. Don’t write the whole text: just note the numbers you will say.</p>' + FRAME +
      ta("vmn", "40 seats · €18 · 10% · 2 Feb (not 1 Feb) · invoice 26 Jan · 30 days", 60) +
      '<p class="ins" style="margin-top:22px">' + X(4, "C") + '<b>Record a 45-second voice message</b> in Telegram to me, without reading. Press the timer and talk. If you stop, say <i>Let me think…</i> and go on.</p>' +
      '<div class="ctl"><button class="btn" onclick="t45(this)">⏱ Start 45 s</button><span class="res" id="t45"></span></div>' +
      '<button class="btn l" onclick="model(\'mvm\')" style="margin-top:10px">Show a model message</button><div class="model" id="mvm">'
      'Hi Laura, it’s Kate from Clearline. Thanks for your message. I’d just like to confirm the details of your order. Let me read that back to you: Clearline Pro, the annual plan, 40 seats at €18 per seat per month, with 10% off for annual payment. Sorry, I think there may be a small mistake about the start date. In my notes it says 2 February, not 1 February. The invoice goes out on 26 January, and payment terms are 30 days after the invoice date. So, to sum up: 40 seats, start on 2 February. I’ll send you a quick confirmation in our Slack channel today. Thanks for your business!</div>' +
      '<p class="ins" style="margin-top:18px">Sent? ' + inp("vms", 300, "Yes ✓ · how did it go?") + '</p>' +
      '<div style="margin-top:20px">%s</div>' % (SELF % "How ready do you feel for Thursday’s read-back call?"))

# ---------- page ----------
CSS = ('const st=document.createElement("style");st.textContent=".ordf{border:1.5px solid #c8c9cb;border-radius:6px;max-width:640px;margin:10px 0}.ordf .oh{background:#eef0f2;padding:6px 12px;font-weight:600}.ordf table{border-collapse:collapse;width:100%;font-size:15.5px}.ordf td{border-top:1px solid #e3e3e3;padding:5px 12px;vertical-align:top}.ordf td:first-child{width:120px;color:#6d6e70}'
       '.hw{font-family:\'Comic Sans MS\',\'Segoe Print\',cursive;color:#1f4fa8;font-size:14.5px}.chat{border:1px solid #ddd;border-radius:8px;padding:12px 16px;max-width:760px;background:#fff;line-height:1.9;margin:8px 0}.chat .who{font-weight:600}.chat .tm{color:#8a8b8d;font-size:13px;margin-left:6px}.chat .ch{color:#8a8b8d;font-size:13px;margin-bottom:6px}'
       '.chk2 span{display:inline-block;background:#f3f4f5;border-radius:14px;padding:3px 10px;margin:3px;font-size:14.5px}.chk2 span.on{background:#d9f2e2;color:#1e6b3d}@media(max-width:600px){.row select.g,.row input.g{width:100%!important}}";document.head.appendChild(st);')
PAT = ('[["Greeting",["hi mr nowak","dear mr nowak","hello mr nowak"]],["Opening",["confirm","confirmation"]],["Order",["cl-2405","60"]],'
       '["Price & discount",["14","5%","discount"]],["Start",["19 jan","start"]],["Payment terms",["invoice","30 days"]],["Attachments",["attached","thread"]],'
       '["Ending",["thanks for","thank you for","hesitate","look forward"]]]')
COUNTER = (r"""(function(){const P=%s;const f=document.querySelector('[data-k=sw]');const ch=document.getElementById('chk_sw');const wc=document.getElementById('wc_sw');if(!f)return;
ch.innerHTML=P.map(p=>'<span>'+p[0]+'</span>').join('');function u(){const v=(f.value||'').toLowerCase().replace(/[’]/g,"'");const n=(v.match(/\S+/g)||[]).length;let k=0;
[...ch.children].forEach((s,i)=>{const on=P[i][1].some(x=>v.includes(x));s.classList.toggle('on',on);if(on)k++});wc.textContent=n+' words (60–100) · '+k+' / '+P.length+' parts of the message'+(n>=60&&n<=100&&k>=P.length-1?' ✓':'')}
f.addEventListener('input',u);const old=window.afterFill;window.afterFill=()=>{if(old)old();u()};u()})();""" % PAT)
T45 = r"""window.t45=function(b){let s=45;const r=document.getElementById('t45');b.disabled=true;r.textContent='45 s';const t=setInterval(()=>{s--;r.textContent=s>0?s+' s':'Time! ✓';if(s<=0){clearInterval(t);b.disabled=false}},1000)};"""
XJS = "window.WHY=" + json.dumps(WHY, ensure_ascii=False) + ";" + CSS + COUNTER + T45
VOC = [("On the call", ["Thanks for taking the time.", "Is now a good time?", "I’d just like to confirm …", "Let me read that back to you.", "…, is that right?", "Just to double-check, …", "Sorry, I think there may be a small mistake.", "In my notes it says …", "So, to sum up, …"]),
       ("In Slack", ["Quick confirmation of your order #…", "As agreed on our call today", "Payment terms: 30 days after the invoice date.", "Our T&Cs are attached 📎", "Thanks for your business!", "Don’t hesitate to message me here."]),
       ("Your words from Monday", [("miserable weather", "жахлива погода"), ("longer than I expected", "довше, ніж я думала"), ("recover", "відновитися"), ("approval", "схвалення"), ("hesitate", "вагатися"), ("a three-day trip", "триденна поїздка")])]
html = tagged({"rb1": "vocabulary", "rb2": "vocabulary", "fx": "grammar:Review 15.12", "wc": "vocabulary", "sl": "vocabulary", "vm": "reading"})(
    "4.5", "Confirming an order", "HOMEWORK",
    "Before Thursday: read-back phrases, your own sentences from Monday, a professional Slack confirmation and a 45-second voice message.",
    "BP B1 4.5 Confirming an order · Homework", CODE,
    [("1 Read-back", s1), ("2 Your sentences", s2), ("3 Slack", s3), ("4 Voice", s4)], K, VOC, extra_js=XJS)
open(os.path.join(OUTDIR, "hw.html"), "w").write(html)
print("ok", OUTDIR)
