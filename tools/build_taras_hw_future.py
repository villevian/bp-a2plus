# -*- coding: utf-8 -*-
"""Taras · homework after 28.12 (lesson 2.1 MilTech), due Thu 31.12: the future of Ukrainian tech.
New podcast listening (AI Studio audio audio/hw-future.mp3, script in /mnt/project-files/taras/taras-hw-future-ai-studio-script.txt),
future forms for predictions and plans, 2.1 growth words, his mistakes from 28.12, Slack post, 1-minute voice message.
Usage: python3 build_taras_hw_future.py OUT_DIR STUDENT_CODE"""
import sys, os
from u2_kit import *
from bp_page import sel
O = sys.argv[1]; C = sys.argv[2] if len(sys.argv) > 2 else ""; os.makedirs(O, exist_ok=True)
K = Kit()

def rule(html_):
    return ('<details class="rule"><summary>📘 Відкрий, подивись правило</summary><div class="rb">%s</div></details>' % html_)

ROUTE = ('<div class="route"><b>How to do this homework</b> (about 60 minutes; two parts are fine)<ol>'
         '<li><b>Before you listen:</b> your own predictions (Part 1).</li>'
         '<li><b>Listen</b> to a podcast about next year: main idea, then details (Parts 2–3).</li>'
         '<li><b>Think:</b> which predictions do you believe? (Part 4).</li>'
         '<li><b>Future forms</b>, one topic at a time, then all together (Part 5).</li>'
         '<li><b>Your mistakes</b> from Monday (Part 6).</li>'
         '<li><b>Your turn:</b> a Slack post and a 1-minute voice message (Part 7).</li><li><b>From Monday’s lesson:</b> say the hard words aloud, economic sectors, the past, and English for next week (Part 8).</li></ol>'
         'Press <b>Check</b>: a red field gives you a hint, not the answer. Due: <b>Thursday 31.12</b>.</div>')

# ---------- Part 1 · before you listen ----------
P1 = [("Ukraine’s defence tech will keep growing next year.", "p1_1"),
      ("More foreign investors will put money into Ukrainian tech.", "p1_2"),
      ("Salaries for software engineers are going to rise.", "p1_3"),
      ("Outsourcing companies will become bigger.", "p1_4")]
rows = "".join('<div class="row"><span class="w">%d</span>%s %s</div>' % (i, t, sel(k, ["I agree", "I’m not sure", "I disagree"], 150)) for i, (t, k) in enumerate(P1, 1))
h1 = (ROUTE + bsec("Part 1 · Before you listen", "your predictions")
      + ins("1", "On Monday we talked about where Ukraine’s economy is <b>now</b>. Now look ahead: what do <b>you</b> expect for next year? Choose your answer. There are no wrong answers here.")
      + rows
      + ins("1", "Choose <b>one</b> sentence and write why you think so (2–3 sentences). Start with <i>I think … because …</i> or <i>I don’t think … because …</i>", "B")
      + ta("p1b", "I think … because …", 70))

# ---------- Part 2 · listen for the main idea ----------
NOA = '<div class="noa" style="display:none;color:#a24c17;margin-top:6px">⏳ The recording will be here soon.</div>'
AUD = ('<div class="am"><b>🔊 Podcast · “Next Year in Tech”</b> <span class="hint">about 3 minutes · Jessica Moore talks to Brian Walker, a tech analyst</span>'
       '<audio controls preload="none" src="audio/hw-future.mp3?v=2"></audio>' + NOA + '</div>')
Q2 = [("What is the podcast mainly about?",
       ["How Ukrainian tech and defence tech may change next year", "How to start a drone company", "Why investors left Ukraine this year", "How AI agents work"], 0,
       "Listen to Jessica’s first sentences: ‘today we’re looking ahead to …’"),
      ("What is Brian’s general mood?",
       ["Mostly optimistic, but he sees one big risk", "Very negative", "He doesn’t give an opinion", "He thinks nothing will change"], 0,
       "He says ‘I think it will’, ‘definitely’ … and then ‘that’s the main risk’.")]
h2 = (bsec("Part 2 · Listen for the main idea", "first listening") + LISTEN + AUD
      + ins("2", "Listen once, without stopping. Choose the best answer.") + mcq(K, "l2", Q2, "listening")
      + ins("2", "Were any of your predictions from Part 1 in the podcast? Which ones?", "B") + ta("l2b", "Yes: … / No: …", 50))
