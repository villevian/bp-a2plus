"""Maryna · lesson Thu 31.12 12:00 Kyiv = 2.3 Enquiries, part 2 (the 30.12 lesson didn't happen; calendar: 31.12 12:00).
28.12 (Fireflies 01MAXTTSC2YWB5YHC1Q8EE6858) we did the book page lessons/2-3/all/book.html up to 3B + the there is / there are rule.
By 29.12 she handed in ALL the homework (Supabase homework_answers): hw-28 (fit/suit, back, GearHub listening, there is/are, mistakes,
Slack reply to Lauren, 4B aloud), Homework 2.3 (PixelDesk FAQ true/false, there is/are, word order, Slack reply to Marco),
Grammar reference 2.3 and Pronunciation bank 2.3 (/tʃ/ /dʒ/ sorting incl. charge, change, large, chat, manager).
So (Vale's rule: never the same structure or tasks as the homework) this lesson has NO FAQ reading, NO fill-in there is/are,
NO sound sorting and NO written reply to an enquiry. Everything is new and spoken: New Year's Eve warm-up, feedback on her homework,
an information gap (two places for the BrightCode team party), writing the questions for BrightCode's own FAQ,
saying no politely with an alternative, a /tʃ/ /dʒ/ tongue-twister challenge, final calls (ends with speaking).
Vale's rules: written practice as Slack / website chat (no email); no student name in texts; American names; ends with speaking; 60 min.
Through-line: BrightCode (her company, she is a PM) and the client Lauren Miller from hw-28.
Timing: hello 4 · 1 hw feedback 5 · 2 info gap 10 · 3 FAQ questions 8 · 4 polite no 8 · 5 tongue twisters 3 · 6 final calls 14 · goodbye 3 = 55 + 5 spare.
Teacher's Book: make_tbook.py lessons/2-3/all/lesson.html tools/scripts/maryna_2-3_tb.txt lessons/2-3/all/tb.html "Maryna" --lesson-url https://villevian.github.io/bp-maryna/lessons/2-3/all/lesson.html
Usage: python3 build_a2_2-3_maryna.py OUT.html [STUDENT_CODE]
"""
import sys, os, json
from bp_page import page, fb, inp, ta, ctl, radios, SELF
from vocab_a2 import lesson
import vcard
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
ACC, ACC2, DARK, GR2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
G = lesson("2.3")[1]
VOC, VJS = vcard.build(G, ACC, ACC2, DARK, show_uk=True)
def ua(t): return '<span class="ua">🇺🇦 %s</span>' % t
def rule(title, body): return '<details class="rule"><summary>📘 Відкрий, подивись правило: %s</summary>%s</details>' % (title, body)
K = {}; H = {}

# 1 Hello + New Year's Eve (speaking) and homework feedback
s1 = ('<div class="outc"><b>🎯 Today:</b> we go on with 2.3, and today it’s all about <b>speaking</b>. You ask and answer <i>Is there…? Are there…?</i> without thinking, '
      'write the questions for your company’s FAQ page, say “no” to a client politely, and at the end answer calls with no notes. Happy New Year’s Eve! 🎄'
      + ua("Сьогодні продовжуємо 2.3 — і майже все вголос: питаємо й відповідаємо Is there…? Are there…?, пишемо питання для FAQ твоєї компанії, ввічливо кажемо клієнту «ні», а в кінці — дзвінки без нотаток.") + '</div>'
      '<div class="bsec">New Year’s Eve <span class="sub">Warm-up</span></div><p class="ins"><b class="x">1</b>Answer your teacher’s questions about tonight. '
      + ua("Розкажи про сьогоднішній вечір. Короткі відповіді + ще одне речення.") + '</p>'
      '<div class="card">🎄 <ol><li>Is there a New Year tree in your home this year?</li><li>Are there any special dishes on your table tonight?</li>'
      '<li>Is there a family tradition for New Year’s Eve?</li><li>Are there any plans for January 1?</li></ol></div>'
      '<div class="bsec">Your homework <span class="sub">You did everything 👏</span></div>'
      '<div class="card">✅ You did all four pages: <b>Homework after 28.12</b>, <b>Homework 2.3</b>, <b>Grammar</b> and <b>Pronunciation</b>. '
      'Here are three great sentences from your homework:<ul><li>“I’m very sorry, I’m busy on Thursday. <b>Does Friday at 11 a.m. suit you?</b>”</li>'
      '<li>“He is polite: he says ‘I’m sorry about that’. Second, he <b>offers two ways</b> to return purchases.”</li>'
      '<li>“<b>There is a holiday this week:</b> New Year.”</li></ul></div>'
      '<p class="ins">Make them even better. Say each sentence correctly. '
      + ua("Три речення з твоєї домашки з маленькою помилкою. Знайди її і скажи речення правильно вголос.") + '</p>'
      '<div class="card">🛠 <ol><li>The monitor doesn’t suit he office because it is black.</li><li>You can oder one more monitor and get the discount.</li>'
      '<li>There are not many people in my team. <span style="color:#6d6e70">(say it shorter)</span></li></ol></div>')

