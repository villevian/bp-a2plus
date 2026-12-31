# -*- coding: utf-8 -*-
"""Taras · holiday homework after 31.12 (unit 2.2, future: predictions vs plans), for the week with no lessons.
Vale's framing: English has no future form of the verb; split the future into PREDICTIONS and PLANS, then the forms.
Reuses the podcast audio (2-1/all/audio/hw-future.mp3). Not the same tasks as lesson-31 or hw-future.
Usage: python3 build_taras_hw_holiday.py OUT_DIR STUDENT_CODE"""
import sys, os
from u2_kit import *
from bp_page import sel
O = sys.argv[1]; C = sys.argv[2] if len(sys.argv) > 2 else ""; os.makedirs(O, exist_ok=True)
K = Kit()
G2 = ["♥ prediction", "● plan"]

def rule(h):
    return '<details class="rule"><summary>📘 Відкрий, подивись правило</summary><div class="rb">%s</div></details>' % h

ROUTE = ('<div class="route"><b>Holiday homework</b> (no lessons next week · about 60 minutes, in two or three parts is fine)<ol>'
         '<li><b>Two groups:</b> is it a prediction or a plan? (Part 1)</li>'
         '<li><b>The podcast again:</b> this time listen for the plans and promises too (Part 2)</li>'
         '<li><b>Match</b> the situation and the best answer (Part 3)</li>'
         '<li><b>January:</b> the right form, and <i>when / until / as soon as</i> (Part 4)</li>'
         '<li><b>Your mini-dialogues</b> with words from the box (Part 5)</li>'
         '<li><b>Slack:</b> your plans for January (Part 6) · <b>Voice message</b> (Part 7) · <b>Harry Potter</b> (Part 8)</li></ol>'
         'Press <b>Check</b>: a red field gives you a hint, not the answer. Your mistakes from today’s lesson will be in today’s feedback.</div>')

RULE_MAIN = rule(
    '<p>🔑 <b>English has no future form of the verb.</b> In Ukrainian we change the verb: <i>зроблю, буду робити</i>. In English we don’t. '
    'So first we ask: is it a <b>♥ prediction</b> (what will happen) or a <b>● plan</b> (what we decide)? Then we choose the form.</p>'
    '<p><b>♥ PREDICTIONS</b><br>• <b>will</b> + verb: my opinion, no evidence (<i>I think, I’m sure, probably</i>): <i>I think AI will change testing.</i><br>'
    '• <b>going to</b> + verb: I see evidence now: <i>Look at the numbers: that’s going to change.</i><br>'
    '• <b>might</b> + verb: perhaps, I’m not sure: <i>Some clients might leave.</i><br>'
    '• <b>be likely to</b> + verb: it will probably happen: <i>Outsourcing is likely to get smaller.</i></p>'
    '<p><b>● PLANS</b><br>• <b>will</b> + verb: I decide now, an offer, a promise: <i>I’ll get back to you.</i><br>'
    '• <b>going to</b> + verb: I decided before: <i>We’re going to hire two developers.</i><br>'
    '• <b>Present Continuous</b>: an arrangement with a time, a place, other people: <i>I’m meeting the CTO on Monday.</i><br>'
    '• <b>Present Simple</b>: a timetable (<i>The train leaves at 6.</i>) and after <i>when, as soon as, until, before, after, if</i>: <i>I’ll call you when I arrive.</i></p>'
    '<p>🇺🇦 В англійській немає окремої форми майбутнього часу. Спочатку питаємо: це <b>♥ прогноз</b> (що станеться) чи <b>● план</b> (що ми вирішили)? '
    'Прогноз: <b>will</b> — моя думка; <b>going to</b> — бачу ознаки зараз; <b>might</b> — можливо; <b>be likely to</b> — найімовірніше. '
    'План: <b>will</b> — вирішую зараз, обіцяю; <b>going to</b> — вирішив раніше; <b>Present Continuous</b> — домовленість (час, люди); <b>Present Simple</b> — розклад і після when / until / as soon as / if.</p>'
    '<p>🇬🇧 Not <i>we going to</i> → <b>we’re going to</b>. Not <i>might grows</i> → <b>might grow</b>. Not <i>when I will arrive</i> → <b>when I arrive</b>.</p>')

