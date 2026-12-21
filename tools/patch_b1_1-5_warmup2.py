"""Taras 1.5 warm-up v2: 0A what do you know (tap) -> 0B guess from context (checked) -> 0C sort by function (checked) -> say 3; WD becomes a speaking task (no duplicate decoding)."""
import json,re,sys,random
random.seed(11)
Q=[("FYI","FYI: the staging server will be down from 2 to 3 pm.","for your information",["for your interest","fix your issue"],"📢 read / look"),
   ("EOD","Can you send me the estimate by EOD? I need it for tomorrow’s planning.","by the end of the working day",["early on duty","every other day"],"⏰ when?"),
   ("ack","— The client moved the deadline to Friday. — ack 👍","I’ve seen it / noted",["I don’t agree","I’m angry"],"💬 quick reply"),
   ("OOO","I’m OOO next week (skiing 🎿). Olena will cover for me.","out of office – not working",["out of order","on our own"],"📍 my status"),
   ("PTAL","Pushed the fix for the login bug. @Taras PTAL 🙏","please take a look",["please talk a lot","push the app live"],"📢 read / look"),
   ("WIP","Don’t merge it yet – it’s still WIP.","work in progress – not finished",["very important person","work is perfect"],"📍 my status"),
   ("EOW","The test report will be ready EOW – Friday at the latest.","by the end of the week",["every other week","end of the workday"],"⏰ when?"),
   ("TL;DR","Long post about the incident below. TL;DR: a config change, fixed in 10 minutes.","the short version",["too late, don’t reply","the list of deadlines"],"📢 read / look"),
   ("+1","— Shall we move the retro to Thursday? — +1","I agree",["one more task","add one person"],"💬 quick reply"),
   ("IMO","IMO we don’t need a new tool – we need to use Jira properly.","in my opinion",["immediately","it’s my order"],"💬 quick reply"),
   ("nit","nit: there’s a typo in the error message. Not blocking.","a small, not important comment",["a new issue ticket","a serious bug"],"📢 read / look"),
   ("LGTM","Checked your PR – LGTM, you can merge.","looks good to me – approved",["let’s go to the meeting","let’s get the money"],"💬 quick reply"),
   ("ETA","The client is asking about the new build. Any ETA?","when will it be ready?",["extra time allowed","end of the task"],"⏰ when?")]
CATS=["⏰ when?","📍 my status","💬 quick reply","📢 read / look"]
def opt(c,w):
    o=[c]+w; random.shuffle(o); return "".join(f"<option>{x}</option>" for x in o)
chips="".join(f'<button class="kc" data-a="{a}">{a}</button>' for a,*_ in Q)
A=('<p class="ins"><b class="x">0</b><b>A</b> <b>Warm-up · Slack shorthand.</b> Quick: which of these do you <b>already use or understand</b>? Tap them. Say what they mean — don’t check yet.</p>'
 '<style>.kcs{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}.kc{font:700 18px "Fira Sans",sans-serif;padding:6px 14px;border-radius:10px;border:1.5px solid #d9dbf3;background:#fff;color:#3f43a8;cursor:pointer}.kc.on{background:#3f43a8;color:#fff}'
 '.gx{padding:8px 0;border-bottom:1px solid #f0f0f2}.gx .sl{background:#f4f6ff;border-radius:8px;padding:6px 10px;display:inline-block;margin-bottom:4px}.gx .sl b{color:#c4642a}</style>'
 '<div class="kcs">'+chips+'</div><input type="hidden" class="g" data-k="kn"><div id="kres" class="res"></div>')
B=('<p class="ins" style="margin-top:20px"><b class="x">0</b><b>B</b> <b>Guess from context.</b> Real Slack lines. Read, guess the meaning <b>aloud</b>, then choose and check.</p>'
 +"".join(f'<div class="gx"><b>{i}</b> <span class="sl">{ctx.replace(a,"<b>"+a+"</b>",1)}</span><br><b>{a}</b> = <select class="g" data-k="gx_{i}" style="width:300px"><option value="">—</option>{opt(c,w)}</select><div class="fb" id="fb_gx_{i}"><span class="h"></span></div></div>' for i,(a,ctx,c,w,_) in enumerate(Q,1))
 +'<div class="ctl"><button class="btn" onclick="chkSet(\'gx\')">Check</button><span class="res" id="r_gx"></span></div>')
