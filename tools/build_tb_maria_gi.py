# -*- coding: utf-8 -*-
"""Teacher's Book for Maria · Gerund vs Infinitive (ge-maria lessons/gerund-infinitive.html).
Usage: python3 build_tb_maria_gi.py DATA.json OUT.html   (DATA from tools/dump_maria.js)"""
import sys, json, re, html
D = json.load(open(sys.argv[1], encoding="utf-8"))
LAB = {"to": "+ to do", "ing": "+ doing", "bare": "+ do (no to)"}
def filled(text):
    t = re.sub(r"\*\*([^*]+)\*\*", r"<b class='trg'>\1</b>", text)
    def g(m):
        base, ing, ans, trig = m.group(1).split("|")
        w = "to " + base if ans == "to" else (ing if ans == "ing" else base)
        return "<span class='ok'>%s</span>" % w
    return re.sub(r"\{([^}]+)\}", g, t)
def keylist(text):
    out = []
    for m in re.finditer(r"\{([^}]+)\}", text):
        base, ing, ans, trig = m.group(1).split("|")
        w = "to " + base if ans == "to" else (ing if ans == "ing" else base)
        out.append("%s → %s" % (trig, w))
    return " · ".join("%d %s" % (i + 1, x) for i, x in enumerate(out))
def post(p, n=""):
    return ("<div class='card post'><div class='meta'><b>r/%s</b> · Posted by u/%s · ⬆ %s</div><h3>%s%s</h3><div class='body'>%s</div>"
            "<div class='cm'><b>u/%s</b> · Top comment: %s</div></div>") % (p["sub"], p["user"], p["ups"], n, html.escape(p["title"]), filled(p["text"]), p["top"]["u"], p["top"]["t"])
def S(title, lines):
    rows = []
    for l in lines:
        who, _, t = l.partition(": ")
        cls = {"You": "you", "Answers": "ans", "Note": "note"}.get(who, "st")
        rows.append("<div class='tl %s'><span class='w'>%s</span> %s</div>" % (cls, "✏️" if cls == "note" else who, t))
    return "<div class='tbs'><div class='tbh'>🎙 %s</div>%s</div>" % (title, "".join(rows))
TO, ING, BARE = D["TO"], D["ING"], D["BARE"]
cheat = ("<div class='card'><h3>📌 Cheat sheet (what Maria sees in the «Шпаргалка» tab)</h3><div class='cols'>"
         "<div class='col to'><h4>to + V (to do)</h4>%s</div><div class='col ing'><h4>V-ing (doing)</h4>%s</div><div class='col bare'><h4>V without to (do)</h4>%s</div></div>"
         "<p><b>⚠️ Traps:</b> like / love / prefer + doing, but would like / would love / would prefer + to do · stop doing = stop an activity · stop to do = stop in order to do something · make / let / help + somebody + verb without to: <i>I will make you cry</i></p></div>") % (
    " ".join("<span class='chip'>%s</span>" % v for v in TO), " ".join("<span class='chip'>%s</span>" % v for v in ING), " ".join("<span class='chip'>%s + smb</span>" % v for v in BARE))
own = post(D["OWN"])
cm = "".join("<div class='cmt %s'><span class='av'>%s</span> <b>u/%s</b>: %s <span class='res'>%s %s</span></div>" % (
    "good" if c["ok"] else "badc", c["a"], c["u"], html.escape(c["t"]), "✅ correct" if c["ok"] else "❌ mistake →", c["fix"]) for c in D["COMMENTS"])
posts = "".join(post(p, "Post %d · " % (i + 1)) for i, p in enumerate(D["POSTS"]))
speak = ("<div class='card'><h3>🗣️ Speaking cards (tab «Урок 8 грудня», under her post)</h3><ol>"
         "<li><b>Your puppy.</b> What did you decide? What do you hope to see at the breeder’s? When is the puppy due?</li>"
         "<li><b>The train.</b> Your train arrives at six and you have two heavy bags. Ask a friend with a car for help and say exactly where to meet.</li>"
         "<li><b>Advice.</b> A new student is worried about an exam. Give her one piece of advice.</li>"
         "<li><b>Italian.</b> What are you going to do this winter? Why do you want to learn Italian?</li></ol></div>")
