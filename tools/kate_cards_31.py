"""Section 5 for Kate 31.12: six role-play situation cards (call -> correct a wrong detail -> Slack), scaffolding fades 2 full / 2 key words / 2 none."""
from bp_page import ta
CARDS = [
 dict(n=1, lvl="full", client="Ryan Cooper", role="Head of E-commerce", co="BrightPath Retail (Chicago)", deal="Project WEB-12 · website redesign",
      rows=[("Scope", "<b>5 pages</b> + mobile version"), ("Milestone 1", "design sign-off on <b>18 January</b>"), ("Go-live", "<b>15 February</b>"), ("Budget", "$24,000 · fixed price"), ("Status call", "every Monday at 10:00")]),
 dict(n=2, lvl="full", client="Megan Hayes", role="Account Manager (vendor)", co="Northstar IT Supply (Boston)", deal="Project ONB-3 · new team equipment",
      rows=[("Order", "<b>12 laptops</b> for the new QA team"), ("Price", "€920 each · setup included"), ("Delivery", "<b>20 January</b> · our Kyiv office"), ("Why it matters", "the team starts on 22 January"), ("Payment", "invoice on delivery · 30 days")]),
 dict(n=3, lvl="keys", client="Tyler Brooks", role="Operations Director", co="GreenLeaf Foods (Dallas)", deal="Project GL-APP · sprint 4",
      rows=[("Sprint 4", "25 January – 5 February"), ("Client resources", "<b>2 testers</b> from GreenLeaf for the whole sprint"), ("UAT (user testing)", "6 February"), ("Demo", "end of sprint, 5 February at 16:00")]),
 dict(n=4, lvl="keys", client="Jessica Moore", role="COO", co="Summit Fitness (Denver)", deal="Project SF-2 · phase 2 estimate",
      rows=[("Phase 2", "booking module + reports"), ("Estimate", "<b>120 hours</b> × $55 = <b>$6,600</b>"), ("Contingency", "10% (up to $660)"), ("Start", "8 February"), ("Payment", "50% at the start, 50% after delivery")]),
 dict(n=5, lvl="none", client="Brandon Lee", role="Project Sponsor", co="Atlas Logistics (Seattle)", deal="Change request CR-07",
      rows=[("Change", "new delivery report added to the scope"), ("Impact on time", "+3 working days → new deadline <b>14 February</b>"), ("Impact on cost", "<b>+$1,200</b>"), ("Status", "needs Brandon’s written approval in Slack")]),
 dict(n=6, lvl="none", client="Lauren Price", role="Finance Manager", co="Harbor Hotels (Miami)", deal="Project HH-TRAIN · deliverable sign-off",
      rows=[("Delivered", "user guide + training video · 29 December"), ("Sign-off", "needed by <b>8 January</b>"), ("Payment milestone 3", "$4,000 after sign-off · <b>30 days</b>"), ("Invoice", "with Harbor’s PO number")]),
]
FULL = ('<div class="gbox" style="margin:8px 0"><div class="gh">🧰 Help for this card</div>'
        '<p><b>Open:</b> Hi …, thanks for taking the time. Is now a good time? · I’d just like to confirm what we agreed before I send it in Slack.</p>'
        '<p><b>Read back:</b> Let me read that back to you: … · So that’s …, is that right? · Just to double-check, …</p>'
        '<p><b>Correct politely:</b> Sorry, I think there may be a small mistake. · In my notes it says … · Actually, we agreed on … on our call on …</p>'
        '<p><b>Don’t know?</b> Let me check and come back to you. · <b>Close:</b> So, to sum up, … I’ll send you a quick confirmation in our Slack channel today.</p>'
        '<p><b>Slack template:</b> Hi … 👋 Quick confirmation, as agreed on our call today: • … • … • … Payment terms: … Next step: … Don’t hesitate to message me here. Best regards, Kate</p>'
        '<p><b>PM words:</b> scope · deliverable · milestone · deadline · go-live · sign-off · budget · estimate · change request · <b>is / are</b> (the deadline <b>is</b> … · the testers <b>are</b> …)</p></div>')
