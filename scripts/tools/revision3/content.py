# --------------------------------------------------------------------------
# diagrams -- inline SVG, reused from lectures 9, 10 and 11, so the
# revision shows the picture each lesson was taught with; FLOW6 (3-1) and
# CODES (3-2) are new, drawn from the book's own lists. The booklet reads
# these out of this file.
# --------------------------------------------------------------------------

TIERS = '''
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

FLOW6 = '''
<svg viewBox="0 0 900 290" role="img" aria-label="A product search, step by step: the user types keywords, the frontend sends them to the backend, the backend searches the database, the database returns the matching products, the backend returns organized results, and the frontend shows them">
  <g font-size="15" text-anchor="middle">
    <text x="38" y="112" font-size="34">&#129489;</text>
    <text x="38" y="146" fill="var(--soft)">user</text>
    <rect x="110" y="60" width="190" height="130" rx="14" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="205" y="102" font-size="28">&#128187;</text>
    <text x="205" y="136" font-size="19" font-weight="700" fill="var(--ink)">Frontend</text>
    <text x="205" y="164" fill="var(--soft)">the screen</text>
    <rect x="390" y="60" width="190" height="130" rx="14" fill="#fff" stroke="var(--gold)" stroke-width="3"/>
    <text x="485" y="102" font-size="28">&#9881;</text>
    <text x="485" y="136" font-size="19" font-weight="700" fill="var(--ink)">Backend</text>
    <text x="485" y="164" fill="var(--soft)">the server</text>
    <rect x="670" y="60" width="190" height="130" rx="14" fill="#fff" stroke="var(--ink)" stroke-width="3"/>
    <text x="765" y="102" font-size="28">&#128451;</text>
    <text x="765" y="136" font-size="19" font-weight="700" fill="var(--ink)">Database</text>
    <text x="765" y="164" fill="var(--soft)">the data</text>
    <line x1="62" y1="95" x2="98" y2="95" stroke="var(--teal)" stroke-width="3"/><polygon points="106,95 94,88 94,102" fill="var(--teal)"/>
    <line x1="306" y1="95" x2="378" y2="95" stroke="var(--teal)" stroke-width="3"/><polygon points="386,95 374,88 374,102" fill="var(--teal)"/>
    <line x1="586" y1="95" x2="658" y2="95" stroke="var(--teal)" stroke-width="3"/><polygon points="666,95 654,88 654,102" fill="var(--teal)"/>
    <line x1="664" y1="155" x2="594" y2="155" stroke="var(--gold)" stroke-width="3"/><polygon points="586,155 598,148 598,162" fill="var(--gold)"/>
    <line x1="384" y1="155" x2="314" y2="155" stroke="var(--gold)" stroke-width="3"/><polygon points="306,155 318,148 318,162" fill="var(--gold)"/>
    <line x1="104" y1="155" x2="70" y2="155" stroke="var(--gold)" stroke-width="3"/><polygon points="62,155 74,148 74,162" fill="var(--gold)"/>
    <circle cx="84" cy="72" r="12" fill="var(--teal)"/><text x="84" y="77" font-weight="700" fill="#fff">1</text>
    <circle cx="345" cy="72" r="12" fill="var(--teal)"/><text x="345" y="77" font-weight="700" fill="#fff">2</text>
    <circle cx="625" cy="72" r="12" fill="var(--teal)"/><text x="625" y="77" font-weight="700" fill="#fff">3</text>
    <circle cx="625" cy="178" r="12" fill="var(--gold)"/><text x="625" y="183" font-weight="700" fill="#fff">4</text>
    <circle cx="345" cy="178" r="12" fill="var(--gold)"/><text x="345" y="183" font-weight="700" fill="#fff">5</text>
    <circle cx="84" cy="178" r="12" fill="var(--gold)"/><text x="84" y="183" font-weight="700" fill="#fff">6</text>
    <text x="150" y="232" fill="var(--teal)" font-weight="600">1 &#183; type the keywords</text>
    <text x="450" y="232" fill="var(--teal)" font-weight="600">2 &#183; send them to the backend</text>
    <text x="750" y="232" fill="var(--teal)" font-weight="600">3 &#183; search the database</text>
    <text x="150" y="264" fill="var(--gold)" font-weight="600">4 &#183; the matching products</text>
    <text x="450" y="264" fill="var(--gold)" font-weight="600">5 &#183; organized results</text>
    <text x="750" y="264" fill="var(--gold)" font-weight="600">6 &#183; shown on the screen</text>
  </g>
