from build_a2p_data import U  # A2+ units
LEVEL = "A2+"
ACC, ACC2 = "#3fa9ad", "#e6f4f4"
VARIANTS = {"1.1": ["all"]}
STUDENT = {"name": "Larysa", "track": "all", "code": "eea83833e26343c1"}
ASSIGNED = {"1.1": {"track": "all", "pages": ["lesson", "hw", "extra"]}, "1.2": {"track": "all", "pages": ["flip", "lesson", "hw", "extra", "speak"]}, "1.3": {"track": "all", "pages": ["flip", "lesson", "hw", "review", "drill"]}}
SHOW_ALL = True
VOCAB = True
GLOSSARY = True
# Lessons outside Business Partner (Outcomes Pre-int unit 9, holiday lessons): on the main course page, never in the side menu (Vale, 30.12)
EXTRA_UNITS = [
 {"u": "0", "t": "Holiday lessons", "ls": [
   {"n": "0.1", "t": "The future · 22 December", "d": "will / going to / Present Continuous for plans · Future forms table", "pages": ["hw-22", "pdf-future", "fb-22"],
    "links": {"hw-22": "lessons/future/all/hw.html", "pdf-future": "materials/future-forms.pdf", "fb-22": "feedback/2026-12-22.html"}},
   {"n": "0.2", "t": "My plans for the holidays · 26 December", "d": "Talking about holiday plans · Future forms in conversation", "pages": ["lesson-26", "fb-26"],
    "links": {"lesson-26": "lessons/future/all/lesson-26.html", "fb-26": "feedback/2026-12-26.html"}}]},
 {"u": "9", "t": "Health · Outcomes Pre-intermediate", "ls": [
   {"n": "9.0", "t": "Health words · 15 December", "d": "Health problems and body words · Words with transcriptions", "pages": ["hw-15", "pdf-health", "fb-15"],
    "links": {"hw-15": "lessons/health/all/hw.html", "pdf-health": "materials/health-words.pdf", "fb-15": "feedback/2026-12-15.html"}},
   {"n": "9.1", "t": "Under the weather", "d": "Health problems and symptoms · Reactions: You poor thing! · Advice: should, ought to, why don't you · 19, 28 & 30 December",
    "pages": ["lesson", "hw", "hw2", "practice", "words-pt", "hw-28", "fb-19", "fb-28"],
    "links": {"hw2": "lessons/outcomes-9-1/all/hw2.html", "words-pt": "lessons/words/all/en-pt.html", "hw-28": "lessons/outcomes-9-1/all/hw-28.html",
              "fb-19": "feedback/2026-12-19.html", "fb-28": "feedback/2026-12-28.html"}},
   {"n": "9.1b", "t": "What might have happened?", "d": "Modals in the past: might have, must have, can't have", "pages": ["lesson"]},
   {"n": "9.1c", "t": "If he hadn't gone…", "d": "Third conditional", "pages": ["lesson"]},
   {"n": "9.2", "t": "The power of the mind", "d": "Outcomes Pre-intermediate 9.2", "pages": ["lesson"]}]}]
DIRS = {"9.1": "outcomes-9-1", "9.1b": "modals-past", "9.1c": "third-conditional", "9.2": "outcomes-9-2"}
PAGE_NAMES = {"hw-22": "Homework · 22 Dec", "pdf-future": "PDF · future forms", "fb-22": "Feedback · 22 Dec", "lesson-26": "Lesson · 26 Dec", "fb-26": "Feedback · 26 Dec",
              "hw-15": "Homework · 15 Dec", "pdf-health": "PDF · health words", "fb-15": "Feedback · 15 Dec",
              "hw": "Homework", "hw2": "Homework 2 · why is he ill?", "practice": "Trainer · page 80", "words-pt": "Words · English – Portuguese – Ukrainian",
              "hw-28": "Homework · 28 Dec · listen, react, advise", "fb-19": "Feedback · 19 Dec", "fb-28": "Feedback · 28 Dec"}

# Hero on the dashboard: the current lesson (outside the Business Partner units)
NOW = {"t": "Lesson 9.1 · Under the weather", "d": "Health problems and symptoms · Reactions: You poor thing! · Advice: should, ought to, why don't you",
       "next": {"title": "Homework 28 Dec: listen, react, advise", "due": "2026-12-30", "url": "lessons/outcomes-9-1/all/hw-28.html"},
       "btns": [["lessons/outcomes-9-1/all/lesson.html", "Lesson 9.1"], ["feedback/2026-12-28.html", "Feedback 28 Dec"]]}

# Assignments Vale marked as done (28.12): ids from student_assignments
DONE = ["o91-hw", "o91-hw2"]