C=('<p class="ins" style="margin-top:20px"><b class="x">0</b><b>C</b> <b>Sort them.</b> What job does each one do? This is how you’ll remember them.</p>'
 +"".join(f'<div class="row" style="display:inline-block;min-width:240px;margin-right:14px"><b style="display:inline-block;min-width:56px;color:#3f43a8">{a}</b> <select class="g" data-k="ct_{i}" style="width:150px"><option value="">—</option>{"".join(f"<option>{c}</option>" for c in CATS)}</select><div class="fb" id="fb_ct_{i}"><span class="h"></span></div></div>' for i,(a,_,__,___,cat) in enumerate(Q,1))
 +'<div class="ctl"><button class="btn" onclick="chkSet(\'ct\')">Check</button><span class="res" id="r_ct"></span></div>'
 '<p class="ins" style="margin-top:14px"><b class="x">0</b><b>D</b> <b>Make them yours.</b> Choose <b>three</b> you’ll really use this week. Say a sentence with each — about your real team.</p>'
 '<div id="wu_end"></div>')
JS=r'''<script id="kcjs">(function(){const h=document.querySelector('[data-k="kn"]'),r=document.getElementById('kres');if(!h)return;const B=[...document.querySelectorAll('.kc')];
function sync(){const v=B.filter(b=>b.classList.contains('on')).map(b=>b.dataset.a);h.value=v.join(',');h.dispatchEvent(new Event('input',{bubbles:true}));r.textContent=v.length?`You know ${v.length} of ${B.length}. Let’s check them all in 0B.`:''}
B.forEach(b=>b.onclick=()=>{b.classList.toggle('on');sync()});setTimeout(()=>{const v=(h.value||'').split(',');B.forEach(b=>{if(v.includes(b.dataset.a))b.classList.add('on')});if(h.value)r.textContent=`You know ${v.filter(Boolean).length} of ${B.length}.`},2000)})();</script>'''
TB=('{"kind": "after", "anchor": "#wu_end", "html": "<div class=\\"tbs\\"><div class=\\"tbh\\">🎙 0 · Warm-up: Slack shorthand · 0–7 min</div>'
 '<div class=\\"tl you\\"><span class=\\"w\\">You</span> Hi Taras! Today: Slack. 0A – tap the abbreviations you already use or understand. Tell me what they mean. Don&#x27;t check yet.</div>'
 '<div class=\\"tl st\\"><span class=\\"w\\">Taras</span> (taps; usually FYI, ETA, LGTM, IMO are known)</div>'
 '<div class=\\"tl note\\"><span class=\\"w\\">✏️</span> Diagnose only – no corrections here. Note the ones he didn&#x27;t tap.</div>'
 '<div class=\\"tl you\\"><span class=\\"w\\">You</span> 0B – real Slack lines. Read each one, guess the meaning aloud FROM THE CONTEXT, then choose. Start with the ones you didn&#x27;t tap.</div>'
 '<div class=\\"tl ans\\"><span class=\\"w\\">Answers</span> FYI for your information · EOD by the end of the working day · ack noted · OOO out of office · PTAL please take a look · WIP work in progress · EOW by the end of the week · TL;DR the short version · +1 I agree · IMO in my opinion · nit a small comment · LGTM looks good to me · ETA when will it be ready</div>'
 '<div class=\\"tl you\\"><span class=\\"w\\">You</span> What helped you guess? (the context: &quot;by …&quot; = time, &quot;don&#x27;t merge it yet&quot; = not finished…) That&#x27;s how you&#x27;ll decode new ones at Northwind.</div>'
 '<div class=\\"tl you\\"><span class=\\"w\\">You</span> 0C – sort them by job. Fast.</div>'
 '<div class=\\"tl ans\\"><span class=\\"w\\">Answers</span> ⏰ when? EOD, EOW, ETA · 📍 my status OOO, WIP · 💬 quick reply ack, +1, IMO, LGTM · 📢 read / look FYI, PTAL, TL;DR, nit</div>'
 '<div class=\\"tl you\\"><span class=\\"w\\">You</span> 0D – which three will you really use this week? A sentence with each about your real team.</div>'
 '<div class=\\"tl st\\"><span class=\\"w\\">Taras</span> (e.g. I&#x27;ll be OOO on Friday. / PTAL at my PR. / The doc is still WIP.)</div>'
 '<div class=\\"tl note\\"><span class=\\"w\\">✏️</span> Push for natural word order: &quot;by EOD&quot;, &quot;I&#x27;m OOO on…&quot;, &quot;PTAL at…&quot;, &quot;Any ETA?&quot;</div></div>"}')