# 2 Information gap — two places for the team party (key = the teacher's information)
VA = [("🍽 Space", "one big room for 30 people"), ("🖥 Screen", "a big screen for presentations"), ("🥗 Food", "only one vegetarian dish"),
      ("🚗 Parking", "no parking, but a metro station near"), ("💸 Discount", "no discount"), ("📅 Free date", "Thursday, January 14")]
Q2 = [("Parking?", "Is there a parking lot?", ["yes", "yes, free", "free", "yes free"]),
      ("Vegetarian dishes? How many?", "Are there any vegetarian dishes?", ["4", "four", "yes, 4", "yes, four", "yes 4"]),
      ("Rooms? How many?", "How many rooms are there?", ["2", "two"]),
      ("A screen for presentations?", "Is there a screen?", ["no", "no screen", "no, there isn't", "there isn't"]),
      ("A discount for groups?", "Is there a discount for groups?", ["10%", "10", "10 %", "yes, 10%", "ten percent", "10 percent"]),
      ("A free date in January?", "Is there a free date in January?", ["friday, january 15", "january 15", "15", "friday 15", "friday", "15 january", "friday, 15 january"])]
for i, (_, _, a) in enumerate(Q2): K["g_%d" % (i + 1)] = a
H["g"] = "Слухай відповіді вчительки про Green Hall і записуй коротко: yes / no, число, дату."
s2 = ('<div class="bsec">Speaking <span class="sub">Information gap</span></div><p class="ins"><b class="x">2</b>BrightCode wants a team party in January for 20 people. '
      'There are two places. You know about <b>Rooftop 21</b>. Your teacher knows about <b>Green Hall</b>. Ask her about Green Hall and write short notes. Then answer her questions about Rooftop 21. '
      + ua("У тебе — інформація про Rooftop 21, у вчительки — про Green Hall. Питай Is there…? Are there any…? How many…? і записуй коротко. Потім вона питає тебе — відповідай повними реченнями.") + '</p>'
      '<div class="match2"><div><div class="mh">Your information · Rooftop 21</div>' +
      "".join('<div class="ma">%s: %s</div>' % (a, b) for a, b in VA) +
      '</div><div><div class="mh">Ask about Green Hall</div>' +
      "".join('<div class="mq">%d %s %s%s</div>' % (i + 1, q, inp("g_%d" % (i + 1), 140), fb("g_%d" % (i + 1))) for i, (q, _, _) in enumerate(Q2)) + '</div></div>' + ctl("g") +
      '<div class="card">🤔 <b>Which place suits our team better? Why?</b> <i>I think … suits us better, because there is / there isn’t … </i></div>')

# 3 Writing — the questions for BrightCode's FAQ page (open field, model in the TB)
FQ = [("Yes, there is. You get a free first meeting with our project manager."),
      ("Yes, there are. There are discounts for startups and non-profits."),
      ("No, there isn’t. There isn’t an extra charge for small changes in the design."),
      ("Yes, you can. There is a test version of your app every two weeks."),
      ("There are three ways: card, bank transfer or PayPal."),
      ("Yes, there is. There is a chat on our website, Monday to Friday, 9 to 6.")]
