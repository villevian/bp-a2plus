"""B1 1.4 · Homework after lesson 15.12 (Taras). Usage: build_b1_1-4_hw.py OUTDIR CODE
What Vale promised on 15.12: the reading prepared for 1.4 (a recruiter's advice on networking) done at home
("You'll be reading about networking"), then Slack writing next time. + his mistakes from 15.12, a Slack message,
a 30-second voice intro."""
import sys, os, json, random
from bp_page import fb, sel, inp, ta, ctl, SELF, tagged

OUTDIR = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
os.makedirs(OUTDIR, exist_ok=True)
K, WHY = {}, {}
R = random.Random(1412)
L = "abcdefghij"
def X(n, l): return '<b class="x">%s</b><b>%s</b> ' % (n, l)
def GUIDE(en, ua=""): return '<div class="card" style="background:#f4f6ff;border-left:4px solid #5b5fc7;margin:6px 0 14px">🧭 %s</div>' % en
def V(*xs):
    """accepted variants: as written, without commas, ’ → ' (norm() also lowercases and drops final . ! ?)"""
    out = []
    for x in xs:
        for y in (x, x.replace(",", "")):
            out += [y, y.replace("’", "'")]
    return list(dict.fromkeys(out))

# ---------- 1 Before you read ----------
DO = [("Research who is going to be there and which companies you want to talk to.", "do", "The recruiter: <i>go through the list of speakers and sponsors and pick three people</i>."),
      ("Prepare a short introduction: who you are and what you do.", "do", "<i>Prepare a 30-second introduction.</i>"),
      ("Ask for a job in your first sentence.", "don’t", "<i>Resist the urge to sell yourself. Ask open questions instead.</i>"),
      ("Talk only about yourself so they remember you.", "don’t", "<i>People rarely remember … your CV, but they do remember how you made them feel.</i>"),
      ("Ask questions and listen to the answers.", "do", "<i>Ask open questions … Show that you’re actually listening.</i>"),
      ("Go only if you have someone to go with.", "don’t", "Part 2: <i>plenty of people turn up alone and simply join a group at the coffee break</i>."),
      ("Ask for their contact and send a short message the next day.", "do", "<i>The part that matters most: write to them the next day.</i>")]
do1 = ""
for i, (t, a, why) in enumerate(DO):
    k = "do1_%d" % (i + 1); K[k] = [a]; WHY[k] = why
    do1 += '<div class="row">%d) %s %s%s</div>' % (i + 1, t, sel(k, ["do", "don’t"], 110), fb(k))
BQ = ('<div class="card" style="background:linear-gradient(135deg,#eef4ff,#fdf3ff);border:0;margin-bottom:16px">'
      '<div style="font-size:12px;font-weight:700;letter-spacing:.06em;color:#5b6b8c">AFTER OUR LESSON ON 15.12</div>'
      '<div style="font-size:18px;font-weight:700;margin-top:4px">The reading about networking we didn’t have time for in class, your mistakes from Tuesday, a Slack message and your 30-second intro.</div>'
      '</div>')
s1 = (BQ + GUIDE("First guess, then read. It’s OK to be wrong now: you’ll check after the text.", "Спочатку вгадай, потім читай. Помилитися зараз — нормально: перевіриш після тексту.") +
      '<p class="ins">' + X(1, "A") + '<b>Do or don’t?</b> What does a recruiter advise at a tech event? Decide <b>before</b> you read. Press <b>Check</b> after you read section 2.</p>' + do1 + ctl("do1") +
      '<p class="ins" style="margin-top:20px">' + X(1, "B") + 'The text starts like this: <i>“Most people go to a conference for the talks. The smart ones go for the coffee breaks.”</i> <b>Why</b> do you think the smart ones go for the coffee breaks? Write 1–2 sentences.</p>' +
      ta("c1b", "I think they go for the coffee breaks because …", 50) +
      '<p class="ins" style="margin-top:20px">' + X(1, "C") + 'Part 2 of the text is about networking <b>online</b>. Which 3 places do you think it will mention?</p>' +
      inp("c1c", 330, "1 … 2 … 3 …"))

# ---------- 2 Reading (glossed) ----------
G = {}
def g(word, en, ua, tr=""):
    """a clickable word: tap → short English (learner's-dictionary) meaning. B1+: no translation — guess from context first, then check in English."""
    G[word] = (en, ua)
    return ('<span class="gw" tabindex="0" role="button">%s<span class="gt">%s%s</span></span>'
            % (word, ("<b>%s</b> " % tr) if tr else "", en))
P1 = ("“Most people go to a conference for the talks. The smart ones go for the coffee breaks. "
      "Before the event, go through the list of speakers and sponsors and pick three people you’d genuinely like to meet – not the " + g("keynote", "the main, most important talk at a conference", "") + " star everyone is queuing for, but someone whose work is close to yours. "
      "Prepare a 30-second introduction: your name, what you do and one thing you’re working on now. Keep it natural – nobody wants to hear a " + g("sales pitch", "a speech that tries to sell something", "") + ". "
      "When you start a conversation, " + g("resist the urge", "stop yourself from doing something you want to do", "") + " to " + g("sell yourself", "talk about how good you are, like an advert", "") + ". Ask open questions instead: "
      "<i>What are you working on at the moment? How did you " + g("get into", "start doing (a job, a field)", "") + " that?</i> "
      "People rarely remember your job title or the details of your CV, but they do remember how you made them feel. "
      "Show that you’re actually listening – <i>That sounds really interesting, tell me more</i> – and " + g("build on", "use what someone said as a starting point for more", "") + " what they say rather than waiting for your turn to talk. "
      "After five or ten minutes, " + g("wrap up", "finish (a conversation, a meeting)", "") + " politely: <i>It’s been great talking to you. Could we keep in touch?</i> "
      "Then comes the part most people skip, and it’s the one that matters most: write to them the next day. A short, personal message on LinkedIn or Slack that mentions something you actually talked about is enough.”")
