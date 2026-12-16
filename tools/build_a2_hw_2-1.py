"""Business Partner A2 · 2.1 Orders and deliveries — HOMEWORK after the 14 Dec lesson (Maryna).
The lesson covered 1–3 only (online orders, Nova Poshta text, verb or noun). No countable/uncountable grammar here — that is the next lesson.
Through-line: December at BrightCode. Kateryna (HR) asks Maryna (PM) to order New Year gift boxes for the team; supplier Smart Box (Dmytro).
Scaffolding: recognition -> controlled recall (first letter) -> guided production (model, starters, word bank) -> free voice message; model answers behind a 5-word gate.
Audio: ../audio/2-1-hw-1.mp3 and 2-1-hw-2.mp3 (Google AI Studio, scripts below = SCRIPT1 / SCRIPT2).
Usage: python3 build_a2_hw_2-1.py OUT.html [STUDENT_CODE]
"""
import sys, os
from bp_page import page, fb, sel, inp, ta, ctl, radios, SELF
from vocab_a2 import lesson
import vcard
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
ACC, ACC2, DARK, GR2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
_, LG = lesson("2.1")
LESSON = [("From our lesson", [
    ("place an order", "зробити замовлення", "ask a shop or company for products and pay", "Maryna places an order for twenty gift boxes.", ["order online", "a big order"]),
    ("a courier", "кур’єр", "a person who brings parcels to your door or office", "The courier delivers the boxes on Tuesday.", ["a courier service"]),
    ("a branch", "відділення", "one office of a big company in a city", "I collect my parcels at the Nova Poshta branch.", ["the nearest branch"]),
    ("at checkout", "під час оформлення замовлення", "the last step when you buy online and pay", "Choose Nova Poshta at checkout.", ["go to checkout"]),
    ("choose", "обирати", "take one thing from many", "I always choose a parcel locker.", ["choose a gift", "choose a delivery"]),
    ("pack", "пакувати", "put things in a box", "The supplier packs the boxes on Monday.", ["pack a parcel"]),
    ("track a parcel", "відстежувати посилку", "see where your parcel is now (in the app)", "I track my parcels in the Nova Poshta app.", ["a tracking number"]),
    ("the busiest month", "найбільш завантажений місяць", "the month with the most work", "December is the busiest month for deliveries.", ["busy → the busiest"]),
])]
H1 = [("have you got a minute?", "маєш хвилинку?", "a polite question: can we talk now?", "Maryna, have you got a minute?", ["Sure, what’s up?"]),
      ("remote", "віддалено (не в офісі)", "people who work from home", "Five people on our team work remote.", ["work remotely", "a remote team"]),
      ("a gift box", "подарунковий бокс", "a box with a few small gifts inside", "Every gift box has tea and chocolate.", ["order gift boxes"]),
      ("by the 24th", "до 24-го (не пізніше)", "not later than this date", "The gifts need to be here by the 24th.", ["by Friday"]),
      ("You’re a star!", "Ти зірка! / Ти молодець!", "a friendly way to say thank you", "Thank you, Maryna! You’re a star!", ["Thanks a lot!"])]
H2 = [("… speaking", "… слухає (так відповідають на дзвінок)", "how you answer a work call", "Smart Box, Dmytro speaking.", ["This is Maryna from BrightCode."]),
      ("let me check", "зараз перевірю", "you look at the information before you answer", "The notebooks? Let me check.", ["Just a second."]),
      ("that’s late", "це пізно", "the date is not good, we need it earlier", "The 22nd? Hmm, that’s late.", ["too late for us"]),
      ("instead", "замість (цього)", "one thing in place of another thing", "Can you put a calendar in the box instead?", ["instead of a notebook"]),
      ("a tracking number", "номер для відстеження", "the number you use in the app to find your parcel", "You get a tracking number in the app.", ["track a parcel"])]
GROUPS = [LG[0]] + LESSON + [("Helpful words · audio 1", H1), ("Helpful words · audio 2", H2)]
VOC, VJS = vcard.build(GROUPS, ACC, ACC2, DARK, show_uk=True)
IDX = {}; _n = 0
for _, items in GROUPS:
    for it in items: IDX[it[0]] = _n; _n += 1
