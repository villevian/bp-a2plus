"""B1 1.2 · Before class (Taras, after lesson 30.11). Usage: build_b1_1-2_flip.py OUTDIR CODE
Bloom order: remember (word families) → understand (meaning) → apply (grammar from the homework check)
→ analyse (two LinkedIn profiles: tell vs show) → evaluate (career advice: video or text) → create (my 3 skills + voice)."""
import sys, os, json, random
from bp_page import page, fb, sel, inp, ta, ctl, radios, SELF, tagged

OUTDIR = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
os.makedirs(OUTDIR, exist_ok=True)
K, WHY = {}, {}
R = random.Random(12)
L = "abcdefghijklmnop"

def X(n, l): return '<b class="x">%s</b><b>%s</b> ' % (n, l)
def BQ(full):
    q = "Is it enough to <b>say</b> you have a skill?"
    return ('<div class="card" style="background:linear-gradient(135deg,#eef4ff,#fdf3ff);border:0;margin-bottom:16px">'
            '<div style="font-size:12px;font-weight:700;letter-spacing:.06em;color:#5b6b8c">TODAY’S QUESTION</div>'
            '<div style="font-size:%s;font-weight:700;margin-top:4px">%s</div>%s</div>') % (
            "20px" if full else "16px", q,
            '<div class="hint" style="margin-top:6px">On 30.11 you <b>named</b> your skills and built their nouns. Next lesson (1.2 Careers advice) is about <b>showing</b> them with facts and giving career advice. This homework is the bridge. · 🇺🇦 Ти назвав свої навички, тепер вчишся їх доводити фактами.</div>' if full else "")
def PLAN():
    return ('<div class="card" style="background:#fbfbfd;margin:0 0 14px"><b>🗓 Do it in 3 short sessions, not all at once</b> (about 20 minutes each):'
            '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px;margin-top:8px">'
            '<div class="card" style="margin:0;padding:10px"><b>Tuesday</b><br>Steps 1–3<br><span class="hint">words, meaning, rules</span></div>'
            '<div class="card" style="margin:0;padding:10px"><b>Wednesday</b><br>Steps 4–5<br><span class="hint">tell or show, advice</span></div>'
            '<div class="card" style="margin:0;padding:10px"><b>Thursday morning</b><br>Step 6<br><span class="hint">quick recall + your skills + voice</span></div></div>'
            '<div class="hint" style="margin-top:8px">Why: a break between sessions makes you forget a little, and remembering again is what makes words stay. · 🇺🇦 Перерви між сесіями — це не лінь, а частина методу: пригадування після паузи закріплює слова.</div></div>')
def GUIDE(en, ua): return '<div class="card" style="background:#f4f6ff;border-left:4px solid #5b5fc7;margin:6px 0 14px">🧭 %s<br><span class="hint">🇺🇦 %s</span></div>' % (en, ua)
def typed(prefix, items, w=190):
    items = list(items); R.shuffle(items)
    h = ""
    for i, (txt, ans, why) in enumerate(items):
        k = "%s_%d" % (prefix, i + 1); K[k] = ans if isinstance(ans, list) else [ans]; WHY[k] = why
        h += '<div class="row">%s) %s%s</div>' % (L[i], txt.replace("___", inp(k, w, "…")), fb(k))
    return h + ctl(prefix)
def choose(prefix, items, w=150):
    items = list(items); R.shuffle(items)
    h = ""
    for i, (txt, ans, opts, why) in enumerate(items):
        k = "%s_%d" % (prefix, i + 1); K[k] = [ans]; WHY[k] = why
        o = list(opts); R.shuffle(o)
        h += '<div class="row">%s) %s%s</div>' % (L[i], txt.replace("___", sel(k, o, w)), fb(k))
    return h + ctl(prefix)

