"""Business Partner A2 · 2.1 Orders and deliveries — IN CLASS for the FLIPPED version (after 'Before class').
Class time = speaking: the words come back, the student retells the real story, asks about quantities, does an info gap and orders gifts.
Usage: python3 build_a2_2-1_class.py LESSON_DIR [STUDENT_CODE] -> LESSON_DIR/all/fclass.html
"""
import sys, os, json
from bp_page import page, fb, sel, inp, ta, ctl, SELF
from vocab_a2 import lesson
import vcard
ROOT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
ACC, ACC2, DARK, GR2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
_, GROUPS = lesson("2.1")
VOC, VJS = vcard.build(GROUPS, ACC, ACC2, DARK, show_uk=True)
def ua(t): return '<span class="ua">🇺🇦 %s</span>' % t
K = {}
s1 = ('<div class="bsec">Warm-up</div><p class="ins"><b class="x">1</b>Talk with your teacher. ' + ua("Розмова: відповідай повними реченнями.") + '</p>' +
      '<div class="qgrid">' + "".join('<div class="qc">%s</div>' % q for q in ["Did you buy anything on Black Friday?", "How many gifts do you need this year?", "How much money do you usually spend on gifts?", "Home delivery or a parcel locker — what do you prefer? Why?"]) + '</div>')
CARDS = [("оформити замовлення", "place an order"), ("доставляти посилки", "deliver parcels"), ("здійснювати доставки", "make deliveries"), ("немає в наявності", "out of stock"), ("в наявності", "in stock"),
         ("забрати посилку з поштомата", "collect a parcel from a parcel locker"), ("відстежувати посилку", "track a parcel"), ("повернути подарунок", "return a gift"), ("постачальник", "a supplier"),
         ("небагато людей", "not many people"), ("багато посилок", "a lot of parcels"), ("Скільки часу…?", "How much time…?"), ("Скільки подарунків…?", "How many gifts…?"), ("замовляти подарунки онлайн", "order gifts online")]
s2 = ('<div class="bsec">Words back</div><p class="ins"><b class="x">2</b>Words from your homework. See the Ukrainian — say it in English. Then make a sentence about <b>you</b>. '
      + ua("Бачиш українською — скажи англійською і склади речення про себе.") + '</p>'
      '<div class="prog" id="p4"></div><div class="fc"><div class="uaw" id="u4"></div><div class="enw" id="e4"></div></div>'
      '<div style="text-align:center"><button class="btn l" onclick="sh4()">Show</button> <button class="btn" onclick="nx4()">Next →</button> <button class="btn l" onclick="mx4()">🔀 Mix</button></div>')
s3 = ('<div class="bsec">The real story</div><p class="ins"><b class="x">3</b>Tell your teacher about Nova Poshta in December. Use the words in the boxes. ' + ua("Розкажи про Нову пошту в грудні своїми словами. Не читай — дивись тільки на підказки.") + '</p>' +
      '<div class="qgrid">' + "".join('<div class="qc">%s</div>' % q for q in ["📦 Ukraine’s leading … company · delivers …", "🌙 every evening · online shops · a lot of parcels · terminals",
                                                                            "🏆 22 December 2025 · a record · 2.4 million", "🗄️ parcel lockers · 34,000 · the most in Europe · not many people … queue",
                                                                            "🤝 December tradition · office workers · help at …", "↩️ after New Year · return a gift · wrong size"]) + '</div>' +
      '<div class="card">💬 What do you think about the tradition with office workers? Would you like it in your company?</div>')
s4 = ('<div class="bsec">How many? How much?</div><p class="ins"><b class="x">4</b>Ask your teacher your 5 questions from homework (step 9). Then answer her questions. ' + ua("Спершу ти питаєш, потім вчителька. Слухай: many чи much?") + '</p>' +
      '<div class="card">money · gifts · time · parcels · chocolate · people · coffee · cards → <b>How many…? / How much…?</b></div>' + ta("c4", "Teacher’s answers — short notes: …", 60))
