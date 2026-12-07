"""B1 1.3 · Homework after lesson 07.12 (Taras). Usage: build_b1_1-3_hw.py OUTDIR CODE
What Vale asked: work on mistakes (07.12), present perfect, words he forgot (1.1), genuine vs authentic,
adjective after sounds/feel/look, rapport chunks (build / establish rapport, follow-up…), + finish Before class 1.3."""
import sys, os, json, random
from bp_page import fb, sel, inp, ta, ctl, SELF, tagged

OUTDIR = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
os.makedirs(OUTDIR, exist_ok=True)
K, WHY = {}, {}
R = random.Random(137)
L = "abcdefghij"
def X(n, l): return '<b class="x">%s</b><b>%s</b> ' % (n, l)
def GUIDE(en, ua): return '<div class="card" style="background:#f4f6ff;border-left:4px solid #5b5fc7;margin:6px 0 14px">🧭 %s<br><span class="hint">🇺🇦 %s</span></div>' % (en, ua)
def fix(prefix, items):
    items = list(items); R.shuffle(items); h = ""
    for i, (wrong, ans, why) in enumerate(items):
        k = "%s_%d" % (prefix, i + 1); K[k] = ans; WHY[k] = why
        h += '<div class="row">%s) <s style="color:#8a93a8">%s</s><br>%s%s</div>' % (L[i], wrong, inp(k, 360, "Correct sentence…"), fb(k))
    return h + ctl(prefix)
def typed(prefix, items, w=160):
    items = list(items); R.shuffle(items); h = ""
    for i, (t, a, why) in enumerate(items):
        k = "%s_%d" % (prefix, i + 1); K[k] = a if isinstance(a, list) else [a]; WHY[k] = why
        h += '<div class="row">%s) %s%s</div>' % (L[i], t.replace("___", inp(k, w, "…")), fb(k))
    return h + ctl(prefix)
def choose(prefix, items, w=170):
    items = list(items); R.shuffle(items); h = ""
    for i, (t, a, opts, why) in enumerate(items):
        k = "%s_%d" % (prefix, i + 1); K[k] = [a]; WHY[k] = why
        o = list(opts); R.shuffle(o)
        h += '<div class="row">%s) %s%s</div>' % (L[i], t.replace("___", sel(k, o, w)), fb(k))
    return h + ctl(prefix)
BQ = ('<div class="card" style="background:linear-gradient(135deg,#eef4ff,#fdf3ff);border:0;margin-bottom:16px">'
      '<div style="font-size:12px;font-weight:700;letter-spacing:.06em;color:#5b6b8c">AFTER OUR LESSON ON 07.12</div>'
      '<div style="font-size:18px;font-weight:700;margin-top:4px">Your mistakes from Monday, the present perfect, and phrases that help you build rapport.</div>'
      '<div class="hint" style="margin-top:6px">🇺🇦 Твої помилки з уроку, present perfect і фрази для знайомства з новою командою.</div></div>')

C1 = [("I use it several years.", ["I’ve been using it for several years.", "I have been using it for several years.", "I've been using it for several years."], "Started in the past and still true → <b>have been + -ing + for</b>."),
      ("I am not finished everything.", ["I haven’t finished everything.", "I have not finished everything.", "I haven't finished everything."], "Result now, not finished yet → <b>haven’t + V3</b>. Not <i>am</i>."),
      ("I plan finish with it tomorrow.", ["I plan to finish it tomorrow."], "<b>plan + to</b> + verb (a plan = future → to)."),
      ("I'm not hearing this word previous.", ["I haven’t heard this word before.", "I haven't heard this word before.", "I have not heard this word before."], "Life experience up to now → <b>haven’t heard … before</b>."),
      ("I never have MacBook.", ["I’ve never had a MacBook.", "I have never had a MacBook.", "I've never had a MacBook."], "Life experience → <b>have never + V3</b>; one MacBook → <b>a</b>."),
      ("You use $20 subscription only?", ["Do you only use the $20 subscription?", "Do you use only the $20 subscription?"], "A question needs <b>do</b> before you."),
      ("Not people can listen.", ["Not everyone can listen.", "Not everybody can listen."], "не всі = <b>not everyone</b>."),
      ("I put some fruits for my children.", ["I put some fruit for my children."], "<b>fruit</b> is usually uncountable: some fruit.")]
s1 = (BQ + GUIDE("Your own sentences from Monday. Write the whole correct sentence.", "Твої речення з понеділка. Напиши правильне речення повністю.") +
      '<p class="ins">' + X(1, "A") + '<b>Clean your English.</b> Correct the sentences.</p>' + fix("c1", C1))

