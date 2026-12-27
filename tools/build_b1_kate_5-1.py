"""Kate · Business Partner B1 · 5.1 AI-powered products (lesson 31.12.2026). Course case U5: Clearline's new AI feature for Lynx Logistics.
Warm-up (New Year) · vocabulary of innovation · reading (original text) · describing a product (helps you / allows you to / by + -ing) · speaking: pitch to Mei + questions + 30-second update.
Usage: python3 build_b1_kate_5-1.py OUT.html [STUDENT_CODE]
"""
import sys, json
from bp_page import page, fb, sel, inp, ta, ctl, radios, SELF
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
K = {}; WHY = {}
RULE = lambda body: '<details class="rule"><summary>📘 Відкрий, подивись правило</summary><div>%s</div></details>' % body

# ---------- 1 Warm-up ----------
Q = ["It’s the last day of the year! What are your plans for tonight?", "What was the best thing that happened at work in 2026?",
     "Which new app or AI tool did you start using this year? Do you use it every day?", "What is one thing you want to learn or change in 2027?"]
s1 = ('<div class="bsec">Warm-up <span class="sub">Goodbye, 2026</span></div><p class="ins"><b class="x">1</b>Talk to your teacher. Answer in full sentences.</p>' +
      "".join('<div class="card" style="font-size:17px">%s</div>' % q for q in Q) +
      '<div class="gbox"><div class="gh">Useful language</div><p>This year I started using … · I use it to + verb … · It helps me + verb … · In 2027 I want to … · I’m going to …</p></div>')

# ---------- 2 Vocabulary ----------
V1 = [("innovative", "new and original, different from what was before"), ("user-friendly", "easy to use, even without training"),
      ("time-saving", "helps you do things faster"), ("reliable", "works well every time, you can trust it"), ("accurate", "correct, with no mistakes"),
      ("cutting-edge", "the most modern, using the newest technology"), ("automate", "make a program do a task instead of a person"), ("feature", "one function or part of a product")]
DEFS = sorted(d for _, d in V1)
rows = []
for i, (w, d) in enumerate(V1):
    k = "v1_%d" % (i + 1); K[k] = [d]
    rows.append('<div class="row"><span style="display:inline-block;width:150px;font-weight:500">%s</span>%s%s</div>' % (w, sel(k, DEFS, 420), fb(k)))
V2 = [("We’re going to %s the new feature in February.", "launch"), ("Our clients asked us to %s a feature for weekly reports.", "add"),
      ("The meeting assistant helps us %s two hours a week.", "save"), ("The new check can %s errors by 30%%.", "reduce"),
      ("The product must %s the needs of big logistics teams.", "meet"), ("AI can %s the accuracy of our checks.", "improve")]
rows2 = []
for i, (s, a) in enumerate(V2):
    k = "v2_%d" % (i + 1); K[k] = [a]
    rows2.append('<div class="row"><span class="w">%d</span>%s%s</div>' % (i + 1, s % inp(k, 100), fb(k)))
s2 = ('<div class="bsec">Vocabulary <span class="sub">Talking about innovation</span></div>'
      '<p class="ins"><b class="x">2</b><b>A</b> Match the words with their meanings.</p>' + "".join(rows) + ctl("v1") +
      '<p class="ins"><b>B</b> Complete the sentences with the verbs in the box.</p><div class="box">add · improve · launch · meet · reduce · save</div>' + "".join(rows2) + ctl("v2") +
      '<div class="gbox"><div class="gh">Collocations</div><p><b>launch</b> a product / a feature · <b>add</b> a feature · <b>save</b> time / money · <b>reduce</b> errors / costs · <b>meet</b> a need · <b>improve</b> accuracy / quality</p></div>' +
      '<p class="ins"><b>C</b> Speak. Think of a tool you use at work. Is it user-friendly? Reliable? Time-saving? Which feature do you use most?</p>')

# ---------- 3 Reading ----------
ART = ('<div class="art" style="columns:1;max-width:820px"><h3>Three AI features that changed small teams in 2026</h3><p class="sub2">A short review for team leads</p>'
       '<p class="sh"><span class="num">1</span>Meeting notes that write themselves</p><p>An AI assistant joins your video call, listens, and after the call it writes a short summary and a list of action points. Teams say it saves them about two hours a week. But people still need to check the action points: the assistant sometimes gives a task to the wrong person.</p>'
       '<p class="sh"><span class="num">2</span>A quality check before handover</p><p>This tool reads every task in Jira before it goes to the product team. It flags missing details, for example a task with no clear goal or no deadline, and suggests how to fix it. One logistics company says the tool reduced errors by 30% in the first month. Unlike a human reviewer, it works at night and at weekends.</p>'
       '<p class="sh"><span class="num">3</span>Instant translation in support chat</p><p>Customers write in their own language, and the support agent sees the message in English. The agent answers in English, and the customer gets the answer in their language. It is fast and reliable for simple questions. For complaints, most companies still want a human to read the original message.</p></div>')
