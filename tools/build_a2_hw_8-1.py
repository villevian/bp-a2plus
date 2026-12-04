"""BP A2 · 8.1 Homework — drills only what was taught in class: skills & qualities + Present Perfect for experience.
Built on the coursebook Extra activities 8.1 (A, B) and Extra vocabulary practice Unit 8 ex.5, adapted to IT. A–D auto-checked, E writing (teacher)."""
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
BOX = ["analytical", "communication", "hard-working", "IT skills", "language", "motivated", "organised", "team worker"]
A = [("I’m sorry, I can’t find the file. I’m not very ", ".", "organised"), ("She’s good at working with data and statistics. She’s ", ".", "analytical"),
     ("This developer is ", ". He always makes a lot of effort in his job.", "hard-working"), ("Employers want excellent ", " skills, like writing and speaking.", "communication"),
     ("The basic ", " you need include Git, Jira and Excel.", "IT skills"), ("He wasn’t ", " and soon got bored with the project.", "motivated"),
     ("Her ", " skills are excellent. She speaks English, Polish and Ukrainian.", "language"), ("He has a good relationship with his colleagues. He’s a good ", ".", "team worker")]
for i, (_, _, a) in enumerate(A): K["a_%d" % (i + 1)] = [a]
sA = (H("Vocabulary", "A", "Complete the sentences with the words in the box.") + '<div class="gbox"><b>%s</b></div>' % " · ".join(BOX) +
      "".join('<div class="row">%d %s%s%s%s</div>' % (i + 1, a, sel("a_%d" % (i + 1), sorted(BOX), 150), b, fb("a_%d" % (i + 1))) for i, (a, b, _) in enumerate(A)) + ctl("a"))
B = [("They ___ on some international projects. They went to Poland and Germany last year.", ["haven’t worked", "have worked"], "have worked"),
     ("I ___ much experience with meetings in English.", ["haven’t", "haven’t had"], "haven’t had"), ("Which companies ___ worked for?", ["have you", "you have"], "have you"),
     ("She’s ___ many bug reports.", ["written", "wrote"], "written"), ("He has ___ many demos in English.", ["gave", "given"], "given"),
     ("We haven’t ___ to the client. We communicate in Slack.", ["spoke", "spoken"], "spoken"), ("Has she ___ worked in this industry?", ["ever", "never"], "ever"),
     ("I have never ___ to the company’s office in Warsaw. Have you?", ["been", "went"], "been"), ("___ used this software?", ["You have never", "Have you ever"], "Have you ever"),
     ("He ___ studied abroad.", ["hasn’t", "haven’t"], "hasn’t")]
for i, (_, _, a) in enumerate(B): K["b_%d" % (i + 1)] = [a]
sB = (H("Grammar", "B", "Choose the correct option.") +
      "".join('<div class="row">%d %s %s%s</div>' % (i + 1, q.replace("___", "<b>___</b>"), sel("b_%d" % (i + 1), o, 160), fb("b_%d" % (i + 1))) for i, (q, o, _) in enumerate(B)) + ctl("b"))
C = [("communication", "communication"), ("team worker", "team worker"), ("organised", "organised"), ("language", "language"), ("analytical", "analytical"), ("IT", "IT"), ("motivated", "motivated")]
TC = ("My manager says I deal with clients really well, so I definitely have good ¹{0} skills. I enjoy working with other people on projects and I think I’m a good ²{1}. "
      "I like to work with ³{2} people who don’t miss deadlines. I have good ⁴{3} skills and speak Ukrainian, English and Polish. I also like solving problems by looking at data, so I can say that I’m ⁵{4}. "
      "However, sometimes I have difficulty with new software, so my ⁶{5} skills are not so good. I think I’m ⁷{6} because I always do my best.")
