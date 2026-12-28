"""Oleksandra · starter pack after the first lesson 22.12 (General + Business English, project management).
Usage: build_ge_oleksandra_starter.py OUTDIR CODE  →  OUTDIR/starter-2026-12-22.html
What Vale promised on 22.12: listening tasks, project-management vocabulary, a ChatGPT prompt, instructions on how to
study vocabulary (collocations + spaced repetition), feedback and materials.
Listening audio: Google AI Studio only (script: /mnt/project-files/oleksandra/oleksandra-starter-ai-studio-script.txt),
file lessons/audio/starter-pm-meeting.mp3; until it exists the page shows a placeholder, no other TTS for the listening."""
import sys, os, json, random, re
from bp_page import fb, sel, inp, ta, ctl, SELF, tagged
import feedback_oleksandra as FO

OUTDIR = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
os.makedirs(OUTDIR, exist_ok=True)
K, WHY = {}, {}
R = random.Random(2212)
L = "abcdefghijklmn"
def X(n, l=""): return '<b class="x">%s</b><b>%s</b> ' % (n, l)
def GUIDE(t): return '<div class="card" style="background:#f4f6ff;border-left:4px solid #5b5fc7;margin:6px 0 14px;font-size:16.5px">🧭 %s</div>' % t
def V(*xs):
    out = []
    for x in xs:
        for y in (x, x.replace(",", "")):
            out += [y, y.replace("’", "'"), y.replace("'", "’")]
    return list(dict.fromkeys(out))
def combos(fmt, **parts):
    import itertools
    keys = list(parts)
    return V(*[fmt.format(**dict(zip(keys, vals))) for vals in itertools.product(*[parts[k] for k in keys])])
def EX0(q, a): return '<div class="row" style="opacity:.85"><b>0</b> %s<br><i style="color:#3a7a4e">✓ %s</i></div>' % (q, a)
def MB(i, txt, lab="Compare with a model answer"): return '<button class="btn l" onclick="model(\'%s\')" style="margin-top:6px">%s</button><div class="model" id="%s">%s</div>' % (i, lab, i, txt)
def RULE(title, body): return '<details class="ad rule"><summary>📘 Відкрий, подивись правило &middot; %s</summary><div class="rb">%s</div></details>' % (title, body)
def SAY(t, lab="🔊"): return '<button class="btn l say" type="button" onclick="say(%s)" aria-label="Listen">%s</button>' % (json.dumps(t).replace('"', "&quot;"), lab)

CSS = ('<style>.pmg{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:12px;margin:10px 0}'
       '.pm{background:#fff;border:1.5px solid #e6e9f1;border-radius:14px;padding:12px 14px}.pm h4{margin:0 0 4px;font-size:17px;font-weight:600;color:#1d2433;display:flex;justify-content:space-between;align-items:center;gap:8px}'
       '.pm .ua{color:#6a7590;font-size:13.5px}.pm .co{margin:6px 0 4px;font-size:15px}.pm .co b{font-weight:600;color:#c4642a}.pm .eg{font-size:15px;color:#344055;font-style:italic}'
       '.say{padding:2px 9px!important;font-size:14px!important;min-height:0}.rule{border:1.5px solid #c9d7f5;border-radius:10px;padding:4px 12px;background:#f7f9ff;margin:12px 0}'
       '.rule summary{padding:6px 0}.rb{font-size:15.5px;padding:2px 0 8px}.rb ul{margin:4px 0;padding-left:20px}.why{display:block;font-size:14px;color:#55607a;background:#f7f8fb;border-radius:8px;padding:5px 10px;margin:4px 0 2px}'
       '.why .ua{color:#7a6a9a}.ph{background:#fff8ec;border:1.5px dashed #f2b631;border-radius:12px;padding:12px 16px;max-width:600px;font-size:15.5px}'
       '.sched{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}.sched div{background:#eef4ff;border-radius:12px;padding:8px 12px;font-size:14.5px;min-width:110px}.sched b{display:block;font-size:16px;color:#2f5ec4}'
       '.menu{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;margin:10px 0}.menu div{background:#fbfbfd;border:1.5px solid #e6e9f1;border-radius:12px;padding:10px 14px;font-size:15.5px}'
       'pre.pr{white-space:pre-wrap;background:#f7f9fd;border:1px solid #e6e9f1;border-radius:12px;padding:14px;font:15px/1.55 "Fira Sans",sans-serif;margin:10px 0}'
       '.lt{display:inline-flex;gap:6px;margin:6px 0}.lt button{border:1.5px solid #c9d7f5;background:#fff;border-radius:99px;padding:6px 14px;font:500 15px "Fira Sans",sans-serif;cursor:pointer}.lt button.on{background:#4a78e0;border-color:#4a78e0;color:#fff}</style>')