SHOP = [("gift boxes", "40"), ("chocolate sets", "a lot of"), ("mugs", "5"), ("red boxes", "—"), ("delivery by 19 December", "yes")]
s5 = ('<div class="bsec">Info gap</div><p class="ins"><b class="x">5</b>Your teacher has information about the gift shop <b>Giftly</b>. Ask questions and complete the table. ' + ua("Запитуй вчительку і заповнюй таблицю: How many…? Do you have any…? Is it in stock?") + '</p>' +
      '<table class="tb"><tr><th>Giftly</th><th>How many / Is it in stock?</th></tr>' + "".join('<tr><td>%s</td><td>%s</td></tr>' % (w, inp("i5_%d" % (i + 1), 200)) for i, (w, _) in enumerate(SHOP)) + '</table>' +
      '<p class="hint">Example: <i>How many gift boxes do you have? · Do you have any red boxes? · Can you deliver by 19 December?</i></p>')
s6 = ('<div class="bsec task">Task</div><p class="ins"><b class="x">6</b>BrightCode needs New Year gifts for 25 people. Call Giftly (your teacher) and place your order. ' + ua("Рольова гра: ти PM, вчителька — магазин.") + '</p>'
      '<div class="role r1"><b>You — Maryna, BrightCode:</b> 25 people · budget 1,000 hryvnias a person · delivery by Friday 19 December · a parcel locker or the office?</div>'
      '<div class="role r2"><b>Teacher — Giftly:</b> some things are out of stock; offer something else.</div>' + ta("o6", "My order: …", 60))
s7 = ('<div class="bsec">Your opinion</div><p class="ins"><b class="x">7</b>25 boxes: home delivery to the office, a parcel locker or the post office? Discuss with your teacher. ' + ua("Обговоріть: що краще для 25 коробок і чому.") + '</p>' +
      '<div class="card">I think … is the best because … · We don’t have much time … · A lot of / Not many … · I agree / I don’t agree because …</div>' +
      '<div style="margin-top:20px">%s</div>' % (SELF % "I can talk about orders, deliveries and quantities. How well can you do this now?"))
XJS = r"""document.head.insertAdjacentHTML("beforeend",`<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}
.card{border:1px solid #d6dbe4;border-radius:10px;padding:12px 16px;background:#fff;margin:10px 0}.qgrid{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:10px 0}@media(max-width:700px){.qgrid{grid-template-columns:1fr}}.qc{background:#e3eefb;border-radius:10px;padding:12px 14px;font-size:17px}
.fc{border:2px solid #e3eefb;border-radius:14px;padding:26px 16px;text-align:center;margin:10px 0;min-height:130px;background:#fff}.fc .uaw{font-size:26px;font-weight:700;margin:8px 0}.fc .enw{font-size:24px;color:#2a5fb0;visibility:hidden}.prog{color:#777;font-size:14px}
.tb{border-collapse:collapse;margin:10px 0;background:#fff}.tb th,.tb td{border:1px solid #dde2ea;padding:6px 10px}.tb th{background:#e3eefb}.role{border-radius:8px;padding:10px 14px;margin:8px 0}.r1{background:#e3eefb}.r2{background:#eaf7ee}</style>`);
let C4=""" + json.dumps(CARDS, ensure_ascii=False) + r""",i4=0;
function d4(){const c=C4[i4];document.getElementById("u4").textContent=c[0];const e=document.getElementById("e4");e.textContent=c[1];e.style.visibility="hidden";document.getElementById("p4").textContent=(i4+1)+" / "+C4.length}
function sh4(){document.getElementById("e4").style.visibility="visible"}function nx4(){i4=(i4+1)%C4.length;d4()}function mx4(){C4.sort(()=>Math.random()-.5);i4=0;d4()}
mx4();"""
secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6), ("7", s7)]
h_ = page("2.1", "Orders and deliveries", "IN CLASS", "In class after ‘Before class’: words back, the real story, How many / How much, info gap, ordering gifts.", "BP A2 2.1 Orders and deliveries · In class (flipped)", CODE, secs, K, VOC,
          acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2, footer="Flipped version: Before class → In class. ", extra_js=VJS + XJS)
d = os.path.join(ROOT, "all"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "fclass.html"), "w").write(h_); print("ok", d, len(h_))
