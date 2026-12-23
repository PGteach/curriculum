# -*- coding: utf-8 -*-
"""Build Lecture 15's deck.

    python scripts/build_lecture15_slides.py

Reads the shell (head, CSS, LECTURE CONFIG, script) from
scripts/lecture15_slides_base.html and writes lecture15/slides/index.html with
the slide body below, the lightbox, the exam-code gate and the side drawings
added. Always starts from the base, never from the published deck.

Lesson 4-4, The Iterative Improvement Process for Websites, the English
textbook pp. 95-101; it closes Unit 4. Where the Arabic textbook goes
further, the deck follows it: in Act, keep or widen what worked, or change
the plan; Check compares the result with the baseline and the goal; a change
may be small or large depending on the goal and the evidence; design
thinking is a flexible model whose steps you can move back and forth
between, and Empathize uses observation, questions and research; an A/B test
splits users or visits between the versions as randomly as possible, fixes
its metric and analysis plan beforehand and collects enough data, and a
bundle of changes measures the bundle, not each element. The ministry's
assessment book's lesson 4-4 (pp. 81-86) is in the homework.

A longer lecture: three Qureo chapters follow the lesson -- 46 Functions /
for of / Remainder, 47 switch statement (2) / Negation and 48, the
comprehension check on 46-47. Their own lesson text is locked on the
platform; the deck brings back functions with return (lecture 9), for ... of
and % (lecture 12), and switch (lecture 12), and adds cases that share one
block and the negation operator !.

Everything but the content is lecture 5's builder, unchanged -- this file was
derived from it. The Arabic follows the Arabic textbook's lesson 4-4 point by
point, said in Egyptian Arabic. The demos (run the PDCA loop, which PDCA
step, which design-thinking step, run an A/B test, the code tracer and the
live JavaScript box) are this lecture's own; their script is
tools/lecture15/script.js, added to the page's own script.
"""
import io, re
from pathlib import Path

ROOT = Path(__file__).resolve()
DST = "lecture15/slides/index.html"


# --------------------------------------------------------------------------
# diagrams -- inline SVG, coloured from the page's CSS variables so they follow
# LECTURE_ACCENT. Labels only, never the sentence that explains them; no label
# under 14 units. Fills are #fff, never var(--white): the booklet template
# does not define --white. The booklet reads these out of this file.
# --------------------------------------------------------------------------

PDCA = '''
<svg viewBox="0 0 900 300" role="img" aria-label="The PDCA cycle: Plan, Do, Check, Act, and round again, each round improving the site a little">
  <defs>
    <marker id="pdA" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--teal)"/></marker>
  </defs>
  <g font-size="16" text-anchor="middle">
    <circle cx="450" cy="150" r="58" fill="var(--gold-pale)" stroke="var(--gold)" stroke-width="3"/>
    <text x="450" y="146" font-weight="700" fill="var(--ink)">a better</text>
    <text x="450" y="168" font-weight="700" fill="var(--ink)">website</text>
    <rect x="335" y="8" width="230" height="62" rx="14" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="450" y="34" font-size="20" font-weight="700" fill="var(--ink)">1 &#183; Plan</text>
    <text x="450" y="58" fill="var(--soft)">set a goal, plan a change</text>
    <rect x="640" y="119" width="240" height="62" rx="14" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="760" y="145" font-size="20" font-weight="700" fill="var(--ink)">2 &#183; Do</text>
    <text x="760" y="169" fill="var(--soft)">make the change</text>
    <rect x="335" y="230" width="230" height="62" rx="14" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="450" y="256" font-size="20" font-weight="700" fill="var(--ink)">3 &#183; Check</text>
    <text x="450" y="280" fill="var(--soft)">measure the result</text>
    <rect x="20" y="119" width="240" height="62" rx="14" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="140" y="145" font-size="20" font-weight="700" fill="var(--ink)">4 &#183; Act</text>
    <text x="140" y="169" fill="var(--soft)">keep it, or change the plan</text>
    <path class="go" d="M570,40 Q740,45 760,112" stroke="var(--teal)" stroke-width="3" fill="none" marker-end="url(#pdA)"/>
    <path class="go" d="M760,186 Q740,255 572,261" stroke="var(--teal)" stroke-width="3" fill="none" marker-end="url(#pdA)"/>
    <path class="go" d="M330,261 Q160,255 140,188" stroke="var(--teal)" stroke-width="3" fill="none" marker-end="url(#pdA)"/>
    <path class="go" d="M140,112 Q160,45 328,40" stroke="var(--teal)" stroke-width="3" fill="none" marker-end="url(#pdA)"/>
  </g>
</svg>'''

DTHINK = '''
<svg viewBox="0 0 900 230" role="img" aria-label="Design thinking in five steps: empathize, define, ideate, prototype, test; after testing you may go back to an earlier step">
  <defs>
    <marker id="dtA" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--teal)"/></marker>
    <marker id="dtB" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--gold)"/></marker>
  </defs>
  <g font-size="16" text-anchor="middle">
    <rect x="8" y="60" width="152" height="96" rx="14" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="84" y="98" font-size="28">&#129309;</text>
    <text x="84" y="130" font-weight="700" fill="var(--ink)">1 Empathize</text>
    <rect x="192" y="60" width="152" height="96" rx="14" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="268" y="98" font-size="28">&#127919;</text>
    <text x="268" y="130" font-weight="700" fill="var(--ink)">2 Define</text>
    <rect x="376" y="60" width="152" height="96" rx="14" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="452" y="98" font-size="28">&#128161;</text>
    <text x="452" y="130" font-weight="700" fill="var(--ink)">3 Ideate</text>
    <rect x="560" y="60" width="152" height="96" rx="14" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="636" y="98" font-size="28">&#9999;&#65039;</text>
    <text x="636" y="130" font-weight="700" fill="var(--ink)">4 Prototype</text>
    <rect x="744" y="60" width="148" height="96" rx="14" fill="var(--teal-pale)" stroke="var(--teal)" stroke-width="3"/>
    <text x="818" y="98" font-size="28">&#129514;</text>
    <text x="818" y="130" font-weight="700" fill="var(--ink)">5 Test</text>
    <path class="go" d="M162,108 L186,108" stroke="var(--teal)" stroke-width="3" fill="none" marker-end="url(#dtA)"/>
    <path class="go" d="M346,108 L370,108" stroke="var(--teal)" stroke-width="3" fill="none" marker-end="url(#dtA)"/>
    <path class="go" d="M530,108 L554,108" stroke="var(--teal)" stroke-width="3" fill="none" marker-end="url(#dtA)"/>
    <path class="go" d="M714,108 L738,108" stroke="var(--teal)" stroke-width="3" fill="none" marker-end="url(#dtA)"/>
    <path d="M818,160 L818,200 L84,200 L84,162" stroke="var(--gold)" stroke-width="2.5" fill="none" stroke-dasharray="7 6" marker-end="url(#dtB)"/>
    <path d="M818,56 L818,22 L268,22 L268,54" stroke="var(--gold)" stroke-width="2.5" fill="none" stroke-dasharray="7 6" marker-end="url(#dtB)"/>
    <text x="450" y="222" font-weight="700" fill="var(--gold)">go back when the test says so</text>
    <text x="540" y="16" fill="var(--gold)">or back to Define</text>
  </g>
</svg>'''

ABRB = '''
<svg viewBox="0 0 900 230" role="img" aria-label="A/B testing: the same page with a red Buy button for half the visitors and a blue one for the other half; only one thing differs, and the clicks decide">
  <defs>
    <marker id="abA" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--soft)"/></marker>
  </defs>
  <g font-size="16" text-anchor="middle">
    <text x="80" y="105" font-size="40">&#128101;</text>
    <text x="80" y="138" fill="var(--soft)">visitors,</text>
    <text x="80" y="158" fill="var(--soft)">split at random</text>
    <path class="go" d="M140,100 L290,55" stroke="var(--soft)" stroke-width="3" fill="none" marker-end="url(#abA)"/>
    <path class="go" d="M140,120 L290,170" stroke="var(--soft)" stroke-width="3" fill="none" marker-end="url(#abA)"/>
    <rect x="300" y="12" width="270" height="90" rx="14" fill="#fff" stroke="var(--line)" stroke-width="3"/>
    <text x="330" y="64" font-size="22" font-weight="700" fill="var(--ink)">A</text>
    <rect x="360" y="26" width="190" height="16" rx="4" fill="var(--line)"/>
    <rect x="360" y="56" width="110" height="34" rx="8" fill="#C0392B"/>
    <text x="415" y="79" font-weight="700" fill="#fff">Buy</text>
    <rect x="300" y="126" width="270" height="90" rx="14" fill="#fff" stroke="var(--line)" stroke-width="3"/>
    <text x="330" y="178" font-size="22" font-weight="700" fill="var(--ink)">B</text>
    <rect x="360" y="140" width="190" height="16" rx="4" fill="var(--line)"/>
    <rect x="360" y="170" width="110" height="34" rx="8" fill="#2E6FB8"/>
    <text x="415" y="193" font-weight="700" fill="#fff">Buy</text>
    <path class="go" d="M578,57 L650,57" stroke="var(--soft)" stroke-width="3" fill="none" marker-end="url(#abA)"/>
    <path class="go" d="M578,171 L650,171" stroke="var(--soft)" stroke-width="3" fill="none" marker-end="url(#abA)"/>
    <text x="760" y="52" font-size="20" font-weight="700" fill="var(--ink)">clicks on A</text>
    <text x="760" y="78" fill="var(--soft)">one difference only</text>
    <text x="760" y="166" font-size="20" font-weight="700" fill="var(--ink)">clicks on B</text>
    <text x="760" y="192" fill="var(--soft)">enough data, then decide</text>
  </g>
</svg>'''

UNIT4 = '''
<svg viewBox="0 0 900 220" role="img" aria-label="Unit 4 in one picture: choose the medium, design for the user, evaluate with numbers and voices, improve in loops, and back to design">
  <defs>
    <marker id="u4A" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--ink)"/></marker>
  </defs>
  <g font-size="16" text-anchor="middle">
    <rect x="8" y="30" width="196" height="120" rx="14" fill="#fff" stroke="var(--line)" stroke-width="3"/>
    <text x="106" y="74" font-size="30">&#128250;</text>
    <text x="106" y="106" font-weight="700" fill="var(--ink)">4-1 Choose</text>
    <text x="106" y="130" fill="var(--soft)">the medium</text>
    <rect x="236" y="30" width="196" height="120" rx="14" fill="#fff" stroke="var(--line)" stroke-width="3"/>
    <text x="334" y="74" font-size="30">&#128105;</text>
    <text x="334" y="106" font-weight="700" fill="var(--ink)">4-2 Design</text>
    <text x="334" y="130" fill="var(--soft)">for the user</text>
    <rect x="464" y="30" width="196" height="120" rx="14" fill="#fff" stroke="var(--line)" stroke-width="3"/>
    <text x="562" y="74" font-size="30">&#128202;</text>
    <text x="562" y="106" font-weight="700" fill="var(--ink)">4-3 Evaluate</text>
    <text x="562" y="130" fill="var(--soft)">numbers and voices</text>
    <rect x="692" y="30" width="200" height="120" rx="14" fill="var(--teal-pale)" stroke="var(--teal)" stroke-width="3"/>
    <text x="792" y="74" font-size="30">&#128260;</text>
    <text x="792" y="106" font-weight="700" fill="var(--ink)">4-4 Improve</text>
    <text x="792" y="130" fill="var(--soft)">in loops</text>
    <path class="go" d="M206,90 L230,90" stroke="var(--ink)" stroke-width="3" fill="none" marker-end="url(#u4A)"/>
    <path class="go" d="M434,90 L458,90" stroke="var(--ink)" stroke-width="3" fill="none" marker-end="url(#u4A)"/>
    <path class="go" d="M662,90 L686,90" stroke="var(--ink)" stroke-width="3" fill="none" marker-end="url(#u4A)"/>
    <path d="M792,154 L792,190 L334,190 L334,156" stroke="var(--teal)" stroke-width="2.5" fill="none" stroke-dasharray="7 6" marker-end="url(#u4A)"/>
    <text x="563" y="212" font-weight="700" fill="var(--teal)">and back to design, again and again</text>
  </g>
</svg>'''


# ---------------- side visuals ----------------

def vcap(en, arabic):
    return '<p class="vcap"><b>%s</b><span dir="rtl">%s</span></p>' % (en, arabic)


def v_timer():
    return ('<aside class="rise viz timer">'
            '<svg viewBox="0 0 200 200" role="img" aria-label="One minute to think">'
            '<circle cx="100" cy="100" r="80" class="track"/>'
            '<circle cx="100" cy="100" r="80" class="ring"/>'
            '<text x="100" y="98" class="big">1</text><text x="100" y="126" class="small">minute</text>'
            '</svg>'
            '<div class="tps"><span style="animation-delay:.3s">Think</span><span style="animation-delay:.6s">Pair</span><span style="animation-delay:.9s">Share</span></div>'
            + vcap("Think alone first, then tell your partner.",
                   "فكّر لوحدك الأول، وبعدين قول لزميلك.")
            + '</aside>')


def v_club():
    return ('<aside class="rise viz"><div class="shopv">'
            '<div class="sv sv1"><span>&#128207;</span><b>Check first</b><i>3 of 10 find Sign up</i></div>'
            '<div class="sv sv2"><span>&#127919;</span><b>Plan one change</b><i>goal: 8 of 10</i></div>'
            '<div class="sv sv3"><span>&#128260;</span><b>Do, check, act</b><i>then round again</i></div>'
            '</div>'
            + vcap("One measured change at a time.",
                   "تغيير واحد متقاس كل مرة.")
            + '</aside>')


def v_shop():
    tiles = [("&#128308;", "Version A", "red Buy"), ("&#128309;", "Version B", "blue Buy"),
             ("&#128202;", "One number", "clicks per visit"), ("&#128260;", "Then PDCA", "keep or change")]
    out = "".join('<div class="tile" style="animation-delay:%.2fs"><span>%s</span><b>%s</b><i>%s</i></div>'
                  % (.3 + .3 * k, ico, t, i) for k, (ico, t, i) in enumerate(tiles))
    return ('<aside class="rise viz"><div class="tiles">' + out + '</div>'
            + vcap("Test one thing, measure, decide.",
                   "اختبر حاجة واحدة، قيس، قرّر.")
            + '</aside>')


VIZ = {
    "Before you read on": v_timer,
    "The club&#8217;s event page": v_club,
    "A Buy button nobody clicks": v_shop,
}
VIZ_USED = []


# ---------------- code, shown on a slide ----------------
import html as _html, json as _json, re as _re


def hl(t):
    """Escape JavaScript for a slide and colour it lightly: keywords orange,
    strings green, numbers yellow, console.log blue, comments grey."""
    out = []
    # strings and comments are cut out first and coloured whole, so nothing
    # inside them ("Let's go", "2 pm") is taken for a keyword or a number
    for part in _re.split(r'("[^"\n]*"|//[^\n]*)', t):
        if not part:
            continue
        e = _html.escape(part, quote=False)
        if part.startswith('"'):
            out.append('<span class="s">%s</span>' % e)
        elif part.startswith('//'):
            out.append('<span class="c">%s</span>' % e)
        else:
            e = _re.sub(r'\b(let|const|while|switch|case|break|default|if|else|for|of|true|false|function|return)\b',
                        r'<span class="k">\1</span>', e)
            e = _re.sub(r'(?<![\w#])(\d+)(?!\w)', r'<span class="n">\1</span>', e)
            out.append(e.replace("console.log", '<span class="f">console.log</span>'))
    return "".join(out)


def codebox(t, style=""):
    return '<div class="rise code"%s>%s</div>' % ((' style="%s"' % style) if style else "", hl(t))


# ---------------- the step-by-step code tracer ----------------
# Plain data: the builder writes the steps into data-steps, and script.js
# (added to the page's own script) plays them one press at a time: a code
# line lights, the values fill, and the console prints.

def _steps_attr(steps):
    return _html.escape(_json.dumps(steps, ensure_ascii=False), quote=True)


def _buttons():
    return ('<div class="tbtns"><button type="button" class="nx">Next step &#9654;</button>'
            '<button type="button" class="alt pl">Play all</button>'
            '<button type="button" class="alt rs">&#8634; Again</button></div>')