K.SK["l2"] = "listening"

LP = ('<div class="lp"><b>🔊 Podcast</b> <span class="hint">the same recording · pause it while you write</span>'
      '<audio controls preload="none" src="audio/hw-future.mp3?v=2"></audio></div>')
# ---------- Part 3C · phrases from 17.12 in the podcast ----------
PHT = ('<p><b>Jessica:</b> I only {1} you last week! · <b>Brian:</b> I’ll try to {2} brief and realistic.</p>'
       '<p><b>Jessica:</b> Let’s {3} with the big one. Ukraine is {4} the war …</p>'
       '<p><b>Brian:</b> Most European partners don’t dive straight in. They {5} it: first a small test order, then a bigger contract.</p>'
       '<p><b>Jessica:</b> A {6} question on that … · <b>Brian:</b> In teams that can {7} new ideas fast and then {8} a plan. Many young engineers {9} founders like that.</p>'
       '<p><b>Brian:</b> A good developer can {10} drone software in a few months.</p>'
       '<p><b>Jessica:</b> Can we {11} again in the summer? · <b>Brian:</b> {12} me in June, and I’ll {13} you with fresh numbers.</p>'
       '<p><b>Jessica:</b> If a word was new today, {14} and use it this week.</p>')
PHA = [(["reached out to"], "Contact someone for the first time. Past!"),
       (["keep it"], "keep it professional / brief / simple …"),
       (["dive straight in"], "Start fast, without a slow intro."),
       (["in the midst of"], "In the middle of a crisis or a change."),
       (["ease their way into"], "Start slowly. ‘They’ → their."),
       (["follow-up"], "A question about what someone just said. With a hyphen."),
       (["come up with"], "Think of an idea. Three words."),
       (["stick to"], "Keep following a plan."),
       (["look up to"], "Admire a person. Three words."),
       (["get the hang of"], "Learn to do it well. Four words."),
       (["touch base"], "A short check-in. Two words."),
       (["follow up with", "Follow up with"], "Contact someone again about the same thing."),
       (["get back to"], "Reply later."),
       (["look it up"], "Check a word in a dictionary: look + it + ?")]
PHBOX = " · ".join(["reach out to", "keep it …", "dive straight in", "in the midst of", "ease your way into", "a follow-up question", "come up with", "stick to", "look up to", "get the hang of", "touch base (with)", "follow up with", "get back to", "look something up"])
PH = (bsec("Part 3C · Phrases you already know", "from our lesson on 17.12")
      + ins("3", "Jessica and Brian use the phrases from our lesson on 17.12. Listen again and complete the sentences. <b>Change the form if you need to</b> (past, their, it …).", "C")
      + '<div class="card" style="background:#f4f6ff;border:1px solid #d9dbf3;border-radius:12px;padding:10px 14px;font-weight:500">' + PHBOX + '</div>'
      + gaps(K, "ph", PHT, PHA, "vocabulary", 150)
      + ins("3", "<b>Say it.</b> Retell Brian’s ideas in one minute. Use at least <b>five</b> phrases from the box, for example: <i>Ukraine is in the midst of …, European partners ease their way into …, investors look up to teams that …</i>", "D")
      + ta("ph_d", "Key words only …", 50))

# ---------- Part 3 · details: gap fill from what you hear ----------
GT = ('<p><b>Brian:</b> The demand is still huge, and now the companies can export. So next year I expect them to {1} production and sell more {2}, mostly to Europe.</p>'
      '<p><b>Brian:</b> Several European companies are already talking to Ukrainian start-ups. In fact, two new joint {3} are opening in Poland and Denmark in the spring.</p>'
      '<p><b>Brian:</b> That’s {4} change, I’m sure. … I think more private money {5} come in next year.</p>'
      '<p><b>Brian:</b> If companies can’t hire developers, they won’t grow. So I think salaries for engineers are going to {6}. And many IT companies {7} move part of their teams into defence projects.</p>'
      '<p><b>Brian:</b> Outsourcing won’t disappear, but it’s {8} to get smaller. … Ukrainian tech is going to become a global {9}, not just a supplier.</p>')
