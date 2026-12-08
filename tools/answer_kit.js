(function(){
if(typeof KEY==="undefined")return;
const Q=new URLSearchParams(location.search),VW=Q.has("view")||Q.has("teacher");
const nz=s=>String(s==null?"":s).toLowerCase().replace(/[’`]/g,"'").replace(/\s+/g," ").replace(/[.!?]+$/,"").trim();
const REV=new Set(),CHK=new Set(),TR={};let quiet=false;
const pre=k=>k.replace(/_[^_]+$/,"");
const keysOf=p=>Object.keys(KEY).filter(k=>pre(k)===p);
const els=k=>[...document.querySelectorAll('[data-k="'+k+'"]')].filter(e=>/^(INPUT|SELECT|TEXTAREA)$/.test(e.tagName)&&e.type!=="hidden");
const val=k=>{const e=els(k);if(!e.length)return null;if(e[0].type==="radio"){const c=e.find(x=>x.checked);return c?c.value:""}return e[0].value};
const good=k=>{const v=val(k);return v!=null&&KEY[k].some(x=>nz(x)===nz(v))};
const filled=k=>{const v=val(k);return v!=null&&String(v).trim()!==""};
const st=document.createElement("style");st.textContent=".g.shown,select.g.shown{background:#fff6e0!important;border-color:#e0a526!important;color:#7a5200!important}.fb.rev{display:block!important;background:#fff6e0;border-left:3px solid #e0a526;color:#7a5200}.akshow{margin-left:8px;background:#fff;border:1.5px solid #e0a526;color:#7a5200;border-radius:8px;padding:6px 12px;font:inherit;font-size:14px;cursor:pointer}.akshow:hover{background:#fff6e0}.aknote{font-size:13px;color:#7a5200;margin-left:8px}";document.head.appendChild(st);
function answerText(k){return KEY[k][0]}
function paint(k){els(k).forEach(e=>{e.classList.remove("right","wrong","ok","no");e.classList.add("shown");if(e.type==="radio"||e.tagName==="SELECT")e.disabled=true;else e.readOnly=true});
 const f=document.getElementById("fb_"+k);if(f){f.className="fb show rev";const h=f.querySelector(".h")||f;h.innerHTML="👁 Answer shown: <b>"+answerText(k)+"</b>"}}
function reveal(k){const e=els(k);if(!e.length)return;const a=KEY[k];
 if(e[0].type==="radio"){e.forEach(x=>x.checked=a.some(v=>nz(v)===nz(x.value)))}
 else if(e[0].tagName==="SELECT"){const o=[...e[0].options].find(o=>a.some(v=>nz(v)===nz(o.value||o.textContent)));e[0].value=o?(o.value||o.textContent):a[0]}
 else e[0].value=a[0];REV.add(k);paint(k)}
function ctlOf(p){const r=document.getElementById("r_"+p);return r&&r.parentElement}
function after(p,user){const ks=keysOf(p);if(!ks.length)return;ks.forEach(k=>{if(REV.has(k))paint(k)});const nr=ks.filter(k=>REV.has(k)).length,rr=document.getElementById("r_"+p);if(nr&&rr)rr.textContent=rr.textContent.replace(/ ✓ Well done!/,"")+" · 👁 "+nr+" shown";
 if(user&&!VW){CHK.add(p);TR[p]=(TR[p]||0)+1}
 const c=ctlOf(p);if(!c||VW)return;const old=c.querySelector(".akshow");const wrong=ks.filter(k=>!REV.has(k)&&!good(k));
 if(!wrong.length||(TR[p]||0)<1){if(old)old.remove();const n=c.querySelector(".aknote");if(n&&!wrong.length)n.remove();return}
 if(old)return;const b=document.createElement("button");b.type="button";b.className="akshow";b.textContent="👁 Show answer";
 b.title="Shows the right answers. Press ↺ Try again to do the exercise again";
 b.onclick=()=>{if(!b.dataset.sure){b.dataset.sure=1;b.textContent="👁 Sure? Show the answers";return}
  keysOf(p).filter(k=>!REV.has(k)&&!good(k)).forEach(reveal);b.remove();const cb=c.querySelector('button[onclick^="chk"]');if(cb){quiet=true;try{(new Function(cb.getAttribute("onclick")))()}catch(e){}quiet=false}
  const n=document.createElement("span");n.className="aknote";n.textContent="👁 answers shown · ↺ Try again to do it yourself";c.appendChild(n);if(typeof later==="function")later()};
 const r=document.getElementById("r_"+p);c.insertBefore(b,r)}
Object.getOwnPropertyNames(window).filter(n=>/^chk/.test(n)&&typeof window[n]==="function").forEach(n=>{const f=window[n];
 window[n]=function(){const r=f.apply(this,arguments);try{let p=typeof arguments[0]==="string"?arguments[0]:(n==="chkTF"?"tf":"");if(p)after(p,!quiet)}catch(e){}return r}});
window.akUnreveal=function(p){keysOf(p).forEach(k=>{if(!REV.has(k))return;REV.delete(k);els(k).forEach(e=>{e.classList.remove("shown");e.disabled=false;e.readOnly=false})});TR[p]=0;const c=ctlOf(p);if(c){const n=c.querySelector(".aknote");if(n)n.remove();const o=c.querySelector(".akshow");if(o)o.remove()}};
if(typeof collect==="function"){const oc=collect;window.collect=function(){const a=oc.apply(this,arguments);a._rev=[...REV];a._chk=[...CHK];a._try=TR;return a}}
if(typeof scores==="function"){const os=scores;window.scores=function(){const o=os.apply(this,arguments);REV.forEach(k=>{const p=pre(k);if(o[p]){const m=String(o[p]).split("/");o[p]=Math.max(0,+m[0]-(good(k)?1:0))+"/"+m[1]}});return o}}
function restore(){if(VW)return;const sv=window.save,lt=window.later;quiet=true;try{window.save=function(){};window.later=function(){};
 document.querySelectorAll("button[onclick]").forEach(b=>{const oc=b.getAttribute("onclick");const m=oc.match(/^\s*(chk[A-Za-z]*)\(\s*'([^']+)'/);if(!m)return;const p=m[2],ks=keysOf(p);if(!ks.length)return;
  if(CHK.has(p)||ks.every(filled)){try{(new Function(oc))()}catch(e){}}})}finally{window.save=sv;window.later=lt;quiet=false}}
if(typeof fill==="function"){const of=fill;window.fill=function(a){const r=of.apply(this,arguments);try{a=a||{};REV.clear();(a._rev||[]).forEach(k=>{if(KEY[k]){REV.add(k);paint(k)}});
 (a._chk||[]).concat((a._meta&&a._meta.checked)||[]).forEach(p=>CHK.add(p));Object.assign(TR,a._try||{});if(!VW)setTimeout(restore,0)}catch(e){}return r}}
})();