TF = [("The meeting assistant writes a list of action points.", "T", "“a short summary and a list of action points”"),
      ("The meeting assistant is always right about who does each task.", "F", "“sometimes gives a task to the wrong person”"),
      ("The quality check reads tasks after the product team gets them.", "F", "“before it goes to the product team”"),
      ("The quality check helped a logistics company to reduce errors.", "T", "“reduced errors by 30% in the first month”"),
      ("The quality check costs €10 per user a month.", "NG", "the text says nothing about the price"),
      ("For complaints, companies usually trust only the AI translation.", "F", "“most companies still want a human to read the original message”")]
rows3 = []
for i, (s, a, w) in enumerate(TF):
    k = "r1_%d" % (i + 1); K[k] = [a]; WHY[k] = w
    rows3.append('<div class="tf"><span class="q">%d %s</span>%s%s</div>' % (i + 1, s, radios(k, [("T", "True"), ("F", "False"), ("NG", "Not given")]).replace('class="opt"', 'class="opt" style="display:inline;margin:0 8px"'), fb(k)))
FW = [("shows that there is a problem, marks it (part 2)", ["flags"]), ("makes something smaller or fewer (part 2)", ["reduced", "reduces", "reduce"]),
      ("you can trust it, it works every time (part 3)", ["reliable"]), ("happening at once, immediately (part 3)", ["instant"])]
rows4 = []
for i, (d, a) in enumerate(FW):
    k = "r2_%d" % (i + 1); K[k] = a
    rows4.append('<div class="row"><span class="w">%d</span><span style="display:inline-block;width:420px">%s</span>%s%s</div>' % (i + 1, d, inp(k, 130), fb(k)))
s3 = ('<div class="bsec">Reading <span class="sub">AI at work</span></div><p class="ins"><b class="x">3</b><b>A</b> Read the review. Which feature would be most useful for your team? Why?</p>' + ART +
      '<p class="ins"><b>B</b> True, False or Not given?</p>' + "".join(rows3) + ctl("r1", "chkRad") +
      '<p class="ins"><b>C</b> Find the words in the text.</p>' + "".join(rows4) + ctl("r2"))

# ---------- 4 Language ----------
G1 = [("Smart Check %s find risky tasks before the handover.", "helps you"), ("It %s see all the problems in one place.", "allows you to"),
      ("It %s checking every task automatically.", "saves time by"), ("It %s teams of 20 to 500 people.", "is designed for"),
      ("%s a human reviewer, it works 24/7.", "Unlike")]
OPTS = ["helps you", "allows you to", "saves time by", "is designed for", "Unlike"]
rows5 = []
for i, (s, a) in enumerate(G1):
    k = "g1_%d" % (i + 1); K[k] = [a]
    rows5.append('<div class="row"><span class="w">%d</span>%s%s</div>' % (i + 1, s % sel(k, OPTS, 160), fb(k)))
G2 = [("It helps your team %s faster.", ["work", "working"], "work", "help sb + verb (no -ing) — 🇺🇦 helps you <b>work</b> / helps you <b>to work</b>"),
      ("It allows managers %s every task.", ["to see", "see"], "to see", "allow sb <b>to</b> + verb — 🇺🇦 після allow потрібне <b>to</b>"),
      ("It saves time by %s each task automatically.", ["checking", "to check"], "checking", "by + <b>-ing</b> — 🇺🇦 після прийменника дієслово з -ing"),
      ("Smart Check is designed %s logistics teams.", ["for", "to"], "for", "designed <b>for</b> + people / teams"),
      ("We can %s it in February.", ["launch", "to launch"], "launch", "can + verb, no <i>to</i> — 🇺🇦 після can без to")]
rows6 = []
for i, (s, o, a, w) in enumerate(G2):
    k = "g2_%d" % (i + 1); K[k] = [a]; WHY[k] = w
    rows6.append('<div class="row"><span class="w">%d</span>%s%s</div>' % (i + 1, s % sel(k, o, 120), fb(k)))
