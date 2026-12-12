"""Business Partner A2 · Unit 1 REVIEW (in class, before the Unit 1 test) — whole unit 1.1–1.5, IT version.
Controlled → free: connected text with mixed forms (she writes them) → questions she asks → who's who from memory →
phrase cards UA→EN (speaking) → free role-play (onboarding call). Ukrainian instructions (Maryna ≈ A1+).
Usage: python3 build_a2_review_u1.py ROOT_LESSON_DIR(1-5) [STUDENT_CODE] -> ROOT/all/urev.html
"""
import sys, os, json
from bp_page import page, fb, sel, inp, ta, ctl, SELF
ROOT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
ACC, ACC2, DARK, GR2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
K = {}
def ua(t): return '<span class="ua">🇺🇦 %s</span>' % t

# R1 — a normal week vs this week (1.1 + 1.2), connected text, she writes the forms
F1 = [("usually / start", ["usually start"]), ("check", ["check"]), ("have", ["have"]), ("call", ["call"]), ("not / work", ["don’t work", "don't work", "do not work"]),
      ("work", ["’m working", "'m working", "am working"]), ("prepare", ["’m preparing", "'m preparing", "am preparing"]), ("test", ["is testing", "’s testing", "'s testing"]),
      ("not / write", ["isn’t writing", "isn't writing", "is not writing", "’s not writing", "'s not writing"]), ("visit", ["visits"])]
for i, (_, a) in enumerate(F1): K["r1_%d" % (i + 1)] = a
g = ['%s <span class="hint">(%s)</span>' % (inp("r1_%d" % (i + 1), 150), v) for i, (v, _) in enumerate(F1)]
s1 = ('<div class="bsec">Review <span class="sub">My week</span></div><p class="ins"><b class="x">1</b>Complete Maryna’s text. A normal week — <b>Present Simple</b>. This week — <b>Present Continuous</b>. '
      + ua("Звичайний тиждень — Present Simple (I usually…). Цей тиждень / зараз — am / is / are + -ing. Пиши форму сама.") + '</p>'
      '<div class="card" style="max-width:740px;line-height:2.5"><b>📓 My week at BrightCode</b><br>'
      '<b>A normal week:</b> I ¹%s work at 9. First, I ²%s my messages. At 10 we ³%s a short daily call. I often ⁴%s clients in the afternoon. I ⁵%s at the weekend! 😊<br>'
      '<b>This week is different:</b> I ⁶%s from home. I ⁷%s a presentation for our new client, Zdrowo. Sofiia ⁸%s the new app, and Andrii ⁹%s code this week — he’s on holiday. '
      'Ewa from Zdrowo usually ¹⁰%s our office once a month, but this week we have a video call.</div>' % tuple(g) + ctl("r1") +
      '<div class="card" style="background:#fff7e0;border:1.5px dashed #f2b631">🗣 Now tell me about <b>your</b> week: <i>I usually… But this week I’m…</i> (4–5 sentences)</div>')

# R2 — questions she asks (1.3 + 1.1): speaking cards, no check
QS = ["How often / you / call customers?", "Does / your office / have / a kitchen area?", "How long / your lunch break?", "How / you / get to work?",
      "What / you / usually / do / on Monday mornings?", "What / you / work on / this week?", "Who / manage / your team?", "Which team / you / work in?"]
s2 = ('<div class="bsec">Review <span class="sub">Ask me!</span></div><p class="ins"><b class="x">2</b>Make a question from each card and ask your teacher. Listen to the answer and ask one more question. '
      + ua("Склади питання з карточки і постав його вчительці. Потім ще одне своє питання. Не пиши — говори.") + '</p>' +
      '<div class="qgrid">%s</div>' % "".join('<div class="qc"><b>%d</b> %s</div>' % (i + 1, q) for i, q in enumerate(QS)) +
      '<p class="hint">Help: Do you…? / Does your…? / How often do you…? / What are you working on…? / Who manages…? (no <i>does</i>!)</p>' +
      ta("r2_notes", "Teacher’s answers — short notes: …", 60))