def V(*xs):
    out = []
    for x in xs:
        out += [x, x.replace("’", "'")]
        if x.startswith("’"): pass
    return list(dict.fromkeys(out))
def H(base):  # have/’ve variants: "finished" -> ’ve finished / have finished
    return V("’ve " + base, "have " + base)
PF = [("I ___ (finish) the report. You can check it now.", H("finished"), "Результат зараз → <b>have + V3</b>: have finished."),
      ("She ___ (lose) her keys. She can’t get into the office.", V("’s lost", "has lost"), "he / she / it → <b>has</b> + V3: has lost."),
      ("I ___ (never / have) a MacBook.", H("never had"), "Досвід → <b>have never + V3</b>. have – had – <b>had</b>."),
      ("We ___ (just / ship) the new version!", H("just shipped"), "Свіжа новина → <b>have just + V3</b>."),
      ("I ___ (not / start) the migration yet.", V("haven’t started", "have not started"), "Заперечення → <b>haven’t + V3</b> … yet."),
      ("This week our team ___ (close) twelve tickets.", V("’s closed", "has closed"), "Тиждень триває → present perfect. team = it → <b>has</b>."),
      ("I ___ (know) Andriy for ten years.", H("known"), "Як довго + дієслово стану → <b>have known</b> (не -ing). know – knew – <b>known</b>."),
      ("I ___ (use) Claude since 2023.", H("been using") + H("used"), "since + досі → <b>have been using</b> (або have used)."),
      ("___ you ever ___ (work) for a US company?", None, None)]
pf = ""
n = 0
for t, a, why in PF:
    if a is None:
        k1, k2 = "pf_q1", "pf_q2"; K[k1] = ["Have", "have"]; K[k2] = ["worked"]
        WHY[k1] = "Питання: <b>Have</b> + you + ever + V3."; WHY[k2] = "work – worked – <b>worked</b>."
        pf += '<div class="row">%s) %s you ever %s (work) for a US company?%s%s</div>' % (L[n], inp(k1, 80, "…"), inp(k2, 110, "…"), fb(k1), fb(k2)); n += 1; continue
    k = "pf_%d" % (n + 1); K[k] = a; WHY[k] = why
    pf += '<div class="row">%s) %s%s</div>' % (L[n], t.replace("___", inp(k, 170, "…")), fb(k)); n += 1
TX = [("tx1", "close", H("closed"), "This week = тиждень ще триває → present perfect."),
      ("tx2", "fix", ["fixed"], "Yesterday = конкретний час → past simple."),
      ("tx3", "find", ["found"], "on Monday → past simple. find – <b>found</b>."),
      ("tx4", "not / start", V("haven’t started", "have not started"), "yet → present perfect, заперечення."),
      ("tx5", "change", ["changed"], "last night → past simple."),
      ("tx6", "work", H("been working") + H("worked"), "for two years + досі → <b>have been working</b>."),
      ("tx7", "never / see", H("never seen"), "Досвід до зараз → <b>have never seen</b>. see – saw – <b>seen</b>."),
      ("tx8a", "", ["Have", "have"], "Питання в present perfect: <b>Have</b> you ever…"),
      ("tx8b", "use", ["used"], "<b>used</b> (V3)."),
      ("tx9", "try", ["tried"], "last Friday → past simple."),
      ("tx10", "save", ["saved"], "Історія в минулому (last Friday) → past simple.")]
for k, v, a, w in TX: K[k.replace('tx', 'tx_')] = a; WHY[k.replace('tx', 'tx_')] = w
def G(k, v, w=150): return inp(k, w, "…") + (' <span class="hint">(%s)</span>' % v if v else "") + fb(k)
TXT = {k: G(k.replace('tx', 'tx_'), v) for k, v, a, w in TX}
txt = ('<div class="card" style="background:#fff;line-height:2.3">'
       '<b>#team-platform · Slack</b><br>'
       'Hi team, quick update 👋 This week I %(tx1)s four tickets. Yesterday I %(tx2)s the payment bug that we %(tx3)s on Monday. '
       'I %(tx4)s the migration yet, because the client %(tx5)s the requirements last night. '
       'I %(tx6)s on this project for two years, and I %(tx7)s so many changes in one week! 😅 '
       'By the way, %(tx8a)s you ever %(tx8b)s the new logging tool? I %(tx9)s it last Friday and it %(tx10)s me a lot of time.</div>') % TXT

