"""BP A2 · 8.1 Homework v2 — productive, no task types repeated from the lesson (no choose-one / gap-from-box).
Methodology: listening for gist → detail (note-taking) → noticing (gap dictation of Present Perfect chunks) → personalised production
(evidence sentences = interview 'proof') → error correction in a real text (rewrite) → word family by generation → self-explanation (UA) → speaking (voice in Telegram).
Covers only what was taught on 4.12: skills & qualities, Present Perfect for experience, deadlines, decide → decisive (-ive). Listening: own recording 8-1-hw.mp3."""
import sys, os, json
from bp_page import page, fb, sel, inp, ta, ctl, SELF
from vocab_a2 import lesson
from ipa import ipa
ROOT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
ACC, ACC2, DARK, GR2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
K = {}
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_a2_7-2.py")).read()
CSS = _src[_src.index('CSS = r"""') + 10:_src.index('"""', _src.index('CSS = r"""') + 10)]
JS = _src[_src.index('JS = r"""') + 9:_src.index('"""', _src.index('JS = r"""') + 9)]
VITEMS, VOC = [], []
for g, ws in lesson("8.1")[1]:
    if g.startswith("★"): continue
    chips = []
    for en, uk, df, ex, co in ws:
        VITEMS.append({"en": en, "ip": ipa(en), "uk": uk, "df": df, "ex": ex, "co": co}); chips.append('<a class="vw" data-i="%d">%s</a>' % (len(VITEMS) - 1, en))
    VOC.append((g, chips))
def H(sec, n, t): return '<div class="bsec">%s</div><p class="ins"><b class="x">%s</b>%s</p>' % (sec, n, t)
UA = lambda t: '<p class="hint">🇺🇦 %s</p>' % t
AUD = '<div class="aud" style="margin:10px 0"><b>🎧 A job interview on Zoom (1 min 10 sec)</b><br><audio controls preload="none" src="../audio/8-1-hw.mp3" style="width:100%;max-width:520px"></audio></div>'
# 1 gist
s1 = (H("Listening", "1", "Emma (HR) interviews Oleh, a junior .NET developer. Listen <b>once</b>, without stopping. Would <b>you</b> hire Oleh? Why / why not? Write 2–3 sentences.") + AUD +
      UA("Послухайте один раз без пауз. Ви б взяли Олега на роботу? Чому? 2–3 речення англійською.") + ta("l1", "I would / wouldn’t hire Oleh because he …", 60))
# 2 note-taking
N2 = [("Years as a .NET developer", ["2", "two", "two years", "2 years"]), ("Web applications he has built", ["3", "three"]), ("His team works with developers from …", ["Poland and Germany", "Germany and Poland", "poland, germany"]),
      ("Main strengths (2 words)", ["analytical and reliable", "reliable and analytical", "analytical, reliable"]), ("How many deadlines has he missed?", ["1", "one", "once", "one time"]),
      ("What does he need to improve?", ["communication skills", "his communication skills", "communication"]), ("What has he started?", ["a course on public speaking", "a public speaking course", "course on public speaking", "public speaking course"]),
      ("Who has he mentored?", ["two junior developers", "2 junior developers", "two juniors", "2 juniors"])]
for i, (_, a) in enumerate(N2): K["n2_%d" % (i + 1)] = a
s2 = (H("Listening", "2", "Listen again — now you can pause. You are Emma: complete your <b>interview notes</b>. Write a number or a few words.") + AUD +
      '<table class="tb" style="max-width:640px"><tr><th colspan="2">📝 Candidate: Oleh · junior .NET developer</th></tr>' +
      "".join('<tr><td>%s</td><td>%s%s</td></tr>' % (q, inp("n2_%d" % (i + 1), 260), fb("n2_%d" % (i + 1))) for i, (q, _) in enumerate(N2)) + '</table>' + ctl("n2"))
# 3 gap dictation (noticing)
D3 = [("I", "’ve built three web applications", ["’ve built three web applications", "'ve built three web applications", "ve built three web applications", " have built three web applications"]),
      ("I", "’ve never missed a deadline", ["’ve never missed a deadline", "'ve never missed a deadline", " have never missed a deadline", "ve never missed a deadline"]),
      ("So I", "’ve started a course on public speaking", ["’ve started a course on public speaking", "'ve started a course on public speaking", " have started a course on public speaking"]),
      ("This year I", "’ve been a mentor for two junior developers", ["’ve been a mentor for two junior developers", "'ve been a mentor for two junior developers", " have been a mentor for two junior developers"])]
for i, (_, _, a) in enumerate(D3): K["d3_%d" % (i + 1)] = [x.strip() for x in a]
s3 = (H("Listening · Notice the grammar", "3", "Listen and write <b>exactly</b> what Oleh says. Every sentence uses the <b>Present Perfect</b>. Pause as often as you need.") + AUD +
      UA("Диктант: зупиняйте аудіо і записуйте точно, що каже Олег. Зверніть увагу: усюди Present Perfect (I’ve + V3).") +
      "".join('<div class="row">%d %s %s%s</div>' % (i + 1, a, inp("d3_%d" % (i + 1), 420), fb("d3_%d" % (i + 1))) for i, (a, _, _) in enumerate(D3)) + ctl("d3") +
      '<p class="ins" style="margin-top:14px">Why does Oleh use the Present Perfect here, and not <i>I built / I started</i>? Explain in Ukrainian or English.</p>' + ta("d3w", "", 40))