</svg>'''

CLIENTSERVER = '''
<svg viewBox="0 0 900 270" role="img" aria-label="Several clients, a browser, a phone app and a tablet, send requests to one server; the server returns a response to each">
  <g font-size="15" text-anchor="middle">
    <rect x="20" y="20" width="200" height="62" rx="12" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="70" y="60" font-size="26">&#128187;</text><text x="140" y="57" font-weight="700" fill="var(--ink)">Web browser</text>
    <rect x="20" y="104" width="200" height="62" rx="12" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="70" y="144" font-size="26">&#128241;</text><text x="140" y="141" font-weight="700" fill="var(--ink)">Phone app</text>
    <rect x="20" y="188" width="200" height="62" rx="12" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="70" y="228" font-size="26">&#128421;</text><text x="140" y="225" font-weight="700" fill="var(--ink)">Another program</text>
    <text x="120" y="12" font-size="14" font-weight="700" fill="var(--teal)">CLIENTS &#8212; request</text>
    <rect x="660" y="60" width="220" height="150" rx="14" fill="#fff" stroke="var(--gold)" stroke-width="3"/>
    <text x="770" y="112" font-size="34">&#128452;</text>
    <text x="770" y="150" font-size="20" font-weight="700" fill="var(--ink)">Server</text>
    <text x="770" y="174" fill="var(--soft)">processes and responds</text>
    <line x1="226" y1="44" x2="646" y2="104" stroke="var(--teal)" stroke-width="3"/><polygon points="654,105 641,97 640,112" fill="var(--teal)"/>
    <line x1="226" y1="135" x2="646" y2="135" stroke="var(--teal)" stroke-width="3"/><polygon points="654,135 642,128 642,142" fill="var(--teal)"/>
    <line x1="654" y1="166" x2="234" y2="228" stroke="var(--gold)" stroke-width="3"/><polygon points="226,229 239,221 240,236" fill="var(--gold)"/>
    <text x="440" y="62" font-weight="600" fill="var(--teal)">request (HTTP method: GET / POST)</text>
    <text x="440" y="236" font-weight="600" fill="var(--gold)">response (status code + data)</text>
  </g>
</svg>'''

CODES = '''
<svg viewBox="0 0 900 250" role="img" aria-label="A request carries an HTTP method: GET to retrieve data, POST to send data. A response carries a status code: 200 success, 404 page not found, 500 server error">
  <g font-size="16">
    <rect x="10" y="10" width="430" height="225" rx="16" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="225" y="44" text-anchor="middle" font-size="19" font-weight="700" fill="var(--ink)">Request &#183; HTTP method</text>
    <rect x="35" y="72" width="90" height="40" rx="20" fill="var(--teal)"/>
    <text x="80" y="98" text-anchor="middle" font-weight="700" fill="#fff" font-family="JetBrains Mono,monospace">GET</text>
    <text x="142" y="90" font-weight="700" fill="var(--ink)">retrieve data</text>
    <text x="142" y="110" fill="var(--soft)">a page, search results</text>
    <rect x="35" y="150" width="90" height="40" rx="20" fill="var(--gold)"/>
    <text x="80" y="176" text-anchor="middle" font-weight="700" fill="#fff" font-family="JetBrains Mono,monospace">POST</text>
    <text x="142" y="168" font-weight="700" fill="var(--ink)">send data</text>
    <text x="142" y="188" fill="var(--soft)">a login, a form&#8217;s contents</text>
    <rect x="460" y="10" width="430" height="225" rx="16" fill="#fff" stroke="var(--gold)" stroke-width="3"/>
    <text x="675" y="44" text-anchor="middle" font-size="19" font-weight="700" fill="var(--ink)">Response &#183; status code</text>
    <text x="500" y="94" font-size="26" font-weight="700" fill="var(--teal)" font-family="JetBrains Mono,monospace">200</text>
    <text x="580" y="92" fill="var(--ink)">success</text>
    <text x="500" y="148" font-size="26" font-weight="700" fill="var(--gold)" font-family="JetBrains Mono,monospace">404</text>
    <text x="580" y="146" fill="var(--ink)">page not found</text>
    <text x="500" y="202" font-size="26" font-weight="700" fill="#B3261E" font-family="JetBrains Mono,monospace">500</text>
    <text x="580" y="200" fill="var(--ink)">server error</text>
  </g>
