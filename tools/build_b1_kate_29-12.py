"""Kate · Business Partner B1 · 4.5 part 2 (lesson 29.12.2026): after-holidays warm-up (past forms, prepositions from 17.12),
recap of the Slack confirmation, Task 3C (1:1: correct a partner's message), then speaking 4A–4E (read-back call, Slack confirmation, 45-second update).
Usage: python3 build_b1_kate_29-12.py OUT.html [STUDENT_CODE]
"""
import sys
from bp_page import page, fb, sel, inp, ta, ctl, SELF
from b1_4_5_speak import speaking, CASES
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
K = {}; WHY = {}
RULE = lambda body: '<details class="rule"><summary>📘 Відкрий, подивись правило</summary><div>%s</div></details>' % body

# ---------- 1 Warm-up ----------
Q1 = ["How were your holidays? Did you have a good rest?", "Did you go to Bucharest? What was the best part of the trip?",
      "What did you do on New Year’s Eve last year, and what are your plans for this one?", "What is the first thing you need to do at work after the holidays?"]
A1 = [("My friend %s me a funny story about a gas station.", "tell", ["told"]),
      ("The cashier closed her eyes and %s asleep.", "fall", ["fell"]),
      ("My friend %s her coffee only ten minutes later.", "get", ["got"]),
      ("She %s for the coffee, so she was not happy.", "pay", ["paid"]),
      ("Before Christmas I %s my roots done.", "have", ["had"]),
      ("We %s three days in Bucharest.", "spend", ["spent"]),
      ("I %s a lot of photos at the Christmas fair.", "take", ["took"]),
      ("We %s home late and I was really tired.", "come", ["came"])]
rows = []
for i, (s, v, a) in enumerate(A1):
    k = "a1_%d" % (i + 1); K[k] = a
    rows.append('<div class="row"><span class="w">%d</span>%s%s</div>' % (i + 1, s % (inp(k, 110, v)), fb(k)))
A2 = [("I always drink coffee %s the morning.", ["in"], "in the morning / вранці — завжди <b>in</b>"),
      ("Next summer we want to go %s vacation to Italy.", ["on"], "go <b>on</b> vacation / holiday — їхати у відпустку"),
      ("On the way, my friend went %s a gas station.", ["to"], "go <b>to</b> a place — рух кудись"),
      ("Many cafés in Bulgaria close %s 25 December.", ["on"], "<b>on</b> + date / day — on 25 December, on Monday"),
      ("A lot of people stay %s home during the holidays.", ["at"], "stay <b>at</b> home — без the"),
      ("I’ll send the confirmation %s Friday.", ["by"], "<b>by</b> Friday = not later than Friday / не пізніше п’ятниці")]
rows2 = []
for i, (s, a, w) in enumerate(A2):
    k = "a2_%d" % (i + 1); K[k] = a; WHY[k] = w
    rows2.append('<div class="row"><span class="w">%d</span>%s%s</div>' % (i + 1, s % sel(k, ["in", "on", "at", "to", "by"], 70), fb(k)))
s1 = ('<div class="bsec">Warm-up <span class="sub">After the holidays</span></div>'
      '<p class="ins"><b class="x">1</b><b>A</b> Talk to your teacher. Answer in full sentences.</p>' +
      "".join('<div class="card" style="font-size:17px">%s</div>' % q for q in Q1) +
      '<p class="ins"><b>B</b> Your stories from 17 December. Put the verb in the past.</p>' + "".join(rows) + ctl("a1") +
      RULE('<p><b>Past Simple</b> = finished actions in the past (yesterday, last week, in December).</p>'
           '<p>Regular: <b>-ed</b> — wait → waited, close → closed. Irregular verbs have their own form — learn them as a set:</p>'
           '<p>tell → <b>told</b> · fall asleep → <b>fell</b> asleep · get → <b>got</b> · pay → <b>paid</b> · have → <b>had</b> · spend → <b>spent</b> · take → <b>took</b> · come → <b>came</b> · go → <b>went</b> · buy → <b>bought</b></p>'
           '<p>🇺🇦 Минулий час: правильні дієслова + <b>-ed</b>, неправильні — окрема форма (told, fell, got…). Не «sleeped», а <b>fell asleep</b>.</p>') +
      '<p class="ins"><b>C</b> Choose the right preposition.</p>' + "".join(rows2) + ctl("a2") +
      RULE('<p><b>in</b> the morning / afternoon / evening · <b>at</b> night · <b>on</b> + day or date (on Monday, on 25 December)</p>'
           '<p>go <b>on</b> vacation / holiday · go <b>to</b> a place · stay <b>at</b> home · <b>by</b> Friday = не пізніше п’ятниці</p>'
           '<p>🇺🇦 «Вранці» — <b>in</b> the morning (не at). «У відпустку» — <b>on</b> vacation (не to vacation).</p>'))

