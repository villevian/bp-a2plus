# -*- coding: utf-8 -*-
"""Shared blocks for B1 Unit 2 (2.3, 2.4): letter matching, FCE task types, topic-grouped grammar, speaking games."""
import json
from bp_page import page, fb, inp, ta, ctl, radios, SELF
class Kit:
    def __init__(s): s.K={}; s.W={}; s.SK={}; s.G={}
    def add(s,k,ans,why=""):
        s.K[k]=ans if isinstance(ans,list) else [ans]
        if why: s.W[k]=why
def bsec(t,sub=""): return '<div class="bsec">%s%s</div>'%(t,' <span class="sub">%s</span>'%sub if sub else "")
def ins(n,t,l=""): return '<p class="ins"><b class="x">%s</b>%s%s</p>'%(n,"<b>%s</b> "%l if l else "",t)
def ex0(t): return '<div class="row ex0"><span class="w">0</span>%s</div>'%t
HOME='<div class="homeb">🏠 <b>Do this at home before the lesson.</b> In class we only talk about it.</div>'
def open_(q,k,ans,h=54,n=""):
    return '<p class="ins">%s%s</p>%s<button class="btn l" onclick="model(\'m_%s\')" style="margin-top:6px">Show answer</button><div class="model" id="m_%s">%s</div>'%('<span class="q">%s</span>'%n if n else "",q,ta(k,"",h),k,k,ans)
def letters(K,p,left,right,skill=None,w=54):
    """two columns: numbered items with a letter box, lettered options. left=[(text,answer(s),why)]"""
    r="";
    for i,(t,a,y) in enumerate(left,1):
        k="%s_%d"%(p,i); K.add(k,a,y); r+='<div class="row">%s <span class="w" style="min-width:24px">%d</span>%s%s</div>'%(inp(k,w,"…"),i,t,fb(k))
    if skill: K.SK[p]=skill
    o="".join('<div class="lo"><b>%s</b> %s</div>'%x for x in right)
    return '<div class="lm"><div>%s</div><div class="los">%s</div></div>%s'%(r,o,ctl(p))
def gaps(K,p,text,ans,skill=None,w=130,hints=None,roots=None):
    """text with {1} {2}…; ans=[(answers,why)]"""
    for i,(a,y) in enumerate(ans,1):
        k="%s_%d"%(p,i); K.add(k,a,y)
        f='<span class="gp"><sup>%d</sup>%s%s</span>'%(i,inp(k,w,hints[i-1] if hints else "…"),' <b class="rt">%s</b>'%roots[i-1] if roots else "")
        text=text.replace("{%d}"%i,f)
    if skill: K.SK[p]=skill
    return '<div class="txt">%s</div>%s%s'%(text,"".join(fb("%s_%d"%(p,i)).replace('<span class="h">','<sup>%d</sup> <span class="h">'%i) for i in range(1,len(ans)+1)),ctl(p))
def mcq(K,p,qs,skill=None):
    """FCE 4 options. qs=[(question,[A,B,C,D],index,why)]"""
    r=""
    for i,(q,o,a,y) in enumerate(qs,1):
        k="%s_%d"%(p,i); K.add(k,o[a],y)
        r+='<div class="mq"><p class="ins"><span class="q">%d</span>%s</p>%s%s</div>'%(i,q,radios(k,[(x,x) for x in o]),fb(k))
    if skill: K.SK[p]=skill
    return r+ctl(p,"chkRad")
def topic(K,p,label,rule,zero,items):
    """grammar grouped by topic: label at the side, rule, item 0, typed answers. items=[(before,verb,after,answers,why)]"""
    r=ex0(zero)
    for i,(b,v,a,ans,y) in enumerate(items,1):
        k="%s_%d"%(p,i); K.add(k,ans,y); r+='<div class="row"><span class="w">%d</span>%s %s %s%s</div>'%(i,b,inp(k,170,"(%s)"%v),a,fb(k))
    K.SK[p]="grammar:"+label
    return '<div class="tp"><div class="tl_">%s</div><div><div class="ru">%s</div>%s%s</div></div>'%(label,rule,r,ctl(p))
def deck(K,gid,title,how,cards,sec=60):
    K.G[gid]=cards
    return ('<div class="gm" id="gm_%s"><h3>%s</h3><p>%s</p><div class="gc" id="gc_%s">Press “New card”.</div><div class="ctl"><button class="btn" onclick="gNew(\'%s\')">New card</button>'
            '<button class="btn l" onclick="gT(\'%s\',%d)">⏱ %d s</button><b class="gt" id="gt_%s"></b><span class="hint" id="gn_%s"></span></div></div>')%(gid,title,how,gid,gid,gid,sec,sec,gid,gid)
