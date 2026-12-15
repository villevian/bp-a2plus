# -*- coding: utf-8 -*-
"""Speaking ending for B1 4.5 (Updated): call the client to confirm the order, write the Slack confirmation, report to your manager.
CASES: 'kate' = course through-line Clearline x Lynx Logistics; 'book' = the coursebook's Gadget Office Supplies x Lynx Logistics."""
from bp_page import sel, inp, ta, ctl, fb, SELF

CASES = {
 "kate": dict(
  banner=('<div class="case"><div class="ch2">📌 Course case · Clearline × Lynx Logistics</div>'
          '<p><b>You:</b> Kate, Team Lead, Quality &amp; Delivery at <b>Clearline</b> — a Kyiv SaaS company. Our product checks tasks before a team hands them over to the product team.<br>'
          '<b>Your client:</b> <b>Lynx Logistics</b> (Gdańsk, Poland) · <b>Mei Liang</b>, Head of Operations.</p>'
          '<div class="road"><span>U1 Meet Mei at a networking event</span><span>U2 Explain our sector · voicemail</span><span>U3 Pilot project · updates</span>'
          '<span class="now">U4 Going global · <b>confirm Lynx’s order</b></span><span>U5 New AI feature</span><span>U6 Data security</span><span>U7 Complaint after an outage</span><span>U8 Report · renew the contract</span></div></div>'),
  rec=('<div class="ordf"><div class="oh">CLEARLINE CRM · Deal #CL-2412 · Lynx Logistics</div><table>'
       '<tr><td>Contact</td><td>Mei Liang, Head of Operations</td></tr>'
       '<tr><td>Product</td><td><b>Clearline Pro</b> · annual plan</td></tr>'
       '<tr><td>Seats</td><td><b>120</b> users</td></tr>'
       '<tr><td>Price</td><td><b>€18</b> per seat per month</td></tr>'
       '<tr><td>Discount</td><td><b>10%</b> for annual payment <span class="hw">✍ agreed on the demo call, 9 Dec</span></td></tr>'
       '<tr><td>Total</td><td>120 × €18 × 12 = €25,920 − 10% = <b>€23,328 / year</b></td></tr>'
       '<tr><td>Start date</td><td><b>12 January</b></td></tr>'
       '<tr><td>Onboarding</td><td>2 live online training sessions for Lynx team leads · 13 and 15 January</td></tr>'
       '<tr><td>Payment</td><td>invoice on 5 January · 30 days after the invoice date</td></tr>'
       '<tr><td>Documents</td><td>T&amp;Cs + DPA (data processing agreement)</td></tr>'
       '<tr><td>Notes</td><td><span class="hw">✍ Mei asked about adding the Warsaw team (30 people) later · call her before I send the confirmation!</span></td></tr></table></div>'),
  details=["number of seats", "price per seat", "discount", "start date", "onboarding dates", "payment terms", "documents (T&amp;Cs, DPA)"],
  dlg=[("Kate", "Hi Mei, thanks for taking the time. Is now a good time?"), ("Mei", "Sure, go ahead."),
       ("Kate", "I’d just like to %s the details of your order before I send the confirmation. So, %s: Clearline Pro, the annual plan for 120 seats, %s"),
       ("Mei", "Yes, that’s right. And we start on 5 January, yes?"),
       ("Kate", "%s In my notes it says 12 January. The invoice goes out on 5 January."),
       ("Mei", "Ah, I see. 12 January is fine."), ("Kate", "Great. %s, the price is €18 per seat per month, with 10%% off for annual payment."),
       ("Mei", "Correct."), ("Kate", "Perfect. %s: 120 seats, start on 12 January, payment 30 days after the invoice. I’ll send you a quick confirmation in our Slack channel today.")],
  call_goals="confirm all 7 details · notice the 2 details Mei gets wrong and correct them politely · answer her extra question · close the call",
  after=('After the call: Mei agreed to <b>120 seats</b> now; the Warsaw team (30 seats) can join in March — you promised to send a separate quote. '
         'The discount stays <b>10%</b>. Mei asked to move the second training session; your trainer Iryna can do <b>13 and 14 January</b>.'),
  chan="# clearline-lynx · Slack Connect",
  slack_ph="Hi Mei 👋 Quick confirmation of your order #CL-2412 …",
  model=('Hi Mei 👋\nQuick confirmation of your order #CL-2412, as agreed on our call today:\n• Clearline Pro, annual plan, <b>120 seats</b> at €18/seat/month\n'
         '• 10% discount for annual payment → <b>€23,328/year</b>\n• start date: <b>12 January</b>\n• 2 live onboarding sessions for your team leads: <b>13 and 14 January</b>\n'
         'Payment terms: invoice on 5 January, 30 days. Our T&amp;Cs and the DPA are attached 📎 I’ll send a separate quote for the 30 Warsaw seats in the thread.\n'
         'Thanks for your business! Don’t hesitate to message me here.\nBest regards,\nKate'),
  pats='[["Greeting",["hi mei","hi ms liang","hello mei"]],["Opening",["confirm","confirmation"]],["Seats",["120"]],["Price & discount",["18","10%","discount"]],["Start & onboarding",["12 jan","onboarding","training","session"]],["Payment terms",["invoice","30 days","payment"]],["Attachments",["attached","thread","dpa"]],["Ending",["thanks for","thank you for","hesitate","look forward"]]]',
  boss="Oleh, Head of Sales at Clearline", boss_short="Oleh",
  update_model=('Quick update on Lynx Logistics. Mei has confirmed the order: Clearline Pro, 120 seats, €18 a seat with a 10% discount, so about €23,000 a year. '
                'There was a mix-up about the number of seats and the discount, but we sorted it out: 120 seats now, and the Warsaw team, 30 more seats, in March. '
                'We start on 12 January, onboarding is on 13 and 14 January. Next steps: I’ve sent the confirmation in Slack, and I’ll send the quote for Warsaw by Friday.'),
 ),
 "book": dict(
  banner='',
  rec=('<div class="ordf"><div class="oh">ORDER FORM · Gadget Office Supplies · #WT3488</div><table>'
       '<tr><td>Customer</td><td>Ms Mei Liang, Purchasing Manager, Lynx Logistics</td></tr><tr><td>Product</td><td><b>100</b> × PR765 printers</td></tr>'
       '<tr><td>Unit price</td><td><b>€230</b></td></tr><tr><td>Discount</td><td><b>8%</b> for orders over 80 units</td></tr>'
       '<tr><td>Delivery</td><td><b>5 May</b> · warehouse, Felton Business Park</td></tr><tr><td>Payment</td><td>30 days after the date of the invoice</td></tr>'
       '<tr><td>Documents</td><td>terms &amp; conditions</td></tr></table></div>'),
  details=["quantity", "unit price", "discount", "delivery date", "delivery place", "payment terms", "documents"],
  dlg=[("You", "Hi Ms Liang, thanks for taking the time. Is now a good time?"), ("Mei", "Sure, go ahead."),
       ("You", "I’d just like to %s the details of your order before I send the confirmation. So, %s: 100 PR765 printers, %s"),
       ("Mei", "Yes. And you deliver to our head office, yes?"),
       ("You", "%s In my notes it says your warehouse in Felton Business Park."),
       ("Mei", "Oh yes, the warehouse is right."), ("You", "Great. %s, the unit price is €230, with an 8%% discount."),
       ("Mei", "Correct."), ("You", "Perfect. %s: 100 printers, delivery on 5 May to your warehouse, payment 30 days after the invoice. I’ll send you a quick confirmation in our Slack channel today.")],
  call_goals="confirm all the details · notice the 2 details the client gets wrong and correct them politely · close the call",
  after='After the call: everything on the order form is confirmed. The client asked for the invoice in the Slack thread.',
  chan="# gadget-x-lynx-logistics · Slack Connect", slack_ph="Hi Ms Liang 👋 Just confirming …",
  model=('Hi Ms Liang 👋\nJust confirming your order #WT3488, as agreed on our call today:\n• 100 × PR765 printers at €230/unit, 8% discount\n• delivery on 5 May to your warehouse in Felton Business Park\n'
         'Payment terms: 30 days after the invoice date. The invoice is in the thread 🧵 and our T&amp;Cs are attached 📎\nThanks for your business! Don’t hesitate to message me here.\nBest regards'),
  pats='[["Greeting",["hi ms liang","dear ms liang"]],["Opening",["confirm","confirmation"]],["Order details",["wt3488","pr765","100"]],["Delivery",["5 may","felton","deliver"]],["Payment terms",["payment","30 days","invoice"]],["Attachments",["attached","thread"]],["Ending",["thanks for","thank you for","hesitate","look forward"]]]',
  boss="your sales manager", boss_short="your manager",
  update_model=('Quick update on Lynx Logistics. Ms Liang has confirmed the order: 100 PR765 printers at €230 with an 8% discount. There was a mix-up about the delivery place, but we sorted it out: the warehouse in Felton Business Park, on 5 May. Next steps: I’ve sent the confirmation and the invoice in Slack.'),
 )}