body = "".join([
 S("⏱ Timing plan · 60 min", [
  "Note: 0–5 Opening · 5–12 Cheat sheet · 12–25 Her post from 8 December · 25–37 Speaking cards · 37–45 Quick sort ✂ · 45–55 Reddit dramas (post 2 ✂) · 55–60 Wrap-up.",
  "Note: Checkpoints: start her post by minute 12, the speaking cards by 25, Reddit by 45.",
  "Note: Running late? Cut the ✂ steps first: the quick sort (8 min, goes to homework) and Reddit post 2 (5 min). Keep the speaking cards."]),
 S("Opening · 0–5 min", [
  "You: Hi Maria! How are you? How was your week?",
  "Maria: (answers. Note one or two mistakes.)",
  "You: How is the puppy news? Do you know when you can take the puppy home?",
  "Maria: (answers)",
  "You: Great. Today we practise one thing that makes your English sound natural: which verb comes after another verb. For example: I decided <b>to get</b> a puppy, but I enjoy <b>learning</b> languages. We start with your own sentences from our last lesson, then we speak, and at the end we read some funny Reddit posts.",
  "Note: Maria speaks at about A2. Keep your English slow and simple. The 60-verb list is a reference, not something to learn today."]),
 cheat,
 S("Cheat sheet · 5–12 min", [
  "You: Open the tab «Шпаргалка». There are three groups. Group one: verb + to do. For example: I want to learn Italian. Group two: verb + doing. For example: I enjoy learning languages. Group three: make, let, help + somebody + verb without to. For example: My teacher made me repeat it.",
  "You: Let's check. «I want…» – to learn or learning?",
  "Maria: (to learn)",
  "You: «I enjoy…» – to cook or cooking?",
  "Maria: (cooking)",
  "You: «My mum made me…» – to eat or eat?",
  "Maria: (eat)",
  "You: Now the traps. «I like swimming», but «I would like to swim». Why?",
  "Maria: (with would → to do)",
  "You: Exactly. And «stop smoking» means you don't smoke any more. «Stop to smoke» means you stop walking, for example, because you want to smoke.",
  "Answers: want, decide, hope, plan, offer, need, ask somebody → to do · enjoy, suggest, mind, finish, can't stand → doing · make / let / help somebody → do (no to) · would like / would love / would prefer → to do",
  "You: Good. Now your own story from last time. Open the tab «Урок 8 грудня»."]),
 own,
 S("Your post from 8 December · 12–25 min", [
  "You: This is your story from our last lesson: the puppy, the Italian course and the train. In each gap, choose the right form. The yellow word tells you which rule to use.",
  "Maria: (chooses, gap by gap. Let her say each sentence aloud.)",
  "You: (if she is wrong, point at the verb in bold) Look at «decided». Which group is it in?",
  "Maria: (to do: decided to get)",
  "Answers: " + keylist(D["OWN"]["text"]),
  "Note: Most likely problems: «made me repeat» (no to), «suggested breathing» (-ing), «helps you calm down» (no to), «Would I like to have…» (would like → to).",
  "You: Click «Перевірити». How many did you get?",
  "Maria: (… / 12)",
  "You: Now read the whole post aloud once. Good. Now let's talk about these things."]),
 speak,
 S("Speaking cards · 25–37 min", [
  "You: Look at the four cards under your post. Answer each one with three or four sentences. Try to use the verbs from the post: decide to, hope to, plan to, want to, need to, ask somebody to, suggest + -ing, help somebody do.",
  "You: Card 1. Tell me about your puppy. What did you decide?",
  "Maria: (We decided to get a toy poodle. We hope to see the puppies soon. They are due in February. We plan to take our puppy home in March.)",
  "You: Card 2. I'm your friend with a car. Your train arrives at six and you have two heavy bags. Call me.",
  "Maria: (Hi! Could you give me a lift? My train arrives at six and I have two heavy bags. Could you pick me up from the station? Let's meet at the main entrance.)",
  "You: (as the friend) Sure! Which exit? What time exactly?",
  "You: Card 3. I'm a new student. I'm really worried about my exam. What do you say?",
  "Maria: (Don't worry. You need to stay calm. I suggest breathing slowly. It will help you calm down.)",
  "You: Card 4. What are you going to do this winter?",
  "Maria: (I'm going to take an Italian course. I want to learn Italian because I enjoy learning languages.)",
  "Note: Correct after each card, not during. Write down 2–3 mistakes for feedback. Main targets: «going to + verb», «decide to», «suggest + -ing».",
  "You: Very good. Now a quick game. Open the tab «Швидке сортування»."]),
 "<div class='card'><h3>⚡ Quick sort (tab «Швидке сортування»)</h3><p>The page shows one verb at a time; Maria taps <b>to do</b>, <b>doing</b> or <b>do (without to)</b>. Full key:</p>"
 "<p><b class='lab to'>to do</b> %s</p><p><b class='lab ing'>doing</b> %s</p><p><b class='lab bare'>do (no to)</b> %s + smb</p></div>" % (", ".join(TO), ", ".join(ING), ", ".join(BARE)),
 S("Quick sort · 37–45 min · ✂ cut if short → homework", [
  "You: The page shows a verb. You tap «to do», «doing» or «do without to». Say a short sentence with each verb before you tap. For example: «decide – I decided to go».",
  "Maria: (taps and says a sentence)",
  "Note: Do about 20 verbs, not all 60. If she gets one wrong, it comes back at the end. Stop after 8 minutes, the rest is homework.",
  "Note: like, love, hate, prefer, start, continue can take both forms; the page teaches the -ing form for them.",
  "You: Great. Now the funny part: Reddit drama. Open the tab «Reddit-драми»."]),
 S("Reddit dramas · 45–55 min", [
  "You: These are funny posts from Reddit about relationships. Let's do the first one together. Read it aloud, and choose the form in each gap.",
  "Maria: (reads and chooses)",
  "You: (after the post) What do you think? Is she right? What would you do?",
  "Maria: (gives her opinion)",
  "Note: Do posts 1 and 2 in class. Posts 3–8 and the comments are homework. All answers are below.",
  "You: Now one comment game, tab «Коментарі». Is the comment correct or is there a mistake? Let's do five together.",
  "Maria: (decides: correct or mistake, and corrects it)"]),
 "<h3 class='sh'>🔥 Reddit posts · all answers filled in</h3>" + posts,
 "<h3 class='sh'>💬 Comments · correct or mistake?</h3><div class='card'>%s</div>" % cm,
 S("Wrap-up and goodbye · 55–60 min", [
  "You: Well done today, Maria! Tell me three verbs + to do and three verbs + doing.",
  "Maria: (e.g. decide to, want to, hope to · enjoy doing, suggest doing, can't stand doing)",
  "You: Great. One thing you did really well today was … . One thing to practise is … .",
  "You: For homework: finish the Reddit posts and the comments on the page, and do the quick sort to the end. Then press «Надіслати вчителю».",
  "You: Any questions?",
  "Maria: (answers)",
  "You: Thank you, Maria. Have a lovely day, and good luck with the puppy! Bye!"]),
])
CSS = """*{box-sizing:border-box}body{margin:0;font-family:"Fira Sans",system-ui,sans-serif;color:#1c1c1c;background:#f6f7f8;font-size:16.5px;line-height:1.55}
header{background:#fff;border-bottom:3px solid #ff4500;padding:10px 20px;display:flex;align-items:center;gap:14px}header h1{margin:0;font-size:22px;font-weight:600}header .tag{margin-left:auto;background:#f2b631;font-weight:600;font-size:12px;padding:5px 10px;border-radius:4px}
.wrap{max-width:900px;margin:0 auto;padding:14px 18px 50px}.card{background:#fff;border:1px solid #e1e3e6;border-radius:10px;padding:12px 18px;margin:12px 0}.card h3{margin:0 0 8px;font-size:18px}
.meta{font-size:13.5px;color:#7c7f84}.post h3{font-size:18.5px;margin:4px 0 8px}.body{line-height:1.9}.trg{background:#fff3b0;padding:0 3px;border-radius:3px}
.ok{background:#e3f5e9;border:1.5px solid #2e9b5a;color:#1e5c36;font-weight:600;border-radius:5px;padding:1px 6px}.cm{margin-top:8px;background:#f6f7f8;border-radius:6px;padding:6px 10px;font-size:15px}
.cols{display:flex;gap:10px;flex-wrap:wrap}.col{flex:1;min-width:230px;border-radius:8px;padding:8px}.col h4{margin:0 0 6px}.col.to{background:#eef4ff}.col.ing{background:#fff1e8}.col.bare{background:#f1efff}.chip{display:inline-block;background:#fff;border:1px solid #ddd;border-radius:12px;padding:1px 8px;margin:2px;font-size:14px}
.lab{display:inline-block;border-radius:4px;padding:0 8px;margin-right:6px}.lab.to{background:#eef4ff}.lab.ing{background:#fff1e8}.lab.bare{background:#f1efff}
.cmt{padding:6px 0;border-top:1px solid #eee;font-size:15.5px}.cmt .res{display:block;margin-left:30px;font-size:14.5px}.cmt.good .res{color:#1e7a45}.cmt.badc .res{color:#b03a2e}
.tbs{border:2px solid #3a7bd5;border-radius:10px;background:#f7faff;padding:10px 16px;margin:16px 0}.tbh{font-weight:600;color:#2b5fb0;margin-bottom:6px}.tl{margin:6px 0}.tl .w{display:inline-block;min-width:70px;font-weight:600;font-size:13.5px}
.tl.you .w{color:#3a7bd5}.tl.st{color:#5f6062}.tl.st .w{color:#c4642a}.tl.ans{background:#eaf6ee;border-left:4px solid #2e9b5a;padding:4px 10px;border-radius:4px;color:#1e5c36;font-weight:500}.tl.ans .w{color:#2e9b5a}.tl.note{font-size:15px;color:#8a4a10}
h3.sh{margin:22px 0 4px}"""
page = ("<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><meta name='robots' content='noindex'>"
        "<title>Teacher’s Book · Maria · Gerund vs Infinitive</title><style>%s</style></head><body><header><h1>Maria · Gerund vs Infinitive · Teacher’s Book</h1><div class='tag'>TEACHER</div></header>"
        "<div class='wrap'><p><a href='gerund-infinitive.html'>← Maria’s page</a> · All answers are filled in (green). Blue boxes = your script, in lesson order. 60 minutes.</p>%s</div></body></html>") % (CSS, body)
open(sys.argv[2], "w", encoding="utf-8").write(page)
print("ok")