def ua(t): return '<span class="ua">🇺🇦 %s</span>' % t
def helpful(items):
    return ('<div class="vg" style="margin:12px 0;padding:10px 14px;background:#fffbea;border:1px solid #f1e3a6;border-radius:10px;max-width:620px">'
            '<b>📌 Helpful words for this audio</b> <span class="hint">(new words — tap a word for the card)</span><div style="margin-top:6px;line-height:2">' +
            "".join('<span style="display:inline-block;margin-right:12px"><a class="vw" data-i="%d">%s</a> <span class="hint">%s</span></span>' % (IDX[e], e, u) for e, u, *_ in items) + '</div></div>')
def audio(title, f, lines=None):
    tx = ""
    if lines:
        tx = ('<details class="atx"><summary>📄 Аудіо не грає? Прочитай діалог</summary><div style="margin:8px 0 0 6px;line-height:1.7">%s</div></details>'
              % "".join("<div><b>%s:</b> %s</div>" % l for l in lines))
    return ('<div style="margin:10px 0"><b>🎧 %s</b><br><audio controls preload="metadata" style="width:100%%;max-width:560px" src="../audio/%s" '
            'onerror="var d=this.parentNode.querySelector(\'.atx\');if(d)d.open=true"></audio>%s</div>') % (title, f, tx)
def gap(k, first, w=120): return '<b>%s</b>%s' % (first, inp(k, w, "…"))
K = {}

# ---------- 1 Words: recognition -> recall ----------
A = [("Kateryna wants to <u>order</u> New Year gifts for the team.", "verb"), ("Maryna places an <u>order</u> with a supplier.", "noun"),
     ("The <u>supplier</u> packs the gift boxes.", "noun"), ("A courier <u>delivers</u> the boxes to the office.", "verb"),
     ("The <u>delivery</u> is on Tuesday.", "noun"), ("In December we get a lot of <u>deliveries</u>.", "noun")]
for i, (_, a) in enumerate(A): K["a_%d" % (i + 1)] = [a]
s1a = ('<div class="bsec">Words</div><p class="ins"><b class="x">1A</b>Verb or noun? Look at the <u>underlined</u> word. ' +
       ua("Як на уроці з текстом про Нову пошту: дія (verb) чи річ (noun)? Підказка: після a / an / the — зазвичай noun.") + '</p>' +
       '<p class="hint">Example: <i>Nova Poshta <u>delivers</u> parcels.</i> → <b>verb</b> (what the company does)</p>' +
       "".join('<div class="tf"><span class="q">%d. %s</span>%s%s</div>' % (i + 1, q, radios("a_%d" % (i + 1), [("verb", "verb"), ("noun", "noun")]), fb("a_%d" % (i + 1))) for i, (q, _) in enumerate(A)) +
       ctl("a", "chkRad"))
B = [("Nova Poshta ___ parcels every day.", ["deliver", "delivers", "delivery"], "delivers"),
     ("December is the ___ month for couriers.", ["busy", "busier", "busiest"], "busiest"),
     ("We usually ___ gifts online in December.", ["order", "orders", "an order"], "order"),
     ("Smart Box is a good ___. They sell gift boxes.", ["supply", "supplier", "supplies"], "supplier"),
     ("How do you want the ___ — to the office or to a parcel locker?", ["deliver", "delivers", "delivery"], "delivery"),
     ("I always ___ a parcel locker at checkout.", ["choose", "chooses", "choice"], "choose")]
for i, (_, _, a) in enumerate(B): K["b_%d" % (i + 1)] = [a]
s1b = ('<div class="bsec">Words</div><p class="ins"><b class="x">1B</b>Choose the correct form. ' + ua("Обери правильну форму слова: дієслово, іменник чи busiest.") + '</p>' +
       "".join('<div class="row">%d. %s%s</div>' % (i + 1, q.replace("___", sel("b_%d" % (i + 1), o, 130)), fb("b_%d" % (i + 1))) for i, (q, o, _) in enumerate(B)) + ctl("b"))
