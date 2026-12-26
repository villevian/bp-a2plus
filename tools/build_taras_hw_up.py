"""Taras · B1 · Homework promised on 21.12: prepositions / particles, the meanings of UP (+ get + particle).
From the lesson 21.12: "яка різниця між clean і clean up? ... чому тут up? Саме up часто може мати декілька типів значення ...
на домашку я дам prepositions, тому що вони закриють велику кількість словника." Also get = a change (state / place).
Bloom ↑: remember (match, two short parts of 6 — Taras asked for small parts on 24.12) → understand (clean vs clean up, 4 meanings of up)
→ apply (gap fill in work Slack, get + particle) → analyse (listening + his own mistakes with why UA/EN) → evaluate (listening C) → create (own Slack dialogue with word box, voice message).
Listening audio comes from AI Studio (script /mnt/project-files/taras/taras-hw-up-ai-studio-script.txt) → bp-taras/lessons/1-5/audio/hw-up.mp3.
Usage: python3 build_taras_hw_up.py OUT.html [STUDENT_CODE]"""
import sys, os, json
from bp_page import page, fb, sel, inp, ta, ctl, radios, SELF
import vcard
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
FB = "../../../feedback/2026-12-21.html"
GROUPS = [
 ("UP = finish it completely", [
  ("clean up", "прибрати (безлад)", "put things back, make a place tidy", "Please clean up after yourself.", ["clean up the code", "clean up the kitchen"]),
  ("wrap up", "завершити, підбити підсумок", "finish a meeting, a task or a project", "Let’s wrap up the sprint before the holidays.", ["wrap up a meeting"]),
  ("sum up", "підсумувати", "say the main points in a few words", "To sum up: the release moves to Monday.", ["to sum up"]),
  ("use up / eat up", "використати / доїсти все", "nothing is left", "We used up the whole budget.", ["eat up your dinner"])]),
 ("UP = more, higher", [
  ("speed up", "пришвидшити", "make it go faster", "Can we speed up the build?", ["speed up the tests"]),
  ("scale up", "масштабувати", "make a business or a system bigger", "The startup wants to scale up production.", ["scale up a team"]),
  ("go up", "зростати (ціни, цифри)", "become higher", "Prices went up again.", ["sales went up"]),
  ("turn up", "зробити гучніше", "make the sound louder", "Can you turn up the volume?", ["turn it up"])]),
 ("UP = appear, start", [
  ("show up", "з’явитися, прийти", "arrive, come (often late or not planned)", "Only three people showed up at the demo.", ["show up late"]),
  ("come up (with)", "виникнути / придумати", "come up = appear; come up with = invent an idea", "Something came up. · He came up with a great idea.", ["come up with a solution"]),
  ("set up", "налаштувати, організувати", "prepare a system, a meeting or a company", "I’ll set up a call for Monday.", ["set up a meeting", "set up a server"]),
  ("bring up", "підняти (тему)", "start talking about a topic", "I’ll bring it up at the retro.", ["bring up a question"])]),
 ("UP = reach, be next to", [
  ("catch up (with)", "наздогнати, обговорити новини", "talk about what is new; do work you missed", "Let’s catch up after the holidays.", ["catch up on emails"]),
  ("follow up (on)", "повернутися до питання, нагадати", "do the next step after a meeting or message", "I’ll follow up on this tomorrow.", ["a follow-up message"]),
  ("keep up (with)", "встигати за", "go at the same speed as someone or something", "It’s hard to keep up with AI news.", ["keep up the good work"]),
  ("back up", "зробити резервну копію; підтримати", "copy data to be safe; support a person", "Back up the database before the update.", ["back up your files"])]),
 ("get + a particle", [
  ("get up", "вставати (з ліжка)", "leave your bed in the morning", "On 1 January I get up early to open the presents.", ["get up early"]),
  ("get back to", "повернутися до; відповісти пізніше", "return to a topic; answer later", "Let’s get back to our lesson. · I’ll get back to you.", ["get back to work"]),
  ("get on with", "продовжити (роботу)", "continue doing something", "OK, let’s get on with the demo.", ["get on with it"]),
  ("get along (with)", "ладнати з", "have a good relationship", "I get along well with my team.", ["get along with people"]),
  ("get over", "оговтатися, пережити", "feel normal again after a problem or an illness", "It took me a week to get over the cold.", ["get over it"])])]
