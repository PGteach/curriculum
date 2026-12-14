# -*- coding: utf-8 -*-
"""Build Lecture 14's deck.

    python scripts/build_lecture14_slides.py

Reads the shell (head, CSS, LECTURE CONFIG, script) from
scripts/lecture14_slides_base.html and writes lecture14/slides/index.html with
the slide body below, the lightbox, the exam-code gate and the side drawings
added. Always starts from the base, never from the published deck.

Lesson 4-3, Methods for Evaluating Websites, the English textbook pp. 88-94.
Where the Arabic textbook and the ministry's assessment book go further, the
deck follows them: qualitative methods use observation, interviews and
descriptive evidence to understand the experience and its possible causes,
and one study may combine both kinds; metric names and calculations differ
between analytics tools; PV counts every view, repeats too, and is not the
number of people; the bounce rate is defined by each tool, so read the tool's
definition, and it does not explain a cause on its own; a conversion rate
must say what it divides by; the three heuristics are examples, used in this
lesson, of a longer list.

A longer lecture: three Qureo chapters follow the lesson -- 43 CSS (3), 44
Website creation and 45, the comprehension check on 43-44. Their own lesson
text is locked on the platform; the deck builds on lecture 11's CSS
(selector, property, value; colours, padding, border, border-radius) with
margin and the box model, class and id selectors, width and centring, and
then a one-page site: header, nav, main, sections and footer, links to parts
of the page, a list for the menu, and alt text for images.

Everything but the content is lecture 5's builder, unchanged -- this file was
derived from it. The Arabic follows the Arabic textbook's lesson 4-3 point by
point, said in Egyptian Arabic. The demos (qualitative or quantitative, read
the numbers, spot the problem, which heuristic, the box model and the live
HTML editor) are this lecture's own; their script is tools/lecture14/script.js,
added to the page's own script.
"""
import io, re
from pathlib import Path

ROOT = Path(__file__).resolve()
DST = "lecture14/slides/index.html"


# --------------------------------------------------------------------------
# diagrams -- inline SVG, coloured from the page's CSS variables so they follow
# LECTURE_ACCENT. Labels only, never the sentence that explains them; no label
# under 14 units. Fills are #fff, never var(--white): the booklet template
# does not define --white. The booklet reads these out of this file.
# --------------------------------------------------------------------------

QUALQUANT = '''
<svg viewBox="0 0 900 250" role="img" aria-label="Two kinds of evaluation: qualitative evaluation watches and listens to users to find why; quantitative evaluation counts with numbers to find how much">
  <g font-size="16" text-anchor="middle">
    <rect x="10" y="10" width="420" height="230" rx="16" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="220" y="44" font-size="21" font-weight="700" fill="var(--ink)">Qualitative</text>
    <text x="120" y="112" font-size="44">&#128064;</text>
    <text x="120" y="146" fill="var(--soft)">watch users</text>
    <text x="320" y="112" font-size="44">&#128172;</text>
    <text x="320" y="146" fill="var(--soft)">ask users</text>
    <rect x="130" y="172" width="180" height="46" rx="23" fill="var(--teal)"/>
    <text x="220" y="202" font-size="20" font-weight="700" fill="#fff">WHY?</text>
    <rect x="470" y="10" width="420" height="230" rx="16" fill="#fff" stroke="var(--gold)" stroke-width="3"/>
    <text x="680" y="44" font-size="21" font-weight="700" fill="var(--ink)">Quantitative</text>
    <rect x="545" y="100" width="34" height="40" rx="4" fill="var(--gold)"/>
    <rect x="590" y="78" width="34" height="62" rx="4" fill="var(--gold)"/>
    <rect x="635" y="60" width="34" height="80" rx="4" fill="var(--gold)"/>
    <text x="607" y="160" fill="var(--soft)">count visits</text>
    <text x="790" y="112" font-size="34" font-weight="700" fill="var(--ink)">42%</text>
    <text x="790" y="146" fill="var(--soft)">measure rates</text>
    <rect x="590" y="172" width="180" height="46" rx="23" fill="var(--gold)"/>
    <text x="680" y="202" font-size="20" font-weight="700" fill="#fff">HOW MUCH?</text>
  </g>
</svg>'''

ABTEST = '''
<svg viewBox="0 0 900 230" role="img" aria-label="A/B testing: half the visitors see version A, half see version B, and the numbers show which one leads to better results">
  <defs>
    <marker id="abA" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--soft)"/></marker>
  </defs>
  <g font-size="16" text-anchor="middle">
    <text x="90" y="105" font-size="40">&#128101;</text>
    <text x="90" y="138" fill="var(--soft)">visitors</text>
    <path class="go" d="M150,100 L290,55" stroke="var(--soft)" stroke-width="3" fill="none" marker-end="url(#abA)"/>
    <path class="go" d="M150,120 L290,170" stroke="var(--soft)" stroke-width="3" fill="none" marker-end="url(#abA)"/>
    <text x="215" y="62" fill="var(--soft)">half</text>
    <text x="215" y="176" fill="var(--soft)">half</text>
    <rect x="300" y="15" width="250" height="82" rx="14" fill="#fff" stroke="var(--line)" stroke-width="3"/>
    <text x="345" y="62" font-size="22" font-weight="700" fill="var(--ink)">A</text>
    <rect x="380" y="38" width="140" height="36" rx="6" fill="#9AA5B4"/>
    <text x="450" y="62" fill="#fff">Sign up</text>
    <rect x="300" y="130" width="250" height="82" rx="14" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="345" y="177" font-size="22" font-weight="700" fill="var(--ink)">B</text>
    <rect x="380" y="153" width="140" height="36" rx="18" fill="var(--teal)"/>
    <text x="450" y="177" font-weight="700" fill="#fff">Sign up now</text>
    <path class="go" d="M558,56 L640,56" stroke="var(--soft)" stroke-width="3" fill="none" marker-end="url(#abA)"/>
    <path class="go" d="M558,171 L640,171" stroke="var(--soft)" stroke-width="3" fill="none" marker-end="url(#abA)"/>
    <text x="745" y="50" font-size="22" font-weight="700" fill="var(--ink)">3% sign up</text>
    <text x="745" y="76" fill="var(--soft)">of 1,000 visits</text>
    <text x="745" y="165" font-size="22" font-weight="700" fill="var(--teal)">6% sign up</text>
    <text x="745" y="191" fill="var(--soft)">of 1,000 visits: B wins</text>
  </g>
</svg>'''

FUNNEL = '''
<svg viewBox="0 0 900 250" role="img" aria-label="Three indicators of web analytics: PV counts every page view; bounce rate is the share of visits that ended after the first page; conversion rate is the share of visits that reached the target action">
  <g font-size="16" text-anchor="middle">
    <rect x="10" y="20" width="280" height="200" rx="16" fill="#fff" stroke="var(--line)" stroke-width="3"/>
    <text x="150" y="58" font-size="22" font-weight="700" fill="var(--ink)">PV</text>
    <text x="150" y="84" fill="var(--soft)">page views</text>
    <rect x="40" y="105" width="40" height="52" rx="5" fill="var(--teal-pale)" stroke="var(--teal)" stroke-width="2"/>
    <rect x="90" y="105" width="40" height="52" rx="5" fill="var(--teal-pale)" stroke="var(--teal)" stroke-width="2"/>
    <rect x="140" y="105" width="40" height="52" rx="5" fill="var(--teal-pale)" stroke="var(--teal)" stroke-width="2"/>
    <rect x="190" y="105" width="40" height="52" rx="5" fill="var(--teal-pale)" stroke="var(--teal)" stroke-width="2"/>
    <text x="250" y="138" font-size="20" fill="var(--soft)">&#8230;</text>
    <text x="150" y="196" font-weight="700" fill="var(--ink)">count every view</text>
    <rect x="310" y="20" width="280" height="200" rx="16" fill="#fff" stroke="var(--line)" stroke-width="3"/>
    <text x="450" y="58" font-size="22" font-weight="700" fill="var(--ink)">Bounce rate</text>
    <text x="450" y="84" fill="var(--soft)">left after page 1</text>
    <rect x="360" y="105" width="40" height="52" rx="5" fill="var(--gold-pale)" stroke="var(--gold)" stroke-width="2"/>
    <text x="440" y="140" font-size="26">&#128682;&#127939;</text>
    <text x="450" y="196" font-weight="700" fill="var(--ink)">one page, then gone</text>
    <rect x="610" y="20" width="280" height="200" rx="16" fill="#fff" stroke="var(--line)" stroke-width="3"/>
    <text x="750" y="58" font-size="22" font-weight="700" fill="var(--ink)">CVR</text>
    <text x="750" y="84" fill="var(--soft)">reached the goal</text>
    <text x="700" y="142" font-size="34">&#128722;</text>
    <circle cx="790" cy="130" r="22" fill="var(--teal)"/>
    <text x="790" y="138" font-size="22" font-weight="700" fill="#fff">&#10003;</text>
    <text x="750" y="196" font-weight="700" fill="var(--ink)">bought, signed up&#8230;</text>
  </g>
</svg>'''

HEUR = '''
<svg viewBox="0 0 900 240" role="img" aria-label="Three heuristics an expert checks: consistency, error prevention and visibility of system status">
  <g font-size="16" text-anchor="middle">
    <rect x="10" y="10" width="280" height="220" rx="16" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <rect x="45" y="48" width="95" height="36" rx="18" fill="var(--teal)"/>
    <text x="92" y="72" fill="#fff" font-weight="700">Next</text>
    <rect x="160" y="48" width="95" height="36" rx="18" fill="var(--teal)"/>
    <text x="207" y="72" fill="#fff" font-weight="700">Next</text>
    <text x="150" y="122" font-size="14" fill="var(--soft)">page 1 &#8195;&#8195;&#8195; page 2</text>
    <text x="150" y="170" font-size="20" font-weight="700" fill="var(--ink)">Consistency</text>
    <text x="150" y="198" fill="var(--soft)">the same everywhere</text>
    <rect x="310" y="10" width="280" height="220" rx="16" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <rect x="335" y="40" width="230" height="74" rx="10" fill="var(--gold-pale)" stroke="var(--gold)" stroke-width="2"/>
    <text x="450" y="68" font-weight="700" fill="var(--ink)">Delete your booking?</text>
    <rect x="365" y="78" width="70" height="26" rx="6" fill="#fff" stroke="var(--line)" stroke-width="2"/>
    <text x="400" y="96" font-size="14" fill="var(--ink)">Cancel</text>
    <rect x="465" y="78" width="70" height="26" rx="6" fill="#fff" stroke="var(--wrong)" stroke-width="2"/>
    <text x="500" y="96" font-size="14" fill="var(--wrong)">Delete</text>
    <text x="450" y="170" font-size="20" font-weight="700" fill="var(--ink)">Error prevention</text>
    <text x="450" y="198" fill="var(--soft)">hard to make mistakes</text>
    <rect x="610" y="10" width="280" height="220" rx="16" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <rect x="640" y="60" width="220" height="14" rx="7" fill="var(--line)"/>
    <rect x="640" y="60" width="150" height="14" rx="7" fill="var(--teal)"/>
    <text x="750" y="104" fill="var(--soft)">Sending&#8230; 70%</text>
    <text x="750" y="170" font-size="20" font-weight="700" fill="var(--ink)">System status</text>
    <text x="750" y="198" fill="var(--soft)">show what is happening</text>
  </g>
</svg>'''

BOTH = '''
<svg viewBox="0 0 900 240" role="img" aria-label="Combining evaluation: the numbers show where the problem is, users and experts show why, the team fixes it, and the numbers are measured again">
  <defs>
    <marker id="btA" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--ink)"/></marker>
  </defs>
  <g font-size="16" text-anchor="middle">
    <rect x="10" y="40" width="200" height="130" rx="16" fill="#fff" stroke="var(--gold)" stroke-width="3"/>
    <text x="110" y="90" font-size="34">&#128202;</text>
    <text x="110" y="124" font-weight="700" fill="var(--ink)">The numbers</text>
    <text x="110" y="150" fill="var(--gold)" font-weight="700">WHERE?</text>
    <rect x="240" y="40" width="200" height="130" rx="16" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="340" y="90" font-size="34">&#128064;&#128172;</text>
    <text x="340" y="124" font-weight="700" fill="var(--ink)">Users, experts</text>
    <text x="340" y="150" fill="var(--teal)" font-weight="700">WHY?</text>
    <rect x="470" y="40" width="200" height="130" rx="16" fill="#fff" stroke="var(--ink)" stroke-width="3"/>
    <text x="570" y="90" font-size="34">&#128295;</text>
    <text x="570" y="124" font-weight="700" fill="var(--ink)">Fix it</text>
    <text x="570" y="150" fill="var(--soft)">one change</text>
    <rect x="700" y="40" width="190" height="130" rx="16" fill="#fff" stroke="var(--gold)" stroke-width="3"/>
    <text x="795" y="90" font-size="34">&#128200;</text>
    <text x="795" y="124" font-weight="700" fill="var(--ink)">Measure again</text>
    <text x="795" y="150" fill="var(--soft)">did it help?</text>
    <path class="go" d="M214,105 L234,105" stroke="var(--ink)" stroke-width="3" fill="none" marker-end="url(#btA)"/>
    <path class="go" d="M444,105 L464,105" stroke="var(--ink)" stroke-width="3" fill="none" marker-end="url(#btA)"/>
    <path class="go" d="M674,105 L694,105" stroke="var(--ink)" stroke-width="3" fill="none" marker-end="url(#btA)"/>
    <path class="go" d="M795,176 L795,215 L110,215 L110,178" stroke="var(--soft)" stroke-width="2.5" fill="none" stroke-dasharray="6 6" marker-end="url(#btA)"/>
    <text x="452" y="234" fill="var(--soft)">and round again</text>
  </g>
</svg>'''