def HV(*xs): return V(*xs)
DLG = [
 ("dga", "☕ Stand-up, Monday morning", "Olena, PM · Taras", [
   ("Olena", "Morning, Taras! %s the payment fix?", ("you / finish", HV("Have you finished", "have you finished"), "Статус на зараз, без часу → <b>Have you finished…?</b>")),
   ("Taras", "Almost. I %s the bug on Friday, but I %s it yet.", ("find", ["found"], "on Friday → past simple."), ("not / test", HV("haven’t tested", "have not tested"), "yet → <b>haven’t tested</b>.")),
   ("Olena", "You %s “almost” on Friday too 😏", ("say", ["said"], "on Friday → past simple. say – <b>said</b>.")),
   ("Taras", "I know, I know. But this time I %s the tests already. Integrity, remember?", ("write", HV("’ve written", "have written"), "already → present perfect. write – wrote – <b>written</b>.")),
   ("Olena", "Sounds %s. I’ll believe it when I see it 😄", ("good / well", ["good"], "<b>sounds + adjective</b>: sounds good."))]),
 ("dgb", "👋 Slack huddle with a new colleague", "Mike (US) · Taras", [
   ("Mike", "Hi, I’m Mike. I %s the platform team.", ("just / join", HV("’ve just joined", "have just joined"), "Свіжа новина → <b>have just joined</b>.")),
   ("Taras", "Welcome! How long %s with .NET?", ("you / work", HV("have you been working", "have you worked"), "How long + досі → <b>have you been working</b>.")),
   ("Mike", "About six years. Before that I %s at a fintech start-up in Austin.", ("work", ["worked"], "Закінчений період (before that) → past simple.")),
   ("Taras", "Really? I %s to Texas. What was it like?", ("never / be", HV("’ve never been", "have never been"), "Досвід → <b>have never been</b>.")),
   ("Mike", "Hot. And my boss %s us do demos every Friday at 6 pm.", ("make", ["made"], "Історія в минулому → <b>made</b>.")),
   ("Taras", "Wow. That’s a real can-do %s… or a can’t-go-home one 😅", ("установка", ["attitude"], "<b>a can-do attitude</b>."))]),
 ("dgc", "🌙 1:1 with your team lead", "Andriy, team lead · Taras", [
   ("Andriy", "Taras, you look tired. %s at all this week?", ("you / sleep", HV("Have you slept", "have you slept"), "this week триває → <b>Have you slept…?</b>")),
   ("Taras", "Not much. I %s on my side hustle every night since Monday.", ("work", HV("’ve been working", "have been working"), "since Monday + досі → <b>have been working</b>.")),
   ("Andriy", "Your Telegram bot? How many users %s so far?", ("it / get", HV("has it got", "has it gotten", "has it had"), "so far = до цього моменту → <b>has it got</b>.")),
   ("Taras", "Twelve. Eleven of them are my relatives.", None),
   ("Andriy", "Ha! That’s real %s. When %s it?", ("цілеспрямованість", ["determination"], "determined → <b>determination</b>."), ("you / launch", HV("did you launch"), "When…? = питання про час → <b>did you launch</b>.")),
   ("Taras", "I %s it last month. Don’t laugh, it’s growing!", ("launch", ["launched"], "last month → past simple."))]),
 ("dgd", "🎤 Call with a US recruiter", "Sarah, recruiter · Taras", [
   ("Sarah", "So, Taras, %s a team?", ("you / ever / lead", HV("have you ever led"), "ever = досвід → <b>have you ever led</b>. lead – led – <b>led</b>.")),
   ("Taras", "Yes, I %s a team lead for two years at my previous company.", ("be", ["was"], "Попередня компанія — закінчено → <b>was</b>.")),
   ("Sarah", "Great. And why %s ?", ("you / leave", HV("did you leave"), "Питання про конкретну подію в минулому → <b>did you leave</b>.")),
   ("Taras", "I %s! They %s me a counteroffer, so I stayed.", ("not / leave", HV("didn’t leave", "did not leave"), "Past simple, заперечення → <b>didn’t leave</b>."), ("make", ["made"], "make – <b>made</b>.")),
   ("Sarah", "Interesting… So you %s your current job for how long?", ("have", HV("’ve had", "have had"), "Досі ця робота + for how long → <b>have had</b>.")),
   ("Taras", "Five years. But I’m %s in a new challenge — and I don’t sound arrogant, right? 😇", ("щиро", ["genuinely"], "<b>genuinely</b> interested = щиро зацікавлений (adverb before adjective)."))])]
