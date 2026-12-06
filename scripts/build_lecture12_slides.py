# -*- coding: utf-8 -*-
"""Build Lecture 12's deck.

    python scripts/build_lecture12_slides.py

Reads the shell (head, CSS, LECTURE CONFIG, script) from
scripts/lecture12_slides_base.html and writes lecture12/slides/index.html with
the slide body below, the lightbox, the exam-code gate and the side drawings
added. Always starts from the base, never from the published deck.

Lesson 4-1, Types and Characteristics of Media, the English textbook pp.
75-80, opens Unit 4 (Web and Media Design). Where the Arabic textbook and the
ministry's assessment book go further, the deck follows them: TV is
"usually" one-way; radio can be heard while moving or doing other tasks,
depending on coverage; a website is reached wherever there is a suitable
network, some web apps can be installed, most (not all) of its functions
need a network, and users usually have to open it unless the service sends
notifications; the choice of medium also depends on the resources you have.

A longer lecture: three Qureo chapters follow the lesson -- 37 Switch
Statements, 38 Modulo and 39, the comprehension check on 37-38. Their own
lesson text is locked on the platform; the deck teaches switch (case, break,
default, and what happens without break) and the % operator (the remainder,
even and odd, every third one, the last digit) in the JavaScript the class
already knows from Qureo: let, arrays, for ... of, if ... else, ===.

Everything but the content is lecture 5's builder, unchanged -- this file was
derived from it. The Arabic follows the Arabic textbook's lesson 4-1 point by
point, said in Egyptian Arabic. The demos (the media explorer, pick the
medium, share the candies, the code tracers and the live JavaScript box) are
this lecture's own; their script is tools/lecture12/script.js, added to the
page's own script.
"""
import io, re
from pathlib import Path

ROOT = Path(__file__).resolve()
DST = "lecture12/slides/index.html"


# --------------------------------------------------------------------------
# diagrams -- inline SVG, coloured from the page's CSS variables so they follow
# LECTURE_ACCENT. Labels only, never the sentence that explains them; no label
# under 14 units. Fills are #fff, never var(--white): the booklet template
# does not define --white. The booklet reads these out of this file.
# --------------------------------------------------------------------------

MEDIA = '''
<svg viewBox="0 0 900 250" role="img" aria-label="Five media side by side: TV, radio, newspaper, website and SNS, each with the information it conveys and whether it is one-way or two-way">
  <g font-size="15" text-anchor="middle">
    <rect x="8" y="10" width="168" height="215" rx="14" fill="#fff" stroke="var(--line)" stroke-width="3"/>
    <text x="92" y="62" font-size="38">&#128250;</text>
    <text x="92" y="98" font-size="20" font-weight="700" fill="var(--ink)">TV</text>
    <text x="92" y="130" fill="var(--soft)">video + audio</text>
    <text x="92" y="186" font-weight="700" fill="var(--gold)">one-way</text>
    <rect x="188" y="10" width="168" height="215" rx="14" fill="#fff" stroke="var(--line)" stroke-width="3"/>
    <text x="272" y="62" font-size="38">&#128251;</text>
    <text x="272" y="98" font-size="20" font-weight="700" fill="var(--ink)">Radio</text>
    <text x="272" y="130" fill="var(--soft)">audio only</text>
    <text x="272" y="186" font-weight="700" fill="var(--gold)">one-way</text>
    <rect x="368" y="10" width="168" height="215" rx="14" fill="#fff" stroke="var(--line)" stroke-width="3"/>
    <text x="452" y="62" font-size="38">&#128240;</text>
    <text x="452" y="98" font-size="20" font-weight="700" fill="var(--ink)">Newspaper</text>
    <text x="452" y="130" fill="var(--soft)">text + images</text>
    <text x="452" y="186" font-weight="700" fill="var(--gold)">one-way</text>
    <rect x="548" y="10" width="168" height="215" rx="14" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="632" y="62" font-size="38">&#127760;</text>
    <text x="632" y="98" font-size="20" font-weight="700" fill="var(--ink)">Website</text>
    <text x="632" y="130" fill="var(--soft)">text + images +</text>
    <text x="632" y="150" fill="var(--soft)">video + audio</text>
    <text x="632" y="186" font-weight="700" fill="var(--teal)">one-way, and</text>
    <text x="632" y="206" font-weight="700" fill="var(--teal)">two-way by forms</text>
    <rect x="728" y="10" width="168" height="215" rx="14" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="812" y="62" font-size="38">&#128172;</text>
    <text x="812" y="98" font-size="20" font-weight="700" fill="var(--ink)">SNS</text>
    <text x="812" y="130" fill="var(--soft)">text + images +</text>
    <text x="812" y="150" fill="var(--soft)">video + audio</text>
    <text x="812" y="186" font-weight="700" fill="var(--teal)">two-way</text>
    <text x="450" y="246" font-weight="600" fill="var(--ink)">traditional media on the left, digital media on the right</text>
  </g>
</svg>'''

DIRECTION = '''
<svg viewBox="0 0 900 240" role="img" aria-label="One-way: a sender sends to many receivers and nothing comes back. Two-way: users can respond and share, so messages go both ways">
  <defs>
    <marker id="dirA" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="var(--gold)"/></marker>
    <marker id="dirB" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="var(--teal)"/></marker>
  </defs>
  <g font-size="15" text-anchor="middle">
    <rect x="10" y="10" width="420" height="220" rx="16" fill="#fff" stroke="var(--line)" stroke-width="2"/>
    <text x="220" y="40" font-size="20" font-weight="700" fill="var(--ink)">One-way</text>
    <text x="80" y="128" font-size="44">&#128250;</text>
    <text x="80" y="160" font-weight="600" fill="var(--soft)">sender</text>
    <path class="go" d="M125,115 L300,70" stroke="var(--gold)" stroke-width="3" fill="none" marker-end="url(#dirA)"/>
    <path class="go" d="M125,120 L300,120" stroke="var(--gold)" stroke-width="3" fill="none" marker-end="url(#dirA)"/>
    <path class="go" d="M125,125 L300,170" stroke="var(--gold)" stroke-width="3" fill="none" marker-end="url(#dirA)"/>
    <text x="340" y="80" font-size="30">&#128578;</text>
    <text x="340" y="130" font-size="30">&#128578;</text>
    <text x="340" y="180" font-size="30">&#128578;</text>
    <text x="220" y="215" font-weight="600" fill="var(--gold)">from sender to receiver only</text>
    <rect x="470" y="10" width="420" height="220" rx="16" fill="#fff" stroke="var(--teal)" stroke-width="2"/>
    <text x="680" y="40" font-size="20" font-weight="700" fill="var(--ink)">Two-way</text>
    <text x="540" y="128" font-size="44">&#128172;</text>
    <text x="540" y="160" font-weight="600" fill="var(--soft)">sender</text>
    <path class="go" d="M585,100 L760,70" stroke="var(--teal)" stroke-width="3" fill="none" marker-start="url(#dirB)" marker-end="url(#dirB)"/>
    <path class="go" d="M585,120 L760,120" stroke="var(--teal)" stroke-width="3" fill="none" marker-start="url(#dirB)" marker-end="url(#dirB)"/>
    <path class="go" d="M585,140 L760,170" stroke="var(--teal)" stroke-width="3" fill="none" marker-start="url(#dirB)" marker-end="url(#dirB)"/>
    <text x="800" y="80" font-size="30">&#128578;</text>
    <text x="800" y="130" font-size="30">&#128578;</text>
    <text x="800" y="180" font-size="30">&#128578;</text>
    <text x="680" y="215" font-weight="600" fill="var(--teal)">users can respond and share</text>
  </g>
</svg>'''

COMBINE = '''
<svg viewBox="0 0 900 230" role="img" aria-label="Combining media: a TV advert directs viewers to a website, and the website encourages them to spread the news on SNS">
  <defs>
    <marker id="cmbA" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--ink)"/></marker>
  </defs>
  <g font-size="15" text-anchor="middle">
    <rect x="10" y="30" width="230" height="150" rx="16" fill="#fff" stroke="var(--gold)" stroke-width="3"/>
    <text x="125" y="88" font-size="40">&#128250;</text>
    <text x="125" y="124" font-size="20" font-weight="700" fill="var(--ink)">TV advert</text>
    <text x="125" y="154" font-weight="600" fill="var(--gold)">wide reach</text>
    <rect x="335" y="30" width="230" height="150" rx="16" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="450" y="88" font-size="40">&#127760;</text>
    <text x="450" y="124" font-size="20" font-weight="700" fill="var(--ink)">Website</text>
    <text x="450" y="154" font-weight="600" fill="var(--teal)">full detail</text>
    <rect x="660" y="30" width="230" height="150" rx="16" fill="#fff" stroke="var(--ink)" stroke-width="3"/>
    <text x="775" y="88" font-size="40">&#128172;</text>
    <text x="775" y="124" font-size="20" font-weight="700" fill="var(--ink)">SNS</text>
    <text x="775" y="154" font-weight="600" fill="var(--ink)">word of mouth</text>
    <path class="go" d="M245,105 L328,105" stroke="var(--ink)" stroke-width="3" fill="none" marker-end="url(#cmbA)"/>
    <path class="go" d="M570,105 L653,105" stroke="var(--ink)" stroke-width="3" fill="none" marker-end="url(#cmbA)"/>
    <text x="287" y="210" font-weight="600" fill="var(--soft)">directs viewers to</text>
    <text x="612" y="210" font-weight="600" fill="var(--soft)">encourages sharing on</text>
  </g>
</svg>'''

SWITCHD = '''
<svg viewBox="0 0 900 270" role="img" aria-label="A switch statement compares one value with each case in turn and runs the block of the case that matches; if none matches, it runs default">
  <defs>
    <marker id="swA" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--soft)"/></marker>
    <marker id="swB" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--teal)"/></marker>
  </defs>
  <g font-size="16" text-anchor="middle">
    <rect x="330" y="8" width="240" height="52" rx="12" fill="var(--teal)"/>
    <text x="450" y="41" font-family="JetBrains Mono,monospace" font-weight="700" fill="#fff">switch (light)</text>
    <text x="450" y="84" fill="var(--soft)">light is "yellow"</text>
    <path d="M400,95 L130,150" stroke="var(--soft)" stroke-width="2.5" fill="none" stroke-dasharray="6 6" marker-end="url(#swA)"/>
    <path class="go" d="M440,95 L350,150" stroke="var(--teal)" stroke-width="4" fill="none" marker-end="url(#swB)"/>
    <path d="M460,95 L560,150" stroke="var(--soft)" stroke-width="2.5" fill="none" stroke-dasharray="6 6" marker-end="url(#swA)"/>
    <path d="M500,95 L770,150" stroke="var(--soft)" stroke-width="2.5" fill="none" stroke-dasharray="6 6" marker-end="url(#swA)"/>
    <rect x="30" y="155" width="200" height="50" rx="10" fill="#fff" stroke="var(--line)" stroke-width="2"/>
    <text x="130" y="186" font-family="JetBrains Mono,monospace" fill="var(--soft)">case "red"</text>
    <rect x="245" y="155" width="210" height="50" rx="10" fill="var(--gold-pale)" stroke="var(--gold)" stroke-width="3"/>
    <text x="350" y="186" font-family="JetBrains Mono,monospace" font-weight="700" fill="var(--ink)">case "yellow"</text>
    <rect x="470" y="155" width="200" height="50" rx="10" fill="#fff" stroke="var(--line)" stroke-width="2"/>
    <text x="570" y="186" font-family="JetBrains Mono,monospace" fill="var(--soft)">case "green"</text>
    <rect x="685" y="155" width="185" height="50" rx="10" fill="#fff" stroke="var(--line)" stroke-width="2"/>
    <text x="777" y="186" font-family="JetBrains Mono,monospace" fill="var(--soft)">default</text>
    <text x="350" y="236" font-weight="700" fill="var(--ink)">this block runs, then break</text>
    <text x="777" y="236" fill="var(--soft)">when nothing matches</text>
    <text x="130" y="236" fill="var(--soft)">skipped</text>
    <text x="570" y="236" fill="var(--soft)">skipped</text>
  </g>
</svg>'''

