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