GA = [(["scale up"], "Two words: to grow production fast. From lesson 2.1."),
      (["abroad"], "Not in Ukraine, in other countries. One word."),
      (["ventures"], "joint …: two companies from two countries work together. Plural."),
      (["going to"], "Two words. A prediction based on what he sees now: the numbers."),
      (["will"], "One word. ‘I think’ + ?"),
      (["rise", "go up", "grow"], "The opposite of ‘fall’. One word."),
      (["might", "may"], "One word: perhaps, he isn’t sure."),
      (["likely"], "‘it’s … to’ = it will probably."),
      (["player"], "a global …: a big company that works all over the world. From 2.1.")]
h3 = (bsec("Part 3 · Listen for details") + LP
      + ins("3", "Listen again. Stop the recording when you need to. Write <b>exactly</b> what you hear: one or two words in each gap.")
      + gaps(K, "l3", GT, GA, "listening", 120)
      + ins("3", "Listen one more time. Who says it: <b>Jessica</b> or <b>Brian</b>?", "B")
      + mcq(K, "l3b", [("“This year investors were very careful.”", ["Jessica", "Brian"], 0, "She asks about money."),
                       ("“Investors don’t ignore that for long.”", ["Jessica", "Brian"], 1, "He explains why money will come."),
                       ("“Everybody says there aren’t enough software engineers.”", ["Jessica", "Brian"], 0, "It’s her question about people."),
                       ("“The real value is the software.”", ["Jessica", "Brian"], 1, "He answers the question about AI.")], "listening")
      + PH
      + '<details class="rule"><summary>📄 Script (open only after you finish 3A–3D)</summary><div class="rb" id="scr"></div></details>')

# ---------- Part 4 · think: evaluate the predictions ----------
h4 = (bsec("Part 4 · Think", "do you believe him?")
      + open_("<b>Which</b> of Brian’s predictions is the <b>most likely</b>, and which is the <b>least likely</b>? Why? Give a reason and an example from your work or from the news (4–5 sentences).",
              "p4a", "<i>Model:</i> I think the most likely prediction is that salaries for engineers are going to rise, because companies already can’t find enough developers. In my company we have had two open positions for months. The least likely one, for me, is that outsourcing will get smaller next year. Clients still need big teams, and AI agents aren’t ready to replace them yet.", 90, "A")
      + open_("Brian says: <i>“Ukrainian tech is going to become a global player, not just a supplier.”</i> What does Ukraine need for this? Name <b>three</b> things and put them in order: the most important first.",
              "p4b", "<i>Model:</i> 1) Peace and security, because investors won’t come without them. 2) Its own products, not only outsourcing. 3) People: Ukraine needs to keep its engineers and train new ones.", 80, "B")
      + open_("Now <b>your</b> field. Write one prediction that Brian didn’t make: what will change for teams like yours next year?",
              "p4c", "<i>Model:</i> I think AI agents will write most of the simple code, so team leads are going to spend more time on reviews and architecture.", 60, "C"))

# ---------- Part 5 · future forms ----------
RW = rule('<p><b>will</b> + verb: a prediction or opinion, often with <i>I think, I’m sure, probably</i>. <i>I think more money <b>will come</b> in.</i><br>'
          '🇺🇦 <b>will</b> — коли ти так <b>думаєш</b> чи прогнозуєш (I think, I’m sure, probably). Немає <i>will to</i>, немає <i>will comes</i>.</p>'
          '<p>Position of <b>probably</b>: <i>It <b>will probably</b> grow.</i> · <i>It <b>probably won’t</b> grow.</i></p>')
RG = rule('<p><b>be going to</b> + verb: (1) a prediction because you <b>see something now</b> (numbers, facts); (2) a plan you have <b>already decided</b>. <i>Look at the numbers: that’s <b>going to</b> change.</i> · <i>We’re <b>going to hire</b> two developers.</i><br>'
          '🇺🇦 <b>going to</b> — є <b>докази зараз</b> або ти <b>вже вирішив</b>. Не забудь <b>am / is / are</b>: <i>We <b>are</b> going to…</i>, не <i>We going to…</i></p>')
RP = rule('<p><b>Present Continuous</b> (am / is / are + -ing) for an <b>arrangement</b>: the date, the place, the people are fixed. <i>Two joint ventures <b>are opening</b> in the spring.</i> · <i>I’m <b>meeting</b> the client on Monday.</i><br>'
          '🇺🇦 Теперішній тривалий час для <b>домовленостей</b> на майбутнє: вже є дата, місце, люди (як у календарі).</p>')
