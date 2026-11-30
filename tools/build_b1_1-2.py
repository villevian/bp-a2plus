"""B1 1.2 Careers advice · LESSON (IT adaptation: tech recruiter phone-in show). Usage: build_b1_1-2.py OUTDIR CODE
Structure follows the coursebook page 1:1 (Ex. 1–13). Audio: audio/1-01.mp3, audio/1-02.mp3 (Kokoro, American voices)."""
import sys, os, random
from bp_page import tagged, fb, sel, inp, ta, ctl
from b1_1_2_scripts import S101, S102

OUTDIR = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
os.makedirs(OUTDIR, exist_ok=True)
K = {}; R = random.Random(12)
def X(n, l=""): return '<b class="x">%s</b>%s ' % (n, "<b>%s</b>" % l if l else "")
def card(h, bg="#fbfbfd", bd="#c9cbe8", mt=12): return '<div class="card" style="margin-top:%dpx;background:%s;border-left:4px solid %s">%s</div>' % (mt, bg, bd, h)
def mbtn(i, txt, label="Show ideas"):
    return '<button class="btn l" onclick="model(\'%s\')" style="margin-top:6px">%s</button><div class="model" id="%s">%s</div>' % (i, label, i, txt)
def audio(f, label):
    return ('<div class="card" style="background:#f4f6ff;border-left:4px solid #5b5fc7;margin:10px 0">🎧 <b>%s</b><br>'
            '<audio controls preload="none" style="width:100%%;max-width:560px;margin-top:6px" src="audio/%s"></audio>'
            '<div class="hint">Tip: you can change the speed in the player (⋮ → Playback speed).</div></div>') % (label, f)
def script(sc, title):
    who = {"J": "Jenny", "D": "Dan"}
    return ('<details style="margin-top:14px"><summary style="cursor:pointer;color:#2a5fb0;font-weight:600">📄 %s – audio script (open after the tasks)</summary><div class="card" style="line-height:1.7">%s</div></details>'
            % (title, "".join("<b>%s:</b> %s<br>" % (who[w], t) for w, t in sc)))
def sels(prefix, items, opts, w=150, shuffle=False):
    h = ""
    for i, (txt, ans) in enumerate(items):
        k = "%s_%d" % (prefix, i + 1); K[k] = ans if isinstance(ans, list) else [ans]
        o = list(opts); R.shuffle(o) if shuffle else None
        body = txt.replace("___", sel(k, o, w)) if "___" in txt else txt + " &nbsp;→ " + sel(k, o, w)
        h += '<div class="row">%d %s%s</div>' % (i + 1, body, fb(k))
    return h + ctl(prefix)
def v(*a):
    out = []
    for s in a:
        for x in (s, s.replace("’", "'"), s.replace("'", "’")):
            if x not in out: out.append(x)
    return out


# ---------- 0 Recap 1.1 + word formation (added 2026-11-30) ----------
def yt(i):
    return ('<div style="width:100%%;max-width:600px;aspect-ratio:16/9;margin:8px 0"><iframe src="https://www.youtube-nocookie.com/embed/%s?rel=0&cc_load_policy=1" '
            'style="width:100%%;height:100%%;border:0;border-radius:12px" allow="encrypted-media; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>'
            '<div class="hint"><a href="https://www.youtube.com/watch?v=%s" target="_blank">Open on YouTube</a> · subtitles: CC · speed: ⚙ → 0.75</div>') % (i, i)
