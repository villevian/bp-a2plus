# -*- coding: utf-8 -*-
"""A2 · 2.1 Orders and deliveries — BEFORE CLASS (flipped classroom version; the normal lesson stays as it is).
At home the student reads a text (Nova Poshta in December — real facts from company reports), works deeply with the chunks
(lexical approach, Bloom: remember → understand → notice → apply → evaluate → create) and comes to class with the words.
Checks never show the right answer — only where to look. Ukrainian instructions (Maryna ≈ A1+).
Usage: python3 build_a2_2-1_flip.py OUT_FILE [STUDENT_CODE]
"""
import sys, json, random, re
from bp_page import page, fb, sel, inp, ta, ctl, SELF
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
random.seed(21)
K, HINT = {}, {}

VOC = [("Orders", ["place an order", "order online", "a supplier", "in stock", "out of stock", "a gift box"]),
       ("Deliveries", ["deliver a parcel", "make deliveries", "a courier", "a parcel locker", "collect a parcel", "track a parcel", "return a gift"]),
       ("Quantities", ["How many …?", "How much …?", "a lot of", "not many / not much", "some / any"])]

P = [("December is the <c ua='найбожевільніший місяць'>craziest month</c> for Nova Poshta, Ukraine’s leading delivery company. People <c ua='замовляють подарунки онлайн'>order gifts online</c> for family, friends and colleagues — and the company <c ua='доставляє'>delivers</c> them all. 🎄"),
     ("Every evening, online shops send their orders. At night, big terminals sort <c ua='багато посилок'>a lot of parcels</c> — up to 50,000 an hour. In the morning, couriers <c ua='здійснюють доставки'>make deliveries</c> all over the country."),
     ("Before New Year, people <c ua='оформлюють замовлення'>place an order</c> and want it the next day! But some gifts are <c ua='немає в наявності'>out of stock</c>, so the shop and the <c ua='постачальник'>supplier</c> need more time. On 22 December 2025, Nova Poshta processed a record: 2.4 million parcels in one day!"),
     ("A lot of people <c ua='забирають посилку з поштомата'>collect their parcel from a parcel locker</c>. It’s fast, and you don’t need to wait at home. Nova Poshta has over 34,000 parcel lockers — the most in Europe! <c ua='Небагато людей'>Not many people</c> want to wait in a queue now."),
     ("In the app you can <c ua='відстежувати посилку'>track your parcel</c>. People ask <c ua='багато питань'>a lot of questions</c>: “Where is my parcel?” “How much time do I need to wait?”"),
     ("The company has a nice December tradition: office workers help at branches, at terminals and as couriers. In 2025, about 1,000 colleagues joined. And after New Year? A lot of people <c ua='повертають подарунок'>return a gift</c> — wrong size, wrong colour. That’s normal!"),
     ("<b>Tip:</b> order early! Then you have <c ua='достатньо часу'>enough time</c>, and your gifts arrive before the holidays. 🎁")]

def text_html(numbered=True, tips=False):
    out = ""
    for i, p in enumerate(P, 1):
        body = p.replace("<c ua=", '<span class="ch" tabindex="0" data-ua=').replace("</c>", "</span>") if tips else re.sub(r"<c ua='[^']*'>(.*?)</c>", lambda m: m.group(1), p)
        out += '<p class="tp">%s%s</p>' % ('<span class="pn">%d</span>' % i if numbered else "", body)
    return '<div class="post"><div class="ph">📦 Nova Poshta in December · <span style="font-weight:400">a real Ukrainian company</span></div>%s</div>' % out

AI = ('<div class="card" style="background:#eef4ff;border:1.5px solid #3b7dd8">🤖 <b>А давай зробимо так:</b> спершу напиши <b>свою</b> версію — як вийде, помилки — це нормально. '
      'Якщо потім захочеш перевірити в ChatGPT — супер, тільки <b>залиш обидві</b> одна під одною:<br><i>Моя версія: …<br>Виправлена (ChatGPT): …</i><br>'
      'Тоді я побачу, що саме варто потренувати, і на уроці пояснимо це разом. 💙</div>')
BQ = '<div class="card">🎄 <b>Today’s question:</b> Why is December the craziest month for deliveries — and how do you order your gifts?</div>'
S = []
S.append(("1", '<div class="bsec">Розминка</div>' + BQ + '<p class="ins"><b class="x">1</b>Подумай про себе. Пиши англійською 1–2 речення.</p>' + AI +
          '<p class="ins"><span class="q">a</span>What do you order online in December?</p>' + ta("b1a", "In December I order …", 44) +
          '<p class="ins"><span class="q">b</span>How do you get your parcels — at home, at the post office or …?</p>' + ta("b1b", "I usually get my parcels …", 44)))
