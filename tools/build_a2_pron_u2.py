"""A2 Unit 2 · Pronunciation bank 2.2 (/iː/, /ɪ/, /aɪ/ — P2.01–P2.05) and 2.3 (/tʃ/, /dʒ/, ch = /k/ — P2.06–P2.09),
with the original book audio (mp3 next to the page in ../audio/). Listen and repeat → sort → find the sound in sentences → say it.
Usage: python3 build_a2_pron_u2.py LESSONS_DIR [STUDENT_CODE]
"""
import sys, os
from u2kit import *
ROOT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""


def words(ws):
    return '<div class="words">%s</div>' % "".join("<span>%s</span>" % w for w in ws.split())


def p22():
    K, H = {}, {}
    s1 = (bsec("Pronunciation bank 2.2", '<span class="ipa">/iː/, /ɪ/ and /aɪ/</span>') + ins("1", "Listen and repeat.", "Слухай і повторюй кожне слово. Можна кілька разів.") +
          aud("../audio/p2-01.mp3", "P2.01", None, '<span class="ipa">/iː/</span> — long “ii”') + words("feel meet see week clean each leave team") +
          aud("../audio/p2-02.mp3", "P2.02", None, '<span class="ipa">/ɪ/</span> — short “i”') + words("give film fit lift quick six with gym") +
          aud("../audio/p2-03.mp3", "P2.03", None, '<span class="ipa">/aɪ/</span> — “ai”') + words("fly why light night like price site white") +
          card('💡 <span class="ipa">/iː/</span> — довгий звук, як «іі» (усміхнись). <span class="ipa">/ɪ/</span> — короткий, між «і» та «и». <span class="ipa">/aɪ/</span> — «ай».'))
    S = [("free", "iː"), ("bill", "ɪ"), ("time", "aɪ"), ("team", "iː"), ("ship", "ɪ"), ("buy", "aɪ"), ("need", "iː"), ("list", "ɪ"), ("size", "aɪ")]
    for i, (_, a) in enumerate(S): K["a_%d" % (i + 1)] = [a]
    H["a"] = "ee / ea часто = /iː/ (free, team). Коротке i між приголосними = /ɪ/ (bill, list). i + e в кінці, -y, -uy = /aɪ/ (time, size, buy)."
    s1b = (bsec("Pronunciation bank 2.2") + ins("1B", "Say the word. Which sound is it?", "Скажи слово вголос і обери звук.") +
           choose("a", K, [("<b>%s</b>" % w, ["iː", "ɪ", "aɪ"], a) for w, a in S]))
    s2 = (bsec("Pronunciation bank 2.2") + ins("2", "Listen and repeat.", "Слухай і повторюй трійки слів — відчуй різницю.") + aud("../audio/p2-04.mp3", "P2.04") +
          '<table class="tbl"><tr><th class="ipa">/iː/</th><th class="ipa">/ɪ/</th><th class="ipa">/aɪ/</th></tr>' +
          "".join("<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % t for t in [("feel", "fill", "file"), ("feet", "fit", "fight"), ("seat", "sit", "site"), ("team", "Tim", "time")]) + "</table>")
    SENT = [("They deliver meals on motorbikes.", "meals", "motorbikes"), ("You can order meat, fish or vegetable rice.", "meat", "rice"),
            ("They supply drinks in one-litre bottles.", "one-litre", "supply"), ("Can you buy some milk, please?", "please", "buy"),
            ("What size is the big green box?", "green", "size")]
    rows = ""
    for i, (s, ee, ai) in enumerate(SENT):
        ws = [w.strip(".,?") for w in s.split()]
        K["b_%d" % (i + 1)] = [ee]; K["c_%d" % (i + 1)] = [ai]
        rows += '<div class="row">%d %s<br><small class="ipa">/iː/</small> %s%s<br><small class="ipa">/aɪ/</small> %s%s</div>' % (
            i + 1, s, radios("b_%d" % (i + 1), [(w, w) for w in ws]), fb("b_%d" % (i + 1)), radios("c_%d" % (i + 1), [(w, w) for w in ws]), fb("c_%d" % (i + 1)))
    H["b"] = "/iː/ — довге «іі»: meals, meat… шукай ea, ee, ease, itre."; H["c"] = "/aɪ/ — «ай»: bikes, rice, supply, buy, size."
    s3 = (bsec("Pronunciation bank 2.2") + ins("3", "Listen. In each sentence, choose one word with <span class=\"ipa\">/iː/</span> and one word with <span class=\"ipa\">/aɪ/</span>.",
          "Послухай речення. У кожному обери слово зі звуком /iː/ і слово зі звуком /aɪ/.") + aud("../audio/p2-05.mp3", "P2.05") + rows +
          '<div class="ctl"><button class="btn" onclick="chkRad(\'b\');chkRad(\'c\')">Check</button><span class="res" id="r_b"></span> <span class="res" id="r_c"></span></div>' +
          card("🗣 <b>Say it:</b> <i>Six team leaders need a quick meeting at five. — Is there a big screen in the meeting room? — Yes, and it’s free this week.</i>", "say") +
          '<div style="margin-top:18px">%s</div>' % (SELF % "I can say /iː/, /ɪ/ and /aɪ/ clearly (team – Tim – time)."))
    build(os.path.join(ROOT, "2-2/all/pron.html"), "2.2", "Pronunciation bank", "PRONUNCIATION", "/iː/, /ɪ/ and /aɪ/ — feel, fill, file",
          "BP A2 2.2 Pronunciation bank · Pronunciation", CODE, [("1", s1), ("1B", s1b), ("2", s2), ("3", s3)], K, H,
          skills={"a": "pronunciation", "b": "pronunciation", "c": "pronunciation"}, footer="Business Partner A2, Pronunciation bank 2.2 · audio P2.01–P2.05 © Pearson 2020. ")


def p23():
    K, H = {}, {}
    s1 = (bsec("Pronunciation bank 2.3", '<span class="ipa">/tʃ/ and /dʒ/</span>') + ins("1", "Listen and repeat.", "Слухай і повторюй.") +
          aud("../audio/p2-06.mp3", "P2.06", None, '<span class="ipa">/tʃ/</span> — like «ч»') + words("chairs check choose kitchen picture attach touch which") +
          aud("../audio/p2-07.mp3", "P2.07", None, '<span class="ipa">/dʒ/</span> — like «дж»') + words("job journey just subject urgent bridge message page") +
          card('💡 <span class="ipa">/tʃ/</span>: ch, tch, -ture (picture). <span class="ipa">/dʒ/</span>: j, -dge, -ge, часто g перед e/i (urgent, message).'))
    S = [("charge", "tʃ"), ("manager", "dʒ"), ("lunch", "tʃ"), ("large", "dʒ"), ("watch", "tʃ"), ("January", "dʒ"), ("chat", "tʃ"), ("change", "tʃ"), ("project", "dʒ")]
    for i, (_, a) in enumerate(S): K["a_%d" % (i + 1)] = [a]
    H["a"] = "ch / tch = «ч» (charge, watch, chat). j / -ge / g = «дж» (January, large, manager). У change — ch на початку, «ч»."
    s1b = (bsec("Pronunciation bank 2.3") + ins("1B", "Say the word. /tʃ/ or /dʒ/?", "Скажи слово вголос: «ч» чи «дж»?") +
           choose("a", K, [("<b>%s</b>" % w, ["tʃ", "dʒ"], a) for w, a in S]))
    W8 = [("charge", "tʃ"), ("chemical", "k"), ("exchange", "tʃ"), ("purchase", "tʃ"), ("machine", "ʃ"), ("research", "tʃ"), ("schedule", "k"), ("school", "k"), ("technical", "k")]
    for i, (_, a) in enumerate(W8): K["b_%d" % (i + 1)] = [a]
    H["b"] = "ch = /k/ у словах з грецьких коренів: chemical, school, technical, schedule (брит. також /ʃ/). machine — /ʃ/ «ш»."
    s2 = (bsec("Pronunciation bank 2.3") + ins("2", "Listen. Is <b>ch</b> /tʃ/, /k/ or /ʃ/?", "Послухай: як читається ch — «ч», «к» чи «ш»?") + aud("../audio/p2-08.mp3", "P2.08") +
          choose("b", K, [("<b>%s</b>" % w, ["tʃ", "k", "ʃ"], a) for w, a in W8]))
    SENT = [("This is the agenda for the March conference.", "March", "agenda"), ("We have ten regional centres in China.", "China", "regional"),
            ("Each budget meeting is difficult.", "Each", "budget"), ("Digital projects are never cheap.", "cheap", "Digital")]
    rows = '<div class="row ex0"><i>0 I have cheese sandwiches for lunch. → /tʃ/ cheese, lunch</i></div>'
    for i, (s, tch, dj) in enumerate(SENT):
        ws = [w.strip(".,?") for w in s.split()]
        K["c_%d" % (i + 1)] = [tch]; K["d_%d" % (i + 1)] = [dj] + (["projects"] if dj == "Digital" else [])
        rows += '<div class="row">%d %s<br><small class="ipa">/tʃ/</small> %s%s<br><small class="ipa">/dʒ/</small> %s%s</div>' % (
            i + 1, s, radios("c_%d" % (i + 1), [(w, w) for w in ws]), fb("c_%d" % (i + 1)), radios("d_%d" % (i + 1), [(w, w) for w in ws]), fb("d_%d" % (i + 1)))
    H["c"] = "«ч»: March, China, Each, cheap."; H["d"] = "«дж»: agenda, regional, budget, Digital (у 4 — ще projects)."
    s3 = (bsec("Pronunciation bank 2.3") + ins("3", "Listen and repeat. Then choose a word with /tʃ/ and a word with /dʒ/ in each sentence.",
          "Послухай і повтори речення. Потім у кожному обери слово з «ч» і слово з «дж».") + aud("../audio/p2-09.mp3", "P2.09") + rows +
          '<div class="ctl"><button class="btn" onclick="chkRad(\'c\');chkRad(\'d\')">Check</button><span class="res" id="r_c"></span> <span class="res" id="r_d"></span></div>' +
          card("🗣 <b>Say it:</b> <i>Thank you for your enquiry. There’s no delivery charge for large orders. Please check the attached page and change the date if it’s urgent.</i>", "say") +
          '<div style="margin-top:18px">%s</div>' % (SELF % "I can say /tʃ/ and /dʒ/ clearly (charge – large)."))
    build(os.path.join(ROOT, "2-3/all/pron.html"), "2.3", "Pronunciation bank", "PRONUNCIATION", "/tʃ/ and /dʒ/ — check, job · ch = /k/ in school",
          "BP A2 2.3 Pronunciation bank · Pronunciation", CODE, [("1", s1), ("1B", s1b), ("2", s2), ("3", s3)], K, H,
          skills={"a": "pronunciation", "b": "pronunciation", "c": "pronunciation", "d": "pronunciation"}, footer="Business Partner A2, Pronunciation bank 2.3 · audio P2.06–P2.09 © Pearson 2020. ")


p22(); p23()