WF_UA = ('<b>🇺🇦 Словотворення: прикметник → іменник</b><br>'
  'В англійській з прикметника (який?) легко зробити іменник (що?) за допомогою <b>суфікса</b>. Іменник потрібен, коли ти говориш про навичку як про «річ»: '
  '<i>I’m flexible</i> (я гнучкий) → <i>I showed <b>flexibility</b> when…</i> (я показав гнучкість, коли…).<br><br>'
  '<b>Основні моделі:</b><br>'
  '• <b>-able → -ability</b>: adaptable → adapt<b>ability</b>, dependable → depend<b>ability</b><br>'
  '• <b>-ible → -ibility</b>: flexible → flex<b>ibility</b><br>'
  '• <b>-ent / -ant → -ence / -ance</b>: confident → confid<b>ence</b>, independent → independ<b>ence</b><br>'
  '• <b>-ful → -fulness</b>, просто <b>+ness</b>: resourceful → resourceful<b>ness</b><br>'
  '• <b>-ed / дієслово → -ion</b>: motivated → motivat<b>ion</b><br>'
  '• <b>-ic → -ism</b>: enthusiastic → enthusi<b>asm</b> · <b>-ious → -ion</b>: ambitious → ambit<b>ion</b><br>'
  '• без суфікса-правила, треба запам’ятати: honest → honest<b>y</b>, authentic → authentic<b>ity</b><br><br>'
  '<b>🔊 Наголос «стрибає»:</b> перед <b>-ity</b> і <b>-ion</b> наголос завжди падає на склад <u>прямо перед суфіксом</u>: '
  'FLEXible → flexiBILity · ADaptable → adaptaBILity · CREative → creaTIVity · MOtivate → motiVAtion · AUthentic → authenTICity.<br><br>'
  '<b>➖ Протилежне значення — префікси:</b> <b>in-</b> (inflexible, independent), <b>un-</b> (unmotivated, unreliable), <b>dis-</b> (dishonest, disorganised), '
  '<b>ir-</b> перед r (irresponsible), <b>im-</b> перед p/m (impatient).<br><br>'
  '<b>👨‍👩‍👦 Сім’я слова</b> (дієслово → іменник → прикметник → іменник-якість): adapt → adaptation → adaptable → adaptability · create → creation → creative → creativity.')
NOUN = [("flexible", "flexibility"), ("adaptable", "adaptability"), ("confident", "confidence"), ("motivated", "motivation"),
        ("resourceful", "resourcefulness"), ("ambitious", "ambition"), ("enthusiastic", "enthusiasm"), ("honest", "honesty")]
NO = ["flexibility", "adaptability", "confidence", "motivation", "resourcefulness", "ambition", "enthusiasm", "honesty", "flexibleness", "confidency", "motivatedness", "honestness"]
w1 = sels("wf1", [("%s → ___" % a, n) for a, n in NOUN], NO, 170, shuffle=True)
NEG = [("___ (not flexible)", "inflexible"), ("___ (not reliable)", "unreliable"), ("___ (not honest)", "dishonest"),
       ("___ (not responsible)", "irresponsible"), ("___ (not organised)", "disorganised"), ("___ (not patient)", "impatient")]
w2 = sels("wf2", NEG, ["inflexible", "unreliable", "dishonest", "irresponsible", "disorganised", "impatient", "unflexible", "inhonest", "unresponsible"], 160, shuffle=True)
STR = [("flexibility", "flexiBILity"), ("creativity", "creaTIVity"), ("motivation", "motiVAtion"), ("adaptability", "adaptaBILity")]
w3 = ""
for i, (wd, ok) in enumerate(STR):
    k = "wf3_%d" % (i + 1); K[k] = [ok]
    up = {"flexibility": ["FLEXibility", "flexiBILity", "flexibiLIty"], "creativity": ["CREativity", "creaTIVity", "creatiVIty"],
          "motivation": ["MOtivation", "motiVAtion", "motivaTION"], "adaptability": ["ADaptability", "adaptaBILity", "aDAPtability"]}[wd]
    w3 += '<div class="row">%d %s %s%s</div>' % (i + 1, wd, sel(k, up, 150), fb(k))
w3 += ctl("wf3")
REC = [("I’m interested ___ AI tools.", "in"), ("I enjoy ___ new things.", "learning"), ("I decided ___ my profile.", "to update"),
       ("I work in ___ distributed team.", "a"), ("Right now I ___ on a new feature.", "’m working"), ("I usually ___ code in the morning.", "review")]