dlg_html = ""
for pre, title, who, lines in DLG:
    n = 0; body = ""
    for line in lines:
        sp, text = line[0], line[1]
        gaps = [g for g in line[2:] if g]
        fields = []; fbs = ""
        for hint, ans, why in gaps:
            n += 1; k = "%s_%d" % (pre, n); K[k] = ans; WHY[k] = why
            fields.append(inp(k, 160, "(" + hint + ")")); fbs += fb(k)
        body += '<div class="row" style="line-height:2.2"><b>%s:</b> %s%s</div>' % (sp, text % tuple(fields) if fields else text, fbs)
    dlg_html += ('<div class="card" style="background:#fff;margin-top:12px"><div style="font-weight:700">%s</div><div class="hint" style="margin-bottom:6px">%s</div>%s%s</div>'
                 % (title, who, body, ctl(pre)))

s2 = ('<div class="card" style="background:#fbfbfd"><b>Present perfect = past + now.</b> <b>have / has + V3.</b> Use it when:'
      '<ul style="margin:6px 0 0;padding-left:20px;line-height:1.7"><li><b>result now</b> → <i>I’ve lost my keys</i> (I can’t get in).</li>'
      '<li><b>life experience</b>: ever, never → <i>I’ve never had a MacBook.</i></li>'
      '<li><b>recent news</b>: just, already, yet → <i>I’ve just started.</i></li>'
      '<li><b>unfinished time</b>: today, this week, this year → <i>I’ve finished two tasks this week.</i></li>'
      '<li><b>how long</b> + for / since → <i>I’ve been using it for years.</i></li></ul>'
      '<p style="margin:8px 0 0">There is <b>when</b> (yesterday, in 2021, last week, ago) → <b>past simple</b>.</p>'
      '<span class="hint">🇺🇦 Present perfect — статус на зараз. Є «коли» — past simple.</span>' +
      '<p style="margin:8px 0 0">📘 <a href="https://villevian.github.io/bp-a2plus/open/present-perfect.html" target="_blank"><b>All the rules: Present Perfect</b></a></p></div>' +
      '<p class="ins">' + X(2, "A") + '<b>Fill in the gaps.</b> Write the verb in the <b>present perfect</b>.</p>' + pf + ctl("pf") +
      '<p class="ins" style="margin-top:22px">' + X(2, "B") + '<b>Past simple or present perfect?</b> Read your Slack update and write the verbs in the right form.</p>' + txt + ctl("tx") +
      '<p class="ins" style="margin-top:22px">' + X(2, "C") + '<b>Work dialogues.</b> Read the dialogues and write the verbs in the <b>past simple</b> or <b>present perfect</b>. Some gaps need a word from our lessons: the Ukrainian hint is in the box. Then read each dialogue aloud — both roles.</p>' + dlg_html +
      '<p class="ins" style="margin-top:22px">' + X(2, "D") + 'Now about <b>you</b>. Write 3 true sentences: one with <b>this week</b>, one with <b>never</b>, one with <b>for … years</b>. Then one sentence with <b>yesterday</b>.</p>' +
      ta("c2", "This week I’ve … · I’ve never … · I’ve been … for … years. · Yesterday I …", 80))

W3 = [("Hiding a bug from the client shows a lack of ___ (доброчесність).", "integrity", "integrity = being honest and having strong principles."),
      ("She never gives up. She has real ___ (цілеспрямованість).", "determination", "determined → <b>determination</b>."),
      ("Nobody wanted the project, but he said “I’ll do it!” That’s a can-do ___ .", "attitude", "<b>a can-do attitude</b> = «все можливо, зроблю»."),
      ("No budget, no time, but she found a way. She’s very ___ (винахідлива).", "resourceful", "resource + <b>-ful</b>."),
      ("After the meetup I felt really ___ (натхненний) and started a new project.", "inspired", "inspire → <b>inspired</b> (how you feel → -ed)."),
      ("My small Telegram bot is my ___ (підробіток, свій проєкт).", ["side hustle", "a side hustle"], "<b>a side hustle</b> = свій проєкт крім основної роботи.")]
G3 = [("She asked about my trip and really listened. Her interest was ___ .", "genuine", ["genuine", "authentic", "fake"], "<b>genuine</b> = real, sincere (about feelings, people). Opposite: fake."),
      ("This is an ___ Italian recipe from Naples.", "authentic", ["authentic", "genuine", "fake"], "<b>authentic</b> = original, traditional (recipes, places, art)."),
      ("He kept asking about my salary. It felt a bit ___ .", "intrusive", ["intrusive", "genuine", "confident"], "<b>intrusive</b> = занадто особисте, нав’язливе."),
      ("She told the CEO his strategy was wrong on her first day. She came across as ___ .", "arrogant", ["arrogant", "confident", "genuine"], "Criticising before you know people → <b>arrogant</b>."),
      ("He spoke calmly about his experience and asked questions. He seemed ___ , not arrogant.", "confident", ["confident", "intrusive", "arrogant"], "Calm + interested in others → <b>confident</b>.")]
