"""B1 1.5 Writing: Introducing yourself · Lesson (Taras, 17.12). Usage: build_b1_1-5.py OUTDIR CODE
Book order kept (BP B1 1.5): lead-in → model text → functional language (formal / informal) → grammar (adverbs of degree) → task.
Updated for IT: Slack, not email (Vale's rule). Through-line of unit 1: 1.4 conference → Anna from Northwind kept in touch →
today his first day at Northwind: #introductions, a DM to a senior person he hasn't met, a Jira comment. Ends with speaking.
Opening: check of the 1.4 homework (article phrases), 15.12: "we'll then start writing … communication on Slack, Jira"."""
import sys, os, json, random
from bp_page import fb, sel, inp, ta, ctl, SELF, tagged

OUTDIR = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
os.makedirs(OUTDIR, exist_ok=True)
K, WHY = {}, {}
R = random.Random(1517)
L = "abcdefghijkl"
def X(n, l=""): return '<b class="x">%s</b><b>%s</b> ' % (n, l)
CARD = lambda h: '<div class="card" style="background:#fbfbfd">%s</div>' % h
def chat(channel, who, tm, body, av="#5b5fc7"):
    return ('<div class="chat"><div class="ch">%s</div><span class="av" style="background:%s">%s</span><span class="who">%s</span><span class="tm">%s</span><div class="msg">%s</div></div>'
            % (channel, av, who[0], who, tm, body))

AIM = ('<div class="card" style="background:linear-gradient(135deg,#eef4ff,#fdf3ff);border:0;margin-bottom:16px">'
       '<div style="font-size:12px;font-weight:700;letter-spacing:.06em;color:#5b6b8c">TODAY</div>'
       '<div style="font-size:18px;font-weight:700;margin-top:4px">At the conference you met Anna from Northwind and kept in touch. Today is your first day at Northwind. '
       'You introduce yourself in writing: to the whole team in Slack, to a senior person you haven’t met, and in Jira. Then you say it live at the stand-up.</div></div>')

# ---------- Warm-up: homework check (1.4 article) ----------
HW = [("The day after the meetup, I ___ Anna with a short message about our talk.", ["followed up with"], "<b>follow up with</b> someone = contact them again after you meet."),
      ("We agreed to ___: LinkedIn and Slack, no Telegram voice messages at midnight.", ["keep it professional"], "<b>keep it professional</b> = use work-appropriate ways of contact."),
      ("Every couple of months I ___ her to see how her team is doing.", ["check in with"], "<b>check in with</b> someone = contact them from time to time."),
      ("I went to the meetup to ___ other team leads.", ["get to know"], "<b>get to know</b> people = meet them and learn more about them."),
      ("One good contact can really ___ for you.", ["open doors"], "<b>open doors</b> = create new opportunities.")]
w = ""
for i, (t, a, why) in enumerate(HW):
    k = "w1_%d" % (i + 1); K[k] = a; WHY[k] = why
    w += '<div class="row">%s) %s%s</div>' % (L[i], t.replace("___", inp(k, 190, "…")), fb(k))
s0 = (AIM + '<p class="ins">' + X("W", "") + '<b>From your homework.</b> Complete the sentences with phrases from the networking article.</p>'
      '<div class="box">check in with · followed up with · get to know · keep it professional · open doors</div>' + w + ctl("w1") +
      '<p class="ins" style="margin-top:20px">Which advice from the article will you really use? Why?</p>' + ta("w1b", "I’ll really use … because …", 50))

# ---------- 1 Lead-in ----------
WH = [("say hi to your new team on your first day", "a channel"), ("tell a colleague you’ve taken over her bug", "a Jira comment"),
      ("introduce yourself to the Product Director you haven’t met", "a DM"), ("ask your team who wants to go for lunch", "a channel"),
      ("explain what you found in the logs and what you’ll do next", "a Jira comment"), ("ask a senior person for a 20-minute call", "a DM")]
