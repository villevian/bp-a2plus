"""counter_js from build_b1_4-5.py (importable copy)."""
def counter_js(field, lo, hi, pats):
    return (r"""(function(){const P=%s;const f=document.querySelector('[data-k=%s]');const ch=document.getElementById('chk_%s');const wc=document.getElementById('wc_%s');
ch.innerHTML=P.map(p=>'<span>'+p[0]+'</span>').join('');function u(){const v=(f.value||'').toLowerCase().replace(/[’]/g,"'");const n=(v.match(/\S+/g)||[]).length;let k=0;
[...ch.children].forEach((s,i)=>{const on=P[i][1].some(x=>v.includes(x));s.classList.toggle('on',on);if(on)k++});wc.textContent=n+' words (%d–%d) · '+k+' / '+P.length+' parts of the message'+(n>=%d&&n<=%d&&k>=P.length-1?' ✓':'')}
f.addEventListener('input',u);const old=window.afterFill;window.afterFill=()=>{if(old)old();u()};u()})();""" % (pats, field, field, field, lo, hi, lo, hi))

