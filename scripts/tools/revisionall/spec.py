# -*- coding: utf-8 -*-
import io, os
N = 0
TITLE = "Ready for the term exam?"
ACCENT = "#2E5E4E"
BOOK = io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "booklet.py"), encoding="utf-8").read()
DOC = '''Generate the Chapters 1-4 Revision's printed material -- the whole term.

    python scripts/build_revisionall.py

Writes:
    revision/all/handout/index.html     revision booklet: three pages a chapter + class work
    revision/all/homework/index.html    mixed exam practice, chapter by chapter
    revision/all/_teacher/answer-key.html     key to the class work and homework
    revision/all/_teacher/model-answers.html  the students' model answers

Content comes from revision/all/_teacher/exercises.json, which lives under
_teacher/ on purpose: Jekyll does not serve underscore-prefixed paths, and
this script is itself unpublished (scripts/ is excluded in _config.yml).

Chapters 1 to 4, lessons 1-1 to 4-4. Nothing new: the booklet reads
tools/revisionall/data.py (picked from the four chapter revisions' data),
and every exercise is taken, with its answers, from a chapter revision's
exercises (tools/revisionall/exercises.py).

Derived from build_lecture5.py: the same helpers, homework, key and model
answer code, with this revision's constants, booklet and page plans. Every
printed document is one section.sheet per A4 page; the page lists below are
checked by rendering each sheet on its own.'''
HW = '''HW_SECTIONS = [
    ("Chapter 1 &middot; Information technology and society",
     "الفصل الأول — تكنولوجيا المعلومات والمجتمع",
     # the first sheet also carries the masthead and the intro box
     [[5], [6], [7], [8]]),
    ("Chapter 2 &middot; Cybersecurity",
     "الفصل التاني — الأمن السيبراني",
     [[9], [10], [11], [12]]),
    ("Chapter 3 &middot; Web applications",
     "الفصل التالت — تطبيقات الويب",
     [[13], [14], [15], [16]]),
    ("Chapter 4 &middot; Web and media design",
     "الفصل الرابع — تصميم الويب والوسائط",
     [[17], [18], [19], [20]]),
]
'''
KEY = '''KEY_PAGES = [
    ('class', IN_CLASS),
    # in HOMEWORK order, so the key reads 1, 2, 3 ... exactly as the
    # student's sheet does; check_key_order() below enforces it
    ('hw', [5, 6, 7, 8]), ('hw', [9, 10, 11, 12]), ('hw', [13, 14, 15, 16]),
    ('hw', [17, 18, 19, 20]),
]
'''
MODEL = '''MODEL_PAGES = [
    ('class', [1, 2]), ('class', [3, 4]),
    ('hw', [5, 6, 7]), ('hw', [8]), ('hw', [9, 10, 11]), ('hw', [12]),
    ('hw', [13, 14, 15]), ('hw', [16]), ('hw', [17, 18, 19]), ('hw', [20]),
]
'''
REVISE = """        head = ('<h2>What to revise</h2><div class="summary">'
                '<p>Go chapter by chapter: the lessons&#8217; key takeaways, then every key term word for word, then the exam '
                'traps, then plan the chapter&#8217;s 6-mark question in about six points. Where a chapter is weak, go back to '
                'that chapter&#8217;s own revision: it has every lesson in full.</p>'
                '<p class="ar">راجع فصل فصل: الأفكار الأساسية، وبعدين كل مصطلح بالنص، وبعدين فخاخ الامتحان، وبعدين خطّط سؤال الـ 6 درجات. '
                'ولو فصل ضعيف، ارجع لمراجعة الفصل ده نفسه.</p></div>')"""

# the booklet puts each term's Arabic under its English, inside the table cell
PATCHES = [
    ("EXTRA_CSS = '''\n", "EXTRA_CSS = '''\n.tdar{font-size:9pt;color:var(--soft);margin-top:.6mm}\n"),
]
