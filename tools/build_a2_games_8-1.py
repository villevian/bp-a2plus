"""BP A2 · 8.1 Speaking — a staged speaking lesson, accuracy → fluency (replaces the random card deck).
Stage 1 Controlled practice: Present Perfect drill (12 cues, + / – / ? / ever-never / PP vs PS) · Stage 2 Semi-controlled: skills for IT vacancies (proof sentences)
Stage 3 Information gap: interview a candidate, complete the recruiter's form, then swap · Stage 4 Free practice: job-interview role-play (role cards A/B, adapted from the
coursebook Extra speaking worksheet U8L4) · Stage 5 Assessment criteria + self-assessment. Teacher notes (keys, model answers, candidate profile) show only with ?teacher.
Usage: python3 build_a2_games_8-1.py ROOT_LESSON_DIR [STUDENT_CODE]"""
import sys, os
from bp_page import page, fb, sel, inp, ta, ctl, SELF
ROOT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
if ROOT.endswith(".html"): ROOT = os.path.dirname(os.path.dirname(ROOT))
ACC, ACC2, DARK, GR2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
K = {}
def H(sec, n, t, time): return '<div class="bsec">%s · %s</div><p class="ins"><b class="x">%s</b>%s</p>' % (sec, time, n, t)
def TN(html): return '<div class="tn"><b>Teacher’s notes</b>%s</div>' % html
def box(title, body): return '<div class="gbox"><div class="gh">%s</div>%s</div>' % (title, body)
# STAGE 1
D = [("I / work / in an international team", "+", "I’ve worked in an international team."), ("She / write / a lot of bug reports", "+", "She’s written a lot of bug reports."),
     ("We / build / three web applications", "+", "We’ve built three web applications."), ("He / not have / much experience with Azure", "–", "He hasn’t had much experience with Azure."),
     ("I / not give / a presentation in English", "–", "I haven’t given a presentation in English."), ("you / ever / manage / a team", "?", "Have you ever managed a team?"),
     ("she / ever / work / abroad", "?", "Has she ever worked abroad?"), ("How many companies / you / work for", "?", "How many companies have you worked for?"),
     ("I / never / miss / a deadline", "+", "I’ve never missed a deadline."), ("I / finish / my .NET course / in 2024", "time", "I finished my .NET course in 2024."),
     ("We / launch / the app / last month", "time", "We launched the app last month."), ("you / ever / use / Docker? → When?", "PP → PS", "Have you ever used Docker? — Yes, I have. — When did you use it? — I used it last year.")]
s1 = (H("Stage 1 · Controlled practice", "1", "Say the sentence or question. Use the <b>Present Perfect</b> for experience; use the <b>Past Simple</b> when there is an exact time. Then make it <b>true about you</b>.", "8 min") +
      '<table class="tb" style="max-width:760px"><tr><th>#</th><th>Cue</th><th>Form</th><th class="tc">Answer</th></tr>' +
      "".join('<tr><td>%d</td><td>%s</td><td>%s</td><td class="tc">%s</td></tr>' % (i + 1, c, f, a) for i, (c, f, a) in enumerate(D)) + '</table>' +
      box("Reminder", "<p><b>have / has + past participle</b> — experience, no exact time: <i>I’ve worked…, I’ve never…, Have you ever…?</i><br><b>Past Simple</b> — exact time: <i>in 2024, last month, two years ago</i>.</p>") +
      TN("<ul><li>Student reads the cue aloud and transforms it; correct immediately (accuracy stage).</li><li>After each line: <i>Is it true for you? Say it about you.</i></li><li>Watch for: <i>has/have</i> with he/she, irregular V3 (written, built, given, had), word order in questions.</li></ul>"))
s1 = s1.replace('<th class="tc">Answer</th>', '<th class="tc">Answer</th>')
# STAGE 2
ADS = [("A", "Junior .NET Developer", "FinTrack — a personal finance app, Kyiv / remote", ["C# and .NET, SQL", "analytical — you can find and fix bugs", "a team worker"], ["English for daily stand-ups", "organised — you meet deadlines"]),
       ("B", "QA Engineer", "ShopFlow — an e-commerce platform, remote", ["analytical, with attention to detail", "reliable — you never miss a release", "experience in testing web applications"], ["test automation", "good communication skills"]),
       ("C", "Project Coordinator", "CloudBridge — an IT outsourcing company with US clients", ["excellent communication skills", "organised — you plan tasks in Jira", "experience with a small team"], ["decisive", "language skills"])]
