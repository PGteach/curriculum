# -*- coding: utf-8 -*-
import io, os
N = 12
TITLE = "Which medium fits the message?"
ACCENT = "#245C7A"
BOOK = io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "booklet.py"), encoding="utf-8").read()
DOC = '''Generate Lecture 12's printed material.

    python scripts/build_lecture12.py

Writes:
    lecture12/handout/index.html            student booklet: lesson 4-1 + Qureo 37-39 + class work
    lecture12/homework/index.html           take-home exercises
    lecture12/_teacher/answer-key.html      key to the class work and homework
    lecture12/_teacher/model-answers.html   the students' model answers

Content comes from lecture12/_teacher/exercises.json, which lives under
_teacher/ on purpose: Jekyll does not serve underscore-prefixed paths, and
this script is itself unpublished (scripts/ is excluded in _config.yml).

Lesson 4-1, Types and Characteristics of Media: the English textbook pp.
75-80, the Arabic textbook's lesson 4-1 where it goes further, and the
ministry's assessment book for the lesson. Then Qureo chapters 37 Switch
Statements, 38 Modulo and 39 (review of 37-38). A longer lecture: six class
exercises, not four (the IN_CLASS patch below). Every exercise names its
source. An exercise may carry `code`, printed as a code box (the PATCHES
below).

Derived from build_lecture5.py: the same helpers, homework, key and model
answer code, with this lecture's constants, booklet and page plans. Every
printed document is one section.sheet per A4 page; the page lists below are
checked by rendering each sheet on its own.'''
HW = '''HW_SECTIONS = [
    ("Part 1 &middot; Media and websites",
     "الجزء الأول — الوسائط والمواقع",
     # the first sheet also carries the masthead and the intro box
     [[7], [8], [9], [10], [11], [12, 13]]),
    ("Part 2 &middot; Explain it",
     "الجزء التاني — اشرح",
     [[14], [15, 16]]),
    ("Part 3 &middot; Apply it",
     "الجزء التالت — طبّق",
     [[17], [18, 19]]),
    ("Part 4 &middot; On the platform: switch and %",
     "الجزء الرابع — على المنصة: switch و %",
     [[20], [21], [22], [23]]),
    ("Challenge &middot; optional",
     "تحدي — اختياري",
     [[24]]),
]
'''
KEY = '''KEY_PAGES = [
    ('class', [1, 2, 3]), ('class', [4, 5]), ('class', [6]),
    # in HOMEWORK order, so the key reads 1, 2, 3 ... exactly as the
    # student's sheet does; check_key_order() below enforces it
    ('hw', [7, 8, 9, 10]), ('hw', [11, 12, 13]), ('hw', [14, 15]),
    ('hw', [16, 17, 18]), ('hw', [19, 20, 21]), ('hw', [22, 23]), ('hw', [24]),
]
'''
MODEL = '''MODEL_PAGES = [
    ('class', [1, 2]), ('class', [3]), ('class', [4]), ('class', [5, 6]),
    ('hw', [7, 8, 9]), ('hw', [10, 11, 12]), ('hw', [13, 14, 15]), ('hw', [16, 17, 18]),
    ('hw', [19, 20]), ('hw', [21, 22]), ('hw', [23, 24]),
]
'''
REVISE = """        head = ('<h2>What to revise</h2><div class="summary">'
                '<p>Learn the five media first: what each carries (TV video and audio, radio audio, newspaper text and images, '
                'website and SNS all of them) and which are one-way. Then the five strengths and three constraints of websites, '
                'and the four purposes: wide reach, detail, direct delivery, word of mouth. On the platform: switch, case, '
                'break and default, and the % operator: the remainder, <span style="white-space:nowrap">n % 2 === 0</span> for even.</p>'
                '<p class="ar">احفظ الوسائط الخمسة: كل واحدة بتنقل إيه، ومين اتجاه واحد. وبعدين نقاط قوة الموقع الخمسة وقيوده التلاتة، '
                'والأغراض الأربعة. وعلى المنصة: switch و case و break و default، و % باقي القسمة.</p></div>')"""

# what lecture 5's print code cannot do yet: an exercise's code, printed as a
# box under its source line -- on the sheet, in the key and in the model
# answers -- and six class exercises instead of four
CODE_CSS = (".code{font-family:'JetBrains Mono',monospace;font-size:9pt;line-height:1.5;background:#F4F6F8;"
            "border:1px solid var(--line);border-radius:2mm;padding:2.5mm 3.5mm;margin:1.5mm 0 2.5mm 9.5mm;"
            "white-space:pre;font-variant-ligatures:none}"
            ".sheet>.code,.summary .code,.fcrow .code{margin-left:0}"
            ".fcrow{display:flex;gap:6mm;align-items:flex-start;margin:2mm 0 3mm}.fcrow>div{flex:1;min-width:0}"
            ".key li,.key .mq-a{white-space:pre-line}"
            ".key .anscode{font-family:'JetBrains Mono',monospace;font-size:8.8pt;line-height:1.45;white-space:pre;font-variant-ligatures:none}\n")
# an answer that is a program (it has an indented line) keeps its
# indentation, in a code font -- in the key and in the model answers
ANSCODE = ("def anscode(t):\n"
           "    return ' class=\"anscode\"' if '\\n  ' in t else ''\n\n\n")
PATCHES = [
    ("IN_CLASS = [1, 2, 3, 4]", "IN_CLASS = [1, 2, 3, 4, 5, 6]"),
    ("def shell():",
     ANSCODE +
     "def code_block(x):\n"
     "    return ('<div class=\"code\">' + esc(x['code']) + '</div>') if x.get('code') else ''\n\n\n"
     "def shell():"),
    ("+ '</p><div class=\"src\">' + esc(x['src']) + '</div>' + body + '</div>')",
     "+ '</p><div class=\"src\">' + esc(x['src']) + '</div>' + code_block(x) + body + '</div>')"),
    ("'<div class=\"src\">' + esc(EX[n]['src']) + '</div>'\n                     '<div class=\"key\">' + answer_html(n)",
     "'<div class=\"src\">' + esc(EX[n]['src']) + '</div>' + code_block(EX[n])\n                     + '<div class=\"key\">' + answer_html(n)"),
    ("'<span class=\"exq\">' + esc(EX[n]['prompt']) + '</span></div>'\n                     '<div class=\"key\">' + rows",
     "'<span class=\"exq\">' + esc(EX[n]['prompt']) + '</span></div>' + code_block(EX[n])\n                     + '<div class=\"key\">' + rows"),
    ("EXTRA_CSS = '''\n", "EXTRA_CSS = '''\n" + CODE_CSS),
    ("'<li>' + esc(str(x)) + '</li>' for x in a) + '</ul>')",
     "'<li' + anscode(str(x)) + '>' + esc(str(x)) + '</li>' for x in a) + '</ul>')"),
    ("'<p class=\"mq-a\">' + esc(r['a']) + '</p>",
     "'<p class=\"mq-a' + (' anscode' if anscode(r['a']) else '') + '\">' + esc(r['a']) + '</p>"),
]