# ---------- 1 Remember: word families from memory ----------
N1 = [("A can-do attitude often comes with ___ (гнучкість): you change the plan and still deliver.", "flexibility", "-ible → <b>-ibility</b>. Look at the adjective: flex<b>ible</b>."),
      ("Her ___ (впевненість) grew a lot after she bridged the gap in her English.", "confidence", "-ent → <b>-ence</b>, like independent → independence."),
      ("In a time of industry disruptions, ___ (здатність пристосуватися) is an AI-proof skill.", "adaptability", "-able → <b>-ability</b>."),
      ("Setting clear goals keeps my ___ (мотивація) high.", "motivation", "verb <i>motivate</i> + <b>-ion</b>; -ція = -tion."),
      ("My ___ (амбіція) is to work for an American company, so I’m closing my skill gap.", "ambition", "-ious → <b>-ion</b>: ambit<b>ious</b> → ambit<b>ion</b>."),
      ("He talks about his side hustle with real ___ (ентузіазм).", "enthusiasm", "-iastic → <b>-iasm</b>, like in Ukrainian."),
      ("Thinking outside the box when there is no time and no budget? That’s ___ (винахідливість).", "resourcefulness", "+ <b>-ness</b> at the end of the adjective."),
      ("Recruiters value ___ (надійність): team players they can count on.", ["dependability", "reliability"], "<i>dependable</i> → -able → <b>-ability</b>.")]
N2 = [("He never finishes tasks on time. He isn’t a team player, he’s ___ (not reliable).", "unreliable", "<b>un-</b> is the most common negative prefix."),
      ("She rejects every new idea and never thinks outside the box. She’s ___ (not flexible).", "inflexible", "flexible takes <b>in-</b>, not un-: learn it with its family."),
      ("He hid the bug from the team. That shows no integrity: it was ___ (not honest).", "dishonest", "honest takes <b>dis-</b>, like disorganised."),
      ("My desk and my calendar are a mess. It’s hard to set goals when you’re ___ (not organised).", ["disorganised", "disorganized"], "organised takes <b>dis-</b>."),
      ("Don’t say your side hustle is ___ (not relevant). Every experience counts!", "irrelevant", "before <b>r</b> → <b>ir-</b>."),
      ("Determination is great, but don’t be ___ (not patient): big goals take time.", "impatient", "before <b>p / m</b> → <b>im-</b>.")]
s1 = (BQ(True) + GUIDE("<b>From memory.</b> Don’t look at your notes first. Write the whole word. After Check you see the rule, not the answer.",
                       "З пам’яті. Пиши слово повністю. Check покаже правило, а не відповідь.") +
      '<p class="ins">' + X(1, "A") + 'Write the noun.</p>' + typed("w1", N1) +
      '<p class="ins" style="margin-top:22px">' + X(1, "B") + 'Write the opposite.</p>' + typed("w2", N2) +
      '<div class="card" style="background:#eef7ff;border-left:4px solid #2a9df4;margin-top:22px"><b>📚 Your words: choose and train them</b>'
      '<ol style="margin:8px 0 0;padding-left:20px;line-height:1.7"><li>Open <a href="../../../vocab.html" target="_blank"><b>My vocabulary</b></a> → lesson <b>1.1</b>.</li>'
      '<li>Click a word to see its meaning and an example. <b>Tick only the words you want to learn</b>: the ones you got wrong here, or the ones you want to use in your speaking. 8–12 words is enough.</li>'
      '<li>Go to <b>🎯 Train</b> and do the modes in this order: <b>Flashcards → Learn → Write → Match</b>. From recognising a word to writing it yourself.</li>'
      '<li>Come back for 5 minutes on another day and turn on <b>“only words I don’t know yet”</b>. The dots ● ● ● show how well you know each word.</li></ol>'
      '<div class="hint" style="margin-top:6px">🇺🇦 Обери свої слова (8–12), тренуй від картки до письма, а через день-два повтори тільки ті, що ще не знаєш.</div></div>')

