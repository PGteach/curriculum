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