VOC, VJS = vcard.build(GROUPS, "#e8894a", "#fbeadb", "#c4642a", show_uk=True)
def ua(t): return '<span class="ua">🇺🇦 %s</span>' % t
def rule(html): return '<details class="rl"><summary>📘 Відкрий, подивись правило</summary><div class="rb">%s</div></details>' % html
K = {}; H = {}
LET = "ABCDEF"
FBC = '<a class="fbl" href="%s">📝 <b>Feedback on our lesson 21.12</b> — clean vs clean up, get = a change, used to →</a>' % FB
INTRO = ('<div class="card" style="background:#fff7ef;border-color:#f3c9a4">🎯 <b>As I promised on 21.12:</b> prepositions and particles, and the most useful one — <b>UP</b>. '
         'Why is it <i>clean <b>up</b></i>, <i>follow <b>up</b></i>, <i>set <b>up</b></i>? Up has four meanings, and when you know them, you can guess a lot of new phrasal verbs yourself. '
         'About 50–60 minutes. Small parts, so you can do it in two goes.</div>')

# 1 Match — two parts of six
P1 = [("wrap up", "finish a meeting or a task"), ("follow up on", "do the next step after a meeting"), ("set up", "prepare a meeting or a system"),
      ("catch up", "talk about what is new"), ("sum up", "say the main points in short"), ("back up", "copy data to be safe")]
P2 = [("speed up", "make it go faster"), ("show up", "arrive, come"), ("come up with", "think of an idea"),
      ("give up", "stop trying"), ("bring up", "start talking about a topic"), ("keep up with", "go at the same speed")]
MIX = [[4, 2, 0, 5, 1, 3], [3, 5, 1, 0, 4, 2]]
s1 = FBC + INTRO + ('<div class="bsec">Vocabulary <span class="sub">Phrasal verbs with UP at work</span></div><p class="ins"><b class="x">1</b>Match the phrasal verbs (1–6) with the meanings (A–F). Write the letter. '
      + ua("Дві короткі частини по шість, як ти просив 24.12. Спочатку вгадай сам, потім подивись у словник 📖 вгорі.") + '</p>')
for part, (P, pre, mix) in enumerate(((P1, "a", MIX[0]), (P2, "b", MIX[1]))):
    for qi in range(6): K["%s_%d" % (pre, qi + 1)] = [LET[mix.index(qi)]]
    left = "".join('<div class="mq">%d %s <b>%s</b>%s</div>' % (i + 1, inp("%s_%d" % (pre, i + 1), 46, "A–F"), w, fb("%s_%d" % (pre, i + 1))) for i, (w, _) in enumerate(P))
    right = "".join('<div class="ma"><b>%s</b> %s</div>' % (LET[n], P[qi][1]) for n, qi in enumerate(mix))
    s1 += ('<div class="ph">Part %d of 2</div><div class="match2"><div>%s</div><div>%s</div></div>' % (part + 1, left, right)) + ctl(pre)
H["a"] = H["b"] = "Читай речення-приклади в словнику 📖: там кожне слово в робочій ситуації."

# 2 clean vs clean up (her café example)
Q2 = [("The cleaner comes on Friday to ___ the office. (wash everything)", "clean"), ("Self-service café: please ___ after yourself.", "clean up"),
      ("The kids played all day. Now they have to ___ their toys.", "clean up"), ("I ___ my teeth twice a day.", "clean"),
      ("Before the code review, ___ the code: remove old comments and test logs.", "clean up"), ("You must ___ the wound before you put on a plaster.", "clean")]
