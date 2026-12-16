"""Business Partner A2 · 2.1 Orders and deliveries — LESSON (Unit 2 through-line: December — Black Friday, New Year gifts for the team, the office party).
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
s1 = ('<div class="bsec">Lead-in</div><p class="ins"><b class="x">1</b>Do you order things online? What do you usually order in December? Which apps or delivery services do you use? '
      + ua("Ти замовляєш щось онлайн? Що зазвичай замовляєш у грудні? Якими сервісами доставки користуєшся? (Rozetka, Nova Poshta, Meest, Glovo…)") + '</p>' +
      '<div class="card">💬 <i>I order … from … · In December I usually order gifts … · I get my parcels at a parcel locker / at home · I never order …</i></div>' + ta("l1", "I often order … from …", 60))

# 2A verbs or nouns
TXT2 = ('<div class="web"><div class="hero"><h3>📦 What is Nova Poshta?</h3></div><div class="in">Nova Poshta is a real Ukrainian company. It ¹<b>delivers</b> parcels from online shops to your door, to a branch or to a parcel locker. '
        'You can ²<b>order</b> in an online shop and choose Nova Poshta at checkout. Choose your gifts and place your ³<b>order</b>. The ⁴<b>supplier</b> packs your parcel and a courier '
        '⁵<b>delivers</b> it. The company makes ⁶<b>deliveries</b> every day — and December is the busiest month!</div></div>')
A2 = ["verb", "verb", "noun", "noun", "verb", "noun"]
for i, a in enumerate(A2): K["v2_%d" % (i + 1)] = [a]
s2 = ('<div class="bsec">Vocabulary <span class="sub">Orders and deliveries</span></div><p class="ins"><b class="x">2</b><b>A</b> Read the text. Are the words in bold verbs or nouns? '
      + ua("Слова в тексті — дієслова (verb) чи іменники (noun)?") + '</p>' + TXT2 +
      "".join('<div class="row">%s %s %s%s</div>' % ("¹²³⁴⁵⁶"[i], w, radio("v2_%d" % (i + 1), ["verb", "noun"]), fb("v2_%d" % (i + 1))) for i, w in enumerate(["delivers", "order", "order", "supplier", "delivers", "deliveries"])) + ctl("v2", "chkRad"))
B2 = [("In December we often ___ gifts online. It’s quick and easy.", ["order"]), ("Nova Poshta ___ parcels to homes, offices and parcel lockers.", ["delivers"]),
      ("Nova Poshta makes millions of ___ every December.", ["deliveries"]), ("Nova Poshta isn’t a gift ___ — it’s a delivery service.", ["supplier"]),
      ("BrightCode places a big ___ for New Year gifts every December.", ["order"])]
for i, (_, a) in enumerate(B2): K["v2b_%d" % (i + 1)] = a
s3 = ('<div class="bsec">Vocabulary</div><p class="ins"><b class="x">2</b><b>B</b> Complete the sentences about Nova Poshta with the correct form of the words in 2A. '
      + ua("Встав слово з 2A у правильній формі: order / delivers / deliveries / supplier.") + '</p>' +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", inp("v2b_%d" % (i + 1), 140)), fb("v2b_%d" % (i + 1))) for i, (q, _) in enumerate(B2)) + ctl("v2b"))

# 3 Reading — Nova Poshta in December (real facts)
PARA = ["Terminals sort the parcels and send them to branches and parcel lockers. A big terminal can sort 20,000–50,000 parcels an hour. In December there isn’t <b>much time</b> to deliver <b>an order</b> — people want their gifts fast!",
        "The company has a December tradition: office workers go to help at branches, at terminals, as couriers and in the contact centre. In 2025 about 1,000 colleagues joined. It’s <b>a big team</b>!",
        "22 December 2025 was a record day: Nova Poshta processed over 2.4 million parcels — <b>a lot of parcels</b> in one day! People also ask for <b>some information</b> about their parcels in the app.",
        "Ukrainians often send clothes, things for the home and cosmetics. A lot of people order <b>a gift</b> and <b>some chocolate</b> for friends. <b>Not many people</b> want to wait in a queue — Nova Poshta has over 34,000 parcel lockers, the most in Europe."]
QS3 = [("a", "What do people send?"), ("b", "What does a terminal do?"), ("c", "What happened on 22 December 2025?"), ("d", "Who helps in December?")]
ANS3 = ["b", "d", "c", "a"]
for i, a in enumerate(ANS3): K["r3_%d" % (i + 1)] = [a]
WH = ('<div class="web"><div class="bar">🎄 Nova Poshta in December — a real Ukrainian company</div><div class="in"><b>📦 Nova Poshta: how the biggest delivery company in Ukraine works in December</b>' +
      "".join('<p><b>%d</b> %s %s%s</p>' % (i + 1, sel("r3_%d" % (i + 1), ["a", "b", "c", "d"], 60), p, fb("r3_%d" % (i + 1))) for i, p in enumerate(PARA)) + '</div></div>')
s4 = ('<div class="bsec">Reading</div><p class="ins"><b class="x">3</b>Read about Nova Poshta. Match the questions (a–d) with the paragraphs (1–4). '
      + ua("Прочитай про Нову пошту в грудні (реальні факти). Яке питання (a–d) до якого абзацу (1–4)?") + '</p>' +
      '<div class="card">' + "".join('<div><b>%s</b> %s</div>' % q for q in QS3) + '</div>' + WH + ctl("r3"))

# Grammar box + 4A
GB = ('<div class="gbox"><div class="gh">Things you can and can’t count</div>'
      '<p><b>Things you can count</b> (a gift → gifts)<br><b>A</b> gift, <b>an</b> order, <b>a</b> parcel<br><b>How many</b> gifts do you need?<br>We have <b>a lot of / (not) many / some</b> boxes.<br>We don’t have <b>any</b> calendars.</p>'
      '<p><b>Things you can’t count</b> (no a / an, no -s)<br><b>some / a lot of / not much</b> + chocolate, coffee, information, money, time<br><b>How much</b> money do you spend on gifts?<br>We spend <b>a lot of</b> money. / We don’t spend <b>much</b> money. / We don’t spend <b>any</b> money.</p>'
      '<p class="ua">🇺🇦 chocolate, coffee, information, money, time — незлічувані: без a / an і без -s.</p></div>')
W4 = ["time", "order", "team", "parcels", "information", "gift", "chocolate", "people"]
A4 = ["U", "C", "C", "C", "U", "C", "U", "C"]
for i, a in enumerate(A4): K["g4_%d" % (i + 1)] = [a]
s5 = ('<div class="bsec">Communicative grammar</div>' + GB + '<p class="ins"><b class="x">4</b><b>A</b> Look at the words in bold in Exercise 3. Write (C) for things you can count or (U) for things you can’t count. '
      + ua("C — можна порахувати (one, two…), U — не можна.") + '</p>' +
      '<div class="grid4">%s</div>' % "".join('<div class="row"><b>%s</b> %s%s</div>' % (w, sel("g4_%d" % (i + 1), ["C", "U"], 60), fb("g4_%d" % (i + 1))) for i, w in enumerate(W4)) + ctl("g4"))
B4 = [("Online shops sell ___ gifts in December.", ["a lot of"]), ("We don’t sell ___ Christmas trees online — only decorations.", ["any", "many"]),
      ("Our team drinks ___ coffee before the holidays!", ["a lot of"]), ("We don’t spend ___ money on decorations.", ["much"]),
      ("We don’t have ___ time. The party is on Friday!", ["much"]), ("This shop doesn’t sell ___ paper calendars. Maybe one or two a week.", ["many"])]
for i, (_, a) in enumerate(B4): K["g4b_%d" % (i + 1)] = a
s6 = ('<div class="bsec">Communicative grammar</div><p class="ins"><b class="x">4</b><b>B</b> Complete the sentences with <i>a lot of, any, much</i> or <i>many</i>. '
      + ua("Подумай: злічуване чи ні? Речення з + чи з not?") + '</p>' +
      "".join('<div class="row">%d %s%s</div>' % (i + 1, q.replace("___", inp("g4b_%d" % (i + 1), 110)), fb("g4b_%d" % (i + 1))) for i, (q, _) in enumerate(B4)) + ctl("g4b"))
G5 = [("This is ___ old office, but ___ people still love it.", [["an"], ["some"]]), ("For the party we need ___ cake and ___ juice.", [["a"], ["some"]]),
      ("The courier arrives in ___ hour to deliver ___ boxes.", [["an"], ["some"]]), ("I write ___ email to ___ gift shop every December.", [["an"], ["a"]])]
rows = ""; n = 0
for i, (q, ans) in enumerate(G5):
    t = q
    for a in ans:
        n += 1; k = "g5_%d" % n; K[k] = a; t = t.replace("___", inp(k, 70) + fb(k), 1)
    rows += '<div class="row">%d %s</div>' % (i + 1, t)
s7 = ('<div class="bsec">Communicative grammar</div><p class="ins"><b class="x">5</b>Complete the sentences with <i>a, an</i> or <i>some</i>. '
      + ua("a / an — одна річ (an перед голосним звуком: an hour, an email). some — кілька або незлічуване.") + '</p>' + rows + ctl("g5"))
Q6 = [("How ___ people work in your company?", "many", "Not many. Fifteen in the office and five remote."), ("How ___ money do you spend on New Year gifts?", "much", "A lot. About 5,000 hryvnias."),
      ("How ___ parcels do you get in December?", "many", "On some days, I don’t get any. Before New Year, I get a lot."), ("How ___ time do you have for Christmas shopping?", "much", "Not much. About two hours at the weekend."),
      ("How ___ coffee do you drink every day?", "much", "A lot! It helps me in meetings."), ("How ___ hours do you work each week?", "many", "About forty, Monday to Friday.")]
OPT6 = sorted(a for _, _, a in Q6)
rows = ""
for i, (q, m, a) in enumerate(Q6):
    K["q6_%d" % (i + 1)] = [m]; K["q6_m%d" % (i + 1)] = [a]
    rows += '<div class="row">%d %s%s<br>→ %s%s</div>' % (i + 1, q.replace("___", inp("q6_%d" % (i + 1), 80)), fb("q6_%d" % (i + 1)), sel("q6_m%d" % (i + 1), OPT6, 380), fb("q6_m%d" % (i + 1)))
s8 = ('<div class="bsec">Communicative grammar</div><p class="ins"><b class="x">6</b>Complete the questions with <i>many</i> or <i>much</i>. Then match the questions and answers. '
      + ua("many — злічуване (people, emails, hours), much — незлічуване (money, time, coffee).") + '</p>' + rows + ctl("q6"))

# 7 Listening (instead of the book video)
AUD = ('<div class="aud"><b>🔊 2.1.1 Nova Poshta: a real Ukrainian success story</b> (≈ 1 min 30 sec)<br><audio controls preload="metadata" src="../audio/2-1-1.mp3" style="width:100%;max-width:520px" onerror="var d=this.parentNode.querySelector(\'.atx\');if(d)d.open=true"></audio><details class="atx"><summary>📄 Audio not playing? Read the podcast · Аудіо не грає? Прочитай текст</summary><div style="margin:8px 0 0 6px;line-height:1.7"><div><b>Host:</b> Hello and welcome to Business Stories. Today: a real Ukrainian company. Everybody in Ukraine knows it. What is Nova Poshta?</div><div><b>Guest:</b> Nova Poshta is Ukraine’s leading delivery company. It delivers parcels from online shops — to your door, to a branch or to a parcel locker.</div><div><b>Host:</b> How many parcels does it deliver?</div><div><b>Guest:</b> A lot! In 2025, Nova Poshta delivered five hundred and twenty-two million parcels. Twenty-nine million of them were international.</div><div><b>Host:</b> Wow. And how many branches does it have?</div><div><b>Guest:</b> Almost sixteen thousand branches in Ukraine — and over thirty-four thousand parcel lockers. That’s the most parcel lockers in Europe!</div><div><b>Host:</b> In Europe? Not only in Ukraine?</div><div><b>Guest:</b> Yes. There’s even a mega parcel locker in Kyiv — number seven-seven-seven-seven-seven.</div><div><b>Host:</b> December is a very busy month, right?</div><div><b>Guest:</b> Very! On its record day, twenty-second of December 2025, the company processed two point four million parcels. People sent clothes, things for the home and cosmetics.</div><div><b>Host:</b> How do they work so fast?</div><div><b>Guest:</b> Big terminals help. A big terminal can sort fifty thousand parcels an hour. And there’s a nice tradition: in December, office workers help at branches and terminals. About one thousand office workers helped last December.</div><div><b>Host:</b> I love that. Anything else?</div><div><b>Guest:</b> Yes. Every day, Nova Poshta delivers parcels for the military from volunteers — at the company’s expense. In 2025 it delivered two point seven million parcels like that.</div><div><b>Host:</b> And only in Ukraine?</div><div><b>Guest:</b> No — Nova Post also has branches in Europe, for example in Poland, Moldova and Czechia.</div><div><b>Host:</b> A real success story. Thank you!</div><div><b>Guest:</b> Thank you!</div></div></details>'
       '<p class="hint">A short podcast about the real company Nova Poshta.</p></div>')
K["l7a"] = ["It’s Ukraine’s leading delivery company."]
s9 = ('<div class="bsec">Listening <span class="sub">Nova Poshta</span></div><p class="ins"><b class="x">7</b><b>A</b> Listen to the introduction. What is Nova Poshta? '
      + ua("Послухай початок. Що таке Нова пошта?") + '</p>' + AUD +
      radio("l7a", ["It’s Ukraine’s leading delivery company.", "It’s an online gift shop.", "It’s a Polish bank."]) + fb("l7a") + ctl("l7a", "chkRad"))
N7 = [("In 2025 Nova Poshta delivered ", " parcels.", ["522 million", "522,000,000", "522 000 000"]), ("", " of them were international.", ["29 million", "29,000,000"]),
      ("It has almost ", " branches in Ukraine", ["16,000", "16000", "sixteen thousand", "16 000"]), (" and over ", " parcel lockers.", ["34,000", "34000", "thirty-four thousand", "34 000"]),
      ("On its record day it processed ", " parcels.", ["2.4 million", "2,4 million"]), (" In December, about ", " office workers help at branches.", ["1,000", "1000", "a thousand", "one thousand", "1 000"]),
      (" In 2025 it delivered ", " parcels for the military — free.", ["2.7 million", "2,7 million"])]
for i, (_, _, a) in enumerate(N7): K["l7b_%d" % (i + 1)] = a
txt = "".join('%s<sup>%d</sup>%s%s' % (a, i + 1, inp("l7b_%d" % (i + 1), 90), b) for i, (a, b, _) in enumerate(N7))
s10 = ('<div class="bsec">Listening</div><p class="ins"><b class="x">7</b><b>B</b> Listen to the complete interview. Complete the information about the company with numbers. '
       + ua("Послухай усе інтерв’ю. Впиши числа.") + '</p>' + AUD + '<div class="card" style="line-height:2.3">' + txt + '</div>' + ctl("l7b"))
C7 = [("Nova Poshta is a company from ", ["Ukraine", "Poland"], "."), ("It has the most parcel lockers in ", ["Europe", "the world"], "."), ("Before New Year people often sent ", ["clothes", "phones"], ", things for the home and cosmetics."),
      ("In December office workers ", ["help at branches", "stay at home"], "."), ("A big terminal can sort 50,000 parcels ", ["an hour", "a week"], "."),
      ("The mega parcel locker No. 77777 is in ", ["Kyiv", "Lviv"], "."), ("Parcels for the military go ", ["at the company’s expense", "for a big fee"], "."), ("Nova Post also has branches ", ["in Europe", "in Asia"], ".")]
ANS7 = ["Ukraine", "Europe", "clothes", "help at branches", "an hour", "Kyiv", "at the company’s expense", "in Europe"]
for i, a in enumerate(ANS7): K["l7c_%d" % (i + 1)] = [a]
s11 = ('<div class="bsec">Listening</div><p class="ins"><b class="x">7</b><b>C</b> Listen again. Choose the correct option. ' + ua("Послухай ще раз. Обери правильний варіант.") + '</p>' + AUD +
       "".join('<div class="row">%d %s%s%s%s</div>' % (i + 1, a, sel("l7c_%d" % (i + 1), o, 170), b, fb("l7c_%d" % (i + 1))) for i, (a, o, b) in enumerate(C7)) + ctl("l7c"))

# 8 Task
s12 = ('<div class="bsec task">Task</div><p class="ins"><b class="x">8</b><b>A</b> Ask and answer the questions in Exercise 6 with your teacher. Answer about <b>you</b>. '
       + ua("Постав вчительці питання з вправи 6 і відповідай сама — про свою роботу.") + '</p>'
       '<div class="card">💬 <i>Not many. · Not much. · A lot. · About … · On some days I don’t get any.</i></div>')
s13 = ('<div class="bsec task">Task</div><p class="ins"><b class="x">8</b><b>B</b> BrightCode needs New Year gifts for the team (25 people). You are the project manager. Call the gift shop (your teacher) and make your order. '
       + ua("Ти PM у BrightCode: потрібні новорічні подарунки для команди з 25 людей. Подзвони в магазин (вчителька) і склади замовлення.") + '</p>'
       '<div class="role r1"><b>You — Maryna, BrightCode:</b> budget: 1,000 hryvnias a person · delivery by Friday 19 December. Ask: <i>How many gift boxes do you have? Do you have any …? How much is …? Can you deliver by Friday?</i></div>'
       '<div class="role r2"><b>Teacher — the gift shop:</b> answer with <i>a lot of / not many / some / any</i>.</div>'
       '<p class="ins" style="margin-top:12px">Your order:</p>' + ta("o8", "25 gift boxes, some chocolate, …", 70) +
       '<div style="margin-top:20px">%s</div>' % (SELF % "I can talk about deliveries, orders and quantities. How well can you do this now?"))

XJS = r"""document.head.insertAdjacentHTML("beforeend",`<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}
.web{border:1px solid #d6dbe4;border-radius:12px;overflow:hidden;background:#fff;margin:10px 0}.web .bar{background:#f1f3f7;padding:6px 12px;font-size:13px;color:#777}
.web .hero{background:linear-gradient(120deg,#3b7dd8,#4f9be8);padding:12px 20px}.web .hero h3{margin:0;color:#fff;font-size:22px}.web .in{padding:12px 20px;font-size:16.5px;line-height:1.7}
.card{border:1px solid #d6dbe4;border-radius:10px;padding:10px 14px;background:#fff;margin:10px 0}.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}@media(max-width:700px){.grid4{grid-template-columns:1fr 1fr}}
.row .fb{display:inline!important;margin:0 4px}.role{border-radius:8px;padding:10px 14px;margin:8px 0}.r1{background:#e3eefb}.r2{background:#eaf7ee}.aud{margin:10px 0}</style>`);"""
secs = [("1", s1), ("2A", s2), ("2B", s3), ("3", s4), ("4A", s5), ("4B", s6), ("5", s7), ("6", s8), ("7A", s9), ("7B", s10), ("7C", s11), ("8A", s12), ("8B", s13)]
SK = {"v2": "vocabulary", "v2b": "vocabulary", "r3": "reading", "g4": "grammar:Countable and uncountable", "g4b": "grammar:Countable and uncountable", "g5": "grammar:a / an / some", "q6": "grammar:How much / How many", "l7a": "listening", "l7b": "listening", "l7c": "listening"}
h_ = page("2.1", "Orders and deliveries", "LESSON", "Learners can talk about deliveries, orders and quantities.", "BP A2 2.1 Orders and deliveries · Lesson", CODE, secs, K, VOC,
          acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2, footer="Unit 2: December at BrightCode — gifts, deliveries, the office party. Facts about Nova Poshta: company reports (2025). ", extra_js=VJS + XJS, skills=SK)
d = os.path.join(ROOT, "all"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "lesson.html"), "w").write(h_); print("ok", d, len(h_))
