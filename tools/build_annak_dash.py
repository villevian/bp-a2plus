"""Anna K. (ge-annak): dashboard index.html (same engine as ge-yulia / bp-taras) + prompt.html + README.
python3 build_annak_dash.py TEMPLATE_INDEX.html OUTDIR
TEMPLATE_INDEX.html = ge-yulia/index.html (already has the extmap / done patches)."""
import sys, re, json, html as H
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import feedback_annak as F

tpl, OUT = open(sys.argv[1], encoding="utf-8").read(), sys.argv[2]
m = re.search(r"const D=(\{.*?\});\n", tpl, re.S)
D = json.loads(m.group(1))
units = [{"u": "0", "t": "First lesson", "ls": [
    {"n": "0.1", "t": "First lesson · 22 December", "d": "Your English at work · Collocations: mitigate the risk · a / an · usually vs as usual · Word card prompt",
     "open": True, "tr": "all", "pages": ["hw-2026-12-22", "feedback-22", "practice-collocations", "prompt"], "classic": False}]},
         {"u": "1", "t": "Our course: General + Business English", "ls": [
    {"n": "1A", "t": "Talking to partners: updates and urgent issues", "d": "Coming soon", "open": False, "tr": None, "pages": [], "classic": False},
    {"n": "1B", "t": "Risks, delays and compromises", "d": "Coming soon", "open": False, "tr": None, "pages": [], "classic": False},
    {"n": "1C", "t": "Business trip to Spain: meetings, cafés, small talk", "d": "Coming soon", "open": False, "tr": None, "pages": [], "classic": False}]}]
D.update({"units": units, "student": {"name": "Anna", "code": "f538f9464a6dfca39a8a93d9f7335f33"},
 "links": [["feedback/index.html", "📝", "Lesson feedback"], ["lessons/practice-collocations.html", "💼", "Business collocations"], ["prompt.html", "🤖", "Word card prompt"]],
 "plan": {"start": "2026-12-22", "days": [], "time": None, "tz": "Europe/Kyiv", "rhythm": "we agree on the time in Telegram", "level": "B1+", "goal_text": "Precise, confident English with international partners"},
 "dirs": {}, "keyre": None,
 "nm": {"hw-2026-12-22": "Homework after 22.12", "feedback-22": "Feedback 22.12", "practice-collocations": "Business collocations", "prompt": "Word card prompt"},
 "ext": {"0.1": ""},
 "extmap": {"hw-2026-12-22": "lessons/hw-2026-12-22.html", "feedback-22": "feedback/2026-12-22.html", "practice-collocations": "lessons/practice-collocations.html", "prompt": "prompt.html"},
 "build": "202612232300", "demo": None, "done": ["0.1"]})
D["progress"]["speech"] = []; D["progress"]["tasks"] = []; D["progress"]["vocabStats"] = None
t = tpl[:m.start()] + "const D=" + json.dumps(D, ensure_ascii=False) + ";\n" + tpl[m.end():]
assert "<title>Yulia · My English</title>" in t
t = t.replace("<title>Yulia · My English</title>", "<title>Anna · My English</title>")
assert "Yulia" not in t and "c8b15ac6" not in t, [x for x in ("Yulia", "c8b15ac6") if x in t]
open(OUT + "/index.html", "w", encoding="utf-8").write(t)