C = [("You buy online. You choose Nova Poshta at <b>c</b>___.", "c", ["heckout"], "checkout"),
     ("I get my parcels from a machine near my house — a parcel <b>l</b>___.", "l", ["ocker"], "locker"),
     ("A <b>c</b>___ brings the box to your door.", "c", ["ourier"], "courier"),
     ("I want to <b>p</b>___ an order for twenty boxes.", "p", ["lace"], "place"),
     ("Where is my parcel now? I <b>t</b>___ it in the app.", "t", ["rack"], "track"),
     ("The shop has this gift now. It’s in <b>s</b>___.", "s", ["tock"], "stock")]
for i, (_, f, rest, full) in enumerate(C): K["c_%d" % (i + 1)] = rest + [full]
s1c = ('<div class="bsec">Words</div><p class="ins"><b class="x">1C</b>Complete the word. The first letter is there. ' +
       ua("Тепер без варіантів: допиши слово. Перша літера вже є. Можна підглянути у «Vocabulary of this lesson» вгорі.") + '</p>' +
       "".join('<div class="row">%d. %s%s</div>' % (i + 1, q.replace("<b>%s</b>___" % f, gap("c_%d" % (i + 1), f)), fb("c_%d" % (i + 1))) for i, (q, f, _, _) in enumerate(C)) + ctl("c"))

# ---------- 2 Listening 1: the task ----------
SCRIPT1 = [("Kateryna", "Hi Maryna, have you got a minute?"), ("Maryna", "Sure, Kateryna. What’s up?"),
           ("Kateryna", "It’s December — the busiest month! We need New Year gifts for the team. Can you order them this year? You’re great with deadlines."),
           ("Maryna", "OK! How many people are on the team?"), ("Kateryna", "Twenty. Fifteen people work in the office and five work remote."),
           ("Maryna", "And what do you want to give them?"), ("Kateryna", "A gift box: tea, chocolate and a nice notebook. I know a good supplier — Smart Box. They pack the boxes, and a courier delivers them."),
           ("Maryna", "Great. Where do they deliver? To the office?"), ("Kateryna", "Yes, for the office people. For the five remote people, choose Nova Poshta at checkout — a parcel locker near their home."),
           ("Maryna", "Perfect. When is the party?"), ("Kateryna", "On the twenty-sixth. So the gifts need to be here by the twenty-fourth."),
           ("Maryna", "No problem. I can call Smart Box today and place the order."), ("Kateryna", "Thank you, Maryna! You’re a star!")]
D = [("What does Kateryna want?", ["New Year gifts for the team", "a new office", "a party room"], "New Year gifts for the team"),
     ("How many people get a gift?", ["five", "fifteen", "twenty"], "twenty"),
     ("What is in the gift box?", ["tea, chocolate and a notebook", "coffee and a calendar", "a phone and chocolate"], "tea, chocolate and a notebook"),
     ("Who packs the boxes?", ["Kateryna", "the supplier, Smart Box", "the courier"], "the supplier, Smart Box"),
     ("How do the remote people get their gifts?", ["at the office", "in a parcel locker", "by email"], "in a parcel locker"),
     ("The gifts need to be at BrightCode by …", ["the 22nd", "the 24th", "the 26th"], "the 24th")]
for i, (_, _, a) in enumerate(D): K["d_%d" % (i + 1)] = [a]
s2 = ('<div class="bsec">Listening · The task</div><p class="ins"><b class="x">2</b>Kateryna from HR comes to Maryna, the PM. Listen <b>once</b>, without stopping. Then choose the answers. ' +
      ua("Спершу прочитай питання — так легше слухати. Потім слухай один раз. Не зрозуміла все? Це нормально, слухай ще раз.") + '</p>' +
      audio("Kateryna and Maryna: gifts for the team", "2-1-hw-1.mp3", SCRIPT1) + helpful(H1) +
      "".join('<div class="row">%d. %s %s%s</div>' % (i + 1, q, sel("d_%d" % (i + 1), o, 290), fb("d_%d" % (i + 1))) for i, (q, o, _) in enumerate(D)) + ctl("d"))