P2 = ("<p>Your network is simply the people you know: " + g("former", "earlier, not now (a former teammate = an old teammate)", "") + " teammates, people you studied with, someone you chatted to at a meetup two years ago. "
      "Networking is the effort you put into keeping it alive and helping it grow – and you don’t always need a plane ticket to London or Warsaw for that.</p>"
      "<p>Start with the people who already know your work. Many developers have " + g("colleagues", "people you work with", "", "/ˈkɒliːɡz/ · COLleagues") + " who moved abroad over the last few years, and it’s easy to " + g("lose touch", "stop being in contact with someone", "") + ". "
      "Don’t wait until you need something: a quick message like <i>How are things in Warsaw? Are you going to any meetups this year?</i> keeps the relationship going. "
      "And when you’re looking for a new project, people who have actually worked with you are the best people to ask for a recommendation – their word " + g("carries far more weight", "is much more important and trusted", "") + " than any profile.</p>"
      "<p>Then move online. Keep your LinkedIn profile up to date, and instead of just ‘liking’ posts, leave a " + g("thoughtful", "showing that you thought carefully", "") + " comment – that’s what gets you noticed. "
      "Join a Slack community for your " + g("stack", "the set of technologies you work with", "") + ", whether it’s .NET, DevOps or QA, and answer a question from time to time. "
      "Offline, local meetups are usually smaller than conferences and far less formal, which makes it much easier to start a conversation. "
      "You don’t even need to bring a colleague: plenty of people " + g("turn up", "arrive, come to an event", "") + " alone and simply join a group at the coffee break.</p>"
      "<p>In the end, networking isn’t about promoting yourself. It’s about people " + g("on the same wavelength", "who think in a similar way", "") + " helping each other – and that usually starts with you being helpful first.</p>")
import re as _re
_plain = lambda h: _re.sub(r"\s+", " ", _re.sub(r'<span class="gt">.*?</span></span>', "", _re.sub(r'<span class="hint">[^<]*</span>', "", h)))
ART = _re.sub(r"<[^>]+>", "", (_plain(P1) + " " + _plain(P2)).replace("</p>", " ")).replace("  ", " ").strip().replace("“", "").replace("”", "")
WORDS = len(ART.split())
GCSS = ('<style>.gw{border-bottom:2px dotted #5b5fc7;cursor:pointer;position:relative;color:inherit}.gw:focus{outline:2px solid #c9d7f5;border-radius:3px}'
        '.gt{display:none;position:absolute;left:0;top:calc(100% + 4px);z-index:20;min-width:200px;max-width:280px;background:#fff;color:#1d2433;'
        'font:400 14px/1.45 "Fira Sans",sans-serif;font-style:normal;padding:9px 12px;border:1px solid #c9d7f5;border-radius:12px;box-shadow:0 8px 22px rgba(40,70,140,.15)}'
        '.gw.on .gt{display:block}@media(max-width:640px){.gt{position:fixed;left:12px;right:12px;top:auto;bottom:18px;min-width:0;max-width:none}}.rd{background:#fff;font-size:17px;line-height:1.75}.rd p{margin:0 0 10px}</style>')
s2 = (GCSS + GUIDE("Read the text twice. First time: read for the main ideas – don’t stop at new words. Second time: guess the meaning of the <u>dotted words</u> from the context, then tap to check your guess in English.",
                   "Прочитай текст двічі. Перший раз — просто читай (або слухай). Другий раз — натискай на <u>підкреслені</u> слова, яких не знаєш.") +
      '<p class="ins">' + X(2, "A") + '<b>Read.</b> Were your guesses in 1A–1C right? <span class="hint">(%d words · about 4 minutes)</span></p>' % WORDS +
      '<p><button class="btn l" id="artbtn" type="button" onclick="readArt(this)">🔊 Listen to the text</button> <span class="hint">You said listening helps you with pronunciation: listen once, then read aloud with the voice.</span></p>'
      '<div class="card rd"><div style="font-weight:700;font-size:18px;margin-bottom:8px">Part 1 · A recruiter’s advice: networking at a tech event</div><p>' + P1 + '</p></div>'
      '<div class="card rd"><div style="font-weight:700;font-size:18px;margin-bottom:8px">Part 2 · After the event: your network online</div>' + P2 + '</div>'
      '<p class="ins" style="margin-top:16px">' + X(2, "B") + 'Now go back to <b>1A</b> and press <b>Check</b>. Were your guesses about online networking (1C) right?</p>'
      '<p class="ins" style="margin-top:16px">' + X(2, "C") + '<b>Read aloud.</b> Read Part 1 aloud once, slowly and clearly. Pay attention to <b>colleagues</b> /ˈkɒliːɡz/ and <b>introduction</b> /ˌɪntrəˈdʌkʃn/.</p>')