for P in sys.argv[1:]:
    s=open(P).read()
    if 'data-k="gx_1"' in s: print("skip",P); continue
    a=s.find('<p class="ins"><b class="x">0</b> <b>Warm-up · Slack shorthand.</b>'); b=s.find('<div id="wu_end"></div>')+len('<div id="wu_end"></div>')
    assert a>0 and b>a,P
    s=s[:a]+A+B+C+s[b:]
    s=re.sub(r'<script id="skjs">.*?</script>','',s,flags=re.S)
    s=s.replace('</main>',JS+'</main>',1)
    # WD: no duplicate decoding -> speaking
    i=s.find('<b>Real Slack.</b>'); j=s.find('<div class="ctl"><button class="btn" onclick="chkSet(\'sd\')">',i); j2=s.find('</div>',s.find('id="r_sd"',j))+len('</div>')
    sec=s[i:j2]; ch=sec[sec.find('<div class="chat">'):sec.find('<div class="row">')]
    newwd=('<b>Real Slack.</b> Your first morning in <b>#platform</b> at Northwind. Mark calls you before you’ve read the thread: '
     '<i>“Taras, what’s going on in #platform?”</i> <b>Tell him on the call</b> — in full English, no abbreviations (on a call nobody says “PTAL”).</p>'+ch)
    s=s[:i]+newwd+s[j2:]
    k=s.find('const KEY='); e=s.find('};',k); K=json.loads(s[k+10:e+1])
    K={x:v for x,v in K.items() if not x.startswith('sd_')}
    K.update({f"gx_{n}":[c] for n,(a_,ctx,c,w,cat) in enumerate(Q,1)}); K.update({f"ct_{n}":[cat] for n,(a_,ctx,c,w,cat) in enumerate(Q,1)})
    s=s[:k+10]+json.dumps(K,ensure_ascii=False)+s[e+1:]
    s=s.replace('"sd": "vocabulary"','"gx": "vocabulary", "ct": "vocabulary"')
    if '"anchor": "#wu_end"' in s:
        k=s.find('{"kind": "after", "anchor": "#wu_end"'); e=s.find('"}',k)+2; s=s[:k]+TB+s[e:]
        k=s.find('🎙 WD–WE · Real Slack'); a2=s.rfind('{"kind"',0,k); e=s.find('"}',k)+2
        s=s[:a2]+('{"kind": "after", "anchor": "#mse", "html": "<div class=\\"tbs\\"><div class=\\"tbh\\">🎙 WD–WE · Real Slack · 4 min</div>'
          '<div class=\\"tl you\\"><span class=\\"w\\">You</span> I&#x27;m Mark. I call you: &quot;Taras, what&#x27;s going on in #platform?&quot; Tell me – in full English, no abbreviations.</div>'
          '<div class=\\"tl st\\"><span class=\\"w\\">Taras</span> (The release has moved to Thursday, you want NW-214 reviewed by the end of the day, Sam is out of office tomorrow and asked me to take a look…)</div>'
          '<div class=\\"tl note\\"><span class=\\"w\\">✏️</span> Listen for: by the end of the day · out of the office · take a look · still in progress · by the end of the week · in short · Olena agrees · in her opinion · small comments · looks good · when it will be ready.</div>'
          '<div class=\\"tl you\\"><span class=\\"w\\">You</span> WE – now back to Slack: reply to Mark with three abbreviations. Spread them out, not all in one sentence.</div></div>"}')+s[e:]
        s=s.replace("0 · Warm-up: Slack shorthand · 0–4 min","0 · Warm-up: Slack shorthand · 0–7 min")
    open(P,"w").write(s); print("patched",P)
