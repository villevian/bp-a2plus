"""B1 1.3 Building rapport · Lesson (Taras, 07.12). Usage: build_b1_1-3.py OUTDIR CODE
Book order kept: 1 lead-in → 2 video 1.3.1 → 3 Option A/B → 4 functional language → 5 task. + Warm-up: his interview story (pending from 03.12)."""
import sys, os, json, random
from bp_page import fb, inp, ta, ctl, tagged

OUTDIR = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
os.makedirs(OUTDIR, exist_ok=True)
K, WHY = {}, {}
R = random.Random(131)
L = "abcdefgh"
def X(n, l=""): return '<b class="x">%s</b><b>%s</b> ' % (n, l)
def yt(i):
    return ('<div style="width:100%%;max-width:600px;aspect-ratio:16/9;margin:8px 0"><iframe src="https://www.youtube-nocookie.com/embed/%s?rel=0&cc_load_policy=1" '
            'style="width:100%%;height:100%%;border:0;border-radius:12px" allow="encrypted-media; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>'
            '<div class="hint"><a href="https://www.youtube.com/watch?v=%s" target="_blank">Open on YouTube</a> · subtitles: CC</div>') % (i, i)
AIM = ('<div class="card" style="background:linear-gradient(135deg,#eef4ff,#fdf3ff);border:0;margin-bottom:16px">'
       '<div style="font-size:12px;font-weight:700;letter-spacing:.06em;color:#5b6b8c">TODAY</div>'
       '<div style="font-size:18px;font-weight:700;margin-top:4px">In 1.2 you learned to <i>prove</i> your skills with stories. Today: the first minutes with a new team. How to connect with people – and sound confident, not arrogant.</div></div>')

s0 = (AIM + '<p class="ins">' + X("W", "") + '<b>Your interview story.</b> Tell one story from your story bank in <b>2 minutes</b>. No notes.</p>'
      '<div class="card" style="background:#fbfbfd"><b>4 steps</b><ol style="margin:6px 0 0;padding-left:20px;line-height:1.8">'
      '<li>What was at stake?</li><li>What did <b>I</b> decide, and why?</li><li>What happened? (+ a number)</li><li>What did I learn?</li></ol></div>'
      '<div class="card" style="background:#eef7ff;border-left:4px solid #2a9df4">✅ Past tense · <b>I</b>, not <i>we</i> · every sentence has a verb</div>')

s1 = ('<p class="ins">' + X(1, "A") + 'Read the definition. How can you build rapport with someone you meet for the first time?</p>'
      '<div class="card" style="background:#fbfbfd"><b>Building rapport</b> is about developing a shared understanding with another person or group of people that makes communication easier.</div>' +
      ta("l1a", "I think you can …", 60) +
      '<p class="ins" style="margin-top:20px">' + X(1, "B") + 'Think of two <b>spoken</b> and two <b>non-verbal</b> (body language) ways to build rapport with new colleagues. What changes on a <b>video call</b>?</p>' +
      ta("l1b", "Spoken: … · Non-verbal: … · On a video call: …", 70))

s2 = ('<p class="ins">' + X(2, "") + 'Watch the video again (<b>1.3.1 Introductions</b>). Answer the questions.</p>' + yt("yaHvCZHo-Iw") +
      '<div class="row">a) What is Jessica looking for in an employee?</div>' + ta("l2_1", "She is looking for …", 40) +
      '<div class="row">b) What do we learn about Alex?</div>' + ta("l2_2", "Alex …", 40) +
      '<div class="row">c) What does Alex do to try to build rapport with Beata?</div>' + ta("l2_3", "He …", 40))

s3 = ('<p class="ins">' + X(3, "A") + 'Option A: Beata tries to build rapport by <b>listening</b> to her new colleagues. Option B: Beata tries to build rapport by <b>showing her knowledge</b> of the product and the company. Which approach is better? Why?</p>' +
      ta("l3a", "I think Option … is better because …", 60) +
      '<p class="ins" style="margin-top:20px">' + X(3, "B") + 'Watch <b>1.3.2</b> (Option A, then Option B). For each option: how does Beata try to build rapport with Alex and Jessica? Is it successful?</p>' + yt("YsZWUt4CO60") +
      ta("l3b", "Option A: Beata … It works because … · Option B: …", 80) +
      '<p class="ins" style="margin-top:20px">' + X(3, "C") + 'You were a team lead. Which new people made a good first impression on you? Why?</p>' + ta("l3c", "One developer …", 60))

