#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Lecture 13's printed material.

    python scripts/build_lecture13.py

Writes:
    lecture13/handout/index.html            student booklet: lesson 4-2 + Qureo 40-42 + class work
    lecture13/homework/index.html           take-home exercises
    lecture13/_teacher/answer-key.html      key to the class work and homework
    lecture13/_teacher/model-answers.html   the students' model answers

Content comes from lecture13/_teacher/exercises.json, which lives under
_teacher/ on purpose: Jekyll does not serve underscore-prefixed paths, and
this script is itself unpublished (scripts/ is excluded in _config.yml).

Lesson 4-2, Information Design and User Experience for Websites: the English
textbook pp. 81-87, the Arabic textbook's lesson 4-2 where it goes further,
and the ministry's assessment book for the lesson. Then Qureo chapters 40
const / Inequality, 41 While Statements and 42 (review of 40-41). A longer
lecture: six class exercises, not four (the IN_CLASS patch below). Every
exercise names its source. An exercise may carry `code`, printed as a code
box (the PATCHES below).

Derived from build_lecture5.py: the same helpers, homework, key and model
answer code, with this lecture's constants, booklet and page plans. Every
printed document is one section.sheet per A4 page; the page lists below are
checked by rendering each sheet on its own.
"""
import io, json, re
from html import escape as esc
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = ROOT / "lecture13" / "_teacher"
DATA = json.loads((T / "exercises.json").read_text(encoding="utf-8"))
EX = {x["n"]: x for x in DATA["SHEET"]["parts"][0]["exercises"]}

TITLE = "Who is this page for?"
ACCENT = "#8E2470"

# Class work: the book's Worked Example and Try, all quick to mark together.
IN_CLASS = [1, 2, 3, 4, 5, 6]

HW_SECTIONS = [
    ("Part 1 &middot; Persona, wireframe and CRAP",
     "الجزء الأول — شخصية المستخدم والمخطط الهيكلي و CRAP",
     # the first sheet also carries the masthead and the intro box
     [[7], [8], [9], [10], [11], [12], [13]]),
    ("Part 2 &middot; Explain it",
     "الجزء التاني — اشرح",
     [[14], [15, 16]]),
    ("Part 3 &middot; Apply it",
     "الجزء التالت — طبّق",
     [[17], [18, 19]]),
    ("Part 4 &middot; On the platform: const, comparisons and while",
     "الجزء الرابع — على المنصة: const والمقارنة و while",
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
    src = (ROOT / "scripts" / "build_lecture13_slides.py").read_text(encoding="utf-8")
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
    t = (t.replace("__LECTURE_NUM__", "13").replace("__TITLE_HTML__", esc(TITLE))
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
            ' &middot; Lecture 13</div><div class="namebox"><div><span>Name</span><i></i></div>'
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
                '<p>Learn the four tools first: a persona (who the user is, built on data), a wireframe (placement and '
                'priority, no colour), the four principles of design (contrast highlights, repetition unifies, alignment '
                'orders, proximity groups) and user-centered design (start from the user, test, improve), with usability '
                'and accessibility. On the platform: const cannot be given a new value; the signs &lt; &gt; &lt;= &gt;= === !== '
                'give true or false; while repeats while its condition is true, and something must make it false.</p>'
                '<p class="ar">احفظ الأدوات الأربعة: شخصية المستخدم، والمخطط الهيكلي، ومبادئ CRAP، والتصميم المتمحور حول المستخدم. '
                'وعلى المنصة: const ثابت، وعلامات المقارنة، و while ولازم الشرط يبقى غلط في الآخر.</p></div>')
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
    PERSONA, WIREFRAME, CRAPD = slide_svg("PERSONA"), slide_svg("WIREFRAME"), slide_svg("CRAPD")
    UCDLOOP, WHILED = slide_svg("UCDLOOP"), slide_svg("WHILED")

    def code(t):
        return '<div class="code">' + esc(t) + '</div>'

    p = []
    # slides 2-7: recap, unit 4, the hook, the guiding question, the map, explore
    p.append(page(
        masthead('Student Booklet')
        + '<h2>Before we start &middot; lesson 4-1 and Qureo 37-39</h2>'
        '<table><tr><th style="width:28%">Word</th><th>Meaning</th></tr>'
        '<tr><td class="k">One-way / two-way</td><td>TV, radio and newspapers only send; SNS and website forms let people answer</td></tr>'
        '<tr><td class="k">Website</td><td>diverse, updatable, global &mdash; but needs the Internet, and users must come to it</td></tr>'
        '<tr><td class="k">Choose by purpose</td><td>wide reach, detail, direct, word of mouth &mdash; and combine media</td></tr>'
        '<tr><td class="k">switch / %</td><td>one value, many cases / the remainder after dividing</td></tr></table>'
        '<p><b>Unit 4 &middot; Web and Media Design.</b> 4-1 Types and characteristics of media (done) &middot; <b>4-2 Information design and user experience for websites (today)</b> &middot; 4-3 Methods for evaluating websites &middot; 4-4 The iterative improvement process.</p>'
        '<h2>Clear to the designer, confusing to the visitor</h2>'
        '<p>A website that makes sense to its designer can still confuse its visitors. Good design therefore begins with the '
        'user, not the creator. Designers first picture a real user (a persona), sketch where information will go before '
        'choosing any colours (a wireframe), and follow four simple principles &mdash; contrast, repetition, alignment and '
        'proximity &mdash; so the page is clear at a glance. This user-first mindset is called user-centered design.</p>'
        '<div class="summary"><p><b>Today&#8217;s question.</b> How do designers plan a website around its users, and what '
        'principles make a page clear and easy to use?</p>'
        '<p class="ar">إزاي المصممين بيخططوا لموقع حوالين مستخدميه، وإيه المبادئ اللي بتخلّي الصفحة واضحة وسهلة الاستخدام؟</p></div>'))
    # slides 8-11: persona, the book's example, the Arabic book, the clinic's persona
    p.append(page(
        '<h2>Part 1 &middot; Persona</h2>'
        + dg(PERSONA)
        + term('persona', 'A typical user image of those who will use the website, set up as a concrete person. Details such as '
               'age, occupation, purpose and challenges are selected.',
               'تمثيل لنوع من المستخدمين، بيتبني قدر الإمكان على بحث أو بيانات عن أهدافهم واحتياجاتهم وسلوكهم وسياقهم وتحدياتهم.')
        + '<p>By setting up a persona, designers can think specifically about &#8220;what this user needs&#8221;, and the '
        'direction of the design becomes less likely to drift. <i>e.g., a person in their 30s, an office worker, wants to '
        'compare products on a smartphone during the commute, and wants information in a short time</i> &mdash; so the page '
        'must work well on a phone, with the key facts first.</p>'
        '<table><tr><th style="width:36%">The Arabic book adds</th><th>So</th></tr>'
        '<tr><td class="k">Based on research or data</td><td>as far as possible: the users&#8217; goals, needs, behaviour, situation and challenges</td></tr>'
        '<tr><td class="k">Age or occupation</td><td>only when they matter for the design</td></tr>'
        '<tr><td class="k">Needs, not assumptions</td><td>the team discusses what users need, not what each designer imagines</td></tr>'
        '<tr><td class="k">A useful tool</td><td>but not a required step in every project</td></tr></table>'
        '<table><tr><th style="width:28%">A clinic&#8217;s persona</th><th>One possible answer</th></tr>'
        '<tr><td class="k">Who</td><td>Amm Hassan, 68, retired, lives near the clinic</td></tr>'
        '<tr><td class="k">Purpose</td><td>find today&#8217;s opening hours and the eye clinic&#8217;s day</td></tr>'
        '<tr><td class="k">Situation / challenge</td><td>his grandson&#8217;s phone, no Internet at home; low vision</td></tr>'
        '<tr><td class="k">So the page needs</td><td>the hours on top, in large, clear text</td></tr></table>'))
    # slides 12-15: wireframe, wireframe to design, why first, the clinic's wireframe
    p.append(page(
        '<h2>Part 2 &middot; Wireframe</h2>'
        + dg(WIREFRAME)
        + term('wireframe', 'A rough blueprint of the layout of a web page. It does not include colour or design decoration; it '
               'is made to decide the placement and priority of information.',
               'مخطط أولي بيحدد أماكن العناصر وأولوياتها، وغالبًا بتفاصيل بصرية قليلة.')
        + '<table><tr><th style="width:50%">Colours and fonts first</th><th>Wireframe first</th></tr>'
        '<tr><td>&#8220;I like blue.&#8221; &mdash; &#8220;I like green.&#8221;</td><td>&#8220;What does the user need first?&#8221;</td></tr>'
        '<tr><td>the discussion drifts toward personal preferences in appearance</td><td>placement and priority are fixed separately from visual design</td></tr>'
        '<tr><td>hard to agree</td><td>easier for stakeholders to reach agreement</td></tr></table>'
        '<p><b>Stakeholders</b>: everyone with a say in the site &mdash; the owner, the designers, the developers. In the final '
        'design, colour, fonts and pictures are added, but every block stays where the wireframe put it.</p>'
        '<table><tr><th style="width:30%">Clinic home page</th><th>Where, and why</th></tr>'
        '<tr><td class="k">Opening hours</td><td>top: the thing most users look for first</td></tr>'
        '<tr><td class="k">Services</td><td>second: what the clinic can do for you</td></tr>'
        '<tr><td class="k">Directions</td><td>third: how to get there</td></tr>'
        '<tr><td class="k">Photo of the building</td><td>last, or small: nice, but not what people need first</td></tr></table>'))
    # slides 16-19: CRAP, in one picture, fix the page, the Arabic book
    p.append(page(
        '<h2>Part 3 &middot; The four principles of design (CRAP)</h2>'
        '<table><tr><th style="width:15%">Principle</th><th style="width:42%">Description (purpose)</th><th>Techniques and examples</th></tr>'
        '<tr><td class="k">Contrast</td><td>Make the priority of information clear and immediately highlight the most important elements</td><td>Large, bold headings, apart from body text; accent colours for important buttons (e.g. purchase)</td></tr>'
        '<tr><td class="k">Repetition</td><td>Repeat specific characteristics so the whole design has consistency, and users navigate without getting lost</td><td>The same colour, size and font for headings on each page; matching bullet icons</td></tr>'
        '<tr><td class="k">Alignment</td><td>Align the position of each element to a common baseline, giving order to the entire screen</td><td>Align the left edges of text and images; one rule for centre or left alignment</td></tr>'
        '<tr><td class="k">Proximity</td><td>Place related information close together so it is perceived as one group at a glance</td><td>Group product images, names and prices; leave spacing (margins) between items</td></tr></table>'
        + dg(CRAPD)
        + '<table><tr><th style="width:18%">Principle</th><th>The Arabic book adds</th></tr>'
        '<tr><td class="k">Contrast</td><td>keep text easy to read, and do not rely on colour alone</td></tr>'
        '<tr><td class="k">Alignment</td><td>follow the language direction and the design grid: in Arabic, the main text runs right to left</td></tr>'
        '<tr><td class="k">All four</td><td>they organise the look, but do not replace usability or accessibility standards</td></tr></table>'))
    # slides 20-23: which principle, worked example (1) and (2), exam warning
    p.append(page(
        '<h2>Which principle is it? Highlight, unify, order or group</h2>'
        '<table><tr><th>Design change</th><th style="width:22%">Principle</th></tr>'
        '<tr><td>Make the headings large and bold, so they stand out from the body text</td><td>Contrast</td></tr>'
        '<tr><td>Put each product&#8217;s photo, name and price close together</td><td>Proximity</td></tr>'
        '<tr><td>Use the same colour, size and font for the headings on every page</td><td>Repetition</td></tr>'
        '<tr><td>Line up the left edges of the text and the pictures</td><td>Alignment</td></tr>'
        '<tr><td>Give the Buy button an accent colour that no other text uses</td><td>Contrast</td></tr>'
        '<tr><td>On an Arabic page, line the text up on the right</td><td>Alignment</td></tr>'
        '<tr><td>Leave a clear space between one product and the next</td><td>Proximity</td></tr>'
        '<tr><td>Make all the bullet icons in the lists match</td><td>Repetition</td></tr></table>'
        '<h2>Worked example &middot; true or false?</h2>'
        '<table><tr><th>Statement</th><th style="width:34%">Answer</th></tr>'
        '<tr><td>A persona is a typical user image of those who will use the website, set up as a concrete person.</td><td>True</td></tr>'
        '<tr><td>A wireframe is a final-version design that includes colour and design decoration.</td><td><b>False</b> &mdash; no colour or decoration</td></tr>'
        '<tr><td>&#8220;Proximity&#8221; means grouping related information close together.</td><td>True</td></tr>'
        '<tr><td>User-centered design prioritizes the convenience of the creator.</td><td><b>False</b> &mdash; the user&#8217;s perspective</td></tr></table>'
        '<table><tr><th>Looks right, but is wrong</th><th style="width:40%">Why</th></tr>'
        '<tr><td>Encryption is one of the four principles of design.</td><td>It is security, not design.</td></tr>'
        '<tr><td>A persona includes the server&#8217;s performance.</td><td>A persona is about the user.</td></tr>'
        '<tr><td>Proximity makes the most important thing stand out.</td><td>That is contrast; proximity groups.</td></tr></table>'))
    # slides 24-26: UCD, usability and accessibility, exam-style
    p.append(page(
        '<h2>Part 4 &middot; User-centered design (UCD)</h2>'
        + dg(UCDLOOP)
        + term('user-centered design', 'A design approach that designs websites and services from the perspective of the user, '
               'rather than the convenience of the creator.',
               'نهج بيخلّي فهم المستخدمين واحتياجاتهم وسياق استخدامهم أساس لقرارات التصميم.')
        + '<p>UCD begins from &#8220;what the user needs&#8221; and &#8220;in what situation it will be used&#8221;. Setting up a '
        'persona is one specific way of practising it. The Arabic book adds: the team organises the information, designs the '
        'solution, tests it with users, and improves it again and again; a persona is a possible tool in this process, not '
        'always a requirement.</p>'
        + term('usability', 'How easily (and effectively) users can do their task on the site.', 'سهولة وفاعلية إنجاز المهمة.')
        + term('accessibility', 'The content and interface can be used by people with different abilities and needs, including '
               'people with disabilities.', 'إن الأشخاص ذوي الإعاقة يقدروا يستخدموا الموقع ويتفاعلوا معاه.')
        + '<div class="summary"><p><b>Exam-style question &middot; 6 marks.</b> Explain why a designer creates a persona and a '
        'wireframe before choosing colors and fonts. Refer to: the user&#8217;s needs and reaching agreement with stakeholders.</p>'
        '<p class="ar">خطة الإجابة: الشخصية بتقول المستخدم محتاج إيه وبتمنع التصميم يتوه؛ المخطط بيحدد المكان والأولوية؛ '
        'الألوان الأول بتودّي للأذواق، والمخطط الأول بيسهّل الاتفاق.</p></div>'))
    # slides 27-30: engineer, new context, reflect, key takeaway
    p.append(page(
        '<h2>Think as an engineer &middot; a community clinic&#8217;s website</h2>'
        '<div class="summary hw"><p>A community clinic wants a simple website so patients can find opening hours, services and '
        'directions. 1 &middot; Ask eight to ten classmates what they would look for first; record the answers in a tally '
        'table. 2 &middot; Group the answers into user types, and add a patient with low vision and someone with no home '
        'Internet using a library computer: what does each need most? 3 &middot; Order the four home-page blocks from your '
        'tally, not your taste, and choose one CRAP principle for the user you added.</p>'
        '<p class="ar">تلميح: أكتر حاجة اتكررت في جدولك تبقى فوق. وبعدين اسأل عن كل جزء: بيبرز، ولا بيوحّد، ولا بينظّم، ولا بيجمّع؟</p></div>'
        '<h2>In a new context &middot; a cluttered results page</h2>'
        '<table><tr><th style="width:16%">Tool</th><th>One answer</th><th style="width:32%">What it improves</th></tr>'
        '<tr><td class="k">Persona</td><td>a busy parent, on a phone, who wants one child&#8217;s grades</td><td>the team designs for a real need</td></tr>'
        '<tr><td class="k">Wireframe</td><td>a search by the child&#8217;s name, and the grades at the top</td><td>the most needed information comes first</td></tr>'
        '<tr><td class="k">CRAP</td><td>proximity: each subject next to its grade</td><td>the grades read clearly, as groups</td></tr></table>'
        '<h2>Reflect &amp; challenge</h2>'
        '<div class="summary hw"><p>On a website you find confusing, which CRAP principle seems most broken, and why? Your '
        'clinic can fund only one accessibility improvement this year: for the low-vision or no-Internet user, choose one CRAP '
        'principle &mdash; and say what you would give up to make room for it.</p></div>'
        '<h2>Key takeaway &middot; lesson 4-2</h2><div class="summary">'
        '<p>Persona (who) &rarr; wireframe (where) &rarr; CRAP (make it clear) &rarr; UCD (decide for the user). Design from '
        'the user inward.</p>'
        '<p class="ar">شخصية المستخدم (مين) ← المخطط الهيكلي (فين) ← CRAP (اجعله واضح) ← التصميم المتمحور حول المستخدم.</p></div>'))
    # slides 31-35: Qureo 40, let and const, the error, when to use const, the six signs
    p.append(page(
        '<h2>Part 5 &middot; On the platform: const, and comparing values (Qureo chapter 40)</h2>'
        '<div class="fcrow"><div>'
        + code('let students = 30;\nstudents = 31;\nconsole.log(students);\n\nconst school = "Nile School";\nconsole.log(school);\n\nschool = "New School";')
        + '</div><div><table><tr><th style="width:24%">Word</th><th>It means</th></tr>'
        '<tr><td class="k">let</td><td>a box whose value can change later</td></tr>'
        '<tr><td class="k">const</td><td>a constant: a box whose value cannot be given a new one</td></tr></table>'
        '<p>It prints <b>31</b> and <b>Nile School</b>. Then the last line stops the program: '
        '<b>TypeError: Assignment to constant variable.</b></p></div></div>'
        '<p>Use <b>const</b> for values that should never change: a price, the school&#8217;s name, the days of the week. Use '
        '<b>let</b> for a score, a total, a counter. If the program changes a const by mistake, JavaScript stops and tells you.</p>'
        '<table><tr><th style="width:12%">Sign</th><th>Means</th><th style="width:20%">Example</th><th style="width:14%">Gives</th></tr>'
        '<tr><td class="k">&lt;</td><td>is less than</td><td class="k">3 &lt; 5</td><td>true</td></tr>'
        '<tr><td class="k">&gt;</td><td>is greater than</td><td class="k">3 &gt; 5</td><td>false</td></tr>'
        '<tr><td class="k">&lt;=</td><td>is less than or equal to</td><td class="k">5 &lt;= 5</td><td>true</td></tr>'
        '<tr><td class="k">&gt;=</td><td>is greater than or equal to</td><td class="k">4 &gt;= 5</td><td>false</td></tr>'
        '<tr><td class="k">===</td><td>is equal to</td><td class="k">5 === 5</td><td>true</td></tr>'
        '<tr><td class="k">!==</td><td>is not equal to (the inequality sign)</td><td class="k">5 !== 5</td><td>false</td></tr></table>'
        '<p>The <b>=</b> always comes second: <b>&lt;=</b> and <b>&gt;=</b>.</p>'))
    # slides 36-39: compare, the ticket, the edge and not equal, predict
    p.append(page(
        '<h2>A ticket by age</h2>'
        '<div class="fcrow"><div>'
        + code('const age = 10;\nif (age < 6) {\n  console.log("Free");\n} else if (age <= 12) {\n  console.log("Child ticket: 10 pounds");\n} else {\n  console.log("Adult ticket: 20 pounds");\n}')
        + '</div><div><table><tr><th>age</th><th>Prints</th></tr>'
        '<tr><td>4</td><td>Free</td></tr><tr><td>10</td><td>Child ticket: 10 pounds</td></tr>'
        '<tr><td>12</td><td>Child ticket: 10 pounds (12 &lt;= 12)</td></tr><tr><td>13</td><td>Adult ticket: 20 pounds</td></tr></table></div></div>'
        '<h2>The edge, and not equal</h2>'
        '<div class="fcrow"><div>'
        + code('let score = 50;\n\nif (score >= 50) {\n  console.log("Pass");\n}\nif (score > 50) {\n  console.log("Above 50");\n}')
        + '<p>Only <b>Pass</b>: 50 &gt;= 50 is true, 50 &gt; 50 is false.</p></div><div>'
        + code('let answer = "Giza";\n\nif (answer !== "Cairo") {\n  console.log("Try again");\n} else {\n  console.log("Correct!");\n}')
        + '<p><b>Try again</b>: "Giza" !== "Cairo" is true.</p></div></div>'
        '<table><tr><th>Predict</th><th style="width:40%">Gives</th></tr>'
        '<tr><td class="k">8 &gt; 3</td><td>true</td></tr><tr><td class="k">8 &lt;= 3</td><td>false</td></tr>'
        '<tr><td class="k">7 &gt;= 7</td><td>true</td></tr><tr><td class="k">7 &lt; 7</td><td>false</td></tr>'
        '<tr><td class="k">"red" !== "blue"</td><td>true</td></tr><tr><td class="k">10 % 2 !== 0</td><td>false: 10 % 2 is 0</td></tr></table>'))
    # slides 40-44: Qureo 41, while, the countdown, a loop that never ends, which loop
    p.append(page(
        '<h2>Part 6 &middot; On the platform: while statements (Qureo chapter 41)</h2>'
        + dg(WHILED)
        + '<div class="fcrow"><div>'
        + code('let n = 3;\nwhile (n > 0) {\n  console.log(n);\n  n = n - 1;\n}\nconsole.log("Go!");')
        + '</div><div><table><tr><th>n</th><th>n &gt; 0</th><th>Prints</th></tr>'
        '<tr><td>3</td><td>true</td><td>3</td></tr><tr><td>2</td><td>true</td><td>2</td></tr>'
        '<tr><td>1</td><td>true</td><td>1</td></tr><tr><td>0</td><td>false: the loop ends</td><td>Go!</td></tr></table></div></div>'
        '<p><b>while</b> checks its condition; while it is true, the block runs and the program goes back to check again; when '
        'it is false, the loop ends. <b>Watch out:</b> without <b>n = n - 1;</b>, n stays 3, n &gt; 0 is always true, and the '
        'loop never ends.</p>'
        '<table><tr><th style="width:50%">for &hellip; of</th><th>while</th></tr>'
        '<tr><td>go through every item of a list, once each</td><td>repeat until something happens</td></tr>'
        '<tr><td>it stops by itself at the end of the list</td><td>you may not know how many times; you must make the condition become false</td></tr></table>'))
    # slides 45-50: count up, predict, Qureo 42, the bike, quick-fire, what we learned
    p.append(page(
        '<h2>Count up, and predict</h2>'
        '<div class="fcrow"><div>'
        + code('let n = 1;\nwhile (n <= 5) {\n  console.log(n);\n  n = n + 1;\n}')
        + '<p>Prints 1, 2, 3, 4, 5. With &lt; instead of &lt;=, the last number is 4.</p></div><div>'
        + code('let x = 1;\nwhile (x < 20) {\n  x = x * 2;\n}\nconsole.log(x);')
        + '<p>Prints <b>32</b>: x goes 1, 2, 4, 8, 16, 32; the block runs 5 times. If x started at 30, it would print 30: the '
        'block never runs.</p></div></div>'
        '<h2>Part 7 &middot; Review of chapters 40-41 (Qureo chapter 42): the bike</h2>'
        + code('const price = 100;\nlet saved = 0;\nlet week = 0;\n\nwhile (saved < price) {\n  saved = saved + 15;\n  week = week + 1;\n}\nconsole.log("Week " + week + ": " + saved + " pounds");')
        + '<p>Prints <b>Week 7: 105 pounds</b>: after 6 weeks, 90 is still less than 100. At 20 a week: Week 5: 100 pounds. At '
        '25: Week 4. Writing price = 150; later stops the program: price is a const.</p>'
        '<h2>What we learned</h2><div class="summary">'
        '<p>A persona pictures one typical user, built on data. A wireframe fixes placement and priority before any colour, so '
        'stakeholders agree on structure, not taste. Contrast highlights, repetition unifies, alignment orders (right to left in '
        'Arabic), proximity groups. UCD starts from the user&#8217;s needs, tests with users and improves &mdash; for usability '
        'and accessibility.</p>'
        '<p>const cannot change; &lt; &gt; &lt;= &gt;= === !== give true or false; while repeats while its condition is true.</p></div>'))
    p.append(page('<h2>Class work</h2><p class="ar">شغل الحصة — نحل دول سوا.</p>'
                  + exercise(1, 1) + exercise(2, 2)))
    p.append(page('<h2>Class work</h2><p class="ar">كمّل مع زميلك.</p>'
                  + exercise(3, 3)))
    p.append(page('<h2>Class work &middot; on the platform</h2><p class="ar">اقرا الكود وجاوب.</p>'
                  + exercise(4, 4)))
    p.append(page('<h2>Class work &middot; on the platform</h2><p class="ar">قارن وجاوب.</p>'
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
    ('class', [1]), ('class', [2, 3]), ('class', [4]), ('class', [5, 6]),
    ('hw', [7, 8, 9]), ('hw', [10, 11, 12]), ('hw', [13, 14]), ('hw', [15, 16]), ('hw', [17, 18]),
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
    L13 = "Lecture 13 %s — " + TITLE
    outs = [
        (ROOT / 'lecture13/handout/index.html', booklet(head, tail), L13 % "Booklet"),
        (ROOT / 'lecture13/homework/index.html', homework(head, tail), L13 % "Homework"),
        (ROOT / 'lecture13/_teacher/answer-key.html', key(head, tail), L13 % "Answer Key"),
        (ROOT / 'lecture13/_teacher/model-answers.html', model_answers(head, tail), L13 % "Model Answers"),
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
