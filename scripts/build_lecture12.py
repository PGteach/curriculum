#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Lecture 12's printed material.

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
checked by rendering each sheet on its own.
"""
import io, json, re
from html import escape as esc
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = ROOT / "lecture12" / "_teacher"
DATA = json.loads((T / "exercises.json").read_text(encoding="utf-8"))
EX = {x["n"]: x for x in DATA["SHEET"]["parts"][0]["exercises"]}

TITLE = "Which medium fits the message?"
ACCENT = "#245C7A"

# Class work: the book's Worked Example and Try, all quick to mark together.
IN_CLASS = [1, 2, 3, 4, 5, 6]

HW_SECTIONS = [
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
    src = (ROOT / "scripts" / "build_lecture12_slides.py").read_text(encoding="utf-8")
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
    t = (t.replace("__LECTURE_NUM__", "12").replace("__TITLE_HTML__", esc(TITLE))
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
            ' &middot; Lecture 12</div><div class="namebox"><div><span>Name</span><i></i></div>'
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
                '<p>Learn the five media first: what each carries (TV video and audio, radio audio, newspaper text and images, '
                'website and SNS all of them) and which are one-way. Then the five strengths and three constraints of websites, '
                'and the four purposes: wide reach, detail, direct delivery, word of mouth. On the platform: switch, case, '
                'break and default, and the % operator: the remainder, <span style="white-space:nowrap">n % 2 === 0</span> for even.</p>'
                '<p class="ar">احفظ الوسائط الخمسة: كل واحدة بتنقل إيه، ومين اتجاه واحد. وبعدين نقاط قوة الموقع الخمسة وقيوده التلاتة، '
                'والأغراض الأربعة. وعلى المنصة: switch و case و break و default، و % باقي القسمة.</p></div>')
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
    MEDIA, DIRECTION, COMBINE = slide_svg("MEDIA"), slide_svg("DIRECTION"), slide_svg("COMBINE")
    SWITCHD, CANDY = slide_svg("SWITCHD"), slide_svg("CANDY")

    def code(t):
        return '<div class="code">' + esc(t) + '</div>'

    p = []
    # slides 2-7: recap, unit 4, the hook, the guiding question, the map, explore
    p.append(page(
        masthead('Student Booklet')
        + '<h2>Before we start &middot; lesson 3-3 and Qureo 34-36</h2>'
        '<table><tr><th style="width:30%">Word</th><th>Meaning</th></tr>'
        '<tr><td class="k">HTML / CSS / JavaScript</td><td>structure / appearance / behavior</td></tr>'
        '<tr><td class="k">Semantic HTML</td><td>tags that say what a part is: header, nav, main, footer</td></tr>'
        '<tr><td class="k">Responsive design</td><td>one page that fits every screen</td></tr></table>'
        '<h2>Unit 4 &middot; Web and Media Design</h2>'
        '<table><tr><th style="width:12%">Lesson</th><th>Title</th></tr>'
        '<tr><td class="k">4-1</td><td>Types and characteristics of media &mdash; today</td></tr>'
        '<tr><td class="k">4-2</td><td>Information design and user experience for websites</td></tr>'
        '<tr><td class="k">4-3</td><td>Methods for evaluating websites</td></tr>'
        '<tr><td class="k">4-4</td><td>The iterative improvement process for websites</td></tr></table>'
        '<h2>Why a website at all?</h2>'
        '<p>TV reaches millions at once, but only one way. Radio can be received almost anywhere, but conveys sound only. A '
        'newspaper lasts on paper without the Internet. A website combines text, images and video, updates at any time, and '
        'can even respond through forms &mdash; while SNS (social networking services) spreads news the fastest of all.</p>'
        '<div class="summary"><p><b>Today&#8217;s question.</b> What are the strengths and constraints of different media, and '
        'how do you choose the right one for a purpose and audience?</p>'
        '<p class="ar">إيه نقاط القوة والقيود في الوسائط المختلفة، وإزاي تختار الوسيلة المناسبة لغرض وجمهور معيّنين؟</p></div>'))
    # slides 8-10: five media, the explorer, the book's table
    p.append(page(
        '<h2>Part 1 &middot; Comparison of the characteristics of different media</h2>'
        + dg(MEDIA)
        + '<table><tr><th style="width:15%">Medium</th><th style="width:22%">Information conveyed</th><th>Characteristics</th></tr>'
        '<tr><td class="k">TV</td><td>Video + audio</td><td>Reaches many people simultaneously. Appeals to sight and hearing. One-way, from sender to receiver.</td></tr>'
        '<tr><td class="k">Radio</td><td>Audio</td><td>Appeals only to hearing. Can be received almost anywhere and alongside other tasks. One-way.</td></tr>'
        '<tr><td class="k">Newspaper</td><td>Text + images</td><td>Remains physically as a printed medium. Can be read without an Internet connection. One-way.</td></tr>'
        '<tr><td class="k">Website</td><td>Text + images + video + audio</td><td>Diverse information can be combined. Can be updated at any time. Basically one-way, but two-way interaction is possible through forms, comments, etc.</td></tr>'
        '<tr><td class="k">SNS</td><td>Text + images + video + audio</td><td>Highly effective at spreading information rapidly. Users can post and share information. Two-way.</td></tr></table>'
        '<p class="ar">الكتاب العربي: التلفزيون «عادةً» اتجاه واحد، والراديو بيتسمع وانت ماشي أو بتعمل حاجة تانية حسب التغطية ووسيلة الاستقبال.</p>'))
    # slides 11-13: one-way and two-way, which medium, pause and think
    p.append(page(
        '<h2>One-way or two-way?</h2>'
        + dg(DIRECTION)
        + term('one-way', 'From sender to receiver only: TV, radio, a newspaper.', 'اتجاه واحد: من المرسِل للمستقبِل بس.')
        + term('two-way', 'Users can respond and share: SNS; a website, through forms and comments.', 'اتجاهين: المستخدمين يقدروا يردّوا ويشاركوا.')
        + '<table><tr><th>Clue</th><th style="width:22%">Medium</th></tr>'
        '<tr><td>Appeals only to hearing; you can listen while doing other tasks</td><td>Radio</td></tr>'
        '<tr><td>Remains on paper; read it with no Internet</td><td>Newspaper</td></tr>'
        '<tr><td>Video and sound to many people at the same time</td><td>TV</td></tr>'
        '<tr><td>Users post and share; news spreads fastest</td><td>SNS</td></tr>'
        '<tr><td>Mixes text, images and video; updated at any time</td><td>Website</td></tr></table>'
        '<div class="summary hw"><p><b>Pause &amp; think.</b> To reach the most people at once: TV (or SNS ads). To let them '
        'respond to you: SNS, or a website with a form or comments.</p></div>'))
    # slides 14-16: strengths, constraints, strength or constraint
    p.append(page(
        '<h2>Part 2 &middot; Strengths and constraints of websites</h2>'
        '<table><tr><th style="width:6%">#</th><th style="width:24%">Strength</th><th>What it means</th></tr>'
        '<tr><td>1</td><td class="k">Diverse</td><td>Text, images and video can be combined and presented.</td></tr>'
        '<tr><td>2</td><td class="k">Updatable</td><td>Information can be updated at any time.</td></tr>'
        '<tr><td>3</td><td class="k">Global</td><td>Can be accessed from almost anywhere in the world (the Arabic book: wherever there is a suitable network).</td></tr>'
        '<tr><td>4</td><td class="k">Two-way</td><td>Two-way interaction with users is possible through forms, comments, etc.</td></tr>'
        '<tr><td>5</td><td class="k">Just a browser</td><td>No dedicated app installation is required (the Arabic book: some web apps can also be installed).</td></tr></table>'
        '<table><tr><th style="width:6%">#</th><th style="width:24%">Constraint</th><th>What it means</th></tr>'
        '<tr><td>1</td><td class="k">Needs the Internet</td><td>Normally requires an Internet connection (unless the page is cached). Most functions need a network; some sites offer limited content offline.</td></tr>'
        '<tr><td>2</td><td class="k">Users must come to it</td><td>Information does not reach users unless they actively access it &mdash; unless the service sends notifications or uses other channels.</td></tr>'
        '<tr><td>3</td><td class="k">Speed differs</td><td>Display and loading speed may differ with the user&#8217;s device and network.</td></tr></table>'
        '<table><tr><th>About a website</th><th style="width:36%">Strength or constraint?</th></tr>'
        '<tr><td>The prices can be changed in a minute</td><td>Strength &mdash; updatable</td></tr>'
        '<tr><td>Nobody sees the new offer unless they open the site</td><td>Constraint &mdash; users must come to it</td></tr>'
        '<tr><td>On an old phone with a weak signal, it loads slowly</td><td>Constraint &mdash; speed differs</td></tr>'
        '<tr><td>Customers can send a question through a form</td><td>Strength &mdash; two-way</td></tr></table>'))
    # slides 17-19: worked example, exam warning, choosing by purpose
    p.append(page(
        '<h2>Worked example &middot; true or false?</h2>'
        '<table><tr><th>Statement</th><th style="width:34%">Answer</th></tr>'
        '<tr><td>A website can present diverse information such as text, images, and video in combination.</td><td>True &mdash; a strength of websites</td></tr>'
        '<tr><td>TV is a medium that allows two-way interaction with users.</td><td><b>False</b> &mdash; TV is one-way</td></tr>'
        '<tr><td>SNS is a medium highly effective at spreading information rapidly.</td><td>True</td></tr>'
        '<tr><td>A website normally can be viewed even without an Internet connection.</td><td><b>False</b> &mdash; it needs the Internet</td></tr></table>'
        '<table><tr><th>Looks right, but is false</th><th style="width:40%">Why</th></tr>'
        '<tr><td>Information automatically reaches users of a website without them accessing it.</td><td>Users must come to the site: a constraint.</td></tr>'
        '<tr><td>Radio conveys information through video and audio.</td><td>Radio is audio only.</td></tr>'
        '<tr><td>Newspapers are the fastest way to spread information.</td><td>SNS spreads it fastest.</td></tr>'
        '<tr><td>One medium is enough for every purpose.</td><td>Choose by purpose and audience; combine media.</td></tr></table>'
        '<h2>Part 3 &middot; Choosing media according to purpose</h2>'
        '<table><tr><th style="width:30%">Purpose</th><th style="width:24%">Suitable media</th><th>Reason</th></tr>'
        '<tr><td class="k">Inform many people at once</td><td>TV, SNS ads</td><td>Wide reach</td></tr>'
        '<tr><td class="k">Provide detailed information</td><td>Website</td><td>No limit on information volume; viewed at any time</td></tr>'
        '<tr><td class="k">Deliver directly to specific people</td><td>Email, direct messages</td><td>Delivered individually</td></tr>'
        '<tr><td class="k">Spread by word of mouth</td><td>SNS</td><td>Users voluntarily share and spread it</td></tr></table>'
        '<p class="ar">والكتاب العربي بيزوّد: الاختيار بيعتمد كمان على الموارد المتاحة.</p>'))
    # slides 20-24: pick the medium, combining, worked example (2), a new product, exam-style
    p.append(page(
        '<h2>Pick the medium</h2>'
        '<table><tr><th>Situation</th><th style="width:26%">Best fit</th></tr>'
        '<tr><td>Parents read the full exam timetable, at any time</td><td>Website</td></tr>'
        '<tr><td>Millions see a new advert tonight, with video</td><td>TV (SNS ads also reach many)</td></tr>'
        '<tr><td>Customers share a caf&eacute;&#8217;s new offer with friends</td><td>SNS</td></tr>'
        '<tr><td>Each parent gets their own child&#8217;s grades</td><td>Email / direct message</td></tr>'
        '<tr><td>A farmer driving a tractor wants the weather news</td><td>Radio</td></tr>'
        '<tr><td>Grandpa, with no Internet, reads the news at breakfast</td><td>Newspaper</td></tr></table>'
        '<h2>Media are often combined</h2>'
        + dg(COMBINE)
        + '<p>e.g., a TV commercial directs viewers to a website, and the website encourages spreading the information through SNS.</p>'
        '<table><tr><th>Purpose</th><th style="width:26%">Medium</th></tr>'
        '<tr><td>Make detailed information viewable at any time</td><td>Website</td></tr>'
        '<tr><td>Have users spread information by word of mouth</td><td>SNS</td></tr>'
        '<tr><td>Inform many people at once with video</td><td>TV</td></tr>'
        '<tr><td>Send campaign information directly to existing customers</td><td>Email</td></tr></table>'))
    # slides 24-28: exam-style, engineer, new context, reflect, takeaway
    p.append(page(
        '<div class="summary"><p><b>Exam-style question &middot; 6 marks.</b> Explain why an organization might use a website, '
        'TV, and SNS together rather than only one, to promote a new service. Refer to: reach, depth, and spreading by word '
        'of mouth.</p><p class="ar">خطة الإجابة: التلفزيون للانتشار، والموقع للعمق والتفاصيل، والسوشيال للتناقل — وكل وسيلة تعمل اللي هي شاطرة فيه.</p></div>'
        '<h2>Think as an engineer</h2>'
        '<div class="summary hw"><p>A public library wants to tell people about a new free reading program. 1 &middot; Survey '
        'ten people: where do they notice local announcements? 2 &middot; For a family with no home Internet, a student and '
        'the librarian: one benefit and one drawback of a website as the main channel. 3 &middot; Decide: one medium, or '
        'combine media by purpose? Two reasons.</p>'
        '<p class="ar">تلميح: ابدأ بالجمهور اللي أصعب توصله — أنهي وسيلة بتوصله فعلًا مكانه؟</p></div>'
        '<h2>In a new context</h2>'
        '<div class="summary hw"><p>A hospital wants to inform patients about new opening hours and let them ask questions. '
        'One medium for reaching many people quickly and one that allows two-way interaction, and why each fits.</p></div>'
        '<h2>Reflect &amp; challenge</h2>'
        '<div class="summary hw"><p>Which medium do you trust most for important news, and why? Plan the media mix for a '
        'school event on a budget that rules out TV &mdash; then name one audience it might still miss.</p></div>'
        '<h2>Key takeaway &middot; lesson 4-1</h2><div class="summary">'
        '<p>No medium is best for everything &mdash; match the medium to the purpose and audience, and combine media so each '
        'does what it does best.</p>'
        '<p class="ar">مفيش وسيلة هي الأحسن في كل حاجة — اختار حسب الغرض والجمهور، واجمع بين الوسائط.</p></div>'))
    # slides 29-31: Qureo 37, the if chain and the switch
    p.append(page(
        '<h2>Part 4 &middot; On the platform: switch statements (Qureo chapter 37)</h2>'
        '<p>When one value is compared with many exact values, a long <b>if &hellip; else if</b> chain can be written as a '
        '<b>switch</b>. The two programs below print the same thing.</p>'
        '<div class="fcrow"><div><b>if &hellip; else if</b>'
        + code('let light = "yellow";\n\nif (light === "red") {\n  console.log("Stop");\n} else if (light === "yellow") {\n  console.log("Get ready");\n} else if (light === "green") {\n  console.log("Go");\n} else {\n  console.log("Broken light!");\n}')
        + '</div><div><b>switch</b>'
        + code('let light = "yellow";\n\nswitch (light) {\n  case "red":\n    console.log("Stop");\n    break;\n  case "yellow":\n    console.log("Get ready");\n    break;\n  case "green":\n    console.log("Go");\n    break;\n  default:\n    console.log("Broken light!");\n}')
        + '</div></div>'
        '<table><tr><th style="width:26%">Word</th><th>It means</th></tr>'
        '<tr><td class="k">switch (light)</td><td>the value to look at</td></tr>'
        '<tr><td class="k">case "red":</td><td>one possible value; if it matches, the lines under it run</td></tr>'
        '<tr><td class="k">break;</td><td>stop here and leave the switch</td></tr>'
        '<tr><td class="k">default:</td><td>runs when no case matches (like else)</td></tr></table>'
        '<p>Both print <b>Get ready</b>.</p>'))
    # slides 32-36: how switch chooses, default, forgot the break, which to use
    p.append(page(
        '<h2>How switch chooses</h2>'
        + dg(SWITCHD)
        + '<p>switch compares the value with each case, from the top. The first case that matches runs; <b>break</b> ends the '
        'switch; <b>default</b> catches everything else. If light were "blue", it would print <b>Broken light!</b></p>'
        '<h2>Watch out: forgot the break?</h2>'
        '<div class="fcrow"><div>'
        + code('let button = 1;\nswitch (button) {\n  case 1:\n    console.log("Juice");\n  case 2:\n    console.log("Water");\n    break;\n  default:\n    console.log("No such button");\n}')
        + '</div><div><p>It prints <b>Juice</b> and then <b>Water</b>. There is no break after case 1, so the program carries '
        'on into the next case&#8217;s lines without checking it. End every case with <b>break</b>.</p>'
        '<p class="ar">من غير break، الكود بيكمّل في الـ case اللي بعدها.</p></div></div>'
        '<table><tr><th style="width:50%">switch</th><th>if &hellip; else if</th></tr>'
        '<tr><td>one value compared with exact values: a colour, a menu button, a day number</td>'
        '<td>any condition, ranges too: score &gt;= 50, age &lt; 12</td></tr></table>'))
    # slides 39-42: Qureo 38, candies, %, even or odd
    p.append(page(
        '<h2>Part 5 &middot; On the platform: modulo, % (Qureo chapter 38)</h2>'
        + dg(CANDY)
        + '<p><b>a % b</b> divides a by b and gives the <b>remainder</b>: what is left over. It is not percent.</p>'
        '<table><tr><th style="width:22%">Code</th><th>Prints</th></tr>'
        '<tr><td class="k">17 % 5</td><td>2 &mdash; 5 goes 3 times (15), 2 left</td></tr>'
        '<tr><td class="k">10 % 3</td><td>1 &mdash; 3 goes 3 times (9), 1 left</td></tr>'
        '<tr><td class="k">8 % 2</td><td>0 &mdash; nothing left</td></tr>'
        '<tr><td class="k">3 % 5</td><td>3 &mdash; 5 does not fit, all 3 are left</td></tr></table>'
        '<h2>Even or odd?</h2>'
        '<div class="fcrow"><div>'
        + code('let n = 7;\n\nif (n % 2 === 0) {\n  console.log(n + " is even");\n} else {\n  console.log(n + " is odd");\n}')
        + '</div><div><table><tr><th>n % 2</th><th>So n is</th></tr>'
        '<tr><td class="k">0</td><td>even: 2, 4, 6, 8&hellip;</td></tr>'
        '<tr><td class="k">1</td><td>odd: 1, 3, 5, 7&hellip;</td></tr></table>'
        '<p>It prints <b>7 is odd</b>.</p></div></div>'))
    # slides 43-46: the list, more uses, predict
    p.append(page(
        '<h2>Even or odd, for a whole list</h2>'
        '<div class="fcrow"><div>'
        + code('let numbers = [4, 7, 10, 13];\nfor (let n of numbers) {\n  if (n % 2 === 0) {\n    console.log(n + " is even");\n  } else {\n    console.log(n + " is odd");\n  }\n}')
        + '</div><div><table><tr><th>n</th><th>n % 2</th><th>Prints</th></tr>'
        '<tr><td>4</td><td>0</td><td>4 is even</td></tr><tr><td>7</td><td>1</td><td>7 is odd</td></tr>'
        '<tr><td>10</td><td>0</td><td>10 is even</td></tr><tr><td>13</td><td>1</td><td>13 is odd</td></tr></table></div></div>'
        '<h2>Every third one, and the last digit</h2>'
        '<div class="fcrow"><div>'
        + code('let students = [1, 2, 3, 4, 5, 6, 7, 8, 9];\n\nfor (let s of students) {\n  if (s % 3 === 0) {\n    console.log(s + " gets a card");\n  }\n}')
        + '<p>Students 3, 6 and 9 get a card.</p></div><div>'
        '<table><tr><th>Idea</th><th>Code</th></tr>'
        '<tr><td>every 3rd one</td><td class="k">s % 3 === 0</td></tr>'
        '<tr><td>even</td><td class="k">n % 2 === 0</td></tr>'
        '<tr><td>odd</td><td class="k">n % 2 === 1</td></tr>'
        '<tr><td>the last digit</td><td class="k">n % 10</td></tr></table></div></div>'
        '<table><tr><th>Predict</th><th style="width:40%">Answer</th></tr>'
        '<tr><td>20 % 6</td><td>2 &mdash; 6 goes 3 times (18)</td></tr>'
        '<tr><td>15 % 5</td><td>0</td></tr>'
        '<tr><td>4 % 9</td><td>4 &mdash; 9 does not fit into 4</td></tr>'
        '<tr><td>23 sweets, 4 children</td><td>5 each, 3 left: 23 % 4 is 3</td></tr></table>'))
    # slides 47-50: Qureo 39, the rota, quick-fire, what we learned
    p.append(page(
        '<h2>Part 6 &middot; Review of chapters 37-38 (Qureo chapter 39)</h2>'
        '<p>A class duty rota: <b>day % 3</b> can only be 0, 1 or 2, and <b>switch</b> picks whose turn it is.</p>'
        + code('let day = 4;\nlet turn = day % 3;\n\nswitch (turn) {\n  case 0:\n    console.log("Day " + day + ": Omar cleans the board");\n    break;\n  case 1:\n    console.log("Day " + day + ": Mona cleans the board");\n    break;\n  case 2:\n    console.log("Day " + day + ": Ali cleans the board");\n    break;\n}')
        + '<p>Day 4 prints <b>Mona</b> (4 % 3 is 1); day 5, Ali; day 6, Omar; day 7, Mona again.</p>'
        '<table><tr><th>Quick-fire</th><th style="width:34%">Answer</th></tr>'
        '<tr><td>The word that ends a case and leaves the switch</td><td>break</td></tr>'
        '<tr><td>The part that runs when no case matches</td><td>default</td></tr>'
        '<tr><td>11 % 4</td><td>3</td></tr>'
        '<tr><td>The condition for &#8220;n is even&#8221;</td><td>n % 2 === 0</td></tr></table>'
        '<h2>What we learned</h2><div class="summary">'
        '<p>TV reaches many at once; radio is sound only; a newspaper needs no Internet &mdash; all one-way. A website is diverse, '
        'updatable, global, two-way and needs just a browser, but needs the Internet, users must come to it, and its speed '
        'differs. SNS spreads fastest. Choose by purpose and audience, and combine media.</p>'
        '<p>switch compares one value with each case; break leaves; default catches the rest. a % b is the remainder.</p></div>'))
    p.append(page('<h2>Class work</h2><p class="ar">شغل الحصة — نحل دول سوا.</p>'
                  + exercise(1, 1) + exercise(2, 2)))
    p.append(page('<h2>Class work</h2><p class="ar">كمّل مع زميلك.</p>'
                  + exercise(3, 3)))
    p.append(page('<h2>Class work &middot; on the platform</h2><p class="ar">اقرا الكود وجاوب.</p>'
                  + exercise(4, 4)))
    p.append(page('<h2>Class work &middot; on the platform</h2><p class="ar">احسب باقي القسمة.</p>'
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
    ('hw', [16, 17, 18]), ('hw', [19, 20, 21]), ('hw', [22, 23]), ('hw', [24]),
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
    ('class', [1, 2]), ('class', [3]), ('class', [4]), ('class', [5, 6]),
    ('hw', [7, 8, 9]), ('hw', [10, 11, 12]), ('hw', [13, 14, 15]), ('hw', [16, 17, 18]),
    ('hw', [19, 20]), ('hw', [21, 22]), ('hw', [23, 24]),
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
    L12 = "Lecture 12 %s — " + TITLE
    outs = [
        (ROOT / 'lecture12/handout/index.html', booklet(head, tail), L12 % "Booklet"),
        (ROOT / 'lecture12/homework/index.html', homework(head, tail), L12 % "Homework"),
        (ROOT / 'lecture12/_teacher/answer-key.html', key(head, tail), L12 % "Answer Key"),
        (ROOT / 'lecture12/_teacher/model-answers.html', model_answers(head, tail), L12 % "Model Answers"),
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
