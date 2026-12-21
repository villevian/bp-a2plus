"""Taras 1.5: W D 'Slack shorthand' — decode a real-style #platform thread (FYI, EOD, ack, OOO, PTAL, WIP, EOW, TL;DR, +1, IMO, nit, LGTM, ETA) + reply using 3."""
import json,sys,random
random.seed(7)
TH=[("Mark Jansen","#4a6fd1","09:02","Morning all 👋 <b>FYI</b> the release has moved to Thursday. Please review NW-214 by <b>EOD</b>."),
    ("Sam","#c4642a","09:05","<b>ack</b>. I’m <b>OOO</b> tomorrow btw, so <b>PTAL</b> today @Taras 🙏"),
    ("Priya Shah","#8e44ad","09:11","The Q1 priorities doc is still <b>WIP</b> – I’ll share it <b>EOW</b>. <b>TL;DR</b>: stability first."),
    ("Olena","#2e9b5a","09:20","<b>+1</b>. <b>IMO</b> we should fix the night sync job before anything else."),
    ("Sam","#c4642a","09:31","Pushed a fix. Only a couple of <b>nits</b> left, otherwise <b>LGTM</b>?"),
    ("Mark Jansen","#4a6fd1","09:40","<b>LGTM</b> 🚀 What’s the <b>ETA</b> for the deploy?")]
Q=[("FYI","for your information",["for your interest","fix your issue"]),
   ("EOD","by the end of the working day",["early on duty","every other day"]),
   ("ack","I’ve seen it / noted",["I’m angry","I don’t agree"]),
   ("OOO","out of office (not working)",["out of order","on our own"]),
   ("PTAL","please take a look",["please talk a lot","push the app live"]),
   ("WIP","work in progress (not finished)",["very important person","work is perfect"]),
   ("EOW","by the end of the week",["every other week","end of the workday"]),
   ("TL;DR","the short version",["too late, don’t reply","the list of deadlines"]),
   ("+1","I agree",["one more task","add one person"]),
   ("IMO","in my opinion",["immediately","it’s my order"]),
   ("nit","a small, not important comment",["a new issue ticket","a serious bug"]),
   ("LGTM","looks good to me (approved)",["let’s go to the meeting","let’s get the money"]),
   ("ETA","when will it be ready / arrive?",["extra time allowed","end of the task"])]
def opt(c,w):
    o=[c]+w; random.shuffle(o); return "".join(f"<option>{x}</option>" for x in o)
chat='<div class="chat"><div class="ch"># platform · Northwind</div>'+"".join(
    f'<div style="margin:6px 0"><span class="av" style="background:{col}">{n[0]}</span><span class="who">{n}</span><span class="tm">{t}</span><div class="msg">{m}</div></div>' for n,col,t,m in TH)+'</div>'
rows="".join(f'<div class="row"><b>{i}</b> <b style="display:inline-block;min-width:60px">{a}</b> <select class="g" data-k="sd_{i}" style="width:300px"><option value="">—</option>{opt(c,w)}</select><div class="fb" id="fb_sd_{i}"><span class="h"></span></div></div>' for i,(a,c,w) in enumerate(Q,1))
NEW=('<p class="ins" style="margin-top:26px"><b class="x">W</b><b>D</b> <b>Real Slack.</b> This is how people really write in IT teams: short, fast, full of abbreviations. '
 'It’s your first morning in <b>#platform</b> at Northwind. Read the thread. What do the abbreviations mean?</p>'+chat+rows+
 '<div class="ctl"><button class="btn" onclick="chkSet(\'sd\')">Check</button><span class="res" id="r_sd"></span></div>'
 '<div class="card" style="background:#fffaf0;border-left:4px solid #f2b631;margin-top:10px"><b>When to use them?</b> ✅ In team channels and threads with people you work with every day. '
 '❌ In your first DM to a senior person (Priya!), with clients, in emails to people outside the company. '
 '🗣 In speech people <b>say</b> EOD, ETA, FYI, OOO, WIP. Nobody says “LGTM” or “PTAL” aloud — they say <i>looks good to me</i>, <i>can you take a look?</i></div>'
 '<p class="ins" style="margin-top:16px"><b class="x">W</b><b>E</b> <b>Your reply.</b> Answer Mark in the thread: when will the deploy be ready, and what you still need to check. Use <b>three</b> abbreviations — naturally, not all in one sentence.</p>'
 '<textarea class="g" data-k="se" placeholder="@Mark …" style="min-height:70px"></textarea>'
 '<button class="btn l" onclick="model(\'mse\')">Compare with a model answer</button>'
 '<div class="model" id="mse">@Mark ETA for the deploy is 3 pm. I’m going through Sam’s fix now – PTAL at my comment on the nits when you have a sec. FYI I’ll be OOO on Friday morning, so I’ll post an update here by EOD.</div>')
TB=('{"kind": "after", "anchor": "#mse", "html": "<div class=\\"tbs\\"><div class=\\"tbh\\">🎙 WD–WE · Real Slack: abbreviations · 5 min</div>'
 '<div class=\\"tl you\\"><span class=\\"w\\">You</span> Real Slack is short and full of abbreviations. Read the #platform thread. Which ones do you already use at work?</div>'
 '<div class=\\"tl st\\"><span class=\\"w\\">Taras</span> (FYI, ASAP, LGTM in code review…)</div>'
 '<div class=\\"tl ans\\"><span class=\\"w\\">Answers</span> FYI for your information · EOD end of the working day · ack I’ve seen it · OOO out of office · PTAL please take a look · WIP work in progress · EOW end of the week · TL;DR the short version · +1 I agree · IMO in my opinion · nit a small comment · LGTM looks good to me · ETA when will it be ready</div>'
 '<div class=\\"tl you\\"><span class=\\"w\\">You</span> Would you write &quot;PTAL&quot; in your first DM to Priya? Why not? (Too informal; she doesn&#x27;t know you yet – write it in full.) And which of them do people say aloud on a call?</div>'
 '<div class=\\"tl st\\"><span class=\\"w\\">Taras</span> (EOD, ETA, FYI… not LGTM)</div>'
 '<div class=\\"tl you\\"><span class=\\"w\\">You</span> WE: reply to Mark with three of them. Then read it aloud – and say the abbreviations the way people really say them.</div>'
 '<div class=\\"tl note\\"><span class=\\"w\\">✏️</span> Watch for: &quot;by EOD&quot; (not &quot;until EOD&quot;), &quot;I’m OOO on Friday&quot;, &quot;PTAL at …&quot;. If he stuffs all three into one sentence – ask him to spread them out.</div></div>"}')
for P in sys.argv[1:]:
    s=open(P).read()
    if 'data-k="sd_1"' in s: print("skip",P); continue
    a='<b>Say it.</b> Now it’s a 30-second voice message to Anna. Look at your text once, then say it without reading. Make her want to reply.</p>'
    assert a in s,P; s=s.replace(a,a+NEW)
    k=s.find('const KEY='); e=s.find('};',k); K=json.loads(s[k+10:e+1])
    K.update({f"sd_{i}":[c] for i,(a_,c,w) in enumerate(Q,1)})
    s=s[:k+10]+json.dumps(K,ensure_ascii=False)+s[e+1:]
    s=s.replace('SKILLS={"wd": "reading"','SKILLS={"wd": "reading", "sd": "vocabulary"')
    if '"anchor": "#mwb"' in s:
        k=s.find('{"kind": "after", "anchor": "#mwb"'); e=s.find('"}',k)+2
        s=s[:e]+', '+TB+s[e:]
    open(P,"w").write(s); print("patched",P)