# ---------- 2 Recap ----------
HALVES = [("Quick confirmation", "of your order #WT3488"), ("As agreed", "at our meeting last week:"), ("Payment terms:", "30 days after the invoice date."),
          ("Our T&Cs", "are attached 📎"), ("Thanks", "for your business!"), ("If anything is unclear,", "don’t hesitate to message me here."),
          ("We look forward", "to supplying you again."), ("Best", "regards,")]
ENDS = sorted(h[1] for h in HALVES)
rows3 = []
for i, (a, b) in enumerate(HALVES):
    k = "b1_%d" % (i + 1); K[k] = [b]
    rows3.append('<div class="row"><span style="display:inline-block;width:210px">%s</span>%s%s</div>' % (a, sel(k, ENDS, 330), fb(k)))
B2 = [("We look forward %s working with you.", ["to"], "look forward <b>to</b> + -ing"), ("Thank you %s your order.", ["for"], "thank sb <b>for</b> sth"),
      ("Lynx will pay %s the seats once a year.", ["for"], "pay <b>for</b> sth"), ("We deliver %s your warehouse every Monday.", ["to"], "deliver <b>to</b> a place"),
      ("I’ll write %s Mei today.", ["to"], "write <b>to</b> sb"), ("We agreed %s a 10%% discount.", ["on"], "agree <b>on</b> a price / discount")]
rows4 = []
for i, (s, a, w) in enumerate(B2):
    k = "b2_%d" % (i + 1); K[k] = a; WHY[k] = w
    rows4.append('<div class="row"><span class="w">%d</span>%s%s</div>' % (i + 1, s % inp(k, 60), fb(k)))
s2 = ('<div class="bsec">Recap <span class="sub">The Slack confirmation (15 December)</span></div>'
      '<p class="ins"><b class="x">2</b><b>A</b> Do you remember Anna’s and your message to Ms Liang? Match the beginnings and the endings.</p>' + "".join(rows3) + ctl("b1") +
      '<p class="ins"><b>B</b> Verbs + prepositions. Write one word in each gap.</p>' + "".join(rows4) + ctl("b2") +
      RULE('<p>write <b>to</b> sb · talk <b>about</b> sth · pay <b>for</b> sth · deliver <b>to</b> a place · thank sb <b>for</b> sth · agree <b>on</b> sth · look forward <b>to</b> + <b>-ing</b></p>'
           '<p>🇺🇦 Після <b>look forward to</b> — дієслово з <b>-ing</b>: We look forward to <b>working</b> / <b>supplying</b> (не to work).</p>'))

# ---------- 3 Task 3C (1:1) ----------
C1 = [("Thank you for your order, we received it at the morning.", ["Thank you for your order, we received it in the morning", "Thank you for your order, we received it this morning", "Thanks for your order, we received it this morning", "Thanks for your order, we received it in the morning"],
       "in the morning (не at) · or <i>this morning</i> — 🇺🇦 вранці = in the morning / сьогодні вранці = this morning"),
      ("Delivery on 5 May to warehouse in Felton Business Park.", ["Delivery on 5 May to your warehouse in Felton Business Park", "Delivery on 5 May to the warehouse in Felton Business Park"],
       "a singular noun needs <i>a / the / your</i> — 🇺🇦 іменник в однині не стоїть сам: your warehouse"),
      ("Ms Liang need the invoice by Friday.", ["Ms Liang needs the invoice by Friday"], "he / she / it + <b>-s</b> — 🇺🇦 після she / Ms Liang дієслово з -s: needs"),
      ("The printers coming on 5 May.", ["The printers are coming on 5 May", "The printers will come on 5 May", "The printers will arrive on 5 May", "The printers are arriving on 5 May"],
       "Present Continuous needs <b>am / is / are</b> — 🇺🇦 без are речення не має дієслова: are coming"),
      ("We can to offer an 8% discount for orders over 80 units.", ["We can offer an 8% discount for orders over 80 units"], "after <i>can</i> — no <i>to</i> — 🇺🇦 після can дієслово без to: can offer"),
      ("We look forward to supply you again.", ["We look forward to supplying you again"], "look forward to + <b>-ing</b> — 🇺🇦 після look forward to — дієслово з -ing"),
      ("If anything unclear, ping me lol.", ["If anything is unclear, don't hesitate to message me here", "If anything is unclear, don't hesitate to message me", "If anything is unclear, please message me here", "If anything is unclear, please message me"],
       "the sentence needs a verb (<i>is</i>), and <i>ping me lol</i> is too informal for a client — 🇺🇦 бракує is, а «lol» — сленг для клієнта")]