def tracer(code, boxes, steps, boxlabel="The values inside"):
    """A code tracer. code: the program, one line per line (coloured here).
    boxes: the names whose values are shown. Each step may light a line
    ("ln", counted from 0), set values ("set"), print a line ("out"), and
    says what happened ("en", "ar")."""
    lines = code.split("\n")
    return ('<div class="rise stepper" data-kind="code" data-steps="%s">'
            '<div><div class="tcode">%s</div><div class="tcons"><span class="lbl">Console &#8212; what prints</span></div></div>'
            '<div><div class="tlbl">%s</div><div class="boxes">%s</div>'
            '<p class="tstat"><span class="en"></span><span class="ar"></span></p>%s</div></div>'
            % (_steps_attr(steps),
               "".join('<span class="ln">%s</span>' % (hl(l) if l else " ") for l in lines),
               boxlabel,
               "".join('<div class="box" data-k="%s"><span>%s =</span><b>?</b></div>' % (b, b) for b in boxes),
               _buttons()))



def pick(rounds, choices, ask, hint, unit="Question"):
    """A pick game: a situation and a row of choices; the right one turns
    green and says why. Scores the first try of each round. ask and hint
    are (English, Arabic) pairs."""
    btns = "".join('<button type="button" data-k="%s"><span>%s</span>%s</button>' % (k, ico, n)
                   for k, ico, n in choices)
    data = [dict(r, q=_html.unescape(r["q"]), why=_html.unescape(r["why"])) for r in rounds]
    return ('<div class="rise pick" data-rounds="%s" data-ask="%s" data-askar="%s" data-hint="%s" data-hintar="%s" data-unit="%s">'
            '<div class="pkhead"><span class="pkn"></span><span class="pkscore"></span></div>'
            '<div class="pkq"><b class="en"></b><span class="ar"></span></div>'
            '<div class="lbtns pkb">%s</div>'
            '<p class="lnote pkfb"><span class="en"></span><span class="ar"></span></p>'
            '<div class="tbtns"><button type="button" class="pknext" disabled>Next &#9654;</button>'
            '<button type="button" class="alt pkagain">&#8634; Start again</button></div></div>'
            % (_attr(data), _html.escape(ask[0], quote=True), _html.escape(ask[1], quote=True),
               _html.escape(hint[0], quote=True), _html.escape(hint[1], quote=True), unit, btns))



def jsrun(start, rows=8):
    """A live JavaScript box: type, press Run, see what console.log prints.
    The code runs in a Web Worker -- no page, no storage -- and is stopped
    after two seconds, so a loop that never ends cannot freeze the deck."""
    return ('<div class="rise jsrun">'
            '<div class="lcol"><div class="tlbl">Type JavaScript &#8212; then press Run</div>'
            '<textarea spellcheck="false" rows="%d" aria-label="JavaScript to run">%s</textarea>'
            '<div class="tbtns"><button type="button" class="jrun">&#9654; Run</button>'
            '<button type="button" class="alt jreset">&#8634; Start again</button></div></div>'
            '<div class="lcol"><div class="tlbl">Console &#8212; what prints</div>'
            '<div class="tcons jout"><span class="lbl">Press Run</span></div></div></div>'
            % (rows, _html.escape(start, quote=False)))


_attr = _steps_attr


# ---------------- the PDCA simulator and the A/B simulator ----------------

PDCA_CHANGES = [
    {"k": "form", "t": "A shorter form: 3 boxes, not 8", "ta": "نموذج أقصر: 3 خانات بدل 8", "d": 6,
     "why": "Fewer boxes to fill: more students finish.", "whya": "خانات أقل: طلاب أكتر بيكمّلوا."},
    {"k": "btn", "t": "A big Sign up button at the top", "ta": "زرار تسجيل كبير فوق", "d": 4,
     "why": "Students on phones find it at once.", "whya": "الطلاب على الموبايل بيلاقوه على طول."},
    {"k": "date", "t": "The date and place in the first line", "ta": "الميعاد والمكان في أول سطر", "d": 2,
     "why": "Students decide faster when they see when and where.", "whya": "الطلاب بيقرروا أسرع لما يشوفوا الميعاد والمكان."},
    {"k": "banner", "t": "A big moving photo banner", "ta": "صورة كبيرة متحركة فوق", "d": -2,
     "why": "It pushes the button down and loads slowly on phones.", "whya": "بتنزّل الزرار تحت وبطيئة على الموبايل."},
    {"k": "font", "t": "A fancy new font for every heading", "ta": "خط جديد مزخرف لكل العناوين", "d": 0,
     "why": "It changes the look, not what stops students signing up.", "whya": "بيغيّر الشكل، مش اللي مانع الطلاب يسجلوا."},
]


def pdca():
    """Run the PDCA loop: a club's event page, 12 sign-ups in every 100
    visits, goal 20. Each round: Plan one change, Do it, Check the number,
    Act -- keep it or undo it."""
    btns = "".join('<button type="button" data-k="%s">%s</button>' % (c["k"], c["t"]) for c in PDCA_CHANGES)
    return ('<div class="rise pdca" data-changes="%s" data-base="12" data-goal="20">'
            '<div class="pdsteps"><span data-s="plan">1 &#183; Plan</span><span data-s="do">2 &#183; Do</span>'
            '<span data-s="check">3 &#183; Check</span><span data-s="act">4 &#183; Act</span></div>'
            '<div class="pdrow"><div class="pdleft">'
            '<div class="tlbl">Plan: choose one change</div><div class="lbtns pdch">%s</div>'
            '<div class="tbtns"><button type="button" class="pddo" disabled>2 &#183; Do it</button>'
            '<button type="button" class="pdcheck" disabled>3 &#183; Check</button>'
            '<button type="button" class="pdkeep" disabled>4 &#183; Act: keep it</button>'
            '<button type="button" class="alt pdundo" disabled>4 &#183; Act: undo it</button>'
            '<button type="button" class="alt pdagain">&#8634; Start again</button></div></div>'
            '<div class="pdright"><div class="tlbl">Sign-ups in every 100 visits</div><div class="pdbars"></div></div></div>'
            '<p class="lnote"><span class="en"></span><span class="ar"></span></p></div>'
            % (_attr(PDCA_CHANGES), btns))


def abtest():
    """Run an A/B test: the true click rates are 10% (red) and 13% (blue),
    but each run only sees a sample. Small samples disagree with each other;
    large ones settle it."""
    return ('<div class="rise abt" data-a="0.10" data-b="0.13">'
            '<div class="lbtns abb"><button type="button" data-n="20">Run with 20 visitors each</button>'
            '<button type="button" data-n="100">100 each</button>'
            '<button type="button" data-n="1000">1,000 each</button>'
            '<button type="button" class="alt" data-n="0">&#8634; Clear</button></div>'
            '<div class="abrows"><div class="abh"><span>Visitors each</span><span>A &#183; red</span><span>B &#183; blue</span><span>Winner</span></div></div>'
            '<p class="lnote"><span class="en"></span><span class="ar"></span></p></div>')


# ---------------- pick games ----------------

PD_CHOICES = [("p", "&#127919;", "Plan"), ("d", "&#128296;", "Do"), ("c", "&#128207;", "Check"), ("a", "&#9989;", "Act")]
PD_ROUNDS = [
    {"q": "Set the goal &#8220;reduce the bounce rate by 10%&#8221; and plan a new home page.",
     "qa": "حدّد هدف «نقلّل معدل الارتداد 10%» وخطّط لصفحة رئيسية جديدة.",
     "a": "p", "why": "Setting a goal and making a plan: Plan.", "whya": "تحديد هدف وعمل خطة: خطّط."},
    {"q": "Change the design of the home page, as planned.",
     "qa": "غيّر تصميم الصفحة الرئيسية زي الخطة.",
     "a": "d", "why": "Carrying out the plan: Do.", "whya": "تنفيذ الخطة: نفّذ."},
    {"q": "Measure the bounce rate after the change and compare it with the goal.",
     "qa": "قيس معدل الارتداد بعد التغيير وقارنه بالهدف.",
     "a": "c", "why": "Measuring the result against the goal: Check.", "whya": "قياس النتيجة ومقارنتها بالهدف: تحقّق."},
    {"q": "It worked only a little, so plan to move the headings and pictures next.",
     "qa": "نجح شوية بس، فنخطط نغيّر مكان العناوين والصور بعد كده.",
     "a": "a", "why": "Deciding the next step from the result: Act.", "whya": "تحديد الخطوة الجاية من النتيجة: تصرّف."},
    {"q": "Count how many of ten classmates find the Sign up link in five seconds, after the change.",
     "qa": "عدّ كام واحد من عشرة يلاقوا لينك التسجيل في خمس ثواني، بعد التغيير.",
     "a": "c", "why": "A measurement of the result: Check.", "whya": "قياس النتيجة: تحقّق."},
    {"q": "The new button raised sign-ups from 40% to 50%: keep it on every page.",
     "qa": "الزرار الجديد رفع التسجيل من 40% لـ 50%: نثبّته في كل الصفحات.",
     "a": "a", "why": "Keeping what worked: Act. (The Arabic book: keep or widen what worked, or change the plan.)",
     "whya": "تثبيت اللي نجح: تصرّف."},
    {"q": "Decide the goal &#8220;8 of 10 students find Sign up in five seconds&#8221;.",
     "qa": "حدّد الهدف «8 من 10 طلاب يلاقوا التسجيل في خمس ثواني».",
     "a": "p", "why": "A goal, written as a number: Plan.", "whya": "هدف مكتوب كرقم: خطّط."},
    {"q": "Upload the new, shorter form to the site.",
     "qa": "ارفع النموذج الجديد الأقصر على الموقع.",
     "a": "d", "why": "Making the change: Do.", "whya": "عمل التغيير: نفّذ."},
]

DT_CHOICES = [("e", "&#129309;", "Empathize"), ("d", "&#127919;", "Define"), ("i", "&#128161;", "Ideate"),
              ("p", "&#9999;&#65039;", "Prototype"), ("t", "&#129514;", "Test")]
DT_ROUNDS = [
    {"q": "Sit with five students and watch them try to sign up on their phones.",
     "qa": "اقعد مع خمس طلاب وراقبهم وهم بيحاولوا يسجلوا من الموبايل.",
     "a": "e", "why": "Understanding the users' challenges and needs: Empathize.", "whya": "فهم تحديات واحتياجات المستخدمين: التعاطف."},
    {"q": "Write the problem in one line: &#8220;students on phones cannot find Sign up&#8221;.",
     "qa": "اكتب المشكلة في سطر: «الطلاب على الموبايل مش لاقيين التسجيل».",
     "a": "d", "why": "Clarifying the problem to solve: Define.", "whya": "توضيح المشكلة: التعريف."},
    {"q": "List twenty ideas in ten minutes, without judging any of them.",
     "qa": "اكتب عشرين فكرة في عشر دقايق من غير ما تحكم على أي واحدة.",
     "a": "i", "why": "Generating many ideas: Ideate.", "whya": "توليد أفكار كتير: توليد الأفكار."},
    {"q": "Sketch the new page on paper in five minutes.",
     "qa": "ارسم الصفحة الجديدة على ورقة في خمس دقايق.",
     "a": "p", "why": "Quickly making something users can try: Prototype.", "whya": "عمل حاجة سريعة يجرّبها المستخدم: النموذج الأولي."},
    {"q": "Give the paper sketch to five students and note where they point.",
     "qa": "ادّي الرسمة لخمس طلاب واكتب بيشاوروا فين.",
     "a": "t", "why": "Users try the prototype and give feedback: Test.", "whya": "المستخدمين بيجربوا النموذج: الاختبار."},
    {"q": "The test shows the real problem is the long form, so you go back and write the problem again.",
     "qa": "الاختبار وضّح إن المشكلة الحقيقية في النموذج الطويل، فترجع تكتب المشكلة تاني.",
     "a": "d", "why": "Going back to Define: improvement moves back and forth, not one-way.",
     "whya": "الرجوع للتعريف: التحسين بيروح وييجي، مش في اتجاه واحد."},
]


PHOTO_CSS = """
/* ---------- photo slides ---------- */
.shots{display:grid; gap:.85rem; margin:1rem 0 .35rem}
.shots.two{grid-template-columns:repeat(2,1fr)}
.shots.three{grid-template-columns:repeat(3,1fr)}
.shots.four{grid-template-columns:repeat(4,1fr)}
@media (max-width:900px){.shots.three,.shots.four{grid-template-columns:repeat(2,1fr)}}
.shot{background:var(--white); border:1px solid var(--line); border-radius:10px;
      overflow:hidden; display:flex; flex-direction:column}
.shot img{width:100%; height:21vh; object-fit:contain; background:#F1F0EB;
          display:block; padding:6px; font-size:11px; color:var(--soft)}
.shot .cap{padding:.5rem .6rem .65rem; font-size:clamp(10.5px,1vw,13.5px);
           line-height:1.4; color:var(--ink-2)}
.shot .cap b{display:block; color:var(--ink); font-size:clamp(11.5px,1.12vw,15px);
             margin-bottom:.18rem}
.shot .cap .ar{display:block; color:var(--soft); margin-top:.28rem; font-size:.94em}
.credit{font-size:clamp(9px,.82vw,11.5px); color:var(--soft); margin-top:.15rem}
"""


def shot(src, title, body, arabic):
    return ('<figure class="shot"><img src="media/%s" alt="%s" loading="lazy" '
            'referrerpolicy="no-referrer">'
            '<figcaption class="cap"><b>%s</b>%s<span class="ar">%s</span></figcaption>'
            '</figure>' % (src, title, title, body, arabic))


CREDIT = ('<p class="rise credit">Photos: Wikimedia Commons &#183; public domain or '
          'Creative Commons. Used for teaching.</p>')



def with_viz(parts):
    """Put a slide's content beside its drawing; the Arabic line stays below
    both, full width, where it is on every other slide."""
    heads = [p for p in parts if p.startswith(("<h1", "<h2"))]
    hit = [k for k in VIZ if any(k in h for h in heads)]
    if not hit:
        return parts
    assert len(hit) == 1, hit
    VIZ_USED.append(hit[0])
    main = [p for p in parts if "arline" not in p]
    rest = [p for p in parts if "arline" in p]
    return ['<div class="split"><div class="main">\n      ' + "\n      ".join(main)
            + '\n    </div>\n    ' + VIZ[hit[0]]() + '</div>'] + rest


def s(cls, *parts):
    parts = with_viz(list(parts))
    return '  <section class="slide%s">\n%s\n  </section>' % (
        (" " + cls) if cls else "", "\n".join("    " + p for p in parts))


def ar(t):
    return '<p class="rise arline ar">%s</p>' % t


def eyebrow(t):
    return '<div class="rise eyebrow">%s</div>' % t


def h2(t, style=""):
    return '<h2 class="rise"%s>%s</h2>' % ((' style="%s"' % style) if style else "", t)


def sub(t, style=""):
    return '<p class="rise sub"%s>%s</p>' % ((' style="%s"' % style) if style else "", t)


def fig(svg):
    return '<div class="rise" style="margin:1.1rem 0 .4rem">%s</div>' % svg.strip()




def video(ytid, title, source, eyebrow_t, heading, watch_for, arline):
    """A video that loads only when clicked -- a poster, then the player.
    Leaving the slide stops it (see VIDEO_JS). The link underneath is the
    fallback for a classroom where the embed is blocked."""
    return s("",
        eyebrow(eyebrow_t),
        h2(heading, "max-width:26ch"),
        '<div class="rise vid" data-yt="%s" role="button" tabindex="0" aria-label="Play video: %s">'
        '<img src="https://i.ytimg.com/vi/%s/hqdefault.jpg" alt="" loading="lazy" referrerpolicy="no-referrer" onerror="this.remove()">'
        '<span class="play">&#9654;</span>'
        '<span class="vcap"><b>%s</b> &#183; %s</span></div>' % (ytid, title, ytid, title, source),
        sub("<b>While you watch:</b> " + watch_for, "max-width:62ch;margin-top:.5rem"),
        '<p class="rise credit">Video: %s, on YouTube &#183; '
        '<a href="https://www.youtube.com/watch?v=%s" target="_blank" rel="noopener">open it on YouTube</a> '
        'if it will not play here. Not from the textbook.</p>' % (source, ytid),
        ar(arline))

SLIDES = []
A = SLIDES.append

# a revealed answer to an open question is stamped with a tick, as a true
# statement is; plain "reveal rv" (a cross) is kept for false statements
QA = "reveal rv tf-t"