BQ = ('<div class="card" style="background:linear-gradient(135deg,#eef4ff,#fdf3ff);border:0;margin-bottom:16px">'
      '<div style="font-size:12px;font-weight:700;letter-spacing:.06em;color:#5b6b8c">AFTER OUR FIRST LESSON ON 22.12</div>'
      '<div style="font-size:18px;font-weight:700;margin-top:4px">Your starter pack: project management phrases, a listening about a project meeting, your mistakes from Tuesday, '
      'a 1-minute “Tell me about yourself” and how to learn words so they stay.</div>'
      '<div style="font-size:15px;margin-top:6px;color:#4a5570">About 30 minutes a day. You don’t have to do everything in one go: choose what you feel like doing today. Your answers save automatically.</div></div>')

# ---------- 1 Project management phrases ----------
PM = [("a deadline", "дедлайн, кінцевий термін", "<b>meet</b> / <b>miss</b> / <b>extend</b> / <b>push back</b> a deadline · a <b>tight</b> deadline", "We worked late to meet the deadline."),
      ("on track · behind / ahead of schedule", "за планом · відстаємо / випереджаємо графік", "<b>be</b> on track · <b>keep</b> the project on track · a week behind schedule", "The design is on track, but testing is a week behind schedule."),
      ("a risk", "ризик", "<b>identify</b> / <b>assess</b> / <b>mitigate</b> / <b>reduce</b> / <b>avoid</b> a risk · a <b>potential</b> risk", "Let’s identify the main risks before we start."),
      ("a milestone", "важливий етап, контрольна точка", "<b>reach</b> / <b>hit</b> a milestone · a <b>key</b> milestone", "We reached our first milestone on Friday."),
      ("scope · scope creep", "обсяг робіт · «розповзання» обсягу", "<b>define</b> the scope · <b>agree on</b> the scope · scope creep", "The client keeps adding features: classic scope creep."),
      ("a stakeholder", "зацікавлена сторона", "<b>keep</b> stakeholders <b>in the loop</b> · <b>key</b> stakeholders", "I send a short update every Friday to keep the stakeholders in the loop."),
      ("resources", "ресурси (люди, час, гроші)", "<b>allocate</b> resources · a <b>lack of</b> resources", "We need to allocate more resources to testing."),
      ("a bottleneck", "вузьке місце", "<b>cause</b> / <b>remove</b> a bottleneck · the <b>main</b> bottleneck", "Testing is the main bottleneck right now."),
      ("a priority", "пріоритет", "<b>set</b> priorities · a <b>top</b> priority · <b>prioritise</b> tasks", "The payment screen is our top priority this week."),
      ("a decision · sign off on", "рішення · офіційно затвердити", "<b>make</b> a decision · <b>sign off on</b> a plan / a budget", "The client has to sign off on the new plan by Wednesday."),
      ("follow up", "повернутися до питання, нагадати", "<b>follow up on</b> something · <b>follow up with</b> someone", "I’ll follow up with the client after the call."),
      ("a status update · action items", "звіт про стан · завдання після зустрічі", "<b>give</b> a status update · <b>agree on</b> action items", "Let’s finish with the action items: who does what and by when.")]
pm = "".join('<div class="pm"><h4><span>%s</span>%s</h4><div class="ua">%s</div><div class="co">%s</div><div class="eg">%s</div></div>'
             % (w, SAY(re.sub("<[^>]+>", "", w + ". " + eg)), ua, co, eg) for w, ua, co, eg in PM)
MATCH = [("meet", "a deadline"), ("reach", "a milestone"), ("mitigate", "a risk"), ("allocate", "resources"), ("set", "priorities"),
         ("keep stakeholders", "in the loop"), ("sign off", "on the plan"), ("give", "a status update"), ("remove", "a bottleneck")]
nouns = sorted(n for _, n in MATCH)
m1 = ""
for i, (v, n) in enumerate(MATCH):
    k = "m1_%d" % (i + 1); K[k] = [n]; WHY[k] = "<b>%s %s</b>" % (v, n)
    m1 += '<div class="row"><b style="display:inline-block;min-width:190px">%d) %s</b> %s%s</div>' % (i + 1, v, sel(k, nouns, 240), fb(k))
NU = [("The holiday season is too risky, so we decided not to launch in December at all. We ___ the risk.", "avoided", "<b>avoid</b> = you don’t do the risky thing at all. <span class=\"ua\">avoid — взагалі не робимо ризиковану річ.</span>"),
      ("We know the expert may send the materials late, so we prepare everything else early. We ___ the risk.", "mitigated", "<b>mitigate</b> = the risk is still there, but you prepare a “cushion” so it hurts less. <span class=\"ua\">mitigate — ризик лишається, але ми «підкладаємо подушку».</span>"),
      ("A second tester will ___ the number of bugs before the launch.", "reduce", "<b>reduce</b> = make smaller. <span class=\"ua\">reduce — зменшити.</span>"),
      ("Check every invoice twice to ___ mistakes: we want as few as possible.", "minimise", "<b>minimise</b> = make as small as possible. <span class=\"ua\">minimise — звести до мінімуму.</span>"),
      ("A plan B helps us ___ the impact of a delay.", "mitigate", "<b>mitigate the impact</b> = make the effect less bad. <span class=\"ua\">пом’якшити вплив.</span>")]
