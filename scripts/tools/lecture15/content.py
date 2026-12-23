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
