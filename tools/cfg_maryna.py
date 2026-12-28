from cfg_a2 import *   # Maryna studies A2
STUDENT = {"name": "Maryna", "track": "all", "code": "e53224bedc2405525d9750dbd7fb59b1"}
ASSIGNED = {"1.1": {"track": "all", "pages": ["lesson", "hw"]}, "1.2": {"track": "all", "pages": ["lesson", "hw"]}, "1.3": {"track": "all", "pages": ["lesson", "hw", "extra", "review"]}, "1.4": {"track": "all", "pages": ["lesson", "extra"]}, "1.5": {"track": "all", "pages": ["lesson", "urev", "test", "hw"]}, "2.1": {"track": "all", "pages": ["flip", "fclass", "lesson", "hw", "hw-17"]}, "2.2": {"track": "all", "pages": ["prep-28", "lesson-28", "lesson", "hw", "drill"]}, "2.3": {"track": "all", "pages": ["lesson"]}}
SHOW_ALL = True

# 27.12: Unit 2 extra pages — grammar reference, pronunciation bank, 2.3 book lesson (Classic + Updated) next to the 31.12 lesson, 2.3 homework
ASSIGNED["2.1"]["pages"] = ASSIGNED["2.1"]["pages"] + ["grammar"]
ASSIGNED["2.2"]["pages"] = ASSIGNED["2.2"]["pages"] + ["grammar", "pron"]
ASSIGNED["2.3"]["pages"] = ASSIGNED["2.3"]["pages"] + ["book", "book-classic", "hw", "grammar", "pron"]

# 28.12: the lesson was 2.3 (book page, GearHub) -> homework after 28.12 first in 2.3
ASSIGNED["2.3"]["pages"] = ["hw-28"] + ASSIGNED["2.3"]["pages"]
PAGE_NAMES = {"hw-28": "Homework after 28.12", "lesson-28": "Lesson · phone orders", "prep-28": "Get ready: phone orders"}