# ---------- 3 Listening 2: placing the order ----------
SCRIPT2 = [("Dmytro", "Smart Box, Dmytro speaking. Hello!"), ("Maryna", "Hi Dmytro, this is Maryna from BrightCode. I want to place an order for New Year gift boxes."),
           ("Dmytro", "Great! How many boxes do you need?"), ("Maryna", "Twenty boxes, with tea, chocolate and a notebook."),
           ("Dmytro", "OK. The tea and the chocolate are in stock. The notebooks… let me check. Sorry, we have only twelve notebooks now."),
           ("Maryna", "Oh. When can you get more?"), ("Dmytro", "Our supplier sends new notebooks next week, on the twenty-second."),
           ("Maryna", "Hmm, that’s late. Can you put a calendar in the other eight boxes instead?"), ("Dmytro", "Yes, we have a lot of calendars."),
           ("Maryna", "Good. So, twelve boxes with a notebook and eight boxes with a calendar."), ("Dmytro", "Perfect. And how do you want the delivery?"),
           ("Maryna", "Fifteen boxes to our office, please, and five boxes to parcel lockers. I choose Nova Poshta."),
           ("Dmytro", "No problem. We pack the boxes on Monday, and the courier delivers them on Tuesday."),
           ("Maryna", "Great. Can I track the parcels?"), ("Dmytro", "Yes. You get a tracking number in the Nova Poshta app."), ("Maryna", "Thank you, Dmytro. Bye!")]
E = [("The tea and the chocolate are in stock.", "T"), ("Smart Box has twenty notebooks now.", "F"), ("Eight boxes get a calendar instead of a notebook.", "T"),
     ("All twenty boxes go to the office.", "F"), ("The courier delivers the boxes on Tuesday.", "T")]
for i, (_, a) in enumerate(E): K["e_%d" % (i + 1)] = [a]
F = [("I want to ___ an order for New Year gift boxes.", "p", ["place"]), ("The tea and the chocolate are in ___.", "s", ["stock"]),
     ("Our ___ sends new notebooks next week.", "s", ["supplier"]), ("And how do you want the ___?", "d", ["delivery"]),
     ("Five boxes to parcel ___, please.", "l", ["lockers"]), ("I ___ Nova Poshta.", "c", ["choose"]),
     ("We ___ the boxes on Monday …", "p", ["pack"]), ("… and the ___ delivers them on Tuesday.", "c", ["courier"]),
     ("Can I ___ the parcels?", "t", ["track"])]
for i, (_, f, a) in enumerate(F): K["f_%d" % (i + 1)] = a + [a[0][1:]]
s3 = ('<div class="bsec">Listening · Placing the order</div><p class="ins"><b class="x">3A</b>Maryna calls Dmytro from Smart Box. Listen and choose True (T) or False (F). ' +
      ua("Перший раз слухаємо загальне: що є в наявності, що ні, куди доставка.") + '</p>' +
      audio("Maryna and Dmytro: the order", "2-1-hw-2.mp3", SCRIPT2) + helpful(H2) +
      "".join('<div class="tf"><span class="q">%d. %s</span>%s%s</div>' % (i + 1, q, radios("e_%d" % (i + 1), [("T", "T"), ("F", "F")]), fb("e_%d" % (i + 1))) for i, (q, _) in enumerate(E)) + ctl("e", "chkRad") +
      '<p class="ins" style="margin-top:22px"><b class="x">3B</b>Listen again. Stop the audio after each line and write <b>one word</b> in each gap. The first letter is there. ' +
      ua("Усі слова — з нашого уроку 2.1. Став аудіо на паузу після кожної репліки. Перша літера — підказка.") + '</p>' +
      "".join('<div class="row">%d. %s%s</div>' % (i + 1, q.replace("___", gap("f_%d" % (i + 1), f)), fb("f_%d" % (i + 1))) for i, (q, f, _) in enumerate(F)) + ctl("f"))

# ---------- 4 Slack: model -> guided -> own ----------
G = [("What is the problem?", ["Smart Box has only twelve notebooks.", "The courier is ill.", "The party is on the 22nd."], "Smart Box has only twelve notebooks."),
     ("What does Maryna do?", ["She cancels the order.", "She puts a calendar in eight boxes instead.", "She orders from a new supplier."], "She puts a calendar in eight boxes instead."),
     ("When does the courier deliver the boxes?", ["on Monday", "on Tuesday", "on the 26th"], "on Tuesday")]