CANDY = '''
<svg viewBox="0 0 900 240" role="img" aria-label="17 candies shared among 5 children: three full rounds of 5, and 2 candies left over, so 17 % 5 is 2">
  <g font-size="16">
    <circle cx="80" cy="40" r="19" fill="var(--teal)"/>
    <circle cx="138" cy="40" r="19" fill="var(--teal)"/>
    <circle cx="196" cy="40" r="19" fill="var(--teal)"/>
    <circle cx="254" cy="40" r="19" fill="var(--teal)"/>
    <circle cx="312" cy="40" r="19" fill="var(--teal)"/>
    <circle cx="80" cy="92" r="19" fill="var(--teal)"/>
    <circle cx="138" cy="92" r="19" fill="var(--teal)"/>
    <circle cx="196" cy="92" r="19" fill="var(--teal)"/>
    <circle cx="254" cy="92" r="19" fill="var(--teal)"/>
    <circle cx="312" cy="92" r="19" fill="var(--teal)"/>
    <circle cx="80" cy="144" r="19" fill="var(--teal)"/>
    <circle cx="138" cy="144" r="19" fill="var(--teal)"/>
    <circle cx="196" cy="144" r="19" fill="var(--teal)"/>
    <circle cx="254" cy="144" r="19" fill="var(--teal)"/>
    <circle cx="312" cy="144" r="19" fill="var(--teal)"/>
    <circle cx="80" cy="196" r="19" fill="var(--gold)"/>
    <circle cx="138" cy="196" r="19" fill="var(--gold)"/>
    <text x="350" y="46" fill="var(--soft)">round 1: one each</text>
    <text x="350" y="98" fill="var(--soft)">round 2: one each</text>
    <text x="350" y="150" fill="var(--soft)">round 3: one each</text>
    <text x="170" y="202" font-weight="700" fill="var(--gold)">left over: 2</text>
    <rect x="560" y="40" width="320" height="160" rx="16" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="720" y="84" text-anchor="middle" fill="var(--soft)">17 candies, 5 children</text>
    <text x="720" y="122" text-anchor="middle" font-weight="700" fill="var(--ink)">3 each, 2 left over</text>
    <text x="720" y="170" text-anchor="middle" font-size="28" font-family="JetBrains Mono,monospace" font-weight="700" fill="var(--teal)">17 % 5 = 2</text>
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


def v_library():
    return ('<aside class="rise viz"><div class="shopv">'
            '<div class="sv sv1"><span>&#127968;</span><b>A family with no home Internet</b><i>how do we reach them?</i></div>'
            '<div class="sv sv2"><span>&#127890;</span><b>A student</b><i>where do they look?</i></div>'
            '<div class="sv sv3"><span>&#128218;</span><b>The librarian</b><i>what can they manage?</i></div>'
            '</div>'
            + vcap("Start from the hardest audience to reach.",
                   "ابدأ بالجمهور اللي أصعب توصله.")
            + '</aside>')


def v_hospital():
    tiles = [("&#128226;", "Many people, fast", "wide reach"), ("&#128172;", "Questions back", "two-way"),
             ("&#128100;", "One patient", "direct"), ("&#128203;", "All the details", "full detail")]
    out = "".join('<div class="tile" style="animation-delay:%.2fs"><span>%s</span><b>%s</b><i>%s</i></div>'
                  % (.3 + .3 * k, ico, t, i) for k, (ico, t, i) in enumerate(tiles))
    return ('<aside class="rise viz"><div class="tiles">' + out + '</div>'
            + vcap("One goal, one medium &#8212; then combine.",
                   "لكل هدف وسيلة، وبعدين اجمعهم.")
            + '</aside>')


# heading text (unique to one slide) -> its drawing
VIZ = {
    "Before you read on": v_timer,
    "A library&#8217;s new reading program": v_library,
    "A hospital&#8217;s new opening hours": v_hospital,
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
            e = _re.sub(r'\b(let|const|switch|case|break|default|if|else|for|of|function|return)\b',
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

MEDIA_DATA = [
    {"k": "tv", "ico": "&#128250;", "name": "TV", "has": ["video", "audio"], "dir": "one",
     "net": False,
     "en": "Reaches many people at the same time. Appeals to sight and hearing. One-way: from the sender to the receiver.",
     "ar": "بيوصل لناس كتير في نفس الوقت، بالصورة والصوت. وعادةً اتجاه واحد: من المرسل للمستقبل."},
    {"k": "radio", "ico": "&#128251;", "name": "Radio", "has": ["audio"], "dir": "one",
     "net": False,
     "en": "Appeals only to hearing. Can be received almost anywhere, even while you do other things. One-way.",
     "ar": "صوت بس. ممكن تسمعه وانت ماشي أو بتعمل حاجة تانية، حسب التغطية. اتجاه واحد."},
    {"k": "paper", "ico": "&#128240;", "name": "Newspaper", "has": ["text", "images"], "dir": "one",
     "net": False,
     "en": "Remains physically, as a printed medium. Can be read without an Internet connection. One-way.",
     "ar": "بتفضل موجودة على الورق، وتتقري من غير إنترنت. اتجاه واحد."},
    {"k": "web", "ico": "&#127760;", "name": "Website", "has": ["text", "images", "video", "audio"], "dir": "both",
     "net": True,
     "en": "Diverse information can be combined. Can be updated at any time. Basically one-way, but two-way through forms and comments.",
     "ar": "بيجمع نص وصور وفيديو وصوت، ويتحدّث في أي وقت. اتجاه واحد أساسًا، لكن ممكن اتجاهين بالنماذج والتعليقات."},
    {"k": "sns", "ico": "&#128172;", "name": "SNS", "has": ["text", "images", "video", "audio"], "dir": "two",
     "net": True,
     "en": "Spreads information fastest of all. Users can post and share. Two-way.",
     "ar": "بتنشر المعلومة أسرع من الكل، والمستخدمين بينشروا ويشاركوا. اتجاهين."},
]


def mx():
    """The media explorer: press a medium, see what it carries, which way
    the message goes, and whether it needs the Internet."""
    btns = "".join('<button type="button" data-k="%s"><span>%s</span>%s</button>' % (m["k"], m["ico"], m["name"])
                   for m in MEDIA_DATA)
    chips = "".join('<span class="mxc" data-c="%s">%s</span>' % (c, c.capitalize())
                    for c in ("text", "images", "video", "audio"))
    return ('<div class="rise mx" data-media="%s">'
            '<div class="lbtns mxb">%s</div>'
            '<div class="mxp">'
            '<div class="mxhead"><span class="mxico"></span><b class="mxname"></b></div>'
            '<div class="mxrow"><span class="mxl">Carries</span><span class="mxchips">%s</span></div>'
            '<div class="mxrow"><span class="mxl">Direction</span>'
            '<span class="mxdir"><span class="mxs">sender</span><span class="mxarrow"><i></i></span><span class="mxs">receivers</span></span>'
            '<b class="mxdt"></b></div>'
            '<div class="mxrow"><span class="mxl">Internet</span><b class="mxnet"></b></div>'
            '</div>'
            '<p class="lnote"><span class="en"></span><span class="ar"></span></p></div>'
            % (_steps_attr([dict(m, ico=_html.unescape(m["ico"])) for m in MEDIA_DATA]), btns, chips))


PICK_MEDIA = [("tv", "&#128250;", "TV"), ("radio", "&#128251;", "Radio"), ("paper", "&#128240;", "Newspaper"),
              ("web", "&#127760;", "Website"), ("sns", "&#128172;", "SNS"), ("mail", "&#128231;", "Email / message")]

PICK_ROUNDS = [
    {"q": "The school wants parents to read the full exam timetable, at any time they like.",
     "qa": "المدرسة عايزة أولياء الأمور يقروا جدول الامتحانات كامل، في أي وقت.",
     "a": "web", "why": "A website has no limit on how much it shows, and it can be viewed at any time.",
     "whya": "الموقع مفيهوش حد لكمية المعلومات، ويتشاف في أي وقت."},
    {"q": "A juice company wants millions of people to see its new advert tonight, with video.",
     "qa": "شركة عصير عايزة ملايين الناس يشوفوا إعلانها الجديد النهارده بالليل، بالفيديو.",
     "a": "tv", "ok": ["sns"], "why": "TV reaches many people at once, with video and sound. (SNS ads can reach many too.)",
     "whya": "التلفزيون بيوصل لناس كتير في نفس الوقت بالصورة والصوت. (وإعلانات السوشيال كمان.)"},
    {"q": "A café wants its customers to share its new offer with their friends.",
     "qa": "كافيه عايز الزباين يشاركوا العرض الجديد مع صحابهم.",
     "a": "sns", "why": "On SNS, users share and spread information themselves: word of mouth.",
     "whya": "على السوشيال، الناس بتشارك وتنشر بنفسها: التناقل الشفهي."},
    {"q": "Send each parent their own child's grades &#8212; and nobody else's.",
     "qa": "ابعت لكل ولي أمر درجات ابنه هو بس.",
     "a": "mail", "why": "Email or a direct message is delivered to one person at a time.",
     "whya": "الإيميل أو الرسالة المباشرة بتوصل لكل شخص لوحده."},
    {"q": "A farmer driving his tractor wants the weather news.",
     "qa": "فلاح سايق الجرار وعايز يعرف أخبار الطقس.",
     "a": "radio", "why": "Radio is sound only, so you can listen while doing other tasks.",
     "whya": "الراديو صوت بس، فتقدر تسمعه وانت بتعمل حاجة تانية."},
    {"q": "Grandpa has no Internet and likes to read the news over breakfast.",
     "qa": "جدّك معندوش إنترنت وبيحب يقرا الأخبار على الفطار.",
     "a": "paper", "why": "A newspaper is printed: it can be read without any Internet connection.",
     "whya": "الجرنال مطبوع: بيتقري من غير أي إنترنت."},
    {"q": "A phone maker wants the full specifications and the user guide online, at any time.",
     "qa": "شركة موبايلات عايزة المواصفات كاملة ودليل الاستخدام متاحين في أي وقت.",
     "a": "web", "why": "Detailed information that people look up when they need it: a website.",
     "whya": "معلومات تفصيلية الناس بتدور عليها وقت ما تحتاجها: موقع."},
    {"q": "Remind the 30 students in your class that the trip is tomorrow.",
     "qa": "فكّر الـ 30 طالب اللي في فصلك إن الرحلة بكرة.",
     "a": "mail", "ok": ["sns"], "why": "A direct message reaches exactly the people who need it. (A class group on SNS works too.)",
     "whya": "الرسالة المباشرة بتوصل للناس اللي محتاجينها بالظبط. (وجروب الفصل كمان ينفع.)"},
]


def pick():
    """Pick the medium: a situation, six media; the right one turns green
    and says why. Scores the first try of each round."""
    btns = "".join('<button type="button" data-k="%s"><span>%s</span>%s</button>' % (k, ico, n)
                   for k, ico, n in PICK_MEDIA)
    return ('<div class="rise pick" data-rounds="%s">'
            '<div class="pkhead"><span class="pkn"></span><span class="pkscore"></span></div>'
            '<div class="pkq"><b class="en"></b><span class="ar"></span></div>'
            '<div class="lbtns pkb">%s</div>'
            '<p class="lnote pkfb"><span class="en"></span><span class="ar"></span></p>'
            '<div class="tbtns"><button type="button" class="pknext" disabled>Next situation &#9654;</button>'
            '<button type="button" class="alt pkagain">&#8634; Start again</button></div></div>'
            % (_steps_attr([dict(r, q=_html.unescape(r["q"])) for r in PICK_ROUNDS]), btns))


def candy(total=17, kids=5):
    """Share candies between children: full rounds in teal, what is left
    over in gold -- the remainder, total % kids."""
    return ('<div class="rise candy" data-total="%d" data-kids="%d">'
            '<div class="cdctl">'
            '<div class="cdset"><span>Candies</span><button type="button" class="alt" data-d="t-">&#8722;</button><b class="cdt"></b><button type="button" class="alt" data-d="t+">+</button></div>'
            '<div class="cdset"><span>Children</span><button type="button" class="alt" data-d="k-">&#8722;</button><b class="cdk"></b><button type="button" class="alt" data-d="k+">+</button></div>'
            '</div>'
            '<div class="cdgrid"></div>'
            '<div class="cdsum"><span class="cdeach"></span><span class="cdmod"></span></div>'
            '<p class="lnote"><span class="en"></span><span class="ar"></span></p></div>'
            % (total, kids))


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

# 1 title
A(s("dark",
    '<div class="rise eyebrow" id="lectureBadge">Programming &amp; Artificial Intelligence</div>',
    h2("Which medium fits the message?", "font-size:clamp(34px,6vw,86px);max-width:18ch"),
    sub("TV, radio, a newspaper, a website, social media &#8212; each one is good at something different. Today: how to choose. And on the platform: two new tools, <b>switch</b> and <b>%</b>.",
        "max-width:58ch;margin-top:1rem"),
    ar("التلفزيون والراديو والجرنال والموقع والسوشيال ميديا — كل واحد شاطر في حاجة مختلفة. النهارده: إزاي نختار. وعلى المنصة: أداتين جداد، switch و %.")))

# 2 recap -- lesson 3-3 and Qureo 34-36
A(s("",
    eyebrow("Before we start &#183; Lesson 3-3 and Qureo 34-36"),
    h2("Last time: what a web page is made of", "max-width:30ch"),
    '<table class="rise">'
    '<tr><th>Word</th><th>Meaning</th></tr>'
    '<tr><td><b>HTML / CSS / JavaScript</b></td><td>structure / appearance / behavior</td></tr>'
    '<tr><td><b>Semantic HTML</b></td><td>tags that say what a part is: header, nav, main, footer</td></tr>'
    '<tr><td><b>Responsive design</b></td><td>one page that fits every screen</td></tr>'
    '<tr><td><b>div, span, input, button</b></td><td>a box, a range in a line, a text box, something to press</td></tr>'
    '</table>',
    sub("We know how a website is <b>built</b>. Today, a step back: is a website even the right way to send the message?", "max-width:60ch;margin-top:.9rem"),
    ar("المرة اللي فاتت: HTML للبنية و CSS للشكل و JavaScript للسلوك. النهارده خطوة لورا: هو الموقع أصلًا الطريقة الصح نوصّل بيها الرسالة؟")))

# 3 Unit 4 begins
A(s("",
    eyebrow("Unit 4 &#183; Web and Media Design"),
    h2("A new unit begins", "max-width:24ch"),
    '<div class="rise timeline">'
    '<div class="tl"><h3>4-1 &#183; Types and characteristics of media</h3><p>Today: TV, radio, newspaper, website, SNS &#8212; and how to choose</p></div>'
    '<div class="tl"><h3>4-2 &#183; Information design and user experience</h3><p>Planning a website for the people who use it</p></div>'
    '<div class="tl"><h3>4-3 &#183; Methods for evaluating websites</h3><p>How do we know a website works well?</p></div>'
    '<div class="tl"><h3>4-4 &#183; The iterative improvement process</h3><p>Make it, test it, make it better, again</p></div>'
    '</div>',
    ar("الوحدة الرابعة: تصميم الويب والوسائط. أربع دروس: 4-1 أنواع الوسائط وخصائصها (النهارده)، 4-2 تصميم المعلومات وتجربة المستخدم، 4-3 طرق تقييم المواقع، 4-4 التحسين المتكرر.")))

# 4 hook -- the book's opening paragraph
A(s("",
    eyebrow("Why a website at all?"),
    h2("Every medium is good at something", "max-width:22ch"),
    sub("<b>TV</b> reaches millions at once &#8212; but only one way. <b>Radio</b> can be heard almost anywhere &#8212; but it is sound only. A <b>newspaper</b> lasts on paper, with no Internet. A <b>website</b> mixes text, images and video, can be updated at any time, and can even answer you through forms. And <b>SNS</b> (social networking services) spreads news the fastest of all.",
        "max-width:60ch;margin-top:1rem"),
    '<div class="rise" style="margin-top:1rem;padding:clamp(12px,1.5vw,22px);background:var(--gold-pale);border-radius:12px;max-width:62ch">'
    '<p style="font-size:clamp(14px,1.6vw,21px)"><b>Hands up:</b> the school wants every parent to know that tomorrow is a holiday. TV, radio, newspaper, website, or a WhatsApp message? Remember your answer.</p></div>',
    ar("قبل ما نبني موقع، نسأل: ليه موقع أصلًا؟ التلفزيون بيوصل لملايين في نفس الوقت بس في اتجاه واحد. الراديو بيتسمع في أي حتة تقريبًا بس صوت بس. الجرنال بيفضل على الورق من غير إنترنت. الموقع بيجمع نص وصور وفيديو ويتحدّث في أي وقت. والسوشيال بتنشر الخبر أسرع من الكل.")))

# 5 guiding question
A(s("dark",
    eyebrow("Today&#8217;s question"),
    h2("What are the strengths and constraints of different media, and how do you choose the right one for a purpose and audience?",
       "max-width:30ch"),
    ar("السؤال الرئيسي: إيه نقاط القوة والقيود في الوسائط المختلفة، وإزاي تختار الوسيلة المناسبة لغرض وجمهور معيّنين؟")))

# 6 the map
A(s("",
    eyebrow("Today&#8217;s map &#183; a long one"),
    h2("Three parts from the book, three on the platform", "max-width:26ch"),
    '<div class="rise kit">'
    '<div class="card"><div class="ico">&#128250;</div><div class="role">Part 1</div><h3>Compare the media</h3><p>What each one carries, and which way</p></div>'
    '<div class="card"><div class="ico">&#127760;</div><div class="role">Part 2</div><h3>Websites</h3><p>Strengths and constraints</p></div>'
    '<div class="card"><div class="ico">&#127919;</div><div class="role">Part 3</div><h3>Choose by purpose</h3><p>And combine media</p></div>'
    '<div class="card"><div class="ico">&#128678;</div><div class="role">Qureo 37</div><h3>switch</h3><p>One value, many choices</p></div>'
    '<div class="card"><div class="ico">&#127852;</div><div class="role">Qureo 38</div><h3>Modulo %</h3><p>What is left over</p></div>'
    '<div class="card"><div class="ico">&#128295;</div><div class="role">Qureo 39</div><h3>Review</h3><p>A class duty rota</p></div>'
    '</div>',
    ar("خريطة المحاضرة: 1 نقارن الوسائط. 2 نقاط قوة وقيود المواقع. 3 نختار الوسيلة حسب الغرض ونجمع بينهم. وعلى المنصة: الفصل 37 switch، والفصل 38 باقي القسمة %، والفصل 39 مراجعة.")))

# 7 explore
A(s("",
    eyebrow("Explore &#183; in pairs"),
    h2("Before you read on", "max-width:20ch"),
    sub("Think about yesterday. With your partner:", "max-width:56ch;margin-top:1rem"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>list every <b>medium</b> that brought you news or information &#8212; TV, radio, a page, an app, a poster&#8230;</li>'
    '<li>which one could you <b>answer back</b> to?</li>'
    '<li>which one reached you <b>without you looking for it</b>?</li>'
    '</ul>',
    sub("Keep your list. Part 1 sorts it.", "margin-top:.8rem;color:var(--soft)"),
    ar("فكّر في امبارح: إيه كل الوسائل اللي وصّلتلك أخبار أو معلومات؟ أنهي واحدة قدرت ترد عليها؟ وأنهي واحدة وصلتلك من غير ما تدوّر عليها؟")))

# ---------------- part 1: comparing media ----------------

A(s("",
    eyebrow("Part 1 &#183; Comparison of the characteristics of different media"),
    h2("Five media, side by side"),
    fig(MEDIA),
    sub("Each medium for conveying information has different characteristics. When planning a website, it is important to understand how it differs from the others.",
        "max-width:60ch;margin-top:.3rem"),
    ar("لكل وسيلة لنقل المعلومات خصائص مختلفة. وعند التخطيط لموقع، مهم نفهم هو بيختلف إزاي عن الوسائط التانية.")))

A(s("",
    eyebrow("1 &#183; Explore them"),
    h2("Press a medium"),
    mx(),
    ar("دوس على كل وسيلة: شوف بتنقل إيه (نص، صور، فيديو، صوت)، والرسالة ماشية في اتجاه واحد ولا اتجاهين، ومحتاجة إنترنت ولا لأ.")))

A(s("",
    eyebrow("1 &#183; The book&#8217;s table"),
    h2("What each medium carries, and how"),
    '<table class="rise">'
    '<tr><th>Medium</th><th>Information conveyed</th><th>Characteristics</th></tr>'
    '<tr><td><b>TV</b></td><td>Video + audio</td><td>Reaches many people simultaneously. Appeals to sight and hearing. One-way, from sender to receiver.</td></tr>'
    '<tr><td><b>Radio</b></td><td>Audio</td><td>Appeals only to hearing. Can be received almost anywhere and alongside other tasks. One-way.</td></tr>'
    '<tr><td><b>Newspaper</b></td><td>Text + images</td><td>Remains physically as a printed medium. Can be read without an Internet connection. One-way.</td></tr>'
    '<tr><td><b>Website</b></td><td>Text + images + video + audio</td><td>Diverse information can be combined. Can be updated at any time. Basically one-way, but two-way through forms, comments, etc.</td></tr>'
    '<tr><td><b>SNS</b></td><td>Text + images + video + audio</td><td>Highly effective at spreading information rapidly. Users can post and share. Two-way.</td></tr>'
    '</table>',
    ar("الكتاب العربي بيقول: التلفزيون «عادةً» اتجاه واحد، والراديو بيتسمع وانت ماشي أو بتعمل حاجة تانية «حسب التغطية ووسيلة الاستقبال». الجدول ده بيتسأل فيه كتير في الامتحان.")))

A(s("",
    eyebrow("1 &#183; Key terms"),
    h2("One-way or two-way?"),
    fig(DIRECTION),
    '<table class="rise">'
    '<tr><th>Term</th><th>Meaning</th><th>Examples</th></tr>'
    '<tr><td><b>one-way</b></td><td>from sender to receiver only</td><td>TV, radio, newspaper</td></tr>'
    '<tr><td><b>two-way</b></td><td>users can respond and share</td><td>SNS; a website, through forms and comments</td></tr>'
    '</table>',
    ar("اتجاه واحد: من المرسِل للمستقبِل بس، ومحدش يقدر يرد. اتجاهين: المستخدمين يقدروا يردّوا ويشاركوا.")))

A(s("",
    eyebrow("1 &#183; Your turn"),
    h2("Which medium is it?"),
    '<table class="rise">'
    '<tr><th>Clue</th><th>Medium</th></tr>'
    '<tr><td>a &#183; Appeals only to hearing; you can listen while doing other tasks</td><td class="reveal"><span>Radio</span></td></tr>'
    '<tr><td>b &#183; Remains on paper; read it with no Internet</td><td class="reveal"><span>Newspaper</span></td></tr>'
    '<tr><td>c &#183; Video and sound to many people at the same time</td><td class="reveal"><span>TV</span></td></tr>'
    '<tr><td>d &#183; Users post and share; news spreads fastest</td><td class="reveal"><span>SNS</span></td></tr>'
    '<tr><td>e &#183; Mixes text, images and video; updated at any time</td><td class="reveal"><span>Website</span></td></tr>'
    '<tr><td>f &#183; Sight and hearing together, but nobody can answer back</td><td class="reveal"><span>TV</span></td></tr>'
    '</table>',
    ar("من الوصف، أنهي وسيلة؟ صوت بس ← راديو. ورق من غير إنترنت ← جرنال. فيديو لناس كتير في نفس الوقت ← تلفزيون. نشر ومشاركة ← سوشيال. نص وصور وفيديو ويتحدّث ← موقع.")))

A(s("",
    eyebrow("1 &#183; Pause &amp; think"),
    h2("Most people, or a reply?", "max-width:22ch"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="reveal rv tf-t">Which medium would you choose to reach the <b>most people at once</b>? <span class="ans">&#8212; <b>TV</b> (or SNS ads): wide reach, many people at the same time.</span></li>'
    '<li class="reveal rv tf-t">Which would you choose to let people <b>respond to you</b>? <span class="ans">&#8212; <b>SNS</b>, or a <b>website</b> with a form or comments: they are two-way.</span></li>'
    '<li class="reveal rv tf-t">Is a website one-way or two-way? <span class="ans">&#8212; <b>basically one-way</b>, but <b>two-way is possible</b> through forms and comments.</span></li>'
    '<li class="reveal rv tf-t">Radio, TV and newspapers are all one-way. <span class="ans">&#8212; <b>true</b>.</span></li>'
    '</ul>',
    ar("وقّف وفكّر: لو عايز توصل لأكبر عدد في نفس الوقت ← تلفزيون. لو عايز الناس ترد عليك ← سوشيال أو موقع فيه نموذج وتعليقات.")))

# ---------------- part 2: strengths and constraints of websites ----------------

A(s("",
    eyebrow("Part 2 &#183; Strengths and constraints of websites"),
    h2("Five strengths of a website"),
    '<div class="rise kit">'
    '<div class="card"><div class="ico">&#127912;</div><div class="role">1</div><h3>Diverse</h3><p>Text, images and video, combined</p></div>'
    '<div class="card"><div class="ico">&#128260;</div><div class="role">2</div><h3>Updatable</h3><p>Change it at any time</p></div>'
    '<div class="card"><div class="ico">&#127757;</div><div class="role">3</div><h3>Global</h3><p>Reached from almost anywhere</p></div>'
    '<div class="card"><div class="ico">&#128172;</div><div class="role">4</div><h3>Two-way</h3><p>Forms and comments</p></div>'
    '<div class="card"><div class="ico">&#129517;</div><div class="role">5</div><h3>Just a browser</h3><p>No app to install</p></div>'
    '</div>',
    sub("The Arabic book adds: it is reached from anywhere <b>with a suitable network connection</b>, and some web apps can also be <b>installed</b>.",
        "max-width:60ch;margin-top:.8rem;color:var(--soft)"),
    ar("نقاط قوة الموقع: 1 بيجمع نص وصور وفيديو. 2 يتحدّث في أي وقت. 3 يتوصل له من أي مكان فيه اتصال مناسب بالشبكة. 4 تفاعل في اتجاهين بالنماذج والتعليقات. 5 يشتغل من المتصفح، وبعض تطبيقات الويب ممكن كمان تتثبّت.")))

A(s("",
    eyebrow("2 &#183; Constraints"),
    h2("Three constraints of a website"),
    '<table class="rise">'
    '<tr><th>Constraint</th><th>What it means</th></tr>'
    '<tr><td><b>1 &#183; Needs the Internet</b></td><td>Normally requires an Internet connection (unless the page is cached).</td></tr>'
    '<tr><td><b>2 &#183; Users must come to it</b></td><td>Information does not reach users unless they actively access it.</td></tr>'
    '<tr><td><b>3 &#183; Speed differs</b></td><td>Display and loading speed may differ depending on the user&#8217;s device and network.</td></tr>'
    '</table>',
    sub("The Arabic book is careful: <b>most</b> functions need a network, but some sites can offer <b>limited</b> content offline; and users usually have to open the site <b>unless</b> the service sends notifications or uses other channels.",
        "max-width:60ch;margin-top:.8rem;color:var(--soft)"),
    ar("قيود الموقع: 1 معظم وظايفه محتاجة اتصال بالشبكة، وبعض المواقع ممكن تقدّم محتوى محدود من غير اتصال. 2 غالبًا المستخدم لازم يفتح الموقع بنفسه، إلا لو فيه إشعارات. 3 السرعة بتختلف حسب الجهاز والشبكة.")))

A(s("",
    eyebrow("2 &#183; Your turn"),
    h2("Strength or constraint?"),
    '<table class="rise">'
    '<tr><th>About a website</th><th>Strength or constraint?</th></tr>'
    '<tr><td>The prices can be changed in a minute</td><td class="reveal"><span>Strength &#8212; updatable</span></td></tr>'
    '<tr><td>Nobody sees the new offer unless they open the site</td><td class="reveal"><span>Constraint &#8212; users must come to it</span></td></tr>'
    '<tr><td>A video and a map sit next to the text</td><td class="reveal"><span>Strength &#8212; diverse information</span></td></tr>'
    '<tr><td>On an old phone with a weak signal, it loads slowly</td><td class="reveal"><span>Constraint &#8212; speed differs</span></td></tr>'
    '<tr><td>Customers can send a question through a form</td><td class="reveal"><span>Strength &#8212; two-way</span></td></tr>'
    '<tr><td>In a village with no network, it cannot be opened</td><td class="reveal"><span>Constraint &#8212; needs the Internet</span></td></tr>'
    '</table>',
    ar("لكل جملة: دي نقطة قوة ولا قيد؟ فكّر الأول وبعدين دوس.")))

A(s("",
    eyebrow("2 &#183; Worked example"),
    h2("True or false?"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="reveal rv tf-t">A &#183; A website can present diverse information such as text, images, and video in combination. <span class="ans">&#8212; <b>true</b>: a strength of websites.</span></li>'
    '<li class="reveal rv">B &#183; TV is a medium that allows two-way interaction with users. <span class="ans">&#8212; <b>false</b>: TV is one-way, from sender to receiver.</span></li>'
    '<li class="reveal rv tf-t">C &#183; SNS is a medium highly effective at spreading information rapidly. <span class="ans">&#8212; <b>true</b>.</span></li>'
    '<li class="reveal rv">D &#183; A website normally can be viewed even without an Internet connection. <span class="ans">&#8212; <b>false</b>: a website normally requires an Internet connection.</span></li>'
    '</ul>',
    sub("Tap each one to check.", "margin-top:.7rem;color:var(--soft)"),
    ar("المثال المحلول: أ صح — دي نقطة قوة للموقع. ب غلط — التلفزيون اتجاه واحد. جـ صح. د غلط — الموقع محتاج إنترنت.")))

A(s("",
    eyebrow("Exam warning"),
    h2("Which one is NOT right?", "max-width:24ch"),
    sub("Choose the one that is <b>NOT</b> an appropriate characteristic of websites:", "max-width:58ch;margin-top:.6rem"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>A &#183; Information can be updated at any time.</li>'
    '<li class="reveal rv tf-t">B &#183; Information automatically reaches users without them actively accessing it. <span class="ans">&#8212; <b>this one</b>: users must come to the site; that is a constraint.</span></li>'
    '<li>C &#183; Text, images, and video can be combined and presented.</li>'
    '<li>D &#183; Two-way interaction is possible through forms and comments.</li>'
    '</ul>',
    sub("Other traps: radio does <b>not</b> carry video; a newspaper does <b>not</b> spread news fastest (SNS does); and no medium is best for everything.",
        "max-width:60ch;margin-top:.8rem;color:var(--soft)"),
    ar("خلّي بالك: المعلومات مش بتوصل للمستخدم لوحدها — هو اللي لازم يفتح الموقع. والراديو مفيهوش فيديو، والجرنال مش أسرع وسيلة نشر (السوشيال هي الأسرع).")))

# ---------------- part 3: choosing media according to purpose ----------------

A(s("",
    eyebrow("Part 3 &#183; Choosing media according to purpose"),
    h2("Match the medium to the purpose and the audience", "max-width:28ch"),
    '<table class="rise">'
    '<tr><th>Purpose</th><th>Examples of suitable media</th><th>Reason</th></tr>'
    '<tr><td><b>Inform many people at once</b></td><td>TV, SNS ads</td><td>Wide reach</td></tr>'
    '<tr><td><b>Provide detailed information</b></td><td>Website</td><td>No limit on how much it holds; viewed at any time</td></tr>'
    '<tr><td><b>Deliver directly to specific people</b></td><td>Email, direct messages</td><td>Delivered one person at a time</td></tr>'
    '<tr><td><b>Spread by word of mouth</b></td><td>SNS</td><td>Users share and spread it themselves</td></tr>'
    '</table>',
    sub("The Arabic book adds a third thing to weigh: the <b>resources</b> you have &#8212; time, money, people.", "max-width:60ch;margin-top:.8rem;color:var(--soft)"),
    ar("اختار الوسيلة حسب الغرض والجمهور (والموارد المتاحة). عدد كبير في نفس الوقت ← تلفزيون أو إعلانات سوشيال. تفاصيل ← موقع. أشخاص محددين ← إيميل ورسائل مباشرة. تناقل ← سوشيال.")))

A(s("",
    eyebrow("3 &#183; Play"),
    h2("Pick the medium"),
    pick(),
    ar("اقرا الموقف، واختار الوسيلة الأنسب. لو اخترت غلط، فكّر: انتشار واسع، ولا تفاصيل، ولا تناقل، ولا شخص واحد؟")))

A(s("",
    eyebrow("3 &#183; In practice"),
    h2("Media are often combined"),
    fig(COMBINE),
    sub("e.g., a TV commercial directs viewers to a website, and the website encourages them to spread the information through SNS. Each medium does what it does best.",
        "max-width:60ch;margin-top:.3rem"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="reveal rv tf-t">Why not use only the TV advert? <span class="ans">&#8212; it reaches many people, but it is short and one-way: no room for <b>details</b> and no way to <b>share</b>.</span></li>'
    '</ul>',
    ar("في الواقع، غالبًا بيستخدموا كذا وسيلة مع بعض: إعلان التلفزيون بيوجّه الناس للموقع، والموقع بيشجّعهم ينشروا على السوشيال.")))

A(s("",
    eyebrow("3 &#183; Worked example"),
    h2("Match each purpose with a medium"),
    '<table class="rise">'
    '<tr><th>Purpose</th><th>Medium</th></tr>'
    '<tr><td>a &#183; Make detailed information viewable at any time</td><td class="reveal"><span>B &#183; Website</span></td></tr>'
    '<tr><td>b &#183; Have users spread information by word of mouth</td><td class="reveal"><span>C &#183; SNS</span></td></tr>'
    '<tr><td>c &#183; Inform many people at once with video</td><td class="reveal"><span>A &#183; TV</span></td></tr>'
    '</table>',
    sub("Choices: <b>A</b> TV &#183; <b>B</b> Website &#183; <b>C</b> SNS.", "max-width:58ch;margin-top:.8rem;color:var(--soft)"),
    ar("المثال المحلول: تفاصيل في أي وقت ← موقع. تناقل ← سوشيال. عدد كبير بالفيديو ← تلفزيون.")))

A(s("",
    eyebrow("3 &#183; Your turn"),
    h2("A new product: which medium?"),
    '<table class="rise">'
    '<tr><th>Situation</th><th>Medium</th></tr>'
    '<tr><td>a &#183; Make the detailed specifications and usage of a new product available at any time</td><td class="reveal"><span>B &#183; Website</span></td></tr>'
    '<tr><td>b &#183; Have users spread information about it by word of mouth</td><td class="reveal"><span>C &#183; SNS</span></td></tr>'
    '<tr><td>c &#183; Deliver video of it to many people at once</td><td class="reveal"><span>A &#183; TV</span></td></tr>'
    '<tr><td>d &#183; Send campaign information directly to existing customers</td><td class="reveal"><span>D &#183; Email</span></td></tr>'
    '</table>',
    sub("Choices: <b>A</b> TV &#183; <b>B</b> Website &#183; <b>C</b> SNS &#183; <b>D</b> Email. Ask first: wide reach, full detail, spreading, or a direct message?", "max-width:60ch;margin-top:.8rem;color:var(--soft)"),
    ar("لكل موقف اسأل الأول: الهدف انتشار واسع، ولا تفاصيل كاملة، ولا نشر، ولا رسالة مباشرة؟")))

A(s("",
    eyebrow("Exam-style question &#183; 6 marks"),
    h2("Why use three media, not one?", "max-width:24ch"),
    '<div class="rise vs">'
    '<div class="pane a"><h3>Explain&#8230;</h3><ul>'
    '<li>why an organization might use a <b>website</b>, <b>TV</b> and <b>SNS</b> together, rather than only one, to promote a new service</li>'
    '<li>refer to: reach, depth, and spreading by word of mouth</li>'
    '</ul></div>'
    '<div class="pane b"><h3>A plan for your answer</h3><ul>'
    '<li>TV: <b>reach</b> &#8212; many people at once, with video</li>'
    '<li>Website: <b>depth</b> &#8212; all the details, at any time</li>'
    '<li>SNS: <b>word of mouth</b> &#8212; users share it themselves</li>'
    '<li>Together: each does what it does best</li>'
    '</ul></div>'
    '</div>',
    ar("سؤال على نمط الامتحان: اشرح ليه مؤسسة ممكن تستخدم موقع وتلفزيون وسوشيال مع بعض بدل وسيلة واحدة، عشان تروّج لخدمة جديدة. راجع: الانتشار، والعمق، والتناقل.")))

A(s("",
    eyebrow("Think as an engineer &#183; investigate &amp; decide"),
    h2("A library&#8217;s new reading program", "max-width:26ch"),
    sub("A public library in your city wants to tell people about a new free reading program. You advise on the media.",
        "max-width:58ch;margin-top:.6rem"),
    '<ul class="rise check" style="margin-top:.8rem">'
    '<li><b>1 &#183; Collect data.</b> Ask ten classmates or family members where they actually notice local announcements: a printed poster, Facebook, WhatsApp, or local radio? Make a table; find the most common.</li>'
    '<li><b>2 &#183; Analyze the audience.</b> A family with no home Internet, a student, the librarian: one benefit and one drawback of a website as the main channel, for each.</li>'
    '<li><b>3 &#183; Decide.</b> One medium only, or combine media by purpose? Recommend a plan, with two reasons. In pairs, agree on the best single medium for families who may not be online.</li>'
    '</ul>',
    ar("فكّر كمهندس: مكتبة عامة عايزة تعلن عن برنامج قراءة مجاني. 1 اجمع بيانات من 10 أشخاص. 2 حلّل الجمهور. 3 قرّر: وسيلة واحدة ولا تجمع بين الوسائط؟ وابدأ بالجمهور الأصعب توصله.")))

A(s("",
    eyebrow("In a new context"),
    h2("A hospital&#8217;s new opening hours", "max-width:26ch"),
    sub("A hospital wants to tell patients about new opening hours, and let them ask questions.", "max-width:56ch;margin-top:.7rem"),
    '<table class="rise">'
    '<tr><th>Need</th><th>One medium</th><th>Why it fits</th></tr>'
    '<tr><td>Reach many people quickly</td><td class="reveal"><span>SNS (or TV, local radio)</span></td><td class="reveal"><span>wide reach, fast</span></td></tr>'
    '<tr><td>Let patients ask questions</td><td class="reveal"><span>a website form, or SNS</span></td><td class="reveal"><span>two-way</span></td></tr>'
    '</table>',
    ar("طبّق: مستشفى عايز يبلّغ المرضى بالمواعيد الجديدة ويخليهم يسألوا. وسيلة للوصول لناس كتير بسرعة، ووسيلة فيها تفاعل في اتجاهين، وليه كل واحدة مناسبة.")))

A(s("",
    eyebrow("Reflect &amp; challenge"),
    h2("Your turn to think", "max-width:24ch"),
    '<ul class="rise check" style="margin-top:.8rem">'
    '<li><b>Reflect:</b> which medium do you personally trust most for important news, and why?</li>'
    '<li><b>Challenge:</b> plan the media mix for a school event on a budget that rules out TV. Then name one audience your mix might still miss, and why.</li>'
    '</ul>',
    sub("Stuck? Without TV: posters and a class message for the school, a page with the details, SNS to share. Who still misses it? Maybe grandparents with no phone.",
        "max-width:60ch;margin-top:.9rem;color:var(--soft)"),
    ar("فكّر: أنهي وسيلة بتثق فيها أكتر في الأخبار المهمة وليه؟ وتحدّي: خطّط لإعلان عن حفلة في المدرسة من غير تلفزيون، وقول مين ممكن ما يوصلوش الخبر.")))

A(s("",
    eyebrow("Key takeaway &middot; lesson 4-1"),
    h2("Purpose first, then the medium", "max-width:24ch"),
    '<p class="rise sub" style="max-width:60ch;margin-bottom:.6rem"><b>Hands up again:</b> tomorrow is a holiday &#8212; which medium now? (A direct message reaches exactly the parents who need it; a post on the school page adds the details.)</p>'
    '<div class="rise statement">No medium is best for everything &#8212; <em>match the medium to the purpose and audience</em>, and <em>combine media</em> so each does what it does best.</div>',
    ar("افتكر: مفيش وسيلة هي الأحسن في كل حاجة — اختار حسب الغرض والجمهور، واجمع بين الوسائط بحيث كل واحدة تعمل اللي هي شاطرة فيه.")))

# ---------------- part 4: Qureo 37, switch statements ----------------

A(s("dark",
    '<div class="rise part">4</div>',
    h2("On the platform: switch statements"),
    sub("Qureo chapter 37: when one value can be many things, switch picks the right block. You will trace it, then type it yourself.", "max-width:56ch"),
    ar("الجزء الرابع على المنصة: الفصل 37 — switch. لما قيمة واحدة ممكن تبقى حاجات كتير، switch بيختار الجزء الصح. هنتتبّعه خطوة خطوة، وبعدين تكتبه بنفسك.")))

A(s("",
    eyebrow("4 &#183; The problem"),
    h2("So many else ifs", "max-width:24ch"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(11px,1.3vw,17px)">' + hl('let light = "yellow";\n\nif (light === "red") {\n  console.log("Stop");\n} else if (light === "yellow") {\n  console.log("Get ready");\n} else if (light === "green") {\n  console.log("Go");\n} else {\n  console.log("Broken light!");\n}') + '</div>'
    + '</div><div>'
    '<ul class="check" style="margin-top:.4rem">'
    '<li>It works &#8212; you know it from Qureo&#8217;s conditions chapters.</li>'
    '<li>But <span class="codeline">light ===</span> is written again and again.</li>'
    '<li>Every line asks the <b>same question</b> about the <b>same value</b>: &#8220;is light this?&#8221;</li>'
    '<li class="reveal rv tf-t">What does this code print? <span class="ans">&#8212; <b>Get ready</b>.</span></li>'
    '</ul></div></div>',
    ar("الكود ده شغّال، بس بنكتب <span class='mono' dir='ltr'>light ===</span> تاني وتالت. كل سطر بيسأل نفس السؤال عن نفس القيمة. فيه طريقة أنضف: switch.")))

A(s("",
    eyebrow("4 &#183; switch"),
    h2("One value, many cases"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(11px,1.25vw,16px)">' + hl('let light = "yellow";\n\nswitch (light) {\n  case "red":\n    console.log("Stop");\n    break;\n  case "yellow":\n    console.log("Get ready");\n    break;\n  case "green":\n    console.log("Go");\n    break;\n  default:\n    console.log("Broken light!");\n}') + '</div>'
    + '</div><div>'
    '<table><tr><th>Word</th><th>It means</th></tr>'
    '<tr><td><b class="mono">switch (light)</b></td><td>the value to look at</td></tr>'
    '<tr><td><b class="mono">case "red":</b></td><td>one possible value; if it matches, the lines under it run</td></tr>'
    '<tr><td><b class="mono">break;</b></td><td>stop here and leave the switch</td></tr>'
    '<tr><td><b class="mono">default:</b></td><td>runs when no case matches</td></tr>'
    '</table></div></div>',
    ar("switch بياخد قيمة واحدة، ويقارنها بكل case. اللي يطابق، السطور اللي تحته تشتغل لحد break. ولو مفيش ولا case طابقت، default هي اللي تشتغل.")))

A(s("",
    eyebrow("4 &#183; How switch chooses"),
    h2("Like a sorting machine"),
    fig(SWITCHD),
    sub("switch compares the value with each case, from the top. The first case that matches runs; <b>break</b> ends the switch; <b>default</b> catches everything else.",
        "max-width:60ch;margin-top:.3rem"),
    ar("زي ماكينة فرز: القيمة بتنزل وتتقارن بكل case من فوق لتحت. أول واحدة تطابق هي اللي تشتغل، و break بيخرّجنا، و default لأي حاجة تانية.")))

A(s("",
    eyebrow("4 &#183; Step by step"),
    h2("Trace the switch"),
    tracer('let light = "yellow";\nswitch (light) {\n  case "red":\n    console.log("Stop");\n    break;\n  case "yellow":\n    console.log("Get ready");\n    break;\n  case "green":\n    console.log("Go");\n    break;\n  default:\n    console.log("Broken light!");\n}',
           ["light"],
           [{"ln": 0, "set": {"light": '"yellow"'}, "en": 'light is set to "yellow".', "ar": 'المتغير light بقى فيه "yellow".'},
            {"ln": 1, "en": 'switch looks at the value of light: "yellow". It checks the cases from the top.', "ar": 'switch بيبص على قيمة light، وبيقارن بالـ case من فوق لتحت.'},
            {"ln": 2, "en": 'Is "yellow" the same as "red"? No: this case is skipped.', "ar": 'هل "yellow" هي "red"؟ لأ: نعدّي الـ case دي.'},
            {"ln": 5, "en": 'Is "yellow" the same as "yellow"? Yes, a match! The lines under it run.', "ar": 'هل "yellow" هي "yellow"؟ أيوه! السطور اللي تحتها هتشتغل.'},
            {"ln": 6, "out": "Get ready", "en": "console.log prints Get ready.", "ar": "console.log بيطبع Get ready."},
            {"ln": 7, "en": "break: leave the switch now. The other cases are not even checked.", "ar": "break: اخرج من الـ switch دلوقتي. الباقي مش هيتشاف أصلًا."},
            {"ln": 13, "en": "Done. One line was printed.", "ar": "خلصنا. اتطبع سطر واحد بس."}]),
    ar("دوس Next step وتابع: السطر المنوّر هو اللي بيشتغل دلوقتي.")))

A(s("",
    eyebrow("4 &#183; default"),
    h2("When nothing matches"),
    codebox('let light = "blue";\n\nswitch (light) {\n  case "red":\n    console.log("Stop");\n    break;\n  case "green":\n    console.log("Go");\n    break;\n  default:\n    console.log("Broken light!");\n}', "font-size:clamp(11px,1.3vw,17px)"),
    '<ul class="rise check" style="margin-top:.4rem">'
    '<li class="reveal rv tf-t">What does it print? <span class="ans">&#8212; <b>Broken light!</b>: "blue" matches no case, so default runs.</span></li>'
    '<li class="reveal rv tf-t">Is <span class="codeline">default</span> like <span class="codeline">else</span>? <span class="ans">&#8212; <b>yes</b>: it is what happens when nothing else matched.</span></li>'
    '</ul>',
    ar("لو القيمة مطابقتش ولا case، default هي اللي تشتغل — زي else بالظبط.")))

A(s("",
    eyebrow("4 &#183; Watch out"),
    h2("Forgot the break?"),
    tracer('let button = 1;\nswitch (button) {\n  case 1:\n    console.log("Juice");\n  case 2:\n    console.log("Water");\n    break;\n  default:\n    console.log("No such button");\n}',
           ["button"],
           [{"ln": 0, "set": {"button": "1"}, "en": "A drinks machine: button 1 is pressed.", "ar": "ماكينة مشروبات: اتداس على زرار 1."},
            {"ln": 1, "en": "switch looks at button: 1.", "ar": "switch بيبص على قيمة button: 1."},
            {"ln": 2, "en": "case 1 matches!", "ar": "case 1 طابقت!"},
            {"ln": 3, "out": "Juice", "en": "It prints Juice.", "ar": "بيطبع Juice."},
            {"ln": 4, "en": "No break above! So it does not stop: it carries on into the next lines, without checking case 2.", "ar": "مفيش break فوق! فمش هيقف: هيكمّل في السطور اللي بعدها من غير ما يبص على case 2."},
            {"ln": 5, "out": "Water", "en": "Water is printed too. A mistake: you pressed 1 and got two drinks.", "ar": "واتطبع Water كمان. غلطة: دوست 1 وخدت مشروبين."},
            {"ln": 6, "en": "Only now does break stop it.", "ar": "دلوقتي بس break وقّفه."},
            {"ln": 9, "en": "The lesson: end every case with break.", "ar": "الدرس: اقفل كل case بـ break."}]),
    ar("خلّي بالك: لو نسيت break، الكود بيكمّل في الـ case اللي بعدها. عشان كده كل case بتخلص بـ break.")))

A(s("",
    eyebrow("4 &#183; Which to use?"),
    h2("if &#8230; else if, or switch?"),
    '<div class="rise vs">'
    '<div class="pane a"><h3>switch</h3><ul>'
    '<li>one value, compared with <b>exact</b> values</li>'
    '<li>e.g. a colour, a menu button, a day number</li>'
    '<li>neat when there are many choices</li>'
    '</ul></div>'
    '<div class="pane b"><h3>if &#8230; else if</h3><ul>'
    '<li>any condition: <span class="codeline">score &gt;= 50</span>, <span class="codeline">age &lt; 12</span></li>'
    '<li>ranges and more than one value</li>'
    '<li>you already know it</li>'
    '</ul></div>'
    '</div>',
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="reveal rv tf-t">A grade from a score (90 and above: A&#8230;) &#8212; switch or if? <span class="ans">&#8212; <b>if &#8230; else if</b>: it is a range, not an exact value.</span></li>'
    '<li class="reveal rv tf-t">A menu with buttons 1, 2, 3, 4 &#8212; switch or if? <span class="ans">&#8212; <b>switch</b> fits well: one value, exact choices.</span></li>'
    '</ul>',
    ar("switch: قيمة واحدة بتتقارن بقيم محددة بالظبط. if: أي شرط، زي <span class='mono' dir='ltr'>score &gt;= 50</span>. الدرجة من المجموع ← if. قايمة زراير 1 و 2 و 3 ← switch.")))

A(s("",
    eyebrow("4 &#183; Try it"),
    h2("A drinks machine"),
    jsrun('let button = 2;\n\nswitch (button) {\n  case 1:\n    console.log("Juice");\n    break;\n  case 2:\n    console.log("Water");\n    break;\n  default:\n    console.log("No such button");\n}', 12),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Press Run. Then change <span class="codeline">button</span> to 1, then to 7.</li>'
    '<li>Add <span class="codeline">case 3:</span> that prints <span class="codeline">"Tea"</span> &#8212; with its break.</li>'
    '<li>Delete one <span class="codeline">break;</span> and run it again. What happens?</li>'
    '</ul>',
    ar("دوس Run. غيّر قيمة button لـ 1 وبعدين 7. زوّد case 3 بتطبع Tea ومعاها break. وبعدين امسح break واحدة وشوف إيه اللي بيحصل.")))

A(s("",
    eyebrow("4 &#183; Your turn"),
    h2("Predict, then check"),
    codebox('let day = 6;\n\nswitch (day) {\n  case 5:\n    console.log("Friday: no school");\n    break;\n  case 6:\n    console.log("Saturday: Arabic");\n    break;\n  default:\n    console.log("A normal day");\n}', "font-size:clamp(11px,1.25vw,16px)"),
    '<ul class="rise check" style="margin-top:.4rem">'
    '<li class="reveal rv tf-t">What prints? <span class="ans">&#8212; <b>Saturday: Arabic</b>.</span></li>'
    '<li class="reveal rv tf-t">And if <span class="codeline">day = 2</span>? <span class="ans">&#8212; <b>A normal day</b>: default.</span></li>'
    '<li class="reveal rv tf-t">And if the first <span class="codeline">break;</span> is deleted and <span class="codeline">day = 5</span>? <span class="ans">&#8212; two lines: <b>Friday: no school</b>, then <b>Saturday: Arabic</b>.</span></li>'
    '</ul>',
    ar("توقّع الأول، وبعدين دوس وشوف.")))

# ---------------- part 5: Qureo 38, modulo ----------------

A(s("dark",
    '<div class="rise part">5</div>',
    h2("On the platform: modulo, %"),
    sub("Qureo chapter 38: the % operator gives what is left over after dividing. It finds even and odd numbers, every third one, and more.", "max-width:56ch"),
    ar("الجزء الخامس على المنصة: الفصل 38 — باقي القسمة %. العلامة % بتدّيك اللي فاضل بعد القسمة. وبيها نعرف الزوجي والفردي، وكل تالت واحد، وحاجات تانية.")))

A(s("",
    eyebrow("5 &#183; Share the candies"),
    h2("What is left over?"),
    candy(17, 5),
    ar("وزّع الحلويات على العيال بالعدل: كل لفّة كل طفل ياخد واحدة. اللي يفضل في الآخر (الدهبي) هو باقي القسمة. غيّر الأرقام بـ − و + وشوف.")))

A(s("",
    eyebrow("5 &#183; The % operator"),
    h2("% gives the remainder"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(12px,1.4vw,18px)">' + hl('console.log(17 % 5);\nconsole.log(10 % 3);\nconsole.log(8 % 2);\nconsole.log(7 % 2);\nconsole.log(3 % 5);') + '</div>'
    + '</div><div>'
    '<table><tr><th>Code</th><th>Prints</th></tr>'
    '<tr><td class="mono">17 % 5</td><td class="reveal"><span>2 &#8212; 5 goes 3 times (15), 2 left</span></td></tr>'
    '<tr><td class="mono">10 % 3</td><td class="reveal"><span>1 &#8212; 3 goes 3 times (9), 1 left</span></td></tr>'
    '<tr><td class="mono">8 % 2</td><td class="reveal"><span>0 &#8212; nothing left</span></td></tr>'
    '<tr><td class="mono">7 % 2</td><td class="reveal"><span>1</span></td></tr>'
    '<tr><td class="mono">3 % 5</td><td class="reveal"><span>3 &#8212; 5 does not fit, all 3 left</span></td></tr>'
    '</table></div></div>',
    sub("% is <b>not</b> percent here. In JavaScript, <span class=\"codeline\">a % b</span> means: divide a by b, and give me the remainder.", "max-width:60ch;margin-top:.7rem"),
    ar("العلامة % هنا مش نسبة مئوية. <span class='mono' dir='ltr'>a % b</span> معناها: اقسم a على b، وادّيني الباقي. مثال: <span class='mono' dir='ltr'>17 % 5 = 2</span>.")))

A(s("",
    eyebrow("5 &#183; Even or odd?"),
    h2("n % 2 tells you"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(12px,1.4vw,18px)">' + hl('let n = 7;\n\nif (n % 2 === 0) {\n  console.log(n + " is even");\n} else {\n  console.log(n + " is odd");\n}') + '</div>'
    + '</div><div>'
    '<table><tr><th><span class="mono">n % 2</span></th><th>So n is&#8230;</th></tr>'
    '<tr><td class="mono">0</td><td><b>even</b>: shares into 2 with nothing left &#8212; 2, 4, 6, 8&#8230;</td></tr>'
    '<tr><td class="mono">1</td><td><b>odd</b>: one is left over &#8212; 1, 3, 5, 7&#8230;</td></tr></table>'
    '<ul class="check" style="margin-top:.6rem">'
    '<li class="reveal rv tf-t">What does the code print? <span class="ans">&#8212; <b>7 is odd</b>: 7 % 2 is 1.</span></li>'
    '</ul></div></div>',
    ar("لو <span class='mono' dir='ltr'>n % 2 === 0</span> يبقى الرقم زوجي (بيتقسم على 2 من غير باقي). لو الباقي 1 يبقى فردي.")))

A(s("",
    eyebrow("5 &#183; Step by step"),
    h2("Even or odd, for a whole list"),
    tracer('let numbers = [4, 7, 10, 13];\nfor (let n of numbers) {\n  if (n % 2 === 0) {\n    console.log(n + " is even");\n  } else {\n    console.log(n + " is odd");\n  }\n}',
           ["n", "n % 2"],
           [{"ln": 0, "en": "A list of four numbers.", "ar": "قايمة فيها أربع أرقام."},
            {"ln": 1, "set": {"n": "4"}, "en": "The loop takes the first number: n is 4.", "ar": "اللوب بياخد أول رقم: n = 4."},
            {"ln": 2, "set": {"n % 2": "0"}, "en": "4 % 2 is 0: nothing left over. 0 === 0 is true.", "ar": "4 % 2 = 0: مفيش باقي. والشرط صح."},
            {"ln": 3, "out": "4 is even", "en": "It prints 4 is even.", "ar": "بيطبع 4 is even."},
            {"ln": 1, "set": {"n": "7"}, "en": "The next number: n is 7.", "ar": "الرقم اللي بعده: n = 7."},
            {"ln": 2, "set": {"n % 2": "1"}, "en": "7 % 2 is 1: one is left over. 1 === 0 is false, so the else block runs.", "ar": "7 % 2 = 1: فاضل واحد. والشرط غلط، فالـ else هي اللي تشتغل."},
            {"ln": 5, "out": "7 is odd", "en": "It prints 7 is odd.", "ar": "بيطبع 7 is odd."},
            {"ln": 1, "set": {"n": "10"}, "en": "n is 10.", "ar": "n = 10."},
            {"ln": 2, "set": {"n % 2": "0"}, "en": "10 % 2 is 0: even.", "ar": "10 % 2 = 0: زوجي."},
            {"ln": 3, "out": "10 is even", "en": "It prints 10 is even.", "ar": "بيطبع 10 is even."},
            {"ln": 1, "set": {"n": "13"}, "en": "n is 13, the last one.", "ar": "n = 13، آخر رقم."},
            {"ln": 2, "set": {"n % 2": "1"}, "en": "13 % 2 is 1: odd.", "ar": "13 % 2 = 1: فردي."},
            {"ln": 5, "out": "13 is odd", "en": "It prints 13 is odd.", "ar": "بيطبع 13 is odd."},
            {"ln": 8, "en": "No numbers left: the loop ends.", "ar": "الأرقام خلصت: اللوب خلص."}]),
    ar("دوس Next step: كل لفّة، n بياخد رقم من القايمة، و <span class='mono' dir='ltr'>n % 2</span> بيقول زوجي ولا فردي.")))

A(s("",
    eyebrow("5 &#183; More uses"),
    h2("Every third one, and the last digit"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(11px,1.3vw,17px)">' + hl('let students = [1, 2, 3, 4, 5, 6, 7, 8, 9];\n\nfor (let s of students) {\n  if (s % 3 === 0) {\n    console.log(s + " gets a card");\n  }\n}') + '</div>'
    + '<ul class="check" style="margin-top:.4rem">'
    '<li class="reveal rv tf-t">Which students get a card? <span class="ans">&#8212; <b>3, 6 and 9</b>: their % 3 is 0.</span></li>'
    '</ul></div><div>'
    '<table><tr><th>Idea</th><th>Code</th></tr>'
    '<tr><td>every 3rd one</td><td class="mono">s % 3 === 0</td></tr>'
    '<tr><td>even</td><td class="mono">n % 2 === 0</td></tr>'
    '<tr><td>odd</td><td class="mono">n % 2 === 1</td></tr>'
    '<tr><td>the last digit</td><td class="mono">n % 10</td></tr></table>'
    '<ul class="check" style="margin-top:.6rem">'
    '<li class="reveal rv tf-t"><span class="codeline">2026 % 10</span> is&#8230; <span class="ans">&#8212; <b>6</b>, the last digit.</span></li>'
    '</ul></div></div>',
    ar("<span class='mono' dir='ltr'>s % 3 === 0</span> يعني s بيتقسم على 3 من غير باقي، يعني كل تالت واحد. و <span class='mono' dir='ltr'>n % 10</span> بيدّيك آخر رقم.")))

A(s("",
    eyebrow("5 &#183; Try it"),
    h2("Your own % machine"),
    jsrun('console.log(17 % 5);\n\nlet n = 9;\nif (n % 2 === 0) {\n  console.log(n + " is even");\n} else {\n  console.log(n + " is odd");\n}', 10),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Press Run. Change <span class="codeline">n</span> to your age.</li>'
    '<li>Add <span class="codeline">console.log(2026 % 10);</span> &#8212; predict first.</li>'
    '<li>Write a loop over <span class="codeline">[1, 2, 3, 4, 5, 6]</span> that prints only the even ones.</li>'
    '</ul>',
    ar("دوس Run. حط سنّك بدل 9. زوّد <span class='mono' dir='ltr'>console.log(2026 % 10)</span> وتوقّع قبلها. واكتب لوب بيطبع الزوجي بس من 1 لـ 6.")))

A(s("",
    eyebrow("5 &#183; Your turn"),
    h2("Predict, then check"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="reveal rv tf-t"><span class="codeline">console.log(20 % 6);</span> <span class="ans">&#8212; <b>2</b>: 6 goes 3 times (18), 2 left.</span></li>'
    '<li class="reveal rv tf-t"><span class="codeline">console.log(15 % 5);</span> <span class="ans">&#8212; <b>0</b>: 15 shares exactly.</span></li>'
    '<li class="reveal rv tf-t"><span class="codeline">console.log(4 % 9);</span> <span class="ans">&#8212; <b>4</b>: 9 does not fit into 4.</span></li>'
    '<li class="reveal rv tf-t">Is 35 even or odd? Which code tells you? <span class="ans">&#8212; <b>odd</b>: <span class="codeline">35 % 2</span> is 1.</span></li>'
    '<li class="reveal rv tf-t">23 sweets, 4 children: how many each, and how many left? <span class="ans">&#8212; <b>5 each, 3 left</b>: 23 % 4 is 3.</span></li>'
    '</ul>',
    ar("توقّع الأول، وبعدين دوس وشوف.")))

# ---------------- part 6: Qureo 39, comprehension check ----------------

A(s("dark",
    '<div class="rise part">6</div>',
    h2("Comprehension check: chapters 37 and 38"),
    sub("Qureo chapter 39 reviews switch and modulo. Put them together: a class duty rota.", "max-width:56ch"),
    ar("الجزء السادس: الفصل 39 — مراجعة الفصلين 37 و 38. هنجمع switch و % ونعمل جدول مهام للفصل.")))

A(s("",
    eyebrow("6 &#183; Mini project"),
    h2("Who cleans the board today?"),
    jsrun('let day = 4;\nlet turn = day % 3;\n\nswitch (turn) {\n  case 0:\n    console.log("Day " + day + ": Omar cleans the board");\n    break;\n  case 1:\n    console.log("Day " + day + ": Mona cleans the board");\n    break;\n  case 2:\n    console.log("Day " + day + ": Ali cleans the board");\n    break;\n}', 14),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Run it. Whose turn is day 4? Try days 5, 6 and 7 &#8212; what repeats, and why?</li>'
    '<li>Put the switch inside <span class="codeline">for (let day of [1, 2, 3, 4, 5, 6])</span> to print a whole week.</li>'
    '<li>Add a fourth student: change <span class="codeline">% 3</span> to <span class="codeline">% 4</span> and add <span class="codeline">case 3</span>.</li>'
    '</ul>',
    ar("مشروع صغير: <span class='mono' dir='ltr'>day % 3</span> بيدّينا 0 أو 1 أو 2، و switch بيختار مين عليه الدور. جرّب أيام تانية، وحطّه في لوب، وزوّد طالب رابع.")))

A(s("",
    eyebrow("6 &#183; Review &#183; your turn"),
    h2("switch and %, quick-fire"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="reveal rv tf-t">The word that ends a case and leaves the switch&#8230; <span class="ans">&#8212; <b>break</b>.</span></li>'
    '<li class="reveal rv tf-t">The part that runs when no case matches&#8230; <span class="ans">&#8212; <b>default</b>.</span></li>'
    '<li class="reveal rv tf-t">Without break, after its own lines a matching case&#8230; <span class="ans">&#8212; <b>carries on</b> into the next case&#8217;s lines.</span></li>'
    '<li class="reveal rv tf-t"><span class="codeline">11 % 4</span> is&#8230; <span class="ans">&#8212; <b>3</b>.</span></li>'
    '<li class="reveal rv tf-t">The condition for &#8220;n is even&#8221;&#8230; <span class="ans">&#8212; <b class="mono">n % 2 === 0</b>.</span></li>'
    '<li class="reveal rv tf-t">In the rota, day 9 is whose turn? <span class="ans">&#8212; <b>Omar</b>: 9 % 3 is 0.</span></li>'
    '</ul>',
    ar("مراجعة سريعة: فكّر في كل سطر الأول، وبعدين دوس عليه.")))

A(s("dark",
    eyebrow("Remember these"),
    h2("What we learned"),
    '<ul class="rise check">'
    '<li><b>TV</b> reaches many at once; <b>radio</b> is sound only; a <b>newspaper</b> needs no Internet; all three are <b>one-way</b>.</li>'
    '<li>A <b>website</b>: diverse, updatable, global, two-way, just a browser &#8212; but needs the Internet, users must come to it, and speed differs.</li>'
    '<li><b>SNS</b> spreads fastest, two-way. Choose by <b>purpose and audience</b>, and <b>combine</b> media.</li>'
    '<li><b>switch</b> compares one value with each <b>case</b>; <b>break</b> leaves; <b>default</b> catches the rest.</li>'
    '<li><b>a % b</b> is the remainder: <span class="codeline">n % 2 === 0</span> means even.</li>'
    '</ul>',
    ar("التلفزيون والراديو والجرنال اتجاه واحد • الموقع: نقاط قوة وقيود • السوشيال الأسرع • اختار حسب الغرض والجمهور واجمع بين الوسائط • switch و case و break و default • و % باقي القسمة.")))

# QR -- must stay last
A(s("dark",
    eyebrow("Before you go"),
    h2("Exam &#8212; Lecture 12"),
    '<div class="rise qrwrap qrgate" id="qrgate" role="button" tabindex="0" '
    'aria-label="Reveal the exam code">'
    '<div class="qrhide"><b>Exam code hidden</b>'
    '<span>The code appears when your teacher reveals it &#8212; press <kbd>E</kbd></span>'
    '<span class="ar">الكود بيظهر لما المدرّس يعرضه &#8212; اضغط E</span></div>'
    '<img id="qr" alt="QR code linking to the Lecture 12 quiz" width="250" height="250">'
    '<div class="txt"><p class="sub">It covers lesson 4-1 and Qureo chapters 37 to 39. '
    'At the end it shows you, section by section, which parts to read again.</p>'
    '<p class="sub mono" style="margin-top:.7rem;font-size:clamp(12px,1.3vw,17px)">'
    '<a id="quizLink" href="../quiz/"></a></p></div>'
    '</div>',
    ar("امتحان على الدرس 4-1 والفصول من 37 لـ 39 على المنصة. في الآخر هيوضحلك انت ضعيف في أنهي جزء بالظبط.")))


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

/* lecture 12's drawings */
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
/* the media explorer */
.mx{max-width:900px}
.mxp{background:#fff; border:2px solid var(--line); border-radius:16px; padding:clamp(12px,1.6vw,22px); display:grid; gap:.7rem}
.mxhead{display:flex; align-items:center; gap:.7rem}
.mxico{font-size:clamp(32px,4vw,54px); line-height:1; animation:revealPop .5s cubic-bezier(.2,.8,.3,1.1) both}
.mxname{font:600 clamp(22px,2.6vw,36px)/1.1 Fraunces,serif; color:var(--ink)}
.mxrow{display:flex; align-items:center; gap:.8rem; flex-wrap:wrap; font-size:clamp(13px,1.45vw,19px)}
.mxl{min-width:6.5em; font-weight:600; color:var(--soft)}
.mxchips{display:flex; gap:.4rem; flex-wrap:wrap}
.mxc{border:2px dashed var(--line); color:var(--soft); border-radius:99px; padding:.2em .8em; opacity:.45; transition:all .3s}
.mxc.on{border:2px solid var(--teal); background:var(--teal-pale); color:var(--teal); opacity:1; font-weight:700}
.mxdir{display:flex; align-items:center; gap:.5rem; flex:1 1 260px; max-width:420px}
.mxs{font-size:.85em; color:var(--soft)}
.mxarrow{position:relative; flex:1; height:4px; border-radius:2px; background:var(--line)}
.mxarrow i{position:absolute; top:-7px; left:0; width:18px; height:18px; border-radius:50%; background:var(--gold); animation:mxGo 1.5s linear infinite}
.mx[data-dir="two"] .mxarrow i,.mx[data-dir="both"] .mxarrow i{background:var(--teal); animation:mxBack 2.4s ease-in-out infinite}
@keyframes mxGo{from{left:0} to{left:calc(100% - 18px)}}
@keyframes mxBack{0%,100%{left:0} 50%{left:calc(100% - 18px)}}
.mxdt{font-weight:700; color:var(--ink); flex-basis:100%; padding-left:7.3em}
@media(max-width:760px){.mxdt{padding-left:0}}
.mxnet{color:var(--ink)}
/* pick the medium */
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
/* share the candies */
.candy{max-width:900px}
.cdctl{display:flex; gap:1rem 2rem; flex-wrap:wrap; margin:.4rem 0 .7rem}
.cdset{display:flex; align-items:center; gap:.45rem; font-weight:600; color:var(--soft); font-size:clamp(13px,1.4vw,18px)}
.cdset button{font:inherit; font-weight:700; width:2.2em; height:2.2em; border-radius:50%; border:2px solid var(--line); background:#fff; color:var(--ink); cursor:pointer}
.cdset b{min-width:2em; text-align:center; font:700 clamp(18px,2.2vw,28px) "JetBrains Mono",monospace; color:var(--ink)}
.cdgrid{display:grid; gap:clamp(4px,.6vw,8px); justify-items:center; max-width:640px; background:#fff; border:2px solid var(--line); border-radius:14px; padding:clamp(8px,1.2vw,14px)}
.cdgrid .kid{font-size:clamp(20px,2.4vw,32px); line-height:1.1}
.cdgrid .cd{width:clamp(18px,2.4vw,30px); height:clamp(18px,2.4vw,30px); border-radius:50%; animation:revealPop .45s cubic-bezier(.2,.8,.3,1.1) both}
.cdgrid .cd.full{background:var(--teal)}
.cdgrid .cd.left{background:var(--gold); box-shadow:0 0 0 4px var(--gold-pale)}
.cdsum{display:flex; gap:.6rem 1.4rem; flex-wrap:wrap; align-items:center; margin-top:.7rem; font-size:clamp(13px,1.45vw,19px)}
.cdmod{font:700 clamp(18px,2.2vw,28px) "JetBrains Mono",monospace; color:#fff; background:var(--ink); border-radius:10px; padding:.15em .6em}
/* the live JavaScript box */
.jsrun{display:grid; grid-template-columns:minmax(0,1.1fr) minmax(0,1fr); gap:clamp(12px,1.8vw,24px); margin-top:.7rem; align-items:start}
@media(max-width:760px){.jsrun{grid-template-columns:1fr}}
.jsrun textarea{width:100%; font-family:"JetBrains Mono",monospace; font-size:clamp(12px,1.35vw,17px); line-height:1.55; background:var(--ink); color:#E6EDF3; border:0; border-radius:12px; padding:.8rem; resize:vertical; tab-size:2}
.jsrun .jout{margin-top:0; min-height:8em}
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
BASE = "scripts/lecture12_slides_base.html"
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
LECTURE_JS = '/* ---- lecture 12\'s demos -----------------------------------------------------\n   .stepper: the code tracer of lectures 9 and 10 -- lights a code line, fills\n   the value boxes and prints to the console, one press at a time.\n   .mx: the media explorer. .pick: pick the medium for a situation.\n   .candy: share candies -- what is left over is the remainder (%).\n   .jsrun: a live JavaScript box. The code runs in a Web Worker (no page, no\n   storage) and is stopped after two seconds, so a loop that never ends\n   cannot freeze the deck. Keys and swipes inside a demo stay there, so\n   typing a space or pressing a button does not also turn the slide. */\n(function(){\n  if(!document.querySelectorAll) return;\n  function keep(el){\n    [\'keydown\', \'touchstart\', \'touchend\'].forEach(function(ev){\n      el.addEventListener(ev, function(e){\n        var t = e.target && e.target.tagName;\n        if(ev !== \'keydown\' || t === \'TEXTAREA\' || (t === \'BUTTON\' && (e.key === \' \' || e.key === \'Enter\'))) e.stopPropagation();\n      }, {passive: true});\n    });\n  }\n  /* In an Arabic (right-to-left) line, \'n % 2 === 0\' can show mirrored.\n     Each run of code is wrapped in a left-to-right isolate (U+2066 ... U+2069)\n     so it reads exactly as typed. */\n  function iso(t){\n    return String(t || \'\').replace(/[A-Za-z0-9_"\'(][A-Za-z0-9_ .,*+\\-<>=!%"\'()\\/]*[A-Za-z0-9_"\')]/g, function(m){\n      return /[<>=*+%]/.test(m) ? \'\u2066\' + m + \'\u2069\' : m;\n    });\n  }\n  function note(box, en, ar){\n    var n = box.querySelector(\'.lnote\');\n    if(!n) return;\n    n.querySelector(\'.en\').textContent = en;\n    n.querySelector(\'.ar\').textContent = iso(ar);\n  }\n\n  /* ---- the code tracer ---- */\n  document.querySelectorAll(\'.stepper\').forEach(function(box){\n    var steps = JSON.parse(box.getAttribute(\'data-steps\'));\n    var en = box.querySelector(\'.tstat .en\'), ar = box.querySelector(\'.tstat .ar\');\n    var nx = box.querySelector(\'.nx\'), pl = box.querySelector(\'.pl\'), rs = box.querySelector(\'.rs\');\n    var lines = box.querySelectorAll(\'.ln\'), cons = box.querySelector(\'.tcons\');\n    var i = 0, timer = null;\n    function stop(){ if(timer){ clearInterval(timer); timer = null; } }\n    function say(e, a){ en.textContent = e || \'\'; ar.textContent = iso(a); }\n    function reset(){\n      stop(); i = 0;\n      for(var j = 0; j < lines.length; j++) lines[j].classList.remove(\'hot\');\n      cons.querySelectorAll(\'.line\').forEach(function(l){ l.remove(); });\n      box.querySelectorAll(\'.box b\').forEach(function(b){ b.textContent = \'?\'; b.classList.remove(\'pop\'); });\n      nx.disabled = false; pl.disabled = false;\n      say(\'Press Next step to start.\', \'اضغط Next step عشان تبدأ.\');\n    }\n    function next(){\n      if(i >= steps.length) return;\n      var s = steps[i++];\n      for(var j = 0; j < lines.length; j++) lines[j].classList.toggle(\'hot\', j === s.ln);\n      if(s.set) Object.keys(s.set).forEach(function(k){\n        var b = box.querySelector(\'.box[data-k="\' + k + \'"] b\');\n        if(!b) return;\n        b.textContent = s.set[k];\n        b.classList.remove(\'pop\'); void b.offsetWidth; b.classList.add(\'pop\');\n      });\n      if(s.out !== undefined){\n        var l = document.createElement(\'span\'); l.className = \'line\'; l.textContent = s.out; cons.appendChild(l);\n      }\n      say(s.en, s.ar);\n      if(i >= steps.length){ stop(); nx.disabled = true; pl.disabled = true; }\n    }\n    nx.addEventListener(\'click\', function(){ stop(); next(); });\n    pl.addEventListener(\'click\', function(){\n      if(timer) return;\n      if(i >= steps.length) reset();\n      pl.disabled = true; next(); timer = setInterval(next, 1500);\n    });\n    rs.addEventListener(\'click\', reset);\n    keep(box);\n    reset();\n  });\n\n  /* ---- the media explorer ---- */\n  var DIR = {\n    one:  \'One-way: from the sender to the receivers only.\',\n    two:  \'Two-way: users can respond and share.\',\n    both: \'Basically one-way, but two-way is possible through forms and comments.\'\n  };\n  document.querySelectorAll(\'.mx\').forEach(function(box){\n    var data = JSON.parse(box.getAttribute(\'data-media\')), by = {};\n    data.forEach(function(m){ by[m.k] = m; });\n    var arrow = box.querySelector(\'.mxarrow\');\n    function set(k){\n      var m = by[k];\n      box.setAttribute(\'data-dir\', m.dir);\n      box.querySelector(\'.mxico\').textContent = m.ico;\n      box.querySelector(\'.mxname\').textContent = m.name;\n      box.querySelectorAll(\'.mxc\').forEach(function(c){\n        c.classList.toggle(\'on\', m.has.indexOf(c.getAttribute(\'data-c\')) !== -1);\n      });\n      box.querySelector(\'.mxdt\').textContent = DIR[m.dir];\n      box.querySelector(\'.mxnet\').textContent = m.net ? \'needed\' : \'not needed\';\n      box.querySelectorAll(\'.mxb button\').forEach(function(b){ b.classList.toggle(\'on\', b.getAttribute(\'data-k\') === k); });\n      /* a fresh arrow restarts its animation */\n      var copy = arrow.cloneNode(true); arrow.parentNode.replaceChild(copy, arrow); arrow = copy;\n      note(box, m.en, m.ar);\n    }\n    box.querySelectorAll(\'.mxb button\').forEach(function(b){\n      b.addEventListener(\'click\', function(){ set(b.getAttribute(\'data-k\')); });\n    });\n    keep(box);\n    set(data[0].k);\n  });\n\n  /* ---- pick the medium ---- */\n  document.querySelectorAll(\'.pick\').forEach(function(box){\n    var R = JSON.parse(box.getAttribute(\'data-rounds\'));\n    var btns = box.querySelectorAll(\'.pkb button\'), nx = box.querySelector(\'.pknext\');\n    var i = 0, score = 0, tried = false, done = false;\n    function fb(e, a){\n      var p = box.querySelector(\'.pkfb\');\n      p.querySelector(\'.en\').textContent = e;\n      p.querySelector(\'.ar\').textContent = iso(a);\n    }\n    function scoreline(){\n      box.querySelector(\'.pkscore\').textContent = \'Right first time: \' + score;\n    }\n    function show(){\n      var r = R[i];\n      done = false; tried = false;\n      box.querySelector(\'.pkn\').textContent = \'Situation \' + (i + 1) + \' of \' + R.length;\n      box.querySelector(\'.pkq .en\').textContent = r.q;\n      box.querySelector(\'.pkq .ar\').textContent = iso(r.qa);\n      btns.forEach(function(b){ b.classList.remove(\'ok\', \'no\', \'also\'); b.disabled = false; });\n      nx.disabled = true;\n      scoreline();\n      fb(\'Which medium fits best? Press one.\', \'أنهي وسيلة أنسب؟ دوس على واحدة.\');\n    }\n    btns.forEach(function(b){\n      b.addEventListener(\'click\', function(){\n        if(done) return;\n        var k = b.getAttribute(\'data-k\'), r = R[i];\n        var right = k === r.a, fine = r.ok && r.ok.indexOf(k) !== -1;\n        if(right || fine){\n          done = true;\n          if(!tried) score++;\n          btns.forEach(function(x){\n            var xk = x.getAttribute(\'data-k\');\n            if(xk === r.a) x.classList.add(\'ok\');\n            else if(r.ok && r.ok.indexOf(xk) !== -1) x.classList.add(\'also\');\n            x.disabled = true;\n          });\n          scoreline();\n          if(i === R.length - 1){\n            fb((right ? \'Yes! \' : \'That works too. \') + r.why + \' Finished: \' + score + \' of \' + R.length + \' right first time.\',\n               r.whya + \' خلصت: \' + score + \' من \' + R.length + \' صح من أول مرة.\');\n          } else {\n            fb((right ? \'Yes! \' : \'That works too. \') + r.why, r.whya);\n            nx.disabled = false;\n          }\n        } else {\n          tried = true;\n          b.classList.add(\'no\'); b.disabled = true;\n          fb(\'Not the best fit. Ask: wide reach, full detail, word of mouth, or one person?\',\n             \'مش الأنسب. اسأل نفسك: انتشار واسع، ولا تفاصيل كاملة، ولا تناقل، ولا شخص واحد؟\');\n        }\n      });\n    });\n    nx.addEventListener(\'click\', function(){ if(i < R.length - 1){ i++; show(); } });\n    box.querySelector(\'.pkagain\').addEventListener(\'click\', function(){ i = 0; score = 0; show(); });\n    keep(box);\n    show();\n  });\n\n  /* ---- share the candies ---- */\n  document.querySelectorAll(\'.candy\').forEach(function(box){\n    var t = +box.getAttribute(\'data-total\'), k = +box.getAttribute(\'data-kids\');\n    var grid = box.querySelector(\'.cdgrid\');\n    function cell(cls, txt, d){\n      var s = document.createElement(\'span\');\n      s.className = cls; s.textContent = txt;\n      if(d !== undefined) s.style.animationDelay = d + \'ms\';\n      grid.appendChild(s);\n    }\n    function draw(){\n      var q = Math.floor(t / k), r = t % k;\n      box.querySelector(\'.cdt\').textContent = t;\n      box.querySelector(\'.cdk\').textContent = k;\n      grid.innerHTML = \'\';\n      grid.style.gridTemplateColumns = \'repeat(\' + k + \', minmax(0, 1fr))\';\n      for(var c = 0; c < k; c++) cell(\'kid\', \'🧒\');\n      for(var n = 0; n < t; n++) cell(n < q * k ? \'cd full\' : \'cd left\', \'\', n * 45);\n      box.querySelector(\'.cdeach\').textContent = t + \' candies ÷ \' + k + \' children: \' + q + \' each, \' + r + \' left over\';\n      box.querySelector(\'.cdmod\').textContent = t + \' % \' + k + \' = \' + r;\n      if(r === 0) note(box, \'Nothing is left over: \' + t + \' shares exactly between \' + k + \'. So \' + t + \' % \' + k + \' is 0.\',\n                       \'مفيش حاجة فاضلة: الـ \' + t + \' اتقسموا بالظبط على \' + k + \'. يبقى \' + t + \' % \' + k + \' = 0.\');\n      else if(q === 0) note(box, \'Fewer candies than children: nobody gets a full share, so all \' + t + \' are left over. \' + t + \' % \' + k + \' is \' + t + \'.\',\n                            \'الحلويات أقل من العيال: محدش ياخد دور كامل، فالـ \' + t + \' كلهم فاضلين. \' + t + \' % \' + k + \' = \' + t + \'.\');\n      else note(box, \'Each child gets \' + q + \'. The \' + r + \' gold ones are left over: that is the remainder, \' + t + \' % \' + k + \'.\',\n                \'كل طفل ياخد \' + q + \'. والـ \' + r + \' الدهبي هما اللي فاضلين: ده باقي القسمة، \' + t + \' % \' + k + \'.\');\n    }\n    box.querySelectorAll(\'[data-d]\').forEach(function(b){\n      b.addEventListener(\'click\', function(){\n        var d = b.getAttribute(\'data-d\');\n        if(d === \'t-\') t = Math.max(0, t - 1);\n        if(d === \'t+\') t = Math.min(40, t + 1);\n        if(d === \'k-\') k = Math.max(1, k - 1);\n        if(d === \'k+\') k = Math.min(9, k + 1);\n        draw();\n      });\n    });\n    keep(box);\n    draw();\n  });\n\n  /* ---- the live JavaScript box ---- */\n  var WORKER = \'function show(x){ if(typeof x !== "object" || x === null) return String(x);\' +\n    \' try { return JSON.stringify(x); } catch(e) { return String(x); } }\' +\n    \'var con = { log: function(){ var a = []; for(var i = 0; i < arguments.length; i++) a.push(show(arguments[i]));\' +\n    \' postMessage({ t: "log", v: a.join(" ") }); } };\' +\n    \'onmessage = function(e){ try { (new Function("console", e.data))(con); }\' +\n    \' catch(err) { postMessage({ t: "err", v: err.name + ": " + err.message }); }\' +\n    \' postMessage({ t: "done" }); };\';\n  var workerUrl = null;\n  document.querySelectorAll(\'.jsrun\').forEach(function(box){\n    var ta = box.querySelector(\'textarea\'), out = box.querySelector(\'.jout\');\n    var run = box.querySelector(\'.jrun\'), w = null, timer = null, count = 0;\n    function clear(label){\n      out.innerHTML = \'\';\n      var l = document.createElement(\'span\'); l.className = \'lbl\'; l.textContent = label; out.appendChild(l);\n      count = 0;\n    }\n    function line(t, cls){\n      if(count++ > 200) return;\n      var l = document.createElement(\'span\'); l.className = \'line\' + (cls ? \' \' + cls : \'\'); l.textContent = t; out.appendChild(l);\n    }\n    function finish(){\n      if(timer){ clearTimeout(timer); timer = null; }\n      if(w){ w.terminate(); w = null; }\n      run.disabled = false;\n    }\n    run.addEventListener(\'click\', function(){\n      finish();\n      clear(\'Console — what prints\');\n      if(typeof Worker === \'undefined\' || typeof Blob === \'undefined\'){ line(\'This browser cannot run code here.\', \'err\'); return; }\n      try {\n        if(!workerUrl) workerUrl = URL.createObjectURL(new Blob([WORKER], { type: \'text/javascript\' }));\n        w = new Worker(workerUrl);\n      } catch(e){ line(\'This browser cannot run code here.\', \'err\'); return; }\n      run.disabled = true;\n      w.onmessage = function(e){\n        var m = e.data || {};\n        if(m.t === \'log\') line(m.v);\n        else if(m.t === \'err\') line(m.v, \'err\');\n        else if(m.t === \'done\'){ if(!count) line(\'(nothing was printed)\', \'dim\'); finish(); }\n      };\n      w.onerror = function(e){ line((e && e.message) || \'Error\', \'err\'); if(e && e.preventDefault) e.preventDefault(); finish(); };\n      timer = setTimeout(function(){\n        line(\'Stopped: it ran too long. Is there a loop that never ends?\', \'err\');\n        finish();\n      }, 2000);\n      w.postMessage(ta.value);\n    });\n    box.querySelector(\'.jreset\').addEventListener(\'click\', function(){ finish(); ta.value = ta.defaultValue; clear(\'Press Run\'); });\n    /* Tab types two spaces, as in a code editor, instead of leaving the box */\n    ta.addEventListener(\'keydown\', function(e){\n      if(e.key !== \'Tab\') return;\n      e.preventDefault();\n      var a = ta.selectionStart, b = ta.selectionEnd;\n      ta.value = ta.value.slice(0, a) + \'  \' + ta.value.slice(b);\n      ta.selectionStart = ta.selectionEnd = a + 2;\n    });\n    keep(box);\n  });\n})();'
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