s3 = ('<p class="ins">' + X(3, "A") + '<b>Words you forgot on Monday.</b> Write the word from memory.</p>' + typed("w3", W3, 170) +
      '<p class="ins" style="margin-top:20px">' + X(3, "B") + '<b>genuine, authentic, arrogant…</b> Choose the best word.</p>' + choose("g3", G3, 150) +
      '<p class="ins" style="margin-top:20px">' + X(3, "C") + '<b>Make them yours.</b> Choose <b>3 words</b> from 3A–3B and write one true sentence with each about <b>your</b> work or life. Use the present perfect in at least one.</p>' +
      ta("c3", "I’ve always tried to keep my integrity, for example … · My side hustle is … · I think … sounds arrogant because …", 80))

A4 = [("Your plan sounds ___ .", "good", ["good", "well"], "After <b>sound, look, feel, taste, smell, seem</b> → adjective (good), not adverb."),
      ("You speak English really ___ .", "well", ["well", "good"], "How you <b>do</b> something → adverb: speak <b>well</b>."),
      ("I feel ___ today, thanks!", "great", ["great", "greatly"], "feel + adjective."),
      ("This coffee tastes ___ .", "amazing", ["amazing", "amazingly"], "taste + adjective."),
      ("She looked ___ before the interview.", "nervous", ["nervous", "nervously"], "look (= seem) + adjective."),
      ("He answered the questions ___ .", "confidently", ["confidently", "confident"], "answered <b>how</b>? → adverb (-ly).")]
SIT4 = [("Your PM: “Let’s release on Friday at 6 pm.”", "That sounds risky! How about Thursday morning?"),
        ("A colleague shows you the new dark-mode UI.", "It looks great! / It looks really clean."),
        ("After a 3-hour meeting your team lead asks: “How are you?”", "I feel exhausted, to be honest. / I feel a bit tired."),
        ("Someone brings homemade borscht to the office.", "It smells amazing! / It tastes delicious."),
        ("Your new colleague seems quiet on the first call.", "She seems a bit nervous. Let’s make her feel welcome."),
        ("You explain your idea and the CTO replies quickly with numbers.", "He answered confidently. / He explained it clearly.")]
sit4 = ""
for n, (sit, mdl) in enumerate(SIT4, 1):
    sit4 += ('<div class="row">%s) %s<br>%s<button class="btn l" style="padding:2px 10px" onclick="model(\'m4_%d\')">Model answer</button>'
             '<div class="model" id="m4_%d">%s</div></div>') % (L[n - 1], sit, ta("c4_%d" % n, "It sounds … / It looks … / I feel … / He …ly", 40), n, n, mdl)
s4 = ('<div class="card" style="background:#fbfbfd"><b>sound / look / feel / taste / smell / seem + adjective</b>: <i>Sounds good! You look tired. I feel great.</i> = <b>what it is like</b> (a state).<br>'
      '<b>action verb + adverb</b>: <i>speak well, answer confidently</i> = <b>how</b> you do it. <span class="hint">🇺🇦 Звучить добре = sounds <b>good</b> (не well). Стан → прикметник, дія → прислівник.</span></div>' +
      '<p class="ins">' + X(4, "A") + '<b>React like a native.</b> Write a short natural reaction to each situation. Use <b>sound / look / feel / taste / smell / seem + adjective</b> — and in the last one an <b>adverb</b>.</p>' + sit4 +
      '<p class="ins" style="margin-top:20px">' + X(4, "B") + '<b>Explain the rule in your own words</b> (English or Ukrainian): why do we say <i>It sounds good</i> but <i>He speaks well</i>?</p>' + ta("c4why", "Because after sound / look / feel …", 50))

