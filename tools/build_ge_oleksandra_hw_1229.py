"""Oleksandra · homework after the lesson on 29.12 (Fireflies 01MB0QVS1NPMCE54BY338D74AW).
Usage: python3 build_ge_oleksandra_hw_1229.py OUT.html CODE ARTICLE_SRC_HTML
What Vale set in the lesson (52:00–53:52): Reddit drama part 1 (part 2 not yet); read "The skills that survive AI" (B1 1.1, exercise 3);
then write right under the text which skills are your strengths and what to improve, and why; use ChatGPT if you lack skill words.
Next lesson we talk about the skills, so a short "say it aloud" step closes the homework. Answers save to Supabase (save_hw), like her other pages.
"""
import sys, re, json, html

OUT, CODE, SRC = sys.argv[1], sys.argv[2], sys.argv[3]
src = open(SRC, encoding="utf-8").read()
ART = json.loads('"' + re.search(r'const ART="(.*?)";', src, re.S).group(1) + '"')
LESSON = "GE Oleksandra HW 29.12 Transferable skills"

KEY = ["transferable skills", "think outside the box", "set goals", "Flexibility", "critical thinking", "Problem-solving",
       "team player", "communication skills", "honesty", "integrity", "genuine", "passionate", "motivated", "hard-working",
       "can-do attitude", "determination"]
art = html.escape(ART)
for k in sorted(KEY, key=len, reverse=True):
    art = re.sub(r"(?<![\w>])(%s)(?![\w<])" % re.escape(k), r"<mark>\1</mark>", art, count=1)
paras, cur = [], []
for s in re.split(r"(?<=[.?’])\s+(?=[A-Z‘])", art):
    cur.append(s)
    if len(" ".join(cur)) > 420: paras.append(" ".join(cur)); cur = []
if cur: paras.append(" ".join(cur))
ART_HTML = "".join("<p>%s</p>" % p for p in paras)

WORDS = [("transferable skills", "skills you take from one job to another", "універсальні навички"),
         ("communication skills", "speaking and writing clearly with people", "комунікативні навички"),
         ("flexibility", "being ready to change your plans or way of working", "гнучкість"),
         ("integrity", "being honest and doing the right thing, even when nobody sees", "чесність, порядність"),
         ("critical thinking", "checking information and asking “Why?”", "критичне мислення"),
         ("problem-solving", "finding the best solution to a problem", "вміння вирішувати проблеми"),
         ("a team player", "a person who works well with other people", "командний гравець"),
         ("a can-do attitude", "believing you can do it and trying", "позитивний настрій «я зможу»"),
         ("determination", "you don’t give up when it’s hard", "рішучість, наполегливість"),
         ("set goals", "decide what you want to achieve", "ставити цілі"),
         ("think outside the box", "find new, unusual ideas", "мислити нестандартно")]
WORDS_HTML = "".join('<tr><td class="p">%s</td><td>%s <span class="ua">%s</span></td></tr>' % w for w in WORDS)

STARTERS = ["One of my strongest skills is … For example, …",
            "I’m good at … because …",
            "I’m (really) … I think so because …",
            "I’m used to … -ing … (for example: I’m used to working with deadlines.)",
            "I enjoy … -ing … / I can’t stand … -ing …",
            "I’d like to improve my … because …",
            "I need to get better at … -ing …",
            "In a project, I usually manage to … / I always try to …"]
ST_HTML = "".join("<li>%s</li>" % html.escape(s) for s in STARTERS)

GPT = ("I'm doing my English homework on transferable skills. My level is B1+, my goal is B2. I'm moving into project management.\n"
       "Here is a short description of me: [write 3–4 sentences about yourself: your work, what you do well, what people say about you].\n"
       "1. Suggest 5 transferable skills that fit me, with a simple English explanation and one example sentence for each.\n"
       "2. When I send you my text, check it: grammar (especially to do / doing after verbs), vocabulary and how natural it sounds.\n"
       "Don't rewrite everything. Show my mistakes, explain each one in one line, and give a better version of only those sentences.")

