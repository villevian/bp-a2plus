"""Bring already-built lesson pages up to date with the Check / Try again / Show answer /
remember-step fixes. Usage: patch_pages.py FILE.html ...  (run on HTML only, not on .py)"""
import sys,re,os
AK=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"answer_kit.js")).read()
NAV_A='document.querySelectorAll("nav button").forEach(b=>b.onclick=()=>{document.querySelectorAll("nav button,.sec").forEach(x=>x.classList.remove("on"));b.classList.add("on");$(b.dataset.s).classList.add("on");scrollTo(0,0)});'
NAV_B=('const _SK="step:"+location.pathname;\n'
 'document.querySelectorAll("nav button").forEach(b=>b.onclick=()=>{document.querySelectorAll("nav button,.sec").forEach(x=>x.classList.remove("on"));b.classList.add("on");$(b.dataset.s).classList.add("on");try{localStorage.setItem(_SK,b.dataset.s)}catch(e){}scrollTo(0,0)});\n'
 '(function(){let s=null;try{s=localStorage.getItem(_SK)}catch(e){}if(!s||!$(s))return;const b=document.querySelector(`nav button[data-s="${s}"]`);if(!b)return;document.querySelectorAll("nav button,.sec").forEach(x=>x.classList.remove("on"));b.classList.add("on");$(s).classList.add("on")})();')
def patch(s):
    did=[]
    a='f.className="fb show "+(ok?"ok":"no");f.querySelector(".h").innerHTML=txt}'
    if a in s: s=s.replace(a,'f.className="fb show "+(ok?"ok":"no");let h=f.querySelector(".h");if(!h){h=document.createElement("div");h.className="h";f.prepend(h)}h.innerHTML=txt}');did.append("fbk")
    a='if(f){f.innerHTML="";f.className='
    if a in s: s=s.replace(a,'if(f){const h=f.querySelector(".h");if(h)h.innerHTML="";else f.innerHTML="";f.className=');did.append("redo")
    a='pref(e.dataset.k)===p&&!e.classList.contains("shown"));const old={};'
    if a in s: s=s.replace(a,'pref(e.dataset.k)===p);const old={};');did.append("filt1")
    s2=re.sub(r'pref\(e\.dataset\.k\)===p\);const old=\{\};(?!if\(window\.akUnreveal\))','pref(e.dataset.k)===p);const old={};if(window.akUnreveal)akUnreveal(p);',s)
    if s2!=s: did.append("filt"); s=s2
    if NAV_A in s and '_SK="step:' not in s: s=s.replace(NAV_A,NAV_B);did.append("nav")
    if '<script id="ak">' in s:
        s2=re.sub(r'<script id="ak">.*?</script>',lambda m:'<script id="ak">'+AK+'</script>',s,count=1,flags=re.S)
        if s2!=s: did.append("ak"); s=s2
    return s,did
if __name__=="__main__":
    for f in sys.argv[1:]:
        if not f.endswith(".html"): continue
        s=open(f,errors="ignore").read();n,d=patch(s)
        if n!=s: open(f,"w").write(n); print(f,",".join(d))