KEYS = ('<div class="gbox" style="margin:8px 0;border-style:dashed"><div class="gh">🔑 Key words only</div>'
        '<p>good time? · confirm · read back · …, is that right? · double-check · small mistake · in my notes · come back to you · sum up · Slack today</p>'
        '<p>Slack: Quick confirmation · as agreed · • • • · next step · message me here</p></div>')
NONE = '<p class="hint" style="font-size:15px">🚀 No help this time. You know the cycle: open → read back → correct politely → sum up → Slack.</p>'
LVL = {"full": ("🟢 With help", FULL), "keys": ("🟡 Key words", KEYS), "none": ("🔴 On your own", NONE)}
def card(c):
    lab, help_ = LVL[c["lvl"]]
    rec = ('<div class="ordf" style="border:1.5px solid #c8c9cb;border-radius:6px;max-width:640px;margin:8px 0"><div style="background:#eef0f2;padding:6px 12px;font-weight:600">CLEARLINE · %s · %s</div><table style="border-collapse:collapse;width:100%%;font-size:15.5px">'
           '<tr><td style="border-top:1px solid #e3e3e3;padding:5px 12px;width:130px;color:#6d6e70">Client</td><td style="border-top:1px solid #e3e3e3;padding:5px 12px">%s, %s</td></tr>' % (c["deal"], c["co"], c["client"], c["role"]) +
           "".join('<tr><td style="border-top:1px solid #e3e3e3;padding:5px 12px;color:#6d6e70">%s</td><td style="border-top:1px solid #e3e3e3;padding:5px 12px">%s</td></tr>' % r for r in c["rows"]) + '</table></div>')
    return ('<div class="rpcard" id="card%d" style="border:2px solid #e8894a;border-radius:10px;padding:10px 16px;margin:16px 0;background:#fffdfb;max-width:860px">'
            '<div style="font-weight:600;font-size:18px;color:#c4642a">Card %d · %s · %s <span style="font-size:13px;background:#fbeadb;border-radius:10px;padding:2px 8px;margin-left:6px">%s</span></div>' % (c["n"], c["n"], c["client"], c["co"], lab) +
            rec + help_ +
            '<p style="margin:8px 0 2px;font-weight:500">1 Call %s. What was the mix-up? What did you promise to check?</p>' % c["client"].split()[0] + ta("rp%dn" % c["n"], "Mix-up: … · Changed: … · I’ll check: …", 46) +
            '<p style="margin:8px 0 2px;font-weight:500">2 Slack confirmation (60–100 words)</p>' + ta("rp%ds" % c["n"], "Hi %s 👋 Quick confirmation, as agreed on our call today: …" % c["client"].split()[0], 120) + '</div>')
def section():
    return ('<div class="bsec wr">SPEAKING</div><div class="bsec" style="font-size:20px">Six project situations · the full cycle</div>'
            '<div class="gbox" style="border-color:#c8c9cb;background:#fff"><div class="gh">🎯 How it works</div>'
            '<p>Your teacher plays each client. Every client gets <b>one detail wrong</b> and asks <b>one extra question</b>.</p>'
            '<p>For each card: <b>call</b> (2 minutes: open → read back → notice the mistake → correct politely → sum up) → <b>Slack confirmation</b> (2 minutes).</p>'
            '<p>Cards 1–2: 🟢 with help · Cards 3–4: 🟡 key words only · Cards 5–6: 🔴 on your own.</p></div>' +
            "".join(card(c) for c in CARDS) +
            '<p class="ins"><b>Final speaking.</b> Your teacher is Oleh. Give a <b>45-second</b> update on today’s projects: what is confirmed, what the mix-ups were, what you still need to check.</p>'
            '<div class="ctl"><button class="btn" onclick="t45b(this)">⏱ Start 45 s</button><span class="res" id="t45b"></span></div>'
            '<script>window.t45b=function(b){let s=45;const r=document.getElementById("t45b");b.disabled=true;r.textContent="45 s";const t=setInterval(()=>{s--;r.textContent=s>0?s+" s":"Time! ✓";if(s<=0){clearInterval(t);b.disabled=false}},1000)};</script>')