lw = ""
for i, (t, a) in enumerate(WH):
    k = "l1_%d" % (i + 1); K[k] = [a]
    WHY[k] = {"a channel": "Everyone in the team should see it, and it’s informal.", "a DM": "One person, a request, a bit more formal.",
              "a Jira comment": "It’s about one task: facts, next step, deadline. Everyone on the ticket sees it."}[a]
    lw += '<div class="row">%d) %s %s%s</div>' % (i + 1, t, sel(k, ["a channel", "a DM", "a Jira comment"], 150), fb(k))
s1 = ('<p class="ins">' + X(1, "A") + 'When did you last introduce yourself <b>in writing</b>? Who to? Where: Slack, Telegram, LinkedIn, Jira? What did you write?</p>' +
      ta("l1a", "Last time I introduced myself in writing was … I wrote …", 60) +
      '<p class="ins" style="margin-top:20px">' + X(1, "B") + '<b>Where does it go?</b> A team channel, a DM (direct message) or a Jira comment?</p>' + lw + ctl("l1"))

# ---------- 2 Model texts ----------
CASE = CARD('<b>The case.</b> <b>Northwind</b> (Amsterdam) makes software for hospitals. Your manager <b>Mark Jansen</b>, Head of Engineering, writes on your first morning: '
            '<i>“Welcome, Taras! Please introduce yourself in #introductions, and say hi to <b>Priya Shah</b>, our Product Director in London – you’ll work closely with her. '
            'And can you take over ticket NW-214 from Sam?”</i><br>Last week another new person, <b>Daniel</b>, did the same. Read his three messages.')
MA = chat("# introductions", "Daniel Okafor", "09:12",
          "Hi everyone 👋 I’m Daniel, I’ve just joined Northwind as QA Lead in the Platform team. Before this I spent five years at a fintech startup in Lagos, where I built our test automation from scratch. "
          "I’m really excited to be here – and slightly nervous about remembering 40 new names 😅 Outside work I’m a pretty serious runner. If you’re into running or test automation, feel free to DM me! ☕", "#2e9b5a")
MB = chat("Direct message · Priya Shah", "Daniel Okafor", "09:40",
          "Hi Priya, I hope you’re well. Mark suggested I get in touch, so I’d like to introduce myself. I’m Daniel Okafor, the new QA Lead in the Platform team. "
          "I’m responsible for test automation for the patient app, so I think we’ll be working quite closely on the release plan.<br>"
          "Would you have 20 minutes for a quick call this week or next? I’d really appreciate your view on the priorities for Q1.<br>"
          "Thanks in advance – I look forward to working with you.<br>Best regards,<br>Daniel", "#2e9b5a")
MC = ('<div class="jira"><div class="jh"><span class="jk">NW-187</span> Patient list: wrong dates after midnight (UTC)</div>'
      '<div class="jc"><b>Daniel Okafor</b> <span class="tm">commented · 11:05</span><br>Hi @Olena, I’ve taken over this ticket from Sam, who has moved to the Data team. '
      'I’ve read the thread and I’m fairly sure the bug is in the date filter, not in the API. I’ll add the test cases and update the ticket by Thursday. Please let me know if anything is missing.</div></div>')
WHO = [("It uses emoji.", "A"), ("It asks for a meeting.", "B"), ("It says who did the task before.", "C"), ("It talks about life outside work.", "A"),
       ("It ends with “Best regards”.", "B"), ("It gives a deadline.", "C"), ("It explains why the writer is getting in touch.", "B"), ("It invites anyone to send a message.", "A")]
m2 = ""
for i, (t, a) in enumerate(WHO):
    k = "m2_%d" % (i + 1); K[k] = [a]
    WHY[k] = {"A": "Message A: the team channel.", "B": "Message B: the DM to Priya.", "C": "Message C: the Jira comment."}[a]
    m2 += '<div class="row">%d) %s %s%s</div>' % (i + 1, t, sel(k, ["A", "B", "C"], 70), fb(k))
