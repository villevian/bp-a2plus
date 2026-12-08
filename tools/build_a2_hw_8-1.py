"""BP A2 · 8.1 Homework v3 — lexical approach (Lewis): collocations from the lesson on 7.12, met again in three listenings.
Stages: listening for gist → detail (Karen's vacancy notes) → production (job ad) → chunk dictation (noticing, L2+L3) →
collocation forks (generating own collocates) → UA→EN reconstruction with model comparison (noticing the gap) →
About me 2.0 with a live collocation counter (≥8) → speaking: voice answers to Karen's tricky questions.
Grammar is not drilled — it stays in the background of the texts. Audio: 8-1-l1/l2/l3.mp3 (Piper, approved scripts)."""
import sys, os, json, shutil
from bp_page import page, fb, inp, ta, ctl, SELF
from coll_8_1 import C
ROOT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
A1, A2, DK, G2 = "#3b7dd8", "#e3eefb", "#2a5fb0", "#4f9be8"
K = {}
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_a2_7-2.py")).read()
CSS = _src[_src.index('CSS = r"""') + 10:_src.index('"""', _src.index('CSS = r"""') + 10)]
JS = _src[_src.index('JS = r"""') + 9:_src.index('"""', _src.index('JS = r"""') + 9)]
JS = JS.replace('`<div class="lb">Meaning</div><div>${v.df}</div><div class="lb">Collocations</div><ul>${v.co.map(c=>"<li>"+c+"</li>").join("")}</ul>',
                '(v.df?`<div class="lb">Meaning</div><div>${v.df}</div>`:"")+(v.co.length?`<div class="lb">Collocations</div><ul>${v.co.map(c=>"<li>"+c+"</li>").join("")}</ul>`:"")+`')
VITEMS, VOC, grp = [], [], {}
for en, ip, uk, ex, l, r, gw, g in C:
    VITEMS.append({"en": en, "ip": ip, "uk": uk, "df": "", "ex": ex, "co": []})
    grp.setdefault(g, []).append('<a class="vw" data-i="%d">%s</a>' % (len(VITEMS) - 1, en))
VOC = list(grp.items())
def H(sec, n, t): return '<div class="bsec">%s</div><p class="ins"><b class="x">%s</b>%s</p>' % (sec, n, t)
UA = lambda t: '<p class="hint">🇺🇦 %s</p>' % t
def AUD(n, t): return '<div class="aud" style="margin:10px 0"><b>🎧 %s</b><br><audio controls preload="none" src="../audio/8-1-l%d.mp3" style="width:100%%;max-width:520px"></audio></div>' % (t, n)
L1 = AUD(1, "Listening 1 · Tom (team lead) and Karen (HR): “We need a junior — urgently!”")
L2 = AUD(2, "Listening 2 · The interview, part 1: Dmytro talks about himself")
L3 = AUD(3, "Listening 3 · The interview, part 2: Karen’s tricky questions")


from tts_dialog_text import A2_81L1, A2_81L2, A2_81L3
def _clean(t): return t.replace("C sharp", "C#").replace("A S P dot NET", "ASP.NET").replace("dot NET", ".NET").replace("A two to B one", "A2–B1")
NM = {"K": "Karen", "T": "Tom", "D": "Dmytro"}
SCRIPTS = "".join('<details style="margin:6px 0"><summary><b>📄 Script · %s</b></summary><div style="padding:6px 12px;line-height:1.7">%s</div></details>' % (t, "".join("<p style='margin:4px 0'><b>%s:</b> %s</p>" % (NM[sp], _clean(x)) for sp, x in L))
                  for t, L in (("Listening 1", A2_81L1), ("Listening 2", A2_81L2), ("Listening 3", A2_81L3)))
