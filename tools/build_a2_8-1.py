"""Business Partner A2 · 8.1 Work experience — LESSON (all exercises of the coursebook page, adapted to IT).
1 Lead-in · 2 Blog post 'What tech employers want' · 3 Table · 4 Match · 5 Questionnaire (self-rating + examples) · Grammar box Present Perfect ·
6 Gaps · 7A Word order · 7B Match answers · 8A–C Video 8.1.1 (audio 8-1-1.mp3, own voices) · 9 Task (ask and answer) · ★ Advanced · Self-assessment.
Usage: python3 build_a2_8-1.py ROOT_LESSON_DIR [STUDENT_CODE]
"""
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
    chips = []
    for en, uk, df, ex, co in ws:
        VITEMS.append({"en": en, "ip": ipa(en), "uk": uk, "df": df, "ex": ex, "co": co}); chips.append('<a class="vw" data-i="%d">%s</a>' % (len(VITEMS) - 1, en))
    VOC.append((g, chips))
def H(sec, n, t): return '<div class="bsec">%s</div><p class="ins"><b class="x">%s</b>%s</p>' % (sec, n, t)
def tbl(rows, w=720): return '<table class="tb" style="max-width:%dpx">' % w + "".join("<tr>%s</tr>" % "".join(c for c in r) for r in rows) + "</table>"
# 1
s1 = (H("Lead-in", "1", "Think of someone you like working with. Say why you like working with him/her.") +
      '<div class="gbox"><b>calm · hard-working · friendly · funny · intelligent · organised · polite · reliable</b></div>' +
      '<p class="hint"><i>I like working with my team lead. She’s organised and helpful — her Jira board is always clear.</i></p>' + ta("l1", "I like working with … because he/she is …", 60) +
      '<p class="ins">★ What about you? Which <b>two</b> words describe you at work? Why?</p>' + ta("l1b", "At work I’m … and … because …", 40))
# 2 blog post
SK = [("good communication skills"), ("organised"), ("team worker"), ("analytical"), ("IT skills"), ("motivated"), ("hard-working"), ("language skills")]
BLOG = ('<div class="card" style="max-width:760px"><b style="font-size:19px">What tech employers want</b><p>We interviewed 100 hiring managers in IT companies about the skills and qualities they want when they recruit new people — from junior developers to project managers. Here are the top eight:</p>'
        '<ol style="columns:2">' + "".join("<li><b>%s</b></li>" % x for x in SK) + '</ol><p>They also say it’s important that employees are <b>reliable</b>, know about the company’s products and have a friendly personality.</p>'
        '<div class="ext"><b>Top Tip!</b> Next time you have a job interview (on Zoom or in the office), prepare to talk about real-life examples of the skills and qualities that are important for the job. For example, '
        '‘I’m very analytical. <b>I’ve analysed</b> user data in Google Analytics.’ Or ‘I’m a team worker. <b>I’ve worked</b> in international teams to solve problems on projects.’ Or ‘I’m very organised. <b>I’ve never missed</b> a deadline.’<br><br>'
        'If you <b>haven’t had</b> any work experience in IT, give other examples from your life, interests and studies. For example, ‘I have excellent communication skills. <b>I’ve written</b> posts for a tech blog.’ '
        'Or ‘I’m a good team worker. <b>I’ve built</b> a capstone project with three other students on my course.’</div></div>')
Q2 = [("q2_1", "Who did the blog writer interview? Why?", "100 hiring managers in IT companies — to find out the top skills and qualities they want in new staff."),
      ("q2_2", "What two things are good to talk about at a job interview?", "Skills and personal qualities — with real-life examples."),
      ("q2_3", "What can people with no work experience do at an interview?", "Give examples from other parts of their life: studies, courses, projects, interests.")]
s2 = (H("Vocabulary · Skills and personal qualities", "2", "Read the blog post from a job website and answer the questions.") + BLOG +
      "".join('<p class="ins" style="margin-top:10px">%d %s</p>%s' % (i + 1, q, ta(k, "", 40)) for i, (k, q, _) in enumerate(Q2)) +
      '<button class="btn l" onclick="model(\'m2\')">Show answers</button><div class="model" id="m2">' + " · ".join("%d %s" % (i + 1, a) for i, (_, _, a) in enumerate(Q2)) + '</div>')
