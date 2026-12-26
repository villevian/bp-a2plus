"""BP A2 · Pavlo · vocabulary drill for any lesson / review (same engine and look as the 8.1 drill he liked; promised 21.12:
"я можу також додати окремий vocabulary drill до кожного ... і до review теж дам vocabulary drill повністю").
Five modes, one per screen: Flashcards (UA↔EN, IPA, 🔊) → Learn (type the missing word in a real sentence) → Match (halves, timer)
→ Write (UA → whole chunk) → Listen & type. Wrong items come back until right. Best results are saved for the teacher (dr_*).
Usage: python3 build_pavlo_drill.py DATA_MODULE NUM "TITLE" OUT.html [CODE]"""
import sys, os, json
from bp_page import page
import importlib
MOD, NUM, TITLE, OUT = sys.argv[1:5]; CODE = sys.argv[5] if len(sys.argv) > 5 else ""
C = importlib.import_module(MOD).C
A1, A2, DK, G2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
D = [{"en": en, "ip": ip, "uk": uk, "ex": ex, "l": l, "r": r, "gw": gw, "g": g} for en, ip, uk, ex, l, r, gw, g in C]
def box(n, title, ins, ua, mid):
    return ('<div class="bsec">%s</div><p class="ins"><b class="x">%s</b>%s</p><p class="hint">🇺🇦 %s</p>' % (title, n, ins, ua) +
            '<div class="dr" id="dr_%s"></div><input type="hidden" class="g" data-k="dr_%s">' % (mid, mid))
secs = [("1 Cards", box("1", "Flashcards", "Look at the card, say the English chunk <b>aloud</b>, then flip. Be honest: <b>Know it</b> or <b>Again</b>. “Again” cards come back.",
                       "Скажіть фразу вголос, потім переверніть картку. Кнопка 🔁 змінює напрямок (UA → EN / EN → UA).", "cards")),
        ("2 Learn", box("2", "Learn", "Type the <b>missing word</b> in the sentence. Press <b>Enter</b>.", "Впишіть пропущене слово. Неправильні речення повернуться наприкінці.", "learn")),
        ("3 Match", box("3", "Match", "Match the two halves of each collocation as fast as you can. 6 rounds — beat your time!", "Клікніть початок, а потім кінець колокації.", "match")),
        ("4 Write", box("4", "Write", "Write the <b>whole chunk</b> in English. Press <b>Enter</b>.", "Пишіть фразу повністю. Якщо впевнені, що відповідь правильна, натисніть «I was right».", "write")),
        ("5 Listen", box("5", "Listen & type", "Listen and type the chunk you hear. 🔊 again — as many times as you need.", "Слухайте й записуйте фразу. Звук — голос вашого браузера.", "listen"))]
