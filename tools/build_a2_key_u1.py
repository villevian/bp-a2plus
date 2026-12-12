from playwright.sync_api import sync_playwright
import html
JS = r"""()=>{
 document.querySelectorAll('.g[data-k]').forEach(el=>{const k=el.dataset.k;if(!(k in KEY))return;const s=document.createElement('span');s.className='ans';s.textContent=KEY[k].join(' / ');el.replaceWith(s)});
 document.querySelectorAll('.fb,.tctl,.ctl,button,.nextb,.vk-plus,.vk-fab,script,details summary').forEach(e=>e.remove());
 document.querySelectorAll('details').forEach(d=>d.open=true);
 return [...document.querySelectorAll('main section, section.sec, section')].filter(s=>s.id&&/^s\d+$/.test(s.id)).map(s=>s.innerHTML)}"""
out={}
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page()
    for name in ["test","urev"]:
        pg.goto(f"file:///home/claude/bp-a2/lessons/1-5/all/{name}.html"); pg.wait_for_timeout(700)
        out[name]=pg.evaluate(JS)
    b.close()
CSS="""body{margin:0;background:#f6f8fc;color:#1d2433;font:16px/1.6 Inter,system-ui,sans-serif}.wrap{max-width:900px;margin:0 auto;padding:24px 18px 60px}
h1{margin:0 0 4px}h2{margin:30px 0 8px;color:#2a5fb0;border-bottom:2px solid #e3eefb;padding-bottom:4px}.task{background:#fff;border:1px solid #e3e6ec;border-radius:14px;padding:14px 18px;margin:12px 0}
.ans{background:#e8f7ee;color:#156c3b;font-weight:700;border-radius:6px;padding:1px 7px;margin:0 2px}.ua{display:block;color:#777;font-size:14px}.hint{color:#777;font-size:14px}.bsec{font-weight:700;color:#888;margin-bottom:4px}.ins b.x{color:#2a5fb0;margin-right:6px}
.card{border:1px solid #e3e6ec;border-radius:10px;padding:10px 14px;margin:8px 0;background:#fcfdff}.row{margin:6px 0}table{border-collapse:collapse}td,th{border:1px solid #ddd;padding:4px 8px}textarea,input{display:none}
.mark{background:#fff7e0;border:1.5px dashed #f2b631;border-radius:10px;padding:10px 14px;margin:10px 0}.nav a{margin-right:14px;color:#2a5fb0;font-weight:600}footer{text-align:center;color:#888;font-size:13px;margin-top:30px}"""
RUB_W='<div class="mark"><b>✍️ Оцінювання письма (10):</b> зміст — усі 5 пунктів (ім’я+робота, команда, 2 звичні справи, що робить цього тижня, питання до команди) — 4 · Present Simple / Continuous і -s — 3 · слова Unit 1 — 2 · обсяг 40–60 слів і структура — 1.<br><b>Зразок:</b> <i>Hi everyone! 👋 I’m Maryna. I’m a project manager and I work in the web team. I usually plan meetings and track tasks in Jira. I often talk to clients. This week I’m preparing a presentation for a new client. Who manages the design team? Nice to meet you all!</i></div>'
RUB_S='<div class="mark"><b>🎙 Оцінювання голосового (10):</b> зміст (про себе, звичний день, цей тиждень, команда, домовленість) — 4 · граматика (-s, I’m, Continuous) — 3 · фрази Unit 1 — 2 · плавність (без довгих пауз, не читає) — 1.</div>'
def block(title, secs, extra=""):
    return '<h2>%s</h2>%s%s' % (title, "".join('<div class="task">%s</div>' % s for s in secs), extra)
body=('<div class="wrap"><div class="nav"><a href="index.html">← Teacher’s Book A2</a><a href="1-5b.html">1.5 сценарій уроку</a></div>'
      '<h1>Unit 1 — відповіді: тест і ревью</h1><p class="hint">Тільки для вчительки. Студентка бачить сторінки без відповідей: '
      '<a href="../lessons/1-5/all/test.html">тест</a> · <a href="../lessons/1-5/all/urev.html">ревью</a>. Через «/» — усі варіанти, які система зараховує.</p>'
      + block("📝 Unit 1 Test (58 балів)", out["test"], RUB_W+RUB_S) + block("🔁 Unit 1 Review (на уроці)", out["urev"]) +
      '<footer>Valentyna Hordiienko · Middle Learning Architect</footer></div>')
open("/home/claude/bp-a2/teacher/unit-1-key.html","w").write('<!DOCTYPE html><html lang="uk"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Unit 1 — відповіді</title><style>%s</style></head><body>%s</body></html>' % (CSS, body))
print(len(out["test"]), len(out["urev"]))