opts = sorted(["analytical", "communication", "IT", "language", "motivated", "organised", "team worker"])
gs = []
for i, (_, a) in enumerate(C): K["c_%d" % (i + 1)] = [a]; gs.append(sel("c_%d" % (i + 1), opts, 140) + fb("c_%d" % (i + 1)))
sC = (H("Vocabulary", "C", "Complete the text with the words in the box. Use each word once.") + '<div class="card" style="max-width:760px;line-height:2.4">' + TC.format(*gs) + '</div>' + ctl("c"))
D = [("you / ever / work / in an international team", ["Have you ever worked in an international team?"]), ("how many / projects / you / complete / this year", ["How many projects have you completed this year?"]),
     ("she / never / miss / a deadline", ["She has never missed a deadline.", "She's never missed a deadline.", "She’s never missed a deadline."]),
     ("I / not / write / reports in English", ["I haven't written reports in English.", "I haven’t written reports in English.", "I have not written reports in English."])]
for i, (_, a) in enumerate(D): K["d_%d" % (i + 1)] = a
sD = (H("Grammar", "D", "Write sentences and questions in the Present Perfect.") + '<div class="row"><i>0 I / work / with .NET / for five years → <b>I’ve worked with .NET for five years.</b></i></div>' +
      "".join('<div class="row">%d <i>%s</i><br>%s%s</div>' % (i + 1, q, inp("d_%d" % (i + 1), 420), fb("d_%d" % (i + 1))) for i, (q, _) in enumerate(D)) + ctl("d"))
F = [("I’m sorry, I’ve ___ the deadline — the report will be ready tomorrow.", ["missed", "met", "submitted"], "missed"), ("We worked all weekend, but we ___ the deadline!", ["met", "missed", "decided"], "met"),
     ("Please ___ your code review by the deadline on Friday.", ["submit", "miss", "meet"], "submit"), ("A team lead must make decisions quickly. He must be ___.", ["decisive", "decision", "decide"], "decisive"),
     ("It’s a difficult ___ for the team.", ["decision", "decisive", "decide"], "decision"), ("She can never choose — she’s very ___.", ["indecisive", "decisive", "undecided"], "indecisive"),
     ("Designers need new ideas. They must be ___.", ["creative", "create", "creation"], "creative"), ("He talks to clients a lot and he’s very ___.", ["communicative", "communicate", "communication"], "communicative")]
for i, (_, _, a) in enumerate(F): K["f_%d" % (i + 1)] = [a]
sF = (H("Vocabulary", "F", "Deadlines and word formation (-ive). Choose the correct word.") +
      "".join('<div class="row">%d %s %s%s</div>' % (i + 1, q.replace("___", "<b>___</b>"), sel("f_%d" % (i + 1), o, 150), fb("f_%d" % (i + 1))) for i, (q, o, _) in enumerate(F)) + ctl("f"))
sE = (H("Writing", "E", "A job interview question: <b>Tell me about your work experience. What are your strengths?</b> Write <b>60–80 words</b>. Use at least <b>3 skills/qualities</b> and the <b>Present Perfect</b>.") +
      '<p class="hint"><i>I’m a .NET developer. I’ve worked on … I’ve built … I’m analytical: I’ve … I’m also a good team worker — I’ve …</i></p>' + ta("e", "", 150) +
      '<p class="hint">Your teacher will check this task.</p><div style="margin-top:20px">%s</div>' % (SELF % "I can talk about my skills and my work experience."))
XJS = (CSS + JS.replace("__VI__", json.dumps(VITEMS, ensure_ascii=False))).replace("ACC2", ACC2).replace("ACC", ACC).replace("DARK", DARK)
secs = [("A", sA), ("B", sB), ("C", sC), ("D", sD), ("F", sF), ("E", sE)]
h = page("8.1", "Homework: Work experience", "HOMEWORK", "Practise the words for skills and qualities and the Present Perfect for experience.", "BP A2 8.1 Work experience · Homework",
         CODE, secs, K, VOC, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2, footer="", extra_js=XJS,
         skills={"a": "vocabulary", "b": "grammar:Present Perfect", "c": "vocabulary", "d": "grammar:Present Perfect", "f": "vocabulary"})
d = os.path.join(ROOT, "all"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "hw.html"), "w").write(h); print("ok hw", len(h))
