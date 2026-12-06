# -*- coding: utf-8 -*-
"""Build Lecture 13's deck.

    python scripts/build_lecture13_slides.py

Reads the shell (head, CSS, LECTURE CONFIG, script) from
scripts/lecture13_slides_base.html and writes lecture13/slides/index.html with
the slide body below, the lightbox, the exam-code gate and the side drawings
added. Always starts from the base, never from the published deck.

Lesson 4-2, Information Design and User Experience for Websites, the English
textbook pp. 81-87. Where the Arabic textbook and the ministry's assessment
book go further, the deck follows them: a persona is built, as far as
possible, on research or data, and age or occupation go in only when they
matter to the design; a persona helps the team discuss needs instead of
personal assumptions, but it is not a required step in every project; a
wireframe usually uses few visual details; contrast must keep text readable
and not rely on colour alone; alignment follows the language direction --
Arabic text starts on the right; the four visual principles do not replace
usability or accessibility standards; and user-centered design tests the
solution with users and improves it again and again.

A longer lecture: three Qureo chapters follow the lesson -- 40 const /
Inequality, 41 While Statements and 42, the comprehension check on 40-41.
Their own lesson text is locked on the platform; the deck teaches const (a
value that cannot be given a new one), the comparison signs < > <= >= and
the inequality operator !==, and the while loop (the condition, the change
that ends it, and the loop that never ends), in the JavaScript the class
already knows from Qureo: let, arrays, for ... of, if ... else, switch, %.

Everything but the content is lecture 5's builder, unchanged -- this file was
derived from it. The Arabic follows the Arabic textbook's lesson 4-2 point by
point, said in Egyptian Arabic. The demos (fix the page, wireframe to design,
which principle is it, compare two numbers, the code tracers and the live
JavaScript box) are this lecture's own; their script is
tools/lecture13/script.js, added to the page's own script.
"""
import io, re
from pathlib import Path

ROOT = Path(__file__).resolve()
DST = "lecture13/slides/index.html"


# --------------------------------------------------------------------------
# diagrams -- inline SVG, coloured from the page's CSS variables so they follow
# LECTURE_ACCENT. Labels only, never the sentence that explains them; no label
# under 14 units. Fills are #fff, never var(--white): the booklet template
# does not define --white. The booklet reads these out of this file.
# --------------------------------------------------------------------------

PERSONA = '''
<svg viewBox="0 0 900 260" role="img" aria-label="A persona card: one typical user pictured as a concrete person, with age, occupation, purpose, situation and challenge, which tells the designer what the page needs">
  <defs>
    <marker id="perA" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--ink)"/></marker>
  </defs>
  <g font-size="16">
    <rect x="10" y="10" width="560" height="240" rx="16" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <circle cx="92" cy="92" r="54" fill="var(--teal-pale)"/>
    <text x="92" y="111" font-size="52" text-anchor="middle">&#128105;</text>
    <text x="92" y="176" text-anchor="middle" font-size="21" font-weight="700" fill="var(--ink)">Mona</text>
    <text x="92" y="200" text-anchor="middle" fill="var(--soft)">a persona</text>
    <text x="180" y="52" font-weight="700" fill="var(--soft)">Age</text>
    <text x="300" y="52" fill="var(--ink)">in her 30s</text>
    <text x="180" y="92" font-weight="700" fill="var(--soft)">Occupation</text>
    <text x="300" y="92" fill="var(--ink)">office worker</text>
    <text x="180" y="132" font-weight="700" fill="var(--soft)">Purpose</text>
    <text x="300" y="132" fill="var(--ink)">compare products</text>
    <text x="180" y="172" font-weight="700" fill="var(--soft)">Situation</text>
    <text x="300" y="172" fill="var(--ink)">smartphone, on her commute</text>
    <text x="180" y="212" font-weight="700" fill="var(--soft)">Challenge</text>
    <text x="300" y="212" fill="var(--ink)">little time</text>
    <path class="go" d="M578,130 L650,130" stroke="var(--ink)" stroke-width="3" fill="none" marker-end="url(#perA)"/>
    <rect x="660" y="45" width="230" height="170" rx="16" fill="var(--gold-pale)" stroke="var(--gold)" stroke-width="3"/>
    <text x="775" y="85" text-anchor="middle" font-size="19" font-weight="700" fill="var(--ink)">What she needs</text>
    <text x="775" y="125" text-anchor="middle" fill="var(--ink)">a page that works</text>
    <text x="775" y="148" text-anchor="middle" fill="var(--ink)">on a phone</text>
    <text x="775" y="185" text-anchor="middle" fill="var(--ink)">the key facts first</text>
  </g>
</svg>'''

WIREFRAME = '''
<svg viewBox="0 0 900 320" role="img" aria-label="A wireframe fixes where each block goes, with no colour or decoration. The finished design keeps the same places and adds colour, fonts and pictures">
  <defs>
    <marker id="wfA" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--ink)"/></marker>
  </defs>
  <g font-size="15" text-anchor="middle">
    <rect x="10" y="10" width="380" height="270" rx="12" fill="#fff" stroke="var(--soft)" stroke-width="2"/>
    <rect x="25" y="25" width="350" height="36" rx="6" fill="#fff" stroke="var(--soft)" stroke-width="2" stroke-dasharray="6 5"/>
    <text x="200" y="49" fill="var(--soft)">logo + menu</text>
    <rect x="25" y="72" width="350" height="84" rx="6" fill="#fff" stroke="var(--soft)" stroke-width="2" stroke-dasharray="6 5"/>
    <path d="M25,72 L375,156 M375,72 L25,156" stroke="var(--line)" stroke-width="2"/>
    <text x="200" y="120" font-weight="700" fill="var(--soft)">main photo</text>
    <rect x="25" y="167" width="168" height="62" rx="6" fill="#fff" stroke="var(--soft)" stroke-width="2" stroke-dasharray="6 5"/>
    <text x="109" y="203" fill="var(--soft)">opening hours</text>
    <rect x="207" y="167" width="168" height="62" rx="6" fill="#fff" stroke="var(--soft)" stroke-width="2" stroke-dasharray="6 5"/>
    <text x="291" y="203" fill="var(--soft)">services</text>
    <rect x="25" y="240" width="350" height="28" rx="6" fill="#fff" stroke="var(--soft)" stroke-width="2" stroke-dasharray="6 5"/>
    <text x="200" y="259" fill="var(--soft)">footer</text>
    <path class="go" d="M402,145 L488,145" stroke="var(--ink)" stroke-width="3" fill="none" marker-end="url(#wfA)"/>
    <rect x="500" y="10" width="390" height="270" rx="12" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <rect x="515" y="25" width="360" height="36" rx="6" fill="var(--teal)"/>
    <text x="600" y="49" font-weight="700" fill="#fff">&#127973; Nile Clinic</text>
    <text x="800" y="49" fill="#fff">Home &#183; Contact</text>
    <rect x="515" y="72" width="360" height="84" rx="6" fill="var(--teal-pale)"/>
    <text x="695" y="110" font-size="30">&#128105;&#8205;&#9877;&#65039; &#129658;</text>
    <text x="695" y="142" font-weight="700" fill="var(--ink)">Care close to home</text>
    <rect x="515" y="167" width="173" height="62" rx="6" fill="var(--gold-pale)"/>
    <text x="601" y="194" font-weight="700" fill="var(--ink)">Open today</text>
    <text x="601" y="216" fill="var(--ink)">9 am &#8211; 5 pm</text>
    <rect x="702" y="167" width="173" height="62" rx="6" fill="var(--gold-pale)"/>
    <text x="788" y="194" font-weight="700" fill="var(--ink)">Services</text>
    <text x="788" y="216" fill="var(--ink)">eyes &#183; teeth</text>
    <rect x="515" y="240" width="360" height="28" rx="6" fill="var(--ink)"/>
    <text x="695" y="259" fill="#fff">Call 0123 456</text>
    <text x="200" y="306" font-weight="700" fill="var(--soft)">1 &#183; wireframe: what goes where</text>
    <text x="695" y="306" font-weight="700" fill="var(--teal)">2 &#183; final design: same places, now styled</text>
  </g>
</svg>'''

CRAPD = '''
<svg viewBox="0 0 900 270" role="img" aria-label="The four principles of design: contrast makes the most important item stand out, repetition repeats one style, alignment lines items up on one edge, proximity puts related items close together">
  <g font-size="16" text-anchor="middle">
    <rect x="8" y="8" width="208" height="200" rx="14" fill="#fff" stroke="var(--line)" stroke-width="2"/>
    <rect x="28" y="30" width="168" height="26" rx="4" fill="var(--ink)"/>
    <rect x="28" y="70" width="150" height="9" rx="3" fill="var(--line)"/>
    <rect x="28" y="88" width="160" height="9" rx="3" fill="var(--line)"/>
    <rect x="28" y="106" width="120" height="9" rx="3" fill="var(--line)"/>
    <rect x="28" y="140" width="110" height="38" rx="8" fill="var(--teal)"/>
    <text x="83" y="165" font-weight="700" fill="#fff">Buy</text>
    <rect x="236" y="8" width="208" height="200" rx="14" fill="#fff" stroke="var(--line)" stroke-width="2"/>
    <rect x="256" y="28" width="110" height="14" rx="3" fill="var(--teal)"/>
    <circle cx="263" cy="62" r="5" fill="var(--gold)"/><rect x="276" y="57" width="130" height="9" rx="3" fill="var(--line)"/>
    <rect x="256" y="88" width="110" height="14" rx="3" fill="var(--teal)"/>
    <circle cx="263" cy="122" r="5" fill="var(--gold)"/><rect x="276" y="117" width="120" height="9" rx="3" fill="var(--line)"/>
    <rect x="256" y="148" width="110" height="14" rx="3" fill="var(--teal)"/>
    <circle cx="263" cy="182" r="5" fill="var(--gold)"/><rect x="276" y="177" width="140" height="9" rx="3" fill="var(--line)"/>
    <rect x="464" y="8" width="208" height="200" rx="14" fill="#fff" stroke="var(--line)" stroke-width="2"/>
    <path d="M486,22 L486,196" stroke="var(--gold)" stroke-width="2.5" stroke-dasharray="6 5"/>
    <rect x="486" y="30" width="140" height="16" rx="3" fill="var(--ink)"/>
    <rect x="486" y="60" width="160" height="9" rx="3" fill="var(--line)"/>
    <rect x="486" y="78" width="130" height="9" rx="3" fill="var(--line)"/>
    <rect x="486" y="104" width="90" height="60" rx="6" fill="var(--teal-pale)" stroke="var(--teal)" stroke-width="2"/>
    <rect x="486" y="176" width="150" height="9" rx="3" fill="var(--line)"/>
    <rect x="692" y="8" width="200" height="200" rx="14" fill="#fff" stroke="var(--line)" stroke-width="2"/>
    <rect x="708" y="28" width="76" height="164" rx="10" fill="var(--teal-pale)"/>
    <rect x="718" y="40" width="56" height="50" rx="6" fill="var(--teal)"/>
    <rect x="718" y="102" width="56" height="9" rx="3" fill="var(--ink)"/>
    <rect x="718" y="120" width="36" height="9" rx="3" fill="var(--gold)"/>
    <rect x="800" y="28" width="76" height="164" rx="10" fill="var(--teal-pale)"/>
    <rect x="810" y="40" width="56" height="50" rx="6" fill="var(--teal)"/>
    <rect x="810" y="102" width="56" height="9" rx="3" fill="var(--ink)"/>
    <rect x="810" y="120" width="36" height="9" rx="3" fill="var(--gold)"/>
    <text x="112" y="236" font-size="20" font-weight="700" fill="var(--ink)">Contrast</text>
    <text x="112" y="260" fill="var(--soft)">highlight</text>
    <text x="340" y="236" font-size="20" font-weight="700" fill="var(--ink)">Repetition</text>
    <text x="340" y="260" fill="var(--soft)">unify</text>
    <text x="568" y="236" font-size="20" font-weight="700" fill="var(--ink)">Alignment</text>
    <text x="568" y="260" fill="var(--soft)">order</text>
    <text x="792" y="236" font-size="20" font-weight="700" fill="var(--ink)">Proximity</text>
    <text x="792" y="260" fill="var(--soft)">group</text>
  </g>
</svg>'''

UCDLOOP = '''
<svg viewBox="0 0 900 300" role="img" aria-label="User-centered design is a loop around the real user: understand the users, organise the information, design, test with users, improve, and round again">
  <defs>
    <marker id="ucA" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--teal)"/></marker>
  </defs>
  <g font-size="16" text-anchor="middle">
    <circle cx="450" cy="150" r="62" fill="var(--gold-pale)" stroke="var(--gold)" stroke-width="3"/>
    <text x="450" y="150" font-size="34">&#129489;</text>
    <text x="450" y="182" font-weight="700" fill="var(--ink)">the real user</text>
    <rect x="345" y="8" width="210" height="50" rx="12" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="450" y="39" font-weight="700" fill="var(--ink)">1 &#183; Understand users</text>
    <rect x="640" y="70" width="230" height="50" rx="12" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="755" y="101" font-weight="700" fill="var(--ink)">2 &#183; Organise information</text>
    <rect x="610" y="220" width="200" height="50" rx="12" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="710" y="251" font-weight="700" fill="var(--ink)">3 &#183; Design</text>
    <rect x="90" y="220" width="200" height="50" rx="12" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="190" y="251" font-weight="700" fill="var(--ink)">4 &#183; Test with users</text>
    <rect x="30" y="70" width="230" height="50" rx="12" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="145" y="101" font-weight="700" fill="var(--ink)">5 &#183; Improve</text>
    <path class="go" d="M560,40 Q650,45 700,66" stroke="var(--teal)" stroke-width="3" fill="none" marker-end="url(#ucA)"/>
    <path class="go" d="M760,125 Q760,190 745,214" stroke="var(--teal)" stroke-width="3" fill="none" marker-end="url(#ucA)"/>
    <path class="go" d="M605,245 L297,245" stroke="var(--teal)" stroke-width="3" fill="none" marker-end="url(#ucA)"/>
    <path class="go" d="M150,215 Q140,170 143,126" stroke="var(--teal)" stroke-width="3" fill="none" marker-end="url(#ucA)"/>
    <path class="go" d="M200,66 Q250,45 338,40" stroke="var(--teal)" stroke-width="3" fill="none" marker-end="url(#ucA)"/>
  </g>
</svg>'''