nu = ""
for i, (t, a, why) in enumerate(NU):
    k = "n1_%d" % (i + 1); K[k] = [a] + (["minimize"] if a == "minimise" else []); WHY[k] = why
    nu += '<div class="row">%d) %s%s</div>' % (i + 1, t.replace("___", sel(k, ["avoided", "mitigated", "reduce", "minimise", "mitigate"], 130)), fb(k))
GAP = [("The design team is doing well: we’re on ___ .", V("track"), "<b>on track</b> = going as planned."),
       ("Testing is slow, so we’re two days ___ schedule.", V("behind"), "<b>behind schedule</b> = late. The opposite: <b>ahead of</b> schedule."),
       ("If the client adds more features, we’ll ___ the deadline.", V("miss"), "<b>miss a deadline</b> ↔ <b>meet a deadline</b>."),
       ("Can we push ___ the deadline by one week?", V("back"), "<b>push back</b> a deadline = move it later."),
       ("I’ll send a short update on Friday to keep everyone in the ___ .", V("loop"), "<b>keep someone in the loop</b> = keep them informed."),
       ("After the meeting I’ll follow ___ with the designer.", V("up"), "<b>follow up with</b> someone."),
       ("The manager needs to sign ___ on the budget first.", V("off"), "<b>sign off on</b> = officially approve.")]
gp = ""
for i, (t, a, why) in enumerate(GAP):
    k = "g1_%d" % (i + 1); K[k] = a; WHY[k] = why
    gp += '<div class="row">%d) %s%s</div>' % (i + 1, t.replace("___", inp(k, 110, "…")), fb(k))
s1 = (CSS + BQ + GUIDE("<b>Phrases, not single words.</b> Read the cards and listen. Notice the <b style=\"color:#c4642a\">partner words</b>: they are what makes you sound natural. Then do the exercises without looking, and check.") +
      '<p class="ins">' + X(1, "A") + '<b>12 phrases every project manager uses.</b></p><div class="pmg">' + pm + '</div>' +
      '<p class="ins" style="margin-top:18px">' + X(1, "B") + '<b>Partners.</b> Match the verb with its partner.</p>' + m1 + ctl("m1") +
      '<p class="ins" style="margin-top:20px">' + X(1, "C") + '<b>avoid, mitigate, reduce or minimise?</b> Remember our lesson: they are not the same.</p>' + nu + ctl("n1") +
      RULE("avoid / reduce / minimise / mitigate a risk",
           "<ul><li><b>avoid</b> a risk: you don’t do the risky thing. <span class=\"ua\">уникнути: не робимо цього взагалі</span></li>"
           "<li><b>reduce</b> / <b>minimise</b> a risk: make the chance or the size smaller / as small as possible. <span class=\"ua\">зменшити / звести до мінімуму</span></li>"
           "<li><b>mitigate</b> a risk: you accept that it may happen and prepare in advance so the impact is softer. <span class=\"ua\">пом’якшити: «підкладаємо подушку»</span></li>"
           "<li>Also: <b>mitigate the impact</b>, <b>mitigate the damage</b>.</li></ul>") +
      '<p class="ins" style="margin-top:20px">' + X(1, "D") + '<b>One word is missing.</b> No word list this time.</p>' + gp + ctl("g1"))

# ---------- 2 Listening (AI Studio audio) ----------
SCRIPT = [("Rachel", "Okay, let’s get started. Thanks for joining, everyone. This is our weekly status update for the coffee app. Tyler, can you start with the design?"),
          ("Tyler", "Sure. The good news is we’re on track with the menu screens. We reached our first milestone on Friday."),
          ("Rachel", "Great job. And the payment screen?"),
          ("Tyler", "That’s the problem. We’re about a week behind schedule. The client keeps adding small features, like a tip button and a loyalty card."),
          ("Rachel", "So, scope creep again."),
          ("Tyler", "Exactly. Every little change takes time."),
          ("Rachel", "Okay. Megan, how does that affect marketing?"),
          ("Megan", "Well, our ad campaign starts on March first. If the app isn’t ready, we’ll miss the deadline, and the ads will send people to an app that doesn’t work."),
          ("Rachel", "That’s a serious risk. Let’s think about how we can mitigate it. Tyler, what’s the main bottleneck?"),
          ("Tyler", "Testing. We only have one tester, and she’s also working on another project."),
          ("Rachel", "Then we need to allocate more resources. I’ll ask the head of IT for a second tester for two weeks."),
          ("Megan", "Should we push back the launch date?"),
          ("Rachel", "Not yet. Let’s agree on the scope first. I’ll talk to the client today: the tip button stays, but the loyalty card moves to version two. I need the client to sign off on that by Wednesday."),
          ("Megan", "And if they say no?"),
          ("Rachel", "Then we have a plan B: we launch on time with a simple version, and we keep the stakeholders in the loop every Friday. No surprises."),
          ("Tyler", "Sounds good to me."),
          ("Rachel", "Perfect. So, action items. Tyler, send me the list of unfinished features by tomorrow. Megan, prepare two versions of the campaign, just in case. And I’ll follow up with the client and the head of IT."),
          ("Megan", "Got it."),
          ("Rachel", "Thanks, everyone. Same time next week.")]