# ---------- 2 Understand: meaning ----------
E2 = [("This meeting is so ___. Nobody uses any critical thinking here.", "boring", ["boring", "bored"], "<b>-ing</b> = what the thing is like. <b>-ed</b> = how a person feels."),
      ("I’m really ___ in AI-proof skills.", "interested", ["interested", "interesting"], "About how <b>you</b> feel → <b>-ed</b>."),
      ("After three releases in a week, the team was ___. Nobody could think outside the box.", "exhausted", ["exhausted", "exhausting"], "The <b>people</b> feel it → <b>-ed</b>."),
      ("Our team lead’s talk about leading by example was really ___.", "motivating", ["motivating", "motivated"], "The <b>talk</b> is like this → <b>-ing</b>.")]
D2 = [("Whether AI takes my job ___ on my transferable skills.", "depends", ["depends", "is dependent", "is addicted"], "<b>depend on</b> = залежати від (a verb, no <i>is</i>)."),
      ("Our team is ___ on one senior developer. That’s a real skill gap.", "dependent", ["dependent", "dependable", "addicted"], "<b>dependent on</b> = needs it to work."),
      ("Ask Olena. She’s a real team player: very ___, always on time.", "dependable", ["dependable", "dependent", "addicted"], "<b>-able</b> = you can depend on her = надійна."),
      ("My son is ___ to video games. He plays all night.", "addicted", ["addicted", "dependent", "dependable"], "Can’t stop, psychological → <b>addicted to</b>."),
      ("I think I ___ AI. Critical thinking? I just ask it about everything.", "overuse", ["overuse", "abuse", "addict"], "<b>overuse</b> = use too much. <i>abuse</i> is much stronger (alcohol abuse).")]
A2 = [("You can read this font easily. It’s ___.", "readable", ["readable", "reliable", "reusable"], "verb + <b>-able</b> = can be done: read → ?"),
      ("You can use this bottle again. It’s ___.", "reusable", ["reusable", "usable", "useful"], "<b>re-</b> = again + <b>-able</b> = can be done."),
      ("Three small tasks a day is ___ for me.", "manageable", ["manageable", "managing", "management"], "manage + <b>-able</b> = you can manage it.")]
s2 = (BQ(False) + '<p class="ins">' + X(2, "A") + '-ed or -ing?</p>' + choose("e2", E2, 140) +
      '<p class="ins" style="margin-top:22px">' + X(2, "B") + 'depend, dependent, dependable, addicted or overuse?</p>' + choose("d2", D2, 160) +
      '<p class="ins" style="margin-top:22px">' + X(2, "C") + '-able = “can be done”. Choose the word.</p>' + choose("a2", A2, 150))

# ---------- 3 Apply: grammar from the homework check ----------
G3 = [("I enjoy ___ new tools. My side hustle is a good place for it.", "trying", ["trying", "to try", "try"], "<b>enjoy + -ing</b>, like like / finish."),
      ("I stopped ___ coffee. Now I drink only tea.", "drinking", ["drinking", "to drink", "drink"], "<b>stop + -ing</b> = quit. Can you say «щоб»? No → -ing."),
      ("On the way to the office I stopped ___ a coffee.", "to buy", ["to buy", "buying", "buy"], "<b>stop + to</b> = stop <i>in order to</i> (щоб)."),
      ("Can I give you ___? Audit your experience with fresh eyes.", "a piece of advice", ["a piece of advice", "an advice", "advices"], "<b>advice</b> is uncountable: never <i>an advice</i>."),
      ("Thanks for ___ on my code review!", "the feedback", ["the feedback", "a feedback", "feedbacks"], "<b>feedback</b> is uncountable, and here it’s specific (your feedback) → <i>the</i>."),
      ("The news about the release ___ great.", "is", ["is", "are"], "<b>news</b> is singular in English."),
      ("Yesterday I ___ a long meeting about our skill gaps.", "had", ["had", "have", "am having"], "<b>yesterday</b> → past simple. have → ?"),
      ("The meeting was ___ long. Two hours!", "too", ["too", "to"], "<b>too</b> = занадто (two o’s).")]
