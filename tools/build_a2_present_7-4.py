"""Business Partner A2 · 7.4 Work skills: Presentations — PRESENTATION KIT (online presentation, screen share).
Five ready decks the student can share on a video call + "Say:" notes with the phrases of the coursebook Speaking box (Presenting):
A PixelForge (web studio, like the 7.4.1 video) · B TaskFlow product demo (continues 7.2) · C Sprint review (delivery app)
D Our new mobile operator (continues 7.3) · E My own presentation (the student fills in a form; slides are built live).
Usage: python3 build_a2_present_7-4.py OUT.html
"""
import sys, os, json
OUT = sys.argv[1]

def S(kind, title, body, notes):
    return {"k": kind, "t": title, "b": body, "n": notes}

DECKS = [
 {"id": "A", "name": "PixelForge — our company", "who": "You are a project manager at a web studio. Present the company to a new client.", "color": "#3b7dd8", "slides": [
  S("title", "PixelForge", "<div class='sub'>Websites · Online shops · Payment systems</div><div class='by'>Pavlo · Project Manager</div>",
    "Good morning, everyone. My name is Pavlo, and I’m a project manager at PixelForge. Thank you for joining this call."),
  S("list", "Today’s agenda", "<ol><li>About us</li><li>Our services</li><li>An example project</li><li>How we can help you</li><li>Questions</li></ol>",
    "The aim of today’s presentation is to introduce our company and our services. First, I’ll tell you a bit about the company. Then I’ll explain our services and show you an example. Finally, we’ll have time for questions at the end."),
  S("stats", "About us", "<div class='kp'><div><b>Lviv</b>based in</div><div><b>2018</b>started</div><div><b>35</b>people</div><div><b>120+</b>projects</div></div>",
    "So, let’s start with the company. PixelForge is based in Lviv, in Ukraine. We started the business in 2018. Now we have 35 people, and we have finished more than 120 projects."),
  S("icons", "Our services", "<div class='ic'><div>🌐<b>Websites</b></div><div>🛒<b>Online shops</b></div><div>💳<b>Payment systems</b></div><div>📱<b>Mobile apps</b></div></div>",
    "Let’s move on to our services. We build websites and online shops. We can also set up payment systems, and we make mobile apps."),
  S("chart", "Example: an online shop for a bakery chain", "<div class='bars'><div style='--h:40%'><span>before</span><em>€20k</em></div><div style='--h:56%'><span>after 3 months</span><em>€28k</em></div><div style='--h:70%'><span>after 6 months</span><em>€35k</em></div></div><p class='cap'>Online sales per month</p>",
    "Here’s an example. We built an online shop for a bakery chain. As you can see, their online sales went up from 20,000 to 35,000 euros a month in six months."),
  S("list", "How we can help you", "<ul><li>⚡ The first version of your shop in 6 weeks</li><li>💬 Support 24/7 in a chat</li><li>💶 A fixed price — no hidden fees</li></ul>",
    "So how can we help you? We can build the first version of your shop in six weeks. We offer support 24/7 in a chat. And we work for a fixed price — there are no hidden fees."),
  S("end", "Thank you!", "<div class='sub'>Any questions?</div><div class='by'>pavlo@pixelforge.example</div>",
    "That’s the end of my presentation. Thank you for listening. Are there any questions?")]},
 {"id": "B", "name": "TaskFlow — product demo", "who": "You work at TaskFlow, a task manager for small teams. Show the product to a possible customer.", "color": "#2a9d8f", "slides": [
  S("title", "TaskFlow", "<div class='sub'>A simple task manager for small teams</div><div class='by'>Product demo · Pavlo</div>",
    "Hello, everyone, and thank you for coming to this demo. I’m Pavlo from TaskFlow."),
  S("list", "Agenda", "<ol><li>The problem</li><li>TaskFlow in 2 minutes</li><li>Key features</li><li>Plans and prices</li><li>Questions</li></ol>",
    "The aim of today’s demo is to show you how TaskFlow works. First, I’ll talk about the problem. Then I’ll share my screen and show you the product. Finally, I’ll tell you about our plans and prices."),
  S("list", "The problem", "<ul><li>😩 Tasks are in five different chats</li><li>📧 People forget deadlines</li><li>❓ Nobody knows who is doing what</li></ul>",
    "Let’s start with the problem. In many small teams, tasks are in five different chats. People forget deadlines, and nobody knows who is doing what."),
  S("board", "TaskFlow in 2 minutes", "<div class='kb'><div><h5>To do</h5><p>Write the landing page</p><p>Call the client</p></div><div><h5>In progress</h5><p>New logo · Olha</p></div><div><h5>Done ✓</h5><p>Price page</p><p>Team meeting</p></div></div>",
    "Now let me share my screen. This is the board. Here you can see three columns: to do, in progress and done. You can move a task from one column to another, and you can see who is doing it."),
  S("icons", "Key features", "<div class='ic'><div>🔔<b>Reminders</b></div><div>🔗<b>Slack & Jira</b></div><div>📊<b>Reports</b></div><div>📱<b>Mobile app</b></div></div>",
    "Let’s move on to the key features. TaskFlow sends reminders before a deadline. It works with Slack and Jira. You get a weekly report, and there’s a mobile app."),
  S("table", "Plans and prices", "<table><tr><th>Free</th><th>Pro</th><th>Business</th></tr><tr><td>up to 3 users</td><td>€8 per user per month</td><td>€300 a month, up to 50 users</td></tr><tr><td>—</td><td>✓ reports</td><td>✓ reports + training</td></tr></table><p class='cap'>No cancellation fee · cancel any time</p>",
    "Finally, plans and prices. The Free plan is for up to three users. Pro costs eight euros per user per month. For bigger teams we have a fixed fee of three hundred euros a month. There is no cancellation fee."),
  S("end", "Thank you!", "<div class='sub'>Questions? Try TaskFlow free for 30 days</div>", "That’s all from me. Thank you for listening. Do you have any questions?")]},
 {"id": "C", "name": "Sprint review — FoodGo app", "who": "Your team makes a food delivery app. Present the results of the last sprint (two weeks of work) to the team and the manager.", "color": "#e76f51", "slides": [
  S("title", "Sprint 14 review", "<div class='sub'>FoodGo · delivery app</div><div class='by'>Pavlo · Mobile team</div>",
    "Hi, everyone. Thanks for joining the sprint review. I’m Pavlo from the mobile team."),
  S("list", "Agenda", "<ol><li>What we did</li><li>Demo: live order tracking</li><li>The numbers</li><li>Next sprint</li><li>Questions</li></ol>",
    "The aim of today’s meeting is to show what we did in Sprint 14. First, I’ll tell you what we finished. Then I’ll show you a demo. After that, we’ll look at the numbers. Finally, I’ll talk about the next sprint."),
  S("list", "What we did", "<ul><li>✅ Live order tracking</li><li>✅ Apple Pay and Google Pay</li><li>✅ 12 bugs fixed</li><li>⏳ Not finished: dark mode — moved to the next sprint</li></ul>",
    "So, let’s start with what we did. We finished live order tracking. We added Apple Pay and Google Pay, and we fixed twelve bugs. We didn’t finish dark mode — we moved it to the next sprint."),
  S("phone", "Demo: live order tracking", "<div class='ph'><div class='scr'><b>Your order</b><p>🍕 Pizza Margherita</p><div class='map'>🛵 · · · · 🏠</div><p>Arrives in <b>12 min</b></p></div></div>",
    "Now let me share my screen and show you a demo. Here’s the new screen. You can see the courier on the map, and the app shows when the food arrives — in twelve minutes."),
  S("chart", "The numbers", "<div class='kp'><div><b>+12%</b>orders</div><div><b>4.6 ★</b>app rating</div><div><b>−30%</b>app crashes</div></div>",
    "Let’s move on to the numbers. Orders went up by twelve percent. Our app rating is now four point six. And the app crashes thirty percent less."),
  S("list", "Next sprint", "<ul><li>🌙 Dark mode</li><li>🎁 Discount codes</li><li>🌍 English version of the app</li></ul>",
    "Finally, the next sprint. We’re going to finish dark mode, add discount codes and make an English version of the app."),
  S("end", "Thank you!", "<div class='sub'>Questions and feedback?</div>", "That’s the end of the review. Thank you. Any questions or feedback?")]},
 {"id": "D", "name": "Our new mobile operator", "who": "You compared mobile operators in 7.3. Present your recommendation to the team on a video call.", "color": "#8e5bd8", "slides": [
  S("title", "Our new mobile operator", "<div class='sub'>25 company eSIMs · recommendation</div><div class='by'>Pavlo</div>",
    "Good afternoon, everyone. Thank you for joining. Today I want to talk about our new mobile operator."),
  S("list", "Agenda", "<ol><li>Three options</li><li>The best option for us</li><li>What changes for you</li><li>Questions</li></ol>",
    "The aim of this presentation is to recommend an operator for our company eSIMs. First, I’ll show you the three options. Then I’ll tell you which is the best for us. Finally, I’ll explain what changes for you."),
  S("table", "Three options", "<table><tr><th></th><th>Volt</th><th>LineUp</th><th>NovaTel</th></tr><tr><td>Coverage</td><td>★★</td><td>★★★</td><td>★</td></tr><tr><td>Price per user</td><td>€6</td><td>€11</td><td>€8</td></tr><tr><td>Support</td><td>5 min</td><td>2 min</td><td>20 min</td></tr><tr><td>Happy clients</td><td>78%</td><td>91%</td><td>60%</td></tr></table>",
    "Let’s start with the three options: Volt, LineUp and NovaTel. As you can see, Volt is the cheapest, but LineUp has the best coverage and the fastest support."),
  S("stats", "The best option: LineUp", "<div class='kp'><div><b>★★★</b>the best coverage</div><div><b>2 min</b>the shortest wait</div><div><b>91%</b>the most satisfied clients</div></div>",
    "Let’s move on to my recommendation. I think LineUp is the best option. It has the best coverage, the shortest wait for support and the most satisfied business clients. It isn’t the cheapest, but it’s the most reliable."),
  S("list", "What changes for you", "<ol><li>You get an email with a QR code</li><li>Open the LineUp app and scan the code</li><li>Your new eSIM works in 5 minutes</li></ol>",
    "So, what changes for you? Next week you get an email with a QR code. You open the LineUp app and scan the code. Your new eSIM works in five minutes."),
  S("end", "Thank you!", "<div class='sub'>Questions?</div>", "That’s the end of my presentation. Thank you for listening. Are there any questions?")]},
]