PIC = [("🛒 You choose gifts on a website and pay.", "place an order"), ("🚚 A man brings a box to your door.", "deliver a parcel"), ("🗄️ You get your box from a machine near your house.", "collect a parcel"),
       ("📍 You look in the app: where is my box now?", "track a parcel"), ("✅ The shop has this gift now.", "in stock"), ("❌ The shop doesn’t have this gift now.", "out of stock"),
       ("↩️ The sweater is too small. You send it back.", "return a gift"), ("🏭 A company that sells products to a shop.", "a supplier")]
opts = [b for _, b in PIC]
rows = ""
order = list(range(len(PIC))); random.shuffle(order)
for n, i in enumerate(order, 1):
    t, a = PIC[i]; k = "w2_%d" % (i + 1); K[k] = [a]; HINT[k] = "Подивись на картинку-емодзі і на дієслово: що людина робить?"
    rows += '<div class="row">%d. %s<br>%s%s</div>' % (n, t, sel(k, opts, 220), fb(k))
S.append(("2", '<div class="bsec">Слова</div><p class="ins"><b class="x">2</b>Знайомимося зі словами. Яка фраза пасує до ситуації? <span class="ua">Відкрий «Слова цього уроку» вгорі, послухай вимову.</span></p>' + rows + ctl("w2")))
GIST = ["why December is so busy for Nova Poshta", "how to start an online shop", "how to cook for the holidays"]
K["g3_1"] = [GIST[0]]; HINT["g3_1"] = "Переглянь ще раз перше і останнє речення."
S.append(("3A", '<div class="bsec">Читаємо</div><p class="ins"><b class="x">3</b><b>A</b> Прочитай текст про реальну українську компанію один раз, не зупиняйся на кожному слові. Про що він? <span class="ua">Наведи або натисни на підкреслену фразу — побачиш переклад.</span></p>' + text_html(tips=True) +
          '<div class="tf">%s%s</div>' % ("".join('<label class="opt"><input type="radio" name="g3_1" data-k="g3_1" value="%s"> %s</label>' % (o, o) for o in GIST), fb("g3_1")) + ctl("g3", "chkRad")))
TF = [("Online shops send their orders in the morning.", "F", 2), ("Some gifts are out of stock before New Year.", "T", 3), ("Nova Poshta has the most parcel lockers in Europe.", "T", 4),
      ("You can track your parcel in the app.", "T", 5), ("Office workers stay at home in December.", "F", 6), ("The record day was 22 December 2025.", "T", 3)]
rows = ""
for i, (t, a, par) in enumerate(TF, 1):
    k = "t3_%d" % i; K[k] = [a]; HINT[k] = "Подивись ще раз на абзац %d." % par
    rows += '<div class="tf"><span class="q">%d. %s</span>%s%s</div>' % (i, t, "".join('<label class="opt" style="display:inline;margin:0 10px 0 0"><input type="radio" name="%s" data-k="%s" value="%s"> %s</label>' % (k, k, v, v) for v in "TF"), fb(k))
S.append(("3B", '<div class="bsec">Читаємо</div><p class="ins"><b>B</b> Прочитай ще раз. Правда (T) чи неправда (F)? Потім виправ одне неправдиве речення — напиши правильно.</p>'
          '<details class="ad"><summary>📦 Показати текст</summary>' + text_html() + '</details>' + rows + ctl("t3", "chkRad") + ta("t3_fix", "Online shops send their orders in the …", 40)))
FIND = [("оформити замовлення", ["place an order"], 3), ("доставляти", ["deliver", "delivers"], 1), ("здійснювати доставки", ["make deliveries"], 2), ("немає в наявності", ["out of stock"], 3),
        ("забрати посилку з поштомата", ["collect a parcel from a parcel locker", "collect their parcel from a parcel locker", "collect your parcel from a parcel locker"], 4),
        ("відстежувати посилку", ["track a parcel", "track your parcel"], 5), ("повернути подарунок", ["return a gift"], 6), ("небагато людей", ["not many people"], 4)]