BOXMODEL = '''
<svg viewBox="0 0 900 270" role="img" aria-label="The CSS box model: the content in the middle, then padding inside the border, then the border, then margin outside the border">
  <g font-size="16" text-anchor="middle">
    <rect x="160" y="10" width="580" height="250" rx="6" fill="var(--gold-pale)" stroke="var(--gold)" stroke-width="2" stroke-dasharray="8 6"/>
    <text x="232" y="38" font-weight="700" fill="var(--gold)">margin</text>
    <rect x="220" y="55" width="460" height="160" rx="10" fill="var(--teal)"/>
    <rect x="234" y="69" width="432" height="132" rx="6" fill="var(--teal-pale)"/>
    <text x="290" y="96" font-weight="700" fill="var(--teal)">padding</text>
    <text x="640" y="48" font-weight="700" fill="var(--teal)">border</text>
    <rect x="320" y="110" width="260" height="54" rx="4" fill="#fff" stroke="var(--line)" stroke-width="2"/>
    <text x="450" y="143" font-weight="700" fill="var(--ink)">content: Robot day</text>
    <text x="80" y="120" fill="var(--soft)">space</text>
    <text x="80" y="142" fill="var(--soft)">outside</text>
    <text x="820" y="120" fill="var(--soft)">space</text>
    <text x="820" y="142" fill="var(--soft)">inside: padding</text>
    <text x="450" y="244" fill="var(--gold)" font-weight="700">margin keeps other boxes away</text>
  </g>
</svg>'''

