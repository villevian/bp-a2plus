"""Taras 1.5: warm-up at the very start — 'Slack shorthand: what do you know?' self-rating + flip cards (meaning + example)."""
import sys
C=[("FYI","for your information","FYI, the release has moved to Thursday."),
   ("EOD","(by the) end of the working day","Please review NW-214 by EOD."),
   ("ack","acknowledged – I’ve seen it, noted","ack, will do 👍"),
   ("OOO","out of office – not working","I’m OOO tomorrow."),
   ("PTAL","please take a look","PTAL at my PR when you have a sec."),
   ("WIP","work in progress – not finished yet","The Q1 doc is still WIP."),
   ("EOW","(by the) end of the week","I’ll share it EOW."),
   ("TL;DR","too long; didn’t read = the short version","TL;DR: stability first."),
   ("+1","I agree / me too","+1, good idea."),
   ("IMO","in my opinion","IMO we should fix the sync job first."),
   ("nit","nitpick – a small, not important comment","Nit: rename this variable."),
   ("LGTM","looks good to me – approved","LGTM, ship it 🚀"),
   ("ETA","estimated time of arrival – when will it be ready?","What’s the ETA for the deploy?")]
cards="".join(f'''<div class="sk" data-i="{i}"><div class="ska">{a}</div><div class="skb"><button data-v="know">👍 I know</button><button data-v="seen">🤔 I’ve seen it</button><button data-v="no">❓ No idea</button></div><input type="hidden" class="g" data-k="kn_{i}"><button class="btn l skf">Flip ↻</button><div class="skm"><b>{m}</b><br><i>{e}</i></div></div>''' for i,(a,m,e) in enumerate(C,1))
NEW=('<p class="ins"><b class="x">0</b> <b>Warm-up · Slack shorthand.</b> In IT teams people write in Slack like this. Do you know these? '
 'For each one: tap 👍 / 🤔 / ❓, <b>say what you think it means</b> — then flip the card and check.</p>'
 '<style>.skg{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:10px;margin:8px 0}.sk{border:1.5px solid #d9dbf3;border-radius:12px;padding:10px 12px;background:#fff}'
 '.ska{font:700 24px "Fira Sans",sans-serif;color:#3f43a8}.skb{display:flex;gap:4px;flex-wrap:wrap;margin:6px 0}.skb button{border:1px solid #e1e2e3;background:#fff;border-radius:14px;padding:2px 8px;font-size:13px;cursor:pointer}'
 '.skb button.on{background:#eef0ff;border-color:#5b5fc7}.skm{display:none;margin-top:6px;font-size:14.5px;line-height:1.4}.sk.open .skm{display:block}.sk.open{background:#f7f7ff}</style>'
 '<div class="skg">'+cards+'</div><div id="skres" class="res" style="margin:6px 0 18px"></div>'
 '<div id="wu_end"></div>')
JS=r'''<script id="skjs">(function(){const res=document.getElementById('skres');if(!res)return;
function upd(){const v=[...document.querySelectorAll('[data-k^="kn_"]')].map(x=>x.value);const k=v.filter(x=>x==='know').length,s=v.filter(x=>x==='seen').length,n=v.filter(x=>x==='no').length;res.textContent=(k+s+n)?`👍 ${k} · 🤔 ${s} · ❓ ${n} of ${v.length} — you'll meet them all in a real Slack thread in W D.`:''}
document.querySelectorAll('.sk').forEach(c=>{const h=c.querySelector('input');c.querySelectorAll('.skb button').forEach(b=>b.onclick=()=>{c.querySelectorAll('.skb button').forEach(x=>x.classList.remove('on'));b.classList.add('on');h.value=b.dataset.v;h.dispatchEvent(new Event('input',{bubbles:true}));upd()});
 c.querySelector('.skf').onclick=()=>c.classList.toggle('open')});
setTimeout(()=>{document.querySelectorAll('.sk').forEach(c=>{const v=c.querySelector('input').value;if(v){const b=c.querySelector(`.skb button[data-v="${v}"]`);b&&b.classList.add('on')}});upd()},2000)})();</script>'''
TB=('{"kind": "after", "anchor": "#wu_end", "html": "<div class=\\"tbs\\"><div class=\\"tbh\\">🎙 0 · Warm-up: Slack shorthand · 0–4 min</div>'
 '<div class=\\"tl you\\"><span class=\\"w\\">You</span> Hi Taras! Today is about Slack. First – quick check. Look at these abbreviations. Which do you know? Which have you seen at work? Don&#x27;t flip yet – tell me what you think each one means.</div>'
 '<div class=\\"tl st\\"><span class=\\"w\\">Taras</span> (taps 👍/🤔/❓ and guesses: FYI, LGTM, ASAP… are usually known; PTAL, ack, nit, TL;DR often not)</div>'
 '<div class=\\"tl you\\"><span class=\\"w\\">You</span> Now flip them one by one. Read the example aloud. Where would you use it – in a team channel or with a client?</div>'
 '<div class=\\"tl ans\\"><span class=\\"w\\">Meanings</span> FYI for your information · EOD end of the working day · ack noted · OOO out of office · PTAL please take a look · WIP work in progress · EOW end of the week · TL;DR the short version · +1 I agree · IMO in my opinion · nit small comment · LGTM looks good to me · ETA when will it be ready</div>'
 '<div class=\\"tl note\\"><span class=\\"w\\">✏️</span> Don&#x27;t teach usage rules yet – that comes in W D with the real thread. Here: just meaning + one example each. Note the ❓ ones – come back to them in W D.</div></div>"}')
for P in sys.argv[1:]:
    s=open(P).read()
    if 'id="wu_end"' in s: print("skip",P); continue
    a='<p class="ins"><b class="x">W</b> <b>Upgrade the message.</b>'
    assert a in s,P; s=s.replace(a,NEW+a,1)
    s=s.replace('<b>Real Slack.</b> This is how people really write in IT teams: short, fast, full of abbreviations. It’s your first morning',
                '<b>Real Slack.</b> Remember the abbreviations from the warm-up? Now see them in a real thread. It’s your first morning')
    s=s.replace('</main>',JS+'</main>',1)
    if '"kind": "open"' in s or '"anchor": "wd"' in s:
        k=s.find('{"kind": "after", "anchor": "wd"'); assert k>0
        s=s[:k]+TB+', '+s[k:]
        s=s.replace("W · Upgrade the message · 3–5 min","W · Upgrade the message · 4–7 min").replace("W · Upgrade it + say it · 5–9 min","W · Upgrade it + say it · 7–10 min")
    open(P,"w").write(s); print("patched",P)
