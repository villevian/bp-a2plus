"""Side menu of a student dashboard: tools only, never single lessons (Vale, 30.12.2026).

Lessons, homework, PDFs and lesson feedback belong on the main course page (My materials / My course),
inside the unit they belong to (cfg EXTRA_UNITS for lessons outside the coursebook units).
The side menu keeps only the student's tools: vocabulary, word trainer, glossary, the feedback calendar,
the shared grammar hub and a link to the main coursebook (e.g. Outcomes B2 course-book).

Usage:
  import side_menu; links = side_menu.clean(links)          # in any dashboard builder
  python3 side_menu.py path/to/index.html [...]              # clean D.links of a built dashboard in place
"""
import json, re, sys

TOOLS = {"vocab.html", "trainer.html", "glossary.html", "feedback/index.html",
         "https://villevian.github.io/bp-a2plus/grammar/"}


def is_tool(url):
    return url in TOOLS or "course-book" in url


def clean(links):
    return [list(l) for l in links if is_tool(l[0])]


def clean_file(p):
    t = open(p, encoding="utf-8").read()
    m = re.search(r"const D=(\{.*?\});\n", t, re.S)
    D = json.loads(m.group(1))
    old = D.get("links", [])
    new = clean(old)
    if new == old:
        return []
    D["links"] = new
    t = t[:m.start()] + "const D=" + json.dumps(D, ensure_ascii=False) + ";\n" + t[m.end():]
    open(p, "w", encoding="utf-8").write(t)
    return [l for l in old if not is_tool(l[0])]


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(p, "removed:", clean_file(p))
