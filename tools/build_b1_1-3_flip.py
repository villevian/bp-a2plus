"""B1 1.3 · Before class (Taras, after lesson 03.12). Usage: build_b1_1-3_flip.py OUTDIR CODE
Bridge 1.2 → 1.3: you can show your skills with stories (1.2) → now: how to make a good first impression on a new team (rapport).
Bloom: remember (clean 03.12 errors + 1.2 words) → understand (what builds rapport) → analyse (video: Beata, Option A vs B)
→ apply (questions that build rapport, question word order) → create (my questions + my 2-min story, voice)."""
import sys, os, json, random
from bp_page import page, fb, sel, inp, ta, ctl, SELF, tagged

OUTDIR = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
os.makedirs(OUTDIR, exist_ok=True)
K, WHY = {}, {}
R = random.Random(13)
L = "abcdefghijklmnop"

def X(n, l): return '<b class="x">%s</b><b>%s</b> ' % (n, l)
def BQ(full):
    q = "How do you make a good first impression on a new team – without sounding arrogant?"
    return ('<div class="card" style="background:linear-gradient(135deg,#eef4ff,#fdf3ff);border:0;margin-bottom:16px">'
            '<div style="font-size:12px;font-weight:700;letter-spacing:.06em;color:#5b6b8c">TODAY’S QUESTION</div>'
            '<div style="font-size:%s;font-weight:700;margin-top:4px">%s</div>%s</div>') % (
            "20px" if full else "16px", q,
            '<div class="hint" style="margin-top:6px">In 1.2 you learned to <b>show</b> your skills with stories. But at a new job or an interview, people decide what they think of you in the first minutes. Next lesson (1.3 Building rapport) is about these first minutes: how to connect with new colleagues. · 🇺🇦 Як справити хороше перше враження на нову команду і не здатися зарозумілим.</div>' if full else "")
def GUIDE(en, ua): return '<div class="card" style="background:#f4f6ff;border-left:4px solid #5b5fc7;margin:6px 0 14px">🧭 %s<br><span class="hint">🇺🇦 %s</span></div>' % (en, ua)
def yt(i, note):
    return ('<div style="width:100%%;max-width:600px;aspect-ratio:16/9;margin:8px 0"><iframe src="https://www.youtube-nocookie.com/embed/%s?rel=0&cc_load_policy=1" '
            'style="width:100%%;height:100%%;border:0;border-radius:12px" allow="encrypted-media; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>'
            '<div class="hint">%s <a href="https://www.youtube.com/watch?v=%s" target="_blank">Open on YouTube</a> · subtitles: CC · speed: ⚙ → 0.75</div>') % (i, note, i)
def typed(prefix, items, w=190):
    items = list(items); R.shuffle(items)
    h = ""
    for i, (txt, ans, why) in enumerate(items):
        k = "%s_%d" % (prefix, i + 1); K[k] = ans if isinstance(ans, list) else [ans]; WHY[k] = why
        h += '<div class="row">%s) %s%s</div>' % (L[i], txt.replace("___", inp(k, w, "…")), fb(k))
    return h + ctl(prefix)
def fix(prefix, items):
    items = list(items); R.shuffle(items)
    h = ""
    for i, (wrong, ans, why) in enumerate(items):
        k = "%s_%d" % (prefix, i + 1); K[k] = ans; WHY[k] = why
        h += '<div class="row">%s) <s style="color:#8a93a8">%s</s><br>%s%s</div>' % (L[i], wrong, inp(k, 360, "Correct sentence…"), fb(k))
    return h + ctl(prefix)
def choose(prefix, items, w=150, br=False):
    items = list(items); R.shuffle(items)
    h = ""
    for i, (txt, ans, opts, why) in enumerate(items):
        k = "%s_%d" % (prefix, i + 1); K[k] = [ans]; WHY[k] = why
        o = list(opts); R.shuffle(o)
        h += '<div class="row">%s) %s%s%s%s</div>' % (L[i], txt if "___" not in txt else txt.replace("___", sel(k, o, w)), "<br>" if br else " ", sel(k, o, w) if "___" not in txt else "", fb(k))
    return h + ctl(prefix)

