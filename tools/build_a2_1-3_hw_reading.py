# -*- coding: utf-8 -*-
"""A2 · 1.3 A survey — Homework built around a READING TEXT (rule: every homework = video or text + lesson vocabulary + a soft skill).
Text: a team lead's post about the team survey. Soft skill: giving useful feedback (honest, specific, with an idea).
Lexical approach: chunks are noticed in the text, then remembered, understood, used and created (Bloom).
Checks never show the right answer — only where to look / why.
Usage: python3 build_a2_1-3_hw_reading.py OUT_FILE [STUDENT_CODE]
"""
import sys, json, random
from bp_page import page, fb, sel, inp, ta, ctl, SELF
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
random.seed(31)
K, HINT = {}, {}

VOC = [("From the text", ["send out a survey", "fill in a survey", "it takes about 5 minutes", "make … better", "give feedback", "Thank you for your feedback!"]),
       ("Useful feedback", ["be honest", "be specific", "have a problem with …", "suggest an idea", "think of a solution", "what works well"]),
       ("The office", ["book a meeting room", "a quiet room for calls", "the open space", "the kitchen area", "a monitor", "by Friday"])]

P = [("Hi team! 👋 Every three months we <c>send out a short survey</c>. <c>It takes about 5 minutes</c>, and it helps us to <c>make our office and our work better</c>. "
      "Last time, 12 people <c>filled in the survey</c>, and we changed three things: we <c>booked a second meeting room</c>, we bought new monitors, and we started “No-meeting Fridays”."),
     ("<b>Tip 1: Be honest.</b> It’s OK to say what you don’t like. The survey is anonymous — we don’t see your name."),
     ("<b>Tip 2: Be specific.</b> “The office is bad” doesn’t help us. “I <c>have a problem with noise</c> in <c>the open space</c> in the morning” helps a lot!"),
     ("<b>Tip 3: Suggest an idea.</b> When you see a problem, <c>think of a solution</c>. For example: “We need <c>a quiet room for calls</c>.”"),
     ("<b>Tip 4: Say thank you, too.</b> Tell us <c>what works well</c>. Maybe you love <c>the kitchen area</c> or the free coffee — we want to know!"),
     ("Please fill in the survey <c>by Friday</c>. <c>Thank you for your feedback!</c><br>— <i>Kate, Team Lead</i>")]

def text_html(numbered=True):
    out = ""
    for i, p in enumerate(P, 1):
        out += '<p class="tp">%s%s</p>' % ('<span class="pn">%d</span>' % i if numbered else "", p.replace("<c>", '<span class="ch">').replace("</c>", "</span>"))
    return '<div class="post"><div class="ph">📋 Kate · Team news · <span style="font-weight:400">“Your opinion matters: 4 tips for our team survey”</span></div>%s</div>' % out

S = []
# 1 Before you read
S.append(("1", '<div class="bsec">Before you read</div><p class="ins"><b class="x">1</b>Think about your work. <span class="ua">🇺🇦 Подумай про свою роботу. Пиши коротко, можна 1–2 речення.</span></p>'
          '<p class="ins"><span class="q">a</span>What do you like in your office or at home when you work?</p>' + ta("b1a", "I like …", 44) +
          '<p class="ins"><span class="q">b</span>What do you want to change?</p>' + ta("b1b", "I want …", 44)))
# 2A gist
GIST = [("how to answer the team survey and give useful feedback", True), ("new rules for meetings in the office", False), ("how to book a meeting room", False)]
K["g2_1"] = [GIST[0][0]]; HINT["g2_1"] = "Read the title and the four tips again."
S.append(("2A", '<div class="bsec">Read</div><p class="ins"><b class="x">2</b><b>A</b> Read Kate’s post. What is it mainly about? <span class="ua">🇺🇦 Прочитай увесь текст один раз, не зупиняйся на кожному слові.</span></p>' + text_html() +
          '<div class="tf">%s%s</div>' % ("".join('<label class="opt"><input type="radio" name="g2_1" data-k="g2_1" value="%s"> %s</label>' % (o, o) for o, _ in GIST), fb("g2_1")) + ctl("g2", "chkRad")))
