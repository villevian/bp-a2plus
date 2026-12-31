"""Kate · Business Partner B1 · 4.5 part 2 (lesson 31.12.2026): after-holidays warm-up (past forms, prepositions from 17.12),
recap of the Slack confirmation, Task 3C (1:1: correct a partner's message), then speaking 4A–4E (read-back call, Slack confirmation, 45-second update).
Usage: python3 build_b1_kate_29-12.py OUT.html [STUDENT_CODE]
"""
import sys
from bp_page import page, fb, sel, inp, ta, ctl, SELF
from b1_4_5_speak import speaking, CASES
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
K = {}; WHY = {}
RULE = lambda body: '<details class="rule"><summary>📘 Відкрий, подивись правило</summary><div>%s</div></details>' % body

# ---------- 1 Warm-up (31.12: her sentences from the free talk on 29.12) ----------
Q1 = ["It’s the last day of 2026! What are your plans for tonight?", "On Tuesday you told me about your trip to Romania. Tell it again in one minute: where did you go, how long did you stay, what was the best part?",
      "Why do you think Romania is better for tourists than Varna? Give two reasons.", "What is the first thing you need to do at work in January?"]
B1 = [("Romania more beautiful and cheaper.", "Romania is more beautiful and cheaper.", "is", "a sentence needs a verb: Romania <b>is</b> … — 🇺🇦 без is у реченні немає дієслова"),
      ("You should check how it costs.", "You should check how much it costs.", "how much", "price = <b>how much</b> it costs — 🇺🇦 ціна = how much, не how"),
      ("They started use euro.", "They started using the euro.", "using", "start + <b>-ing</b>; the euro — 🇺🇦 після start дієслово з -ing"),
      ("I said you it’s the most beautiful market.", "I told you it’s the most beautiful market.", "told", "<b>tell</b> sb (told you), <b>say</b> sth (said that) — 🇺🇦 «сказала тобі» = told you"),
      ("Santa Claus flied twice a day.", "Santa Claus flew twice a day.", "flew", "fly → <b>flew</b> → flown — 🇺🇦 неправильне дієслово"),
      ("The Dursleys not the worst people.", "The Dursleys aren’t the worst people.", "aren’t", "plural + <b>are / aren’t</b> — 🇺🇦 після they / the Dursleys потрібне are"),
      ("She is a person who jealous her sister.", "She is a person who is jealous of her sister.", "is … of", "who <b>is</b> jealous <b>of</b> sb — 🇺🇦 jealous of + кого"),
      ("Bulgarian local food not tasty.", "Bulgarian local food isn’t tasty.", "isn’t", "it + <b>is / isn’t</b> — 🇺🇦 знову бракує дієслова is")]
rows = []
for i, (bad, good, w, why) in enumerate(B1):
    k = "a1_%d" % (i + 1); K[k] = ["B"]; WHY[k] = why
    rows.append('<div class="tf"><span class="q"><b>%d</b> &nbsp;A) %s<br>&nbsp;&nbsp;&nbsp;&nbsp;B) %s</span>%s%s</div>' % (i + 1, bad, good,
                ''.join('<label class="opt" style="display:inline;margin:0 8px"><input type="radio" name="%s" data-k="%s" value="%s"> %s</label>' % (k, k, v, v) for v in ("A", "B")), fb(k)))