# ---------- 1 Clean your English (03.12) + words from 1.2 ----------
C1 = [("I still alone at home.", ["I’m still alone at home.", "I am still alone at home."], "Every sentence needs a verb. Alone is an adjective → <b>am / is / are</b>."),
      ("Djinni not useful for me.", ["Djinni isn’t useful for me.", "Djinni is not useful for me.", "Djinni isn't useful for me."], "Useful is an adjective → <b>is</b>. Negative: <b>isn’t</b>."),
      ("My company not have any offers for her.", ["My company doesn’t have any offers for her.", "My company does not have any offers for her.", "My company doesn't have any offers for her."], "Negative with a normal verb (have) → <b>doesn’t</b> + verb (he / she / it)."),
      ("In 2021 I have an interview with EasyPay.", ["In 2021 I had an interview with EasyPay."], "In 2021 = finished past → past simple."),
      ("They found me in LinkedIn.", ["They found me on LinkedIn."], "Websites and apps: <b>on</b>."),
      ("We should to put basic information there.", ["We should put basic information there."], "should / can / must + verb, <b>no to</b>.")]
W1 = [("I found an open ___ on Djinni.", "vacancy", ["vacancy", "vacation", "location"], "вакансія = <b>vacancy</b>; vacation = відпустка."),
      ("They made me a job ___, but I stayed.", "offer", ["offer", "proposition", "proposal"], "Пропозиція роботи = <b>a job offer</b>."),
      ("Djinni charges companies a ___ .", "fee", ["fee", "tax", "price"], "Плата за послугу = <b>fee</b>; tax = податок державі."),
      ("How about ___ your story bank this week?", "starting", ["starting", "to start", "start"], "How about + <b>-ing</b>."),
      ("Recruiters remember facts, so show, don’t ___ .", "tell", ["tell", "say", "speak"], "The rule from 1.2: <b>show, don’t tell</b>."),
      ("Can I give you a piece of ___ ?", "advice", ["advice", "advise", "advices"], "<b>advice</b> = noun, uncountable; <i>advise</i> = verb.")]
s1 = (BQ(True) + GUIDE("<b>Warm-up from Thursday.</b> First your own sentences from our lesson, then words from 1.2. Write the whole sentence.",
                       "Розминка: твої речення з уроку 3.12 і слова з 1.2. Пиши речення повністю.") +
      '<p class="ins">' + X(1, "A") + '<b>Clean your English.</b> These are your sentences from 03.12. Correct them.</p>' + fix("c1", C1) +
      '<p class="ins" style="margin-top:22px">' + X(1, "B") + 'Choose the right word.</p>' + choose("w1", W1))

# ---------- 2 What builds rapport ----------
T2 = [("You ask a follow-up question about what the other person just said.", "builds rapport", "You show you listen and are interested."),
      ("You find something you have in common (a city, a hobby, a past job).", "builds rapport", "Common ground = спільне → people feel closer."),
      ("You use the person’s first name after they invite you to.", "builds rapport", "Follow their lead: formal first, then their way."),
      ("In the first minute you talk about your achievements and your ideas for their project.", "breaks rapport", "Too much about you, too early → it can sound arrogant."),
      ("You check your phone while the other person is talking.", "breaks rapport", "Body language: it says “I’m not interested”."),
      ("On a video call your camera is on and you smile when you say hello.", "builds rapport", "Non-verbal signals matter even more online."),
      ("You correct a new colleague’s English in front of the team.", "breaks rapport", "It embarrasses the person.")]