RM = rule('<p><b>might / may</b> + verb: perhaps, you aren’t sure. <b>be likely to</b> + verb: it will probably happen. <i>IT companies <b>might move</b> teams.</i> · <i>Outsourcing <b>is likely to get</b> smaller.</i><br>'
          '🇺🇦 <b>might / may</b> — можливо, ти не впевнений. <b>is likely to</b> — найімовірніше. Після might — дієслово без to і без -s: <i>it might grow</i>, не <i>it might grows</i>.</p>')
G1 = topic(K, "gw", "will · predictions", "Opinion or prediction → <b>will</b> + verb. Negative: <b>won’t</b>.",
           "I think AI <b>will change</b> (change) every product.",
           [("I’m sure the market", "grow", "next year.", ["will grow"], "I’m sure + will + verb (no -s)."),
            ("I don’t think investors", "wait", "for long.", ["will wait"], "I don’t think + will (not ‘won’t’ here)."),
            ("Without engineers, the companies", "not / grow", ".", ["won't grow", "will not grow"], "Negative: won’t + verb."),
            ("The price of drones", "probably / fall", "a little.", ["will probably fall"], "will + probably + verb.")])
G2 = topic(K, "gg", "going to · evidence & plans", "You see it now, or you have decided → <b>am / is / are going to</b> + verb.",
           "Look at those orders. We <b>are going to need</b> (need) more people.",
           [("Our team has decided: we", "hire", "two more developers in January.", ["are going to hire", "'re going to hire"], "A decided plan. Don’t forget ‘are’."),
            ("The sky is black. It", "rain", ".", ["is going to rain", "'s going to rain"], "You see the evidence now."),
            ("I", "not / work", "on the 1st of January. I’m taking a day off.", ["am not going to work", "'m not going to work"], "Negative: am not going to."),
            ("", "you / take", "a holiday next week?", ["are you going to take"], "Question: Are you going to …?")])
G3 = topic(K, "gp", "Present Continuous · arrangements", "Date and people are fixed, it’s in your calendar → <b>am / is / are + -ing</b>.",
           "I <b>am meeting</b> (meet) the investors on Monday at ten.",
           [("Our CTO", "fly", "to Berlin on the 5th of January.", ["is flying", "'s flying"], "It’s in the calendar: is + -ing."),
            ("We", "have", "a planning session on Tuesday at 11.", ["are having", "'re having"], "A meeting with a date: are + -ing."),
            ("Two new start-ups", "open", "offices in Lviv in March.", ["are opening"], "Like Brian: ‘are opening in the spring’."),
            ("What", "you / do", "on New Year’s Eve?", ["are you doing"], "A question about plans: What are you doing …?")])
G4 = topic(K, "gm", "might · likely to", "Not sure → <b>might / may</b> + verb. Probably → <b>is likely to</b> + verb.",
           "The deal <b>might fail</b> (fail) – nobody knows.",
           [("Some IT companies", "might / move", "their teams to defence projects.", ["might move"], "might + verb, no ‘to’."),
            ("Outsourcing", "is likely / get", "smaller.", ["is likely to get"], "is likely + TO + verb."),
            ("We", "may / not / finish", "the release before the holidays.", ["may not finish"], "Negative: may not + verb."),
            ("The demand", "might / grow", "even faster.", ["might grow"], "might + verb without -s.")])
MIX = ('<div class="txt"><p><b>#team-leads · Taras</b></p><p>Hi all! A quick look at next year. I {1} (think) it {2} (be) a busy year for us. '
       'The client has already decided: they {3} (scale up) the project in February, so we {4} (need) two more developers. '
       'I {5} (meet) the recruiter on Monday at 10. Salaries {6} (likely / rise), so hiring {7} (might / take) longer than usual. '
       'I’m not sure about the budget yet. I {8} (get back) to you after the meeting.</p></div>')
MA = [(["think"], "A habit/opinion now: Present Simple, no ‘am’."),
      (["will be", "'ll be"], "I think + will."),
      (["are going to scale up", "'re going to scale up"], "‘has already decided’: a plan → going to."),
      (["are going to need", "will need", "'re going to need", "'ll need"], "The result of their plan."),
      (["am meeting", "'m meeting"], "Monday at 10 – it’s in the calendar."),
      (["are likely to rise"], "are likely TO + verb."),
      (["might take"], "might + verb."),
      (["will get back", "'ll get back"], "A promise you make now: will.")]
