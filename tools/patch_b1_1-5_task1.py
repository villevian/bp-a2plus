"""Taras 1.5 task 1: 1A personal + did it work?; 1B channel / thread / DM / Jira, 8 realistic B1+ situations with WHY; rule of thumb aloud."""
import json,re,sys
OPT=["a channel","a thread","a DM","a Jira comment"]
S=[("say hi to the whole team on your first day","a channel","Everyone should see it – a first-day hello is public."),
   ("answer Mark’s question about the deploy, right under his message","a thread","Reply under the message: the context stays together and the channel stays clean."),
   ("tell Olena you’ve taken over her bug and what you’ve found so far","a Jira comment","Work on a ticket goes into the ticket – the history stays with the bug."),
   ("introduce yourself to the Product Director you haven’t met","a DM","One senior person you don’t know yet: private and polite."),
   ("ask who wants to order pizza for the release night 🍕","a channel","It’s for everyone (often #random or the team channel)."),
   ("explain what you found in the logs and your next steps","a Jira comment","Technical details and next steps stay with the ticket, so anyone can find them later."),
   ("ask a senior person for a 20-minute call","a DM","A personal request to one person."),
   ("tell a colleague that his commit broke the build","a DM","Criticise in private, praise in public. (If the whole team is blocked – a short note in the thread too.)")]
B=('<p class="ins" style="margin-top:20px"><b class="x">1</b><b>B</b> <b>Where does it go?</b> A team channel, a thread, a DM (direct message) or a Jira comment? Choose — and be ready to say <b>why</b>.</p>'
 +"".join(f'<div class="row">{i}) {q} <select class="g" data-k="l1_{i}" style="width:160px"><option value="">—</option>{"".join(f"<option>{o}</option>" for o in OPT)}</select><div class="fb" id="fb_l1_{i}"><span class="h"></span></div></div>' for i,(q,a,w) in enumerate(S,1))
 +'<div class="ctl"><button class="btn" onclick="chkSet(\'l1\')">Check</button><span class="res" id="r_l1"></span></div>'
 '<p class="ins" style="margin-top:14px">🗣 <b>Your rule of thumb.</b> Say it in one or two sentences — like you’re explaining it to a new junior in your team: <i>“Use a channel when … a thread when … a DM when … and Jira when …”</i></p>'
 '<textarea class="g" data-k="l1r" placeholder="Use a channel when …" style="min-height:60px"></textarea>'
 '<button class="btn l" onclick="model(\'ml1r\')">Compare with a model answer</button>'
 '<div class="model" id="ml1r">Use a channel when everyone needs to see it, and reply in a thread so the channel doesn’t get messy. Use a DM for anything personal – a request to one person, or criticism. And if it’s about a ticket, write it in Jira, so the history stays with the bug.</div>')
A1=('<p class="ins"><b class="x">1</b><b>A</b> Think of the last time you introduced yourself <b>in writing</b>: a new project, a new client, a new team, LinkedIn. '
 '<b>Who</b> to? <b>Where</b>? <b>What</b> did you write? <b>Did it work</b> — did they answer? Why / why not?</p>')
TB1B=('{"kind": "after", "anchor": "#ml1r", "html": "<div class=\\"tbs\\"><div class=\\"tbh\\">🎙 1B · Where does it go? + your rule · 11–15 min</div>'
 '<div class=\\"tl you\\"><span class=\\"w\\">You</span> 1B. Four places: a channel, a thread, a DM, a Jira comment. Choose – and after each one tell me WHY.</div>'
 '<div class=\\"tl ans\\"><span class=\\"w\\">Answers</span> 1 channel · 2 thread · 3 Jira comment · 4 DM · 5 channel · 6 Jira comment · 7 DM · 8 DM</div>'
 '<div class=\\"tl note\\"><span class=\\"w\\">✏️</span> Discuss 2 and 8. 2: why not a new message in the channel? (context gets lost, noise). 8: &quot;criticise in private, praise in public&quot; – does his team work like that? If the build blocks everyone – a short neutral note in the thread is OK too.</div>'
 '<div class=\\"tl you\\"><span class=\\"w\\">You</span> You&#x27;re a head of team. Explain the rule to a new junior – one or two sentences, aloud. Then compare with the model.</div>'
 '<div class=\\"tl st\\"><span class=\\"w\\">Taras</span> (Use a channel when everyone needs to see it… a DM when…)</div>'
 '<div class=\\"tl note\\"><span class=\\"w\\">✏️</span> Push for &quot;Use X when …&quot;, &quot;so (that) …&quot;, &quot;if it&#x27;s about …&quot;. Not &quot;when you will need&quot; → &quot;when you need&quot;.</div></div>"}')
for P in sys.argv[1:]:
    s=open(P).read()
    if 'data-k="l1r"' in s: print("skip",P); continue
    a=s.find('<p class="ins"><b class="x">1</b><b>A</b>'); e=s.find('<textarea class="g" data-k="l1a"',a); assert a>0 and e>a
    s=s[:a]+A1+s[e:]
    s=s.replace('placeholder="Last time I introduced myself in writing was … I wrote …"','placeholder="Last time I introduced myself in writing was … I wrote … They answered / didn’t answer because …"')
    a=s.find('<p class="ins" style="margin-top:20px"><b class="x">1</b><b>B</b>'); b=s.find('</div>',s.find('id="r_l1"',a))+len('</div>'); assert a>0 and b>a
    s=s[:a]+B+s[b:]
    k=s.find('const KEY='); e2=s.find('};',k); K=json.loads(s[k+10:e2+1])
    K={x:v for x,v in K.items() if not x.startswith('l1_')}; K.update({f"l1_{i}":[a_] for i,(q,a_,w) in enumerate(S,1)})
    s=s[:k+10]+json.dumps(K,ensure_ascii=False)+s[e2+1:]
    w=s.find('window.WHY=')
    if w>0:
        W,ln=json.JSONDecoder().raw_decode(s[w+11:]); e3=w+11+ln-1; W={x:v for x,v in W.items() if not x.startswith(('w1_','l1_'))}
        W.update({f"l1_{i}":w_ for i,(q,a_,w_) in enumerate(S,1)}); s=s[:w+11]+json.dumps(W,ensure_ascii=False)+s[e3+1:]
    if '"anchor": "l1"' in s:
        k=s.find('{"kind": "after", "anchor": "l1"'); e4=s.find('"}',k)+2; s=s[:k]+TB1B+s[e4:]
        k=s.find('1A · Introducing yourself in writing'); a2=s.rfind('{"kind"',0,k); e5=s.find('"}',k)+2
        s=s[:a2]+('{"kind": "after", "anchor": "l1a", "html": "<div class=\\"tbs\\"><div class=\\"tbh\\">🎙 1A · Introducing yourself in writing · 9–11 min</div>'
          '<div class=\\"tl you\\"><span class=\\"w\\">You</span> When did you last introduce yourself in writing? New project, new client, LinkedIn? Who to, where, what did you write – and did it work? Did they answer?</div>'
          '<div class=\\"tl st\\"><span class=\\"w\\">Taras</span> (tells a real story)</div>'
          '<div class=\\"tl you\\"><span class=\\"w\\">You</span> Why do you think they answered / didn&#x27;t answer? Remember Oleh&#x27;s draft – what was missing there?</div>'
          '<div class=\\"tl note\\"><span class=\\"w\\">✏️</span> Past Simple for the story: I wrote / I sent / they answered (not &quot;I have written yesterday&quot;). &quot;introduce myself TO someone&quot;.</div></div>"}')+s[e5:]
    open(P,"w").write(s); print("patched",P)