def ad(l, t, co, ess, use): return ('<div class="card" style="flex:1;min-width:230px"><div style="color:#6d6e70;font-size:13px">Vacancy %s</div><b style="font-size:17px">%s</b><div style="font-size:14px;color:#4d4d4f">%s</div>'
                                   '<p style="margin:8px 0 2px"><b>Essential</b></p><ul>%s</ul><p style="margin:6px 0 2px"><b>Useful</b></p><ul>%s</ul></div>') % (l, t, co, "".join("<li>%s</li>" % x for x in ess), "".join("<li>%s</li>" % x for x in use))
s2 = (H("Stage 2 · Semi-controlled practice", "2", "Read the three vacancies. Choose the one that fits you best. For <b>two</b> essential skills, say that you have them and give <b>proof</b>. For one skill you don’t have yet, say what you’ve done to improve.", "10 min") +
      '<div style="display:flex;gap:12px;flex-wrap:wrap">' + "".join(ad(*a) for a in ADS) + '</div>' +
      box("Useful language", "<p>I think vacancy … fits me best because … · I’m analytical. For example, I’ve … · I have experience in … I’ve worked with … for … years. · "
          "I haven’t worked with … yet, but I’ve started … · I need to improve …</p>") +
      '<p class="ins">Your notes (key words only):</p>' + ta("s2_notes", "Vacancy … · skill 1 – proof … · skill 2 – proof … · to improve …", 60) +
      TN("<ul><li>Give 1 minute to prepare notes, then the student speaks for 1–2 minutes without reading.</li><li>Push for proof: <i>Can you give me an example?</i> <i>When was that?</i> (→ Past Simple).</li><li>Target: every claimed quality has a Present Perfect proof sentence.</li></ul>"))
# STAGE 3 info gap
F3 = [("Name", "i3_1", ["Maria Koval", "maria koval", "maria"]), ("Companies she has worked for", "i3_2", ["2", "two", "two companies", "2 companies"]), ("Apps she has built", "i3_3", ["4", "four", "four apps"]),
      ("International team? (yes / no + details)", "i3_4", None), ("Has she managed a team?", "i3_5", None), ("Missed deadlines (how many / why)", "i3_6", None),
      ("Certificates / courses", "i3_7", None), ("Main strength + proof", "i3_8", None)]
for _, k, a in F3:
    if a: K[k] = a
QS = ["What’s your name?", "How many companies have you worked for?", "How many apps have you built?", "Have you ever worked in an international team?", "Have you ever managed a team?",
      "Have you ever missed a deadline? What happened?", "What courses or certificates have you done?", "What’s your main strength? Can you give an example?"]
s3 = (H("Stage 3 · Information gap", "3", "You are a <b>recruiter</b>. Your teacher is a candidate. Ask the questions and complete the form. Ask <b>one follow-up question</b> in the Past Simple when the answer is ‘yes’. Then <b>swap</b>: your teacher interviews you.", "10 min") +
      box("Questions", "<ol>%s</ol>" % "".join("<li>%s</li>" % q for q in QS)) +
      '<table class="tb" style="max-width:640px"><tr><th colspan="2">Recruiter’s form · Candidate: Junior .NET Developer</th></tr>' +
      "".join('<tr><td>%s</td><td>%s%s</td></tr>' % (l, inp(k, 300), fb(k) if a else "") for l, k, a in F3) + '</table>' + ctl("i3") +
      TN("<p><b>Your candidate profile (read it, don’t show it):</b> Maria Koval, 26. Has worked for <b>two companies</b>: a start-up in Kyiv (2022–2024) and the IT department of a bank (now). "
         "Has built <b>four apps</b> (two web, two internal tools). Yes — has worked in an international team: a US client, daily calls in English (since last year). "
         "No — hasn’t managed a team, but has mentored one intern this year. Has missed a deadline <b>once</b>: she was ill in March. Certificates: Azure Fundamentals (2025), English B1 course. "
         "Main strength: reliable — has never missed a release since then; organised — plans everything in Jira.</p>"
         "<p>Answer only what he asks. If he asks <i>Did you ever…</i> → <i>Do you mean ‘Have you ever…’?</i> When you swap, ask him the same 8 questions about his real experience.</p>"))
# STAGE 4 role-play
ROLE_A = ("<p><b>Student A — the candidate.</b> Choose a vacancy from Stage 2. Prepare for 2 minutes (key words only):</p><ul><li>your experience: companies, projects, years</li>"
          "<li>two strengths + proof (Present Perfect)</li><li>one weakness and what you’ve done about it</li><li>one question for the interviewer</li></ul>")