# ---------- Part 1 · two groups ----------
P1 = [("I think prices will go up in January.", "♥ prediction", "‘I think’ = my opinion about what will happen."),
      ("I’m flying to Lviv on the 3rd. I’ve got the tickets.", "● plan", "Tickets, a date: an arrangement = a plan."),
      ("Look at the sky! It’s going to snow.", "♥ prediction", "Evidence now (the sky) → a prediction."),
      ("We’re going to update our roadmap next week. We decided yesterday.", "● plan", "Decided before → a plan."),
      ("The laptop is very old. It might stop working soon.", "♥ prediction", "Perhaps, not sure → a prediction."),
      ("“It’s cold in here.” “I’ll close the window.”", "● plan", "A decision now, an offer → a plan."),
      ("Remote work is likely to stay in IT.", "♥ prediction", "It will probably happen → a prediction."),
      ("Our sprint starts on Monday at 10.", "● plan", "A timetable, like in the calendar → a plan (Present Simple).")]
r = ""
for i, (t, a, y) in enumerate(P1, 1):
    k = "sg_%d" % i; K.add(k, a, y)
    r += '<div class="row"><span class="w">%d</span>%s<br>%s%s</div>' % (i, t, sel(k, G2, 170), fb(k))
K.SK["sg"] = "grammar:Future forms"
h1 = (ROUTE + bsec("Part 1 · Two groups", "prediction or plan?") + RULE_MAIN
      + ins("1", "Read each sentence. Is it a <b>♥ prediction</b> (what will happen) or a <b>● plan</b> (what someone decides)?")
      + r + ctl("sg"))

# ---------- Part 2 · the podcast: plans and predictions ----------
AUD = ('<div class="lp"><b>🔊 Podcast · “Next Year in Tech”</b> <span class="hint">the same recording as before · pause it while you write</span>'
       '<audio controls preload="none" src="../../2-1/all/audio/hw-future.mp3?v=2"></audio></div>')
L2 = [("Brian: I <b>{}</b> to keep it brief and keep it realistic.", ["'ll try", "’ll try", "will try"], "try", "● plan",
       "He decides now, a promise → ’ll try. A plan, not a prediction."),
      ("Brian: Next year I expect them <b>{}</b> production.", ["to scale up"], "scale up", "♥ prediction",
       "I expect + someone + to + verb: his prediction."),
      ("Brian: Next year AI <b>{}</b> inside almost every new product.", ["will probably be"], "probably / be", "♥ prediction",
       "will + probably + verb: his opinion."),
      ("Brian: The winners <b>{}</b> companies with their own product.", ["will be"], "be", "♥ prediction",
       "His opinion about the future → will be."),
      ("Brian: Follow up with me in June, and I <b>{}</b> to you with fresh numbers.", ["'ll get back", "’ll get back", "will get back"], "get back", "● plan",
       "A promise to Jessica → ’ll get back. A plan."),
      ("Brian: Outsourcing <b>{}</b>, but it’s likely to get smaller.", ["won't disappear", "won’t disappear", "will not disappear"], "not / disappear", "♥ prediction",
       "His opinion → won’t + verb.")]
r = ""
for i, (t, a, v, g, y) in enumerate(L2, 1):
    k = "lp_%d" % i; kg = "lg_%d" % i
    K.add(k, a, y); K.add(kg, g, y)
    r += '<div class="row"><span class="w">%d</span>%s<br>%s%s</div>' % (i, t.replace("<b>{}</b>", inp(k, 170, "(%s)" % v)), sel(kg, G2, 170), fb(k) + fb(kg))
