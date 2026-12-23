#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Lecture 15's printed material.

    python scripts/build_lecture15.py

Writes:
    lecture15/handout/index.html            student booklet: lesson 4-4 + Qureo 46-48 + class work
    lecture15/homework/index.html           take-home exercises
    lecture15/_teacher/answer-key.html      key to the class work and homework
    lecture15/_teacher/model-answers.html   the students' model answers

Content comes from lecture15/_teacher/exercises.json, which lives under
_teacher/ on purpose: Jekyll does not serve underscore-prefixed paths, and
this script is itself unpublished (scripts/ is excluded in _config.yml).

Lesson 4-4, The Iterative Improvement Process for Websites: the English
textbook pp. 95-101 and the Arabic textbook's lesson 4-4 where it goes
further (the ministry's assessment book, as read, stops at 4-3). Then Qureo
chapters 46 Functions / for of / Remainder, 47 switch statement (2) /
Negation and 48 (review of 46-47). Six class exercises (the IN_CLASS patch
below). Every exercise names its source. An exercise may carry `code`,
printed as a code box (the PATCHES below).

Derived from build_lecture5.py: the same helpers, homework, key and model
answer code, with this lecture's constants, booklet and page plans. Every
printed document is one section.sheet per A4 page; the page lists below are
checked by rendering each sheet on its own.
"""
import io, json, re
from html import escape as esc
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = ROOT / "lecture15" / "_teacher"
DATA = json.loads((T / "exercises.json").read_text(encoding="utf-8"))
EX = {x["n"]: x for x in DATA["SHEET"]["parts"][0]["exercises"]}

TITLE = "What makes a website better?"
ACCENT = "#1B6B5A"

# Class work: the book's Worked Example and Try, all quick to mark together.
IN_CLASS = [1, 2, 3, 4, 5, 6]

HW_SECTIONS = [
    ("Part 1 &middot; PDCA, design thinking and A/B testing",
     "الجزء الأول — PDCA والتفكير التصميمي واختبار A/B",
     # the first sheet also carries the masthead and the intro box
     [[7], [8], [9], [10], [11], [12]]),
    ("Part 2 &middot; Explain it",
     "الجزء التاني — اشرح",
     [[13], [14, 15]]),
    ("Part 3 &middot; Apply it, and Unit 4 in one task",
     "الجزء التالت — طبّق، والوحدة الرابعة في مهمة واحدة",
     [[16], [17], [18]]),
    ("Part 4 &middot; On the platform: functions, switch and !",
     "الجزء الرابع — على المنصة: الدوال و switch و !",
     [[19], [20], [21], [22], [23]]),
    ("Challenge &middot; optional",
     "تحدي — اختياري",
     [[24]]),
]
HOMEWORK = [n for _, _, pages in HW_SECTIONS for g in pages for n in g]

EXTRA_CSS = '''
.code{font-family:'JetBrains Mono',monospace;font-size:9pt;line-height:1.5;background:#F4F6F8;border:1px solid var(--line);border-radius:2mm;padding:2.5mm 3.5mm;margin:1.5mm 0 2.5mm 9.5mm;white-space:pre;font-variant-ligatures:none}.sheet>.code,.summary .code,.fcrow .code{margin-left:0}.fcrow{display:flex;gap:6mm;align-items:flex-start;margin:2mm 0 3mm}.fcrow>div{flex:1;min-width:0}.key li,.key .mq-a{white-space:pre-line}.key .anscode{font-family:'JetBrains Mono',monospace;font-size:8.8pt;line-height:1.45;white-space:pre;font-variant-ligatures:none}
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
    src = (ROOT / "scripts" / "build_lecture15_slides.py").read_text(encoding="utf-8")
    m = re.search(r"^%s = '''(.*?)'''" % name, src, re.DOTALL | re.MULTILINE)
    assert m, "diagram %s not found in the slide builder" % name
    return m.group(1).strip()


def anscode(t):
    return ' class="anscode"' if '\n  ' in t else ''


def code_block(x):
    return ('<div class="code">' + esc(x['code']) + '</div>') if x.get('code') else ''


def shell():
    t = (ROOT / "templates/handout-template.html").read_text(encoding="utf-8")
    t = t.replace("</style>", EXTRA_CSS + "</style>", 1)
    t = (t.replace("__LECTURE_NUM__", "15").replace("__TITLE_HTML__", esc(TITLE))
          .replace("__TITLE_JS__", TITLE)
          .replace("__TOPIC_HTML__", "Programming &amp; Artificial Intelligence")
          .replace("__TOPIC_JS__", "Programming & Artificial Intelligence")
          .replace("__ACCENT__", ACCENT))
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
            ' &middot; Lecture 15</div><div class="namebox"><div><span>Name</span><i></i></div>'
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
            + '</p><div class="src">' + esc(x['src']) + '</div>' + code_block(x) + body + '</div>')


def term(h, p, ar):
    return '<div class="term"><h4>' + h + '</h4><p>' + p + '</p><p class="ar">' + ar + '</p></div>'


def lastpage(kind):
    """Closing sheet, with no QR and no quiz address: the exam is taken in the
    lesson, not at home the night before with an AI to hand."""
    if kind == 'booklet':
        head = ('<h2>What to revise</h2><div class="summary">'
                '<p>Learn the PDCA cycle first: the four steps in order, what each does on a website, and why it is '
                'repeated. Then the five steps of design thinking, from the side of the user and back and forth, and A/B testing '
                'with its two key points: one element at a time, and enough data. Then Unit 4 as one picture: choose, '
                'design, evaluate, improve. On the platform: a function that returns true or false, switch cases that '
                'share a block, and the ! sign.</p>'
                '<p class="ar">احفظ دورة PDCA وخطواتها، وخطوات التفكير التصميمي الخمسة، ونقطتين اختبار A/B. '
                'وعلى المنصة: الدالة اللي بترجّع true أو false، و case كذا واحدة لنفس الجزء، و !.</p></div>')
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
def booklet(head, tail):
    """The booklet follows the deck slide by slide, in the same order, so what
    a student revises from is what they were taught from. The slide numbers
    in the comments are the deck's; keep them in step when either changes.
    The demos print as tables and as the code students ran. The title and
    the exam QR have no page."""
    PDCA, DTHINK, ABRB, UNIT4 = slide_svg("PDCA"), slide_svg("DTHINK"), slide_svg("ABRB"), slide_svg("UNIT4")

    def code(t):
        return '<div class="code">' + esc(t) + '</div>'

    p = []
    # slides 2-7: recap, unit 4, the hook, the guiding question, the map, explore
    p.append(page(
        masthead('Student Booklet')
        + '<h2>Before we start &middot; lesson 4-3 and Qureo 43-45</h2>'
        '<table><tr><th style="width:30%">Word</th><th>Meaning</th></tr>'
        '<tr><td class="k">Qualitative / quantitative</td><td>why, from users&#8217; voices / how much, from numbers</td></tr>'
        '<tr><td class="k">PV, bounce rate, CVR</td><td>views / visits that left after page 1 / visits that reached the goal</td></tr>'
        '<tr><td class="k">Heuristic evaluation</td><td>experts check the UI by rules of thumb</td></tr>'
        '<tr><td class="k">margin, .class, &lt;nav&gt;</td><td>space outside / many elements / the menu</td></tr></table>'
        '<p><b>Unit 4 &middot; Web and Media Design.</b> 4-1 media, 4-2 design for the user, 4-3 evaluation (done) &middot; '
        '<b>4-4 The iterative improvement process for websites (today)</b> &mdash; the last lesson of the unit.</p>'
        '<h2>The first version is only a guess</h2>'
        '<p>A website is never truly finished. The first version is only a best guess, and a team learns what truly works only '
        'after real people use it. That is why good teams improve in loops: they plan a change, make it, measure the result, '
        'and act on what they learn &mdash; the PDCA cycle. They also design from the user&#8217;s side (design thinking) and test '
        'real choices with data (A/B testing). Small, repeated improvements are better than waiting for one perfect launch.</p>'
        '<div class="summary"><p><b>Today&#8217;s question.</b> Why is improving a website a repeated loop rather than a one-time '
        'job, and how do teams decide what to change?</p>'
        '<p class="ar">ليه تحسين الموقع عملية متكررة مش مهمة بتتعمل مرة واحدة، وإزاي الفرق بتقرر تغيّر إيه؟</p></div>'))
    # slides 8-9 and 12: the PDCA cycle, the book's table, pause and think
    p.append(page(
        '<h2>Part 1 &middot; The PDCA cycle</h2>'
        + dg(PDCA)
        + term('PDCA cycle', 'A method that continuously advances improvement by repeating four steps &mdash; Plan, Do, Check, '
               'Act. Used widely, in business improvement and quality management, not just websites.',
               'طريقة بتدفع التحسين باستمرار بتكرار أربع خطوات: خطّط، نفّذ، تحقّق، تصرّف.')
        + '<table><tr><th style="width:11%">Step</th><th style="width:36%">Description</th><th>Example in website improvement</th></tr>'
        '<tr><td class="k">Plan</td><td>Set goals and create a plan for improvement</td><td>Set the goal &#8220;reduce the bounce rate by 10%&#8221; and plan a redesign of the home page</td></tr>'
        '<tr><td class="k">Do</td><td>Execute according to the plan</td><td>Change the design of the home page</td></tr>'
        '<tr><td class="k">Check</td><td>Measure results and evaluate how far the goal was reached</td><td>Measure the bounce rate after the change: was the 10% reduction reached?</td></tr>'
        '<tr><td class="k">Act</td><td>Based on the evaluation, consider the next measures</td><td>If the effect is enough, continue; if not, try the headings or image placement next</td></tr></table>'
        '<p>The important point: not to aim for completion in one round, but to improve gradually through repetition. The '
        'Arabic book: Check compares the result with the starting point and the goal; Act keeps or widens what worked, or '
        'changes the plan; a change may be small or large, depending on the goal and the evidence.</p>'
        '<div class="summary hw"><p><b>Pause &amp; think.</b> Which step tells you whether your change worked? Check &mdash; you '
        'measure the result. Why change one thing at a time? So that at Check you know which change made the difference.</p></div>'))
    # slides 10-11: run the PDCA loop, which PDCA step
    p.append(page(
        '<h2>Run the PDCA loop &middot; the club&#8217;s event page</h2>'
        '<p>12 sign-ups in every 100 visits; goal: 20. One change per round.</p>'
        '<table><tr><th style="width:12%">Round</th><th>Plan: one change</th><th style="width:14%">Check</th><th style="width:28%">Act</th></tr>'
        '<tr><td>1</td><td>A big moving photo banner</td><td>10</td><td>undo it: it made things worse</td></tr>'
        '<tr><td>2</td><td>A shorter form: 3 boxes, not 8</td><td>18</td><td>keep it; not at 20 yet</td></tr>'
        '<tr><td>3</td><td>A big Sign up button at the top</td><td>22</td><td>keep it: goal reached &mdash; set a new goal</td></tr></table>'
        '<h2>Which PDCA step?</h2>'
        '<table><tr><th>Action</th><th style="width:16%">Step</th></tr>'
        '<tr><td>Set the goal &#8220;reduce the bounce rate by 10%&#8221; and plan a new home page</td><td>Plan</td></tr>'
        '<tr><td>Change the design of the home page, as planned</td><td>Do</td></tr>'
        '<tr><td>Measure the bounce rate after the change and compare it with the goal</td><td>Check</td></tr>'
        '<tr><td>It worked only a little, so plan to move the headings and pictures next</td><td>Act</td></tr>'
        '<tr><td>Count how many of ten classmates find Sign up in five seconds, after the change</td><td>Check</td></tr>'
        '<tr><td>The new button raised sign-ups from 40% to 50%: keep it on every page</td><td>Act</td></tr>'
        '<tr><td>Decide the goal &#8220;8 of 10 students find Sign up in five seconds&#8221;</td><td>Plan</td></tr>'
        '<tr><td>Upload the new, shorter form to the site</td><td>Do</td></tr></table>'))
    # slides 13-16: design thinking, the five steps, which step, worked example
    p.append(page(
        '<h2>Part 2 &middot; Design thinking</h2>'
        + dg(DTHINK)
        + term('design thinking', 'A way of thinking that leads to discovering problems and generating solutions from the '
               'perspective of the user, in five steps. Based on the test, you may go back to Empathize or Define.',
               'طريقة مرنة لفهم المشكلة من منظور المستخدم وتجربة حلول؛ وممكن نرجع بين الخطوات.')
        + '<table><tr><th style="width:18%">Step</th><th style="width:44%">Description</th><th>The club&#8217;s page</th></tr>'
        '<tr><td class="k">1 Empathize</td><td>Put yourself in the user&#8217;s position; understand their challenges and needs (observation, questions, research)</td><td>watch five students try to sign up on their phones</td></tr>'
        '<tr><td class="k">2 Define</td><td>From what you learned, clarify the problem to be solved</td><td>&#8220;students on phones cannot find Sign up&#8221;</td></tr>'
        '<tr><td class="k">3 Ideate</td><td>Generate many ideas to solve the problem</td><td>twenty ideas in ten minutes</td></tr>'
        '<tr><td class="k">4 Prototype</td><td>Quickly create a prototype from the ideas</td><td>a paper sketch with a big button at the top</td></tr>'
        '<tr><td class="k">5 Test</td><td>Have users try it; collect their feedback</td><td>five students try the sketch</td></tr></table>'
        '<table><tr><th>Worked example &middot; statement</th><th style="width:30%">Answer</th></tr>'
        '<tr><td>The PDCA cycle repeats Plan &rarr; Do &rarr; Check &rarr; Act.</td><td>True</td></tr>'
        '<tr><td>Design thinking solves problems from the developer&#8217;s perspective.</td><td><b>False</b> &mdash; the user&#8217;s</td></tr>'
        '<tr><td>In A/B testing, change only one element at a time.</td><td>True</td></tr>'
        '<tr><td>The PDCA cycle is complete after one execution.</td><td><b>False</b> &mdash; it is repeated</td></tr></table>'))
    # slides 17-21: A/B testing, two key points, run an A/B test, try, exam warning
    p.append(page(
        '<h2>Part 3 &middot; A/B testing</h2>'
        + dg(ABRB)
        + term('A/B testing', 'Two patterns, A and B, are prepared, each is shown to real users, and the data decides which is '
               'more effective. e.g., a red Buy button (A) against a blue one (B).',
               'مقارنة نسختين A و B بمقياس محدد من الأول، والزوار بيتوزّعوا عشوائيًا قدر الإمكان.')
        + '<table><tr><th style="width:42%">Key point</th><th>Why</th></tr>'
        '<tr><td class="k">Change only one element at a time</td><td>if several change, you cannot tell which change produced the effect</td></tr>'
        '<tr><td class="k">Decide only after enough data</td><td>with a few visitors, chance can pick the &#8220;winner&#8221;</td></tr></table>'
        '<p>The Arabic book adds: decide the metric and the analysis plan before the test; split users or visits between A and '
        'B as randomly as possible; a bundle of changes measures the bundle, not each element.</p>'
        '<table><tr><th>Run an A/B test (true rates: A 10%, B 13%)</th><th style="width:30%">What you see</th></tr>'
        '<tr><td>20 visitors each, several runs</td><td>the winner changes from run to run</td></tr>'
        '<tr><td>1,000 visitors each</td><td>B wins almost every time</td></tr></table>'
        '<table><tr><th>Looks right, but is wrong</th><th style="width:40%">Why</th></tr>'
        '<tr><td>Change several elements at once in an A/B test.</td><td>You cannot tell which one worked.</td></tr>'
        '<tr><td>A perfect first website needs no improvement.</td><td>Improve gradually by repeating.</td></tr>'
        '<tr><td>All improvements should be done with A/B testing alone.</td><td>PDCA and design thinking matter too.</td></tr></table>'))
    # slides 22-25: exam-style, engineer, new context, reflect
    p.append(page(
        '<div class="summary"><p><b>Exam-style question &middot; 6 marks.</b> Explain why a website team improves in repeated PDCA '
        'cycles instead of trying to build a perfect site in one go. Refer to: measuring results and acting on them.</p>'
        '<p class="ar">خطة الإجابة: أول نسخة تخمين؛ خطّط هدف، نفّذ تغيير، قيس النتيجة بالهدف، تصرّف: ثبّت اللي نجح أو غيّر الخطة، وكرّر.</p></div>'
        '<h2>Think as an engineer &middot; the club&#8217;s event page</h2>'
        '<div class="summary hw"><p>1 &middot; Check first: measure a starting number (how many of ten classmates find Sign up in '
        'five seconds). 2 &middot; Plan one change for one group (e.g. small phones), with a goal as a number (&#8220;8 of 10&#8221;). '
        '3 &middot; Do, Check, Act &mdash; and choose one element for an A/B test, saying why only that one.</p>'
        '<p class="ar">تلميح: ابدأ من رقمك المقاس، واختار عائق واحد، وخطّط لإصلاح واحد، وكرّر — متغيّرش كل حاجة مرة واحدة.</p></div>'
        '<h2>In a new context &middot; a Buy button nobody clicks</h2>'
        '<table><tr><th style="width:28%">Describe&#8230;</th><th>One answer</th></tr>'
        '<tr><td class="k">one A/B test</td><td>A: the grey button; B: the same button in a bright colour; visits split at random</td></tr>'
        '<tr><td class="k">one PDCA loop</td><td>Plan the goal (clicks from 2% to 4%), Do the test, Check the clicks, Act: keep the winner, plan the next change</td></tr>'
        '<tr><td class="k">the number</td><td>the click rate on Buy (or the conversion rate)</td></tr></table>'
        '<h2>Reflect &amp; challenge</h2>'
        '<div class="summary hw"><p>Which one small change would help most on a website you use, and how would you measure it? '
        'With only one A/B test this month on the event page: which element, which option will win and why, and what number '
        'would prove you right or wrong?</p></div>'))
    # slides 26-27: unit 4, key takeaway
    p.append(page(
        '<h2>Unit 4 &middot; the whole picture</h2>'
        + dg(UNIT4)
        + '<p>Each lesson of Unit 4 is one step of making a website for people: choose the right medium (4-1), design it for the '
        'user (4-2), evaluate it with numbers and voices (4-3), and improve it in loops (4-4) &mdash; which sends you back to design.</p>'
        '<table><tr><th style="width:12%">Lesson</th><th>Remember</th></tr>'
        '<tr><td class="k">4-1</td><td>No medium is best for everything: match the medium to the purpose and audience, and combine media.</td></tr>'
        '<tr><td class="k">4-2</td><td>Persona (who) &rarr; wireframe (where) &rarr; CRAP (make it clear) &rarr; UCD (decide for the user).</td></tr>'
        '<tr><td class="k">4-3</td><td>Quantitative (PV, bounce rate, CVR) shows how much; qualitative shows why. Combine both.</td></tr>'
        '<tr><td class="k">4-4</td><td>Improve in loops: PDCA, design thinking from the user&#8217;s side, A/B testing for one change.</td></tr></table>'
        '<h2>Key takeaway &middot; lesson 4-4</h2><div class="summary">'
        '<p>Improve in loops: PDCA (Plan, Do, Check, Act) for continuous improvement, design thinking (Empathize, Define, Ideate, '
        'Prototype, Test) from the user&#8217;s side, and A/B testing to settle one change with data.</p>'
        '<p class="ar">حسّن في دورات: PDCA، والتفكير التصميمي من جانب المستخدم، واختبار A/B لحسم تغيير واحد بالبيانات.</p></div>'))
    # slides 28-32: Qureo 46
    p.append(page(
        '<h2>Part 5 &middot; On the platform: functions, for of, % (Qureo chapter 46)</h2>'
        '<div class="fcrow"><div>'
        + code('function isEven(n) {\n  return n % 2 === 0;\n}\n\nlet numbers = [3, 8, 5];\nfor (let n of numbers) {\n  if (isEven(n)) {\n    console.log(n + " is even");\n  } else {\n    console.log(n + " is odd");\n  }\n}')
        + '</div><div><table><tr><th>n</th><th>isEven(n)</th><th>Prints</th></tr>'
        '<tr><td>3</td><td>false</td><td>3 is odd</td></tr><tr><td>8</td><td>true</td><td>8 is even</td></tr>'
        '<tr><td>5</td><td>false</td><td>5 is odd</td></tr></table>'
        '<p><b>return</b> gives the function&#8217;s answer back to the place that called it.</p></div></div>'
        '<div class="fcrow"><div>'
        + code('function total(prices) {\n  let sum = 0;\n  for (let p of prices) {\n    sum = sum + p;\n  }\n  return sum;\n}\n\nconsole.log(total([10, 25, 5]));')
        + '<p>Prints <b>40</b>.</p></div><div>'
        + code('function lastDigit(n) {\n  return n % 10;\n}\n\nlet years = [2024, 2026, 1999];\nfor (let y of years) {\n  console.log(lastDigit(y));\n}')
        + '<p>Prints <b>4</b>, <b>6</b>, <b>9</b>. Without return: undefined, three times.</p></div></div>'))
    # slides 33-37: Qureo 47
    p.append(page(
        '<h2>Part 6 &middot; On the platform: switch (2), and the ! sign (Qureo chapter 47)</h2>'
        '<div class="fcrow"><div>'
        + code('let day = "Sat";\n\nswitch (day) {\n  case "Fri":\n  case "Sat":\n    console.log("Weekend: rest");\n    break;\n  case "Sun":\n  case "Mon":\n  case "Tue":\n  case "Wed":\n  case "Thu":\n    console.log("School day");\n    break;\n  default:\n    console.log("Not a day");\n}')
        + '</div><div><p>Cases written one under the other, with nothing between them, run the <b>same</b> block. &#8220;Fri&#8221; '
        'has no lines of its own, so it carries on into &#8220;Sat&#8221;&#8217;s lines &mdash; on purpose.</p>'
        '<table><tr><th>day</th><th>Prints</th></tr><tr><td>"Sat", "Fri"</td><td>Weekend: rest</td></tr>'
        '<tr><td>"Mon"</td><td>School day</td></tr><tr><td>"Holiday"</td><td>Not a day</td></tr></table></div></div>'
        '<div class="fcrow"><div>'
        + code('let loggedIn = false;\n\nif (!loggedIn) {\n  console.log("Please log in");\n}\n\nconsole.log(!true);\nconsole.log(!(5 > 3));')
        + '<p>Prints <b>Please log in</b>, <b>false</b>, <b>false</b>.</p></div><div>'
        '<table><tr><th>Code</th><th>Gives</th></tr>'
        '<tr><td class="k">!true</td><td>false</td></tr><tr><td class="k">!false</td><td>true</td></tr>'
        '<tr><td class="k">!(3 === 3)</td><td>false</td></tr><tr><td class="k">!(10 &lt; 2)</td><td>true</td></tr>'
        '<tr><td class="k">!isEven(4)</td><td>false</td></tr><tr><td class="k">7 !== 7</td><td>false</td></tr></table></div></div>'))
    # slides 38-41: Qureo 48, quick-fire, what we learned
    p.append(page(
        '<h2>Part 7 &middot; Review of chapters 46-47 (Qureo chapter 48)</h2>'
        '<div class="fcrow"><div>'
        + code('function isWeekend(day) {\n  switch (day) {\n    case "Fri":\n    case "Sat":\n      return true;\n    default:\n      return false;\n  }\n}\n\nlet days = ["Thu", "Fri", "Sat", "Sun"];\nfor (let d of days) {\n  if (!isWeekend(d)) {\n    console.log(d + ": school");\n  } else {\n    console.log(d + ": rest");\n  }\n}')
        + '</div><div><p>Prints <b>Thu: school</b>, <b>Fri: rest</b>, <b>Sat: rest</b>, <b>Sun: school</b>. No break after '
        'return: return already leaves the function.</p>'
        '<table><tr><th>Quick-fire</th><th style="width:34%">Answer</th></tr>'
        '<tr><td>Gives a function&#8217;s answer back</td><td>return</td></tr>'
        '<tr><td>isEven(9) / !isEven(9)</td><td>false / true</td></tr>'
        '<tr><td>Two cases, one under the other</td><td>the same block</td></tr></table></div></div>'
        '<h2>What we learned</h2><div class="summary">'
        '<p>PDCA: Plan (goal, plan), Do (change), Check (measure against the goal), Act (keep it or change the plan) &mdash; '
        'repeated. Design thinking: Empathize, Define, Ideate, Prototype, Test &mdash; from the user&#8217;s side, back and forth. '
        'A/B testing: two versions to real users; change one element; decide after enough data.</p>'
        '<p>A function can return true or false; switch cases can share a block; ! means not.</p></div>'))
    p.append(page('<h2>Class work</h2><p class="ar">شغل الحصة — نحل دول سوا.</p>'
                  + exercise(1, 1) + exercise(2, 2)))
    p.append(page('<h2>Class work</h2><p class="ar">كمّل مع زميلك.</p>'
                  + exercise(3, 3)))
    p.append(page('<h2>Class work &middot; on the platform</h2><p class="ar">اقرا الكود وجاوب.</p>'
                  + exercise(4, 4)))
    p.append(page('<h2>Class work &middot; on the platform</h2><p class="ar">اقرا الكود وجاوب.</p>'
                  + exercise(5, 5)))
    p.append(page('<h2>Class work &middot; on the platform</h2><p class="ar">اقرا الكود وجاوب.</p>'
                  + exercise(6, 6)))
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
        out.append('<ul>' + ''.join('<li' + anscode(str(x)) + '>' + esc(str(x)) + '</li>' for x in a) + '</ul>')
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
    ('class', [1, 2, 3]), ('class', [4, 5]), ('class', [6]),
    # in HOMEWORK order, so the key reads 1, 2, 3 ... exactly as the
    # student's sheet does; check_key_order() below enforces it
    ('hw', [7, 8, 9, 10]), ('hw', [11, 12, 13]), ('hw', [14, 15]),
    ('hw', [16, 17]), ('hw', [18, 19]), ('hw', [20, 21]), ('hw', [22, 23]), ('hw', [24]),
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
                     '<div class="src">' + esc(EX[n]['src']) + '</div>' + code_block(EX[n])
                     + '<div class="key">' + answer_html(n) + '</div></div>')
        pages.append(page(''.join(b)))
    return head + ''.join(pages) + tail


# ------------------------------------------------------------ model answers
# For the students, not the teacher: full sentences they can learn from, each
# with an Arabic line saying why -- no marking points. It lives in _teacher/
# so it has no public URL before the homework is in; the teacher prints it
# and hands it out afterwards. Numbered exactly as the student's own sheets.
MODEL_PAGES = [
    ('class', [1]), ('class', [2, 3]), ('class', [4]), ('class', [5]), ('class', [6]),
    ('hw', [7, 8, 9]), ('hw', [10, 11, 12]), ('hw', [13, 14]), ('hw', [15, 16]), ('hw', [17, 18]),
    ('hw', [19, 20]), ('hw', [21]), ('hw', [22, 23]), ('hw', [24]),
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
                + '<p class="mq-a' + (' anscode' if anscode(r['a']) else '') + '">' + esc(r['a']) + '</p><p class="ar">' + esc(r['ar']) + '</p>'
                for r in DATA['MODEL'][str(n)])
            b.append('<div class="ex"><div class="exhead"><span class="exn">' + str(i) + '</span>'
                     '<span class="exq">' + esc(EX[n]['prompt']) + '</span></div>' + code_block(EX[n])
                     + '<div class="key">' + rows + '</div></div>')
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
    L15 = "Lecture 15 %s — " + TITLE
    outs = [
        (ROOT / 'lecture15/handout/index.html', booklet(head, tail), L15 % "Booklet"),
        (ROOT / 'lecture15/homework/index.html', homework(head, tail), L15 % "Homework"),
        (ROOT / 'lecture15/_teacher/answer-key.html', key(head, tail), L15 % "Answer Key"),
        (ROOT / 'lecture15/_teacher/model-answers.html', model_answers(head, tail), L15 % "Model Answers"),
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