r1 = sels("rc", REC, ["in", "learning", "to learn", "to update", "updating", "a", "the", "’m working", "work", "review", "am reviewing"], 140, shuffle=True)
s0 = ('<div class="bsec">Warm-up <span class="sub">From 1.1 Transferable skills to 1.2 Careers advice</span></div>' +
      card('🔗 <b>Why this lesson?</b> In 1.1 you <b>named</b> your skills. Today you learn to <b>show</b> them with facts – and to give advice to other people about their careers.', "#f4fbf6", "#3a9a5b", 0) +
      '<p class="ins" style="margin-top:18px">' + X("R", "A") + 'Quick recap of last lesson. Choose the correct option.</p>' + r1 +
      '<p class="ins" style="margin-top:22px">' + X("R", "B") + 'Name 5 transferable skills from 1.1 you have. Give one fact for each.</p>' +
      ta("rc_open", "critical thinking – I always double-check AI output before I…", 90) +
      card(WF_UA, "#fffdf2", "#d9b84a", 22) +
      '<p class="ins" style="margin-top:18px">' + X("W", "A") + 'Adjective → noun. Choose the correct noun.</p>' + w1 +
      '<p class="ins" style="margin-top:22px">' + X("W", "B") + 'Make the opposite.</p>' + w2 +
      '<p class="ins" style="margin-top:22px">' + X("W", "C") + 'Where is the stress?</p>' + w3 +
      '<p class="ins" style="margin-top:22px">' + X("W", "D") + 'Show, don’t tell. Write 2–3 sentences about you with nouns: <i>I showed … when …</i></p>' +
      ta("wf4", "I showed flexibility when our sprint plan changed on Friday and I …", 80))
sv = ('<div class="bsec">Video <span class="sub">5 must-know LinkedIn profile tips</span></div>' +
      '<p class="ins">' + X("V", "A") + 'Watch the video. Write down the tips. Which tip surprised you?</p>' + yt("B4OhuzwLc9o") +
      ta("vid1", "Tip 1: …\nTip 2: …", 90) +
      '<p class="ins" style="margin-top:22px">' + X("V", "B") + 'Look at your own LinkedIn. Which tip will you follow first? Why?</p>' +
      ta("vid2", "I think I should … because …", 60))

# ---------- 1–2 Lead-in ----------
s1 = ('<div class="bsec">Lead-in</div>' +
      '<p class="ins">' + X(1) + 'Work in pairs or small groups. Discuss the questions.</p>' +
      "".join('<div class="row">%d %s</div>' % (i + 1, q) for i, q in enumerate([
          "Can you name three or four different professional or social platforms that people in IT use?",
          "What role does LinkedIn (or GitHub, Djinni, X…) play in finding a new job in tech?",
          "What information does a profile on a professional networking site usually have?",
          "Is there anything you should avoid putting in an online profile? What? Why?"])) +
      ta("l1", "Notes: …", 60) +
      '<p class="ins" style="margin-top:22px">' + X(2) + 'Have you ever received any advice about your career? Talk about:</p>' +
      '<div class="row">• who gave it to you &nbsp; • what he/she said &nbsp; • if the advice was useful in any way</div>' + ta("l2", "A team lead once told me …", 60))

# ---------- 3–6 Listening 1 ----------
TF = [("Dan has recently had a job interview.", "False"), ("He doesn’t know how to make contacts in his industry.", "False"),
      ("Jenny doesn’t recommend using professional networking sites.", "False"), ("Dan wants advice about how to improve his online profile.", "True"),
      ("Jenny asks Dan for specific examples that show his qualities.", "True"), ("Dan has experience in web design.", "True"),
      ("At weekends he teaches adults how to climb.", "False"), ("He liked Jenny’s advice.", "True")]
