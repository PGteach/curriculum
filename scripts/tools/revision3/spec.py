# -*- coding: utf-8 -*-
import io, os
N = 13
TITLE = "Ready for Chapter 3?"
ACCENT = "#6B4E16"
BOOK = io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "booklet.py"), encoding="utf-8").read()
DOC = '''Generate the Chapter 3 Revision's printed material.

    python scripts/build_revision3.py

Writes:
    revision/chapter3/handout/index.html     revision booklet: three pages a lesson + class work
    revision/chapter3/homework/index.html    revision exercises, lesson by lesson
    revision/chapter3/_teacher/answer-key.html     key to the class work and homework
    revision/chapter3/_teacher/model-answers.html  the students' model answers

Content comes from revision/chapter3/_teacher/exercises.json, which lives under
_teacher/ on purpose: Jekyll does not serve underscore-prefixed paths, and
this script is itself unpublished (scripts/ is excluded in _config.yml).

Unit 3, lessons 3-1 to 3-3, book only. Nothing new: the booklet reads
tools/revision3/data.py (the book's key takeaways and key terms, the exam
traps, each lesson's exam question and marking points), and every exercise
is taken, with its answers, from the lecture that taught its lesson
(tools/revision3/exercises.py).

Derived from build_lecture5.py: the same helpers, homework, key and model
answer code, with this lecture's constants, booklet and page plans. Every
printed document is one section.sheet per A4 page; the page lists below are
checked by rendering each sheet on its own.'''
HW = '''HW_SECTIONS = [
    ("Lesson 3-1 &middot; The overall structure of web applications",
     "الدرس 3-1 — البنية العامة لتطبيقات الويب",
     # the first sheet also carries the masthead and the intro box
     [[5], [6], [7], [8]]),
    ("Lesson 3-2 &middot; Web application communication methods",
     "الدرس 3-2 — طرق اتصال تطبيقات الويب",
     [[9, 10], [11], [12]]),
    ("Lesson 3-3 &middot; Fundamentals of frontend technology",
     "الدرس 3-3 — أساسيات تقنيات الواجهة الأمامية",
     [[13, 14], [15], [16]]),
    ("Mixed &middot; from the ministry's assessments",
     "مراجعة متنوعة — من كتاب التقييمات",
     [[17], [18], [19], [20]]),
]
'''
KEY = '''KEY_PAGES = [
    ('class', IN_CLASS),
    # in HOMEWORK order, so the key reads 1, 2, 3 ... exactly as the
    # student's sheet does; check_key_order() below enforces it
    ('hw', [5, 6, 7, 8]), ('hw', [9, 10, 11, 12]), ('hw', [13, 14, 15, 16]),
    ('hw', [17, 18]), ('hw', [19, 20]),
]
'''
MODEL = '''MODEL_PAGES = [
    ('class', [1]), ('class', [2]), ('class', [3, 4]),
    ('hw', [5, 6, 7]), ('hw', [8]), ('hw', [9, 10, 11]), ('hw', [12]),
    ('hw', [13, 14, 15]), ('hw', [16]), ('hw', [17, 18, 19]), ('hw', [20]),
]
'''
REVISE = """        head = ('<h2>What to revise</h2><div class="summary">'
                '<p>Go lesson by lesson: the key takeaway, then every key term word for word, then the exam traps. 3-1: the '
                'three tiers and what each does, and the request flow (the backend asks the database); 3-2: client and server, '
                'HTTP and HTTPS, GET and POST, 200, 404 and 500, API and JSON; 3-3: HTML, CSS and JavaScript, semantic HTML, '
                'responsive design and frameworks.</p>'
                '<p class="ar">راجع درس درس: الفكرة الأساسية، وبعدين كل مصطلح بالنص، وبعدين فخاخ الامتحان.</p></div>')"""

# the booklet puts each term's Arabic under its English, inside the table cell
PATCHES = [
    ("EXTRA_CSS = '''\n", "EXTRA_CSS = '''\n.tdar{font-size:9pt;color:var(--soft);margin-top:.6mm}\n"),
]