HOW = ('<div class="card" style="max-width:740px;background:#f3f8ff;border:1px solid #cfe0f7;margin:10px 0 16px">'
       '<p style="margin:0 0 6px;font-size:17px"><b>🎧 Listening approach: catch the stressed words</b></p>'
       '<p style="margin:4px 0">English speakers say the <b>important words</b> louder, longer and clearer — nouns, main verbs, numbers, names: '
       '<i>We MISSED a DEADline last MONTH.</i> The small words (<i>a, of, to, the, and</i>) are quick and weak: <i>a lot of</i> sounds like /əˈlɒtəv/.</p>'
       '<ol style="margin:6px 0 4px;padding-left:22px;line-height:1.6">'
       '<li><b>Before:</b> read the task and <b>predict</b> 5–6 words you will hear (deadlines, C#, skills…).</li>'
       '<li><b>Listen 1 — gist:</b> don’t stop. Catch only the stressed words: <i>who? what problem? why?</i></li>'
       '<li><b>Listen 2 — detail:</b> pause after each line. Write the <b>stressed words first</b>, then add the small words around them.</li>'
       '<li><b>Chunks:</b> a collocation sounds like one long word — <i>putinalotofeffort</i>. Listen for the whole block, not word by word.</li>'
       '<li><b>After:</b> open the script (task 6), listen again and <b>notice</b> what you missed. Then shadow 2–3 lines.</li></ol>'
       '<p class="hint" style="margin:6px 0 0">🇺🇦 Важливі слова (іменники, дієслова, числа, імена) звучать голосніше й чіткіше — ловіть саме їх. Маленькі слова (a, of, to, the) «ковтаються». '
       'Порядок: передбачити слова → послухати без пауз (загальний зміст) → з паузами (деталі: спочатку наголошені слова) → колокації як один блок → скрипт і shadowing.</p></div>')
# 1 — L1 gist → detail → production
N1 = [("Hard skills: C#, .NET and …", ["sql"]),
      ("He / she must complete tasks …", ["on time"]),
      ("Last month the team …", ["missed a deadline", "missed the deadline"]),
      ("He / she must collect data, analyse it and …", ["draw conclusions"]),
      ("Daily stand-ups in English with the team in …", ["poland"]),
      ("Instead of commercial experience: a good … project", ["capstone"]),
      ("… or a project for their …", ["portfolio"]),
      ("Personality: a … attitude", ["can-do", "can do"]),
      ("People who put in …", ["a lot of effort", "lots of effort"]),
      ("Karen sends the first CVs on …", ["wednesday"])]
for i, (_, a) in enumerate(N1): K["n1_%d" % (i + 1)] = a
s1 = (HOW + H("Listening 1 · Gist", "1A", "Tom comes to Karen’s office. Listen <b>once</b>, without stopping. <b>Why</b> does Tom need a new person — and why <b>quickly</b>? Write two reasons.") + L1 +
      UA("Послухайте один раз без пауз. Чому Тому потрібна нова людина і чому терміново? Дві причини англійською.") + ta("g1", "1) … 2) …", 50) +
      H("Listening 1 · Detail", "1B", "Listen again — now you can pause. You are Karen: complete your <b>notes</b> for the vacancy. Write the exact words you hear.") + L1 +
      '<table class="tb" style="max-width:660px"><tr><th colspan="2">📝 Vacancy: junior C# developer · team lead: Tom</th></tr>' +
      "".join('<tr><td>%s</td><td>%s%s</td></tr>' % (q, inp("n1_%d" % (i + 1), 230), fb("n1_%d" % (i + 1))) for i, (q, _) in enumerate(N1)) + '</table>' + ctl("n1") +
      H("Writing · Karen’s job ad", "1C", "Now write the <b>job ad</b> Karen posts on LinkedIn (60–90 words). Use <b>at least 6</b> collocations from her notes. Start with: <i>We’re looking for a junior C# developer who can…</i>") +
      UA("Напишіть вакансію від імені Karen. Мінімум 6 колокацій із нотаток. Лічильник нижче рахує їх автоматично.") +
      ta("ad1", "We’re looking for a junior C# developer who can …", 140) + '<p class="cnt" id="cnt_ad1"></p>')

