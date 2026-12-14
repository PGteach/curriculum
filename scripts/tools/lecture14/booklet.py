# ------------------------------------------------------------------ booklet
def booklet(head, tail):
    """The booklet follows the deck slide by slide, in the same order, so what
    a student revises from is what they were taught from. The slide numbers
    in the comments are the deck's; keep them in step when either changes.
    The demos print as tables and as the code students typed. The title and
    the exam QR have no page."""
    QUALQUANT, ABTEST, FUNNEL = slide_svg("QUALQUANT"), slide_svg("ABTEST"), slide_svg("FUNNEL")
    HEUR, BOTH, BOXMODEL, SITE = slide_svg("HEUR"), slide_svg("BOTH"), slide_svg("BOXMODEL"), slide_svg("SITE")

    def code(t):
        return '<div class="code">' + esc(t) + '</div>'

    p = []
    # slides 2-7: recap, unit 4, the hook, the guiding question, the map, explore
    p.append(page(
        masthead('Student Booklet')
        + '<h2>Before we start &middot; lesson 4-2 and Qureo 40-42</h2>'
        '<table><tr><th style="width:28%">Word</th><th>Meaning</th></tr>'
        '<tr><td class="k">Persona / wireframe</td><td>one typical user, built on data / where things go, before any colour</td></tr>'
        '<tr><td class="k">CRAP</td><td>contrast highlights, repetition unifies, alignment orders, proximity groups</td></tr>'
        '<tr><td class="k">UCD</td><td>start from the user, test with users, improve &mdash; usability and accessibility</td></tr>'
        '<tr><td class="k">const / while</td><td>a value that cannot change / repeat while a condition is true</td></tr></table>'
        '<p><b>Unit 4 &middot; Web and Media Design.</b> 4-1 Types and characteristics of media (done) &middot; 4-2 Information '
        'design and user experience (done) &middot; <b>4-3 Methods for evaluating websites (today)</b> &middot; 4-4 The iterative '
        'improvement process (next).</p>'
        '<h2>Watch them, or count them?</h2>'
        '<p>How do you know whether a website works well for its users? You can watch real users try it and ask what confuses '
        'them &mdash; that is qualitative evaluation. Or you can count how many people visit, how long they stay, and how many '
        'buy &mdash; that is quantitative evaluation. Numbers tell you how much is happening; users&#8217; voices tell you why. '
        'The best teams use both, together with expert checks, to see a site clearly and improve it.</p>'
        '<div class="summary"><p><b>Today&#8217;s question.</b> How can a website be evaluated, and why is it useful to combine '
        'numbers with users&#8217; voices?</p>'
        '<p class="ar">إزاي نقدر نقيّم موقع إلكتروني، وليه مفيد نجمع بين الأرقام وآراء المستخدمين؟</p></div>'))
    # slides 8-9 and 11: two kinds, the book's table, A/B testing
    p.append(page(
        '<h2>Part 1 &middot; Qualitative and quantitative evaluation</h2>'
        + dg(QUALQUANT)
        + '<table><tr><th style="width:15%">Method</th><th style="width:40%">Description (purpose)</th><th>Specific techniques</th></tr>'
        '<tr><td class="k">Qualitative</td><td>Explore in depth the reasons behind users&#8217; thinking and behaviour; evaluate what cannot be expressed in numbers.</td>'
        '<td>Usability testing: observe actual use to find points that are hard to use. Interviews: hear users&#8217; direct voices, needs and dissatisfactions.</td></tr>'
        '<tr><td class="k">Quantitative</td><td>Use numerical data such as access counts and time; evaluate the current state objectively and statistically.</td>'
        '<td>Web analytics: analyse metrics such as PV and time spent. A/B testing: compare two options to see which gives better results.</td></tr></table>'
        '<p>Qualitative suits &#8220;why is it hard to use?&#8221;; quantitative suits &#8220;how much is it used?&#8221;. The Arabic '
        'book: one study may combine both.</p>'
        + dg(ABTEST)))
    # slides 12-15: web analytics, the indicators, read the numbers, the Arabic book
    p.append(page(
        '<h2>Part 2 &middot; Major indicators in web analytics</h2>'
        + term('web analytics', 'Analysing how a website is accessed, with numbers &mdash; the central method of quantitative '
               'evaluation for websites.', 'جمع وقياس وتحليل بيانات استخدام الموقع؛ وأسماء المقاييس وطرق حسابها بتختلف حسب الأداة.')
        + dg(FUNNEL)
        + '<table><tr><th style="width:18%">Indicator</th><th style="width:40%">Meaning</th><th>What it tells you</th></tr>'
        '<tr><td class="k">PV (page view)</td><td>The total number of times a page has been viewed.</td><td>How widely the site is seen and how much exposure it gets.</td></tr>'
        '<tr><td class="k">Bounce rate</td><td>The proportion of visits that ended after viewing only the first page.</td><td>Whether the page matched users&#8217; expectations and led them further.</td></tr>'
        '<tr><td class="k">Conversion rate (CVR)</td><td>The proportion of visits that achieved a target action (purchase, registration&#8230;).</td><td>How much the site contributes to its goal.</td></tr></table>'
        '<table><tr><th style="width:18%">Indicator</th><th>The Arabic book adds</th></tr>'
        '<tr><td class="k">PV</td><td>counts repeat views too: it is not the number of different people</td></tr>'
        '<tr><td class="k">Bounce rate</td><td>each tool defines it its own way &mdash; read the tool&#8217;s definition; it does not explain the cause on its own</td></tr>'
        '<tr><td class="k">CVR</td><td>say what you divide by (users or visits) and how; the target depends on the site&#8217;s goal</td></tr></table>'))
    # slides 14, 16-17: one day of visits, work it out, high PV low CVR
    p.append(page(
        '<h2>Read the numbers &middot; one day at a small bookshop</h2>'
        '<table><tr><th style="width:14%">Visit</th><th>Pages viewed</th><th style="width:16%">Pages</th></tr>'
        '<tr><td>1</td><td>Home</td><td>1</td></tr><tr><td>2</td><td>Home, Book, Cart, Pay &#10003;</td><td>4</td></tr>'
        '<tr><td>3</td><td>Book</td><td>1</td></tr><tr><td>4</td><td>Home, Book</td><td>2</td></tr>'
        '<tr><td>5</td><td>Home, Book, Cart</td><td>3</td></tr><tr><td>6</td><td>Home</td><td>1</td></tr>'
        '<tr><td>7</td><td>Home, Book, Book, Cart, Pay &#10003;</td><td>5</td></tr><tr><td>8</td><td>Book, Cart</td><td>2</td></tr>'
        '<tr><td>9</td><td>Home</td><td>1</td></tr><tr><td>10</td><td>Home, Book</td><td>2</td></tr></table>'
        '<p><b>PV</b> = 1 + 4 + 1 + 2 + 3 + 1 + 5 + 2 + 1 + 2 = <b>22</b> (repeats count). <b>Bounce rate</b> = 4 of 10 visits ended '
        'after the first page = <b>40%</b>. <b>CVR</b> = 2 of 10 visits reached Pay = <b>20%</b>.</p>'
        '<table><tr><th>A school trip page, one week</th><th style="width:34%">Answer</th></tr>'
        '<tr><td>200 visits; 80 ended after the first page. Bounce rate?</td><td>80 &divide; 200 = 40%</td></tr>'
        '<tr><td>10 of the 200 visits ended with a registration. CVR?</td><td>10 &divide; 200 = 5%</td></tr>'
        '<tr><td>PV is 900. Did 900 people see the page?</td><td>Not necessarily: PV is not people</td></tr></table>'
        '<div class="summary hw"><p><b>High PV, low CVR:</b> many people arrive, but few complete the purchase. The numbers '
        'point to where to look, not why &mdash; a qualitative method (a usability test or an interview) finds the reason.</p></div>'))
    # slides 19-21: heuristic evaluation, three heuristics, spot the problem
    p.append(page(
        '<h2>Part 3 &middot; Heuristic evaluation</h2>'
        + dg(HEUR)
        + term('heuristic evaluation', 'Experts find problems in a website&#8217;s UI (user interface) using rules of thumb '
               '(heuristics). A form of qualitative evaluation, used with usability testing to find the causes of usability problems.',
               'مراجعة بيعملها خبراء لواجهة المستخدم بقواعد عملية؛ وهو تقييم نوعي.')
        + '<table><tr><th style="width:24%">Heuristic</th><th style="width:38%">The expert asks</th><th>For example</th></tr>'
        '<tr><td class="k">Consistency</td><td>Are the design and actions the same across the site?</td><td>the same button style and words on every page</td></tr>'
        '<tr><td class="k">Error prevention</td><td>Does the design make it hard for users to make mistakes?</td><td>asking before deleting; choosing a date, not typing it</td></tr>'
        '<tr><td class="k">Visibility of system status</td><td>Does the user always see what the system is doing?</td><td>a &#8220;Sending&#8230;&#8221; bar; a clear input-error message</td></tr></table>'
        '<p>The Arabic book: these are three examples used in this lesson; experts use more.</p>'
        '<table><tr><th>Spot the problem &middot; a booking form</th><th style="width:30%">Heuristic</th></tr>'
        '<tr><td>&#8220;Next&#8221; in step 1, a grey &#8220;continue&#8221; in step 2. Fix: one style, one word.</td><td>Consistency</td></tr>'
        '<tr><td>&#8220;Delete my booking&#8221; next to Book, same colour, no question. Fix: move it, change it, ask first.</td><td>Error prevention</td></tr>'
        '<tr><td>After Book, nothing shows what happened. Fix: &#8220;Booking&#8230;&#8221;, then &#8220;&#10003; Booked&#8221;.</td><td>Visibility of system status</td></tr></table>'))
    # slides 18, 23 and 10: the worked example, numbers or words, how much or why
    p.append(page(
        '<h2>Check yourself &middot; worked example, and numbers or words</h2>'
        '<table><tr><th>Worked example &middot; statement</th><th style="width:30%">Answer</th></tr>'
        '<tr><td>Qualitative evaluation uses numerical data to evaluate quantitatively.</td><td><b>False</b> &mdash; that is quantitative</td></tr>'
        '<tr><td>PV is an indicator showing the number of times a page has been viewed.</td><td>True</td></tr>'
        '<tr><td>The bounce rate shows the proportion of visits that achieved a target action.</td><td><b>False</b> &mdash; that is CVR</td></tr>'
        '<tr><td>Heuristic evaluation: experts identify UI problems based on rules of thumb.</td><td>True</td></tr></table>'
        + '<table><tr><th>Method</th><th style="width:34%">Relies on</th><th style="width:20%">Kind</th></tr>'
        '<tr><td>Usability testing</td><td>watching what users do</td><td>qualitative</td></tr>'
        '<tr><td>Interviews</td><td>users&#8217; own words</td><td>qualitative</td></tr>'
        '<tr><td>Heuristic evaluation</td><td>experts and rules of thumb</td><td>qualitative</td></tr>'
        '<tr><td>Web analytics, A/B testing</td><td>numbers</td><td>quantitative</td></tr></table>'
        + '<table><tr><th>Method</th><th style="width:22%">Kind</th></tr>'
        '<tr><td>Watch five students look for the exam timetable</td><td>Qualitative</td></tr>'
        '<tr><td>Count how many times the home page was viewed</td><td>Quantitative</td></tr>'
        '<tr><td>Ask parents what annoys them about the results page</td><td>Qualitative</td></tr>'
        '<tr><td>Show a green and a grey Buy button to two halves of the visitors</td><td>Quantitative</td></tr></table>'))
    # slides 24-26, 29: combine both, exam-style, the engineer, exam warning
    p.append(page(
        '<h2>Part 4 &middot; Combine both</h2>'
        + dg(BOTH)
        + '<p>Numbers reveal what is happening, but not why; users&#8217; voices and expert checks reveal the causes. The Arabic book: '
        'a number alone does not explain the cause, and a few users watched do not always stand for all users &mdash; so one study '
        'often combines both kinds of evidence.</p>'
        '<div class="summary"><p><b>Exam-style question &middot; 6 marks.</b> Explain why a website team should use both '
        'qualitative and quantitative evaluation rather than only one. Refer to: what numbers show and what users&#8217; voices show.</p>'
        '<p class="ar">خطة الإجابة: الأرقام بتقول قد إيه وفين بس مش ليه؛ آراء المستخدمين بتقول ليه بس شوية ناس مش الكل؛ مع بعض التقييم أدقّ.</p></div>'
        '<h2>Think as an engineer &middot; a small online bookstore</h2>'
        '<div class="summary hw"><p>1 &middot; Ask five classmates to visit an online shop; record one number (pages viewed) and one '
        'confusing thing for each. 2 &middot; PV is high, CVR very low: what might it mean, and which method tells you why? Name one '
        'customer the numbers may hide. 3 &middot; Which two methods should the shop use first? Two reasons from your table.</p></div>'
        '<table><tr><th>Looks right, but is wrong</th><th style="width:42%">Why</th></tr>'
        '<tr><td>Interviews are a quantitative method.</td><td>They hear users&#8217; voices: qualitative.</td></tr>'
        '<tr><td>PV is the number of people who visited.</td><td>It counts views, repeats too.</td></tr>'
        '<tr><td>The bounce rate shows who reached the target action.</td><td>That is the conversion rate.</td></tr>'
        '<tr><td>Heuristic evaluation is quantitative, because experts do it.</td><td>It is qualitative.</td></tr></table>'))
    # slides 27-28, 30: new context, reflect, key takeaway
    p.append(page(
        '<h2>In a new context &middot; a school site that people leave</h2>'
        '<table><tr><th style="width:34%">Name&#8230;</th><th>One answer</th></tr>'
        '<tr><td class="k">a quantitative indicator</td><td>the bounce rate (high)</td></tr>'
        '<tr><td class="k">a qualitative method</td><td>a usability test: watch five parents look for what they came for</td></tr>'
        '<tr><td class="k">a likely fix, to test</td><td>put the most wanted links on the first page, then measure the bounce rate again</td></tr></table>'
        '<h2>Reflect &amp; challenge</h2>'
        '<div class="summary hw"><p>If you could see only one metric for a site you use, would you choose PV, the bounce rate or CVR '
        '&mdash; and why? A page has a high bounce rate: design a short qualitative test that would reveal the cause, and say what '
        'you would change first.</p>'
        '<p class="ar">تلميح: ادّي تلات مستخدمين مهمة واحدة، وراقب من غير ما تتكلم، واكتب كل واحد وقف فين.</p></div>'
        '<h2>Key takeaway &middot; lesson 4-3</h2><div class="summary">'
        '<p>Quantitative (PV, bounce rate, CVR) shows how much; qualitative (usability tests, interviews, heuristic checks) shows '
        'why. Combine both to evaluate a site clearly.</p>'
        '<p class="ar">الكمّي بيوضّح قد إيه، والنوعي بيوضّح ليه. اجمع بينهم.</p></div>'))
    # slides 31-35: Qureo 43, the box model, class and id
    p.append(page(
        '<h2>Part 5 &middot; On the platform: CSS (3) (Qureo chapter 43)</h2>'
        + dg(BOXMODEL)
        + '<p>Every element is a box. From the inside out: the <b>content</b>, <b>padding</b> (space inside the border), the '
        '<b>border</b>, and <b>margin</b> (space outside the border, between this box and the next).</p>'
        '<div class="fcrow"><div>'
        + code('<div class="card" id="top">Robot day</div>\n<div class="card">Chess club</div>\n<div class="card">Art club</div>\n\n<style>\n  .card {\n    border: 2px solid #2A4D8F;\n    margin: 10px;\n  }\n  #top {\n    background-color: gold;\n  }\n</style>')
        + '</div><div><table><tr><th style="width:30%">Selector</th><th>Styles</th></tr>'
        '<tr><td class="k">.card</td><td>every element with class="card" &mdash; many</td></tr>'
        '<tr><td class="k">#top</td><td>the one element with id="top" &mdash; one only</td></tr>'
        '<tr><td class="k">div</td><td>every div on the page</td></tr></table>'
        '<p>All three cards get a border; only Robot day turns gold.</p></div></div>'))
    # slides 32 and 36-38: a rule, width and centring, predict
    p.append(page(
        '<h2>A rule: which part, what, how</h2>'
        '<div class="fcrow"><div>'
        + code('button {\n  background-color: #2A4D8F;\n  color: white;\n  padding: 12px;\n  border: 2px solid black;\n  border-radius: 20px;\n}')
        + '</div><div><table><tr><th style="width:30%">Part</th><th>It means</th></tr>'
        '<tr><td class="k">button</td><td>the selector: which elements</td></tr>'
        '<tr><td class="k">padding</td><td>a property: what to change</td></tr>'
        '<tr><td class="k">12px</td><td>its value: how</td></tr></table></div></div>'
        '<h2>Width and centring</h2>'
        '<div class="fcrow"><div>'
        + code('.card {\n  width: 300px;\n  margin: 20px auto;\n  text-align: center;\n}')
        + '</div><div><table><tr><th style="width:42%">Property</th><th>It does</th></tr>'
        '<tr><td class="k">width: 300px</td><td>the box is 300 pixels wide</td></tr>'
        '<tr><td class="k">margin: 20px auto</td><td>20px above and below; the box is centred</td></tr>'
        '<tr><td class="k">text-align: center</td><td>the text inside is centred</td></tr></table></div></div>'
        '<table><tr><th>Predict</th><th style="width:36%">Answer</th></tr>'
        '<tr><td>Space between two cards</td><td>margin</td></tr>'
        '<tr><td>Space between a card&#8217;s border and its text</td><td>padding</td></tr>'
        '<tr><td>Ten buttons that must look the same</td><td>one class</td></tr>'
        '<tr><td>The selector for id="logo" / class="menu"</td><td>#logo / .menu</td></tr></table>'))
    # slides 39-43: Qureo 44, from wireframe to tags, three new tags, the library site, evaluate it
    p.append(page(
        '<h2>Part 6 &middot; On the platform: website creation (Qureo chapter 44)</h2>'
        + dg(SITE)
        + '<table><tr><th style="width:22%">Tag</th><th>It makes</th></tr>'
        '<tr><td class="k">&lt;a href="#hours"&gt;</td><td>a link; #hours jumps to the part with id="hours"</td></tr>'
        '<tr><td class="k">&lt;ul&gt; &lt;li&gt;</td><td>a list, one item per li</td></tr>'
        '<tr><td class="k">&lt;img src alt&gt;</td><td>a picture; alt is the text a screen reader reads, and shows if the picture cannot load (accessibility)</td></tr></table>'
        '<div class="fcrow"><div>'
        + code('<header>\n  <h1>Nile School Library</h1>\n</header>\n<nav>\n  <a href="#hours">Hours</a> |\n  <a href="#books">New books</a>\n</nav>\n<main>\n  <section id="hours">\n    <h2>Opening hours</h2>\n    <p>Sunday to Thursday, 8 am to 2 pm</p>\n  </section>\n  <section id="books">\n    <h2>New books</h2>\n    <ul>\n      <li>Stories of the Nile</li>\n      <li>Space for Kids</li>\n    </ul>\n  </section>\n</main>\n<footer>Nile School</footer>')
        + '</div><div><table><tr><th>Check it like an expert</th></tr>'
        '<tr><td><b>Consistency:</b> one rule for h2 styles every heading the same.</td></tr>'
        '<tr><td><b>Status:</b> after a menu link, the section&#8217;s heading is right at the top.</td></tr>'
        '<tr><td><b>Accessibility:</b> every picture has alt text.</td></tr>'
        '<tr><td><b>A number to watch:</b> the home page&#8217;s bounce rate.</td></tr></table></div></div>'))
    # slides 44-47: Qureo 45, the club site, quick-fire, what we learned
    p.append(page(
        '<h2>Part 7 &middot; Review of chapters 43-44 (Qureo chapter 45): the Science Club&#8217;s site</h2>'
        '<div class="fcrow"><div>'
        + code('<header>\n  <h1>Science Club</h1>\n</header>\n<nav>\n  <a href="#events">Events</a> |\n  <a href="#join">Join</a>\n</nav>\n<main>\n  <section id="events" class="box">\n    <h2>Events</h2>\n    <p>Robot day: Thursday, 2 pm</p>\n  </section>\n  <section id="join" class="box">\n    <h2>Join us</h2>\n    <button>Sign up</button>\n  </section>\n</main>\n<footer>Science Club</footer>')
        + '</div><div>'
        + code('<style>\n  header {\n    background-color: #2A4D8F;\n    color: white;\n    padding: 10px;\n  }\n  .box {\n    border: 2px solid #2A4D8F;\n    padding: 10px;\n    margin: 12px 0;\n  }\n  footer {\n    text-align: center;\n  }\n</style>')
        + '<p>One class for both sections and one rule for every button: consistency. A dark header: contrast.</p></div></div>'
        '<table><tr><th>Quick-fire</th><th style="width:36%">Answer</th></tr>'
        '<tr><td>Space outside the border</td><td>margin</td></tr>'
        '<tr><td>Style one element by its id</td><td>#id, e.g. #top</td></tr>'
        '<tr><td>margin: 0 auto with a width</td><td>centres the box</td></tr>'
        '<tr><td>The part of the page for the menu</td><td>&lt;nav&gt;</td></tr>'
        '<tr><td>The text a screen reader reads for a picture</td><td>alt</td></tr></table>'
        '<h2>What we learned</h2><div class="summary">'
        '<p>Qualitative evaluation (usability tests, interviews, heuristic evaluation) shows why; quantitative evaluation (web '
        'analytics, A/B testing) shows how much. PV counts every view; the bounce rate is the share of visits that ended after the '
        'first page; CVR is the share that reached the target action. Heuristics: consistency, error prevention, visibility of '
        'system status. Combine both.</p>'
        '<p>CSS: margin outside, padding inside; .class for many, #id for one. A site: header, nav, main, section, footer, links, alt.</p></div>'))
    p.append(page('<h2>Class work</h2><p class="ar">شغل الحصة — نحل دول سوا.</p>'
                  + exercise(1, 1) + exercise(2, 2)))
    p.append(page('<h2>Class work</h2><p class="ar">كمّل مع زميلك.</p>'
                  + exercise(3, 3)))
    p.append(page('<h2>Class work</h2><p class="ar">احسب المؤشرات.</p>'
                  + exercise(4, 4)))
    p.append(page('<h2>Class work &middot; on the platform</h2><p class="ar">اقرا الكود وجاوب.</p>'
                  + exercise(5, 5)))
    p.append(page('<h2>Class work &middot; on the platform</h2><p class="ar">اقرا الكود وجاوب.</p>'
                  + exercise(6, 6)))
    return head + ''.join(p) + lastpage('booklet') + tail