s2 = (CASE + '<p class="ins">' + X(2, "A") + 'Read Daniel’s messages.</p><div class="lab">A</div>' + MA + '<div class="lab">B</div>' + MB + '<div class="lab">C</div>' + MC +
      '<p class="ins" style="margin-top:20px">' + X(2, "B") + 'Which message is it: A, B or C?</p>' + m2 + ctl("m2") +
      '<p class="ins" style="margin-top:20px">' + X(2, "C") + 'Answer the questions.</p>'
      '<div class="row">a) Why does Daniel write A and B so differently?</div>' + ta("m2c_1", "Because …", 40) +
      '<div class="row">b) What four things does Daniel say about himself in A?</div>' + ta("m2c_2", "1 … 2 … 3 … 4 …", 40) +
      '<div class="row">c) What does he ask Priya for? How does he make it polite?</div>' + ta("m2c_3", "He asks for … He uses …", 40) +
      '<div class="row">d) What three things does the Jira comment say?</div>' + ta("m2c_4", "1 … 2 … 3 …", 40) +
      '<button class="btn l" onclick="model(\'m2m\')" style="margin-top:6px">Show model answers</button><div class="model" id="m2m">'
      'a) Different readers: A is for the whole team (friendly, informal, emoji); B is for one senior person he hasn’t met (polite, more formal, a request).\n'
      'b) 1 name + new role and team · 2 background (five years at a fintech startup, built test automation) · 3 how he feels (really excited, slightly nervous) · 4 life outside work (a runner) + an invitation to DM him.\n'
      'c) A 20-minute call about the Q1 priorities. Polite: “Mark suggested I get in touch”, “Would you have…?”, “I’d really appreciate…”, “Thanks in advance”.\n'
      'd) 1 he took over the ticket from Sam (and why) · 2 what he thinks the problem is · 3 what he’ll do next and by when.</div>')

# ---------- 3 Functional language: more formal / informal ----------
FI = [("Hi everyone 👋", "team channel"), ("Hi Priya, I hope you’re well.", "DM to a senior person"), ("I’d like to introduce myself.", "DM to a senior person"),
      ("Just a quick hello from the new guy!", "team channel"), ("Mark suggested I get in touch.", "DM to a senior person"), ("I’m responsible for test automation for the patient app.", "DM to a senior person"),
      ("Would you have 20 minutes for a quick call?", "DM to a senior person"), ("Feel free to DM me!", "team channel"), ("Ping me anytime.", "team channel"),
      ("I look forward to working with you.", "DM to a senior person"), ("See you at the stand-up!", "team channel"), ("Best regards,", "DM to a senior person"), ("Cheers,", "team channel")]
f3 = ""
for i, (t, a) in enumerate(FI):
    k = "f3_%d" % (i + 1); K[k] = [a]
    WHY[k] = "More formal: full sentences, <i>would / I’d like / I look forward to</i>." if a.startswith("DM") else "Informal: short, friendly, emoji, <i>ping / feel free / cheers</i>."
    f3 += '<div class="row"><span style="display:inline-block;width:430px;max-width:100%%">%s</span>%s%s</div>' % (t, sel(k, ["team channel", "DM to a senior person"], 210), fb(k))
TAB = [("Greeting", "Hi Priya, I hope you’re well.", "Hi everyone 👋 / Hey team!"),
       ("Why you’re writing", "Mark suggested I get in touch, so I’d like to introduce myself.", "Just a quick hello from the new guy!"),
       ("Who you are", "I’m Daniel Okafor, the new QA Lead. I’m responsible for …", "I’m Daniel, I’ve just joined as QA Lead."),
       ("Background", "Before this I worked at … as …", "Before this I spent five years at …"),
       ("Request / invitation", "Would you have 20 minutes for a quick call? I’d really appreciate your view on …", "Feel free to DM me! / Ping me anytime."),
       ("Ending", "Thanks in advance. I look forward to working with you.", "See you at the stand-up! / Can’t wait to work with you all."),
       ("Closing", "Best regards, / Kind regards,", "Cheers, / (nothing – just your name or an emoji)")]