s3 = (BQ(False) + GUIDE("These are the rules from our homework check. Open the <b>Rules card</b> in your feedback if you need it.",
                        "Правила з перевірки домашки. Картка правил — у твоєму фідбеку.") +
      '<p class="ins">' + X(3, "A") + 'Choose the correct option.</p>' + choose("g3", G3, 170))

# ---------- 4 Analyse: tell vs show ----------
PA = "Senior .NET developer with 8 years of experience. Hard-working, passionate about clean code, a great team player with strong communication skills. Always ready for new challenges."
PB = ("Senior .NET engineer, 8 years. Led a team of 8 engineers that built a B2B marketplace. Cut API response time from 900 ms to 200 ms. "
      "I use AI coding tools every day and review every line they produce: last quarter I caught a data-loss bug in AI-generated migration code before it reached production.")
def prof(n, t, c): return '<div class="card" style="border-left:4px solid %s;margin:8px 0"><b>Profile %s · About</b><div style="margin-top:6px;line-height:1.6">%s</div></div>' % (c, n, t)
S4 = [("Hard-working", "tells"), ("passionate about clean code", "tells"), ("Cut API response time from 900 ms to 200 ms", "shows"),
      ("Led a team of 8 engineers that built a B2B marketplace", "shows"), ("a great team player with strong communication skills", "tells"),
      ("caught a data-loss bug in AI-generated migration code", "shows")]
s4b = ""
for i, (ph, a) in enumerate(S4):
    k = "s4_%d" % (i + 1); K[k] = [a]
    WHY[k] = "<b>Tells</b> = a label anyone can write. <b>Shows</b> = a fact, a number, an action: the reader sees the skill."
    s4b += '<div class="row">%s) “%s” %s%s</div>' % (L[i], ph, sel(k, ["tells", "shows"], 110), fb(k))
s4 = (BQ(False) + GUIDE("Two versions of the <b>About</b> part of the same senior engineer’s LinkedIn.", "Два варіанти профілю LinkedIn одного й того ж сеньйора.") +
      prof("A", PA, "#e8894a") + prof("B", PB, "#4cbf7a") +
      '<p class="ins">' + X(4, "A") + 'Does each phrase <b>tell</b> about a skill or <b>show</b> it?</p>' + s4b + ctl("s4") +
      '<p class="ins" style="margin-top:22px">' + X(4, "B") + 'Which profile will a recruiter remember? Why? Which <b>skills</b> from 1.1 does Profile B show, without naming them?</p>' +
      ta("s4_why", "A recruiter will remember … because … Profile B shows …", 90) +
      '<p class="ins" style="margin-top:22px">' + X(4, "C") + '“Show, don’t tell.” What does it mean? Explain in your own words, in 1–2 sentences.</p>' +
      ta("s4_mean", "It means that …", 60))

# ---------- 5 Evaluate: career advice (video or text) ----------
P1 = [("Jenny", "Welcome to Tech Careers Live. Today: how strong engineers prepare for interviews at American companies. My guest is Andriy, a senior backend engineer from Lviv. He has three interviews next month. Andriy, how do you usually prepare?"),
  ("Andriy", "Honestly? Coding problems and system design. Two weeks of LeetCode, maybe."),
  ("Jenny", "That's what almost everyone does. One former Amazon interviewer did about a thousand interviews. He says most candidates spend ninety-five percent of their time on technical prep. But strong engineers rarely fail because of code. They fail when they have to talk about their decisions."),
  ("Andriy", "Really? Why?"),
  ("Jenny", "Because they make up their stories during the interview. They're nervous, they forget the details, and the story comes out long and messy. So, tip number one: ask the recruiter how the interview works. Which rounds will you have? Who is in each round: an engineer, a manager, a product person? What exactly do they evaluate? Recruiters want you to pass. If you ask directly, they usually tell you."),
  ("Andriy", "OK. And then?"),
  ("Jenny", "Tip number two: build a story bank. It's a document, not a list in your head. Write eight to ten real stories from your work. You need different types: a conflict with a colleague, a project that failed, a hard decision with no perfect answer, a time you led people without being their boss, and a time you worked with non-technical people."),
  ("Andriy", "Eight stories sounds like a lot."),
  ("Jenny", "You've got eight years of them! And here's the trick: one good story can answer several questions. “Tell me about a mistake.” “Tell me about a hard decision.” “Tell me about working under pressure.” The same story about a production bug can answer all three.")]
