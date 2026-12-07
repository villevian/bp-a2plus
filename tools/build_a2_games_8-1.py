"""BP A2 · 8.1 Speaking cards — skills & qualities, Present Perfect, interview, word formation. Teacher shares the screen.
13 card types across 4 decks (filter: All / Skills / Grammar / Interview / Words). Each card: type, task, prompt, 'must use', model + follow-up questions (flip), 60s timer.
Usage: python3 build_a2_games_8-1.py OUT.html"""
import sys, os, json
OUT = sys.argv[1]
def C(deck, kind, icon, task, prompt, use, model, follow): return {"d": deck, "k": kind, "i": icon, "t": task, "p": prompt, "u": use, "m": model, "f": follow}
Q = ["reliable", "analytical", "organised", "a team worker", "motivated", "hard-working", "decisive", "communicative", "creative", "a positive attitude"]
PROOF = {"reliable": "I’m reliable. I’ve never missed a deadline in my capstone project.", "analytical": "I’m analytical. I’ve found and fixed a lot of bugs.",
         "organised": "I’m organised. I’ve always planned my tasks in Jira.", "a team worker": "I’m a team worker. I’ve worked with three developers on one project.",
         "motivated": "I’m motivated. I’ve finished a .NET course in my free time.", "hard-working": "I’m hard-working. I’ve worked late to finish a release.",
         "decisive": "I’m decisive. I’ve chosen the database for our project.", "communicative": "I’m communicative. I’ve explained our app to a client.",
         "creative": "I’m creative. I’ve designed a new report page.", "a positive attitude": "I have a positive attitude. I’ve never said ‘I can’t’ to a new task."}
CARDS = []
for q in Q:
    CARDS.append(C("skills", "Prove it!", "🧾", "Say that you have this quality. Then give <b>proof</b> from your experience (Present Perfect).", q, "I’m … I’ve …", PROOF[q], ["When was that?", "What happened?", "Is it always true? 😉"]))
for who in ["your first team lead", "the best colleague you’ve ever had", "a friend you’d hire", "a difficult colleague (no names!)", "your ideal mentor"]:
    CARDS.append(C("skills", "Who’s who", "🧑‍💻", "Describe this person with <b>three</b> skills or qualities. Explain why.", who, "He’s / She’s … because … I liked working with him/her because …",
                   "My first team lead was calm, reliable and decisive. He always explained new tasks calmly and he made decisions fast.", ["Did you learn anything from him/her?", "Would you like to work with him/her again? Why?"]))
for w, ban in [("deadline", "date, time, finish"), ("team worker", "team, work, people"), ("analytical", "data, analyse, problem"), ("employer", "company, boss, job"),
               ("recruit", "hire, new, people"), ("reliable", "trust, always, never"), ("decisive", "decide, decision, quick"), ("a bootcamp", "course, short, learn"), ("motivated", "want, energy, goal")]:
    CARDS.append(C("words", "Taboo", "🚫", "Explain the word so your teacher can guess it. Don’t say the word or the <b>banned</b> words!", w, "Banned: " + ban, "It’s a person / a thing / a quality… You need it when…", ["Now use the word in a sentence about you."]))
for job in ["QA engineer", "UX/UI designer", "project manager", "DevOps engineer", "sales manager in an IT company", "translator", "start-up founder", "team lead"]:
    CARDS.append(C("skills", "Which skills?", "💼", "Which <b>two</b> skills or qualities are the most important for this job? Why? Would <b>you</b> be good at it?", job,
                   "The most important … is … because … I think I’d be good / not so good at it because …", "For a project manager, the most important qualities are being organised and having good communication skills, because he talks to the team and the client every day.", ["Which skill is NOT important for this job?", "Have you ever worked with a … ? What was he/she like?"]))
for s in ["communication skills", "IT skills", "language skills", "time management", "decision-making", "giving presentations"]:
    CARDS.append(C("skills", "Rate yourself", "📊", "Rate yourself: <b>good at it / OK at it / need to improve it</b>. Give an example. If you need to improve — what are you going to do?", s,
                   "I’m good at it / OK at it / I need to improve it. For example, I’ve … So I’m going to …", "I need to improve my communication skills. In meetings I’m not very decisive, so I’ve started to prepare notes before calls.", ["What’s the first step?"]))
for q in ["worked in an international team", "missed a deadline", "given a presentation in English", "fixed a bug on a Friday evening", "worked from a café", "had a job interview on Zoom",
          "mentored a junior", "used ChatGPT for your code", "worked at night", "lost an important file"]:
    CARDS.append(C("grammar", "Have you ever…?", "❓", "Ask your teacher the question. Then answer it yourself. If the answer is <b>yes</b>, give details in the Past Simple.", "Have you ever " + q + "?",
                   "Yes, I have. / No, I haven’t. → When did you…? What happened? (Past Simple)", "Yes, I have. Last year I missed a deadline because our server crashed. My team lead wasn’t happy!", ["When was it?", "How did you feel?", "What did you learn?"]))