s3 = ('<div class="bsec">Writing <span class="sub">Our FAQ page</span></div><p class="ins"><b class="x">3</b>BrightCode needs an FAQ page for new clients. '
      'Here are the answers. Write the questions. Then add two more questions and answers about your real work. '
      + ua("Цього разу навпаки: відповіді вже є, а ти пишеш питання (Is there…? Are there any…? Can I…? How…?). Потім додай два свої питання й відповіді — про твою справжню роботу.") + '</p>'
      '<div class="faq"><div class="fh">BRIGHT<span>CODE</span> · Questions from new clients</div>' +
      "".join('<div class="fq"><b class="qq">%d ? ? ?</b><p>%s</p></div>' % (i + 1, a) for i, a in enumerate(FQ)) + '</div>' +
      ta("faq", "1 Is there …?\n2 …", 190))

# 4 Saying no politely (speaking)
PB = ('<div class="gbox"><div class="gh">SAYING NO TO A CLIENT — POLITELY</div>'
      '<p>1 <b>I’m afraid</b> there isn’t … / <b>Unfortunately,</b> there aren’t any …</p>'
      '<p>2 <b>but</b> there is … / <b>but</b> we can …</p>'
      '<p>3 <b>Does</b> Monday <b>suit you?</b> / <b>Would</b> January 9 <b>suit you?</b></p></div>')
RQ = [("Lauren: Can you finish the booking feature by January 2?", "the team is on holiday until January 5 · you can finish by January 9"),
      ("Lauren: Is there a meeting on Saturday?", "you don’t work at the weekend · Monday at 10 is free"),
      ("Lauren: Are there any free designers this week?", "no free designers this week · one designer is free next week"),
      ("Lauren: Is there a discount for one feature?", "no discount for one feature · 10% for two features")]
s4 = ('<div class="bsec">Speaking <span class="sub">Say no politely</span></div><p class="ins"><b class="x">4</b>Your client Lauren Miller (Peak Fitness) asks for things you can’t do. '
      'Say no in three steps: no → an alternative → a question. '
      + ua("Клієнтка просить те, чого ви не можете. Кажемо «ні» в три кроки: ввічливе «ні» → що ми можемо замість цього → питання «Вам підходить…?». Говоримо вголос.") + '</p>' + PB +
      "".join('<div class="role r%d"><b>%s</b><br><span style="color:#6d6e70">📝 %s</span></div>' % (1 if i % 2 == 0 else 2, q, n) for i, (q, n) in enumerate(RQ)) +
      '<div class="card">💬 Example: <i>I’m afraid there isn’t enough time, but we can finish it by January 9. Would January 9 suit you?</i></div>')

# 5 Pronunciation — tongue twisters (speaking challenge)
s5 = ('<div class="bsec">Pronunciation <span class="sub">/tʃ/ and /dʒ/ challenge</span></div><p class="ins"><b class="x">5</b>Read each sentence three times: slowly, faster, very fast. '
      + ua("Скоромовки на «ч» /tʃ/ і «дж» /dʒ/. Прочитай кожну тричі: повільно, швидше, дуже швидко. Слова ти вже знаєш з домашки — тепер у реченнях.") + '</p>'
      '<div class="card">🗣 <ol><li><b>J</b>ack <b>ch</b>ecks the lar<b>ge</b> packa<b>ge</b> and <b>ch</b>an<b>ge</b>s the <b>ch</b>ar<b>ge</b>.</li>'
      '<li>Whi<b>ch</b> mana<b>ge</b>r <b>ch</b>ooses the <b>J</b>anuary pro<b>j</b>ect?</li>'
      '<li><b>Ch</b>eap <b>ch</b>eese sandwi<b>ch</b>es for a lar<b>ge</b> team lun<b>ch</b> in <b>J</b>une.</li></ol></div>')