script_html = "".join("<p style=\"margin:0 0 6px\"><b>%s:</b> %s</p>" % (s, t) for s, t in SCRIPT)
AUDIO = ('<audio id="auL" controls preload="metadata" style="width:100%;max-width:560px;display:none" src="audio/starter-pm-meeting.mp3"></audio>'
         '<div class="ph" id="auPH">🎧 <b>The audio is on its way.</b> Your teacher is recording it with real voices. Come back to this step a bit later, or start with steps 1, 3 and 5.</div>')
TF = [("The menu screens are behind schedule.", "False", "<i>We’re on track with the menu screens.</i>"),
      ("The payment screen is late because the client keeps adding features.", "True", "<i>The client keeps adding small features, like a tip button and a loyalty card.</i>"),
      ("Megan thinks a late app is a problem for the ad campaign.", "True", "<i>The ads will send people to an app that doesn’t work.</i>"),
      ("The main bottleneck is design.", "False", "<i>Testing. We only have one tester.</i>"),
      ("Rachel decides to push back the launch date.", "False", "<i>Should we push back the launch date? – Not yet.</i>"),
      ("Both new features will be in the first version of the app.", "False", "<i>The tip button stays, but the loyalty card moves to version two.</i>"),
      ("Rachel will talk to the client herself.", "True", "<i>I’ll talk to the client today … I’ll follow up with the client.</i>")]
tf = ""
for i, (t, a, why) in enumerate(TF):
    k = "t2_%d" % (i + 1); K[k] = [a]; WHY[k] = why
    tf += '<div class="row">%s) %s %s%s</div>' % (L[i], t, sel(k, ["True", "False"], 100), fb(k))
HEARD = [("We’re ___ with the menu screens.", V("on track"), "<i>We’re <b>on track</b> with the menu screens.</i>"),
         ("We reached our first ___ on Friday.", V("milestone"), "<b>reach a milestone</b>"),
         ("We’re about a week ___ .", V("behind schedule"), "<b>behind schedule</b>"),
         ("So, ___ again.", V("scope creep"), "<b>scope creep</b>: the client keeps adding things."),
         ("If the app isn’t ready, we’ll ___ .", V("miss the deadline"), "<b>miss the deadline</b>"),
         ("Let’s think about how we can ___ it.", V("mitigate"), "<b>mitigate</b> a risk"),
         ("What’s the main ___ ?", V("bottleneck"), "<b>the main bottleneck</b>"),
         ("Then we need to ___ more resources.", V("allocate"), "<b>allocate resources</b>"),
         ("I need the client to ___ that by Wednesday.", V("sign off on"), "<b>sign off on</b> something"),
         ("We keep the stakeholders ___ every Friday.", V("in the loop"), "<b>keep someone in the loop</b>"),
         ("And I’ll ___ the client and the head of IT.", V("follow up with"), "<b>follow up with</b> someone")]
hd = ""
for i, (t, a, why) in enumerate(HEARD):
    k = "h2_%d" % (i + 1); K[k] = a; WHY[k] = why
    hd += '<div class="row">%d) %s%s</div>' % (i + 1, t.replace("___", inp(k, 150, "…")), fb(k))
s2 = (GUIDE("<b>How to listen.</b> First time: just listen for the main idea, don’t stop. Second time: stop and replay the parts you missed. "
            "Don’t read the script until you finish 2C: your ears do the work, not your eyes.") +
      '<p class="ins">' + X(2, "") + '<b>A weekly status meeting.</b> Rachel is a project manager. Her team is building an app for a coffee chain. <span class="hint">(about 2 minutes)</span></p>' + AUDIO +
      '<p class="ins" style="margin-top:16px">' + X(2, "A") + '<b>First listening.</b> What is the main problem in the project, and what is Rachel’s plan? Two or three sentences.</p>' +
      ta("a2", "The main problem is … Rachel’s plan is …", 60) +
      MB("m2a", "The payment screen is about a week behind schedule because the client keeps adding features (scope creep), and testing is a bottleneck. "
                "Rachel wants a second tester, will ask the client to move the loyalty card to version two, and has a plan B: launch on time with a simple version.") +
      '<p class="ins" style="margin-top:20px">' + X(2, "B") + '<b>Second listening.</b> True or False?</p>' + tf + ctl("t2") +
      '<p class="ins" style="margin-top:20px">' + X(2, "C") + '<b>Write the words you heard.</b> No word list: listen again if you need.</p>' + hd + ctl("h2") +
      '<p class="ins" style="margin-top:20px">' + X(2, "D") + '<b>Think like a project manager.</b> Do you agree with Rachel’s decision <b>not</b> to push back the launch date? '
      'What else could she do to mitigate the risk? Write 4–5 sentences and use at least three phrases from step 1.</p>' +
      ta("d2", "I think Rachel is right / wrong because … To mitigate the risk, I would also …", 110) +
      MB("m2d", "I think Rachel is right not to push back the launch yet, because the ad campaign is already planned. "
                "But she should also set clear priorities: the payment screen is the top priority, everything else can wait. "
                "To mitigate the risk, I would agree on the scope in writing, so the client can’t keep adding features. "
                "I would also keep the stakeholders in the loop twice a week, not only on Fridays. "
                "If the client doesn’t sign off on the plan by Wednesday, I would push back the campaign, not the app.") +
      '<details class="ad" style="margin-top:18px"><summary>📄 Open the script (after 2C)</summary><div class="card" style="font-size:16px;background:#fbfbfd">' + script_html + '</div></details>')