GAP = [("Mark suggested I get in ___.", ["touch"], "<b>get in touch</b> = contact someone."),
       ("I’d like to ___ myself.", ["introduce"], "<b>I’d like to introduce myself</b> — polite reason for writing."),
       ("I’m ___ for the backend of the patient app.", ["responsible"], "<b>be responsible for</b> + noun / -ing."),
       ("Would you ___ 20 minutes for a quick call this week?", ["have"], "<b>Would you have … ?</b> = a polite request."),
       ("I’d really ___ your view on the Q1 priorities.", ["appreciate"], "<b>I’d appreciate</b> + noun (no <i>it</i> before the noun)."),
       ("I look forward ___ working with you.", ["to"], "<b>look forward to + -ing</b>: to working, not to work."),
       ("Feel ___ to DM me anytime.", ["free"], "<b>Feel free to</b> + verb = you can, it’s OK."),
       ("I’ve just ___ Northwind as a team lead.", ["joined"], "<b>join</b> a company; present perfect + <b>just</b> = it happened very recently.")]
R.shuffle(GAP)
g3 = ""
for i, (t, a, why) in enumerate(GAP):
    k = "f3b_%d" % (i + 1); K[k] = a; WHY[k] = why
    g3 += '<div class="row">%s) %s%s</div>' % (L[i], t.replace("___", inp(k, 120, "…")), fb(k))
s3 = ('<p class="ins">' + X(3, "A") + '<b>More formal or informal?</b> Where would you write it: in the team channel or in a DM to a senior person you haven’t met?</p>' + f3 + ctl("f3") +
      '<div class="gbox"><div class="gh">Introducing yourself in Slack</div><table class="tt2" style="border-collapse:collapse;font-size:15px;width:100%">'
      '<tr><td></td><td style="padding:3px 12px 6px 0"><b>More formal · DM to a senior person</b></td><td><b>Informal · team channel</b></td></tr>' +
      "".join('<tr><td style="padding:3px 12px 3px 0;color:#8a8b8d;white-space:nowrap">%s</td><td style="padding:3px 12px 3px 0">%s</td><td>%s</td></tr>' % r for r in TAB) +
      '</table><p style="margin-top:8px">Even a “formal” Slack message is shorter than an email: no <i>Dear</i>, no <i>I am writing to…</i>, short paragraphs. '
      'Informal does not mean careless: no <i>ur, smth, lol</i>, one or two emoji.</p></div>' +
      '<p class="ins" style="margin-top:20px">' + X(3, "B") + 'Complete the phrases.</p>' + g3 + ctl("f3b"))

# ---------- 4 Grammar: adverbs of degree ----------
AD = [("I’m ___ excited to join the team!", ["really", "a bit"], "really", "<b>really / very</b> make a positive adjective stronger."),
      ("I’m ___ nervous about my first stand-up.", ["a bit", "absolutely"], "a bit", "<b>a bit / slightly</b> + a negative feeling: softer, more polite."),
      ("The onboarding was ___ amazing!", ["absolutely", "very"], "absolutely", "<b>amazing</b> is an extreme adjective → <b>absolutely</b>, not <i>very</i>."),
      ("I’m ___ sure the bug is in the date filter, but I need to test it.", ["fairly", "extremely"], "fairly", "<b>fairly</b> = more than a little, but not 100%."),
      ("The release is ___ late – two days, not more.", ["slightly", "extremely"], "slightly", "<b>slightly</b> = a little (often with negative ideas)."),
      ("Migrating 40 services in one month was ___ hard.", ["extremely", "absolutely"], "extremely", "<b>hard</b> is a normal adjective → <b>extremely / very / really</b>."),
      ("The new CI pipeline is ___ fast – builds take two minutes now.", ["pretty", "a bit"], "pretty", "<b>pretty</b> = quite, very (informal, positive)."),
      ("I was ___ exhausted after the release night.", ["absolutely", "fairly"], "absolutely", "<b>exhausted</b> = extremely tired, an extreme adjective → <b>absolutely</b>.")]
R.shuffle(AD)
g4 = ""
for i, (t, opts, a, why) in enumerate(AD):
    k = "g4_%d" % (i + 1); K[k] = [a]; WHY[k] = why
    g4 += '<div class="row">%s) %s%s</div>' % (L[i], t.replace("___", sel(k, opts, 120)), fb(k))