h5 = (bsec("Part 5 · Future forms", "one topic at a time")
      + '<p>Write the right form of the verb in brackets. Open the rule first if you need it.</p>'
      + RW + G1 + RG + G2 + RP + G3 + RM + G4
      + bsec("All together", "a Slack post") + ins("5", "Complete Taras’s post in <i>#team-leads</i>. Use the verbs in brackets.", "B")
      + gaps(K, "gx", MIX, MA, "grammar:Future forms", 170))

# ---------- Part 6 · your mistakes from Monday ----------
MIST = [
 ("We with my wife go to the market and buy some gifts last weekend.", ["My wife and I went to the market and bought some gifts last weekend."], "The weekend is finished → past: went, bought. Say ‘my wife and I’.", "Вихідні минули → друга форма: went, bought. Кажемо my wife and I."),
 ("We plan it a long time ago.", ["We planned it a long time ago."], "‘A long time ago’ = finished time → past.", "«Давно» — минуле → planned."),
 ("My wife not agree with me.", ["My wife doesn't agree with me.", "My wife does not agree with me."], "One person + negative → doesn’t + verb.", "Вона + заперечення → doesn’t + дієслово."),
 ("He combine two jobs.", ["He combines two jobs."], "he / she / it → -s.", "Він → -s: combines."),
 ("It’s still the most part of our business.", ["It's still the biggest part of our business.", "It makes up most of our business.", "It's still a major part of our business."], "After ‘the most’ we need an adjective; say ‘the biggest part’ or ‘makes up most of’.", "Після the most — прикметник; кажемо the biggest part або makes up most of."),
 ("All of steel fabrics was in occupied territory.", ["All the steel plants were in the occupied territories.", "All the steel mills were in the occupied territories.", "All the steel factories were in the occupied territories."], "fabric = cloth; a steel factory is a plant or a mill. Plural → were.", "fabric = тканина; завод — plant / mill. Множина → were."),
 ("When you join a MilTech company, you should sign a contract. There is no choice.", ["When you join a MilTech company, you have to sign a contract. There is no choice."], "No choice, a rule → have to (should = advice).", "Немає вибору → have to; should — лише порада."),
 ("You can got many feedbacks very speed.", ["You can get a lot of feedback very fast.", "You can get a lot of feedback very quickly."], "can + base verb; ‘feedback’ has no plural; ‘fast’, not ‘speed’.", "Після can — get; feedback незлічуване; fast / quickly, не speed.")]
def mist_block():
    if not MIST:
        return ""
    r = ""
    for i, (wrong, right, en, ua) in enumerate(MIST, 1):
        k = "mk_%d" % i; rr = right if isinstance(right, list) else [right]; K.add(k, rr + [x.rstrip(".") for x in rr] + [x.replace("'", "’") for x in rr], en)
        r += ('<div class="mk"><div class="mw"><span class="w">%d</span>✗ <s>%s</s></div><div>✓ %s%s</div>'
              '<details class="why"><summary>Why? · Чому?</summary><div>🇬🇧 %s<br>🇺🇦 %s</div></details></div>') % (i, wrong, inp(k, 380, "write the correct sentence"), fb(k), en, ua)
    K.SK["mk"] = "grammar:Your mistakes"
    return (bsec("Part 6 · Your mistakes", "from our lesson on 28.12")
            + ins("6", "You said these sentences on Monday. Write the correct version. If you’re not sure, open <b>Why?</b>")
            + r + ctl("mk"))

# ---------- Part 8 · from Monday's lesson (what Vale set in class on 28.12) ----------
PRON = [("manufacturing", "ˌmæn.jʊˈfæk.tʃər.ɪŋ", "ma-nu-<b>FAC</b>-tu-ring"), ("industry", "ˈɪn.də.stri", "<b>IN</b>-dus-try (not in-DUS-try)"),
        ("automotive", "ˌɔː.təˈməʊ.tɪv", "au-to-<b>MO</b>-tive (auto-, not ‘automative’)"), ("transportation", "ˌtræn.spɔːˈteɪ.ʃən", "trans-por-<b>TA</b>-tion"),
        ("retail", "ˈriː.teɪl", "<b>RE</b>-tail"), ("tertiary", "ˈtɜː.ʃər.i", "<b>TER</b>-sha-ry"), ("extraction", "ɪkˈstræk.ʃən", "ex-<b>TRAC</b>-tion"), ("reliable", "rɪˈlaɪ.ə.bəl", "re-<b>LI</b>-a-ble")]
