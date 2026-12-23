# --------------------------------------------------------------------------
# diagrams -- one per chapter, copied unchanged from the chapter revisions'
# content.py (which copied them from the teaching lectures), each the picture
# that its chapter's exam question explains. Names and element ids carry a
# chapter prefix (C1_, c1-), so two diagrams' arrow markers cannot collide on
# one page. The booklet reads these out of this file.
# --------------------------------------------------------------------------

# chapter 1, from tools/revision1/content.py (NESTED)
C1_NESTED = '''
<svg viewBox="0 0 860 300" role="img" aria-label="AI contains machine learning, which contains deep learning, which contains generative AI">
  <rect x="20" y="20" width="820" height="260" rx="16" fill="var(--teal)" opacity=".07" stroke="var(--teal)" stroke-width="2.5"><animate attributeName="opacity" values=".07;.20;.07" dur="8s" begin="0s" repeatCount="indefinite"/></rect>
  <text x="40" y="48" font-size="15" font-weight="600" fill="var(--teal)">AI</text>
  <text x="40" y="68" font-size="11" fill="var(--soft)">intelligent behaviour on a computer</text>

  <rect x="150" y="56" width="670" height="204" rx="14" fill="var(--teal)" opacity=".10" stroke="var(--teal)" stroke-width="2"><animate attributeName="opacity" values=".10;.24;.10" dur="8s" begin="2s" repeatCount="indefinite"/></rect>
  <text x="170" y="84" font-size="14" font-weight="600" fill="var(--teal)">Machine learning</text>
  <text x="170" y="103" font-size="11" fill="var(--soft)">learns from data</text>

  <rect x="300" y="92" width="500" height="148" rx="12" fill="var(--teal)" opacity=".14" stroke="var(--teal)" stroke-width="2"><animate attributeName="opacity" values=".14;.30;.14" dur="8s" begin="4s" repeatCount="indefinite"/></rect>
  <text x="320" y="120" font-size="14" font-weight="600" fill="var(--teal)">Deep learning</text>
  <text x="320" y="139" font-size="11" fill="var(--soft)">neural networks</text>

  <rect x="470" y="128" width="310" height="92" rx="10" fill="var(--gold)" opacity=".20" stroke="var(--gold)" stroke-width="2.5"><animate attributeName="opacity" values=".20;.42;.20" dur="8s" begin="6s" repeatCount="indefinite"/></rect>
  <text x="492" y="156" font-size="14" font-weight="600" fill="#8A6420">Generative AI</text>
  <text x="492" y="175" font-size="11" fill="var(--soft)">makes new text, images, audio</text>
  <text x="492" y="196" font-size="10.5" fill="var(--soft)">e.g. ChatGPT</text>

  <text x="40" y="272" font-size="11.5" fill="var(--soft)">each box is inside the one before it &#8212; not beside it</text>
</svg>'''