for i, (_, a) in enumerate(Q2): K["c_%d" % (i + 1)] = [a]
R2 = ("<p><b>clean</b> — вимити, щоб стало чисто: стіл, підлогу, зуби. Це те, для чого ми наймаємо людину, яка прибирає.</p>"
      "<p><b>clean up</b> — прибрати безлад: забрати чашку й тарілку, скласти речі, розкласти іграшки. У кафе із самообслуговуванням пишуть <i>Please clean up after yourself</i>: "
      "ти не миєш стіл, ти забираєш за собою посуд. Пам’ятаєш мій приклад з уроку: усі речі в шафу, двері ногою закрити — <b>cleaned up</b>! 😄</p>"
      "<p>Тут <b>up</b> = <b>до кінця, повністю</b>: прибрати все, нічого не лишити.</p>"
      "<p class='en'>EN: <b>clean</b> = wash, make it really clean · <b>clean up</b> = put things away, remove the mess. Here <b>up</b> means <i>completely</i>.</p>")
s2 = ('<div class="bsec">Vocabulary <span class="sub">clean or clean up?</span></div><p class="ins"><b class="x">2</b>Choose <i>clean</i> or <i>clean up</i>. '
      + ua("Мити до чистоти чи прибрати безлад?") + '</p>' + rule(R2) +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", sel("c_%d" % (i + 1), ["clean", "clean up"], 110)), fb("c_%d" % (i + 1))) for i, (q, _) in enumerate(Q2)) + ctl("c"))
H["c"] = "Вода, губка, щітка → clean. Речі, посуд, безлад, зайві рядки в коді → clean up."

# 3 Four meanings of UP
MEAN = ["finish completely", "more / higher", "appear / start", "reach / be next to"]
Q3 = [("eat up your dinner", 0), ("prices went up", 1), ("a problem came up", 2), ("catch up with the team", 3), ("use up the budget", 0),
      ("speed up the tests", 1), ("set up a company", 2), ("keep up with the news", 3), ("wrap up the sprint", 0), ("show up at the demo", 2)]
for i, (_, a) in enumerate(Q3): K["d_%d" % (i + 1)] = [MEAN[a]]
R3 = ("<p>Чому тут <b>up</b>? У нього чотири головні значення. Знаєш їх — можеш вгадати нове слово сам:</p>"
      "<div class='tbl'><table><tr><th>Значення</th><th>Ідея</th><th>Приклади</th></tr>"
      "<tr><td><b>1 До кінця</b><br>finish completely</td><td>нічого не лишилося</td><td><i>clean up, eat up, use up, wrap up, sum up, fill up</i></td></tr>"
      "<tr><td><b>2 Більше, вище</b><br>more / higher</td><td>швидше, гучніше, більше</td><td><i>speed up, go up, scale up, turn up</i></td></tr>"
      "<tr><td><b>3 З’явитися, почати</b><br>appear / start</td><td>щось виникає, стає видно</td><td><i>show up, come up, set up, start up, bring up</i></td></tr>"
      "<tr><td><b>4 Дістатися, бути поруч</b><br>reach / be next to</td><td>наздогнати, не відставати</td><td><i>catch up, keep up, follow up</i></td></tr></table></div>"
      "<p>І ще <b>give up</b> (здатися) — його треба просто запам’ятати 😉</p>"
      "<p class='en'>EN: up = 1) completely, 2) more, 3) appear or start, 4) reach someone or something.</p>")
s3 = ('<div class="bsec">Grammar <span class="sub">Why UP? Four meanings</span></div><p class="ins"><b class="x">3</b>What does <b>up</b> mean in each phrase? Choose the meaning. '
      + ua("Спершу відкрий правило: там таблиця з чотирма значеннями.") + '</p>' + rule(R3) +
      "".join('<div class="row">%d <b>%s</b> → %s%s</div>' % (i + 1, q, sel("d_%d" % (i + 1), MEAN, 190), fb("d_%d" % (i + 1))) for i, (q, _) in enumerate(Q3)) + ctl("d"))
H["d"] = "Нічого не лишилося → finish. Швидше / більше → more. Щось з’являється → appear. Наздогнати → reach."

# 4 Slack thread gap fill (select)
OPT4 = ["wrap up", "follow up", "set up", "catch up", "speed up", "came up", "came up with", "back up"]
Q4 = [("Megan: Hi team! Let’s ___ the sprint today, before the holidays.", "wrap up"), ("Tyler: OK. Can you ___ a short call at 3 pm?", "set up"),
      ("Megan: Sure. FYI, the build is slow. Any ideas how to ___ it ___?", "speed up"), ("Tyler: Jake ___ a good idea: run the tests in parallel.", "came up with"),
      ("Megan: Great. Please ___ the database before the update. Just in case 🙂", "back up"), ("Tyler: Sorry, I missed the call yesterday — something ___.", "came up"),
      ("Megan: No problem. Let’s ___ after the holidays.", "catch up"), ("Tyler: +1. I’ll ___ on the client’s question tomorrow, ETA 10 am.", "follow up")]
for i, (_, a) in enumerate(Q4): K["e_%d" % (i + 1)] = [a]
def gap4(i, q):
    if "___ it ___" in q:
        return q.replace("___ it ___", sel("e_%d" % (i + 1), OPT4, 140) + " it")
    return q.replace("___", sel("e_%d" % (i + 1), OPT4, 140))
s4 = ('<div class="bsec">Vocabulary <span class="sub">A Slack thread before the holidays</span></div><p class="ins"><b class="x">4</b>Complete the Slack thread. Choose the right phrasal verb. '
      + ua("Кожне слово — один раз. В реченні 3 «it» стоїть між словами: speed it up.") + '</p>'
      '<div class="slack"><b>#dev-team</b> · Thursday, 24 Dec</div>' +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, gap4(i, q), fb("e_%d" % (i + 1))) for i, (q, _) in enumerate(Q4)) + ctl("e") +
      rule("<p><b>Де стоїть it / them?</b> Між дієсловом і up: <i>speed <b>it</b> up · back <b>it</b> up · set <b>it</b> up · clean <b>them</b> up</i>. "
           "Не <s>speed up it</s>. Зі звичайним іменником можна і так, і так: <i>back up the database = back the database up</i>.</p>"
           "<p class='en'>EN: a pronoun (it, them) goes in the middle: <i>back it up</i>, not <i>back up it</i>.</p>"))