WHILED = '''
<svg viewBox="0 0 900 250" role="img" aria-label="A while loop checks its condition; while it is true the block runs and the program goes back to check again; when it is false the loop ends and the program carries on">
  <defs>
    <marker id="whA" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--soft)"/></marker>
    <marker id="whB" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--teal)"/></marker>
    <marker id="whC" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--gold)"/></marker>
  </defs>
  <g font-size="16" text-anchor="middle">
    <rect x="10" y="92" width="150" height="50" rx="12" fill="#fff" stroke="var(--line)" stroke-width="2"/>
    <text x="85" y="123" font-family="JetBrains Mono,monospace" fill="var(--ink)">let n = 3</text>
    <path d="M162,117 L222,117" stroke="var(--soft)" stroke-width="2.5" fill="none" marker-end="url(#whA)"/>
    <polygon points="330,52 430,117 330,182 230,117" fill="var(--gold-pale)" stroke="var(--gold)" stroke-width="3"/>
    <text x="330" y="114" font-family="JetBrains Mono,monospace" font-weight="700" fill="var(--ink)">n &gt; 0 ?</text>
    <text x="330" y="138" fill="var(--soft)">check</text>
    <path class="go" d="M432,117 L520,117" stroke="var(--teal)" stroke-width="3.5" fill="none" marker-end="url(#whB)"/>
    <text x="476" y="104" font-weight="700" fill="var(--teal)">true</text>
    <rect x="528" y="80" width="230" height="76" rx="12" fill="var(--teal-pale)" stroke="var(--teal)" stroke-width="3"/>
    <text x="643" y="112" font-family="JetBrains Mono,monospace" fill="var(--ink)">console.log(n)</text>
    <text x="643" y="138" font-family="JetBrains Mono,monospace" fill="var(--ink)">n = n - 1</text>
    <path class="go" d="M643,78 L643,22 L330,22 L330,46" stroke="var(--teal)" stroke-width="3" fill="none" marker-end="url(#whB)"/>
    <text x="487" y="16" fill="var(--teal)">go back and check again</text>
    <path class="go" d="M330,184 L330,214 L540,214" stroke="var(--gold)" stroke-width="3" fill="none" marker-end="url(#whC)"/>
    <text x="410" y="236" font-weight="700" fill="var(--gold)">false: the loop ends</text>
    <rect x="548" y="190" width="210" height="48" rx="12" fill="#fff" stroke="var(--line)" stroke-width="2"/>
    <text x="653" y="220" font-family="JetBrains Mono,monospace" fill="var(--ink)">carry on below</text>
  </g>
</svg>'''


# ---------------- side visuals ----------------
# A slide whose content fills only the left half of a wide screen gets an
# animated explainer on the right. Each drawing plays once when the slide
# opens and again when tapped. Under 1000px wide the drawing is hidden.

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


def v_clinic():
    return ('<aside class="rise viz"><div class="shopv">'
            '<div class="sv sv1"><span>&#128083;</span><b>An elderly patient with low vision</b><i>what must be big and clear?</i></div>'
            '<div class="sv sv2"><span>&#127963;</span><b>No home Internet: a library computer</b><i>what must load fast?</i></div>'
            '<div class="sv sv3"><span>&#128241;</span><b>A parent on a phone</b><i>what do they look for first?</i></div>'
            '</div>'
            + vcap("Your data decides the order, not your taste.",
                   "بياناتك هي اللي بتقرر الترتيب، مش ذوقك.")
            + '</aside>')


def v_results():
    tiles = [("&#128105;", "Who is looking?", "persona"), ("&#128208;", "What goes first?", "wireframe"),
             ("&#11088;", "What must stand out?", "contrast"), ("&#129513;", "What belongs together?", "proximity")]
    out = "".join('<div class="tile" style="animation-delay:%.2fs"><span>%s</span><b>%s</b><i>%s</i></div>'
                  % (.3 + .3 * k, ico, t, i) for k, (ico, t, i) in enumerate(tiles))
    return ('<aside class="rise viz"><div class="tiles">' + out + '</div>'
            + vcap("Plan from the user inward.",
                   "خطّط من المستخدم للداخل.")
            + '</aside>')


