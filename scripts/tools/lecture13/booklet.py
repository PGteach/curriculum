# ------------------------------------------------------------------ booklet
def booklet(head, tail):
    """The booklet follows the deck slide by slide, in the same order, so what
    a student revises from is what they were taught from. The slide numbers
    in the comments are the deck's; keep them in step when either changes.
    The demos print as tables and as the code students ran. The title and
    the exam QR have no page."""
    PERSONA, WIREFRAME, CRAPD = slide_svg("PERSONA"), slide_svg("WIREFRAME"), slide_svg("CRAPD")
    UCDLOOP, WHILED = slide_svg("UCDLOOP"), slide_svg("WHILED")

    def code(t):
        return '<div class="code">' + esc(t) + '</div>'

    p = []
    # slides 2-7: recap, unit 4, the hook, the guiding question, the map, explore
    p.append(page(
        masthead('Student Booklet')
        + '<h2>Before we start &middot; lesson 4-1 and Qureo 37-39</h2>'
        '<table><tr><th style="width:28%">Word</th><th>Meaning</th></tr>'
        '<tr><td class="k">One-way / two-way</td><td>TV, radio and newspapers only send; SNS and website forms let people answer</td></tr>'
        '<tr><td class="k">Website</td><td>diverse, updatable, global &mdash; but needs the Internet, and users must come to it</td></tr>'
        '<tr><td class="k">Choose by purpose</td><td>wide reach, detail, direct, word of mouth &mdash; and combine media</td></tr>'
        '<tr><td class="k">switch / %</td><td>one value, many cases / the remainder after dividing</td></tr></table>'
        '<p><b>Unit 4 &middot; Web and Media Design.</b> 4-1 Types and characteristics of media (done) &middot; <b>4-2 Information design and user experience for websites (today)</b> &middot; 4-3 Methods for evaluating websites &middot; 4-4 The iterative improvement process.</p>'
        '<h2>Clear to the designer, confusing to the visitor</h2>'
        '<p>A website that makes sense to its designer can still confuse its visitors. Good design therefore begins with the '
        'user, not the creator. Designers first picture a real user (a persona), sketch where information will go before '
        'choosing any colours (a wireframe), and follow four simple principles &mdash; contrast, repetition, alignment and '
        'proximity &mdash; so the page is clear at a glance. This user-first mindset is called user-centered design.</p>'
        '<div class="summary"><p><b>Today&#8217;s question.</b> How do designers plan a website around its users, and what '
        'principles make a page clear and easy to use?</p>'
        '<p class="ar">إزاي المصممين بيخططوا لموقع حوالين مستخدميه، وإيه المبادئ اللي بتخلّي الصفحة واضحة وسهلة الاستخدام؟</p></div>'))
    # slides 8-11: persona, the book's example, the Arabic book, the clinic's persona
    p.append(page(
        '<h2>Part 1 &middot; Persona</h2>'
        + dg(PERSONA)
        + term('persona', 'A typical user image of those who will use the website, set up as a concrete person. Details such as '
               'age, occupation, purpose and challenges are selected.',
               'تمثيل لنوع من المستخدمين، بيتبني قدر الإمكان على بحث أو بيانات عن أهدافهم واحتياجاتهم وسلوكهم وسياقهم وتحدياتهم.')
        + '<p>By setting up a persona, designers can think specifically about &#8220;what this user needs&#8221;, and the '
        'direction of the design becomes less likely to drift. <i>e.g., a person in their 30s, an office worker, wants to '
        'compare products on a smartphone during the commute, and wants information in a short time</i> &mdash; so the page '
        'must work well on a phone, with the key facts first.</p>'
        '<table><tr><th style="width:36%">The Arabic book adds</th><th>So</th></tr>'
        '<tr><td class="k">Based on research or data</td><td>as far as possible: the users&#8217; goals, needs, behaviour, situation and challenges</td></tr>'
        '<tr><td class="k">Age or occupation</td><td>only when they matter for the design</td></tr>'
        '<tr><td class="k">Needs, not assumptions</td><td>the team discusses what users need, not what each designer imagines</td></tr>'
        '<tr><td class="k">A useful tool</td><td>but not a required step in every project</td></tr></table>'
        '<table><tr><th style="width:28%">A clinic&#8217;s persona</th><th>One possible answer</th></tr>'
        '<tr><td class="k">Who</td><td>Amm Hassan, 68, retired, lives near the clinic</td></tr>'
        '<tr><td class="k">Purpose</td><td>find today&#8217;s opening hours and the eye clinic&#8217;s day</td></tr>'
        '<tr><td class="k">Situation / challenge</td><td>his grandson&#8217;s phone, no Internet at home; low vision</td></tr>'
        '<tr><td class="k">So the page needs</td><td>the hours on top, in large, clear text</td></tr></table>'))
    # slides 12-15: wireframe, wireframe to design, why first, the clinic's wireframe
    p.append(page(
        '<h2>Part 2 &middot; Wireframe</h2>'
        + dg(WIREFRAME)
        + term('wireframe', 'A rough blueprint of the layout of a web page. It does not include colour or design decoration; it '
               'is made to decide the placement and priority of information.',
               'مخطط أولي بيحدد أماكن العناصر وأولوياتها، وغالبًا بتفاصيل بصرية قليلة.')
        + '<table><tr><th style="width:50%">Colours and fonts first</th><th>Wireframe first</th></tr>'
        '<tr><td>&#8220;I like blue.&#8221; &mdash; &#8220;I like green.&#8221;</td><td>&#8220;What does the user need first?&#8221;</td></tr>'
        '<tr><td>the discussion drifts toward personal preferences in appearance</td><td>placement and priority are fixed separately from visual design</td></tr>'
        '<tr><td>hard to agree</td><td>easier for stakeholders to reach agreement</td></tr></table>'
        '<p><b>Stakeholders</b>: everyone with a say in the site &mdash; the owner, the designers, the developers. In the final '
        'design, colour, fonts and pictures are added, but every block stays where the wireframe put it.</p>'
        '<table><tr><th style="width:30%">Clinic home page</th><th>Where, and why</th></tr>'
        '<tr><td class="k">Opening hours</td><td>top: the thing most users look for first</td></tr>'
        '<tr><td class="k">Services</td><td>second: what the clinic can do for you</td></tr>'
        '<tr><td class="k">Directions</td><td>third: how to get there</td></tr>'
        '<tr><td class="k">Photo of the building</td><td>last, or small: nice, but not what people need first</td></tr></table>'))
    # slides 16-19: CRAP, in one picture, fix the page, the Arabic book
    p.append(page(
        '<h2>Part 3 &middot; The four principles of design (CRAP)</h2>'
        '<table><tr><th style="width:15%">Principle</th><th style="width:42%">Description (purpose)</th><th>Techniques and examples</th></tr>'
        '<tr><td class="k">Contrast</td><td>Make the priority of information clear and immediately highlight the most important elements</td><td>Large, bold headings, apart from body text; accent colours for important buttons (e.g. purchase)</td></tr>'
        '<tr><td class="k">Repetition</td><td>Repeat specific characteristics so the whole design has consistency, and users navigate without getting lost</td><td>The same colour, size and font for headings on each page; matching bullet icons</td></tr>'
        '<tr><td class="k">Alignment</td><td>Align the position of each element to a common baseline, giving order to the entire screen</td><td>Align the left edges of text and images; one rule for centre or left alignment</td></tr>'
        '<tr><td class="k">Proximity</td><td>Place related information close together so it is perceived as one group at a glance</td><td>Group product images, names and prices; leave spacing (margins) between items</td></tr></table>'
        + dg(CRAPD)
        + '<table><tr><th style="width:18%">Principle</th><th>The Arabic book adds</th></tr>'
        '<tr><td class="k">Contrast</td><td>keep text easy to read, and do not rely on colour alone</td></tr>'
        '<tr><td class="k">Alignment</td><td>follow the language direction and the design grid: in Arabic, the main text runs right to left</td></tr>'
        '<tr><td class="k">All four</td><td>they organise the look, but do not replace usability or accessibility standards</td></tr></table>'))
    # slides 20-23: which principle, worked example (1) and (2), exam warning
    p.append(page(
        '<h2>Which principle is it? Highlight, unify, order or group</h2>'
        '<table><tr><th>Design change</th><th style="width:22%">Principle</th></tr>'
        '<tr><td>Make the headings large and bold, so they stand out from the body text</td><td>Contrast</td></tr>'
        '<tr><td>Put each product&#8217;s photo, name and price close together</td><td>Proximity</td></tr>'
        '<tr><td>Use the same colour, size and font for the headings on every page</td><td>Repetition</td></tr>'
        '<tr><td>Line up the left edges of the text and the pictures</td><td>Alignment</td></tr>'
        '<tr><td>Give the Buy button an accent colour that no other text uses</td><td>Contrast</td></tr>'
        '<tr><td>On an Arabic page, line the text up on the right</td><td>Alignment</td></tr>'
        '<tr><td>Leave a clear space between one product and the next</td><td>Proximity</td></tr>'
        '<tr><td>Make all the bullet icons in the lists match</td><td>Repetition</td></tr></table>'
        '<h2>Worked example &middot; true or false?</h2>'
        '<table><tr><th>Statement</th><th style="width:34%">Answer</th></tr>'
        '<tr><td>A persona is a typical user image of those who will use the website, set up as a concrete person.</td><td>True</td></tr>'
        '<tr><td>A wireframe is a final-version design that includes colour and design decoration.</td><td><b>False</b> &mdash; no colour or decoration</td></tr>'
        '<tr><td>&#8220;Proximity&#8221; means grouping related information close together.</td><td>True</td></tr>'
        '<tr><td>User-centered design prioritizes the convenience of the creator.</td><td><b>False</b> &mdash; the user&#8217;s perspective</td></tr></table>'
        '<table><tr><th>Looks right, but is wrong</th><th style="width:40%">Why</th></tr>'
        '<tr><td>Encryption is one of the four principles of design.</td><td>It is security, not design.</td></tr>'
        '<tr><td>A persona includes the server&#8217;s performance.</td><td>A persona is about the user.</td></tr>'
        '<tr><td>Proximity makes the most important thing stand out.</td><td>That is contrast; proximity groups.</td></tr></table>'))
    # slides 24-26: UCD, usability and accessibility, exam-style
    p.append(page(
        '<h2>Part 4 &middot; User-centered design (UCD)</h2>'
        + dg(UCDLOOP)
        + term('user-centered design', 'A design approach that designs websites and services from the perspective of the user, '
               'rather than the convenience of the creator.',
               'نهج بيخلّي فهم المستخدمين واحتياجاتهم وسياق استخدامهم أساس لقرارات التصميم.')
        + '<p>UCD begins from &#8220;what the user needs&#8221; and &#8220;in what situation it will be used&#8221;. Setting up a '
        'persona is one specific way of practising it. The Arabic book adds: the team organises the information, designs the '
        'solution, tests it with users, and improves it again and again; a persona is a possible tool in this process, not '
        'always a requirement.</p>'
        + term('usability', 'How easily (and effectively) users can do their task on the site.', 'سهولة وفاعلية إنجاز المهمة.')
        + term('accessibility', 'The content and interface can be used by people with different abilities and needs, including '
               'people with disabilities.', 'إن الأشخاص ذوي الإعاقة يقدروا يستخدموا الموقع ويتفاعلوا معاه.')
        + '<div class="summary"><p><b>Exam-style question &middot; 6 marks.</b> Explain why a designer creates a persona and a '
        'wireframe before choosing colors and fonts. Refer to: the user&#8217;s needs and reaching agreement with stakeholders.</p>'
        '<p class="ar">خطة الإجابة: الشخصية بتقول المستخدم محتاج إيه وبتمنع التصميم يتوه؛ المخطط بيحدد المكان والأولوية؛ '
        'الألوان الأول بتودّي للأذواق، والمخطط الأول بيسهّل الاتفاق.</p></div>'))
    # slides 27-30: engineer, new context, reflect, key takeaway
    p.append(page(
        '<h2>Think as an engineer &middot; a community clinic&#8217;s website</h2>'
        '<div class="summary hw"><p>A community clinic wants a simple website so patients can find opening hours, services and '
        'directions. 1 &middot; Ask eight to ten classmates what they would look for first; record the answers in a tally '
        'table. 2 &middot; Group the answers into user types, and add a patient with low vision and someone with no home '
        'Internet using a library computer: what does each need most? 3 &middot; Order the four home-page blocks from your '
        'tally, not your taste, and choose one CRAP principle for the user you added.</p>'
        '<p class="ar">تلميح: أكتر حاجة اتكررت في جدولك تبقى فوق. وبعدين اسأل عن كل جزء: بيبرز، ولا بيوحّد، ولا بينظّم، ولا بيجمّع؟</p></div>'
        '<h2>In a new context &middot; a cluttered results page</h2>'
        '<table><tr><th style="width:16%">Tool</th><th>One answer</th><th style="width:32%">What it improves</th></tr>'
        '<tr><td class="k">Persona</td><td>a busy parent, on a phone, who wants one child&#8217;s grades</td><td>the team designs for a real need</td></tr>'
        '<tr><td class="k">Wireframe</td><td>a search by the child&#8217;s name, and the grades at the top</td><td>the most needed information comes first</td></tr>'
        '<tr><td class="k">CRAP</td><td>proximity: each subject next to its grade</td><td>the grades read clearly, as groups</td></tr></table>'
        '<h2>Reflect &amp; challenge</h2>'
        '<div class="summary hw"><p>On a website you find confusing, which CRAP principle seems most broken, and why? Your '
        'clinic can fund only one accessibility improvement this year: for the low-vision or no-Internet user, choose one CRAP '
        'principle &mdash; and say what you would give up to make room for it.</p></div>'
        '<h2>Key takeaway &middot; lesson 4-2</h2><div class="summary">'
        '<p>Persona (who) &rarr; wireframe (where) &rarr; CRAP (make it clear) &rarr; UCD (decide for the user). Design from '
        'the user inward.</p>'
        '<p class="ar">شخصية المستخدم (مين) ← المخطط الهيكلي (فين) ← CRAP (اجعله واضح) ← التصميم المتمحور حول المستخدم.</p></div>'))
    # slides 31-35: Qureo 40, let and const, the error, when to use const, the six signs
    p.append(page(
        '<h2>Part 5 &middot; On the platform: const, and comparing values (Qureo chapter 40)</h2>'
        '<div class="fcrow"><div>'
        + code('let students = 30;\nstudents = 31;\nconsole.log(students);\n\nconst school = "Nile School";\nconsole.log(school);\n\nschool = "New School";')
        + '</div><div><table><tr><th style="width:24%">Word</th><th>It means</th></tr>'
        '<tr><td class="k">let</td><td>a box whose value can change later</td></tr>'
        '<tr><td class="k">const</td><td>a constant: a box whose value cannot be given a new one</td></tr></table>'
        '<p>It prints <b>31</b> and <b>Nile School</b>. Then the last line stops the program: '
        '<b>TypeError: Assignment to constant variable.</b></p></div></div>'
        '<p>Use <b>const</b> for values that should never change: a price, the school&#8217;s name, the days of the week. Use '
        '<b>let</b> for a score, a total, a counter. If the program changes a const by mistake, JavaScript stops and tells you.</p>'
        '<table><tr><th style="width:12%">Sign</th><th>Means</th><th style="width:20%">Example</th><th style="width:14%">Gives</th></tr>'
        '<tr><td class="k">&lt;</td><td>is less than</td><td class="k">3 &lt; 5</td><td>true</td></tr>'
        '<tr><td class="k">&gt;</td><td>is greater than</td><td class="k">3 &gt; 5</td><td>false</td></tr>'
        '<tr><td class="k">&lt;=</td><td>is less than or equal to</td><td class="k">5 &lt;= 5</td><td>true</td></tr>'
        '<tr><td class="k">&gt;=</td><td>is greater than or equal to</td><td class="k">4 &gt;= 5</td><td>false</td></tr>'
        '<tr><td class="k">===</td><td>is equal to</td><td class="k">5 === 5</td><td>true</td></tr>'
        '<tr><td class="k">!==</td><td>is not equal to (the inequality sign)</td><td class="k">5 !== 5</td><td>false</td></tr></table>'
        '<p>The <b>=</b> always comes second: <b>&lt;=</b> and <b>&gt;=</b>.</p>'))
    # slides 36-39: compare, the ticket, the edge and not equal, predict
    p.append(page(
        '<h2>A ticket by age</h2>'
        '<div class="fcrow"><div>'
        + code('const age = 10;\nif (age < 6) {\n  console.log("Free");\n} else if (age <= 12) {\n  console.log("Child ticket: 10 pounds");\n} else {\n  console.log("Adult ticket: 20 pounds");\n}')
        + '</div><div><table><tr><th>age</th><th>Prints</th></tr>'
        '<tr><td>4</td><td>Free</td></tr><tr><td>10</td><td>Child ticket: 10 pounds</td></tr>'
        '<tr><td>12</td><td>Child ticket: 10 pounds (12 &lt;= 12)</td></tr><tr><td>13</td><td>Adult ticket: 20 pounds</td></tr></table></div></div>'
        '<h2>The edge, and not equal</h2>'
        '<div class="fcrow"><div>'
        + code('let score = 50;\n\nif (score >= 50) {\n  console.log("Pass");\n}\nif (score > 50) {\n  console.log("Above 50");\n}')
        + '<p>Only <b>Pass</b>: 50 &gt;= 50 is true, 50 &gt; 50 is false.</p></div><div>'
        + code('let answer = "Giza";\n\nif (answer !== "Cairo") {\n  console.log("Try again");\n} else {\n  console.log("Correct!");\n}')
        + '<p><b>Try again</b>: "Giza" !== "Cairo" is true.</p></div></div>'
        '<table><tr><th>Predict</th><th style="width:40%">Gives</th></tr>'
        '<tr><td class="k">8 &gt; 3</td><td>true</td></tr><tr><td class="k">8 &lt;= 3</td><td>false</td></tr>'
        '<tr><td class="k">7 &gt;= 7</td><td>true</td></tr><tr><td class="k">7 &lt; 7</td><td>false</td></tr>'
        '<tr><td class="k">"red" !== "blue"</td><td>true</td></tr><tr><td class="k">10 % 2 !== 0</td><td>false: 10 % 2 is 0</td></tr></table>'))
    # slides 40-44: Qureo 41, while, the countdown, a loop that never ends, which loop
    p.append(page(
        '<h2>Part 6 &middot; On the platform: while statements (Qureo chapter 41)</h2>'
        + dg(WHILED)
        + '<div class="fcrow"><div>'
        + code('let n = 3;\nwhile (n > 0) {\n  console.log(n);\n  n = n - 1;\n}\nconsole.log("Go!");')
        + '</div><div><table><tr><th>n</th><th>n &gt; 0</th><th>Prints</th></tr>'
        '<tr><td>3</td><td>true</td><td>3</td></tr><tr><td>2</td><td>true</td><td>2</td></tr>'
        '<tr><td>1</td><td>true</td><td>1</td></tr><tr><td>0</td><td>false: the loop ends</td><td>Go!</td></tr></table></div></div>'
        '<p><b>while</b> checks its condition; while it is true, the block runs and the program goes back to check again; when '
        'it is false, the loop ends. <b>Watch out:</b> without <b>n = n - 1;</b>, n stays 3, n &gt; 0 is always true, and the '
        'loop never ends.</p>'
        '<table><tr><th style="width:50%">for &hellip; of</th><th>while</th></tr>'
        '<tr><td>go through every item of a list, once each</td><td>repeat until something happens</td></tr>'
        '<tr><td>it stops by itself at the end of the list</td><td>you may not know how many times; you must make the condition become false</td></tr></table>'))
    # slides 45-50: count up, predict, Qureo 42, the bike, quick-fire, what we learned
    p.append(page(
        '<h2>Count up, and predict</h2>'
        '<div class="fcrow"><div>'
        + code('let n = 1;\nwhile (n <= 5) {\n  console.log(n);\n  n = n + 1;\n}')
        + '<p>Prints 1, 2, 3, 4, 5. With &lt; instead of &lt;=, the last number is 4.</p></div><div>'
        + code('let x = 1;\nwhile (x < 20) {\n  x = x * 2;\n}\nconsole.log(x);')
        + '<p>Prints <b>32</b>: x goes 1, 2, 4, 8, 16, 32; the block runs 5 times. If x started at 30, it would print 30: the '
        'block never runs.</p></div></div>'
        '<h2>Part 7 &middot; Review of chapters 40-41 (Qureo chapter 42): the bike</h2>'
        + code('const price = 100;\nlet saved = 0;\nlet week = 0;\n\nwhile (saved < price) {\n  saved = saved + 15;\n  week = week + 1;\n}\nconsole.log("Week " + week + ": " + saved + " pounds");')
        + '<p>Prints <b>Week 7: 105 pounds</b>: after 6 weeks, 90 is still less than 100. At 20 a week: Week 5: 100 pounds. At '
        '25: Week 4. Writing price = 150; later stops the program: price is a const.</p>'
        '<h2>What we learned</h2><div class="summary">'
        '<p>A persona pictures one typical user, built on data. A wireframe fixes placement and priority before any colour, so '
        'stakeholders agree on structure, not taste. Contrast highlights, repetition unifies, alignment orders (right to left in '
        'Arabic), proximity groups. UCD starts from the user&#8217;s needs, tests with users and improves &mdash; for usability '
        'and accessibility.</p>'
        '<p>const cannot change; &lt; &gt; &lt;= &gt;= === !== give true or false; while repeats while its condition is true.</p></div>'))
    p.append(page('<h2>Class work</h2><p class="ar">شغل الحصة — نحل دول سوا.</p>'
                  + exercise(1, 1) + exercise(2, 2)))
    p.append(page('<h2>Class work</h2><p class="ar">كمّل مع زميلك.</p>'
                  + exercise(3, 3)))
    p.append(page('<h2>Class work &middot; on the platform</h2><p class="ar">اقرا الكود وجاوب.</p>'
                  + exercise(4, 4)))
    p.append(page('<h2>Class work &middot; on the platform</h2><p class="ar">قارن وجاوب.</p>'
                  + exercise(5, 5)))
    p.append(page('<h2>Class work &middot; on the platform</h2><p class="ar">اقرا الكود وجاوب.</p>'
                  + exercise(6, 6)))
    return head + ''.join(p) + lastpage('booklet') + tail