H["e"] = "Придумати ідею → came up with. Щось несподівано сталося → came up. Резервна копія → back up."

# 5 get + particle
Q5 = [("On 1 January I always ___ early to open the presents.", ["get up"]), ("OK, enough small talk. Let’s ___ our lesson.", ["get back to"]),
      ("I don’t know the answer now, but I’ll ___ you tomorrow.", ["get back to"]), ("My son and my nephew ___ really well — they play for hours.", ["get along", "get on"]),
      ("It took me two weeks to ___ the flu.", ["get over"]), ("The meeting is finished. Now let’s ___ our work.", ["get on with", "get back to"])]
for i, (_, a) in enumerate(Q5): K["f_%d" % (i + 1)] = a
R5 = ("<p>На уроці ми говорили: <b>get = перехід</b> від точки А до точки Б — стан (<i>I’m getting hungry · I got a little shy</i>) або місце (<i>get to work</i>). "
      "З часткою get отримує нове значення, але ідея руху лишається:</p><ul>"
      "<li><b>get up</b> — встати (з ліжка вгору)</li><li><b>get back to</b> — повернутися до теми; відповісти пізніше: <i>I’ll get back to you.</i></li>"
      "<li><b>get on with</b> — продовжити роботу</li><li><b>get along (with)</b> — ладнати з людьми</li><li><b>get over</b> — пережити, оговтатися (перейти «через» проблему)</li></ul>"
      "<p class='en'>EN: get = moving from A to B. With a particle it gets a new meaning: get up, get back to, get on with, get along with, get over.</p>")