for i, (_, _, a) in enumerate(G): K["g_%d" % (i + 1)] = [a]
HS = [("Hi team! 👋 Quick ___ about the New Year gifts.", ["update", "order", "delivery"], "update"),
      ("I placed an ___ with Smart Box today.", ["order", "supplier", "courier"], "order"),
      ("Twelve boxes have a notebook, and eight have a calendar — the notebooks are out of ___.", ["stock", "order", "time"], "stock"),
      ("The ___ delivers the boxes to the office on Tuesday.", ["courier", "supplier", "branch"], "courier"),
      ("Working remote? Your box goes to a parcel ___ — you can track it in the Nova Poshta app.", ["locker", "branch", "door"], "locker")]
for i, (_, _, a) in enumerate(HS): K["h_%d" % (i + 1)] = [a]
BANK = ["Hi team! 👋", "Quick update about …", "I placed an order with …", "… is / are out of stock, so …", "… instead", "The courier delivers … on …",
        "… to a parcel locker", "You can track your parcel in the app.", "Any questions? Just ask!"]
s4 = ('<div class="bsec wr">Slack</div><p class="ins"><b class="x">4A</b>Read Maryna’s first notes after the call. Then answer. ' +
      ua("Спершу просто читаємо і розуміємо, що сталося.") + '</p>' +
      '<div style="border:1px solid #d6dbe4;border-radius:10px;padding:10px 14px;max-width:620px;background:#fbfcfe;font-size:15px">📝 <i>Call with Dmytro (Smart Box): 20 boxes. Tea + chocolate — in stock. Notebooks — only 12 😕 (new ones on the 22nd — too late). Plan B: 8 boxes with a calendar instead. Pack — Mon, delivery — Tue. 15 → office, 5 → parcel lockers (Nova Poshta).</i></div>' +
      "".join('<div class="row">%d. %s %s%s</div>' % (i + 1, q, sel("g_%d" % (i + 1), o, 330), fb("g_%d" % (i + 1))) for i, (q, o, _) in enumerate(G)) + ctl("g") +
      '<p class="ins" style="margin-top:22px"><b class="x">4B</b>Maryna writes to the team in <b>#general</b>. Complete her Slack message. ' + ua("Це зразок повідомлення в Slack. Обери слово — і в тебе готовий зразок для 4C.") + '</p>' +
      '<div style="border-left:4px solid %s;padding:6px 14px;max-width:640px">' % ACC +
      "".join('<div class="row">%s%s</div>' % (q.replace("___", sel("h_%d" % (i + 1), o, 110)), fb("h_%d" % (i + 1))) for i, (q, o, _) in enumerate(HS)) + '</div>' + ctl("h") +
      '<p class="ins" style="margin-top:22px"><b class="x">4C</b>Now it’s your Slack message. You are the PM. Your team orders a New Year <b>gift</b> or <b>pizza for the office party</b> (you choose). Write to <b>#general</b> (4–5 sentences). ' +
      ua("Напиши своє повідомлення команді: 1) привітайся; 2) що ти замовила і в кого; 3) одна проблема (out of stock / late) і що замість; 4) коли і як доставка (courier, parcel locker, office); 5) як відстежити або «Any questions?».") + '</p>' +
      '<div class="hint" style="margin:6px 0 8px"><b>Word bank:</b> ' + " · ".join("<i>%s</i>" % b for b in BANK) + '</div>' +
      '<p class="ins" style="font-size:14px">🤖 А давай зробимо так: спершу напиши свою версію — як вийде, помилки — це нормально. Якщо потім захочеш перевірити в ChatGPT — залиш обидві одна під одною: <b>Моя версія:</b> … <b>Виправлена (ChatGPT):</b> … 💙</p>' +
      ta("s4", "Hi team! 👋 Quick update about …", 130) +
      '<button class="btn l" onclick="model(\'m4c\')" style="margin-top:6px">Show a model answer</button><div class="model" id="m4c">Hi team! 👋 Quick update about the office party. I placed an order for pizza with Pizza Day today. The vegetarian pizza is out of stock, so we get two cheese pizzas instead. The courier delivers the order to the office on Friday at 5 p.m. Any questions? Just ask!</div>')