PHRASES = [("Starting", ["Good morning / afternoon, everyone.", "My name is … and I’m the … at …", "Thank you for joining this call."]),
           ("The aim", ["The aim of today’s presentation is to …", "Today I want to talk about …"]),
           ("The plan", ["First, I’ll … Then I’ll … Finally, …", "We’ll have time for questions at the end."]),
           ("Online", ["Let me share my screen.", "Can you all see my screen?", "As you can see, …", "Here you can see …"]),
           ("Main part", ["So, let’s start with …", "Let’s move on to …", "We’re based in …", "We provide / We can …"]),
           ("Ending", ["That’s the end of my presentation.", "Thank you for listening.", "Are there any questions?"])]

HTML = r"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>7.4 Presentation kit — Business Partner A2</title>
<link href="https://fonts.googleapis.com/css2?family=Fira+Sans:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box}body{margin:0;font-family:"Fira Sans",system-ui,sans-serif;font-weight:300;color:#231f20;background:#fff}
header{display:flex;border-bottom:3px solid #3b7dd8}header .n{background:linear-gradient(120deg,#2a5fb0,#4f9be8);color:#fff;font-weight:500;font-size:34px;padding:10px 24px}
header h1{margin:0;align-self:center;padding-left:18px;font-weight:500;font-size:28px;color:#4d4d4f}header .tag{margin-left:auto;align-self:center;margin-right:16px;background:#3b7dd8;color:#fff;font-weight:600;font-size:12px;padding:5px 10px;border-radius:4px}
.wrap{max-width:1100px;margin:0 auto;padding:12px 20px 40px}.top a{color:#2a5fb0;text-decoration:none;font-weight:500;font-size:15px}
.ins{font-size:17px;margin:14px 0 6px}.hint{color:#6d6e70;font-size:14.5px}
.tabs{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}.tabs button{border:1.5px solid #3b7dd8;background:#fff;color:#2a5fb0;border-radius:20px;padding:7px 14px;font:500 15px "Fira Sans";cursor:pointer}.tabs button.on{background:#3b7dd8;color:#fff}
.who{background:#e3eefb;border-left:5px solid #3b7dd8;padding:8px 14px;font-size:15.5px;margin:6px 0 12px}
.stage{display:grid;grid-template-columns:1fr 330px;gap:16px;align-items:start}
.slide{aspect-ratio:16/9;background:#fff;border:1px solid #d5d6d7;border-radius:10px;box-shadow:0 4px 18px rgba(0,0,0,.08);position:relative;overflow:hidden;padding:5% 6%;display:flex;flex-direction:column;container-type:inline-size}
.slide .bar{position:absolute;left:0;top:0;bottom:0;width:1.4%;background:var(--c)}.slide h2{margin:0 0 3cqi;font-weight:600;font-size:5cqi;color:var(--c)}
.slide .body{font-size:3cqi;line-height:1.45;flex:1}.slide .pg{position:absolute;right:2.5%;bottom:2.5%;font-size:1.8cqi;color:#8a8b8d}
.slide.title,.slide.end{justify-content:center;text-align:center}.slide.title h2,.slide.end h2{font-size:9cqi}.slide .sub{font-size:3.4cqi;color:#4d4d4f}.slide .by{margin-top:3cqi;font-size:2.4cqi;color:#8a8b8d}
.slide ol,.slide ul{margin:0;padding-left:5cqi}.slide li{margin:1.2cqi 0}.slide ul{list-style:none;padding-left:0}
.kp{display:grid;grid-template-columns:repeat(auto-fit,minmax(18cqi,1fr));gap:2.5cqi;margin-top:2cqi}.kp div{background:#f5f7fa;border-radius:1.5cqi;padding:3cqi 2cqi;text-align:center;font-size:2.4cqi;color:#4d4d4f}.kp b{display:block;font-size:5.5cqi;color:var(--c);font-weight:600}
.ic{display:grid;grid-template-columns:repeat(4,1fr);gap:2cqi;margin-top:2cqi}.ic div{text-align:center;font-size:7cqi;background:#f5f7fa;border-radius:1.5cqi;padding:3cqi 1cqi}.ic b{display:block;font-size:2.6cqi;font-weight:500;color:#231f20;margin-top:1cqi}
.bars{display:flex;align-items:flex-end;gap:5cqi;height:24cqi;margin:2cqi 4cqi 0;border-bottom:2px solid #ccc}.bars div{flex:1;height:var(--h);background:var(--c);border-radius:1cqi 1cqi 0 0;position:relative}
.bars span{position:absolute;bottom:-4.5cqi;left:0;right:0;text-align:center;font-size:2.2cqi;color:#4d4d4f}.bars em{position:absolute;top:-4cqi;left:0;right:0;text-align:center;font-style:normal;font-weight:600;font-size:2.6cqi}.cap{font-size:2.2cqi;color:#6d6e70;margin-top:6cqi;text-align:center}
.slide table{border-collapse:collapse;width:100%;font-size:2.6cqi}.slide th,.slide td{border:1px solid #ddd;padding:1.2cqi;text-align:center}.slide th{background:#f5f7fa;color:var(--c)}
.kb{display:grid;grid-template-columns:repeat(3,1fr);gap:2cqi}.kb div{background:#f5f7fa;border-radius:1.5cqi;padding:1.5cqi}.kb h5{margin:0 0 1cqi;font-size:2.4cqi;color:var(--c)}.kb p{background:#fff;border:1px solid #e3e3e3;border-radius:1cqi;margin:1cqi 0;padding:1.2cqi;font-size:2.2cqi}
.ph{display:flex;justify-content:center}.scr{width:28cqi;border:1.2cqi solid #333;border-radius:4cqi;padding:3cqi 2cqi;background:#fff;font-size:2.4cqi;text-align:center}.scr p{margin:1.5cqi 0}.map{background:#e3f2e8;border-radius:1cqi;padding:3cqi 0;font-size:3cqi;letter-spacing:.5cqi}
.ctl{display:flex;gap:8px;align-items:center;margin:10px 0;flex-wrap:wrap}.btn{background:#3b7dd8;color:#fff;border:0;border-radius:6px;padding:8px 16px;font:500 15px "Fira Sans";cursor:pointer}.btn.l{background:#fff;color:#2a5fb0;border:1.5px solid #3b7dd8}
.tm{font:600 18px "Fira Sans";color:#2a5fb0;margin-left:6px}
.notes{background:#fffdf3;border:1.5px solid #f0d68a;border-radius:8px;padding:12px 14px;font-size:15.5px;line-height:1.5}.notes h4{margin:0 0 6px;font-size:13px;text-transform:uppercase;color:#a07a10;letter-spacing:.4px}
.phr{margin-top:12px;border:1px solid #d5d6d7;border-radius:8px;padding:10px 14px;font-size:14.5px}.phr h4{margin:8px 0 2px;color:#2a5fb0;font-size:13px;text-transform:uppercase}.phr p{margin:2px 0;cursor:pointer}.phr p:hover{color:#2a5fb0}
.form{display:grid;grid-template-columns:1fr 1fr;gap:8px 16px;margin:10px 0}.form label{font-size:14px;color:#4d4d4f}.form input{width:100%;font:inherit;font-size:15.5px;border:1px solid #c8c9cb;border-radius:4px;padding:6px 8px}
.slide:fullscreen{border:0;border-radius:0;box-shadow:none;width:100vw;height:100vh;aspect-ratio:auto;justify-content:center}
footer{max-width:1100px;margin:0 auto;padding:0 20px 30px;font-size:12px;color:#77787b}
@media(max-width:900px){.stage{grid-template-columns:1fr}.form{grid-template-columns:1fr}}
</style></head><body>
<header><div class="n">7.4</div><h1>Presentations: Presentation kit</h1><div class="tag">ONLINE PRESENTATION</div></header>
<div class="wrap"><div class="top"><a href="../../../index.html" style="display:inline-flex;align-items:center;gap:6px;background:#fff;border:1.5px solid #d0d5e2;border-radius:12px;padding:9px 16px;min-height:44px;font-weight:700;text-decoration:none;box-shadow:0 1px 3px rgba(20,30,60,.08)">🏠 My dashboard</a></div>
<p class="ins"><b>Give a short presentation on a video call (3–4 minutes).</b> Choose a presentation, read the “Say:” notes and practise. In class: share your screen, click <b>⛶ Full screen</b> and present. Use the phrases from the coursebook (right).</p>
<p class="hint">Keyboard: → / ← next and previous slide · F full screen. Option E: write about your own company — the slides are built for you.</p>
<div class="tabs" id="tabs"></div><div class="who" id="who"></div>
<div id="formE" style="display:none"></div>
<div class="stage"><div><div class="slide" id="slide"></div>
<div class="ctl"><button class="btn l" onclick="go(-1)">← Back</button><button class="btn" onclick="go(1)">Next →</button><button class="btn l" onclick="fs()">⛶ Full screen</button>
<button class="btn l" onclick="timer()">⏱ 4:00</button><span class="tm" id="tm"></span><button class="btn l" onclick="sayN()">🔊 Listen to the notes</button></div></div>
<div><div class="notes"><h4>Say:</h4><div id="notes"></div></div><div class="phr" id="phr"></div></div></div></div>
<footer>Business Partner A2 · Unit 7 · PixelForge, TaskFlow, FoodGo, Volt, LineUp and NovaTel are invented companies. Valentyna Hordiienko · Middle Learning Architect</footer>
<script>
const DECKS=__DECKS__, PHR=__PHR__;
let D=0,I=0,T=null;
const $=id=>document.getElementById(id), esc=s=>String(s||"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const KEY="bp-a2-7-4-own";let OWN={};try{OWN=JSON.parse(localStorage.getItem(KEY)||"{}")}catch(e){}
const F=[["name","Your name","Pavlo"],["role","Your job","project manager"],["co","Company","Lumen Soft"],["city","Based in","Kyiv"],["year","Started in","2015"],["people","How many people?","80"],
 ["s1","Product / service 1","mobile apps"],["s2","Product / service 2","websites"],["s3","Product / service 3","IT support"],["fact","One great number","200 clients in 12 countries"],["help","How you can help clients","we build an app in 3 months"],["mail","Contact","pavlo@lumensoft.example"]];
function ownDeck(){const o=k=>esc(OWN[k]||F.find(f=>f[0]===k)[2]);
 return {id:"E",name:"My own presentation",who:"Present your real company (or a company you know). Fill in the form — the slides change as you type.",color:"#d4a017",slides:[
 {k:"title",t:o("co"),b:"<div class='sub'>"+o("s1")+" · "+o("s2")+" · "+o("s3")+"</div><div class='by'>"+o("name")+" · "+o("role")+"</div>",n:"Good morning, everyone. My name is "+o("name")+", and I’m a "+o("role")+" at "+o("co")+". Thank you for joining this call."},
 {k:"list",t:"Agenda",b:"<ol><li>About us</li><li>Our products and services</li><li>How we can help you</li><li>Questions</li></ol>",n:"The aim of today’s presentation is to introduce our company. First, I’ll tell you about the company. Then I’ll explain our products and services. Finally, we’ll have time for questions."},
 {k:"stats",t:"About us",b:"<div class='kp'><div><b>"+o("city")+"</b>based in</div><div><b>"+o("year")+"</b>started</div><div><b>"+o("people")+"</b>people</div></div>",n:"So, let’s start with the company. "+o("co")+" is based in "+o("city")+". We started the business in "+o("year")+", and now we have "+o("people")+" people."},
 {k:"icons",t:"Our products and services",b:"<div class='ic' style='grid-template-columns:repeat(3,1fr)'><div>⭐<b>"+o("s1")+"</b></div><div>⭐<b>"+o("s2")+"</b></div><div>⭐<b>"+o("s3")+"</b></div></div>",n:"Let’s move on to our products and services. We provide "+o("s1")+", "+o("s2")+" and "+o("s3")+"."},
 {k:"stats",t:"How we can help you",b:"<div class='kp'><div><b style='font-size:4cqi'>"+o("fact")+"</b>our result</div></div><p style='text-align:center;margin-top:3cqi'>"+o("help")+"</p>",n:"So how can we help you? We have "+o("fact")+". And "+o("help")+"."},
 {k:"end",t:"Thank you!",b:"<div class='sub'>Any questions?</div><div class='by'>"+o("mail")+"</div>",n:"That’s the end of my presentation. Thank you for listening. Are there any questions?"}]}}
function decks(){return DECKS.concat([ownDeck()])}
function tabs(){$("tabs").innerHTML=decks().map((d,i)=>'<button class="'+(i===D?"on":"")+'" onclick="pick('+i+')">'+d.id+' · '+esc(d.name)+'</button>').join("")}
function form(){const box=$("formE");if(D!==4){box.style.display="none";return}box.style.display="block";
 box.innerHTML='<div class="form">'+F.map(f=>'<div><label>'+f[1]+'</label><input data-f="'+f[0]+'" placeholder="'+esc(f[2])+'" value="'+esc(OWN[f[0]]||"")+'"></div>').join("")+'</div>';
 box.querySelectorAll("input").forEach(x=>x.oninput=()=>{OWN[x.dataset.f]=x.value;try{localStorage.setItem(KEY,JSON.stringify(OWN))}catch(e){}show()})}
function pick(i){D=i;I=0;tabs();form();show()}
function show(){const d=decks()[D],s=d.slides[I];$("who").innerHTML="🎯 "+esc(d.who);
 const el=$("slide");el.className="slide "+s.k;el.style.setProperty("--c",d.color);
 el.innerHTML='<div class="bar"></div><h2>'+(s.k==="title"||s.k==="end"?s.t:esc(s.t))+'</h2><div class="body">'+s.b+'</div><div class="pg">'+(I+1)+' / '+d.slides.length+'</div>';
 $("notes").textContent=s.n}
function go(k){const n=decks()[D].slides.length;I=Math.max(0,Math.min(n-1,I+k));show()}
function fs(){const el=$("slide");if(document.fullscreenElement)document.exitFullscreen();else if(el.requestFullscreen)el.requestFullscreen()}
function timer(){clearInterval(T);let t=240;const f=()=>{$("tm").textContent=Math.floor(t/60)+":"+String(t%60).padStart(2,"0")+(t<=0?" ⏰ Time!":"");if(t--<=0)clearInterval(T)};f();T=setInterval(f,1000)}
function sayN(){if(!("speechSynthesis" in window))return;speechSynthesis.cancel();const u=new SpeechSynthesisUtterance($("notes").textContent);u.lang="en-GB";u.rate=.9;speechSynthesis.speak(u)}
document.addEventListener("keydown",e=>{if(e.target.tagName==="INPUT")return;if(e.key==="ArrowRight"||e.key===" ")go(1);if(e.key==="ArrowLeft")go(-1);if(e.key==="f"||e.key==="F")fs()});
$("slide").addEventListener("click",()=>{if(document.fullscreenElement)go(1)});
$("phr").innerHTML="<b>Useful phrases (click to listen)</b>"+PHR.map(([h,ps])=>"<h4>"+h+"</h4>"+ps.map(p=>"<p>"+esc(p)+"</p>").join("")).join("");
$("phr").querySelectorAll("p").forEach(p=>p.onclick=()=>{if(!("speechSynthesis" in window))return;speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(p.textContent.replace("…",""));u.lang="en-GB";u.rate=.9;speechSynthesis.speak(u)});
pick(0);
</script></body></html>"""
h = HTML.replace("__DECKS__", json.dumps(DECKS, ensure_ascii=False)).replace("__PHR__", json.dumps(PHRASES, ensure_ascii=False))
os.makedirs(os.path.dirname(OUT), exist_ok=True); open(OUT, "w").write(h); print("ok", OUT, len(h))