s4 = ('<div class="bsec">Language <span class="sub">Describing a product</span></div>'
      '<p class="ins"><b class="x">4</b><b>A</b> Clearline is launching a new AI feature, <b>Smart Check</b>. Complete the description.</p>' + "".join(rows5) + ctl("g1") +
      '<p class="ins"><b>B</b> Choose the correct form.</p>' + "".join(rows6) + ctl("g2") +
      RULE('<p>It <b>helps</b> you <b>find</b> … (or helps you <b>to find</b>) · It <b>allows</b> you <b>to see</b> … · It <b>saves time by checking</b> … · It <b>is designed for</b> teams … · <b>Unlike</b> a human reviewer, it …</p>'
           '<p>🇺🇦 <b>allow</b> + to + дієслово; <b>by</b> + дієслово з <b>-ing</b>; після <b>can</b> — без to (can offer, can launch).</p>') +
      '<div class="gbox"><div class="gh">Phrase bank · presenting a product</div><div class="two">'
      '<p><b>Start</b><br>I’d like to tell you about our new feature, …<br>It’s designed for teams like yours.</p>'
      '<p><b>The problem</b><br>You told us that …<br>At the moment, your team has to …</p>'
      '<p><b>Features &amp; benefits</b><br>It helps you + verb …<br>It allows you to + verb …<br>It saves time by + -ing …<br>Unlike …, it …</p>'
      '<p><b>Example &amp; close</b><br>For example, …<br>What do you think?<br>Would you like to see a short demo?</p></div></div>')

# ---------- 5 Speaking ----------
CARD = ('<div class="ordf" style="border:1.5px solid #c8c9cb;border-radius:6px;max-width:680px;margin:10px 0"><div style="background:#eef0f2;padding:6px 12px;font-weight:600">CLEARLINE · New feature · launch 15 February</div>'
        '<table style="border-collapse:collapse;width:100%;font-size:15.5px">' + "".join('<tr><td style="border-top:1px solid #e3e3e3;padding:5px 12px;width:150px;color:#6d6e70">%s</td><td style="border-top:1px solid #e3e3e3;padding:5px 12px">%s</td></tr>' % r for r in [
            ("Name", "<b>Smart Check</b> (AI)"), ("What it does", "reads every task before the handover · flags missing details and risky tasks · gives a quality score 0–100 · suggests how to fix the task"),
            ("Where", "inside Jira and Slack · English, Polish, Ukrainian"), ("Test results", "pilot with 3 clients: 35% fewer tasks sent back by the product team"),
            ("Price", "free for Clearline Pro clients for 3 months, then €4 per seat per month"), ("Lynx", "120 seats now + 30 Warsaw seats in March · <span style=\"font-family:'Comic Sans MS',cursive;color:#1f4fa8\">✍ Mei said in the autumn: “a lot of our tasks come back because details are missing”</span>")]) +
        '</table></div>')
FOCUS = ('<div class="gbox" style="border-color:#c8c9cb;background:#fff"><div class="gh">🎯 This speaking task</div>'
         '<p><b>What we practise:</b> presenting a new product feature to a client: the problem, what it does, the benefits and an example, then answering the client’s questions.</p>'
         '<p><b>Why:</b> clients don’t buy features, they buy solutions to their problems. If you start from the client’s problem, a two-minute pitch is enough.</p>'
         '<p><b>You take away:</b> a four-step pitch (problem → feature → benefits → example) you can use for any product or idea at work.</p>'
         '<p><b>Outcomes:</b> I can describe an innovative product with helps you / allows you to / by + -ing · I can give a two-minute pitch to a client · I can answer questions or say “Let me check and come back to you” · I can give my manager a 30-second update.</p></div>')
CASE = ('<div class="case" style="border:2px dashed #e8894a;border-radius:8px;padding:10px 16px;margin:10px 0;background:#fffdfb"><div style="font-weight:600;color:#c4642a">📌 Course case · Clearline × Lynx Logistics</div>'
        '<p><b>You:</b> Kate, Team Lead, Quality &amp; Delivery at <b>Clearline</b>. <b>Your client:</b> Lynx Logistics (Gdańsk) · Mei Liang, Head of Operations.</p>'
        '<p style="font-size:14px;color:#6d6e70">U1 networking · U2 voicemail · U3 pilot project · U4 Lynx’s order confirmed ✓ · <b style="color:#c4642a">U5 New AI feature ← today</b> · U6 data security · U7 complaint · U8 renew the contract</p></div>')