# 2B T/F
TF = [("The survey is very long.", "F", 1), ("12 people filled in the survey last time.", "T", 1), ("Kate can see your name in the survey.", "F", 2),
      ("“The office is bad” is a useful comment.", "F", 3), ("Kate wants ideas, not only problems.", "T", 4), ("You need to fill in the survey by Monday.", "F", 6)]
rows = ""
for i, (t, a, par) in enumerate(TF, 1):
    k = "t2_%d" % i; K[k] = [a]; HINT[k] = "Look at paragraph %d." % par
    rows += '<div class="tf"><span class="q">%d. %s</span>%s%s</div>' % (i, t, "".join('<label class="opt" style="display:inline;margin:0 10px 0 0"><input type="radio" name="%s" data-k="%s" value="%s"> %s</label>' % (k, k, v, v) for v in "TF"), fb(k))
S.append(("2B", '<div class="bsec">Read</div><p class="ins"><b>B</b> Read again. True (T) or false (F)?</p><details class="ad"><summary>📋 Show the text</summary>' + text_html() + '</details>' + rows + ctl("t2", "chkRad")))
# 3 Notice chunks (Remember): UA -> EN, typed, find in the text
FIND = [("заповнити опитування", "fill in the survey", 1, ["fill in the survey", "fill in a survey", "filled in the survey"]), ("це займає приблизно 5 хвилин", "it takes about 5 minutes", 1, ["it takes about 5 minutes"]),
        ("зробити (щось) кращим", "make … better", 1, ["make better", "make our office better", "make our work better", "make our office and our work better", "make … better"]),
        ("будь чесним", "be honest", 2, ["be honest"]), ("будь конкретним", "be specific", 3, ["be specific"]),
        ("мати проблему з шумом", "have a problem with noise", 3, ["have a problem with noise"]), ("запропонувати ідею", "suggest an idea", 4, ["suggest an idea"]),
        ("придумати рішення", "think of a solution", 4, ["think of a solution"]), ("що працює добре", "what works well", 5, ["what works well"])]
rows = ""
order = list(range(len(FIND))); random.shuffle(order)
for n, i in enumerate(order, 1):
    ua, en, par, acc = FIND[i]; k = "f3_%d" % (i + 1); K[k] = acc; HINT[k] = "Look for it in paragraph %d." % par
    rows += '<div class="row">%d. 🇺🇦 <b>%s</b><br>%s%s</div>' % (n, ua, inp(k, 330, en.split()[0][0] + "…"), fb(k))
S.append(("3", '<div class="bsec">Words from the text</div><p class="ins"><b class="x">3</b>Find these phrases in the text and write them in English. <span class="ua">🇺🇦 Знайди в тексті і перепиши всю фразу.</span></p>'
          '<details class="ad"><summary>📋 Show the text</summary>' + text_html() + '</details>' + rows + ctl("f3")))
# 4 Understand: collocations (no text visible)
COL = [("fill in", "a survey"), ("give", "feedback"), ("book", "a meeting room"), ("suggest", "an idea"), ("think of", "a solution"), ("have a problem", "with noise"), ("send out", "the agenda")]
ends = [b for _, b in COL]
rows = ""
for i, (a, b) in enumerate(COL, 1):
    k = "c4_%d" % i; K[k] = [b]; HINT[k] = "Which words go together? Think of the text and lessons 1.2–1.3."
    rows += '<div class="row"><b class="w" style="min-width:150px">%s</b> %s%s</div>' % (a, sel(k, ends, 220), fb(k))