ROLE_B = ("<p><b>Student B — the interviewer.</b> Use these questions. Ask follow-ups.</p><ol><li>Can you tell me about your work experience?</li><li>What are your main strengths?</li>"
          "<li>Have you ever worked with difficult people? What happened?</li><li>Have you ever had a very tight deadline?</li><li>What do you need to improve?</li><li>Why do you want to work for our company?</li><li>Do you have any questions for me?</li></ol>")
LANG = ("<p><b>Candidate:</b> I have a lot of experience in … · I’ve worked as … for … years · I’ve always … · I’ve done a lot of … · My main strengths are … For example, … · "
        "I need to improve … so I’ve started … · Your company has a great reputation for … · What training opportunities are there?</p>"
        "<p><b>Interviewer:</b> Thank you for coming. · Could you give me an example? · When was that? · That’s interesting. · We’ll contact you by Friday.</p>")
s4 = (H("Stage 4 · Free practice · Role-play", "4", "A job interview. Read your role card. <b>Round 1:</b> you are the candidate, your teacher is the interviewer. <b>Round 2:</b> swap roles — you interview your teacher.", "15 min") +
      '<div style="display:flex;gap:12px;flex-wrap:wrap"><div class="card" style="flex:1;min-width:260px">%s</div><div class="card" style="flex:1;min-width:260px">%s</div></div>' % (ROLE_A, ROLE_B) +
      box("Useful language", LANG) + '<p class="ins">Candidate notes (round 1):</p>' + ta("s4_notes", "Vacancy … · experience … · strengths + proof … · weakness … · my question …", 70) +
      TN("<ul><li>Round 1 (6–7 min): don’t correct during the interview; note 3–4 errors for feedback.</li><li>Follow-ups to push extended answers: <i>Can you give me an example? What happened? What did you learn?</i></li>"
         "<li>Round 2 (5 min): you are a candidate for vacancy C; give short answers so he has to ask follow-ups.</li><li>Feedback (2–3 min): 2 things done well + 1–2 corrections using Stage 5 criteria.</li></ul>"))
# STAGE 5 assessment
CRIT = [("Present Perfect: form", "have/has + V3, questions with ever"), ("Present Perfect vs Past Simple", "exact time → Past Simple"), ("Skills & qualities vocabulary", "analytical, reliable, decisive…"),
        ("Extended answers", "claim + proof + detail"), ("Fluency", "speaks without reading, few long pauses"), ("Interaction", "asks follow-up questions, reacts")]
s5 = (H("Stage 5 · Assessment", "5", "How did you do? Rate yourself (1 = not yet, 5 = easy). Your teacher rates you too.", "5 min") +
      '<table class="tb" style="max-width:720px"><tr><th>Criterion</th><th>What it means</th><th>You (1–5)</th></tr>' +
      "".join('<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>' % (c, d, sel("a5_%d" % i, ["1", "2", "3", "4", "5"], 70)) for i, (c, d) in enumerate(CRIT)) + '</table>' +
      '<p class="ins">One thing I did well · one thing to improve:</p>' + ta("a5_note", "I did well: … Next time I want to …", 50) +
      TN("<p>Open this page with <b>?teacher</b> to see the student’s answers and add your marks under each stage. Base your rating on the same six criteria.</p>") +
      '<div style="margin-top:20px">%s</div>' % (SELF % "I can talk about my skills and experience in a job interview."))
XJS = ('document.head.insertAdjacentHTML("beforeend","<style>table.tb{border-collapse:collapse;margin:10px 0;background:#fff}table.tb th,table.tb td{border:1px solid #d5d6d7;padding:7px 10px;text-align:left;vertical-align:top}'
       'table.tb th{background:#e3eefb}.tn,.tc{display:none}body.tch .tn{display:block;background:#fff8e6;border:1px solid #f0d68a;border-radius:10px;padding:10px 14px;margin-top:14px;font-size:15px}body.tch .tc{display:table-cell;color:#15803d}</style>");'
       'if(typeof TEACH!=="undefined"&&TEACH)document.body.classList.add("tch");')
secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5)]
h = page("8.1", "Speaking: Job interview", "SPEAKING · &#65;CCURACY → FLUENCY", "Learners can answer questions about their skills and experience in a job interview.", "BP A2 8.1 Work experience · Speaking",
         CODE, secs, K, None, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2, footer="Vacancies and candidates are invented. Stage 4 is adapted from the Business Partner A2 Extra speaking worksheet (Unit 8). ",
         extra_js=XJS, skills={"i3": "listening"})
d = os.path.join(ROOT, "all"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "games.html"), "w").write(h); print("ok speaking", len(h))
