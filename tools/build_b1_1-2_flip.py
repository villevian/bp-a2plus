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
    h = ""
    for i, (txt, ans, why) in enumerate(items):
        k = "%s_%d" % (prefix, i + 1); K[k] = ans if isinstance(ans, list) else [ans]; WHY[k] = why
        h += '<div class="row">%s) %s%s</div>' % (L[i], txt.replace("___", inp(k, w, "…")), fb(k))
    return h + ctl(prefix)
def choose(prefix, items, w=150):
    h = ""
    for i, (txt, ans, opts, why) in enumerate(items):
        k = "%s_%d" % (prefix, i + 1); K[k] = [ans]; WHY[k] = why
        o = list(opts); R.shuffle(o)
        h += '<div class="row">%s) %s%s</div>' % (L[i], txt.replace("___", sel(k, o, w)), fb(k))
    return h + ctl(prefix)

# ---------- 1 Remember: word families from memory ----------
N1 = [("In our team, ___ (гнучкість) is more important than a perfect plan.", "flexibility", "-ible → <b>-ibility</b>. Look at the adjective: flex<b>ible</b>."),
      ("Her ___ (впевненість) grew a lot after her first demo.", "confidence", "-ent → <b>-ence</b>, like independent → independence."),
      ("The new job needs a lot of ___ (адаптивність, здатність пристосуватися).", "adaptability", "-able → <b>-ability</b>."),
      ("I lost my ___ (мотивація) when the project was cancelled.", "motivation", "verb <i>motivate</i> + <b>-ion</b>; -ція = -tion."),
      ("My ___ (амбіція) is to work for an American company.", "ambition", "-ious → <b>-ion</b>: ambit<b>ious</b> → ambit<b>ion</b>."),
      ("He talks about AI with real ___ (ентузіазм).", "enthusiasm", "-iastic → <b>-iasm</b>, like in Ukrainian."),
      ("___ (винахідливість) helps when you have little time and no budget.", "resourcefulness", "+ <b>-ness</b> at the end of the adjective."),
      ("Recruiters value ___ (надійність): people they can count on.", ["dependability", "reliability"], "<i>dependable</i> → -able → <b>-ability</b>.")]
N2 = [("He never finishes tasks on time. He’s ___ (not reliable).", "unreliable", "<b>un-</b> is the most common negative prefix."),
      ("She doesn’t accept any change. She’s ___ (not flexible).", "inflexible", "flexible takes <b>in-</b>, not un-: learn it with its family."),
      ("He hid the bug from the team. That was ___ (not honest).", "dishonest", "honest takes <b>dis-</b>, like disorganised."),
      ("My desk and my calendar are a mess. I’m ___ (not organised).", ["disorganised", "disorganized"], "organised takes <b>dis-</b>."),
      ("This information isn’t connected to our topic. It’s ___ (not relevant).", "irrelevant", "before <b>r</b> → <b>ir-</b>."),
      ("I don’t want to wait. I’m ___ (not patient).", "impatient", "before <b>p / m</b> → <b>im-</b>.")]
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
E2 = [("This meeting is so ___. Nothing happens.", "boring", ["boring", "bored"], "<b>-ing</b> = what the thing is like. <b>-ed</b> = how a person feels."),
      ("I’m really ___ in AI testing.", "interested", ["interested", "interesting"], "About how <b>you</b> feel → <b>-ed</b>."),
      ("After three releases in a week, the team was ___.", "exhausted", ["exhausted", "exhausting"], "The <b>people</b> feel it → <b>-ed</b>."),
      ("Our team lead’s talk was really ___.", "motivating", ["motivating", "motivated"], "The <b>talk</b> is like this → <b>-ing</b>.")]
D2 = [("My salary ___ on the project.", "depends", ["depends", "is dependent", "is addicted"], "<b>depend on</b> = залежати від (a verb, no <i>is</i>)."),
      ("Our team is ___ on one senior developer. If he leaves, we’re in trouble.", "dependent", ["dependent", "dependable", "addicted"], "<b>dependent on</b> = needs it to work."),
      ("Ask Olena. She’s very ___ and always finishes on time.", "dependable", ["dependable", "dependent", "addicted"], "<b>-able</b> = you can depend on her = надійна."),
      ("My son is ___ to video games. He plays all night.", "addicted", ["addicted", "dependent", "dependable"], "Can’t stop, psychological → <b>addicted to</b>."),
      ("I think I ___ AI. I ask it about everything.", "overuse", ["overuse", "abuse", "addict"], "<b>overuse</b> = use too much. <i>abuse</i> is much stronger (alcohol abuse).")]