K.SK["lp"] = "listening"; K.SK["lg"] = "grammar:Future forms"
h2 = (bsec("Part 2 · The podcast again", "plans and promises too") + AUD
      + ins("2", "In the lesson we looked at Brian’s <b>predictions</b>. But he also makes <b>promises</b>. Listen and write the missing words. Then choose: ♥ prediction or ● plan?")
      + r + ctl("lp", extra='<button class="btn l" onclick="chkSet(\'lg\')">Check the groups</button>'))

# ---------- Part 3 · match ----------
L3 = [("Your colleague: “I can’t open the report.”", "c", "A decision now, an offer → I’ll …"),
      ("Your manager: “Any plans for the long weekend?”", "e", "Decided before → I’m going to …"),
      ("The CTO: “Can we talk on Tuesday?”", "a", "It’s already in the calendar → Present Continuous."),
      ("A friend: “Do you think the dollar will go up?”", "f", "Not sure → might."),
      ("A client: “When will you send the invoice?”", "b", "when / as soon as + Present Simple (not ‘will’)."),
      ("Your team lead: “Look at the bug list!”", "d", "Evidence now → going to (a prediction).")]
R3 = [("a", "Sorry, I’m meeting the investors on Tuesday. Wednesday?"),
      ("b", "As soon as I get the numbers from accounting."),
      ("c", "Wait, I’ll send you the link."),
      ("d", "Oh no. This release is going to be late."),
      ("e", "Yes, we’re going to visit my parents."),
      ("f", "Maybe. It might go up a little, but I’m not sure.")]
h3 = (bsec("Part 3 · Match", "what would you say?")
      + ins("3", "Match each line with the best answer (a–f). Then say the answer aloud, like in a real chat.")
      + letters(K, "mt", L3, R3, "grammar:Future forms"))

# ---------- Part 4 · January ----------
J = topic(K, "jn", "January · plans",
          "● Plans: decided before → <b>going to</b>; in the calendar → <b>am / is / are + -ing</b>; decide now → <b>’ll</b>. After <b>when, as soon as, until, before</b> → Present Simple.",
          "On the 5th I <b>’m having</b> (have) a call with the new client. It’s in my calendar.",
          [("We decided in December: we", "move", "our tests to the new framework in January.", ["are going to move", "’re going to move", "'re going to move"], "Decided before → are going to + verb."),
           ("I’ll send you the plan as soon as I", "come back", "from the holidays.", ["come back"], "After ‘as soon as’ → Present Simple, not ‘will come back’."),
           ("Our team", "meet", "the designers on Thursday at 11. The invite is sent.", ["is meeting", "’s meeting", "'s meeting"], "An arrangement with a time and people → is meeting."),
           ("We can’t start the release until the client", "sign", "the contract.", ["signs"], "After ‘until’ → Present Simple: signs (he/she/it + -s)."),
           ("“The demo doesn’t work!” “Don’t worry, I", "fix", "it now.”", ["’ll fix", "'ll fix", "will fix"], "A decision at the moment of speaking → ’ll fix."),
           ("Before we", "hire", "a new tester, we’re going to update the job description.", ["hire"], "After ‘before’ → Present Simple.")])
P = topic(K, "pr", "Next year · predictions",
          "♥ Predictions: opinion → <b>will</b>; evidence now → <b>going to</b>; perhaps → <b>might</b>; probably → <b>be likely to</b>.",
          "I’m sure our product <b>will grow</b> (grow) next year.",
          [("Three clients asked for a demo this week. Sales", "go up", "in January.", ["are going to go up", "’re going to go up", "'re going to go up"], "Evidence now (three clients) → are going to."),
           ("I’m not sure, but the release", "slip", "to February.", ["might slip"], "Perhaps → might + verb (no -s)."),
           ("AI agents", "probably / take", "over simple testing.", ["will probably take"], "will + probably + verb."),
           ("Salaries in defence tech", "likely / rise", "next year.", ["are likely to rise", "’re likely to rise", "'re likely to rise"], "be likely to + verb: are likely to rise.")])