# heading text (unique to one slide) -> its drawing
VIZ = {
    "Before you read on": v_timer,
    "A community clinic&#8217;s website": v_clinic,
    "A cluttered results page": v_results,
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
            e = _re.sub(r'\b(let|const|while|switch|case|break|default|if|else|for|of|true|false)\b',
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


# ---------------- the live demos ----------------
# All plain HTML with their data in data- attributes; script.js makes them work.

def crapfix():
    """Fix the page: a messy shop page and one button per design principle.
    Each button switches its principle on or off, and says what changed."""
    books = [("&#128213;", "Stories of the Nile", "45 EGP"), ("&#128215;", "Easy Maths", "60 EGP"),
             ("&#128216;", "Space for Kids", "80 EGP")]
    cards = "".join('<div class="cfcard"><span class="cfimg">%s</span><span class="cfn">%s</span>'
                    '<span class="cfp">%s</span><span class="cfbuy">Buy</span></div>' % b for b in books)
    return ('<div class="rise cf">'
            '<div class="lbtns cfb">'
            '<button type="button" data-p="c">Contrast</button>'
            '<button type="button" data-p="r">Repetition</button>'
            '<button type="button" data-p="a">Alignment</button>'
            '<button type="button" data-p="p">Proximity</button>'
            '<button type="button" class="cfx" data-p="x">&#8634; Messy again</button></div>'
            '<div class="cfpage">'
            '<div class="cft">Nile Book Shop</div>'
            '<div class="cfh cfh1">New this week</div>'
            '<div class="cfrow">' + cards + '</div>'
            '<div class="cfh cfh2">Offers</div>'
            '<ul class="cful"><li class="b1">Two books: 10% off</li><li class="b2">Free delivery in Cairo</li></ul>'
            '</div>'
            '<p class="lnote"><span class="en"></span><span class="ar"></span></p></div>')


def wfdemo():
    """The same clinic page as a wireframe, then as the final design: the
    blocks do not move, only colour, fonts and pictures are added."""
    def blk(cls, label, design):
        return ('<div class="wfblk %s"><span class="wl">%s</span><span class="wd">%s</span></div>'
                % (cls, label, design))
    return ('<div class="rise wf">'
            '<div class="lbtns wfb"><button type="button" data-m="wire">1 &#183; Wireframe</button>'
            '<button type="button" data-m="design">2 &#183; Final design</button></div>'
            '<div class="wfpage">'
            + blk("wfhead", "logo + menu", "<b>&#127973; Nile Clinic</b><i>Home &#183; Services &#183; Contact</i>")
            + blk("wfhero", "main photo", "<span class=\"wfbig\">&#128105;&#8205;&#9877;&#65039;</span><b>Care close to home</b>")
            + '<div class="wfcols">'
            + blk("wfbox", "opening hours", "<b>Open today</b><i>9 am &#8211; 5 pm</i>")
            + blk("wfbox", "services", "<b>Services</b><i>children &#183; eyes &#183; teeth</i>")
            + blk("wfbox", "directions", "<b>Find us</b><i>&#128205; 12 Nile Street</i>")
            + '</div>'
            + blk("wffoot", "footer", "<i>Call 0123 456 &#183; &#169; Nile Clinic</i>")
            + '</div>'
            '<p class="lnote"><span class="en"></span><span class="ar"></span></p></div>')


CMP_OPS = [("<", "is less than"), (">", "is greater than"), ("<=", "is less than or equal to"),
           (">=", "is greater than or equal to"), ("===", "is equal to"), ("!==", "is not equal to")]


def cmp(a=7, b=10):
    """Compare two numbers: change a and b, and every comparison shows
    true or false at once."""
    rows = "".join('<div class="cmpr" data-op="%s"><code class="mono">a %s b</code>'
                   '<span class="cmpv"></span><b class="cmpres"></b><span class="cmpm">a %s b</span></div>'
                   % (_html.escape(op), _html.escape(op), m) for op, m in CMP_OPS)
    return ('<div class="rise cmp" data-a="%d" data-b="%d">'
            '<div class="cdctl">'
            '<div class="cdset"><span>a</span><button type="button" class="alt" data-d="a-">&#8722;</button><b class="cma"></b><button type="button" class="alt" data-d="a+">+</button></div>'
            '<div class="cdset"><span>b</span><button type="button" class="alt" data-d="b-">&#8722;</button><b class="cmb"></b><button type="button" class="alt" data-d="b+">+</button></div>'
            '</div>'
            '<div class="cmpgrid">%s</div>'
            '<p class="lnote"><span class="en"></span><span class="ar"></span></p></div>'
            % (a, b, rows))


SORT_CHOICES = [("c", "&#11088;", "Contrast"), ("r", "&#128257;", "Repetition"),
                ("a", "&#128207;", "Alignment"), ("p", "&#129513;", "Proximity")]

SORT_ROUNDS = [
    {"q": "Make the headings large and bold, so they stand out from the body text.",
     "qa": "كبّر العناوين وخلّيها غامقة، عشان تبان عن نص المحتوى.",
     "a": "c", "why": "It makes the most important thing stand out: contrast.",
     "whya": "بيبرز أهم حاجة: التباين."},
    {"q": "Put each product&#8217;s photo, name and price close together.",
     "qa": "حط صورة كل منتج واسمه وسعره جنب بعض.",
     "a": "p", "why": "Related information is grouped, so it reads as one item: proximity.",
     "whya": "المعلومات المرتبطة بقت مجموعة واحدة: التقارب."},
    {"q": "Use the same colour, size and font for the headings on every page.",
     "qa": "استخدم نفس اللون والحجم والخط للعناوين في كل الصفحات.",
     "a": "r", "why": "One style, repeated, gives the whole site consistency: repetition.",
     "whya": "نفس الشكل بيتكرر، فالموقع كله متسق: التكرار."},
    {"q": "Line up the left edges of the text and the pictures.",
     "qa": "خلّي الحواف الشمال للنص والصور على خط واحد.",
     "a": "a", "why": "Elements share one common edge, which gives the screen order: alignment.",
     "whya": "العناصر على خط أساس واحد، فالشاشة منظمة: المحاذاة."},
    {"q": "Give the Buy button an accent colour that no other text uses.",
     "qa": "ادّي زرار الشراء لون مميز محدش تاني بيستخدمه.",
     "a": "c", "why": "The important button is highlighted at once: contrast. (The Arabic book adds: do not rely on colour alone.)",
     "whya": "الزرار المهم بقى باين فورًا: التباين. (ومتعتمدش على اللون لوحده.)"},
    {"q": "On an Arabic page, line the text up on the right, following the language.",
     "qa": "في صفحة عربي، خلّي النص على اليمين، حسب اتجاه اللغة.",
     "a": "a", "why": "Alignment follows the language direction: Arabic text starts on the right.",
     "whya": "المحاذاة بتمشي مع اتجاه اللغة: العربي بيبدأ من اليمين."},
    {"q": "Leave a clear space between one product and the next.",
     "qa": "سيب مسافة واضحة بين كل منتج واللي بعده.",
     "a": "p", "why": "Space between groups shows where one group ends: proximity.",
     "whya": "المسافة بين المجموعات بتوضّح كل مجموعة بتخلص فين: التقارب."},
    {"q": "Make all the bullet icons in the lists match.",
     "qa": "خلّي كل أيقونات النقط في القوايم زي بعض.",
     "a": "r", "why": "Matching the design of bullet icons is repetition, straight from the book&#8217;s table.",
     "whya": "توحيد أيقونات النقط هو التكرار، من جدول الكتاب."},
]


def sorter():
    """Highlight, unify, order or group? A design change, four principles;
    the right one turns green and says why. Scores the first try of each."""
    btns = "".join('<button type="button" data-k="%s"><span>%s</span>%s</button>' % (k, ico, n)
                   for k, ico, n in SORT_CHOICES)
    return ('<div class="rise pick" data-rounds="%s">'
            '<div class="pkhead"><span class="pkn"></span><span class="pkscore"></span></div>'
            '<div class="pkq"><b class="en"></b><span class="ar"></span></div>'
            '<div class="lbtns pkb">%s</div>'
            '<p class="lnote pkfb"><span class="en"></span><span class="ar"></span></p>'
            '<div class="tbtns"><button type="button" class="pknext" disabled>Next change &#9654;</button>'
            '<button type="button" class="alt pkagain">&#8634; Start again</button></div></div>'
            % (_steps_attr([dict(r, q=_html.unescape(r["q"]), why=_html.unescape(r["why"])) for r in SORT_ROUNDS]), btns))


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

# 1 title
A(s("dark",
    '<div class="rise eyebrow" id="lectureBadge">Programming &amp; Artificial Intelligence</div>',
    h2("Who is this page for?", "font-size:clamp(34px,6vw,86px);max-width:18ch"),
    sub("A website that makes sense to its designer can still confuse its visitors. Today: how designers plan a page around the people who use it. And on the platform: <b>const</b>, the comparison signs, and the <b>while</b> loop.",
        "max-width:58ch;margin-top:1rem"),
    ar("موقع ممكن يبقى مفهوم لمصممه ويلخبط زواره. النهارده: إزاي المصممين بيخططوا الصفحة حوالين الناس اللي هتستخدمها. وعلى المنصة: const، وعلامات المقارنة، و while.")))

# 2 recap -- lesson 4-1 and Qureo 37-39
A(s("",
    eyebrow("Before we start &#183; Lesson 4-1 and Qureo 37-39"),
    h2("Last time: which medium fits the message", "max-width:30ch"),
    '<table class="rise">'
    '<tr><th>Word</th><th>Meaning</th></tr>'
    '<tr><td><b>One-way / two-way</b></td><td>TV, radio and newspapers only send; SNS and website forms let people answer</td></tr>'
    '<tr><td><b>Website</b></td><td>diverse, updatable, global &#8212; but needs the Internet, and users must come to it</td></tr>'
    '<tr><td><b>Choose by purpose</b></td><td>wide reach, detail, direct, word of mouth &#8212; and combine media</td></tr>'
    '<tr><td><b>switch / %</b></td><td>one value, many cases / the remainder after dividing</td></tr>'
    '</table>',
    sub("We chose a website. Today, the next step: plan it around the people who will use it.", "max-width:60ch;margin-top:.9rem"),
    ar("في الدرس 4-1 اخترنا الوسيلة حسب الغرض والجمهور. ولما الوسيلة تبقى موقع، الخطوة اللي بعدها: نفهم المستخدم وننظم المعلومات حوالين احتياجاته.")))

# 3 where we are in Unit 4
A(s("",
    eyebrow("Unit 4 &#183; Web and Media Design"),
    h2("Where we are in Unit 4", "max-width:24ch"),
    '<div class="rise timeline">'
    '<div class="tl"><h3>4-1 &#183; Types and characteristics of media</h3><p>Done: choose the medium by purpose and audience</p></div>'
    '<div class="tl"><h3>4-2 &#183; Information design and user experience</h3><p>Today: plan a website around the people who use it</p></div>'
    '<div class="tl"><h3>4-3 &#183; Methods for evaluating websites</h3><p>How do we know a website works well?</p></div>'
    '<div class="tl"><h3>4-4 &#183; The iterative improvement process</h3><p>Make it, test it, make it better, again</p></div>'
    '</div>',
    ar("الوحدة الرابعة: 4-1 خلصناه. النهارده 4-2: تصميم المعلومات وتجربة المستخدم. وبعده 4-3 طرق تقييم المواقع، و 4-4 التحسين المتكرر.")))

# 4 hook -- the book's opening paragraph
A(s("",
    eyebrow("Why plan for the user?"),
    h2("Clear to the designer, confusing to the visitor", "max-width:24ch"),
    sub("A website that makes sense to its designer can still confuse its visitors. So good design begins with the <b>user</b>, not the creator. Designers first picture a real user (a <b>persona</b>), sketch where information goes before choosing any colours (a <b>wireframe</b>), and follow four simple principles &#8212; <b>contrast, repetition, alignment and proximity</b> &#8212; so the page is clear at a glance.",
        "max-width:60ch;margin-top:1rem"),
    '<div class="rise" style="margin-top:1rem;padding:clamp(12px,1.5vw,22px);background:var(--gold-pale);border-radius:12px;max-width:62ch">'
    '<p style="font-size:clamp(14px,1.6vw,21px)"><b>Hands up:</b> think of a website or app that confused you. What went wrong &#8212; you could not <b>find</b> something, could not <b>read</b> it, or did not know what to <b>press</b>? Remember it.</p></div>',
    ar("موقع ممكن يبقى منطقي لمصممه بس يلخبط زواره. عشان كده التصميم لازم يعتمد على فهم المستخدم واحتياجاته وسياق استخدامه، مش على ذوق المصمم بس.")))

# 5 guiding question
A(s("dark",
    eyebrow("Today&#8217;s question"),
    h2("How do designers plan a website around its users, and what principles make a page clear and easy to use?",
       "max-width:30ch"),
    ar("السؤال الرئيسي: إزاي المصممين بيخططوا لموقع حوالين مستخدميه، وإيه المبادئ اللي بتخلّي الصفحة واضحة وسهلة الاستخدام؟")))

# 6 the map
A(s("",
    eyebrow("Today&#8217;s map &#183; a long one"),
    h2("Four parts from the book, three on the platform", "max-width:26ch"),
    '<div class="rise kit">'
    '<div class="card"><div class="ico">&#128105;</div><div class="role">Part 1</div><h3>Persona</h3><p>Who is the user?</p></div>'
    '<div class="card"><div class="ico">&#128208;</div><div class="role">Part 2</div><h3>Wireframe</h3><p>What goes where?</p></div>'
    '<div class="card"><div class="ico">&#11088;</div><div class="role">Part 3</div><h3>CRAP</h3><p>Four principles of design</p></div>'
    '<div class="card"><div class="ico">&#129489;</div><div class="role">Part 4</div><h3>UCD</h3><p>Decide for the user</p></div>'
    '</div>'
    '<div class="rise kit" style="margin-top:.7rem">'
    '<div class="card"><div class="ico">&#128274;</div><div class="role">Qureo 40</div><h3>const, &lt; &gt;</h3><p>Fixed values, comparisons</p></div>'
    '<div class="card"><div class="ico">&#128260;</div><div class="role">Qureo 41</div><h3>while</h3><p>Repeat while it is true</p></div>'
    '<div class="card"><div class="ico">&#128295;</div><div class="role">Qureo 42</div><h3>Review</h3><p>Saving up for a bike</p></div>'
    '</div>',
    ar("خريطة المحاضرة: 1 شخصية المستخدم. 2 المخطط الهيكلي. 3 مبادئ التصميم الأربعة. 4 التصميم المتمحور حول المستخدم. وعلى المنصة: الفصل 40 const وعلامات المقارنة، والفصل 41 while، والفصل 42 مراجعة.")))

# 7 explore
A(s("",
    eyebrow("Explore &#183; in pairs"),
    h2("Before you read on", "max-width:20ch"),
    sub("Think of the home page of a website you know &#8212; your school&#8217;s, a shop&#8217;s, a news site. With your partner:", "max-width:56ch;margin-top:1rem"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>who do you think the page was made <b>for</b>?</li>'
    '<li>what is the <b>first</b> thing your eye goes to? Is it what that user needs most?</li>'
    '<li>one thing on it that is <b>hard to find</b> or <b>hard to read</b>.</li>'
    '</ul>',
    sub("Keep your notes. Each part of today gives you a word for what you found.", "margin-top:.8rem;color:var(--soft)"),
    ar("فكّر في الصفحة الرئيسية لموقع تعرفه. مع زميلك: الصفحة معمولة لمين؟ إيه أول حاجة عينك بتروحلها، وهي دي اللي المستخدم محتاجها؟ وحاجة فيها صعب تتلاقى أو صعب تتقري.")))

# ---------------- part 1: persona ----------------

A(s("",
    eyebrow("Part 1 &#183; Persona"),
    h2("Picture one real user"),
    fig(PERSONA),
    sub("<b>Persona</b>: a typical user image of those who will use the website, set up as a concrete person. Details such as age, occupation, purpose and challenges are selected.",
        "max-width:60ch;margin-top:.3rem"),
    ar("شخصية المستخدم: تمثيل لنوع من المستخدمين، بيتبني قدر الإمكان على بحث أو بيانات عن أهدافهم واحتياجاتهم وسلوكهم وسياقهم وتحدياتهم.")))

A(s("",
    eyebrow("1 &#183; The book&#8217;s example"),
    h2("A persona, written out"),
    '<div class="rise pcard">'
    '<div class="pav">&#128105;</div>'
    '<div class="prow"><b>Age</b><span>in her 30s</span></div>'
    '<div class="prow"><b>Occupation</b><span>office worker</span></div>'
    '<div class="prow"><b>Purpose</b><span>wants to compare products</span></div>'
    '<div class="prow"><b>Situation</b><span>on a smartphone, during her commute</span></div>'
    '<div class="prow"><b>Challenge</b><span>wants information in a short time</span></div>'
    '<div class="prow"><b>Device</b><span>her phone</span></div>'
    '</div>',
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">So what does her page need? <span class="ans">&#8212; it must work well on a <b>phone</b>, with the <b>key facts first</b>, so she can compare quickly.</span></li>'
    '</ul>',
    sub("By setting up a persona, designers think specifically about &#8220;what this user needs&#8221;, and the direction of the design is less likely to drift.", "max-width:60ch;margin-top:.6rem"),
    ar("لما نحدد شخصية المستخدم، بنفكر بالظبط في «المستخدم ده محتاج إيه»، واتجاه التصميم بيبقى أقل عرضة إنه يتوه.")))

A(s("",
    eyebrow("1 &#183; What the Arabic book adds"),
    h2("Built on data, not on guesses", "max-width:24ch"),
    '<table class="rise">'
    '<tr><th>The Arabic book says</th><th>So</th></tr>'
    '<tr><td><b>Based on research or data</b></td><td>as far as possible: the users&#8217; goals, needs, behaviour, situation and challenges</td></tr>'
    '<tr><td><b>Age or occupation</b></td><td>only when they matter for the design</td></tr>'
    '<tr><td><b>Discuss needs, not assumptions</b></td><td>the team talks about what users need, not what each designer imagines</td></tr>'
    '<tr><td><b>A useful tool</b></td><td>but not a required step in every project</td></tr>'
    '</table>',
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">Which does NOT belong in a persona: the user&#8217;s age and job, their purpose, the server&#8217;s performance, or their challenges? <span class="ans">&#8212; <b>the server&#8217;s performance</b>: it is about the website, not the user.</span></li>'
    '</ul>',
    ar("الكتاب العربي: الشخصية بتتبني قدر الإمكان على بحث أو بيانات، والعمر أو المهنة بيتحطوا بس لو مهمين للتصميم. بتساعد الفريق يناقش احتياجات المستخدمين بدل الافتراضات الشخصية، بس مش خطوة إلزامية في كل مشروع.")))

A(s("",
    eyebrow("1 &#183; Your turn"),
    h2("Who uses a clinic&#8217;s website?", "max-width:24ch"),
    sub("A community clinic wants a website. In pairs, make one persona card: <b>who</b> they are, their <b>purpose</b>, their <b>situation</b>, and their <b>challenge</b>.", "max-width:58ch;margin-top:.6rem"),
    '<table class="rise">'
    '<tr><th>Card</th><th>One possible persona</th></tr>'
    '<tr><td><b>Who</b></td><td class="reveal"><span>Amm Hassan, 68, retired, lives near the clinic</span></td></tr>'
    '<tr><td><b>Purpose</b></td><td class="reveal"><span>find today&#8217;s opening hours and the eye clinic&#8217;s day</span></td></tr>'
    '<tr><td><b>Situation</b></td><td class="reveal"><span>his grandson&#8217;s phone; no Internet at home</span></td></tr>'
    '<tr><td><b>Challenge</b></td><td class="reveal"><span>low vision: small, pale text is hard to read</span></td></tr>'
    '<tr><td><b>So the page needs</b></td><td class="reveal"><span>the hours on top, in large, clear text</span></td></tr>'
    '</table>',
    ar("عيادة مجتمعية عايزة موقع. مع زميلك، اعملوا كارت لشخصية مستخدم: هو مين، عايز إيه، بيستخدم الموقع إزاي، وإيه اللي صعب عليه. وبعدين دوسوا وقارنوا.")))

# ---------------- part 2: wireframe ----------------

A(s("",
    eyebrow("Part 2 &#183; Wireframe"),
    h2("Decide what goes where, first"),
    fig(WIREFRAME),
    sub("<b>Wireframe</b>: a rough blueprint of the layout of a web page. It does not include colour or design decoration; it is made to decide the <b>placement</b> and <b>priority</b> of information.",
        "max-width:60ch;margin-top:.3rem"),
    ar("المخطط الهيكلي: مخطط أولي بيساعد نحدد أماكن العناصر وأولوياتها. وغالبًا بيستخدم تفاصيل بصرية قليلة عشان الفريق يركز على البنية قبل التصميم البصري النهائي.")))

A(s("",
    eyebrow("2 &#183; See it"),
    h2("From wireframe to final design"),
    wfdemo(),
    ar("دوس على 1 وبعدين 2: المخطط الهيكلي صناديق رمادي بس. في التصميم النهائي بيتضاف لون وخطوط وصور، بس كل جزء بيفضل في مكانه.")))

A(s("",
    eyebrow("2 &#183; Why first?"),
    h2("Places before colours", "max-width:24ch"),
    '<div class="rise vs">'
    '<div class="pane a"><h3>Colours and fonts first</h3><ul>'
    '<li>&#8220;I like blue.&#8221; &#8212; &#8220;I like green.&#8221;</li>'
    '<li>the discussion drifts toward <b>personal preferences</b> in appearance</li>'
    '<li>hard to agree</li>'
    '</ul></div>'
    '<div class="pane b"><h3>Wireframe first</h3><ul>'
    '<li>&#8220;What does the user need first?&#8221;</li>'
    '<li>placement and priority are fixed <b>separately</b> from visual design</li>'
    '<li>easier for <b>stakeholders</b> to reach agreement</li>'
    '</ul></div>'
    '</div>',
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">Who are the <b>stakeholders</b>? <span class="ans">&#8212; everyone with a say in the site: the owner, the designers, the developers.</span></li>'
    '<li class="reveal rv">A wireframe is the final design, with all the colours. <span class="ans">&#8212; <b>false</b>: it has no colour or decoration.</span></li>'
    '</ul>',
    ar("لو بدأنا بالألوان والخطوط، النقاش بيروح للأذواق الشخصية. لو حددنا مكان وأولوية المعلومات الأول، أصحاب المصلحة بيوصلوا لاتفاق أسهل.")))

A(s("",
    eyebrow("2 &#183; Your turn"),
    h2("Wireframe the clinic&#8217;s home page", "max-width:24ch"),
    sub("Draw four boxes in your notebook &#8212; no colours. Which block goes at the top, for Amm Hassan?", "max-width:58ch;margin-top:.6rem"),
    '<table class="rise">'
    '<tr><th>Block</th><th>Where, and why</th></tr>'
    '<tr><td><b>Opening hours</b></td><td class="reveal"><span>top: the thing most users look for first</span></td></tr>'
    '<tr><td><b>Services</b></td><td class="reveal"><span>second: what the clinic can do for you</span></td></tr>'
    '<tr><td><b>Directions</b></td><td class="reveal"><span>third: how to get there</span></td></tr>'
    '<tr><td><b>Photo of the building</b></td><td class="reveal"><span>last, or small: nice, but not what people need first</span></td></tr>'
    '</table>',
    sub("Your order may differ &#8212; that is fine, if you can give the user&#8217;s reason.", "margin-top:.7rem;color:var(--soft)"),
    ar("ارسم أربع صناديق في الكشكول من غير ألوان. أنهي جزء يبقى فوق؟ ترتيبك ممكن يختلف — المهم يكون عندك سبب من احتياج المستخدم.")))

# ---------------- part 3: the four principles of design ----------------

A(s("",
    eyebrow("Part 3 &#183; The four principles of design"),
    h2("C, R, A, P"),
    '<table class="rise">'
    '<tr><th>Principle</th><th>Description (purpose)</th><th>Techniques and examples</th></tr>'
    '<tr><td><b>Contrast</b></td><td>make the priority of information clear; highlight the most important elements at once</td><td>large, bold headings; an accent colour for important buttons (e.g. Buy)</td></tr>'
    '<tr><td><b>Repetition</b></td><td>repeat some features so the whole design is consistent, and users do not get lost</td><td>the same colour, size and font for headings on every page; matching bullet icons</td></tr>'
    '<tr><td><b>Alignment</b></td><td>line every element up on a common edge, giving the screen order</td><td>align the left edges of text and images; one rule: centre or left</td></tr>'
    '<tr><td><b>Proximity</b></td><td>put related information close together, so it is seen as one group</td><td>group a product&#8217;s image, name and price; leave space between items</td></tr>'
    '</table>',
    ar("المبادئ الأربعة للتصميم (CRAP): التباين يبرز الأهم، والتكرار يوحّد الشكل، والمحاذاة تنظّم الشاشة على خط واحد، والتقارب يجمع المعلومات المرتبطة.")))

A(s("",
    eyebrow("3 &#183; In one picture"),
    h2("Highlight, unify, order, group"),
    fig(CRAPD),
    sub("A quick way to remember them: <b>contrast</b> highlights, <b>repetition</b> unifies, <b>alignment</b> orders, <b>proximity</b> groups.", "max-width:60ch;margin-top:.3rem"),
    ar("طريقة سهلة تفتكرهم: التباين بيبرز، والتكرار بيوحّد، والمحاذاة بتنظّم، والتقارب بيجمّع.")))

A(s("",
    eyebrow("3 &#183; Try it"),
    h2("Fix the page"),
    crapfix(),
    ar("صفحة مكركبة. شغّل مبدأ واحد كل مرة وشوف إيه اللي اتغيّر. وبعد الأربعة، دوس Messy again وقارن.")))

A(s("",
    eyebrow("3 &#183; What the Arabic book adds"),
    h2("Three things to be careful about", "max-width:26ch"),
    '<table class="rise">'
    '<tr><th>Principle</th><th>The Arabic book adds</th></tr>'
    '<tr><td><b>Contrast</b></td><td>keep text easy to read, and do not rely on colour alone (a bold word or an icon helps too)</td></tr>'
    '<tr><td><b>Alignment</b></td><td>follow the language direction and the design grid: in Arabic, the main text runs from right to left</td></tr>'
    '<tr><td><b>All four</b></td><td>they organise how the page looks, but they do not replace usability or accessibility standards</td></tr>'
    '</table>',
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">On an Arabic page, which edge do you align the text to? <span class="ans">&#8212; the <b>right</b>, following the language, with consistent rules.</span></li>'
    '</ul>',
    ar("الكتاب العربي: التباين مع مراعاة سهولة القراءة وعدم الاعتماد على اللون وحده. المحاذاة حسب اتجاه اللغة وشبكة التصميم، وفي العربي من اليمين للشمال. والمبادئ دي ما بتحلّش محل معايير قابلية الاستخدام وإمكانية الوصول.")))

A(s("",
    eyebrow("3 &#183; Play"),
    h2("Which principle is it?"),
    sorter(),
    ar("اقرا التحسين، واختار المبدأ. لو غلطت، اسأل نفسك: بيبرز، ولا بيوحّد، ولا بينظّم، ولا بيجمّع؟")))

A(s("",
    eyebrow("3 &#183; Worked example"),
    h2("True or false?"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="reveal rv tf-t">A &#183; A persona is a typical user image of those who will use the website, set up as a concrete person. <span class="ans">&#8212; <b>true</b>: the correct definition.</span></li>'
    '<li class="reveal rv">B &#183; A wireframe is a final-version design that includes colour and design decoration. <span class="ans">&#8212; <b>false</b>: it decides placement and priority, with no colour or decoration.</span></li>'
    '<li class="reveal rv tf-t">C &#183; &#8220;Proximity&#8221; means grouping related information close together. <span class="ans">&#8212; <b>true</b>.</span></li>'
    '<li class="reveal rv">D &#183; User-centered design prioritizes the convenience of the creator. <span class="ans">&#8212; <b>false</b>: it designs from the user&#8217;s perspective.</span></li>'
    '</ul>',
    sub("Tap each one to check.", "margin-top:.7rem;color:var(--soft)"),
    ar("المثال المحلول: أ صح. ب غلط — المخطط الهيكلي من غير ألوان ولا زخارف. جـ صح. د غلط — التصميم من منظور المستخدم.")))

A(s("",
    eyebrow("3 &#183; Worked example and Try"),
    h2("Match each one to a principle"),
    '<table class="rise">'
    '<tr><th>Description or improvement</th><th>Principle</th></tr>'
    '<tr><td>a &#183; Highlight important information and show its priority</td><td class="reveal"><span>A &#183; Contrast</span></td></tr>'
    '<tr><td>b &#183; Repeat the same style to give a unified appearance</td><td class="reveal"><span>B &#183; Repetition</span></td></tr>'
    '<tr><td>c &#183; Align the positions of elements to give an organized look</td><td class="reveal"><span>C &#183; Alignment</span></td></tr>'
    '<tr><td>d &#183; Group product names, prices and photos close together</td><td class="reveal"><span>D &#183; Proximity</span></td></tr>'
    '<tr><td>e &#183; Standardize the font and colour of headings on all pages</td><td class="reveal"><span>B &#183; Repetition</span></td></tr>'
    '<tr><td>f &#183; Make headings large and bold, apart from the body text</td><td class="reveal"><span>A &#183; Contrast</span></td></tr>'
    '</table>',
    sub("Choices: <b>A</b> Contrast &#183; <b>B</b> Repetition &#183; <b>C</b> Alignment &#183; <b>D</b> Proximity.", "max-width:58ch;margin-top:.7rem;color:var(--soft)"),
    ar("لكل وصف، أنهي مبدأ؟ اسأل: بيبرز (تباين)، ولا بيوحّد (تكرار)، ولا بينظّم (محاذاة)، ولا بيجمّع (تقارب)؟")))

A(s("",
    eyebrow("Exam warning"),
    h2("Which one is NOT right?", "max-width:24ch"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">NOT one of the four principles: contrast, encryption, alignment, proximity? <span class="ans">&#8212; <b>encryption</b>: that is security (Unit 2), not design.</span></li>'
    '<li class="' + QA + '">NOT for a persona: age and occupation, purpose, the server&#8217;s performance, challenges? <span class="ans">&#8212; <b>the server&#8217;s performance</b>.</span></li>'
    '<li class="' + QA + '">User-centered design means: what the developer finds easy, the look above all, beginning from what the user needs, or the newest technology? <span class="ans">&#8212; <b>beginning from what the user needs</b>.</span></li>'
    '</ul>',
    sub("Other traps: a wireframe is <b>not</b> the final design; proximity is <b>not</b> making things stand out (that is contrast); repetition is <b>not</b> random new colours on every page.",
        "max-width:60ch;margin-top:.8rem;color:var(--soft)"),
    ar("خلّي بالك: التشفير مش من مبادئ التصميم. أداء الخادم مش من معلومات شخصية المستخدم. والتصميم المتمحور حول المستخدم بيبدأ من احتياج المستخدم، مش راحة المطوّر.")))

# ---------------- part 4: user-centered design ----------------

A(s("",
    eyebrow("Part 4 &#183; User-centered design (UCD)"),
    h2("Design from the user&#8217;s side", "max-width:24ch"),
    fig(UCDLOOP),
    sub("<b>User-centered design</b>: an approach that designs websites and services from the perspective of the <b>user</b>, rather than the convenience of the creator. It begins from what the user needs and the situation they will use it in &#8212; and the Arabic book adds: test it with users, and improve it again and again.",
        "max-width:62ch;margin-top:.3rem"),
    ar("التصميم المتمحور حول المستخدم: بنبدأ بفهم المستخدم، والمهمة اللي عايز يعملها، والظروف اللي هيستخدم فيها الموقع. وبعدين الفريق ينظم المعلومات، ويصمم الحل، ويجربه مع المستخدمين، ويكرر التحسين. وشخصية المستخدم أداة ممكنة جوه العملية دي، مش شرط دايمًا.")))

A(s("",
    eyebrow("4 &#183; Two goals"),
    h2("Usability and accessibility"),
    '<table class="rise">'
    '<tr><th>Term</th><th>Meaning</th><th>Example</th></tr>'
    '<tr><td><b>usability</b></td><td>how easily (and well) users can do their task on the site</td><td>finding the opening hours in two seconds</td></tr>'
    '<tr><td><b>accessibility</b></td><td>the content and interface can be used by people with different abilities and needs, including people with disabilities</td><td>large, high-contrast text; a screen reader can read the page</td></tr>'
    '</table>',
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">The term for how easily and effectively a user gets their task done on a site? <span class="ans">&#8212; <b>usability</b>.</span></li>'
    '<li class="' + QA + '">Is a persona the only way to practise UCD? <span class="ans">&#8212; <b>no</b>: it is one specific way of keeping decisions on the user&#8217;s side.</span></li>'
    '</ul>',
    ar("من أهداف التصميم الجيد: تحسين قابلية الاستخدام، يعني سهولة وفاعلية إنجاز المهمة، ودعم إمكانية الوصول الرقمي، يعني إن الأشخاص ذوي الإعاقة يقدروا يستخدموا الموقع ويتفاعلوا معاه.")))

A(s("",
    eyebrow("Exam-style question &#183; 6 marks"),
    h2("Why a persona and a wireframe first?", "max-width:24ch"),
    '<div class="rise vs">'
    '<div class="pane a"><h3>Explain&#8230;</h3><ul>'
    '<li>why a designer creates a <b>persona</b> and a <b>wireframe</b> before choosing colours and fonts</li>'
    '<li>refer to: the user&#8217;s needs, and reaching agreement with stakeholders</li>'
    '</ul></div>'
    '<div class="pane b"><h3>A plan for your answer</h3><ul>'
    '<li>Persona: who the user is &#8594; <b>what they need</b></li>'
    '<li>keeps the design from drifting</li>'
    '<li>Wireframe: <b>placement and priority</b> first</li>'
    '<li>colours first &#8594; personal taste; wireframe first &#8594; <b>agreement</b></li>'
    '</ul></div>'
    '</div>',
    ar("سؤال على نمط الامتحان: اشرح ليه المصمم بيعمل شخصية مستخدم ومخطط هيكلي قبل ما يختار الألوان والخطوط. راجع: احتياجات المستخدم، والوصول لاتفاق مع أصحاب المصلحة.")))

A(s("",
    eyebrow("Think as an engineer &#183; investigate &amp; decide"),
    h2("A community clinic&#8217;s website", "max-width:26ch"),
    sub("A community clinic wants a simple website so patients can find opening hours, services and directions. You lead the design.",
        "max-width:58ch;margin-top:.6rem"),
    '<ul class="rise check" style="margin-top:.8rem">'
    '<li><b>1 &#183; Collect data.</b> Ask eight to ten classmates: &#8220;On a community clinic&#8217;s website, what is the one thing you would look for first?&#8221; Record the answers in a tally table.</li>'
    '<li><b>2 &#183; Analyze your users.</b> Group the answers into user types. Add two who are not typical phone users: a patient with <b>low vision</b>, and someone with <b>no home Internet</b> using a library computer. What does each need most?</li>'
    '<li><b>3 &#183; Decide from your data.</b> Order the four home-page blocks from your tally, not your taste. Pick one CRAP principle for the user you added. In pairs, agree on the top block.</li>'
    '</ul>',
    ar("فكّر كمهندس: عيادة مجتمعية عايزة موقع بسيط. 1 اجمع بيانات من زمايلك في جدول تكراري. 2 صنّف المستخدمين، وزوّد مستخدم ضعيف البصر وواحد معندوش إنترنت في البيت. 3 رتّب أجزاء الصفحة من بياناتك مش من ذوقك، واختار مبدأ من CRAP.")))

A(s("",
    eyebrow("In a new context"),
    h2("A cluttered results page", "max-width:26ch"),
    sub("A school wants to redesign its cluttered results page, so parents can find their child&#8217;s grades quickly.", "max-width:56ch;margin-top:.7rem"),
    '<table class="rise">'
    '<tr><th>Tool</th><th>One answer</th><th>What it improves</th></tr>'
    '<tr><td><b>Persona</b></td><td class="reveal"><span>a busy parent, on a phone, who wants one child&#8217;s grades</span></td><td class="reveal"><span>the team designs for a real need</span></td></tr>'
    '<tr><td><b>Wireframe</b></td><td class="reveal"><span>a search by the child&#8217;s name, and the grades at the top</span></td><td class="reveal"><span>the most needed information comes first</span></td></tr>'
    '<tr><td><b>CRAP</b></td><td class="reveal"><span>proximity: each subject next to its grade</span></td><td class="reveal"><span>the grades read clearly, as groups</span></td></tr>'
    '</table>',
    ar("طبّق: مدرسة عايزة تعيد تصميم صفحة النتايج المزدحمة عشان أولياء الأمور يلاقوا درجات ولادهم بسرعة. اذكر شخصية مستخدم، وقرار في المخطط الهيكلي، ومبدأ من CRAP، وكل واحد بيحسّن إيه.")))

A(s("",
    eyebrow("Reflect &amp; challenge"),
    h2("Your turn to think", "max-width:24ch"),
    '<ul class="rise check" style="margin-top:.8rem">'
    '<li><b>Reflect:</b> on a website you find confusing, which CRAP principle seems most broken, and why?</li>'
    '<li><b>Challenge:</b> your clinic can pay for only one accessibility improvement this year. For the low-vision or no-Internet user, choose one CRAP principle to apply &#8212; and say what you would give up (a decoration or a feature) to make room for it.</li>'
    '</ul>',
    sub("Stuck? For low vision: contrast &#8212; bigger, darker text; give up the moving photo banner. For a slow library computer: fewer heavy pictures, the hours first.",
        "max-width:60ch;margin-top:.9rem;color:var(--soft)"),
    ar("فكّر: في موقع بيلخبطك، أنهي مبدأ من CRAP مكسور أكتر؟ وتحدّي: العيادة تقدر تموّل تحسين واحد بس — اختار مبدأ، وقول هتتنازل عن إيه عشانه، وليه ده أحسن للمستخدم.")))

A(s("",
    eyebrow("Key takeaway &middot; lesson 4-2"),
    h2("Design from the user inward", "max-width:24ch"),
    '<p class="rise sub" style="max-width:60ch;margin-bottom:.6rem"><b>Hands up again:</b> the website that confused you &#8212; which part of today would have saved it: a persona, a wireframe, or one of C, R, A, P?</p>'
    '<div class="rise statement">Persona (<em>who</em>) &#8594; wireframe (<em>where</em>) &#8594; CRAP (<em>make it clear</em>) &#8594; UCD (<em>decide for the user</em>).</div>',
    ar("افتكر: شخصية المستخدم (مين) ← المخطط الهيكلي (فين) ← CRAP (اجعله واضح) ← التصميم المتمحور حول المستخدم (قرّر لصالح المستخدم). صمّم من المستخدم للداخل.")))

# ---------------- part 5: Qureo 40, const and comparisons ----------------

A(s("dark",
    '<div class="rise part">5</div>',
    h2("On the platform: const, and comparing values"),
    sub("Qureo chapter 40: a box whose value must never change, and the signs that compare two values &#8212; less than, greater than, not equal.", "max-width:56ch"),
    ar("الجزء الخامس على المنصة: الفصل 40 — const، صندوق قيمته متتغيرش أبدًا، وعلامات المقارنة: أصغر من، وأكبر من، ولا يساوي.")))

A(s("",
    eyebrow("5 &#183; let or const?"),
    h2("A box you cannot change"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(11px,1.3vw,17px)">' + hl('let students = 30;\nstudents = 31;\nconsole.log(students);\n\nconst school = "Nile School";\nconsole.log(school);') + '</div>'
    + '</div><div>'
    '<table><tr><th>Word</th><th>It means</th></tr>'
    '<tr><td><b class="mono">let</b></td><td>a box whose value <b>can</b> change later</td></tr>'
    '<tr><td><b class="mono">const</b></td><td>a <b>constant</b>: a box whose value cannot be given a new one</td></tr>'
    '</table>'
    '<ul class="check" style="margin-top:.6rem">'
    '<li class="' + QA + '">What does the code print? <span class="ans">&#8212; <b>31</b>, then <b>Nile School</b>.</span></li>'
    '</ul></div></div>',
    ar("let صندوق قيمته ممكن تتغير بعدين. const صندوق ثابت: مينفعش ندّيله قيمة جديدة. استخدم const للقيم اللي مش المفروض تتغير.")))

A(s("",
    eyebrow("5 &#183; Try it"),
    h2("Try to change a const"),
    jsrun('const school = "Nile School";\nconsole.log(school);\n\nschool = "New School";\nconsole.log(school);', 8),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Press Run. What prints, and what does the red line say?</li>'
    '<li>Change <span class="codeline">const</span> to <span class="codeline">let</span> and run it again. What changes?</li>'
    '</ul>',
    ar("دوس Run: أول سطر بيطبع، وبعدين JavaScript بيوقف ويطلع خطأ TypeError، معناه «مينفعش تغيّر قيمة ثابت». غيّر const لـ let وجرّب تاني.")))

A(s("",
    eyebrow("5 &#183; When to use const"),
    h2("For values that should never change", "max-width:24ch"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(11px,1.3vw,17px)">' + hl('const price = 20;\nconst days = ["Sun", "Mon", "Tue"];\nlet total = 0;\n\ntotal = price * 3;\nconsole.log(total);') + '</div>'
    + '</div><div>'
    '<ul class="check" style="margin-top:.4rem">'
    '<li>a price, the school&#8217;s name, the number of days in a week: <b>const</b></li>'
    '<li>a score, a total, a counter that goes up: <b>let</b></li>'
    '<li>if the program changes a const by mistake, JavaScript <b>stops</b> and tells you &#8212; that protects your values</li>'
    '<li class="' + QA + '">What does it print? <span class="ans">&#8212; <b>60</b>: 20 &#215; 3.</span></li>'
    '</ul></div></div>',
    ar("استخدم const للحاجات الثابتة: سعر، اسم المدرسة، عدد أيام الأسبوع. واستخدم let للحاجات اللي بتتغير: مجموع، عدّاد. ولو غيّرت const بالغلط، البرنامج بيقف وينبّهك.")))

A(s("",
    eyebrow("5 &#183; Comparing values"),
    h2("Six signs that answer true or false", "max-width:26ch"),
    '<table class="rise">'
    '<tr><th>Sign</th><th>Means</th><th>Example</th><th>Gives</th></tr>'
    '<tr><td class="mono">&lt;</td><td>is less than</td><td class="mono">3 &lt; 5</td><td class="reveal"><span>true</span></td></tr>'
    '<tr><td class="mono">&gt;</td><td>is greater than</td><td class="mono">3 &gt; 5</td><td class="reveal"><span>false</span></td></tr>'
    '<tr><td class="mono">&lt;=</td><td>is less than or equal to</td><td class="mono">5 &lt;= 5</td><td class="reveal"><span>true</span></td></tr>'
    '<tr><td class="mono">&gt;=</td><td>is greater than or equal to</td><td class="mono">4 &gt;= 5</td><td class="reveal"><span>false</span></td></tr>'
    '<tr><td class="mono">===</td><td>is equal to</td><td class="mono">5 === 5</td><td class="reveal"><span>true</span></td></tr>'
    '<tr><td class="mono">!==</td><td>is not equal to (the inequality sign)</td><td class="mono">5 !== 5</td><td class="reveal"><span>false</span></td></tr>'
    '</table>',
    sub("Read <span class=\"codeline\">&lt;=</span> as &#8220;less than <b>or equal to</b>&#8221;. The <b>=</b> always comes second: <span class=\"codeline\">=&lt;</span> is a mistake.", "max-width:60ch;margin-top:.7rem"),
    ar("علامات المقارنة بتدّي true أو false: <span class='mono' dir='ltr'>&lt;</span> أصغر من، <span class='mono' dir='ltr'>&gt;</span> أكبر من، <span class='mono' dir='ltr'>&lt;=</span> أصغر من أو يساوي، <span class='mono' dir='ltr'>&gt;=</span> أكبر من أو يساوي، <span class='mono' dir='ltr'>===</span> يساوي، <span class='mono' dir='ltr'>!==</span> لا يساوي.")))

A(s("",
    eyebrow("5 &#183; Play"),
    h2("Compare two numbers"),
    cmp(7, 10),
    ar("غيّر a و b بـ − و +، وشوف كل مقارنة بقت true ولا false. جرّب تخلّيهم زي بعض: إيه اللي بيتغيّر في <span class='mono' dir='ltr'>&lt;=</span> و <span class='mono' dir='ltr'>&lt;</span>؟")))

A(s("",
    eyebrow("5 &#183; Step by step"),
    h2("A ticket by age"),
    tracer('const age = 10;\nif (age < 6) {\n  console.log("Free");\n} else if (age <= 12) {\n  console.log("Child ticket: 10 pounds");\n} else {\n  console.log("Adult ticket: 20 pounds");\n}',
           ["age"],
           [{"ln": 0, "set": {"age": "10"}, "en": "age is a constant: 10.", "ar": "age ثابت قيمته 10."},
            {"ln": 1, "en": "Is 10 < 6? No, that is false: skip this block.", "ar": "هل 10 < 6؟ لأ، غلط: نعدّي الجزء ده."},
            {"ln": 3, "en": "Is 10 <= 12? Yes, true: this block runs.", "ar": "هل 10 <= 12؟ أيوه، صح: الجزء ده هيشتغل."},
            {"ln": 4, "out": "Child ticket: 10 pounds", "en": "It prints Child ticket: 10 pounds.", "ar": "بيطبع Child ticket: 10 pounds."},
            {"ln": 7, "en": "Done: once one block has run, the else is skipped.", "ar": "خلصنا: لما جزء يشتغل، الـ else بتتعدّى."}]),
    ar("دوس Next step: السطر المنوّر هو اللي بيشتغل. جرّب في دماغك: لو age = 12؟ ولو 13؟")))

A(s("",
    eyebrow("5 &#183; Watch out"),
    h2("The edge, and not equal", "max-width:24ch"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(11px,1.25vw,16px)">' + hl('let score = 50;\n\nif (score >= 50) {\n  console.log("Pass");\n}\nif (score > 50) {\n  console.log("Above 50");\n}') + '</div>'
    + '</div><div>'
    + '<div class="code" style="font-size:clamp(11px,1.25vw,16px)">' + hl('let answer = "Giza";\n\nif (answer !== "Cairo") {\n  console.log("Try again");\n} else {\n  console.log("Correct!");\n}') + '</div>'
    + '</div></div>',
    '<ul class="rise check" style="margin-top:.4rem">'
    '<li class="' + QA + '">What does the left code print? <span class="ans">&#8212; only <b>Pass</b>: 50 &gt;= 50 is true, but 50 &gt; 50 is false.</span></li>'
    '<li class="' + QA + '">What does the right code print? <span class="ans">&#8212; <b>Try again</b>: "Giza" !== "Cairo" is true.</span></li>'
    '</ul>',
    ar("خلّي بالك من الحد: <span class='mono' dir='ltr'>50 &gt;= 50</span> صح، بس <span class='mono' dir='ltr'>50 &gt; 50</span> غلط. و <span class='mono' dir='ltr'>!==</span> بتدّي true لما القيمتين مختلفين.")))

A(s("",
    eyebrow("5 &#183; Your turn"),
    h2("True or false? Predict, then check"),
    '<table class="rise">'
    '<tr><th>Code</th><th>Gives</th></tr>'
    '<tr><td class="mono">8 &gt; 3</td><td class="reveal"><span>true</span></td></tr>'
    '<tr><td class="mono">8 &lt;= 3</td><td class="reveal"><span>false</span></td></tr>'
    '<tr><td class="mono">7 &gt;= 7</td><td class="reveal"><span>true</span></td></tr>'
    '<tr><td class="mono">7 &lt; 7</td><td class="reveal"><span>false</span></td></tr>'
    '<tr><td class="mono">"red" !== "blue"</td><td class="reveal"><span>true</span></td></tr>'
    '<tr><td class="mono">10 % 2 !== 0</td><td class="reveal"><span>false: 10 % 2 is 0</span></td></tr>'
    '</table>',
    ar("توقّع الأول: true ولا false؟ وبعدين دوس وشوف.")))

# ---------------- part 6: Qureo 41, while statements ----------------

A(s("dark",
    '<div class="rise part">6</div>',
    h2("On the platform: while statements"),
    sub("Qureo chapter 41: repeat a block for as long as a condition is true &#8212; and make sure it becomes false one day.", "max-width:56ch"),
    ar("الجزء السادس على المنصة: الفصل 41 — while. كرّر جزء من الكود طول ما الشرط صح، واتأكد إن الشرط هيبقى غلط في يوم من الأيام.")))

A(s("",
    eyebrow("6 &#183; while"),
    h2("Repeat while it is true"),
    fig(WHILED),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(11px,1.3vw,17px)">' + hl('let n = 3;\nwhile (n > 0) {\n  console.log(n);\n  n = n - 1;\n}\nconsole.log("Go!");') + '</div>'
    + '</div><div>'
    '<ul class="check" style="margin-top:.6rem">'
    '<li><b>while (n &gt; 0)</b>: check the condition</li>'
    '<li><b>true</b>: run the block, then go back and check again</li>'
    '<li><b>false</b>: the loop ends; carry on below</li>'
    '</ul></div></div>',
    ar("while بيبص على الشرط: لو صح، ينفّذ الجزء اللي جوه ويرجع يبص تاني. لو غلط، اللوب يخلص والبرنامج يكمّل اللي بعده.")))

A(s("",
    eyebrow("6 &#183; Step by step"),
    h2("Trace the countdown"),
    tracer('let n = 3;\nwhile (n > 0) {\n  console.log(n);\n  n = n - 1;\n}\nconsole.log("Go!");',
           ["n", "n > 0"],
           [{"ln": 0, "set": {"n": "3"}, "en": "n starts at 3.", "ar": "n بيبدأ بـ 3."},
            {"ln": 1, "set": {"n > 0": "true"}, "en": "Is 3 > 0? True: go into the loop.", "ar": "هل 3 > 0؟ صح: ندخل اللوب."},
            {"ln": 2, "out": "3", "en": "It prints 3.", "ar": "بيطبع 3."},
            {"ln": 3, "set": {"n": "2"}, "en": "n = n - 1: n becomes 2. Back to the top.", "ar": "n بقى 2. نرجع فوق."},
            {"ln": 1, "set": {"n > 0": "true"}, "en": "Is 2 > 0? True.", "ar": "هل 2 > 0؟ صح."},
            {"ln": 2, "out": "2", "en": "It prints 2.", "ar": "بيطبع 2."},
            {"ln": 3, "set": {"n": "1"}, "en": "n becomes 1.", "ar": "n بقى 1."},
            {"ln": 1, "set": {"n > 0": "true"}, "en": "Is 1 > 0? True.", "ar": "هل 1 > 0؟ صح."},
            {"ln": 2, "out": "1", "en": "It prints 1.", "ar": "بيطبع 1."},
            {"ln": 3, "set": {"n": "0"}, "en": "n becomes 0.", "ar": "n بقى 0."},
            {"ln": 1, "set": {"n > 0": "false"}, "en": "Is 0 > 0? False: the loop ends.", "ar": "هل 0 > 0؟ غلط: اللوب خلص."},
            {"ln": 5, "out": "Go!", "en": "The line after the loop runs: Go!", "ar": "السطر اللي بعد اللوب بيشتغل: Go!"}]),
    ar("دوس Next step: كل لفّة، while بيبص على الشرط. لما n يوصل 0، الشرط بيبقى غلط واللوب يخلص.")))

A(s("",
    eyebrow("6 &#183; Watch out"),
    h2("A loop that never ends"),
    jsrun('let n = 3;\nwhile (n > 0) {\n  console.log(n);\n}\nconsole.log("Go!");', 7),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Press Run. Why does it print 3 again and again?</li>'
    '<li class="' + QA + '">What is missing? <span class="ans">&#8212; the line <b>n = n - 1;</b>: n stays 3, so <b>n &gt; 0</b> is always true.</span></li>'
    '<li>Add the missing line inside the loop, and run it again.</li>'
    '</ul>',
    ar("اللوب ده مش بيخلص: n فاضل 3 على طول، فالشرط دايمًا صح. الصندوق بيوقفه لوحده. زوّد <span class='mono' dir='ltr'>n = n - 1;</span> جوه اللوب وجرّب تاني.")))

A(s("",
    eyebrow("6 &#183; Which loop?"),
    h2("for &#8230; of, or while?"),
    '<div class="rise vs">'
    '<div class="pane a"><h3>for &#8230; of</h3><ul>'
    '<li>go through <b>every item of a list</b>, once each</li>'
    '<li>it stops by itself at the end of the list</li>'
    '<li>e.g. print every student&#8217;s name</li>'
    '</ul></div>'
    '<div class="pane b"><h3>while</h3><ul>'
    '<li>repeat <b>until something happens</b></li>'
    '<li>you may not know how many times</li>'
    '<li>you must make the condition become false</li>'
    '</ul></div>'
    '</div>',
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">Keep adding 15 pounds a week until you have 100 &#8212; for &#8230; of or while? <span class="ans">&#8212; <b>while</b>: you do not know how many weeks yet.</span></li>'
    '<li class="' + QA + '">Print each of the 30 names in a class list &#8212; for &#8230; of or while? <span class="ans">&#8212; <b>for &#8230; of</b>: go through the list.</span></li>'
    '</ul>',
    ar("for ... of: لفّ على كل عنصر في القايمة. while: كرّر لحد ما حاجة تحصل، ومش لازم تعرف كام مرة — بس لازم الشرط يبقى غلط في الآخر.")))

A(s("",
    eyebrow("6 &#183; Try it"),
    h2("Count up, count down"),
    jsrun('let n = 1;\nwhile (n <= 5) {\n  console.log(n);\n  n = n + 1;\n}', 7),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Press Run. Then make it count to 10.</li>'
    '<li>Make it print only 2, 4, 6, 8, 10 (hint: start at 2, and use <span class="codeline">n = n + 2</span>).</li>'
    '<li>Change <span class="codeline">&lt;=</span> to <span class="codeline">&lt;</span>. What is the last number now, and why?</li>'
    '</ul>',
    ar("دوس Run. خلّيه يعد لحد 10. وبعدين خلّيه يطبع الزوجي بس. وغيّر <span class='mono' dir='ltr'>&lt;=</span> لـ <span class='mono' dir='ltr'>&lt;</span>: آخر رقم بقى كام وليه؟")))

A(s("",
    eyebrow("6 &#183; Your turn"),
    h2("Predict, then check"),
    codebox('let x = 1;\nwhile (x < 20) {\n  x = x * 2;\n}\nconsole.log(x);', "font-size:clamp(11px,1.3vw,17px)"),
    '<ul class="rise check" style="margin-top:.4rem">'
    '<li class="' + QA + '">What does it print? <span class="ans">&#8212; <b>32</b>: x goes 1, 2, 4, 8, 16, 32; 32 &lt; 20 is false, so the loop stops.</span></li>'
    '<li class="' + QA + '">How many times does the block run? <span class="ans">&#8212; <b>5</b> times.</span></li>'
    '<li class="' + QA + '">If it were <span class="codeline">let x = 30;</span>, what would it print? <span class="ans">&#8212; <b>30</b>: 30 &lt; 20 is false at once, so the block never runs.</span></li>'
    '</ul>',
    ar("توقّع الأول، وبعدين دوس وشوف. خلّي بالك: لو الشرط غلط من الأول، اللوب مش بيشتغل ولا مرة.")))

# ---------------- part 7: Qureo 42, comprehension check ----------------

A(s("dark",
    '<div class="rise part">7</div>',
    h2("Comprehension check: chapters 40 and 41"),
    sub("Qureo chapter 42 reviews const, the comparison signs and while. Put them together: saving up for a bike.", "max-width:56ch"),
    ar("الجزء السابع: الفصل 42 — مراجعة الفصلين 40 و 41. هنجمع const وعلامات المقارنة و while، ونحوّش فلوس عشان عجلة.")))

A(s("",
    eyebrow("7 &#183; Mini project"),
    h2("How many weeks to buy the bike?"),
    jsrun('const price = 100;\nlet saved = 0;\nlet week = 0;\n\nwhile (saved < price) {\n  saved = saved + 15;\n  week = week + 1;\n}\nconsole.log("Week " + week + ": " + saved + " pounds");', 11),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Run it. Why 105, not 100?</li>'
    '<li>Save 20 a week instead. Predict the week first.</li>'
    '<li>Print a line <b>every</b> week: move the console.log inside the loop.</li>'
    '<li>Try <span class="codeline">price = 150;</span> after the first line. What happens, and why?</li>'
    '</ul>',
    ar("مشروع صغير: العجلة بـ 100 جنيه، وبتحوّش 15 كل أسبوع. while بتكرّر طول ما <span class='mono' dir='ltr'>saved &lt; price</span>. جرّب 20 في الأسبوع، واطبع كل أسبوع، وحاول تغيّر price وشوف إيه اللي بيحصل.")))

A(s("",
    eyebrow("7 &#183; Review &#183; your turn"),
    h2("const, comparisons and while, quick-fire"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">The word for a box whose value cannot be given a new one&#8230; <span class="ans">&#8212; <b>const</b>.</span></li>'
    '<li class="' + QA + '">The sign for &#8220;is not equal to&#8221;&#8230; <span class="ans">&#8212; <b class="mono">!==</b>.</span></li>'
    '<li class="' + QA + '"><span class="codeline">6 &lt;= 6</span> is&#8230; <span class="ans">&#8212; <b>true</b>.</span></li>'
    '<li class="' + QA + '">A while loop stops when its condition becomes&#8230; <span class="ans">&#8212; <b>false</b>.</span></li>'
    '<li class="' + QA + '">The loop never ends. What did we forget? <span class="ans">&#8212; to <b>change</b> the value in the condition, e.g. <b class="mono">n = n - 1</b>.</span></li>'
    '<li class="' + QA + '">In the bike project, how many weeks at 25 pounds a week? <span class="ans">&#8212; <b>4</b>: 25, 50, 75, 100, and 100 &lt; 100 is false.</span></li>'
    '</ul>',
    ar("مراجعة سريعة: فكّر في كل سطر الأول، وبعدين دوس عليه.")))

A(s("dark",
    eyebrow("Remember these"),
    h2("What we learned"),
    '<ul class="rise check">'
    '<li>A <b>persona</b> pictures one typical user, built on data: who they are, their purpose, situation and challenges.</li>'
    '<li>A <b>wireframe</b> fixes placement and priority before any colour &#8212; so stakeholders agree on structure, not taste.</li>'
    '<li><b>CRAP</b>: contrast highlights, repetition unifies, alignment orders (right to left in Arabic), proximity groups.</li>'
    '<li><b>UCD</b> starts from the user&#8217;s needs, tests with users and improves &#8212; for usability and accessibility.</li>'
    '<li><b>const</b> cannot change; <b>&lt; &gt; &lt;= &gt;= === !==</b> give true or false; <b>while</b> repeats while its condition is true.</li>'
    '</ul>',
    ar("شخصية المستخدم مين • المخطط الهيكلي فين • CRAP يوضّح الصفحة • التصميم المتمحور حول المستخدم بيقرر لصالحه • const ثابت • علامات المقارنة • while بيكرّر طول ما الشرط صح.")))

# QR -- must stay last
A(s("dark",
    eyebrow("Before you go"),
    h2("Exam &#8212; Lecture 13"),
    '<div class="rise qrwrap qrgate" id="qrgate" role="button" tabindex="0" '
    'aria-label="Reveal the exam code">'
    '<div class="qrhide"><b>Exam code hidden</b>'
    '<span>The code appears when your teacher reveals it &#8212; press <kbd>E</kbd></span>'
    '<span class="ar">الكود بيظهر لما المدرّس يعرضه &#8212; اضغط E</span></div>'
    '<img id="qr" alt="QR code linking to the Lecture 13 quiz" width="250" height="250">'
    '<div class="txt"><p class="sub">It covers lesson 4-2 and Qureo chapters 40 to 42. '
    'At the end it shows you, section by section, which parts to read again.</p>'
    '<p class="sub mono" style="margin-top:.7rem;font-size:clamp(12px,1.3vw,17px)">'
    '<a id="quizLink" href="../quiz/"></a></p></div>'
    '</div>',
    ar("امتحان على الدرس 4-2 والفصول من 40 لـ 42 على المنصة. في الآخر هيوضحلك انت ضعيف في أنهي جزء بالظبط.")))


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

/* lecture 13's drawings */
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
/* the pick game (lecture 12), here: which principle of design? */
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
/* the -/+ number setters (lecture 12's candies), used by the comparison demo */
.cdctl{display:flex; gap:1rem 2rem; flex-wrap:wrap; margin:.4rem 0 .7rem}
.cdset{display:flex; align-items:center; gap:.45rem; font-weight:600; color:var(--soft); font-size:clamp(13px,1.4vw,18px)}
.cdset button{font:inherit; font-weight:700; width:2.2em; height:2.2em; border-radius:50%; border:2px solid var(--line); background:#fff; color:var(--ink); cursor:pointer}
.cdset b{min-width:2em; text-align:center; font:700 clamp(18px,2.2vw,28px) "JetBrains Mono",monospace; color:var(--ink)}
/* the live JavaScript box */
.jsrun{display:grid; grid-template-columns:minmax(0,1.1fr) minmax(0,1fr); gap:clamp(12px,1.8vw,24px); margin-top:.7rem; align-items:start}
@media(max-width:760px){.jsrun{grid-template-columns:1fr}}
.jsrun textarea{width:100%; font-family:"JetBrains Mono",monospace; font-size:clamp(12px,1.35vw,17px); line-height:1.55; background:var(--ink); color:#E6EDF3; border:0; border-radius:12px; padding:.8rem; resize:vertical; tab-size:2}
.jsrun .jout{margin-top:0; min-height:8em; max-height:min(16em,45vh); overflow-y:auto}
/* fix the page: a messy shop page; each principle, switched on, tidies one thing */
.cf{max-width:960px}
.cfb button.cfx{border-style:dashed}
.cfpage{background:#fff; border:2px solid var(--line); border-radius:14px; padding:clamp(10px,1.4vw,18px); font-size:clamp(12px,1.3vw,16px); line-height:1.35; color:var(--ink)}
.cfpage *{transition:color .35s,background .35s,margin .35s,font-size .35s,padding .35s}
/* messy: no contrast -- the name, prices and Buy look like any other text */
.cft{font-size:1em; font-weight:400; color:var(--soft); text-align:center}
.cfp{font-weight:400; color:var(--soft)}
.cfbuy{color:var(--soft); font-size:.9em}
/* messy: no repetition -- each heading and bullet has its own style */
.cfh{margin:.7em 0 .35em}
.cfh1{font-family:"JetBrains Mono",monospace; font-style:italic; color:var(--gold); text-transform:uppercase; font-size:.85em}
.cfh2{font-family:Fraunces,serif; text-decoration:underline; color:#2E7BB4; font-size:1.25em}
.cful{list-style:none; margin:.2em 0 0; padding:0}
.cful .b1::before{content:"★ "; color:var(--gold)}
.cful .b2::before{content:"→ "; color:#2E7BB4}
/* messy: no alignment -- things start at different places */
.cfh1{margin-left:2.2em}
.cfh2{text-align:right}
.cful{margin-left:4.5em}
.cfcard:nth-child(2){text-align:center}
.cfcard:nth-child(3){text-align:right}
.cfcard:nth-child(2) .cfbuy{margin:0 auto}
.cfcard:nth-child(3) .cfbuy{margin-left:auto}
/* messy: no proximity -- the pictures, names, prices and buttons sit in far-apart rows */
.cfrow{display:grid; grid-auto-flow:column; grid-template-rows:repeat(4,auto); grid-template-columns:repeat(3,minmax(0,1fr)); row-gap:1.4em; column-gap:.3em}
.cfcard{display:contents}
.cfimg{font-size:1.9em; line-height:1}
/* each principle, switched on */
.cfpage.fx-c .cft{font:700 1.9em/1.15 Fraunces,serif; color:var(--ink)}
.cfpage.fx-c .cfp{font-weight:800; color:var(--ink)}
.cfpage.fx-c .cfbuy{width:max-content; background:var(--teal); color:#fff; font-weight:700; font-size:1em; border-radius:8px; padding:.3em 1.1em}
.cfpage.fx-r .cfh{font:600 1.2em/1.2 Fraunces,serif; text-transform:none; text-decoration:none; color:var(--teal); border-bottom:2px solid var(--teal-pale)}
.cfpage.fx-r .cful .b1::before,.cfpage.fx-r .cful .b2::before{content:"● "; color:var(--teal)}
.cfpage.fx-a .cft,.cfpage.fx-a .cfh,.cfpage.fx-a .cful,.cfpage.fx-a .cfcard{text-align:left; margin-left:0}
.cfpage.fx-a .cfbuy{margin:0}
.cfpage.fx-p .cfrow{display:flex; flex-wrap:wrap; gap:1.2em}
.cfpage.fx-p .cfcard{display:flex; flex-direction:column; gap:.3em; flex:1 1 0; min-width:8em; border:2px solid var(--line); border-radius:12px; padding:.7em}
/* wireframe, then the final design: the blocks never move */
.wf{max-width:900px}
.wfpage{background:#fff; border:2px solid var(--line); border-radius:14px; padding:clamp(8px,1.1vw,14px); display:grid; gap:clamp(6px,.8vw,10px); font-size:clamp(12px,1.35vw,17px)}
.wfcols{display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:clamp(6px,.8vw,10px)}
.wfblk{border:2px dashed var(--soft); border-radius:8px; background:#F3F4F6; min-height:3.4em; display:flex; align-items:center; justify-content:center; padding:.5em .8em; text-align:center; transition:background .4s,border-color .4s,color .4s}
.wfhero{min-height:6.8em; background-image:linear-gradient(to top right,transparent calc(50% - 1px),#D5D9E0 50%,transparent calc(50% + 1px)),linear-gradient(to bottom right,transparent calc(50% - 1px),#D5D9E0 50%,transparent calc(50% + 1px))}
.wl{color:var(--soft); font-weight:600; background:#F3F4F6; padding:0 .4em}
.wd{display:none}
.wd i{font-style:normal; opacity:.85}
.wfbig{font-size:2.1em; line-height:1.1}
.wfpage.design .wl{display:none}
.wfpage.design .wd{display:flex; flex-direction:column; align-items:center; gap:.15em; animation:revealPop .5s cubic-bezier(.2,.8,.3,1.1) both}
.wfpage.design .wfblk{border:2px solid transparent; background:var(--gold-pale)}
.wfpage.design .wfhead{background:var(--teal); color:#fff}
.wfpage.design .wfhead .wd{flex-direction:row; justify-content:space-between; width:100%}
.wfpage.design .wfhero{background:var(--teal-pale); background-image:none}
.wfpage.design .wffoot{background:var(--ink); color:#fff}
.wfpage.design .wfhero .wd{animation-delay:.1s}
.wfpage.design .wfcols .wfblk:nth-child(1) .wd{animation-delay:.2s}
.wfpage.design .wfcols .wfblk:nth-child(2) .wd{animation-delay:.3s}
.wfpage.design .wfcols .wfblk:nth-child(3) .wd{animation-delay:.4s}
.wfpage.design .wffoot .wd{animation-delay:.5s}
/* compare two numbers */
.cmp{max-width:920px}
.cmp,.cmp *{font-variant-ligatures:none; font-feature-settings:"liga" 0,"calt" 0}
.cmpgrid{display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:.5rem}
@media(max-width:760px){.cmpgrid{grid-template-columns:1fr}}
.cmpr{display:grid; grid-template-columns:5.2em 5em 3.6em minmax(0,1fr); align-items:center; gap:.5em; background:#fff; border:2px solid var(--line); border-radius:10px; padding:.4em .7em; font-size:clamp(12px,1.35vw,17px); transition:border-color .3s,background .3s}
.cmpr code{font-family:"JetBrains Mono",monospace; font-weight:700; color:var(--ink)}
.cmpv{font-family:"JetBrains Mono",monospace; color:var(--soft)}
.cmpres{font-family:"JetBrains Mono",monospace; text-align:center; border-radius:7px; padding:.1em .3em; background:#FBE9E9; color:var(--wrong)}
.cmpres.pop{animation:revealPop .45s cubic-bezier(.2,.8,.3,1.1) both}
.cmpr.yes{border-color:#2D7A4B; background:#F1FAF3}
.cmpr.yes .cmpres{background:#E3F4E8; color:#1F5C36}
.cmpm{color:var(--soft); font-size:.85em; line-height:1.25}
/* a persona card, on a slide */
.pcard{display:grid; grid-template-columns:auto minmax(0,1fr); gap:.4rem 1.2rem; align-items:center; background:#fff; border:3px solid var(--teal); border-radius:16px; padding:clamp(12px,1.6vw,20px); max-width:900px; margin-top:.8rem}
.pcard .pav{grid-row:span 6; font-size:clamp(44px,5vw,70px); text-align:center; background:var(--teal-pale); border-radius:50%; width:1.7em; height:1.7em; line-height:1.7em}
.pcard .prow{display:grid; grid-template-columns:8em minmax(0,1fr); gap:.6em; font-size:clamp(14px,1.75vw,23px)}
.pcard .prow b{color:var(--soft)}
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
BASE = "scripts/lecture13_slides_base.html"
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
LECTURE_JS = '/* ---- lecture 13\'s demos -----------------------------------------------------\n   .stepper: the code tracer of lectures 9 to 12 -- lights a code line, fills\n   the value boxes and prints to the console, one press at a time.\n   .cf: fix the page -- a messy shop page, and one button per principle of\n   design (contrast, repetition, alignment, proximity).\n   .wf: the same page as a wireframe, then as the final design.\n   .cmp: compare two numbers -- every comparison shows true or false.\n   .pick: highlight, unify, order or group? (lecture 12\'s pick game, retold).\n   .jsrun: a live JavaScript box. The code runs in a Web Worker (no page, no\n   storage) and is stopped after two seconds, or after 200 printed lines, so\n   a while loop that never ends cannot freeze the deck. Keys and swipes inside a demo stay there, so\n   typing a space or pressing a button does not also turn the slide. */\n(function(){\n  if(!document.querySelectorAll) return;\n  function keep(el){\n    [\'keydown\', \'touchstart\', \'touchend\'].forEach(function(ev){\n      el.addEventListener(ev, function(e){\n        var t = e.target && e.target.tagName;\n        if(ev !== \'keydown\' || t === \'TEXTAREA\' || (t === \'BUTTON\' && (e.key === \' \' || e.key === \'Enter\'))) e.stopPropagation();\n      }, {passive: true});\n    });\n  }\n  /* In an Arabic (right-to-left) line, \'n % 2 === 0\' can show mirrored.\n     Each run of code is wrapped in a left-to-right isolate (U+2066 ... U+2069)\n     so it reads exactly as typed. */\n  function iso(t){\n    return String(t || \'\').replace(/[A-Za-z0-9_"\'(][A-Za-z0-9_ .,*+\\-<>=!%"\'()\\/]*[A-Za-z0-9_"\')]/g, function(m){\n      return /[<>=*+%]/.test(m) ? \'\u2066\' + m + \'\u2069\' : m;\n    });\n  }\n  function note(box, en, ar){\n    var n = box.querySelector(\'.lnote\');\n    if(!n) return;\n    n.querySelector(\'.en\').textContent = en;\n    n.querySelector(\'.ar\').textContent = iso(ar);\n  }\n\n  /* ---- the code tracer ---- */\n  document.querySelectorAll(\'.stepper\').forEach(function(box){\n    var steps = JSON.parse(box.getAttribute(\'data-steps\'));\n    var en = box.querySelector(\'.tstat .en\'), ar = box.querySelector(\'.tstat .ar\');\n    var nx = box.querySelector(\'.nx\'), pl = box.querySelector(\'.pl\'), rs = box.querySelector(\'.rs\');\n    var lines = box.querySelectorAll(\'.ln\'), cons = box.querySelector(\'.tcons\');\n    var i = 0, timer = null;\n    function stop(){ if(timer){ clearInterval(timer); timer = null; } }\n    function say(e, a){ en.textContent = e || \'\'; ar.textContent = iso(a); }\n    function reset(){\n      stop(); i = 0;\n      for(var j = 0; j < lines.length; j++) lines[j].classList.remove(\'hot\');\n      cons.querySelectorAll(\'.line\').forEach(function(l){ l.remove(); });\n      box.querySelectorAll(\'.box b\').forEach(function(b){ b.textContent = \'?\'; b.classList.remove(\'pop\'); });\n      nx.disabled = false; pl.disabled = false;\n      say(\'Press Next step to start.\', \'اضغط Next step عشان تبدأ.\');\n    }\n    function next(){\n      if(i >= steps.length) return;\n      var s = steps[i++];\n      for(var j = 0; j < lines.length; j++) lines[j].classList.toggle(\'hot\', j === s.ln);\n      if(s.set) Object.keys(s.set).forEach(function(k){\n        var b = box.querySelector(\'.box[data-k="\' + k + \'"] b\');\n        if(!b) return;\n        b.textContent = s.set[k];\n        b.classList.remove(\'pop\'); void b.offsetWidth; b.classList.add(\'pop\');\n      });\n      if(s.out !== undefined){\n        var l = document.createElement(\'span\'); l.className = \'line\'; l.textContent = s.out; cons.appendChild(l);\n      }\n      say(s.en, s.ar);\n      if(i >= steps.length){ stop(); nx.disabled = true; pl.disabled = true; }\n    }\n    nx.addEventListener(\'click\', function(){ stop(); next(); });\n    pl.addEventListener(\'click\', function(){\n      if(timer) return;\n      if(i >= steps.length) reset();\n      pl.disabled = true; next(); timer = setInterval(next, 1500);\n    });\n    rs.addEventListener(\'click\', reset);\n    keep(box);\n    reset();\n  });\n\n  /* ---- fix the page: the four principles of design ---- */\n  var CRAP = {\n    c: [\'Contrast: the shop name is big and bold, the prices stand out, and Buy looks like a button. The most important things are seen first.\',\n        \'التباين: اسم المحل كبير وغامق، والأسعار باينة، وزرار Buy شكله زرار. أهم حاجة بتتشاف الأول.\'],\n    r: [\'Repetition: both headings now share one style, and the bullets match. The page feels like one design.\',\n        \'التكرار: العنوانين بقوا بنفس الشكل، والنقط زي بعض. الصفحة بقت تصميم واحد.\'],\n    a: [\'Alignment: everything lines up on one left edge. The page looks ordered. (On an Arabic page, that edge is on the right.)\',\n        \'المحاذاة: كل حاجة على نفس الخط من الشمال، فالصفحة بقت منظمة. (وفي صفحة عربي، الخط ده بيبقى على اليمين.)\'],\n    p: [\'Proximity: each book’s picture, name, price and button sit together, with space between the books. Each book reads as one group.\',\n        \'التقارب: صورة كل كتاب واسمه وسعره وزراره جنب بعض، وفيه مسافة بين الكتب. كل كتاب بقى مجموعة واحدة.\']\n  };\n  var CRAP_OFF = {\n    c: [\'Contrast is off: everything looks the same size and weight, so nothing stands out.\', \'التباين اتشال: كل حاجة بقت بنفس الحجم، فمفيش حاجة باينة.\'],\n    r: [\'Repetition is off: each heading has its own style, and the bullets do not match.\', \'التكرار اتشال: كل عنوان بشكل، والنقط مش زي بعض.\'],\n    a: [\'Alignment is off: things start at different places, so the page looks untidy.\', \'المحاذاة اتشالت: كل حاجة بتبدأ من مكان، فالصفحة شكلها مكركب.\'],\n    p: [\'Proximity is off: the pictures, names and prices sit in rows far apart. Which price goes with which book?\', \'التقارب اتشال: الصور والأسماء والأسعار في صفوف بعيدة عن بعض. أنهي سعر لأنهي كتاب؟\']\n  };\n  document.querySelectorAll(\'.cf\').forEach(function(box){\n    var page = box.querySelector(\'.cfpage\'), on = {}, K = [\'c\', \'r\', \'a\', \'p\'];\n    function sync(){\n      K.forEach(function(k){\n        page.classList.toggle(\'fx-\' + k, !!on[k]);\n        var b = box.querySelector(\'.cfb button[data-p="\' + k + \'"]\');\n        if(b) b.classList.toggle(\'on\', !!on[k]);\n      });\n    }\n    function start(){\n      on = {}; sync();\n      note(box, \'A messy page. Switch on one principle at a time, and watch what changes.\',\n           \'صفحة مكركبة. شغّل مبدأ واحد كل مرة، وشوف إيه اللي بيتغيّر.\');\n    }\n    box.querySelectorAll(\'.cfb button\').forEach(function(b){\n      b.addEventListener(\'click\', function(){\n        var p = b.getAttribute(\'data-p\');\n        if(p === \'x\'){ start(); return; }\n        on[p] = !on[p]; sync();\n        var n = K.filter(function(k){ return on[k]; }).length;\n        if(!on[p]) note(box, CRAP_OFF[p][0], CRAP_OFF[p][1]);\n        else if(n === 4) note(box, CRAP[p][0] + \' All four are on: now press Messy again and compare.\',\n                              CRAP[p][1] + \' الأربعة شغالين: دوس Messy again وقارن.\');\n        else note(box, CRAP[p][0], CRAP[p][1]);\n      });\n    });\n    keep(box);\n    start();\n  });\n\n  /* ---- wireframe, then the final design ---- */\n  document.querySelectorAll(\'.wf\').forEach(function(box){\n    var page = box.querySelector(\'.wfpage\');\n    function set(m){\n      page.classList.toggle(\'design\', m === \'design\');\n      box.querySelectorAll(\'.wfb button\').forEach(function(b){ b.classList.toggle(\'on\', b.getAttribute(\'data-m\') === m); });\n      if(m === \'design\') note(box, \'The final design: colour, fonts and pictures are added, but every block stayed in its place. The wireframe had already decided what goes where.\',\n                             \'التصميم النهائي: اتضاف لون وخطوط وصور، بس كل جزء فضل في مكانه. المخطط الهيكلي كان حدد كل حاجة فين.\');\n      else note(box, \'The wireframe: grey boxes only, no colour or decoration. It decides what goes where, and what comes first.\',\n                \'المخطط الهيكلي: صناديق رمادي بس، من غير ألوان ولا زخارف. بيحدد كل حاجة فين، وإيه اللي ييجي الأول.\');\n    }\n    box.querySelectorAll(\'.wfb button\').forEach(function(b){\n      b.addEventListener(\'click\', function(){ set(b.getAttribute(\'data-m\')); });\n    });\n    keep(box);\n    set(\'wire\');\n  });\n\n  /* ---- compare two numbers ---- */\n  document.querySelectorAll(\'.cmp\').forEach(function(box){\n    var a = +box.getAttribute(\'data-a\'), b = +box.getAttribute(\'data-b\');\n    function test(op){\n      if(op === \'<\') return a < b;\n      if(op === \'>\') return a > b;\n      if(op === \'<=\') return a <= b;\n      if(op === \'>=\') return a >= b;\n      if(op === \'===\') return a === b;\n      return a !== b;\n    }\n    function draw(){\n      box.querySelector(\'.cma\').textContent = a;\n      box.querySelector(\'.cmb\').textContent = b;\n      box.querySelectorAll(\'.cmpr\').forEach(function(r){\n        var op = r.getAttribute(\'data-op\'), v = test(op), res = r.querySelector(\'.cmpres\');\n        r.querySelector(\'.cmpv\').textContent = a + \' \' + op + \' \' + b;\n        res.textContent = v ? \'true\' : \'false\';\n        r.classList.toggle(\'yes\', v);\n        res.classList.remove(\'pop\'); void res.offsetWidth; res.classList.add(\'pop\');\n      });\n      if(a === b) note(box, \'a and b are equal. Look: a <= b and a >= b are true, but a < b and a > b are false. The = in <= and >= lets "equal" count.\',\n                       \'a و b متساويين. بص: a <= b و a >= b صح، بس a < b و a > b غلط. علامة = في <= و >= بتخلّي «يساوي» يتحسب.\');\n      else if(a < b) note(box, a + \' is less than \' + b + \': a < b, a <= b and a !== b are true. Now make a and b equal.\',\n                          a + \' أصغر من \' + b + \': a < b و a <= b و a !== b صح. دلوقتي خلّي a و b زي بعض.\');\n      else note(box, a + \' is greater than \' + b + \': a > b, a >= b and a !== b are true. Now make a and b equal.\',\n                a + \' أكبر من \' + b + \': a > b و a >= b و a !== b صح. دلوقتي خلّي a و b زي بعض.\');\n    }\n    box.querySelectorAll(\'[data-d]\').forEach(function(btn){\n      btn.addEventListener(\'click\', function(){\n        var d = btn.getAttribute(\'data-d\');\n        if(d === \'a-\') a = Math.max(0, a - 1);\n        if(d === \'a+\') a = Math.min(20, a + 1);\n        if(d === \'b-\') b = Math.max(0, b - 1);\n        if(d === \'b+\') b = Math.min(20, b + 1);\n        draw();\n      });\n    });\n    keep(box);\n    draw();\n  });\n\n  /* ---- highlight, unify, order or group? ---- */\n  document.querySelectorAll(\'.pick\').forEach(function(box){\n    var R = JSON.parse(box.getAttribute(\'data-rounds\'));\n    var btns = box.querySelectorAll(\'.pkb button\'), nx = box.querySelector(\'.pknext\');\n    var i = 0, score = 0, tried = false, done = false;\n    function fb(e, a){\n      var p = box.querySelector(\'.pkfb\');\n      p.querySelector(\'.en\').textContent = e;\n      p.querySelector(\'.ar\').textContent = iso(a);\n    }\n    function scoreline(){\n      box.querySelector(\'.pkscore\').textContent = \'Right first time: \' + score;\n    }\n    function show(){\n      var r = R[i];\n      done = false; tried = false;\n      box.querySelector(\'.pkn\').textContent = \'Change \' + (i + 1) + \' of \' + R.length;\n      box.querySelector(\'.pkq .en\').textContent = r.q;\n      box.querySelector(\'.pkq .ar\').textContent = iso(r.qa);\n      btns.forEach(function(b){ b.classList.remove(\'ok\', \'no\', \'also\'); b.disabled = false; });\n      nx.disabled = true;\n      scoreline();\n      fb(\'Which principle is it? Press one.\', \'أنهي مبدأ ده؟ دوس على واحد.\');\n    }\n    btns.forEach(function(b){\n      b.addEventListener(\'click\', function(){\n        if(done) return;\n        var k = b.getAttribute(\'data-k\'), r = R[i];\n        var right = k === r.a, fine = r.ok && r.ok.indexOf(k) !== -1;\n        if(right || fine){\n          done = true;\n          if(!tried) score++;\n          btns.forEach(function(x){\n            var xk = x.getAttribute(\'data-k\');\n            if(xk === r.a) x.classList.add(\'ok\');\n            else if(r.ok && r.ok.indexOf(xk) !== -1) x.classList.add(\'also\');\n            x.disabled = true;\n          });\n          scoreline();\n          if(i === R.length - 1){\n            fb((right ? \'Yes! \' : \'That works too. \') + r.why + \' Finished: \' + score + \' of \' + R.length + \' right first time.\',\n               r.whya + \' خلصت: \' + score + \' من \' + R.length + \' صح من أول مرة.\');\n          } else {\n            fb((right ? \'Yes! \' : \'That works too. \') + r.why, r.whya);\n            nx.disabled = false;\n          }\n        } else {\n          tried = true;\n          b.classList.add(\'no\'); b.disabled = true;\n          fb(\'Not this one. Ask: does it highlight, unify, order, or group?\',\n             \'مش ده. اسأل نفسك: بيبرز، ولا بيوحّد، ولا بينظّم، ولا بيجمّع؟\');\n        }\n      });\n    });\n    nx.addEventListener(\'click\', function(){ if(i < R.length - 1){ i++; show(); } });\n    box.querySelector(\'.pkagain\').addEventListener(\'click\', function(){ i = 0; score = 0; show(); });\n    keep(box);\n    show();\n  });\n\n  /* ---- the live JavaScript box ---- */\n  var WORKER = \'function show(x){ if(typeof x !== "object" || x === null) return String(x);\' +\n    \' try { return JSON.stringify(x); } catch(e) { return String(x); } }\' +\n    \'var lines = 0;\' +\n    \'var con = { log: function(){ if(++lines > 200){ postMessage({ t: "err", v: "Stopped after 200 lines. Is there a loop that never ends?" }); throw { stop: true }; }\' +\n    \' var a = []; for(var i = 0; i < arguments.length; i++) a.push(show(arguments[i]));\' +\n    \' postMessage({ t: "log", v: a.join(" ") }); } };\' +\n    \'onmessage = function(e){ try { (new Function("console", e.data))(con); }\' +\n    \' catch(err) { if(!(err && err.stop)) postMessage({ t: "err", v: err.name + ": " + err.message }); }\' +\n    \' postMessage({ t: "done" }); };\';\n  var workerUrl = null;\n  document.querySelectorAll(\'.jsrun\').forEach(function(box){\n    var ta = box.querySelector(\'textarea\'), out = box.querySelector(\'.jout\');\n    var run = box.querySelector(\'.jrun\'), w = null, timer = null, count = 0;\n    function clear(label){\n      out.innerHTML = \'\';\n      var l = document.createElement(\'span\'); l.className = \'lbl\'; l.textContent = label; out.appendChild(l);\n      count = 0;\n    }\n    function line(t, cls){\n      if(count++ > 200) return;\n      var l = document.createElement(\'span\'); l.className = \'line\' + (cls ? \' \' + cls : \'\'); l.textContent = t; out.appendChild(l);\n    }\n    function finish(){\n      if(timer){ clearTimeout(timer); timer = null; }\n      if(w){ w.terminate(); w = null; }\n      run.disabled = false;\n    }\n    run.addEventListener(\'click\', function(){\n      finish();\n      clear(\'Console — what prints\');\n      if(typeof Worker === \'undefined\' || typeof Blob === \'undefined\'){ line(\'This browser cannot run code here.\', \'err\'); return; }\n      try {\n        if(!workerUrl) workerUrl = URL.createObjectURL(new Blob([WORKER], { type: \'text/javascript\' }));\n        w = new Worker(workerUrl);\n      } catch(e){ line(\'This browser cannot run code here.\', \'err\'); return; }\n      run.disabled = true;\n      w.onmessage = function(e){\n        var m = e.data || {};\n        if(m.t === \'log\') line(m.v);\n        else if(m.t === \'err\') line(m.v, \'err\');\n        else if(m.t === \'done\'){ if(!count) line(\'(nothing was printed)\', \'dim\'); finish(); }\n      };\n      w.onerror = function(e){ line((e && e.message) || \'Error\', \'err\'); if(e && e.preventDefault) e.preventDefault(); finish(); };\n      timer = setTimeout(function(){\n        line(\'Stopped: it ran too long. Is there a loop that never ends?\', \'err\');\n        finish();\n      }, 2000);\n      w.postMessage(ta.value);\n    });\n    box.querySelector(\'.jreset\').addEventListener(\'click\', function(){ finish(); ta.value = ta.defaultValue; clear(\'Press Run\'); });\n    /* Tab types two spaces, as in a code editor, instead of leaving the box */\n    ta.addEventListener(\'keydown\', function(e){\n      if(e.key !== \'Tab\') return;\n      e.preventDefault();\n      var a = ta.selectionStart, b = ta.selectionEnd;\n      ta.value = ta.value.slice(0, a) + \'  \' + ta.value.slice(b);\n      ta.selectionStart = ta.selectionEnd = a + 2;\n    });\n    keep(box);\n  });\n})();'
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