EVEN = ('function isEven(n) {\n  return n % 2 === 0;\n}\n\nlet numbers = [3, 8, 5];\nfor (let n of numbers) {\n'
        '  if (isEven(n)) {\n    console.log(n + " is even");\n  } else {\n    console.log(n + " is odd");\n  }\n}')
TOTAL = ('function total(prices) {\n  let sum = 0;\n  for (let p of prices) {\n    sum = sum + p;\n  }\n  return sum;\n}\n\n'
         'console.log(total([10, 25, 5]));')
WEEK = ('let day = "Sat";\n\nswitch (day) {\n  case "Fri":\n  case "Sat":\n    console.log("Weekend: rest");\n    break;\n'
        '  case "Sun":\n  case "Mon":\n  case "Tue":\n  case "Wed":\n  case "Thu":\n    console.log("School day");\n    break;\n'
        '  default:\n    console.log("Not a day");\n}')
NOT = ('let loggedIn = false;\n\nif (!loggedIn) {\n  console.log("Please log in");\n}\n\nconsole.log(!true);\n'
       'console.log(!(5 > 3));')
REVIEW = ('function isWeekend(day) {\n  switch (day) {\n    case "Fri":\n    case "Sat":\n      return true;\n    default:\n'
          '      return false;\n  }\n}\n\nlet days = ["Thu", "Fri", "Sat", "Sun"];\nfor (let d of days) {\n  if (!isWeekend(d)) {\n'
          '    console.log(d + ": school");\n  } else {\n    console.log(d + ": rest");\n  }\n}')

# 1 title
A(s("dark",
    '<div class="rise eyebrow" id="lectureBadge">Programming &amp; Artificial Intelligence</div>',
    h2("What makes a website better?", "font-size:clamp(34px,6vw,86px);max-width:18ch"),
    sub("A website is never finished. Today: how teams improve it in loops &#8212; the PDCA cycle, design thinking and A/B testing &#8212; and Unit 4 closes. On the platform: functions, switch and the <b>!</b> sign, together.",
        "max-width:58ch;margin-top:1rem"),
    ar("الموقع عمره ما بيخلص. النهارده: إزاي الفرق بتحسّنه في دورات — دورة PDCA والتفكير التصميمي واختبار A/B — والوحدة الرابعة بتخلص. وعلى المنصة: الدوال و switch وعلامة النفي ! مع بعض.")))

# 2 recap
A(s("",
    eyebrow("Before we start &#183; Lesson 4-3 and Qureo 43-45"),
    h2("Last time: is the website working?", "max-width:30ch"),
    '<table class="rise">'
    '<tr><th>Word</th><th>Meaning</th></tr>'
    '<tr><td><b>Qualitative / quantitative</b></td><td>why, from users&#8217; voices / how much, from numbers</td></tr>'
    '<tr><td><b>PV, bounce rate, CVR</b></td><td>views / visits that left after page 1 / visits that reached the goal</td></tr>'
    '<tr><td><b>Heuristic evaluation</b></td><td>experts check the UI by rules of thumb</td></tr>'
    '<tr><td><b>margin, .class, &lt;nav&gt;</b></td><td>space outside / many elements / the menu</td></tr>'
    '</table>',
    sub("We found what works and what does not. Today: use that evidence to plan a change, test it, and improve again.", "max-width:60ch;margin-top:.9rem"),
    ar("في الدرس 4-3 استخدمنا الأدلة عشان نعرف إيه اللي شغّال وإيه محتاج تحسين. في الدرس ده هنستخدم الأدلة دي نخطط لتغيير، ونجرّبه، ونكرر التحسين.")))

# 3 Unit 4
A(s("",
    eyebrow("Unit 4 &#183; Web and Media Design"),
    h2("The last lesson of Unit 4", "max-width:24ch"),
    '<div class="rise timeline">'
    '<div class="tl"><h3>4-1 &#183; Types and characteristics of media</h3><p>Done: choose the medium</p></div>'
    '<div class="tl"><h3>4-2 &#183; Information design and user experience</h3><p>Done: design for the user</p></div>'
    '<div class="tl"><h3>4-3 &#183; Methods for evaluating websites</h3><p>Done: numbers and voices</p></div>'
    '<div class="tl"><h3>4-4 &#183; The iterative improvement process</h3><p>Today: improve in loops</p></div>'
    '</div>',
    ar("الدرس الأخير في الوحدة الرابعة: 4-4 عملية التحسين التكراري للمواقع.")))

# 4 hook
A(s("",
    eyebrow("A website is never finished"),
    h2("The first version is only a guess", "max-width:24ch"),
    sub("A team learns what truly works only after real people use the site. So good teams improve in <b>loops</b>: they plan a change, make it, measure the result, and act on what they learn &#8212; the <b>PDCA cycle</b>. They design from the user&#8217;s side (<b>design thinking</b>) and test real choices with data (<b>A/B testing</b>). Small, repeated improvements beat waiting for one perfect launch.",
        "max-width:60ch;margin-top:1rem"),
    '<div class="rise" style="margin-top:1rem;padding:clamp(12px,1.5vw,22px);background:var(--gold-pale);border-radius:12px;max-width:62ch">'
    '<p style="font-size:clamp(14px,1.6vw,21px)"><b>Hands up:</b> the club&#8217;s event page gets few sign-ups. Do you redesign <b>everything at once</b>, or change <b>one thing</b>, measure, and go again? Why?</p></div>',
    ar("المواقع غالبًا بتحتاج مراجعة وتحسين بعد الاستخدام الفعلي. ملاحظات المستخدمين وبيانات الاستخدام بتساعدنا نعرف إيه اللي شغّال وإيه محتاج تحسين، وكتير من المنتجات الرقمية بتستفيد من التحسين التكراري بدل ما تفترض إن أول نسخة هي النهائية.")))

# 5 question
A(s("dark",
    eyebrow("Today&#8217;s question"),
    h2("Why is improving a website a repeated loop rather than a one-time job, and how do teams decide what to change?",
       "max-width:30ch"),
    ar("السؤال الرئيسي: ليه تحسين الموقع عملية متكررة مش مهمة بتتعمل مرة واحدة، وإزاي الفرق بتقرر تغيّر إيه؟")))

# 6 map
A(s("",
    eyebrow("Today&#8217;s map &#183; a long one"),
    h2("Four parts from the book, three on the platform", "max-width:26ch"),
    '<div class="rise kit">'
    '<div class="card"><div class="ico">&#128260;</div><div class="role">Part 1</div><h3>PDCA</h3><p>Plan, Do, Check, Act</p></div>'
    '<div class="card"><div class="ico">&#129309;</div><div class="role">Part 2</div><h3>Design thinking</h3><p>Five steps, from the user</p></div>'
    '<div class="card"><div class="ico">&#127922;</div><div class="role">Part 3</div><h3>A/B testing</h3><p>One change, real data</p></div>'
    '<div class="card"><div class="ico">&#127942;</div><div class="role">Part 4</div><h3>Unit 4</h3><p>The whole picture</p></div>'
    '</div>'
    '<div class="rise kit" style="margin-top:.7rem">'
    '<div class="card"><div class="ico">&#129518;</div><div class="role">Qureo 46</div><h3>Functions, for of, %</h3><p>Together</p></div>'
    '<div class="card"><div class="ico">&#128678;</div><div class="role">Qureo 47</div><h3>switch (2), !</h3><p>Shared cases, not</p></div>'
    '<div class="card"><div class="ico">&#128295;</div><div class="role">Qureo 48</div><h3>Review</h3><p>School or rest?</p></div>'
    '</div>',
    ar("خريطة المحاضرة: 1 دورة PDCA. 2 التفكير التصميمي. 3 اختبار A/B. 4 صورة الوحدة كلها. وعلى المنصة: الفصل 46 الدوال و for of و %، والفصل 47 switch والنفي !، والفصل 48 مراجعة.")))