s2 = ('<div class="bsec">Listening <span class="sub">Tech Careers Live · part 1</span></div>' +
      '<p class="ins">' + X(3) + 'Work in pairs. Read the situation and answer the questions.</p>' +
      card('📞 A junior developer has called <b>Tech Careers Live</b>, a phone-in show with a tech recruiter, to ask how he can make his LinkedIn profile more noticeable to employers.', "#fff7ef", "#e8894a") +
      '<div class="row">1 What advice do you think he gets? &nbsp; 2 What advice would <b>you</b> give?</div>' + ta("l3", "I think she’ll tell him to …", 60) +
      '<p class="ins" style="margin-top:22px">' + X(4) + 'Listen to the programme. Were any of your ideas from Exercise 3 mentioned? What advice did the host give?</p>' +
      audio("1-01.mp3", "1.01 · Tech Careers Live: Dan’s first call") + ta("l4", "The host told him to …", 60) +
      mbtn("m4", "Don’t describe yourself with over-used adjectives (hard-working, team player…). <b>Show, don’t tell</b>: give real examples and results from your experience.", "Check your answer") +
      '<p class="ins" style="margin-top:22px">' + X(5) + 'Listen again. Are these sentences true or false?</p>' +
      sels("t5", TF, ["True", "False"], 110) +
      '<p class="ins" style="margin-top:22px">' + X(6) + 'How could you follow Jenny’s advice? What do you do that shows transferable skills?</p>' +
      card('<i>I review my colleagues’ pull requests every day. That shows I’m good at critical thinking.</i>', "#fbfbfd", "#c9cbe8") +
      ta("l6", "I … That shows I’m …\nI … That shows I’m …", 80) + script(S101, "1.01"))

# ---------- 7 Grammar ----------
G7 = [("___ deleting everything you’ve written about yourself?", "Why not try"),
      ("___ take your description of yourself and for each word, think of an example from your own experience that shows who you are?", "Why don’t you"),
      ("___ about telling me about something creative that you’ve done?", "How"),
      ("You really ___ put that on your profile – you designed and built a website.", "should"),
      ("You ___ consider putting something about that on your profile.", "could"),
      ("You ___ to think outside the box.", "ought")]
BOX = ["could", "How", "ought", "should", "Why don’t you", "Why not try"]
G7B = [("How about … / What about …", "verb + -ing"), ("Why not try …", "verb + -ing"), ("Why don’t you … / Why not …", "verb (no to)"),
       ("should …", "verb (no to)"), ("could …", "verb (no to)"), ("ought …", "to + verb")]
C7 = [("Why don’t you ___ your CV to a few start-ups?", "send", ["send", "to send"]),
      ("How about ___ a GitHub portfolio?", "setting up", ["to set up", "setting up"]),
      ("You should ___ the companies you’re interested in.", "research", ["to research", "research"]),
      ("Why not try ___ a short demo video of your project?", "making", ["make", "making"]),
      ("You ought ___ some time improving your LinkedIn profile.", "to spend", ["to spend", "spending"]),
      ("You could ___ about meeting some people who work in AI.", "think", ["think", "to think"]),
      ("What about ___ your team lead for a recommendation?", "asking", ["asking", "to ask"])]
c7 = ""
for i, (t, a, o) in enumerate(C7):
    k = "c7_%d" % (i + 1); K[k] = [a]
    c7 += '<div class="row">%d %s%s</div>' % (i + 1, t.replace("___", sel(k, o, 130)), fb(k))