prow = "".join('<div class="row"><span class="w">%d</span><b>%s</b> <span class="hint">/%s/</span> · %s</div>' % (i, w, ipa, st) for i, (w, ipa, st) in enumerate(PRON, 1))
SEC = [("Mining, oil and gas, farming and fishing work with raw materials. This is the", ["primary"], "sector.", "Extraction of raw materials → the first sector."),
       ("Car factories and drone plants turn materials into products. This is the", ["secondary"], "sector.", "Manufacturing and construction."),
       ("IT, banks, retail and tourism sell services. This is the", ["tertiary", "service"], "sector, also called the service sector.", "Services → the third sector."),
       ("Taking coal, gas or lithium out of the ground is called", ["extraction"], ".", "ex-TRAC-tion: from ‘extract’."),
       ("Wheat, iron ore and timber are", ["raw materials"], "– the basic materials for industry.", "Two words: сировина."),
       ("You can always rely on this supplier: it’s very", ["reliable"], ".", "rely on → …able.")]
srow = ""
for i, (a, ans, b, y) in enumerate(SEC, 1):
    K.add("sc_%d" % i, ans, y); srow += '<div class="row"><span class="w">%d</span>%s %s %s%s</div>' % (i, a, inp("sc_%d" % i, 150), b, fb("sc_%d" % i))
K.SK["sc"] = "vocabulary"
PS = topic(K, "ps", "Past Simple · finished things", "At the weekend, at Christmas, a long time ago, in 2022 → the <b>second form</b>: <i>went, bought, planned, started</i>. Negative and questions: <i>didn’t + verb, Did you + verb?</i>",
           "At Christmas we <b>cooked</b> (cook) Italian food.",
           [("Last weekend my wife and I", "go", "to the market.", ["went"], "go → went."),
            ("We", "buy", "new clothes for our son.", ["bought"], "buy → bought."),
            ("I", "read", "all the Harry Potter books when I was young.", ["read"], "read → read /red/: same spelling, different sound."),
            ("Ukraine", "start", "exporting defence products in 2026.", ["started"], "A year in the past → -ed."),
            ("Sorry, I", "not / understand", "your question.", ["didn't understand", "did not understand"], "Past negative: didn’t + verb."),
            ("", "you / watch", "the new series at the weekend?", ["did you watch"], "Past question: Did you + verb?")])
HP = ('<div class="card" style="background:#f4fbf6;border:1px solid #cfe8d6;border-radius:12px;padding:12px 16px">📺 <b>Next week (no lessons): English on your own.</b> '
      'Watch one or two episodes of the new Harry Potter series in English, with English subtitles (or Ukrainian, if it’s too fast). '
      'Write down <b>five expressions</b> you like, look them up, and send me a 1-minute voice message: what happened in the episode (Past Simple!) and which expression you will use at work.</div>')
h8 = (bsec("Part 8 · From Monday’s lesson", "what we agreed in class on 28.12")
      + ins("8", "<b>Say the words aloud.</b> These words are not easy to pronounce. Look at the strong part in bold. Say each word three times, then use it in a sentence about Ukraine’s economy.", "A")
      + prow
      + ins("8", "<b>Economic sectors.</b> Complete the sentences.", "B") + srow + ctl("sc")
      + ins("8", "<b>Past Simple.</b> When we talk about finished things, use the past every time.", "C") + PS
      + ins("8", "If you didn’t finish the <a href=\"hw-miltech.html\">MilTech homework</a>, do exercises 6–8 there too (sectors and industries).", "D")
      + HP)