# ---------- 3 Your mistakes from Tuesday ----------
C3 = [("I feel myself like a cleaner.", combos("I feel like a cleaner{e}", e=["", ".", " sometimes", " sometimes."]) + combos("Sometimes I feel like a cleaner{e}", e=["", "."]),
       "<i>feel myself</i> = touch myself. For “I feel as if I am…” → <b>feel like + noun</b>.", "feel myself = «торкаюся себе». «Почуваюся як» → feel like + іменник."),
      ("I was a pupil of the third form.", V("I was in third grade.", "I was in the third grade.", "I was a third grader.", "I was in grade three.", "I was in year three."),
       "<i>pupil</i> and <i>form</i> sound very old. Today: <b>I was in third grade</b> or <b>I was a third grader</b>.", "pupil і form — застарілі. Сьогодні кажуть grade."),
      ("Her showed me her love for English.", V("She showed me her love for English."),
       "The subject is <b>she</b>; <i>her</i> is an object (to her, with her) or “її”.", "Підмет — she. her — «її» або «їй»."),
      ("I have been learning English with her for four years. (The lessons finished long ago.)", combos("I studied English with her for four years{e}", e=["", "."]) + combos("I learned English with her for four years{e}", e=["", "."]) + combos("I {v} with her for four years{e}", v=["studied", "had lessons"], e=["", "."]),
       "The lessons are over → <b>past simple</b>. <i>have been learning</i> means it still continues now.", "Уроки закінчились → past simple. have been learning = досі триває."),
      ("My teacher told that she has already taught me everything.", combos("My teacher {s} that she had already taught me everything{e}", s=["told me", "said"], e=["", "."]),
       "<b>told + person</b> (told me) or <b>said</b>. A story about the past: <i>has taught</i> → <b>had taught</b>.", "told + кому або said. У минулому: has taught → had taught."),
      ("I cannot make myself doing this.", combos("I {c} make myself do this{e}", c=["can’t", "cannot", "can not"], e=["", "."]) + combos("I {c} make myself do it{e}", c=["can’t", "cannot"], e=["", "."]),
       "<b>make + someone + verb</b>: no <i>to</i>, no <i>-ing</i>.", "make + хтось + дієслово без to і без -ing."),
      ("I even don’t know what I want to do.", combos("I don’t even know what I want to do{e}", e=["", "."]) + combos("I do not even know what I want to do{e}", e=["", "."]),
       "<b>even</b> goes after <i>don’t</i>, before the main verb.", "even стоїть після don’t, перед основним дієсловом."),
      ("A lot of IT professions won’t be so demandable.", combos("A lot of IT professions won’t be so in demand{e}", e=["", "."]) + combos("A lot of IT professions {w} be in such demand{e}", w=["won’t", "will not"], e=["", "."]) + combos("A lot of IT professions will not be so in demand{e}", e=["", "."]),
       "There is no word <i>demandable</i>. We say <b>be in demand</b>.", "Слова demandable немає. Кажемо be in demand."),
      ("I had private lessons at another teacher.", combos("I had private lessons with another teacher{e}", e=["", "."]),
       "Lessons <b>with</b> a teacher (<i>at</i> is for places: at school, at university).", "Уроки with a teacher. at — для місць."),
      ("That were very interesting lessons.", combos("{t} were very interesting lessons{e}", t=["Those", "They", "These"], e=["", "."]),
       "Plural → <b>those / these / they</b> + were.", "Множина → those / these / they."),
      ("I’d like to try myself at project management.", combos("I’d like to try my hand at project management{e}", e=["", "."]) + combos("I would like to try my hand at project management{e}", e=["", "."]) + combos("I’d like to give project management a try{e}", e=["", "."]) + combos("I’d like to try project management{e}", e=["", "."]),
       "<i>try myself</i> is a word-for-word translation. We say <b>try my hand at</b> or <b>give it a try</b>.", "«Спробувати себе в» → try my hand at / give it a try.")]
c3 = ""
C3s = list(C3); R.shuffle(C3s)
for i, (wrong, ans, why_en, why_ua) in enumerate(C3s):
    k = "c3_%d" % (i + 1); K[k] = ans; WHY[k] = why_en
    c3 += ('<div class="row">%s) <s style="color:#8a93a8">%s</s><span class="why">💡 %s <span class="ua">&middot; %s</span></span>%s%s</div>'
           % (L[i], wrong, why_en, why_ua, inp(k, 420, "Write the correct sentence…"), fb(k)))
