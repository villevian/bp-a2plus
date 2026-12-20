"""Taras hw-17 v2: step 2 spoken (recorder), 3B -> Pause & respond, step 5 Hear & fix, Slack removed."""
import re,json,sys
P=sys.argv[1]; s=open(P).read()
assert 'id="pr_1"' not in s, "already patched"
TURNS=json.load(open(sys.argv[2]))
def rep(a,b,cnt=1):
    global s
    assert a in s,("missing",a[:60]); s=s.replace(a,b,cnt)

# --- Slack out ---
rep("before Monday’s Slack lesson","before Monday’s lesson")
rep('<div class="ctx">1 · Slack · #project-alpha</div>','<div class="ctx">1 · In the corridor, before a meeting</div>')
rep('<div class="ctx">4 · LinkedIn message</div>','<div class="ctx">4 · Phone call from a recruiter</div>')
rep("Hi! Thanks for connecting. Are you open to new opportunities?","Hi! I found your profile on LinkedIn. Are you open to new opportunities?")
rep("The rest can go to Slack.","The rest can wait till Friday.")

# --- step 2 spoken ---
i=s.find('<section id="s2"'); j=s.find('</section>',i); sec=s[i:j]
sec=re.sub(r'🧭 <b>Your turn to speak\.</b>.*?</div>','🧭 <b>Your turn to speak.</b> Read each situation and <b>say your answer out loud</b>: 1–3 sentences, at least one phrase from the box. Press 🎙 <b>Record</b>, speak, press <b>Stop</b> and listen to yourself. Then compare with a model answer.</div>',sec,count=1,flags=re.S)
sec=sec.replace('<b>Write your line in the dialogue.</b>','<b>Say your line in the dialogue.</b>')
def rec(m):
    k=m.group(1); return f'<div class="rec" data-for="{k}"></div><input type="hidden" class="g" data-k="{k}">'
sec,n=re.subn(r'<textarea class="g" data-k="(w2_\d+)"[^>]*></textarea>',rec,sec); assert n==7,n
s=s[:i]+sec+s[j:]

# --- 3B -> Pause & respond ---
i=s.find('<section id="s3"'); j=s.find('</section>',i); sec=s[i:j]
a=sec.find('<p class="ins" style="margin-top:22px"><b class="x">3B</b>'); b=sec.find('<p class="ins" style="margin-top:22px"><b class="x">3C</b>')
assert a>0 and b>a
STOPS=[(4,"Say it’s not really your thing. Use: <b>social embarrassment</b>"),
 (14,"Agree and tell her about your team lead. Use: <b>keep it simple</b>, <b>look up to</b>"),
 (16,"Tell her about your problem with criticism. Use: <b>latch onto</b>"),
 (22,"Agree and promise to write to her. Use: <b>follow up with</b>"),
 (25,"Tell her your idea. Use: <b>come up with</b>"),
 (27,"Say you’ve never given a talk and you want something short. Use: <b>ease your way into</b>"),
 (29,"Agree and say what you will do next. Use: <b>look up</b>")]
rows=[]
for n,(mi,hint) in enumerate(STOPS,1):
    ma,mb,mt=TURNS[mi]; ja,jb,jt=TURNS[mi+1]
    rows.append(f'''<div class="row pr"><b>{n}</b> <button class="btn l" onclick="seg({ma},{mb},this)">▶ Megan</button> <span class="hint">{hint}</span>
<div class="rec" data-for="pr_{n}"></div><input type="hidden" class="g" data-k="pr_{n}" id="pr_{n}">
<button class="btn l" style="margin-top:6px" onclick="seg({ja},{jb},this);this.nextElementSibling.classList.add('show')">▶ Hear what Jake said</button><div class="model">Jake: {jt}</div></div>''')
new=('<p class="ins" style="margin-top:22px"><b class="x">3B</b><b>Pause &amp; respond. You are Jake.</b> Press <b>▶ Megan</b> — the audio stops after her line. '
 'Answer her out loud as Jake (record it), using the phrase in the hint. Then press <b>▶ Hear what Jake said</b> and compare. Don’t look at the script.</p>'+"".join(rows))
sec=sec[:a]+new+sec[b:]
s=s[:i]+sec+s[j:]

# --- step 5 Hear & fix ---
rep("🧭 <b>Your mistakes from the lesson.</b> Write each sentence correctly first. Then open <b>Why?</b> next to it and check the explanation.",
    "🧭 <b>Your mistakes from the lesson.</b> Press ▶, listen to the sentence and <b>say it correctly out loud</b>. Then write it and press Check. After Check you can hear the correct sentence. Open <b>Why?</b> for the explanation.")
rep("I am not use Slack at home.","I am not use Telegram for work.")
rep("I don’t use</b>","I don’t use</b>") if "I don’t use</b>" in s else None
s=s.replace("I don't use Slack at home.","I don't use Telegram for work.").replace("I do not use Slack at home.","I do not use Telegram for work.")
for n in range(1,8):
    s,c=re.subn(rf'(<div class="row"><b>{n}</b> )(<s style="color:#a33">)',rf'\1<button class="btn l" style="padding:2px 10px" onclick="clip(\'audio/hw17-e{n}-wrong.mp3\')">▶</button> \2',s,count=1); assert c==1,n
    s,c=re.subn(rf'(<input class="g" data-k="e_{n}"[^>]*>)',rf'\1 <button class="btn l eright" style="display:none;padding:2px 10px" onclick="clip(\'audio/hw17-e{n}-right.mp3\')">▶ Hear it right</button>',s,count=1); assert c==1,n

