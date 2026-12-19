"""Natural-voice filter for browser speech: picks a good English voice or stays silent.
If a page sets window.bpAccent ("en-GB" / "en-US"), a voice of that accent is used first (accent_switch.py).
Import GV into generators, or run:  python3 good_voice.py <repo_dir>  to inject into every page that uses speechSynthesis."""
import sys,glob
GV='<script>/*good-voice*/(function(){if(!window.speechSynthesis)return;const S=speechSynthesis,orig=S.speak.bind(S);\nconst PREF=[/Google US English/i,/Google UK English Female/i,/Microsoft (Aria|Jenny|Sonia|Libby|Ava|Emma).*(Online|Natural)/i,/(Premium|Enhanced|Natural)/i,/^Samantha/i,/^Daniel/i,/^Karen/i,/^Serena/i,/^Moira/i];\nfunction best(){const vs=S.getVoices().filter(v=>/^en/i.test(v.lang));const A=window.bpAccent;if(A){const al=vs.filter(x=>x.lang.replace(/_/g,"-").toLowerCase()===A.toLowerCase());for(const r of PREF){const v=al.find(x=>r.test(x.name));if(v)return v}if(al.length)return al.find(x=>x.localService)||al[0]}for(const r of PREF){const v=vs.find(x=>r.test(x.name));if(v)return v}return null}\nS.speak=function(u){const v=best();if(!v)return;u.voice=v;u.lang=v.lang;if(u.rate>0.95)u.rate=0.95;orig(u)};S.getVoices();})();</script>'
def inject(h):
    if 'speechSynthesis' not in h or '/*good-voice*/' in h: return h
    return h.replace('</head>',GV+'</head>',1) if '</head>' in h else GV+h
if __name__=='__main__':
    n=0
    for f in glob.glob(sys.argv[1]+'/**/*.html',recursive=True):
        h=open(f,errors='ignore').read(); g=inject(h)
        if g!=h: open(f,'w').write(g); n+=1
    print(n,'pages updated')