BANK = [("Start the conversation", ["Hi, I don’t think we’ve met. I’m Taras.", "How’s your first week going?", "How are you settling in?", "So, what brings you to…?"]),
        ("Ask about them", ["What are you working on at the moment?", "How long have you been working here?", "What did you do before you joined?", "Where are you based?"]),
        ("Find common ground", ["Oh, you lived in Tokyo? So did I!", "Really? I’ve always wanted to go there.", "Me too! / Same here.", "We have something in common, then."]),
        ("Follow-up questions", ["Really? What was it like?", "How did you get into that?", "What do you like most about it?", "And how did it go?"]),
        ("Make a suggestion", ["How about grabbing a coffee after the stand-up?", "Why don’t we have a quick call tomorrow?", "Shall we sit together at lunch?", "Let’s catch up next week."]),
        ("When there’s a silence", ["By the way, have you tried…?", "Have you been to any meetups here?", "Any plans for the weekend?"]),
        ("Finish nicely", ["It was great talking to you.", "Nice to meet you, see you at the retro!", "Let me know if you need anything."])]
OK = [("How long have you been working here?", "OK", "Safe and open: about work, about them."),
      ("How much do you earn?", "Not OK", "Money is too personal at a first meeting → intrusive."),
      ("What are you working on at the moment?", "OK", "Classic rapport question at work."),
      ("Are you married? Do you have kids?", "Not OK", "Family is private. Wait until they talk about it themselves."),
      ("Any plans for the weekend?", "OK", "Light, friendly small talk."),
      ("Why did you leave your last job?", "Not OK", "At a first meeting it sounds like an interview → can feel intrusive."),
      ("How about grabbing a coffee after the stand-up?", "OK", "A suggestion → <b>How about + -ing</b>."),
      ("What do you think about politics?", "Not OK", "Avoid politics and religion with new colleagues.")]
FU5 = [("I lived in Tokyo for two years.", "Really? What was it like?", ["Really? What was it like?", "OK. I live in Kyiv.", "Why?"], "Open follow-up about <b>them</b>."),
       ("I’ve just moved to the platform team.", "Oh, nice! How are you settling in?", ["Oh, nice! How are you settling in?", "I know.", "Do you like it?"], "Show interest + open question."),
       ("I worked at a fintech start-up before.", "Interesting! How did you get into fintech?", ["Interesting! How did you get into fintech?", "Start-ups are a waste of time.", "Was it a start-up?"], "<b>How did you get into…?</b> = як ти прийшов у…"),
       ("We had a release last night.", "Oh! And how did it go?", ["Oh! And how did it go?", "I also had a release.", "You should sleep more."], "Ask about their experience first.")]
D5 = [("Alex: “I hear you lived in Tokyo.” — Beata: “Yes, in Suidobashi.” — Alex: “Oh, really? ___ were you there?”", ["how long"], "Follow-up about time: <b>How long were you there?</b>"),
      ("Beata: “Five years.” — Alex: “Wow! I was there too, but only 18 months.” — Beata: “Really? So we have something in ___!”", ["common"], "<b>have something in common</b> = спільне."),
      ("Beata: “What did you do there?” — Alex: “I taught English.” — Beata: “That sounds ___! Did you enjoy it?”", ["interesting", "great", "fun", "amazing", "good"], "<b>That sounds + adjective</b> (not -ly)."),
      ("Alex: “Let’s grab a coffee later and talk about Japan.” — Beata: “Great idea! How ___ after lunch?”", ["about"], "<b>How about…?</b> = suggestion."),
      ("Beata: “It was great ___ to you, Alex.”", ["talking"], "<b>great talking to you</b> (+ -ing).")]
RR = [("You meet a new colleague and it’s easy to talk. You quickly build ___ .", "rapport", ["rapport", "relationships"], "<b>rapport</b> = good, easy contact, mutual understanding (always positive)."),
      ("We have good working ___ with our clients in the US.", "relationships", ["relationships", "rapport"], "<b>relationship(s)</b> = long-term connection; can be good or bad."),
      ("She has a difficult ___ with her ex-boyfriend.", "relationship", ["relationship", "rapport"], "Bad, personal → <b>relationship</b>, never rapport."),
      ("Asking follow-up questions is a quick way to establish ___ .", "rapport", ["rapport", "relationship"], "<b>build / establish rapport</b>.")]
C5 = [("On my first day I want to make a good first ___ .", "impression", "<b>make a good first impression</b>."),
      ("Ask a ___-up question to show you’re listening.", ["follow"], "<b>a follow-up question</b> (also: a follow-up email / call / task)."),
      ("Don’t just answer. Ask something back to keep the conversation ___ .", ["going"], "<b>keep the conversation going</b>."),
      ("People like you more when you show genuine ___ in them.", ["interest"], "<b>show genuine interest in</b> someone."),
      ("Talking only about your achievements can come ___ as arrogant.", ["across"], "<b>come across as</b> = справляти враження.")]