# 2 — chunk dictation from L2 + L3 (noticing)
D2 = [(2, "For three years I", "in an e-commerce company.", ["worked as a technical support engineer"]),
      (2, "My job was to", "about users’ problems.", ["assess information"]),
      (2, "…and", "to the development team.", ["provide the information", "provide information"]),
      (2, "So I", "every day.", ["worked with other people on projects"]),
      (2, "So I", "in C# and .NET.", ["completed a course"]),
      (2, "Now", "ASP.NET for about a year.", ["i've been learning", "i have been learning"]),
      (2, "…and I’m", "every day.", ["improving my skills in development"]),
      (2, "Now I’m working on", ", but it isn’t ready yet.", ["a project for my portfolio"]),
      (3, "In my capstone project, I", "about the database.", ["made a bad decision"]),
      (3, "I", "by two days.", ["missed the deadline"]),
      (3, "I can", "in a stand-up, but I need to improve my speaking.", ["express my ideas"]),
      (3, "When there’s a problem, we", ".", ["resolve it together"]),
      (3, "I analyse the data,", "and then we make a decision.", ["interpret the results"]),
      (3, "I", "to get better results.", ["put in a lot of effort"]),
      (3, "I’m sure I’ll", ".", ["fit in with your team"])]
for i, (_, _, _, a) in enumerate(D2): K["d2_%d" % (i + 1)] = a
row = lambda i, a, b: '<div class="row">%d&nbsp; %s %s %s%s</div>' % (i + 1, a, inp("d2_%d" % (i + 1), 300), b, fb("d2_%d" % (i + 1)))
s2 = (H("Listening 2 + 3 · Catch the chunks", "2", "Dmytro has an interview with Karen. Listen and write the <b>missing chunk</b> — the whole phrase, exactly as you hear it. Pause as often as you need.") +
      UA("Записуйте фразу цілком (2–6 слів), а не одне слово: так колокації запам’ятовуються блоками.") +
      L2 + "".join(row(i, a, b) for i, (n, a, b, _) in enumerate(D2) if n == 2) +
      L3 + "".join(row(i, a, b) for i, (n, a, b, _) in enumerate(D2) if n == 3) + ctl("d2"))

# 3 — collocation forks (generation)
F3 = ["meet", "miss", "collect", "make", "improve", "express", "complete", "work with"]
s3 = (H("Vocabulary · Collocation forks", "3", "One verb — many partners. For each verb write <b>two new</b> words or phrases that go with it (not the ones from the listening). Think about <b>your</b> job.") +
      '<div class="ext">Example: <b>analyse</b> → <i>the data</i> (listening) → <b>user feedback</b> · <b>the logs</b></div>' +
      UA("Для кожного дієслова допишіть 2 нові «партнери». Якщо сумніваєтеся, перевірте в словнику колокацій (ozdic.com) — це теж частина завдання.") +
      '<table class="tb" style="max-width:660px"><tr><th>verb</th><th>from the listening</th><th>your partner 1</th><th>your partner 2</th></tr>' +
      "".join('<tr><td><b>%s</b></td><td><i>%s</i></td><td>%s</td><td>%s</td></tr>' % (v, x, inp("f3_%d_a" % i, 150), inp("f3_%d_b" % i, 150))
              for i, (v, x) in enumerate(zip(F3, ["deadlines", "a deadline", "data", "a decision", "my skills in development", "ideas clearly", "tasks on time / a course", "development teams"]))) + '</table>')

# 4 — UA → EN reconstruction, compare with the model
R4 = [("Я добре організований і завжди вчасно виконую завдання.", "I’m well organised and I always complete tasks on time."),
      ("Три роки я працював інженером техпідтримки.", "For three years I worked as a technical support engineer."),
      ("Я пройшов курс з C# і зараз покращую свої навички в розробці.", "I’ve completed a C# course, and now I’m improving my skills in development."),
      ("Я вчу .NET уже рік.", "I’ve been learning .NET for a year."),
      ("Мій проєкт для портфоліо ще не готовий.", "My project for my portfolio isn’t ready yet. / My portfolio project isn’t ready yet."),
      ("Я збираю та аналізую дані, а потім роблю висновки.", "I collect and analyse data, and then I draw conclusions."),
      ("Одного разу я зірвав дедлайн, але навчився раніше просити про допомогу.", "Once I missed a deadline, but I learnt to ask for help earlier."),
      ("Я думаю, ця вакансія підходить мені найкраще, і я впишуся в команду.", "I think this vacancy fits me best, and I’ll fit in with the team.")]