FL = [("I don’t ___ cooking today, let’s order pizza.", V("feel like"), "<b>feel like + -ing</b> = want to do."),
      ("After ten meetings in one day I ___ a robot.", V("feel like"), "<b>feel like + noun</b> = feel as if I am."),
      ("I didn’t sleep well, so I ___ very tired.", V("feel"), "<b>feel + adjective</b>: no <i>like</i>, no <i>myself</i>."),
      ("I’m not myself today. I don’t ___ myself.", V("feel like"), "<b>I don’t feel like myself</b> = I’m not my usual self.")]
fl = ""
for i, (t, a, why) in enumerate(FL):
    k = "f3_%d" % (i + 1); K[k] = a; WHY[k] = why
    fl += '<div class="row">%d) %s%s</div>' % (i + 1, t.replace("___", inp(k, 120, "…")), fb(k))
s3 = (GUIDE("These are <b>your</b> sentences from our lesson. Read why each one is a mistake, then write the whole correct sentence.") +
      '<p class="ins">' + X(3, "A") + '<b>Clean your English.</b></p>' + c3 + ctl("c3") +
      RULE("past simple or present perfect · say / tell",
           "<ul><li>A finished story → <b>past simple</b>: <i>I studied with her for four years. She showed me…</i> <span class=\"ua\">закінчена історія → past simple</span></li>"
           "<li>Still going on now → <b>present perfect continuous</b>: <i>I’ve been studying English since December.</i></li>"
           "<li><b>tell + person</b>: <i>She told me that…</i> · <b>say</b> without a person: <i>She said that…</i></li>"
           "<li>Reported speech in the past: <i>has taught → had taught, can → could, will → would</i>.</li></ul>") +
      RULE("make myself do · even / always",
           "<ul><li><b>make / let + someone + verb</b>: <i>I can’t make myself do it. Let me think.</i></li>"
           "<li><b>even, always, often</b>: after <i>don’t / can’t / be</i>, before the main verb: <i>I don’t even know. I always check the deadline.</i></li></ul>") +
      '<p class="ins" style="margin-top:20px">' + X(3, "B") + '<b>feel, feel like or feel like + -ing?</b> Write the missing word(s).</p>' + fl + ctl("f3") +
      RULE("feel / feel like",
           "<ul><li><b>feel + adjective</b>: <i>I feel tired.</i></li><li><b>feel like + noun</b> = feel as if I am: <i>I feel like a driver.</i></li>"
           "<li><b>feel like + noun / -ing</b> = want: <i>I feel like a cherry. I don’t feel like cooking.</i></li>"
           "<li>Never <i>feel myself</i> for emotions. <span class=\"ua\">Ніколи feel myself для почуттів: це «торкаюся себе».</span></li></ul>"))

# ---------- 4 Tell me about yourself ----------
s4 = ('<p class="ins">' + X(4, "A") + '<b>“Tell me about yourself”</b> at an interview for a project management job. Plan it, say it, record it (about 1 minute).</p>' +
      '<div class="card" style="background:#fbfbfd"><b>Plan</b><ol style="margin:6px 0 0;padding-left:22px;line-height:1.8">'
      '<li><b>Your background:</b> <i>I have a background in sales. I worked as … and later I was …</i></li>'
      '<li><b>What you are good at:</b> <i>I’m good at planning, setting priorities and making sure everything meets the deadline.</i></li>'
      '<li><b>Why project management:</b> <i>I’ve realised that what I enjoy most is organising processes, so I’d like to try my hand at project management.</i></li>'
      '<li><b>What you are doing now:</b> <i>At the moment I’m improving my English and learning the basics of project management.</i></li>'
      '<li><b>What you are looking for:</b> <i>I’m looking for a remote role where I can …</i></li></ol></div>' +
      '<div class="card" style="background:#f4f6ff;border-left:4px solid #5b5fc7">💬 If a word doesn’t come, don’t stop: <i>What’s the word… · How can I put it… · Let me say it another way.</i></div>' +
      MB("m4", "I have a background in sales. I started as a sales manager, and later I was head of a sales department, so I’m used to planning, setting targets and working with people. "
               "Over the last few years I’ve realised that what I enjoy most is organising processes: making a plan, setting priorities and checking that everything meets the deadline. "
               "That’s why I’d like to try my hand at project management. At the moment I’m improving my English and learning the basics of project management: scope, risks, milestones and stakeholders. "
               "I’m looking for a remote role where I can use my organisational skills and grow as a project manager.\n\n(about 120 words = about 1 minute)", "Show an example") +
      '<p class="ins" style="margin-top:14px">Your notes (key words only, not full sentences):</p>' + ta("c4a", "sales · head of department · planning, priorities, deadlines · why PM · now: English + PM basics · remote role", 60) +
      '<p class="ins" style="margin-top:14px">' + X(4, "B") + '<b>Record a Telegram voice message</b> and send it to Valentyna. Say it <b>twice</b>: the second time more smoothly. Don’t read: use only your notes. '
      'Check: past simple for your past jobs, <i>try my hand at</i>, and one project management phrase.</p>' +
      inp("c4b", 340, "Sent? Write “sent” and how long it was.") +
      '<p class="ins" style="margin-top:14px">' + X(4, "C") + '<b>Write it.</b> Now write your answer (5–6 sentences). Writing after speaking helps you notice your mistakes.</p>' +
      ta("c4c", "I have a background in …", 120))