for t in ["worked abroad", "written code in Python", "met a famous person", "been to a hackathon", "worked for a big company", "done a job interview in English", "eaten pizza at my desk at 2 a.m."]:
    CARDS.append(C("grammar", "Never have I ever", "🙅", "Say a sentence with <b>I’ve never…</b> or <b>I’ve…</b> — true or false? Your teacher guesses. Then tell the truth.", t,
                   "I’ve never … / I’ve … → Is it true?", "I’ve never worked abroad. — True! But I’d like to work for a company in Poland.", ["Would you like to? Why / why not?"]))
CARDS.append(C("grammar", "Two truths and a lie", "🎭", "Say <b>three</b> sentences about your experience in the Present Perfect. Two are true, one is a lie. Your teacher asks questions and guesses the lie.", "Your work experience",
               "I’ve … / I’ve never … / I’ve been …", "I’ve built three web apps. I’ve never worked with Java. I’ve been to a conference in Berlin. (lie: Berlin)", ["Your teacher can ask 3 questions."]))
CARDS.append(C("grammar", "Two truths and a lie", "🎭", "Three sentences about <b>your life</b> (not work), Present Perfect. Two true, one lie.", "Your life", "I’ve … / I’ve never …",
               "I’ve run a half marathon. I’ve never eaten sushi. I’ve lived in three cities.", ["Your teacher can ask 3 questions."]))
for cue, mdl in [("work with .NET — ever?", "I’ve worked with .NET for two years."), ("finish my course — in 2024", "I finished my course in 2024."), ("work in a team — ever?", "I’ve worked in a team."),
                 ("start my first job — two years ago", "I started my first job two years ago."), ("never / miss a deadline", "I’ve never missed a deadline."), ("build my capstone project — last year", "I built my capstone project last year."),
                 ("How many projects / complete?", "How many projects have you completed?"), ("When / you / start / your course?", "When did you start your course?")]:
    CARDS.append(C("grammar", "Present Perfect or Past Simple?", "⏱", "Make a sentence or question. Exact time → <b>Past Simple</b>. Experience, no time → <b>Present Perfect</b>.", cue,
                   "have/has + V3 · or · V2 + time", mdl, ["Why this tense?", "Now say it about you."]))
for q in ["How many companies have you worked for?", "How many projects have you completed?", "How many countries have you been to?", "How many programming languages have you learnt?", "How many online courses have you done?"]:
    CARDS.append(C("grammar", "How many…?", "🔢", "Answer the question. Then add <b>one detail</b> in the Past Simple.", q, "I’ve … / I haven’t … → The best one was … because …",
                   "I’ve worked for two companies. The first one was a small start-up in Lviv.", ["Which one was the best?", "Ask your teacher the same question."]))
for q in ["Tell me about your work experience.", "What are your main strengths?", "What do you need to improve?", "Have you ever had a problem with a difficult colleague?",
          "Tell me about a deadline you met — or missed.", "Why do you want to work for our company?", "Where do you see yourself in five years?", "Do you have any questions for me?"]:
    CARDS.append(C("interview", "Job interview", "🎤", "Your teacher is the interviewer. Answer the question in <b>3–4 sentences</b>: Present Perfect + proof + detail.", q,
                   "I’ve … · For example, … · I’m good at … because …", "I’m a .NET developer. I’ve worked in IT for two years and I’ve built three web applications. I’m analytical — I’ve found and fixed a lot of bugs.", ["Can you give me an example?", "What did you learn from that?"]))
for st in ["You met a very tight deadline.", "You missed a deadline.", "You submitted your project just before the deadline."]:
    CARDS.append(C("interview", "Deadline story", "⏰", "Tell a short story (real or invented): what happened, what you did, what you learnt.", st,
                   "meet / miss / make a deadline · submit by the deadline · I’ve … / Last month I …", "Last month we had a very tight deadline. We worked all weekend and we made it! I’ve learnt to plan my tasks better.", ["What would you do differently?"]))
for w, fam in [("decide", "decide → decision → decisive → indecisive"), ("create", "create → creation / creativity → creative"), ("communicate", "communicate → communication → communicative"),
               ("motivate", "motivate → motivation → motivated"), ("organise", "organise → organisation → organised"), ("employ", "employ → employer / employee / employment → employable")]:
    CARDS.append(C("words", "Word family", "🌳", "Say the word family. Then make a sentence about you or your team with <b>two</b> of the words.", w, "verb → noun → adjective", fam, ["Which word is new for you?"]))