# 4 evidence sentences (personalised production)
s4 = (H("Writing · Your interview proof", "4", "In an interview, every quality needs <b>proof</b>. Choose <b>three</b> skills or qualities that are true for you. For each one, write a <b>proof sentence in the Present Perfect</b> from your real experience (work, course, capstone project, life).") +
      '<div class="ext">Example: <b>reliable</b> → <i>I’ve never missed a deadline in my capstone project.</i> · <b>analytical</b> → <i>I’ve found and fixed bugs in a payment form.</i></div>' +
      "".join('<div class="row" style="align-items:flex-start"><span style="min-width:30px"><b>%d</b></span>%s %s</div>' % (i + 1, inp("p4q_%d" % i, 190), ta("p4_%d" % i, "I’ve …", 40)) for i in range(3)) +
      '<p class="ins">★ And one thing you <b>need to improve</b> — and what you’ve started to do about it (like Oleh):</p>' + ta("p4x", "I need to improve … so I’ve started …", 40))
# 5 error correction in a real text
BAD = ("Hi Emma,<br>Thank you for the interview today. As I told you, I work as .NET developer for two years. I built three web applications and I wrote a lot of unit tests. "
       "I am good teamworker and I never missed a deadline. My last employee was a small start-up — my mentor there calm explained me everything. "
       "Next time when we will talk, I will tell you more about my capstone project.<br>Best regards,<br>Pavlo")
s5 = (H("Writing · Red pen", "5", "This is a follow-up message after an interview. It has <b>9 mistakes</b> — the same kind of mistakes we talked about in class. Rewrite the <b>whole message</b> correctly.") +
      '<div class="card" style="max-width:720px;line-height:1.8;background:#fffbea">%s</div>' % BAD +
      UA("Перепишіть повідомлення повністю, виправивши 9 помилок: Present Perfect для досвіду, артикль, employer/employee, прислівник, when + Present.") + ta("r5", "Hi Emma,\nThank you for the interview today. …", 170))
# 6 word family generation
s6 = (H("Vocabulary · Word families", "6", "Complete the word family table, then write <b>one true sentence</b> about you or your team with each word in the last row.") +
      '<table class="tb" style="max-width:720px"><tr><th>verb</th><th>noun</th><th>adjective (-ive)</th><th>opposite</th></tr>'
      '<tr><td>decide</td><td>%s</td><td>%s</td><td>%s</td></tr><tr><td>create</td><td>%s</td><td>%s</td><td>—</td></tr><tr><td>communicate</td><td>%s</td><td>%s</td><td>—</td></tr></table>' %
      tuple(inp("w6_%d" % i, 130) + fb("w6_%d" % i) for i in range(1, 8)) + ctl("w6") +
      '<p class="ins" style="margin-top:12px">Your sentences with <b>decisive, creative, communicative</b>:</p>' + ta("w6s", "My team lead is decisive: …", 70))
for k, a in zip(range(1, 8), [["decision"], ["decisive"], ["indecisive"], ["creation", "creativity"], ["creative"], ["communication"], ["communicative"]]): K["w6_%d" % k] = a
# 7 speaking
Q7 = ["Can you tell me about your work experience?", "Have you ever worked in an international team?", "What are your main strengths? Give proof.", "Have you ever missed a deadline? What happened?", "What do you need to improve?", "Do you have any questions for me?"]
s7 = (H("Speaking · Your turn", "7", "Now <b>you</b> are the candidate. Record a <b>voice message</b> (2–3 min) and send it to your teacher in <b>Telegram</b>: answer Emma’s six questions. Use your sentences from tasks 4 and 6. Don’t read — look only at key words.") +
      '<ol>' + "".join("<li style='margin:5px 0'>%s</li>" % q for q in Q7) + '</ol>' +
      UA("Запишіть голосове 2–3 хв у Telegram: дайте відповіді на 6 запитань. Не читайте з листка — дивіться лише на ключові слова.") +
      '<label class="row" style="cursor:pointer"><input type="checkbox" class="c7" onchange="document.querySelector(\'.g[data-k=\\\'s7\\\']\').value=this.checked?\'sent\':\'\';if(typeof later===\'function\')later()"> I’ve sent my voice message ✅</label><input type="hidden" class="g" data-k="s7">' +
      '<div style="margin-top:20px">%s</div>' % (SELF % "I can talk about my skills and experience in a job interview."))
XJS = (CSS + JS.replace("__VI__", json.dumps(VITEMS, ensure_ascii=False))).replace("ACC2", ACC2).replace("ACC", ACC).replace("DARK", DARK)
XJS += 'document.head.insertAdjacentHTML("beforeend","<style>table.tb{border-collapse:collapse;margin:10px 0;background:#fff}table.tb th,table.tb td{border:1px solid #d5d6d7;padding:7px 10px;text-align:left;vertical-align:top}table.tb th{background:#e3eefb}</style>");'
XJS += '(()=>{const a=window.afterFill;window.afterFill=()=>{a&&a();const h=document.querySelector(\'.g[data-k="s7"]\');const c=document.querySelector(".c7");if(h&&c)c.checked=h.value==="sent"}})();'
secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6), ("7", s7)]
h = page("8.1", "Homework: Your job interview", "HOMEWORK", "Listen to a real-style job interview, prove your skills with the Present Perfect and give your own interview.",
         "BP A2 8.1 Work experience · Homework", CODE, secs, K, VOC, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2,
         footer="The interview is recorded with synthetic voices; Oleh and Emma are invented. ", extra_js=XJS,
         skills={"n2": "listening", "d3": "listening", "w6": "vocabulary"})
d = os.path.join(ROOT, "all"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "hw.html"), "w").write(h)
a = os.path.join(ROOT, "audio"); os.makedirs(a, exist_ok=True)
import shutil; src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lessons", "8-1", "audio", "8-1-hw.mp3")
if os.path.exists(src) and os.path.abspath(src) != os.path.abspath(os.path.join(a, "8-1-hw.mp3")): shutil.copy(src, a)
print("ok hw", len(h))