PAGE = r"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Homework after 29 December · Oleksandra</title><meta name="robots" content="noindex">
<style>
*{box-sizing:border-box}body{margin:0;background:#f6f7fb;color:#1d2433;font:16px/1.6 Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
.wrap{max-width:860px;margin:0 auto;padding:22px 16px 60px}
.top{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-bottom:14px}
.top a{display:inline-flex;align-items:center;gap:6px;background:#fff;border:1.5px solid #d0d5e2;border-radius:12px;padding:9px 16px;min-height:44px;font-weight:600;color:#1d2433;text-decoration:none}
header{background:linear-gradient(135deg,#eef4ff,#fdf3ff);border:1px solid #e3e8f4;border-radius:22px;padding:24px}
.kick{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#5b6b8c;font-weight:600}
h1{font-size:27px;line-height:1.2;margin:6px 0 8px}h2{font-size:20px;margin:0 0 10px}h3{font-size:16px;margin:16px 0 6px}
.card{background:#fff;border:1px solid #e6e9f1;border-radius:18px;padding:22px;margin-top:16px}
.no{display:inline-flex;width:30px;height:30px;border-radius:50%;background:#4a78e0;color:#fff;font-weight:700;align-items:center;justify-content:center;margin-right:8px;font-size:15px}
.muted{color:#6a7590;font-size:14px}.ua{color:#7a5bb5;font-size:14px}
.btn{display:inline-flex;align-items:center;gap:6px;background:#4a78e0;color:#fff;border:0;border-radius:12px;padding:10px 18px;font-weight:700;text-decoration:none;cursor:pointer;font-size:15px;min-height:44px}
.btn.l{background:#fff;color:#2f5ec4;border:1.5px solid #c9d7f5}
.art{background:#fbfbfd;border:1px solid #eceff6;border-radius:14px;padding:18px 20px}.art h3{margin-top:0}
mark{background:#fff3c4;padding:0 2px;border-radius:4px}
table{border-collapse:collapse;width:100%;font-size:15px}td{border-top:1px solid #eef0f5;padding:8px 6px;vertical-align:top}td.p{font-weight:700;white-space:nowrap}
textarea{width:100%;min-height:220px;border:1.5px solid #d0d5e2;border-radius:14px;padding:14px;font:inherit;resize:vertical}
textarea:focus{outline:none;border-color:#4a78e0}
.meter{display:flex;gap:14px;flex-wrap:wrap;margin-top:8px;font-size:14px;color:#4a5570}
.tip{background:#f3f7ff;border:1px solid #dbe6fb;border-radius:14px;padding:12px 16px;margin-top:12px}
pre{white-space:pre-wrap;background:#f7f9fd;border:1px solid #e6e9f1;border-radius:12px;padding:14px;font:14px/1.5 ui-monospace,Menlo,Consolas,monospace}
ul{padding-left:20px}li{margin:3px 0}
.sync{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin-top:16px}
#syst{font-size:14px;color:#6a7590}#sydone{display:none;color:#1e8a4c;font-weight:700}
#tcom{display:none;background:#fff8e6;border:1px solid #f3dfa6;border-radius:14px;padding:12px 16px;margin-top:16px}
footer{text-align:center;color:#6a7590;font-size:13px;margin-top:30px}
</style></head><body><div class="wrap">
<nav class="top"><a href="../index.html">🏠 My dashboard</a><a href="https://villevian.github.io/bp-a2plus/grammar/gerund-infinitive.html">📖 to do or doing?</a></nav>
<header><div class="kick">Homework · after our lesson on 29 December</div><h1>to do or doing? + Your transferable skills</h1>
<p style="margin:0;color:#344055">Next lesson: <b>Tuesday, 12 January, at 11:00</b> (no lesson next week). Four steps. You don’t need to do everything in one day: a little every day is better.</p></header>
<div id="tcom"><b>💬 Teacher’s comment:</b> <span id="tcomt"></span></div>

<div class="card"><h2><span class="no">1</span>Reddit drama · part 1</h2>
<p>Practise <b>to do / doing</b> with the funny Reddit stories from our lesson. Do all three parts: <b>⚡ Quick sort</b>, <b>🔥 Reddit drama</b> (all the posts) and <b>💬 Comments</b>. Then press <b>📨 Send to my teacher</b> on that page.</p>
<p class="muted">Part 2 (verbs that change their meaning: <i>try doing / try to do</i>) comes later, so leave it for now.</p>
<a class="btn" href="reddit-drama.html">Open Reddit drama · part 1 →</a></div>

<div class="card"><h2><span class="no">2</span>Read: The skills that survive AI</h2>
<p>This is the article for our next topic, <b>transferable skills</b>: skills you take with you from one job to another. While you read, think: <b>which of these skills do I have?</b> The key skills are in yellow.</p>
<div class="art"><h3>The skills that survive AI</h3><p class="muted" style="margin-top:-4px">When AI writes the first draft of the code, what do employers actually look for?</p>__ART__</div>
<h3>Key words</h3><table>__WORDS__</table></div>

<div class="card"><h2><span class="no">3</span>Write about your skills</h2>
<p>Right here, under the text, write about your skills (about <b>100–150 words</b>):</p>
<ul><li><b>2–3 skills you are strong at.</b> For each one: why do you think so? Give a real example from work or life.</li>
<li><b>1–2 skills you want to improve</b>, and why they are important for a project manager.</li></ul>
<p class="muted">Try to use some <b>to do / doing</b> patterns from our lesson. Your text saves automatically.</p>
<h3>Sentence starters</h3><ul>__ST__</ul>
<textarea id="wText" placeholder="One of my strongest skills is…"></textarea>
<div class="meter"><span id="wCount">0 words</span><span id="wPat">to do / doing patterns: 0</span></div>
<div class="tip"><b>Don’t know how to name a skill?</b> Ask ChatGPT. Tell it what you are like, and it will suggest the English words. Copy this prompt:
<pre id="gpt">__GPT__</pre><button class="btn l" onclick="cp()">Copy prompt</button> <span id="cpd" class="muted"></span></div></div>

<div class="card"><h2><span class="no">4</span>Get ready to speak</h2>
<p>In our next lesson we will talk about your skills. Read your text aloud 2–3 times, then try to say it <b>without looking</b>, in about one minute.</p>
<p class="muted">Want feedback before the lesson? Send me a voice message in Telegram, or say it to ChatGPT and ask it to check your grammar.</p>
<div class="sync"><button class="btn" id="sysend">📨 Send to my teacher</button><span id="sydone">✓ Sent</span><span id="syst">Loading…</span></div></div>

<footer>Valentyna Hordiienko · Middle Learning Architect</footer></div>
<script>
function cp(){navigator.clipboard.writeText(document.getElementById('gpt').textContent).then(()=>{document.getElementById('cpd').textContent='Copied ✓'})}
const PAT=/\b(enjoy|enjoyed|avoid|avoided|can't stand|mind|suggest|finish|imagine|practise|practice|consider|keep|used to|good at|interested in|afraid of|look forward to|give up|put off)\s+\w+ing\b|\b(manage|managed|decide|decided|plan|planned|want|wanted|hope|learn|learned|agree|refuse|try|tried|would like|would love|need)\s+to\s+\w+/gi;
function wUpd(){const t=document.getElementById('wText').value,n=(t.match(/\b[\w']+\b/g)||[]).length,p=(t.match(PAT)||[]).length;
 document.getElementById('wCount').textContent=n+' words'+(n>=100?' ✓':'');document.getElementById('wPat').textContent='to do / doing patterns: '+p+(p>=4?' ✓':'');}
document.getElementById('wText').addEventListener('input',wUpd);
(()=>{
const SB_URL="https://zuegojpfhgigsvyrnymt.supabase.co",SB_KEY="sb_publishable__Xn8xRhne9Hp2ckaXu6xCQ_MOe52bng";
const LESSON="__LESSON__",CODE="__CODE__";const $=id=>document.getElementById(id);
const rpc=(f,b)=>fetch(SB_URL+"/rest/v1/rpc/"+f,{method:"POST",headers:{apikey:SB_KEY,"Content-Type":"application/json"},body:JSON.stringify(b)}).then(async r=>{const t=await r.text();if(!r.ok)throw new Error(t);return t?JSON.parse(t):null});
let ready=false,submitted=false,timer=null;
function st(t,c){$("syst").textContent=t;$("syst").style.color=c||"#6a7590"}
function state(){return{text:$("wText").value}}
function scores(){return{words:($("wText").value.match(/\b[\w']+\b/g)||[]).length}}
function local(){try{localStorage.setItem("ge:"+LESSON+":"+CODE,JSON.stringify(state()))}catch(e){}}
async function save(){if(!ready)return;local();
 try{await rpc("save_hw",{p_code:CODE,p_lesson:LESSON,p_answers:state(),p_score:scores(),p_submitted:submitted});st("Saved ✓ "+new Date().toLocaleTimeString().slice(0,5),"#1e8a4c")}
 catch(e){st("No internet: your text is saved on this device.","#c0392b")}}
$("wText").addEventListener("input",()=>{clearTimeout(timer);timer=setTimeout(save,900)});
$("sysend").onclick=async()=>{submitted=true;await save();$("sydone").style.display="inline";$("sysend").style.display="none"};
(async()=>{let a=null;try{const r=await rpc("get_my_hw",{p_code:CODE,p_lesson:LESSON});const d=r&&r[0];
  if(d){if(d.answers&&Object.keys(d.answers).length)a=d.answers;submitted=!!d.submitted;if(d.teacher_comment){$("tcomt").textContent=d.teacher_comment;$("tcom").style.display="block"}}}catch(e){}
 if(!a){try{a=JSON.parse(localStorage.getItem("ge:"+LESSON+":"+CODE)||"null")}catch(e){}}
 if(a&&a.text){$("wText").value=a.text;wUpd()}
 if(submitted){$("sydone").style.display="inline";$("sysend").style.display="none"}
 ready=true;st(a?"Welcome back! Your text is loaded.":"Your text saves automatically.","#1e8a4c")})();
})();
</script></body></html>"""

out = (PAGE.replace("__ART__", ART_HTML).replace("__WORDS__", WORDS_HTML).replace("__ST__", ST_HTML)
       .replace("__GPT__", html.escape(GPT)).replace("__LESSON__", LESSON).replace("__CODE__", CODE))
open(OUT, "w", encoding="utf-8").write(out)
print("ok", OUT)
