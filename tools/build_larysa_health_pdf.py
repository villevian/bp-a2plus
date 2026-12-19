# -*- coding: utf-8 -*-
"""Larysa: printable PDF promised on 15.12 and 19.12 — lesson text with transcriptions, health words,
the 19.12 structures and English–Portuguese–Ukrainian word patterns. Light theme, no personal data.
Usage: python3 build_larysa_health_pdf.py OUT.pdf"""
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
F = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("D", F + "DejaVuSans.ttf")); pdfmetrics.registerFont(TTFont("DB", F + "DejaVuSans-Bold.ttf"))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("D", normal="D", bold="DB", italic="D", boldItalic="DB")
TEAL, DARK, LIGHT, GREY = colors.HexColor("#3fa9ad"), colors.HexColor("#2b8185"), colors.HexColor("#e6f4f4"), colors.HexColor("#5f6b72")
st = lambda n, **k: ParagraphStyle(n, **{"fontName": "D", "fontSize": 10.5, "leading": 14.5, **k})
H1, H2, P, UA, SM = st("h1", fontSize=19, leading=24, textColor=DARK, fontName="DB"), st("h2", fontSize=13.5, leading=18, textColor=DARK, fontName="DB", spaceBefore=12, spaceAfter=4), st("p"), st("ua", textColor=GREY), st("sm", fontSize=9, leading=12, textColor=GREY)
CELL, CELLB = st("c", fontSize=9.6, leading=12.5), st("cb", fontSize=9.6, leading=12.5, fontName="DB")
OUT = sys.argv[1]
E = []
def h2(t, ua=""): E.append(Paragraph(t + (' <font color="#5f6b72" size="10">· %s</font>' % ua if ua else ""), H2))
def table(head, rows, widths):
    data = [[Paragraph(x, CELLB) for x in head]] + [[Paragraph(x, CELLB if i == 0 else CELL) for i, x in enumerate(r)] for r in rows]
    t = Table(data, colWidths=[w * mm for w in widths], repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), LIGHT), ("TEXTCOLOR", (0, 0), (-1, 0), DARK), ("LINEBELOW", (0, 0), (-1, -1), 0.4, colors.HexColor("#d9e6e6")),
                           ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 3.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5)]))
    E.append(t)
def box(lines):
    t = Table([[Paragraph(l, P)] for l in lines], colWidths=[174 * mm])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f4fbfb")), ("BOX", (0, 0), (-1, -1), 0.8, TEAL), ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 3)]))
    E.append(t)

E.append(Paragraph("Health · Under the weather", H1))
E.append(Paragraph("Words, sounds and the text from our lessons on 15 and 19 December · Слова, звуки й текст з уроків 15 і 19 грудня", UA))
E.append(Paragraph("How to use it: read a line aloud, look at the sounds in /…/, say it again. Then cover the English and say it from the Ukrainian. "
                   "<br/>Як працювати: прочитайте вголос, подивіться на звуки в /…/, скажіть ще раз. Потім закрийте англійську й скажіть слово з української.", SM))

# 1 text with transcriptions
h2("1. The text from our lesson", "текст із транскрипціями")
TXT = [("On Monday morning I woke up and felt <b>under the weather</b>. I had a <b>headache</b> and a <b>sore throat</b>, and my nose was <b>blocked</b>.",
        "under the weather – нездужати · headache /ˈhedeɪk/ · sore throat /ˌsɔː ˈθrəʊt/ · blocked /blɒkt/ – закладений"),
       ("By lunchtime I had a <b>temperature</b>, too. My whole body <b>ached</b>, I had a terrible <b>cough</b> and I lost my <b>appetite</b>.",
        "temperature /ˈtemprətʃə/ · ached /eɪkt/ · cough /kɒf/ · appetite /ˈæpɪtaɪt/"),
       ("My colleague said, “It sounds like <b>the flu</b>. Go home, drink tea with <b>honey</b> and lemon, and stay in bed.” So I did.",
        "the flu /fluː/ – грип · honey /ˈhʌni/ – мед"),
       ("Now I feel much better. My throat is not so <b>sore</b>, and my temperature is normal. <b>Mind over matter!</b>",
        "sore /sɔː/ – болить, запалене · mind over matter – сила духу над тілом")]
for en, notes in TXT:
    E.append(KeepTogether([Paragraph(en, P), Paragraph(notes, SM), Spacer(1, 5)]))