# ---------- 3 Comprehension ----------
TF = [("The recruiter thinks the talks are the most important part of a conference.", "False", "<i>The smart ones go for the coffee breaks.</i>"),
      ("Before the event, you should choose three people you want to meet.", "True", "<i>… pick three people you’d genuinely like to meet.</i>"),
      ("In your first conversation, you should tell people about your CV.", "False", "<i>Resist the urge to sell yourself … People rarely remember … your CV.</i>"),
      ("A good conversation at a coffee break is about five or ten minutes.", "True", "<i>After five or ten minutes, wrap up politely.</i>"),
      ("“Network” and “networking” mean the same thing.", "False", "<b>network</b> = the people you know; <b>networking</b> = the effort you put into keeping it alive."),
      ("Old teammates are good people to ask for a recommendation.", "True", "<i>People who worked with you are the best people to ask for a recommendation.</i>"),
      ("You need to go to a meetup with friends or a team.", "False", "<i>You don’t even need to bring a colleague: plenty of people turn up alone.</i>"),
      ("On LinkedIn, it’s better to comment on posts than only ‘like’ them.", "True", "<i>Instead of just ‘liking’ posts, leave a thoughtful comment.</i>")]
TF = list(TF); R.shuffle(TF)
tf = ""
for i, (t, a, why) in enumerate(TF):
    k = "tf3_%d" % (i + 1); K[k] = [a]; WHY[k] = why
    tf += '<div class="row">%s) %s %s%s</div>' % (L[i], t, sel(k, ["True", "False"], 100), fb(k))
SA = [("A good 30-second intro: your name, what you do and one thing you’re ___ now.", V("working on"), "<i>… one thing you’re <b>working on</b> now.</i>"),
      ("A good question to ask: “Really? How did you ___ that?”", V("get into"), "<b>get into</b> something = start working in a field or job."),
      ("To wrap up politely: “It’s been great talking to you. Could we ___?”", V("keep in touch", "stay in touch"), "<b>keep in touch</b> = stay in contact."),
      ("The part that matters most: write to them ___.", V("the next day", "next day", "the day after"), "<i>write to them <b>the next day</b></i>."),
      ("Many developers have colleagues who moved abroad, and it’s easy to ___.", V("lose touch"), "<b>lose touch</b> ↔ keep in touch."),
      ("Join a Slack ___ for your stack.", V("community"), "<b>a community</b> = a group of people with the same interest."),
      ("Local meetups are usually ___ than conferences and far less formal.", V("smaller"), "small → <b>smaller</b> than."),
      ("Networking is about people on the same ___ helping each other.", V("wavelength"), "<b>on the same wavelength</b> = thinking in a similar way. (Not <i>on the same waves</i>.)")]
sa = ""
for i, (t, a, why) in enumerate(SA):
    k = "sa3_%d" % (i + 1); K[k] = a; WHY[k] = why
    sa += '<div class="row">%s) %s%s</div>' % (L[i], t.replace("___", inp(k, 150, "…")), fb(k))
s3 = ('<p class="ins">' + X(3, "A") + '<b>True or false?</b> Find the answer in the text.</p>' + tf + ctl("tf3") +
      '<p class="ins" style="margin-top:20px">' + X(3, "B") + '<b>Short answers.</b> Complete with 1–3 words from the text.</p>' + sa + ctl("sa3") +
      '<p class="ins" style="margin-top:20px">' + X(3, "C") + '<b>Your opinion.</b> Which tip is the most useful for <b>you</b>? Which one is the hardest, and why? 3–4 sentences.</p>' +
      ta("c3c", "For me the most useful tip is … because … The hardest one is … because …", 70))

# ---------- 4 Your mistakes from 15.12 ----------
def combos(fmt, **parts):
    out = [""]; keys = list(parts)
    import itertools
    res = []
    for vals in itertools.product(*[parts[k] for k in keys]):
        res.append(fmt.format(**dict(zip(keys, vals))))
    return V(*res)
C4 = [("So many people doesn’t have this.", V("So many people don’t have this.", "So many people do not have this.", "Many people don’t have this.", "Many people do not have this."),
       "people = they → <b>don’t</b>. Only he / she / it → doesn’t."),
      ("I have some teammates which works in Warsaw.", combos("I have {s}teammates {w} work in Warsaw.", s=["some ", ""], w=["who", "that"]),
       "People → <b>who</b> (or that). teammates = they → <b>work</b>, no -s."),
      ("I am a guy which go to the forest and found something.", combos("{i} {g} who goes to the forest and finds something.", i=["I’m", "I am"], g=["a guy", "the kind of guy", "the type of guy"]),
       "Person → <b>who</b>. a guy = he → <b>goes, finds</b> (+ -s). Even better: <i>I’m the kind of guy who…</i>"),
      ("Maybe I should to go to some conference.", combos("Maybe I should go to {c}.", c=["some conferences", "a conference", "some conference", "conferences", "a few conferences"]),
       "<b>should + verb</b>, no <i>to</i>: I should go."),
      ("I just can to go some London conference.", combos("I {a}can {b}go to {c}.", a=["", "just ", "only "], b=["", "just ", "only "], c=["a London conference", "some London conference", "a conference in London", "London conferences", "conferences in London", "some conference in London"]),
       "<b>can + verb</b>, no <i>to</i>; and <b>go to</b> a conference."),
      ("Looks like we have some plan, but we still thinking about it.", combos("{p} we have {pl}, but {w} still thinking about it.", p=["Looks like", "It looks like"], pl=["some plan", "a plan"], w=["we’re", "we are"]),
       "Now / this period → <b>are + -ing</b>: <i>we’re still thinking</i>."),
      ("I have very small networking in current company.", combos("I have a very small network {p} my current company.", p=["in", "at"]),
       "The people you know = <b>a network</b> (a noun you count → <b>a</b>). <b>networking</b> = the activity. And <b>my</b> current company."),
      ("All my teammates was migrated to Europe.", combos("All my teammates {v} {w}.", v=["moved", "have moved", "migrated"], w=["to Europe", "abroad"]),
       "Not <i>was migrated</i>: they did it themselves → <b>moved</b> (past simple). <i>moved abroad</i> sounds the most natural.")]