</svg>'''

LAYERS = '''
<svg viewBox="0 0 900 250" role="img" aria-label="A web page is built like a building: HTML is the frame, CSS the interior and exterior, JavaScript the electrical and plumbing systems">
  <g font-size="15" text-anchor="middle">
    <rect x="20" y="20" width="270" height="200" rx="14" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="155" y="78" font-size="40">&#127959;</text>
    <text x="155" y="118" font-size="24" font-weight="700" fill="var(--ink)">HTML</text>
    <text x="155" y="146" font-weight="600" fill="var(--teal)">structure (skeleton)</text>
    <text x="155" y="172" fill="var(--soft)">the frame of a building</text>
    <text x="155" y="196" fill="var(--soft)">headings, paragraphs, links</text>
    <rect x="315" y="20" width="270" height="200" rx="14" fill="#fff" stroke="var(--gold)" stroke-width="3"/>
    <text x="450" y="78" font-size="40">&#127912;</text>
    <text x="450" y="118" font-size="24" font-weight="700" fill="var(--ink)">CSS</text>
    <text x="450" y="146" font-weight="600" fill="var(--gold)">appearance</text>
    <text x="450" y="172" fill="var(--soft)">the interior and exterior</text>
    <text x="450" y="196" fill="var(--soft)">colours, layout, fonts</text>
    <rect x="610" y="20" width="270" height="200" rx="14" fill="#fff" stroke="var(--ink)" stroke-width="3"/>
    <text x="745" y="78" font-size="40">&#128161;</text>
    <text x="745" y="118" font-size="24" font-weight="700" fill="var(--ink)">JavaScript</text>
    <text x="745" y="146" font-weight="600" fill="var(--ink)">behavior</text>
    <text x="745" y="172" fill="var(--soft)">electricity and plumbing</text>
    <text x="745" y="196" fill="var(--soft)">buttons that respond</text>
    <text x="450" y="244" font-weight="600" fill="var(--ink)">each has its own role &#8212; a page uses them in combination</text>
  </g>
</svg>'''

SEMANTIC = '''
<svg viewBox="0 0 900 300" role="img" aria-label="A page built from semantic elements: header at the top, nav for navigation, main for the body, footer at the bottom">
  <g font-size="16" text-anchor="middle">
    <rect x="200" y="10" width="500" height="280" rx="12" fill="#fff" stroke="var(--line)" stroke-width="3"/>
    <rect x="216" y="24" width="468" height="46" rx="6" fill="var(--teal)" opacity=".18" stroke="var(--teal)" stroke-width="2"/>
    <text x="450" y="53" font-family="JetBrains Mono,monospace" font-weight="700" fill="var(--ink)">&lt;header&gt;</text>
    <rect x="216" y="80" width="468" height="34" rx="6" fill="var(--gold)" opacity=".22" stroke="var(--gold)" stroke-width="2"/>
    <text x="450" y="103" font-family="JetBrains Mono,monospace" font-weight="700" fill="var(--ink)">&lt;nav&gt;</text>
    <rect x="216" y="124" width="468" height="104" rx="6" fill="#fff" stroke="var(--ink)" stroke-width="2"/>
    <text x="450" y="182" font-family="JetBrains Mono,monospace" font-weight="700" fill="var(--ink)">&lt;main&gt;</text>
    <rect x="216" y="238" width="468" height="40" rx="6" fill="var(--teal)" opacity=".18" stroke="var(--teal)" stroke-width="2"/>
    <text x="450" y="264" font-family="JetBrains Mono,monospace" font-weight="700" fill="var(--ink)">&lt;footer&gt;</text>
    <text x="100" y="53" fill="var(--soft)">top of the page</text>
    <text x="100" y="103" fill="var(--soft)">navigation</text>
    <text x="100" y="182" fill="var(--soft)">the body</text>
    <text x="100" y="264" fill="var(--soft)">bottom of the page</text>
    <text x="800" y="140" font-weight="700" fill="var(--teal)">screen readers</text>
    <text x="800" y="162" font-weight="700" fill="var(--teal)">and search engines</text>
    <text x="800" y="184" font-weight="700" fill="var(--teal)">understand it</text>
  </g>
</svg>'''


# ---------------- side visuals ----------------
# None in a revision deck: every slide is full width.
VIZ = {}
VIZ_USED = []


# ---------------- the revision data ----------------
# data.py beside this file holds one record per lesson; the deck, the
# booklet and the flashcards all read it.
import importlib.util as _ilu, os as _os, html as _html, json as _json
_spec = _ilu.spec_from_file_location("revdata", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "tools", "revision3", "data.py"))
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