# 2 hard words
h2("2. Words and their sounds", "слова і як вони звучать")
W = [("a headache", "/ˈhedeɪk/", "головний біль", "ch = k, наголос на HEAD"), ("a toothache", "/ˈtuːθeɪk/", "зубний біль", ""), ("an earache", "/ˈɪəreɪk/", "біль у вусі", "r майже не чути"),
     ("a stomach ache", "/ˈstʌmək eɪk/", "біль у животі", "stomach = «стамек»"), ("a backache", "/ˈbækeɪk/", "біль у спині", ""),
     ("a sore throat", "/ˌsɔː ˈθrəʊt/", "біль у горлі", "th – язик між зубами"), ("a temperature", "/ˈtemprətʃə/", "температура", "4 склади, не 5"),
     ("a (high) fever", "/ˈfiːvə/", "гарячка, (висока) температура", ""), ("the flu", "/fluː/", "грип", "завжди the"), ("a cold", "/kəʊld/", "застуда", ""),
     ("a cough / to cough", "/kɒf/", "кашель / кашляти", "gh = f"), ("to sneeze", "/sniːz/", "чхати", ""), ("a runny nose", "/ˈrʌni nəʊz/", "нежить", "або a dripping nose"),
     ("a rash", "/ræʃ/", "висип", ""), ("an allergy", "/ˈælədʒi/", "алергія", "наголос на AL"), ("asthma", "/ˈæsmə/", "астма", "th не читається"),
     ("an upset stomach", "/ʌpˈset ˈstʌmək/", "розлад шлунка", ""), ("a nosebleed", "/ˈnəʊzbliːd/", "кровотеча з носа", ""),
     ("breath / out of breath", "/breθ/", "дихання / задихатися", ""), ("appetite", "/ˈæpɪtaɪt/", "апетит", ""), ("to swallow", "/ˈswɒləʊ/", "ковтати", ""),
     ("sweating", "/ˈswetɪŋ/", "пітливість", "ea = e"), ("chilly", "/ˈtʃɪli/", "холоднувато, морозить", ""), ("to shiver", "/ˈʃɪvə/", "тремтіти", ""),
     ("a thermometer", "/θəˈmɒmɪtə/", "термометр", "наголос на MOM"), ("an inhaler", "/ɪnˈheɪlə/", "інгалятор", ""), ("aspirin", "/ˈæsprɪn/", "аспірин", "2 склади"),
     ("a painkiller", "/ˈpeɪnkɪlə/", "знеболювальне", "pain + killer"), ("drops", "/drɒps/", "краплі", ""), ("tissues", "/ˈtɪʃuːz/", "паперові хустинки", "ss = ш"),
     ("herbal tea", "/ˈhɜːbl tiː/", "трав'яний чай", ""), ("nature / natural", "/ˈneɪtʃə/ /ˈnætʃrəl/", "природа / природний", "звук змінюється!")]
table(["Word", "Sounds", "Українською", "Tip"], [list(w) for w in W], [42, 36, 52, 44])

# 3 pain
h2("3. Pain, ache or hurt?", "як сказати, що болить")
box(["<b>pain</b> – будь-який біль: <i>a sharp / severe / mild / burning pain</i>; <i>a pain in my hand</i>.",
     "<b>ache</b> – ниючий біль: <i>headache, toothache, earache, backache, stomach ache</i>; дієслово: <i>My whole body aches.</i>",
     "<b>hurt</b> – дієслово: <i>My back hurts. It hurts when I swallow.</i>",
     "<b>I have = I've got</b>: <i>I have a headache = I've got a headache.</i>",
     "<b>a / an / the</b>: <i>a headache, a sore throat, a high fever, a rash, an earache, an upset stomach</i> – але <i>the flu</i>."])

# 4 phrases
h2("4. Useful phrases", "сталі вирази")
PH = [("I feel under the weather.", "Нездужаю, почуваюся не дуже."), ("blow your nose", "висякатися"), ("get out of breath", "задихатися, захекатися"),
      ("lose your appetite / your voice", "втратити апетит / голос"), ("It hurts when I swallow.", "Боляче, коли ковтаю."),
      ("X has to do with Y.", "X пов'язаний з Y. (Hay fever has to do with flowers.)"), ("Mind over matter.", "Сила духу над тілом."), ("Get well soon!", "Одужуйте!")]
table(["English", "Українською"], [list(p) for p in PH], [70, 104])