# 6 Final speaking — two calls, no notes
s6 = ('<div class="bsec">Speaking <span class="sub">Final task — no notes</span></div><p class="ins"><b class="x">6</b>Two short calls. Close your notes. '
      + ua("Фінальне завдання: два дзвінки без нотаток. Спершу ти клієнт, потім — менеджерка проєкту BrightCode.") + '</p>'
      '<div class="role r1"><b>Call 1 — you are the customer.</b> Call the place you chose for the team party. Book it for 20 people. Ask 4 questions '
      '(<i>Is there…? Are there any…? Can we…?</i>). One answer is “no”: find a solution.</div>'
      '<div class="role r2"><b>Call 2 — you are the project manager at BrightCode.</b> Lauren Miller calls with questions about her app. Answer with <i>there is / there are</i>. '
      'When the answer is “no”, say it politely: no → an alternative → a question.</div>'
      '<div class="card">✅ <b>After this lesson you can:</b> ask and answer <i>Is there…? Are there…?</i> without notes · write FAQ questions for your company · '
      'say no to a client politely and offer an alternative · say /tʃ/ and /dʒ/ clearly in fast speech.</div>'
      '<div style="margin-top:20px">%s</div>' % (SELF % "I can answer a client’s questions on the phone and say no politely. How well can you do this now?"))

XJS = VJS + ("window.HINTS=%s;" % json.dumps(H, ensure_ascii=False)) + r"""document.head.insertAdjacentHTML("beforeend",`<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}
.card{border:1px solid #d6dbe4;border-radius:10px;padding:10px 14px;background:#fff;margin:10px 0}.card ol,.card ul{margin:6px 0 0 18px;padding:0}.row .fb{display:inline!important;margin:0 4px}
.row .opt{display:inline-flex;align-items:center;gap:4px;margin:4px 14px 0 6px}.row .opt input{margin:0}.row input.g[placeholder="A–H"]{text-align:center;text-transform:uppercase;font-weight:700}
.outc{border:1.5px solid #bfe5cf;background:#f1faf5;border-radius:10px;padding:10px 14px;margin:0 0 14px}
.match2{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:760px){.match2{grid-template-columns:1fr}}.mh{font-size:12px;text-transform:uppercase;letter-spacing:.5px;color:#6d6e70;margin:4px 0}.mq,.ma{padding:7px 10px;margin:6px 0;border-radius:8px;background:#fff;border:1px solid #d6dbe4}.ma{background:#f4f8fd}
.faq{border:1px solid #c8d3e3;border-radius:12px;overflow:hidden;margin:10px 0;max-width:760px;background:#fff}.fh{background:#2a5fb0;color:#fff;padding:8px 14px;font-weight:700}.fh span{color:#ffd166}
.fq{padding:8px 14px;border-top:1px solid #e3e8f0}.fq .qq{color:#9aa4bb;letter-spacing:2px}.fq p{margin:4px 0 0}
.gbox{border:2px solid #4f9be8;border-radius:10px;padding:8px 14px;margin:10px 0;background:#f7fbff}.gh{font-weight:700;color:#2a5fb0;margin-bottom:4px}.gbox p{margin:4px 0}
.rule{border:1.5px solid #c9dcf5;border-radius:10px;background:#f5f9ff;padding:8px 14px;margin:10px 0}.rule summary{cursor:pointer;font-weight:600;color:#2a5fb0}.rule ul{margin:8px 0 4px 18px;padding:0}
.chat{border:1px solid #d6dbe4;border-radius:12px;overflow:hidden;margin:10px 0;max-width:640px}.ch{background:#eef2ff;padding:6px 12px;font-weight:600;color:#3558d4}.cm{padding:10px 14px;background:#fff}
.role{border-radius:8px;padding:10px 14px;margin:8px 0}.r1{background:#e3eefb}.r2{background:#eaf7ee}</style>`);"""
XJS += r"""(function(){function go(){var h=(location.hash||"").slice(1);if(!h)return;var b=document.querySelector('[data-s="'+h+'"]');if(b&&typeof goStep==="function")goStep(b);else if(b)b.click();}
if(document.readyState!=="loading")setTimeout(go,300);else document.addEventListener("DOMContentLoaded",function(){setTimeout(go,300)});window.addEventListener("hashchange",go);})();"""
secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6)]
SK = {"g": "speaking"}
h = page("2.3", "Enquiries", "LESSON", "Ask and answer Is there…? Are there…? without notes, write FAQ questions for your company and say no to a client politely.",
         "BP A2 2.3 Enquiries · Lesson", CODE, secs, K, VOC, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2,
         footer="In the plan of Business Partner A2, Unit 2, lesson 2.3 (Pearson 2020); texts written for this course. ", extra_js=XJS, skills=SK)
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True); open(OUT, "w").write(h); print("ok 2.3", len(h))