s2 = (BQ(False) +
      '<div class="card" style="background:#fbfbfd"><b>Building rapport</b> = creating a good connection and shared understanding with another person, so communication becomes easier. <span class="hint">🇺🇦 rapport /ræˈpɔː/ — взаєморозуміння, контакт. <b>t</b> в кінці не читається!</span></div>' +
      '<p class="ins">' + X(2, "A") + 'Does this <b>build</b> rapport or <b>break</b> it?</p>' +
      choose("r2", [(t, a, ["builds rapport", "breaks rapport"], w) for t, a, w in T2], 170, br=True) +
      '<p class="ins" style="margin-top:22px">' + X(2, "B") + 'You were a team lead. Think of a new person who joined your team. What did they do in the first days that made a <b>good</b> or a <b>bad</b> first impression? Use the past.</p>' +
      ta("c2", "When a new developer joined my team, he … It made a good / bad impression because …", 80))

# ---------- 3 Video part 1: who is who ----------
TF3 = [("Daniel is the CEO of EvroMed.", "False", "Listen to how Jessica introduces herself."),
       ("Daniel leads the Diab Sensor project.", "True", "Listen to Daniel at the very start."),
       ("Alex started working at EvroMed last week.", "False", "Listen to what Daniel says when he introduces Alex."),
       ("Beata worked in Japan for five years.", "True", "Listen to Daniel describing Beata’s CV."),
       ("EvroMed is a big international corporation.", "False", "Listen to Jessica: what kind of company is it?"),
       ("Jessica likes confident people, but not arrogant ones.", "True", "Listen to Jessica: what does she look for in an employee?")]
tf3 = ""
for i, (q, a_, why) in enumerate(TF3):
    k = "v3_%d" % (i + 1); K[k] = [a_]; WHY[k] = why
    tf3 += '<div class="row">%s) %s %s%s</div>' % (L[i], q, sel(k, ["True", "False"], 100), fb(k))
CA3 = [("“I’ve worked on three similar projects, so I already know what you’re doing wrong.”", "arrogant", ["arrogant", "confident"], "Criticising before you know the team → arrogant."),
       ("“I’ve worked on similar projects, so I hope I can help. And I’m sure I’ll learn a lot here.”", "confident", ["arrogant", "confident"], "Experience + openness to learn → confident."),
       ("“Nice to meet you. I’ve heard great things about your team.”", "confident", ["arrogant", "confident"], "Positive, interested in them → confident."),
       ("“I don’t really need an induction. I can start coding today.”", "arrogant", ["arrogant", "confident"], "Refusing help from the team → it sounds arrogant.")]
s3 = (BQ(False) +
      '<p class="ins">' + X(3, "A") + '<b>Before you watch:</b> what do you think a CEO looks for in a new employee? <span class="hint">Guess first, then check. · 🇺🇦 Спершу вгадай.</span></p>' +
      ta("c3_guess", "I think she looks for …", 50) +
      '<p class="ins" style="margin-top:22px">' + X(3, "B") + '<b>Video part 1 · Introductions</b> (about 2 minutes). Beata starts a new job at EvroMed, a small pharmaceutical company in Manchester. Watch. True or False?</p>' +
      yt("yaHvCZHo-Iw", "Watch the whole video (2:08). Accents: British and Polish.") + tf3 + ctl("v3") +
      '<p class="ins" style="margin-top:22px">' + X(3, "C") + 'Jessica says <i>overconfidence can come across as arrogance</i>. Is each sentence <b>confident</b> or <b>arrogant</b>?</p>' +
      choose("a3", CA3, 130, br=True))

# ---------- 4 Video part 2: Option A vs Option B ----------
OA = [("How does Beata build rapport with Alex?", "She asks about his life in Tokyo and finds common ground.", ["She asks about his life in Tokyo and finds common ground.", "She tells him about her ideas for the project.", "She asks him how much he earns."], "Watch the start: they talk about Japan."),
      ("Jessica says Beata must have learned a lot at MediLink. What does Beata answer?", "She’s eager to learn even more at EvroMed.", ["She’s eager to learn even more at EvroMed.", "She already knows more than the EvroMed team.", "She asks about the project budget."], "Listen to Beata’s answer about MediLink."),
      ("What does Jessica think of Beata after Option A?", "Confident, but not arrogant.", ["Confident, but not arrogant.", "Nervous and shy.", "Enthusiastic, but arrogant."], "Listen to Jessica after Beata leaves.")]