h4 = (bsec("Part 4 · January and next year", "one group at a time")
      + ins("4", "<b>● Plans.</b> Write the verb in the right form.", "A") + J
      + ins("4", "<b>♥ Predictions.</b> Write the verb in the right form.", "B") + P)

# ---------- Part 5 · mini-dialogues ----------
BOX = " · ".join(["I’m going to …", "I’m meeting …", "I’ll …", "I think … will …", "might", "is likely to", "as soon as / when + Present Simple",
                  "touch base", "get back to you", "follow up", "dive straight in", "ease into", "stick to the plan", "come up with"])
DLG = '<div class="card" style="background:#f4f6ff;border:1px solid #d9dbf3;border-radius:12px;padding:10px 14px;font-weight:500">%s</div>' % BOX
h5 = (bsec("Part 5 · Your mini-dialogues", "write them yourself")
      + ins("5", "Write <b>three</b> short dialogues (4–6 lines each). Use words from the box. In each dialogue use <b>one prediction</b> and <b>one plan</b>.")
      + DLG
      + open_("<b>Dialogue 1 · After the holidays.</b> You and a colleague on the first day back: what are you going to do first? What do you think the new year will bring?", "dl1",
              "<i>Model:</i> A: Happy New Year! So, what’s first? – B: I’m going to dive straight in: the release. I’m meeting the client on Tuesday. – A: Do you think the deadline will move? – B: It might. I’ll get back to you as soon as I talk to the client.", 90, "1")
      + open_("<b>Dialogue 2 · A planning call.</b> Your manager asks about the plan for January and the risks.", "dl2",
              "<i>Model:</i> M: What’s the plan for January? – You: We’re going to move our tests to the new framework. We’re starting on the 12th. – M: Any risks? – You: The migration is likely to take longer than we think, so we might need one more tester. – M: OK, let’s touch base on Friday. – You: Sure, I’ll follow up with a short update.", 90, "2")
      + open_("<b>Dialogue 3 · AI and your job.</b> A friend asks: will AI take your job? You answer with predictions and your own plan.", "dl3",
              "<i>Model:</i> F: Will AI take your job? – You: I don’t think it will. But it’s going to change it: look at how fast the agents are getting better. – F: So what are you going to do? – You: I’m going to learn more about AI testing. I’ll ease into it: one small course in January.", 90, "3"))

# ---------- Part 6 · Slack ----------
h6 = (bsec("Part 6 · Slack", "your January")
      + ins("6", "Write a Slack message in <i>#team</i> (60–80 words): <b>“My plans for January.”</b> Give <b>two plans</b> you decided before (<i>going to</i>), <b>one arrangement</b> with a day (<i>Present Continuous</i>), <b>one prediction</b> and one sentence with <i>as soon as</i> or <i>when</i>.")
      + ta("sl", "Hi team! Happy New Year 🎉 My plans for January: …", 120)
      + '<button class="btn l" onclick="model(\'m_sl\')" style="margin-top:6px">Show a model</button><div class="model" id="m_sl"><i>Model:</i> Hi team! Happy New Year 🎉 My plans for January: I’m going to finish the test migration and I’m going to write the new onboarding guide. I’m meeting the designers on Thursday the 8th to look at the new flows. I think the first sprint will be busy, so let’s stick to the plan. I’ll share the guide as soon as it’s ready. Ping me if you need anything!</div>')

# ---------- Part 7 · voice message ----------
PROMPT = ("I'm doing my English homework on the future (B1). My teacher says English has no future form of the verb: we split the future into predictions "
          "(will, going to with evidence, might, be likely to) and plans (will for decisions now and promises, going to for decided plans, Present Continuous "
          "for arrangements, Present Simple after when / until / as soon as). Ask me 5 questions, one at a time, about my plans for January and my predictions "
          "for my job and the IT industry next year. After each answer, tell me: 1) was it a prediction or a plan, 2) did I choose the right form, "
          "3) correct my mistakes and show me the better sentence. Be short and friendly. At the end, give me 3 sentences to practise.")
