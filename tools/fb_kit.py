"""Feedback kit for student dashboards (index.html of every student cabinet).

Adds two ways to reach lesson feedback, without touching anything else on the page:
  1. a "Lesson feedback" card inside the big hero frame with the video-call illustration (#gh .gf):
     latest feedback + All feedback;
  2. a "My lesson feedback" card at the top of My progress (#progress): every feedback, newest first.
  Dashboards without the glass hero / My progress (e.g. ge-anna's simple list) get the same card at the top of <main>.

The list of feedbacks is read at runtime from feedback/index.html (links like href="2026-12-28.html"),
so the block holds nothing student-specific and stays correct when a dashboard is copied to another student.
New feedback appears by itself as soon as feedback/index.html links it.

Usage:
  python3 fb_kit.py path/to/index.html [more index.html ...]   # inject or refresh in place (idempotent)
  import fb_kit; html = fb_kit.apply(html)                     # used by build_student_home.py
"""
import re, sys

START, END = "<!-- fb-kit:start -->", "<!-- fb-kit:end -->"

KIT = START + r'''
<style>
.fbk-hero{position:absolute;top:0;left:0;z-index:2;max-width:210px;border-radius:20px;padding:10px 12px;background:rgba(255,255,255,.9);
 -webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border:1px solid rgba(17,19,42,.08);box-shadow:0 10px 26px -12px rgba(40,36,110,.35);font-size:12px;color:var(--mut,#6b7080)}
.fbk-hero small{display:block;font-size:12px;font-weight:600;color:var(--mut,#6b7080);margin-bottom:6px}
.fbk-hero a{display:block;text-decoration:none;border-radius:12px;font-weight:600;line-height:1.25}
.fbk-hero .fbk-new{background:var(--acc2,#eef3ff);color:var(--accd,#3b5bdb);border:1.5px solid var(--acc,#3b5bdb);padding:8px 12px;font-size:14px;min-height:40px}
.fbk-hero .fbk-new:hover{background:#fff}
.fbk-hero .fbk-new span{display:block;font-size:11.5px;font-weight:500;color:var(--ink,#1f2a44)}
.fbk-hero .fbk-all{color:var(--ink,#1f2a44);padding:7px 2px 0;font-size:13px}
.fbk-hero .fbk-all:hover,.fbk-card .fbk-all:hover,.fbk-top .fbk-all:hover{text-decoration:underline}
.fbk-card{margin-bottom:14px}
.fbk-card h3,.fbk-top h3{display:flex;align-items:center;gap:8px;margin-top:0}
.fbk-card .fbk-sub,.fbk-top .fbk-sub{margin:0 0 12px;color:var(--mut,#6b7080);font-size:14px}
.fbk-list{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px}
.fbk-chip{display:flex;flex-direction:column;justify-content:center;min-width:86px;min-height:52px;padding:8px 12px;border-radius:14px;text-decoration:none;
 background:#fff;border:1.5px solid rgba(17,19,42,.12);color:var(--ink,#1f2a44)}
.fbk-chip b{font-size:15px}.fbk-chip span{font-size:12px;color:var(--mut,#6b7080)}
.fbk-chip.fbk-last{background:var(--acc2,#eef3ff);border-color:var(--acc,#3b5bdb);box-shadow:0 0 0 1px var(--acc,#3b5bdb)}
.fbk-chip.fbk-last span{color:var(--accd,#3b5bdb)}
.fbk-chip:hover{border-color:var(--ink,#1f2a44)}
.fbk-card .fbk-all,.fbk-top .fbk-all{display:inline-flex;align-items:center;min-height:44px;font-weight:600;color:var(--ink,#1f2a44);text-decoration:none}
.fbk-top{display:block;background:#fff;border:1px solid #e3e5e8;border-radius:12px;padding:16px;margin-bottom:12px}
@media(max-width:760px){.fbk-hero{max-width:170px;padding:8px 10px}.fbk-hero .fbk-new{font-size:13px;padding:8px 10px}}
@media(prefers-reduced-transparency:reduce){.fbk-hero{background:#fff;-webkit-backdrop-filter:none;backdrop-filter:none}}
</style>
<script>
(function(){
 var FB=[], DONE=false;
 function q(s){return document.querySelector(s)}
 function nice(d,o){var t=new Date(d+"T12:00:00");return isNaN(t)?d:t.toLocaleDateString("en-GB",o)}
 function url(d){return "feedback/"+d+".html"}
 function heroHtml(){
  var last=FB[0];
  return '<div class="fbk-hero" aria-label="Lesson feedback"><small>📝 Lesson feedback</small>'+
   (last?'<a class="fbk-new" href="'+url(last)+'">Latest feedback<span>'+nice(last,{weekday:"short",day:"numeric",month:"short"})+'</span></a>'
        :(DONE?'<span style="display:block;color:var(--ink,#1f2a44);font-size:13px">It appears here after your lesson</span>':''))+
   '<a class="fbk-all" href="feedback/index.html">All feedback →</a></div>';
 }
 function listHtml(top){
  var chips=FB.map(function(d,i){return '<a class="fbk-chip'+(i===0?' fbk-last':'')+'" href="'+url(d)+'"><b>'+nice(d,{day:"numeric",month:"short"})+'</b><span>'+(i===0?'Latest · ':'')+nice(d,{weekday:"short"})+'</span></a>'}).join("");
  return '<h3>📝 My lesson feedback</h3><p class="fbk-sub">After every lesson: what went well, what to work on next, and your materials.</p>'+
   (chips?'<div class="fbk-list">'+chips+'</div>':(DONE?'<p class="fbk-sub">Your first feedback will appear here after the lesson.</p>':''))+
   '<a class="fbk-all" href="feedback/index.html">All feedback · calendar →</a>';
 }
 function paint(){
  var gf=q("#gh .gf");
  if(gf){ var o=gf.querySelector(".fbk-hero"); if(o)o.outerHTML=heroHtml(); else gf.insertAdjacentHTML("beforeend",heroHtml()); }
  var c=document.getElementById("fbkCard");
  if(!c){
   var pr=document.getElementById("progress");
   c=document.createElement("div"); c.id="fbkCard";
   if(pr){ c.className="card fbk-card"; pr.insertAdjacentElement("afterend",c); }
   else if(!gf){ var m=q("main")||document.body; c.className="fbk-top"; m.insertBefore(c,m.firstChild); }
   else c=null;
  }
  if(c) c.innerHTML=listHtml();
 }
 function start(){
  paint();
  var gh=document.getElementById("gh");
  if(gh&&window.MutationObserver) new MutationObserver(function(){ if(!gh.querySelector(".fbk-hero")) paint(); }).observe(gh,{childList:true});
  fetch("feedback/index.html",{cache:"no-cache"}).then(function(r){return r.ok?r.text():""}).then(function(t){
   var s={},re=/href="(?:\.\/)?(\d{4}-\d{2}-\d{2})\.html"/g,m; while((m=re.exec(t)))s[m[1]]=1;
   FB=Object.keys(s).sort().reverse(); DONE=true; paint();
  }).catch(function(){ DONE=true; paint(); });
 }
 if(document.readyState==="loading") document.addEventListener("DOMContentLoaded",start); else start();
})();
</script>
''' + END


def apply(html):
    """Insert the kit (or replace an older copy) right before the last </body>."""
    html = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", html, flags=re.S)
    i = html.rfind("</body>")
    if i < 0:
        return html + "\n" + KIT + "\n"
    return html[:i] + KIT + "\n" + html[i:]


if __name__ == "__main__":
    for p in sys.argv[1:]:
        h = open(p, encoding="utf-8").read()
        n = apply(h)
        if n != h:
            open(p, "w", encoding="utf-8").write(n)
            print("updated", p)
        else:
            print("unchanged", p)
