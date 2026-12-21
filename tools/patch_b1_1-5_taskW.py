"""Taras 1.5: task W -> 'Upgrade the message' (diagnose a flat follow-up, rewrite it B1+ with a live level meter, say it as a voice message)."""
import re,json,sys
NEWW=('<p class="ins"><b class="x">W</b> <b>Upgrade the message.</b> Remember Anna from Northwind? You met her at a .NET meetup. '
 'Your colleague Oleh met her too and wants to <b>follow up</b>. He shows you his draft. It’s polite… but flat 😐 '
 'Anna gets 50 messages a day — this one will never get an answer.</p>'
 '<div class="chat"><div class="ch">Direct message · Anna Kovalenko</div><span class="av" style="background:#8a8b8d">O</span><span class="who">Oleh</span><span class="tm">draft</span>'
 '<div class="msg">Hello Anna. I am Oleh. We met at the meetup. It was nice. I want to talk with you again about migration. Please write me when you can. Thank you.</div></div>'
 '<p class="ins" style="margin-top:16px"><b class="x">W</b><b>A</b> <b>Diagnose it.</b> What’s wrong with Oleh’s message? Yes or no?</p>'
 + ''.join(f'<div class="row">{n}) {q} <select class="g" data-k="wd_{n}" style="width:90px"><option value="">—</option><option>yes</option><option>no</option></select><div class="fb" id="fb_wd_{n}"><span class="h"></span></div></div>'
   for n,q in enumerate(["Anna can’t remember who he is: no detail from the meetup.","There’s no reason for Anna to answer.","It’s too long.","It sounds robotic: short flat sentences, <i>Hello … Thank you.</i>","There’s no concrete request: a call? when? how long?","It has too many emoji.","There’s a grammar mistake."],1))
 + '<div class="ctl"><button class="btn" onclick="chkSet(\'wd\')">Check</button><span class="res" id="r_wd"></span></div>'
 '<p class="ins" style="margin-top:20px"><b class="x">W</b><b>B</b> <b>Upgrade it.</b> Rewrite Oleh’s message so Anna <i>wants</i> to reply (40–80 words). Watch the meter. 🚀 = senior level.</p>'
 '<textarea class="g" data-k="wb" placeholder="Hi Anna! …" style="min-height:120px"></textarea>'
 '<div id="wmeter" style="margin:8px 0;padding:10px 14px;border-radius:10px;background:#f4f6ff;border:1px solid #d9dbf3"></div>'
 '<button class="btn l" onclick="model(\'mwb\')">Compare with a model answer</button>'
 '<div class="model" id="mwb">Hi Anna! Great to meet you at the .NET meetup on Thursday. I just wanted to follow up on our chat about cloud migrations – you mentioned your team went through a similar one last year. Would you be up for a quick 15-minute call next week? I’d love to pick your brain about what went wrong and what you’d do differently. No rush at all – whenever suits you.\nCheers,\nOleh</div>'
 '<p class="ins" style="margin-top:20px"><b class="x">W</b><b>C</b> <b>Say it.</b> Now it’s a 30-second voice message to Anna. Look at your text once, then say it without reading. Make her want to reply.</p>')
METER=r'''<script id="wmeterjs">(function(){const f=document.querySelector('[data-k="wb"]'),m=document.getElementById('wmeter');if(!f||!m)return;
const I=[["👋 Natural greeting",/\b(hi|hey) anna\b/],["🧠 A detail from the meetup",/(meetup|great to meet|nice to meet|good to meet|our chat|our talk|we talked|you mentioned|you said)/],["⬆ A B1+ phrase",/(follow(ing)? up|touch base|pick your brain|reach(ing)? out|no rush|keep it brief|get back to|keep you posted|jump on a call)/],["🎯 A clear request",/(would you|could we|shall we|are you free|up for|do you have|happy to|can we)/],["🗓 A time",/(minutes?|this week|next week|monday|tuesday|wednesday|thursday|friday|tomorrow|whenever)/],["🙂 Friendly ending",/(cheers|best|thanks|talk soon|have a great|speak soon)/]];
const BAD=[[/\bhello anna\b/,"“Hello Anna” → “Hi Anna”"],[/please write me/,"“write me” → “write to me” / “get back to me”"],[/\bi want\b/,"“I want” sounds pushy → “I’d love to…”"],[/\bdear\b/,"No “Dear” in Slack"],[/i am writing/,"No “I am writing to…” in Slack"],[/\bsmth\b|\bur\b|\blol\b/,"Too careless"]];
const LV=["😐 Flat","🙂 OK","🙂 Better","😎 Strong","😎 Strong","🚀 Senior level","🚀 Anna replies in 5 minutes"];
function u(){const v=(f.value||'').toLowerCase().replace(/[’]/g,"'");const n=(v.match(/\S+/g)||[]).length;let k=0;
 const chips=I.map(([t,r])=>{const ok=r.test(v);if(ok)k++;return '<span style="display:inline-block;margin:3px 6px 3px 0;padding:2px 10px;border-radius:12px;font-size:14px;'+(ok?'background:#eaf7ee;color:#1e6b3d':'background:#fff;color:#8a8b8d;border:1px solid #e1e2e3')+'">'+(ok?'✓ ':'')+t+'</span>'}).join('');
 const bad=BAD.filter(([r])=>r.test(v)).map(([,t])=>'<div style="color:#b03a2e;font-size:14px">⚠ '+t+'</div>').join('');
 const lenOk=n>=40&&n<=80;const score=Math.min(6,k-(bad?1:0)+(lenOk?0:-1));const lv=LV[Math.max(0,score)];
 m.innerHTML='<div style="font-size:20px;font-weight:700">'+(n?lv:'😐 Start typing…')+'</div><div style="background:#e1e2e3;border-radius:6px;height:8px;margin:6px 0"><div style="height:8px;border-radius:6px;background:linear-gradient(90deg,#f2b631,#3a9d5d);width:'+(Math.max(0,score)/6*100)+'%"></div></div>'+chips+'<div style="font-size:14px;color:'+(lenOk?'#2e7d4f':'#8a8b8d')+'">'+n+' words (40–80)</div>'+bad}
f.addEventListener('input',u);setTimeout(u,1500);setInterval(()=>{if(document.activeElement!==f)u()},3000)})();</script>'''
TB1=('{"kind": "after", "anchor": "wd", "html": "<div class=\\"tbs\\"><div class=\\"tbh\\">🎙 W · Upgrade the message · 3–5 min</div>'
 '<div class=\\"tl you\\"><span class=\\"w\\">You</span> Remember Anna from Northwind? Oleh wants to follow up with her. Read his draft. Would YOU answer this message? Why not?</div>'
 '<div class=\\"tl st\\"><span class=\\"w\\">Taras</span> (No – it&#x27;s boring / I don&#x27;t know who he is / no reason to answer.)</div>'
 '<div class=\\"tl you\\"><span class=\\"w\\">You</span> Exactly. WA – let&#x27;s diagnose it. Yes or no, quickly.</div>'
 '<div class=\\"tl ans\\"><span class=\\"w\\">Answers</span> 1 yes · 2 yes · 3 no (it&#x27;s too short, not too long) · 4 yes · 5 yes · 6 no (no emoji at all) · 7 yes – &quot;write me&quot; → &quot;write to me&quot;</div>'
 '<div class=\\"tl note\\"><span class=\\"w\\">✏️</span> Push on 4: why does &quot;Hello Anna … Thank you.&quot; sound robotic? (It&#x27;s email/letter style; Slack is shorter and warmer: &quot;Hi Anna! … Cheers&quot;.)</div></div>"}')