s1 = ('<div class="bsec">Warm-up <span class="sub">Goodbye, 2026</span></div>'
      '<p class="ins"><b class="x">1</b><b>A</b> Talk to your teacher. Answer in full sentences.</p>' +
      "".join('<div class="card" style="font-size:17px">%s</div>' % q for q in Q1) +
      '<p class="ins"><b>B</b> These are your sentences from Tuesday. Which one is correct, A or B? Then say it aloud.</p>' + "".join(rows) + ctl("a1", "chkRad") +
      RULE('<p><b>The verb “be” is never missing in English:</b> Romania <b>is</b> beautiful · the food <b>isn’t</b> tasty · they <b>aren’t</b> the worst · a person who <b>is</b> jealous <b>of</b> her sister</p>'
           '<p>how <b>much</b> it costs · start <b>using</b> · I <b>told</b> you · fly → <b>flew</b></p>'
           '<p>🇺🇦 В українській «Румунія красивіша» можна без дієслова, в англійській — ні: Romania <b>is</b> more beautiful. Це твій головний фокус.</p>'))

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
    rows5.append('<div class="row"><span class="w">%d</span><s style="color:#b03a2e">%s</s>%s<br>%s%s</div>' % (i + 1, bad, ('<br><span class="hint">❓ %s</span>' % why) if __import__("os").environ.get("TB_HINTS") == "1" else "", inp(k, 620, "Write the correct sentence"), fb(k)))
s3 = ('<div class="bsec wr">TASK</div>'
      '<p class="ins"><b class="x">3</b><b>C</b> Exchange messages with your partner. Your partner wrote this message to Ms Liang too, but there are seven mistakes. Find the mistake in each sentence and write it correctly.</p>' +
      "".join(rows5) + ctl("c1") +
      '<p class="ins">Now compare. Which phrases from Exercise 2 (Greeting, Opening, Details, Payment terms, Enclosures, Ending, Closing) did you use in your message on 15 December? Did your partner use different language?</p>' +
      ta("c2", "I used … My partner used … Different language: …", 70))

# ---------- 4 Speaking ----------
u4, K4, JS4 = speaking("kate")
u4 = u4.replace("Listen to how a read-back call starts.", "Read how a read-back call starts.")
K.update(K4)
VOC = [("From Tuesday", ["Romania is more beautiful", "how much it costs", "start using", "I told you", "flew", "who is jealous of", "isn’t / aren’t"]),
       ("Chat phrases", ["Quick confirmation of your order …", "As agreed …", "Our T&Cs are attached.", "Thanks for your business!", "Don’t hesitate to message me here.", "We look forward to + -ing"]),
       ("On the call", ["Is now a good time?", "Let me read that back to you.", "…, is that right?", "Just to double-check, …", "Sorry, I think there may be a small mistake.", "In my notes it says …", "Let me check and come back to you.", "So, to sum up, …"])]
CSS = ('const st=document.createElement("style");st.textContent="details.rule{margin:10px 0;border:1.5px dashed #e8894a;border-radius:6px;background:#fffaf6;max-width:860px}details.rule summary{cursor:pointer;padding:6px 12px;color:#c4642a;font-weight:500}details.rule div{padding:2px 14px 8px}details.rule p{margin:5px 0}'
       '.chat{border:1px solid #ddd;border-radius:8px;padding:12px 16px;max-width:760px;background:#fff;line-height:1.6}.chat .ch{color:#8a8b8d;font-size:13px;margin-bottom:6px}.chk2 span{display:inline-block;background:#f3f4f5;border-radius:14px;padding:3px 10px;margin:3px;font-size:14.5px}.chk2 span.on{background:#d9f2e2;color:#1e6b3d}";document.head.appendChild(st);'
       'window.WHY=%s;(function(){function go(){const h=(location.hash||"").slice(1);const b=h&&document.querySelector(\'nav button[data-s="\'+h+\'"]\');if(b)b.click()}addEventListener("hashchange",go);setTimeout(go,50)})();') % __import__("json").dumps(WHY, ensure_ascii=False)
from build_b1_4_5_counter import counter_js
from kate_cards_31 import section as _cards
s5 = _cards()
html = page("4.5", "Confirming an order · part 2", "LESSON · 31 DEC", "Learners can confirm order details with a client on a call, correct a wrong detail politely and write a Slack confirmation.",
            "BP B1 4.5 Confirming an order · Part 2 (31 Dec)", CODE, [("1", s1), ("2", s2), ("3", s3), ("4", u4), ("5", s5)], K, VOC,
            extra_js=CSS + counter_js("u4d", 60, 100, CASES["kate"]["pats"]) + JS4)
open(OUT, "w").write(html)
print("ok", len(K), "keys")