PH = ["confirm", "let me read that back to you", "is that right?", "Sorry, I think there may be a small mistake.", "Just to double-check", "So, to sum up"]

def speaking(case):
    c = CASES[case]; K = {}
    who = "Kate" if case == "kate" else "You"
    # 4A key details
    det = "".join('<label class="opt"><input type="checkbox" class="tick"> %s</label>' % d for d in c["details"])
    # 4B dialogue gaps
    order = [0, 1, 2, 3, 4, 5]; n = [0]
    def gap():
        i = n[0]; n[0] += 1; k = "u4b_%d" % (i + 1); K[k] = [PH[i]]
        return '<sup>%d</sup>%s' % (i + 1, sel(k, PH, 230))
    lines = []
    for spk, t in c["dlg"]:
        cnt = t.count("%s"); t = t % tuple(gap() for _ in range(cnt)) if cnt else t.replace("%%", "%")
        lines.append('<div class="dl"><b>%s:</b> %s</div>' % (spk, t))
    focus = ('<div class="focus"><div class="fh">🎯 This speaking task</div><table>'
             '<tr><td>What we practise</td><td>Confirming order details <b>live on a video call</b>: reading back, checking, and correcting a wrong detail politely. Then a short written confirmation in Slack.</td></tr>'
             '<tr><td>Why</td><td>Numbers often get mixed up between the call and the paperwork. A 3-minute read-back call saves a wrong invoice and an awkward follow-up. The Slack message is the written record.</td></tr>'
             '<tr><td>You take away</td><td>A read-back script you can use with any client or partner + a Slack confirmation template.</td></tr>'
             '<tr><td>Outcomes</td><td>I can confirm order details on a call with checking phrases · I can notice and politely correct a wrong detail · I can write a clear 60–100-word Slack confirmation · I can give my manager a 45-second update.</td></tr></table></div>')
    bank = ('<div class="gbox"><div class="gh">Phrase bank · on the call</div><div class="two">'
            '<p><b>Open</b><br>Thanks for taking the time.<br>Is now a good time?<br>I’d just like to confirm the details of your order.</p>'
            '<p><b>Read back &amp; check</b><br>Let me read that back to you.<br>So that’s …, is that right?<br>Just to double-check, …<br>Could you confirm …?</p>'
            '<p><b>Correct politely</b><br>Sorry, I think there may be a small mistake.<br>In my notes it says …<br>Actually, we agreed on … on our call on …<br>Let me check and come back to you.</p>'
            '<p><b>Close</b><br>So, to sum up, …<br>I’ll send you a quick confirmation in our Slack channel today.<br>Thanks for your business!</p></div></div>')
    s = ('<div class="bsec wr">SPEAKING</div>' + c["banner"] + focus +
         '<p class="ins"><b class="x">4</b><b>A</b> Prepare. Before the call, %s checks the order record. Read it and tick the details you must confirm with Mei.</p>' % ("Kate" if case == "kate" else "you") +
         c["rec"] + '<div class="ticks">%s</div>' % det +
         '<p class="ins"><b>B</b> Listen to how a read-back call starts. Complete the call with the phrases. Use each phrase once.</p><div class="box">' + " · ".join(PH) + '</div>'
         '<div class="dlgbox">' + "".join(lines) + '</div>' + "".join(fb("u4b_%d" % (i + 1)).replace('<span class="h">', '<sup>%d</sup> <span class="h">' % (i + 1)) for i in range(6)) + ctl("u4b") +
         '<p class="hint">Say the call aloud with your teacher: first read it, then cover the text and try again.</p>' + bank +
         '<p class="ins"><b>C</b> The call. Your teacher is Mei. You call her on Google Meet. <b>Your goals:</b> %s.</p>' % c["call_goals"] +
         '<div class="tracker"><b>Phrases I used</b> (tick during or after the call):<br>' +
         "".join('<label class="opt" style="display:inline-block;margin:2px 14px 2px 0"><input type="checkbox" class="tick"> %s</label>' % p for p in ["Is now a good time?", "Let me read that back to you.", "…, is that right?", "Just to double-check, …", "Sorry, I think there may be a small mistake.", "In my notes it says …", "Let me check and come back to you.", "So, to sum up, …"]) +
         '</div>' + ta("u4c", "Notes from the call: what changed?", 70) +
         '<p class="ins"><b>D</b> Write the confirmation in your shared Slack channel (60–100 words). Use the details you agreed on the call.</p>'
         '<p class="hint" style="font-size:15px">%s</p><div class="chat" style="line-height:1.6"><div class="ch">%s</div>' % (c["after"], c["chan"]) + ta("u4d", c["slack_ph"], 190) + '</div>'
         '<div class="res" id="wc_u4d"></div><div class="chk2" id="chk_u4d"></div>'
         '<button class="btn l" onclick="model(\'m4d\')" style="margin-top:8px">Show model answer</button><div class="model" id="m4d">%s</div>' % c["model"] +
         '<p class="ins"><b>E</b> Report back. Your teacher is %s. In a quick Slack huddle, give a <b>45-second</b> update: what the client ordered, what changed on the call, next steps.</p>' % c["boss"] +
         '<div class="gbox"><div class="gh">Update in 3 parts</div><p>1 Quick update on Lynx Logistics. · They’ve confirmed … · The total is …</p><p>2 There was a mix-up about …, but we sorted it out.</p><p>3 Next steps: I’ve sent … · I’ll send … by …</p></div>'
         '<div class="ctl"><button class="btn" onclick="t45(this)">⏱ Start 45 s</button><span class="res" id="t45"></span></div>'
         '<button class="btn l" onclick="model(\'m4e\')" style="margin-top:6px">Show a model update</button><div class="model" id="m4e">%s</div>' % c["update_model"] +
         '<div style="margin-top:20px">%s</div>' % (SELF % "How well can you confirm an order on a call and in Slack?"))
    js = (r"""window.t45=function(b){let s=45;const r=document.getElementById('t45');b.disabled=true;r.textContent='45';const t=setInterval(()=>{s--;r.textContent=s>0?s+' s':'Time! ✓';if(s<=0){clearInterval(t);b.disabled=false}},1000)};"""
          r"""const st2=document.createElement("style");st2.textContent=".case{border:2px dashed #e8894a;border-radius:8px;padding:10px 16px;margin:10px 0 14px;background:#fffdfb}.case .ch2{font-weight:600;color:#c4642a;margin-bottom:4px}.case p{margin:4px 0}"""
          r""".road{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}.road span{background:#f3f4f5;border-radius:14px;padding:3px 10px;font-size:13.5px}.road span.now{background:#fbeadb;color:#a24e17;border:1px solid #e8894a}"""
          r""".focus{border:1.5px solid #c8c9cb;border-radius:8px;margin:12px 0;max-width:820px;background:#fff}.focus .fh{background:#eef0f2;padding:6px 12px;font-weight:600}.focus table{border-collapse:collapse;width:100%;font-size:15px}.focus td{border-top:1px solid #e3e3e3;padding:6px 12px;vertical-align:top}.focus td:first-child{width:150px;color:#6d6e70;font-weight:500}"""
          r""".ticks{margin:6px 0 10px}.dlgbox{border:1px solid #ddd;border-radius:8px;padding:10px 16px;max-width:820px;background:#fff;line-height:2.2}.dl b{color:#c4642a}.tracker{background:#f8f8f9;border-radius:8px;padding:8px 14px;margin:8px 0;font-size:15px}.chat textarea{width:100%;border:none;outline:none;resize:vertical;font:inherit}";document.head.appendChild(st2);""")
    return s, K, js
