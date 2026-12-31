from cfg_b1 import *   # Kate studies B1
STUDENT = {"name": "Kate", "track": "all", "code": "288e9be9ecc9b1871e5fc319d9782d5d"}
ASSIGNED = {"4.2": {"track": "all", "pages": ["lesson", "extra"]}, "4.3": {"track": "all", "pages": ["lesson", "drill"]}, "4.4": {"track": "all", "pages": ["lesson"]}, "4.5": {"track": "all", "pages": ["lesson", "hw"]}}
TEACHER = False
SHOW_ALL = True
# 29.12 / 31.12 (thread "Кейт: уроки 29.12 і 31.12"): part 2 of 4.5 for 29 Dec, 5.1 opened for 31 Dec
ASSIGNED["4.5"] = {"track": "all", "pages": ["lesson-31", "hw-17", "lesson", "hw"]}
# 5.1 lesson moved to 12 Jan (29.12 was free talk; 31.12 = 4.5 part 2) — re-open then
# ASSIGNED["5.1"] = {"track": "all", "pages": ["lesson"]}
PAGE_NAMES = {"lesson-31": "Lesson · 31 Dec", "lesson-29": "Lesson · part 2 (29 Dec)"}
U = [(u, t, [tuple(l[:4]) + ("ready",) + tuple(l[5:]) if l[0] == "5.1" else l for l in ls]) for u, t, ls in U]