XJS = 'document.head.insertAdjacentHTML("beforeend","<style>' + (
    ".dr{max-width:720px;margin:12px 0}.dcard{background:#fff;border:1px solid #dfe3ea;border-radius:18px;padding:26px;min-height:230px;display:flex;flex-direction:column;gap:12px;box-shadow:0 6px 20px rgba(31,42,68,.06)}"
    ".dcard .tag{align-self:flex-start;font-size:12.5px;color:#6b7387;background:#f3f5f9;border-radius:10px;padding:2px 10px}.dcard .big{font-size:26px;font-weight:600;line-height:1.3}"
    ".dcard .ip{color:#6b7387;font-family:Georgia,serif}.dcard .ex{color:#475069;font-style:italic}.dcard .ua{color:#475069;font-size:18px}"
    ".dbar{display:flex;align-items:center;gap:10px;margin:6px 0 10px}.dbar .pg{flex:1;height:8px;background:#e6e9f0;border-radius:4px;overflow:hidden}.dbar .pg i{display:block;height:100%;background:#23824a;width:0;transition:width .25s}.dbar span{font-size:14px;color:#6b7387;white-space:nowrap}"
    ".dbtn{border:0;border-radius:12px;padding:11px 18px;font:600 15px Inter,system-ui,sans-serif;cursor:pointer;min-height:44px;margin:4px 6px 0 0}.b-ink{background:#1f2a44;color:#fff}.b-ok{background:#e7f6ec;color:#23824a}.b-re{background:#fff4e0;color:#b26b00}.b-w{background:#fff;border:1.5px solid #dfe3ea;color:#1f2a44}"
    ".dr input.ti{font-size:19px;padding:10px 12px;border:1.5px solid #cfd5df;border-radius:10px;width:100%;max-width:520px}.dr .good{color:#23824a;font-weight:600}.dr .bad{color:#b42318;font-weight:600}"
    ".mgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:10px}.mt{background:#fff;border:1.5px solid #dfe3ea;border-radius:12px;padding:14px;font-size:16px;cursor:pointer;min-height:58px;text-align:center}"
    ".mt.sel{border-color:#3b7dd8;background:#e3eefb}.mt.ok{visibility:hidden}.mt.no{border-color:#b42318;background:#fdecea}.fin{text-align:center;padding:18px}.fin b{font-size:40px;display:block}"
) + '</style>");'
XJS += "const DR=%s;" % json.dumps(D, ensure_ascii=False)
XJS += r"""
const q$=s=>document.querySelector(s),sh=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const e$=t=>String(t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const nz=s=>String(s||"").toLowerCase().replace(/[’‘`]/g,"'").replace(/–|—/g,"-").replace(/\borganiz/g,"organis").replace(/\banalyz/g,"analys").replace(/[.,!?;:]/g,"").replace(/\s+/g," ").trim();
function say(t){try{const u=new SpeechSynthesisUtterance(t.replace(/A2–B1/,"A2 to B1"));u.lang="en-GB";u.rate=.9;const v=speechSynthesis.getVoices().find(v=>/en-GB/i.test(v.lang));if(v)u.voice=v;speechSynthesis.cancel();speechSynthesis.speak(u)}catch(e){}}
function rec(m,val){const h=q$(`.g[data-k="dr_${m}"]`);if(!h||typeof VIEW!=="undefined"&&VIEW)return;h.value=val;if(typeof later==="function")later()}
function bar(d,t,extra){return `<div class="dbar"><div class="pg"><i style="width:${t?d/t*100:0}%"></i></div><span>${d} / ${t}${extra||""}</span></div>`}
function best(m,score,lower){const h=q$(`.g[data-k="dr_${m}"]`);const old=h&&h.value?parseFloat(h.value):null;if(old==null||(lower?score<old:score>old))return true;return false}
/* 1 Flashcards */
const FC={deck:[],again:[],done:0,total:0,cur:null,open:false,dir:"ua"};
function fcStart(){FC.deck=sh(DR);FC.again=[];FC.done=0;FC.total=DR.length;fcNext()}
function fcNext(){FC.open=false;if(!FC.deck.length&&FC.again.length){FC.deck=sh(FC.again);FC.again=[]}FC.cur=FC.deck.shift()||null;fcDraw()}
function fcDraw(){const el=q$("#dr_cards"),c=FC.cur;if(!c){el.innerHTML=`<div class="dcard fin"><b>🎉</b><p>All ${FC.total} cards — done!</p><button class="dbtn b-ink" onclick="fcStart()">Again from the start</button></div>`;rec("cards","done");return}
 const front=FC.dir==="ua"?`<div class="ua">🇺🇦 ${e$(c.uk)}</div>`:`<div class="big">${e$(c.en)}</div><div class="ip">${e$(c.ip)}</div>`;
 const back=FC.dir==="ua"?`<div class="big">${e$(c.en)}</div><div class="ip">${e$(c.ip)}</div><div class="ex">${e$(c.ex)}</div>`:`<div class="ua">🇺🇦 ${e$(c.uk)}</div><div class="ex">${e$(c.ex)}</div>`;
 el.innerHTML=bar(FC.done,FC.total,FC.again.length?` · again: ${FC.again.length}`:"")+`<div class="dcard"><span class="tag">${e$(c.g)}</span>${front}${FC.open?'<hr style="border:0;border-top:1px dashed #dfe3ea;width:100%">'+back:""}
 <div>${FC.open?`<button class="dbtn b-ok" onclick="fcAct(1)">✓ Know it</button><button class="dbtn b-re" onclick="fcAct(0)">↻ Again</button>`:`<button class="dbtn b-ink" onclick="fcFlip()">Flip</button>`}
 <button class="dbtn b-w" onclick="say(FC.cur.en)">🔊</button><button class="dbtn b-w" onclick="FC.dir=FC.dir==='ua'?'en':'ua';fcDraw()">🔁 ${FC.dir==="ua"?"UA → EN":"EN → UA"}</button></div></div>`}
function fcFlip(){FC.open=true;say(FC.cur.en);fcDraw()}
function fcAct(ok){if(ok)FC.done++;else FC.again.push(FC.cur);fcNext()}
/* 2 Learn (gap) and 4 Write (whole chunk) and 5 Listen share a typing engine */
function TY(id,mode){return{id,mode,deck:[],wrong:[],first:0,done:0,total:0,cur:null,state:"ask",missed:new Set()}}
const TS={learn:TY("dr_learn","learn"),write:TY("dr_write","write"),listen:TY("dr_listen","listen")};
function tyStart(m){const s=TS[m];s.deck=sh(DR);s.wrong=[];s.first=0;s.done=0;s.total=DR.length;s.missed=new Set();tyNext(m)}
function tyNext(m){const s=TS[m];s.state="ask";if(!s.deck.length&&s.wrong.length){s.deck=sh(s.wrong);s.wrong=[]}s.cur=s.deck.shift()||null;tyDraw(m);if(s.cur&&m==="listen")setTimeout(()=>say(s.cur.en),250)}
function gapEx(c){const re=new RegExp("\\b"+c.gw.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")+"\\w*","i");return c.ex.replace(re,"_____")}
function target(m,c){if(m!=="learn")return c.en;const re=new RegExp("\\b"+c.gw.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")+"\\w*","i");const x=c.ex.match(re);return x?x[0]:c.gw}
function tyDraw(m){const s=TS[m],el=q$("#"+s.id),c=s.cur;
 if(!c){const pc=Math.round(s.first/s.total*100);el.innerHTML=`<div class="dcard fin"><b>${pc>=80?"🏆":"💪"}</b><p>First try: <b>${s.first} / ${s.total}</b> (${pc}%)</p><button class="dbtn b-ink" onclick="tyStart('${m}')">Again</button></div>`;
  if(best(m,pc))rec(m,String(pc));return}
 let q="";if(m==="learn")q=`<div class="ua">🇺🇦 ${e$(c.uk)}</div><div class="big" style="font-size:22px">${e$(gapEx(c))}</div>`;
 else if(m==="write")q=`<div class="ua" style="font-size:22px">🇺🇦 ${e$(c.uk)}</div>`;
 else q=`<div><button class="dbtn b-ink" onclick="say(TS.listen.cur.en)">🔊 Play again</button></div>`;
 const tgt=target(m,c);let fb="";
 if(s.state==="ok")fb=`<p class="good">✓ ${e$(c.en)}</p><div class="ip">${e$(c.ip)}</div>`;
 if(s.state==="no")fb=`<p class="bad">✗ Correct: ${e$(m==="learn"?tgt+"  →  "+c.en:c.en)}</p><div class="ip">${e$(c.ip)}</div><div class="ex">${e$(c.ex)}</div>`;
 el.innerHTML=bar(s.done,s.total,s.wrong.length?` · to repeat: ${s.wrong.length}`:"")+`<div class="dcard"><span class="tag">${e$(c.g)}</span>${q}
 <input class="ti" id="ti_${m}" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="${m==="learn"?"the missing word":"type the chunk"}" ${s.state!=="ask"?"disabled":""}>${fb}
 <div>${s.state==="ask"?`<button class="dbtn b-ink" onclick="tyGo('${m}')">Answer ↵</button><button class="dbtn b-w" onclick="tyGo('${m}',1)">I don’t know</button>`:
 `<button class="dbtn b-ink" id="nx_${m}" onclick="tyNext('${m}')">Next ↵</button>${s.state==="no"&&m!=="learn"?`<button class="dbtn b-w" onclick="tyRight('${m}')">I was right</button>`:""}`}</div></div>`;
 const i=q$("#ti_"+m);if(s.state==="ask"){i.value="";i.focus();i.onkeydown=e=>{if(e.key==="Enter"){e.preventDefault();e.stopPropagation();tyGo(m)}}}else{const n=q$("#nx_"+m);n&&n.focus();if(s.last!=null)i.value=s.last}}
function tyGo(m,skip){const s=TS[m],c=s.cur,v=skip?"":q$("#ti_"+m).value;s.last=v;const tgt=target(m,c);
 const ok=!skip&&(nz(v)===nz(tgt)||(m!=="learn"&&nz(v).replace(/^(i'?m |to )/,"")===nz(c.en).replace(/^(i'?m |to )/,"")));
 if(ok){if(!s.missed.has(c.en))s.first++;s.done++;s.state="ok"}else{s.missed.add(c.en);s.wrong.push(c);s.state="no"}tyDraw(m);if(m!=="listen")say(c.en)}
function tyRight(m){const s=TS[m];s.wrong.pop();s.missed.delete(s.cur.en);s.first++;s.done++;s.state="ok";tyDraw(m)}
document.addEventListener("keydown",e=>{if(e.key!=="Enter")return;for(const m in TS){const n=q$("#nx_"+m);if(n&&document.activeElement===n){e.preventDefault();tyNext(m);return}}});
/* 3 Match */
const MT={round:0,rounds:[],t0:0,sel:null,left:0,miss:0,timer:null};
function mtStart(){MT.rounds=[];const d=sh(DR);for(let i=0;i<d.length;i+=6)MT.rounds.push(d.slice(i,i+6));MT.round=0;MT.miss=0;MT.t0=Date.now();clearInterval(MT.timer);MT.timer=setInterval(mtTime,200);mtDraw()}
function mtTime(){const t=q$("#mt_t");if(t)t.textContent=((Date.now()-MT.t0)/1000).toFixed(1)+" s"}
function mtDraw(){const el=q$("#dr_match");if(MT.round>=MT.rounds.length){clearInterval(MT.timer);const t=+((Date.now()-MT.t0)/1000).toFixed(1);
  el.innerHTML=`<div class="dcard fin"><b>⏱</b><p>All ${DR.length} pairs in <b>${t} s</b> · mistakes: ${MT.miss}</p><button class="dbtn b-ink" onclick="mtStart()">Play again</button></div>`;if(best("match",t,true))rec("match",String(t));return}
 const r=MT.rounds[MT.round];MT.left=r.length;MT.sel=null;MT.used=new Set();const tiles=sh(r.flatMap((c,i)=>[{t:c.l,i,s:"l"},{t:c.r,i,s:"r"}]));
 el.innerHTML=`<div class="dbar"><span>Round ${MT.round+1} / ${MT.rounds.length}</span><div class="pg"><i style="width:${MT.round/MT.rounds.length*100}%"></i></div><span id="mt_t"></span></div><div class="mgrid">${tiles.map(x=>`<div class="mt" data-i="${x.i}" data-s="${x.s}">${e$(x.t)}</div>`).join("")}</div>`;
 el.querySelectorAll(".mt").forEach(d=>d.onclick=()=>mtClick(d))}
function mtClick(d){if(d.classList.contains("ok"))return;if(!MT.sel){MT.sel=d;d.classList.add("sel");return}if(MT.sel===d){d.classList.remove("sel");MT.sel=null;return}
 const a=MT.sel;MT.sel=null;a.classList.remove("sel");const R=MT.rounds[MT.round],L=a.dataset.s==="l"?a:d,Rt=a.dataset.s==="l"?d:a;
 const hit=L.dataset.s!==Rt.dataset.s?R.findIndex((c,i)=>!MT.used.has(i)&&c.l===L.textContent&&c.r===Rt.textContent):-1;
 if(hit>=0){MT.used.add(hit);say(R[hit].en);a.classList.add("ok");d.classList.add("ok");if(--MT.left===0){MT.round++;setTimeout(mtDraw,350)}}
 else{MT.miss++;MT.t0-=1000;[a,d].forEach(x=>{x.classList.add("no");setTimeout(()=>x.classList.remove("no"),450)})}}
/* start */
function drStart(){fcStart();tyStart("learn");tyStart("write");q$("#dr_listen").innerHTML=`<div class="dcard fin"><b>🎧</b><p>Turn on your sound.</p><button class="dbtn b-ink" onclick="tyStart('listen')">Start</button></div>`;
 q$("#dr_match").innerHTML=`<div class="dcard fin"><b>⏱</b><p>6 rounds · 6 pairs each · +1 s for every mistake</p><button class="dbtn b-ink" onclick="mtStart()">Start</button></div>`}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",drStart);else drStart();
"""
h = page(NUM, TITLE, "PRACTICE · DRILL", "Drill the %d words and chunks until you know them by heart: cards, learn, match, write, listen." % len(C),
         "BP A2 %s · Drill" % NUM, CODE, secs, {}, None, acc=A1, acc2=A2, dark=DK, grad2=G2,
         footer="Pronunciation: your browser’s voice. ", extra_js=XJS)
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True); open(OUT, "w").write(h)
print("ok drill", len(h))