# R3 — who's who from memory (1.4 + 1.5)
P3 = [("👨‍💼 Oleh, CEO", "He ___ the company and ___ to new clients.", [["manages"], ["talks"]]),
      ("👩‍🎨 Iryna, UX designer", "She ___ the app screens.", [["designs"]]),
      ("👨‍💻 Andrii, back-end developer", "He ___ on the payment system.", [["works"]]),
      ("👩‍🔬 Sofiia, QA engineer", "She ___ new features and ___ bugs.", [["tests"], ["finds"]]),
      ("👩‍💼 Kateryna, HR manager", "She ___ new people.", [["hires"]]),
      ("👩‍💼 Maryna, project manager", "She ___ meetings, ___ deadlines and ___ tasks in Jira.", [["plans"], ["sets"], ["tracks"]])]
rows = ""; n = 0
for who, t, ans in P3:
    for a in ans:
        n += 1; k = "r3_%d" % n; K[k] = a; t = t.replace("___", inp(k, 110) + fb(k), 1)
    rows += '<div class="row"><b>%s</b><br>%s</div>' % (who, t)
s3 = ('<div class="bsec">Review <span class="sub">Who’s who?</span></div><p class="ins"><b class="x">3</b>Remember the BrightCode team? Write one verb in each gap — from memory! '
      + ua("Згадай команду BrightCode. Одне дієслово в пропуск. Не забудь -s!") + '</p>' + rows + ctl("r3") +
      '<div class="card" style="background:#fff7e0;border:1.5px dashed #f2b631">🗣 Now your <b>real</b> team: who do you work with? What do they do? <i>… is our … . She / He …</i></div>')

# R4 — phrase cards UA → EN (speaking drill, whole unit)
CARDS = [("1.1", "ходити на зустрічі", "go to meetings"), ("1.1", "обробляти тікети", "process tickets"), ("1.1", "аналізувати дані", "analyse data"), ("1.1", "відповідати на повідомлення", "answer messages"),
         ("1.1", "зазвичай / іноді / ніколи", "usually / sometimes / never"), ("1.2", "забронювати переговорну", "book a meeting room"), ("1.2", "розіслати порядок денний", "send out the agenda"),
         ("1.2", "підготувати презентацію", "prepare a presentation"), ("1.2", "Ти вільна в понеділок?", "Are you available on Monday?"), ("1.2", "Тоді я зайнята.", "I’m busy then."),
         ("1.3", "працювати з дому", "work from home"), ("1.3", "зробити перерву", "take a break"), ("1.3", "заповнити опитування", "fill in the survey"), ("1.3", "дати відгук", "give feedback"),
         ("1.4", "Знайомся, це Олег.", "This is Oleh."), ("1.4", "Мені теж приємно.", "Nice to meet you, too."), ("1.4", "Ким ти працюєш?", "What do you do?"), ("1.4", "Хто керує командою?", "Who manages the team?"),
         ("1.5", "Ми хочемо з вами познайомитися.", "We want to meet you."), ("1.5", "Як щодо четверга?", "How about Thursday?"), ("1.5", "Мені підходить.", "That works for me."),
         ("1.5", "Мені не підходить, бо…", "It doesn’t work for me because…"), ("1.5", "вкластися в дедлайн", "meet the deadline"), ("1.5", "надіслати запрошення", "send an invite")]
s4 = ('<div class="bsec">Review <span class="sub">Phrase cards</span></div><p class="ins"><b class="x">4</b>See the Ukrainian — say it in English. Then press <b>Show</b>. '
      + ua("Бачиш українською — скажи англійською вголос. Потім «Show». Фрази з усіх уроків вперемішку. Потім натисни Mix і пройди ще раз швидше.") + '</p>'
      '<div class="prog" id="p4"></div><div class="fc"><div class="tag4" id="l4"></div><div class="uaw" id="u4"></div><div class="enw" id="e4"></div></div>'
      '<div style="text-align:center"><button class="btn l" onclick="sh4()">Show</button> <button class="btn" onclick="nx4()">Next →</button> <button class="btn l" onclick="mx4()">🔀 Mix</button></div>')