s5 = ('<div class="bsec wr">SPEAKING</div>' + CASE + FOCUS +
      '<p class="ins"><b class="x">5</b><b>A</b> Prepare. Read the product card. Make notes for a two-minute pitch to Mei.</p>' + CARD +
      "".join('<p style="margin:8px 0 2px;font-weight:500">%s</p>%s' % (lab, ta(k, ph, 54)) for lab, k, ph in [
          ("1 The problem (Lynx)", "sp_1", "You told us that …"), ("2 The feature", "sp_2", "Smart Check reads … It flags …"),
          ("3 The benefits", "sp_3", "It helps your team … It saves time by … Unlike …"), ("4 An example", "sp_4", "For example, if a task has no deadline, …")]) +
      '<button class="btn l" onclick="model(\'m5a\')" style="margin-top:8px">Show model notes</button><div class="model" id="m5a">1 You told us that a lot of your tasks come back because details are missing.\n2 Smart Check reads every task before the handover. It flags missing details and risky tasks and gives a quality score from 0 to 100.\n3 It helps your team find problems early. It saves time by checking every task automatically. Unlike a human reviewer, it works 24/7. In our pilot, the product team sent back 35% fewer tasks.\n4 For example, if a task has no deadline, Smart Check flags it in Jira and suggests: “Add a due date.”</div>' +
      '<p class="ins"><b>B</b> The pitch. Your teacher is Mei. Call her and present Smart Check in about two minutes. Finish with a question.</p>'
      '<div class="ctl"><button class="btn" onclick="t45(this,120)">⏱ Start 2 min</button><span class="res"></span></div>' +
      '<p class="ins"><b>C</b> Mei’s questions. Answer them. If you don’t know, say <i>Let me check and come back to you.</i></p>'
      '<div class="card" style="font-size:16px">How accurate is it? · How much will it cost us? · When can we start? · Where is our data stored? · Can the Warsaw team use it too?</div>' +
      ta("sp_5", "Notes: what did Mei ask? What did you promise to check?", 60) +
      '<p class="ins"><b>D</b> Report back. Your teacher is Oleh, Head of Sales. Give a <b>30-second</b> update: how Mei reacted, what she asked, and the next step.</p>'
      '<div class="gbox"><div class="gh">Update in 3 parts</div><p>1 I presented Smart Check to Mei today. · She liked … / She was worried about …</p><p>2 She asked about … I said I’d check …</p><p>3 Next step: a demo on … · I’ll send … by …</p></div>'
      '<div class="ctl"><button class="btn" onclick="t45(this,30)">⏱ Start 30 s</button><span class="res"></span></div>'
      '<button class="btn l" onclick="model(\'m5d\')" style="margin-top:6px">Show a model update</button><div class="model" id="m5d">Quick update on Lynx. I presented Smart Check to Mei today. She liked it, because her team often gets tasks back with missing details. She asked about the price and where the data is stored. I told her it’s free for three months, and I’ll check the data question with our security team. Next step: a short demo for her team leads on 14 January, and I’ll send her the details by Friday.</div>' +
      '<div style="margin-top:20px">%s</div>' % (SELF % "How well can you present a new product feature to a client?"))
VOC = [("Innovation", ["innovative", "cutting-edge", "user-friendly", "time-saving", "reliable", "accurate", "automate", "feature", "flag", "instant"]),
       ("Collocations", ["launch a product", "add a feature", "save time", "reduce errors", "meet a need", "improve accuracy"]),
       ("Describing a product", ["It helps you + verb", "It allows you to + verb", "It saves time by + -ing", "It’s designed for …", "Unlike …, it …", "For example, …"])]
JS = ('const st=document.createElement("style");st.textContent="details.rule{margin:10px 0;border:1.5px dashed #e8894a;border-radius:6px;background:#fffaf6;max-width:860px}details.rule summary{cursor:pointer;padding:6px 12px;color:#c4642a;font-weight:500}details.rule div{padding:2px 14px 8px}details.rule p{margin:5px 0}";document.head.appendChild(st);'
      'window.WHY=%s;' % json.dumps(WHY, ensure_ascii=False) +
      r"""window.t45=function(b,n){let s=n||45;const r=b.nextElementSibling;b.disabled=true;r.textContent=s+' s';const t=setInterval(()=>{s--;r.textContent=s>0?s+' s':'Time! ✓';if(s<=0){clearInterval(t);b.disabled=false}},1000)};""")
html = page("5.1", "AI-powered products", "LESSON · 31 DEC", "Learners can describe an innovative product and present a new feature to a client.",
            "BP B1 5.1 AI-powered products (31 Dec)", CODE, [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5)], K, VOC, extra_js=JS)
open(OUT, "w").write(html)
print("ok", len(K), "keys")