A2 = [("You can read this font easily. It’s ___.", "readable", ["readable", "reliable", "reusable"], "verb + <b>-able</b> = can be done: read → ?"),
      ("You can use this bottle again. It’s ___.", "reusable", ["reusable", "usable", "useful"], "<b>re-</b> = again + <b>-able</b> = can be done."),
      ("Three small tasks a day is ___ for me.", "manageable", ["manageable", "managing", "management"], "manage + <b>-able</b> = you can manage it.")]
s2 = (BQ(False) + '<p class="ins">' + X(2, "A") + '-ed or -ing?</p>' + choose("e2", E2, 140) +
      '<p class="ins" style="margin-top:22px">' + X(2, "B") + 'depend, dependent, dependable, addicted or overuse?</p>' + choose("d2", D2, 160) +
      '<p class="ins" style="margin-top:22px">' + X(2, "C") + '-able = “can be done”. Choose the word.</p>' + choose("a2", A2, 150))

# ---------- 3 Apply: grammar from the homework check ----------
G3 = [("I enjoy ___ new tools.", "trying", ["trying", "to try", "try"], "<b>enjoy + -ing</b>, like like / finish."),
      ("I stopped ___ coffee. Now I drink only tea.", "drinking", ["drinking", "to drink", "drink"], "<b>stop + -ing</b> = quit. Can you say «щоб»? No → -ing."),
      ("On the way to the office I stopped ___ a coffee.", "to buy", ["to buy", "buying", "buy"], "<b>stop + to</b> = stop <i>in order to</i> (щоб)."),
      ("Can I give you ___?", "a piece of advice", ["a piece of advice", "an advice", "advices"], "<b>advice</b> is uncountable: never <i>an advice</i>."),
      ("Thanks for ___ on my code!", "the feedback", ["the feedback", "a feedback", "feedbacks"], "<b>feedback</b> is uncountable, and here it’s specific (your feedback) → <i>the</i>."),
      ("The news about the release ___ great.", "is", ["is", "are"], "<b>news</b> is singular in English."),
      ("Yesterday I ___ a long meeting with the client.", "had", ["had", "have", "am having"], "<b>yesterday</b> → past simple. have → ?"),
      ("The meeting was ___ long. Two hours!", "too", ["too", "to"], "<b>too</b> = занадто (two o’s).")]
s3 = (BQ(False) + GUIDE("These are the rules from our homework check. Open the <b>Rules card</b> in your feedback if you need it.",
                        "Правила з перевірки домашки. Картка правил — у твоєму фідбеку.") +
      '<p class="ins">' + X(3, "A") + 'Choose the correct option.</p>' + choose("g3", G3, 170))

# ---------- 4 Analyse: tell vs show ----------
PA = "I’m a hard-working, flexible and creative developer. I’m a motivated team player with great communication skills and a passion for technology."
PB = ("Last year I moved our team from manual testing to automated tests in two weeks, and our release time went down by 40%. "
      "When our designer left, I learned Figma basics and finished the prototype myself. I also run a monthly English meetup for 15 developers.")
def prof(n, t, c): return '<div class="card" style="border-left:4px solid %s;margin:8px 0"><b>Profile %s · About</b><div style="margin-top:6px;line-height:1.6">%s</div></div>' % (c, n, t)
S4 = [("hard-working", "tells"), ("flexible and creative", "tells"), ("release time went down by 40%", "shows"), ("I learned Figma basics and finished the prototype", "shows"),
      ("great communication skills", "tells"), ("I run a monthly English meetup for 15 developers", "shows")]
s4b = ""
for i, (ph, a) in enumerate(S4):
    k = "s4_%d" % (i + 1); K[k] = [a]
    WHY[k] = "<b>Tells</b> = a label anyone can write. <b>Shows</b> = a fact, a number, an action: the reader sees the skill."
    s4b += '<div class="row">%s) “%s” %s%s</div>' % (L[i], ph, sel(k, ["tells", "shows"], 110), fb(k))