# 3 table
EX3 = [("complete tasks on time, meet deadlines", "organised"), ("express ideas well when speaking and writing, listen to others", "good communication skills"),
       ("work with other people on projects", "team worker"), ("assess information, analyse data, solve problems", "analytical"), ("speak Ukrainian, English and Polish", "language skills"),
       ("use Jira, Figma and Google Sheets", "IT skills"), ("have a positive ‘can-do’ attitude to work", "motivated"), ("make a lot of effort to do a good job", "hard-working")]
O8 = sorted(SK)
for i, (_, a) in enumerate(EX3): K["v3_%d" % (i + 1)] = [a]
s3 = (H("Vocabulary", "3", "Complete the table with the skills/qualities (1–8) in the blog post.") +
      tbl([["<th>What employers want</th>", "<th>Examples</th>"]] + [["<td>%d %s%s</td>" % (i + 1, sel("v3_%d" % (i + 1), O8, 230), fb("v3_%d" % (i + 1))), "<td>%s</td>" % e] for i, (e, _) in enumerate(EX3)]) + ctl("v3"))
# 4 match (shuffled order of sentences relative to list)
EX4 = [("I do a lot of work when I’m at the office.", "hard-working"), ("I can work with many different software programs.", "IT skills"), ("I try to solve problems in a logical way.", "analytical"),
       ("I know how to give a clear presentation and explain my ideas.", "good communication skills"), ("I’m good at planning things.", "organised"), ("I can read emails in Polish.", "language skills"),
       ("I really want to achieve success in my work.", "motivated"), ("I work well with colleagues in my department.", "team worker")]
for i, (_, a) in enumerate(EX4): K["v4_%d" % (i + 1)] = [a]
s4 = (H("Vocabulary", "4", "Match the correct skill/quality in the blog post with the sentences (a–h).") +
      "".join('<div class="row">%s %s %s%s</div>' % ("abcdefgh"[i], q, sel("v4_%d" % (i + 1), O8, 230), fb("v4_%d" % (i + 1))) for i, (q, _) in enumerate(EX4)) + ctl("v4"))
# 5 questionnaire
QQ = ["good communication skills", "organised", "a team worker", "analytical", "IT skills", "motivated", "hard-working", "language skills"]
s5 = (H("Vocabulary", "5", "Complete the questionnaire about <b>you</b>. Choose <b>I’m good at it / I’m OK at it / I need to improve it</b> and add a real example.") +
      '<p class="hint"><i>Example: IT skills — I’m good at it. I’ve used Visual Studio, Git and SQL in my projects.</i></p>' +
      "".join('<div class="row"><b>%s</b> %s %s</div>' % (q, sel("q5_%d" % i, ["I’m good at it", "I’m OK at it", "I need to improve it"], 190), inp("q5e_%d" % i, 380)) for i, q in enumerate(QQ)) +
      '<p class="hint">You’ll talk about this with your teacher: <i>I think I’m … because I’ve …</i></p>')
# grammar box
GB = ('<div class="gbox"><div class="gh">Talking about experiences · Present Perfect</div>'
      '<table class="tb" style="max-width:720px"><tr><td style="width:50%"><b>+</b> I<b>’ve written</b> sales reports.<br>You<b>’ve worked</b> in international teams.<br>She<b>’s given</b> many presentations.</td>'
      '<td><b>–</b> I<b>’ve never missed</b> an important deadline.<br>You <b>haven’t had</b> any work experience.<br>He <b>hasn’t had</b> much experience in sales.</td></tr>'
      '<tr><td colspan="2"><b>?</b> <b>Have</b> you ever <b>written</b> blogs? Yes, I <b>have</b>. / No, I <b>haven’t</b>.<br><b>Has</b> she <b>worked</b> on international projects? Yes, she <b>has</b>. / No, she <b>hasn’t</b>.</td></tr></table>'
      '<p class="hint"><b>have / has + past participle</b> (worked, written, given, had…). We use it for experience in our life — the exact time is not important. '
      '<span class="ua">Досвід у житті, коли саме — неважливо.</span> Exact time (in 2019, last year) → Past Simple: <i>I worked in Malta in 2013.</i></p></div>')
