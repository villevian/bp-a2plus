# -*- coding: utf-8 -*-
"""Teacher's script for the B1 4.5 speaking ending (Kate's course case Clearline x Lynx Logistics).
Usage: python3 build_b1_teacher_4-5.py OUT_HTML"""
import sys, os
HEAD = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "teacher_head_4-5.html")).read().replace('lang="uk"','lang="en"')
def sit(n, title, setting, goals, script, ph, extra=""):
    return ('<div class="sit"><h2><span>%s</span>%s</h2><p class="set">%s</p><p class="g"><b>Kate’s goals:</b> %s</p>'
            '<div class="scr"><div class="h">🎭 Your script</div><ol>%s</ol></div><p class="ph"><b>Target phrases:</b> %s</p>%s</div>') % (n, title, setting, goals, "".join("<li>%s</li>" % s for s in script), ph, extra)
body = ('<body><header><div class="n">4.5</div><h1>Speaking — teacher’s script</h1><div class="tag">TEACHER</div></header>'
 '<div class="wrap"><p><a href="lesson.html">← Kate’s page (4.5, section 4)</a> · step letters match her page</p>'
 '<div class="rules"><b>Course case (through the whole course)</b><ul>'
 '<li><b>Clearline</b> is a Kyiv SaaS company; its tool checks tasks before they go to the product team. Kate is Team Lead, Quality &amp; Delivery.</li>'
 '<li>Client for the whole course: <b>Lynx Logistics</b> (Gdańsk), <b>Mei Liang</b>, Head of Operations. Kate’s manager in the case: <b>Oleh</b>, Head of Sales.</li>'
 '<li>U1 meeting at a networking event · U2 the sector, voicemail · U3 pilot, updates · <b>U4 entering the Polish market, 4.5 confirming the order</b> · U5 AI feature · U6 data security · U7 complaint after an outage · U8 report and contract renewal.</li></ul></div>'
 '<div class="rules" style="margin-top:12px"><b>How to run it (≈20 min)</b><ul>'
 '<li><b>4A (2 min)</b> Kate reads the CRM record and ticks the 7 details. Ask: <i>What could go wrong between the call and the invoice?</i></li>'
 '<li><b>4B (4 min)</b> Gapped dialogue, Check. Read it aloud together, then she covers the text and opens the call herself.</li>'
 '<li><b>4C (6–8 min)</b> You are Mei. Kate calls and leads. You make 2 mistakes and 1 request (below). Don’t prompt: wait for her to notice.</li>'
 '<li><b>4D (5 min)</b> Kate writes the Slack message with the details you agreed. The counter on her page shows what’s missing.</li>'
 '<li><b>4E (2 min)</b> You are Oleh. 45 seconds, timer on her page. The last word of the lesson is her spoken update.</li></ul></div>'
 + sit("C", "The call · you are Mei Liang",
       "You are Mei, Head of Operations at Lynx Logistics. Friendly but in a hurry: another meeting in 10 minutes. You speak briefly and mix up some numbers.",
       "confirm the 7 details · notice your 2 mistakes and correct them politely · respond to your request · close the call.",
       ["Hi Kate! Yes, I have ten minutes. Go ahead.",
        "<b>Mistake 1 (seats):</b> when she reads back 120 seats: <i>“Hmm, 150, right? We’re adding the Warsaw team.”</i> → expect: <i>Sorry, I think there may be a small mistake. In my notes it says 120…</i> If she offers to add Warsaw now, ask: <i>“How much more is that?”</i> Then agree: 120 now, 30 seats for Warsaw in March, and she’ll send a separate quote.",
        "<b>Mistake 2 (discount):</b> <i>“And the discount was 15%, I think?”</i> → expect: <i>Actually, we agreed on 10% on our call on 9 December.</i> Then agree: <i>“Ah, yes, you’re right. 10% for annual payment.”</i>",
        "<b>Request:</b> <i>“The training on 15 January is difficult for us. Can we do 13 and 14?”</i> → expect: <i>Let me check and come back to you.</i> (Her page says after the call: the trainer Iryna can do 13 and 14.)",
        "Confirm the rest: €18 per seat, start 12 January, invoice 5 January, 30 days, T&amp;Cs + DPA. If she skips something, ask at the end: <i>“And what about the documents?”</i>",
        "Close: <i>“Great, thanks Kate. Send me everything in Slack, please.”</i> → expect: <i>So, to sum up… I’ll send you a quick confirmation in our Slack channel today.</i>"],
       "Is now a good time? · Let me read that back to you · …, is that right? · Just to double-check · Sorry, I think there may be a small mistake · In my notes it says … · Let me check and come back to you · So, to sum up",
       '<p class="g"><b>Debrief after the call (1 min):</b> did all 7 details come up · did she catch both mistakes · did it sound polite, not “you are wrong” · note 2–3 of her English mistakes for feedback.</p>')
 + sit("E", "Report back · you are Oleh, Head of Sales",
       "A short Slack huddle. You’re busy and listen for 45 seconds. After the update, ask one follow-up question.",
       "in 45 seconds: what was ordered (figures) · what changed on the call · next steps.",
       ["Hi Kate, quick update on Lynx? I’ve got a minute.",
        "After her update, one question of your choice: <i>“So what’s the total for this year?”</i> / <i>“When will Warsaw join?”</i> / <i>“Did they sign the DPA?”</i>",
        "If she goes over 45 seconds, interrupt: <i>“Sorry, Kate, in one sentence: what’s the next step?”</i>"],
       "Quick update on … · They’ve confirmed … · There was a mix-up about …, but we sorted it out · Next steps: I’ve sent … / I’ll send … by …")
 + '<div class="sit"><h2><span>✓</span>Outcomes for Kate</h2><p class="set">Can confirm order details on a call with checking phrases · can notice and politely correct a wrong detail · can write a clear 60–100-word Slack confirmation · can give a manager a 45-second update.</p>'
 '<p class="g"><b>Homework (optional):</b> a Slack confirmation of a real agreement from her own work (a meeting, a deadline, a task handover) using the same template.</p></div>'
 '</div></body></html>')
open(sys.argv[1], "w").write(HEAD + body)
print("ok")