P2 = [("Andriy", "OK. But how long should a story be? Mine usually take ten minutes."),
  ("Jenny", "Two minutes. That's enough, and it makes you keep only the important parts. Use four steps. One: what was at stake. Two: what you decided, and why. Three: what happened, with a number if you can. Four: what you learned, or what you would do differently. For example: “Our payment service went down on Black Friday. Thousands of orders were at risk. I decided to roll back instead of hot-fixing, because the fix wasn't tested. We were back online in twelve minutes. After that, I added an automatic rollback, so now it takes two.”"),
  ("Andriy", "That's short. And it shows a lot."),
  ("Jenny", "Exactly. And notice: “I decided”, not “we decided”. The interviewer is hiring you, not your team."),
  ("Andriy", "Got it. And what about the company? I usually say “I love your culture”."),
  ("Jenny", "Everybody says that, so it means nothing. Read their values and their engineering blog before the interview. Then choose a story that shows one of their values. If a value is “move fast”, tell your Black Friday story. Don't name the value. Show it."),
  ("Andriy", "Show, don't tell. My English teacher says that too!"),
  ("Jenny", "She's right. So, homework for you: start your story bank tonight. Three stories, two minutes each. Good luck, Andriy!")]
SCRIPT = P1 + P2
def player(n, src, lines, after):
    when = "Listen from the start to <b>1:47</b> (Part 1)." if n == 1 else "Listen from <b>1:47</b> to the end (Part 2). The player starts at 1:47."
    return ('<div class="card" style="background:#fbfbfd"><b>🎧 Tech Careers Live · Part %d</b><br>'
            '<audio controls preload="metadata" src="audio/%s" style="width:100%%;margin-top:8px"></audio>'
            '<div class="hint">' + when + ' Listen first, without the script. Too fast? ⋮ → Playback speed → 0.75.</div>'
            '<details style="margin-top:8px"><summary style="cursor:pointer;color:#2a5fb0;font-weight:600">📄 Show script (after you answer %s)</summary>%s</details></div>') % (
            n, src, after, "".join("<p style='margin:6px 0'><b>%s:</b> %s</p>" % x for x in lines))
TF5 = [("Most candidates spend most of their prep time on technical tasks.", "True", "Listen to what the former Amazon interviewer says."),
       ("Strong engineers usually fail interviews because of their code.", "False", "Listen to the end of Jenny’s first answer: when do they fail?"),
       ("Recruiters usually don’t answer questions about the interview format.", "False", "Listen to tip number one: what do recruiters want?"),
       ("A story bank is a list you keep in your head.", "False", "Listen to how Jenny describes a story bank."),
       ("One good story can answer several different interview questions.", "True", "Listen to Jenny’s “trick”.")]
tf = ""
for i, (q, a_, why) in enumerate(TF5):
    k = "l5_%d" % (i + 1); K[k] = [a_]; WHY[k] = why
    tf += '<div class="row">%s) %s %s%s</div>' % (L[i], q, sel(k, ["True", "False"], 100), fb(k))
