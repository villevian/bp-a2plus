from build_a2p_data import U  # A2+ units
LEVEL = "A2+"
ACC, ACC2 = "#3fa9ad", "#e6f4f4"
VARIANTS = {"1.1": ["all"]}
STUDENT = {"name": "Larysa", "track": "all", "code": "eea83833e26343c1"}
ASSIGNED = {"1.1": {"track": "all", "pages": ["lesson", "hw", "extra"]}, "1.2": {"track": "all", "pages": ["flip", "lesson", "hw", "extra", "speak"]}, "1.3": {"track": "all", "pages": ["flip", "lesson", "hw", "review", "drill"]}}
SHOW_ALL = True
VOCAB = True
GLOSSARY = True
EXTRA_LINKS = [("feedback/2026-12-28.html", "🆕", "Feedback · 28 Dec"), ("lessons/outcomes-9-1/all/lesson.html", "📘", "Lesson · 28 & 30 Dec · 9.1 Under the weather"), ("lessons/outcomes-9-1/all/hw-28.html", "✏️", "Homework · 28 Dec · listen, react, advise"), ("lessons/outcomes-9-2/all/lesson.html", "📘", "Lesson · 9.2 The power of the mind"), ("lessons/modals-past/all/lesson.html", "📘", "Lesson · 1 Jan · what might have happened?"), ("lessons/third-conditional/all/lesson.html", "📘", "Lesson · next · If he hadn't gone…"), ("lessons/future/all/lesson-26.html", "📘", "Lesson · 26 Dec · holiday plans"), ("lessons/future/all/hw.html", "✏️", "Homework · 22 Dec · the future"), ("materials/future-forms.pdf", "📄", "PDF · future forms"), ("lessons/outcomes-9-1/all/hw2.html", "✏️", "Homework · 19 Dec · why is he ill?"), ("lessons/outcomes-9-1/all/practice.html", "🏋️", "Trainer · 9.1 · page 80"), ("lessons/outcomes-9-1/all/hw.html", "✏️", "Homework · 16 Dec · 9.1 under the weather"), ("lessons/health/all/hw.html", "✏️", "Homework · 15 Dec · health words"), ("materials/health-words.pdf", "📄", "PDF · health words"), ("lessons/words/all/en-pt.html", "🇵🇹", "Words · English – Portuguese – Ukrainian")]

# Hero on the dashboard: the current lesson (outside the Business Partner units)
NOW = {"t": "Lesson 9.1 · Under the weather", "d": "Health problems and symptoms · Reactions: You poor thing! · Advice: should, ought to, why don't you",
       "next": {"title": "Homework 28 Dec: listen, react, advise", "due": "2026-12-30", "url": "lessons/outcomes-9-1/all/hw-28.html"},
       "btns": [["lessons/outcomes-9-1/all/lesson.html", "Lesson 9.1"], ["feedback/2026-12-28.html", "Feedback 28 Dec"]]}

# Assignments Vale marked as done (28.12): ids from student_assignments
DONE = ["o91-hw", "o91-hw2"]