# ---------- 5 How to learn words + ChatGPT prompt ----------
PROMPT_RU = FO.WORD_PROMPT
PROMPT_UA = PROMPT_RU.replace("Write the explanations in Russian and the examples in English.", "Write the explanations in Ukrainian and the examples in English.")
esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;")
s5 = ('<div class="bsec">How to learn words <span class="sub">so they stay</span></div>' +
      '<ol style="line-height:1.75;font-size:16.5px;padding-left:22px">'
      '<li><b>Learn phrases, not single words.</b> Not <i>deadline</i>, but <i>meet a deadline, a tight deadline, push back a deadline</i>. When you speak, phrases come out together.</li>'
      '<li><b>Ask ChatGPT for a word card</b> (the prompt is below): meaning, pronunciation, collocations, examples and nuances.</li>'
      '<li><b>Choose 5–8 phrases a week</b> you will really use. Not everything: only what you like and need.</li>'
      '<li><b>Write your own sentence</b> with each phrase, about your life or your future job. Your sentence is easier to remember than the dictionary’s.</li>'
      '<li><b>Say it aloud.</b> Words you only read stay passive. Words you say become active.</li>'
      '<li><b>Repeat at the right time</b> (spaced repetition, below). Cover the meaning, remember the phrase, say your sentence, then check.</li></ol>' +
      '<p class="ins" style="margin-top:18px">' + X(5, "A") + '<b>Your repetition plan.</b> Day 0 is the day you learn a phrase. Then repeat it:</p>' +
      '<p style="margin:4px 0">Start date: <input type="date" id="srd" class="g" style="width:170px"></p><div class="sched" id="srs"></div>' +
      '<p class="hint">Tomorrow, then after 2 days, 4 days, a week, two weeks and a month. If you forgot a phrase, start its plan again. It’s normal: forgetting and remembering again is how memory works.</p>' +
      '<p class="ins" style="margin-top:18px">' + X(5, "B") + '<b>Your first 5 phrases.</b> Choose 5 phrases from step 1 and write your own sentence with each one.</p>' +
      EX0("meet a deadline", "I always make a plan for the week, so I meet my deadlines.") +
      "".join('<div class="row"><b>%d</b> %s %s</div>' % (i + 1, inp("w5p_%d" % (i + 1), 200, "phrase"), inp("w5s_%d" % (i + 1), 520, "my sentence")) for i in range(5)) +
      '<p class="ins" style="margin-top:18px">' + X(5, "C") + '<b>Word card prompt for ChatGPT.</b> Copy it and replace <b>[WORD]</b> with your word. Explanations in:</p>'
      '<div class="lt"><button type="button" class="on" data-p="ru">Russian</button><button type="button" data-p="ua">Ukrainian</button></div>'
      '<pre class="pr" id="prR">' + esc(PROMPT_RU) + '</pre><pre class="pr" id="prU" style="display:none">' + esc(PROMPT_UA) + '</pre>'
      '<button class="btn" type="button" id="cpP">Copy prompt</button>' +
      '<p class="ins" style="margin-top:20px">' + X(5, "D") + '<b>Your 30 minutes a day.</b> Choose what you feel like doing today. If listening doesn’t go today, do words or reading, and listen tomorrow.</p>'
      '<div class="menu"><div>🔁 <b>10 min · words</b><br>Your repetition plan + one new word card.</div>'
      '<div>🎧 <b>10–15 min · listening</b><br>This page, or a short video or TED Talk at your level (5–10 min), with your morning coffee. Replay the parts you missed.</div>'
      '<div>🗣 <b>5 min · speaking</b><br>Say your sentences aloud, or record a voice message.</div>'
      '<div>📖 <b>10 min · reading</b><br>A short article about project management or anything you like.</div></div>'
      '<p class="hint">Long series are hard work at this level: you can’t relax and you get tired. Short videos you can replay work better.</p>' +
      '<div class="card" style="background:linear-gradient(135deg,#eefaf3,#eef4ff);border:0;margin-top:22px">'
      '<b>✅ What you practised</b><ul style="margin:6px 0 10px;padding-left:20px;line-height:1.7">'
      '<li>12 project management phrases with their partner words</li><li>avoid / reduce / minimise / mitigate a risk</li>'
      '<li>A real-life status meeting: on track, behind schedule, scope creep, sign off on, action items</li>'
      '<li>Your own mistakes from 22.12: feel like, past simple, said / told, make myself do, in demand</li><li>“Tell me about yourself” for a project management interview</li></ul>'
      '<b>🎒 What you take away</b><ul style="margin:6px 0 0;padding-left:20px;line-height:1.7">'
      '<li>A ready 1-minute answer for any interview or first call</li><li>A way to learn words that works: phrases, your own sentences, spaced repetition and a ChatGPT word card</li></ul></div>' +
      '<div style="margin-top:20px">%s</div>' % (SELF % "How ready do you feel to talk about projects in English now?"))