STEPS = ["1 What was at stake", "2 What I decided and why", "3 What happened (+ a number)", "4 What I learned / changed"]
BF = [("“Our payment service went down on Black Friday. Thousands of orders were at risk.”", STEPS[0]),
      ("“I decided to roll back instead of hot-fixing, because the fix wasn’t tested.”", STEPS[1]),
      ("“We were back online in twelve minutes.”", STEPS[2]),
      ("“After that, I added an automatic rollback, so now it takes two.”", STEPS[3])]
bf = ""
for i, (q, a_) in enumerate(BF):
    k = "s5_%d" % (i + 1); K[k] = [a_]; WHY[k] = "Jenny’s four steps: stakes → decision + why → result with a number → lesson / what changed."
    o = list(STEPS); R.shuffle(o)
    bf += '<div class="row">%s) %s<br>%s%s</div>' % (L[i], q, sel(k, o, 260), fb(k))
def bank(k, kind, ph):
    return ('<div class="card" style="margin:10px 0;background:#fbfbfd"><b>%s</b>' % kind) + ta(k, ph, 110) + '</div>'
s5 = (BQ(False) +
      '<p class="ins">' + X(5, "A") + '<b>Before you listen:</b> how do you usually prepare for an interview? What do you think a recruiter will advise a senior engineer? <span class="hint">Guessing first helps you notice and remember. · 🇺🇦 Спершу подумай і вгадай.</span></p>' +
      ta("c5_guess", "I usually … I think she will say …", 60) +
      '<p class="ins" style="margin-top:22px">' + X(5, "B") + '<b>Part 1: how to prepare.</b> Listen. True or False?</p>' + player(1, "careers.mp3#t=0,106.8", P1, "5B") + tf + ctl("l5") +
      '<p class="ins" style="margin-top:22px">' + X(5, "C") + '<b>Part 2: how to tell a story.</b> Listen. Jenny tells a story in four steps. Which step is each sentence?</p>' + player(2, "careers.mp3#t=106.8", P2, "5C") + bf + ctl("s5") +
      '<p class="ins" style="margin-top:14px">Why does Jenny say “I decided”, not “we decided”? Do you agree? What about the companies you know?</p>' + ta("c5_iwe", "She says this because … In my experience …", 70) +
      '<p class="ins" style="margin-top:22px">' + X(5, "D") + '<b>Start your story bank.</b> Three real stories from your work, about 2 minutes each. Use Jenny’s four steps and the <b>past</b>. Say <b>I</b>, not <b>we</b>.</p>' +
      bank("c5_conf", "1 · A conflict with a colleague", "At stake: … I decided to … because … As a result … I learned …") +
      bank("c5_fail", "2 · A project or decision that failed", "At stake: … I decided to … because … As a result … Now I …") +
      bank("c5_hard", "3 · A hard decision with no perfect answer", "At stake: … I decided to … because … As a result … I learned …"))

# ---------- 6 Create: my 3 skills, show don't tell ----------
R6 = [("Industry disruptions are everywhere. ___ (гнучкість) is on every job description now.", "flexibility", "Same pattern as in Step 1: -ible → -ibility."),
      ("I can’t give a talk to 100 people yet. I need more ___ (впевненість).", "confidence", "-ent → -ence."),
      ("You can always count on him: a real team player, very ___ (надійний, from “depend”).", "dependable", "depend + <b>-able</b> = you can depend on him."),
      ("She hid the deadline problem from the client. That was ___ (not honest).", "dishonest", "honest → <b>dis-</b>.")]