rows5 = []
for i, (bad, good, why) in enumerate(C1):
    k = "c1_%d" % (i + 1); K[k] = good
    rows5.append('<div class="row"><span class="w">%d</span><s style="color:#b03a2e">%s</s><br><span class="hint">❓ %s</span><br>%s%s</div>' % (i + 1, bad, why, inp(k, 620, "Write the correct sentence"), fb(k)))
s3 = ('<div class="bsec wr">TASK</div>'
      '<p class="ins"><b class="x">3</b><b>C</b> Exchange messages with your partner. Your partner wrote this message to Ms Liang too, but there are seven mistakes. Write each sentence correctly. The note under each line shows why it is wrong.</p>' +
      "".join(rows5) + ctl("c1") +
      '<p class="ins">Now compare. Which phrases from Exercise 2 (Greeting, Opening, Details, Payment terms, Enclosures, Ending, Closing) did you use in your message on 15 December? Did your partner use different language?</p>' +
      ta("c2", "I used … My partner used … Different language: …", 70))

# ---------- 4 Speaking ----------
u4, K4, JS4 = speaking("kate")
u4 = u4.replace("Listen to how a read-back call starts.", "Read how a read-back call starts.")
K.update(K4)
VOC = [("After the holidays", ["told", "fell asleep", "got", "paid", "spent", "took", "in the morning", "go on vacation", "stay at home", "by Friday"]),
       ("Chat phrases", ["Quick confirmation of your order …", "As agreed …", "Our T&Cs are attached.", "Thanks for your business!", "Don’t hesitate to message me here.", "We look forward to + -ing"]),
       ("On the call", ["Is now a good time?", "Let me read that back to you.", "…, is that right?", "Just to double-check, …", "Sorry, I think there may be a small mistake.", "In my notes it says …", "Let me check and come back to you.", "So, to sum up, …"])]
CSS = ('const st=document.createElement("style");st.textContent="details.rule{margin:10px 0;border:1.5px dashed #e8894a;border-radius:6px;background:#fffaf6;max-width:860px}details.rule summary{cursor:pointer;padding:6px 12px;color:#c4642a;font-weight:500}details.rule div{padding:2px 14px 8px}details.rule p{margin:5px 0}'
       '.chat{border:1px solid #ddd;border-radius:8px;padding:12px 16px;max-width:760px;background:#fff;line-height:1.6}.chat .ch{color:#8a8b8d;font-size:13px;margin-bottom:6px}.chk2 span{display:inline-block;background:#f3f4f5;border-radius:14px;padding:3px 10px;margin:3px;font-size:14.5px}.chk2 span.on{background:#d9f2e2;color:#1e6b3d}";document.head.appendChild(st);'
       'window.WHY=%s;') % __import__("json").dumps(WHY, ensure_ascii=False)
from build_b1_4_5_counter import counter_js
html = page("4.5", "Confirming an order · part 2", "LESSON · 29 DEC", "Learners can confirm order details with a client on a call, correct a wrong detail politely and write a Slack confirmation.",
            "BP B1 4.5 Confirming an order · Part 2 (29 Dec)", CODE, [("1", s1), ("2", s2), ("3", s3), ("4", u4)], K, VOC,
            extra_js=CSS + counter_js("u4d", 60, 100, CASES["kate"]["pats"]) + JS4)
open(OUT, "w").write(html)
print("ok", len(K), "keys")