s3 = ('<div class="bsec">Grammar <span class="sub">Advice and suggestions</span></div>' +
      '<p class="ins">' + X(7, "A") + 'Complete the sentences from the programme using the words and phrases in the box.</p>' +
      card(" · ".join("<b>%s</b>" % b for b in BOX), "#fff7ef", "#e8894a") +
      sels("g7", G7, BOX, 160, shuffle=True) +
      '<p class="ins" style="margin-top:22px">' + X(7, "B") + 'What three different verb forms are used after the expressions of advice or suggestion?</p>' +
      sels("g7b", G7B, ["verb + -ing", "verb (no to)", "to + verb"], 150) +
      '<p class="ins" style="margin-top:22px">' + X(7, "C") + 'Choose the correct option to complete the sentences.</p>' + c7 + ctl("c7") +
      card('📘 <b>Advice and suggestions</b><br>• <b>How about / What about / Why not try</b> + <b>-ing</b>: <i>How about setting up a portfolio?</i><br>'
           '• <b>Why don’t you / Why not / should / could</b> + <b>verb</b>: <i>Why don’t you send…? You could think…</i><br>• <b>ought</b> + <b>to</b> + verb: <i>You ought to spend…</i><br>'
           '• <b>Let’s not</b> + verb (negative suggestion): <i>Let’s not apply today.</i>'
           '<details style="margin-top:8px"><summary style="cursor:pointer;color:#2a5fb0;font-weight:600">🇺🇦 Пояснення українською</summary>'
           'Поради й пропозиції: після <b>How about / What about / Why not try</b> – дієслово з <b>-ing</b>; після <b>Why don’t you / Why not / should / could</b> – просто дієслово; після <b>ought</b> – <b>to</b> + дієслово. <b>Let’s not</b> + дієслово – «давай не будемо».</details>', "#f7f8ff", "#5b5fc7", 22))

# ---------- 8 Correct the errors ----------
E8 = [("You shouldn’t to use words that explain the obvious – like hard-working.", v("You shouldn’t use words that explain the obvious – like hard-working.", "You shouldn't use words that explain the obvious - like hard-working.", "You shouldn’t use words that explain the obvious, like hard-working.")),
      ("Why don’t you trying giving more details about your IT skills?", v("Why don’t you try giving more details about your IT skills?", "Why don’t you give more details about your IT skills?")),
      ("Should you show your transferable skills rather than explaining them.", v("You should show your transferable skills rather than explaining them.", "You should show your transferable skills rather than explain them.")),
      ("What about join some online communities to make more contacts?", v("What about joining some online communities to make more contacts?")),
      ("Why not to try writing a blog about your experience?", v("Why not try writing a blog about your experience?")),
      ("You could doing some open-source work, then add it to your profile.", v("You could do some open-source work, then add it to your profile.")),
      ("How about to include more information about your side projects?", v("How about including more information about your side projects?")),
      ("You ought give some information about the languages you speak.", v("You ought to give some information about the languages you speak."))]
e8 = ""
for i, (bad, good) in enumerate(E8):
    k = "e8_%d" % (i + 1); K[k] = good
    e8 += '<div class="row">%d <span style="color:#a33">“%s”</span><br>%s%s</div>' % (i + 1, bad, inp(k, 560, "Correct sentence"), fb(k))
s4 = ('<div class="bsec">Grammar <span class="sub">Correct the errors</span></div>' +
      '<p class="ins">' + X(8) + 'Correct the errors in these sentences.</p>' + e8 + ctl("e8"))

# ---------- 9–11 Listening 2 ----------
H1 = ["What can I", "Can you remind me –", "Why don’t you tell me", "You’re a recent graduate,", "And you’re single –", "Why not try asking yourself"]
H2 = ["help you with today?", "what was your problem?", "about the two jobs?", "right?", "no kids?", "which is more important: money or excitement?"]
ANS = ["We spoke a few weeks ago … and I still have a problem.", "My professional networking profile – it wasn’t working.",
       "One looks very interesting, but not very well paid. The other is probably a bit boring, but the money is good.",
       "Yep, that’s me.", "Yes, that’s right.", "That’s the problem, Jenny – I really can’t decide!"]
m10 = ""; o2 = list(H2); R.shuffle(o2)
for i, a in enumerate(H1):
    k = "m10_%d" % (i + 1); K[k] = [H2[i]]
    m10 += '<div class="row">%d %s %s%s</div>' % (i + 1, a, sel(k, o2, 330), fb(k))
