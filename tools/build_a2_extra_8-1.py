"""BP A2 · 8.1 Extra (optional ★): Beyond the book — employability skills. Based on the ideas of the Pearson Employability Framework
(hard / soft / transferable skills, lifelong learning, upskilling), retold in simple A2+ English for IT people.
A Words (match) · B Read: 'Skills for the future' · C Hard or soft? (sort) · D Gaps · E My upskilling plan (open) · Self-assessment."""
import sys, os, json, random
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
    if not g.startswith("★"): continue
    chips = []
    for en, uk, df, ex, co in ws:
        VITEMS.append({"en": en, "ip": ipa(en), "uk": uk, "df": df, "ex": ex, "co": co}); chips.append('<a class="vw" data-i="%d">%s</a>' % (len(VITEMS) - 1, en))
    VOC.append(("Beyond the book: employability", chips))
def H(sec, n, t): return '<div class="bsec">%s</div><p class="ins"><b class="x">%s</b>%s</p>' % (sec, n, t)
# A match
MA = [("critical thinking", "thinking carefully about information before you decide"), ("self-management", "you plan your own time and work"), ("collaboration", "working together with other people"),
      ("upskill", "learn new skills for your job"), ("transferable skills", "skills you can use in many different jobs"), ("leadership", "the ability to lead and motivate a team"),
      ("lifelong learning", "learning new things all your life"), ("employable", "having the skills that employers want")]
random.seed(81); DEF = [d for _, d in MA]; random.shuffle(DEF)
for i, (w, d) in enumerate(MA): K["a_%d" % (i + 1)] = [d]
sA = (H("Vocabulary", "A", "Match the words with their meanings. Click a word card at the top to see more examples.") +
      "".join('<div class="row"><b>%s</b> %s%s</div>' % (w, sel("a_%d" % (i + 1), DEF, 380), fb("a_%d" % (i + 1))) for i, (w, _) in enumerate(MA)) + ctl("a"))
# B reading
TXT = ('<div class="card" style="max-width:760px;line-height:1.75"><b style="font-size:19px">Skills for the future</b>'
       '<p>People live longer today, and many of us will work for 40 or 50 years. Technology changes very fast, so the things you learnt at university are not enough for your whole career. That’s why companies talk about <b>lifelong learning</b>: you need to <b>upskill</b> all the time.</p>'
       '<p>Research by a big education company says that employers look at four areas:</p><ol>'
       '<li><b>Core skills</b> — reading, writing, numbers and <b>digital skills</b>. You need them in every job.</li>'
       '<li><b>Job skills</b> — the <b>hard skills</b> for your profession, for example coding for a developer. In many countries, English is a job skill too!</li>'
       '<li><b>Personal and social skills</b> — the <b>soft skills</b>: <b>critical thinking</b>, <b>creativity</b>, communication, <b>collaboration</b>, <b>self-management</b> and <b>leadership</b>. They are <b>transferable skills</b> — you can use them in any job.</li>'
       '<li><b>Career skills</b> — how to show your experience: your CV, your LinkedIn profile, your <b>certificates</b>.</li></ol>'
       '<p>The good news? AI and robots will not take all our jobs. The most <b>employable</b> people will be people with human skills: they learn fast, understand people and systems, and have new ideas. '
       'And you don’t always need a new degree — a short course or a <b>bootcamp</b> can be enough.</p></div>')
TF = [("The things you learn at university are enough for all your career.", "F"), ("Employers look at four areas of skills.", "T"), ("English can be a job skill.", "T"),
      ("Soft skills are only useful in one job.", "F"), ("The text says robots will take all our jobs.", "F"), ("A bootcamp can be a good way to learn new skills.", "T")]
for i, (_, a) in enumerate(TF): K["b_%d" % (i + 1)] = [a]
sB = (H("Reading", "B", "Read the text. Are the sentences true (T) or false (F)?") + TXT +
      "".join('<div class="row">%d %s %s%s</div>' % (i + 1, q, sel("b_%d" % (i + 1), ["T", "F"], 70), fb("b_%d" % (i + 1))) for i, (q, _) in enumerate(TF)) + ctl("b") +
      '<p class="hint">Based on ideas from the Pearson Employability Framework, retold in simple English.</p>')
# C hard or soft
CS = [("C# and .NET", "hard skill"), ("SQL", "hard skill"), ("time management", "soft skill"), ("teamwork", "soft skill"), ("Git", "hard skill"),
      ("critical thinking", "soft skill"), ("Docker", "hard skill"), ("giving feedback", "soft skill"), ("writing unit tests", "hard skill"), ("leadership", "soft skill")]
for i, (_, a) in enumerate(CS): K["c_%d" % (i + 1)] = [a]
sC = (H("Vocabulary", "C", "Hard skill or soft skill? Choose.") +
      "".join('<div class="row">%s %s%s</div>' % (w, sel("c_%d" % (i + 1), ["hard skill", "soft skill"], 130), fb("c_%d" % (i + 1))) for i, (w, _) in enumerate(CS)) + ctl("c"))
# D gaps
DG = [("In IT you need ", " — you must learn new things all your life.", ["lifelong learning"]), ("I want to ", " this year: I’m doing a course in Azure.", ["upskill"]),
      ("Remote work needs good ", ": nobody checks when you start work.", ["self-management"]), ("ChatGPT can be wrong, so use ", ".", ["critical thinking"]),
      ("Problem-solving is a ", " skill — you can use it in any job.", ["transferable"]), ("After the course I got a ", " from Microsoft.", ["certificate"])]
for i, (_, _, a) in enumerate(DG): K["d_%d" % (i + 1)] = a
sD = (H("Vocabulary", "D", "Complete the sentences with words from this page.") +
      "".join('<div class="row">%d %s%s%s%s</div>' % (i + 1, a, inp("d_%d" % (i + 1), 170), b, fb("d_%d" % (i + 1))) for i, (a, b, _) in enumerate(DG)) + ctl("d"))
sE = (H("Speaking & writing", "E", "★ Your upskilling plan. Answer the questions (2–3 sentences each). We can talk about it in class.") +
      '<p class="ins">1 What are your three best hard skills? Use the Present Perfect: <i>I’ve worked with … I’ve built …</i></p>' + ta("e1", "My hard skills are … I’ve …", 60) +
      '<p class="ins">2 Which soft skill is your strongest? Give an example.</p>' + ta("e2", "I’m good at collaboration. I’ve …", 60) +
      '<p class="ins">3 What do you want to upskill in the next year? How — a course, a bootcamp, a certificate?</p>' + ta("e3", "Next year I want to upskill in … I’m going to …", 60) +
      '<div style="margin-top:20px">%s</div>' % (SELF % "I can talk about hard skills, soft skills and my plans to upskill."))
XJS = (CSS + JS.replace("__VI__", json.dumps(VITEMS, ensure_ascii=False))).replace("ACC2", ACC2).replace("ACC", ACC).replace("DARK", DARK)
secs = [("A", sA), ("B", sB), ("C", sC), ("D", sD), ("E", sE)]
h = page("8.1", "★ Extra: Skills for the future", "EXTRA · OPTIONAL", "Learners can talk about hard skills, soft skills and lifelong learning.", "BP A2 8.1 Work experience · Extra",
         CODE, secs, K, VOC, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2, footer="", extra_js=XJS,
         skills={"a": "vocabulary", "b": "reading", "c": "vocabulary", "d": "vocabulary"})
d = os.path.join(ROOT, "all"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "extra.html"), "w").write(h); print("ok extra", len(h))