ok5 = ""
for i, (q, a_, why) in enumerate(OK):
    k = "ok5_%d" % (i + 1); K[k] = [a_]; WHY[k] = why
    ok5 += '<div class="row">%s) <i>%s</i> %s%s</div>' % (L[i], q, sel(k, ["OK", "Not OK"], 110), fb(k))
fu5 = ""
for i, (q, a_, opts, why) in enumerate(FU5):
    k = "fu5_%d" % (i + 1); K[k] = [a_]; WHY[k] = why
    o = list(opts); R.shuffle(o)
    fu5 += '<div class="row">%s) Colleague: <i>“%s”</i><br>%s%s</div>' % (L[i], q, sel(k, o, 330), fb(k))
d5 = ""
for i, (t, a_, why) in enumerate(D5):
    k = "d5_%d" % (i + 1); K[k] = a_; WHY[k] = why
    d5 += '<div class="row">%s) %s%s</div>' % (L[i], t.replace("___", inp(k, 120, "…")), fb(k))
REW = [("“I’ve worked on three projects like this, so I already know what’s wrong with yours.”",
        "“I’ve worked on a few similar projects, so I hope I can help. Could you tell me how the project has gone so far?”"),
       ("“I don’t really need an onboarding. I can start coding today.”",
        "“Thanks for the onboarding plan! I’d love to start coding soon – who should I ask if I get stuck?”"),
       ("“At MediLink we did this much better.”",
        "“At MediLink we tried a different approach – I’m happy to share it if it’s useful. How do you usually do it here?”")]
rew = ""
for n, (bad, good) in enumerate(REW, 1):
    rew += ('<div class="row"><b>%d.</b> In the style of Option B: <i>%s</i><br>%s'
            '<button class="btn l" style="padding:2px 10px" onclick="model(\'m5r_%d\')">Model answer</button>'
            '<div class="model" id="m5r_%d">%s</div></div>') % (n, bad, ta("c5r_%d" % n, "Same idea, but confident and friendly: …", 50), n, n, good)
s5 = ('<div class="card" style="background:#fbfbfd"><b>Rapport toolkit.</b> Read it aloud. Choose <b>2 phrases from each group</b> you’ll really use. <span class="hint">🇺🇦 Що питати, щоб розмова не зупинялась.</span>' +
      "".join('<p style="margin:8px 0 0"><b>%s</b><br>%s</p>' % (h, " · ".join("<i>%s</i>" % x for x in xs)) for h, xs in BANK) + '</div>' +
      # ANALYSE
      '<p class="ins" style="margin-top:20px">' + X(5, "A") + '<b>Analyse.</b> Watch Option A again (from the start). Find <b>3 things Beata does</b> to build rapport with Alex and Jessica. For each: <b>what</b> she does → <b>why</b> it works. Then: what is the <b>one</b> mistake in Option B that made Jessica think she was arrogant?</p>' +
      '<p class="hint">Watch: <a href="https://www.youtube.com/watch?v=YsZWUt4CO60" target="_blank">1.3.2 First impressions</a></p>' +
      ta("c5an", "1 She asks Alex about … → it works because … · 2 … · 3 … · In Option B, her main mistake was …", 110) +
      # EVALUATE
      '<p class="ins" style="margin-top:20px">' + X(5, "B") + '<b>Evaluate.</b> A new colleague asks you at your first meeting: ' + " · ".join("<i>%s</i>" % q for q, a_, w in OK) + '. Which <b>two</b> would you never ask, and <b>why</b>? Which is the <b>best</b> one? 5–6 sentences, or a 1-minute Telegram voice message.</p>' +
      ta("c5a", "I would never ask “…” because it might sound intrusive. In my experience … The best question is “…” because …", 90) +
      # CREATE (transform)
      '<p class="ins" style="margin-top:20px">' + X(5, "C") + '<b>Rewrite Beata.</b> These lines sound like Beata in Option B — arrogant. Keep the <b>idea</b> and her <b>experience</b>, but make each line <b>confident, not arrogant</b>: add interest in <b>them</b> and a question. Then compare with the model.</p>' + rew +
      # APPLY
      '<p class="ins" style="margin-top:20px">' + X(5, "D") + '<b>Your follow-up.</b> React and ask <b>your own</b> open follow-up question. Try to use the present perfect in at least two.</p>' +
      "".join('<div class="row">%s) Colleague: <i>“%s”</i><br>%s</div>' % (L[i], q, ta("fu5w_%d" % (i + 1), "Really? … How long have you …? / What was it like?", 40)) for i, (q, a_, o, w) in enumerate(FU5 + [("I’ve been working remotely for three years.", "", [], ""), ("I’m a bit nervous, it’s my first week.", "", [], "")])) +
      # rapport vs relationship
      '<p class="ins" style="margin-top:20px">' + X(5, "E") + '<b>rapport or relationship?</b> <span class="hint"><b>rapport</b> = good, easy contact (always positive): <i>build / establish rapport</i>. <b>relationship</b> = long-term, good or bad: <i>a good working relationship, a difficult relationship</i>.</span> Write <b>one true sentence</b> with each word about your work.</p>' +
      ta("c5d", "With my new team lead I built rapport quickly because … · I have a good working relationship with …", 60) +
      # CREATE (own script + voice)
      '<p class="ins" style="margin-top:20px">' + X(5, "F") + '<b>Create: your first 5 minutes.</b> Monday, your first video call with a new US team (your buddy Mike, the CTO, two developers). Write your plan for the first 5 minutes: how you introduce yourself (confident, not arrogant), <b>3 questions</b> you’ll ask, one <b>follow-up</b>, one <b>suggestion</b> (<i>How about…?</i>). Use at least 4 phrases from the toolkit and 2 sentences in the present perfect. Then <b>record it as a Telegram voice message</b> without reading.</p>' +
      ta("c5", "Hi everyone, I’m Taras. I’ve been working with .NET for 8 years … Mike, how long have you … ? … How about …?", 120))