a10 = ""; o3 = list(ANS); R.shuffle(o3)
for i in range(6):
    k = "a10_%d" % (i + 1); K[k] = [ANS[i]]
    a10 += '<div class="row">%d <i>%s %s</i><br>%s%s</div>' % (i + 1, H1[i], H2[i], sel(k, o3, 520), fb(k))
s5 = ('<div class="bsec">Listening <span class="sub">Tech Careers Live · part 2</span></div>' +
      '<p class="ins">' + X(9) + 'Listen to the second programme. Answer the questions.</p>' + audio("1-02.mp3", "1.02 · Dan calls again") +
      '<div class="row">1 Was Jenny’s advice in the first programme useful or not? How do we know?</div>' + ta("q9_1", "", 50) +
      '<div class="row">2 What problem does Dan have now?</div>' + ta("q9_2", "", 50) +
      mbtn("m9", "1 Yes – he changed his profile, recruiters started writing to him, he had four interviews and got two job offers.<br>2 He can’t decide between two job offers: an exciting but badly paid AI start-up and a boring but well-paid bank.", "Check your answers") +
      '<p class="ins" style="margin-top:22px">' + X(10, "A") + 'Match the halves of the host’s questions. Then listen again and check.</p>' + m10 + ctl("m10") +
      '<p class="ins" style="margin-top:22px">' + X(10, "B") + 'Match Dan’s answers with questions 1–6 in Exercise 10A. Listen again and check.</p>' + a10 + ctl("a10") +
      '<p class="ins" style="margin-top:22px">' + X(11, "A") + 'At the end, Jenny says <i>Let me ask you a few more questions.</i> Think of 3–5 more questions she might ask Dan.</p>' +
      ta("q11", "1 What do you want to be doing in five years?\n2 …", 90) +
      '<p class="ins" style="margin-top:22px">' + X(11, "B") + 'Act out a continuation of the dialogue with your teacher: you are Jenny, your teacher is Dan. Then swap. Use the phrases from Exercise 7.</p>' +
      script(S102, "1.02"))

# ---------- 12–13 Speaking ----------
PROF = ('<b>Olena Koval · QA Engineer</b><br><i>“Hard-working and detail-oriented QA engineer with 3 years of experience. Team player with good communication skills. '
        'Passionate about quality. Looking for new opportunities.”</i><br><b>Skills:</b> testing, Jira, SQL<br>'
        '<span class="hint">What Olena didn’t write: she automated 300 regression tests and cut release testing from 2 days to 4 hours · she runs a monthly QA meetup in Lviv (40 people) · '
        'at weekends she teaches teenagers the basics of coding.</span>')
s6 = ('<div class="bsec">Speaking <span class="sub">Advising how to improve an online profile</span></div>' +
      '<p class="ins">' + X(12) + 'Read the online profile and the other information. With your teacher, give advice to Olena so she can improve it.</p>' +
      card(PROF, "#fffaf4", "#e8894a") + ta("sp12", "Why don’t you …\nHow about …\nYou ought to …\nYou could …", 100) +
      '<p class="ins" style="margin-top:22px">' + X(13, "A") + 'Roleplay: help a friend set up a profile on a professional networking website.</p>' +
      card('<b>Student A</b> – you are a backend developer with 6 years of experience. You want to work for an international company, but your LinkedIn has only job titles and a list of technologies. Ask your friend for advice and answer his/her questions with real examples.', "#f4f6ff", "#5b5fc7") +
      card('<b>Student B</b> – you know a lot about tech recruiting. Ask your friend questions (<i>What projects…? What results…? What do you do outside work?</i>) and give advice: <i>Why don’t you…? How about…? You ought to…</i>', "#fff8d6", "#e0a100") +
      '<p class="ins" style="margin-top:22px">' + X(13, "B") + 'When you have finished, change roles and do the roleplay one more time. This time Student A is <b>you</b> – with your real profile.</p>' +
      ta("sp13", "Advice I got for my own profile: …", 70))