rows = ""
order = list(range(len(FIND))); random.shuffle(order)
for n, i in enumerate(order, 1):
    u, acc, par = FIND[i]; k = "f4_%d" % (i + 1); K[k] = acc; HINT[k] = "Пошукай в абзаці %d." % par
    rows += '<div class="row">%d. 🇺🇦 <b>%s</b><br>%s%s</div>' % (n, u, inp(k, 360, acc[0][0] + "…"), fb(k))
S.append(("4", '<div class="bsec">Фрази з тексту</div><p class="ins"><b class="x">4</b>Знайди ці фрази в тексті і напиши англійською — усю фразу повністю.</p>'
          '<details class="ad"><summary>📦 Показати текст</summary>' + text_html() + '</details>' + rows + ctl("f4")))
COL = [("place", "an order"), ("make", "deliveries"), ("collect", "a parcel"), ("track", "your parcel"), ("return", "a gift"), ("be out of", "stock"), ("order", "gifts online")]
ends = [b for _, b in COL]; rows = ""
for i, (a, b) in enumerate(COL, 1):
    k = "c5_%d" % i; K[k] = [b]; HINT[k] = "Згадай текст: яке слово йшло після цього дієслова?"
    rows += '<div class="row"><b class="w" style="min-width:130px">%s</b> %s%s</div>' % (a, sel(k, ends, 200), fb(k))
S.append(("5", '<div class="bsec">Слова, які ходять разом</div><p class="ins"><b class="x">5</b>Склади фрази з пам’яті — текст сховано!</p>' + rows + ctl("c5")))
NOUNS = [("parcels", "C"), ("time", "U"), ("gifts", "C"), ("money", "U"), ("questions", "C"), ("information", "U"), ("people", "C"), ("chocolate", "U")]
rows = "".join('<div class="row"><b>%s</b> %s%s</div>' % (w, sel("n6_%d" % (i + 1), ["C — можна порахувати", "U — не можна порахувати"], 230), fb("n6_%d" % (i + 1))) for i, (w, _) in enumerate(NOUNS))
for i, (w, a) in enumerate(NOUNS):
    K["n6_%d" % (i + 1)] = ["C — можна порахувати" if a == "C" else "U — не можна порахувати"]; HINT["n6_%d" % (i + 1)] = "Спробуй сказати one, two, three… Можна? Тоді C."
K["n6_r1"] = ["many"]; K["n6_r2"] = ["much"]; HINT["n6_r1"] = "Подивись на текст: How … parcels?"; HINT["n6_r2"] = "Подивись на абзац 5: How … time?"
S.append(("6", '<div class="bsec">Граматика · помічаємо</div><p class="ins"><b class="x">6</b><b>A</b> Ці слова є в тексті. Їх можна порахувати (C) чи ні (U)?</p>' + rows +
          '<p class="ins" style="margin-top:14px"><b>B</b> Тепер правило — допиши одне слово:</p><div class="row">How ' + inp("n6_r1", 90) + fb("n6_r1") + ' parcels? · How ' + inp("n6_r2", 90) + fb("n6_r2") + ' time?</div>' + ctl("n6")))
GAPS = [("a lot of", ["a lot of", "lots of"]), ("place", ["place"]), ("many", ["many"]), ("much", ["much"]), ("in stock", ["in stock"]), ("any", ["any"]), ("deliver", ["deliver"]), ("track", ["track"])]
txt = ("Hi team! 🎄 This year we order gifts online — there are ¹___ nice gift boxes on Giftly.ua. I want to ²___ an order today. "
       "How ³___ people want a box? Please write by Friday — we don’t have ⁴___ time! The red boxes are ⁵___ now, but there aren’t ⁶___ blue ones. "
       "Nova Poshta can ⁷___ the boxes to the office on 18 December, and I can ⁸___ the parcel in the app. 😊 — Maryna")
for i, (_, acc) in enumerate(GAPS):
    k = "u7_%d" % (i + 1); K[k] = acc; HINT[k] = "Прочитай усе речення. Злічуване чи ні? Яка фраза з тексту пасує?"; txt = txt.replace("___", inp(k, 110) + fb(k), 1)
S.append(("7", '<div class="bsec">Використай фрази</div><p class="ins"><b class="x">7</b>Марина пише команді в Slack про подарунки. Допиши слова — сама, без вибору.</p>'
          '<div class="card" style="font-size:12.5px;color:#8a8b8d;border-style:solid">💡 Слова для допомоги: a lot of · any · much · many · place · deliver · track · in stock</div>'
          '<div class="post" style="line-height:2.4">' + txt + '</div>' + ctl("u7")))
