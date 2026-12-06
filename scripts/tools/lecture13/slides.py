SLIDES = []
A = SLIDES.append

# a revealed answer to an open question is stamped with a tick, as a true
# statement is; plain "reveal rv" (a cross) is kept for false statements
QA = "reveal rv tf-t"

# 1 title
A(s("dark",
    '<div class="rise eyebrow" id="lectureBadge">Programming &amp; Artificial Intelligence</div>',
    h2("Who is this page for?", "font-size:clamp(34px,6vw,86px);max-width:18ch"),
    sub("A website that makes sense to its designer can still confuse its visitors. Today: how designers plan a page around the people who use it. And on the platform: <b>const</b>, the comparison signs, and the <b>while</b> loop.",
        "max-width:58ch;margin-top:1rem"),
    ar("موقع ممكن يبقى مفهوم لمصممه ويلخبط زواره. النهارده: إزاي المصممين بيخططوا الصفحة حوالين الناس اللي هتستخدمها. وعلى المنصة: const، وعلامات المقارنة، و while.")))

# 2 recap -- lesson 4-1 and Qureo 37-39
A(s("",
    eyebrow("Before we start &#183; Lesson 4-1 and Qureo 37-39"),
    h2("Last time: which medium fits the message", "max-width:30ch"),
    '<table class="rise">'
    '<tr><th>Word</th><th>Meaning</th></tr>'
    '<tr><td><b>One-way / two-way</b></td><td>TV, radio and newspapers only send; SNS and website forms let people answer</td></tr>'
    '<tr><td><b>Website</b></td><td>diverse, updatable, global &#8212; but needs the Internet, and users must come to it</td></tr>'
    '<tr><td><b>Choose by purpose</b></td><td>wide reach, detail, direct, word of mouth &#8212; and combine media</td></tr>'
    '<tr><td><b>switch / %</b></td><td>one value, many cases / the remainder after dividing</td></tr>'
    '</table>',
    sub("We chose a website. Today, the next step: plan it around the people who will use it.", "max-width:60ch;margin-top:.9rem"),
    ar("في الدرس 4-1 اخترنا الوسيلة حسب الغرض والجمهور. ولما الوسيلة تبقى موقع، الخطوة اللي بعدها: نفهم المستخدم وننظم المعلومات حوالين احتياجاته.")))

# 3 where we are in Unit 4
A(s("",
    eyebrow("Unit 4 &#183; Web and Media Design"),
    h2("Where we are in Unit 4", "max-width:24ch"),
    '<div class="rise timeline">'
    '<div class="tl"><h3>4-1 &#183; Types and characteristics of media</h3><p>Done: choose the medium by purpose and audience</p></div>'
    '<div class="tl"><h3>4-2 &#183; Information design and user experience</h3><p>Today: plan a website around the people who use it</p></div>'
    '<div class="tl"><h3>4-3 &#183; Methods for evaluating websites</h3><p>How do we know a website works well?</p></div>'
    '<div class="tl"><h3>4-4 &#183; The iterative improvement process</h3><p>Make it, test it, make it better, again</p></div>'
    '</div>',
    ar("الوحدة الرابعة: 4-1 خلصناه. النهارده 4-2: تصميم المعلومات وتجربة المستخدم. وبعده 4-3 طرق تقييم المواقع، و 4-4 التحسين المتكرر.")))

# 4 hook -- the book's opening paragraph
A(s("",
    eyebrow("Why plan for the user?"),
    h2("Clear to the designer, confusing to the visitor", "max-width:24ch"),
    sub("A website that makes sense to its designer can still confuse its visitors. So good design begins with the <b>user</b>, not the creator. Designers first picture a real user (a <b>persona</b>), sketch where information goes before choosing any colours (a <b>wireframe</b>), and follow four simple principles &#8212; <b>contrast, repetition, alignment and proximity</b> &#8212; so the page is clear at a glance.",
        "max-width:60ch;margin-top:1rem"),
    '<div class="rise" style="margin-top:1rem;padding:clamp(12px,1.5vw,22px);background:var(--gold-pale);border-radius:12px;max-width:62ch">'
    '<p style="font-size:clamp(14px,1.6vw,21px)"><b>Hands up:</b> think of a website or app that confused you. What went wrong &#8212; you could not <b>find</b> something, could not <b>read</b> it, or did not know what to <b>press</b>? Remember it.</p></div>',
    ar("موقع ممكن يبقى منطقي لمصممه بس يلخبط زواره. عشان كده التصميم لازم يعتمد على فهم المستخدم واحتياجاته وسياق استخدامه، مش على ذوق المصمم بس.")))

# 5 guiding question
A(s("dark",
    eyebrow("Today&#8217;s question"),
    h2("How do designers plan a website around its users, and what principles make a page clear and easy to use?",
       "max-width:30ch"),
    ar("السؤال الرئيسي: إزاي المصممين بيخططوا لموقع حوالين مستخدميه، وإيه المبادئ اللي بتخلّي الصفحة واضحة وسهلة الاستخدام؟")))

# 6 the map
A(s("",
    eyebrow("Today&#8217;s map &#183; a long one"),
    h2("Four parts from the book, three on the platform", "max-width:26ch"),
    '<div class="rise kit">'
    '<div class="card"><div class="ico">&#128105;</div><div class="role">Part 1</div><h3>Persona</h3><p>Who is the user?</p></div>'
    '<div class="card"><div class="ico">&#128208;</div><div class="role">Part 2</div><h3>Wireframe</h3><p>What goes where?</p></div>'
    '<div class="card"><div class="ico">&#11088;</div><div class="role">Part 3</div><h3>CRAP</h3><p>Four principles of design</p></div>'
    '<div class="card"><div class="ico">&#129489;</div><div class="role">Part 4</div><h3>UCD</h3><p>Decide for the user</p></div>'
    '</div>'
    '<div class="rise kit" style="margin-top:.7rem">'
    '<div class="card"><div class="ico">&#128274;</div><div class="role">Qureo 40</div><h3>const, &lt; &gt;</h3><p>Fixed values, comparisons</p></div>'
    '<div class="card"><div class="ico">&#128260;</div><div class="role">Qureo 41</div><h3>while</h3><p>Repeat while it is true</p></div>'
    '<div class="card"><div class="ico">&#128295;</div><div class="role">Qureo 42</div><h3>Review</h3><p>Saving up for a bike</p></div>'
    '</div>',
    ar("خريطة المحاضرة: 1 شخصية المستخدم. 2 المخطط الهيكلي. 3 مبادئ التصميم الأربعة. 4 التصميم المتمحور حول المستخدم. وعلى المنصة: الفصل 40 const وعلامات المقارنة، والفصل 41 while، والفصل 42 مراجعة.")))