s5 = ('<div class="bsec">Grammar <span class="sub">get + a particle</span></div><p class="ins"><b class="x">5</b>Write the right <b>get</b> phrase. Use the box. '
      + ua("Слова в рамці можна використати більше одного разу.") + '</p>' + rule(R5) +
      '<div class="chips"><span>get up</span><span>get back to</span><span>get on with</span><span>get along</span><span>get over</span></div>' +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", inp("f_%d" % (i + 1), 140)), fb("f_%d" % (i + 1))) for i, (q, _) in enumerate(Q5)) + ctl("f"))
H["f"] = "Повернутися до уроку / відповісти пізніше → get back to. Ладнати → get along. Хвороба → get over."

# 6 Listening (AI Studio)
AUD = ('<div class="aud"><audio controls preload="none" src="../audio/hw-up.mp3" onerror="this.nextElementSibling.style.display=\'block\';this.style.display=\'none\'"></audio>'
       '<div class="pend" style="display:none">🎧 Аудіо зовсім скоро з’явиться тут. Поки зроби інші завдання.</div></div>')
Q6 = [("Jake and Megan work at a defence-tech startup.", "T"), ("The demo for the client is next week.", "F"),
      ("Only two people from the client showed up at the last demo.", "T"), ("Jake wants to give up the idea with drones.", "F"),
      ("Megan has already backed up the database.", "F"), ("They are going to catch up on 4 January.", "T")]
for i, (_, a) in enumerate(Q6): K["g_%d" % (i + 1)] = [a]
Q6b = [("Let’s ___ the sprint before the holidays.", ["wrap up"]), ("The tests are too slow. We need to ___ them ___.", ["speed", "up"]),
       ("Our CTO ___ a new idea last night.", ["came up with"]), ("We want to ___ production next year.", ["scale up"]),
       ("I’ll ___ with the client on Monday.", ["follow up"]), ("Don’t ___ — we’re almost there!", ["give up"])]
for i, (_, a) in enumerate(Q6b):
    if i == 1:
        K["h_2a"] = ["speed"]; K["h_2b"] = ["up"]
    else:
        K["h_%d" % (i + 1)] = a
def gap6(i, q):
    if i == 1:
        parts = q.split("___")
        return parts[0] + inp("h_2a", 80) + parts[1] + inp("h_2b", 50) + parts[2]
    return q.replace("___", inp("h_%d" % (i + 1), 130))
s6 = ('<div class="bsec">Listening <span class="sub">The last stand-up of the year</span></div><p class="ins"><b class="x">6</b>🎧 Megan and Jake have their last stand-up before the holidays. Listen. '
      + ua("Слухай двічі. Перший раз — просто зрозумій, що в них за проблема з демо.") + '</p>' + AUD +
      '<p class="ins"><b class="q">A</b>True (T) or false (F)?</p>' +
      "".join('<div class="row">%d %s &nbsp; %s%s</div>' % (i + 1, q, radios("g_%d" % (i + 1), [("T", "T"), ("F", "F")]), fb("g_%d" % (i + 1))) for i, (q, _) in enumerate(Q6)) + ctl("g", "chkRad") +
      '<p class="ins"><b class="q">B</b>Listen again. Write the words you hear. ' + ua("Слів-підказок немає: пиши те, що почув.") + '</p>' +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, gap6(i, q), fb("h_2a" if i == 1 else "h_%d" % (i + 1))) for i, (q, _) in enumerate(Q6b)) + ctl("h") +
      '<p class="ins"><b class="q">C</b>Your opinion. Megan wants to make the demo shorter, Jake wants to show everything. Who is right, and why? '
      'What would <b>you</b> do as a team lead? Write 3–4 sentences. ' + ua("Почни так: I think Megan / Jake is right because … If I were the team lead, I would …") + '</p>' +
      ta("h_c", "I think … is right because … If I were the team lead, I would …", 100))
H["g"] = "Слухай ще раз початок (про демо) і кінець (про 4 січня)."
H["h"] = "Це phrasal verbs із вправ 1 і 4. У реченні 2 «them» стоїть посередині."