s4 = ('<p class="ins">' + X(4, "A") + '<b>Adverbs of degree.</b> Find six words in Daniel’s messages (A, B, C) that make an adjective or a verb stronger or softer.</p>' +
      inp("g4a", 420, "really, …") +
      '<button class="btn l" onclick="model(\'m4a\')" style="margin-left:8px">Show answer</button><div class="model" id="m4a">A: really excited · slightly nervous · a pretty serious runner\nB: working quite closely · I’d really appreciate\nC: fairly sure</div>' +
      '<div class="gbox"><div class="gh">Adverbs of degree</div>'
      '<p>weaker ← <b>a bit · slightly</b> · <b>fairly</b> · <b>quite</b> · <b>pretty</b> · <b>really · very</b> · <b>extremely</b> → stronger</p>'
      '<p><b>a bit / slightly</b> + negative ideas: <i>a bit nervous, slightly late</i> (not <i>a bit excited</i>).</p>'
      '<p>Extreme adjectives (<i>amazing, exhausted, perfect, impossible, delighted</i>) → <b>absolutely / really</b>, not <i>very</i>: <i>absolutely amazing</i>.</p>'
      '<p>Word order: <b>I’m really excited.</b> · <b>I really appreciate it.</b> · <b>a pretty serious runner</b> (adverb before the adjective).</p>'
      '<p>Slack loves <b>really</b> and <b>pretty</b>. <b>quite</b> in British English often means “fairly”: <i>quite good</i> = OK, not amazing.</p></div>' +
      '<p class="ins" style="margin-top:20px">' + X(4, "B") + 'Choose the correct adverb.</p>' + g4 + ctl("g4") +
      '<p class="ins" style="margin-top:20px">' + X(4, "C") + '<b>About you.</b> Write three sentences about your job with three different adverbs from the box.</p>' +
      ta("g4c", "My team is pretty … · I’m a bit … about … · AI agents are extremely …", 70))

# ---------- 5 Task: writing ----------
BAD = chat("# introductions", "Taras", "09:05 · draft", "hey all!! I am Taras. I am team lead which works with backend. In my team people doesn’t do routine tasks, AI agents does it at night. "
           "I should to say I very excited. we still thinking about the release plan. ping me if smth", "#c4642a")
def counter_js(field, lo, hi, pats):
    return (r"""(function(){const P=%s;const f=document.querySelector('[data-k=%s]');const ch=document.getElementById('chk_%s');const wc=document.getElementById('wc_%s');
ch.innerHTML=P.map(p=>'<span>'+p[0]+'</span>').join('');function u(){const v=(f.value||'').toLowerCase().replace(/[’]/g,"'");const n=(v.match(/\S+/g)||[]).length;let k=0;
[...ch.children].forEach((s,i)=>{const on=P[i][1].some(x=>v.includes(x));s.classList.toggle('on',on);if(on)k++});wc.textContent=n+' words (%d–%d) · '+k+' / '+P.length+' parts of the message'+(n>=%d&&n<=%d&&k>=P.length-1?' ✓':'')}
f.addEventListener('input',u);const old=window.afterFill;window.afterFill=()=>{if(old)old();u()};u()})();""" % (pats, field, field, field, lo, hi, lo, hi))
PAT_A = json.dumps([["Greeting", ["hi everyone", "hi all", "hey team", "hi team", "hello everyone"]], ["Name + role", ["i'm taras", "i am taras"]],
                    ["Just joined", ["just joined", "new team lead", "i've joined"]], ["Background", ["before this", "before that", "years"]],
                    ["Adverb", ["really", "pretty", "a bit", "slightly", "extremely", "quite", "fairly", "absolutely"]], ["Invitation", ["feel free", "ping me", "dm me", "say hi"]]])
