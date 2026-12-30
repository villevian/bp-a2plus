# -*- coding: utf-8 -*-
"""Teacher's Book page = the student's lesson page with every answer filled in + a word-for-word script under each exercise.
Usage: python3 make_tbook.py STUDENT_LESSON.html SCRIPT.txt OUT.html "Student name" [--lesson-url URL]
  --lesson-url URL  -> (optional) the published student lesson page, e.g. https://villevian.github.io/bp-larysa/lessons/x/all/lesson.html
                       Every section of the TB then gets a link to the same section on the student's real page (URL#s7),
                       and every script block placed in a section gets that link in its header. Without it the page is built as before.
SCRIPT.txt format:
  @open | title            -> block before the first section
  @after <anchor> | title  -> block after an exercise. anchor = key prefix (c1: after its Check row),
                              a textarea/field key (w1d), an element id (#m5), a section id (s3)
                              or ~Some_text (the first top-level block in a section that contains that text)
  @end | title             -> block after the last section
  You: ... / Kate: ... / Anna: ... / Note: ... / Answers: ...   (one line each)
  Link: s7 | label          -> a link to that section on the student's page (--lesson-url, or lesson.html next to the TB if not given)
  @fill __tickall | all     -> ticks every checkbox that has no data-k (tick lists)
  @fill <key> | model answer -> puts a model answer (green) into an open field that has no KEY (textarea etc.); \n = new line
"""
import sys, re, json, html
args = sys.argv[1:]
LURL = ""
if "--lesson-url" in args:
    i = args.index("--lesson-url"); LURL = args[i + 1]; del args[i:i + 2]
src, scr, out, name = args[:4]
s = open(src, encoding="utf-8").read()
s = re.sub(r'const STUDENT_CODE="[^"]*";', 'const STUDENT_CODE="";', s, count=1)
s = re.sub(r'const LESSON="([^"]*)";', lambda m: 'const LESSON="%s · TB";' % m.group(1), s, count=1)
s = re.sub(r'<title>(.*?)</title>', lambda m: "<title>Teacher’s Book · %s</title>" % m.group(1), s, count=1)
blocks = []; cur = None
for line in open(scr, encoding="utf-8"):
    line = line.rstrip("\n")
    if not line.strip(): continue
    if line.startswith("@"):
        head, _, title = line[1:].partition("|"); parts = head.split()
        cur = {"kind": parts[0], "anchor": parts[1] if len(parts) > 1 else "", "title": title.strip(), "lines": []}; blocks.append(cur); continue
    who, sep, txt = line.partition(": ")
    if not sep: who, txt = "Note", line
    cur["lines"].append([who.strip(), txt])
def render(b):
    rows = []
    for who, txt in b["lines"]:
        if who == "Link":
            sec, _, lab = txt.partition("|"); sec = sec.strip().lstrip("#")
            rows.append('<div class="tl lnk"><a class="tblink" href="%s#%s" target="_blank" rel="noopener">↗ %s on %s’s lesson page</a></div>'
                        % (html.escape(LURL or "lesson.html"), html.escape(sec), html.escape(lab.strip() or sec), html.escape(name)))
            continue
        t = html.escape(txt).replace("**", "")
        cls = {"You": "you", "Answers": "ans", "Note": "note"}.get(who.split()[0], "st")
        lab = who if cls != "note" else "✏️"
        rows.append('<div class="tl %s"><span class="w">%s</span> %s</div>' % (cls, html.escape(lab), t))
    return '<div class="tbs"><div class="tbh">🎙 %s</div>%s</div>' % (html.escape(b["title"]), "".join(rows))
FILL = {b["anchor"]: b["title"].replace("\\n", "\n") for b in blocks if b["kind"] == "fill"}
blocks = [b for b in blocks if b["kind"] != "fill"]
data = [{"kind": b["kind"], "anchor": b["anchor"], "html": render(b), "haslink": any(w == "Link" for w, _ in b["lines"])} for b in blocks]
CSS = ('section.sec{display:block!important;margin-bottom:28px}nav{display:none!important}.model{display:block!important}'
       '.tbs{border:2px solid #3a7bd5;border-radius:10px;background:#f7faff;padding:10px 16px;margin:14px 0 22px;max-width:860px}'
       '.tbh{font-weight:600;color:#2b5fb0;font-size:16px;margin-bottom:6px}.tl{margin:6px 0;font-size:16px;line-height:1.55}.tl .w{display:inline-block;min-width:70px;font-weight:600;font-size:13.5px}'
       '.tl.you{font-weight:400}.tl.you .w{color:#3a7bd5}.tl.st{color:#5f6062}.tl.st .w{color:#c4642a}.tl.ans{background:#eaf6ee;border-left:4px solid #2e9b5a;padding:4px 10px;border-radius:4px;color:#1e5c36;font-weight:500}.tl.ans .w{color:#2e9b5a}'
       '.tl.note{font-size:15px;color:#8a4a10}.tbok{background:#e3f5e9!important;border-color:#2e9b5a!important;color:#1e5c36!important;font-weight:600}'
       '.tblink{display:inline-block;background:#fff;border:1.5px solid #3a7bd5;border-radius:16px;padding:2px 12px;font-size:14.5px;font-weight:500;color:#2b5fb0;text-decoration:none;margin:2px 0}.tblink:hover{background:#e8f0fd}'
       '.tbsec{margin:0 0 8px}.tbh .tblink{margin-left:10px;font-size:13.5px;vertical-align:middle}'
       '#tbbar{position:sticky;top:0;z-index:50;background:#fff4e0;border-bottom:2px solid #f2b631;padding:8px 16px;font-size:15px}')
