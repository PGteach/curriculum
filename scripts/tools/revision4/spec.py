# -*- coding: utf-8 -*-
import io, os
N = 14
TITLE = "Ready for Chapter 4?"
ACCENT = "#4A3F8F"
BOOK = io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "booklet.py"), encoding="utf-8").read()
DOC = '''Generate the Chapter 4 Revision's printed material.

    python scripts/build_revision4.py

Writes:
    revision/chapter4/handout/index.html     revision booklet: three pages a lesson + class work
    revision/chapter4/homework/index.html    revision exercises, lesson by lesson
    revision/chapter4/_teacher/answer-key.html     key to the class work and homework
    revision/chapter4/_teacher/model-answers.html  the students' model answers

Content comes from revision/chapter4/_teacher/exercises.json, which lives under
_teacher/ on purpose: Jekyll does not serve underscore-prefixed paths, and
this script is itself unpublished (scripts/ is excluded in _config.yml).

Unit 4, lessons 4-1 to 4-4. Nothing new: the booklet reads
tools/revision4/data.py (the book's key takeaways and key terms, the exam
traps, each lesson's exam question and marking points), and every exercise
for 4-1 to 4-3 is taken, with its answers, from the lecture that taught its
lesson; 4-4's are the book's own questions, pp. 98-101
(tools/revision4/exercises.py).

Derived from build_lecture5.py: the same helpers, homework, key and model
answer code, with this lecture's constants, booklet and page plans. Every
printed document is one section.sheet per A4 page; the page lists below are
checked by rendering each sheet on its own.'''
HW = '''HW_SECTIONS = [
    ("Lesson 4-1 &middot; Types and characteristics of media",
     "الدرس 4-1 — أنواع الوسائط وخصائصها",
     # the first sheet also carries the masthead and the intro box
     [[5], [6], [7], [8]]),
    ("Lesson 4-2 &middot; Information design and user experience",
     "الدرس 4-2 — تصميم المعلومات وتجربة المستخدم",
     [[9], [10], [11], [12]]),
    ("Lesson 4-3 &middot; Methods for evaluating websites",
     "الدرس 4-3 — طرق تقييم المواقع",
     [[13], [14], [15], [16]]),
    ("Lesson 4-4 &middot; The iterative improvement process",
     "الدرس 4-4 — عملية التحسين التكراري",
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
    ('hw', [13, 14, 15]), ('hw', [16]), ('hw', [17, 18]), ('hw', [19]), ('hw', [20]),
]
'''
REVISE = """        head = ('<h2>What to revise</h2><div class="summary">'
                '<p>Go lesson by lesson: the key takeaway, then every key term word for word, then the exam traps. 4-1: what '
                'each medium carries, one-way or two-way, and the website&#8217;s strengths and constraints; 4-2: persona, '
                'wireframe, the four principles CRAP and user-centered design; 4-3: qualitative and quantitative evaluation, PV, '
                'bounce rate, CVR and the three heuristics; 4-4: Plan, Do, Check, Act, the five steps of design thinking, and '
                'one change at a time in an A/B test.</p>'
                '<p class="ar">راجع درس درس: الفكرة الأساسية، وبعدين كل مصطلح بالنص، وبعدين فخاخ الامتحان.</p></div>')"""

# the booklet puts each term's Arabic under its English, inside the table cell
PATCHES = [
    ("EXTRA_CSS = '''\n", "EXTRA_CSS = '''\n.tdar{font-size:9pt;color:var(--soft);margin-top:.6mm}\n"),
]