# 6
G6 = [("They ", "(work) in over ten countries.", ["’ve worked", "have worked", "'ve worked"]), (" He ", "(not have) much experience in Poland,", ["hasn’t had", "has not had", "hasn't had"]),
      (" and she ", "(not write) any reports in English.", ["hasn’t written", "has not written", "hasn't written"]),
      ("<br>I ", "(give) lots of demos with this software, and you have ", ["’ve given", "have given", "'ve given"]), ("", "(use) a similar program.", ["used"]),
      (" However, I ", "(never present) in a large organisation.", ["’ve never presented", "have never presented", "'ve never presented"])]
for i, (_, _, a) in enumerate(G6): K["g6_%d" % (i + 1)] = a
s6 = (GB + H("Communicative grammar", "6", "Complete the sentences with the correct form of the verbs in brackets.") +
      '<div class="card" style="max-width:760px;line-height:2.4">' + "".join('%s%s%s %s' % (a, inp("g6_%d" % (i + 1), 170), fb("g6_%d" % (i + 1)), b) for i, (a, b, _) in enumerate(G6)) + '</div>' + ctl("g6"))
# 7A
W7 = [("ever / a team / managed / you / Have / ?", "Have you ever managed a team?"), ("for / many / have / companies / you / How / worked / ?", "How many companies have you worked for?"),
      ("or region / you / Have / lived in / another country / ever / ?", "Have you ever lived in another country or region?"), ("you / in an international / Have / team before / worked / ?", "Have you worked in an international team before?"),
      ("Have / in English / ever / written emails / you / ?", "Have you ever written emails in English?"), ("for / Where / travelled / have / work / you / ?", "Where have you travelled for work?")]
for i, (_, a) in enumerate(W7): K["g7_%d" % (i + 1)] = [a]
s7 = (H("Communicative grammar", "7", "<b>A</b> Put the words in the correct order to make questions.") +
      "".join('<div class="row">%d <i>%s</i><br>%s%s</div>' % (i + 1, q, inp("g7_%d" % (i + 1), 420), fb("g7_%d" % (i + 1))) for i, (q, _) in enumerate(W7)) + ctl("g7"))
# 7B
A7 = {"a": "No, I haven’t. I’ve only lived in this country.", "b": "I’ve worked for three different companies since university.", "c": "I’ve travelled a lot around Germany and visited our Kraków office.",
      "d": "Yes, I have. I manage a team in my current job.", "e": "Yes, I have. Our company has lots of European and American employees.", "f": "Yes, I have. I write them for our UK clients."}
KEY7 = ["d", "b", "a", "e", "f", "c"]
OPT7 = [k + " " + v for k, v in A7.items()]
for i, a in enumerate(KEY7): K["g7b_%d" % (i + 1)] = [a + " " + A7[a]]
s8 = (H("Communicative grammar", "7", "<b>B</b> Match the answers (a–f) with the questions (1–6) in Exercise 7A. Then ask and answer the questions with your teacher.") +
      "".join('<div class="row">%d %s<br>%s%s</div>' % (i + 1, a, sel("g7b_%d" % (i + 1), OPT7, 520), fb("g7b_%d" % (i + 1))) for i, (_, a) in enumerate(W7)) + ctl("g7b"))
# 8 listening — Vandergrift metacognitive cycle: predict → verify (gist) → detail → noticing the target form (PP vs PS)
AUD = '<div class="aud" style="margin:10px 0"><b>🎧 8.1.1 Skills and experience</b><br><audio controls preload="none" src="../audio/8-1-1.mp3" style="width:100%;max-width:520px"></audio></div>'
PPL = [("James Warwick", "Senior Content Developer", "an education company (online courses)"), ("Polly Barnes", "Client Services Director", "Creature, an advertising agency"), ("Dan Cullen-Shute", "CEO (the boss)", "Creature, an advertising agency")]
GL8 = [("an advertising agency", "/ədˈvɜːtaɪzɪŋ ˌeɪdʒənsi/", "рекламна агенція"), ("a client services director", "/ˈklaɪənt ˈsɜːvɪsɪz dəˌrektə/", "директор з роботи з клієнтами"),
       ("a content developer", "/ˈkɒntent dɪˌveləpə/", "розробник навчального контенту"), ("an editor", "/ˈedɪtə/", "редактор"), ("abroad", "/əˈbrɔːd/", "за кордоном"),
       ("run a business", "/rʌn ə ˈbɪznəs/", "вести бізнес"), ("set up a company", "/ˌset ˈʌp ə ˈkʌmpəni/", "заснувати компанію"), ("the final decision", "/ðə ˈfaɪnl dɪˈsɪʒn/", "остаточне рішення"),
       ("fluently", "/ˈfluːəntli/", "вільно (говорити)"), ("hugely important", "/ˈhjuːdʒli ɪmˈpɔːtnt/", "надзвичайно важливо")]