S.append(("4", '<div class="bsec">Words that go together</div><p class="ins"><b class="x">4</b>Make phrases. Try from memory — don’t look at the text! <span class="ua">🇺🇦 Спробуй з пам’яті.</span></p>' + rows + ctl("c4")))
# 5 Apply: Maryna-like survey answers
GAPS = [("Q: How long is the survey? — A: Not long.", "It takes about", " 5 minutes.", "takes about", ["takes about"]),
        ("Q: What do you want to change?", "I often", " with noise in the morning. 😩", "have a problem", ["have a problem"]),
        ("", "Can I", " an idea? We need a quiet room for calls.", "suggest", ["suggest"]),
        ("Q: What works well?", "I love", " — the coffee is great!", "the kitchen area", ["the kitchen area"]),
        ("", "Our team often can’t", " a meeting room on Mondays.", "book", ["book"]),
        ("Kate:", "Thank you for your", "! We read every comment.", "feedback", ["feedback"])]
OPTS = ["takes about", "have a problem", "suggest", "the kitchen area", "book", "feedback"]
rows = ""
for i, (q, a, b, _, acc) in enumerate(GAPS, 1):
    k = "u5_%d" % i; K[k] = acc; HINT[k] = "Read the whole sentence. Which phrase from the text fits here?"
    rows += '<div class="row">%s%s %s%s%s</div>' % ('<span class="mutq">%s</span><br>' % q if q else "", a, sel(k, OPTS, 170), b, fb(k))
S.append(("5", '<div class="bsec">Use the words</div><p class="ins"><b class="x">5</b>Olha from the design team is filling in the survey. Complete her answers.</p>' + rows + ctl("u5")))
# 6 Soft skill: evaluate feedback
SK = [("Comments about meetings:", ["I spend 6 hours a week in meetings. Can we have one day with no meetings?", "Meetings are terrible.", "I don’t like meetings and I don’t like the office."]),
      ("Comments about the office:", ["In the open space it’s very noisy before 11. A quiet room for calls would help.", "The office is bad.", "Noise. Noise. Noise!"]),
      ("Comments about the kitchen:", ["I love the kitchen area — the free coffee is great. Thank you!", "Kitchen OK.", "Why is there no free lunch?"])]
rows = ""
for i, (t, opts) in enumerate(SK, 1):
    k = "s6_%d" % i; K[k] = [opts[0]]; HINT[k] = "Look at Kate’s tips 1–4: honest, specific, an idea, thank you."
    rows += '<div class="row"><b>%s</b>%s%s</div>' % (t, "".join('<label class="opt"><input type="radio" name="%s" data-k="%s" value="%s"> “%s”</label>' % (k, k, o, o) for o in opts), fb(k))
S.append(("6", '<div class="bsec">Soft skill · Useful feedback</div><p class="ins"><b class="x">6</b><b>A</b> Which comment is the most useful for Kate? Use her four tips. <span class="ua">🇺🇦 Який коментар найкорисніший і чому?</span></p>' + rows + ctl("s6", "chkRad") +
          '<p class="ins" style="margin-top:18px"><b>B</b> Why is it useful? Choose one and explain (you can write in Ukrainian).</p>' + ta("s6b", "It is useful because …", 56)))
# 7 Create
S.append(("7", '<div class="bsec wr">Writing · Your survey</div><p class="ins"><b class="x">7</b>Now fill in the survey about <b>your</b> work. Write three comments: <span class="ua">🇺🇦 про свою роботу, використовуй фрази з тексту.</span></p>'
          '<p class="ins"><span class="q">a</span>👍 What works well?</p>' + ta("w7a", "", 44) +
          '<p class="ins"><span class="q">b</span>🤔 What is a problem for you? Be specific.</p>' + ta("w7b", "", 44) +
          '<p class="ins"><span class="q">c</span>💡 Suggest an idea.</p>' + ta("w7c", "", 44) +
          '<p class="hint" id="w7n">0 words</p><button class="btn l" id="w7btn" disabled onclick="model(\'w7m\')">Show an example (after 15 words)</button>'
          '<div class="model" id="w7m">👍 I love our Slack channel for designers — people answer fast. 🤔 I have a problem with noise in the open space after lunch, so I can’t focus. 💡 Can we book a meeting room for “quiet hours” from 2 to 4 p.m.?</div>'))
