# -*- coding: utf-8 -*-
"""English – Portuguese – Ukrainian word patterns (promised to Larysa 15.12, sent 19.12.2026).
Usage: python3 build_en_pt_words.py OUT_FILE [STUDENT_CODE]"""
import sys, json, html as H
from bp_page import page, fb, sel, inp, ta, ctl, SELF
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
K, HINT, WHY = {}, {}, {}
e = lambda s: H.escape(s, quote=True)
def say(t, label="▶"): return '<button class="tts" type="button" data-say="%s">%s</button>' % (e(t), label)
PAT = [("-ly", "-mente", "-но, -о", [("totally", "totalmente", "повністю"), ("completely", "completamente", "цілком"), ("absolutely", "absolutamente", "абсолютно"), ("naturally", "naturalmente", "природно"), ("normally", "normalmente", "зазвичай"), ("definitely", "definitivamente", "точно, безперечно"), ("rapidly", "rapidamente", "швидко"), ("finally", "finalmente", "нарешті")]),
       ("-tion /ʃn/", "-ção", "-ція", [("situation", "situação", "ситуація"), ("organization", "organização", "організація"), ("education", "educação", "освіта"), ("motivation", "motivação", "мотивація"), ("vaccination", "vacinação", "вакцинація"), ("communication", "comunicação", "комунікація"), ("information", "informação", "інформація"), ("complication", "complicação", "ускладнення")]),
       ("-ity", "-idade", "-ість", [("activity", "atividade", "активність"), ("possibility", "possibilidade", "можливість"), ("reality", "realidade", "реальність"), ("quality", "qualidade", "якість"), ("university", "universidade", "університет"), ("electricity", "eletricidade", "електрика")]),
       ("-ble", "-vel", "-ний", [("possible", "possível", "можливий"), ("impossible", "impossível", "неможливий"), ("responsible", "responsável", "відповідальний"), ("comfortable", "confortável", "зручний"), ("terrible", "terrível", "жахливий"), ("probable", "provável", "ймовірний")]),
       ("-ous", "-oso", "-ний, -ий", [("famous", "famoso", "відомий"), ("nervous", "nervoso", "знервований"), ("delicious", "delicioso", "смачний"), ("curious", "curioso", "допитливий"), ("generous", "generoso", "щедрий")]),
       ("-ent / -ant", "-ente / -ante", "-ний", [("different", "diferente", "різний"), ("important", "importante", "важливий"), ("intelligent", "inteligente", "розумний"), ("patient", "paciente", "терплячий; пацієнт"), ("elegant", "elegante", "елегантний")]),
       ("-ic", "-ico", "-ічний", [("public", "público", "публічний"), ("fantastic", "fantástico", "фантастичний"), ("practical", "prático", "практичний"), ("economic", "económico", "економічний"), ("allergic", "alérgico", "алергічний")])]
S = []
html_t = ""
for en, pt, ua, ws in PAT:
    rows = "".join('<tr><td>%s <b>%s</b></td><td>%s</td><td>%s</td></tr>' % (say(a), e(a), e(b), e(c)) for a, b, c in ws)
    html_t += '<h3 class="ph"><span class="en">%s</span> = <span class="pt">%s</span> = <span class="ua2">%s</span></h3><table class="wt"><tr><th>English</th><th>Português</th><th>Українська</th></tr>%s</table>' % (e(en), e(pt), e(ua), rows)
S.append(("1", '<div class="bsec">Word patterns</div>'
 '<p class="ins">Many English words have the same "body" as Portuguese words — only the ending changes. If you know the Portuguese word, you can often guess the English one. Press ▶ to hear the English word: the sound is often different from the spelling! '
 '<span class="ua">Багато англійських слів мають те саме «тіло», що й португальські, — змінюється лише закінчення. Знаєте португальське слово — часто можете вгадати англійське. Натисніть ▶, щоб почути англійське слово: звучання часто відрізняється від написання!</span></p>' + html_t))
