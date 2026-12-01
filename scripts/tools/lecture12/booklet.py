# ------------------------------------------------------------------ booklet
def booklet(head, tail):
    """The booklet follows the deck slide by slide, in the same order, so what
    a student revises from is what they were taught from. The slide numbers
    in the comments are the deck's; keep them in step when either changes.
    The demos print as tables and as the code students ran. The title and
    the exam QR have no page."""
    MEDIA, DIRECTION, COMBINE = slide_svg("MEDIA"), slide_svg("DIRECTION"), slide_svg("COMBINE")
    SWITCHD, CANDY = slide_svg("SWITCHD"), slide_svg("CANDY")

    def code(t):
        return '<div class="code">' + esc(t) + '</div>'

    p = []
    # slides 2-7: recap, unit 4, the hook, the guiding question, the map, explore
    p.append(page(
        masthead('Student Booklet')
        + '<h2>Before we start &middot; lesson 3-3 and Qureo 34-36</h2>'
        '<table><tr><th style="width:30%">Word</th><th>Meaning</th></tr>'
        '<tr><td class="k">HTML / CSS / JavaScript</td><td>structure / appearance / behavior</td></tr>'
        '<tr><td class="k">Semantic HTML</td><td>tags that say what a part is: header, nav, main, footer</td></tr>'
        '<tr><td class="k">Responsive design</td><td>one page that fits every screen</td></tr></table>'
        '<h2>Unit 4 &middot; Web and Media Design</h2>'
        '<table><tr><th style="width:12%">Lesson</th><th>Title</th></tr>'
        '<tr><td class="k">4-1</td><td>Types and characteristics of media &mdash; today</td></tr>'
        '<tr><td class="k">4-2</td><td>Information design and user experience for websites</td></tr>'
        '<tr><td class="k">4-3</td><td>Methods for evaluating websites</td></tr>'
        '<tr><td class="k">4-4</td><td>The iterative improvement process for websites</td></tr></table>'
        '<h2>Why a website at all?</h2>'
        '<p>TV reaches millions at once, but only one way. Radio can be received almost anywhere, but conveys sound only. A '
        'newspaper lasts on paper without the Internet. A website combines text, images and video, updates at any time, and '
        'can even respond through forms &mdash; while SNS (social networking services) spreads news the fastest of all.</p>'
        '<div class="summary"><p><b>Today&#8217;s question.</b> What are the strengths and constraints of different media, and '
        'how do you choose the right one for a purpose and audience?</p>'
        '<p class="ar">إيه نقاط القوة والقيود في الوسائط المختلفة، وإزاي تختار الوسيلة المناسبة لغرض وجمهور معيّنين؟</p></div>'))
    # slides 8-10: five media, the explorer, the book's table
    p.append(page(
        '<h2>Part 1 &middot; Comparison of the characteristics of different media</h2>'
        + dg(MEDIA)
        + '<table><tr><th style="width:15%">Medium</th><th style="width:22%">Information conveyed</th><th>Characteristics</th></tr>'
        '<tr><td class="k">TV</td><td>Video + audio</td><td>Reaches many people simultaneously. Appeals to sight and hearing. One-way, from sender to receiver.</td></tr>'
        '<tr><td class="k">Radio</td><td>Audio</td><td>Appeals only to hearing. Can be received almost anywhere and alongside other tasks. One-way.</td></tr>'
        '<tr><td class="k">Newspaper</td><td>Text + images</td><td>Remains physically as a printed medium. Can be read without an Internet connection. One-way.</td></tr>'
        '<tr><td class="k">Website</td><td>Text + images + video + audio</td><td>Diverse information can be combined. Can be updated at any time. Basically one-way, but two-way interaction is possible through forms, comments, etc.</td></tr>'
        '<tr><td class="k">SNS</td><td>Text + images + video + audio</td><td>Highly effective at spreading information rapidly. Users can post and share information. Two-way.</td></tr></table>'
        '<p class="ar">الكتاب العربي: التلفزيون «عادةً» اتجاه واحد، والراديو بيتسمع وانت ماشي أو بتعمل حاجة تانية حسب التغطية ووسيلة الاستقبال.</p>'))
    # slides 11-13: one-way and two-way, which medium, pause and think
    p.append(page(
        '<h2>One-way or two-way?</h2>'
        + dg(DIRECTION)
        + term('one-way', 'From sender to receiver only: TV, radio, a newspaper.', 'اتجاه واحد: من المرسِل للمستقبِل بس.')
        + term('two-way', 'Users can respond and share: SNS; a website, through forms and comments.', 'اتجاهين: المستخدمين يقدروا يردّوا ويشاركوا.')
        + '<table><tr><th>Clue</th><th style="width:22%">Medium</th></tr>'
        '<tr><td>Appeals only to hearing; you can listen while doing other tasks</td><td>Radio</td></tr>'
        '<tr><td>Remains on paper; read it with no Internet</td><td>Newspaper</td></tr>'
        '<tr><td>Video and sound to many people at the same time</td><td>TV</td></tr>'
        '<tr><td>Users post and share; news spreads fastest</td><td>SNS</td></tr>'
        '<tr><td>Mixes text, images and video; updated at any time</td><td>Website</td></tr></table>'
        '<div class="summary hw"><p><b>Pause &amp; think.</b> To reach the most people at once: TV (or SNS ads). To let them '
        'respond to you: SNS, or a website with a form or comments.</p></div>'))
    # slides 14-16: strengths, constraints, strength or constraint
    p.append(page(
        '<h2>Part 2 &middot; Strengths and constraints of websites</h2>'
        '<table><tr><th style="width:6%">#</th><th style="width:24%">Strength</th><th>What it means</th></tr>'
        '<tr><td>1</td><td class="k">Diverse</td><td>Text, images and video can be combined and presented.</td></tr>'
        '<tr><td>2</td><td class="k">Updatable</td><td>Information can be updated at any time.</td></tr>'
        '<tr><td>3</td><td class="k">Global</td><td>Can be accessed from almost anywhere in the world (the Arabic book: wherever there is a suitable network).</td></tr>'
        '<tr><td>4</td><td class="k">Two-way</td><td>Two-way interaction with users is possible through forms, comments, etc.</td></tr>'
        '<tr><td>5</td><td class="k">Just a browser</td><td>No dedicated app installation is required (the Arabic book: some web apps can also be installed).</td></tr></table>'
        '<table><tr><th style="width:6%">#</th><th style="width:24%">Constraint</th><th>What it means</th></tr>'
        '<tr><td>1</td><td class="k">Needs the Internet</td><td>Normally requires an Internet connection (unless the page is cached). Most functions need a network; some sites offer limited content offline.</td></tr>'
        '<tr><td>2</td><td class="k">Users must come to it</td><td>Information does not reach users unless they actively access it &mdash; unless the service sends notifications or uses other channels.</td></tr>'
        '<tr><td>3</td><td class="k">Speed differs</td><td>Display and loading speed may differ with the user&#8217;s device and network.</td></tr></table>'
        '<table><tr><th>About a website</th><th style="width:36%">Strength or constraint?</th></tr>'
        '<tr><td>The prices can be changed in a minute</td><td>Strength &mdash; updatable</td></tr>'
        '<tr><td>Nobody sees the new offer unless they open the site</td><td>Constraint &mdash; users must come to it</td></tr>'
        '<tr><td>On an old phone with a weak signal, it loads slowly</td><td>Constraint &mdash; speed differs</td></tr>'
        '<tr><td>Customers can send a question through a form</td><td>Strength &mdash; two-way</td></tr></table>'))
    # slides 17-19: worked example, exam warning, choosing by purpose
    p.append(page(
        '<h2>Worked example &middot; true or false?</h2>'
        '<table><tr><th>Statement</th><th style="width:34%">Answer</th></tr>'
        '<tr><td>A website can present diverse information such as text, images, and video in combination.</td><td>True &mdash; a strength of websites</td></tr>'
        '<tr><td>TV is a medium that allows two-way interaction with users.</td><td><b>False</b> &mdash; TV is one-way</td></tr>'
        '<tr><td>SNS is a medium highly effective at spreading information rapidly.</td><td>True</td></tr>'
        '<tr><td>A website normally can be viewed even without an Internet connection.</td><td><b>False</b> &mdash; it needs the Internet</td></tr></table>'
        '<table><tr><th>Looks right, but is false</th><th style="width:40%">Why</th></tr>'
        '<tr><td>Information automatically reaches users of a website without them accessing it.</td><td>Users must come to the site: a constraint.</td></tr>'
        '<tr><td>Radio conveys information through video and audio.</td><td>Radio is audio only.</td></tr>'
        '<tr><td>Newspapers are the fastest way to spread information.</td><td>SNS spreads it fastest.</td></tr>'
        '<tr><td>One medium is enough for every purpose.</td><td>Choose by purpose and audience; combine media.</td></tr></table>'
        '<h2>Part 3 &middot; Choosing media according to purpose</h2>'
        '<table><tr><th style="width:30%">Purpose</th><th style="width:24%">Suitable media</th><th>Reason</th></tr>'
        '<tr><td class="k">Inform many people at once</td><td>TV, SNS ads</td><td>Wide reach</td></tr>'
        '<tr><td class="k">Provide detailed information</td><td>Website</td><td>No limit on information volume; viewed at any time</td></tr>'
        '<tr><td class="k">Deliver directly to specific people</td><td>Email, direct messages</td><td>Delivered individually</td></tr>'
        '<tr><td class="k">Spread by word of mouth</td><td>SNS</td><td>Users voluntarily share and spread it</td></tr></table>'
        '<p class="ar">والكتاب العربي بيزوّد: الاختيار بيعتمد كمان على الموارد المتاحة.</p>'))
    # slides 20-24: pick the medium, combining, worked example (2), a new product, exam-style
    p.append(page(
        '<h2>Pick the medium</h2>'
        '<table><tr><th>Situation</th><th style="width:26%">Best fit</th></tr>'
        '<tr><td>Parents read the full exam timetable, at any time</td><td>Website</td></tr>'
        '<tr><td>Millions see a new advert tonight, with video</td><td>TV (SNS ads also reach many)</td></tr>'
        '<tr><td>Customers share a caf&eacute;&#8217;s new offer with friends</td><td>SNS</td></tr>'
        '<tr><td>Each parent gets their own child&#8217;s grades</td><td>Email / direct message</td></tr>'
        '<tr><td>A farmer driving a tractor wants the weather news</td><td>Radio</td></tr>'
        '<tr><td>Grandpa, with no Internet, reads the news at breakfast</td><td>Newspaper</td></tr></table>'
        '<h2>Media are often combined</h2>'
        + dg(COMBINE)
        + '<p>e.g., a TV commercial directs viewers to a website, and the website encourages spreading the information through SNS.</p>'
        '<table><tr><th>Purpose</th><th style="width:26%">Medium</th></tr>'
        '<tr><td>Make detailed information viewable at any time</td><td>Website</td></tr>'
        '<tr><td>Have users spread information by word of mouth</td><td>SNS</td></tr>'
        '<tr><td>Inform many people at once with video</td><td>TV</td></tr>'
        '<tr><td>Send campaign information directly to existing customers</td><td>Email</td></tr></table>'))
    # slides 24-28: exam-style, engineer, new context, reflect, takeaway
    p.append(page(
        '<div class="summary"><p><b>Exam-style question &middot; 6 marks.</b> Explain why an organization might use a website, '
        'TV, and SNS together rather than only one, to promote a new service. Refer to: reach, depth, and spreading by word '
        'of mouth.</p><p class="ar">خطة الإجابة: التلفزيون للانتشار، والموقع للعمق والتفاصيل، والسوشيال للتناقل — وكل وسيلة تعمل اللي هي شاطرة فيه.</p></div>'
        '<h2>Think as an engineer</h2>'
        '<div class="summary hw"><p>A public library wants to tell people about a new free reading program. 1 &middot; Survey '
        'ten people: where do they notice local announcements? 2 &middot; For a family with no home Internet, a student and '
        'the librarian: one benefit and one drawback of a website as the main channel. 3 &middot; Decide: one medium, or '
        'combine media by purpose? Two reasons.</p>'
        '<p class="ar">تلميح: ابدأ بالجمهور اللي أصعب توصله — أنهي وسيلة بتوصله فعلًا مكانه؟</p></div>'
        '<h2>In a new context</h2>'
        '<div class="summary hw"><p>A hospital wants to inform patients about new opening hours and let them ask questions. '
        'One medium for reaching many people quickly and one that allows two-way interaction, and why each fits.</p></div>'
        '<h2>Reflect &amp; challenge</h2>'
        '<div class="summary hw"><p>Which medium do you trust most for important news, and why? Plan the media mix for a '
        'school event on a budget that rules out TV &mdash; then name one audience it might still miss.</p></div>'
        '<h2>Key takeaway &middot; lesson 4-1</h2><div class="summary">'
        '<p>No medium is best for everything &mdash; match the medium to the purpose and audience, and combine media so each '
        'does what it does best.</p>'
        '<p class="ar">مفيش وسيلة هي الأحسن في كل حاجة — اختار حسب الغرض والجمهور، واجمع بين الوسائط.</p></div>'))
    # slides 29-31: Qureo 37, the if chain and the switch
    p.append(page(
        '<h2>Part 4 &middot; On the platform: switch statements (Qureo chapter 37)</h2>'
        '<p>When one value is compared with many exact values, a long <b>if &hellip; else if</b> chain can be written as a '
        '<b>switch</b>. The two programs below print the same thing.</p>'
        '<div class="fcrow"><div><b>if &hellip; else if</b>'
        + code('let light = "yellow";\n\nif (light === "red") {\n  console.log("Stop");\n} else if (light === "yellow") {\n  console.log("Get ready");\n} else if (light === "green") {\n  console.log("Go");\n} else {\n  console.log("Broken light!");\n}')
        + '</div><div><b>switch</b>'
        + code('let light = "yellow";\n\nswitch (light) {\n  case "red":\n    console.log("Stop");\n    break;\n  case "yellow":\n    console.log("Get ready");\n    break;\n  case "green":\n    console.log("Go");\n    break;\n  default:\n    console.log("Broken light!");\n}')
        + '</div></div>'
        '<table><tr><th style="width:26%">Word</th><th>It means</th></tr>'
        '<tr><td class="k">switch (light)</td><td>the value to look at</td></tr>'
        '<tr><td class="k">case "red":</td><td>one possible value; if it matches, the lines under it run</td></tr>'
        '<tr><td class="k">break;</td><td>stop here and leave the switch</td></tr>'
        '<tr><td class="k">default:</td><td>runs when no case matches (like else)</td></tr></table>'
        '<p>Both print <b>Get ready</b>.</p>'))
    # slides 32-36: how switch chooses, default, forgot the break, which to use
    p.append(page(
        '<h2>How switch chooses</h2>'
        + dg(SWITCHD)
        + '<p>switch compares the value with each case, from the top. The first case that matches runs; <b>break</b> ends the '
        'switch; <b>default</b> catches everything else. If light were "blue", it would print <b>Broken light!</b></p>'
        '<h2>Watch out: forgot the break?</h2>'
        '<div class="fcrow"><div>'
        + code('let button = 1;\nswitch (button) {\n  case 1:\n    console.log("Juice");\n  case 2:\n    console.log("Water");\n    break;\n  default:\n    console.log("No such button");\n}')
        + '</div><div><p>It prints <b>Juice</b> and then <b>Water</b>. There is no break after case 1, so the program carries '
        'on into the next case&#8217;s lines without checking it. End every case with <b>break</b>.</p>'
        '<p class="ar">من غير break، الكود بيكمّل في الـ case اللي بعدها.</p></div></div>'
        '<table><tr><th style="width:50%">switch</th><th>if &hellip; else if</th></tr>'
        '<tr><td>one value compared with exact values: a colour, a menu button, a day number</td>'
        '<td>any condition, ranges too: score &gt;= 50, age &lt; 12</td></tr></table>'))
    # slides 39-42: Qureo 38, candies, %, even or odd
    p.append(page(
        '<h2>Part 5 &middot; On the platform: modulo, % (Qureo chapter 38)</h2>'
        + dg(CANDY)
        + '<p><b>a % b</b> divides a by b and gives the <b>remainder</b>: what is left over. It is not percent.</p>'
        '<table><tr><th style="width:22%">Code</th><th>Prints</th></tr>'
        '<tr><td class="k">17 % 5</td><td>2 &mdash; 5 goes 3 times (15), 2 left</td></tr>'
        '<tr><td class="k">10 % 3</td><td>1 &mdash; 3 goes 3 times (9), 1 left</td></tr>'
        '<tr><td class="k">8 % 2</td><td>0 &mdash; nothing left</td></tr>'
        '<tr><td class="k">3 % 5</td><td>3 &mdash; 5 does not fit, all 3 are left</td></tr></table>'
        '<h2>Even or odd?</h2>'
        '<div class="fcrow"><div>'
        + code('let n = 7;\n\nif (n % 2 === 0) {\n  console.log(n + " is even");\n} else {\n  console.log(n + " is odd");\n}')
        + '</div><div><table><tr><th>n % 2</th><th>So n is</th></tr>'
        '<tr><td class="k">0</td><td>even: 2, 4, 6, 8&hellip;</td></tr>'
        '<tr><td class="k">1</td><td>odd: 1, 3, 5, 7&hellip;</td></tr></table>'
        '<p>It prints <b>7 is odd</b>.</p></div></div>'))
    # slides 43-46: the list, more uses, predict
    p.append(page(
        '<h2>Even or odd, for a whole list</h2>'
        '<div class="fcrow"><div>'
        + code('let numbers = [4, 7, 10, 13];\nfor (let n of numbers) {\n  if (n % 2 === 0) {\n    console.log(n + " is even");\n  } else {\n    console.log(n + " is odd");\n  }\n}')
        + '</div><div><table><tr><th>n</th><th>n % 2</th><th>Prints</th></tr>'
        '<tr><td>4</td><td>0</td><td>4 is even</td></tr><tr><td>7</td><td>1</td><td>7 is odd</td></tr>'
        '<tr><td>10</td><td>0</td><td>10 is even</td></tr><tr><td>13</td><td>1</td><td>13 is odd</td></tr></table></div></div>'
        '<h2>Every third one, and the last digit</h2>'
        '<div class="fcrow"><div>'
        + code('let students = [1, 2, 3, 4, 5, 6, 7, 8, 9];\n\nfor (let s of students) {\n  if (s % 3 === 0) {\n    console.log(s + " gets a card");\n  }\n}')
        + '<p>Students 3, 6 and 9 get a card.</p></div><div>'
        '<table><tr><th>Idea</th><th>Code</th></tr>'
        '<tr><td>every 3rd one</td><td class="k">s % 3 === 0</td></tr>'
        '<tr><td>even</td><td class="k">n % 2 === 0</td></tr>'
        '<tr><td>odd</td><td class="k">n % 2 === 1</td></tr>'
        '<tr><td>the last digit</td><td class="k">n % 10</td></tr></table></div></div>'
        '<table><tr><th>Predict</th><th style="width:40%">Answer</th></tr>'
        '<tr><td>20 % 6</td><td>2 &mdash; 6 goes 3 times (18)</td></tr>'
        '<tr><td>15 % 5</td><td>0</td></tr>'
        '<tr><td>4 % 9</td><td>4 &mdash; 9 does not fit into 4</td></tr>'
        '<tr><td>23 sweets, 4 children</td><td>5 each, 3 left: 23 % 4 is 3</td></tr></table>'))
    # slides 47-50: Qureo 39, the rota, quick-fire, what we learned
    p.append(page(
        '<h2>Part 6 &middot; Review of chapters 37-38 (Qureo chapter 39)</h2>'
        '<p>A class duty rota: <b>day % 3</b> can only be 0, 1 or 2, and <b>switch</b> picks whose turn it is.</p>'
        + code('let day = 4;\nlet turn = day % 3;\n\nswitch (turn) {\n  case 0:\n    console.log("Day " + day + ": Omar cleans the board");\n    break;\n  case 1:\n    console.log("Day " + day + ": Mona cleans the board");\n    break;\n  case 2:\n    console.log("Day " + day + ": Ali cleans the board");\n    break;\n}')
        + '<p>Day 4 prints <b>Mona</b> (4 % 3 is 1); day 5, Ali; day 6, Omar; day 7, Mona again.</p>'
        '<table><tr><th>Quick-fire</th><th style="width:34%">Answer</th></tr>'
        '<tr><td>The word that ends a case and leaves the switch</td><td>break</td></tr>'
        '<tr><td>The part that runs when no case matches</td><td>default</td></tr>'
        '<tr><td>11 % 4</td><td>3</td></tr>'
        '<tr><td>The condition for &#8220;n is even&#8221;</td><td>n % 2 === 0</td></tr></table>'
        '<h2>What we learned</h2><div class="summary">'
        '<p>TV reaches many at once; radio is sound only; a newspaper needs no Internet &mdash; all one-way. A website is diverse, '
        'updatable, global, two-way and needs just a browser, but needs the Internet, users must come to it, and its speed '
        'differs. SNS spreads fastest. Choose by purpose and audience, and combine media.</p>'
        '<p>switch compares one value with each case; break leaves; default catches the rest. a % b is the remainder.</p></div>'))
    p.append(page('<h2>Class work</h2><p class="ar">شغل الحصة — نحل دول سوا.</p>'
                  + exercise(1, 1) + exercise(2, 2)))
    p.append(page('<h2>Class work</h2><p class="ar">كمّل مع زميلك.</p>'
                  + exercise(3, 3)))
    p.append(page('<h2>Class work &middot; on the platform</h2><p class="ar">اقرا الكود وجاوب.</p>'
                  + exercise(4, 4)))
    p.append(page('<h2>Class work &middot; on the platform</h2><p class="ar">احسب باقي القسمة.</p>'
                  + exercise(5, 5)))
    p.append(page('<h2>Class work &middot; on the platform</h2><p class="ar">اقرا الكود وجاوب.</p>'
                  + exercise(6, 6)))
    return head + ''.join(p) + lastpage('booklet') + tail