VOC = [("Project management", ["meet / miss a deadline", "push back a deadline", "on track", "behind schedule", "reach a milestone", "scope creep", "keep stakeholders in the loop", "allocate resources", "the main bottleneck", "set priorities", "sign off on", "follow up with", "a status update", "action items"]),
       ("Risks", ["identify a risk", "avoid a risk", "reduce / minimise a risk", "mitigate a risk", "mitigate the impact"]),
       ("From our lesson", ["feel like + noun / -ing", "be in demand", "I was in third grade", "try my hand at", "get used to + -ing", "postpone"])]
XJS = ("window.WHY=" + json.dumps(WHY, ensure_ascii=False) + ";"
       "function _voice(u){const vs=speechSynthesis.getVoices();const v=vs.find(x=>/^en-US/i.test(x.lang))||vs.find(x=>/^en/i.test(x.lang));if(v)u.voice=v;u.lang='en-US';}"
       "function say(t){if(!('speechSynthesis' in window))return;speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t);_voice(u);u.rate=.88;speechSynthesis.speak(u)}"
       "(function(){const a=document.getElementById('auL'),p=document.getElementById('auPH');if(a){a.addEventListener('loadedmetadata',()=>{a.style.display='block';if(p)p.style.display='none'});a.addEventListener('error',()=>{a.style.display='none'},true)}"
       "const d=document.getElementById('srd'),o=document.getElementById('srs');if(d&&o){const iso=x=>x.toISOString().slice(0,10);let v='';try{v=localStorage.getItem('ol_srd')||''}catch(e){}d.value=v||iso(new Date());"
       "const steps=[[0,'Day 0 · learn'],[1,'tomorrow'],[2,'+2 days'],[4,'+4 days'],[7,'+1 week'],[14,'+2 weeks'],[30,'+1 month']];"
       "const draw=()=>{let t=new Date(d.value+'T12:00');if(isNaN(t))return;o.innerHTML=steps.map(([n,l])=>{t=new Date(t.getTime()+n*864e5);return '<div><b>'+t.toLocaleDateString('en-GB',{weekday:'short',day:'numeric',month:'short'})+'</b>'+l+'</div>'}).join('');try{localStorage.setItem('ol_srd',d.value)}catch(e){}};d.addEventListener('change',draw);draw()}"
       "let lang='ru';document.querySelectorAll('.lt button').forEach(b=>b.onclick=()=>{lang=b.dataset.p;document.querySelectorAll('.lt button').forEach(x=>x.classList.toggle('on',x===b));document.getElementById('prR').style.display=lang==='ru'?'':'none';document.getElementById('prU').style.display=lang==='ua'?'':'none'});"
       "const c=document.getElementById('cpP');if(c)c.onclick=()=>{const t=document.getElementById(lang==='ru'?'prR':'prU').innerText;navigator.clipboard.writeText(t).then(()=>{c.textContent='Copied ✓';setTimeout(()=>c.textContent='Copy prompt',1500)}).catch(()=>{})}})();")

html = tagged({"m1": "vocabulary", "n1": "vocabulary", "g1": "vocabulary", "t2": "listening", "h2": "listening", "c3": "grammar:Review 22.12", "f3": "grammar:feel / feel like"})(
    "0.1", "Starter pack", "HOMEWORK",
    "After our first lesson: learn project management phrases with their partner words, practise listening to a real-life project meeting, fix your mistakes from Tuesday, prepare your “Tell me about yourself” and learn how to make new words stay.",
    "GE Oleksandra 22 Dec: starter pack", CODE,
    [("1 PM phrases", s1), ("2 Listening", s2), ("3 Mistakes", s3), ("4 About yourself", s4), ("5 How to learn words", s5)], K, VOC, extra_js=XJS,
    footer="Starter pack after our first lesson on 22 December. Audio: dialogue voiced with Google AI Studio; the people are invented. ")
# B1+: everything in English – drop the Ukrainian halves of the shared hint messages
html = re.sub(r' · [^"·]*[а-яіїєґ]{3,}[^"]*"', '"', html)
html = html.replace('href="../../../index.html"', 'href="../index.html"')  # pages live in lessons/, not lessons/X/all/
open(os.path.join(OUTDIR, "starter-2026-12-22.html"), "w").write(html)

# AI Studio script for Vale
SD = "/mnt/project-files/oleksandra"
os.makedirs(SD, exist_ok=True)
with open(os.path.join(SD, "oleksandra-starter-ai-studio-script.txt"), "w") as f:
    f.write("Google AI Studio → Generate speech (multi-speaker; if it allows only 2 speakers, make Tyler and Megan one voice each in two takes, or give Megan's lines to a 3rd voice)\n"
            "Speaker 1: Rachel — female, American, project manager, calm, confident, natural pace\n"
            "Speaker 2: Tyler — male, American, designer, relaxed, friendly\n"
            "Speaker 3: Megan — female, American, marketing, lively, a bit worried\n"
            "Style: a short weekly status meeting on a video call; natural pace, not slow.\n"
            "Save as starter-pm-meeting.mp3 → ge-oleksandra/lessons/audio/\n\n")
    f.write("\n".join("%s: %s" % (s, t) for s, t in SCRIPT) + "\n")
print("ok", OUTDIR, len(K), "keys")