s6 = ('<p class="ins">' + X(6, "A") + '<b>Finish Before class 1.3.</b> You didn’t do these parts yet:</p>'
      '<div class="card" style="background:#fbfbfd"><a href="flip.html" target="_blank"><b>Open Before class 1.3 →</b></a><ul style="margin:6px 0 0;padding-left:20px;line-height:1.7">'
      '<li><b>1A</b> Clean your English (4 sentences left)</li><li><b>5B</b> Question word order</li><li><b>5C</b> Your 5 questions for a first video call</li>'
      '<li><b>6A</b> Voice message: one interview story, 2 minutes, no reading</li></ul></div>' +
      '<p class="ins" style="margin-top:20px">' + X(6, "B") + '<b>Voice message</b> (Telegram, about 1 minute): tell me about something you’ve wanted for years (like your PlayStation 😉). Use <b>I’ve wanted / I’ve been thinking about / I’ve never had</b>.</p>' +
      inp("c6", 300, "Sent? What did you say?") +
      '<div style="margin-top:20px">%s</div>' % (SELF % "How confident are you with the present perfect now?"))

VOC = [("Building rapport", ["build rapport", "establish rapport", "rapport ≠ relationship", "How about + -ing?", "have something in common", "make a good first impression", "keep the conversation going", "show genuine interest in", "a follow-up question", "come across as", "catch up"]),
       ("People", [("genuine", "щирий, справжній"), ("authentic", "автентичний, оригінальний"), ("arrogant", "зарозумілий"), ("confident", "впевнений"), ("intrusive", "нав’язливий"), ("pushy", "настирливий")]),
       ("From 1.1", [("integrity", "доброчесність"), ("determination", "цілеспрямованість"), ("a can-do attitude", "«все зроблю»"), ("resourceful", "винахідливий"), ("inspired", "натхненний"), ("side hustle", "підробіток, свій проєкт")])]
for _g in VOC: R.shuffle(_g[1])
for _k in [k for k in K if k.split('_')[0] in ('ok5', 'fu5', 'rr5', 'd5', 'r5', 'a4')]: K.pop(_k); WHY.pop(_k, None)
XJS = "window.WHY=" + json.dumps(WHY, ensure_ascii=False) + ";"
html = tagged({"c1": "grammar:Review 07.12", "pf": "grammar:Present perfect", "tx": "grammar:Present perfect vs past simple", "dga": "grammar:Present perfect vs past simple", "dgb": "grammar:Present perfect vs past simple", "dgc": "grammar:Present perfect vs past simple", "dgd": "grammar:Present perfect vs past simple", "w3": "vocabulary", "g3": "vocabulary"})(
    "1.3", "Building rapport", "HOMEWORK",
    "After the lesson: correct your mistakes, practise the present perfect and the phrases that build rapport.",
    "BP B1 1.3 Building rapport · Homework", CODE,
    [("1 Mistakes", s1), ("2 Present perfect", s2), ("3 Words", s3), ("4 Sounds good", s4), ("5 Rapport", s5), ("6 Finish & voice", s6)], K, VOC, extra_js=XJS)
open(os.path.join(OUTDIR, "hw.html"), "w").write(html)
print("ok", OUTDIR)
