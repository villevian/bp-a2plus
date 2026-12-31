# -*- coding: utf-8 -*-
"""Taras · lesson Thu 31.12 (unit 2.2, Vale 28.12: future forms as grammar, built on the hw-future podcast).
Podcast audio = ../../2-1/all/audio/hw-future.mp3 (AI Studio). Energy words from 2.2 come back in the predictions.
Usage: python3 build_taras_2-2_future_31.py OUT_DIR STUDENT_CODE  -> OUT_DIR/lesson-31.html"""
import sys, os
from u2_kit import *
from bp_page import sel
O = sys.argv[1]; C = sys.argv[2] if len(sys.argv) > 2 else ""; os.makedirs(O, exist_ok=True)
K = Kit()
def rule(h): return '<details class="rule"><summary>📘 Відкрий, подивись правило</summary><div class="rb">%s</div></details>' % h

TODAY = ('<div class="route">🎯 <b>Today:</b> you talk about the future like a team lead. English has no future form of the verb, so we split the future into <b>♥ predictions</b> (what you think will happen) and <b>● plans</b> (what you decide), and choose the form for each. '
         '<b>Why:</b> plans for January, predictions for the industry, risks in a project: every planning meeting needs this. We start from the podcast in your homework.</div>')

# ---------- 1 warm-up ----------
s1 = (TODAY + bsec("Warm-up", "your homework")
      + ins("1", "Answer the questions. Give a reason each time.")
      + '<div class="row"><span class="w">1</span>What are you doing tonight?</div>'
      + '<div class="row"><span class="w">2</span>Which of Brian’s predictions do you believe most? Which one don’t you believe?</div>'
      + '<div class="row"><span class="w">3</span>What do you think will change in your job next year?</div>'
      + ta("w1", "Key words for my answers …", 60))

# ---------- 2 listen ----------
NOA = '<div class="noa" style="display:none;color:#a24c17;margin-top:6px">⏳ The recording will be here soon.</div>'
AUD = ('<div class="am"><b>🔊 Podcast · “Next Year in Tech”</b> <span class="hint">about 3 minutes · Jessica Moore and Brian Walker · the same recording as in your homework</span>'
       '<audio controls preload="none" src="../../2-1/all/audio/hw-future.mp3?v=2"></audio>' + NOA + '</div>')
T2 = [("Brian thinks defence tech will stop growing next year.", ["True", "False"], 1, "He says ‘I think it will, yes’: it will keep growing."),
      ("Two new joint ventures are opening in the spring.", ["True", "False"], 0, "‘two new joint ventures are opening in Poland and Denmark in the spring’."),
      ("Brian expects billions of dollars of private money.", ["True", "False"], 1, "‘Not billions, but much more than this year.’"),
      ("For Brian, the main risk is people: not enough engineers.", ["True", "False"], 0, "‘That’s the main risk. If companies can’t hire developers …’"),
      ("Brian thinks outsourcing will disappear.", ["True", "False"], 1, "‘Outsourcing won’t disappear, but it’s likely to get smaller.’")]
s2 = (bsec("Listen", "the podcast again") + AUD
      + ins("2", "Listen once without stopping. True or false?") + mcq(K, "t2", T2, "listening")
      + ins("2", "Jessica and Brian also use <b>phrases from our lesson on 17.12</b>. Match each phrase with its meaning. Then say the sentence from the podcast with it.", "B")
      + letters(K, "vp", [("in the midst of", "a", "Brian: Ukraine is … the war."),
                          ("ease your way into", "b", "European partners start with a small test order."),
                          ("dive straight in", "c", "Jessica starts with the big question at once."),
                          ("come up with", "d", "Teams that … new ideas fast."),
                          ("stick to", "e", "… a plan."),
                          ("look up to", "f", "Young engineers … founders like that."),
                          ("get the hang of", "g", "A developer can … drone software in a few months."),
                          ("touch base", "h", "Can we … again in the summer?"),
                          ("follow up with", "i", "… me in June."),
                          ("get back to", "j", "I’ll … you with fresh numbers.")],
                [("a", "in the middle of a crisis or a change"), ("b", "start slowly"), ("c", "start fast"), ("d", "think of an idea"), ("e", "keep following"),
                 ("f", "admire a person"), ("g", "learn to do it well"), ("h", "have a short check-in"), ("i", "contact someone again about the same thing"), ("j", "reply later")], "vocabulary"))

