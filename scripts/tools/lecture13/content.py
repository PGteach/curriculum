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