# ---------- ★ Advanced ----------
s7 = ('<div class="bsec">★ Advanced option <span class="sub">Softer advice</span></div>' +
      card('Direct advice (<i>You should…</i>) can sound too strong, especially to a colleague or a manager. Softer phrases:<br>'
           '<i>If I were you, I’d …</i> · <i>It might be worth + -ing …</i> · <i>Have you thought about + -ing …?</i> · <i>Maybe you could …</i> · <i>One option is to …</i>'
           '<details style="margin-top:8px"><summary style="cursor:pointer;color:#2a5fb0;font-weight:600">🇺🇦 Пояснення українською</summary>Пряма порада (You should…) може звучати занадто різко – особливо колезі чи керівнику. М’якші варіанти: «На твоєму місці я б…», «Можливо, варто…», «Ти не думав про…?», «Може, ти міг би…».</details>', "#fffaf0", "#e0a100") +
      '<p class="ins" style="margin-top:14px">' + X("★", "A") + 'Make this advice softer.</p>' +
      "".join('<div class="row">%d <i>%s</i></div>%s' % (i + 1, s, ta("sx_%d" % (i + 1), "", 40)) for i, s in enumerate([
          "You should delete your About section.", "Take the job at the start-up.", "You ought to ask for more money.", "Post a video about your project."])) +
      '<p class="ins" style="margin-top:22px">' + X("★", "B") + 'You are Jenny. What would you advise Dan about the two job offers – and why? Write 4–6 sentences with soft advice.</p>' +
      ta("sx_dan", "If I were you, I’d …, because …", 100))


# ---------- WHY: rule explanations shown after Check (never the answer itself) ----------
_ING = "After <b>How about / What about / Why not try</b> we always use <b>verb + -ing</b>. · Після How about / What about / Why not try завжди дієслово з <b>-ing</b>."
_BARE = "After <b>Why don’t you / Why not / should / could</b> we use the <b>verb without to</b>. · Після цих слів дієслово <b>без to</b>."
_OUGHT = "<b>ought</b> is the only one that needs <b>to</b>: ought + to + verb. · Тільки ought вимагає <b>to</b>."
WHY = {
 "rc_1": "<b>interested</b> always goes with the same preposition – like ‘зацікавлений <i>чимось</i>’. Which one?",
 "rc_2": "<b>enjoy</b> is a verb from the -ing group (like like, love, finish). · Після enjoy – дієслово з -ing.",
 "rc_3": "<b>decide</b> is a ‘future plan’ verb – it takes <b>to + verb</b> (like want, plan, hope).",
 "rc_4": "<b>team</b> is countable and we say it for the first time, ‘one of many’ → a/an. · Злічуване, вперше згадуємо.",
 "rc_5": "<b>Right now</b> = it is happening at this moment → Present Continuous (am/is/are + -ing).",
 "rc_6": "<b>usually</b> = a habit, a routine → Present Simple. · Звичка, регулярна дія.",
 "wf3_1": "Before <b>-ity</b> the stress jumps to the syllable <u>just before</u> the suffix. · Наголос на склад перед -ity.",
 "wf3_2": "Before <b>-ity</b> the stress jumps to the syllable <u>just before</u> the suffix.",
 "wf3_3": "Before <b>-tion</b> the stress is on the syllable <u>just before</u> it. · Наголос на склад перед -tion.",
 "wf3_4": "Before <b>-ity</b> the stress jumps to the syllable <u>just before</u> the suffix.",
 "g7_1": "The verb after the gap ends in <b>-ing</b>, and you need a question with ‘try’. · Після пропуску дієслово з -ing.",
 "g7_2": "The verb after the gap is in the base form (take) and it’s a question starting with ‘Why…’. · Питання, далі дієслово без to.",
 "g7_3": "Look at the word right after the gap: <b>about</b> + -ing. Which question word makes a suggestion with ‘about’?",
 "g7_4": "Strong, direct advice: ‘you really must, it’s a good idea’. · Сильна порада.",
 "g7_5": "Softer advice: ‘one possible option’. · М’якша порада, один із варіантів.",
 "g7_6": "Look at the word after the gap: <b>to</b>. Only one modal needs to. · Після пропуску стоїть to.",
}
for i in range(len(G7B)): WHY["g7b_%d" % (i + 1)] = _ING + "<br>" + _BARE + "<br>" + _OUGHT
for i, (t, a, o) in enumerate(C7):
    WHY["c7_%d" % (i + 1)] = _ING if t.startswith(("How about", "What about", "Why not try")) else (_OUGHT if t.startswith("You ought") else _BARE)
