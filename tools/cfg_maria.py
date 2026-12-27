# Maria Razladova · Outcomes A1 (Elementary). Site: villevian/outcomes-elementary-course, folder maria/
# Build: python3 build_student_home.py ../../outcomes-elementary-course/maria/index.html cfg_maria
# Lessons and titles as in outcomes-elementary-course/a1-unit8/tools/build_contents.py; add units there and here together.
LEVEL = "A1"
HOME_ACC = "#f2b100"   # Outcomes yellow; the builder darkens buttons for readable white text
STUDENT = {"name": "Maria Razladova", "track": "all", "code": "2154bf08f4663ae892011b58b7691754"}
# Unit openers are 8.0 / 9.0 (folders lessons/8-0, lessons/9-0)
# (number, title, focus, tag, status)
U = [
 ("8", "Plans", [
  ("8.0", "Unit opener: plans", "Discuss plans · Free time and things to do this week", "kept", "ready"),
  ("8A", "What are your plans?", "Vocabulary: plans for the week · Grammar: going to · Making suggestions: How about …?", "kept", "ready"),
  ("8B", "For and against", "Vocabulary: discussing plans · Reading: a local website discussion · Agreeing and disagreeing with plans", "kept", "ready"),
  ("8C", "Hopes and dreams", "Vocabulary: in my life · Grammar: would like to · Speaking task: improve a place you know", "kept", "ready")]),
 ("9", "Experiences", [
  ("9.0", "Unit opener: experiences", "Talk about experiences: good or bad? · Running races, travelling, studying away from home", "kept", "ready"),
  ("9A", "Have you ever been there?", "Vocabulary: visiting places · Grammar: present perfect questions (been, tried) · Recommending: You should! / Don't!", "kept", "ready"),
  ("9B", "Have you ever done it?", "Vocabulary: experiences (past participles) · Grammar: present perfect + past simple · Speaking: compare experiences", "kept", "ready"),
  ("9C", "How long …? My year", "Grammar: How long …? + for / since · Present perfect or past simple: this year · Listening: a New Year's Eve party · Speaking: my 2026 and my plans for 2027", "kept", "ready")]),
]
KEYRE = r"^oa1-([0-9a-z]+(?:-0)?)-([a-z]+)$"   # saved keys: oa1-8a-lesson, oa1-9-0-lesson, oa1-9a-hw, oa1-9a-places
PAGE_NAMES = {"places": "Places to visit"}
VARIANTS = {}
ASSIGNED = {"8.0": {"track": "all", "pages": ["lesson"]}, "8A": {"track": "all", "pages": ["lesson", "extra"]},
            "8B": {"track": "all", "pages": ["lesson", "extra"]}, "8C": {"track": "all", "pages": ["lesson"]},
            "9.0": {"track": "all", "pages": ["lesson", "hw"]}, "9A": {"track": "all", "pages": ["lesson", "hw", "places"]},
            "9B": {"track": "all", "pages": ["lesson", "hw"]},
            "9C": {"track": "all", "pages": ["lesson"]}}
TEACHER = False
SHOW_ALL = True