TAB = ('<table class="tb"><tr><th></th><th>🏠 Home delivery</th><th>🗄️ Parcel locker</th><th>🏬 Post office</th></tr>'
       '<tr><td>Time</td><td>1–2 days, you wait at home</td><td>1 day, any time 24/7</td><td>1–2 days, open 9–19</td></tr>'
       '<tr><td>Price</td><td>💰💰</td><td>💰</td><td>💰</td></tr><tr><td>Return a gift?</td><td>a courier comes</td><td>yes, easy</td><td>yes, but queues</td></tr></table>')
S.append(("8", '<div class="bsec">Твоя думка</div><p class="ins"><b class="x">8</b>Подивись на таблицю. Як найкраще отримати подарунки для команди (25 коробок) — і чому? Напиши 3 речення.</p>' + TAB + AI +
          '<div class="card" style="font-size:14.5px">I think … is the best because … · You don’t need to … · Not many / a lot of people … · We don’t have much time, so …</div>' + ta("e8", "I think a parcel locker is …", 70) +
          '<p class="hint" id="e8n">0 слів</p><button class="btn l" id="e8btn" disabled onclick="model(\'e8m\')">Показати приклад (після 20 слів)</button>'
          '<div class="model" id="e8m">I think home delivery to the office is the best for 25 boxes. A parcel locker is cheap, but 25 boxes are a lot of parcels! We don’t have much time in December, so the courier can deliver them to the office.</div>'))
S.append(("9", '<div class="bsec">Готуємося до уроку</div>' + BQ + '<p class="ins"><b class="x">9</b>На уроці ти питатимеш мене про мої грудневі замовлення. Напиши 5 питань: How many…? How much…? Do you…? Where…?</p>' + AI
          + ta("q9", "1. How many parcels do you get in December?\n2. …", 110) +
          '<div class="card">★ Якщо хочеш більше: прочитай текст про Нову пошту вголос і надішли мені голосове в Telegram 🎙</div>'
          '<div style="margin-top:20px">%s</div>' % (SELF % "Я розумію текст про замовлення і доставки і знаю нові фрази. Наскільки добре зараз?")))
JS = r"""document.head.insertAdjacentHTML("beforeend",`<style>
.post{background:#fff;border:1px solid #e1e3e8;border-radius:12px;padding:12px 18px;margin:10px 0;font-size:17px;line-height:1.65}.post .ph{font-weight:600;color:#4d4d4f;margin-bottom:6px}
.tp{margin:8px 0}.pn{display:inline-block;width:22px;height:22px;border-radius:50%;background:#f3f4f6;color:#8a8b8d;font-size:12.5px;text-align:center;line-height:22px;margin-right:8px}
.ch{border-bottom:2px solid #f2a66e;cursor:pointer;position:relative}.ch:hover::after,.ch:focus::after,.ch.on::after{content:attr(data-ua);position:absolute;left:0;bottom:calc(100% + 6px);background:#fff8e6;color:#231f20;border:1px solid #f2b631;border-radius:8px;padding:4px 10px;font-size:14.5px;line-height:1.35;white-space:nowrap;z-index:20;box-shadow:0 4px 12px rgba(0,0,0,.1)}
.tb{border-collapse:collapse;margin:10px 0;background:#fff;font-size:15px}.tb th,.tb td{border:1px solid #dde2ea;padding:6px 10px}.tb th{background:#e3eefb}.card{background:#fff7e0;border:1.5px dashed #f2b631;border-radius:8px;padding:10px 14px;margin:12px 0}.mutq{color:#8a8b8d;font-size:14.5px}
textarea.g{overflow:hidden;resize:vertical}
</style>`);
const HINT=__HINT__;
new MutationObserver(()=>{const h=document.querySelector(".vk-hint");if(h&&!h.dataset.ua){h.dataset.ua=1;h.innerHTML="👆 Натисни на слово — побачиш переклад, приклад і почуєш вимову. Виділи будь-який текст і натисни <b>＋</b>, щоб зберегти."}
 document.querySelectorAll(".vk-plus,.vk-fab").forEach(b=>{if(b.textContent.includes("My vocabulary"))b.textContent=b.textContent.replace("My vocabulary","Мої слова")})}).observe(document.body,{childList:true,subtree:true});
document.addEventListener("click",e=>{const c=e.target.closest(".ch");document.querySelectorAll(".ch.on").forEach(x=>{if(x!==c)x.classList.remove("on")});if(c)c.classList.toggle("on")});
// never show the right answer: only where to look
function fbk(k,ok,txt){const f=$("fb_"+k);if(!f)return;f.className="fb show "+(ok?"ok":"no");f.querySelector(".h").innerHTML=ok?"✓":"✗ "+(HINT[k]||"Спробуй ще раз.")}
document.querySelectorAll("main select.g").forEach(s=>{const o=[...s.options].slice(1);o.sort(()=>Math.random()-.5);o.forEach(x=>s.appendChild(x))});
document.querySelectorAll("main .row,main .tf").forEach(r=>{const L=[...r.querySelectorAll(":scope>label.opt")];if(L.length>2){const f=r.querySelector(".fb");L.sort(()=>Math.random()-.5).forEach(l=>r.insertBefore(l,f))}});
function grow(t){t.style.height="auto";t.style.height=Math.max(t.scrollHeight+2,48)+"px"}
function wc(){const n=((document.querySelector(`.g[data-k="e8"]`)||{}).value||"").trim().match(/\S+/g)||[];$("e8n").textContent=n.length+" слів";$("e8btn").disabled=n.length<20}
document.addEventListener("input",e=>{if(e.target.tagName==="TEXTAREA")grow(e.target);wc()});
window.afterFill=()=>{document.querySelectorAll("textarea.g").forEach(grow);wc()};
(()=>{const b=$("submit");if(!b)return;const orig=b.onclick;let warned=false;
 b.onclick=async()=>{const ks=[...new Set([...document.querySelectorAll("main [data-k]")].map(x=>x.dataset.k))].filter(k=>k!=="q");
  const empty=ks.filter(k=>{const el=document.querySelector(`[data-k="${k}"]`);return el.type==="radio"?!document.querySelector(`[data-k="${k}"]:checked`):!el.value}).length;
  if(empty&&!warned){warned=true;b.textContent="Без відповіді: "+empty+". Все одно надіслати?";return}
  await orig();b.textContent="Надіслано ✓ · Надіслати ще раз";warned=false}})();
""".replace("__HINT__", json.dumps(HINT, ensure_ascii=False))

