#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Lecture 14's printed material.

    python scripts/build_lecture14.py

Writes:
    lecture14/handout/index.html            student booklet: lesson 4-3 + Qureo 43-45 + class work
    lecture14/homework/index.html           take-home exercises
    lecture14/_teacher/answer-key.html      key to the class work and homework
    lecture14/_teacher/model-answers.html   the students' model answers

Content comes from lecture14/_teacher/exercises.json, which lives under
_teacher/ on purpose: Jekyll does not serve underscore-prefixed paths, and
this script is itself unpublished (scripts/ is excluded in _config.yml).

Lesson 4-3, Methods for Evaluating Websites: the English textbook pp. 88-94,
the Arabic textbook's lesson 4-3 where it goes further, and the ministry's
assessment book for the lesson. Then Qureo chapters 43 CSS (3), 44 Website
creation and 45 (review of 43-44). A longer lecture: six class exercises,
not four (the IN_CLASS patch below). Every exercise names its source. An
exercise may carry `code`, printed as a code box (the PATCHES below).

Derived from build_lecture5.py: the same helpers, homework, key and model
answer code, with this lecture's constants, booklet and page plans. Every
printed document is one section.sheet per A4 page; the page lists below are
checked by rendering each sheet on its own.
"""
import io, json, re
from html import escape as esc
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = ROOT / "lecture14" / "_teacher"
DATA = json.loads((T / "exercises.json").read_text(encoding="utf-8"))
EX = {x["n"]: x for x in DATA["SHEET"]["parts"][0]["exercises"]}

TITLE = "Is the website working?"
ACCENT = "#2A4D8F"

# Class work: the book's Worked Example and Try, all quick to mark together.
IN_CLASS = [1, 2, 3, 4, 5, 6]

HW_SECTIONS = [
    ("Part 1 &middot; Evaluation methods and indicators",
     "الجزء الأول — طرق التقييم والمؤشرات",
     # the first sheet also carries the masthead and the intro box
     [[7], [8], [9], [10], [11], [12], [13]]),
    ("Part 2 &middot; Explain it",
     "الجزء التاني — اشرح",
     [[14], [15, 16]]),
    ("Part 3 &middot; Apply it",
     "الجزء التالت — طبّق",
     [[17], [18, 19]]),
    ("Part 4 &middot; On the platform: CSS and website creation",
     "الجزء الرابع — على المنصة: CSS وإنشاء موقع",
     [[20], [21], [22], [23]]),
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
    src = (ROOT / "scripts" / "build_lecture14_slides.py").read_text(encoding="utf-8")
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
    t = (t.replace("__LECTURE_NUM__", "14").replace("__TITLE_HTML__", esc(TITLE))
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
            ' &middot; Lecture 14</div><div class="namebox"><div><span>Name</span><i></i></div>'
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
                '<p>Learn the two kinds of evaluation first: qualitative (usability testing, interviews, heuristic evaluation) '
                'shows why; quantitative (web analytics, A/B testing) shows how much. Then the three indicators and how to work '
                'them out: PV, the bounce rate and the conversion rate, with their limits; and the three heuristics. On the '
                'platform: margin and padding, .class and #id, width and margin: auto; and a page made of header, nav, main, '
                'section and footer, with links and alt text.</p>'
                '<p class="ar">احفظ نوعين التقييم: النوعي (ليه) والكمّي (قد إيه)، والمؤشرات التلاتة وإزاي تحسبها، والقواعد الإرشادية التلاتة. '
                'وعلى المنصة: margin و padding و class و id، وأجزاء الصفحة واللينكات و alt.</p></div>')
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
    The demos print as tables and as the code students typed. The title and
    the exam QR have no page."""
    QUALQUANT, ABTEST, FUNNEL = slide_svg("QUALQUANT"), slide_svg("ABTEST"), slide_svg("FUNNEL")
    HEUR, BOTH, BOXMODEL, SITE = slide_svg("HEUR"), slide_svg("BOTH"), slide_svg("BOXMODEL"), slide_svg("SITE")

    def code(t):
        return '<div class="code">' + esc(t) + '</div>'

    p = []
    # slides 2-7: recap, unit 4, the hook, the guiding question, the map, explore
    p.append(page(
        masthead('Student Booklet')
        + '<h2>Before we start &middot; lesson 4-2 and Qureo 40-42</h2>'
        '<table><tr><th style="width:28%">Word</th><th>Meaning</th></tr>'
        '<tr><td class="k">Persona / wireframe</td><td>one typical user, built on data / where things go, before any colour</td></tr>'
        '<tr><td class="k">CRAP</td><td>contrast highlights, repetition unifies, alignment orders, proximity groups</td></tr>'
        '<tr><td class="k">UCD</td><td>start from the user, test with users, improve &mdash; usability and accessibility</td></tr>'
        '<tr><td class="k">const / while</td><td>a value that cannot change / repeat while a condition is true</td></tr></table>'
        '<p><b>Unit 4 &middot; Web and Media Design.</b> 4-1 Types and characteristics of media (done) &middot; 4-2 Information '
        'design and user experience (done) &middot; <b>4-3 Methods for evaluating websites (today)</b> &middot; 4-4 The iterative '
        'improvement process (next).</p>'
        '<h2>Watch them, or count them?</h2>'
        '<p>How do you know whether a website works well for its users? You can watch real users try it and ask what confuses '
        'them &mdash; that is qualitative evaluation. Or you can count how many people visit, how long they stay, and how many '
        'buy &mdash; that is quantitative evaluation. Numbers tell you how much is happening; users&#8217; voices tell you why. '
        'The best teams use both, together with expert checks, to see a site clearly and improve it.</p>'
        '<div class="summary"><p><b>Today&#8217;s question.</b> How can a website be evaluated, and why is it useful to combine '
        'numbers with users&#8217; voices?</p>'
        '<p class="ar">إزاي نقدر نقيّم موقع إلكتروني، وليه مفيد نجمع بين الأرقام وآراء المستخدمين؟</p></div>'))
    # slides 8-9 and 11: two kinds, the book's table, A/B testing
    p.append(page(
        '<h2>Part 1 &middot; Qualitative and quantitative evaluation</h2>'
        + dg(QUALQUANT)
        + '<table><tr><th style="width:15%">Method</th><th style="width:40%">Description (purpose)</th><th>Specific techniques</th></tr>'
        '<tr><td class="k">Qualitative</td><td>Explore in depth the reasons behind users&#8217; thinking and behaviour; evaluate what cannot be expressed in numbers.</td>'
        '<td>Usability testing: observe actual use to find points that are hard to use. Interviews: hear users&#8217; direct voices, needs and dissatisfactions.</td></tr>'
        '<tr><td class="k">Quantitative</td><td>Use numerical data such as access counts and time; evaluate the current state objectively and statistically.</td>'
        '<td>Web analytics: analyse metrics such as PV and time spent. A/B testing: compare two options to see which gives better results.</td></tr></table>'
        '<p>Qualitative suits &#8220;why is it hard to use?&#8221;; quantitative suits &#8220;how much is it used?&#8221;. The Arabic '
        'book: one study may combine both.</p>'
        + dg(ABTEST)))
    # slides 12-15: web analytics, the indicators, read the numbers, the Arabic book
    p.append(page(
        '<h2>Part 2 &middot; Major indicators in web analytics</h2>'
        + term('web analytics', 'Analysing how a website is accessed, with numbers &mdash; the central method of quantitative '
               'evaluation for websites.', 'جمع وقياس وتحليل بيانات استخدام الموقع؛ وأسماء المقاييس وطرق حسابها بتختلف حسب الأداة.')
        + dg(FUNNEL)
        + '<table><tr><th style="width:18%">Indicator</th><th style="width:40%">Meaning</th><th>What it tells you</th></tr>'
        '<tr><td class="k">PV (page view)</td><td>The total number of times a page has been viewed.</td><td>How widely the site is seen and how much exposure it gets.</td></tr>'
        '<tr><td class="k">Bounce rate</td><td>The proportion of visits that ended after viewing only the first page.</td><td>Whether the page matched users&#8217; expectations and led them further.</td></tr>'
        '<tr><td class="k">Conversion rate (CVR)</td><td>The proportion of visits that achieved a target action (purchase, registration&#8230;).</td><td>How much the site contributes to its goal.</td></tr></table>'
        '<table><tr><th style="width:18%">Indicator</th><th>The Arabic book adds</th></tr>'
        '<tr><td class="k">PV</td><td>counts repeat views too: it is not the number of different people</td></tr>'
        '<tr><td class="k">Bounce rate</td><td>each tool defines it its own way &mdash; read the tool&#8217;s definition; it does not explain the cause on its own</td></tr>'
        '<tr><td class="k">CVR</td><td>say what you divide by (users or visits) and how; the target depends on the site&#8217;s goal</td></tr></table>'))
    # slides 14, 16-17: one day of visits, work it out, high PV low CVR
    p.append(page(
        '<h2>Read the numbers &middot; one day at a small bookshop</h2>'
        '<table><tr><th style="width:14%">Visit</th><th>Pages viewed</th><th style="width:16%">Pages</th></tr>'
        '<tr><td>1</td><td>Home</td><td>1</td></tr><tr><td>2</td><td>Home, Book, Cart, Pay &#10003;</td><td>4</td></tr>'
        '<tr><td>3</td><td>Book</td><td>1</td></tr><tr><td>4</td><td>Home, Book</td><td>2</td></tr>'
        '<tr><td>5</td><td>Home, Book, Cart</td><td>3</td></tr><tr><td>6</td><td>Home</td><td>1</td></tr>'
        '<tr><td>7</td><td>Home, Book, Book, Cart, Pay &#10003;</td><td>5</td></tr><tr><td>8</td><td>Book, Cart</td><td>2</td></tr>'
        '<tr><td>9</td><td>Home</td><td>1</td></tr><tr><td>10</td><td>Home, Book</td><td>2</td></tr></table>'
        '<p><b>PV</b> = 1 + 4 + 1 + 2 + 3 + 1 + 5 + 2 + 1 + 2 = <b>22</b> (repeats count). <b>Bounce rate</b> = 4 of 10 visits ended '
        'after the first page = <b>40%</b>. <b>CVR</b> = 2 of 10 visits reached Pay = <b>20%</b>.</p>'
        '<table><tr><th>A school trip page, one week</th><th style="width:34%">Answer</th></tr>'
        '<tr><td>200 visits; 80 ended after the first page. Bounce rate?</td><td>80 &divide; 200 = 40%</td></tr>'
        '<tr><td>10 of the 200 visits ended with a registration. CVR?</td><td>10 &divide; 200 = 5%</td></tr>'
        '<tr><td>PV is 900. Did 900 people see the page?</td><td>Not necessarily: PV is not people</td></tr></table>'
        '<div class="summary hw"><p><b>High PV, low CVR:</b> many people arrive, but few complete the purchase. The numbers '
        'point to where to look, not why &mdash; a qualitative method (a usability test or an interview) finds the reason.</p></div>'))
    # slides 19-21: heuristic evaluation, three heuristics, spot the problem
    p.append(page(
        '<h2>Part 3 &middot; Heuristic evaluation</h2>'
        + dg(HEUR)
        + term('heuristic evaluation', 'Experts find problems in a website&#8217;s UI (user interface) using rules of thumb '
               '(heuristics). A form of qualitative evaluation, used with usability testing to find the causes of usability problems.',
               'مراجعة بيعملها خبراء لواجهة المستخدم بقواعد عملية؛ وهو تقييم نوعي.')
        + '<table><tr><th style="width:24%">Heuristic</th><th style="width:38%">The expert asks</th><th>For example</th></tr>'
        '<tr><td class="k">Consistency</td><td>Are the design and actions the same across the site?</td><td>the same button style and words on every page</td></tr>'
        '<tr><td class="k">Error prevention</td><td>Does the design make it hard for users to make mistakes?</td><td>asking before deleting; choosing a date, not typing it</td></tr>'
        '<tr><td class="k">Visibility of system status</td><td>Does the user always see what the system is doing?</td><td>a &#8220;Sending&#8230;&#8221; bar; a clear input-error message</td></tr></table>'
        '<p>The Arabic book: these are three examples used in this lesson; experts use more.</p>'
        '<table><tr><th>Spot the problem &middot; a booking form</th><th style="width:30%">Heuristic</th></tr>'
        '<tr><td>&#8220;Next&#8221; in step 1, a grey &#8220;continue&#8221; in step 2. Fix: one style, one word.</td><td>Consistency</td></tr>'
        '<tr><td>&#8220;Delete my booking&#8221; next to Book, same colour, no question. Fix: move it, change it, ask first.</td><td>Error prevention</td></tr>'
        '<tr><td>After Book, nothing shows what happened. Fix: &#8220;Booking&#8230;&#8221;, then &#8220;&#10003; Booked&#8221;.</td><td>Visibility of system status</td></tr></table>'))
    # slides 18, 23 and 10: the worked example, numbers or words, how much or why
    p.append(page(
        '<h2>Check yourself &middot; worked example, and numbers or words</h2>'
        '<table><tr><th>Worked example &middot; statement</th><th style="width:30%">Answer</th></tr>'
        '<tr><td>Qualitative evaluation uses numerical data to evaluate quantitatively.</td><td><b>False</b> &mdash; that is quantitative</td></tr>'
        '<tr><td>PV is an indicator showing the number of times a page has been viewed.</td><td>True</td></tr>'
        '<tr><td>The bounce rate shows the proportion of visits that achieved a target action.</td><td><b>False</b> &mdash; that is CVR</td></tr>'
        '<tr><td>Heuristic evaluation: experts identify UI problems based on rules of thumb.</td><td>True</td></tr></table>'
        + '<table><tr><th>Method</th><th style="width:34%">Relies on</th><th style="width:20%">Kind</th></tr>'
        '<tr><td>Usability testing</td><td>watching what users do</td><td>qualitative</td></tr>'
        '<tr><td>Interviews</td><td>users&#8217; own words</td><td>qualitative</td></tr>'
        '<tr><td>Heuristic evaluation</td><td>experts and rules of thumb</td><td>qualitative</td></tr>'
        '<tr><td>Web analytics, A/B testing</td><td>numbers</td><td>quantitative</td></tr></table>'
        + '<table><tr><th>Method</th><th style="width:22%">Kind</th></tr>'
        '<tr><td>Watch five students look for the exam timetable</td><td>Qualitative</td></tr>'
        '<tr><td>Count how many times the home page was viewed</td><td>Quantitative</td></tr>'
        '<tr><td>Ask parents what annoys them about the results page</td><td>Qualitative</td></tr>'
        '<tr><td>Show a green and a grey Buy button to two halves of the visitors</td><td>Quantitative</td></tr></table>'))
    # slides 24-26, 29: combine both, exam-style, the engineer, exam warning
    p.append(page(
        '<h2>Part 4 &middot; Combine both</h2>'
        + dg(BOTH)
        + '<p>Numbers reveal what is happening, but not why; users&#8217; voices and expert checks reveal the causes. The Arabic book: '
        'a number alone does not explain the cause, and a few users watched do not always stand for all users &mdash; so one study '
        'often combines both kinds of evidence.</p>'
        '<div class="summary"><p><b>Exam-style question &middot; 6 marks.</b> Explain why a website team should use both '
        'qualitative and quantitative evaluation rather than only one. Refer to: what numbers show and what users&#8217; voices show.</p>'
        '<p class="ar">خطة الإجابة: الأرقام بتقول قد إيه وفين بس مش ليه؛ آراء المستخدمين بتقول ليه بس شوية ناس مش الكل؛ مع بعض التقييم أدقّ.</p></div>'
        '<h2>Think as an engineer &middot; a small online bookstore</h2>'
        '<div class="summary hw"><p>1 &middot; Ask five classmates to visit an online shop; record one number (pages viewed) and one '
        'confusing thing for each. 2 &middot; PV is high, CVR very low: what might it mean, and which method tells you why? Name one '
        'customer the numbers may hide. 3 &middot; Which two methods should the shop use first? Two reasons from your table.</p></div>'
        '<table><tr><th>Looks right, but is wrong</th><th style="width:42%">Why</th></tr>'
        '<tr><td>Interviews are a quantitative method.</td><td>They hear users&#8217; voices: qualitative.</td></tr>'
        '<tr><td>PV is the number of people who visited.</td><td>It counts views, repeats too.</td></tr>'
        '<tr><td>The bounce rate shows who reached the target action.</td><td>That is the conversion rate.</td></tr>'
        '<tr><td>Heuristic evaluation is quantitative, because experts do it.</td><td>It is qualitative.</td></tr></table>'))
    # slides 27-28, 30: new context, reflect, key takeaway
    p.append(page(
        '<h2>In a new context &middot; a school site that people leave</h2>'
        '<table><tr><th style="width:34%">Name&#8230;</th><th>One answer</th></tr>'
        '<tr><td class="k">a quantitative indicator</td><td>the bounce rate (high)</td></tr>'
        '<tr><td class="k">a qualitative method</td><td>a usability test: watch five parents look for what they came for</td></tr>'
        '<tr><td class="k">a likely fix, to test</td><td>put the most wanted links on the first page, then measure the bounce rate again</td></tr></table>'
        '<h2>Reflect &amp; challenge</h2>'
        '<div class="summary hw"><p>If you could see only one metric for a site you use, would you choose PV, the bounce rate or CVR '
        '&mdash; and why? A page has a high bounce rate: design a short qualitative test that would reveal the cause, and say what '
        'you would change first.</p>'
        '<p class="ar">تلميح: ادّي تلات مستخدمين مهمة واحدة، وراقب من غير ما تتكلم، واكتب كل واحد وقف فين.</p></div>'
        '<h2>Key takeaway &middot; lesson 4-3</h2><div class="summary">'
        '<p>Quantitative (PV, bounce rate, CVR) shows how much; qualitative (usability tests, interviews, heuristic checks) shows '
        'why. Combine both to evaluate a site clearly.</p>'
        '<p class="ar">الكمّي بيوضّح قد إيه، والنوعي بيوضّح ليه. اجمع بينهم.</p></div>'))
    # slides 31-35: Qureo 43, the box model, class and id
    p.append(page(
        '<h2>Part 5 &middot; On the platform: CSS (3) (Qureo chapter 43)</h2>'
        + dg(BOXMODEL)
        + '<p>Every element is a box. From the inside out: the <b>content</b>, <b>padding</b> (space inside the border), the '
        '<b>border</b>, and <b>margin</b> (space outside the border, between this box and the next).</p>'
        '<div class="fcrow"><div>'
        + code('<div class="card" id="top">Robot day</div>\n<div class="card">Chess club</div>\n<div class="card">Art club</div>\n\n<style>\n  .card {\n    border: 2px solid #2A4D8F;\n    margin: 10px;\n  }\n  #top {\n    background-color: gold;\n  }\n</style>')
        + '</div><div><table><tr><th style="width:30%">Selector</th><th>Styles</th></tr>'
        '<tr><td class="k">.card</td><td>every element with class="card" &mdash; many</td></tr>'
        '<tr><td class="k">#top</td><td>the one element with id="top" &mdash; one only</td></tr>'
        '<tr><td class="k">div</td><td>every div on the page</td></tr></table>'
        '<p>All three cards get a border; only Robot day turns gold.</p></div></div>'))
    # slides 32 and 36-38: a rule, width and centring, predict
    p.append(page(
        '<h2>A rule: which part, what, how</h2>'
        '<div class="fcrow"><div>'
        + code('button {\n  background-color: #2A4D8F;\n  color: white;\n  padding: 12px;\n  border: 2px solid black;\n  border-radius: 20px;\n}')
        + '</div><div><table><tr><th style="width:30%">Part</th><th>It means</th></tr>'
        '<tr><td class="k">button</td><td>the selector: which elements</td></tr>'
        '<tr><td class="k">padding</td><td>a property: what to change</td></tr>'
        '<tr><td class="k">12px</td><td>its value: how</td></tr></table></div></div>'
        '<h2>Width and centring</h2>'
        '<div class="fcrow"><div>'
        + code('.card {\n  width: 300px;\n  margin: 20px auto;\n  text-align: center;\n}')
        + '</div><div><table><tr><th style="width:42%">Property</th><th>It does</th></tr>'
        '<tr><td class="k">width: 300px</td><td>the box is 300 pixels wide</td></tr>'
        '<tr><td class="k">margin: 20px auto</td><td>20px above and below; the box is centred</td></tr>'
        '<tr><td class="k">text-align: center</td><td>the text inside is centred</td></tr></table></div></div>'
        '<table><tr><th>Predict</th><th style="width:36%">Answer</th></tr>'
        '<tr><td>Space between two cards</td><td>margin</td></tr>'
        '<tr><td>Space between a card&#8217;s border and its text</td><td>padding</td></tr>'
        '<tr><td>Ten buttons that must look the same</td><td>one class</td></tr>'
        '<tr><td>The selector for id="logo" / class="menu"</td><td>#logo / .menu</td></tr></table>'))
    # slides 39-43: Qureo 44, from wireframe to tags, three new tags, the library site, evaluate it
    p.append(page(
        '<h2>Part 6 &middot; On the platform: website creation (Qureo chapter 44)</h2>'
        + dg(SITE)
        + '<table><tr><th style="width:22%">Tag</th><th>It makes</th></tr>'
        '<tr><td class="k">&lt;a href="#hours"&gt;</td><td>a link; #hours jumps to the part with id="hours"</td></tr>'
        '<tr><td class="k">&lt;ul&gt; &lt;li&gt;</td><td>a list, one item per li</td></tr>'
        '<tr><td class="k">&lt;img src alt&gt;</td><td>a picture; alt is the text a screen reader reads, and shows if the picture cannot load (accessibility)</td></tr></table>'
        '<div class="fcrow"><div>'
        + code('<header>\n  <h1>Nile School Library</h1>\n</header>\n<nav>\n  <a href="#hours">Hours</a> |\n  <a href="#books">New books</a>\n</nav>\n<main>\n  <section id="hours">\n    <h2>Opening hours</h2>\n    <p>Sunday to Thursday, 8 am to 2 pm</p>\n  </section>\n  <section id="books">\n    <h2>New books</h2>\n    <ul>\n      <li>Stories of the Nile</li>\n      <li>Space for Kids</li>\n    </ul>\n  </section>\n</main>\n<footer>Nile School</footer>')
        + '</div><div><table><tr><th>Check it like an expert</th></tr>'
        '<tr><td><b>Consistency:</b> one rule for h2 styles every heading the same.</td></tr>'
        '<tr><td><b>Status:</b> after a menu link, the section&#8217;s heading is right at the top.</td></tr>'
        '<tr><td><b>Accessibility:</b> every picture has alt text.</td></tr>'
        '<tr><td><b>A number to watch:</b> the home page&#8217;s bounce rate.</td></tr></table></div></div>'))
    # slides 44-47: Qureo 45, the club site, quick-fire, what we learned
    p.append(page(
        '<h2>Part 7 &middot; Review of chapters 43-44 (Qureo chapter 45): the Science Club&#8217;s site</h2>'
        '<div class="fcrow"><div>'
        + code('<header>\n  <h1>Science Club</h1>\n</header>\n<nav>\n  <a href="#events">Events</a> |\n  <a href="#join">Join</a>\n</nav>\n<main>\n  <section id="events" class="box">\n    <h2>Events</h2>\n    <p>Robot day: Thursday, 2 pm</p>\n  </section>\n  <section id="join" class="box">\n    <h2>Join us</h2>\n    <button>Sign up</button>\n  </section>\n</main>\n<footer>Science Club</footer>')
        + '</div><div>'
        + code('<style>\n  header {\n    background-color: #2A4D8F;\n    color: white;\n    padding: 10px;\n  }\n  .box {\n    border: 2px solid #2A4D8F;\n    padding: 10px;\n    margin: 12px 0;\n  }\n  footer {\n    text-align: center;\n  }\n</style>')
        + '<p>One class for both sections and one rule for every button: consistency. A dark header: contrast.</p></div></div>'
        '<table><tr><th>Quick-fire</th><th style="width:36%">Answer</th></tr>'
        '<tr><td>Space outside the border</td><td>margin</td></tr>'
        '<tr><td>Style one element by its id</td><td>#id, e.g. #top</td></tr>'
        '<tr><td>margin: 0 auto with a width</td><td>centres the box</td></tr>'
        '<tr><td>The part of the page for the menu</td><td>&lt;nav&gt;</td></tr>'
        '<tr><td>The text a screen reader reads for a picture</td><td>alt</td></tr></table>'
        '<h2>What we learned</h2><div class="summary">'
        '<p>Qualitative evaluation (usability tests, interviews, heuristic evaluation) shows why; quantitative evaluation (web '
        'analytics, A/B testing) shows how much. PV counts every view; the bounce rate is the share of visits that ended after the '
        'first page; CVR is the share that reached the target action. Heuristics: consistency, error prevention, visibility of '
        'system status. Combine both.</p>'
        '<p>CSS: margin outside, padding inside; .class for many, #id for one. A site: header, nav, main, section, footer, links, alt.</p></div>'))
    p.append(page('<h2>Class work</h2><p class="ar">شغل الحصة — نحل دول سوا.</p>'
                  + exercise(1, 1) + exercise(2, 2)))
    p.append(page('<h2>Class work</h2><p class="ar">كمّل مع زميلك.</p>'
                  + exercise(3, 3)))
    p.append(page('<h2>Class work</h2><p class="ar">احسب المؤشرات.</p>'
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
    L14 = "Lecture 14 %s — " + TITLE
    outs = [
        (ROOT / 'lecture14/handout/index.html', booklet(head, tail), L14 % "Booklet"),
        (ROOT / 'lecture14/homework/index.html', homework(head, tail), L14 % "Homework"),
        (ROOT / 'lecture14/_teacher/answer-key.html', key(head, tail), L14 % "Answer Key"),
        (ROOT / 'lecture14/_teacher/model-answers.html', model_answers(head, tail), L14 % "Model Answers"),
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