# chapter 2, from tools/revision2/content.py (HANDSHAKE)
C2_HANDSHAKE = '''
<svg viewBox="0 0 900 360" role="img" aria-label="HTTPS in three stages: the server sends its certificate and public key, the browser sends a common key locked with that public key, then data flows locked with the common key">
  <rect x="20" y="10" width="170" height="52" rx="10" fill="#fff" stroke="var(--ink)" stroke-width="2"/>
  <text x="105" y="43" text-anchor="middle" font-size="18" font-weight="700" fill="var(--ink)">Browser</text>
  <rect x="710" y="10" width="170" height="52" rx="10" fill="var(--ink)"/>
  <text x="795" y="43" text-anchor="middle" font-size="18" font-weight="700" fill="#fff">Web server</text>
  <line x1="105" y1="62" x2="105" y2="350" stroke="var(--line)" stroke-width="2" stroke-dasharray="5 6"/>
  <line x1="795" y1="62" x2="795" y2="350" stroke="var(--line)" stroke-width="2" stroke-dasharray="5 6"/>

  <circle cx="40" cy="112" r="15" fill="var(--teal)"/><text x="40" y="118" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">1</text>
  <text x="450" y="94" text-anchor="middle" font-size="16" font-weight="700" fill="var(--ink)">digital certificate + public key</text>
  <line x1="780" y1="112" x2="124" y2="112" stroke="var(--gold)" stroke-width="3"/>
  <polygon points="118,112 130,105 130,119" fill="var(--gold)"/>
  <text x="450" y="138" text-anchor="middle" font-size="14" fill="var(--soft)">the browser checks the certificate with a certificate authority (CA)</text>

  <circle cx="40" cy="202" r="15" fill="var(--teal)"/><text x="40" y="208" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">2</text>
  <text x="450" y="184" text-anchor="middle" font-size="16" font-weight="700" fill="var(--ink)">common key, locked with the server&#8217;s public key</text>
  <line x1="120" y1="202" x2="776" y2="202" stroke="var(--gold)" stroke-width="3"/>
  <polygon points="782,202 770,195 770,209" fill="var(--gold)"/>
  <text x="450" y="228" text-anchor="middle" font-size="14" fill="var(--soft)">the server unlocks it with its private key &#8212; now both have the common key</text>

  <circle cx="40" cy="292" r="15" fill="var(--teal)"/><text x="40" y="298" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">3</text>
  <text x="450" y="274" text-anchor="middle" font-size="16" font-weight="700" fill="var(--ink)">data, locked with the shared common key</text>
  <line x1="124" y1="292" x2="776" y2="292" stroke="var(--teal)" stroke-width="3"/>
  <polygon points="118,292 130,285 130,299" fill="var(--teal)"/><polygon points="782,292 770,285 770,299" fill="var(--teal)"/>
  <text x="450" y="318" text-anchor="middle" font-size="14" fill="var(--soft)">fast, in both directions, for the rest of the session</text>

  <rect x="230" y="334" width="190" height="22" rx="6" fill="var(--gold)" opacity=".25"/>
  <text x="325" y="350" text-anchor="middle" font-size="14" font-weight="600" fill="var(--ink)">1&#8211;2 public-key</text>
  <rect x="480" y="334" width="190" height="22" rx="6" fill="var(--teal)" opacity=".18"/>
  <text x="575" y="350" text-anchor="middle" font-size="14" font-weight="600" fill="var(--ink)">3 common-key</text>
</svg>'''

# chapter 3, from tools/revision3/content.py (TIERS)
C3_TIERS = '''
<svg viewBox="0 0 900 250" role="img" aria-label="The three tiers of a web application: the frontend, the backend and the database. A request goes from the frontend to the backend to the database, and the reply comes back the other way">
  <g font-size="15" text-anchor="middle">
    <rect x="20" y="40" width="230" height="150" rx="14" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="135" y="88" font-size="30">&#128187;</text>
    <text x="135" y="122" font-size="20" font-weight="700" fill="var(--ink)">Frontend</text>
    <text x="135" y="146" fill="var(--soft)">runs on the browser</text>
    <text x="135" y="170" font-weight="600" fill="var(--teal)">shows and collects</text>
    <rect x="335" y="40" width="230" height="150" rx="14" fill="#fff" stroke="var(--gold)" stroke-width="3"/>
    <text x="450" y="88" font-size="30">&#9881;</text>
    <text x="450" y="122" font-size="20" font-weight="700" fill="var(--ink)">Backend</text>
    <text x="450" y="146" fill="var(--soft)">runs on the server</text>
    <text x="450" y="170" font-weight="600" fill="var(--gold)">decides and processes</text>
    <rect x="650" y="40" width="230" height="150" rx="14" fill="#fff" stroke="var(--ink)" stroke-width="3"/>
    <text x="765" y="88" font-size="30">&#128451;</text>
    <text x="765" y="122" font-size="20" font-weight="700" fill="var(--ink)">Database</text>
    <text x="765" y="146" fill="var(--soft)">organizes the data</text>
    <text x="765" y="170" font-weight="600" fill="var(--ink)">stores and retrieves</text>
    <line x1="256" y1="92" x2="322" y2="92" stroke="var(--teal)" stroke-width="3"/><polygon points="330,92 318,85 318,99" fill="var(--teal)"/>
    <line x1="571" y1="92" x2="637" y2="92" stroke="var(--teal)" stroke-width="3"/><polygon points="645,92 633,85 633,99" fill="var(--teal)"/>
    <line x1="329" y1="140" x2="264" y2="140" stroke="var(--gold)" stroke-width="3"/><polygon points="256,140 268,133 268,147" fill="var(--gold)"/>
    <line x1="644" y1="140" x2="579" y2="140" stroke="var(--gold)" stroke-width="3"/><polygon points="571,140 583,133 583,147" fill="var(--gold)"/>
    <text x="293" y="80" font-size="14" fill="var(--teal)">request</text>
    <text x="293" y="164" font-size="14" fill="var(--gold)">reply</text>
    <text x="608" y="80" font-size="14" fill="var(--teal)">request</text>
    <text x="608" y="164" font-size="14" fill="var(--gold)">reply</text>
    <text x="450" y="232" font-weight="600" fill="var(--ink)">three tiers cooperating = one web application</text>
  </g>
</svg>'''