GLB = ('<details open style="margin:10px 0;max-width:760px"><summary><b>📖 Words you’ll hear</b></summary><table class="tb" style="max-width:760px">' +
       "".join('<tr><td><b>%s</b></td><td style="color:#6b7387;font-family:Georgia,serif">%s</td><td>%s</td></tr>' % w for w in GL8) + '</table></details>')
BOX8 = "analytical skills · communication skills · decisive · organised · positive attitude · reliable · team worker · write well"
_S = __import__("tts_dialog_text").A2_811
_Q = [b for a, b in _S if a == "N"]
_J = [b for a, b in _S if a == "J"]; _P = [b for a, b in _S if a == "P"]; _D = [b for a, b in _S if a == "D"]
SCRIPT811 = ([("Narrator", _Q[0]), ("James", _J[0])] + sum([[("Narrator", _Q[i + 1]), ("James", _J[i + 1])] for i in range(3)], []) +
             [("Narrator", "And now Polly."), ("Polly", _P[0])] + sum([[("Narrator", _Q[i + 1]), ("Polly", _P[i + 1])] for i in range(3)], []) +
             [("Narrator", _Q[4]), ("Dan", _D[0])])
HOWL = ('<div class="card" style="max-width:760px;background:#f3f8ff;border:1px solid #cfe0f7;margin:0 0 14px">'
        '<p style="margin:0 0 6px;font-size:17px"><b>🎧 How to listen: 4 steps</b></p>'
        '<ol style="margin:4px 0;padding-left:22px;line-height:1.7">'
        '<li><b>Before (8A).</b> Read the task and <b>predict</b>: what words will you hear? No audio yet.</li>'
        '<li><b>Listen 1 — the whole thing, don’t stop (8B).</b> Don’t try to understand every word. Catch the <b>stressed words</b> — names, jobs, skills, numbers. Who is talking? What about? Check your predictions.</li>'
        '<li><b>Listen 2 — in parts, with pauses (8C).</b> Play one person, pause, write. Play again if you need. Write the stressed word first, then the small words around it.</li>'
        '<li><b>Listen 3 — focus on the grammar (8D).</b> Listen only to the sentences you need. Then open the <b>script</b>, listen again with your eyes on the text and notice what you missed.</li></ol>'
        '<p class="hint" style="margin:6px 0 0">🇺🇦 <b>Як слухати:</b> 1) спершу прочитай завдання і передбач слова; 2) перше прослуховування — <b>все підряд, без зупинок</b>, лови лише головне (хто, про що, наголошені слова); '
        '3) друге — <b>частинами, з паузами</b>, записуй деталі; 4) третє — тільки потрібні речення, потім відкрий <b>скрипт</b> і послухай ще раз, дивлячись у текст. Не переклада́й кожне слово — це нормально, що з першого разу зрозуміло не все.</p></div>')
s9 = (HOWL + H("Listening · Before you listen", "8", "<b>A</b> You will hear three people talk about their skills and experience. Read their jobs. <b>Predict:</b> which <b>two</b> skills or qualities from the box does each person need? Why?") +
      '<div class="ext">' + BOX8 + '</div>' + GLB +
      "".join('<div class="row"><b>%s</b> — %s, %s<br>%s</div>' % (n, j, c, inp("p8_%d" % i, 360)) for i, (n, j, c) in enumerate(PPL)) +
      '<p class="hint">🇺🇦 Спершу прогноз, без аудіо: так мозок готує слова, які ви почуєте. Потім перевіримо.</p>')
B8 = [("analytical skills", "James"), ("communication skills", "James, Polly"), ("decisive", "Dan"), ("organised", "Dan"), ("positive attitude", "Polly"), ("reliable", "Polly"), ("team worker", "Dan"), ("write well", "Dan")]
for i, (_, a) in enumerate(B8): K["v8b_%d" % (i + 1)] = [a]
s10 = (H("Listening · Check your predictions", "8", "<b>B</b> 🎧 <b>Listen 1:</b> listen once, without stopping. Were your predictions right? Who needs each skill or quality?") + AUD +
       "".join('<div class="row">%s %s%s</div>' % (w, sel("v8b_%d" % (i + 1), ["James", "Polly", "Dan", "James, Polly"], 140), fb("v8b_%d" % (i + 1))) for i, (w, _) in enumerate(B8)) + ctl("v8b") +
       '<p class="ins">Which prediction surprised you? Why do you think Dan needs to be <i>decisive</i>?</p>')