s4 = (BQ(False) + GUIDE("Two developers wrote the <b>About</b> part of their LinkedIn. Same person, two versions.", "Два варіанти профілю LinkedIn однієї людини.") +
      prof("A", PA, "#e8894a") + prof("B", PB, "#4cbf7a") +
      '<p class="ins">' + X(4, "A") + 'Does each phrase <b>tell</b> about a skill or <b>show</b> it?</p>' + s4b + ctl("s4") +
      '<p class="ins" style="margin-top:22px">' + X(4, "B") + 'Which profile will a recruiter remember? Why? Which <b>skills</b> from 1.1 does Profile B show, without naming them?</p>' +
      ta("s4_why", "A recruiter will remember … because … Profile B shows …", 90) +
      '<p class="ins" style="margin-top:22px">' + X(4, "C") + '“Show, don’t tell.” What does it mean? Explain in your own words, in 1–2 sentences.</p>' +
      ta("s4_mean", "It means that …", 60))

# ---------- 5 Evaluate: career advice (video or text) ----------
ART = ("<b>Three pieces of advice recruiters give junior developers</b><br><br>"
       "<b>1. Cut the empty adjectives.</b> Every second profile says “hard-working” and “team player”. Recruiters skip these words. Instead, describe one real result: what you did, and what changed.<br><br>"
       "<b>2. Use numbers.</b> “Improved performance” is weak. “Made the page load 2 seconds faster” is strong. Numbers are easy to remember and hard to fake.<br><br>"
       "<b>3. Show your work.</b> A GitHub link, a demo video or a short blog post says more than a list of skills. Why not try writing one short post about a problem you solved last month?<br><br>"
       "<span class='hint'>Short text by your teacher, based on common recruiter advice.</span>")
s5 = (BQ(False) + GUIDE("<b>Choose one:</b> the video <b>or</b> the text. Then answer the questions.", "Обери одне: відео або текст.") +
      '<p class="ins">' + X(5, "A") + '<b>Before you watch or read:</b> guess. What advice do recruiters give juniors about how to talk or write about their skills? Write 2–3 guesses. <span class="hint">Wrong guesses are OK: guessing first helps you notice and remember the real advice. · 🇺🇦 Спершу вгадай: так краще запам’ятаєш.</span></p>' + ta("c5_guess", "I think they say … and …", 60) +
      '<details class="card" style="margin:8px 0"><summary style="cursor:pointer;font-weight:700">▶ Option 1 · Video: “What are your biggest strengths?” (1.5 min)</summary>'
      '<div class="hint" style="margin:8px 0">Speak English With Vanessa (American English teacher). The video starts at <b>4:02</b> and stops at <b>5:20</b>. Subtitles are on. Too fast? ⚙ → Playback speed → 0.75.</div>'
      '<div style="width:100%;max-width:600px;aspect-ratio:16/9;margin:10px 0"><iframe src="https://www.youtube-nocookie.com/embed/03lUEpWg8OM?start=242&end=322&rel=0&cc_load_policy=1&cc_lang_pref=en" style="width:100%;height:100%;border:0;border-radius:12px" allowfullscreen loading="lazy"></iframe></div>'
      '<div class="hint">Listen for: what does she say <b>after</b> the adjectives? Which phrase does she recommend?</div></details>' +
      '<details class="card" style="margin:8px 0"><summary style="cursor:pointer;font-weight:700">📄 Option 2 · Text: Three pieces of advice recruiters give junior developers</summary><div style="margin-top:10px"><audio controls preload="none" src="audio/advice.mp3" style="width:100%"></audio><div class="hint">🎧 Listen first (slow American voice), then read.</div></div><div style="margin-top:10px;line-height:1.65">' + ART + '</div></details>' +
      '<p class="ins" style="margin-top:18px">' + X(5, "B") + 'Which did you choose? Write down 2–3 pieces of advice from it. Was your guess right?</p>' + ta("c5_tips", "I chose the … 1) … 2) … 3) … My guess was …", 90) +
      '<p class="ins" style="margin-top:22px">' + X(5, "C") + 'Which piece of advice is the most useful for <b>you</b>? Which one do you disagree with? Why?</p>' + ta("c5_eval", "The most useful for me is … because … I don’t agree that …", 90) +
      '<p class="ins" style="margin-top:22px">' + X(5, "D") + 'What is the best career advice you have ever got? Who gave it to you? Did it work?</p>' + ta("c5_best", "The best advice I got was … from … It worked / didn’t work because …", 80))

