"""Word trainer (trainer.html): a personal list with spaced repetition (1-3-7-14-30 days), next to My vocabulary.
Words ticked or added in vocab.html are picked up automatically. Progress and the student's own sentences are saved
with save_hw under "BP <LEVEL> Word trainer", so the teacher reads the sentences in the admin.
Usage: python3 build_word_trainer.py OUT.html trainer_b1 B1 cfg_taras     (cfg: TRAINER = {"start": [ids], "dates": {"2.1": "2026-12-24"}})
"""
import sys, json, os, importlib
OUT, MOD, LEVEL, CFG = sys.argv[1:5]
C = importlib.import_module(CFG)
T = getattr(C, "TRAINER", {})
s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "word_trainer.html"), encoding="utf-8").read()
J = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/")
for k, v in (("__DATA__", J(importlib.import_module(MOD).LESSONS)), ("__START__", J(T.get("start", []))), ("__DATES__", J(T.get("dates", {}))),
             ("__CODE__", C.STUDENT.get("code", "")), ("__LEVEL__", LEVEL)):
    s = s.replace(k, v)
open(OUT, "w", encoding="utf-8").write(s)
print("built", OUT)