JS = r"""<script id="tbook">(function(){const B=%s;const FILL=%s;const LURL=%s;const SNAME=%s;
window.save=function(){};window.later=function(){};
const st=document.createElement('style');st.textContent=%s;document.head.appendChild(st);
const bar=document.createElement('div');bar.id='tbbar';bar.innerHTML='👩‍🏫 <b>Teacher’s Book</b> · %s · all answers are filled in (green) · the blue boxes are your script';document.body.prepend(bar);
const nz=x=>String(x==null?'':x).toLowerCase().replace(/[’`]/g,"'").replace(/\s+/g,' ').trim();
function fillAll(){if(typeof KEY==='undefined')return;for(const k in KEY){const a=KEY[k];const e=[...document.querySelectorAll('[data-k="'+k+'"]')];if(!e.length)continue;
 if(e[0].type==='radio'){e.forEach(x=>{x.checked=a.some(v=>nz(v)===nz(x.value));if(x.checked&&x.parentElement)x.parentElement.classList.add('tbok')})}
 else if(e[0].tagName==='SELECT'){const o=[...e[0].options].find(o=>a.some(v=>nz(v)===nz(o.value||o.textContent)));if(o)e[0].value=o.value||o.textContent;e[0].classList.add('tbok')}
 else if(e[0].type==='checkbox'){}
 else{e[0].value=a[0];e[0].classList.add('tbok');if(e[0].tagName==='INPUT'){e[0].style.width=Math.max(e[0].offsetWidth,(a[0].length*9+24))+'px'}}}
 if(FILL.__tickall)document.querySelectorAll('input[type=checkbox]:not([data-k])').forEach(c=>{c.checked=true;if(c.parentElement)c.parentElement.classList.add('tbok')});
 for(const k in FILL){if(k==='__tickall')continue;const e=document.querySelector('[data-k="'+k+'"]');if(!e)continue;e.value=FILL[k];e.classList.add('tbok');if(e.tagName==='TEXTAREA'){e.style.height='auto';e.style.height=(e.scrollHeight+6)+'px'}try{e.dispatchEvent(new Event('input',{bubbles:true}))}catch(x){}}
 document.querySelectorAll('details').forEach(d=>d.open=true);
 document.querySelectorAll('.model').forEach(m=>m.classList.add('show'));if(window.afterFill)try{afterFill()}catch(e){}}
function anchorEl(a){if(!a)return null;if(a[0]==='~'){const t=a.slice(1).replace(/_/g,' ');for(const sec of document.querySelectorAll('section.sec'))for(const c of sec.children)if(!c.classList.contains('tbs')&&c.textContent.includes(t))return c;return null}if(a[0]==='#')return document.getElementById(a.slice(1));const r=document.getElementById('r_'+a);if(r)return r.closest('.ctl')||r.parentElement;
 const f=document.querySelector('[data-k="'+a+'"]');if(f){let x=f;const p=f.closest('.chat,.row,.ctl');return p||f}const sec=document.getElementById(a);return sec&&sec.tagName==='SECTION'?sec:null}
function place(){const secs=[...document.querySelectorAll('section.sec')];B.forEach(b=>{const d=document.createElement('div');d.innerHTML=b.html;const el=d.firstChild;if(b.haslink)el.dataset.haslink='1';
 if(b.kind==='open'){secs[0].parentNode.insertBefore(el,secs[0])}else if(b.kind==='end'){const l=window.__tbEnd||secs[secs.length-1];l.parentNode.insertBefore(el,l.nextSibling);window.__tbEnd=el}
 else{const a=anchorEl(b.anchor);if(!a){console.warn('tbook anchor missing',b.anchor);(secs[secs.length-1]).appendChild(el);return}
  if(b.kind==='before'){if(a.tagName==='SECTION')a.insertBefore(el,a.firstChild);else a.parentNode.insertBefore(el,a)}
  else if(a.tagName==='SECTION')a.appendChild(el);else a.parentNode.insertBefore(el,a.nextSibling)}})}
function secLabel(sec){const x=sec.querySelector('b.x');const t=sec.querySelector('.bsec,h2,h3');return (x?'Exercise '+x.textContent.trim():'Section')+(t?' · '+t.textContent.trim():'')}
function secLink(sec,cls){const a=document.createElement('a');a.className='tblink';a.href=LURL+'#'+sec.id;a.target='_blank';a.rel='noopener';a.textContent='↗ '+secLabel(sec)+' on '+SNAME+'’s lesson page';if(!cls)return a;const d=document.createElement('div');d.className=cls;d.appendChild(a);return d}
function links(){if(!LURL)return;document.querySelectorAll('section.sec[id]').forEach(sec=>sec.insertBefore(secLink(sec,'tbsec'),sec.firstChild));
 document.querySelectorAll('section.sec .tbs').forEach(t=>{if(t.dataset.haslink==='1')return;const sec=t.closest('section.sec[id]');const h=t.querySelector('.tbh');if(sec&&h){const a=secLink(sec);a.textContent='↗ on '+SNAME+'’s page';h.appendChild(a)}})}
function go(){fillAll();place();links();document.querySelectorAll('section.sec').forEach(x=>x.classList.add('on'))}
if(document.readyState==='complete')setTimeout(go,400);else addEventListener('load',()=>setTimeout(go,400));
setTimeout(fillAll,1500);})();</script>""" % (json.dumps(data, ensure_ascii=False), json.dumps(FILL, ensure_ascii=False), json.dumps(LURL), json.dumps(name, ensure_ascii=False), json.dumps(CSS), html.escape(name))
i = s.rfind("</body>")
s = s[:i] + JS + s[i:] if i >= 0 else s + JS
open(out, "w", encoding="utf-8").write(s)
print("ok", len(blocks), "blocks")
