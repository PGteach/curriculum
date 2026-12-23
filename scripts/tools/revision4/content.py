# --------------------------------------------------------------------------
# diagrams -- inline SVG, reused from lectures 12, 13 and 14, so the
# revision shows the picture each lesson was taught with; PDCA and DTHINK
# are new, drawn from the book (pp. 96-98) for lesson 4-4. The booklet
# reads these out of this file.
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

PDCA = '''
<svg viewBox="0 0 900 310" role="img" aria-label="The PDCA cycle: Plan, Do, Check and Act, repeated in a loop so the site improves a little each time">
  <defs>
    <marker id="pdA" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--teal)"/></marker>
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
    <path class="go" d="M580,40 Q720,45 752,117" stroke="var(--teal)" stroke-width="3" fill="none" marker-end="url(#pdA)"/>
    <path class="go" d="M756,192 Q745,262 582,270" stroke="var(--teal)" stroke-width="3" fill="none" marker-end="url(#pdA)"/>
    <path class="go" d="M320,270 Q158,262 146,193" stroke="var(--teal)" stroke-width="3" fill="none" marker-end="url(#pdA)"/>
    <path class="go" d="M146,118 Q170,45 318,40" stroke="var(--teal)" stroke-width="3" fill="none" marker-end="url(#pdA)"/>
  </g>
</svg>'''

DTHINK = '''
<svg viewBox="0 0 900 230" role="img" aria-label="Design thinking in five steps: Empathize, Define, Ideate, Prototype and Test; a test can send the team back to an earlier step">
  <defs>
    <marker id="dtA" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--ink)"/></marker>
    <marker id="dtB" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--gold)"/></marker>
  </defs>
  <g font-size="15" text-anchor="middle">
    <rect x="10" y="30" width="160" height="92" rx="12" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="90" y="58" font-weight="700" fill="var(--teal)">1</text>
    <text x="90" y="82" font-size="17" font-weight="700" fill="var(--ink)">Empathize</text>
    <text x="90" y="106" fill="var(--soft)">understand the user</text>
    <rect x="192" y="30" width="160" height="92" rx="12" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="272" y="58" font-weight="700" fill="var(--teal)">2</text>
    <text x="272" y="82" font-size="17" font-weight="700" fill="var(--ink)">Define</text>
    <text x="272" y="106" fill="var(--soft)">state the problem</text>
    <rect x="374" y="30" width="160" height="92" rx="12" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="454" y="58" font-weight="700" fill="var(--teal)">3</text>
    <text x="454" y="82" font-size="17" font-weight="700" fill="var(--ink)">Ideate</text>
    <text x="454" y="106" fill="var(--soft)">many ideas</text>
    <rect x="556" y="30" width="160" height="92" rx="12" fill="#fff" stroke="var(--teal)" stroke-width="3"/>
    <text x="636" y="58" font-weight="700" fill="var(--teal)">4</text>
    <text x="636" y="82" font-size="17" font-weight="700" fill="var(--ink)">Prototype</text>
    <text x="636" y="106" fill="var(--soft)">a quick draft</text>
    <rect x="738" y="30" width="152" height="92" rx="12" fill="var(--teal-pale)" stroke="var(--teal)" stroke-width="3"/>
    <text x="814" y="58" font-weight="700" fill="var(--teal)">5</text>
    <text x="814" y="82" font-size="17" font-weight="700" fill="var(--ink)">Test</text>
    <text x="814" y="106" fill="var(--soft)">users try it</text>
    <path d="M172,76 L188,76" stroke="var(--ink)" stroke-width="2.5" fill="none" marker-end="url(#dtA)"/>
    <path d="M354,76 L370,76" stroke="var(--ink)" stroke-width="2.5" fill="none" marker-end="url(#dtA)"/>
    <path d="M536,76 L552,76" stroke="var(--ink)" stroke-width="2.5" fill="none" marker-end="url(#dtA)"/>
    <path d="M718,76 L734,76" stroke="var(--ink)" stroke-width="2.5" fill="none" marker-end="url(#dtA)"/>
    <path class="go" d="M814,126 L814,170 L272,170 L272,130" stroke="var(--gold)" stroke-width="3" fill="none" marker-end="url(#dtB)"/>
    <path class="go" d="M272,170 L90,170 L90,130" stroke="var(--gold)" stroke-width="3" fill="none" marker-end="url(#dtB)"/>
    <text x="543" y="200" font-weight="700" fill="var(--gold)">back and forth, not one way: the test can send you back</text>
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
_spec = _ilu.spec_from_file_location("revdata", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "tools", "revision4", "data.py"))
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