FL = [("Background", ["How long have you been working here?", "What did you do before you joined?", "Where are you based?", "What are you working on at the moment?"]),
      ("Showing interest", ["Really? What was that like?", "That sounds interesting. How did you get into that?", "Oh, I know what you mean.", "Same here! / Me too!"]),
      ("Common ground", ["Oh, you lived in Tokyo? I’ve always wanted to go there.", "We have something in common – I also…", "Have you ever been to…?"]),
      ("Closing", ["It was great talking to you.", "Let’s catch up after the stand-up.", "See you at the retro!"])]
G4 = [("How long have you ___ working here?", ["been"], "Present perfect continuous: have + <b>been</b> + -ing."),
      ("What did you do before you ___ the company?", ["joined"], "join a company = прийти в компанію; past → joined."),
      ("That sounds interesting. How did you get ___ data science?", ["into"], "<b>get into</b> something = почати займатися."),
      ("Really? What ___ it like?", ["was"], "Past experience → <b>What was it like?</b>"),
      ("It was great ___ to you.", ["talking"], "great + <b>-ing</b>: It was great talking to you."),
      ("Let’s catch ___ next week.", ["up"], "<b>catch up</b> = поговорити, обмінятися новинами.")]
R.shuffle(G4)
g4 = ""
for i, (t, a, w) in enumerate(G4):
    k = "g4_%d" % (i + 1); K[k] = a; WHY[k] = w
    g4 += '<div class="row">%s) %s%s</div>' % (L[i], t.replace("___", inp(k, 110, "…")), fb(k))
s4 = ('<p class="ins">' + X(4, "A") + '<b>Questions to build rapport.</b> Read the phrases. Which did Beata or Alex use?</p>' +
      '<div class="card" style="background:#fbfbfd">' + "".join('<p style="margin:6px 0"><b>%s</b><br>%s</p>' % (h, " · ".join("<i>%s</i>" % p for p in ps)) for h, ps in FL) + '</div>' +
      '<p class="ins" style="margin-top:20px">' + X(4, "B") + 'Complete the questions.</p>' + g4 + ctl("g4") +
      '<p class="ins" style="margin-top:20px">' + X(4, "C") + 'Make these questions <b>open</b>, so the person can tell you more.</p>'
      '<div class="row">a) Do you like your job? → </div>' + ta("l4c_1", "What do you like about …?", 40) +
      '<div class="row">b) Was the move to Kyiv difficult? → </div>' + ta("l4c_2", "How …?", 40) +
      '<div class="row">c) Is the project interesting? → </div>' + ta("l4c_3", "What …?", 40))

s5 = ('<p class="ins">' + X(5, "A") + '<b>Task: build rapport in a short conversation.</b> Role-play. Use questions from 4A, listen, ask follow-up questions, find common ground.</p>'
      '<div class="card" style="background:#fbfbfd"><b>Situation 1 · First video call.</b> You have just joined a US product company as a senior .NET engineer. Your onboarding buddy calls you for 5 minutes before the stand-up. Get to know each other.</div>'
      '<div class="card" style="background:#fbfbfd"><b>Situation 2 · Tech meetup.</b> During the coffee break you meet a CTO from a company you’d like to work for. Start the conversation and keep it going for 3 minutes. Don’t ask for a job!</div>'
      '<div class="card" style="background:#fbfbfd"><b>Situation 3 · Your new team.</b> Now you are the team lead. A new junior developer joins. Make them feel welcome.</div>' +
      '<p class="ins" style="margin-top:20px">' + X(5, "B") + 'After each role-play: what worked? What would you do differently?</p>' + ta("l5b", "It worked when I … Next time I’ll …", 60) +
      '<details class="card" style="margin-top:20px;border-style:dashed"><summary style="cursor:pointer;font-weight:700">★ Extra · “Tell us a bit about yourself”</summary>'
      '<p class="hint">First day. The CTO says: <i>“Welcome! Tell us a bit about yourself.”</i> 30 seconds: confident, not arrogant, finish with a question.</p>' + ta("l5x", "Thanks, it’s great to be here. I’m …", 70) + '</details>')

