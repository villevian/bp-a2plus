"""Taras 2.1 MilTech homework (24.12): lead-in done in class -> video 3-4, discussion 5 in writing, vocab 6-8, NEW past-tense clean-up, 10A+10B. Built from miltech.html."""
import re,json,sys
src,out=sys.argv[1:3]
s=open(src).read()
s=s.replace('const LESSON="BP B1 2.1 · Lesson A · MilTech"','const LESSON="BP B1 2.1 · Homework · MilTech"')
s=s.replace('<h1>Growing sectors: Ukraine’s defence tech</h1><div class="tag">LESSON · A</div>','<h1>Homework · Growing sectors: Ukraine’s defence tech</h1><div class="tag">HOMEWORK · after 24.12 · due Mon 28.12</div>')
s=re.sub(r'<title>.*?</title>','<title>2.1 Homework · MilTech</title>',s,count=1)
def cut(sid):
    global s
    a=s.find(f'<section id="{sid}"'); b=s.find('</section>',a)+len('</section>'); s=s[:a]+s[b:]
cut("s1"); cut("s8"); cut("s4")
# s2 becomes first/active
s=s.replace('<section id="s2" class="sec">','<section id="s2" class="sec on">',1)
INTRO=('<div class="card" style="background:#eef0ff;border:1px solid #d5d8f5;border-radius:12px;padding:12px 16px;margin-bottom:14px">'
 '🎯 <b>In class we did exercises 1–2.</b> Now at home: the video (3–4), the vocabulary (6–8), '
 'your #1 grammar habit (the past), and the project (10A + 10B). About 60–70 minutes. Do it in one go or in two parts.</div>')
s=s.replace('<section id="s2" class="sec on">','<section id="s2" class="sec on">'+INTRO,1)
# 5 discussion -> writing
s=s.replace('<b class="x">5</b> Discuss the questions.','<b class="x">5</b> <b>Your opinion in writing.</b> Answer each question in 2–3 sentences. For question 3 use: <i>On the one hand… On the other hand… What attracts me is… My main concern would be…</i>')
s=s.replace('<b class="x">5</b>Discuss the questions.','<b class="x">5</b> <b>Your opinion in writing.</b> Answer each question in 2–3 sentences. For question 3 use: <i>On the one hand… On the other hand… What attracts me is… My main concern would be…</i>')

W=[("We were","in the midst of","a big release when the client called."),
 ("After the meetup, I","followed up with","Anna with a short message."),
 ("It took me a month to","get the hang of","the new CI pipeline."),
 ("Don’t","dive straight in","– start with the small tasks first."),
 ("New engineers usually","ease their way into","the project: first the docs, then small bugs."),
 ("If you need help, just","reach out to","me on Slack."),
 ("I don’t know yet – I’ll","get back to","you after the meeting."),
 ("Let’s","touch base","on Friday and see where we are."),
 ("Every morning I","check in with","my team: a quick “how’s it going?”"),
 ("The bug was strange, so yesterday we","drilled down on","the logs."),
 ("Sorry to","butt in,","but can I add one thing?"),
 ("We made a plan and","stuck to","it until the end of the sprint."),
 ("Our junior","latched onto","one negative comment and couldn’t stop thinking about it."),
 ("Networking can really","open doors","– I found my last job at a meetup."),
 ("I really","looked up to","my first team lead – she taught me everything."),
 ("In the end, the team","came up with","a clever solution."),
 ("Testing is","a critical part of","any release."),
 ("For many developers, a meetup means","social embarrassment:","you don’t know anyone and you feel awkward."),
 ("The CTO is busy, so","keep it brief","– three sentences max.")]