# 7 His own mistakes from 21.12 (why UA + EN)
M7 = [("We can back to our lesson.", ["We can get back to our lesson.", "We can go back to our lesson.", "Let's get back to our lesson.", "Let’s get back to our lesson."],
       "Back — це не дієслово. Потрібне дієслово руху: get back to / go back to.", "back is not a verb: get back to / go back to."),
      ("I have vacation to the end of this year.", ["I'm on vacation until the end of the year.", "I’m on vacation until the end of the year.", "I am on vacation until the end of the year.", "I'm on vacation until the end of this year.", "I’m on vacation until the end of this year."],
       "До якогось часу = until. Бути у відпустці = be on vacation.", "until = up to a time; be on vacation."),
      ("When I wake up in 1st January, I go to the tree.", ["When I wake up on 1st January, I go to the tree.", "When I wake up on 1 January, I go to the tree.", "When I wake up on January 1st, I go to the tree.", "When I wake up on the 1st of January, I go to the tree."],
       "Дата → on: on 1 January, on Christmas Day. In — для місяців і років.", "dates take on: on 1 January; in for months and years."),
      ("I can hear you very good.", ["I can hear you very well."], "Як я чую? → прислівник well. Good — прикметник.", "How do I hear? → well (adverb), not good."),
      ("I'm a little bit shy. (you meant: я застіснявся)", ["I got a little shy.", "I got a little bit shy."], "Зміна стану → get: I got shy. I’m shy = я сором’язливий взагалі.", "a change of state → get: I got shy."),
      ("In my past life I played the saxophone.", ["I used to play the saxophone.", "Back in the day I played the saxophone.", "In my previous life I played the saxophone.", "Back in the day I used to play the saxophone."],
       "Раніше, а тепер ні → used to + дієслово або back in the day. Past life = минуле життя (реінкарнація).", "earlier but not now → used to + verb or back in the day."),
      ("My mom will get a guitar to my son.", ["My mom will get my son a guitar.", "My mom will get a guitar for my son."], "Get кому щось: get my son a guitar або get a guitar for my son. Не to.", "get somebody something / get something for somebody."),
      ("Clean the table after yourself, please. (self-service café)", ["Clean up after yourself, please.", "Please clean up after yourself."], "Забрати за собою посуд — clean up (до кінця, безлад). Clean = вимити.", "take away your mess → clean up; clean = wash.")]
for i, (_, a, _, _) in enumerate(M7): K["m_%d" % (i + 1)] = a
s7 = ('<div class="bsec">Your English <span class="sub">Work with mistakes</span></div><p class="ins"><b class="x">7</b>These sentences are from our lesson (and one from my examples 😉). Correct them. '
      + ua("Під кожним реченням — чому це помилка, українською й англійською. Напиши правильний варіант.") + '</p>' +
      "".join('<div class="row">%d <s class="bad">%s</s><div class="why">🇺🇦 %s<br>🇬🇧 %s</div>%s%s</div>' % (i + 1, q, wu, we, inp("m_%d" % (i + 1), 440), fb("m_%d" % (i + 1))) for i, (q, _, wu, we) in enumerate(M7)) + ctl("m"))
H["m"] = "Прочитай пояснення під реченням. Зміни одне–два слова."

# 8 Own Slack dialogue with a word box
BOX = ["wrap up", "follow up on", "set up", "catch up", "come up with", "speed up", "back up", "get back to"]
AI = ('<div class="card" style="background:#eef4ff;border-color:#c9dbf5">🤖 Спершу напиши <b>свою</b> версію. Якщо потім перевіриш у ChatGPT, '
      '<b>залиш обидві</b>: <i>Моя версія: … / Виправлена (ChatGPT): …</i> Так я побачу, що потренувати на уроці.</div>')
s8 = ('<div class="bsec">Writing <span class="sub">Your own Slack dialogue</span></div><p class="ins"><b class="x">8</b>Write a Slack thread (8–10 messages) between you and your teammate Ashley. '
      'It’s the last day before the holidays. Use at least <b>6</b> phrasal verbs from the box and two abbreviations (FYI, ETA, PTAL, EOD…). '
      + ua("Ситуація: треба закрити спринт, зробити бекап, домовитися про дзвінок після свят і відповісти клієнту. Ти пишеш і за себе, і за Ashley.") + '</p>'
      '<div class="chips">' + "".join("<span>%s</span>" % b for b in BOX) + '</div>'
      '<div class="slack"><b>#dev-team</b> · Ashley: <i>Hey! Are we ready to close the sprint? 🎄</i></div>' + ta("s8", "You: Almost! Let’s wrap up …\nAshley: …", 170) + AI)