OB = [("How does Beata start the conversation in Option B?", "She talks about her experience and offers her ideas for the project.", ["She talks about her experience and offers her ideas for the project.", "She asks Alex about Tokyo.", "She asks Jessica about her family."], "Watch the start of Option B."),
      ("What does Jessica think of Beata after Option B?", "Enthusiastic, but a bit arrogant.", ["Enthusiastic, but a bit arrogant.", "Confident, but not arrogant.", "Nervous and shy."], "Listen to Jessica at the end of Option B."),
      ("What does Daniel say Beata needs to work on?", "Her communication skills.", ["Her communication skills.", "Her English.", "Her knowledge of the product."], "Listen to Daniel at the very end.")]
s4 = (BQ(False) +
      '<p class="ins">' + X(4, "A") + '<b>Video part 2 · First impressions</b> (about 3 minutes). Beata meets Alex and Jessica, the CEO. You see the same situation twice: <b>Option A</b>, then <b>Option B</b>. Option B starts when Beata says <i>“Right. So I’m working on the Diab Sensor project…”</i></p>' +
      yt("YsZWUt4CO60", "Watch Option A first and answer 4A. Then watch Option B and answer 4B.") +
      '<p class="ins"><b>Option A</b></p>' + choose("oa", OA, 330, br=True) +
      '<p class="ins" style="margin-top:22px">' + X(4, "B") + '<b>Option B</b></p>' + choose("ob", OB, 330, br=True) +
      '<p class="ins" style="margin-top:22px">' + X(4, "C") + 'Which option worked better? Why? Would it be the same in an American company? In a Ukrainian IT company?</p>' +
      ta("c4", "Option … worked better because … In an American company … In Ukrainian IT companies …", 80))

# ---------- 5 Questions that build rapport ----------
FU = [("Colleague: “I lived in Tokyo for two years.”", "Really? What was it like?", ["Really? What was it like?", "OK. I lived in Kyiv.", "Why?"], "Open follow-up question about <b>them</b> → rapport."),
      ("Colleague: “I’ve just moved to the platform team.”", "Oh, nice! What are you working on there?", ["Oh, nice! What are you working on there?", "I know. Everybody moves.", "Do you like it?"], "Open question (What…?) gives the person space to talk."),
      ("Colleague: “Before this, I worked at a fintech start-up.”", "Interesting! How did you find the move to a bigger company?", ["Interesting! How did you find the move to a bigger company?", "Start-ups are a waste of time.", "Was it a start-up?"], "Show interest + ask about their experience."),
      ("Colleague: “I’m a bit tired. We had a release last night.”", "Oh no! How did it go?", ["Oh no! How did it go?", "I also had a release.", "You should sleep more."], "React to their feelings first, then ask."),
      ("Colleague: “I’m from Krakow.”", "Krakow! I’ve been there once. Do you go back often?", ["Krakow! I’ve been there once. Do you go back often?", "Where is it?", "OK."], "Common ground + a question → the best combination.")]
QO = [("How long you work here?", ["How long have you worked here?", "How long have you been working here?"], "Question = auxiliary before the subject: <b>have you</b> worked / been working."),
      ("Where you lived in Japan?", ["Where did you live in Japan?"], "Past question: <b>did</b> + subject + verb (no -ed)."),
      ("What you do exactly?", ["What do you do exactly?", "What exactly do you do?"], "Present question: <b>do</b> + you + verb."),
      ("Can you tell me what is your role?", ["Can you tell me what your role is?"], "Inside a sentence (Can you tell me…) → normal order: <b>what your role is</b>."),
      ("How you found the move to a bigger company?", ["How did you find the move to a bigger company?"], "Past question: <b>did</b> + find (not found).")]