CSS = """*{box-sizing:border-box}body{margin:0;background:#f6f7fb;color:#1d2433;font:16px/1.55 Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
.wrap{max-width:880px;margin:0 auto;padding:28px 18px 60px}header{background:linear-gradient(135deg,#eef4ff,#fdf3ff);border:1px solid #e3e8f4;border-radius:22px;padding:26px 24px}
.kick{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#5b6b8c;font-weight:600}h1{font-size:28px;line-height:1.2;margin:6px 0 8px}h2{font-size:20px;margin:0 0 12px}
.lead{font-size:17px;color:#344055;margin:0}.card{background:#fff;border:1px solid #e6e9f1;border-radius:18px;padding:22px;margin-top:16px}
ol li{margin:6px 0}pre.pr{white-space:pre-wrap;background:#f7f9fd;border:1px solid #e6e9f1;border-radius:12px;padding:14px;font:14px/1.55 inherit;font-family:inherit;margin:10px 0}
.cp{border:0;background:#4a78e0;color:#fff;font-weight:700;border-radius:10px;padding:11px 16px;min-height:44px;cursor:pointer}.cp+a{margin-left:12px;color:#4a78e0;font-weight:600}
.ex{background:#f4f0ff;border-radius:12px;padding:12px 14px;font-size:15px}.ex b{color:#4a2fa0}
nav.top{display:flex;justify-content:space-between;margin:0 0 12px}nav.top a{color:#4a78e0;font-weight:700;text-decoration:none;padding:10px 4px;min-height:44px}
footer{text-align:center;color:#8a93a8;font-size:13px;margin-top:34px}"""
EX = """<div class="ex"><b>Example: mitigate the risk.</b> In the card you will see: how to read it /ˈmɪtɪɡeɪt/, that it is formal business English,
collocations (<i>mitigate the risk of delays, mitigate the impact of something, mitigate damage</i>), that <i>mitigate</i> is not the same as <i>reduce</i>
(mitigate = to soften the effect, «підстелити подушку»), examples for a partner call and a coaching session, and the typical mistake <s>mitigate against the risk</s>.
What you write in your notes: <b>mitigate the impact of something</b>, with <i>of</i>, as one chunk.</div>"""
page = ("<!DOCTYPE html><html lang=\"en\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"><title>Word card prompt · Anna</title>"
        "<meta name=\"claude:search\" content=\"A page with a ChatGPT or Claude prompt that makes a full English word card (IPA, translation, collocations, prepositions, word family, examples) for a team lead and coach, with step-by-step instructions and an example.\">"
        "<style>%s</style></head><body><div class=\"wrap\"><nav class=\"top\"><a href=\"index.html\">🏠 My dashboard</a><a href=\"feedback/2026-12-22.html\">📝 Feedback 22.12</a></nav>"
        "<header><div class=\"kick\">Your vocabulary tool</div><h1>Word card prompt</h1><p class=\"lead\">When you meet a new word or phrase at work, in a call or in a text, ask ChatGPT or Claude for a full word card. The prompt already knows who you are: a team lead who talks to partners and a business coach. So the examples will be about your work.</p></header>"
        "<div class=\"card\"><h2>How to work with it</h2>%s%s</div>"
        "<div class=\"card\"><h2>The prompt</h2><p style=\"margin:0\">Copy it and replace <b>[WORD]</b> with your word or phrase.</p><pre class=\"pr\">%s</pre><button class=\"cp\" onclick=\"cpy(this)\">Copy prompt</button><a href=\"feedback/word-card-prompt.md\" download>Download .md</a></div>"
        "<footer>Valentyna Hordiienko · Middle Learning Architect</footer></div>"
        "<script>function cpy(b){const t=document.querySelector('pre').innerText;navigator.clipboard.writeText(t).then(()=>{b.textContent='Copied ✓';setTimeout(()=>b.textContent='Copy prompt',1500)}).catch(()=>{})}</script></body></html>") % (CSS, F.HOWTO, EX, H.escape(F.PROMPT))
open(OUT + "/prompt.html", "w", encoding="utf-8").write(page)
open(OUT + "/README.md", "w").write("# Anna K. — General + Business English B1+\n\nPersonal cabinet: lessons, homework, lesson feedback, business collocations practice and the word card prompt.\n"
    "Progress syncs to Supabase (project \"Business Partner\"), student slug `annak`.\nBuilders: villevian/bp-a2plus tools/feedback_annak.py, build_annak_hw.py, build_annak_dash.py.\n\nValentyna Hordiienko · Middle Learning Architect\n")
print("ok")