# ---------- Part 7 · your turn ----------
BOX = " · ".join(["in the midst of", "come up with", "stick to", "reach out to", "touch base", "get back to", "I expect … to", "is likely to", "might", "we’re going to", "I’m sure … will", "scale up", "demand (for)", "investors", "a joint venture", "export", "disrupt", "a global player", "reliable", "the main risk is"])
h7 = (bsec("Part 7 · Your turn", "write and speak")
      + ins("7", "<b>Write a Slack post</b> in <i>#team-leads</i> (80–100 words): <i>“Next year: what I expect for our team and our industry.”</i> Give at least <b>three</b> predictions, <b>one</b> decided plan and <b>one</b> risk. Use at least <b>six</b> words or phrases from the box.", "A")
      + '<div class="card" style="background:#f4f6ff;border:1px solid #d9dbf3;border-radius:12px;padding:10px 14px;font-weight:500">' + BOX + '</div>'
      + ta("p7a", "Hi team! A quick look at next year …", 140)
      + '<button class="btn l" onclick="model(\'m_p7a\')" style="margin-top:6px">Show a model</button><div class="model" id="m_p7a"><i>Model:</i> Hi team! A quick look at next year. I expect the demand for our product to grow, because two new clients have already asked for demos. We’re going to scale up the team in February: I’m meeting a recruiter on Monday. I’m sure AI will disrupt the way we test, so we’re likely to need fewer manual tests. Some clients might move to cheaper suppliers, and that’s the main risk. But if we keep the quality reliable, I think we’ll become a real global player. Happy New Year!</div>'
      + ins("7", "<b>Voice message · 1 minute.</b> Imagine Jessica asks you on her podcast: <i>“One prediction for your field next year – and why?”</i> Answer in 1 minute: one prediction, two reasons, one risk. Don’t read – look at your key words and speak. Record it in Telegram and send it to me.", "B")
      + ta("p7b", "Key words only: prediction … / reason 1 … / reason 2 … / risk …", 60)
      + '<p class="hint">💡 Before you record, say it aloud twice. Check: <b>will / going to / might</b> + verb without <b>to</b> and without <b>-s</b>.</p>')

SCRIPT = open(os.path.join(os.path.dirname(__file__), "taras_hw_future_script.html"), encoding="utf-8").read() if os.path.exists(os.path.join(os.path.dirname(__file__), "taras_hw_future_script.html")) else ""
VOC = [("Future forms", ["I expect (sth) to …", "will / won’t", "will probably", "be going to", "be likely to", "might / may", "I’m meeting … on Monday"]),
       ("From 2.1", ["demand (for)", "to scale up", "to export", "abroad", "a joint venture", "an investor", "to disrupt", "a global player", "a supplier", "reliable"]),
       ("From the podcast", ["to look ahead", "to keep growing", "to come in (money)", "salaries rise", "outsourcing", "the main risk", "in real conditions"])]
CSS2 = ('<style>.rule{border:1.5px solid #f0d692;background:#fff9e8;border-radius:10px;padding:6px 14px;margin:12px 0}.rule summary{cursor:pointer;font-weight:600;color:#8a5a00}.rb{padding:6px 0}'
        '.mk{border-bottom:1px solid #f0f0f2;padding:8px 0}.mw s{color:#b3261e}.why summary{cursor:pointer;color:#2b5fb0;font-size:15px}.why div{background:#f4f8ff;border-radius:8px;padding:6px 10px;margin-top:4px;font-size:15px}.lp{position:sticky;top:var(--navh,0px);z-index:35;background:#fff6ee;border:1px solid #f3c9a6;border-radius:10px;padding:8px 12px;margin:10px 0;box-shadow:0 2px 8px rgba(0,0,0,.06)}.lp audio{width:100%;max-width:560px;display:block;margin:4px 0 0}.wrap .top>a[href*=index]{display:none!important}.mk-pill{position:static!important;margin:16px auto 28px!important;width:max-content;max-width:calc(100% - 24px);flex-wrap:wrap}</style>''<script>(function(){function f(){var n=document.querySelector("nav");var h=0;if(n){var cs=getComputedStyle(n);if(cs.position==="sticky")h=n.offsetHeight}document.documentElement.style.setProperty("--navh",h+"px")}addEventListener("load",f);addEventListener("resize",f);addEventListener("scroll",f,{passive:true});setTimeout(f,800)})();</script>')
secs = [("1 Predict", h1), ("2 Listen", h2), ("3 Details", h3), ("4 Think", h4), ("5 Grammar", h5)]
mb = mist_block()
if mb: secs.append(("6 Mistakes", mb))
secs.append(("7 Write & speak", h7))
secs.append(("8 From Monday", h8))
build(O + "/hw-future.html", "2.1", "Homework · What will happen next year?", "HOMEWORK · after 28.12 · due Thu 31.12",
      "After this homework you can make predictions and talk about plans for your industry and your team.",
      "BP B1 2.1 · Homework · The future", C, secs, K, VOC)
p = O + "/hw-future.html"; h = open(p, encoding="utf-8").read()
h = h.replace("</head>", CSS2 + "</head>", 1)
if SCRIPT: h = h.replace('<div class="rb" id="scr"></div>', '<div class="rb" id="scr">' + SCRIPT + '</div>', 1)
open(p, "w", encoding="utf-8").write(h)