PAT_B = json.dumps([["Greeting", ["hi priya", "hello priya"]], ["Why", ["suggested", "introduce myself", "get in touch"]], ["Who you are", ["i'm taras", "team lead"]],
                    ["Why together", ["work closely", "working closely", "together", "responsible"]], ["Request", ["would you have", "could we", "would you be"]],
                    ["Ending", ["look forward", "thanks in advance", "appreciate"]], ["Closing", ["regards", "best,", "thanks,"]]])
s5 = ('<div class="bsec wr">TASK</div><p class="ins">' + X(5, "A") + '<b>Fix the draft.</b> Taras wrote this in a hurry. Find the mistakes and rewrite it as a good #introductions message.</p>' + BAD +
      ta("t5a", "Hi everyone 👋 I’m Taras, …", 90) +
      '<button class="btn l" onclick="model(\'m5a\')" style="margin-top:6px">Show model answer</button><div class="model" id="m5a">'
      'Hi everyone 👋 I’m Taras, a team lead who works on the backend. In my team, people don’t do routine tasks – AI agents do them at night. I must say I’m really excited to be here! '
      'We’re still thinking about the release plan, so feel free to ping me with ideas.\n\n'
      'Fixed: hey all!! → Hi everyone · I am team lead → a team lead · which → who (people) · people doesn’t → people don’t · agents does it → agents do them · '
      'I should to say → I must say (no “to” after modals) · I very excited → I’m really excited · we still thinking → we’re still thinking · ping me if smth → feel free to ping me</div>' +
      '<p class="ins" style="margin-top:20px">' + X(5, "B") + '<b>Your message in #introductions</b> (50–80 words). Name and role, background, one thing you’re working on, how you feel (an adverb!), an invitation.</p>' +
      ta("t5b", "Hi everyone 👋 …", 150) + '<div class="res" id="wc_t5b"></div><div class="chk2" id="chk_t5b"></div>' +
      '<p class="ins" style="margin-top:20px">' + X(5, "C") + '<b>Your DM to Priya Shah</b> (60–90 words). Why you’re writing, who you are, why you’ll work together, a request for a short call, a polite ending.</p>' +
      ta("t5c", "Hi Priya, I hope you’re well. …", 170) + '<div class="res" id="wc_t5c"></div><div class="chk2" id="chk_t5c"></div>' +
      '<details class="card" style="margin-top:20px;border-style:dashed"><summary style="cursor:pointer;font-weight:700">★ Extra · A Jira comment on NW-214</summary>'
      '<p class="hint">You take over NW-214 (<i>“Night sync job fails on Mondays”</i>) from Sam, who is on holiday. Write a comment for @Olena: you took it over (and why), what you think the problem is, what you’ll do and by when.</p>' +
      ta("t5x", "Hi @Olena, I’ve taken over this ticket from Sam, who …", 70) + '</details>')

# ---------- 6 Speaking: the stand-up and the call ----------
OUTC = ('<div class="gbox" style="border-color:#3a7bd5;background:#f5f9ff"><div class="gh" style="color:#2b5fb0">Why we finish with speaking</div>'
        '<p><b>What we practise:</b> introducing yourself live to a new team, and a first call with a senior colleague: who you are, what you do, what you want, a polite next step.</p>'
        '<p><b>Why:</b> in a real job the Slack message comes first, and then people meet you on a call. The same information, but spoken, with no time to think.</p>'
        '<p><b>What you take away:</b> your #introductions message, your DM to a senior person, your 60-second live intro, and phrases for formal and informal situations.</p>'
        '<p><b>Outcome:</b> you can introduce yourself to new colleagues in writing and in speaking, and choose a more formal or a more informal style.</p></div>')