# ---------- 3 notice the forms ----------
FORMS = ["will", "won’t", "going to", "Present Continuous", "might", "likely to"]
USES = ["♥ prediction: my opinion", "♥ prediction: evidence now", "● plan: decided before", "● plan: arrangement (date, people)", "♥ prediction: not sure", "♥ prediction: probably"]
N = [("Will it keep growing? — I think it <b>will</b>, yes. (= it will keep growing)", "will", "♥ prediction: my opinion"),
     ("Two new joint ventures <b>are opening</b> in Poland and Denmark in the spring.", "Present Continuous", "● plan: arrangement (date, people)"),
     ("Look at the numbers: that’s <b>going to</b> change.", "going to", "♥ prediction: evidence now"),
     ("I think more private money <b>will come in</b> next year.", "will", "♥ prediction: my opinion"),
     ("If companies can’t hire developers, they <b>won’t grow</b>.", "won’t", "♥ prediction: my opinion"),
     ("Many IT companies <b>might move</b> part of their teams into defence projects.", "might", "♥ prediction: not sure"),
     ("Outsourcing <b>is likely to get</b> smaller.", "likely to", "♥ prediction: probably"),
     ("Ukrainian tech <b>is going to become</b> a global player.", "going to", "♥ prediction: evidence now")]
r = ""
for i, (t, f, u) in enumerate(N, 1):
    K.add("nf_%d" % i, f, "Look at the verb in bold."); K.add("nu_%d" % i, u, "Why does Brian choose this form? First: is it a ♥ prediction or a ● plan? Then: opinion, evidence, not sure, decided before or in the calendar?")
    r += '<div class="row"><span class="w">%d</span>%s<br>%s %s%s%s</div>' % (i, t, sel("nf_%d" % i, FORMS, 170), sel("nu_%d" % i, USES, 230), fb("nf_%d" % i), fb("nu_%d" % i))
K.SK["nf"] = "grammar:Future forms"; K.SK["nu"] = "grammar:Future forms"
s3 = (bsec("Notice", "the future in the podcast")
      + ins("3", "These sentences are from the podcast. For each one, choose the <b>form</b> and <b>why</b>: is it a <b>♥ prediction</b> or a <b>● plan</b>?")
      + r + ctl("nf", extra='<button class="btn l" onclick="chkSet(\'nu\')">Check “why”</button>'))

# ---------- 4 rules ----------
RULES = ('<div class="ry" style="margin-bottom:10px">🔑 English has <b>no future form of the verb</b> (no “future tense” ending, like in Ukrainian). We split the future into two groups: <b>♥ Predictions</b> – what we think will happen, and <b>● Plans</b> – what we decide. First choose the group, then the form.</div>'
         '<div class="rules">'
         '<div class="rh"><b>♥ PREDICTIONS</b> – what will happen<ul>'
         '<li><b>will / won’t</b> + verb: my opinion, no evidence (I think, I’m sure, probably): <i>I think more private money will come in.</i></li>'
         '<li><b>am / is / are going to</b> + verb: I see evidence now: <i>Look at the numbers: that’s going to change.</i></li>'
         '<li><b>might</b> + verb: perhaps, I’m not sure: <i>Many IT companies might move part of their teams.</i> (no <i>to</i>, no <i>-s</i>)</li>'
         '<li><b>am / is / are likely to</b> + verb: it will probably happen: <i>Outsourcing is likely to get smaller.</i> Negative: <i>is unlikely to</i>.</li></ul></div>'
         '<div class="ry"><b>● PLANS</b> – what we decide<ul>'
         '<li><b>will</b> + verb: a decision now, an offer, a promise: <i>I’ll get back to you.</i></li>'
         '<li><b>am / is / are going to</b> + verb: decided before: <i>We’re going to hire two developers.</i></li>'
         '<li><b>Present Continuous</b>: an arrangement – time, place, other people, in the calendar: <i>Two joint ventures are opening in the spring.</i></li>'
         '<li><b>Present Simple</b>: a timetable (<i>The train leaves at 6.</i>) and after <i>when, as soon as, until, if</i>: <i>I’ll call you when I arrive.</i></li></ul></div></div>')