SITE = '''
<svg viewBox="0 0 900 290" role="img" aria-label="A web page built from header, nav, main with sections, and footer, each one a semantic tag">
  <g font-size="16">
    <rect x="200" y="10" width="500" height="270" rx="12" fill="#fff" stroke="var(--line)" stroke-width="3"/>
    <rect x="215" y="25" width="470" height="42" rx="6" fill="var(--teal)"/>
    <text x="235" y="52" font-weight="700" fill="#fff">Nile School Library</text>
    <rect x="215" y="76" width="470" height="30" rx="6" fill="var(--teal-pale)"/>
    <text x="235" y="97" fill="var(--teal)" font-weight="700">Hours &#183; New books &#183; Contact</text>
    <rect x="215" y="116" width="470" height="118" rx="6" fill="#fff" stroke="var(--line)" stroke-width="2"/>
    <rect x="228" y="128" width="216" height="94" rx="6" fill="var(--gold-pale)"/>
    <text x="336" y="170" text-anchor="middle" font-weight="700" fill="var(--ink)">section: Hours</text>
    <rect x="456" y="128" width="216" height="94" rx="6" fill="var(--gold-pale)"/>
    <text x="564" y="170" text-anchor="middle" font-weight="700" fill="var(--ink)">section: New books</text>
    <rect x="215" y="243" width="470" height="26" rx="6" fill="var(--ink)"/>
    <text x="450" y="261" text-anchor="middle" fill="#fff">&#169; Nile School</text>
    <g font-family="JetBrains Mono,monospace" fill="var(--ink)" font-weight="700">
      <text x="185" y="52" text-anchor="end">&lt;header&gt;</text>
      <text x="185" y="97" text-anchor="end">&lt;nav&gt;</text>
      <text x="185" y="180" text-anchor="end">&lt;main&gt;</text>
      <text x="185" y="261" text-anchor="end">&lt;footer&gt;</text>
      <text x="715" y="150">&lt;section&gt;</text>
      <text x="715" y="97">&lt;a href&gt;</text>
    </g>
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


def v_bookstore():
    return ('<aside class="rise viz"><div class="shopv">'
            '<div class="sv sv1"><span>&#128202;</span><b>PV is high</b><i>many people arrive</i></div>'
            '<div class="sv sv2"><span>&#128722;</span><b>CVR is low</b><i>few of them buy</i></div>'
            '<div class="sv sv3"><span>&#10067;</span><b>Why?</b><i>which method tells you?</i></div>'
            '</div>'
            + vcap("The numbers point where to look.",
                   "الأرقام بتشاور على المكان اللي تدوّر فيه.")
            + '</aside>')


def v_school():
    tiles = [("&#128202;", "Many visits", "PV"), ("&#128682;", "Gone after page 1", "bounce rate"),
             ("&#128064;", "Watch five parents", "usability test"), ("&#128295;", "Fix, then measure", "again")]
    out = "".join('<div class="tile" style="animation-delay:%.2fs"><span>%s</span><b>%s</b><i>%s</i></div>'
                  % (.3 + .3 * k, ico, t, i) for k, (ico, t, i) in enumerate(tiles))
    return ('<aside class="rise viz"><div class="tiles">' + out + '</div>'
            + vcap("How much, then why.",
                   "قدّ إيه، وبعدين ليه.")
            + '</aside>')


# heading text (unique to one slide) -> its drawing
VIZ = {
    "Before you read on": v_timer,
    "A small online bookstore": v_bookstore,
    "A school site that people leave": v_school,
}
VIZ_USED = []


# ---------------- code, shown on a slide ----------------
import html as _html, json as _json, re as _re


def hl(t):
    """Escape HTML and CSS for a slide and colour it lightly: tags orange,
    strings green, CSS properties blue, selectors yellow."""
    s = _html.escape(t, quote=False)
    # strings first: the spans added after this carry quotes of their own
    s = _re.sub(r'("[^"\n]*")', r'<span class="s">\1</span>', s)
    s = _re.sub(r'(&lt;/?[a-z0-9]+)', r'<span class="k">\1</span>', s)
    s = _re.sub(r'(?<![\w-])(&gt;)', r'<span class="k">\1</span>', s)
    s = _re.sub(r'(?m)^(\s+)([a-z-]+)(:)', r'\1<span class="f">\2</span>\3', s)
    s = _re.sub(r'(?m)^(\s*)([.#][a-z][\w-]*|[a-z][a-z0-9]*)( \{)', r'\1<span class="n">\2</span>\3', s)
    return s


def codebox(t, style=""):
    return '<div class="rise code"%s>%s</div>' % ((' style="%s"' % style) if style else "", hl(t))


def _attr(x):
    return _html.escape(_json.dumps(x, ensure_ascii=False), quote=True)


# ---------------- the live demos ----------------
# All plain HTML with their data in data- attributes; script.js makes them work.

def live(start, rows=8):
    """A live editor: type HTML (and CSS in a style tag); the preview updates.
    The preview is a sandboxed frame, so nothing typed can run a script."""
    return ('<div class="rise live">'
            '<div class="lcol"><div class="tlbl">Type here &#8212; the result updates</div>'
            '<textarea spellcheck="false" rows="%d" aria-label="HTML and CSS to try">%s</textarea>'
            '<div class="tbtns"><button type="button" class="alt lreset">&#8634; Start again</button></div></div>'
            '<div class="lcol"><div class="tlbl">The result</div>'
            '<iframe class="lprev" sandbox="" title="Result of the code"></iframe></div></div>'
            % (rows, _html.escape(start, quote=False)))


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


QQ_CHOICES = [("ql", "&#128064;", "Qualitative"), ("qn", "&#128202;", "Quantitative")]
QQ_ROUNDS = [
    {"q": "Watch five students try to find the exam timetable on the school site.",
     "qa": "راقب خمس طلاب وهم بيدوّروا على جدول الامتحانات في موقع المدرسة.",
     "a": "ql", "why": "Usability testing: observing real use shows what is hard, and why.",
     "whya": "اختبار قابلية الاستخدام: المراقبة بتوضّح إيه الصعب وليه."},
    {"q": "Count how many times the home page was viewed last week.",
     "qa": "عدّ الصفحة الرئيسية اتشافت كام مرة الأسبوع اللي فات.",
     "a": "qn", "why": "Web analytics: a number, PV.",
     "whya": "تحليلات الويب: رقم، عدد المشاهدات."},
    {"q": "Ask parents what annoys them about the results page.",
     "qa": "اسأل أولياء الأمور إيه اللي بيضايقهم في صفحة النتايج.",
     "a": "ql", "why": "An interview: users&#8217; own words, their needs and dissatisfactions.",
     "whya": "مقابلة: كلام المستخدمين نفسهم، احتياجاتهم واللي مضايقهم."},
    {"q": "Show half the visitors a green Buy button and half a grey one, and compare how many buy.",
     "qa": "اعرض لنص الزوار زرار شراء أخضر وللنص التاني رمادي، وقارن مين اشترى أكتر.",
     "a": "qn", "why": "A/B testing: two options compared with numbers.",
     "whya": "اختبار A/B: خيارين بنقارنهم بالأرقام."},
    {"q": "Measure what share of visits ended a purchase.",
     "qa": "قيس نسبة الزيارات اللي خلصت بشراء.",
     "a": "qn", "why": "The conversion rate: a number from web analytics.",
     "whya": "معدل التحويل: رقم من تحليلات الويب."},
    {"q": "Sit next to a grandfather while he books a clinic visit, and note where he gets stuck.",
     "qa": "اقعد جنب جدّ وهو بيحجز في العيادة، واكتب بيقف فين.",
     "a": "ql", "why": "Observing actual operations: a usability test.",
     "whya": "مراقبة الاستخدام الفعلي: اختبار قابلية استخدام."},
    {"q": "Find how long, on average, visitors stay on the news page.",
     "qa": "اعرف الزوار بيقعدوا قد إيه في المتوسط في صفحة الأخبار.",
     "a": "qn", "why": "Time spent is a web analytics metric: a number.",
     "whya": "الوقت المستغرق مقياس من تحليلات الويب: رقم."},
    {"q": "Ask students why they never open the library page.",
     "qa": "اسأل الطلاب ليه عمرهم ما بيفتحوا صفحة المكتبة.",
     "a": "ql", "why": "A &#8220;why&#8221; question: only users&#8217; voices answer it.",
     "whya": "سؤال «ليه»: بيجاوبه كلام المستخدمين بس."},
]

HE_CHOICES = [("con", "&#128257;", "Consistency"), ("err", "&#128721;", "Error prevention"),
              ("sta", "&#9203;", "System status")]
HE_ROUNDS = [
    {"q": "After you press Send, nothing changes on the screen. Did it work?",
     "qa": "بعد ما تدوس Send، مفيش أي حاجة بتتغيّر على الشاشة. هو اتبعت؟",
     "a": "sta", "why": "The user cannot see what the system is doing: visibility of system status.",
     "whya": "المستخدم مش شايف النظام بيعمل إيه: وضوح حالة النظام."},
    {"q": "The menu is at the top on one page and at the bottom on the next.",
     "qa": "القايمة فوق في صفحة، وتحت في الصفحة اللي بعدها.",
     "a": "con", "why": "The design is not the same across the site: consistency.",
     "whya": "التصميم مش موحّد في الموقع: الاتساق."},
    {"q": "The Delete all button sits right next to Save, in the same colour, with no question.",
     "qa": "زرار Delete all جنب Save على طول، بنفس اللون، ومن غير ما يسأل.",
     "a": "err", "why": "It is too easy to make a costly mistake: error prevention.",
     "whya": "سهل جدًا تغلط غلطة كبيرة: منع الأخطاء."},
    {"q": "A long upload shows no progress bar and no message.",
     "qa": "رفع ملف كبير من غير شريط تقدّم ولا رسالة.",
     "a": "sta", "why": "A progress indicator shows the system&#8217;s status.",
     "whya": "مؤشر التقدّم بيوضّح حالة النظام."},
    {"q": "One page says Log in, another says Sign in, a third says Enter.",
     "qa": "صفحة مكتوب فيها Log in، والتانية Sign in، والتالتة Enter.",
     "a": "con", "why": "The same action has three names: consistency.",
     "whya": "نفس الفعل بتلات أسامي: الاتساق."},
    {"q": "The date box accepts &#8220;31 February&#8221;, and the form only complains at the very end.",
     "qa": "خانة التاريخ بتقبل «31 فبراير»، والنموذج مش بيعترض غير في الآخر خالص.",
     "a": "err", "why": "Choosing from real dates would stop the mistake before it happens: error prevention.",
     "whya": "لو الاختيار من تواريخ حقيقية، الغلطة مش هتحصل أصلًا: منع الأخطاء."},
]


def stats():
    """Read the numbers: a day of visits to a small bookshop. PV, bounce
    rate and CVR are worked out from the visits, one press at a time."""
    return ('<div class="rise stx">'
            '<div class="lbtns stb"><button type="button" data-s="pv">PV</button>'
            '<button type="button" data-s="bounce">Bounce rate</button>'
            '<button type="button" data-s="cvr">CVR</button>'
            '<button type="button" class="stnew" data-s="new">&#127922; Another day</button></div>'
            '<div class="stgrid"></div>'
            '<div class="stsum"><span><b>PV</b> <i class="stv" data-v="pv">?</i></span>'
            '<span><b>Bounce rate</b> <i class="stv" data-v="bounce">?</i></span>'
            '<span><b>CVR</b> <i class="stv" data-v="cvr">?</i></span></div>'
            '<p class="lnote"><span class="en"></span><span class="ar"></span></p></div>')


def heur():
    """Spot the problem: a booking form with three problems an expert would
    find, one per heuristic; Before / After the fixes."""
    return ('<div class="rise hu">'
            '<div class="lbtns hub"><button type="button" data-m="before">Before</button>'
            '<button type="button" data-m="after">After the fixes</button>'
            '<button type="button" class="alt" data-p="1">Problem 1</button>'
            '<button type="button" class="alt" data-p="2">Problem 2</button>'
            '<button type="button" class="alt" data-p="3">Problem 3</button></div>'
            '<div class="hupage">'
            '<div class="hut">&#128218; Book a study room</div>'
            '<div class="hurow" data-p="1"><span class="hul">Step 1 &#183; Your name</span><span class="hufield">Mona Adel</span>'
            '<button type="button" class="hubtn hn">Next &#8594;</button><i class="hudot">1</i></div>'
            '<div class="hurow" data-p="1"><span class="hul">Step 2 &#183; Day</span><span class="hufield">Sunday, 10 am</span>'
            '<button type="button" class="hubtn hn2"><span class="b4">continue</span><span class="af">Next &#8594;</span></button></div>'
            '<div class="hurow hufin" data-p="2"><button type="button" class="hubtn hbook">Book</button>'
            '<button type="button" class="hubtn hdel">Delete my booking</button><i class="hudot">2</i></div>'
            '<div class="hustat" data-p="3"><span class="hsmsg"></span><i class="hudot">3</i></div>'
            '</div>'
            '<p class="lnote"><span class="en"></span><span class="ar"></span></p></div>')


def boxm(pad=16, bor=4, mar=24):
    """The box model: change padding, border and margin, and see the box
    and its CSS change together."""
    def setter(label, k):
        return ('<div class="cdset"><span>%s</span><button type="button" class="alt" data-d="%s-">&#8722;</button>'
                '<b class="bm-%s"></b><button type="button" class="alt" data-d="%s+">+</button></div>' % (label, k, k, k))
    return ('<div class="rise boxm" data-pad="%d" data-bor="%d" data-mar="%d">'
            '<div class="cdctl">%s%s%s</div>'
            '<div class="bmrow"><div class="bmstage"><div class="bmm"><div class="bmc"><div class="bmx">Robot day</div></div></div>'
            '<div class="bmnext">the next box</div></div>'
            '<div class="code bmcode"></div></div>'
            '<p class="lnote"><span class="en"></span><span class="ar"></span></p></div>'
            % (pad, bor, mar, setter("padding", "pad"), setter("border", "bor"), setter("margin", "mar")))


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

CARDS = ('<div class="card">\n  <h2>Robot day</h2>\n  <p>Thursday, 2 pm, in the lab.</p>\n</div>\n'
         '<div class="card">\n  <h2>Chess club</h2>\n  <p>Sunday, 1 pm, in room 4.</p>\n</div>\n\n'
         '<style>\n  .card {\n    border: 3px solid #2A4D8F;\n    border-radius: 12px;\n    padding: 12px;\n'
         '    margin: 10px;\n    width: 260px;\n  }\n</style>')
SITE_CODE = ('<header>\n  <h1>Nile School Library</h1>\n</header>\n<nav>\n  <a href="#hours">Hours</a> |\n'
             '  <a href="#books">New books</a>\n</nav>\n<main>\n  <section id="hours">\n    <h2>Opening hours</h2>\n'
             '    <p>Sunday to Thursday, 8 am to 2 pm</p>\n  </section>\n  <section id="books">\n    <h2>New books</h2>\n'
             '    <ul>\n      <li>Stories of the Nile</li>\n      <li>Space for Kids</li>\n    </ul>\n  </section>\n'
             '</main>\n<footer>Nile School</footer>\n\n<style>\n  header {\n    background-color: #2A4D8F;\n'
             '    color: white;\n    padding: 10px;\n  }\n</style>')
PROJECT = ('<header>\n  <h1>Science Club</h1>\n</header>\n<nav>\n  <a href="#events">Events</a> |\n'
           '  <a href="#join">Join</a>\n</nav>\n<main>\n  <section id="events">\n    <h2>Events</h2>\n'
           '    <p>Robot day: Thursday, 2 pm</p>\n  </section>\n  <section id="join">\n    <h2>Join us</h2>\n'
           '    <p>Ask Ms. Salma in the lab.</p>\n  </section>\n</main>\n\n<style>\n  .box {\n    border: 2px solid #2A4D8F;\n'
           '    padding: 10px;\n  }\n</style>')

# 1 title
A(s("dark",
    '<div class="rise eyebrow" id="lectureBadge">Programming &amp; Artificial Intelligence</div>',
    h2("Is the website working?", "font-size:clamp(34px,6vw,86px);max-width:18ch"),
    sub("Count what users do, and ask them why. Today: how websites are evaluated &#8212; with numbers, with users&#8217; voices, and with experts. And on the platform: more CSS, and a website of your own.",
        "max-width:58ch;margin-top:1rem"),
    ar("عدّ المستخدمين بيعملوا إيه، واسألهم ليه. النهارده: إزاي بنقيّم المواقع — بالأرقام، وبآراء المستخدمين، وبالخبراء. وعلى المنصة: CSS أكتر، وموقع بتاعك.")))

# 2 recap -- lesson 4-2 and Qureo 40-42
A(s("",
    eyebrow("Before we start &#183; Lesson 4-2 and Qureo 40-42"),
    h2("Last time: who is this page for?", "max-width:30ch"),
    '<table class="rise">'
    '<tr><th>Word</th><th>Meaning</th></tr>'
    '<tr><td><b>Persona / wireframe</b></td><td>one typical user, built on data / where things go, before any colour</td></tr>'
    '<tr><td><b>CRAP</b></td><td>contrast highlights, repetition unifies, alignment orders, proximity groups</td></tr>'
    '<tr><td><b>UCD</b></td><td>start from the user, test with users, improve &#8212; usability and accessibility</td></tr>'
    '<tr><td><b>const / while</b></td><td>a value that cannot change / repeat while a condition is true</td></tr>'
    '</table>',
    sub("We planned a site for its users. Today: how do we know the plan worked?", "max-width:60ch;margin-top:.9rem"),
    ar("بعد ما خططنا الموقع من منظور المستخدم، محتاجين أدلة نعرف بيها التصميم شغّال فعلًا ولا لأ.")))

# 3 where we are in Unit 4
A(s("",
    eyebrow("Unit 4 &#183; Web and Media Design"),
    h2("Where we are in Unit 4", "max-width:24ch"),
    '<div class="rise timeline">'
    '<div class="tl"><h3>4-1 &#183; Types and characteristics of media</h3><p>Done: choose the medium by purpose and audience</p></div>'
    '<div class="tl"><h3>4-2 &#183; Information design and user experience</h3><p>Done: plan a website around its users</p></div>'
    '<div class="tl"><h3>4-3 &#183; Methods for evaluating websites</h3><p>Today: numbers, users&#8217; voices and expert checks</p></div>'
    '<div class="tl"><h3>4-4 &#183; The iterative improvement process</h3><p>Next: make it, test it, make it better, again</p></div>'
    '</div>',
    ar("الوحدة الرابعة: 4-1 و 4-2 خلصوا. النهارده 4-3: طرق تقييم المواقع. والمرة الجاية 4-4: التحسين المتكرر.")))

# 4 hook
A(s("",
    eyebrow("How do you know?"),
    h2("Watch them, or count them?", "max-width:24ch"),
    sub("How do you know whether a website works well for its users? You can <b>watch</b> real users try it and ask what confuses them &#8212; that is <b>qualitative</b> evaluation. Or you can <b>count</b> how many people visit, how long they stay, and how many buy &#8212; that is <b>quantitative</b> evaluation. Numbers tell you <b>how much</b> is happening; users&#8217; voices tell you <b>why</b>.",
        "max-width:60ch;margin-top:1rem"),
    '<div class="rise" style="margin-top:1rem;padding:clamp(12px,1.5vw,22px);background:var(--gold-pale);border-radius:12px;max-width:62ch">'
    '<p style="font-size:clamp(14px,1.6vw,21px)"><b>Hands up:</b> 500 people opened the school&#8217;s new website this week, and almost all of them left at once. Do you know <b>why</b>? What would you do to find out?</p></div>',
    ar("إزاي تعرف إن الموقع شغّال كويس لمستخدميه؟ ممكن تراقب المستخدمين وتسألهم عن تجربتهم (تقييم نوعي)، أو تقيس سلوكهم بالأرقام (تقييم كمّي). الأرقام بتوصف اللي بيحصل، والطرق النوعية بتساعد نفهم الأسباب.")))

# 5 guiding question
A(s("dark",
    eyebrow("Today&#8217;s question"),
    h2("How can a website be evaluated, and why is it useful to combine numbers with users&#8217; voices?",
       "max-width:30ch"),
    ar("السؤال الرئيسي: إزاي نقدر نقيّم موقع إلكتروني، وليه مفيد نجمع بين الأرقام وآراء المستخدمين؟")))

# 6 the map
A(s("",
    eyebrow("Today&#8217;s map &#183; a long one"),
    h2("Four parts from the book, three on the platform", "max-width:26ch"),
    '<div class="rise kit">'
    '<div class="card"><div class="ico">&#128064;</div><div class="role">Part 1</div><h3>Two kinds</h3><p>Qualitative and quantitative</p></div>'
    '<div class="card"><div class="ico">&#128202;</div><div class="role">Part 2</div><h3>Web analytics</h3><p>PV, bounce rate, CVR</p></div>'
    '<div class="card"><div class="ico">&#129488;</div><div class="role">Part 3</div><h3>Heuristic evaluation</h3><p>Experts check the rules</p></div>'
    '<div class="card"><div class="ico">&#129309;</div><div class="role">Part 4</div><h3>Use both</h3><p>How much, and why</p></div>'
    '</div>'
    '<div class="rise kit" style="margin-top:.7rem">'
    '<div class="card"><div class="ico">&#127912;</div><div class="role">Qureo 43</div><h3>CSS (3)</h3><p>Margin, class and id</p></div>'
    '<div class="card"><div class="ico">&#127760;</div><div class="role">Qureo 44</div><h3>Website creation</h3><p>A page of your own</p></div>'
    '<div class="card"><div class="ico">&#128295;</div><div class="role">Qureo 45</div><h3>Review</h3><p>A club&#8217;s website</p></div>'
    '</div>',
    ar("خريطة المحاضرة: 1 التقييم النوعي والكمّي. 2 تحليلات الويب. 3 التقييم الإرشادي. 4 الجمع بين الاتنين. وعلى المنصة: الفصل 43 CSS، والفصل 44 إنشاء موقع، والفصل 45 مراجعة.")))

# 7 explore
A(s("",
    eyebrow("Explore &#183; in pairs"),
    h2("Before you read on", "max-width:20ch"),
    sub("Think of the school&#8217;s website, or any app you use. With your partner:", "max-width:56ch;margin-top:1rem"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>write one thing about it you could <b>count</b> &#8212; a number;</li>'
    '<li>write one question you would <b>ask</b> a user;</li>'
    '<li>which of the two would tell you <b>why</b> people get stuck?</li>'
    '</ul>',
    sub("Keep your two lines. Part 1 gives them names.", "margin-top:.8rem;color:var(--soft)"),
    ar("فكّر في موقع المدرسة أو أي تطبيق بتستخدمه. مع زميلك: اكتب حاجة تقدر تعدّها (رقم)، وسؤال تسأله لمستخدم. أنهي واحد فيهم هيقولك الناس بتقف ليه؟")))

# ---------------- part 1: qualitative and quantitative ----------------

A(s("",
    eyebrow("Part 1 &#183; Qualitative and quantitative evaluation"),
    h2("Two kinds of evaluation"),
    fig(QUALQUANT),
    sub("Methods for evaluation fall into two main categories: <b>qualitative evaluation</b> (the &#8220;why&#8221;, from users&#8217; voices and behaviour) and <b>quantitative evaluation</b> (the &#8220;how much&#8221;, from numerical data). The same ideas are used far beyond websites.",
        "max-width:62ch;margin-top:.3rem"),
    ar("طرق التقييم نوعين: التقييم النوعي بيستخدم الملاحظة والمقابلات والأدلة الوصفية عشان نفهم تجربة المستخدم والأسباب المحتملة. والتقييم الكمّي بيستخدم بيانات عددية ومقاييس محددة عشان يقيس السلوك والنتائج.")))

A(s("",
    eyebrow("1 &#183; The book&#8217;s table"),
    h2("What each one does, and how"),
    '<table class="rise">'
    '<tr><th>Method</th><th>Description (purpose)</th><th>Specific techniques</th></tr>'
    '<tr><td><b>Qualitative</b></td><td>explore in depth the <b>reasons</b> behind users&#8217; thinking and behaviour &#8212; what cannot be expressed in numbers</td>'
    '<td><b>Usability testing</b>: watch real use to find what is hard to use<br><b>Interviews</b>: hear users&#8217; own voices, needs and dissatisfactions</td></tr>'
    '<tr><td><b>Quantitative</b></td><td>use numerical data such as visit counts and time, and evaluate the current state objectively and statistically</td>'
    '<td><b>Web analytics</b>: analyse metrics such as PV and time spent<br><b>A/B testing</b>: compare two options to see which gives better results</td></tr>'
    '</table>',
    sub("Qualitative suits &#8220;<b>why</b> is it hard to use?&#8221;; quantitative suits &#8220;<b>how much</b> is it used?&#8221;. Combining both gives a more accurate evaluation.", "max-width:60ch;margin-top:.8rem"),
    ar("النوعي مناسب لسؤال «ليه صعب الاستخدام؟»، والكمّي لسؤال «بيتستخدم قد إيه؟». والكتاب العربي بيقول: الدراسة الواحدة ممكن تجمع بين النوعين.")))

A(s("",
    eyebrow("1 &#183; Play"),
    h2("How much, or why?"),
    pick(QQ_ROUNDS, QQ_CHOICES, ("Qualitative or quantitative? Press one.", "نوعي ولا كمّي؟ دوس على واحد."),
         ("Not this one. Ask: is it a number (how much), or users’ words and behaviour (why)?",
          "مش ده. اسأل نفسك: ده رقم (قد إيه)، ولا كلام وسلوك المستخدمين (ليه)؟"), "Method"),
    ar("اقرا طريقة التقييم، واختار: نوعي ولا كمّي؟ لو رقم ← كمّي. لو مراقبة أو كلام المستخدمين ← نوعي.")))

A(s("",
    eyebrow("1 &#183; A/B testing"),
    h2("Two versions, one winner"),
    fig(ABTEST),
    sub("<b>A/B testing</b> shows half the visitors version A and half version B, then compares the numbers. It is quantitative: the data decides, not anyone&#8217;s taste. (Lesson 4-4 comes back to it.)", "max-width:60ch;margin-top:.3rem"),
    '<ul class="rise check" style="margin-top:.4rem">'
    '<li class="' + QA + '">Does A/B testing tell you <b>why</b> people liked B more? <span class="ans">&#8212; <b>no</b>: it shows <b>which</b> did better. To learn why, ask or watch users.</span></li>'
    '</ul>',
    ar("اختبار A/B: نص الزوار يشوفوا النسخة A والنص التاني النسخة B، ونقارن الأرقام. ده تقييم كمّي: الأرقام هي اللي بتقرر، مش الذوق.")))

# ---------------- part 2: web analytics ----------------

A(s("",
    eyebrow("Part 2 &#183; Major indicators in web analytics"),
    h2("Three numbers to know"),
    fig(FUNNEL),
    sub("<b>Web analytics</b>: analysing how a website is accessed, with numbers &#8212; the central method of quantitative evaluation for websites.", "max-width:60ch;margin-top:.3rem"),
    ar("تحليلات الويب: جمع وقياس وتحليل بيانات استخدام الموقع عشان نفهم الوصول والتفاعل والنتائج. وهي من أدوات التقييم الكمّي، وأسماء المقاييس وطرق حسابها بتختلف حسب الأداة وإعداداتها.")))

A(s("",
    eyebrow("2 &#183; The book&#8217;s table"),
    h2("PV, bounce rate, CVR"),
    '<table class="rise">'
    '<tr><th>Indicator</th><th>Meaning</th><th>What it tells you</th></tr>'
    '<tr><td><b>PV</b> (page view)</td><td>the total number of times a page has been viewed</td><td>how widely the site is seen, how much exposure it gets</td></tr>'
    '<tr><td><b>Bounce rate</b></td><td>the proportion of visits that ended after viewing only the first page</td><td>whether the page matched what users expected, and led them further</td></tr>'
    '<tr><td><b>Conversion rate (CVR)</b></td><td>the proportion of visits that achieved a target action (a purchase, a registration&#8230;)</td><td>how much the site helps reach its goal</td></tr>'
    '</table>',
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">A site&#8217;s goal is to get students to register for a trip. What is its &#8220;conversion&#8221;? <span class="ans">&#8212; a <b>registration</b> for the trip: the target action depends on the site&#8217;s goal.</span></li>'
    '</ul>',
    ar("PV: إجمالي مرات مشاهدة الصفحة. معدل الارتداد: نسبة الزيارات اللي خلصت بعد أول صفحة بس. معدل التحويل CVR: نسبة الزيارات اللي حققت الهدف، زي شراء أو تسجيل.")))

A(s("",
    eyebrow("2 &#183; Try it"),
    h2("Read the numbers"),
    stats(),
    ar("عشر زيارات لمكتبة أونلاين. دوس PV وبعدين معدل الارتداد وبعدين CVR، وشوف الحساب. وبعدين دوس Another day واحسب انت الأول.")))

A(s("",
    eyebrow("2 &#183; What the Arabic book adds"),
    h2("Read every number carefully", "max-width:26ch"),
    '<table class="rise">'
    '<tr><th>Indicator</th><th>The Arabic book adds</th></tr>'
    '<tr><td><b>PV</b></td><td>counts every view, repeats too: it is <b>not</b> the number of different people</td></tr>'
    '<tr><td><b>Bounce rate</b></td><td>each analytics tool defines and calculates it its own way &#8212; read the tool&#8217;s definition; with other indicators it can point to weak engagement, but it <b>does not explain the cause</b> on its own</td></tr>'
    '<tr><td><b>CVR</b></td><td>say what you divide by (users or visits) and how it is calculated; the target depends on the site&#8217;s goal</td></tr>'
    '</table>',
    ar("الكتاب العربي: PV بيعدّ المشاهدات حتى المتكررة، ومش بيساوي عدد الأشخاص. معدل الارتداد تعريفه بيختلف حسب أداة التحليل، ومش بيفسّر السبب لوحده. ومعدل التحويل لازم نحدد المقام وطريقة الحساب.")))

A(s("",
    eyebrow("2 &#183; Your turn"),
    h2("Work it out"),
    '<table class="rise">'
    '<tr><th>A school trip page, one week</th><th>Answer</th></tr>'
    '<tr><td>200 visits; 80 of them ended after the first page. Bounce rate?</td><td class="reveal"><span>80 &#247; 200 = 40%</span></td></tr>'
    '<tr><td>10 of the 200 visits ended with a registration. CVR?</td><td class="reveal"><span>10 &#247; 200 = 5%</span></td></tr>'
    '<tr><td>One student viewed the page 6 times. How much does that add to PV?</td><td class="reveal"><span>6 &#8212; every view counts, repeats too</span></td></tr>'
    '<tr><td>PV is 900. Did 900 people see the page?</td><td class="reveal"><span>Not necessarily: PV is not the number of people</span></td></tr>'
    '</table>',
    ar("احسب الأول وبعدين دوس: معدل الارتداد = اللي مشيوا بعد أول صفحة ÷ كل الزيارات. معدل التحويل = اللي حققوا الهدف ÷ كل الزيارات.")))

A(s("",
    eyebrow("2 &#183; Pause &amp; think"),
    h2("High PV, low CVR", "max-width:24ch"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">An online shop has a <b>high PV</b> but a <b>very low CVR</b>. What does it suggest? <span class="ans">&#8212; many people <b>arrive</b>, but few <b>complete</b> the purchase.</span></li>'
    '<li class="' + QA + '">Do the numbers say <b>why</b>? <span class="ans">&#8212; <b>no</b>: they only point to <b>where</b> to look.</span></li>'
    '<li class="' + QA + '">Which method would find the reason? <span class="ans">&#8212; a <b>qualitative</b> one: watch a few users try to buy (usability test), or ask them (interview).</span></li>'
    '<li class="' + QA + '">Would counting visits tell you why people leave a page? <span class="ans">&#8212; <b>no</b>: counting shows how many; only watching or asking shows why.</span></li>'
    '</ul>',
    ar("PV عالي و CVR واطي: ناس كتير بتيجي بس قليل اللي بيكمّل الإجراء. الأرقام مش بتقول ليه — بتشاور على المكان بس. والسبب نلاقيه بطريقة نوعية: نراقب أو نسأل.")))

A(s("",
    eyebrow("2 &#183; Worked example"),
    h2("True or false?"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="reveal rv">A &#183; Qualitative evaluation is a method that uses numerical data to evaluate quantitatively. <span class="ans">&#8212; <b>false</b>: using numbers is quantitative evaluation.</span></li>'
    '<li class="reveal rv tf-t">B &#183; PV (page view) is an indicator showing the number of times a page has been viewed. <span class="ans">&#8212; <b>true</b>.</span></li>'
    '<li class="reveal rv">C &#183; The bounce rate shows the proportion of visits that achieved a target action. <span class="ans">&#8212; <b>false</b>: that is the conversion rate.</span></li>'
    '<li class="reveal rv tf-t">D &#183; Heuristic evaluation is a method in which experts identify UI problems based on rules of thumb. <span class="ans">&#8212; <b>true</b> (Part 3).</span></li>'
    '</ul>',
    '<table class="rise" style="margin-top:.6rem">'
    '<tr><th>Description</th><th>Indicator</th></tr>'
    '<tr><td>The number of times a page has been viewed</td><td class="reveal"><span>A &#183; PV</span></td></tr>'
    '<tr><td>The proportion of visits that ended after only the first page</td><td class="reveal"><span>B &#183; Bounce rate</span></td></tr>'
    '<tr><td>The proportion of visits that achieved a target action</td><td class="reveal"><span>C &#183; Conversion rate</span></td></tr>'
    '</table>',
    ar("المثال المحلول: أ غلط — الأرقام دي تقييم كمّي. ب صح. جـ غلط — دي معدل التحويل. د صح. وبعدين طابق كل وصف بالمؤشر.")))

# ---------------- part 3: heuristic evaluation ----------------

A(s("",
    eyebrow("Part 3 &#183; Heuristic evaluation"),
    h2("Experts check the rules"),
    fig(HEUR),
    sub("<b>Heuristic evaluation</b>: experts find problems in a website&#8217;s UI (user interface) using rules of thumb (heuristics). It is <b>qualitative</b>, and it is used together with usability testing to find the causes of usability problems.",
        "max-width:62ch;margin-top:.3rem"),
    ar("التقييم الإرشادي: مراجعة بيعملها خبراء لواجهة المستخدم بناءً على قواعد أو مبادئ إرشادية عملية. وهو شكل من التقييم النوعي، وبيتستخدم مع اختبار قابلية الاستخدام.")))

A(s("",
    eyebrow("3 &#183; Three heuristics"),
    h2("What the expert asks", "max-width:24ch"),
    '<table class="rise">'
    '<tr><th>Heuristic</th><th>The expert asks</th><th>For example</th></tr>'
    '<tr><td><b>Consistency</b></td><td>are the design and the actions the same across the site?</td><td>the same button style and the same words on every page</td></tr>'
    '<tr><td><b>Error prevention</b></td><td>does the design make it hard for users to make mistakes?</td><td>asking before deleting; choosing a date instead of typing it</td></tr>'
    '<tr><td><b>Visibility of system status</b></td><td>does the user always see what the system is doing?</td><td>a &#8220;Sending&#8230;&#8221; bar; a clear message when an input is wrong</td></tr>'
    '</table>',
    sub("The Arabic book: these are <b>three examples</b> used in this lesson &#8212; experts use more.", "max-width:60ch;margin-top:.8rem;color:var(--soft)"),
    ar("تلات أمثلة على القواعد الإرشادية في الدرس ده: الاتساق (التصميم موحّد في الموقع)، ومنع الأخطاء (التصميم بيصعّب الغلط)، ووضوح حالة النظام (زي مؤشرات المعالجة ورسائل أخطاء الإدخال).")))

A(s("",
    eyebrow("3 &#183; Try it"),
    h2("Spot the problem"),
    heur(),
    ar("نموذج حجز فيه تلات مشاكل. دوس Book، ودوس Problem 1 و 2 و 3. وبعدين دوس After the fixes وجرّب تاني.")))

A(s("",
    eyebrow("3 &#183; Play"),
    h2("Which heuristic?"),
    pick(HE_ROUNDS, HE_CHOICES, ("Which heuristic does it break? Press one.", "أنهي قاعدة اتكسرت؟ دوس على واحدة."),
         ("Not this one. Ask: is it about sameness, about mistakes, or about seeing what is happening?",
          "مش دي. اسأل نفسك: ده عن التوحيد، ولا عن الغلط، ولا عن إن المستخدم يشوف اللي بيحصل؟"), "Problem"),
    ar("لكل مشكلة، أنهي قاعدة إرشادية اتكسرت: الاتساق، ولا منع الأخطاء، ولا وضوح حالة النظام؟")))

A(s("",
    eyebrow("3 &#183; Pause &amp; think"),
    h2("Numbers, or words?"),
    '<table class="rise">'
    '<tr><th>Method</th><th>Relies on</th><th>So it is</th></tr>'
    '<tr><td>Usability testing</td><td class="reveal"><span>watching what users do</span></td><td class="reveal"><span>qualitative</span></td></tr>'
    '<tr><td>Interviews</td><td class="reveal"><span>users&#8217; own words</span></td><td class="reveal"><span>qualitative</span></td></tr>'
    '<tr><td>Heuristic evaluation</td><td class="reveal"><span>experts and rules of thumb</span></td><td class="reveal"><span>qualitative</span></td></tr>'
    '<tr><td>Web analytics</td><td class="reveal"><span>numbers</span></td><td class="reveal"><span>quantitative</span></td></tr>'
    '<tr><td>A/B testing</td><td class="reveal"><span>numbers from two versions</span></td><td class="reveal"><span>quantitative</span></td></tr>'
    '</table>',
    ar("أنهي طرق بتعتمد على الأرقام، وأنهي بتعتمد على كلام الناس وسلوكهم؟ فكّر الأول وبعدين دوس.")))

# ---------------- part 4: use both ----------------

A(s("",
    eyebrow("Part 4 &#183; Combine both"),
    h2("How much, then why"),
    fig(BOTH),
    sub("Numbers reveal <b>what</b> is happening, but not <b>why</b>; users&#8217; voices and expert checks reveal the causes. The Arabic book adds: a number alone does not explain the cause, and a few users watched do not always stand for all users &#8212; so one study often combines both.",
        "max-width:62ch;margin-top:.3rem"),
    ar("المؤشر الكمّي مش بيفسّر السبب لوحده، والملاحظة النوعية مش بالضرورة بتمثّل كل المستخدمين؛ عشان كده الدراسة الواحدة ممكن تجمع بين الأدلة النوعية والكمية.")))

A(s("",
    eyebrow("Exam-style question &#183; 6 marks"),
    h2("Why use both kinds?", "max-width:24ch"),
    '<div class="rise vs">'
    '<div class="pane a"><h3>Explain&#8230;</h3><ul>'
    '<li>why a website team should use <b>both</b> qualitative and quantitative evaluation rather than only one</li>'
    '<li>refer to: what numbers show and what users&#8217; voices show</li>'
    '</ul></div>'
    '<div class="pane b"><h3>A plan for your answer</h3><ul>'
    '<li>Numbers: <b>how much</b>, objective, many users (PV, bounce, CVR)</li>'
    '<li>but numbers do not say <b>why</b></li>'
    '<li>Voices: <b>why</b> &#8212; usability tests, interviews</li>'
    '<li>but a few users are not everyone &#8594; together: accurate</li>'
    '</ul></div>'
    '</div>',
    ar("سؤال على نمط الامتحان: اشرح ليه فريق الموقع لازم يستخدم التقييم النوعي والكمّي مع بعض بدل واحد بس. راجع: الأرقام بتوضّح إيه، وآراء المستخدمين بتوضّح إيه.")))

A(s("",
    eyebrow("Think as an engineer &#183; investigate &amp; decide"),
    h2("A small online bookstore", "max-width:26ch"),
    sub("A small online bookstore in your city wants to know whether its website really works for customers. You plan how to evaluate it.",
        "max-width:58ch;margin-top:.6rem"),
    '<ul class="rise check" style="margin-top:.8rem">'
    '<li><b>1 &#183; Collect data.</b> Ask five classmates to visit any online shop; for each, record one number you could measure (pages viewed) and one thing they found confusing. Make a small table.</li>'
    '<li><b>2 &#183; Analyze the signals.</b> PV is high, CVR is very low: what might it mean, and which method tells you <b>why</b>? Name one customer the numbers may hide &#8212; on a small phone, or a first-time visitor.</li>'
    '<li><b>3 &#183; Decide.</b> Which two methods should the shop use first? Two reasons from your table. In pairs, agree on the single most useful indicator to track.</li>'
    '</ul>',
    ar("فكّر كمهندس: مكتبة أونلاين صغيرة عايزة تعرف موقعها شغّال للعملاء ولا لأ. 1 اجمع رقم وملاحظة من خمس زمايل. 2 PV عالي و CVR واطي: يعني إيه، وأنهي طريقة تقولك ليه؟ 3 اختار طريقتين للتقييم بسببين.")))

A(s("",
    eyebrow("In a new context"),
    h2("A school site that people leave", "max-width:26ch"),
    sub("A school&#8217;s new website gets many visits, but most people leave after the first page.", "max-width:56ch;margin-top:.7rem"),
    '<table class="rise">'
    '<tr><th>Name&#8230;</th><th>One answer</th></tr>'
    '<tr><td><b>a quantitative indicator</b> that reveals it</td><td class="reveal"><span>the bounce rate (high)</span></td></tr>'
    '<tr><td><b>a qualitative method</b> to find the cause</td><td class="reveal"><span>a usability test: watch five parents look for what they came for</span></td></tr>'
    '<tr><td><b>a likely fix</b>, to test</td><td class="reveal"><span>put the most wanted links (results, timetable) on the first page, then measure the bounce rate again</span></td></tr>'
    '</table>',
    ar("طبّق: موقع مدرسة جديد بييجيله زيارات كتير، بس معظم الناس بتمشي بعد أول صفحة. اذكر مؤشر كمّي يوضّح المشكلة، وطريقة نوعية تعرف بيها السبب، وحل محتمل محتاج يتجرّب.")))

A(s("",
    eyebrow("Reflect &amp; challenge"),
    h2("Your turn to think", "max-width:24ch"),
    '<ul class="rise check" style="margin-top:.8rem">'
    '<li><b>Reflect:</b> if you could see only one metric for a site you use, would you choose PV, the bounce rate or CVR &#8212; and why?</li>'
    '<li><b>Challenge:</b> a page has a high bounce rate. Design a short qualitative test that would reveal the cause, and say what you would change first.</li>'
    '</ul>',
    sub("Stuck? Give three users one task (&#8220;find the exam timetable&#8221;), watch silently, and note where each one stops. Change the thing most of them stopped at.",
        "max-width:60ch;margin-top:.9rem;color:var(--soft)"),
    ar("فكّر: لو تشوف مؤشر واحد بس لموقع بتستخدمه، تختار PV ولا معدل الارتداد ولا CVR، وليه؟ وتحدّي: صفحة معدل ارتدادها عالي — صمّم اختبار نوعي قصير يكشف السبب، وقول هتغيّر إيه الأول.")))

A(s("",
    eyebrow("Exam warning"),
    h2("Which one is NOT right?", "max-width:24ch"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">Choose <b>all</b> quantitative methods: usability testing, web analytics, interviews, A/B testing. <span class="ans">&#8212; <b>web analytics</b> and <b>A/B testing</b>.</span></li>'
    '<li class="' + QA + '">The conversion rate is: the share of times a page is viewed; the share of visits that left after page 1; the share of visits that reached a target action; the share of the site&#8217;s pages viewed? <span class="ans">&#8212; <b>the share of visits that reached a target action</b>.</span></li>'
    '<li class="' + QA + '">Heuristic evaluation is done by: users exploring the site; tallying numbers; experts using rules of thumb; comparing two versions? <span class="ans">&#8212; <b>experts using rules of thumb</b>.</span></li>'
    '</ul>',
    sub("Other traps: PV is <b>not</b> the number of people; bounce rate is <b>not</b> the target action; heuristic evaluation is <b>qualitative</b>, even though experts do it.",
        "max-width:60ch;margin-top:.8rem;color:var(--soft)"),
    ar("خلّي بالك: الكمّي = تحليلات الويب واختبار A/B. معدل التحويل = نسبة اللي حققوا الهدف. التقييم الإرشادي = خبراء بقواعد عملية، وهو نوعي.")))

A(s("",
    eyebrow("Key takeaway &middot; lesson 4-3"),
    h2("How much, and why", "max-width:24ch"),
    '<p class="rise sub" style="max-width:60ch;margin-bottom:.6rem"><b>Hands up again:</b> 500 visits, and almost everyone left. Which number shows it, and how would you find out why?</p>'
    '<div class="rise statement">Quantitative (<em>PV, bounce rate, CVR</em>) shows how much; qualitative (<em>usability tests, interviews, heuristic checks</em>) shows why. <em>Combine both</em> to evaluate a site clearly.</div>',
    ar("افتكر: الكمّي (PV ومعدل الارتداد و CVR) بيوضّح قد إيه، والنوعي (اختبارات قابلية الاستخدام والمقابلات والتقييم الإرشادي) بيوضّح ليه. اجمع بينهم.")))

# ---------------- part 5: Qureo 43, CSS (3) ----------------

A(s("dark",
    '<div class="rise part">5</div>',
    h2("On the platform: CSS (3)"),
    sub("Qureo chapter 43: the space around a box, and how to style one box or many &#8212; margin, class and id, width and centring.", "max-width:56ch"),
    ar("الجزء الخامس على المنصة: الفصل 43 — CSS (3). المسافة حوالين الصندوق، وإزاي تنسّق صندوق واحد أو صناديق كتير: margin، و class و id، والعرض والتوسيط.")))

A(s("",
    eyebrow("5 &#183; Remember"),
    h2("A rule: which part, what, how"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(12px,1.4vw,18px)">' + hl('button {\n  background-color: #2A4D8F;\n  color: white;\n  padding: 12px;\n  border: 2px solid black;\n  border-radius: 20px;\n}') + '</div>'
    + '</div><div>'
    '<table><tr><th>Part</th><th>It means</th></tr>'
    '<tr><td><b class="mono">button</b></td><td>the <b>selector</b>: which elements</td></tr>'
    '<tr><td><b class="mono">padding</b></td><td>a <b>property</b>: what to change</td></tr>'
    '<tr><td><b class="mono">12px</b></td><td>its <b>value</b>: how</td></tr>'
    '</table>'
    '<ul class="check" style="margin-top:.6rem">'
    '<li class="' + QA + '">What does <span class="codeline">padding</span> do? <span class="ans">&#8212; space <b>inside</b> the border, around the content (Lecture 11).</span></li>'
    '</ul></div></div>',
    ar("افتكر من محاضرة 11: الـ selector بيحدد أنهي عناصر، والـ property إيه اللي يتغيّر، والـ value إزاي. و padding مسافة جوه الإطار.")))

A(s("",
    eyebrow("5 &#183; The box model"),
    h2("Every element is a box"),
    fig(BOXMODEL),
    sub("From the inside out: the <b>content</b>, then <b>padding</b> (space inside), then the <b>border</b>, then <b>margin</b> (space outside, between this box and the next).", "max-width:60ch;margin-top:.3rem"),
    ar("كل عنصر صندوق: من جوه لبره — المحتوى، وبعدين padding (مسافة جوه)، وبعدين الإطار border، وبعدين margin (مسافة بره، بين الصندوق ده واللي جنبه).")))

A(s("",
    eyebrow("5 &#183; Try it"),
    h2("Padding, border, margin"),
    boxm(16, 4, 24),
    ar("غيّر الـ padding والـ border والـ margin بـ − و +. الـ padding بيكبّر المسافة جوه، والـ margin بيبعد الصندوق اللي تحته.")))

A(s("",
    eyebrow("5 &#183; class and id"),
    h2("Many boxes, or one", "max-width:24ch"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(11px,1.25vw,16px)">' + hl('<div class="card" id="top">Robot day</div>\n<div class="card">Chess club</div>\n<div class="card">Art club</div>\n\n<style>\n  .card {\n    border: 2px solid #2A4D8F;\n    margin: 10px;\n  }\n  #top {\n    background-color: gold;\n  }\n</style>') + '</div>'
    + '</div><div>'
    '<table><tr><th>Selector</th><th>Styles</th></tr>'
    '<tr><td><b class="mono">.card</b></td><td>every element with <span class="codeline">class="card"</span> &#8212; many</td></tr>'
    '<tr><td><b class="mono">#top</b></td><td>the one element with <span class="codeline">id="top"</span> &#8212; one only</td></tr>'
    '<tr><td><b class="mono">div</b></td><td>every div on the page</td></tr>'
    '</table>'
    '<ul class="check" style="margin-top:.6rem">'
    '<li class="' + QA + '">Which boxes get a border? Which one turns gold? <span class="ans">&#8212; all <b>three</b> get a border; only <b>Robot day</b> turns gold.</span></li>'
    '</ul></div></div>',
    ar("class بنحطه على عناصر كتير، ونكتبه في الـ CSS بنقطة: <span class='mono' dir='ltr'>.card</span>. و id لعنصر واحد بس، ونكتبه بـ #: <span class='mono' dir='ltr'>#top</span>.")))

A(s("",
    eyebrow("5 &#183; Width and centring"),
    h2("Make a box narrower, and centre it", "max-width:26ch"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(12px,1.35vw,17px)">' + hl('.card {\n  width: 300px;\n  margin: 20px auto;\n  text-align: center;\n}') + '</div>'
    + '</div><div>'
    '<table><tr><th>Property</th><th>It does</th></tr>'
    '<tr><td><b class="mono">width: 300px</b></td><td>the box is 300 pixels wide</td></tr>'
    '<tr><td><b class="mono">margin: 20px auto</b></td><td>20px above and below; left and right shared equally &#8212; the box is <b>centred</b></td></tr>'
    '<tr><td><b class="mono">text-align: center</b></td><td>the <b>text inside</b> is centred</td></tr>'
    '</table></div></div>',
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '"><span class="codeline">text-align: center</span> moves the box to the middle of the page. <span class="ans">&#8212; <b>no</b>: it centres the <b>text inside</b>; <span class="codeline">margin: auto</span> with a width centres the <b>box</b>.</span></li>'
    '</ul>',
    ar("width بيحدد عرض الصندوق. <span class='mono' dir='ltr'>margin: 20px auto</span> بيوسّط الصندوق نفسه. و <span class='mono' dir='ltr'>text-align: center</span> بيوسّط الكلام اللي جوه بس.")))

A(s("",
    eyebrow("5 &#183; Try it"),
    h2("Style the club cards"),
    live(CARDS, 16),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Change <span class="codeline">margin: 10px</span> to 30px. What moves?</li>'
    '<li>Add <span class="codeline">text-align: center;</span> to the rule.</li>'
    '<li>Give the first card <span class="codeline">id="top"</span>, and add a <span class="codeline">#top</span> rule with a background colour.</li>'
    '</ul>',
    ar("اكتب وشوف النتيجة على طول: غيّر الـ margin، وزوّد text-align، وادّي أول كارت id واعمله لون خلفية.")))

A(s("",
    eyebrow("5 &#183; Your turn"),
    h2("Predict, then check"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">Space <b>between</b> two cards: padding or margin? <span class="ans">&#8212; <b>margin</b>: space outside the border.</span></li>'
    '<li class="' + QA + '">Space between a card&#8217;s border and its text: padding or margin? <span class="ans">&#8212; <b>padding</b>: space inside.</span></li>'
    '<li class="' + QA + '">Ten buttons must look the same. class or id? <span class="ans">&#8212; <b>class</b>: one class for many elements (repetition, from Lecture 13).</span></li>'
    '<li class="' + QA + '">The selector for <span class="codeline">id="logo"</span> is&#8230; <span class="ans">&#8212; <b class="mono">#logo</b>.</span></li>'
    '<li class="' + QA + '">The selector for <span class="codeline">class="menu"</span> is&#8230; <span class="ans">&#8212; <b class="mono">.menu</b>.</span></li>'
    '</ul>',
    ar("توقّع الأول، وبعدين دوس وشوف.")))

# ---------------- part 6: Qureo 44, website creation ----------------

A(s("dark",
    '<div class="rise part">6</div>',
    h2("On the platform: website creation"),
    sub("Qureo chapter 44: put the HTML and CSS together into a real page &#8212; a header, a menu that links to each part, the sections, and a footer.", "max-width:56ch"),
    ar("الجزء السادس على المنصة: الفصل 44 — إنشاء موقع. نجمع الـ HTML والـ CSS في صفحة حقيقية: عنوان فوق، وقايمة بتودّي لكل جزء، والأجزاء، وذيل الصفحة.")))

A(s("",
    eyebrow("6 &#183; The plan"),
    h2("From wireframe to tags"),
    fig(SITE),
    sub("Remember the wireframe (Lecture 13) and semantic HTML (Lecture 11): each block of the plan becomes a tag that says what it is &#8212; <b>header</b>, <b>nav</b>, <b>main</b>, <b>section</b>, <b>footer</b>.", "max-width:60ch;margin-top:.3rem"),
    ar("افتكر المخطط الهيكلي (محاضرة 13) والـ HTML الدلالي (محاضرة 11): كل جزء في الخطة بيبقى tag بيقول هو إيه: header و nav و main و section و footer.")))

A(s("",
    eyebrow("6 &#183; Links, lists, pictures"),
    h2("Three new tags"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(11px,1.25vw,16px)">' + hl('<a href="#hours">Hours</a>\n\n<ul>\n  <li>Stories of the Nile</li>\n  <li>Space for Kids</li>\n</ul>\n\n<img src="cover.png" alt="Cover of Space for Kids">') + '</div>'
    + '</div><div>'
    '<table><tr><th>Tag</th><th>It makes</th></tr>'
    '<tr><td><b class="mono">&lt;a href&gt;</b></td><td>a <b>link</b>; <span class="codeline">#hours</span> jumps to the part with <span class="codeline">id="hours"</span></td></tr>'
    '<tr><td><b class="mono">&lt;ul&gt; &lt;li&gt;</b></td><td>a <b>list</b>, one item per li</td></tr>'
    '<tr><td><b class="mono">&lt;img alt&gt;</b></td><td>a <b>picture</b>; <span class="codeline">alt</span> is the text a screen reader reads, and shows if the picture cannot load</td></tr>'
    '</table>'
    '<ul class="check" style="margin-top:.6rem">'
    '<li class="' + QA + '">Why does <span class="codeline">alt</span> matter? <span class="ans">&#8212; <b>accessibility</b> (Lecture 13): a user who cannot see the picture still knows what it shows.</span></li>'
    '</ul></div></div>',
    ar("<span class='mono' dir='ltr'>&lt;a href&gt;</span> لينك، و <span class='mono' dir='ltr'>#hours</span> بيودّي للجزء اللي id بتاعه hours. <span class='mono' dir='ltr'>&lt;ul&gt;</span> و <span class='mono' dir='ltr'>&lt;li&gt;</span> قايمة. و <span class='mono' dir='ltr'>&lt;img&gt;</span> صورة، و alt الكلام اللي قارئ الشاشة بيقراه — ودي إمكانية الوصول.")))

A(s("",
    eyebrow("6 &#183; Try it"),
    h2("A library&#8217;s one-page site"),
    live(SITE_CODE, 18),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Click <b>New books</b> in the result: where does it take you?</li>'
    '<li>Add a third book to the list, and a <span class="codeline">footer</span> rule with a grey background.</li>'
    '<li>Add <span class="codeline">&lt;img src="map.png" alt="Map to the library"&gt;</span>. The picture is not there: what shows instead?</li>'
    '</ul>',
    ar("صفحة كاملة: header و nav و main و footer. دوس على New books في النتيجة. زوّد كتاب، ولون للـ footer، وصورة مش موجودة وشوف الـ alt بيظهر مكانها.")))

A(s("",
    eyebrow("6 &#183; Evaluate it"),
    h2("Check your page like an expert", "max-width:26ch"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '"><b>Consistency:</b> do all section headings look the same? How does CSS help? <span class="ans">&#8212; one rule for <span class="codeline">h2</span> (or one class) styles them all the same.</span></li>'
    '<li class="' + QA + '"><b>Visibility of status:</b> after clicking a menu link, how does the user know where they are? <span class="ans">&#8212; the page jumps to the section, and its heading is right at the top.</span></li>'
    '<li class="' + QA + '"><b>Accessibility:</b> what must every picture have? <span class="ans">&#8212; an <b class="mono">alt</b> text.</span></li>'
    '<li class="' + QA + '"><b>A number to watch</b> once it is online? <span class="ans">&#8212; e.g. the bounce rate of the home page, or PV of the New books section.</span></li>'
    '</ul>',
    ar("قيّم صفحتك زي الخبير: هل العناوين كلها شبه بعض (الاتساق)؟ المستخدم عارف هو فين بعد ما يدوس لينك؟ كل صورة ليها alt؟ وبعد ما تتنشر، أنهي رقم هتتابعه؟")))

# ---------------- part 7: Qureo 45, comprehension check ----------------

A(s("dark",
    '<div class="rise part">7</div>',
    h2("Comprehension check: chapters 43 and 44"),
    sub("Qureo chapter 45 reviews CSS (3) and website creation. Put them together: a club&#8217;s website.", "max-width:56ch"),
    ar("الجزء السابع: الفصل 45 — مراجعة الفصلين 43 و 44. هنجمعهم ونعمل موقع لنادي العلوم.")))

A(s("",
    eyebrow("7 &#183; Mini project"),
    h2("The Science Club&#8217;s website"),
    live(PROJECT, 18),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Give both sections <span class="codeline">class="box"</span>, and add <span class="codeline">margin: 12px 0;</span> to the rule.</li>'
    '<li>Style the header: a background colour, white text, padding. Make it stand out (contrast).</li>'
    '<li>Add a footer, centred with <span class="codeline">text-align</span>.</li>'
    '<li>Add <span class="codeline">&lt;button&gt;Sign up&lt;/button&gt;</span> to the Join section, and one <span class="codeline">button</span> rule so every button looks the same (consistency).</li>'
    '</ul>',
    ar("مشروع صغير: موقع نادي العلوم. ادّي الأقسام class واحد، ونسّق الـ header بحيث يبان (التباين)، وزوّد footer متوسّط، وزرار تسجيل بنفس الشكل في كل مكان (الاتساق).")))

A(s("",
    eyebrow("7 &#183; Review &#183; your turn"),
    h2("CSS and website creation, quick-fire"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">Space outside the border&#8230; <span class="ans">&#8212; <b>margin</b>.</span></li>'
    '<li class="' + QA + '">The selector that styles one element by its id&#8230; <span class="ans">&#8212; <b class="mono">#</b> and the id, e.g. <b class="mono">#top</b>.</span></li>'
    '<li class="' + QA + '"><span class="codeline">margin: 0 auto</span> with a width&#8230; <span class="ans">&#8212; <b>centres the box</b>.</span></li>'
    '<li class="' + QA + '">The tag for a link&#8230; <span class="ans">&#8212; <b class="mono">&lt;a href="&#8230;"&gt;</b>.</span></li>'
    '<li class="' + QA + '">The part of the page for the menu&#8230; <span class="ans">&#8212; <b class="mono">&lt;nav&gt;</b>.</span></li>'
    '<li class="' + QA + '">The text a screen reader reads for a picture&#8230; <span class="ans">&#8212; its <b class="mono">alt</b>.</span></li>'
    '</ul>',
    ar("مراجعة سريعة: فكّر في كل سطر الأول، وبعدين دوس عليه.")))

A(s("dark",
    eyebrow("Remember these"),
    h2("What we learned"),
    '<ul class="rise check">'
    '<li><b>Qualitative</b> (usability tests, interviews) shows <b>why</b>; <b>quantitative</b> (web analytics, A/B testing) shows <b>how much</b>.</li>'
    '<li><b>PV</b> counts every view; <b>bounce rate</b>: visits that ended after the first page; <b>CVR</b>: visits that reached the target action.</li>'
    '<li><b>Heuristic evaluation</b>: experts check the UI by rules of thumb &#8212; consistency, error prevention, visibility of system status.</li>'
    '<li>Numbers point to <b>where</b>, voices show <b>why</b>: <b>combine both</b>.</li>'
    '<li>CSS: <b>margin</b> outside, <b>padding</b> inside; <b>.class</b> for many, <b>#id</b> for one. A site: header, nav, main, section, footer, links, alt.</li>'
    '</ul>',
    ar("النوعي ليه والكمّي قد إيه • PV ومعدل الارتداد و CVR • التقييم الإرشادي بالخبراء • اجمع بين الاتنين • margin بره و padding جوه • class لكتير و id لواحد • header و nav و main و footer.")))

# QR -- must stay last
A(s("dark",
    eyebrow("Before you go"),
    h2("Exam &#8212; Lecture 14"),
    '<div class="rise qrwrap qrgate" id="qrgate" role="button" tabindex="0" '
    'aria-label="Reveal the exam code">'
    '<div class="qrhide"><b>Exam code hidden</b>'
    '<span>The code appears when your teacher reveals it &#8212; press <kbd>E</kbd></span>'
    '<span class="ar">الكود بيظهر لما المدرّس يعرضه &#8212; اضغط E</span></div>'
    '<img id="qr" alt="QR code linking to the Lecture 14 quiz" width="250" height="250">'
    '<div class="txt"><p class="sub">It covers lesson 4-3 and Qureo chapters 43 to 45. '
    'At the end it shows you, section by section, which parts to read again.</p>'
    '<p class="sub mono" style="margin-top:.7rem;font-size:clamp(12px,1.3vw,17px)">'
    '<a id="quizLink" href="../quiz/"></a></p></div>'
    '</div>',
    ar("امتحان على الدرس 4-3 والفصول من 43 لـ 45 على المنصة. في الآخر هيوضحلك انت ضعيف في أنهي جزء بالظبط.")))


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

/* lecture 14's drawings */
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
/* labels and button rows, as lectures 9-13 */
.tlbl{font-size:clamp(12px,1.25vw,16px); font-weight:600; color:var(--soft); margin-bottom:.3rem}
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
/* the -/+ number setters (lecture 12's candies), used by the box model */
.cdctl{display:flex; gap:1rem 2rem; flex-wrap:wrap; margin:.4rem 0 .7rem}
.cdset{display:flex; align-items:center; gap:.45rem; font-weight:600; color:var(--soft); font-size:clamp(13px,1.4vw,18px)}
.cdset button{font:inherit; font-weight:700; width:2.2em; height:2.2em; border-radius:50%; border:2px solid var(--line); background:#fff; color:var(--ink); cursor:pointer}
.cdset b{min-width:2em; text-align:center; font:700 clamp(18px,2.2vw,28px) "JetBrains Mono",monospace; color:var(--ink)}
/* the live HTML editor, as lecture 11 */
.live{display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:clamp(12px,1.8vw,24px); margin-top:.7rem; align-items:start}
@media(max-width:760px){.live{grid-template-columns:1fr}}
.live textarea{width:100%; font-family:"JetBrains Mono",monospace; font-size:clamp(12px,1.3vw,16px); line-height:1.5; background:var(--ink); color:#E6EDF3; border:0; border-radius:12px; padding:.8rem; resize:vertical; tab-size:2; font-variant-ligatures:none}
.live iframe{width:100%; height:clamp(180px,38vh,340px); background:#fff; border:2px solid var(--line); border-radius:12px}
/* read the numbers */
.stx{max-width:940px}
.stb button.stnew{border-style:dashed}
.stgrid{display:grid; gap:.3rem; background:#fff; border:2px solid var(--line); border-radius:14px; padding:clamp(8px,1.1vw,14px)}
.strow{display:flex; align-items:center; gap:.35rem; flex-wrap:wrap; border-radius:8px; padding:.15rem .4rem; font-size:clamp(12px,1.3vw,16px); transition:background .3s,box-shadow .3s}
.stl{min-width:4.6em; font-weight:600; color:var(--soft)}
.stc{border:1.5px solid var(--line); background:#F3F4F6; border-radius:6px; padding:.05em .55em; color:var(--ink); animation:revealPop .4s cubic-bezier(.2,.8,.3,1.1) both}
.stc.pay{border-color:var(--gold); background:var(--gold-pale)}
.stg{color:#1F5C36; font-size:.9em; margin-left:.3rem}
.stx[data-s="pv"] .stc{border-color:var(--teal); background:var(--teal-pale); color:var(--teal); font-weight:700}
.stx[data-s="bounce"] .strow.one{background:var(--gold-pale); box-shadow:inset 4px 0 0 var(--gold)}
.stx[data-s="cvr"] .strow.goal{background:#E3F4E8; box-shadow:inset 4px 0 0 #2D7A4B}
.stsum{display:flex; gap:.6rem 1.6rem; flex-wrap:wrap; margin-top:.6rem; font-size:clamp(13px,1.45vw,19px)}
.stsum b{color:var(--soft); font-weight:600}
.stsum i{font:700 1.15em "JetBrains Mono",monospace; font-style:normal; color:#fff; background:var(--ink); border-radius:8px; padding:.05em .55em}
/* spot the problem */
.hu{max-width:900px}
.hupage{position:relative; background:#fff; border:2px solid var(--line); border-radius:14px; padding:clamp(10px,1.4vw,18px); display:grid; gap:.55rem; font-size:clamp(13px,1.4vw,18px)}
.hut{font:600 1.25em/1.2 Fraunces,serif; color:var(--ink)}
.hurow,.hustat{position:relative; display:flex; align-items:center; gap:.7rem; flex-wrap:wrap; border-radius:10px; padding:.3rem .5rem}
.hul{min-width:9.5em; color:var(--soft); font-weight:600}
.hufield{flex:1; min-width:8em; border:2px solid var(--line); border-radius:8px; padding:.25em .6em; color:var(--ink)}
.hubtn{font:inherit; font-weight:700; border-radius:20px; padding:.3em 1.1em; cursor:pointer; background:var(--teal); color:#fff; border:2px solid var(--teal)}
.hupage .hn2{background:#C9CED6; border-color:#C9CED6; color:#4B5563; border-radius:2px; font-weight:400; font-size:.85em}
.hn2 .af{display:none}
.hupage .hdel{background:var(--teal); border-color:var(--teal)}
.hustat{min-height:2.2em; color:var(--ink); font-weight:700}
.hudot{position:absolute; right:-.6rem; top:-.5rem; width:1.6em; height:1.6em; border-radius:50%; background:var(--gold); color:#fff; font:700 .8em/1.6em Inter,sans-serif; font-style:normal; text-align:center}
.hupage .flag{animation:huFlag 1.2s ease-out; box-shadow:0 0 0 3px var(--gold)}
@keyframes huFlag{0%{box-shadow:0 0 0 0 var(--gold)} 30%{box-shadow:0 0 0 8px var(--gold-pale)} 100%{box-shadow:0 0 0 3px var(--gold)}}
.hupage.fixed .hn2{background:var(--teal); border-color:var(--teal); color:#fff; border-radius:20px; font-weight:700; font-size:1em}
.hupage.fixed .hn2 .b4{display:none}
.hupage.fixed .hn2 .af{display:inline}
.hupage.fixed .hdel{margin-left:auto; background:#fff; color:var(--wrong); border-color:var(--wrong); font-weight:600}
.hupage.fixed .hustat{color:#1F5C36}
/* the box model */
.boxm{max-width:940px}
.bmrow{display:grid; grid-template-columns:minmax(0,1.3fr) minmax(0,1fr); gap:clamp(12px,1.8vw,24px); align-items:start}
@media(max-width:760px){.bmrow{grid-template-columns:1fr}}
.bmstage{background:#fff; border:2px solid var(--line); border-radius:14px; padding:12px}
.bmm{background:repeating-linear-gradient(45deg,var(--gold-pale),var(--gold-pale) 6px,#fff 6px,#fff 12px); border:1.5px dashed var(--gold); transition:padding .3s}
.bmc{background:var(--teal-pale); border:4px solid var(--teal); border-radius:8px; transition:padding .3s,border-width .3s}
.bmx{background:#fff; border:1.5px solid var(--line); border-radius:4px; padding:.5em .8em; text-align:center; font-weight:700; color:var(--ink); font-size:clamp(14px,1.5vw,19px)}
.bmnext{border:2px solid var(--line); border-radius:8px; padding:.4em .8em; text-align:center; color:var(--soft); background:#F3F4F6}
.boxm .bmcode{margin-top:0; font-size:clamp(13px,1.5vw,19px)}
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
BASE = "scripts/lecture14_slides_base.html"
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
LECTURE_JS = '/* ---- lecture 14\'s demos -----------------------------------------------------\n   .pick: lecture 12\'s pick game, its question and hint read from data- attributes\n   (qualitative or quantitative; which heuristic).\n   .stx: read the numbers -- a day of visits to a bookshop; PV, bounce rate\n   and CVR worked out from them. "Another day" makes a new random day.\n   .hu: spot the problem -- a booking form with one problem per heuristic\n   (consistency, error prevention, visibility of system status), before and\n   after the fixes.\n   .boxm: the box model -- padding, border and margin, and the CSS beside it.\n   .live: lecture 11\'s live HTML editor; its preview is a sandboxed frame, so\n   nothing typed can run a script. Keys and swipes inside a demo stay there,\n   so typing a space or pressing a button does not also turn the slide. */\n(function(){\n  if(!document.querySelectorAll) return;\n  function keep(el){\n    [\'keydown\', \'touchstart\', \'touchend\'].forEach(function(ev){\n      el.addEventListener(ev, function(e){\n        var t = e.target && e.target.tagName;\n        if(ev !== \'keydown\' || t === \'TEXTAREA\' || (t === \'BUTTON\' && (e.key === \' \' || e.key === \'Enter\'))) e.stopPropagation();\n      }, {passive: true});\n    });\n  }\n  /* In an Arabic (right-to-left) line, \'n % 2 === 0\' can show mirrored.\n     Each run of code is wrapped in a left-to-right isolate (U+2066 ... U+2069)\n     so it reads exactly as typed. */\n  function iso(t){\n    return String(t || \'\').replace(/[A-Za-z0-9_"\'(][A-Za-z0-9_ .,*+\\-<>=!%"\'()\\/]*[A-Za-z0-9_"\')]/g, function(m){\n      return /[<>=*+%]/.test(m) ? \'\u2066\' + m + \'\u2069\' : m;\n    });\n  }\n  function note(box, en, ar){\n    var n = box.querySelector(\'.lnote\');\n    if(!n) return;\n    n.querySelector(\'.en\').textContent = en;\n    n.querySelector(\'.ar\').textContent = iso(ar);\n  }\n\n  /* ---- a pick game: a situation, a row of choices ---- */\n  document.querySelectorAll(\'.pick\').forEach(function(box){\n    var R = JSON.parse(box.getAttribute(\'data-rounds\'));\n    var ASK = [box.getAttribute(\'data-ask\'), box.getAttribute(\'data-askar\')];\n    var HINT = [box.getAttribute(\'data-hint\'), box.getAttribute(\'data-hintar\')];\n    var UNIT = box.getAttribute(\'data-unit\') || \'Question\';\n    var btns = box.querySelectorAll(\'.pkb button\'), nx = box.querySelector(\'.pknext\');\n    var i = 0, score = 0, tried = false, done = false;\n    function fb(e, a){\n      var p = box.querySelector(\'.pkfb\');\n      p.querySelector(\'.en\').textContent = e;\n      p.querySelector(\'.ar\').textContent = iso(a);\n    }\n    function scoreline(){ box.querySelector(\'.pkscore\').textContent = \'Right first time: \' + score; }\n    function show(){\n      var r = R[i];\n      done = false; tried = false;\n      box.querySelector(\'.pkn\').textContent = UNIT + \' \' + (i + 1) + \' of \' + R.length;\n      box.querySelector(\'.pkq .en\').textContent = r.q;\n      box.querySelector(\'.pkq .ar\').textContent = iso(r.qa);\n      btns.forEach(function(b){ b.classList.remove(\'ok\', \'no\'); b.disabled = false; });\n      nx.disabled = true;\n      scoreline();\n      fb(ASK[0], ASK[1]);\n    }\n    btns.forEach(function(b){\n      b.addEventListener(\'click\', function(){\n        if(done) return;\n        var r = R[i];\n        if(b.getAttribute(\'data-k\') === r.a){\n          done = true;\n          if(!tried) score++;\n          btns.forEach(function(x){ if(x.getAttribute(\'data-k\') === r.a) x.classList.add(\'ok\'); x.disabled = true; });\n          scoreline();\n          if(i === R.length - 1) fb(\'Yes! \' + r.why + \' Finished: \' + score + \' of \' + R.length + \' right first time.\',\n                                    r.whya + \' خلصت: \' + score + \' من \' + R.length + \' صح من أول مرة.\');\n          else { fb(\'Yes! \' + r.why, r.whya); nx.disabled = false; }\n        } else {\n          tried = true;\n          b.classList.add(\'no\'); b.disabled = true;\n          fb(HINT[0], HINT[1]);\n        }\n      });\n    });\n    nx.addEventListener(\'click\', function(){ if(i < R.length - 1){ i++; show(); } });\n    box.querySelector(\'.pkagain\').addEventListener(\'click\', function(){ i = 0; score = 0; show(); });\n    keep(box);\n    show();\n  });\n\n  /* ---- read the numbers: PV, bounce rate, CVR ---- */\n  var DAY1 = [[\'Home\'], [\'Home\', \'Book\', \'Cart\', \'Pay\'], [\'Book\'], [\'Home\', \'Book\'], [\'Home\', \'Book\', \'Cart\'],\n              [\'Home\'], [\'Home\', \'Book\', \'Book\', \'Cart\', \'Pay\'], [\'Book\', \'Cart\'], [\'Home\'], [\'Home\', \'Book\']];\n  var ORDER = [\'Home\', \'Book\', \'Cart\', \'Pay\'];\n  function randomDay(){\n    var day = [];\n    for(var v = 0; v < 10; v++){\n      var n = [1, 1, 1, 2, 2, 3, 3, 4, 5][Math.floor(Math.random() * 9)];\n      var idx = Math.random() < 0.75 ? 0 : 1, pages = [ORDER[idx]];\n      while(pages.length < n && idx < 3){\n        if(Math.random() < 0.8) idx++;\n        pages.push(ORDER[idx]);\n      }\n      day.push(pages);\n    }\n    return day;\n  }\n  document.querySelectorAll(\'.stx\').forEach(function(box){\n    var day = DAY1, grid = box.querySelector(\'.stgrid\');\n    function pct(a, b){ return Math.round(a / b * 100) + \'%\'; }\n    function draw(){\n      grid.innerHTML = \'\';\n      day.forEach(function(pages, k){\n        var row = document.createElement(\'div\'); row.className = \'strow\';\n        if(pages.length === 1) row.classList.add(\'one\');\n        if(pages.indexOf(\'Pay\') !== -1) row.classList.add(\'goal\');\n        var lab = document.createElement(\'span\'); lab.className = \'stl\'; lab.textContent = \'Visit \' + (k + 1); row.appendChild(lab);\n        pages.forEach(function(p, j){\n          var c = document.createElement(\'span\'); c.className = \'stc\' + (p === \'Pay\' ? \' pay\' : \'\');\n          c.textContent = p; c.style.animationDelay = (k * 60 + j * 40) + \'ms\'; row.appendChild(c);\n        });\n        if(pages.indexOf(\'Pay\') !== -1){ var g = document.createElement(\'b\'); g.className = \'stg\'; g.textContent = \'✓ bought\'; row.appendChild(g); }\n        grid.appendChild(row);\n      });\n      box.querySelectorAll(\'.stv\').forEach(function(v){ v.textContent = \'?\'; });\n      box.setAttribute(\'data-s\', \'\');\n    }\n    function set(s){\n      var pv = 0, one = 0, goal = 0;\n      day.forEach(function(p){ pv += p.length; if(p.length === 1) one++; if(p.indexOf(\'Pay\') !== -1) goal++; });\n      box.setAttribute(\'data-s\', s);\n      box.querySelectorAll(\'.stb button\').forEach(function(b){ b.classList.toggle(\'on\', b.getAttribute(\'data-s\') === s); });\n      if(s === \'pv\'){\n        box.querySelector(\'.stv[data-v="pv"]\').textContent = pv;\n        note(box, \'PV counts every page view, repeats too: \' + day.map(function(p){ return p.length; }).join(\' + \') + \' = \' + pv + \'. It is not the number of people.\',\n             \'PV بيعدّ كل مرة صفحة اتشافت، حتى لو اتكررت: المجموع \' + pv + \'. ومش هو عدد الناس.\');\n      } else if(s === \'bounce\'){\n        box.querySelector(\'.stv[data-v="bounce"]\').textContent = pct(one, day.length);\n        note(box, one + \' of the \' + day.length + \' visits ended after the first page: bounce rate = \' + one + \' ÷ \' + day.length + \' = \' + pct(one, day.length) + \'. (The book’s simple definition; each analytics tool defines it its own way.)\',\n             one + \' من \' + day.length + \' زيارات خلصت بعد أول صفحة: معدل الارتداد = \' + pct(one, day.length) + \'. (ده التعريف المبسّط؛ وكل أداة تحليل ليها تعريفها.)\');\n      } else if(s === \'cvr\'){\n        box.querySelector(\'.stv[data-v="cvr"]\').textContent = pct(goal, day.length);\n        note(box, goal + \' of the \' + day.length + \' visits reached the goal, Pay: CVR = \' + goal + \' ÷ \' + day.length + \' = \' + pct(goal, day.length) + \'. Here we count per visit; always say what you divided by.\',\n             goal + \' من \' + day.length + \' زيارات وصلت للهدف (Pay): معدل التحويل = \' + pct(goal, day.length) + \'. هنا بنحسب على عدد الزيارات؛ ولازم تقول قسمت على إيه.\');\n      }\n    }\n    box.querySelectorAll(\'.stb button\').forEach(function(b){\n      b.addEventListener(\'click\', function(){\n        var s = b.getAttribute(\'data-s\');\n        if(s === \'new\'){\n          day = randomDay(); draw();\n          box.querySelectorAll(\'.stb button\').forEach(function(x){ x.classList.remove(\'on\'); });\n          note(box, \'A new day. Work out PV, the bounce rate and CVR yourself first, then press each button to check.\',\n               \'يوم جديد. احسب PV ومعدل الارتداد ومعدل التحويل بنفسك الأول، وبعدين دوس على كل زرار وتأكد.\');\n        } else set(s);\n      });\n    });\n    keep(box);\n    draw();\n    note(box, \'Ten visits to a small online bookshop. Each grey box is one page viewed. Press PV, then Bounce rate, then CVR.\',\n         \'عشر زيارات لمكتبة صغيرة أونلاين. كل مربع رمادي صفحة اتشافت. دوس PV، وبعدين معدل الارتداد، وبعدين معدل التحويل.\');\n  });\n\n  /* ---- spot the problem: three heuristics ---- */\n  var HU = {\n    1: [\'Problem 1 · Consistency: the same kind of button looks and reads differently — “Next” in step 1, a grey “continue” in step 2. Fix: one style and one word everywhere.\',\n        \'المشكلة 1 · الاتساق: نفس نوع الزرار شكله وكلامه مختلفين — Next في الخطوة 1، و continue رمادي في الخطوة 2. الحل: نفس الشكل ونفس الكلمة في كل مكان.\'],\n    2: [\'Problem 2 · Error prevention: “Delete my booking” sits right next to Book, in the same colour, and deletes at once. Fix: move it away, make it look different, and ask first.\',\n        \'المشكلة 2 · منع الأخطاء: «امسح الحجز» جنب Book على طول، بنفس اللون، وبيمسح على طول. الحل: نبعده، ونغيّر شكله، ونسأل الأول.\'],\n    3: [\'Problem 3 · Visibility of system status: after Book, nothing shows what happened. Fix: show “Booking…”, then “✓ Booked”.\',\n        \'المشكلة 3 · وضوح حالة النظام: بعد Book، مفيش حاجة بتقول إيه اللي حصل. الحل: نعرض «جاري الحجز…» وبعدين «✓ اتحجز».\']\n  };\n  document.querySelectorAll(\'.hu\').forEach(function(box){\n    var page = box.querySelector(\'.hupage\'), msg = box.querySelector(\'.hsmsg\'), after = false, t = null;\n    function mode(m){\n      after = m === \'after\';\n      page.classList.toggle(\'fixed\', after);\n      box.querySelectorAll(\'.hub button[data-m]\').forEach(function(b){ b.classList.toggle(\'on\', b.getAttribute(\'data-m\') === m); });\n      if(t){ clearTimeout(t); t = null; }\n      msg.textContent = \'\';\n      if(after) note(box, \'After the fixes: one button style, Delete kept apart and asking first, and a message after Book. Press Book.\',\n                     \'بعد التصليح: زرار بشكل واحد، وزرار المسح بعيد وبيسأل الأول، ورسالة بعد Book. دوس Book.\');\n      else note(box, \'An expert checks this form against three rules. Press Book, and press Problem 1, 2 and 3.\',\n                \'خبير بيراجع النموذج ده بتلات قواعد. دوس Book، ودوس على Problem 1 و 2 و 3.\');\n    }\n    function flag(p){\n      box.querySelectorAll(\'[data-p]\').forEach(function(el){\n        if(el.tagName === \'BUTTON\') el.classList.toggle(\'on\', el.getAttribute(\'data-p\') === p);\n        else { el.classList.remove(\'flag\'); if(el.getAttribute(\'data-p\') === p){ void el.offsetWidth; el.classList.add(\'flag\'); } }\n      });\n    }\n    box.querySelectorAll(\'.hub button\').forEach(function(b){\n      b.addEventListener(\'click\', function(){\n        if(b.getAttribute(\'data-m\')) { mode(b.getAttribute(\'data-m\')); flag(\'\'); return; }\n        var p = b.getAttribute(\'data-p\');\n        flag(p); note(box, HU[p][0], HU[p][1]);\n      });\n    });\n    box.querySelector(\'.hbook\').addEventListener(\'click\', function(){\n      if(t){ clearTimeout(t); t = null; }\n      if(!after){ msg.textContent = \'\'; note(box, \'You pressed Book. Did it work? Nothing on the screen says so.\', \'دوست Book. هو اتحجز؟ مفيش حاجة على الشاشة بتقول.\'); return; }\n      msg.textContent = \'⏳ Booking…\';\n      t = setTimeout(function(){ msg.textContent = \'✓ Booked: Sunday, 10 am\'; }, 900);\n      note(box, \'Now the screen says what is happening, then that it worked.\', \'دلوقتي الشاشة بتقول بيحصل إيه، وبعدين إن الحجز تم.\');\n    });\n    box.querySelector(\'.hdel\').addEventListener(\'click\', function(){\n      if(t){ clearTimeout(t); t = null; }\n      if(!after){ msg.textContent = \'✗ Your booking was deleted.\'; note(box, \'One slip of the finger, and the booking is gone — with no question.\', \'غلطة صباع واحدة، والحجز اتمسح — من غير ما يسأل.\'); return; }\n      msg.textContent = \'⚠ Are you sure you want to delete your booking? (Yes / No)\';\n      note(box, \'Now it asks first, and it looks different and sits apart from Book.\', \'دلوقتي بيسأل الأول، وشكله مختلف وبعيد عن Book.\');\n    });\n    keep(box);\n    mode(\'before\');\n  });\n\n  /* ---- the box model ---- */\n  document.querySelectorAll(\'.boxm\').forEach(function(box){\n    var v = { pad: +box.getAttribute(\'data-pad\'), bor: +box.getAttribute(\'data-bor\'), mar: +box.getAttribute(\'data-mar\') };\n    var LIM = { pad: [0, 40, 4], bor: [0, 12, 2], mar: [0, 40, 4] };\n    var SAY = {\n      pad: [\'padding: space inside the border, around the content.\', \'padding: مسافة جوه الإطار، حوالين المحتوى.\'],\n      bor: [\'border: the line around the padding.\', \'border: الخط اللي حوالين الـ padding.\'],\n      mar: [\'margin: space outside the border. It pushes the next box away.\', \'margin: مسافة بره الإطار. بتبعد الصندوق اللي جنبه.\']\n    };\n    function draw(){\n      var m = box.querySelector(\'.bmm\'), c = box.querySelector(\'.bmc\');\n      m.style.padding = v.mar + \'px\';\n      c.style.padding = v.pad + \'px\';\n      c.style.borderWidth = v.bor + \'px\';\n      [\'pad\', \'bor\', \'mar\'].forEach(function(k){ box.querySelector(\'.bm-\' + k).textContent = v[k]; });\n      box.querySelector(\'.bmcode\').textContent = \'.card {\\n  padding: \' + v.pad + \'px;\\n  border: \' + v.bor + \'px solid;\\n  margin: \' + v.mar + \'px;\\n}\';\n    }\n    box.querySelectorAll(\'[data-d]\').forEach(function(b){\n      b.addEventListener(\'click\', function(){\n        var d = b.getAttribute(\'data-d\'), k = d.slice(0, 3), up = d.slice(3) === \'+\', L = LIM[k];\n        v[k] = Math.max(L[0], Math.min(L[1], v[k] + (up ? L[2] : -L[2])));\n        draw(); note(box, SAY[k][0], SAY[k][1]);\n      });\n    });\n    keep(box);\n    draw();\n    note(box, \'Change padding, border and margin. Watch the box, and the CSS beside it.\', \'غيّر الـ padding والـ border والـ margin. بص على الصندوق، والـ CSS اللي جنبه.\');\n  });\n\n  /* ---- the live editor: HTML and CSS, in a sandboxed frame ---- */\n  /* <base href="about:srcdoc">: a link such as #books then scrolls inside the\n     preview. Without it the preview takes the deck\'s own address, and the link\n     loads the whole deck into the frame. */\n  var BASE = \'<base href="about:srcdoc"><style>body{font:16px/1.5 Inter,Arial,sans-serif;margin:12px;color:#16233F}</style>\';\n  document.querySelectorAll(\'.live\').forEach(function(box){\n    var ta = box.querySelector(\'textarea\'), fr = box.querySelector(\'iframe\'), timer = null;\n    function draw(){ fr.srcdoc = BASE + ta.value; }\n    ta.addEventListener(\'input\', function(){\n      if(timer) clearTimeout(timer);\n      timer = setTimeout(draw, 250);\n    });\n    /* Tab types two spaces, as in a code editor, instead of leaving the box */\n    ta.addEventListener(\'keydown\', function(e){\n      if(e.key !== \'Tab\') return;\n      e.preventDefault();\n      var a = ta.selectionStart, b = ta.selectionEnd;\n      ta.value = ta.value.slice(0, a) + \'  \' + ta.value.slice(b);\n      ta.selectionStart = ta.selectionEnd = a + 2;\n      if(timer) clearTimeout(timer);\n      timer = setTimeout(draw, 250);\n    });\n    box.querySelector(\'.lreset\').addEventListener(\'click\', function(){ ta.value = ta.defaultValue; draw(); });\n    keep(box);\n    draw();\n  });\n})();'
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