# 8 optional ★
S.append(("★8", '<div class="bsec">★ If you want more</div><p class="ins"><b class="x">8</b>Make these comments useful: be specific and suggest an idea. <span class="ua">🇺🇦 Зроби коментарі корисними: конкретно + ідея.</span></p>'
          '<p class="ins"><span class="q">a</span>“The meetings are long.”</p>' + ta("x8a", "", 44) + '<p class="ins"><span class="q">b</span>“My laptop is slow.”</p>' + ta("x8b", "", 44) +
          '<div class="card">🎙 Read Kate’s post aloud and send me a voice message in Telegram.</div>'
          '<div style="margin-top:20px">%s</div>' % (SELF % "I can understand a short work text and give useful feedback. How well can you do this now?")))

JS = r"""document.head.insertAdjacentHTML("beforeend",`<style>
.post{background:#fff;border:1px solid #e1e3e8;border-radius:12px;padding:12px 18px;margin:10px 0;font-size:17px;line-height:1.65}.post .ph{font-weight:600;color:#4d4d4f;margin-bottom:6px}
.tp{margin:8px 0}.pn{display:inline-block;width:22px;height:22px;border-radius:50%;background:#f3f4f6;color:#8a8b8d;font-size:12.5px;text-align:center;line-height:22px;margin-right:8px}
.ch{border-bottom:2px solid #f2a66e;cursor:help}
.card{background:#fff7e0;border:1.5px dashed #f2b631;border-radius:8px;padding:10px 14px;margin:12px 0}.mutq{color:#8a8b8d;font-size:14.5px}
textarea.g{overflow:hidden;resize:vertical}
</style>`);
const HINT=__HINT__;
// never show the right answer: only where to look
function fbk(k,ok,txt){const f=$("fb_"+k);if(!f)return;f.className="fb show "+(ok?"ok":"no");f.querySelector(".h").innerHTML=ok?"✓":"✗ "+(HINT[k]||"Try again.")}
document.querySelectorAll("main select.g").forEach(s=>{const o=[...s.options].slice(1);o.sort(()=>Math.random()-.5);o.forEach(x=>s.appendChild(x))});
document.querySelectorAll("main .row,main .tf").forEach(r=>{const L=[...r.querySelectorAll(":scope>label.opt")];if(L.length>2){const f=r.querySelector(".fb");L.sort(()=>Math.random()-.5).forEach(l=>r.insertBefore(l,f))}});
function grow(t){t.style.height="auto";t.style.height=Math.max(t.scrollHeight+2,48)+"px"}
function wc(){const n=["w7a","w7b","w7c"].map(k=>(document.querySelector(`.g[data-k="${k}"]`)||{}).value||"").join(" ").trim().match(/\S+/g)||[];$("w7n").textContent=n.length+" words";$("w7btn").disabled=n.length<15}
document.addEventListener("input",e=>{if(e.target.tagName==="TEXTAREA")grow(e.target);wc()});
window.afterFill=()=>{document.querySelectorAll("textarea.g").forEach(grow);wc()};
(()=>{const b=$("submit");if(!b)return;const orig=b.onclick;let warned=false;
 b.onclick=async()=>{const ks=[...new Set([...document.querySelectorAll("main [data-k]")].map(x=>x.dataset.k))].filter(k=>k!=="q"&&!/^x8/.test(k));
  const empty=ks.filter(k=>{const el=document.querySelector(`[data-k="${k}"]`);return el.type==="radio"?!document.querySelector(`[data-k="${k}"]:checked`):!el.value}).length;
  if(empty&&!warned){warned=true;b.textContent=empty+" tasks without an answer. Send anyway?";return}
  await orig();b.textContent="Sent ✓ · Send again";warned=false}})();
""".replace("__HINT__", json.dumps(HINT, ensure_ascii=False))

html = page("1.3", "A survey", "HOMEWORK", "Read a team post about a survey, learn its phrases and give useful feedback.", "BP A2 1.3 A survey · Homework (reading)", CODE,
            S, K, VOC, acc="#e8894a", acc2="#fbeadb", dark="#c4642a", grad2="#f2a66e", footer="", extra_js=JS)
open(OUT, "w").write(html); print("ok", OUT, len(html))