s4 = (H("Writing · Say it in English", "4", "Translate into English with the <b>chunks</b> you know. Then press <b>Compare</b>, look at the model and <b>correct your sentence</b> if you need to. What did you notice?") +
      UA("Спершу пишіть самі, потім натисніть Compare і виправте своє речення. Модель — не єдиний правильний варіант.") +
      "".join('<div class="card" style="max-width:720px;margin:10px 0"><p style="margin:0 0 6px">%d · 🇺🇦 %s</p>%s'
              '<div class="ctl" style="margin-top:6px"><button class="btn" onclick="cmp4(%d)">Compare</button></div><div class="mod" id="m4_%d" style="display:none;background:#eef7ee;border-radius:10px;padding:8px 12px;margin-top:6px">✔ %s</div>'
              '<input type="hidden" class="g" data-k="c4_%d"></div>' % (i + 1, u, ta("r4_%d" % i, "", 36), i, i, e, i) for i, (u, e) in enumerate(R4)) +
      '<p class="ins" style="margin-top:12px">Which chunks were difficult for you? Write them here — and repeat them in the drill.</p>' + ta("r4n", "", 40))

# 5 — About me 2.0
s5 = (H("Writing · About me 2.0", "5", "Remember your <b>About me</b> from our lessons? Write it <b>again</b> as an answer to Karen’s first question: <i>“Can you tell me a little about yourself?”</i> (100–140 words). Use <b>at least 8</b> collocations from this lesson — the counter shows which ones you’ve used.") +
      UA("Перепишіть свій About me для співбесіди: досвід, курс, проєкти, навички, що треба покращити, чому вам підходить вакансія. Мінімум 8 колокацій.") +
      ta("a5", "I worked as … For … years I … So I completed … Now I’ve been learning …", 200) + '<p class="cnt" id="cnt_a5"></p><input type="hidden" class="g" data-k="a5n">')

# 6 — speaking
Q6 = ["Can you tell me a little about yourself? (your About me 2.0 — don’t read it!)", "What is your biggest weakness?", "Have you ever missed a deadline? What happened?",
      "How good is your English?", "How do you work in a team?", "Why should we hire you and not a candidate with more experience?"]
s6 = (H("Speaking · Karen interviews you", "6", "Now you are the candidate. Record a <b>voice message</b> (2–3 min) and send it to your teacher in <b>Telegram</b>: answer Karen’s six questions. Look only at key words — don’t read.") +
      '<p class="ins"><b>Before you record — shadowing.</b> Open the scripts. Play Listening 2 or 3, pause after Dmytro’s answers and say them <b>together with him</b>, with the same stress and rhythm. Do it 2–3 times.</p>' + UA("Shadowing: відкрийте скрипт, вмикайте аудіо і говоріть одночасно з Дмитром — та сама інтонація і наголоси. 2–3 рази.") + SCRIPTS +
      '<p class="ins" style="margin-top:14px">Now answer Karen’s questions:</p>' + L3 + '<ol>' + "".join("<li style='margin:5px 0'>%s</li>" % q for q in Q6) + '</ol>' +
      UA("Голосове 2–3 хв у Telegram. Використайте колокації з завдань 3–5. Не читайте з екрана.") +
      '<label class="row" style="cursor:pointer"><input type="checkbox" class="c6" onchange="document.querySelector(\'.g[data-k=\\\'s6\\\']\').value=this.checked?\'sent\':\'\';if(typeof later===\'function\')later()"> I’ve sent my voice message ✅</label><input type="hidden" class="g" data-k="s6">' +
      '<div style="margin-top:20px">%s</div>' % (SELF % "I can use work collocations to talk about my skills and experience in a job interview."))

RX = [r"complet\w* (?:the |my |all |our )?tasks on time", r"\b(?:meet|meets|met|meeting) (?:the |all |my |our )?deadlines?", r"\bmiss\w* (?:a |the |my |our )?deadlines?", r"well[- ]organi[sz]ed",
      r"express\w* (?:my |his |her |our |your |their )?ideas", r"work\w* with other people", r"work\w* with (?:the )?development teams?", r"provid\w* (?:the )?information",
      r"assess\w* (?:the )?information", r"explor\w* (?:a |the |user )?problems?", r"collect\w* (?:the )?data", r"analy[sz]\w* (?:the )?data", r"interpret\w* (?:the )?results",
      r"compar\w* (?:different |two |the )?(?:options|results)", r"(?:draw\w*|drew|made|mak\w*) conclusions", r"\b(?:make|makes|made|making) (?:a |the |good |bad |quick |fast )*decisions?",
      r"resolv\w* (?:the |a |our |it|problems?)", r"can[- ]do attitude", r"\bput\w* in (?:a lot of |lots of |much )?effort", r"\b(?:get|gets|got|getting) better results",
      r"\bfit\w* in\b", r"\b(?:ok|okay) at\b", r"need\w* to improve", r"\bwork\w* as an? ", r"complet\w* (?:a|an|the|my) (?:[\w#.+]+ )?course", r"(?:ve|have|has) been learning",
      r"skills in ", r"capstone", r"portfolio", r"ready yet", r"fits? (?:me|you) (?:best|well)", r"level of english"]
