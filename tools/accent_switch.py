"""British / American voice switch for a student page (Vale, 16.12, Larysa).
ACC_JS goes into extra_js. It sets window.bpAccent, which good_voice.py honours, keeps the choice
in localStorage("bp_accent"), and shows a quiet note when the device has no voice with that accent.
Defines say1(t) too, so pages using vcard's say1 speak with the chosen accent."""
ACC_JS = r"""let voxLang=(()=>{try{return localStorage.getItem("bp_accent")||"en-GB"}catch(e){return "en-GB"}})();window.bpAccent=voxLang;
function accVoice(){const vs=(window.speechSynthesis?speechSynthesis.getVoices():[])||[];const n=x=>(x.lang||"").replace("_","-").toLowerCase();const want=voxLang.toLowerCase();
const exact=vs.filter(x=>n(x)===want);if(exact.length)return {v:exact.find(x=>x.localService)||exact[0],ok:true};
const en=vs.filter(x=>/^en/.test(n(x)));return {v:en[0]||null,ok:false,none:!vs.length}}
function accNote(){const e=document.getElementById("accnote");if(!e)return;const r=accVoice();
e.textContent=(r.ok||r.none)?"":(voxLang==="en-GB"?"На цьому пристрої немає британського голосу, тому звучить інший англійський.":"На цьому пристрої немає американського голосу, тому звучить інший англійський.")}
function setAccent(a){voxLang=a;window.bpAccent=a;try{localStorage.setItem("bp_accent",a)}catch(e){}document.querySelectorAll("#accsw button").forEach(b=>b.classList.toggle("on",b.dataset.a===a));accNote()}
function say1(t){try{speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t);u.lang=voxLang;u.rate=.9;const r=accVoice();if(r.v)u.voice=r.v;speechSynthesis.speak(u)}catch(e){}}
document.head.insertAdjacentHTML("beforeend",`<style>
#accsw{position:fixed;right:14px;bottom:14px;z-index:60;background:#fff;border:1px solid #e3e6ea;border-radius:12px;box-shadow:0 2px 10px rgba(0,0,0,.08);padding:6px 8px;font-size:13.5px;max-width:250px}
#accsw .t{color:#5f6b72;margin-right:4px}#accsw button{border:1px solid #d6dbe0;background:#f7f8fa;color:#333;border-radius:8px;padding:4px 10px;margin:0 2px;cursor:pointer;font:inherit}
#accsw button.on{background:#e6f5f5;border-color:#3fa9ad;color:#16696c;font-weight:600}#accnote{display:block;color:#8a8b8d;font-size:12px;margin-top:4px}#accnote:empty{display:none}
</style>`);
document.body.insertAdjacentHTML("beforeend",'<div id="accsw"><span class="t">🔊 Accent:</span><button type="button" data-a="en-GB" onclick="setAccent(\'en-GB\')">British</button><button type="button" data-a="en-US" onclick="setAccent(\'en-US\')">American</button><span id="accnote"></span></div>');
setAccent(voxLang);if(window.speechSynthesis)speechSynthesis.addEventListener("voiceschanged",accNote);
"""
