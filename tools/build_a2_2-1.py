"""Business Partner A2 · 2.1 Orders and deliveries — LESSON (IT through-line for Unit 2: BrightCode orders equipment from TechBox).
Mirrors the coursebook page: Lead-in 1 · Vocabulary 2A–B · Reading 3 · Communicative grammar box · 4A–B · 5 · 6 · Listening 7A–C (instead of the
book video: own audio made in Google AI Studio from the script below → lessons/2-1/audio/2-1-1.mp3) · Task 8A–B. UA hints (Maryna ≈ A1+).
Usage: python3 build_a2_2-1.py LESSON_DIR [STUDENT_CODE] -> LESSON_DIR/all/lesson.html
"""
import sys, os
from bp_page import page, fb, sel, inp, ta, ctl, SELF
from vocab_a2 import lesson
import vcard
ROOT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
ACC, ACC2, DARK, GR2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
_, GROUPS = lesson("2.1")
VOC, VJS = vcard.build(GROUPS, ACC, ACC2, DARK, show_uk=True)
def ua(t): return '<span class="ua">🇺🇦 %s</span>' % t
def radio(k, opts): return "".join('<label class="opt"><input type="radio" name="%s" data-k="%s" value="%s"> %s</label>' % (k, k, o, o) for o in opts)
K = {}

# 1 Lead-in
s1 = ('<div class="bsec">Lead-in</div><p class="ins"><b class="x">1</b>Do you order things for work online? Which apps or websites do you use? '
      + ua("Ти замовляєш щось для роботи онлайн? Які застосунки чи сайти? (Rozetka, Allo, Nova Poshta, Amazon…)") + '</p>' +
      '<div class="card">💬 <i>I order … from … · I usually use … · We get deliveries every … · I never order …</i></div>' + ta("l1", "I often order … from …", 60))

# 2A verbs or nouns
TXT2 = ('<div class="web"><div class="hero"><h3>What is TechBox?</h3></div><div class="in">TechBox ¹<b>delivers</b> laptops, monitors and other equipment to IT companies. '
        'You can ²<b>order</b> on our website or in our app. Choose your laptops and place your ³<b>order</b>. The ⁴<b>supplier</b> prepares your equipment and our courier '
        '⁵<b>delivers</b> it to your office. We make ⁶<b>deliveries</b> every day, also on Saturdays.</div></div>')
A2 = ["verb", "verb", "noun", "noun", "verb", "noun"]
for i, a in enumerate(A2): K["v2_%d" % (i + 1)] = [a]
s2 = ('<div class="bsec">Vocabulary <span class="sub">Orders and deliveries</span></div><p class="ins"><b class="x">2</b><b>A</b> Read the text. Are the words in bold verbs or nouns? '
      + ua("Слова в тексті — дієслова (verb) чи іменники (noun)?") + '</p>' + TXT2 +
      "".join('<div class="row">%s %s %s%s</div>' % ("¹²³⁴⁵⁶"[i], w, radio("v2_%d" % (i + 1), ["verb", "noun"]), fb("v2_%d" % (i + 1))) for i, w in enumerate(["delivers", "order", "order", "supplier", "delivers", "deliveries"])) + ctl("v2", "chkRad"))
B2 = [("We often ___ laptops from TechBox. It’s quick and easy.", ["order"]), ("TechBox ___ equipment to offices all over Ukraine.", ["delivers"]),
      ("TechBox makes hundreds of ___ every day.", ["deliveries"]), ("TechBox isn’t a laptop ___ — it’s a delivery service.", ["supplier"]),
      ("We place a big ___ every month, when new people start.", ["order"])]