# ---------- 5 Speaking: voice message ----------
s5 = ('<div class="bsec">Speaking · Voice message</div><p class="ins"><b class="x">5</b>Kateryna is out of the office today. Record a <b>voice message</b> for her (about 1 minute) and send it to your teacher in <b>Telegram</b>. Tell her about the order. ' +
      ua("Не читай з екрана повністю — подивись на план, скажи своїми словами. Спершу можна сказати 2–3 рази собі, потім записати.") + '</p>' +
      '<p class="hint"><b>Your plan</b> (say it in this order):</p><ul class="hint">'
      '<li>Hi Kateryna, it’s Maryna. Quick update about the gifts.</li><li>I placed an order with … for … boxes.</li>'
      '<li>The … are in stock, but … . So … instead.</li><li>The supplier packs the boxes on … , and the courier delivers them on … .</li>'
      '<li>… boxes go to the office and … to parcel lockers. We can track the parcels in the app.</li><li>See you tomorrow! / Talk soon!</li></ul>'
      '<button class="btn l" onclick="model(\'m5\')" style="margin-top:6px">Show an example</button><div class="model" id="m5">Hi Kateryna, it’s Maryna. Quick update about the gifts. I placed an order with Smart Box for twenty boxes. The tea and the chocolate are in stock, but they have only twelve notebooks. So eight boxes get a calendar instead. Smart Box packs the boxes on Monday, and the courier delivers them on Tuesday. Fifteen boxes go to the office and five to parcel lockers. We can track the parcels in the Nova Poshta app. Talk soon!</div>'
      '<label class="row" style="cursor:pointer;margin-top:12px"><input type="checkbox" onchange="document.querySelector(\'.g[data-k=\\\'s5\\\']\').value=this.checked?\'sent\':\'\';if(typeof later===\'function\')later()"> I’ve sent my voice message ✅</label>'
      '<input type="hidden" class="g" data-k="s5"><div style="margin-top:20px">%s</div>' % (SELF % "I can talk about an order and a delivery at work. How well can you do this now?"))

# ---------- 6 Scripts + shadowing ----------
def script(title, lines):
    return '<details style="margin:6px 0"><summary><b>📄 %s</b></summary><div style="margin:8px 0 0 6px;line-height:1.7">%s</div></details>' % (
        title, "".join("<div><b>%s:</b> %s</div>" % l for l in lines))
s6 = ('<div class="bsec">Scripts · Shadowing</div><p class="ins"><b class="x">6</b>Check your answers with the scripts. Then choose <b>one</b> audio, play it again and say Maryna’s lines <b>together with</b> her, 2–3 times. ' +
      ua("Shadowing: говори одночасно з голосом — той самий ритм і наголос. Особливо: place an order, in stock, delivery, parcel locker.") + '</p>' +
      script("Audio 1 · Kateryna and Maryna: gifts for the team", SCRIPT1) + script("Audio 2 · Maryna and Dmytro: the order", SCRIPT2) +
      '<p class="hint" style="margin-top:10px">The audios are recorded with synthetic voices (Google AI Studio); Kateryna, Dmytro and Smart Box are invented.</p>')

XJS = VJS + r"""document.head.insertAdjacentHTML("beforeend",`<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}</style>`);"""
secs = [("1", s1a + s1b + s1c), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6)]
SK = {"a": "vocabulary", "b": "vocabulary", "c": "vocabulary", "d": "listening", "e": "listening", "f": "listening", "g": "reading", "h": "vocabulary"}
h = page("2.1", "Orders and deliveries", "HOMEWORK",
         "Understand a call about an order and tell your team about an order and a delivery (Slack + voice message).",
         "BP A2 2.1 Orders and deliveries · Homework", CODE, secs, K, VOC, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2, extra_js=XJS, skills=SK)
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True); open(OUT, "w").write(h); print("ok hw", len(h))

if __name__ == "__main__" and os.environ.get("SCRIPTS"):
    for n, s in (("1", SCRIPT1), ("2", SCRIPT2)):
        print("\n--- 2-1-hw-%s ---" % n); print("\n".join("%s: %s" % l for l in s))