C8 = ["five", "teacher", "managed", "three", "2014", "2016", "nine", "Germany", "three", "television", "eight", "three", "hard-working"]
acc = {"five": ["five", "5"], "three": ["three", "3"], "nine": ["nine", "9"], "eight": ["eight", "8"]}
TXT = ("<b>James</b> has worked for ¹{0} companies as a ²{1} and an editor. He’s also ³{2} his own company. He has lived and worked in ⁴{3} countries. "
       "He ran his own business in Valencia, Spain, from ⁵{4} to {5}. He worked in Singapore as an editor for ⁶{6} months.<br><br>"
       "<b>Polly</b> has worked in Amsterdam, Eindhoven, ⁷{7} and Paris. In Paris, she spent ⁸{8} months working on a ⁹{9} project.<br><br>"
       "<b>Dan</b> set up the advertising agency ¹⁰{10} years ago. He worked for ¹¹{11} large businesses before Creature. The team at Creature are very ¹²{12}.")
gs = []
for i, a in enumerate(C8):
    K["v8c_%d" % (i + 1)] = acc.get(a, [a]); gs.append(inp("v8c_%d" % (i + 1), 110) + fb("v8c_%d" % (i + 1)))
s11 = (H("Listening · Detail", "8", "<b>C</b> 🎧 <b>Listen 2:</b> listen in parts and complete their <b>career notes</b>. Pause after each person. One word or number in each gap.") + AUD +
       '<div class="card" style="max-width:760px;line-height:2.4">' + TXT.format(*gs) + '</div>' + ctl("v8c"))
D8 = [("James: I", "for five different companies in the past.", ["’ve worked", "'ve worked", "have worked"]),
      ("James: I", "an English teacher in Malta from 2012 to 2014.", ["was"]),
      ("James: I", "my own business in Valencia for two years.", ["ran"]),
      ("James: I", "in the USA or in South America.", ["’ve never worked", "'ve never worked", "have never worked"]),
      ("Polly: I", "for three different advertising agencies.", ["’ve worked", "'ve worked", "have worked"]),
      ("Dan: We’re an agency that I", "eight years ago.", ["set up"])]
for i, (_, _, a) in enumerate(D8): K["v8d_%d" % (i + 1)] = a
s11b = (H("Listening · Notice the grammar", "8", "<b>D</b> 🎧 <b>Listen 3:</b> listen to James and Dan again. Write the verb exactly as you hear it. Then answer: <b>why</b> does James say <i>I’ve worked</i> in sentence 1 but <i>I was</i> in sentence 2?") + AUD +
        "".join('<div class="row">%d %s %s%s %s</div>' % (i + 1, a, inp("v8d_%d" % (i + 1), 170), fb("v8d_%d" % (i + 1)), b) for i, (a, b, _) in enumerate(D8)) + ctl("v8d") +
        '<p class="ins">Why? Look at sentences 1, 2 and 6.</p>' + ta("v8d_why", "Sentence 1 has no …, sentence 2 has …", 40) +
        (lambda L: '<details style="margin:12px 0;max-width:760px"><summary><b>📄 Script — open it after you finish</b></summary><div style="padding:6px 12px;line-height:1.7">' + "".join("<p style='margin:4px 0'><b>%s:</b> %s</p>" % x for x in L) + '</div></details>')(SCRIPT811) + '<p class="hint">🇺🇦 Досвід без дати → Present Perfect. Є коли саме (2012–2014, eight years ago) → Past Simple. Так і на співбесіді: <i>I’ve worked in support. I worked at Epam from 2021 to 2024.</i></p>')
# 9 task
s12 = (H("Task", "9", "Ask and answer the questions in Exercise 7A with your teacher. Give real examples and add one detail.") +
       '<div class="ext"><i>Yes, I have. I’ve written emails to clients in Germany.</i> · <i>No, I’ve never been to another country for work, but I’ve been to lots of places on holiday.</i></div>' +
       '<p class="ins">★ <b>Advanced:</b> Answer an interview question in 4–5 sentences. Use at least <b>3 skills/qualities</b> and the Present Perfect: <i>Tell me about your work experience. What are your strengths?</i></p>' +
       ta("t9", "I’m a .NET developer. I’ve worked on … I’ve built … I’m analytical / organised … because I’ve …", 110) +
       '<div style="margin-top:20px">%s</div>' % (SELF % "I can talk about my previous work experience. How well can you do this now?"))
