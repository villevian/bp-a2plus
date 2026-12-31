from cfg_a2 import *   # Pavlo (Pasha) studies A2, IT
STUDENT = {"name": "Pavlo", "track": "all", "code": "76e103a569cff597b89e8cc6018a8640"}   # code: from bp-admin (Add student: slug pavlo, level A2)
ASSIGNED = {"7.2": {"track": "all", "pages": ["lesson", "hw", "extra", "games"]}, "7.3": {"track": "all", "pages": ["lesson", "hw", "extra", "games"]}, "7.4": {"track": "all", "pages": ["lesson", "hw", "extra", "present"]}, "7.5": {"track": "all", "pages": ["lesson", "present", "test"]}, "8.1": {"track": "all", "pages": ["lesson", "finish", "hw", "drill", "extra", "games"]}, "8.2": {"track": "all", "pages": ["lesson", "hw"]}, "8.3": {"track": "all", "pages": ["lesson", "hw"]}, "8.4": {"track": "all", "pages": ["lesson", "hw"]}, "8.5": {"track": "all", "pages": ["interview2", "interview", "hw-interview", "lesson", "workshop", "urev"]}}
SHOW_ALL = True
VOCAB = True
# Lessons built on Pavlo's own site ahead of the A2 template: open them for him only
_OPEN_HERE = {"8.2", "8.3", "8.4", "8.5"}
PAGE_NAMES = {"interview2": "💼 Job interview 2 · 31.12", "interview": "💼 Job interview phrases", "hw-interview": "Homework after 28.12", "workshop": "How to prepare", "urev": "Unit 8 review"}
U = [(u, t, [tuple(l[:4]) + ("ready",) + tuple(l[5:]) if l[0] in _OPEN_HERE else l for l in ls]) for u, t, ls in U]