# --- keys: drop old 3B ---
k=s.find('const KEY='); e=s.find('};',k); K=json.loads(s[k+10:e+1])
K={x:v for x,v in K.items() if not re.match(r'r_\d+$',x)}
s=s[:k+10]+json.dumps(K,ensure_ascii=False)+s[e+1:]
s=s.replace('"r": "listening", ','"pr": "speaking", ')
w=s.find('window.WHY=')
if w>0:
    e2=s.find('};',w); W=json.loads(s[w+11:e2+1]); W={x:v for x,v in W.items() if not re.match(r'r_\d+$',x)}
    s=s[:w+11]+json.dumps(W,ensure_ascii=False)+s[e2+1:]

# --- JS ---
JS=r'''<style>.rec{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-top:8px}.rec .on{background:#c0392b!important;color:#fff!important}.rec .st{font-size:14px;color:#2e7d4f}.pr{padding:12px 0}</style>
<script id="speakkit">
(function(){
const AU=document.querySelector('#s3 audio');let A=null,stopAt=0,raf=0,cur=null;
function stop(){if(A){A.pause()}cancelAnimationFrame(raf);if(cur){cur.textContent=cur.dataset.t;cur=null}}
window.seg=function(a,b,btn){if(AU)AU.pause();if(!A){A=new Audio(AU?AU.getAttribute('src'):'audio/hw17-meetup.mp3');A.preload='auto'}
 if(cur===btn){stop();return}stop();cur=btn;btn.dataset.t=btn.dataset.t||btn.textContent;btn.textContent='■ Stop';
 const go=()=>{A.currentTime=a;A.play();stopAt=b;const tick=()=>{if(A.currentTime>=stopAt||A.paused){stop();return}raf=requestAnimationFrame(tick)};raf=requestAnimationFrame(tick)};
 if(A.readyState>=1)go();else A.addEventListener('loadedmetadata',go,{once:true}),A.load()};
let C=null;window.clip=function(u){stop();if(C)C.pause();C=new Audio(u);C.play()};
const NOREC=!(navigator.mediaDevices&&window.MediaRecorder);
document.querySelectorAll('.rec').forEach(box=>{const k=box.dataset.for,h=document.querySelector(`input[data-k="${k}"]`);
 box.innerHTML=NOREC?'<span class="hint">🎙 Your browser can’t record here — say it out loud, then tick:</span> <button class="btn l r1">✓ I said it</button> <span class="st"></span>':'<button class="btn l r1">🎙 Record</button><button class="btn l r2" style="display:none">▶ Listen to me</button><span class="st"></span>';
 const b1=box.querySelector('.r1'),b2=box.querySelector('.r2'),st=box.querySelector('.st');let mr=null,url=null,chunks=[],pl=null;
 const mark=()=>{h.value='said';h.dispatchEvent(new Event('input',{bubbles:true}));st.textContent='✓ done'};
 window._recMark=window._recMark||[];window._recMark.push(()=>{if(h.value)st.textContent='✓ done earlier'});
 b1.onclick=async()=>{if(NOREC){mark();return}
  if(mr&&mr.state==='recording'){mr.stop();return}
  try{const ms=await navigator.mediaDevices.getUserMedia({audio:true});chunks=[];mr=new MediaRecorder(ms);
   mr.ondataavailable=e=>chunks.push(e.data);mr.onstop=()=>{ms.getTracks().forEach(t=>t.stop());if(url)URL.revokeObjectURL(url);url=URL.createObjectURL(new Blob(chunks,{type:mr.mimeType}));b1.textContent='🎙 Record again';b1.classList.remove('on');b2.style.display='';mark()};
   mr.start();b1.textContent='■ Stop';b1.classList.add('on');stop()}catch(e){st.textContent='Allow the microphone, or just say it out loud.';box.insertAdjacentHTML('beforeend',' <button class="btn l">✓ I said it</button>');box.lastElementChild.onclick=mark}};
 if(b2)b2.onclick=()=>{if(pl)pl.pause();pl=new Audio(url);pl.play()};});
setTimeout(()=>(window._recMark||[]).forEach(f=>f()),2500);
document.addEventListener('click',e=>{const b=e.target.closest('#s2 button[onclick^="model("]');if(!b||VIEW)return;const d=b.closest('.dlg');const h=d&&d.querySelector('input[type=hidden].g');
 if(h&&!h.value){e.stopImmediatePropagation();e.preventDefault();let w=d.querySelector('.mgate2');if(!w){w=document.createElement('span');w.className='hint mgate2';w.style.marginLeft='10px';b.after(w)}w.textContent='🎙 Say and record your answer first.'}},true);
addEventListener('load',()=>{const _cs=window.chkSet;if(!_cs)return;window.chkSet=function(p){const r=_cs.apply(this,arguments);if(p==='e')document.querySelectorAll('.eright').forEach(x=>x.style.display='');return r}});
})();
</script>'''
rep('</main>',JS+'</main>')
open(P,'w').write(s); print("patched")