ALT={"ease their way into":["ease their way into","ease into"],"drilled down on":["drilled down on","drilled down into"],"butt in,":["butt in"],"social embarrassment:":["social embarrassment"],"stuck to":["stuck to","stuck with"]}
BOX=" · ".join(["get the hang of","dive straight in","ease your way into","reach out to","follow up with","check in with","touch base","get back to","keep it brief","in the midst of","butt in","drill down on","latch onto","stick to","open doors","look up to","come up with","social embarrassment","a critical part of"])
wrows="".join(f'<div class="row">{i}) {a} <input class="g" data-k="sw_{i}" style="width:190px" placeholder="…"> {b}<div class="fb" id="fb_sw_{i}"><span class="h"></span></div></div>' for i,(a,ans,b) in enumerate(W,1))
SW=('<section id="sw" class="sec"><div class="bsec">Phrases from your last homework <span class="sub">Networking · 17.12</span></div>'
 '<p class="ins"><b class="x">P</b> Complete the sentences with the phrases from the box. <b>Change the form if you need to</b> (past, he/she, their…).</p>'
 '<div class="card" style="background:#f4f6ff;border:1px solid #d9dbf3;border-radius:12px;padding:10px 14px;font-weight:500">'+BOX+'</div>'+wrows+
 '<div class="ctl"><button class="btn" onclick="chkSet(\'sw\')">Check</button><span class="res" id="r_sw"></span></div>'
 '<p class="ins" style="margin-top:16px"><b class="x">P</b><b>B</b> <b>Say it.</b> Choose five phrases and record one voice message (1 minute) about your week at work. Send it to me in Telegram with your presentation.</p></section>')

# new grammar section before s9
G=[("Before 2022, Ukraine","have","about ten drone companies.","had"),
   ("In 2025, Ukrainian factories","produce","around four million drones.","produced"),
   ("The industry","grow","so fast that companies could produce more than the state could buy.","grew"),
   ("In February 2026, Ukraine","decide / open","exports for the first time since the full-scale invasion.","decided to open"),
   ("Investors","put","only about 130 million dollars into the sector in 2025.","put"),
   ("In 2023 a small start-up","come up with","a cheap FPV drone, and the army ordered thousands.","came up with"),
   ("After the first test, the soldiers","follow up","with a long list of changes.","followed up"),
   ("Last year my company","start","a new project with AI agents.","started"),
   ("During the demo, the CTO","butt in","and asked about the budget.","butted in"),
   ("When I was a junior, I","look up to","my team lead – she taught me everything.","looked up to"),
   ("Every morning I","check in","with my team in Slack. (a habit now)","check in"),
   ("Every Friday we","touch base","with the client. (a habit now)","touch base"),
   ("My wife","think","we should buy a natural Christmas tree. (now)","thinks"),
   ("Two years ago we","plan / buy","a tree which we can plant.","planned to buy")]
rows="".join(f'<div class="row">{i}) {a} <input class="g" data-k="gp_{i}" style="width:150px" placeholder="({v})"> {b}<div class="fb" id="fb_gp_{i}"><span class="h"></span></div></div>' for i,(a,v,b,_) in enumerate(G,1))
SEC=('<section id="sg" class="sec"><div class="bsec">Clean your English <span class="sub">The past for finished things</span></div>'
 '<div class="card" style="background:#fff7e3;border:1px solid #f3dfa6;border-radius:12px;padding:12px 16px">'
 '<b>Your #1 habit from our last three lessons:</b> <s>20 years ago I buy</s> · <s>we decide buy</s> · <s>I am check in</s>.<br>'
 '⏱ Finished time (<i>in 2025, last year, yesterday, when I was…</i>) → <b>past</b>: <i>produced, grew, decided</i>.<br>'
 '🔁 A habit now → present, <b>no “am”</b>: <i>I check in</i>. He / she → <b>-s</b>: <i>she thinks</i>.<br>'
 '➡ decide / plan / want + <b>to</b> + verb: <i>decided to open</i>.</div>'
 '<p class="ins"><b class="x">G</b><b>A</b> Write the right form of the verb in brackets.</p>'+rows+
 '<div class="ctl"><button class="btn" onclick="chkSet(\'gp\')">Check</button><span class="res" id="r_gp"></span></div>'
 '<p class="ins" style="margin-top:18px"><b class="x">G</b><b>B</b> <b>Your story.</b> Write 5–6 sentences: how did your company or your team change in 2022? What did you do, what did you decide to change? Use the past for every finished action.</p>'
 '<textarea class="g" data-k="gpb" placeholder="In 2022 our company…" style="min-height:110px"></textarea>'
 '<button class="btn l" onclick="model(\'mgpb\')">Compare with a model answer</button>'
 '<div class="model" id="mgpb">In February 2022 our company moved half of the team to Lviv, and some people left the country. We lost two big clients, so we decided to focus on our own product. I started to manage a team for the first time, and it was hard at the beginning. We also changed our processes: we introduced daily check-ins and moved everything to the cloud. In the end, we became stronger and faster.</div></section>')