html = page("2.1", "Orders and deliveries", "BEFORE CLASS", "До уроку: читаємо про Нову пошту в грудні, працюємо з фразами — і приходимо на урок зі словами.", "BP A2 2.1 Orders and deliveries · Before class", CODE,
            S, K, VOC, acc="#3b7dd8", acc2="#e3eefb", dark="#2a5fb0", grad2="#4f9be8", footer="Facts about Nova Poshta: company reports (2025). Giftly is an invented shop. ", extra_js=JS)
UA = [(">Check<", ">Перевірити<"), ("Next step", "Наступний крок"), ("Send to my teacher", "Надіслати вчительці"), ("Well done", "Чудово"),
      ("Vocabulary of this lesson", "Слова цього уроку"), ("click to hide / show", "натисни, щоб сховати / показати"), ("Try again", "Спробуй ще раз"),
      ("Lesson outcome", "Мета"), ("← Contents", "← Мій курс"), ("Self-assessment", "Самооцінка"),
      ("0 = I need more practice, 5 = I know this well.", "0 = треба ще потренуватися, 5 = знаю це добре."), ("Questions for your teacher (optional)", "Питання до вчительки (якщо є)"),
      ("✓ Sent to your teacher. You can still change your answers — they save automatically.", "✓ Надіслано вчительці. Відповіді можна змінювати — вони зберігаються автоматично."),
      ("Teacher’s comment", "Коментар вчительки"), (">BEFORE CLASS<", ">ДО УРОКУ<"), ("Template preview — answers are not sent anywhere.", "Попередній перегляд — відповіді нікуди не надсилаються."),
      ("Saving…", "Зберігаю…"), ('"Saved ✓ "', '"Збережено ✓ "'), ("Not saved online — check your internet. Your answers are kept on this device.", "Не збережено онлайн — перевір інтернет. Відповіді збережені на цьому пристрої."),
      ('"Hi, "+student+"! Your answers save automatically."', '"Привіт, "+student+"! Відповіді зберігаються автоматично."'), ('"Your answers save automatically."', '"Відповіді зберігаються автоматично."'), ("Loading…", "Завантаження…")]
for a, b in UA: html = html.replace(a, b)
open(OUT, "w").write(html); print("ok", OUT, len(html))