c4 = ""
C4s = list(C4); R.shuffle(C4s)
for i, (wrong, ans, why) in enumerate(C4s):
    k = "c4_%d" % (i + 1); K[k] = ans; WHY[k] = why
    c4 += '<div class="row">%s) <s style="color:#8a93a8">%s</s><br>%s%s</div>' % (L[i], wrong, inp(k, 380, "Correct sentence…"), fb(k))
NB = [("I want to go to the meetup, but I have nobody to go ___ .", V("with"), "<b>go with</b> someone → nobody to go <b>with</b>."),
      ("My old team moved abroad, and now I have nobody to talk ___ about tech.", V("to", "with"), "<b>talk to</b> someone → nobody to talk <b>to</b>."),
      ("I never eat in the evening if I have nobody to eat ___ .", V("with"), "<b>eat with</b> someone."),
      ("At my first conference I had nobody ___ at the coffee break. (talk)", V("to talk to", "to talk with", "to speak to", "to speak with"), "nobody + <b>to + verb + preposition</b>: nobody to talk to.")]
nb = ""
for i, (t, a, why) in enumerate(NB):
    k = "nb4_%d" % (i + 1); K[k] = a; WHY[k] = why
    nb += '<div class="row">%s) %s%s</div>' % (L[i], t.replace("___", inp(k, 130, "…")), fb(k))
k = "nb4_5"; K[k] = V("I had nobody to go to the conference with.", "I had nobody to go to a conference with.", "I had nobody to go with.", "I had no one to go to the conference with.", "I had no one to go with.")
WHY[k] = "<i>I had nobody to go with.</i> The preposition goes at the <b>end</b>."
nb += ('<div class="row">e) Your sentence from Tuesday: <s style="color:#8a93a8">I didn’t have company to go to some conference.</s><br>Start with <b>I had nobody…</b> %s%s</div>' % (inp(k, 380, "I had nobody …"), fb(k)))
WW = [("my colleagues ___ moved abroad", "who", "People → <b>who</b>."),
      ("a tool ___ my team uses every day", "which", "Things → <b>which</b>."),
      ("a recruiter ___ writes to you on LinkedIn", "who", "A person → <b>who</b>."),
      ("the Slack community ___ I joined last month", "which", "A group / thing → <b>which</b>."),
      ("friends from my previous job ___ I still talk to", "who", "People → <b>who</b>."),
      ("a conference ___ is in Warsaw this year", "which", "A thing / event → <b>which</b>.")]
ww = ""
for i, (t, a, why) in enumerate(WW):
    k = "ww4_%d" % (i + 1); K[k] = [a]; WHY[k] = why
    ww += '<div class="row">%s) %s%s</div>' % (L[i], t.replace("___", sel(k, ["who", "which"], 100)), fb(k))
k = "pr4_1"; K[k] = ["COL-leagues /ˈkɒliːɡz/"]; WHY[k] = "Stress on the <b>first</b> part, long /iː/ in the middle: <b>COL</b>-leeg-z."
pr = '<div class="row">Which is correct? %s%s</div>' % (sel(k, ["COL-leagues /ˈkɒliːɡz/", "col-LEAGUES /kəˈliːɡz/", "col-LEDG-es /kəˈledʒɪz/"], 260), fb(k))
s4 = (GUIDE("These are <b>your</b> sentences from Tuesday. Write the whole correct sentence.", "Це твої речення з вівторка. Напиши правильне речення повністю.") +
      '<div class="card" style="background:#fbfbfd"><b>Three rules from Tuesday</b><ul style="margin:6px 0 0;padding-left:20px;line-height:1.7">'
      '<li>Present simple: only <b>he / she / it</b> + -s. <i>people, teammates</i> = they → <i>Many people <b>don’t</b>. My teammates <b>work</b>.</i></li>'
      '<li><b>who</b> = people, <b>which</b> = things. <b>that</b> = both.</li>'
      '<li><b>should / can + verb</b> (no to): <i>I should go. I can go.</i> Now → <b>be + -ing</b>: <i>we’re still thinking</i>.</li></ul></div>' +
      '<p class="ins">' + X(5, "A") + '<b>Clean your English.</b> Correct the sentences.</p>' + c4 + ctl("c4") +
      '<p class="ins" style="margin-top:20px">' + X(5, "B") + '<b>I have nobody to go with.</b> Complete with the right word(s). <span class="hint">The preposition goes at the end: nobody to go <b>with</b>.</span></p>' + nb + ctl("nb4") +
      '<p class="ins" style="margin-top:20px">' + X(5, "C") + '<b>who or which?</b> Choose.</p>' + ww + ctl("ww4") +
      '<p class="ins" style="margin-top:20px">' + X(5, "D") + '<b>Say it right: colleagues.</b> <button class="btn l" type="button" style="padding:2px 10px" onclick="say(\'colleague. colleagues. My colleagues who moved abroad. I still keep in touch with my colleagues.\')">🔊 Listen</button></p>' +
      pr + ctl("pr4") +
      '<p class="hint" style="margin-top:6px">Now say it 3 times aloud: <i>My <b>colleagues</b> who work in Warsaw · I keep in touch with my old <b>colleagues</b>.</i></p>')