XJS = (CSS + JS.replace("__VI__", json.dumps(VITEMS, ensure_ascii=False))).replace("ACC2", ACC2).replace("ACC", ACC).replace("DARK", DARK)
XJS += 'document.head.insertAdjacentHTML("beforeend","<style>table.tb{border-collapse:collapse;margin:10px 0;background:#fff}table.tb th,table.tb td{border:1px solid #d5d6d7;padding:7px 10px;text-align:left;vertical-align:top}table.tb th{background:#e3eefb}</style>");'
OUTC = "Learners can talk about their previous work experience."
secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6), ("7A", s7), ("7B", s8), ("8A", s9), ("8B", s10), ("8C", s11), ("8D", s11b), ("9", s12)]
SKL = {"v3": "vocabulary", "v4": "vocabulary", "g6": "grammar:Present Perfect", "g7": "grammar:Present Perfect", "g7b": "reading", "v8d": "grammar:Present Perfect", "v8b": "listening", "v8c": "listening"}
h = page("8.1", "Work experience", "VOCABULARY · GRAMMAR", OUTC, "BP A2 8.1 Work experience · Lesson", CODE, secs, K, VOC, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2,
         footer="The blog post is adapted for IT. Audio 8.1.1 is the coursebook video script, recorded with synthetic voices. ", extra_js=XJS, skills=SKL)
d = os.path.join(ROOT, "all"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "lesson.html"), "w").write(h)
a = os.path.join(ROOT, "audio"); os.makedirs(a, exist_ok=True)
import shutil; src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lessons", "8-1", "audio", "8-1-1.mp3")
if os.path.exists(src) and os.path.abspath(src) != os.path.abspath(os.path.join(a, "8-1-1.mp3")): shutil.copy(src, a)
print("ok", d, len(h))
# ── finish.html: the part of the lesson not done in class, as homework. SAME lesson key → answers land in lesson.html.
# Sections not shown here are carried as hidden fields so saving never wipes them.
import re as _re
SHOW = {"4", "6", "7A", "7B", "8A", "8B", "8C", "8D", "9"}
vis = [(n, x) for n, x in secs if n in SHOW]
vis_keys = set(_re.findall(r'data-k="([^"]+)"', "".join(x for _, x in vis)))
hid = []
for n, x in secs:
    if n in SHOW: continue
    for k in _re.findall(r'class="g[^"]*"[^>]*data-k="([^"]+)"|data-k="([^"]+)"[^>]*class="g', x):
        k = k[0] or k[1]
        if k and k not in vis_keys and k not in hid: hid.append(k)
HID = "".join('<input type="hidden" class="g" data-k="%s">' % k for k in hid)
INTRO = ('<div class="card" style="max-width:760px;background:#f3f8ff;border:1px solid #cfe0f7;margin:0 0 14px">'
         '<b>🏠 Finish lesson 8.1 at home</b><br>We didn’t finish these exercises in class. Do them here — your answers appear in the <b>Lesson</b> page automatically.'
         '<p class="hint" style="margin:6px 0 0">🇺🇦 Ці вправи — частина уроку 8.1, які ми не встигли. Відповіді автоматично зберігаються в самому уроці. '
         'Граматика: <b>have/has + 3-тя форма</b> — коли говоримо про досвід без точного часу (<i>I’ve worked in support</i>). Якщо є коли саме (<i>in 2023, last year</i>) — Past Simple (<i>I worked there in 2023</i>).</p></div>')
vis[0] = (vis[0][0], INTRO + HID + vis[0][1])
hf = page("8.1", "Finish the lesson at home", "HOMEWORK", OUTC, "BP A2 8.1 Work experience · Lesson", CODE, vis, K, VOC, acc=ACC, acc2=ACC2, dark=DARK, grad2=GR2,
          footer="Same exercises as the lesson — answers are shared with the Lesson page. ", extra_js=XJS, skills=SKL)
open(os.path.join(d, "finish.html"), "w").write(hf)
print("ok finish", len(hid), "hidden fields")