# 9 Voice message
s9 = ('<div class="bsec">Speaking <span class="sub">Voice message</span></div><p class="ins"><b class="x">9</b>Record a voice message in Telegram (40–60 seconds): <b>how you finish your work year</b>. '
      'What do you need to wrap up? What came up this year that you didn’t expect? What do you want to speed up or set up next year? '
      + ua("Не читай з листка: зроби план із 3 пунктів і говори своїми словами. Потім можеш перевірити запис у ChatGPT, як ми домовлялися.") + '</p>'
      '<div class="card">📌 Checklist: ☐ 4 phrasal verbs with up ☐ one get phrase (get back to / get on with) ☐ the past for finished things (<i>I set up…, it came up…</i>) ☐ on + date</div>' +
      ta("v9", "I sent it ✅ / my plan: 1) … 2) … 3) …", 60) +
      '<div style="margin-top:20px">%s</div>' % (SELF % "I can guess the meaning of a phrasal verb with up and use 6 of them at work. How well can you do this now?") + FBC)

XJS = VJS + ("window.HINTS=%s;" % json.dumps(H, ensure_ascii=False)) + r"""document.head.insertAdjacentHTML("beforeend",`<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}
.card{border:1px solid #e6d8cc;border-radius:10px;padding:10px 14px;background:#fff;margin:10px 0}.row .fb{display:inline!important;margin:0 4px}
.ph{font-weight:600;color:#c4642a;margin:14px 0 4px}.match2{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:760px){.match2{grid-template-columns:1fr}}.mq,.ma{padding:7px 10px;margin:6px 0;border-radius:8px;background:#fff;border:1px solid #e6d8cc}.ma{background:#fff7ef}.mq input{text-align:center;text-transform:uppercase;font-weight:700}
details.rl{margin:8px 0 12px;border:1.5px dashed #e8894a;border-radius:10px;background:#fffaf6}details.rl summary{cursor:pointer;padding:8px 14px;color:#c4642a;font-weight:600}.rb{padding:2px 16px 10px;font-size:15.5px}.rb .en{color:#555;font-size:14.5px}
.tbl{overflow-x:auto}.tbl table{border-collapse:collapse;width:100%;font-size:15px}.tbl th,.tbl td{border:1px solid #ecd9c8;padding:6px 9px;text-align:left;vertical-align:top}.tbl th{background:#fbeadb}
.why{font-size:14px;color:#5a5f6a;background:#fff8ec;border-left:3px solid #f0b44c;padding:4px 10px;margin:4px 0 6px;border-radius:4px}s.bad{color:#b03a2e}
.aud{margin:10px 0}.aud audio{width:100%;max-width:560px}.pend{background:#fff8ec;border:1px solid #f0c36d;border-radius:8px;padding:10px 14px}
.row .opt{display:inline-flex;align-items:center;gap:4px;margin:0 14px 0 6px}.row .opt input{margin:0}
.fbl{display:block;margin:0 0 14px;padding:10px 14px;border-radius:10px;background:#fff7e6;border:1.5px solid #f0c36d;color:#7a4b00;text-decoration:none}.fbl:hover{background:#ffefcc}
.slack{border-left:4px solid #4a154b;background:#faf7fb;padding:8px 12px;border-radius:6px;margin:8px 0}</style>`);"""
secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6), ("7", s7), ("8", s8), ("9", s9)]
SK = {"a": "vocabulary", "b": "vocabulary", "c": "vocabulary", "d": "grammar:meanings of up", "e": "vocabulary", "f": "grammar:get + particle",
      "g": "listening", "h": "listening", "m": "grammar:Review 21.12"}
h = page("⬆️", "Why UP? Phrasal verbs at work", "HOMEWORK · promised 21.12", "Understand the four meanings of up and use phrasal verbs (wrap up, follow up, set up…) in Slack and in speech.",
         "BP B1 · Homework · Phrasal verbs with up", CODE, secs, K, VOC, extra_js=XJS, skills=SK)
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True); open(OUT, "w").write(h); print("ok hw", len(h))