FF = [("constipado", "has a cold — застуджений", "constipated = закреп!"), ("puxar", "pull — тягнути", "push = штовхати"), ("actual / atualmente", "current / now — теперішній, зараз", "actually = насправді"),
      ("pretender", "intend — мати намір", "pretend = вдавати"), ("assistir", "watch — дивитися", "assist = допомагати"), ("esquisito", "strange — дивний", "exquisite = вишуканий"), ("pasta", "folder — папка", "pasta = макарони")]
S.append(("2", '<div class="bsec">⚠️ Careful: false friends</div>'
 '<p class="ins">These look the same but mean something different. <span class="ua">Ці слова схожі, але значать інше. Особливо важливо для теми здоров\'я — перше слово!</span></p>'
 '<table class="wt"><tr><th>Português</th><th>In English it is…</th><th>But the English word…</th></tr>' + "".join('<tr><td><b>%s</b></td><td>%s</td><td class="warn">%s</td></tr>' % (e(a), e(b), e(c)) for a, b, c in FF) + '</table>'))
G3 = [("absolutamente", "absolutely"), ("organização", "organization"), ("possibilidade", "possibility"), ("responsável", "responsible"), ("famoso", "famous"), ("importante", "important"), ("fantástico", "fantastic"), ("normalmente", "normally"), ("informação", "information"), ("qualidade", "quality")]
rows = '<div class="row ex0"><span class="z">0</span> totalmente → <b>totally</b> <span class="done">✓ example</span></div>'
for n, (p, a) in enumerate(G3, 1):
    k = "g3_%d" % n; K[k] = [a]; HINT[k] = "Подивіться на закінчення в таблиці вище."; WHY[k] = "%s → %s" % (p, a)
    rows += '<div class="row">%d. <b>%s</b> → %s%s %s</div>' % (n, e(p), inp(k, 160, "English word"), fb(k), say(a))
S.append(("3", '<div class="bsec">Guess the English word</div>'
 '<p class="ins"><b class="x">3</b>Write the English word. Then press ▶ and say it aloud. <span class="ua">Напишіть англійське слово. Потім натисніть ▶ і скажіть його вголос.</span></p>' + rows + ctl("g3")))
S.append(("4", '<div class="bsec">★ Your words</div>'
 '<p class="ins"><b class="x">4</b>Find 5 more Portuguese words with these endings and guess the English word. We\'ll check them in class. '
 '<span class="ua">Знайдіть ще 5 португальських слів з такими закінченнями і вгадайте англійське слово. Перевіримо на уроці.</span></p>'
 + ta("x4", "felizmente → happily? · ...", 70) + '<div style="margin-top:20px">%s</div>' % (SELF % "Я можу вгадати англійське слово за португальським. Наскільки впевнено?")))
src = open("build_out_9-1_hw.py").read()
exec(src[src.index('JS = r"""'):src.index('SK = {')])
JS += """
document.head.insertAdjacentHTML("beforeend",`<style>.wt{width:100%;border-collapse:collapse;margin:6px 0 16px;font-size:15.5px}.wt th{background:#e6f4f4;color:#2b8185;text-align:left;padding:7px}.wt td{border-bottom:1px solid #e6ecec;padding:6px 7px}
.ph{font-size:18px;margin:18px 0 4px}.ph .en{color:#2b8185}.ph .pt{color:#1b7a3d}.ph .ua2{color:#555}.warn{color:#b23a48}.ex0{background:#f4fbfb;border-radius:8px;padding:8px 10px}.z{display:inline-block;min-width:22px;font-weight:700;color:#2b8185}.done{color:#2b8185;font-size:13px;margin-left:6px}</style>`);"""
html = page("PT", "English – Portuguese – Ukrainian", "WORDS", "Я використовую португальську, щоб вгадувати й запам'ятовувати англійські слова.",
            "Words · English – Portuguese patterns", CODE, S, K, [], acc="#3fa9ad", acc2="#e6f4f4", dark="#2b8185", grad2="#5cc1c4", footer="", extra_js=JS, skills={"g3": "vocabulary"})
open(OUT, "w").write(html); print("ok", OUT)