h7 = (bsec("Part 7 · Voice message", "1–2 minutes")
      + ins("7", "Record a voice message (1–2 minutes): <b>“January and next year.”</b> Two plans, one arrangement, two predictions (one with <i>might</i> or <i>be likely to</i>). Don’t read – use key words.")
      + '<div class="route"><b>How to do it</b> (choose one):<ol><li><b>Telegram:</b> record a voice message and send it to me. I’ll answer with feedback.</li>'
        '<li><b>ChatGPT (voice mode):</b> copy the prompt below, paste it into ChatGPT, then answer its questions aloud.</li></ol></div>'
      + '<div class="model" style="display:block;user-select:all;font-size:15px" id="gptp">' + PROMPT + '</div>'
      + '<button class="btn l" onclick="navigator.clipboard.writeText(document.getElementById(\'gptp\').innerText);this.textContent=\'Copied ✓\'" style="margin-top:6px">📋 Copy the prompt</button>'
      + ta("vk", "Key words: plan 1 … / plan 2 … / on Monday I’m … / I think … will … / … might …", 60)
      + '<p class="hint">💡 Before you record, ask yourself for each sentence: ♥ prediction or ● plan?</p>')

# ---------- Part 8 · Harry Potter ----------
h8 = (bsec("Part 8 · Harry Potter", "English for the holidays")
      + '<div class="route">📖 Your Harry Potter task for the holidays is in your last homework, <b>Part 8</b>. '
        '<a href="../../2-1/all/hw-future.html#s8">Open it here</a>.</div>')

VOC = [("♥ Predictions", ["I think … will …", "I’m sure … will …", "… is going to … (evidence)", "… might …", "… is likely to …", "… will probably …"]),
       ("● Plans", ["I’ll … (decision now, promise)", "I’m going to … (decided before)", "I’m meeting … on Monday", "as soon as / when / until + Present Simple"]),
       ("Phrases", ["touch base", "get back to you", "follow up (with)", "dive straight in", "ease into", "stick to the plan", "come up with"])]
CSS2 = ('<style>.rule{border:1.5px solid #f0d692;background:#fff9e8;border-radius:10px;padding:6px 14px;margin:12px 0}.rule summary{cursor:pointer;font-weight:600;color:#8a5a00}.rb{padding:6px 0}'
        '.lp{position:sticky;top:var(--navh,0px);z-index:35;background:#fff6ee;border:1px solid #f3c9a6;border-radius:10px;padding:8px 12px;margin:10px 0;box-shadow:0 2px 8px rgba(0,0,0,.06)}'
        '.lp audio{width:100%;max-width:560px;display:block;margin:4px 0 0}.wrap .top>a[href*=index]{display:none!important}'
        '.mk-pill{position:static!important;margin:16px auto 28px!important;width:max-content;max-width:calc(100% - 24px);flex-wrap:wrap}</style>'
        '<script>(function(){function f(){var n=document.querySelector("nav");var h=0;if(n){var cs=getComputedStyle(n);if(cs.position==="sticky")h=n.offsetHeight}'
        'document.documentElement.style.setProperty("--navh",h+"px")}addEventListener("load",f);addEventListener("resize",f);addEventListener("scroll",f,{passive:true});setTimeout(f,800)})();</script>')
secs = [("1 Two groups", h1), ("2 Podcast", h2), ("3 Match", h3), ("4 January", h4), ("5 Dialogues", h5), ("6 Slack", h6), ("7 Voice", h7), ("8 Harry Potter", h8)]
build(O + "/hw-holiday.html", "2.2", "Holiday homework · Predictions and plans", "HOMEWORK · after 31.12 · for the holidays",
      "After this homework you choose the form by asking first: is it a prediction or a plan?",
      "BP B1 2.2 · Homework · Holidays", C, secs, K, VOC)
p = O + "/hw-holiday.html"; h = open(p, encoding="utf-8").read()
h = h.replace("</head>", CSS2 + "</head>", 1)
open(p, "w", encoding="utf-8").write(h)
