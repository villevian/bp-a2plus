"""Adds "↗ open on <name>'s page" to every Teacher's Book script box: a link to the same step of the real lesson page (LESSON_URL#sN).
Usage: python3 tb_links.py TB.html LESSON_URL "Kate" """
import sys
p, url, name = sys.argv[1:4]
s = open(p, encoding="utf-8").read()
js = ('<script id="tblinks">(function(){function go(){document.querySelectorAll(".tbs").forEach(b=>{if(b.querySelector(".tblink"))return;const sec=b.closest("section.sec");const pv=b.previousElementSibling;const id=sec?sec.id:(pv&&pv.matches("section.sec")?pv.id:"s1");'
      'const a=document.createElement("a");a.className="tblink";a.href=%r+"#"+id;a.target="_blank";a.rel="noopener";a.textContent="↗ open this step on %s’s page ("+id.replace("s","step ")+")";'
      'a.style.cssText="margin-left:12px;font-size:13.5px;font-weight:500;color:#c4642a";const h=b.querySelector(".tbh");if(h)h.appendChild(a)})}'
      'addEventListener("load",()=>{setTimeout(go,1200);setTimeout(go,2500)})})();</script>') % (url, name)
i = s.rfind("</body>"); s = s[:i] + js + s[i:]
open(p, "w", encoding="utf-8").write(s); print("ok")