s6 = (BQ(True) + '<p class="ins">' + X(6, "A") + '<b>Quick recall.</b> Words from Step 1, in new sentences. No notes!</p>' + typed("r6", R6) +
      GUIDE("Now connect your stories with your skills, and tell one story aloud.", "Поєднай історії з навичками й розкажи одну вголос.") +
      '<p class="ins">' + X(6, "B") + 'Which transferable skill does each of your three stories from 5D <b>show</b>? Use a noun from Step 1.</p>' +
      '<div class="card" style="background:#fbfbfd">Pattern: <b>My conflict story shows</b> <i>flexibility / resourcefulness / confidence …</i>, <b>because I</b> <i>listened / suggested / fixed …</i></div>' +
      ta("c6_1", "My conflict story shows … because I …", 60) + ta("c6_2", "My failure story shows … because I …", 60) + ta("c6_3", "My hard-decision story shows … because I …", 60) +
      '<div class="card" style="background:#fbfbfd;margin-top:10px">✅ <b>Check before you go on:</b> skill nouns, not adjectives? · every verb in the past (<i>-ed</i> or 2nd form)? · <i>I</i>, not <i>we</i>? · no <i>am</i> before a verb?</div>' +
      '<p class="ins" style="margin-top:22px">' + X(6, "C") + 'Voice message in Telegram, about <b>2 minutes</b>: tell <b>one</b> story from your story bank, as in an interview.</p>' +
      '<div class="card" style="background:#eef7ff;border-left:4px solid #2a9df4">📲 Record it. Listen and count your <b>uh / um</b> and your <b>we</b>. Record it once more: fewer <i>uh</i>, more <i>I</i>. <b>Send both recordings to your teacher.</b></div>' +
      inp("c6_uh1", 130, "uh / we in rec 1") + " " + inp("c6_uh2", 130, "uh / we in rec 2") +
      '<details class="card" style="margin-top:22px;border-style:dashed"><summary style="cursor:pointer;font-weight:700">★ Optional · Promises with I’ll</summary>'
      '<p class="hint" style="margin:8px 0">A colleague is looking for a new job and asks you for help. Write 3 promises: <i>I’ll check… / I’ll send… / I’ll recommend…</i> · 🇺🇦 Обіцянки = I’ll + дієслово (не <i>I am send</i>).</p>' +
      ta("c6_will", "I’ll check our openings and …", 70) + '</details>' +
      '<div style="margin-top:20px">%s</div>' % (SELF % "How ready are you to tell your work stories in an interview?"))

VOC = [("Skills (adjectives from 1.1)", [("flexible", "гнучкий"), ("adaptable", "здатний пристосовуватися"), ("confident", "впевнений"), ("motivated", "вмотивований"), ("ambitious", "амбітний"), ("enthusiastic", "захоплений"), ("resourceful", "винахідливий"), ("dependable", "надійний")]),
       ("Meaning", [("depend on", "залежати від"), ("dependent on", "залежний від"), ("dependable", "надійний"), ("addicted to", "залежний (психологічно)"), ("overuse", "зловживати, надто часто користуватися")]),
       ("Show, don’t tell", ["I showed … when I …", "As a result …", "a piece of advice", "Let me think…"])]
VOC.insert(1, ("From 1.1 (you know these)", ["a can-do attitude", "critical thinking", "team player", "think outside the box", "set goals", "integrity", "determination", "every experience counts", "skill gap", "bridge the gap", "side hustle", "lead by example"]))
for _g in VOC: R.shuffle(_g[1])
XJS = "window.WHY=" + json.dumps(WHY, ensure_ascii=False) + ";"
html = tagged({"w1": "vocabulary", "r6": "vocabulary", "w2": "vocabulary", "e2": "vocabulary", "d2": "vocabulary", "a2": "vocabulary", "g3": "grammar:Review 1.1", "s4": "reading", "l5": "listening", "s5": "listening"})(
    "1.2", "Careers advice", "BEFORE CLASS",
    "Before the lesson: review the skill words from 30.11 and get ready to talk about career advice.",
    "BP B1 1.2 Careers advice · Before class", CODE,
    [("1 Words", s1), ("2 Meaning", s2), ("3 Rules", s3), ("4 Tell or show", s4), ("5 Listening", s5), ("6 My skills", s6)], K, VOC, extra_js=XJS)
open(os.path.join(OUTDIR, "flip.html"), "w").write(html)
print("ok", OUTDIR)