TB2=('{"kind": "after", "anchor": "#mwb", "html": "<div class=\\"tbs\\"><div class=\\"tbh\\">🎙 W · Upgrade it + say it · 5–9 min</div>'
 '<div class=\\"tl you\\"><span class=\\"w\\">You</span> WB. Now make Anna WANT to reply. 40–80 words. Watch the meter – your goal is 🚀. Use at least one phrase from the homework: follow up, reach out, touch base, keep it brief…</div>'
 '<div class=\\"tl st\\"><span class=\\"w\\">Taras</span> (writes; 3 minutes)</div>'
 '<div class=\\"tl you\\"><span class=\\"w\\">You</span> What did you add? Why will it work? Now compare with the model. Which phrase do you want to steal?</div>'
 '<div class=\\"tl st\\"><span class=\\"w\\">Taras</span> (pick your brain / no rush at all / you mentioned…)</div>'
 '<div class=\\"tl note\\"><span class=\\"w\\">✏️</span> Watch for: &quot;I want to talk&quot; → &quot;I&#x27;d love to…&quot;; &quot;write me&quot; → &quot;get back to me&quot;; no &quot;Dear&quot;. The meter flags these too.</div>'
 '<div class=\\"tl you\\"><span class=\\"w\\">You</span> WC. Last step: it&#x27;s a voice message. Look at your text once – and say it in 30 seconds, without reading. I&#x27;m Anna. Go.</div>'
 '<div class=\\"tl st\\"><span class=\\"w\\">Taras</span> (speaks)</div>'
 '<div class=\\"tl you\\"><span class=\\"w\\">You</span> (as Anna) Hi Oleh! Sure, happy to – Tuesday at 11? … Great. Writing someone you don&#x27;t know well – that&#x27;s exactly today&#x27;s lesson: your first day at Northwind.</div></div>"}')
for P in sys.argv[1:]:
    s=open(P).read()
    if 'data-k="wd_1"' in s: print("skip",P); continue
    a=s.find('<p class="ins"><b class="x">W</b><b></b> <b>From your homework.</b>')
    b=s.find('<textarea class="g" data-k="w1b"'); b=s.find('</textarea>',b)+len('</textarea>')
    assert a>0 and b>a,(P,a,b)
    s=s[:a]+NEWW+s[b:]
    k=s.find('const KEY='); e=s.find('};',k); K=json.loads(s[k+10:e+1])
    K={x:v for x,v in K.items() if not x.startswith('w1_')}
    K.update({f"wd_{i}":[v] for i,v in enumerate(["yes","yes","no","yes","yes","no","yes"],1)})
    s=s[:k+10]+json.dumps(K,ensure_ascii=False)+s[e+1:]
    s=s.replace('SKILLS={"w1": "vocabulary"','SKILLS={"wd": "reading"')
    s=s.replace('</main>',METER+'</main>',1)
    # TB script blocks
    if '"anchor": "w1"' in s:
        def cut(anchor):
            global s
            k=s.find('{"kind": "after", "anchor": "'+anchor+'"'); assert k>0,anchor
            e=s.find('"}',k)+2; return k,e
        k1,e1=cut("w1"); s=s[:k1]+TB1+s[e1:]
        k2,e2=cut("w1b"); s=s[:k2]+TB2+s[e2:]
        s=s.replace("W · Homework: phrases from the article","W · Upgrade the message")
    open(P,"w").write(s); print("patched",P)