# 5 19.12
h2("5. From our lesson on 19 December", "з уроку 19 грудня")
box(["<b>Why is she ill? – a guess about the past:</b> she <b>might / may have</b> + 3-тя форма. <i>She might have eaten ice cream outside. He may have worked a lot.</i> Завжди <b>have</b>, ніколи has, і без maybe.",
     "<b>Advice now:</b> she <b>should</b> + дієслово. <i>She should take a painkiller. He should see a dentist.</i>",
     "<b>Advice about the past:</b> <b>should have</b> + 3-тя форма. <i>You should have taken a pill two days ago.</i> – Треба було давно прийняти.",
     "<b>Appointments:</b> <i>make / book / schedule an appointment</i> – записатися; <i>reschedule</i> – перенести; <i>miss</i> – пропустити.",
     "<b>turn / get + колір:</b> <i>His skin is turning (getting) red.</i>",
     "<b>work or job?</b> <i>I have a lot of <b>work</b></i> (обсяг роботи, не рахуємо) · <i>I have a <b>job</b>, You did a great <b>job</b></i> (посада, конкретна справа).",
     "<b>I want them to be…</b> – Я хочу, щоб вони були… Також <i>I expect you to…</i>"])
E.append(Spacer(1, 6))
EX = [("very big", "huge /hjuːdʒ/"), ("very small", "tiny /ˈtaɪni/"), ("very angry", "furious /ˈfjʊəriəs/"), ("very tired", "exhausted /ɪɡˈzɔːstɪd/"),
      ("very hungry", "starving /ˈstɑːvɪŋ/"), ("very cold", "freezing /ˈfriːzɪŋ/"), ("very wet", "soaking wet / dripping wet")]
table(["very + adjective", "Extreme adjective (без very і без more)"], [list(x) for x in EX], [60, 114])
E.append(Spacer(1, 6))
MORE = [("spend / make a fortune", "/ˈfɔːtʃuːn/", "витратити / заробити цілий статок"), ("wealth, a wealthy person", "/welθ/", "статки, заможна людина"),
        ("wrap (up) presents, wrapping paper", "/ræp/", "загортати подарунки, пакувальний папір"), ("family members", "", "члени родини"),
        ("Hold your horses!", "", "Не жени коней! Не поспішай."), ("Easy, tiger!", "", "Спокійніше! (жартома)"), ("a rehearsal", "/rɪˈhɜːsl/", "репетиція")]
table(["English", "Sounds", "Українською"], [list(x) for x in MORE], [62, 30, 82])

# 6 EN-PT-UA
src = open(__import__("os").path.join(__import__("os").path.dirname(__file__), "build_en_pt_words.py")).read()
ns = {}; exec(src[src.index("PAT = "):src.index("S = []")], ns); exec(src[src.index("FF = "):src.index('S.append(("2"')], ns)
h2("6. English – Português – Українська", "схожі закінчення")
E.append(Paragraph("If you know the Portuguese word, you can often guess the English one. Знаєте португальське слово – часто можете вгадати англійське. Але звучання інше!", SM))
for en, pt, ua, ws in ns["PAT"]:
    E.append(KeepTogether([Paragraph('<font color="#2b8185"><b>%s</b></font> = <font color="#1b7a3d"><b>%s</b></font> = %s' % (en, pt, ua), st("pat", spaceBefore=6, spaceAfter=2)),
                           Table([[Paragraph(a, CELLB), Paragraph(b, CELL), Paragraph(c, CELL)] for a, b, c in ws], colWidths=[50 * mm, 55 * mm, 69 * mm],
                                 style=[("LINEBELOW", (0, 0), (-1, -1), 0.4, colors.HexColor("#d9e6e6")), ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2)])]))
h2("⚠ False friends", "схожі, але значать інше")
table(["Português", "In English it is…", "But the English word…"], [list(f) for f in ns["FF"]], [40, 64, 70])
E.append(Spacer(1, 10)); E.append(Paragraph("Valentyna Hordiienko · Middle Learning Architect", SM))

def foot(c, d):
    c.saveState(); c.setFont("D", 8); c.setFillColor(GREY); c.drawRightString(200 * mm, 10 * mm, "Health · Under the weather · %d" % d.page); c.restoreState()
SimpleDocTemplate(OUT, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=16 * mm, title="Health · Under the weather", author="Valentyna Hordiienko").build(E, onFirstPage=foot, onLaterPages=foot)
print("ok", OUT)