RUA = rule('<p>🇺🇦 В англійській немає окремої форми майбутнього часу. Спочатку питаємо себе: це <b>♥ прогноз</b> (що станеться) чи <b>● план</b> (що ми вирішили)?</p>'
           '<p>♥ <b>Прогноз:</b> <b>will</b> — моя думка, доказів немає (I think…); <b>going to</b> — бачу ознаки прямо зараз; <b>might</b> — можливо, не впевнений; <b>is likely to</b> — найімовірніше станеться.</p>'
           '<p>● <b>План:</b> <b>will</b> — вирішую зараз (пропозиція, обіцянка); <b>going to</b> — вирішив раніше; <b>Present Continuous</b> — домовленість з часом і людьми; <b>Present Simple</b> — розклад і після when / until / as soon as / if.</p>'
           '<p>🇬🇧 Don’t say <i>will to</i>, <i>might grows</i> or <i>We going to</i> — you need <b>am / is / are</b> with going to. Don’t say <i>when I will arrive</i> — say <i>when I arrive</i>.</p>')
P4 = [("It’s 6 p.m. on New Year’s Eve. — “What … tonight?”", ["are you doing", "will you do"], 0, "● Plan, already arranged for tonight → Present Continuous."),
      ("The phone is ringing. — “OK, I … it!”", ["’ll answer", "’m going to answer"], 0, "● Plan: a decision at the moment of speaking → will."),
      ("We decided last week: we … a new tester in January.", ["will hire", "are going to hire"], 1, "● Plan decided before → going to."),
      ("I’m not sure. The release … slip to February.", ["might", "is going to"], 0, "♥ Prediction, not sure → might."),
      ("The client signed the contract, so the team … grow.", ["is likely to", "might not"], 0, "♥ Prediction with evidence now (the contract) → is likely to = probably."),
      ("I … the CTO at 10 tomorrow. It’s in my calendar.", ["’m meeting", "might meet"], 0, "● Plan: an arrangement in the calendar → Present Continuous.")]
s4 = (bsec("Rules", "predictions and plans") + RULES + RUA
      + ins("4", "Choose the better option. Say <b>why</b> aloud.") + mcq(K, "p4", P4, "grammar:Future forms"))

# ---------- 5 practice: energy & AI ----------
W = "Look at the clue: opinion, evidence, plan, calendar, not sure, or probably?"
G5 = [("I’m sure data centres", "need", "even more electricity next year.", ["will need"], "I’m sure → will + verb."),
      ("Look at these numbers: our electricity bill", "be", "huge in January.", ["is going to be"], "Evidence now → going to."),
      ("Microsoft and Constellation", "restart", "the reactor – the deal is signed.", ["are going to restart"], "A decided plan → going to."),
      ("Our team", "move", "to the new office on 15 January. The date is fixed.", ["is moving", "'s moving"], "A date in the calendar → Present Continuous."),
      ("Power cuts", "might / happen", "again this winter.", ["might happen"], "Not sure → might + verb."),
      ("Solar panels", "be likely / get", "cheaper.", ["are likely to get"], "Probably → are likely TO + verb."),
      ("I don’t think AI", "use", "less energy soon.", ["will use"], "I don’t think + will."),
      ("Without a backup generator, the servers", "not / work", "during an outage.", ["won't work", "will not work"], "A clear result → won’t.")]