# ---------- 3+ Real articles ----------
sR = ('<div class="card" style="background:linear-gradient(135deg,#eef4ff,#fdf3ff);border:0;margin-bottom:14px">🌍 <b>Real advice from real people.</b> Two short articles in real English, written for people in tech. Open each one, read it (use a translator only for single words), then do the tasks here.</div>' +
      '<p class="ins">' + X(3, "D") + '<b>Article 1 (about 480 words, 5 min): <a href="https://dev.to/joshghent/networking-at-tech-meetups-1i3g" target="_blank" rel="noopener">Networking at Tech Meetups</a></b> by a developer, on DEV Community.</p>' +
      '<p class="hint" style="margin-top:-4px">A funny line to enjoy: <i>“Developers are like spiders, they are more afraid of you than you are of them.”</i></p>' +
      '<p class="ins">1. Write the <b>safe starter question</b> the author suggests, and two more questions you can ask at a meetup.</p>' + ta("r1", "What do you do day to day at work? …", 40) +
      '<p class="ins">2. What should you do <b>after</b> the meetup? Write 1–2 sentences.</p>' + ta("r2", "After the meetup you should …", 30) +
      '<p class="ins">3. Which tip is the most useful <b>for you</b>, and why? Use <i>I think … because …</i></p>' + ta("r3", "I think the most useful tip for me is … because …", 40) +
      '<p class="ins" style="margin-top:20px">' + X(3, "E") + '<b>Article 2 (about 700 words, 7 min): <a href="https://www.ted.com/ideas/how-to-find-your-next-job-talk-to-the-people-you-already-know/" target="_blank" rel="noopener">How to find your next job: talk to the people you already know</a></b> (TED Ideas).</p>' +
      '<p class="ins">1. The article says you don’t have to start with strangers. Who can you start with? Write 3 groups of people from the article.</p>' + ta("r4", "neighbours, …", 30) +
      '<p class="ins">2. Your own network: write 3 people <b>you already know</b> (old teammates, people from university, a friend in another company) and one thing you could ask each of them. <span class="hint">No names needed: <i>a former teammate in Warsaw</i>.</span></p>' +
      ta("r5", "A former teammate who works in Warsaw: I could ask her about meetups there. …", 60) +
      '<p class="hint">You will write to one of these people in the Slack task (5).</p>')

# ---------- 5 Slack ----------
BANK = [("Start", ["Hey Oksana! 👋", "Long time no talk!", "How are things in Warsaw?", "How’s the new office?"]),
        ("About you", ["I’m working on … at the moment.", "Things are busy here, but it’s going well.", "I’ve been thinking about our old team."]),
        ("Networking", ["Are there any good meetups in Warsaw?", "Are you going to any conferences this year?", "I should go to more tech events.", "I know you’re the kind of person who knows everyone 😄"]),
        ("Next step", ["Would you be up for a quick call next week?", "It would be great to catch up.", "Let’s keep in touch!"])]
s5 = ('<div class="card" style="background:#fbfbfd"><b>Situation.</b> Oksana is a former teammate who now works in your company’s office in Warsaw. You haven’t talked for a long time. '
      'After reading the text, you decide to <b>reconnect</b>.</div>' +
      '<div class="card" style="background:#fff"><b>Word bank</b>' +
      "".join('<p style="margin:8px 0 0"><b>%s</b><br>%s</p>' % (h, " · ".join("<i>%s</i>" % x for x in xs)) for h, xs in BANK) + '</div>' +
      '<p class="ins">' + X(5, "A") + '<b>Write a Slack DM</b> (4–6 short lines): say hi, ask how things are, say what you’re working on, ask about meetups or conferences, suggest a next step. '
      'Use: one sentence with <b>who</b>, one with <b>should</b> or <b>can</b>, one with <b>-ing</b> (<i>I’m working on…</i>).</p>' +
      '<p class="hint">In Slack: first name, no “Dear” or “Kind regards”. Short but polite: <i>would you…, it would be great…</i></p>' +
      ta("c5a", "Hey Oksana! 👋 Long time no talk. How are things in Warsaw? …", 120) +
      '<button class="btn l" style="padding:2px 10px" onclick="model(\'m5a\')">Model answer</button>'
      '<div class="model" id="m5a">Hey Oksana! 👋 Long time no talk. How are things in Warsaw?\nI’m working on a new payment service at the moment, so it’s busy, but it’s going well.\n'
      'By the way, are there any good tech meetups in Warsaw? I should go to more tech events this year, and you’re the kind of person who knows everyone 😄\n'
      'Would you be up for a quick call next week? It would be great to catch up!</div>' +
      '<p class="ins" style="margin-top:20px">' + X(5, "B") + 'Oksana answers: <i>“Taras! So good to hear from you 😊 Yes, there’s a big meetup on 20 January. Why don’t you come? I can introduce you to some people.”</i> '
      '<b>Reply</b> in 2–3 lines: thank her, say yes (or ask a question about the meetup), and ask one follow-up question.</p>' +
      ta("c5b", "Thanks, Oksana! That sounds great. …", 70) +
      '<button class="btn l" style="padding:2px 10px" onclick="model(\'m5b\')">Model answer</button>'
      '<div class="model" id="m5b">Thanks, Oksana! That sounds great 🙌 I’d love to come.\nWhat is the meetup about? Are the talks in English or in Polish?\nAnd sure, let’s have a call before that. Is Tuesday OK for you?</div>')