# chapter 4, from tools/revision4/content.py (PDCA)
C4_PDCA = '''
<svg viewBox="0 0 900 310" role="img" aria-label="The PDCA cycle: Plan, Do, Check and Act, repeated in a loop so the site improves a little each time">
  <defs>
    <marker id="c4-pdA" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--teal)"/></marker>
  </defs>
  <g font-size="15" text-anchor="middle">
    <circle cx="450" cy="155" r="58" fill="var(--gold-pale)" stroke="var(--gold)" stroke-width="3"/>
    <text x="450" y="152" font-size="20" font-weight="700" fill="var(--ink)">repeat</text>
    <text x="450" y="176" fill="var(--soft)">a little better</text>
    <rect x="325" y="8" width="250" height="64" rx="12" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="450" y="34" font-size="19" font-weight="700" fill="var(--ink)">Plan</text>
    <text x="450" y="58" fill="var(--soft)">set a goal: bounce rate &#8722;10%</text>
    <rect x="630" y="123" width="250" height="64" rx="12" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="755" y="149" font-size="19" font-weight="700" fill="var(--ink)">Do</text>
    <text x="755" y="173" fill="var(--soft)">change the home page</text>
    <rect x="325" y="238" width="250" height="64" rx="12" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="450" y="264" font-size="19" font-weight="700" fill="var(--ink)">Check</text>
    <text x="450" y="288" fill="var(--soft)">measure the bounce rate again</text>
    <rect x="20" y="123" width="250" height="64" rx="12" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="145" y="149" font-size="19" font-weight="700" fill="var(--ink)">Act</text>
    <text x="145" y="173" fill="var(--soft)">keep it, or plan the next change</text>
    <path class="go" d="M580,40 Q720,45 752,117" stroke="var(--teal)" stroke-width="3" fill="none" marker-end="url(#c4-pdA)"/>
    <path class="go" d="M756,192 Q745,262 582,270" stroke="var(--teal)" stroke-width="3" fill="none" marker-end="url(#c4-pdA)"/>
    <path class="go" d="M320,270 Q158,262 146,193" stroke="var(--teal)" stroke-width="3" fill="none" marker-end="url(#c4-pdA)"/>
    <path class="go" d="M146,118 Q170,45 318,40" stroke="var(--teal)" stroke-width="3" fill="none" marker-end="url(#c4-pdA)"/>
  </g>
</svg>'''


# None in a revision deck: every slide is full width.
VIZ = {}
VIZ_USED = []


# ---------------- the revision data ----------------
# data.py beside this file picks, for each chapter, from the four chapter
# revisions' own data; the deck, the booklet and the flashcards all read it.
import importlib.util as _ilu, os as _os, html as _html, json as _json
_spec = _ilu.spec_from_file_location("revalldata", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "tools", "revisionall", "data.py"))
D = _ilu.module_from_spec(_spec); _spec.loader.exec_module(D)


def cards(terms):
    """Flashcards: the term on the front, the definition on the back.
    'I knew it' takes the card out; 'Not yet' sends it to the back of the
    pile. script.js (added to the page's own script) plays them."""
    data = _html.escape(_json.dumps([list(t) for t in terms], ensure_ascii=False), quote=True)
    return ('<div class="rise fcards" data-cards="%s">'
            '<div class="fcard" role="button" tabindex="0" aria-label="Flip the card">'
            '<div class="ff"></div><div class="fb"><span class="en"></span><span class="ar" dir="rtl"></span></div></div>'
            '<p class="fprog"></p>'
            '<div class="tbtns"><button type="button" class="fl">Flip &#8635;</button>'
            '<button type="button" class="alt kn">&#10003; I knew it</button>'
            '<button type="button" class="alt ny">&#8634; Not yet</button>'
            '<button type="button" class="alt rs">Start again</button></div></div>' % data)
