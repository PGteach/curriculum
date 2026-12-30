#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the Chapters 1-4 Revision's printed material -- the whole term.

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
checked by rendering each sheet on its own.
"""
import io, json, re
from html import escape as esc
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = ROOT / "revision" / "all" / "_teacher"
DATA = json.loads((T / "exercises.json").read_text(encoding="utf-8"))
EX = {x["n"]: x for x in DATA["SHEET"]["parts"][0]["exercises"]}

TITLE = "Ready for the term exam?"
ACCENT = "#2E5E4E"

# Class work: the book's Worked Example and Try, all quick to mark together.
IN_CLASS = [1, 2, 3, 4]

HW_SECTIONS = [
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
HOMEWORK = [n for _, _, pages in HW_SECTIONS for g in pages for n in g]

EXTRA_CSS = '''
.tdar{font-size:9pt;color:var(--soft);margin-top:.6mm}
.namebox{display:flex;gap:5mm;margin:0 0 6mm}.namebox>div{flex:1;display:flex;align-items:flex-end;gap:2mm}.namebox span{font-size:9pt;color:var(--soft);font-weight:600}.namebox i{flex:1;border-bottom:1px solid var(--rule);height:6mm}.ex{margin:0 0 5mm;break-inside:avoid}.exhead{display:flex;gap:3mm;align-items:baseline;margin-bottom:1.5mm}.exn{flex:0 0 auto;width:6.5mm;height:6.5mm;border-radius:50%;background:var(--teal);color:#fff;font-size:9pt;font-weight:600;display:flex;align-items:center;justify-content:center}.exq{font-size:10.5pt;font-weight:600}.src{font-size:8pt;color:var(--soft);font-style:italic;margin:0 0 1.5mm 9.5mm}.passage{font-size:10pt;line-height:1.8;background:#FCFCFA;border:1px solid var(--line);padding:3mm}.marks{font-size:9pt;font-weight:600;color:var(--gold);margin:2mm 0}.key{margin-left:9.5mm;font-size:10pt}.teacherwarn{background:#FBF0EE;border-left:3px solid #9C3B2E;padding:3mm}.summary.hw{background:var(--teal-pale)}.keygroup{font-size:9.5pt;color:var(--soft);font-weight:600;text-transform:uppercase;letter-spacing:.04em;margin:5mm 0 2mm}.key ul{margin-left:4mm}.key li{margin-bottom:1mm}.key .note{font-size:9.5pt;color:var(--soft);font-style:italic;margin-top:1.5mm}ol.blanks{list-style:none;margin:3mm 0 0}ol.blanks li{display:flex;align-items:flex-end;gap:3mm;margin-bottom:4.5mm}ol.blanks li b{flex:0 0 auto;font-size:10.5pt}ol.blanks .rule{flex:1;height:6mm;border-bottom:1px solid var(--rule)}.opt{display:block;margin:1.2mm 0 0 4mm}.srcinline{font-size:8pt;color:var(--soft);font-style:italic;margin-left:2mm}ol.qs li{margin-bottom:3mm}.optlead{font-size:10pt;font-weight:600;margin:2.5mm 0 1.5mm}.fields{display:flex;flex-wrap:wrap;gap:2.5mm;margin:0 0 2mm}.chip{border:1px solid var(--line);border-radius:20mm;padding:1.5mm 4mm;font-size:10pt;background:#FCFCFA}
.key .mq-q{font-size:9.8pt;font-weight:600;margin:2.2mm 0 .4mm}.key .mq-a{font-size:10pt;margin:0}.key .ar{font-size:9.5pt}
.dg{margin:3mm 0 4mm}.dg svg{display:block;width:100%;height:auto}
.principles{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin:3mm 0}
.principles .pr{border:1px solid var(--line);border-left:3px solid var(--teal);border-radius:1.5mm;padding:2.5mm 3.5mm;background:#FCFCFA}
.principles .pr h4{font-size:10.5pt;margin-bottom:1mm}.principles .pr p{font-size:9.5pt;margin:0}
'''


def slide_svg(name):
    """Read a diagram out of the deck's builder, so the booklet cannot drift
    from the picture the lesson was taught with."""
    src = (ROOT / "scripts" / "build_revisionall_slides.py").read_text(encoding="utf-8")
    m = re.search(r"^%s = '''(.*?)'''" % name, src, re.DOTALL | re.MULTILINE)
    assert m, "diagram %s not found in the slide builder" % name
    return m.group(1).strip()


def revisionize(html, k=0):
    """The whole-term revision builds its links and label from PAGE_PATH and
    PAGE_LABEL, not from a lecture number (see scripts/units.py)."""
    num = re.search(r"const LECTURE_NUM\s*=\s*0;", html)
    assert num, "no LECTURE_NUM = 0 in the page"
    if "const PAGE_PATH" not in html:
        html = (html[:num.end()]
                + '\nconst PAGE_PATH     = "revision/all";   /* a revision, not a lecture */'
                + '\nconst PAGE_LABEL    = "Chapters 1-4 Revision";'
                + html[num.end():])
    html = html.replace('"Lecture " + LECTURE_NUM', "PAGE_LABEL")
    html = html.replace('"/lecture" + LECTURE_NUM + "/', '"/" + PAGE_PATH + "/')
    assert '"Lecture " + LECTURE_NUM' not in html and '"/lecture" + LECTURE_NUM' not in html
    return html


def shell():
    t = (ROOT / "templates/handout-template.html").read_text(encoding="utf-8")
    t = t.replace("</style>", EXTRA_CSS + "</style>", 1)
    t = (t.replace("__LECTURE_NUM__", "0").replace("__TITLE_HTML__", esc(TITLE))
          .replace("__TITLE_JS__", TITLE)
          .replace("__TOPIC_HTML__", "Programming &amp; Artificial Intelligence")
          .replace("__TOPIC_JS__", "Programming & Artificial Intelligence")
          .replace("__ACCENT__", ACCENT))
    t = revisionize(t)
    head = t[:t.index('<div id="pagesTop"></div>') + len('<div id="pagesTop"></div>')]
    tail = t[t.index("<script>"):]
    return head, tail


def foot():
    return '<div class="foot"><span>Prepared by: Mr. Eissa Islam</span><span class="pageno"></span></div>'


def dg(x):
    return '<div class="dg">' + x + '</div>'


def page(x):
    return '<section class="sheet">' + x + foot() + '</section>'


def masthead(sub):
    return ('<div class="brand" id="brand">Programming &amp; Artificial Intelligence</div>'
            '<h1 id="docTitle">' + esc(TITLE) + '</h1><div class="docsub">' + sub +
            ' &middot; Chapters 1-4 Revision</div><div class="namebox"><div><span>Name</span><i></i></div>'
            '<div><span>Class</span><i></i></div><div><span>Date</span><i></i></div></div>')


def rules(n=2):
    return ''.join('<div class="rule tight"></div>' for _ in range(n))


def mcq_inline(t):
    """Options written inline as "A: ... B: ..." read as a wall of text on
    paper. Put each on its own line."""
    parts = re.split(r'\s(?=[A-D]:\s)', esc(t))
    if len(parts) < 3:
        return esc(t)
    return parts[0] + ''.join('<span class="opt">' + x + '</span>' for x in parts[1:])


def exercise(n, num=None):
    x = EX[n]
    num = n if num is None else num
    typ = x['type']
    body = rules(3)
    if typ == 'truefalse':
        body = ('<table class="tftbl"><tr><th style="width:14%">&#10003; / &#10005;</th><th>Statement</th></tr>'
                + ''.join('<tr><td class="blank"></td><td>' + esc(a) + '</td></tr>' for a in x['statements'])
                + '</table>')
    elif typ == 'match':
        opts = ''.join('<span class="chip"><b>' + chr(65 + i) + '</b> ' + esc(a) + '</span>'
                       for i, a in enumerate(x['right']))
        body = ('<table class="matchtbl"><tr><th>Description</th><th style="width:18%">Letter</th></tr>'
                + ''.join('<tr><td>' + esc(a) + '</td><td class="blank"></td></tr>' for a in x['left'])
                + '</table><p class="optlead">Choose from:</p><div class="fields">' + opts + '</div>')
    elif typ == 'table':
        body = ('<table><tr>' + ''.join('<th>' + esc(a) + '</th>' for a in x['head']) + '</tr>'
                + ''.join('<tr>' + ''.join(
                    '<td>' + ('' if a.startswith('____') else esc(a)) + '</td>' for a in r)
                    + '</tr>' for r in x['rows']) + '</table>')
    elif typ == 'category':
        body = ('<table class="cattbl"><tr><th style="width:14%">Letter</th><th>Situation</th></tr>'
                + ''.join('<tr><td class="blank"></td><td>' + esc(a) + '</td></tr>' for a in x['items'])
                + '</table>')
    elif typ == 'fill':
        ls = [c for c in 'abcdef' if '( ' + c + ' )' in x['passage']]
        body = ('<p class="passage">' + esc(x['passage']) + '</p><ol class="blanks">'
                + ''.join('<li><b>( ' + c + ' )</b><span class="rule tight"></span></li>' for c in ls)
                + '</ol>')
    elif typ == 'short':
        qs = x.get('questions')
        body = ('<ol class="qs">' + ''.join(
            '<li>' + mcq_inline(q['q']) + rules(q.get('lines', 1)) + '</li>' for q in qs) + '</ol>'
            if qs else rules(3))
    elif typ == 'extended':
        body = '<div class="marks">[' + str(x.get('marks', 6)) + ' marks]</div>' + rules(x.get('lines', 7))
    return ('<div class="ex"><div class="exhead"><span class="exn">' + str(num) + '</span>'
            '<span class="exq">' + esc(x['prompt']) + '</span></div><p class="ar">' + esc(x['promptAr'])
            + '</p><div class="src">' + esc(x['src']) + '</div>' + body + '</div>')


def term(h, p, ar):
    return '<div class="term"><h4>' + h + '</h4><p>' + p + '</p><p class="ar">' + ar + '</p></div>'


def lastpage(kind):
    """Closing sheet, with no QR and no quiz address: the exam is taken in the
    lesson, not at home the night before with an AI to hand."""
    if kind == 'booklet':
        head = ('<h2>What to revise</h2><div class="summary">'
                '<p>Go chapter by chapter: the lessons&#8217; key takeaways, then every key term word for word, then the exam '
                'traps, then plan the chapter&#8217;s 6-mark question in about six points. Where a chapter is weak, go back to '
                'that chapter&#8217;s own revision: it has every lesson in full.</p>'
                '<p class="ar">راجع فصل فصل: الأفكار الأساسية، وبعدين كل مصطلح بالنص، وبعدين فخاخ الامتحان، وبعدين خطّط سؤال الـ 6 درجات. '
                'ولو فصل ضعيف، ارجع لمراجعة الفصل ده نفسه.</p></div>')
    else:
        head = ('<h2>Before you hand this in</h2><div class="summary">'
                '<p>Check every answer against the booklet. Bring anything you could not work out '
                'to the next session.</p>'
                '<p class="ar">راجع كل إجابة على الكتيّب. وأي حاجة معرفتش تحلها هاتها معاك المرة الجاية.</p></div>')
    notes = '<h2>My notes</h2>' + ''.join('<div class="rule"></div>' for _ in range(8))
    exam = ('<div class="summary hw"><p><b>The exam is done in class.</b> Your teacher will show the '
            'code to scan during the lesson.</p>'
            '<p class="ar">الامتحان بيتحل في الحصة. المدرّس هيعرض الكود تمسحوه وقتها.</p></div>')
    return page(head + exam + notes)


# ------------------------------------------------------------------ booklet
MORE_PER_PAGE = 9        # "also on the exam" rows that fit one A4 sheet (sheet_gate.py checks it; 10 overflowed Chapter 3)


def booklet(head, tail):
    """The whole-term revision booklet: three pages a chapter, in the deck's
    order -- the lessons' key takeaways and the chapter's picture; the key
    terms with their meanings; the exam traps, the exam question, room to
    plan it, and its marking points. All of it is read from the same
    tools/revisionall/data.py the deck uses, so the two cannot drift. Then
    the class work."""
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "revalldata", str(ROOT / "scripts" / "tools" / "revisionall" / "data.py"))
    D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)

    p = []
    p.append(page(
        masthead('Revision Booklet')
        + '<h2>How to use this booklet</h2>'
        '<p>Each chapter has three pages, then &#8220;Also on the exam&#8221;. Read the takeaways and explain the picture; cover the meaning of each key term '
        'and say it before you look; decide each trap true or false before you read the answer; plan the exam '
        'question before you read its points; then answer every &#8220;Also on the exam&#8221; question with the answers covered. '
        'Then try the homework: one chapter at a time.</p>'
        '<p class="ar">تلات صفحات لكل فصل، وبعدها صفحات «كمان في الامتحان». اقرا الأفكار الأساسية واشرح الرسمة، وغطّي عمود المعاني وقول التعريف قبل ما تبص، '
        'وقرّر صح ولا غلط قبل ما تقرا الإجابة، وخطّط سؤال الامتحان قبل ما تقرا النقط، وبعدين جاوب أسئلة «كمان في الامتحان» والإجابات متغطية.</p>'
        '<h2>The term at a glance</h2>'
        '<table><tr><th style="width:24%">Chapter</th><th>Lessons</th></tr>'
        + ''.join('<tr><td class="k">%d &middot; %s</td><td>%s</td></tr>'
                  % (C["ch"], C["unit"], "<br>".join("%s %s" % (L["id"], L["title"]) for L in C["lessons"]))
                  for C in D.CHAPTERS)
        + '</table>'))
    for C in D.CHAPTERS:
        k = C["ch"]
        # 1 · the chapter on one page, and its picture
        p.append(page(
            '<h2>Chapter %d &middot; %s</h2>' % (k, C["unit"])
            + '<table><tr><th style="width:10%">Lesson</th><th>Remember</th></tr>'
            + ''.join('<tr><td class="k">%s</td><td>%s<div class="ar tdar">%s</div></td></tr>'
                      % (L["id"], L["remember"], L["remember_ar"]) for L in C["lessons"])
            + '</table>'
            + '<h2>In one picture &middot; %s</h2>' % C["svg_head"]
            + dg(slide_svg(C["svg"]))))
        # 2 · the key terms, with their meanings in English and Arabic
        p.append(page(
            '<h2>Chapter %d &middot; Key terms</h2>' % k
            + '<p>Cover the right-hand column and say each meaning before you look.</p>'
            + '<table><tr><th style="width:9%">Lesson</th><th style="width:25%">Key term</th><th>Meaning</th></tr>'
            + ''.join('<tr><td>%s</td><td class="k">%s</td><td>%s<div class="ar tdar">%s</div></td></tr>' % (l, t, d, a)
                      for l, t, d, a in C["terms"])
            + '</table>'))
        # 3 · the exam traps, the exam question, a place to plan, the points
        ex = C["exam"]
        p.append(page(
            '<h2>Chapter %d &middot; Exam traps</h2>' % k
            + '<table><tr><th style="width:8%">Lesson</th><th>Statement</th><th style="width:9%">T / F</th><th style="width:30%">Why</th></tr>'
            + ''.join('<tr><td>%s</td><td>%s</td><td><b>%s</b></td><td>%s</td></tr>' % (lid, st, "True" if ok else "False", why)
                      for lid, st, ok, why in C["traps"])
            + '</table>'
            + '<h2>Exam-style question &middot; %s &middot; %d marks</h2>' % (ex["lesson"], ex["marks"])
            + '<p><b>%s</b></p><p class="src">%s</p>' % (ex["q"], ex["src"])
            + rules(4)
            + '<h2>The marking points</h2>'
            + '<ol class="qs">' + ''.join('<li>%s</li>' % x for x in C["points"]) + '</ol>'))
        # 4 · also on the exam: what the cards and traps leave out, lesson by
        # lesson (checklist.py), MORE_PER_PAGE rows to a sheet
        rows = [(L["id"],) + tuple(it) for L in C["lessons"] for it in L["more"]]
        n = -(-len(rows) // MORE_PER_PAGE)               # sheets needed, then rows shared out evenly
        per = -(-len(rows) // n)
        sheets = [rows[i:i + per] for i in range(0, len(rows), per)]
        for j, part in enumerate(sheets):
            p.append(page(
                '<h2>Chapter %d &middot; Also on the exam%s</h2>'
                % (k, " (%d of %d)" % (j + 1, len(sheets)) if len(sheets) > 1 else "")
                + ('<p>Cover the answer column and answer each question before you look. '
                   '<span class="ar">غطّي عمود الإجابات وجاوب كل سؤال قبل ما تبص.</span></p>' if j == 0 else '')
                + '<table class="more"><tr><th style="width:7%">Lesson</th><th style="width:33%">Question</th><th>Answer</th></tr>'
                + ''.join('<tr><td>%s</td><td class="k">%s<div class="ar tdar">%s</div></td><td>%s <span class="srcinline">(%s)</span></td></tr>'
                          % (lid, q, qa, a, src) for lid, q, qa, a, src in part)
                + '</table>'))
    p.append(page('<h2>Class work</h2><p class="ar">شغل الحصة — نحل دول سوا.</p>'
                  + exercise(1, 1) + exercise(2, 2)))
    p.append(page('<h2>Class work</h2><p class="ar">كمّل مع زميلك.</p>'
                  + exercise(3, 3) + exercise(4, 4)))
    return head + ''.join(p) + lastpage('booklet') + tail


# ----------------------------------------------------------------- homework
def homework(head, tail):
    p = []
    first = True
    for title, titleAr, pages in HW_SECTIONS:
        for j, group in enumerate(pages):
            intro = ''
            if first:
                intro = (masthead('Homework') + '<div class="summary hw"><p>Everything here was taught '
                         'in the session. Bring this sheet to the next class.</p>'
                         '<p class="ar">كل ده اتشرح في الحصة. هات الورقة المرة الجاية.</p></div>')
                first = False
            intro += ('<h2>' + title + '</h2><p class="ar">' + titleAr + '</p>' if j == 0
                      else '<h2>Homework</h2><p class="ar">كمّل بهدوء وراجع الكتيّب لو احتجت.</p>')
            p.append(page(intro + ''.join(exercise(n, HOMEWORK.index(n) + 1) for n in group)))
    return head + ''.join(p) + lastpage('homework') + tail


# --------------------------------------------------------------- answer key
def answer_html(n):
    a = DATA['ANSWERS'].get(str(n))
    out = []
    if isinstance(a, list):
        out.append('<ul>' + ''.join('<li>' + esc(str(x)) + '</li>' for x in a) + '</ul>')
    elif isinstance(a, dict):
        if a.get('marks'):
            out.append('<div class="marks">[' + str(a['marks']) + ' marks]</div>')
        if a.get('open'):
            out.append('<p class="note">Open response &mdash; any reasonable answer, marked on the points below.</p>')
        if a.get('model'):
            out.append('<p><b>Model answer.</b> ' + esc(a['model']) + '</p>')
        if a.get('points'):
            out.append('<p><b>The answer must cover:</b></p><ul>'
                       + ''.join('<li>' + esc(x) + '</li>' for x in a['points']) + '</ul>')
        rest = [(k, v) for k, v in a.items()
                if k not in ('note', 'src', 'marks', 'open', 'model', 'points', 'example', 'marking')]
        if rest:
            out.append('<ul>' + ''.join('<li><b>' + esc(k) + '</b> &mdash; '
                                        + esc(', '.join(v) if isinstance(v, list) else str(v)) + '</li>'
                                        for k, v in rest) + '</ul>')
        if a.get('marking'):
            out.append('<p class="note"><b>Marking.</b> ' + esc(a['marking']) + '</p>')
    elif a is not None:
        out.append('<p>' + esc(str(a)) + '</p>')
    else:
        out.append('<p class="note">Open response &mdash; mark on the points named in the question.</p>')
    return ''.join(out)


KEY_PAGES = [
    ('class', IN_CLASS),
    # in HOMEWORK order, so the key reads 1, 2, 3 ... exactly as the
    # student's sheet does; check_key_order() below enforces it
    ('hw', [5, 6, 7, 8]), ('hw', [9, 10, 11, 12]), ('hw', [13, 14, 15, 16]),
    ('hw', [17, 18, 19, 20]),
]


def check_key_order():
    """The key must list homework in the order the student's sheet numbers
    it. Regrouping the homework once left exercise 6 -- numbered 8 on the
    sheet -- between 1 and 2 in the key, and nothing noticed."""
    hw = [n for kind, nums in KEY_PAGES if kind == 'hw' for n in nums]
    assert hw == HOMEWORK, "answer key out of homework order: %s vs %s" % (hw, HOMEWORK)
    cls = [n for kind, nums in KEY_PAGES if kind == 'class' for n in nums]
    assert cls == IN_CLASS, "answer key out of class-work order"


def teacher_warn():
    return '<div class="teacherwarn">Teacher copy &mdash; do not hand this to students.</div>'


def key(head, tail):
    check_key_order()
    pages, seen = [], set()
    for kind, nums in KEY_PAGES:
        b = []
        if not pages:
            b.append(masthead('Teacher Answer Key'))
            b.append(teacher_warn())
        if kind not in seen:
            b.append('<div class="keygroup">%s</div>' % (
                'Class work &mdash; done in the session' if kind == 'class'
                else 'Homework &mdash; separate sheet'))
            seen.add(kind)
        for n in nums:
            i = (IN_CLASS.index(n) + 1) if kind == 'class' else (HOMEWORK.index(n) + 1)
            b.append('<div class="ex"><div class="exhead"><span class="exn">' + str(i) + '</span>'
                     '<span class="exq">' + esc(EX[n]['prompt']) + '</span></div>'
                     '<div class="src">' + esc(EX[n]['src']) + '</div>'
                     '<div class="key">' + answer_html(n) + '</div></div>')
        pages.append(page(''.join(b)))
    return head + ''.join(pages) + tail


# ------------------------------------------------------------ model answers
# For the students, not the teacher: full sentences they can learn from, each
# with an Arabic line saying why -- no marking points. It lives in _teacher/
# so it has no public URL before the homework is in; the teacher prints it
# and hands it out afterwards. Numbered exactly as the student's own sheets.
MODEL_PAGES = [
    ('class', [1, 2]), ('class', [3, 4]),
    ('hw', [5, 6, 7]), ('hw', [8]), ('hw', [9, 10, 11]), ('hw', [12]),
    ('hw', [13, 14, 15]), ('hw', [16]), ('hw', [17, 18, 19]), ('hw', [20]),
]


def model_answers(head, tail):
    order = [n for kind, nums in MODEL_PAGES for n in nums]
    assert order == IN_CLASS + HOMEWORK, "model answers out of the sheets' order"
    pages, seen = [], set()
    for kind, nums in MODEL_PAGES:
        b = []
        if not pages:
            b.append(masthead('Model Answers'))
            b.append('<div class="summary hw"><p>Check your own answers against these. Your words do '
                     'not have to match &mdash; the idea does.</p>'
                     '<p class="ar">قارن إجاباتك بدول. مش لازم نفس الكلام بالحرف — المهم الفكرة.</p></div>')
        if kind not in seen:
            b.append('<h2>%s</h2>' % ('Class work' if kind == 'class' else 'Homework'))
            seen.add(kind)
        for n in nums:
            i = (IN_CLASS.index(n) + 1) if kind == 'class' else (HOMEWORK.index(n) + 1)
            rows = ''.join(
                ('<p class="mq-q">' + esc(r['q']) + '</p>' if r.get('q') else '')
                + '<p class="mq-a">' + esc(r['a']) + '</p><p class="ar">' + esc(r['ar']) + '</p>'
                for r in DATA['MODEL'][str(n)])
            b.append('<div class="ex"><div class="exhead"><span class="exn">' + str(i) + '</span>'
                     '<span class="exq">' + esc(EX[n]['prompt']) + '</span></div>'
                     '<div class="key">' + rows + '</div></div>')
        pages.append(page(''.join(b)))
    return head + ''.join(pages) + tail


def name(html, title):
    """Give a printed document its own name. The browser saves a PDF under
    the page title, and the shared template script used to set every
    document's title to "Lecture N Handout", so homework and keys saved
    under the booklet's name. data-title on <body> is what that script now
    reads; the static <title> is set too, for before the script runs."""
    from html import escape as _e
    html = re.sub(r"<title>.*?</title>", "<title>" + _e(title) + "</title>", html, count=1)
    assert html.count("<body>") == 1, "expected one bare <body>"
    return html.replace("<body>", '<body data-title="' + _e(title, quote=True) + '">', 1)


if __name__ == "__main__":
    head, tail = shell()
    LREV = "Chapters 1-4 Revision %s — " + TITLE
    outs = [
        (ROOT / 'revision/all/handout/index.html', booklet(head, tail), LREV % "Booklet"),
        (ROOT / 'revision/all/homework/index.html', homework(head, tail), LREV % "Homework"),
        (ROOT / 'revision/all/_teacher/answer-key.html', key(head, tail), LREV % "Answer Key"),
        (ROOT / 'revision/all/_teacher/model-answers.html', model_answers(head, tail), LREV % "Model Answers"),
    ]
    for path, html, title in outs:
        html = name(html, title)
        # the template ships author instructions in HTML comments; not ours to publish
        html = re.sub(r'<!--.*?-->', '', html, flags=re.DOTALL)
        assert not re.search(r"\{[%{]", html), "Liquid delimiter in " + path.name
        with io.open(path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(html)
        print("%-40s %6d bytes, %2d sheets" % (path.relative_to(ROOT), len(html),
                                               html.count('<section class="sheet')))