s5 = (bsec("Practice", "energy and AI")
      + ins("5", "Do you remember the energy words? Put the verb in the right future form.")
      + topic(K, "e5", "Future forms · energy", "Choose by the clue: <b>I’m sure</b> → will · <b>look at</b> → going to · <b>the date is fixed</b> → Present Continuous · <b>not sure</b> → might · <b>probably</b> → likely to.",
              "AI <b>will change</b> (change) every product.", [(a, b, c, d, e) for a, b, c, d, e in G5]))

# ---------- 6 speak ----------
CARDS = ["<b>Data centres in 2030</b><small>Will they use more or less electricity? How sure are you?</small>",
         "<b>Power cuts in Ukraine next winter</b><small>will / might / is likely to … Why?</small>",
         "<b>Solar panels on every roof</b><small>Will it happen in your city? When?</small>",
         "<b>AI agents in your team</b><small>What will they do next year? What won’t they do?</small>",
         "<b>Remote work</b><small>Is your company going to change the rules? Any evidence?</small>",
         "<b>Ukrainian drones abroad</b><small>Are they likely to become a big export? Why?</small>",
         "<b>Your English</b><small>What are you going to do in January? What might stop you?</small>",
         "<b>Salaries in IT</b><small>Are they going to rise or fall? What do you see now?</small>"]
s6 = (bsec("Speak", "predictions and plans")
      + ins("6", "<b>Predict.</b> Take a card. Speak for one minute. Use at least three different forms: <i>will · going to · might · is likely to</i>. Say how sure you are.", "A")
      + deck(K, "d6", "🎲 Predict the future", "Press “New card”, then the timer.", CARDS, 60)
      + ins("6", "<b>Final task · January planning call.</b> You are a team lead. Tell your manager (your teacher) about January in two minutes: "
            "two <b>arrangements</b> with dates (Present Continuous), two <b>decided plans</b> (going to), one <b>prediction</b> (will) and one <b>risk</b> (might). "
            "Your manager will ask questions.", "B")
      + ta("f6", "Arrangements: … / Plans: … / Prediction: … / Risk: …", 70))

VOC = [("Future forms", ["will / won’t", "will probably", "be going to", "am / is / are + -ing (arrangement)", "might / may", "be likely to", "be unlikely to"]),
       ("From the podcast", ["to keep growing", "to scale up", "a joint venture", "the main risk", "a global player"]), ("Back from 17.12", ["in the midst of", "ease your way into", "dive straight in", "come up with", "stick to", "look up to", "get the hang of", "touch base", "follow up with", "get back to", "reach out to"]),
       ("Energy (2.2)", ["a data centre", "an electricity bill", "a power cut / an outage", "backup power", "solar panels", "a reliable supply", "demand (for)"])]
CSS2 = '<style>.rule{border:1.5px solid #f0d692;background:#fff9e8;border-radius:10px;padding:6px 14px;margin:12px 0}.rule summary{cursor:pointer;font-weight:600;color:#8a5a00}.rb{padding:6px 0}</style>'
build(O + "/lesson-31.html", "2.2", "The future: predictions and plans", "LESSON · Thu 31.12",
      "You can talk about predictions, plans and arrangements and choose the right future form.",
      "BP B1 2.2 · Lesson · The future (31.12)", C,
      [("1 Warm-up", s1), ("2 Listen", s2), ("3 Notice", s3), ("4 Rules", s4), ("5 Practice", s5), ("6 Speak", s6)], K, VOC)
p = O + "/lesson-31.html"; h = open(p, encoding="utf-8").read(); open(p, "w", encoding="utf-8").write(h.replace("</head>", CSS2 + "</head>", 1))