a=s.find('<section id="s9"'); s=s[:a]+SEC+s[a:]
# project: drop 10C, voice for 10B
a=s.find('<b class="x">10</b><b>C</b>');
if a>0:
    p0=s.rfind('<p class="ins"',0,a); p1=s.find('<textarea class="g" data-k="p10c"',p0); p2=s.find('</textarea>',p1)+len('</textarea>')
    s=s[:p0]+s[p2:]
s=s.replace('Record a voice message in Telegram or present it in class.','<b>Record it as a voice message in Telegram</b> and send it to me. Don’t read – look at your notes and speak.')

TXT=[("Look at the list of industries. Which ones do you predict will appear in a video about this topic? Choose <b>yes</b> or <b>no</b>.","Ease your way into the topic: look at the list of industries. Which ones do you predict will appear in a video about it? Choose <b>yes</b> or <b>no</b>."),
 ("Watch the video and check your predictions. Then press <b>Check</b>.","Watch the video and check your predictions. Don’t dive straight into the details – just listen for the industries. Then press <b>Check</b>."),
 ("Decide if these sentences are true (T) or false (F). Watch the video again and check. Then correct the false sentences.","Decide if these sentences are true (T) or false (F). Watch the video again and drill down on the numbers. Then get back to the false sentences and correct them."),
 ("1 Before 2022, IT was one of the strongest parts of Ukraine’s","1 Before 2022, IT was a critical part of Ukraine’s"),
 ("2 Today defence tech is the fastest-growing","2 Today, in the midst of the war, defence tech is the fastest-growing"),
 ("3 Many drone makers use the same suppliers and production lines as the","3 Many drone makers got the hang of mass production quickly: they use the same suppliers and production lines as the"),
 ("4 Export is not only about making products – you also need reliable","4 Export is not only about making products. You need to reach out to buyers abroad, and you need reliable"),
 ("shops: the only customers are governments.","shops: companies have to stick to strict rules, and the only customers are governments."),
 ("It is growing fast because … · The main risk is …</i>","It is growing fast because … · Exports could open doors to … · Investors latched onto … · The main risk is …</i>"),
 ("Give your presentation (2 minutes). <b>Record it as a voice message in Telegram</b> and send it to me. Don’t read – look at your notes and speak.","Give your presentation. <b>Record it as a voice message in Telegram</b> and send it to me. Keep it brief: two minutes. Don’t read – look at your notes and speak. Speaking English on a recording can feel like social embarrassment at first – that’s normal, it goes away."),
 ("<b>Your story.</b> Write 5–6 sentences: how did your company or your team change in 2022? What did you do, what did you decide to change? Use the past for every finished action.","<b>Your story.</b> Write 5–6 sentences: how did your company or your team change in 2022? What did you do, what did you decide to change, how long did it take to get the hang of the new situation? Use the past for every finished action."),
 ("I started to manage a team for the first time, and it was hard at the beginning.","I started to manage a team for the first time, and it took me a few months to get the hang of it."),
 ("We also changed our processes: we introduced daily check-ins and moved everything to the cloud.","We also changed our processes: we introduced daily check-ins, reached out to new clients in Europe and moved everything to the cloud.")]
for a,b in TXT:
    assert a in s,("weave miss",a[:60]); s=s.replace(a,b)
# nav
s=re.sub(r'<nav>.*?</nav>','<nav><button data-s="s2" class="on">3</button><button data-s="s3">4</button><button data-s="s5">6</button><button data-s="s6">7</button><button data-s="s7">8</button><button data-s="sg">Grammar</button><button data-s="s9">10 Project</button></nav>',s,count=1,flags=re.S)
k=s.find('const KEY='); K,ln=json.JSONDecoder().raw_decode(s[k+10:]); K.update({f"gp_{i}":[g[3]] for i,g in enumerate(G,1)})
s=s[:k+10]+json.dumps(K,ensure_ascii=False)+s[k+10+ln:]
s=s.replace('SKILLS={"p3": "listening"','SKILLS={"gp": "grammar", "p3": "listening"')
# step memory key distinct by path anyway
open(out,"w").write(s); print("ok",out)