# ---------- 6 Create: my 3 skills, show don't tell ----------
R6 = [("Our CTO likes people who can change plans fast. ___ (гнучкість) is on every job description.", "flexibility", "Same pattern as in Step 1: -ible → -ibility."),
      ("I can’t give a talk to 100 people yet. I need more ___ (впевненість).", "confidence", "-ent → -ence."),
      ("You can always count on him. He is very ___ (надійний, from “depend”).", "dependable", "depend + <b>-able</b> = you can depend on him."),
      ("She never tells the truth about deadlines. She’s ___ (not honest).", "dishonest", "honest → <b>dis-</b>.")]
s6 = (BQ(True) + '<p class="ins">' + X(6, "A") + '<b>Quick recall.</b> Words from Step 1, in new sentences. No notes!</p>' + typed("r6", R6) +
      GUIDE("Now use everything: a skill noun + a real story in the <b>past</b>. Then say it aloud.", "Іменник-навичка + реальна історія в минулому часі. Потім вголос.") +
      '<p class="ins">' + X(6, "B") + 'Write about 3 of your transferable skills. One real example for each, in the past.</p>' +
      '<div class="card" style="background:#fbfbfd">Pattern: <b>I showed</b> <i>flexibility / adaptability / resourcefulness …</i> <b>when I</b> <i>moved / learned / fixed …</i> + what changed.</div>' +
      ta("c6_1", "Skill 1: I showed … when I … As a result …", 70) + ta("c6_2", "Skill 2: …", 70) + ta("c6_3", "Skill 3: …", 70) +
      '<div class="card" style="background:#fbfbfd;margin-top:10px">✅ <b>Check before you go on:</b> skill nouns, not adjectives? · every verb in the past (<i>-ed</i> or 2nd form)? · no <i>am</i> before a verb?</div>' +
      '<p class="ins" style="margin-top:22px">' + X(6, "C") + 'Voice message in Telegram, about 1 minute: <b>“My 3 transferable skills.”</b></p>' +
      '<div class="card" style="background:#eef7ff;border-left:4px solid #2a9df4">📲 Record it. Listen and count your <b>uh / um</b>. Record it once more with fewer <i>uh</i> (pause silently or say <i>Let me think…</i>). <b>Send both recordings to your teacher.</b></div>' +
      inp("c6_uh1", 120, "uh in rec 1") + " " + inp("c6_uh2", 120, "uh in rec 2") +
      '<details class="card" style="margin-top:22px;border-style:dashed"><summary style="cursor:pointer;font-weight:700">★ Optional · Promises with I’ll</summary>'
      '<p class="hint" style="margin:8px 0">A colleague is looking for a new job and asks you for help. Write 3 promises: <i>I’ll check… / I’ll send… / I’ll recommend…</i> · 🇺🇦 Обіцянки = I’ll + дієслово (не <i>I am send</i>).</p>' +
      ta("c6_will", "I’ll check our openings and …", 70) + '</details>' +
      '<div style="margin-top:20px">%s</div>' % (SELF % "How ready are you to talk about your skills with facts?"))

VOC = [("Skills (adjectives from 1.1)", [("flexible", "гнучкий"), ("adaptable", "здатний пристосовуватися"), ("confident", "впевнений"), ("motivated", "вмотивований"), ("ambitious", "амбітний"), ("enthusiastic", "захоплений"), ("resourceful", "винахідливий"), ("dependable", "надійний")]),
       ("Meaning", [("depend on", "залежати від"), ("dependent on", "залежний від"), ("dependable", "надійний"), ("addicted to", "залежний (психологічно)"), ("overuse", "зловживати, надто часто користуватися")]),
       ("Show, don’t tell", ["I showed … when I …", "As a result …", "a piece of advice", "Let me think…"])]
XJS = "window.WHY=" + json.dumps(WHY, ensure_ascii=False) + ";"
html = tagged({"w1": "vocabulary", "r6": "vocabulary", "w2": "vocabulary", "e2": "vocabulary", "d2": "vocabulary", "a2": "vocabulary", "g3": "grammar:Review 1.1", "s4": "reading"})(
    "1.2", "Careers advice", "BEFORE CLASS",
    "Before the lesson: review the skill words from 30.11 and get ready to talk about career advice.",
    "BP B1 1.2 Careers advice · Before class", CODE,
    [("1 Words", s1), ("2 Meaning", s2), ("3 Rules", s3), ("4 Tell or show", s4), ("5 Advice", s5), ("6 My skills", s6)], K, VOC, extra_js=XJS)
open(os.path.join(OUTDIR, "flip.html"), "w").write(html)
print("ok", OUTDIR)