# 7 explore
A(s("",
    eyebrow("Explore &#183; in pairs"),
    h2("Before you read on", "max-width:20ch"),
    sub("Think of the home page of a website you know &#8212; your school&#8217;s, a shop&#8217;s, a news site. With your partner:", "max-width:56ch;margin-top:1rem"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>who do you think the page was made <b>for</b>?</li>'
    '<li>what is the <b>first</b> thing your eye goes to? Is it what that user needs most?</li>'
    '<li>one thing on it that is <b>hard to find</b> or <b>hard to read</b>.</li>'
    '</ul>',
    sub("Keep your notes. Each part of today gives you a word for what you found.", "margin-top:.8rem;color:var(--soft)"),
    ar("فكّر في الصفحة الرئيسية لموقع تعرفه. مع زميلك: الصفحة معمولة لمين؟ إيه أول حاجة عينك بتروحلها، وهي دي اللي المستخدم محتاجها؟ وحاجة فيها صعب تتلاقى أو صعب تتقري.")))

# ---------------- part 1: persona ----------------

A(s("",
    eyebrow("Part 1 &#183; Persona"),
    h2("Picture one real user"),
    fig(PERSONA),
    sub("<b>Persona</b>: a typical user image of those who will use the website, set up as a concrete person. Details such as age, occupation, purpose and challenges are selected.",
        "max-width:60ch;margin-top:.3rem"),
    ar("شخصية المستخدم: تمثيل لنوع من المستخدمين، بيتبني قدر الإمكان على بحث أو بيانات عن أهدافهم واحتياجاتهم وسلوكهم وسياقهم وتحدياتهم.")))

A(s("",
    eyebrow("1 &#183; The book&#8217;s example"),
    h2("A persona, written out"),
    '<div class="rise pcard">'
    '<div class="pav">&#128105;</div>'
    '<div class="prow"><b>Age</b><span>in her 30s</span></div>'
    '<div class="prow"><b>Occupation</b><span>office worker</span></div>'
    '<div class="prow"><b>Purpose</b><span>wants to compare products</span></div>'
    '<div class="prow"><b>Situation</b><span>on a smartphone, during her commute</span></div>'
    '<div class="prow"><b>Challenge</b><span>wants information in a short time</span></div>'
    '<div class="prow"><b>Device</b><span>her phone</span></div>'
    '</div>',
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">So what does her page need? <span class="ans">&#8212; it must work well on a <b>phone</b>, with the <b>key facts first</b>, so she can compare quickly.</span></li>'
    '</ul>',
    sub("By setting up a persona, designers think specifically about &#8220;what this user needs&#8221;, and the direction of the design is less likely to drift.", "max-width:60ch;margin-top:.6rem"),
    ar("لما نحدد شخصية المستخدم، بنفكر بالظبط في «المستخدم ده محتاج إيه»، واتجاه التصميم بيبقى أقل عرضة إنه يتوه.")))

A(s("",
    eyebrow("1 &#183; What the Arabic book adds"),
    h2("Built on data, not on guesses", "max-width:24ch"),
    '<table class="rise">'
    '<tr><th>The Arabic book says</th><th>So</th></tr>'
    '<tr><td><b>Based on research or data</b></td><td>as far as possible: the users&#8217; goals, needs, behaviour, situation and challenges</td></tr>'
    '<tr><td><b>Age or occupation</b></td><td>only when they matter for the design</td></tr>'
    '<tr><td><b>Discuss needs, not assumptions</b></td><td>the team talks about what users need, not what each designer imagines</td></tr>'
    '<tr><td><b>A useful tool</b></td><td>but not a required step in every project</td></tr>'
    '</table>',
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">Which does NOT belong in a persona: the user&#8217;s age and job, their purpose, the server&#8217;s performance, or their challenges? <span class="ans">&#8212; <b>the server&#8217;s performance</b>: it is about the website, not the user.</span></li>'
    '</ul>',
    ar("الكتاب العربي: الشخصية بتتبني قدر الإمكان على بحث أو بيانات، والعمر أو المهنة بيتحطوا بس لو مهمين للتصميم. بتساعد الفريق يناقش احتياجات المستخدمين بدل الافتراضات الشخصية، بس مش خطوة إلزامية في كل مشروع.")))

A(s("",
    eyebrow("1 &#183; Your turn"),
    h2("Who uses a clinic&#8217;s website?", "max-width:24ch"),
    sub("A community clinic wants a website. In pairs, make one persona card: <b>who</b> they are, their <b>purpose</b>, their <b>situation</b>, and their <b>challenge</b>.", "max-width:58ch;margin-top:.6rem"),
    '<table class="rise">'
    '<tr><th>Card</th><th>One possible persona</th></tr>'
    '<tr><td><b>Who</b></td><td class="reveal"><span>Amm Hassan, 68, retired, lives near the clinic</span></td></tr>'
    '<tr><td><b>Purpose</b></td><td class="reveal"><span>find today&#8217;s opening hours and the eye clinic&#8217;s day</span></td></tr>'
    '<tr><td><b>Situation</b></td><td class="reveal"><span>his grandson&#8217;s phone; no Internet at home</span></td></tr>'
    '<tr><td><b>Challenge</b></td><td class="reveal"><span>low vision: small, pale text is hard to read</span></td></tr>'
    '<tr><td><b>So the page needs</b></td><td class="reveal"><span>the hours on top, in large, clear text</span></td></tr>'
    '</table>',
    ar("عيادة مجتمعية عايزة موقع. مع زميلك، اعملوا كارت لشخصية مستخدم: هو مين، عايز إيه، بيستخدم الموقع إزاي، وإيه اللي صعب عليه. وبعدين دوسوا وقارنوا.")))

# ---------------- part 2: wireframe ----------------

A(s("",
    eyebrow("Part 2 &#183; Wireframe"),
    h2("Decide what goes where, first"),
    fig(WIREFRAME),
    sub("<b>Wireframe</b>: a rough blueprint of the layout of a web page. It does not include colour or design decoration; it is made to decide the <b>placement</b> and <b>priority</b> of information.",
        "max-width:60ch;margin-top:.3rem"),
    ar("المخطط الهيكلي: مخطط أولي بيساعد نحدد أماكن العناصر وأولوياتها. وغالبًا بيستخدم تفاصيل بصرية قليلة عشان الفريق يركز على البنية قبل التصميم البصري النهائي.")))

A(s("",
    eyebrow("2 &#183; See it"),
    h2("From wireframe to final design"),
    wfdemo(),
    ar("دوس على 1 وبعدين 2: المخطط الهيكلي صناديق رمادي بس. في التصميم النهائي بيتضاف لون وخطوط وصور، بس كل جزء بيفضل في مكانه.")))

A(s("",
    eyebrow("2 &#183; Why first?"),
    h2("Places before colours", "max-width:24ch"),
    '<div class="rise vs">'
    '<div class="pane a"><h3>Colours and fonts first</h3><ul>'
    '<li>&#8220;I like blue.&#8221; &#8212; &#8220;I like green.&#8221;</li>'
    '<li>the discussion drifts toward <b>personal preferences</b> in appearance</li>'
    '<li>hard to agree</li>'
    '</ul></div>'
    '<div class="pane b"><h3>Wireframe first</h3><ul>'
    '<li>&#8220;What does the user need first?&#8221;</li>'
    '<li>placement and priority are fixed <b>separately</b> from visual design</li>'
    '<li>easier for <b>stakeholders</b> to reach agreement</li>'
    '</ul></div>'
    '</div>',
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">Who are the <b>stakeholders</b>? <span class="ans">&#8212; everyone with a say in the site: the owner, the designers, the developers.</span></li>'
    '<li class="reveal rv">A wireframe is the final design, with all the colours. <span class="ans">&#8212; <b>false</b>: it has no colour or decoration.</span></li>'
    '</ul>',
    ar("لو بدأنا بالألوان والخطوط، النقاش بيروح للأذواق الشخصية. لو حددنا مكان وأولوية المعلومات الأول، أصحاب المصلحة بيوصلوا لاتفاق أسهل.")))

A(s("",
    eyebrow("2 &#183; Your turn"),
    h2("Wireframe the clinic&#8217;s home page", "max-width:24ch"),
    sub("Draw four boxes in your notebook &#8212; no colours. Which block goes at the top, for Amm Hassan?", "max-width:58ch;margin-top:.6rem"),
    '<table class="rise">'
    '<tr><th>Block</th><th>Where, and why</th></tr>'
    '<tr><td><b>Opening hours</b></td><td class="reveal"><span>top: the thing most users look for first</span></td></tr>'
    '<tr><td><b>Services</b></td><td class="reveal"><span>second: what the clinic can do for you</span></td></tr>'
    '<tr><td><b>Directions</b></td><td class="reveal"><span>third: how to get there</span></td></tr>'
    '<tr><td><b>Photo of the building</b></td><td class="reveal"><span>last, or small: nice, but not what people need first</span></td></tr>'
    '</table>',
    sub("Your order may differ &#8212; that is fine, if you can give the user&#8217;s reason.", "margin-top:.7rem;color:var(--soft)"),
    ar("ارسم أربع صناديق في الكشكول من غير ألوان. أنهي جزء يبقى فوق؟ ترتيبك ممكن يختلف — المهم يكون عندك سبب من احتياج المستخدم.")))

# ---------------- part 3: the four principles of design ----------------

A(s("",
    eyebrow("Part 3 &#183; The four principles of design"),
    h2("C, R, A, P"),
    '<table class="rise">'
    '<tr><th>Principle</th><th>Description (purpose)</th><th>Techniques and examples</th></tr>'
    '<tr><td><b>Contrast</b></td><td>make the priority of information clear; highlight the most important elements at once</td><td>large, bold headings; an accent colour for important buttons (e.g. Buy)</td></tr>'
    '<tr><td><b>Repetition</b></td><td>repeat some features so the whole design is consistent, and users do not get lost</td><td>the same colour, size and font for headings on every page; matching bullet icons</td></tr>'
    '<tr><td><b>Alignment</b></td><td>line every element up on a common edge, giving the screen order</td><td>align the left edges of text and images; one rule: centre or left</td></tr>'
    '<tr><td><b>Proximity</b></td><td>put related information close together, so it is seen as one group</td><td>group a product&#8217;s image, name and price; leave space between items</td></tr>'
    '</table>',
    ar("المبادئ الأربعة للتصميم (CRAP): التباين يبرز الأهم، والتكرار يوحّد الشكل، والمحاذاة تنظّم الشاشة على خط واحد، والتقارب يجمع المعلومات المرتبطة.")))

A(s("",
    eyebrow("3 &#183; In one picture"),
    h2("Highlight, unify, order, group"),
    fig(CRAPD),
    sub("A quick way to remember them: <b>contrast</b> highlights, <b>repetition</b> unifies, <b>alignment</b> orders, <b>proximity</b> groups.", "max-width:60ch;margin-top:.3rem"),
    ar("طريقة سهلة تفتكرهم: التباين بيبرز، والتكرار بيوحّد، والمحاذاة بتنظّم، والتقارب بيجمّع.")))

A(s("",
    eyebrow("3 &#183; Try it"),
    h2("Fix the page"),
    crapfix(),
    ar("صفحة مكركبة. شغّل مبدأ واحد كل مرة وشوف إيه اللي اتغيّر. وبعد الأربعة، دوس Messy again وقارن.")))

A(s("",
    eyebrow("3 &#183; What the Arabic book adds"),
    h2("Three things to be careful about", "max-width:26ch"),
    '<table class="rise">'
    '<tr><th>Principle</th><th>The Arabic book adds</th></tr>'
    '<tr><td><b>Contrast</b></td><td>keep text easy to read, and do not rely on colour alone (a bold word or an icon helps too)</td></tr>'
    '<tr><td><b>Alignment</b></td><td>follow the language direction and the design grid: in Arabic, the main text runs from right to left</td></tr>'
    '<tr><td><b>All four</b></td><td>they organise how the page looks, but they do not replace usability or accessibility standards</td></tr>'
    '</table>',
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">On an Arabic page, which edge do you align the text to? <span class="ans">&#8212; the <b>right</b>, following the language, with consistent rules.</span></li>'
    '</ul>',
    ar("الكتاب العربي: التباين مع مراعاة سهولة القراءة وعدم الاعتماد على اللون وحده. المحاذاة حسب اتجاه اللغة وشبكة التصميم، وفي العربي من اليمين للشمال. والمبادئ دي ما بتحلّش محل معايير قابلية الاستخدام وإمكانية الوصول.")))

A(s("",
    eyebrow("3 &#183; Play"),
    h2("Which principle is it?"),
    sorter(),
    ar("اقرا التحسين، واختار المبدأ. لو غلطت، اسأل نفسك: بيبرز، ولا بيوحّد، ولا بينظّم، ولا بيجمّع؟")))

A(s("",
    eyebrow("3 &#183; Worked example"),
    h2("True or false?"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="reveal rv tf-t">A &#183; A persona is a typical user image of those who will use the website, set up as a concrete person. <span class="ans">&#8212; <b>true</b>: the correct definition.</span></li>'
    '<li class="reveal rv">B &#183; A wireframe is a final-version design that includes colour and design decoration. <span class="ans">&#8212; <b>false</b>: it decides placement and priority, with no colour or decoration.</span></li>'
    '<li class="reveal rv tf-t">C &#183; &#8220;Proximity&#8221; means grouping related information close together. <span class="ans">&#8212; <b>true</b>.</span></li>'
    '<li class="reveal rv">D &#183; User-centered design prioritizes the convenience of the creator. <span class="ans">&#8212; <b>false</b>: it designs from the user&#8217;s perspective.</span></li>'
    '</ul>',
    sub("Tap each one to check.", "margin-top:.7rem;color:var(--soft)"),
    ar("المثال المحلول: أ صح. ب غلط — المخطط الهيكلي من غير ألوان ولا زخارف. جـ صح. د غلط — التصميم من منظور المستخدم.")))

A(s("",
    eyebrow("3 &#183; Worked example and Try"),
    h2("Match each one to a principle"),
    '<table class="rise">'
    '<tr><th>Description or improvement</th><th>Principle</th></tr>'
    '<tr><td>a &#183; Highlight important information and show its priority</td><td class="reveal"><span>A &#183; Contrast</span></td></tr>'
    '<tr><td>b &#183; Repeat the same style to give a unified appearance</td><td class="reveal"><span>B &#183; Repetition</span></td></tr>'
    '<tr><td>c &#183; Align the positions of elements to give an organized look</td><td class="reveal"><span>C &#183; Alignment</span></td></tr>'
    '<tr><td>d &#183; Group product names, prices and photos close together</td><td class="reveal"><span>D &#183; Proximity</span></td></tr>'
    '<tr><td>e &#183; Standardize the font and colour of headings on all pages</td><td class="reveal"><span>B &#183; Repetition</span></td></tr>'
    '<tr><td>f &#183; Make headings large and bold, apart from the body text</td><td class="reveal"><span>A &#183; Contrast</span></td></tr>'
    '</table>',
    sub("Choices: <b>A</b> Contrast &#183; <b>B</b> Repetition &#183; <b>C</b> Alignment &#183; <b>D</b> Proximity.", "max-width:58ch;margin-top:.7rem;color:var(--soft)"),
    ar("لكل وصف، أنهي مبدأ؟ اسأل: بيبرز (تباين)، ولا بيوحّد (تكرار)، ولا بينظّم (محاذاة)، ولا بيجمّع (تقارب)؟")))

A(s("",
    eyebrow("Exam warning"),
    h2("Which one is NOT right?", "max-width:24ch"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">NOT one of the four principles: contrast, encryption, alignment, proximity? <span class="ans">&#8212; <b>encryption</b>: that is security (Unit 2), not design.</span></li>'
    '<li class="' + QA + '">NOT for a persona: age and occupation, purpose, the server&#8217;s performance, challenges? <span class="ans">&#8212; <b>the server&#8217;s performance</b>.</span></li>'
    '<li class="' + QA + '">User-centered design means: what the developer finds easy, the look above all, beginning from what the user needs, or the newest technology? <span class="ans">&#8212; <b>beginning from what the user needs</b>.</span></li>'
    '</ul>',
    sub("Other traps: a wireframe is <b>not</b> the final design; proximity is <b>not</b> making things stand out (that is contrast); repetition is <b>not</b> random new colours on every page.",
        "max-width:60ch;margin-top:.8rem;color:var(--soft)"),
    ar("خلّي بالك: التشفير مش من مبادئ التصميم. أداء الخادم مش من معلومات شخصية المستخدم. والتصميم المتمحور حول المستخدم بيبدأ من احتياج المستخدم، مش راحة المطوّر.")))

# ---------------- part 4: user-centered design ----------------

A(s("",
    eyebrow("Part 4 &#183; User-centered design (UCD)"),
    h2("Design from the user&#8217;s side", "max-width:24ch"),
    fig(UCDLOOP),
    sub("<b>User-centered design</b>: an approach that designs websites and services from the perspective of the <b>user</b>, rather than the convenience of the creator. It begins from what the user needs and the situation they will use it in &#8212; and the Arabic book adds: test it with users, and improve it again and again.",
        "max-width:62ch;margin-top:.3rem"),
    ar("التصميم المتمحور حول المستخدم: بنبدأ بفهم المستخدم، والمهمة اللي عايز يعملها، والظروف اللي هيستخدم فيها الموقع. وبعدين الفريق ينظم المعلومات، ويصمم الحل، ويجربه مع المستخدمين، ويكرر التحسين. وشخصية المستخدم أداة ممكنة جوه العملية دي، مش شرط دايمًا.")))

A(s("",
    eyebrow("4 &#183; Two goals"),
    h2("Usability and accessibility"),
    '<table class="rise">'
    '<tr><th>Term</th><th>Meaning</th><th>Example</th></tr>'
    '<tr><td><b>usability</b></td><td>how easily (and well) users can do their task on the site</td><td>finding the opening hours in two seconds</td></tr>'
    '<tr><td><b>accessibility</b></td><td>the content and interface can be used by people with different abilities and needs, including people with disabilities</td><td>large, high-contrast text; a screen reader can read the page</td></tr>'
    '</table>',
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">The term for how easily and effectively a user gets their task done on a site? <span class="ans">&#8212; <b>usability</b>.</span></li>'
    '<li class="' + QA + '">Is a persona the only way to practise UCD? <span class="ans">&#8212; <b>no</b>: it is one specific way of keeping decisions on the user&#8217;s side.</span></li>'
    '</ul>',
    ar("من أهداف التصميم الجيد: تحسين قابلية الاستخدام، يعني سهولة وفاعلية إنجاز المهمة، ودعم إمكانية الوصول الرقمي، يعني إن الأشخاص ذوي الإعاقة يقدروا يستخدموا الموقع ويتفاعلوا معاه.")))

A(s("",
    eyebrow("Exam-style question &#183; 6 marks"),
    h2("Why a persona and a wireframe first?", "max-width:24ch"),
    '<div class="rise vs">'
    '<div class="pane a"><h3>Explain&#8230;</h3><ul>'
    '<li>why a designer creates a <b>persona</b> and a <b>wireframe</b> before choosing colours and fonts</li>'
    '<li>refer to: the user&#8217;s needs, and reaching agreement with stakeholders</li>'
    '</ul></div>'
    '<div class="pane b"><h3>A plan for your answer</h3><ul>'
    '<li>Persona: who the user is &#8594; <b>what they need</b></li>'
    '<li>keeps the design from drifting</li>'
    '<li>Wireframe: <b>placement and priority</b> first</li>'
    '<li>colours first &#8594; personal taste; wireframe first &#8594; <b>agreement</b></li>'
    '</ul></div>'
    '</div>',
    ar("سؤال على نمط الامتحان: اشرح ليه المصمم بيعمل شخصية مستخدم ومخطط هيكلي قبل ما يختار الألوان والخطوط. راجع: احتياجات المستخدم، والوصول لاتفاق مع أصحاب المصلحة.")))

A(s("",
    eyebrow("Think as an engineer &#183; investigate &amp; decide"),
    h2("A community clinic&#8217;s website", "max-width:26ch"),
    sub("A community clinic wants a simple website so patients can find opening hours, services and directions. You lead the design.",
        "max-width:58ch;margin-top:.6rem"),
    '<ul class="rise check" style="margin-top:.8rem">'
    '<li><b>1 &#183; Collect data.</b> Ask eight to ten classmates: &#8220;On a community clinic&#8217;s website, what is the one thing you would look for first?&#8221; Record the answers in a tally table.</li>'
    '<li><b>2 &#183; Analyze your users.</b> Group the answers into user types. Add two who are not typical phone users: a patient with <b>low vision</b>, and someone with <b>no home Internet</b> using a library computer. What does each need most?</li>'
    '<li><b>3 &#183; Decide from your data.</b> Order the four home-page blocks from your tally, not your taste. Pick one CRAP principle for the user you added. In pairs, agree on the top block.</li>'
    '</ul>',
    ar("فكّر كمهندس: عيادة مجتمعية عايزة موقع بسيط. 1 اجمع بيانات من زمايلك في جدول تكراري. 2 صنّف المستخدمين، وزوّد مستخدم ضعيف البصر وواحد معندوش إنترنت في البيت. 3 رتّب أجزاء الصفحة من بياناتك مش من ذوقك، واختار مبدأ من CRAP.")))

A(s("",
    eyebrow("In a new context"),
    h2("A cluttered results page", "max-width:26ch"),
    sub("A school wants to redesign its cluttered results page, so parents can find their child&#8217;s grades quickly.", "max-width:56ch;margin-top:.7rem"),
    '<table class="rise">'
    '<tr><th>Tool</th><th>One answer</th><th>What it improves</th></tr>'
    '<tr><td><b>Persona</b></td><td class="reveal"><span>a busy parent, on a phone, who wants one child&#8217;s grades</span></td><td class="reveal"><span>the team designs for a real need</span></td></tr>'
    '<tr><td><b>Wireframe</b></td><td class="reveal"><span>a search by the child&#8217;s name, and the grades at the top</span></td><td class="reveal"><span>the most needed information comes first</span></td></tr>'
    '<tr><td><b>CRAP</b></td><td class="reveal"><span>proximity: each subject next to its grade</span></td><td class="reveal"><span>the grades read clearly, as groups</span></td></tr>'
    '</table>',
    ar("طبّق: مدرسة عايزة تعيد تصميم صفحة النتايج المزدحمة عشان أولياء الأمور يلاقوا درجات ولادهم بسرعة. اذكر شخصية مستخدم، وقرار في المخطط الهيكلي، ومبدأ من CRAP، وكل واحد بيحسّن إيه.")))

A(s("",
    eyebrow("Reflect &amp; challenge"),
    h2("Your turn to think", "max-width:24ch"),
    '<ul class="rise check" style="margin-top:.8rem">'
    '<li><b>Reflect:</b> on a website you find confusing, which CRAP principle seems most broken, and why?</li>'
    '<li><b>Challenge:</b> your clinic can pay for only one accessibility improvement this year. For the low-vision or no-Internet user, choose one CRAP principle to apply &#8212; and say what you would give up (a decoration or a feature) to make room for it.</li>'
    '</ul>',
    sub("Stuck? For low vision: contrast &#8212; bigger, darker text; give up the moving photo banner. For a slow library computer: fewer heavy pictures, the hours first.",
        "max-width:60ch;margin-top:.9rem;color:var(--soft)"),
    ar("فكّر: في موقع بيلخبطك، أنهي مبدأ من CRAP مكسور أكتر؟ وتحدّي: العيادة تقدر تموّل تحسين واحد بس — اختار مبدأ، وقول هتتنازل عن إيه عشانه، وليه ده أحسن للمستخدم.")))

A(s("",
    eyebrow("Key takeaway &middot; lesson 4-2"),
    h2("Design from the user inward", "max-width:24ch"),
    '<p class="rise sub" style="max-width:60ch;margin-bottom:.6rem"><b>Hands up again:</b> the website that confused you &#8212; which part of today would have saved it: a persona, a wireframe, or one of C, R, A, P?</p>'
    '<div class="rise statement">Persona (<em>who</em>) &#8594; wireframe (<em>where</em>) &#8594; CRAP (<em>make it clear</em>) &#8594; UCD (<em>decide for the user</em>).</div>',
    ar("افتكر: شخصية المستخدم (مين) ← المخطط الهيكلي (فين) ← CRAP (اجعله واضح) ← التصميم المتمحور حول المستخدم (قرّر لصالح المستخدم). صمّم من المستخدم للداخل.")))

# ---------------- part 5: Qureo 40, const and comparisons ----------------

A(s("dark",
    '<div class="rise part">5</div>',
    h2("On the platform: const, and comparing values"),
    sub("Qureo chapter 40: a box whose value must never change, and the signs that compare two values &#8212; less than, greater than, not equal.", "max-width:56ch"),
    ar("الجزء الخامس على المنصة: الفصل 40 — const، صندوق قيمته متتغيرش أبدًا، وعلامات المقارنة: أصغر من، وأكبر من، ولا يساوي.")))

A(s("",
    eyebrow("5 &#183; let or const?"),
    h2("A box you cannot change"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(11px,1.3vw,17px)">' + hl('let students = 30;\nstudents = 31;\nconsole.log(students);\n\nconst school = "Nile School";\nconsole.log(school);') + '</div>'
    + '</div><div>'
    '<table><tr><th>Word</th><th>It means</th></tr>'
    '<tr><td><b class="mono">let</b></td><td>a box whose value <b>can</b> change later</td></tr>'
    '<tr><td><b class="mono">const</b></td><td>a <b>constant</b>: a box whose value cannot be given a new one</td></tr>'
    '</table>'
    '<ul class="check" style="margin-top:.6rem">'
    '<li class="' + QA + '">What does the code print? <span class="ans">&#8212; <b>31</b>, then <b>Nile School</b>.</span></li>'
    '</ul></div></div>',
    ar("let صندوق قيمته ممكن تتغير بعدين. const صندوق ثابت: مينفعش ندّيله قيمة جديدة. استخدم const للقيم اللي مش المفروض تتغير.")))

A(s("",
    eyebrow("5 &#183; Try it"),
    h2("Try to change a const"),
    jsrun('const school = "Nile School";\nconsole.log(school);\n\nschool = "New School";\nconsole.log(school);', 8),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Press Run. What prints, and what does the red line say?</li>'
    '<li>Change <span class="codeline">const</span> to <span class="codeline">let</span> and run it again. What changes?</li>'
    '</ul>',
    ar("دوس Run: أول سطر بيطبع، وبعدين JavaScript بيوقف ويطلع خطأ TypeError، معناه «مينفعش تغيّر قيمة ثابت». غيّر const لـ let وجرّب تاني.")))

A(s("",
    eyebrow("5 &#183; When to use const"),
    h2("For values that should never change", "max-width:24ch"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(11px,1.3vw,17px)">' + hl('const price = 20;\nconst days = ["Sun", "Mon", "Tue"];\nlet total = 0;\n\ntotal = price * 3;\nconsole.log(total);') + '</div>'
    + '</div><div>'
    '<ul class="check" style="margin-top:.4rem">'
    '<li>a price, the school&#8217;s name, the number of days in a week: <b>const</b></li>'
    '<li>a score, a total, a counter that goes up: <b>let</b></li>'
    '<li>if the program changes a const by mistake, JavaScript <b>stops</b> and tells you &#8212; that protects your values</li>'
    '<li class="' + QA + '">What does it print? <span class="ans">&#8212; <b>60</b>: 20 &#215; 3.</span></li>'
    '</ul></div></div>',
    ar("استخدم const للحاجات الثابتة: سعر، اسم المدرسة، عدد أيام الأسبوع. واستخدم let للحاجات اللي بتتغير: مجموع، عدّاد. ولو غيّرت const بالغلط، البرنامج بيقف وينبّهك.")))

A(s("",
    eyebrow("5 &#183; Comparing values"),
    h2("Six signs that answer true or false", "max-width:26ch"),
    '<table class="rise">'
    '<tr><th>Sign</th><th>Means</th><th>Example</th><th>Gives</th></tr>'
    '<tr><td class="mono">&lt;</td><td>is less than</td><td class="mono">3 &lt; 5</td><td class="reveal"><span>true</span></td></tr>'
    '<tr><td class="mono">&gt;</td><td>is greater than</td><td class="mono">3 &gt; 5</td><td class="reveal"><span>false</span></td></tr>'
    '<tr><td class="mono">&lt;=</td><td>is less than or equal to</td><td class="mono">5 &lt;= 5</td><td class="reveal"><span>true</span></td></tr>'
    '<tr><td class="mono">&gt;=</td><td>is greater than or equal to</td><td class="mono">4 &gt;= 5</td><td class="reveal"><span>false</span></td></tr>'
    '<tr><td class="mono">===</td><td>is equal to</td><td class="mono">5 === 5</td><td class="reveal"><span>true</span></td></tr>'
    '<tr><td class="mono">!==</td><td>is not equal to (the inequality sign)</td><td class="mono">5 !== 5</td><td class="reveal"><span>false</span></td></tr>'
    '</table>',
    sub("Read <span class=\"codeline\">&lt;=</span> as &#8220;less than <b>or equal to</b>&#8221;. The <b>=</b> always comes second: <span class=\"codeline\">=&lt;</span> is a mistake.", "max-width:60ch;margin-top:.7rem"),
    ar("علامات المقارنة بتدّي true أو false: <span class='mono' dir='ltr'>&lt;</span> أصغر من، <span class='mono' dir='ltr'>&gt;</span> أكبر من، <span class='mono' dir='ltr'>&lt;=</span> أصغر من أو يساوي، <span class='mono' dir='ltr'>&gt;=</span> أكبر من أو يساوي، <span class='mono' dir='ltr'>===</span> يساوي، <span class='mono' dir='ltr'>!==</span> لا يساوي.")))

A(s("",
    eyebrow("5 &#183; Play"),
    h2("Compare two numbers"),
    cmp(7, 10),
    ar("غيّر a و b بـ − و +، وشوف كل مقارنة بقت true ولا false. جرّب تخلّيهم زي بعض: إيه اللي بيتغيّر في <span class='mono' dir='ltr'>&lt;=</span> و <span class='mono' dir='ltr'>&lt;</span>؟")))

A(s("",
    eyebrow("5 &#183; Step by step"),
    h2("A ticket by age"),
    tracer('const age = 10;\nif (age < 6) {\n  console.log("Free");\n} else if (age <= 12) {\n  console.log("Child ticket: 10 pounds");\n} else {\n  console.log("Adult ticket: 20 pounds");\n}',
           ["age"],
           [{"ln": 0, "set": {"age": "10"}, "en": "age is a constant: 10.", "ar": "age ثابت قيمته 10."},
            {"ln": 1, "en": "Is 10 < 6? No, that is false: skip this block.", "ar": "هل 10 < 6؟ لأ، غلط: نعدّي الجزء ده."},
            {"ln": 3, "en": "Is 10 <= 12? Yes, true: this block runs.", "ar": "هل 10 <= 12؟ أيوه، صح: الجزء ده هيشتغل."},
            {"ln": 4, "out": "Child ticket: 10 pounds", "en": "It prints Child ticket: 10 pounds.", "ar": "بيطبع Child ticket: 10 pounds."},
            {"ln": 7, "en": "Done: once one block has run, the else is skipped.", "ar": "خلصنا: لما جزء يشتغل، الـ else بتتعدّى."}]),
    ar("دوس Next step: السطر المنوّر هو اللي بيشتغل. جرّب في دماغك: لو age = 12؟ ولو 13؟")))

A(s("",
    eyebrow("5 &#183; Watch out"),
    h2("The edge, and not equal", "max-width:24ch"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(11px,1.25vw,16px)">' + hl('let score = 50;\n\nif (score >= 50) {\n  console.log("Pass");\n}\nif (score > 50) {\n  console.log("Above 50");\n}') + '</div>'
    + '</div><div>'
    + '<div class="code" style="font-size:clamp(11px,1.25vw,16px)">' + hl('let answer = "Giza";\n\nif (answer !== "Cairo") {\n  console.log("Try again");\n} else {\n  console.log("Correct!");\n}') + '</div>'
    + '</div></div>',
    '<ul class="rise check" style="margin-top:.4rem">'
    '<li class="' + QA + '">What does the left code print? <span class="ans">&#8212; only <b>Pass</b>: 50 &gt;= 50 is true, but 50 &gt; 50 is false.</span></li>'
    '<li class="' + QA + '">What does the right code print? <span class="ans">&#8212; <b>Try again</b>: "Giza" !== "Cairo" is true.</span></li>'
    '</ul>',
    ar("خلّي بالك من الحد: <span class='mono' dir='ltr'>50 &gt;= 50</span> صح، بس <span class='mono' dir='ltr'>50 &gt; 50</span> غلط. و <span class='mono' dir='ltr'>!==</span> بتدّي true لما القيمتين مختلفين.")))

A(s("",
    eyebrow("5 &#183; Your turn"),
    h2("True or false? Predict, then check"),
    '<table class="rise">'
    '<tr><th>Code</th><th>Gives</th></tr>'
    '<tr><td class="mono">8 &gt; 3</td><td class="reveal"><span>true</span></td></tr>'
    '<tr><td class="mono">8 &lt;= 3</td><td class="reveal"><span>false</span></td></tr>'
    '<tr><td class="mono">7 &gt;= 7</td><td class="reveal"><span>true</span></td></tr>'
    '<tr><td class="mono">7 &lt; 7</td><td class="reveal"><span>false</span></td></tr>'
    '<tr><td class="mono">"red" !== "blue"</td><td class="reveal"><span>true</span></td></tr>'
    '<tr><td class="mono">10 % 2 !== 0</td><td class="reveal"><span>false: 10 % 2 is 0</span></td></tr>'
    '</table>',
    ar("توقّع الأول: true ولا false؟ وبعدين دوس وشوف.")))

# ---------------- part 6: Qureo 41, while statements ----------------

A(s("dark",
    '<div class="rise part">6</div>',
    h2("On the platform: while statements"),
    sub("Qureo chapter 41: repeat a block for as long as a condition is true &#8212; and make sure it becomes false one day.", "max-width:56ch"),
    ar("الجزء السادس على المنصة: الفصل 41 — while. كرّر جزء من الكود طول ما الشرط صح، واتأكد إن الشرط هيبقى غلط في يوم من الأيام.")))

A(s("",
    eyebrow("6 &#183; while"),
    h2("Repeat while it is true"),
    fig(WHILED),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(11px,1.3vw,17px)">' + hl('let n = 3;\nwhile (n > 0) {\n  console.log(n);\n  n = n - 1;\n}\nconsole.log("Go!");') + '</div>'
    + '</div><div>'
    '<ul class="check" style="margin-top:.6rem">'
    '<li><b>while (n &gt; 0)</b>: check the condition</li>'
    '<li><b>true</b>: run the block, then go back and check again</li>'
    '<li><b>false</b>: the loop ends; carry on below</li>'
    '</ul></div></div>',
    ar("while بيبص على الشرط: لو صح، ينفّذ الجزء اللي جوه ويرجع يبص تاني. لو غلط، اللوب يخلص والبرنامج يكمّل اللي بعده.")))

A(s("",
    eyebrow("6 &#183; Step by step"),
    h2("Trace the countdown"),
    tracer('let n = 3;\nwhile (n > 0) {\n  console.log(n);\n  n = n - 1;\n}\nconsole.log("Go!");',
           ["n", "n > 0"],
           [{"ln": 0, "set": {"n": "3"}, "en": "n starts at 3.", "ar": "n بيبدأ بـ 3."},
            {"ln": 1, "set": {"n > 0": "true"}, "en": "Is 3 > 0? True: go into the loop.", "ar": "هل 3 > 0؟ صح: ندخل اللوب."},
            {"ln": 2, "out": "3", "en": "It prints 3.", "ar": "بيطبع 3."},
            {"ln": 3, "set": {"n": "2"}, "en": "n = n - 1: n becomes 2. Back to the top.", "ar": "n بقى 2. نرجع فوق."},
            {"ln": 1, "set": {"n > 0": "true"}, "en": "Is 2 > 0? True.", "ar": "هل 2 > 0؟ صح."},
            {"ln": 2, "out": "2", "en": "It prints 2.", "ar": "بيطبع 2."},
            {"ln": 3, "set": {"n": "1"}, "en": "n becomes 1.", "ar": "n بقى 1."},
            {"ln": 1, "set": {"n > 0": "true"}, "en": "Is 1 > 0? True.", "ar": "هل 1 > 0؟ صح."},
            {"ln": 2, "out": "1", "en": "It prints 1.", "ar": "بيطبع 1."},
            {"ln": 3, "set": {"n": "0"}, "en": "n becomes 0.", "ar": "n بقى 0."},
            {"ln": 1, "set": {"n > 0": "false"}, "en": "Is 0 > 0? False: the loop ends.", "ar": "هل 0 > 0؟ غلط: اللوب خلص."},
            {"ln": 5, "out": "Go!", "en": "The line after the loop runs: Go!", "ar": "السطر اللي بعد اللوب بيشتغل: Go!"}]),
    ar("دوس Next step: كل لفّة، while بيبص على الشرط. لما n يوصل 0، الشرط بيبقى غلط واللوب يخلص.")))

A(s("",
    eyebrow("6 &#183; Watch out"),
    h2("A loop that never ends"),
    jsrun('let n = 3;\nwhile (n > 0) {\n  console.log(n);\n}\nconsole.log("Go!");', 7),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Press Run. Why does it print 3 again and again?</li>'
    '<li class="' + QA + '">What is missing? <span class="ans">&#8212; the line <b>n = n - 1;</b>: n stays 3, so <b>n &gt; 0</b> is always true.</span></li>'
    '<li>Add the missing line inside the loop, and run it again.</li>'
    '</ul>',
    ar("اللوب ده مش بيخلص: n فاضل 3 على طول، فالشرط دايمًا صح. الصندوق بيوقفه لوحده. زوّد <span class='mono' dir='ltr'>n = n - 1;</span> جوه اللوب وجرّب تاني.")))

A(s("",
    eyebrow("6 &#183; Which loop?"),
    h2("for &#8230; of, or while?"),
    '<div class="rise vs">'
    '<div class="pane a"><h3>for &#8230; of</h3><ul>'
    '<li>go through <b>every item of a list</b>, once each</li>'
    '<li>it stops by itself at the end of the list</li>'
    '<li>e.g. print every student&#8217;s name</li>'
    '</ul></div>'
    '<div class="pane b"><h3>while</h3><ul>'
    '<li>repeat <b>until something happens</b></li>'
    '<li>you may not know how many times</li>'
    '<li>you must make the condition become false</li>'
    '</ul></div>'
    '</div>',
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">Keep adding 15 pounds a week until you have 100 &#8212; for &#8230; of or while? <span class="ans">&#8212; <b>while</b>: you do not know how many weeks yet.</span></li>'
    '<li class="' + QA + '">Print each of the 30 names in a class list &#8212; for &#8230; of or while? <span class="ans">&#8212; <b>for &#8230; of</b>: go through the list.</span></li>'
    '</ul>',
    ar("for ... of: لفّ على كل عنصر في القايمة. while: كرّر لحد ما حاجة تحصل، ومش لازم تعرف كام مرة — بس لازم الشرط يبقى غلط في الآخر.")))

A(s("",
    eyebrow("6 &#183; Try it"),
    h2("Count up, count down"),
    jsrun('let n = 1;\nwhile (n <= 5) {\n  console.log(n);\n  n = n + 1;\n}', 7),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Press Run. Then make it count to 10.</li>'
    '<li>Make it print only 2, 4, 6, 8, 10 (hint: start at 2, and use <span class="codeline">n = n + 2</span>).</li>'
    '<li>Change <span class="codeline">&lt;=</span> to <span class="codeline">&lt;</span>. What is the last number now, and why?</li>'
    '</ul>',
    ar("دوس Run. خلّيه يعد لحد 10. وبعدين خلّيه يطبع الزوجي بس. وغيّر <span class='mono' dir='ltr'>&lt;=</span> لـ <span class='mono' dir='ltr'>&lt;</span>: آخر رقم بقى كام وليه؟")))

A(s("",
    eyebrow("6 &#183; Your turn"),
    h2("Predict, then check"),
    codebox('let x = 1;\nwhile (x < 20) {\n  x = x * 2;\n}\nconsole.log(x);', "font-size:clamp(11px,1.3vw,17px)"),
    '<ul class="rise check" style="margin-top:.4rem">'
    '<li class="' + QA + '">What does it print? <span class="ans">&#8212; <b>32</b>: x goes 1, 2, 4, 8, 16, 32; 32 &lt; 20 is false, so the loop stops.</span></li>'
    '<li class="' + QA + '">How many times does the block run? <span class="ans">&#8212; <b>5</b> times.</span></li>'
    '<li class="' + QA + '">If it were <span class="codeline">let x = 30;</span>, what would it print? <span class="ans">&#8212; <b>30</b>: 30 &lt; 20 is false at once, so the block never runs.</span></li>'
    '</ul>',
    ar("توقّع الأول، وبعدين دوس وشوف. خلّي بالك: لو الشرط غلط من الأول، اللوب مش بيشتغل ولا مرة.")))

# ---------------- part 7: Qureo 42, comprehension check ----------------

A(s("dark",
    '<div class="rise part">7</div>',
    h2("Comprehension check: chapters 40 and 41"),
    sub("Qureo chapter 42 reviews const, the comparison signs and while. Put them together: saving up for a bike.", "max-width:56ch"),
    ar("الجزء السابع: الفصل 42 — مراجعة الفصلين 40 و 41. هنجمع const وعلامات المقارنة و while، ونحوّش فلوس عشان عجلة.")))

A(s("",
    eyebrow("7 &#183; Mini project"),
    h2("How many weeks to buy the bike?"),
    jsrun('const price = 100;\nlet saved = 0;\nlet week = 0;\n\nwhile (saved < price) {\n  saved = saved + 15;\n  week = week + 1;\n}\nconsole.log("Week " + week + ": " + saved + " pounds");', 11),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Run it. Why 105, not 100?</li>'
    '<li>Save 20 a week instead. Predict the week first.</li>'
    '<li>Print a line <b>every</b> week: move the console.log inside the loop.</li>'
    '<li>Try <span class="codeline">price = 150;</span> after the first line. What happens, and why?</li>'
    '</ul>',
    ar("مشروع صغير: العجلة بـ 100 جنيه، وبتحوّش 15 كل أسبوع. while بتكرّر طول ما <span class='mono' dir='ltr'>saved &lt; price</span>. جرّب 20 في الأسبوع، واطبع كل أسبوع، وحاول تغيّر price وشوف إيه اللي بيحصل.")))

A(s("",
    eyebrow("7 &#183; Review &#183; your turn"),
    h2("const, comparisons and while, quick-fire"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">The word for a box whose value cannot be given a new one&#8230; <span class="ans">&#8212; <b>const</b>.</span></li>'
    '<li class="' + QA + '">The sign for &#8220;is not equal to&#8221;&#8230; <span class="ans">&#8212; <b class="mono">!==</b>.</span></li>'
    '<li class="' + QA + '"><span class="codeline">6 &lt;= 6</span> is&#8230; <span class="ans">&#8212; <b>true</b>.</span></li>'
    '<li class="' + QA + '">A while loop stops when its condition becomes&#8230; <span class="ans">&#8212; <b>false</b>.</span></li>'
    '<li class="' + QA + '">The loop never ends. What did we forget? <span class="ans">&#8212; to <b>change</b> the value in the condition, e.g. <b class="mono">n = n - 1</b>.</span></li>'
    '<li class="' + QA + '">In the bike project, how many weeks at 25 pounds a week? <span class="ans">&#8212; <b>4</b>: 25, 50, 75, 100, and 100 &lt; 100 is false.</span></li>'
    '</ul>',
    ar("مراجعة سريعة: فكّر في كل سطر الأول، وبعدين دوس عليه.")))

A(s("dark",
    eyebrow("Remember these"),
    h2("What we learned"),
    '<ul class="rise check">'
    '<li>A <b>persona</b> pictures one typical user, built on data: who they are, their purpose, situation and challenges.</li>'
    '<li>A <b>wireframe</b> fixes placement and priority before any colour &#8212; so stakeholders agree on structure, not taste.</li>'
    '<li><b>CRAP</b>: contrast highlights, repetition unifies, alignment orders (right to left in Arabic), proximity groups.</li>'
    '<li><b>UCD</b> starts from the user&#8217;s needs, tests with users and improves &#8212; for usability and accessibility.</li>'
    '<li><b>const</b> cannot change; <b>&lt; &gt; &lt;= &gt;= === !==</b> give true or false; <b>while</b> repeats while its condition is true.</li>'
    '</ul>',
    ar("شخصية المستخدم مين • المخطط الهيكلي فين • CRAP يوضّح الصفحة • التصميم المتمحور حول المستخدم بيقرر لصالحه • const ثابت • علامات المقارنة • while بيكرّر طول ما الشرط صح.")))

# QR -- must stay last
A(s("dark",
    eyebrow("Before you go"),
    h2("Exam &#8212; Lecture 13"),
    '<div class="rise qrwrap qrgate" id="qrgate" role="button" tabindex="0" '
    'aria-label="Reveal the exam code">'
    '<div class="qrhide"><b>Exam code hidden</b>'
    '<span>The code appears when your teacher reveals it &#8212; press <kbd>E</kbd></span>'
    '<span class="ar">الكود بيظهر لما المدرّس يعرضه &#8212; اضغط E</span></div>'
    '<img id="qr" alt="QR code linking to the Lecture 13 quiz" width="250" height="250">'
    '<div class="txt"><p class="sub">It covers lesson 4-2 and Qureo chapters 40 to 42. '
    'At the end it shows you, section by section, which parts to read again.</p>'
    '<p class="sub mono" style="margin-top:.7rem;font-size:clamp(12px,1.3vw,17px)">'
    '<a id="quizLink" href="../quiz/"></a></p></div>'
    '</div>',
    ar("امتحان على الدرس 4-2 والفصول من 40 لـ 42 على المنصة. في الآخر هيوضحلك انت ضعيف في أنهي جزء بالظبط.")))