# R5 — free role-play
s5 = ('<div class="bsec">Review <span class="sub">Your first day</span></div><p class="ins"><b class="x">5</b>Role-play. It’s your first day in a new IT company. Your teacher is your new team lead, Olena. Have a video call. '
      + ua("Вільна розмова: перший день у новій компанії. Вчителька — твоя тімлідка. Використай фрази з усього Unit 1.") + '</p>'
      '<div class="role r1"><b>You:</b> ✅ say hello and introduce yourself · ✅ say what you usually do in your job · ✅ say what you’re doing this week · ✅ ask 3 questions about the team and the office · ✅ arrange your next call (day + time)</div>'
      '<div class="role r2"><b>Teacher — Olena, team lead:</b> welcome Maryna, introduce two people in the team, answer her questions, suggest a time for the next call that doesn’t work for her.</div>'
      '<p class="ins" style="margin-top:14px">After the call: write 3 phrases you used and 1 phrase you want to remember.</p>' + ta("r5_notes", "I used: … · I want to remember: …", 60) +
      '<div style="margin-top:20px">%s</div>' % (SELF % "I can talk about my job, my week and my team, ask questions and arrange a call. How well can you do this now?"))

XJS = r"""
document.head.insertAdjacentHTML("beforeend",`<style>.ua{display:block;font-size:14px;color:#6d6e70;font-weight:400;margin-top:2px}
.card{border:1px solid #d6dbe4;border-radius:10px;padding:12px 16px;background:#fff;margin:10px 0}
.qgrid{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:10px 0}@media(max-width:700px){.qgrid{grid-template-columns:1fr}}.qc{background:#e3eefb;border-radius:10px;padding:12px 14px;font-size:17px}.qc b{color:#2a5fb0;margin-right:6px}
.fc{border:2px solid #e3eefb;border-radius:14px;padding:26px 16px;text-align:center;margin:10px 0;min-height:150px;background:#fff}.fc .tag4{font-size:13px;color:#2a5fb0;font-weight:600}.fc .uaw{font-size:26px;font-weight:700;margin:8px 0}.fc .enw{font-size:24px;color:#2a5fb0;visibility:hidden}.prog{color:#777;font-size:14px}
.role{border-radius:8px;padding:10px 14px;margin:8px 0}.r1{background:#e3eefb}.r2{background:#eaf7ee}.row .fb{display:inline!important;margin:0 4px}</style>`);
let C4=""" + json.dumps(CARDS, ensure_ascii=False) + r""",i4=0;
function d4(){const c=C4[i4];document.getElementById("l4").textContent="Lesson "+c[0];document.getElementById("u4").textContent=c[1];const e=document.getElementById("e4");e.textContent=c[2];e.style.visibility="hidden";document.getElementById("p4").textContent=(i4+1)+" / "+C4.length}
function sh4(){document.getElementById("e4").style.visibility="visible"}function nx4(){i4=(i4+1)%C4.length;d4()}function mx4(){C4.sort(()=>Math.random()-.5);i4=0;d4()}
mx4();
"""
secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5)]
SK = {"r1": "grammar:Present Simple vs Continuous", "r3": "vocabulary"}
h_ = page("1", "Unit 1 Review", "REVIEW · UNIT 1", "Unit 1 review: your job and daily tasks, your week, questions, people and roles, arranging a call. Then — the Unit 1 test.",
          "BP A2 Unit 1 · Review", CODE, secs, K, None, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2, footer="Unit 1 review. ", extra_js=XJS, skills=SK)
d = os.path.join(ROOT, "all"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "urev.html"), "w").write(h_); print("ok", d, len(h_))