# ---------- 6 Voice + takeaway ----------
s6 = ('<p class="ins">' + X(6, "A") + '<b>Your 30-second intro for a meetup or a conference.</b> Plan it, say it, record it.</p>' +
      '<div class="card" style="background:#fbfbfd"><b>Plan</b><ol style="margin:6px 0 0;padding-left:22px;line-height:1.8">'
      '<li><b>Start:</b> <i>Hi, I’m … I don’t think we’ve met.</i></li><li><b>What you do:</b> <i>I’m a … developer at …</i></li>'
      '<li><b>One thing you’re working on now:</b> <i>At the moment I’m working on …</i></li><li><b>Why you’re here:</b> <i>so I’m really interested in today’s talk about …</i></li>'
      '<li><b>A question back:</b> <i>And what about you? What are you working on at the moment?</i></li></ol></div>' +
      '<button class="btn l" style="padding:2px 10px" onclick="model(\'m6\')">Show an example</button>'
      '<div class="model" id="m6">Hi, I’m Taras. I don’t think we’ve met. I work in IT, in a product team at an international company. '
      'At the moment I’m working on a new payment service, so I’m really interested in today’s talk about microservices. '
      'And what about you? What are you working on at the moment?\n\n(about 55 words = about 30 seconds)</div>' +
      '<p class="ins" style="margin-top:14px">Write your notes (key words only, not full sentences):</p>' + ta("c6a", "Taras · IT · working on … · interested in … · question back", 50) +
      '<p class="ins" style="margin-top:14px">' + X(6, "B") + '<b>Record a Telegram voice message</b> and send it to Valentyna. Say it <b>2 times</b>: the second time faster and shorter. Don’t read: use only your notes. '
      'Check: <i>should go</i> (not should to go), <i>colleagues</i> /ˈkɒliːɡz/, <i>I’m working on…</i></p>' +
      inp("c6b", 320, "Sent? Write “sent” and how many seconds it was.") +
      '<div class="card" style="background:linear-gradient(135deg,#eefaf3,#eef4ff);border:0;margin-top:22px">'
      '<b>✅ What you practised</b><ul style="margin:6px 0 10px;padding-left:20px;line-height:1.7">'
      '<li>Reading a text about networking: before, during and after an event, and online</li>'
      '<li>Two real articles from people in tech: how to start a conversation at a meetup and how to use the network you already have</li>'
      '<li>Your own mistakes from 15.12: <i>many people don’t, a guy who goes, should go, we’re still thinking, a network</i></li>'
      '<li><i>I have nobody to go with / to talk to</i> · who vs which · <i>colleagues</i></li>'
      '<li>A Slack DM to reconnect with a former teammate · your 30-second intro</li></ul>'
      '<b>🎒 What you take away</b><ul style="margin:6px 0 0;padding-left:20px;line-height:1.7">'
      '<li>A ready 30-second intro for any meetup, conference or first call</li>'
      '<li>A Slack message you can really send to an old teammate</li>'
      '<li>Phrases: <i>keep in touch, lose touch, get into, on the same wavelength, ask for a recommendation</i></li></ul>'
      '<div class="hint" style="margin-top:8px">Next lesson (Thursday): 1.5 Writing: introducing yourself.</div></div>' +
      '<div style="margin-top:20px">%s</div>' % (SELF % "How ready do you feel to network in English now?"))

VOC = [("From the articles", ["bump into", "be let go", "job boards", "a hiring manager", "a referral", "reciprocate", "butt in", "ease your way into", "follow up with", "stick to", "check in with", "open doors"]), ("Networking", ["network", "networking", "a tech conference", "a meetup", "a coffee break", "a speaker", "a 30-second introduction", "sell yourself", "get into something", "keep in touch", "lose touch", "ask for a recommendation", "on the same wavelength", "colleagues /ˈkɒliːɡz/"]),
       ("Online", ["a community", "up to date", "from time to time", "a DM (a direct message)", "be up for something", "catch up (with someone)"]),
       ("Patterns", ["I have nobody to go with", "I have nobody to talk to", "I’m the kind of guy who…", "colleagues who moved abroad", "I should go / I can go"])]
XJS = ("window.WHY=" + json.dumps(WHY, ensure_ascii=False) + ";"
       "const ART=" + json.dumps(ART, ensure_ascii=False) + ";"
       "function _voice(u){const vs=speechSynthesis.getVoices();const v=vs.find(x=>/^en-GB/i.test(x.lang))||vs.find(x=>/^en/i.test(x.lang));if(v)u.voice=v;u.lang='en-GB';}"
       "function say(t){if(!('speechSynthesis' in window))return;speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t);_voice(u);u.rate=.85;speechSynthesis.speak(u)}"
       "function readArt(b){if(!('speechSynthesis' in window)){b.textContent='Audio is not available in this browser';return}"
       "if(speechSynthesis.speaking){speechSynthesis.cancel();b.textContent='🔊 Listen to the text';return}"
       "const u=new SpeechSynthesisUtterance(ART);_voice(u);u.rate=.92;u.onend=()=>b.textContent='🔊 Listen to the text';speechSynthesis.speak(u);b.textContent='⏹ Stop'}"
       "document.addEventListener('click',e=>{const w=e.target.closest&&e.target.closest('.gw');document.querySelectorAll('.gw.on').forEach(x=>{if(x!==w)x.classList.remove('on')});if(w)w.classList.toggle('on')});"
       "document.addEventListener('keydown',e=>{const w=document.activeElement;if(w&&w.classList&&w.classList.contains('gw')&&(e.key==='Enter'||e.key===' ')){e.preventDefault();w.classList.toggle('on')}});")
# ---------- 1–3 Reading: two real articles (no invented text) ----------
# Method: predict from the title → 1st read for gist → 2nd read for detail (own words, not choosing) → phrases in context → personal response.
for _k in [k for k in list(K) if k.split("_")[0] in ("do1", "tf3", "sa3")]: K.pop(_k); WHY.pop(_k, None)
A1 = "https://dev.to/joshghent/networking-at-tech-meetups-1i3g"
A2 = "https://www.ted.com/ideas/how-to-find-your-next-job-talk-to-the-people-you-already-know/"
def MB(i, txt): return '<button class="btn l" onclick="model(\'%s\')" style="margin-top:6px">Compare with a model answer</button><div class="model" id="%s">%s</div>' % (i, i, txt)
def EX0(q, a): return '<div class="row" style="opacity:.85"><b>0</b> %s<br><i style="color:#3a7a4e">✓ %s</i></div>' % (q, a)
def QA(prefix, items, ph="In your own words …"):
    h = ""
    for i, q in enumerate(items):
        h += '<div class="row"><b>%d</b> %s%s</div>' % (i + 1, q, ta("%s_%d" % (prefix, i + 1), ph, 44))
    return h