for i, (_, a) in enumerate(B2): K["v2b_%d" % (i + 1)] = a
s3 = ('<div class="bsec">Vocabulary</div><p class="ins"><b class="x">2</b><b>B</b> Complete the sentences about TechBox with the correct form of the words in 2A. '
      + ua("Встав слово з 2A у правильній формі: order / delivers / deliveries / supplier.") + '</p>' +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", inp("v2b_%d" % (i + 1), 140)), fb("v2b_%d" % (i + 1))) for i, (q, _) in enumerate(B2)) + ctl("v2b"))

# 3 Reading — TechBox warehouse
PARA = ["We prepare the orders and deliver them to IT companies in Kyiv and other cities. Companies send their orders via our online platform. We don’t have <b>much time</b> to prepare <b>an order</b> — our vans leave the next morning.",
        "We have about sixty warehouse workers and twelve drivers here. It’s <b>a big warehouse</b>. We work seven days a week.",
        "We have over 3,000 products, including laptops, monitors, headphones, cables and <b>some software</b>. We sell <b>a lot of laptops</b> — they’re our top product.",
        "It depends on the company. For example, a lot of start-ups order <b>a laptop</b> and <b>some headphones</b> for every new employee. <b>Not many companies</b> buy desktop computers now."]
QS3 = [("a", "How many products do you have here?"), ("b", "What does a warehouse do?"), ("c", "How much equipment do IT companies order?"), ("d", "How many people work at the warehouse?")]
ANS3 = ["b", "d", "a", "c"]
for i, a in enumerate(ANS3): K["r3_%d" % (i + 1)] = [a]
WH = ('<div class="web"><div class="bar">🔒 techbox.ua/warehouse</div><div class="in"><b>👩‍💼 Olha Kravets, Warehouse Manager, TechBox Kyiv</b>' +
      "".join('<p><b>%d</b> %s %s%s</p>' % (i + 1, sel("r3_%d" % (i + 1), ["a", "b", "c", "d"], 60), p, fb("r3_%d" % (i + 1))) for i, p in enumerate(PARA)) + '</div></div>')
s4 = ('<div class="bsec">Reading</div><p class="ins"><b class="x">3</b>Look at the webpage about a TechBox warehouse. Match the questions (a–d) with the paragraphs (1–4). '
      + ua("Прочитай сторінку складу. Яке питання (a–d) до якого абзацу (1–4)?") + '</p>' +
      '<div class="card">' + "".join('<div><b>%s</b> %s</div>' % q for q in QS3) + '</div>' + WH + ctl("r3"))

# Grammar box + 4A
GB = ('<div class="gbox"><div class="gh">Things you can and can’t count</div>'
      '<p><b>Things you can count</b> (a laptop → laptops)<br><b>A</b> laptop, <b>an</b> order, <b>a</b> delivery<br><b>How many</b> laptops do you need?<br>We have <b>a lot of / (not) many / some</b> monitors.<br>We don’t have <b>any</b> desktops.</p>'
      '<p><b>Things you can’t count</b> (no a / an, no -s)<br><b>some / a lot of / not much</b> + equipment, software, information, money, time<br><b>How much</b> software do you buy?<br>We buy <b>a lot of</b> software. / We don’t buy <b>much</b> software. / We don’t buy <b>any</b> software.</p>'
      '<p class="ua">🇺🇦 equipment, software, information, money, time — незлічувані: без a / an і без -s.</p></div>')
W4 = ["time", "order", "warehouse", "software", "laptops", "headphones", "companies", "equipment"]
A4 = ["U", "C", "C", "U", "C", "C", "C", "U"]
for i, a in enumerate(A4): K["g4_%d" % (i + 1)] = [a]
s5 = ('<div class="bsec">Communicative grammar</div>' + GB + '<p class="ins"><b class="x">4</b><b>A</b> Look at the words in bold in Exercise 3. Write (C) for things you can count or (U) for things you can’t count. '
      + ua("C — можна порахувати (one, two…), U — не можна.") + '</p>' +
      '<div class="grid4">%s</div>' % "".join('<div class="row"><b>%s</b> %s%s</div>' % (w, sel("g4_%d" % (i + 1), ["C", "U"], 60), fb("g4_%d" % (i + 1))) for i, w in enumerate(W4)) + ctl("g4"))
B4 = [("Our shop sells ___ laptops in September — new people start work.", ["a lot of"]), ("We don’t sell ___ desktop computers — only laptops.", ["any", "many"]),
      ("The company buys ___ software. It’s a big expense.", ["a lot of"]), ("We don’t spend ___ money on furniture.", ["much"]),
      ("We don’t have ___ time. The client needs it today!", ["much"]), ("This shop doesn’t sell ___ monitors. Maybe one or two a week.", ["many"])]
for i, (_, a) in enumerate(B4): K["g4b_%d" % (i + 1)] = a
s6 = ('<div class="bsec">Communicative grammar</div><p class="ins"><b class="x">4</b><b>B</b> Complete the sentences with <i>a lot of, any, much</i> or <i>many</i>. '
      + ua("Подумай: злічуване чи ні? Речення з + чи з not?") + '</p>' +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", inp("g4b_%d" % (i + 1), 110)), fb("g4b_%d" % (i + 1))) for i, (q, _) in enumerate(B4)) + ctl("g4b"))
G5 = [("This is ___ old laptop, but ___ people still use it.", [["an"], ["some"]]), ("I usually need ___ mouse and ___ cables.", [["a"], ["some"]]),
      ("The courier arrives in ___ hour to deliver ___ monitors.", [["an"], ["some"]]), ("I write ___ email to ___ supplier every week.", [["an"], ["a"]])]
rows = ""; n = 0
for i, (q, ans) in enumerate(G5):
    t = q
    for a in ans:
        n += 1; k = "g5_%d" % n; K[k] = a; t = t.replace("___", inp(k, 70) + fb(k), 1)
    rows += '<div class="row">%d %s</div>' % (i + 1, t)
s7 = ('<div class="bsec">Communicative grammar</div><p class="ins"><b class="x">5</b>Complete the sentences with <i>a, an</i> or <i>some</i>. '
      + ua("a / an — одна річ (an перед голосним звуком: an hour, an email). some — кілька або незлічуване.") + '</p>' + rows + ctl("g5"))
Q6 = [("How ___ people work in your company?", "many", "Not many. Fifteen in the office and five remote."), ("How ___ money do you spend on equipment each month?", "much", "A lot. About 2,000 euros."),
      ("How ___ emails do you receive every day?", "many", "On some days, I don’t get any. When we’re busy, I get a lot."), ("How ___ time do you have for lunch at work?", "much", "Not much. About thirty minutes."),
      ("How ___ coffee do you drink every day?", "much", "A lot! It helps me in meetings."), ("How ___ hours do you work each week?", "many", "About forty, Monday to Friday.")]
OPT6 = sorted(a for _, _, a in Q6)
rows = ""
for i, (q, m, a) in enumerate(Q6):
    K["q6_%d" % (i + 1)] = [m]; K["q6_m%d" % (i + 1)] = [a]
    rows += '<div class="row">%d %s%s<br>→ %s%s</div>' % (i + 1, q.replace("___", inp("q6_%d" % (i + 1), 80)), fb("q6_%d" % (i + 1)), sel("q6_m%d" % (i + 1), OPT6, 380), fb("q6_m%d" % (i + 1)))
s8 = ('<div class="bsec">Communicative grammar</div><p class="ins"><b class="x">6</b>Complete the questions with <i>many</i> or <i>much</i>. Then match the questions and answers. '
      + ua("many — злічуване (people, emails, hours), much — незлічуване (money, time, coffee).") + '</p>' + rows + ctl("q6"))

# 7 Listening (instead of the book video)
AUD = ('<div class="aud"><b>🔊 2.1.1 TechBox: a day at the warehouse</b> (≈ 1 min 30 sec)<br><audio controls preload="none" src="../audio/2-1-1.mp3" style="width:100%;max-width:520px"></audio>'
       '<p class="hint">Olha Kravets, the Warehouse Manager, talks about TechBox.</p></div>')
K["l7a"] = ["It sells and delivers equipment to IT companies."]
s9 = ('<div class="bsec">Listening <span class="sub">TechBox</span></div><p class="ins"><b class="x">7</b><b>A</b> Listen to the introduction. What does TechBox do? '
      + ua("Послухай початок. Чим займається TechBox?") + '</p>' + AUD +
      radio("l7a", ["It sells and delivers equipment to IT companies.", "It writes software for warehouses.", "It repairs old laptops."]) + fb("l7a") + ctl("l7a", "chkRad"))
N7 = [("They work with around ", " IT companies.", ["200", "two hundred"]), ("", " people work at the warehouse.", ["60", "sixty"]),
      ("They sell ", " different products.", ["3,000", "3000", "three thousand", "3 000"]), ("They send over ", " orders a week.", ["500", "five hundred"]),
      ("They have about ", " suppliers.", ["15", "fifteen"]), ("Every Monday they get ", " new laptops and ", ["400", "four hundred"]), ("", " monitors.", ["150", "a hundred and fifty", "one hundred and fifty"])]
for i, (_, _, a) in enumerate(N7): K["l7b_%d" % (i + 1)] = a
txt = "".join('%s<sup>%d</sup>%s%s' % (a, i + 1, inp("l7b_%d" % (i + 1), 90), b) for i, (a, b, _) in enumerate(N7))
s10 = ('<div class="bsec">Listening</div><p class="ins"><b class="x">7</b><b>B</b> Listen to the complete interview. Complete the information about the company with numbers. '
       + ua("Послухай усе інтерв’ю. Впиши числа.") + '</p>' + AUD + '<div class="card" style="line-height:2.3">' + txt + '</div>' + ctl("l7b"))
C7 = [("Olha is ", ["Warehouse Manager", "CEO"], " at TechBox."), ("TechBox has warehouses in Kyiv and ", ["Lviv", "Odesa"], "."), ("Their top product is ", ["laptops", "monitors"], "."),
      ("They ", ["sell a lot of", "don’t sell many"], " desktop computers."), ("TechBox likes to work with ", ["local", "international"], " couriers."),
      ("Olha speaks to ", ["suppliers", "clients"], " on the phone every morning."), ("New orders arrive in the ", ["evening", "morning"], "."), ("Most new laptops go to ", ["start-ups", "banks"], ".")]
ANS7 = ["Warehouse Manager", "Lviv", "laptops", "don’t sell many", "local", "suppliers", "evening", "start-ups"]
for i, a in enumerate(ANS7): K["l7c_%d" % (i + 1)] = [a]
s11 = ('<div class="bsec">Listening</div><p class="ins"><b class="x">7</b><b>C</b> Listen again. Choose the correct option. ' + ua("Послухай ще раз. Обери правильний варіант.") + '</p>' + AUD +
       "".join('<div class="row">%d %s%s%s%s</div>' % (i + 1, a, sel("l7c_%d" % (i + 1), o, 170), b, fb("l7c_%d" % (i + 1))) for i, (a, o, b) in enumerate(C7)) + ctl("l7c"))

# 8 Task
s12 = ('<div class="bsec task">Task</div><p class="ins"><b class="x">8</b><b>A</b> Ask and answer the questions in Exercise 6 with your teacher. Answer about <b>you</b>. '
       + ua("Постав вчительці питання з вправи 6 і відповідай сама — про свою роботу.") + '</p>'
       '<div class="card">💬 <i>Not many. · Not much. · A lot. · About … · On some days I don’t get any.</i></div>')
s13 = ('<div class="bsec task">Task</div><p class="ins"><b class="x">8</b><b>B</b> New people start at BrightCode next month! You are the project manager. Ask TechBox (your teacher) about their equipment and make a list. '
       + ua("Ти PM у BrightCode: наступного місяця приходять 4 нові людини. Запитай TechBox про техніку і склади список замовлення.") + '</p>'
       '<div class="role r1"><b>You — Maryna, BrightCode:</b> 4 new people: 2 developers, 1 designer, 1 QA. Ask: <i>How many laptops do you have? Do you have any … ? How much is … ? How many monitors can you deliver by Monday?</i></div>'
       '<div class="role r2"><b>Teacher — TechBox:</b> answer with <i>a lot of / not many / some / any</i>.</div>'
       '<p class="ins" style="margin-top:12px">Your order:</p>' + ta("o8", "4 laptops, … monitors, some headphones, …", 70) +
       '<div style="margin-top:20px">%s</div>' % (SELF % "I can talk about deliveries, orders and quantities. How well can you do this now?"))

XJS = r"""document.head.insertAdjacentHTML("beforeend",`<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}
.web{border:1px solid #d6dbe4;border-radius:12px;overflow:hidden;background:#fff;margin:10px 0}.web .bar{background:#f1f3f7;padding:6px 12px;font-size:13px;color:#777}
.web .hero{background:linear-gradient(120deg,#3b7dd8,#4f9be8);padding:12px 20px}.web .hero h3{margin:0;color:#fff;font-size:22px}.web .in{padding:12px 20px;font-size:16.5px;line-height:1.7}
.card{border:1px solid #d6dbe4;border-radius:10px;padding:10px 14px;background:#fff;margin:10px 0}.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}@media(max-width:700px){.grid4{grid-template-columns:1fr 1fr}}
.row .fb{display:inline!important;margin:0 4px}.role{border-radius:8px;padding:10px 14px;margin:8px 0}.r1{background:#e3eefb}.r2{background:#eaf7ee}.aud{margin:10px 0}</style>`);"""
secs = [("1", s1), ("2A", s2), ("2B", s3), ("3", s4), ("4A", s5), ("4B", s6), ("5", s7), ("6", s8), ("7A", s9), ("7B", s10), ("7C", s11), ("8A", s12), ("8B", s13)]
SK = {"v2": "vocabulary", "v2b": "vocabulary", "r3": "reading", "g4": "grammar:Countable and uncountable", "g4b": "grammar:Countable and uncountable", "g5": "grammar:a / an / some", "q6": "grammar:How much / How many", "l7a": "listening", "l7b": "listening", "l7c": "listening"}
h_ = page("2.1", "Orders and deliveries", "LESSON", "Learners can talk about deliveries, orders and quantities.", "BP A2 2.1 Orders and deliveries · Lesson", CODE, secs, K, VOC,
          acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2, footer="Unit 2 IT version: BrightCode orders equipment from TechBox (invented companies). ", extra_js=VJS + XJS, skills=SK)
d = os.path.join(ROOT, "all"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "lesson.html"), "w").write(h_); print("ok", d, len(h_))
