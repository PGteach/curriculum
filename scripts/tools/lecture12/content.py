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