HOW = GUIDE("<b>How to read a real article.</b> 1) Look at the title and predict. 2) First reading: the main idea only – don’t stop at new words. "
            "3) Second reading: find the details. 4) Notice useful phrases and use them about your own work.")
BQ = ('<div class="card" style="background:linear-gradient(135deg,#eef4ff,#fdf3ff);border:0;margin-bottom:16px">'
      '<div style="font-size:12px;font-weight:700;letter-spacing:.06em;color:#5b6b8c">AFTER OUR LESSON ON 15.12</div>'
      '<div style="font-size:18px;font-weight:700;margin-top:4px">Two real articles about networking, your mistakes from Tuesday, a Slack message and your 30-second intro.</div></div>')
s1 = (BQ + HOW +
      '<p class="ins">' + X(1, "") + '<b>Before you read.</b> Look at the titles of the two articles. What advice do you expect in each one? Write two ideas for each.</p>' +
      EX0("<i>Networking at Tech Meetups</i>", "I think the author says you should talk to people at the coffee break.") +
      '<div class="row"><b>1</b> <i>Networking at Tech Meetups</i> (DEV Community)' + ta("p1_1", "I think the author says …", 50) + '</div>'
      '<div class="row"><b>2</b> <i>How to find your next job: talk to the people you already know</i> (TED Ideas)' + ta("p1_2", "I expect the article to say …", 50) + '</div>'
      '<p class="hint">You will check your ideas after reading.</p>')
s2 = ('<p class="ins">' + X(2, "A") + '<b>Article 1: <a href="%s" target="_blank" rel="noopener">Networking at Tech Meetups</a></b> · Josh Ghent, DEV Community · about 550 words, 5 min.</p>' % A1 +
      '<p class="ins">First reading. What is the main idea of the article? One sentence. Were your predictions in 1 right?</p>' + ta("g2", "The main idea is that … My prediction was right / wrong because …", 60) +
      '<p class="ins" style="margin-top:20px">' + X(2, "B") + 'Second reading. Answer the questions in your own words.</p>' +
      EX0("Who usually goes to tech meetups, and why does the author think that’s good news?", "Mostly developers, so for us it’s a familiar crowd – and they are as shy as we are.") +
      QA("d2", ["What is the author’s ‘safe’ question to start a conversation?",
                "Why should you avoid questions like <i>“Did you enjoy the talk?”</i> What should you ask instead?",
                "How can you join a group of people who are already talking?",
                "How should you end a conversation?",
                "What should you do the day after the meetup?",
                "What changes when you become a regular at a meetup?"]) +
      MB("m2", "1 Ask what they do day to day. 2 They lead to one-word answers; ask open questions, e.g. what they will use from the talk, and share your own experience. "
               "3 Listen first and ease into the conversation; don’t repeat questions others have asked – or find people who are sitting alone. "
               "4 Say it’s been great talking, suggest continuing the conversation later and ask for their contact details (email, LinkedIn). "
               "5 Send a follow-up message that mentions what you talked about (a template saves time). 6 It gets easier: you see familiar faces and can ask how their projects are going."))
s3 = ('<p class="ins">' + X(3, "A") + '<b>Article 2: <a href="%s" target="_blank" rel="noopener">How to find your next job: talk to the people you already know</a></b> · Daryl Chen, TED Ideas · about 900 words, 8 min.</p>' % A2 +
      '<p class="ins">First reading. What is the main idea? One sentence. Were your predictions in 1 right?</p>' + ta("g3", "The main idea is that …", 60) +
      '<p class="ins" style="margin-top:20px">' + X(3, "B") + 'Second reading. Answer the questions in your own words.</p>' +
      EX0("Who is Dawn Graham?", "A career coach. The article is based on her ideas.") +
      QA("d3", ["How did she lose her job in 2002, and how did she find the next interview?",
                "Why do people keep applying online instead of talking to people?",
                "What numbers does she give about referrals?",
                "What do the people you know usually know about you – and what don’t they know?",
                "What question does she suggest asking first, and why does it work?"]) +
      MB("m3", "1 She was laid off by phone. Months of online applications gave nothing; then she mentioned her job search to a neighbour in a lift, he passed her CV to a director, and she had an interview within two weeks. "
               "2 Contacting people we don’t know makes us feel vulnerable, and we believe our skills should be enough. "
               "3 With a referral you have about a 50% chance of an interview, without one about 3%; up to 80% of jobs are filled before they are posted. "
               "4 They know your job title, but not your expertise and your goals. "
               "5 <i>What’s one goal you have for this year?</i> – you help them first, and then they usually ask about your goals too.") +
      '<p class="ins" style="margin-top:20px">' + X(3, "C") + '<b>Your opinion.</b> You lead a team. Which advice from the two articles will you use, and which won’t you? Why? 5–6 sentences.</p>' +
      ta("o3", "From Article 1 I will … because … I don’t think … will work for me, because …", 90) +
      '<p class="ins" style="margin-top:20px">' + X(3, "D") + '<b>Your network.</b> Following Article 2, write 3 people you already know (no names needed) and the question you could ask each of them.</p>' +
      EX0("a former teammate in Warsaw", "What’s one goal you have for this year?") +
      ta("r5", "1 … – … 2 … – … 3 … – …", 70))