s5 = (BQ(False) +
      '<div class="card" style="background:#fbfbfd"><b>The secret of rapport:</b> ask <b>open</b> questions (<i>What…? How…? Why…?</i>), listen, and ask a <b>follow-up</b> question about what they said. Talk about <b>them</b> first, about you later. <span class="hint">🇺🇦 Відкриті питання + уточнююче питання + спершу про співрозмовника.</span></div>' +
      '<p class="ins">' + X(5, "A") + 'A new colleague says something. Choose the best answer to build rapport.</p>' + choose("f5", FU, 330, br=True) +
      '<p class="ins" style="margin-top:22px">' + X(5, "B") + '<b>Question word order.</b> Correct the questions. <span class="hint">This is your typical mistake: the helping verb (do / did / have) is missing. · 🇺🇦 У питанні потрібне допоміжне дієслово.</span></p>' + fix("q5", QO) +
      '<p class="ins" style="margin-top:22px">' + X(5, "C") + 'Your first video call with a new <b>international team</b>. Write <b>5 questions</b> you will ask your new colleagues to build rapport. At least 3 open questions, 1 follow-up.</p>' +
      ta("c5", "1 How long have you … ?\n2 What … ?\n3 …", 110))

# ---------- 6 Prepare for Monday ----------
s6 = (BQ(True) + GUIDE("Two things for Monday: your story from 1.2 (we didn’t have time on Thursday) and your first minutes with a new team.",
                       "Дві речі на понеділок: твоя історія з 1.2 і перші хвилини з новою командою.") +
      '<p class="ins">' + X(6, "A") + '<b>Your interview story, without notes.</b> Choose one story from your story bank (conflict or failure). Record a <b>Telegram voice message, about 2 minutes</b>. <b>Don’t read.</b> Use the four steps: what was at stake → what I decided and why → what happened (+ a number) → what I learned.</p>' +
      '<div class="card" style="background:#eef7ff;border-left:4px solid #2a9df4">📲 Listen to your recording. Check: every verb in the <b>past</b>? <b>I</b>, not <i>we</i>? No sentence without a verb (<i>I still alone</i>)? Then record it once more and <b>send the second recording to your teacher.</b></div>' +
      inp("c6_check", 260, "What did you fix in recording 2?") +
      '<p class="ins" style="margin-top:22px">' + X(6, "B") + 'Imagine: your first day in an American company. The CTO says <i>“Welcome! Tell us a bit about yourself.”</i> Write what you’ll say in 4–5 sentences: <b>confident, not arrogant</b>, and finish with a question to them.</p>' +
      ta("c6_intro", "Thanks, it’s great to be here. I’m … I’ve worked … I’m really looking forward to … By the way, …?", 100) +
      '<div style="margin-top:20px">%s</div>' % (SELF % "How ready are you to talk to a new team in your first minutes?"))

VOC = [("Building rapport", ["build rapport", "a first impression", "common ground", "a follow-up question", "an open question", "get along with", "catch up", "show someone around", "come across as", "eager to learn"]),
       ("Confident or arrogant", [("confident", "впевнений"), ("arrogant", "зарозумілий"), ("overconfident", "надто самовпевнений"), ("enthusiastic", "захоплений"), ("a bit of a joker", "жартівник")]),
       ("From 1.2 (you know these)", ["show, don’t tell", "a story bank", "How about + -ing", "a vacancy", "a job offer", "a fee", "on LinkedIn", "a piece of advice"])]
for _g in VOC: R.shuffle(_g[1])
XJS = "window.WHY=" + json.dumps(WHY, ensure_ascii=False) + ";"
html = tagged({"c1": "grammar:Review 03.12", "w1": "vocabulary", "r2": "reading", "v3": "listening", "a3": "vocabulary", "oa": "listening", "ob": "listening", "f5": "speaking", "q5": "grammar:Questions"})(
    "1.3", "Building rapport", "BEFORE CLASS",
    "Before the lesson: clean your English from 03.12, watch Beata’s first day and prepare questions that build rapport.",
    "BP B1 1.3 Building rapport · Before class", CODE,
    [("1 Warm-up", s1), ("2 Rapport", s2), ("3 Video part 1", s3), ("4 Video part 2", s4), ("5 Questions", s5), ("6 For Monday", s6)], K, VOC, extra_js=XJS)
open(os.path.join(OUTDIR, "flip.html"), "w").write(html)
print("ok", OUTDIR)