VP = [("Alex: “I ___ you lived in Tokyo.”", ["hear", "heard"], "<b>I hear / I heard (that)…</b> = мені казали — м’який початок розмови."),
      ("Alex: “Oh, really? ___ in Tokyo?”", ["whereabouts", "where"], "<b>Whereabouts?</b> = А де саме? — уточнююче питання."),
      ("Alex: “How long ___ you in Japan?”", ["were"], "Finished past → <b>How long were you…?</b>"),
      ("Jessica: “Please, ___ me Jessica.”", ["call"], "<b>Call me…</b> = перехід на ім’я. Після цього — тільки ім’я!"),
      ("Jessica: “You must have ___ a lot at MediLink.”", ["learned", "learnt"], "<b>must have + V3</b> = напевно (про минуле)."),
      ("Beata: “I’m ___ to learn even more here.”", ["eager"], "<b>eager to learn</b> = дуже хочу вчитися — впевнено, але не зарозуміло."),
      ("Jessica: “Let’s meet in a couple of weeks to catch ___.”", ["up"], "<b>catch up</b> = поговорити, як справи."),
      ("Daniel: “Don’t worry, he’s just a bit of a ___.”", ["joker"], "<b>a bit of a joker</b> = жартівник.")]
R.shuffle(VP)
vp = ""
for i, (t, a, w) in enumerate(VP):
    k = "vp_%d" % (i + 1); K[k] = a; WHY[k] = w
    vp += '<div class="row">%s) %s%s</div>' % (L[i], t.replace("___", inp(k, 120, "…")), fb(k))
s4b = ('<p class="ins">' + X(4, "D") + '<b>Phrases from the video.</b> Complete what the people say in Option A. Then say each phrase aloud.</p>' + vp + ctl("vp") +
       '<p class="ins" style="margin-top:20px">' + X(4, "E") + '<b>Use them.</b> Act out Option A with your teacher: you are Beata, your teacher is Alex, then Jessica. Use at least 5 phrases from 4D. Then change: you are Alex and ask about your teacher’s life.</p>'
       '<div class="card" style="background:#fbfbfd">Your phrases: <i>I hear you… · Whereabouts? · How long were you…? · What was it like? · Please call me… · I’m eager to learn… · Let’s catch up…</i></div>' +
       '<p class="ins" style="margin-top:20px">' + X(4, "F") + 'Now with <b>your</b> real life. Your teacher says one fact about herself. Answer with a phrase from 4D + a follow-up question.</p>'
       '<div class="card" style="background:#fbfbfd">e.g. Teacher: “I lived in Italy for 4 years.” → You: “Oh, really? Whereabouts? … What was it like?”</div>' + ta("vp_own", "Oh, really? Whereabouts? …", 50))

VOC = [("Building rapport", ["build rapport", "a first impression", "common ground", "a follow-up question", "an open question", "get along with", "catch up", "get into something", "come across as", "eager to learn"]),
       ("Confident or arrogant", [("confident", "впевнений"), ("arrogant", "зарозумілий"), ("overconfident", "надто самовпевнений"), ("a bit of a joker", "жартівник")])]
SK = {"g4": "grammar:Questions", "vp": "vocabulary"}
html = tagged(SK)("1.3", "Building rapport", "LESSON", "Learners can ask questions to build rapport with new colleagues and make a good first impression.",
                  "BP B1 1.3 Building rapport · Lesson", CODE,
                  [("Warm-up", s0), ("1", s1), ("2", s2), ("3", s3), ("4", s4), ("4 Video phrases", s4b), ("5", s5)], K, VOC)
html = html.replace("</body>", "<script>window.WHY=%s</script></body>" % json.dumps(WHY, ensure_ascii=False), 1)
open(os.path.join(OUTDIR, "lesson.html"), "w").write(html)
print("ok", OUTDIR)