DECKS = [("all", "All"), ("skills", "Skills & qualities"), ("grammar", "Present Perfect"), ("interview", "Job interview"), ("words", "Words")]
HTML = r"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>8.1 Speaking cards</title>
<style>:root{--a:#3b7dd8;--a2:#e3eefb;--d:#2a5fb0}*{box-sizing:border-box}body{margin:0;font:16px/1.5 -apple-system,"Segoe UI",Roboto,Arial,sans-serif;background:#f5f7fa;color:#1f2329}
header{background:linear-gradient(90deg,#3b7dd8,#4f9be8);color:#fff;padding:14px 20px;display:flex;align-items:center;gap:14px}header .n{font-size:30px;font-weight:700}header h1{font-size:20px;margin:0}
.wrap{max-width:980px;margin:0 auto;padding:16px}.top a{color:var(--d);text-decoration:none;font-weight:600;font-size:14px}
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0}.tabs button{border:1.5px solid #cfd6e0;background:#fff;border-radius:999px;padding:6px 14px;font:inherit;font-size:14px;cursor:pointer}.tabs button.on{background:var(--a);border-color:var(--a);color:#fff}
.card{background:#fff;border-radius:18px;box-shadow:0 6px 24px rgba(30,60,110,.10);padding:26px 28px;min-height:330px;position:relative}
.kind{display:inline-flex;gap:8px;align-items:center;background:var(--a2);color:var(--d);border-radius:999px;padding:4px 12px;font-weight:700;font-size:14px}
.task{margin:14px 0 6px;color:#4b5563}.prompt{font-size:30px;font-weight:800;margin:14px 0;line-height:1.25}.use{background:#fff7e6;border:1px dashed #f0b45a;border-radius:10px;padding:8px 12px;font-size:15px;display:inline-block}
.back{display:none;margin-top:16px;border-top:1px solid #e5e7eb;padding-top:12px}.back.on{display:block}.back .m{background:#f0f7ff;border-radius:10px;padding:10px 12px}.back li{margin:3px 0}
.ctl{display:flex;gap:10px;flex-wrap:wrap;margin:14px 0;align-items:center}.btn{border:0;background:var(--a);color:#fff;border-radius:10px;padding:10px 16px;font:inherit;font-weight:600;cursor:pointer}.btn.l{background:#fff;color:var(--d);border:1.5px solid #cfd6e0}
.tm{font-size:26px;font-weight:800;color:var(--d);min-width:80px}.cnt{color:#6b7280;font-size:14px;margin-left:auto}.hint{color:#6b7280;font-size:14px}
footer{text-align:center;color:#6b7280;font-size:13px;padding:20px}</style></head><body>
<header><div class="n">8.1</div><h1>Speaking cards · Work experience</h1></header>
<div class="wrap"><div class="top"><a href="lesson.html">← Lesson 8.1</a> · <a href="../../../index.html">Contents</a></div>
<p class="hint">Choose a deck. Read the task, speak for about a minute (⏱), then flip the card for an example and follow-up questions. Keys: → next · Space flip · T timer.</p>
<div class="tabs" id="tabs"></div>
<div class="card"><span class="kind" id="kind"></span><div class="task" id="task"></div><div class="prompt" id="prompt"></div><div class="use" id="use"></div>
<div class="back" id="back"><b>💡 Example</b><div class="m" id="model"></div><b style="display:block;margin-top:10px">❓ Follow-up questions</b><ul id="fol"></ul></div></div>
<div class="ctl"><button class="btn" onclick="next()">🎲 Next card</button><button class="btn l" onclick="flip()">🔄 Flip</button><button class="btn l" onclick="timer()">⏱ 1:00</button><span class="tm" id="tm"></span><span class="cnt" id="cnt"></span></div>
</div><footer>Valentyna Hordiienko · Middle Learning Architect</footer>
<script>
const CARDS=__C__,DECKS=__D__;let deck="all",order=[],pos=-1,T=null;const $=i=>document.getElementById(i);
const shuf=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
function setDeck(d){deck=d;$("tabs").querySelectorAll("button").forEach(b=>b.classList.toggle("on",b.dataset.d===d));order=shuf(CARDS.map((c,i)=>i).filter(i=>d==="all"||CARDS[i].d===d));pos=-1;next()}
function next(){if(!order.length)return;pos=(pos+1)%order.length;const c=CARDS[order[pos]];$("kind").textContent=c.i+" "+c.k;$("task").innerHTML=c.t;$("prompt").textContent=c.p;$("use").textContent="Use: "+c.u;
 $("model").textContent=c.m;$("fol").innerHTML=c.f.map(x=>"<li>"+x+"</li>").join("");$("back").classList.remove("on");$("cnt").textContent=(pos+1)+" / "+order.length;clearInterval(T);$("tm").textContent=""}
function flip(){$("back").classList.toggle("on")}
function timer(){clearInterval(T);let s=60;const f=()=>{$("tm").textContent=s>0?"0:"+String(s).padStart(2,"0"):"⏰";if(s--<=0)clearInterval(T)};f();T=setInterval(f,1000)}
$("tabs").innerHTML=DECKS.map(([k,l])=>`<button data-d="${k}" onclick="setDeck('${k}')">${l} (${k==="all"?CARDS.length:CARDS.filter(c=>c.d===k).length})</button>`).join("");
document.addEventListener("keydown",e=>{if(e.key==="ArrowRight")next();if(e.key===" "){e.preventDefault();flip()}if(e.key==="t"||e.key==="T")timer()});
setDeck("all");
</script></body></html>"""
h = HTML.replace("__C__", json.dumps(CARDS, ensure_ascii=False)).replace("__D__", json.dumps(DECKS, ensure_ascii=False))
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True); open(OUT, "w").write(h); print("ok", len(CARDS), "cards", OUT)