def au(f,t,note=""): return '<div class="am"><b>🔊 %s</b> <span class="hint">%s</span><audio controls preload="none" src="audio/%s.mp3"></audio></div>'%(t,note,f)
LISTEN='<p class="hint">👂 <b>How to listen:</b> 1) the whole recording without stopping, only for the main idea; 2) again, with pauses, and write; 3) once more, to check.</p>'
CSS=""".homeb{background:#eaf4ff;border:1px solid #bcd9f5;border-radius:10px;padding:9px 14px;margin:12px 0;font-size:16px}.ex0{background:#f3f8f3}.ex0 .w{color:#2e7d4f}
.lm{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,2fr);gap:10px 28px}.los{align-self:start;background:#fffaf6;border:1.5px solid #f0d3bb;border-radius:8px;padding:10px 14px;position:sticky;top:70px}.lo{padding:4px 0}.lo b{color:#c4642a;margin-right:6px}
.txt{line-height:2.1;background:#fbfbfc;border:1px solid #ececef;border-radius:10px;padding:14px 18px;margin:8px 0}.txt p{margin:0 0 10px}.txt.rd{line-height:1.65}.gp{white-space:nowrap}.rt{color:#c4642a;font-size:14px;letter-spacing:.03em}
.mq{padding:4px 0 8px;border-bottom:1px solid #f0f0f2}.tp{display:grid;grid-template-columns:150px minmax(0,1fr);gap:16px;border:1.5px solid #f0d3bb;border-radius:12px;padding:14px;margin:16px 0}.tl_{background:#fbeadb;color:#a24c17;border-radius:8px;padding:12px;font-weight:600;align-self:start}.ru{background:#fff7e3;border-radius:8px;padding:8px 12px;margin-bottom:6px}
.gm{border:2px dashed #e8894a;border-radius:14px;padding:6px 18px 16px;margin:16px 0;background:#fffdfb}.gm h3{margin:10px 0 4px;color:#a24c17;font-weight:600}.gm p{margin:4px 0}.gc{background:#fff;border:1.5px solid #ecd2bd;border-radius:12px;padding:18px 20px;margin-top:10px;font-size:19px;min-height:96px}.gc small{display:block;color:#6d6e70;font-size:15px;margin-top:8px}.gt{font-size:24px;color:#c4642a;min-width:44px}
.rules{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin:14px 0}.rules>div{border-radius:12px;padding:12px 16px;border:1.5px solid}.rules ul{margin:6px 0 0;padding-left:18px}.rules li{margin:5px 0}.ry{background:#eef8f1;border-color:#a9d8b8!important}.rn{background:#fdf0ef!important;border-color:#eeb9b4!important}.rh{background:#fff7e3;border-color:#f0d692!important}
audio{width:100%;max-width:560px;display:block;margin:6px 0}.am{border:1px solid #f3c9a6;background:#fff6ee;border-radius:10px;padding:10px 14px;margin:10px 0}.am b{color:#c4642a}.vbox{margin:12px 0}.fr{position:relative;padding-top:56.25%;border-radius:10px;overflow:hidden;background:#eee}.fr iframe{position:absolute;inset:0;width:100%;height:100%;border:0}.vw{max-width:680px}
.pp{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}.pp>div{border:1px solid #ececef;background:#fbfbfc;border-radius:10px;padding:12px 16px}.src{font-size:13.5px;color:#6d6e70}table.tk{border-collapse:collapse;margin:8px 0}table.tk td,table.tk th{border:1px solid #d9dadd;padding:7px 14px;text-align:center;font-weight:400}table.tk th{background:#f3f3f5;font-weight:500}
.form{background:#eef7fc;border:2px solid #9cc9e6;border-radius:12px;padding:10px 18px}.route{background:#eef0ff;border:1px solid #d5d8f5;border-radius:12px;padding:12px 16px}.route ol{margin:6px 0 0;padding-left:20px}
@media(max-width:800px){.lm,.tp,.rules,.pp{grid-template-columns:minmax(0,1fr)}.los{position:static}.gp input{max-width:120px}}"""
JS="""const GD=__G__,GO={},GI={};let GTM=null;
function gNew(g){if(!GO[g]||GI[g]>=GO[g].length){GO[g]=GD[g].map((_,i)=>i).sort(()=>Math.random()-.5);GI[g]=0}$("gc_"+g).innerHTML=GD[g][GO[g][GI[g]++]];$("gn_"+g).textContent="card "+GI[g]+" of "+GD[g].length}
function gT(g,s){clearInterval(GTM);const e=$("gt_"+g);e.textContent=s;GTM=setInterval(()=>{s--;e.textContent=s>0?s:"⏰ Stop!";if(s<=0)clearInterval(GTM)},1000)}
document.querySelectorAll("audio").forEach(a=>a.addEventListener("error",()=>{const n=a.parentElement.querySelector(".noa");if(n)n.style.display="block"},true));
{const st=document.createElement("style");st.textContent=__CSS__;document.head.appendChild(st)}"""
def build(path,num,title,tag,out,lesson,code,secs,K,voc,foot=""):
    h=page(num,title,tag,out,lesson,code,secs,K.K,voc,footer=foot,skills=K.SK,extra_js=JS.replace("__G__",json.dumps(K.G,ensure_ascii=False)).replace("__CSS__",json.dumps(CSS)))
    h=h.replace("</body>","<script>window.WHY=%s</script></body>"%json.dumps(K.W,ensure_ascii=False),1)
    open(path,"w",encoding="utf-8").write(h); print("ok",path,len(K.K),"keys")