# 7 explore
A(s("",
    eyebrow("Explore &#183; in pairs"),
    h2("Before you read on", "max-width:20ch"),
    sub("Think of an app you use that changed after an update. With your partner:", "max-width:56ch;margin-top:1rem"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>what <b>one thing</b> changed?</li>'
    '<li>was it <b>better</b> for you? How would the company <b>know</b>?</li>'
    '<li>did they change <b>everything</b>, or a little at a time?</li>'
    '</ul>',
    sub("Keep your answers. Each part of today names what the company did.", "margin-top:.8rem;color:var(--soft)"),
    ar("فكّر في تطبيق بتستخدمه اتغيّر بعد تحديث. مع زميلك: إيه الحاجة اللي اتغيّرت؟ بقت أحسن ليك؟ الشركة تعرف إزاي؟ وغيّروا كل حاجة ولا حاجة صغيرة كل مرة؟")))

# ---------------- part 1: PDCA ----------------

A(s("",
    eyebrow("Part 1 &#183; The PDCA cycle"),
    h2("Plan, Do, Check, Act &#8212; and again"),
    fig(PDCA),
    sub("<b>PDCA cycle</b>: a method that keeps improvement moving by <b>repeating</b> four steps. It is used widely &#8212; in business and quality management, not just websites. Its point is not to finish in one round, but to improve gradually through repetition.",
        "max-width:62ch;margin-top:.3rem"),
    ar("دورة PDCA: طريقة بتدفع التحسين لقدّام باستمرار عن طريق تكرار أربع خطوات: خطّط، نفّذ، تحقّق، تصرّف. وبتتستخدم في مجالات كتير زي تحسين الأعمال وإدارة الجودة، مش المواقع بس.")))

A(s("",
    eyebrow("1 &#183; The book&#8217;s table"),
    h2("Each step, on a real website"),
    '<table class="rise">'
    '<tr><th>Step</th><th>Description</th><th>On a website</th></tr>'
    '<tr><td><b>Plan</b></td><td>set goals and make a plan</td><td>goal: &#8220;reduce the bounce rate by 10%&#8221;; plan a new home page</td></tr>'
    '<tr><td><b>Do</b></td><td>carry out the plan</td><td>change the home page design</td></tr>'
    '<tr><td><b>Check</b></td><td>measure the results; how far was the goal reached?</td><td>measure the bounce rate after the change: was it 10% lower?</td></tr>'
    '<tr><td><b>Act</b></td><td>from the evaluation, decide the next step</td><td>enough effect: continue; if not, try the headings or pictures next</td></tr>'
    '</table>',
    sub("The Arabic book&#8217;s example: raise the sign-up form&#8217;s completion from 40% to 50%; Check compares it with the <b>starting point</b> and the goal; Act <b>keeps or widens</b> what worked, or <b>changes the plan</b>.", "max-width:62ch;margin-top:.8rem;color:var(--soft)"),
    ar("الكتاب العربي: حدّد هدف واضح، زي رفع نسبة إكمال نموذج التسجيل من 40% لـ 50%. تحقّق: قارن النتيجة بنقطة البداية والهدف. تصرّف: لو التغيير حقق الهدف نثبّته أو نوسّعه، ولو لأ نراجع السبب والخطة.")))

A(s("",
    eyebrow("1 &#183; Try it"),
    h2("Run the PDCA loop"),
    pdca(),
    ar("صفحة فعالية النادي: 12 تسجيل من كل 100 زيارة، والهدف 20. كل جولة: اختار تغيير واحد (خطّط)، اعمله (نفّذ)، قيس (تحقّق)، وقرّر تثبّته ولا تلغيه (تصرّف).")))

A(s("",
    eyebrow("1 &#183; Play"),
    h2("Which PDCA step?"),
    pick(PD_ROUNDS, PD_CHOICES, ("Which PDCA step is it? Press one.", "أنهي خطوة في PDCA؟ دوس على واحدة."),
         ("Not this one. Ask: is it a goal, the change itself, a measurement, or a decision about what next?",
          "مش دي. اسأل: ده هدف، ولا التغيير نفسه، ولا قياس، ولا قرار عن اللي جاي؟"), "Action"),
    ar("لكل خطوة، أنهي جزء من PDCA: خطّط، ولا نفّذ، ولا تحقّق، ولا تصرّف؟")))

A(s("",
    eyebrow("1 &#183; Pause &amp; think"),
    h2("Which step tells you it worked?", "max-width:24ch"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">Which PDCA step tells you whether your change actually worked? <span class="ans">&#8212; <b>Check</b>: you measure the result and compare it with the goal.</span></li>'
    '<li class="' + QA + '">After Act, what comes next? <span class="ans">&#8212; <b>Plan</b> again: the cycle repeats.</span></li>'
    '<li class="reveal rv">The PDCA cycle is complete after one round. <span class="ans">&#8212; <b>false</b>: it is meaningful when repeated.</span></li>'
    '<li class="' + QA + '">Why change one thing at a time? <span class="ans">&#8212; so that, at Check, you know <b>which</b> change made the difference.</span></li>'
    '</ul>',
    ar("أنهي خطوة بتقولك التغيير نجح؟ تحقّق. وبعد تصرّف؟ نرجع نخطط تاني. والدورة مش بتخلص بعد مرة واحدة — معناها في التكرار.")))

# ---------------- part 2: design thinking ----------------

A(s("",
    eyebrow("Part 2 &#183; Design thinking"),
    h2("Find the problem from the user&#8217;s side"),
    fig(DTHINK),
    sub("<b>Design thinking</b>: a way of thinking that finds problems and creates solutions <b>from the user&#8217;s perspective</b>, in five steps. Based on the test, you may go back to Empathize or Define: improvement goes back and forth, not one way.",
        "max-width:62ch;margin-top:.3rem"),
    ar("التفكير التصميمي: طريقة مرنة عشان نفهم المشكلة من منظور المستخدم ونجرّب حلول ونحسّنها. الدرس بيستخدم نموذج شائع من خمس خطوات، وممكن نرجع بينهم بدل ما نمشي في خط واحد.")))

A(s("",
    eyebrow("2 &#183; The five steps"),
    h2("Empathize, Define, Ideate, Prototype, Test", "max-width:28ch"),
    '<table class="rise">'
    '<tr><th>Step</th><th>What you do</th><th>The club&#8217;s page</th></tr>'
    '<tr><td><b>1 Empathize</b></td><td>put yourself in the user&#8217;s place; understand their challenges and needs</td><td class="reveal"><span>watch five students try to sign up on their phones</span></td></tr>'
    '<tr><td><b>2 Define</b></td><td>from what you learned, state the problem to solve</td><td class="reveal"><span>&#8220;students on phones cannot find Sign up&#8221;</span></td></tr>'
    '<tr><td><b>3 Ideate</b></td><td>generate many ideas to solve it</td><td class="reveal"><span>twenty ideas in ten minutes</span></td></tr>'
    '<tr><td><b>4 Prototype</b></td><td>quickly make a prototype from the ideas</td><td class="reveal"><span>a paper sketch with a big button at the top</span></td></tr>'
    '<tr><td><b>5 Test</b></td><td>let users try it; collect their feedback</td><td class="reveal"><span>five students try the sketch; four find it at once</span></td></tr>'
    '</table>',
    sub("The Arabic book: Empathize uses observation, questions and suitable research.", "max-width:60ch;margin-top:.7rem;color:var(--soft)"),
    ar("التعاطف: افهم تجربة المستخدم واحتياجاته بالملاحظة والأسئلة. التعريف: وضّح المشكلة. توليد الأفكار: أفكار كتير. النموذج الأولي: حاجة سريعة تتجرّب. الاختبار: المستخدمين يجربوا ونجمع ملاحظاتهم.")))

A(s("",
    eyebrow("2 &#183; Play"),
    h2("Which design-thinking step?"),
    pick(DT_ROUNDS, DT_CHOICES, ("Which step is it? Press one.", "أنهي خطوة؟ دوس على واحدة."),
         ("Not this one. Ask: understanding users, naming the problem, many ideas, a quick draft, or users trying it?",
          "مش دي. اسأل: فهم المستخدم، ولا تسمية المشكلة، ولا أفكار كتير، ولا مسودة سريعة، ولا المستخدم بيجرّب؟"), "Action"),
    ar("لكل خطوة، أنهي مرحلة من التفكير التصميمي؟")))

A(s("",
    eyebrow("2 &#183; Worked example"),
    h2("True or false?"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="reveal rv tf-t">A &#183; The PDCA cycle is a method that repeats the four steps Plan &#8594; Do &#8594; Check &#8594; Act. <span class="ans">&#8212; <b>true</b>.</span></li>'
    '<li class="reveal rv">B &#183; Design thinking is a way of thinking that solves problems from the developer&#8217;s perspective. <span class="ans">&#8212; <b>false</b>: from the user&#8217;s perspective.</span></li>'
    '<li class="reveal rv tf-t">C &#183; In A/B testing, it is important to change only one element at a time. <span class="ans">&#8212; <b>true</b> (Part 3).</span></li>'
    '<li class="reveal rv">D &#183; The PDCA cycle is a method that is complete after one execution. <span class="ans">&#8212; <b>false</b>: it is meaningful when repeated.</span></li>'
    '</ul>',
    '<table class="rise" style="margin-top:.6rem">'
    '<tr><th>Description</th><th>Step</th></tr>'
    '<tr><td>Understand the user&#8217;s challenges and needs</td><td class="reveal"><span>A &#183; Empathize</span></td></tr>'
    '<tr><td>Clarify the problem to be solved</td><td class="reveal"><span>B &#183; Define</span></td></tr>'
    '<tr><td>Generate many ideas</td><td class="reveal"><span>C &#183; Ideate</span></td></tr>'
    '<tr><td>Quickly create a prototype</td><td class="reveal"><span>D &#183; Prototype</span></td></tr>'
    '<tr><td>Have users try the prototype</td><td class="reveal"><span>E &#183; Test</span></td></tr>'
    '</table>',
    ar("المثال المحلول: أ صح. ب غلط — من منظور المستخدم. جـ صح. د غلط — الدورة معناها في التكرار. وبعدين طابق كل وصف بخطوته.")))

# ---------------- part 3: A/B testing ----------------

A(s("",
    eyebrow("Part 3 &#183; A/B testing"),
    h2("Two versions, real users, the data decides", "max-width:28ch"),
    fig(ABRB),
    sub("<b>A/B testing</b>: prepare two patterns, A and B, show each to real users, and examine the data to see which is more effective. <i>e.g., a red Buy button (A) against a blue one (B): which gets clicked more?</i>",
        "max-width:62ch;margin-top:.3rem"),
    ar("اختبار A/B: تجربة بتقارن نسختين A و B بمقياس محدد من الأول، والزوار بيتوزّعوا عليهم بشكل عشوائي قدر الإمكان. مثال: زرار شراء أحمر قصاد زرار أزرق، أنهي بيتضغط أكتر؟")))

A(s("",
    eyebrow("3 &#183; Two key points"),
    h2("One change, enough data", "max-width:24ch"),
    '<table class="rise">'
    '<tr><th>Key point</th><th>Why</th></tr>'
    '<tr><td><b>1 &#183; Change only one element at a time</b></td><td>if several things change, you cannot tell which change made the difference</td></tr>'
    '<tr><td><b>2 &#183; Decide only after enough data</b></td><td>with a few visitors, chance can pick the &#8220;winner&#8221;</td></tr>'
    '</table>',
    sub("The Arabic book adds: decide the <b>metric</b> and how you will analyse it <b>before</b> the test; split the users or visits between A and B <b>as randomly as possible</b>; and if you test a bundle of changes, you learn the effect of the bundle, not of each element.",
        "max-width:62ch;margin-top:.8rem;color:var(--soft)"),
    ar("نقطتين: غيّر عنصر واحد بس كل مرة — لو غيّرت كذا حاجة مش هتعرف أنهي اللي أثّر. ومتقررش غير بعد بيانات كفاية. والكتاب العربي: حدّد المقياس وخطة التحليل قبل الاختبار، ووزّع الزوار عشوائيًا قدر الإمكان.")))

A(s("",
    eyebrow("3 &#183; Try it"),
    h2("Run an A/B test"),
    abtest(),
    ar("دوس «20 زائر» كذا مرة: الفايز بيتغيّر. وبعدين جرّب 1,000: B بتكسب تقريبًا كل مرة. عشان كده: متقررش غير بعد بيانات كفاية.")))

A(s("",
    eyebrow("3 &#183; Try"),
    h2("Choose the right one"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">Which is &#8220;Check&#8221; in the PDCA cycle: set the goal of reducing the bounce rate by 10%; change the home page design; measure the bounce rate after the change; consider another improvement? <span class="ans">&#8212; <b>measure the bounce rate after the change</b>.</span></li>'
    '<li class="' + QA + '">Which is NOT a proper way to run an A/B test: prepare two patterns and compare them; change several elements at the same time; decide only after enough data; show each pattern to real users? <span class="ans">&#8212; <b>change several elements at the same time</b>.</span></li>'
    '<li class="' + QA + '">The five design-thinking steps, in order&#8230; <span class="ans">&#8212; <b>Empathize, Define, Ideate, Prototype, Test</b>.</span></li>'
    '</ul>',
    ar("تدرّب: «تحقّق» = قيس بعد التغيير. الغلط في اختبار A/B = تغيّر كذا عنصر مع بعض. وخطوات التفكير التصميمي بالترتيب.")))

A(s("",
    eyebrow("Exam warning"),
    h2("Which one is NOT right?", "max-width:24ch"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">Design thinking is: analysing usage with numbers; finding problems and solutions from the user&#8217;s perspective; experts checking the UI by rules; drawing a layout blueprint? <span class="ans">&#8212; <b>from the user&#8217;s perspective</b>.</span></li>'
    '<li class="' + QA + '">The idea of website improvement: a perfect first site needs no improvement; improving the look is enough; improve gradually by repeating evaluation and improvement; use only A/B testing? <span class="ans">&#8212; <b>improve gradually by repeating</b>.</span></li>'
    '</ul>',
    sub("Other traps: Check is <b>measuring</b>, not changing; design thinking is <b>not</b> one-way; A/B testing is <b>not</b> about changing everything; heuristic evaluation and wireframes are 4-3 and 4-2, not design thinking.",
        "max-width:60ch;margin-top:.8rem;color:var(--soft)"),
    ar("خلّي بالك: التفكير التصميمي من منظور المستخدم. والتحسين بيتعمل تدريجيًا بتكرار التقييم والتحسين، مش مرة واحدة، ومش باختبار A/B لوحده.")))

# ---------------- part 4: loops, and unit 4 ----------------

A(s("",
    eyebrow("Exam-style question &#183; 6 marks"),
    h2("Why loops, not one perfect launch?", "max-width:24ch"),
    '<div class="rise vs">'
    '<div class="pane a"><h3>Explain&#8230;</h3><ul>'
    '<li>why a website team improves in repeated <b>PDCA cycles</b> instead of trying to build a perfect site in one go</li>'
    '<li>refer to: measuring results and acting on them</li>'
    '</ul></div>'
    '<div class="pane b"><h3>A plan for your answer</h3><ul>'
    '<li>the first version is only a guess: you learn from real use</li>'
    '<li>Plan a goal, Do one change</li>'
    '<li>Check: <b>measure</b> the result against the goal</li>'
    '<li>Act: keep what worked, change the rest &#8594; round again</li>'
    '</ul></div>'
    '</div>',
    ar("سؤال على نمط الامتحان: اشرح ليه فريق الموقع بيحسّن في دورات PDCA متكررة بدل ما يحاول يبني موقع مثالي مرة واحدة. راجع: قياس النتائج والتصرف بناءً عليها.")))

A(s("",
    eyebrow("Think as an engineer &#183; investigate &amp; decide"),
    h2("The club&#8217;s event page", "max-width:26ch"),
    sub("Your school club runs a web page for its yearly event, but few students sign up through it. You lead one round of improvement with the PDCA cycle.",
        "max-width:58ch;margin-top:.6rem"),
    '<ul class="rise check" style="margin-top:.8rem">'
    '<li><b>1 &#183; Check first.</b> Measure a starting number, e.g. how many of ten classmates find the Sign up link within five seconds.</li>'
    '<li><b>2 &#183; Plan one change.</b> From the users you watched, name the biggest obstacle for one group (e.g. a student on a small phone screen). Plan one change; write the goal as a number (&#8220;8 of 10 in five seconds&#8221;).</li>'
    '<li><b>3 &#183; Do, Check, Act &#8212; decide.</b> Make it, measure again, decide the next step. Pick one element for an A/B test, and say why only that one. In pairs, agree on the change to try first.</li>'
    '</ul>',
    ar("فكّر كمهندس: صفحة فعالية النادي عليها تسجيل قليل. 1 قيس نقطة بداية. 2 خطّط لتغيير واحد بهدف رقمي. 3 نفّذ وتحقّق وتصرّف، واختار عنصر واحد لاختبار A/B.")))

A(s("",
    eyebrow("In a new context"),
    h2("A Buy button nobody clicks", "max-width:26ch"),
    sub("An online shop finds that its Buy button is rarely clicked.", "max-width:56ch;margin-top:.7rem"),
    '<table class="rise">'
    '<tr><th>Describe&#8230;</th><th>One answer</th></tr>'
    '<tr><td><b>one A/B test</b> (one element)</td><td class="reveal"><span>A: the grey button; B: the same button in a bright colour; visits split at random</span></td></tr>'
    '<tr><td><b>one PDCA loop</b></td><td class="reveal"><span>Plan the goal (clicks up from 2% to 4%), Do the test, Check the clicks, Act: keep the winner, then plan the next change</span></td></tr>'
    '<tr><td><b>the number</b> that says it worked</td><td class="reveal"><span>the click rate on Buy (or the conversion rate)</span></td></tr>'
    '</table>',
    ar("طبّق: متجر أونلاين زرار الشراء فيه بيتضغط قليل. صف اختبار A/B بفرق واحد واضح، ودورة PDCA واحدة، والرقم اللي يقولك إنه نجح.")))

A(s("",
    eyebrow("Reflect &amp; challenge"),
    h2("Your turn to think", "max-width:24ch"),
    '<ul class="rise check" style="margin-top:.8rem">'
    '<li><b>Reflect:</b> think of a website you use often. Which one small change would help most, and how would you measure whether it worked?</li>'
    '<li><b>Challenge:</b> you may run only one A/B test this month on the event page. Choose the single element to test, predict which option will win and why, and say what number would prove you right or wrong.</li>'
    '</ul>',
    ar("فكّر: أنهي تغيير صغير في موقع بتستخدمه هيفرق أكتر، وهتقيس نجاحه إزاي؟ وتحدّي: اختبار A/B واحد بس الشهر ده — اختار العنصر، وتوقّع مين هيكسب، وأنهي رقم يثبت كلامك.")))

A(s("",
    eyebrow("Unit 4 &#183; the whole picture"),
    h2("Choose, design, evaluate, improve"),
    fig(UNIT4),
    sub("Each lesson of Unit 4 is one step of making a website for people: choose the right medium (4-1), design it for the user (4-2), evaluate it with numbers and voices (4-3), and improve it in loops (4-4) &#8212; which sends you back to design.",
        "max-width:62ch;margin-top:.3rem"),
    ar("الوحدة الرابعة في صورة واحدة: نختار الوسيلة (4-1)، ونصمّم للمستخدم (4-2)، ونقيّم بالأرقام والآراء (4-3)، ونحسّن في دورات (4-4) — وده بيرجّعنا للتصميم تاني.")))

A(s("",
    eyebrow("Key takeaway &middot; lesson 4-4"),
    h2("Improve in loops", "max-width:24ch"),
    '<p class="rise sub" style="max-width:60ch;margin-bottom:.6rem"><b>Hands up again:</b> everything at once, or one thing at a time? Now say why, with the words PDCA, Check and A/B.</p>'
    '<div class="rise statement"><em>PDCA</em> (Plan, Do, Check, Act) for continuous improvement, <em>design thinking</em> from the user&#8217;s side, and <em>A/B testing</em> to settle one change with data.</div>',
    ar("افتكر: حسّن في دورات — PDCA للتحسين المستمر، والتفكير التصميمي من جانب المستخدم، واختبار A/B لحسم تغيير واحد بالبيانات.")))

# ---------------- part 5: Qureo 46 ----------------

A(s("dark",
    '<div class="rise part">5</div>',
    h2("On the platform: functions, for of, %"),
    sub("Qureo chapter 46: three tools you know, working together &#8212; a function that answers a question, a loop over a list, and the remainder.", "max-width:56ch"),
    ar("الجزء الخامس على المنصة: الفصل 46 — تلات أدوات انت عارفها بتشتغل مع بعض: دالة بتجاوب سؤال، ولوب على قايمة، وباقي القسمة.")))

A(s("",
    eyebrow("5 &#183; A function that answers"),
    h2("return true or false"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(12px,1.4vw,18px)">' + hl('function isEven(n) {\n  return n % 2 === 0;\n}\n\nconsole.log(isEven(8));\nconsole.log(isEven(7));') + '</div>'
    + '</div><div>'
    '<table><tr><th>Part</th><th>It means</th></tr>'
    '<tr><td><b class="mono">function isEven(n)</b></td><td>a machine called isEven; n is what you give it</td></tr>'
    '<tr><td><b class="mono">n % 2 === 0</b></td><td>true when n shares into 2 with nothing left</td></tr>'
    '<tr><td><b class="mono">return</b></td><td>gives the answer back to whoever called it</td></tr>'
    '</table>'
    '<ul class="check" style="margin-top:.6rem">'
    '<li class="' + QA + '">What does it print? <span class="ans">&#8212; <b>true</b>, then <b>false</b>.</span></li>'
    '</ul></div></div>',
    ar("دالة isEven بتاخد رقم وبترجّع true لو زوجي و false لو فردي. return بترجّع الإجابة للمكان اللي نادى الدالة.")))

A(s("",
    eyebrow("5 &#183; Step by step"),
    h2("The function, inside a loop"),
    tracer(EVEN, ["n", "isEven(n)"],
           [{"ln": 4, "en": "A list of three numbers.", "ar": "قايمة فيها تلات أرقام."},
            {"ln": 5, "set": {"n": "3"}, "en": "The loop takes the first number: n is 3.", "ar": "اللوب بياخد أول رقم: n = 3."},
            {"ln": 6, "en": "The if calls isEven(3).", "ar": "الـ if بتنادي isEven(3)."},
            {"ln": 1, "set": {"isEven(n)": "false"}, "en": "Inside the function: 3 % 2 is 1, and 1 === 0 is false. It returns false.", "ar": "جوه الدالة: 3 % 2 = 1، و 1 === 0 غلط. بترجّع false."},
            {"ln": 9, "out": "3 is odd", "en": "false, so the else runs: 3 is odd.", "ar": "false، فالـ else بتشتغل: 3 is odd."},
            {"ln": 5, "set": {"n": "8"}, "en": "Next: n is 8.", "ar": "اللي بعده: n = 8."},
            {"ln": 1, "set": {"isEven(n)": "true"}, "en": "8 % 2 is 0: it returns true.", "ar": "8 % 2 = 0: بترجّع true."},
            {"ln": 7, "out": "8 is even", "en": "It prints 8 is even.", "ar": "بيطبع 8 is even."},
            {"ln": 5, "set": {"n": "5"}, "en": "Last: n is 5.", "ar": "آخر واحد: n = 5."},
            {"ln": 1, "set": {"isEven(n)": "false"}, "en": "5 % 2 is 1: false.", "ar": "5 % 2 = 1: false."},
            {"ln": 9, "out": "5 is odd", "en": "It prints 5 is odd.", "ar": "بيطبع 5 is odd."},
            {"ln": 11, "en": "No numbers left: the loop ends.", "ar": "الأرقام خلصت: اللوب خلص."}]),
    ar("دوس Next step: كل لفّة، اللوب بينادي الدالة، والدالة بترجّع true أو false، والـ if بتختار.")))

A(s("",
    eyebrow("5 &#183; Try it"),
    h2("A function that adds up a list"),
    jsrun(TOTAL, 10),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Press Run. Then add a price to the list.</li>'
    '<li>Write <span class="codeline">countEven(numbers)</span>: loop with for &#8230; of, and count the numbers where <span class="codeline">n % 2 === 0</span>.</li>'
    '<li>Print <span class="codeline">countEven([2, 7, 10, 13, 4])</span>. Predict first.</li>'
    '</ul>',
    ar("دوس Run: الدالة بتلف على الأسعار وتجمعهم وترجّع المجموع. اكتب دالة countEven بتعدّ الأرقام الزوجية، وجرّبها على [2, 7, 10, 13, 4].")))

A(s("",
    eyebrow("5 &#183; Your turn"),
    h2("Predict, then check"),
    codebox('function lastDigit(n) {\n  return n % 10;\n}\n\nlet years = [2024, 2026, 1999];\nfor (let y of years) {\n  console.log(lastDigit(y));\n}', "font-size:clamp(11px,1.3vw,17px)"),
    '<ul class="rise check" style="margin-top:.4rem">'
    '<li class="' + QA + '">What does it print? <span class="ans">&#8212; <b>4</b>, <b>6</b>, <b>9</b>: n % 10 is the last digit.</span></li>'
    '<li class="' + QA + '">What does <span class="codeline">lastDigit(15) === 5</span> give? <span class="ans">&#8212; <b>true</b>.</span></li>'
    '<li class="' + QA + '">What would print if <span class="codeline">return</span> were deleted? <span class="ans">&#8212; <b>undefined</b> three times: the function gives nothing back.</span></li>'
    '</ul>',
    ar("توقّع الأول، وبعدين دوس وشوف. من غير return الدالة مش بترجّع حاجة، فبيطبع undefined.")))

# ---------------- part 6: Qureo 47 ----------------

A(s("dark",
    '<div class="rise part">6</div>',
    h2("On the platform: switch (2), and the ! sign"),
    sub("Qureo chapter 47: several cases that share one block, and negation &#8212; turning true into false.", "max-width:56ch"),
    ar("الجزء السادس على المنصة: الفصل 47 — كذا case بيشتركوا في نفس الجزء، والنفي: نقلب true لـ false.")))

A(s("",
    eyebrow("6 &#183; switch (2)"),
    h2("Cases that share one block", "max-width:24ch"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(10px,1.15vw,15px)">' + hl(WEEK) + '</div>'
    + '</div><div>'
    '<ul class="check" style="margin-top:.4rem">'
    '<li>Write the cases one under the other, with nothing between them: they all run the <b>same</b> lines.</li>'
    '<li>&#8220;Fri&#8221; has no lines of its own, so it carries on into &#8220;Sat&#8221;&#8217;s lines &#8212; on purpose, this time.</li>'
    '<li class="' + QA + '">What does it print for "Sat"? For "Mon"? For "Holiday"? <span class="ans">&#8212; <b>Weekend: rest</b>; <b>School day</b>; <b>Not a day</b>.</span></li>'
    '</ul></div></div>',
    ar("لو كتبت كذا case تحت بعض من غير سطور بينهم، كلهم بيشغّلوا نفس السطور. Fri مفيش تحتها حاجة، فبتكمّل في سطور Sat — المرة دي عن قصد.")))

A(s("",
    eyebrow("6 &#183; Try it"),
    h2("Weekend or school day?"),
    jsrun(WEEK, 18),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Press Run. Change <span class="codeline">day</span> to "Fri", then "Tue", then "Holiday".</li>'
    '<li>Delete the first <span class="codeline">break;</span> and run "Sat" again. What prints, and why?</li>'
    '</ul>',
    ar("دوس Run وغيّر اليوم. وبعدين امسح أول break وجرّب Sat تاني: هيكمّل في سطور School day.")))

A(s("",
    eyebrow("6 &#183; Negation"),
    h2("The ! sign means &#8220;not&#8221;", "max-width:24ch"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(12px,1.35vw,17px)">' + hl(NOT) + '</div>'
    + '</div><div>'
    '<table><tr><th>Code</th><th>Gives</th></tr>'
    '<tr><td class="mono">!true</td><td class="reveal"><span>false</span></td></tr>'
    '<tr><td class="mono">!false</td><td class="reveal"><span>true</span></td></tr>'
    '<tr><td class="mono">!(5 &gt; 3)</td><td class="reveal"><span>false: 5 &gt; 3 is true</span></td></tr>'
    '<tr><td class="mono">!isEven(7)</td><td class="reveal"><span>true: 7 is not even</span></td></tr>'
    '</table>'
    '<ul class="check" style="margin-top:.6rem">'
    '<li class="' + QA + '">What does the code print? <span class="ans">&#8212; <b>Please log in</b>, <b>false</b>, <b>false</b>.</span></li>'
    '</ul></div></div>',
    ar("علامة ! معناها «مش»: بتقلب true لـ false و false لـ true. <span class='mono' dir='ltr'>if (!loggedIn)</span> يعني «لو مش داخل».")))

A(s("",
    eyebrow("6 &#183; Your turn"),
    h2("Predict, then check"),
    '<table class="rise">'
    '<tr><th>Code</th><th>Gives</th></tr>'
    '<tr><td class="mono">!(3 === 3)</td><td class="reveal"><span>false</span></td></tr>'
    '<tr><td class="mono">!(10 &lt; 2)</td><td class="reveal"><span>true</span></td></tr>'
    '<tr><td class="mono">!isEven(4)</td><td class="reveal"><span>false</span></td></tr>'
    '<tr><td class="mono">7 !== 7</td><td class="reveal"><span>false: the same as !(7 === 7)</span></td></tr>'
    '<tr><td>switch with <span class="mono">case "Fri": case "Sat":</span> and day "Fri"</td><td class="reveal"><span>the Fri/Sat block runs</span></td></tr>'
    '</table>',
    ar("توقّع الأول: true ولا false؟ وبعدين دوس. <span class='mono' dir='ltr'>!==</span> معناها نفس «مش ===».")))

# ---------------- part 7: Qureo 48 ----------------

A(s("dark",
    '<div class="rise part">7</div>',
    h2("Comprehension check: chapters 46 and 47"),
    sub("Qureo chapter 48 reviews them together: a function with a switch inside, a loop, and !.", "max-width:56ch"),
    ar("الجزء السابع: الفصل 48 — مراجعة الفصلين 46 و 47 مع بعض: دالة جواها switch، ولوب، و !.")))

A(s("",
    eyebrow("7 &#183; Mini project"),
    h2("School day, or rest?"),
    jsrun(REVIEW, 18),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Run it. Why is there no <span class="codeline">break</span> after <span class="codeline">return true;</span>?</li>'
    '<li>Add "Mon" and "Fri" to the list. Predict first.</li>'
    '<li>Rewrite the if without <span class="codeline">!</span>: swap the two blocks.</li>'
    '</ul>',
    ar("مشروع صغير: دالة isWeekend جواها switch بترجّع true أو false، ولوب على الأيام، و ! بتقلب النتيجة. مفيش break بعد return لأن return بتخرج من الدالة على طول.")))

A(s("",
    eyebrow("7 &#183; Review &#183; your turn"),
    h2("Functions, switch and !, quick-fire"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">The word that gives a function&#8217;s answer back&#8230; <span class="ans">&#8212; <b>return</b>.</span></li>'
    '<li class="' + QA + '"><span class="codeline">isEven(9)</span> gives&#8230; <span class="ans">&#8212; <b>false</b>.</span></li>'
    '<li class="' + QA + '"><span class="codeline">!isEven(9)</span> gives&#8230; <span class="ans">&#8212; <b>true</b>.</span></li>'
    '<li class="' + QA + '">Two cases written one under the other, with nothing between&#8230; <span class="ans">&#8212; they run the <b>same</b> block.</span></li>'
    '<li class="' + QA + '">In the mini project, &#8220;Sun&#8221; prints&#8230; <span class="ans">&#8212; <b>Sun: school</b>.</span></li>'
    '<li class="' + QA + '">Why no break after return? <span class="ans">&#8212; return already <b>leaves</b> the function.</span></li>'
    '</ul>',
    ar("مراجعة سريعة: فكّر في كل سطر الأول، وبعدين دوس عليه.")))

A(s("dark",
    eyebrow("Remember these"),
    h2("What we learned"),
    '<ul class="rise check">'
    '<li><b>PDCA</b>: Plan (goal, plan), Do (change), Check (measure against the goal), Act (keep it or change the plan) &#8212; repeated.</li>'
    '<li><b>Design thinking</b>: Empathize, Define, Ideate, Prototype, Test &#8212; from the user&#8217;s side, back and forth.</li>'
    '<li><b>A/B testing</b>: two versions to real users; change <b>one</b> element; decide after <b>enough data</b>.</li>'
    '<li>Unit 4: choose the medium, design for the user, evaluate, <b>improve in loops</b>.</li>'
    '<li>A function can <b>return</b> true or false; cases can share a block; <b>!</b> means not.</li>'
    '</ul>',
    ar("PDCA بتتكرر • التفكير التصميمي خمس خطوات من جانب المستخدم • اختبار A/B: عنصر واحد وبيانات كفاية • الدالة بترجّع إجابة • case كذا واحدة لنفس الجزء • ! يعني مش.")))

# QR -- must stay last
A(s("dark",
    eyebrow("Before you go"),
    h2("Exam &#8212; Lecture 15"),
    '<div class="rise qrwrap qrgate" id="qrgate" role="button" tabindex="0" '
    'aria-label="Reveal the exam code">'
    '<div class="qrhide"><b>Exam code hidden</b>'
    '<span>The code appears when your teacher reveals it &#8212; press <kbd>E</kbd></span>'
    '<span class="ar">الكود بيظهر لما المدرّس يعرضه &#8212; اضغط E</span></div>'
    '<img id="qr" alt="QR code linking to the Lecture 15 quiz" width="250" height="250">'
    '<div class="txt"><p class="sub">It covers lesson 4-4 and Qureo chapters 46 to 48. '
    'At the end it shows you, section by section, which parts to read again.</p>'
    '<p class="sub mono" style="margin-top:.7rem;font-size:clamp(12px,1.3vw,17px)">'
    '<a id="quizLink" href="../quiz/"></a></p></div>'
    '</div>',
    ar("امتحان على الدرس 4-4 والفصول من 46 لـ 48 على المنصة. في الآخر هيوضحلك انت ضعيف في أنهي جزء بالظبط.")))


def port_lightbox(out):
    """Copy lecture2's photo lightbox in: its CSS, its dialog markup, and the
    navigation handlers guarded by zoomOpen().

    The checker requires that guard once a deck carries photographs — an arrow
    key must not move the slide behind an open photo. This runs as part of the
    build so a rebuild cannot silently drop it, which it did once already."""
    if "#zoom" in out:
        return out
    l2 = io.open("lecture2/slides/index.html", encoding="utf-8").read()
    SCRIPT = l2.index("<script>")

    css = l2[l2.index(".shot img{cursor:zoom-in}"):
             l2.index("@media print{#zoom{display:none!important}}")
             + len("@media print{#zoom{display:none!important}}")]
    markup = re.search(r'<div id="zoom".*?</div>\s*(?=<script>|<div id="nav")',
                       l2, re.DOTALL).group(0).rstrip()
    # Index from the script tag. The same comment heading appears in the CSS,
    # and slicing from the first occurrence swallows the end of the style
    # block, the body and the opening script tag.
    block = l2[l2.index("/* ---- photo lightbox ---", SCRIPT):
               l2.index("const start = parseInt(location.hash", SCRIPT)].rstrip()
    for bad in ("</style>", "<script>", "<section"):
        assert bad not in block, "lightbox block swallowed %s" % bad

    out = out.replace("</style>", css + "\n</style>", 1)
    out = out.replace('<div id="nav">', markup + "\n\n" + '<div id="nav">', 1)
    key = out.index("addEventListener('keydown'")
    end = out.index("const start = parseInt(location.hash", key)
    out = out[:key] + block + "\n\n" + out[end:]

    # images land after first paint and change the height fit() measured
    hook = ("/* images arrive after first paint and change the height under us */\n"
            "Array.from(document.images).forEach(function(img){\n"
            "  if(!img.complete) img.addEventListener('load', refit);\n"
            "});\n\n")
    if "img.addEventListener('load', refit)" not in out:
        out = out.replace("function go(n){", hook + "function go(n){", 1)

    assert out.count("</style>") == 1 and out.count("<script>") == 1
    return out


GATE_CSS = """
/* ---------- exam code, covered until the teacher reveals it ---------- */
.qrgate{position:relative;cursor:pointer}
.qrgate .qrhide{
  position:absolute; inset:0; z-index:2;
  display:flex; flex-direction:column; align-items:center; justify-content:center;
  gap:.35rem; text-align:center; padding:1rem;
  background:#16233F; border-radius:12px;
}
.qrgate.on .qrhide{display:none}
.qrgate .qrhide b{font-size:clamp(14px,1.7vw,22px); color:var(--paper)}
.qrgate .qrhide span{font-size:clamp(11px,1.15vw,15px); color:#A8B2C6; max-width:34ch}
.qrgate kbd{font:inherit; font-weight:600; background:rgba(255,255,255,.16);
  border-radius:4px; padding:0 .35em}
@media print{.qrgate .qrhide{display:none}}
"""

def gate_js(out):
 """Wire the reveal. Kept out of the QR-building code so the code is still
 generated from LECTURE.quizUrl exactly as the checker requires -- it is only
 covered up until the teacher asks for it."""
 hook = """
/* ---- exam code stays covered until the teacher reveals it ----------------
   The deck is published, so a student can open it at home. Hiding the code
   behind a deliberate action keeps the exam something taken in the lesson.
   Not security -- the quiz URL is guessable -- but it stops the easy path. */
(function(){
  const gate = document.getElementById('qrgate');
  if(!gate) return;
  /* Take the generated src off the image and hold it here, so the code is
     never fetched or drawn until it is asked for. A cover alone is not
     enough: a partly transparent panel still leaves a scannable code. */
  /* The code is still generated from LECTURE.quizUrl on load -- the repo's
     harness checks that, and it is what stops a stale QR shipping. It is the
     VIEW that is gated: an opaque panel sits over it until revealed.

     Worth being straight about what this is: the quiz address is guessable
     from the slides address, so this stops the code being handed to a class
     in advance, not a student who goes looking. */
  const link = document.getElementById('quizLink');
  const href = link ? link.textContent : '';
  if(link) link.textContent = '';
  function reveal(){
    gate.classList.add('on');
    if(link && href) link.textContent = href;
  }
  /* the dashboard sets this, and it is served from the same origin, so the
     teacher's own browser can have the code already showing. Storage throws
     in a private window, so the deck must work without it. */
  try {
    if(localStorage.getItem('pgteach.examCode') === 'shown') reveal();
  } catch(e){}

  gate.addEventListener('click', reveal);
  gate.addEventListener('keydown', function(e){
    if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); reveal(); }
  });
  addEventListener('keydown', function(e){
    if(zoomOpen && zoomOpen()) return;
    if(e.key === 'e' || e.key === 'E') reveal();
  });
})();
"""
 anchor = "const start = parseInt(location.hash"
 return out.replace(anchor, hook.strip() + chr(10) + chr(10) + anchor, 1)


ENGAGE_CSS = """
/* ---- side visuals (see VIZ in the builder) ---- */
.split{display:grid; grid-template-columns:minmax(0,1.2fr) minmax(0,1fr); gap:clamp(28px,4vw,80px); align-items:center}
.split>.main{min-width:0}
.viz{max-width:520px; width:100%; justify-self:center; cursor:pointer; -webkit-tap-highlight-color:transparent}
.viz svg{width:100%; height:auto; display:block; overflow:visible}
@media(max-width:1000px){.split{display:block} .split>.viz{display:none}}
p.vcap{margin-top:.8rem; text-align:center; font-size:clamp(13px,1.2vw,17px); color:var(--soft); line-height:1.5}
p.vcap b{display:block; color:var(--ink); font-weight:600}
p.vcap span{display:block; font-size:.92em}
.dark p.vcap{color:#AAB6CC} .dark p.vcap b{color:var(--paper)}
.viz .lbl{font:600 13px Inter,system-ui,sans-serif; fill:var(--soft)}
.viz .lbl.mid{text-anchor:middle} .viz .lbl.sm2{font-size:11px}
.viz .ntext{font:600 15px Inter,system-ui,sans-serif; fill:var(--ink); text-anchor:middle}
.viz .ntext.sm{font-size:12px; font-weight:500; fill:var(--soft)}
.dark .viz .ntext{fill:var(--paper)} .dark .viz .ntext.ink{fill:var(--ink)}
.viz .node rect{fill:var(--white); stroke:var(--line); stroke-width:1.5}
.dark .viz .node rect{fill:#1F2E4F; stroke:#3A4867}
.viz .node rect.core,.dark .viz .node rect.core{fill:var(--gold-pale); stroke:var(--gold)}
.viz .wire{stroke:var(--teal); stroke-width:3; fill:none; stroke-dasharray:6 7}
.dark .viz .wire{stroke:var(--gold)}
.viz .tA,.viz .node rect.tA{fill:var(--teal)} .viz .tB,.viz .node rect.tB{fill:var(--gold)}
.viz .node rect.bar{stroke:none}
.viz .vk{stroke:var(--teal); stroke-width:3.5; fill:none; stroke-linecap:round; stroke-linejoin:round}
.viz .vx{stroke:var(--wrong); stroke-width:3.5; fill:none; stroke-linecap:round}
.viz .qmark{font:700 44px Fraunces,serif; fill:var(--gold); text-anchor:middle}
.viz .bar{rx:3}
/* rows, tiles, chips */
.drow{display:flex; align-items:center; gap:.7rem; background:var(--white); border:1px solid var(--line); border-radius:12px; padding:.75rem 1rem; margin-bottom:.65rem; font-size:clamp(14px,1.3vw,18px)}
.drow .dico{font-size:1.5em} .drow .dai{background:var(--gold-pale); color:var(--ink); font-weight:700; border-radius:8px; padding:.15rem .5rem; font-size:.85em}
.drow .darrow{color:var(--teal); font-weight:700} .drow .dt{color:var(--ink)}
.tiles{display:grid; grid-template-columns:1fr 1fr; gap:.8rem}
.tile{background:#1F2E4F; border:1px solid #3A4867; border-radius:14px; padding:1rem; text-align:center; color:var(--paper)}
.tile span{display:block; font-size:2em; line-height:1.2} .tile b{display:block; margin-top:.3rem; font-size:clamp(14px,1.3vw,18px)}
.tile i{display:block; font-style:normal; color:#AAB6CC; font-size:clamp(12px,1.05vw,15px)}
.pchip{display:flex; align-items:center; gap:.8rem; background:var(--white); border:1px solid var(--line); border-left:4px solid var(--gold); border-radius:12px; padding:.8rem 1rem; margin-bottom:.6rem; font-weight:600; font-size:clamp(15px,1.4vw,20px); color:var(--ink)}
.pchip span{font-size:1.3em}
/* rings */
.viz .track{fill:none; stroke:#3A4867; stroke-width:12}
.viz .ring{fill:none; stroke:var(--gold); stroke-width:12; stroke-linecap:round; transform:rotate(-90deg); transform-origin:100px 100px; stroke-dasharray:503; stroke-dashoffset:0}
.viz .big{font:700 46px Fraunces,serif; fill:var(--paper); text-anchor:middle}
.viz .small{font:500 15px Inter,system-ui,sans-serif; fill:#AAB6CC; text-anchor:middle}
.tps{display:flex; justify-content:center; gap:.5rem; margin-top:.9rem}
.tps span{border:1px solid #3A4867; border-radius:99px; padding:.25rem .8rem; color:var(--paper); font-size:clamp(13px,1.15vw,16px)}

/* motion: only on the slide being shown, so opening the slide plays it */
@keyframes vIn{from{opacity:0; transform:translateY(10px)} to{opacity:1; transform:none}}
@keyframes vPop{0%{opacity:0; transform:scale(.3)} 70%{opacity:1; transform:scale(1.25)} 100%{transform:scale(1)}}
@keyframes vDash{to{stroke-dashoffset:-26}}
@keyframes vScan{0%{opacity:.85; transform:translateY(0)} 90%{opacity:.85; transform:translateY(190px)} 100%{opacity:0; transform:translateY(190px)}}
@keyframes vGrowY{from{transform:scaleY(0)} to{transform:scaleY(1)}}
@keyframes vGrowX{from{transform:scaleX(0)} to{transform:scaleX(1)}}
@keyframes vBreathe{0%,100%{opacity:.35; transform:scale(.92)} 50%{opacity:1; transform:scale(1.08)}}
@keyframes vStrike{from{opacity:1; text-decoration-color:transparent} to{opacity:.35}}
@keyframes vGlow{0%,100%{box-shadow:0 0 0 0 rgba(201,150,59,0)} 50%{box-shadow:0 0 0 6px rgba(201,150,59,.35)}}
@keyframes vDrop{from{width:88%; background:var(--teal)} to{width:28%; background:var(--wrong)}}
@keyframes vRing{from{stroke-dashoffset:0} to{stroke-dashoffset:503}}
@keyframes vRingFill{from{stroke-dashoffset:503} to{stroke-dashoffset:0}}
@keyframes vHideBox{0%,45%{opacity:1} 100%{opacity:0}}
@keyframes vShowThen{0%,45%{opacity:1} 60%,100%{opacity:0}}
@keyframes vLateIn{0%,55%{opacity:0} 100%{opacity:1}}
.slide.on .viz .wire{animation:vDash 1s linear infinite}
.slide.on .viz .n1{animation:vIn .45s .2s both} .slide.on .viz .n2{animation:vIn .45s .6s both} .slide.on .viz .n3{animation:vIn .45s 1s both}
.slide.on .viz .qmark{animation:vBreathe 2.2s 1.4s ease-in-out infinite both; transform-box:fill-box; transform-origin:center}
.slide.on .viz .vk,.slide.on .viz .vx{animation:vPop .45s cubic-bezier(.2,.8,.3,1.2) both; transform-box:fill-box; transform-origin:center}
.slide.on .viz .grow{animation:vGrowY .6s cubic-bezier(.2,.8,.3,1) both; transform-box:fill-box; transform-origin:bottom}
.slide.on .viz .drow,.slide.on .viz .tile,.slide.on .viz .pchip,.slide.on .viz .ustep,.slide.on .viz .tps span{animation:vIn .45s both}
.slide.on .viz .ring{animation:vRing 60s .4s linear both}

/* lecture 5's drawings */
.timer{max-width:320px}
.slide:not(.dark) .timer .big{fill:var(--ink)} .slide:not(.dark) .timer .small{fill:var(--soft)}
.slide:not(.dark) .timer .track{stroke:var(--line)} .slide:not(.dark) .tps span{border-color:var(--line); color:var(--ink)}
.shopv .sv{display:grid; grid-template-columns:auto 1fr; column-gap:.8rem; align-items:center; background:var(--white); border:1px solid var(--line); border-radius:12px; padding:.75rem 1rem; margin-bottom:.6rem; font-size:clamp(14px,1.3vw,18px); color:var(--ink)}
.shopv .sv span{grid-row:span 2; font-size:1.6em} .shopv .sv i{font-style:normal; color:var(--soft); font-size:.85em}
.shopv .sv3{border-color:var(--wrong); background:#FBF0EE}
.slide.on .viz .sv{animation:vIn .45s both} .slide.on .viz .sv2{animation-delay:.5s} .slide.on .viz .sv3{animation-delay:1s}
.viz .bar0{fill:var(--white); stroke:var(--line); stroke-width:2}
.dark .viz .bar0{fill:#1F2E4F; stroke:#3A4867}
.viz .url{font:600 19px Inter,system-ui,sans-serif; fill:var(--teal)}
.dark .viz .url{fill:var(--gold)} .viz .url.host{fill:var(--soft); font-weight:500} .dark .viz .url.host{fill:#AAB6CC}
.viz .lkbody{fill:var(--gold)} .viz .lkshackle{fill:none; stroke:var(--gold); stroke-width:3}
.viz .body{fill:var(--gold)} .viz .shackle{fill:none; stroke:var(--gold); stroke-width:14; stroke-linecap:round}
.viz .hole{fill:var(--ink)}
.drow small{color:var(--soft); font-size:.85em}
.msg{position:relative; font:600 clamp(16px,1.6vw,22px) ui-monospace,Consolas,monospace; background:var(--white); border:1px solid var(--line); border-radius:12px; padding:.7rem 1rem; text-align:center; color:var(--ink)}
.msg.cipher{background:var(--ink); color:var(--gold); border-color:var(--ink)}
.msg.cipher .c0{position:absolute; left:0; right:0; opacity:0; color:var(--paper)}
.kk{text-align:center; color:var(--teal); font-weight:600; margin:.45rem 0; font-size:clamp(13px,1.2vw,16px)}
.kk span{color:var(--soft); font-weight:500}
.cert{background:var(--white); border:1px solid var(--line); border-top:5px solid var(--teal); border-radius:14px; padding:1rem 1.2rem}
.certh{font:600 1.15em Fraunces,serif; color:var(--ink)}
.certn{font-family:ui-monospace,Consolas,monospace; color:var(--soft); margin:.3rem 0 .7rem}
.ck{display:flex; gap:.6rem; align-items:center; padding:.45rem 0; border-top:1px dashed var(--line); color:var(--ink); font-size:clamp(13px,1.2vw,16px)}
.ck b{color:var(--teal); display:inline-block}
.leak>div{border-radius:12px; padding:.75rem 1rem; margin-bottom:.55rem; font-size:clamp(14px,1.3vw,18px)}
.lk1{background:var(--white); border:1px solid var(--line); display:flex; justify-content:space-between; align-items:center; color:var(--ink)}
.lk1 em{font-style:normal; font-weight:700; color:var(--wrong); border:2px solid var(--wrong); border-radius:6px; padding:0 .4rem; display:inline-block; transform:rotate(-6deg)}
.leak .lkarrow{color:var(--soft); text-align:center; padding:.1rem 0}
.lk2{background:var(--gold-pale); color:var(--ink)}
.lk3{background:var(--teal-pale); color:var(--teal); font-weight:700; text-align:center}
.pchip div small{display:block; font-weight:500; color:var(--soft); font-size:.8em}
.ustep2{display:flex; gap:.8rem; align-items:center; background:var(--white); border:1px solid var(--line); border-radius:12px; padding:.75rem 1rem; margin-bottom:.6rem; color:var(--soft); font-size:clamp(14px,1.3vw,18px)}
.ustep2 b{color:var(--ink); font-family:Fraunces,serif; font-size:1.2em}
.ustep2.now{border-color:var(--teal); border-left:5px solid var(--teal); color:var(--ink); background:var(--teal-pale)}
@keyframes vShackle{0%,30%{transform:translateY(-24px)} 70%{transform:translateY(3px)} 100%{transform:none}}
.slide.on .viz .shackle{animation:vShackle 1.4s .3s cubic-bezier(.3,.7,.3,1.2) both}
.slide.on .viz .lockmini{animation:vPop .45s 1.5s both; transform-box:fill-box; transform-origin:center}
.slide.on .viz .url{animation:vIn .5s 1.7s both}
.slide.on .viz .msg.plain{animation:vIn .45s .2s both}
.slide.on .viz .kk{animation:vIn .45s .7s both}
.slide.on .viz .msg.cipher{animation:vIn .45s 1.1s both}
.slide.on .viz .msg.cipher .c0{animation:vShowThen 1.4s 1.1s both}
.slide.on .viz .msg.cipher .c1{animation:vLateIn 1.4s 1.1s both; display:inline-block}
.slide.on .viz .kk.late{animation-delay:2.5s}
.slide.on .viz .msg.late2{animation-delay:2.9s}
.slide.on .viz .ck{animation:vIn .45s both}
.slide.on .viz .ck b{animation:vPop .45s .3s both}
.slide.on .viz .lk1{animation:vIn .45s .2s both}
.slide.on .viz .lk1 em{animation:vPop .45s .8s both}
.slide.on .viz .lkarrow{animation:vIn .45s 1.2s both}
.slide.on .viz .lk2{animation:vIn .45s 1.7s both}
.slide.on .viz .lk3{animation:vPop .5s 2.3s both}
.slide.on .viz .ustep2{animation:vIn .45s both}
/* a statement that is true gets a tick when revealed, not the cross */
.check li.rv.tf-t.shown::before{content:"\\2713"; color:var(--teal)}

/* lecture 15's drawings */
.statement.def{font-size:clamp(18px,2.15vw,30px); line-height:1.28; max-width:46ch}
/* code cards, as lecture 8; no ligatures, so === reads as typed */
.code{display:block; background:var(--ink); color:#E6EDF3; text-align:left; padding:clamp(12px,1.7vw,22px); border-radius:12px; margin:.9rem 0 .4rem; font-family:"JetBrains Mono",monospace; font-size:clamp(13px,1.6vw,21px); line-height:1.6; white-space:pre; overflow-x:auto; max-width:100%}
.code .k,.tcode .k{color:#FF9D7A} .code .s,.tcode .s{color:#8FE3D6} .code .n,.tcode .n{color:#F7C66B} .code .f,.tcode .f{color:#9DC7FF} .code .c,.tcode .c{color:#7C8B99}
.code,.tcode,.mono,.codeline,code,.qcode,.jsrun textarea{font-variant-ligatures:none; font-feature-settings:"liga" 0,"calt" 0}
.codeline{display:inline-block; background:var(--ink); color:#8FE3D6; padding:.25em .6em; border-radius:7px; font-family:"JetBrains Mono",monospace; font-size:.9em}
.part{font:600 clamp(46px,9vw,120px)/1 Fraunces,serif; color:var(--gold)}
.twocol{display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:clamp(14px,2vw,30px); align-items:start; margin-top:.6rem}
@media(max-width:760px){.twocol{grid-template-columns:1fr}}
/* the diagrams' moving arrows */
.slide.on svg .go{stroke-dasharray:10 7; animation:goDash 1.1s linear infinite}
@keyframes goDash{to{stroke-dashoffset:-34}}
/* the code tracer, as lectures 9 and 10 */
.stepper{display:grid; grid-template-columns:1.15fr 1fr; gap:clamp(12px,1.8vw,26px); margin-top:.9rem; align-items:start}
@media(max-width:760px){.stepper{grid-template-columns:1fr}}
.tcode{background:var(--ink); color:#E6EDF3; border-radius:12px; padding:clamp(10px,1.3vw,16px); font-family:"JetBrains Mono",monospace; font-size:clamp(12px,1.35vw,17px); line-height:1.6; overflow-x:auto}
.tcode .ln{display:block; padding:0 .45em; border-radius:6px; white-space:pre; transition:background .25s,box-shadow .25s}
.tcode .ln.hot{background:rgba(247,198,107,.2); box-shadow:inset 4px 0 0 #F7C66B}
.tcons{margin-top:.6rem; background:#0B1324; color:#7CE38F; border-radius:10px; padding:.55em .9em; font-family:"JetBrains Mono",monospace; font-size:clamp(12px,1.4vw,18px); min-height:3.6em}
.tcons .lbl{display:block; color:#7C8B99; font-size:.72em; margin-bottom:.2em}
.tcons .line{display:block; white-space:pre-wrap; animation:typeIn .5s steps(16) both}
.tcons .line.err{color:#FF8A80} .tcons .line.dim{color:#7C8B99}
@keyframes typeIn{from{clip-path:inset(0 100% 0 0)} to{clip-path:inset(0 0 0 0)}}
.tlbl{font-size:clamp(12px,1.25vw,16px); font-weight:600; color:var(--soft); margin-bottom:.3rem}
.boxes{display:flex; gap:.5rem; flex-wrap:wrap}
.box{display:flex; align-items:center; gap:.35em; font-family:"JetBrains Mono",monospace; font-size:clamp(13px,1.55vw,20px)}
.box b{min-width:3.2em; text-align:center; border:2px dashed var(--teal); border-radius:10px; padding:.15em .55em; color:var(--teal); background:var(--teal-pale)}
.box b.pop{animation:revealPop .6s cubic-bezier(.2,.8,.3,1.1) both}
.tstat{margin-top:.7rem; font-size:clamp(13px,1.45vw,19px); min-height:4.6em; line-height:1.45; color:var(--ink)}
.tstat .ar{display:block; margin-top:.25em; color:var(--soft); direction:rtl}
.tbtns{display:flex; gap:.5rem; flex-wrap:wrap; margin-top:.5rem}
.tbtns button{font:inherit; font-size:clamp(13px,1.35vw,17px); font-weight:600; border-radius:9px; padding:.5em 1em; cursor:pointer; background:var(--teal); color:#fff; border:1px solid var(--teal)}
.tbtns button.alt{background:#fff; color:var(--ink); border-color:var(--line)}
.tbtns button:disabled{opacity:.4; cursor:default}
/* rows of choice buttons and the note under a demo, as lecture 11 */
.lbtns{display:flex; gap:.45rem; flex-wrap:wrap; margin:.5rem 0 .7rem}
.lbtns button{font:inherit; font-size:clamp(13px,1.35vw,17px); font-weight:600; border-radius:9px; padding:.5em 1em; cursor:pointer; background:#fff; color:var(--ink); border:2px solid var(--line); transition:border-color .2s,background .2s,transform .2s}
.lbtns button span{margin-right:.35em}
.lbtns button.on{border-color:var(--teal); background:var(--teal-pale); color:var(--teal)}
.lnote{margin-top:.7rem; font-size:clamp(13px,1.45vw,19px); min-height:3.2em; line-height:1.45; color:var(--ink)}
.lnote .ar{display:block; margin-top:.25em; color:var(--soft); direction:rtl}
/* the pick game (lecture 12) */
.pick{max-width:900px}
.pkhead{display:flex; justify-content:space-between; gap:1rem; font-weight:600; color:var(--soft); font-size:clamp(12px,1.3vw,17px)}
.pkscore{color:var(--teal)}
.pkq{margin:.5rem 0 .2rem; background:var(--gold-pale); border-radius:12px; padding:clamp(10px,1.4vw,18px)}
.pkq .en{display:block; font-size:clamp(16px,1.9vw,25px); line-height:1.35; color:var(--ink)}
.pkq .ar{display:block; margin-top:.3em; color:var(--soft); direction:rtl; font-size:clamp(13px,1.45vw,19px)}
.pkb button.ok{border-color:#2D7A4B; background:#E3F4E8; color:#1F5C36; transform:scale(1.06)}
.pkb button.also{border-color:#2D7A4B; border-style:dashed}
.pkb button.no{border-color:var(--wrong); color:var(--wrong); opacity:.6; animation:pkShake .35s}
@keyframes pkShake{25%{transform:translateX(-5px)} 75%{transform:translateX(5px)}}
/* the live JavaScript box */
.jsrun{display:grid; grid-template-columns:minmax(0,1.1fr) minmax(0,1fr); gap:clamp(12px,1.8vw,24px); margin-top:.7rem; align-items:start}
@media(max-width:760px){.jsrun{grid-template-columns:1fr}}
.jsrun textarea{width:100%; font-family:"JetBrains Mono",monospace; font-size:clamp(12px,1.35vw,17px); line-height:1.55; background:var(--ink); color:#E6EDF3; border:0; border-radius:12px; padding:.8rem; resize:vertical; tab-size:2}
.jsrun .jout{margin-top:0; min-height:8em; max-height:min(16em,45vh); overflow-y:auto}
/* run the PDCA loop */
.pdca{max-width:980px}
.pdsteps{display:flex; gap:.4rem; flex-wrap:wrap; margin:.3rem 0 .6rem}
.pdsteps span{border:2px solid var(--line); border-radius:99px; padding:.2em .9em; font-weight:700; color:var(--soft); font-size:clamp(12px,1.3vw,16px); transition:all .3s}
.pdsteps span.on{border-color:var(--teal); background:var(--teal); color:#fff; transform:scale(1.06)}
.pdrow{display:grid; grid-template-columns:minmax(0,1.15fr) minmax(0,1fr); gap:clamp(12px,1.8vw,24px); align-items:start}
@media(max-width:760px){.pdrow{grid-template-columns:1fr}}
.pdch{flex-direction:column; align-items:stretch; margin:.2rem 0 .4rem}
.pdch button{text-align:left; font-size:clamp(12px,1.25vw,16px); padding:.4em .8em}
.pdch button:disabled{opacity:.4; cursor:default; text-decoration:line-through}
.pdbars{position:relative; background:#fff; border:2px solid var(--line); border-radius:12px; padding:.6rem .7rem; display:grid; gap:.35rem}
.pdbar{display:grid; grid-template-columns:5.2em minmax(0,1fr) 6.5em; align-items:center; gap:.4rem; font-size:clamp(12px,1.25vw,16px)}
.pdl{color:var(--soft); font-weight:600}
.pdt{position:relative; height:1.15em; background:#F3F4F6; border-radius:6px}
.pdt::after{content:""; position:absolute; top:-3px; bottom:-3px; left:var(--goal); border-left:2px dashed var(--gold)}
.pdb{display:block; height:100%; border-radius:6px; background:var(--teal); animation:pdGrow .6s ease-out both}
.pdbar.hit .pdb{background:#2D7A4B}
.pdbar.undone .pdb{background:#C9CED6}
.pdbar b{font-family:"JetBrains Mono",monospace; color:var(--ink)}
.pdbar.undone b{color:var(--soft); font-weight:400}
@keyframes pdGrow{from{transform:scaleX(0); transform-origin:left} to{transform:scaleX(1); transform-origin:left}}
/* run an A/B test */
.abt{max-width:900px}
.abrows{background:#fff; border:2px solid var(--line); border-radius:12px; padding:.5rem .7rem; display:grid; gap:.25rem; min-height:6em}
.abh,.abr{display:grid; grid-template-columns:1fr 1.2fr 1.2fr .8fr; gap:.5rem; align-items:center; font-size:clamp(12px,1.35vw,17px)}
.abh{font-weight:700; color:var(--soft); border-bottom:1px solid var(--line); padding-bottom:.2rem}
.abr{animation:revealPop .45s cubic-bezier(.2,.8,.3,1.1) both; font-family:"JetBrains Mono",monospace; border-radius:6px; padding:.1rem .2rem}
.abr span:last-child{font-family:Inter,sans-serif; font-weight:700}
.abr.wA span:last-child{color:#C0392B}
.abr.wB span:last-child{color:#2E6FB8}
.abr:first-of-type{background:var(--gold-pale)}
/* a run of code inside an Arabic line never breaks across two lines */
.ar .mono,.ar [dir="ltr"]{white-space:nowrap}
@media print{.lbtns,.tbtns{display:none}}

/* the video: bigger on a wide screen, as long as the slide still fits */
@media(min-width:1001px){.slide .vid{width:min(100%, 960px, calc((100vh - 380px) * 16 / 9))}}

/* ---------- video: a poster until clicked, then the player ---------- */
.vid{position:relative; width:min(680px,100%); aspect-ratio:16/9; margin:.9rem 0 .3rem;
  border-radius:12px; overflow:hidden; background:#16233F; cursor:pointer}
.vid img{width:100%; height:100%; object-fit:cover; display:block; opacity:.82}
.vid .play{position:absolute; left:50%; top:50%; transform:translate(-50%,-50%);
  width:clamp(52px,6vw,78px); height:clamp(52px,6vw,78px); border-radius:50%;
  background:var(--teal); color:#fff; font-size:clamp(20px,2.4vw,32px);
  display:flex; align-items:center; justify-content:center; box-shadow:0 6px 24px rgba(0,0,0,.35)}
.vid .vcap{position:absolute; left:0; right:0; bottom:0; padding:.55rem .9rem;
  background:linear-gradient(transparent,rgba(0,0,0,.78)); color:#fff; font-size:clamp(12px,1.3vw,16px)}
.vid iframe{position:absolute; inset:0; width:100%; height:100%; border:0}
.vid:focus-visible{outline:3px solid var(--gold); outline-offset:3px}
/* ---------- tap to reveal ---------- */
/* Hidden: blurred, breathing gently so it reads as "tap me". Revealed: the
   blur clears as the word pops in with a small overshoot, a gold flash
   behind it fades, and it settles in the lecture colour -- each on its own
   tap. The base stylesheet turns every animation off under
   prefers-reduced-motion. */
@keyframes revealPop{
  0%  {transform:scale(.6); opacity:.2; filter:blur(8px)}
  55% {transform:scale(1.18); opacity:1; filter:blur(0)}
  75% {transform:scale(.96)}
  100%{transform:scale(1)}
}
@keyframes revealFlash{0%{background:var(--gold-pale)} 100%{background:transparent}}
@keyframes revealStamp{
  0%  {transform:scale(2.4) rotate(-25deg); opacity:0}
  60% {transform:scale(.9) rotate(4deg); opacity:1}
  100%{transform:scale(1) rotate(0)}
}
@keyframes hintBreathe{0%,100%{opacity:.55} 50%{opacity:.9}}
td.reveal{cursor:pointer}
td.reveal span{display:inline-block}
td.reveal:not(.shown) span{filter:blur(7px); user-select:none; animation:hintBreathe 2.4s ease-in-out infinite}
td.reveal.shown{animation:revealFlash 1.1s ease-out}
td.reveal.shown span{animation:revealPop .65s cubic-bezier(.2,.8,.3,1.1) both; color:var(--teal); font-weight:600}
.check li.rv{cursor:pointer}
.check li.rv::before{content:"?"; color:var(--gold); display:inline-block}
.check li.rv.shown::before{content:"\\2715"; color:var(--wrong); animation:revealStamp .5s cubic-bezier(.2,.8,.3,1.2) both}
.check li.rv .ans{display:inline-block}
.check li.rv:not(.shown) .ans{filter:blur(7px); user-select:none; animation:hintBreathe 2.4s ease-in-out infinite}
.check li.rv.shown .ans{animation:revealPop .65s cubic-bezier(.2,.8,.3,1.1) .12s both}
@media print{.vid{display:none} td.reveal span,.check li.rv .ans{filter:none!important;animation:none!important}}
"""


def engage_js(out):
    """Videos load on click and stop when the slide changes; blurred answers
    show on tap. Written not to assume a full DOM -- the behavioural harness
    runs this against a stub, and a call it lacks fails CI."""
    hook = """
/* ---- videos and tap-to-reveal ------------------------------------------
   A video is a poster until clicked, so a slow school connection does not
   stall the deck; leaving the slide puts the poster back, which stops it.
   Enter/space on a focused poster plays it without also turning the slide. */
(function(){
  if(!document.querySelectorAll) return;
  function play(el){
    if(el.getAttribute('data-on')) return;
    el.setAttribute('data-on', '1');
    el.setAttribute('data-poster', el.innerHTML);
    el.innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/' +
      el.getAttribute('data-yt') + '?autoplay=1&rel=0" title="' +
      (el.getAttribute('aria-label') || 'video') +
      '" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>';
  }
  function stopAll(){
    document.querySelectorAll('.vid[data-on]').forEach(function(el){
      el.innerHTML = el.getAttribute('data-poster');
      el.removeAttribute('data-on');
    });
  }
  document.querySelectorAll('.vid').forEach(function(el){
    el.addEventListener('click', function(){ play(el); });
    el.addEventListener('keydown', function(e){
      if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); e.stopPropagation(); play(el); }
    });
  });
  addEventListener('hashchange', stopAll);
  document.querySelectorAll('.reveal').forEach(function(el){
    el.addEventListener('click', function(){ el.classList.add('shown'); });
  });
  /* tapping a drawing plays it again: a fresh copy restarts every animation */
  function replay(){
    var el = this;
    if(!el.cloneNode || !el.parentNode) return;
    var copy = el.cloneNode(true);
    el.parentNode.replaceChild(copy, el);
    copy.addEventListener('click', replay);
  }
  document.querySelectorAll('.viz').forEach(function(el){ el.addEventListener('click', replay); });
})();
"""
    anchor = "const start = parseInt(location.hash"
    assert out.count(anchor) == 1
    return out.replace(anchor, hook.strip() + chr(10) + chr(10) + anchor, 1)


body = "\n\n".join(SLIDES)
BASE = "scripts/lecture15_slides_base.html"
src = io.open(BASE, encoding="utf-8").read()
start = src.index('<div id="stage">') + len('<div id="stage">')
end = src.index('<div id="nav">')
# keep whatever closes the stage div
tail = src[end - 20:end]
close = "\n</div>\n\n" if "</div>" in tail else "\n"
out = src[:start] + "\n\n" + body + close + src[end:]
out = port_lightbox(out)
out = gate_js(out)
out = engage_js(out)
LECTURE_JS = '/* ---- lecture 15\'s demos -----------------------------------------------------\n   .pdca: run the PDCA loop on a club\'s event page -- plan one change, do it,\n   check the number, act (keep it or undo it), until the goal is reached.\n   .abt: run an A/B test -- the true click rates are fixed, but each run sees\n   only a sample: small samples disagree, large ones settle it.\n   .pick: lecture 14\'s pick game (which PDCA step; which design-thinking step).\n   .stepper: the code tracer of lectures 9 to 13.\n   .jsrun: the live JavaScript box of lectures 12-13. The code runs in a Web\n   Worker (no page, no storage) and is stopped after two seconds, or after\n   200 printed lines. Keys and swipes inside a demo stay there, so typing a\n   space or pressing a button does not also turn the slide. */\n(function(){\n  if(!document.querySelectorAll) return;\n  function keep(el){\n    [\'keydown\', \'touchstart\', \'touchend\'].forEach(function(ev){\n      el.addEventListener(ev, function(e){\n        var t = e.target && e.target.tagName;\n        if(ev !== \'keydown\' || t === \'TEXTAREA\' || (t === \'BUTTON\' && (e.key === \' \' || e.key === \'Enter\'))) e.stopPropagation();\n      }, {passive: true});\n    });\n  }\n  /* In an Arabic (right-to-left) line, \'n % 2 === 0\' can show mirrored.\n     Each run of code is wrapped in a left-to-right isolate (U+2066 ... U+2069)\n     so it reads exactly as typed. */\n  function iso(t){\n    return String(t || \'\').replace(/[A-Za-z0-9_"\'(][A-Za-z0-9_ .,*+\\-<>=!%"\'()\\/]*[A-Za-z0-9_"\')]/g, function(m){\n      return /[<>=*+%]/.test(m) ? \'\u2066\' + m + \'\u2069\' : m;\n    });\n  }\n  function note(box, en, ar){\n    var n = box.querySelector(\'.lnote\');\n    if(!n) return;\n    n.querySelector(\'.en\').textContent = en;\n    n.querySelector(\'.ar\').textContent = iso(ar);\n  }\n\n  /* ---- the code tracer ---- */\n  document.querySelectorAll(\'.stepper\').forEach(function(box){\n    var steps = JSON.parse(box.getAttribute(\'data-steps\'));\n    var en = box.querySelector(\'.tstat .en\'), ar = box.querySelector(\'.tstat .ar\');\n    var nx = box.querySelector(\'.nx\'), pl = box.querySelector(\'.pl\'), rs = box.querySelector(\'.rs\');\n    var lines = box.querySelectorAll(\'.ln\'), cons = box.querySelector(\'.tcons\');\n    var i = 0, timer = null;\n    function stop(){ if(timer){ clearInterval(timer); timer = null; } }\n    function say(e, a){ en.textContent = e || \'\'; ar.textContent = iso(a); }\n    function reset(){\n      stop(); i = 0;\n      for(var j = 0; j < lines.length; j++) lines[j].classList.remove(\'hot\');\n      cons.querySelectorAll(\'.line\').forEach(function(l){ l.remove(); });\n      box.querySelectorAll(\'.box b\').forEach(function(b){ b.textContent = \'?\'; b.classList.remove(\'pop\'); });\n      nx.disabled = false; pl.disabled = false;\n      say(\'Press Next step to start.\', \'اضغط Next step عشان تبدأ.\');\n    }\n    function next(){\n      if(i >= steps.length) return;\n      var s = steps[i++];\n      for(var j = 0; j < lines.length; j++) lines[j].classList.toggle(\'hot\', j === s.ln);\n      if(s.set) Object.keys(s.set).forEach(function(k){\n        var b = box.querySelector(\'.box[data-k="\' + k + \'"] b\');\n        if(!b) return;\n        b.textContent = s.set[k];\n        b.classList.remove(\'pop\'); void b.offsetWidth; b.classList.add(\'pop\');\n      });\n      if(s.out !== undefined){\n        var l = document.createElement(\'span\'); l.className = \'line\'; l.textContent = s.out; cons.appendChild(l);\n      }\n      say(s.en, s.ar);\n      if(i >= steps.length){ stop(); nx.disabled = true; pl.disabled = true; }\n    }\n    nx.addEventListener(\'click\', function(){ stop(); next(); });\n    pl.addEventListener(\'click\', function(){\n      if(timer) return;\n      if(i >= steps.length) reset();\n      pl.disabled = true; next(); timer = setInterval(next, 1500);\n    });\n    rs.addEventListener(\'click\', reset);\n    keep(box);\n    reset();\n  });\n\n  /* ---- a pick game: a situation, a row of choices ---- */\n  document.querySelectorAll(\'.pick\').forEach(function(box){\n    var R = JSON.parse(box.getAttribute(\'data-rounds\'));\n    var ASK = [box.getAttribute(\'data-ask\'), box.getAttribute(\'data-askar\')];\n    var HINT = [box.getAttribute(\'data-hint\'), box.getAttribute(\'data-hintar\')];\n    var UNIT = box.getAttribute(\'data-unit\') || \'Question\';\n    var btns = box.querySelectorAll(\'.pkb button\'), nx = box.querySelector(\'.pknext\');\n    var i = 0, score = 0, tried = false, done = false;\n    function fb(e, a){\n      var p = box.querySelector(\'.pkfb\');\n      p.querySelector(\'.en\').textContent = e;\n      p.querySelector(\'.ar\').textContent = iso(a);\n    }\n    function scoreline(){ box.querySelector(\'.pkscore\').textContent = \'Right first time: \' + score; }\n    function show(){\n      var r = R[i];\n      done = false; tried = false;\n      box.querySelector(\'.pkn\').textContent = UNIT + \' \' + (i + 1) + \' of \' + R.length;\n      box.querySelector(\'.pkq .en\').textContent = r.q;\n      box.querySelector(\'.pkq .ar\').textContent = iso(r.qa);\n      btns.forEach(function(b){ b.classList.remove(\'ok\', \'no\'); b.disabled = false; });\n      nx.disabled = true;\n      scoreline();\n      fb(ASK[0], ASK[1]);\n    }\n    btns.forEach(function(b){\n      b.addEventListener(\'click\', function(){\n        if(done) return;\n        var r = R[i];\n        if(b.getAttribute(\'data-k\') === r.a){\n          done = true;\n          if(!tried) score++;\n          btns.forEach(function(x){ if(x.getAttribute(\'data-k\') === r.a) x.classList.add(\'ok\'); x.disabled = true; });\n          scoreline();\n          if(i === R.length - 1) fb(\'Yes! \' + r.why + \' Finished: \' + score + \' of \' + R.length + \' right first time.\',\n                                    r.whya + \' خلصت: \' + score + \' من \' + R.length + \' صح من أول مرة.\');\n          else { fb(\'Yes! \' + r.why, r.whya); nx.disabled = false; }\n        } else {\n          tried = true;\n          b.classList.add(\'no\'); b.disabled = true;\n          fb(HINT[0], HINT[1]);\n        }\n      });\n    });\n    nx.addEventListener(\'click\', function(){ if(i < R.length - 1){ i++; show(); } });\n    box.querySelector(\'.pkagain\').addEventListener(\'click\', function(){ i = 0; score = 0; show(); });\n    keep(box);\n    show();\n  });\n\n  /* ---- run the PDCA loop ---- */\n  document.querySelectorAll(\'.pdca\').forEach(function(box){\n    var CH = JSON.parse(box.getAttribute(\'data-changes\')), by = {};\n    CH.forEach(function(c){ by[c.k] = c; });\n    var base = +box.getAttribute(\'data-base\'), goal = +box.getAttribute(\'data-goal\');\n    var rate, hist, plan, used, next;\n    var chs = box.querySelectorAll(\'.pdch button\');\n    var bDo = box.querySelector(\'.pddo\'), bCheck = box.querySelector(\'.pdcheck\');\n    var bKeep = box.querySelector(\'.pdkeep\'), bUndo = box.querySelector(\'.pdundo\');\n    function step(s){\n      box.querySelectorAll(\'.pdsteps span\').forEach(function(x){ x.classList.toggle(\'on\', x.getAttribute(\'data-s\') === s); });\n    }\n    function lock(){\n      chs.forEach(function(b){ b.disabled = true; });\n      bDo.disabled = bCheck.disabled = bKeep.disabled = bUndo.disabled = true;\n    }\n    function free(){\n      chs.forEach(function(b){ var k = b.getAttribute(\'data-k\'); b.disabled = !!used[k]; b.classList.remove(\'on\'); });\n    }\n    function bars(){\n      var wrap = box.querySelector(\'.pdbars\');\n      wrap.innerHTML = \'\';\n      wrap.style.setProperty(\'--goal\', (goal * 3.4) + \'%\');\n      hist.forEach(function(h, i){\n        var row = document.createElement(\'div\'); row.className = \'pdbar\' + (h.undone ? \' undone\' : \'\') + (h.rate >= goal ? \' hit\' : \'\');\n        var lab = document.createElement(\'span\'); lab.className = \'pdl\'; lab.textContent = i === 0 ? \'Start\' : \'Round \' + i;\n        var track = document.createElement(\'span\'); track.className = \'pdt\';\n        var bar = document.createElement(\'span\'); bar.className = \'pdb\'; bar.style.width = Math.max(2, h.rate * 3.4) + \'%\';\n        var v = document.createElement(\'b\'); v.textContent = h.rate + (h.undone ? \' (undone)\' : \'\');\n        track.appendChild(bar); row.appendChild(lab); row.appendChild(track); row.appendChild(v); wrap.appendChild(row);\n      });\n    }\n    function reset(){\n      rate = base; hist = [{ rate: base }]; plan = null; used = {}; next = null;\n      lock(); free(); bars(); step(\'plan\');\n      note(box, \'The club’s event page: \' + base + \' sign-ups in every 100 visits. Goal: \' + goal + \'. Plan: choose one change.\',\n           \'صفحة فعالية النادي: \' + base + \' تسجيل من كل 100 زيارة. الهدف: \' + goal + \'. خطّط: اختار تغيير واحد.\');\n    }\n    chs.forEach(function(b){\n      b.addEventListener(\'click\', function(){\n        plan = b.getAttribute(\'data-k\');\n        chs.forEach(function(x){ x.classList.toggle(\'on\', x === b); });\n        bDo.disabled = false; step(\'plan\');\n        note(box, \'Plan: goal \' + goal + \' sign-ups in 100 visits. This round’s one change: \' + by[plan].t + \'.\',\n             \'خطّط: الهدف \' + goal + \' تسجيل من 100 زيارة. التغيير الوحيد في الجولة دي: \' + by[plan].ta + \'.\');\n      });\n    });\n    bDo.addEventListener(\'click\', function(){\n      lock(); bCheck.disabled = false; step(\'do\');\n      note(box, \'Do: the change is live on the page. Now wait for visits, and measure.\', \'نفّذ: التغيير اتعمل على الصفحة. استنى الزيارات، وبعدين قيس.\');\n    });\n    bCheck.addEventListener(\'click\', function(){\n      var c = by[plan];\n      next = rate + c.d;\n      hist.push({ rate: next, k: plan }); bars();\n      bCheck.disabled = true; bKeep.disabled = bUndo.disabled = false; step(\'check\');\n      var dir = c.d > 0 ? \'up\' : (c.d < 0 ? \'down\' : \'the same\');\n      note(box, \'Check: \' + next + \' sign-ups in 100 visits (it was \' + rate + \': \' + dir + \'). \' + c.why + \' Now Act: keep it, or undo it?\',\n           \'تحقّق: \' + next + \' تسجيل من 100 زيارة (كان \' + rate + \'). \' + c.whya + \' دلوقتي تصرّف: تثبّته ولا تلغيه؟\');\n    });\n    bKeep.addEventListener(\'click\', function(){\n      var c = by[plan], was = rate;\n      rate = next; used[plan] = true; step(\'act\'); lock(); free();\n      if(rate >= goal) note(box, \'Act: kept. \' + rate + \' — the goal is reached in \' + (hist.length - 1) + \' rounds. A real team would set a new goal and go round again: PDCA does not end.\',\n                            \'تصرّف: اتثبّت. \' + rate + \' — وصلنا للهدف في \' + (hist.length - 1) + \' جولات. الفريق الحقيقي يحط هدف جديد ويلف تاني: الدورة مش بتخلص.\');\n      else if(rate < was) note(box, \'Act: kept — but the number went down. A better Act is to undo a change that made things worse. Plan the next round.\',\n                               \'تصرّف: اتثبّت — بس الرقم نزل. الأحسن تلغي التغيير اللي خلّى الحال أسوأ. خطّط للجولة الجاية.\');\n      else note(box, \'Act: kept. Now \' + rate + \' of 100. Not at \' + goal + \' yet: Plan the next round.\',\n                \'تصرّف: اتثبّت. دلوقتي \' + rate + \' من 100. لسه موصلناش \' + goal + \': خطّط للجولة الجاية.\');\n    });\n    bUndo.addEventListener(\'click\', function(){\n      hist[hist.length - 1].undone = true; used[plan] = true; bars(); step(\'act\'); lock(); free();\n      note(box, \'Act: undone. Back to \' + rate + \' of 100. That round still taught you something. Plan the next round.\',\n           \'تصرّف: اتلغى. رجعنا لـ \' + rate + \' من 100. والجولة دي برضه علّمتك حاجة. خطّط للجولة الجاية.\');\n    });\n    box.querySelector(\'.pdagain\').addEventListener(\'click\', reset);\n    keep(box);\n    reset();\n  });\n\n  /* ---- run an A/B test ---- */\n  document.querySelectorAll(\'.abt\').forEach(function(box){\n    var pa = +box.getAttribute(\'data-a\'), pb = +box.getAttribute(\'data-b\'), rows = box.querySelector(\'.abrows\');\n    var log = [];\n    function sim(p, n){ var c = 0; for(var i = 0; i < n; i++) if(Math.random() < p) c++; return c; }\n    function pct(c, n){ return Math.round(c / n * 1000) / 10 + \'%\'; }\n    function draw(){\n      rows.querySelectorAll(\'.abr\').forEach(function(r){ r.remove(); });\n      log.forEach(function(r){\n        var row = document.createElement(\'div\'); row.className = \'abr w\' + r.w;\n        [r.n.toLocaleString(\'en\'), r.ca + \' (\' + pct(r.ca, r.n) + \')\', r.cb + \' (\' + pct(r.cb, r.n) + \')\', r.w === \'T\' ? \'a tie\' : r.w].forEach(function(t){\n          var s = document.createElement(\'span\'); s.textContent = t; row.appendChild(s);\n        });\n        rows.appendChild(row);\n      });\n    }\n    box.querySelectorAll(\'.abb button\').forEach(function(b){\n      b.addEventListener(\'click\', function(){\n        var n = +b.getAttribute(\'data-n\');\n        if(!n){ log = []; draw(); note(box, \'Press a button: each run shows the two versions to new visitors and counts the clicks.\', \'دوس على زرار: كل مرة بنعرض النسختين لزوار جداد ونعدّ الضغطات.\'); return; }\n        var ca = sim(pa, n), cb = sim(pb, n);\n        log.unshift({ n: n, ca: ca, cb: cb, w: ca > cb ? \'A\' : (cb > ca ? \'B\' : \'T\') });\n        if(log.length > 7) log.pop();\n        draw();\n        var same = log.filter(function(r){ return r.n === n; });\n        var flips = same.some(function(r){ return r.w !== same[0].w; });\n        if(n <= 20) note(box, \'With only 20 visitors each, a few clicks decide it\' + (flips ? \' — and the winner has already changed between runs.\' : \'. Press it again: the winner may change.\') + \' Too little data to decide.\',\n                         \'مع 20 زائر بس لكل نسخة، شوية ضغطات بتحسم\' + (flips ? \' — والفايز اتغيّر من مرة للتانية.\' : \'. دوس تاني: الفايز ممكن يتغيّر.\') + \' بيانات قليلة مينفعش نقرر بيها.\');\n        else if(n <= 100) note(box, \'With 100 each it is steadier, but A can still win now and then. Collect more before deciding.\',\n                               \'مع 100 لكل نسخة أثبت، بس A ممكن تكسب مرة كل شوية. اجمع بيانات أكتر قبل ما تقرر.\');\n        else note(box, \'With 1,000 visitors each, B wins almost every time: blue really is better here (about 13% against 10%). Decide only after enough data.\',\n                  \'مع 1,000 زائر لكل نسخة، B بتكسب تقريبًا كل مرة: الأزرق فعلًا أحسن هنا (حوالي 13% قصاد 10%). متقررش غير بعد بيانات كفاية.\');\n      });\n    });\n    keep(box);\n    note(box, \'Press a button: each run shows the two versions to new visitors and counts the clicks.\', \'دوس على زرار: كل مرة بنعرض النسختين لزوار جداد ونعدّ الضغطات.\');\n  });\n\n  /* ---- the live JavaScript box ---- */\n  var WORKER = \'function show(x){ if(typeof x !== "object" || x === null) return String(x);\' +\n    \' try { return JSON.stringify(x); } catch(e) { return String(x); } }\' +\n    \'var lines = 0;\' +\n    \'var con = { log: function(){ if(++lines > 200){ postMessage({ t: "err", v: "Stopped after 200 lines. Is there a loop that never ends?" }); throw { stop: true }; }\' +\n    \' var a = []; for(var i = 0; i < arguments.length; i++) a.push(show(arguments[i]));\' +\n    \' postMessage({ t: "log", v: a.join(" ") }); } };\' +\n    \'onmessage = function(e){ try { (new Function("console", e.data))(con); }\' +\n    \' catch(err) { if(!(err && err.stop)) postMessage({ t: "err", v: err.name + ": " + err.message }); }\' +\n    \' postMessage({ t: "done" }); };\';\n  var workerUrl = null;\n  document.querySelectorAll(\'.jsrun\').forEach(function(box){\n    var ta = box.querySelector(\'textarea\'), out = box.querySelector(\'.jout\');\n    var run = box.querySelector(\'.jrun\'), w = null, timer = null, count = 0;\n    function clear(label){\n      out.innerHTML = \'\';\n      var l = document.createElement(\'span\'); l.className = \'lbl\'; l.textContent = label; out.appendChild(l);\n      count = 0;\n    }\n    function line(t, cls){\n      if(count++ > 200) return;\n      var l = document.createElement(\'span\'); l.className = \'line\' + (cls ? \' \' + cls : \'\'); l.textContent = t; out.appendChild(l);\n    }\n    function finish(){\n      if(timer){ clearTimeout(timer); timer = null; }\n      if(w){ w.terminate(); w = null; }\n      run.disabled = false;\n    }\n    run.addEventListener(\'click\', function(){\n      finish();\n      clear(\'Console — what prints\');\n      if(typeof Worker === \'undefined\' || typeof Blob === \'undefined\'){ line(\'This browser cannot run code here.\', \'err\'); return; }\n      try {\n        if(!workerUrl) workerUrl = URL.createObjectURL(new Blob([WORKER], { type: \'text/javascript\' }));\n        w = new Worker(workerUrl);\n      } catch(e){ line(\'This browser cannot run code here.\', \'err\'); return; }\n      run.disabled = true;\n      w.onmessage = function(e){\n        var m = e.data || {};\n        if(m.t === \'log\') line(m.v);\n        else if(m.t === \'err\') line(m.v, \'err\');\n        else if(m.t === \'done\'){ if(!count) line(\'(nothing was printed)\', \'dim\'); finish(); }\n      };\n      w.onerror = function(e){ line((e && e.message) || \'Error\', \'err\'); if(e && e.preventDefault) e.preventDefault(); finish(); };\n      timer = setTimeout(function(){\n        line(\'Stopped: it ran too long. Is there a loop that never ends?\', \'err\');\n        finish();\n      }, 2000);\n      w.postMessage(ta.value);\n    });\n    box.querySelector(\'.jreset\').addEventListener(\'click\', function(){ finish(); ta.value = ta.defaultValue; clear(\'Press Run\'); });\n    /* Tab types two spaces, as in a code editor, instead of leaving the box */\n    ta.addEventListener(\'keydown\', function(e){\n      if(e.key !== \'Tab\') return;\n      e.preventDefault();\n      var a = ta.selectionStart, b = ta.selectionEnd;\n      ta.value = ta.value.slice(0, a) + \'  \' + ta.value.slice(b);\n      ta.selectionStart = ta.selectionEnd = a + 2;\n    });\n    keep(box);\n  });\n})();'
_a = 'const start = parseInt(location.hash'
assert out.count(_a) == 1
out = out.replace(_a, LECTURE_JS + chr(10) + chr(10) + _a, 1)
if ".vid{" not in out:
    out = out.replace("</style>", ENGAGE_CSS.strip() + chr(10) + "</style>", 1)
if ".qrgate{" not in out:
    out = out.replace("</style>", GATE_CSS.strip() + chr(10) + "</style>", 1)
if ".shots{" not in out:
    out = out.replace("</style>", PHOTO_CSS.strip() + chr(10) + "</style>", 1)

# never let a Liquid delimiter into the page
assert not re.search(r"\{[%{]", out), "Liquid delimiter in generated slides"
io.open(DST, "w", encoding="utf-8", newline="\n").write(out)
print("slides written:", len(SLIDES), "slides,", len(out), "bytes")