CN = [c[0] for c in C]
XJS = (CSS + JS.replace("__VI__", json.dumps(VITEMS, ensure_ascii=False))).replace("ACC2", A2).replace("ACC", A1).replace("DARK", DK)
XJS += 'document.head.insertAdjacentHTML("beforeend","<style>table.tb{border-collapse:collapse;margin:10px 0;background:#fff}table.tb th,table.tb td{border:1px solid #d5d6d7;padding:7px 10px;text-align:left;vertical-align:top}table.tb th{background:#e3eefb}.cnt{font-size:14px;color:#475069}.cnt .k{display:inline-block;background:#e7f6ec;color:#23824a;border-radius:10px;padding:1px 8px;margin:2px}</style>");'
XJS += "const RX=%s.map(s=>new RegExp(s,'i')),CN=%s;" % (json.dumps(RX), json.dumps(CN, ensure_ascii=False))
XJS += r"""
function cnt(k,min){const t=document.querySelector(`.g[data-k="${k}"]`),o=document.getElementById("cnt_"+k);if(!t||!o)return;const v=t.value.replace(/[’‘]/g,"'").toLowerCase();const hit=CN.filter((c,i)=>RX[i].test(v));
 o.innerHTML=`<b>${hit.length}</b> / ${min} collocations ${hit.length>=min?"✅":""}<br>`+hit.map(c=>`<span class="k">${c}</span>`).join("");if(k==="a5"){const h=document.querySelector('.g[data-k="a5n"]');if(h&&h.value!=String(hit.length)){h.value=hit.length}}}
function cmp4(i){const m=document.getElementById("m4_"+i);m.style.display="block";const h=document.querySelector(`.g[data-k="c4_${i}"]`);if(h){h.value="1";if(typeof later==="function")later()}}
document.addEventListener("input",e=>{const k=e.target.dataset&&e.target.dataset.k;if(k==="ad1")cnt("ad1",6);if(k==="a5")cnt("a5",8)});
(()=>{const a=window.afterFill;window.afterFill=()=>{a&&a();cnt("ad1",6);cnt("a5",8);document.querySelectorAll('.g[data-k^="c4_"]').forEach(h=>{if(h.value==="1"){const m=document.getElementById("m4_"+h.dataset.k.slice(3));if(m)m.style.display="block"}});
 const h=document.querySelector('.g[data-k="s6"]'),c=document.querySelector(".c6");if(h&&c)c.checked=h.value==="sent"}})();
setTimeout(()=>{cnt("ad1",6);cnt("a5",8)},300);
"""
secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6)]
h = page("8.1", "Homework: Collocations for your job interview", "HOMEWORK", "Hear the lesson’s collocations in a real-style hiring story, catch them as chunks, make them yours and use them in your own interview.",
         "BP A2 8.1 Work experience · Homework", CODE, secs, K, VOC, acc=A1, acc2=A2, dark=DK, grad2=G2,
         footer="The listenings are recorded with synthetic voices; Karen, Tom and Dmytro are invented. ", extra_js=XJS,
         skills={"n1": "listening", "d2": "listening"})
d = os.path.join(ROOT, "all"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "hw.html"), "w").write(h)
a = os.path.join(ROOT, "audio"); os.makedirs(a, exist_ok=True)
for n in (1, 2, 3):
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lessons", "8-1", "audio", "8-1-l%d.mp3" % n)
    if os.path.exists(src) and os.path.abspath(src) != os.path.abspath(os.path.join(a, os.path.basename(src))): shutil.copy(src, a)
print("ok hw", len(h))