# ---------- 4 Words from the articles (business vocabulary B1–B1+) ----------
# Method: notice the phrase in the real text (4A) → use it in a connected story (4B) → use it about yourself (4C).
WD = [("meet someone by chance", "Article 2", V("bump into", "bumped into", "bump into someone")),
      ("lose your job (passive)", "Article 2", V("be let go", "let go", "was let go", "been let go")),
      ("websites with job ads", "Article 2", V("job boards", "job board", "online job boards")),
      ("the person who decides who gets the job", "Article 2", V("hiring manager", "hiring managers")),
      ("a recommendation from someone who knows you and your work", "Article 2", V("referral", "a referral", "personal referral", "personal referrals", "referrals")),
      ("do the same for someone who did something for you", "Article 2", V("reciprocate")),
      ("interrupt a conversation other people are having", "Article 1", V("butt in", "butting in", "butt in on", "butting in on")),
      ("join a group slowly and carefully", "Article 1", V("ease your way into", "ease your way in", "ease into")),
      ("contact someone again after you meet", "Article 1", V("follow up", "follow up with")),
      ("continue using one thing and not change", "Article 1", V("stick to")),
      ("contact someone from time to time to see how they are", "Article 1", V("check in with", "check in")),
      ("create new opportunities for someone", "Article 1", V("open doors", "open many doors", "open doors for you", "open many doors for you"))]
wa = ""
for i, (d, art, ans) in enumerate(WD):
    k = "wa4_%d" % (i + 1); K[k] = ans; WHY[k] = "In %s: <b>%s</b>." % (art, ans[0])
    wa += '<div class="row"><b>%d</b> %s <span class="hint">(%s)</span> → %s%s</div>' % (i + 1, d, art, inp(k, 190, "phrase…"), fb(k))
ST = [("Two years ago his company cut half the team, and he ___ .", V("was let go", "got let go", "had been let go")),
      ("He didn’t find his new job on job boards – he got it through a ___ from a friend.", V("referral", "personal referral")),
      ("The ___ called him the same week.", V("hiring manager")),
      ("At the meetup I wanted to join a group of architects, but I didn’t want to ___ , so I listened first …", V("butt in")),
      ("… and slowly ___ the conversation.", V("eased my way into", "eased my way in to")),
      ("The next day I ___ a short message on LinkedIn.", V("followed up with", "followed up by", "followed up")),
      ("Since then I ___ him every few months to see how his project is going.", V("check in with")),
      ("We ___ LinkedIn and email – no voice messages at 11 p.m.", V("stick to")),
      ("Last week I helped him with a tricky Azure question, and he ___ by introducing me to two people from his team.", V("reciprocated")),
      ("My manager says this kind of networking can really ___ for you.", V("open doors", "open many doors"))]
st = ""
for i, (t, ans) in enumerate(ST):
    k = "ws4_%d" % (i + 1); K[k] = ans; WHY[k] = "<b>%s</b>" % ans[0]
    st += '<div class="row"><b>%d</b> %s%s</div>' % (i + 1, t.replace("___", inp(k, 170, "…")), fb(k))
sW = (GUIDE("<b>Business words from the two articles.</b> First find each phrase in the article (A), then use it in a story (B) and about yourself (C).") +
      '<p class="ins">' + X(4, "A") + '<b>Find the phrase.</b> Look in the article in brackets and write the phrase that means …</p>' +
      EX0("meet someone and learn more about them (Article 1)", "get to know") + wa + ctl("wa4") +
      '<p class="ins" style="margin-top:22px">' + X(4, "B") + '<b>A story from a team lead.</b> Complete it with the phrases from 4A in the correct form.</p>' +
      EX0("Last spring I ___ Oleh, an old teammate, at a .NET meetup in Lviv.", "Last spring I <b>bumped into</b> Oleh …") + st + ctl("ws4") +
      '<p class="ins" style="margin-top:22px">' + X(4, "C") + '<b>Your turn.</b> Answer in 2–3 sentences. Use at least two phrases from 4A in each answer.</p>' +
      EX0("Have you ever got a job through a referral?", "Yes – an old colleague gave me a referral, and the hiring manager called me the next day.") +
      '<div class="row"><b>1</b> Have you ever bumped into someone who later opened doors for you?' + ta("wc4_1", "…", 50) + '</div>'
      '<div class="row"><b>2</b> How do you follow up after you meet someone new at work?' + ta("wc4_2", "…", 50) + '</div>'
      '<div class="row"><b>3</b> As a team lead, would you hire someone through a referral? Why / why not?' + ta("wc4_3", "…", 50) + '</div>')

html = tagged({"wa4": "vocabulary", "ws4": "vocabulary", "c4": "grammar:Review 15.12", "nb4": "grammar:nobody to + verb + preposition", "ww4": "grammar:who / which", "pr4": "pronunciation"})(
    "1.4", "Networking", "HOMEWORK",
    "After the lesson: read two real articles about networking, learn business phrases from them, fix your mistakes from Tuesday and record your 30-second intro. About 60 minutes.",
    "BP B1 1.4 Networking · Homework", CODE,
    [("1 Before you read", s1), ("2 Article 1", s2), ("3 Article 2", s3), ("4 Words", sW), ("5 Mistakes", s4), ("6 Voice intro", s6)], K, VOC, extra_js=XJS)
# B1+: everything in English – drop the Ukrainian halves of the shared hint messages
html = _re.sub(r' · [^"·]*[а-яіїєґ]{3,}[^"]*"', '"', html)
open(os.path.join(OUTDIR, "hw.html"), "w").write(html)
print("ok", OUTDIR)