s6 = ('<p class="ins">' + X(6, "A") + '<b>The stand-up.</b> 10:00, your first stand-up at Northwind. Mark says: <i>“Taras, would you like to say a few words about yourself?”</i> '
      'Speak for <b>60 seconds</b>. No reading: look at your Slack message once, then speak. Then answer the team’s questions.</p>' +
      CARD('Name and role · where you worked before · one thing you’re working on now · how you feel · a question back to the team') +
      '<p class="ins" style="margin-top:20px">' + X(6, "B") + '<b>The call with Priya.</b> Priya answered your DM: <i>“Happy to! Thursday 3 pm your time?”</i> It’s Thursday. Have a 4-minute call: '
      'thank her, say who you are, ask about the Q1 priorities, show interest, agree on a next step and finish politely.</p>' +
      CARD('<i>Thanks for finding the time. · As I said in my message, … · What are the main priorities for Q1? · That sounds really … · Could you tell me more about …? · '
           'Shall we …? · It’s been great talking to you.</i>') +
      '<p class="ins" style="margin-top:20px">' + X(6, "C") + 'What went well? What will you change in your Slack messages after speaking?</p>' + ta("s6c", "It went well when I … In my DM I’ll change …", 60) +
      OUTC + '<div style="margin-top:20px">%s</div>' % (SELF % "How well can you introduce yourself to new colleagues in writing and in speaking?"))

CSS = ('const st=document.createElement("style");st.textContent=".chat{border:1px solid #ddd;border-radius:8px;padding:12px 16px;max-width:760px;background:#fff;line-height:1.7;margin:4px 0 12px}'
       '.chat .who{font-weight:600}.chat .tm{color:#8a8b8d;font-size:13px;margin-left:6px}.chat .ch{color:#8a8b8d;font-size:13px;margin-bottom:6px}.chat .av{display:inline-block;width:26px;height:26px;border-radius:6px;color:#fff;text-align:center;font-weight:600;line-height:26px;margin-right:8px;font-size:14px}'
       '.chat .msg{margin:4px 0 0 34px}.lab{font-weight:600;color:#c4642a;margin-top:10px}.jira{border:1px solid #dfe1e6;border-radius:6px;max-width:760px;background:#fff;margin:4px 0 12px}'
       '.jira .jh{background:#f4f5f7;padding:8px 14px;font-weight:600;font-size:15px}.jira .jk{color:#0052cc;margin-right:8px}.jira .jc{padding:10px 14px;line-height:1.7}.jira .tm{color:#8a8b8d;font-size:13px}'
       '.chk2 span{display:inline-block;background:#f3f4f5;border-radius:14px;padding:3px 10px;margin:3px;font-size:14.5px}.chk2 span.on{background:#d9f2e2;color:#1e6b3d}";document.head.appendChild(st);')
VOC = [("Introducing yourself", ["introduce yourself", "get in touch", "I’ve just joined …", "be responsible for", "before this I …", "feel free to DM me", "ping me", "work closely with",
                                 "take over a ticket", "Would you have 20 minutes …?", "I’d really appreciate …", "I look forward to working with you", "Thanks in advance", "Best regards"]),
       ("Adverbs of degree", ["a bit / slightly", "fairly", "quite", "pretty", "really / very", "extremely", "absolutely (+ amazing, exhausted)"]),
       ("Slack & Jira", ["a channel", "a DM (direct message)", "a thread", "a Jira ticket", "a comment", "a stand-up"]),
       ("From the 1.4 article", ["follow up with", "check in with", "keep it professional", "get to know", "open doors"])]
SK = {"w1": "vocabulary", "l1": "vocabulary", "m2": "reading", "f3": "vocabulary", "f3b": "vocabulary", "g4": "grammar:Adverbs of degree"}
html = tagged(SK)("1.5", "Writing: Introducing yourself", "LESSON · WRITING + SPEAKING",
                  "Learners can introduce themselves to new colleagues in Slack and Jira, choosing a more formal or informal style, and then introduce themselves live.",
                  "BP B1 1.5 Introducing yourself · Lesson", CODE,
                  [("Homework", s0), ("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6 Speaking", s6)], K, VOC,
                  extra_js=CSS + counter_js("t5b", 50, 80, PAT_A) + counter_js("t5c", 60, 90, PAT_B))
html = html.replace("</body>", "<script>window.WHY=%s</script></body>" % json.dumps(WHY, ensure_ascii=False), 1)
open(os.path.join(OUTDIR, "lesson.html"), "w").write(html)
print("ok", OUTDIR)
