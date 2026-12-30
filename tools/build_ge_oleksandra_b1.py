"""Oleksandra (ge-oleksandra): Business Partner B1 course on her dashboard, set up like Taras's (29.12, Vale: "давай б1 создай як Тарасу").
Usage: python3 build_ge_oleksandra_b1.py BP_TARAS_DIR GE_OLEKSANDRA_DIR
- Copies only the B1 pages that are not personal to Taras (his own mistakes, his background, his dates stay out):
  1.1 flip, lesson, speak, hw, words, extra · 1.2 lesson · 1.3 lesson · glossary.
  Student code swapped to hers; the character "Taras" renamed "Alex"; ".NET engineer" role-play becomes a project manager.
  Browser text-to-speech "Listen to the article" buttons are hidden (Vale's rule: no browser voice for longer audio).
- Dashboard: her own lessons stay as unit 0 (22.12 first meeting, 29.12 lesson); all 8 B1 units follow, as on Taras's dashboard,
  with only the copied pages open; the rest show as closed until Vale opens them.
"""
import sys, os, re, json, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cfg_b1

TARAS, OUT = sys.argv[1], sys.argv[2]
T_CODE, O_CODE = "700fd454c53e57244dd017cc008b8654", "3e061dfcc13d446e1a520aea337670be"
COPY = {"1.1": ["flip", "lesson", "speak", "hw", "words", "extra"], "1.2": ["lesson"], "1.3": ["lesson"]}   # pages copied to her site
OPEN = {"1.1": COPY["1.1"]}   # 29.12 dashboard check: only the next topic is open; 1.2 and 1.3 open when Vale teaches them
HIDE_TTS = '<style>button[onclick^="readArt"]{display:none!important}</style>'

def fix(t):
    t = t.replace(T_CODE, O_CODE)
    t = re.sub(r"\bTaras\b", "Alex", t)
    t = t.replace("a senior .NET engineer", "a senior project manager").replace("senior .NET engineer", "senior project manager")
    t = t.replace(" (or listen with 🔊)", "")
    if "readArt(" in t and HIDE_TTS not in t:
        t = t.replace("</head>", HIDE_TTS + "</head>", 1)
    return t

for n, pages in COPY.items():
    d = n.replace(".", "-")
    src, dst = os.path.join(TARAS, "lessons", d, "all"), os.path.join(OUT, "lessons", d, "all")
    os.makedirs(dst, exist_ok=True)
    for p in pages:
        t = open(os.path.join(src, p + ".html"), encoding="utf-8").read()
        open(os.path.join(dst, p + ".html"), "w", encoding="utf-8").write(fix(t))
    if os.path.isdir(os.path.join(src, "audio")):
        shutil.copytree(os.path.join(src, "audio"), os.path.join(dst, "audio"), dirs_exist_ok=True)
g = open(os.path.join(TARAS, "glossary.html"), encoding="utf-8").read()
open(os.path.join(OUT, "glossary.html"), "w", encoding="utf-8").write(fix(g))

# ---- dashboard ----
ip = os.path.join(OUT, "index.html")
t = open(ip, encoding="utf-8").read()
m = re.search(r'const D=(\{.*?\});\n', t, re.S)
D = json.loads(m.group(1))
mine = {"u": "0", "t": "Our first lessons", "ls": [
    {"n": "0.1", "t": "First meeting · 22 December", "d": "Tell me about yourself · Your English story and goals · feel like · Project management phrases · How to learn words",
     "open": True, "tr": "all", "pages": ["starter-2026-12-22", "feedback-22"], "classic": False},
    {"n": "0.2", "t": "to do or doing? · 29 December", "d": "Gerund and infinitive · Reddit drama · Your homework for 12 January",
     "open": True, "tr": "all", "pages": ["hw-2026-12-29", "reddit-drama", "feedback-29", "lesson-2026-12-29"], "classic": False},
    {"n": "0.3", "t": "Reddit stories · part 2", "d": "Verbs that change their meaning · Group chat · Speaking cards · Homework: how project managers find jobs",
     "open": False, "tr": None, "pages": [], "classic": False}]}
units = [mine]
for u, title, ls in cfg_b1.U:
    rows = []
    for l in ls:
        n, tt, d, tag, status = l[:5]
        pg = OPEN.get(n, [])
        rows.append({"n": n, "t": tt.replace("Business workshop: ", "Workshop: "), "d": d, "open": bool(pg), "tr": "all" if pg else None, "pages": pg, "classic": False})
    units.append({"u": u, "t": title, "ls": rows})
D["units"] = units
D["ext"] = {}
D["extmap"].update({"reddit-drama": "lessons/reddit-drama.html", "reddit-drama-2": "lessons/reddit-drama-2.html", "reddit-homework-pm": "lessons/reddit-homework-pm.html"})
D["extmap"].update({"hw-2026-12-29": "lessons/hw-2026-12-29.html", "feedback-29": "feedback/2026-12-29.html"})
D["nm"].update({"hw-2026-12-29": "Homework for 12 January", "lesson-2026-12-29": "Extra: introducing yourself at work", "hw": "Homework 1.1", "feedback-29": "Feedback 29.12", "reddit-drama": "Reddit drama · part 1", "reddit-drama-2": "Part 2 · Group chat & talk", "reddit-homework-pm": "Homework · PM job stories"})
links = [l for l in D["links"] if l[0] not in ("glossary.html", "vocab.html")]
links = [["vocab.html", "📚", "My vocabulary"], ["glossary.html", "📖", "Glossary"]] + links
G = "https://villevian.github.io/bp-a2plus/grammar/"   # shared grammar hub, the same link Taras has
links = [l for l in links if l[0] != G and l[0] != "lessons/starter-2026-12-22.html" and l[0] != "lessons/hw-2026-12-29.html"]
links = links + [[G, "📐", "Grammar"]]
import side_menu; links = side_menu.clean(links)   # side menu = tools only; homework sits in its lesson (0.2) on the course page (Vale, 30.12)
D["links"] = links
D["plan"].update({"level": "B1 · Business Partner", "days": [2], "time": "11:00", "rhythm": "Tuesdays, 11:00"})
t = t.replace('href="#course">All pages</a>', 'href="#materials">All pages</a>')   # #course is hidden in this template
D["done"] = ["0.1"]
import time; D["build"] = time.strftime("%Y%m%d%H%M")
t = t[:m.start()] + "const D=" + json.dumps(D, ensure_ascii=False) + ";\n" + t[m.end():]
open(ip, "w", encoding="utf-8").write(t)
print("ok", ip)