E8W = [_BARE + " Negative: shouldn’t + verb.", "<b>Why don’t you</b> + verb without -ing (try). · Після Why don’t you – дієслово без -ing.",
       "This is advice, not a question → word order: <b>subject + should + verb</b>. · Це не питання: спочатку ‘You’.", _ING, "<b>Why not</b> + verb without to. · Після Why not – без to.",
       "<b>could</b> + verb without -ing and without to.", _ING, _OUGHT]
for i, w in enumerate(E8W): WHY["e8_%d" % (i + 1)] = w
WFN = {"flexibility": "-ible → -ibility", "adaptability": "-able → -ability", "confidence": "-ent → -ence", "motivation": "-ated → -ation",
       "resourcefulness": "-ful → + -ness", "ambition": "-ious → -ion", "enthusiasm": "-iastic → -iasm", "honesty": "honest + -y (just learn it)"}
for i, (a, n) in enumerate(NOUN): WHY["wf1_%d" % (i + 1)] = "Pattern: <b>%s</b>. Look at the ending of the adjective. · Подивись на закінчення прикметника." % WFN[n]
WFP = ["in- (like independent → not dependent)", "un- (the most common one, like unmotivated)", "dis- (like disagree, dislike)", "ir- before r (like irregular)", "dis- (like disagree, dislike)", "im- before p / m (like impossible)"]
for i, x in enumerate(WFP): WHY["wf2_%d" % (i + 1)] = "Prefix rule: <b>%s</b>. · Правило префікса." % x

VOC = [("Careers advice", ["give advice", "make a suggestion", "follow someone’s advice", "career advice", "a recent graduate", "a job offer"]),
       ("Online profile", ["an online profile", "a professional networking site", "make contacts", "stand out", "over-used adjectives", "show, don’t tell", "a side project"]),
       ("Two offers", ["well paid", "stable", "a start-up", "excitement", "can’t decide"]),
       ("Grammar", ["How about + -ing", "Why don’t you + verb", "Why not try + -ing", "should / could + verb", "ought to + verb", "Let’s not + verb"])]
SK = {"t5": "listening", "m10": "listening", "a10": "listening", "g7": "grammar:Advice and suggestions", "g7b": "grammar:Advice and suggestions",
      "c7": "grammar:Advice and suggestions", "e8": "grammar:Advice and suggestions"}
html = tagged(SK)("1.2", "Careers advice", "LESSON", "Learners can use a range of phrases for giving advice and making suggestions.",
                  "BP B1 1.2 Careers advice · Lesson", CODE,
                  [("Warm-up", s0), ("1–2", s1), ("Video", sv), ("3–6", s2), ("7", s3), ("8", s4), ("9–11", s5), ("12–13", s6), ("Advanced", s7)], K, VOC)
import json
html = html.replace("</body>", "<script>window.WHY=%s</script></body>" % json.dumps(WHY, ensure_ascii=False), 1)
open(os.path.join(OUTDIR, "lesson.html"), "w").write(html)
print("ok", OUTDIR)
