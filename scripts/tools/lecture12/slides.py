SLIDES = []
A = SLIDES.append

# 1 title
A(s("dark",
    '<div class="rise eyebrow" id="lectureBadge">Programming &amp; Artificial Intelligence</div>',
    h2("Which medium fits the message?", "font-size:clamp(34px,6vw,86px);max-width:18ch"),
    sub("TV, radio, a newspaper, a website, social media &#8212; each one is good at something different. Today: how to choose. And on the platform: two new tools, <b>switch</b> and <b>%</b>.",
        "max-width:58ch;margin-top:1rem"),
    ar("التلفزيون والراديو والجرنال والموقع والسوشيال ميديا — كل واحد شاطر في حاجة مختلفة. النهارده: إزاي نختار. وعلى المنصة: أداتين جداد، switch و %.")))

# 2 recap -- lesson 3-3 and Qureo 34-36
A(s("",
    eyebrow("Before we start &#183; Lesson 3-3 and Qureo 34-36"),
    h2("Last time: what a web page is made of", "max-width:30ch"),
    '<table class="rise">'
    '<tr><th>Word</th><th>Meaning</th></tr>'
    '<tr><td><b>HTML / CSS / JavaScript</b></td><td>structure / appearance / behavior</td></tr>'
    '<tr><td><b>Semantic HTML</b></td><td>tags that say what a part is: header, nav, main, footer</td></tr>'
    '<tr><td><b>Responsive design</b></td><td>one page that fits every screen</td></tr>'
    '<tr><td><b>div, span, input, button</b></td><td>a box, a range in a line, a text box, something to press</td></tr>'
    '</table>',
    sub("We know how a website is <b>built</b>. Today, a step back: is a website even the right way to send the message?", "max-width:60ch;margin-top:.9rem"),
    ar("المرة اللي فاتت: HTML للبنية و CSS للشكل و JavaScript للسلوك. النهارده خطوة لورا: هو الموقع أصلًا الطريقة الصح نوصّل بيها الرسالة؟")))

# 3 Unit 4 begins
A(s("",
    eyebrow("Unit 4 &#183; Web and Media Design"),
    h2("A new unit begins", "max-width:24ch"),
    '<div class="rise timeline">'
    '<div class="tl"><h3>4-1 &#183; Types and characteristics of media</h3><p>Today: TV, radio, newspaper, website, SNS &#8212; and how to choose</p></div>'
    '<div class="tl"><h3>4-2 &#183; Information design and user experience</h3><p>Planning a website for the people who use it</p></div>'
    '<div class="tl"><h3>4-3 &#183; Methods for evaluating websites</h3><p>How do we know a website works well?</p></div>'
    '<div class="tl"><h3>4-4 &#183; The iterative improvement process</h3><p>Make it, test it, make it better, again</p></div>'
    '</div>',
    ar("الوحدة الرابعة: تصميم الويب والوسائط. أربع دروس: 4-1 أنواع الوسائط وخصائصها (النهارده)، 4-2 تصميم المعلومات وتجربة المستخدم، 4-3 طرق تقييم المواقع، 4-4 التحسين المتكرر.")))

# 4 hook -- the book's opening paragraph
A(s("",
    eyebrow("Why a website at all?"),
    h2("Every medium is good at something", "max-width:22ch"),
    sub("<b>TV</b> reaches millions at once &#8212; but only one way. <b>Radio</b> can be heard almost anywhere &#8212; but it is sound only. A <b>newspaper</b> lasts on paper, with no Internet. A <b>website</b> mixes text, images and video, can be updated at any time, and can even answer you through forms. And <b>SNS</b> (social networking services) spreads news the fastest of all.",
        "max-width:60ch;margin-top:1rem"),
    '<div class="rise" style="margin-top:1rem;padding:clamp(12px,1.5vw,22px);background:var(--gold-pale);border-radius:12px;max-width:62ch">'
    '<p style="font-size:clamp(14px,1.6vw,21px)"><b>Hands up:</b> the school wants every parent to know that tomorrow is a holiday. TV, radio, newspaper, website, or a WhatsApp message? Remember your answer.</p></div>',
    ar("قبل ما نبني موقع، نسأل: ليه موقع أصلًا؟ التلفزيون بيوصل لملايين في نفس الوقت بس في اتجاه واحد. الراديو بيتسمع في أي حتة تقريبًا بس صوت بس. الجرنال بيفضل على الورق من غير إنترنت. الموقع بيجمع نص وصور وفيديو ويتحدّث في أي وقت. والسوشيال بتنشر الخبر أسرع من الكل.")))

# 5 guiding question
A(s("dark",
    eyebrow("Today&#8217;s question"),
    h2("What are the strengths and constraints of different media, and how do you choose the right one for a purpose and audience?",
       "max-width:30ch"),
    ar("السؤال الرئيسي: إيه نقاط القوة والقيود في الوسائط المختلفة، وإزاي تختار الوسيلة المناسبة لغرض وجمهور معيّنين؟")))

# 6 the map
A(s("",
    eyebrow("Today&#8217;s map &#183; a long one"),
    h2("Three parts from the book, three on the platform", "max-width:26ch"),
    '<div class="rise kit">'
    '<div class="card"><div class="ico">&#128250;</div><div class="role">Part 1</div><h3>Compare the media</h3><p>What each one carries, and which way</p></div>'
    '<div class="card"><div class="ico">&#127760;</div><div class="role">Part 2</div><h3>Websites</h3><p>Strengths and constraints</p></div>'
    '<div class="card"><div class="ico">&#127919;</div><div class="role">Part 3</div><h3>Choose by purpose</h3><p>And combine media</p></div>'
    '<div class="card"><div class="ico">&#128678;</div><div class="role">Qureo 37</div><h3>switch</h3><p>One value, many choices</p></div>'
    '<div class="card"><div class="ico">&#127852;</div><div class="role">Qureo 38</div><h3>Modulo %</h3><p>What is left over</p></div>'
    '<div class="card"><div class="ico">&#128295;</div><div class="role">Qureo 39</div><h3>Review</h3><p>A class duty rota</p></div>'
    '</div>',
    ar("خريطة المحاضرة: 1 نقارن الوسائط. 2 نقاط قوة وقيود المواقع. 3 نختار الوسيلة حسب الغرض ونجمع بينهم. وعلى المنصة: الفصل 37 switch، والفصل 38 باقي القسمة %، والفصل 39 مراجعة.")))

# 7 explore
A(s("",
    eyebrow("Explore &#183; in pairs"),
    h2("Before you read on", "max-width:20ch"),
    sub("Think about yesterday. With your partner:", "max-width:56ch;margin-top:1rem"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>list every <b>medium</b> that brought you news or information &#8212; TV, radio, a page, an app, a poster&#8230;</li>'
    '<li>which one could you <b>answer back</b> to?</li>'
    '<li>which one reached you <b>without you looking for it</b>?</li>'
    '</ul>',
    sub("Keep your list. Part 1 sorts it.", "margin-top:.8rem;color:var(--soft)"),
    ar("فكّر في امبارح: إيه كل الوسائل اللي وصّلتلك أخبار أو معلومات؟ أنهي واحدة قدرت ترد عليها؟ وأنهي واحدة وصلتلك من غير ما تدوّر عليها؟")))

# ---------------- part 1: comparing media ----------------

A(s("",
    eyebrow("Part 1 &#183; Comparison of the characteristics of different media"),
    h2("Five media, side by side"),
    fig(MEDIA),
    sub("Each medium for conveying information has different characteristics. When planning a website, it is important to understand how it differs from the others.",
        "max-width:60ch;margin-top:.3rem"),
    ar("لكل وسيلة لنقل المعلومات خصائص مختلفة. وعند التخطيط لموقع، مهم نفهم هو بيختلف إزاي عن الوسائط التانية.")))

A(s("",
    eyebrow("1 &#183; Explore them"),
    h2("Press a medium"),
    mx(),
    ar("دوس على كل وسيلة: شوف بتنقل إيه (نص، صور، فيديو، صوت)، والرسالة ماشية في اتجاه واحد ولا اتجاهين، ومحتاجة إنترنت ولا لأ.")))

A(s("",
    eyebrow("1 &#183; The book&#8217;s table"),
    h2("What each medium carries, and how"),
    '<table class="rise">'
    '<tr><th>Medium</th><th>Information conveyed</th><th>Characteristics</th></tr>'
    '<tr><td><b>TV</b></td><td>Video + audio</td><td>Reaches many people simultaneously. Appeals to sight and hearing. One-way, from sender to receiver.</td></tr>'
    '<tr><td><b>Radio</b></td><td>Audio</td><td>Appeals only to hearing. Can be received almost anywhere and alongside other tasks. One-way.</td></tr>'
    '<tr><td><b>Newspaper</b></td><td>Text + images</td><td>Remains physically as a printed medium. Can be read without an Internet connection. One-way.</td></tr>'
    '<tr><td><b>Website</b></td><td>Text + images + video + audio</td><td>Diverse information can be combined. Can be updated at any time. Basically one-way, but two-way through forms, comments, etc.</td></tr>'
    '<tr><td><b>SNS</b></td><td>Text + images + video + audio</td><td>Highly effective at spreading information rapidly. Users can post and share. Two-way.</td></tr>'
    '</table>',
    ar("الكتاب العربي بيقول: التلفزيون «عادةً» اتجاه واحد، والراديو بيتسمع وانت ماشي أو بتعمل حاجة تانية «حسب التغطية ووسيلة الاستقبال». الجدول ده بيتسأل فيه كتير في الامتحان.")))

A(s("",
    eyebrow("1 &#183; Key terms"),
    h2("One-way or two-way?"),
    fig(DIRECTION),
    '<table class="rise">'
    '<tr><th>Term</th><th>Meaning</th><th>Examples</th></tr>'
    '<tr><td><b>one-way</b></td><td>from sender to receiver only</td><td>TV, radio, newspaper</td></tr>'
    '<tr><td><b>two-way</b></td><td>users can respond and share</td><td>SNS; a website, through forms and comments</td></tr>'
    '</table>',
    ar("اتجاه واحد: من المرسِل للمستقبِل بس، ومحدش يقدر يرد. اتجاهين: المستخدمين يقدروا يردّوا ويشاركوا.")))

A(s("",
    eyebrow("1 &#183; Your turn"),
    h2("Which medium is it?"),
    '<table class="rise">'
    '<tr><th>Clue</th><th>Medium</th></tr>'
    '<tr><td>a &#183; Appeals only to hearing; you can listen while doing other tasks</td><td class="reveal"><span>Radio</span></td></tr>'
    '<tr><td>b &#183; Remains on paper; read it with no Internet</td><td class="reveal"><span>Newspaper</span></td></tr>'
    '<tr><td>c &#183; Video and sound to many people at the same time</td><td class="reveal"><span>TV</span></td></tr>'
    '<tr><td>d &#183; Users post and share; news spreads fastest</td><td class="reveal"><span>SNS</span></td></tr>'
    '<tr><td>e &#183; Mixes text, images and video; updated at any time</td><td class="reveal"><span>Website</span></td></tr>'
    '<tr><td>f &#183; Sight and hearing together, but nobody can answer back</td><td class="reveal"><span>TV</span></td></tr>'
    '</table>',
    ar("من الوصف، أنهي وسيلة؟ صوت بس ← راديو. ورق من غير إنترنت ← جرنال. فيديو لناس كتير في نفس الوقت ← تلفزيون. نشر ومشاركة ← سوشيال. نص وصور وفيديو ويتحدّث ← موقع.")))

A(s("",
    eyebrow("1 &#183; Pause &amp; think"),
    h2("Most people, or a reply?", "max-width:22ch"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="reveal rv tf-t">Which medium would you choose to reach the <b>most people at once</b>? <span class="ans">&#8212; <b>TV</b> (or SNS ads): wide reach, many people at the same time.</span></li>'
    '<li class="reveal rv tf-t">Which would you choose to let people <b>respond to you</b>? <span class="ans">&#8212; <b>SNS</b>, or a <b>website</b> with a form or comments: they are two-way.</span></li>'
    '<li class="reveal rv tf-t">Is a website one-way or two-way? <span class="ans">&#8212; <b>basically one-way</b>, but <b>two-way is possible</b> through forms and comments.</span></li>'
    '<li class="reveal rv tf-t">Radio, TV and newspapers are all one-way. <span class="ans">&#8212; <b>true</b>.</span></li>'
    '</ul>',
    ar("وقّف وفكّر: لو عايز توصل لأكبر عدد في نفس الوقت ← تلفزيون. لو عايز الناس ترد عليك ← سوشيال أو موقع فيه نموذج وتعليقات.")))

# ---------------- part 2: strengths and constraints of websites ----------------

A(s("",
    eyebrow("Part 2 &#183; Strengths and constraints of websites"),
    h2("Five strengths of a website"),
    '<div class="rise kit">'
    '<div class="card"><div class="ico">&#127912;</div><div class="role">1</div><h3>Diverse</h3><p>Text, images and video, combined</p></div>'
    '<div class="card"><div class="ico">&#128260;</div><div class="role">2</div><h3>Updatable</h3><p>Change it at any time</p></div>'
    '<div class="card"><div class="ico">&#127757;</div><div class="role">3</div><h3>Global</h3><p>Reached from almost anywhere</p></div>'
    '<div class="card"><div class="ico">&#128172;</div><div class="role">4</div><h3>Two-way</h3><p>Forms and comments</p></div>'
    '<div class="card"><div class="ico">&#129517;</div><div class="role">5</div><h3>Just a browser</h3><p>No app to install</p></div>'
    '</div>',
    sub("The Arabic book adds: it is reached from anywhere <b>with a suitable network connection</b>, and some web apps can also be <b>installed</b>.",
        "max-width:60ch;margin-top:.8rem;color:var(--soft)"),
    ar("نقاط قوة الموقع: 1 بيجمع نص وصور وفيديو. 2 يتحدّث في أي وقت. 3 يتوصل له من أي مكان فيه اتصال مناسب بالشبكة. 4 تفاعل في اتجاهين بالنماذج والتعليقات. 5 يشتغل من المتصفح، وبعض تطبيقات الويب ممكن كمان تتثبّت.")))

A(s("",
    eyebrow("2 &#183; Constraints"),
    h2("Three constraints of a website"),
    '<table class="rise">'
    '<tr><th>Constraint</th><th>What it means</th></tr>'
    '<tr><td><b>1 &#183; Needs the Internet</b></td><td>Normally requires an Internet connection (unless the page is cached).</td></tr>'
    '<tr><td><b>2 &#183; Users must come to it</b></td><td>Information does not reach users unless they actively access it.</td></tr>'
    '<tr><td><b>3 &#183; Speed differs</b></td><td>Display and loading speed may differ depending on the user&#8217;s device and network.</td></tr>'
    '</table>',
    sub("The Arabic book is careful: <b>most</b> functions need a network, but some sites can offer <b>limited</b> content offline; and users usually have to open the site <b>unless</b> the service sends notifications or uses other channels.",
        "max-width:60ch;margin-top:.8rem;color:var(--soft)"),
    ar("قيود الموقع: 1 معظم وظايفه محتاجة اتصال بالشبكة، وبعض المواقع ممكن تقدّم محتوى محدود من غير اتصال. 2 غالبًا المستخدم لازم يفتح الموقع بنفسه، إلا لو فيه إشعارات. 3 السرعة بتختلف حسب الجهاز والشبكة.")))

A(s("",
    eyebrow("2 &#183; Your turn"),
    h2("Strength or constraint?"),
    '<table class="rise">'
    '<tr><th>About a website</th><th>Strength or constraint?</th></tr>'
    '<tr><td>The prices can be changed in a minute</td><td class="reveal"><span>Strength &#8212; updatable</span></td></tr>'
    '<tr><td>Nobody sees the new offer unless they open the site</td><td class="reveal"><span>Constraint &#8212; users must come to it</span></td></tr>'
    '<tr><td>A video and a map sit next to the text</td><td class="reveal"><span>Strength &#8212; diverse information</span></td></tr>'
    '<tr><td>On an old phone with a weak signal, it loads slowly</td><td class="reveal"><span>Constraint &#8212; speed differs</span></td></tr>'
    '<tr><td>Customers can send a question through a form</td><td class="reveal"><span>Strength &#8212; two-way</span></td></tr>'
    '<tr><td>In a village with no network, it cannot be opened</td><td class="reveal"><span>Constraint &#8212; needs the Internet</span></td></tr>'
    '</table>',
    ar("لكل جملة: دي نقطة قوة ولا قيد؟ فكّر الأول وبعدين دوس.")))

A(s("",
    eyebrow("2 &#183; Worked example"),
    h2("True or false?"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="reveal rv tf-t">A &#183; A website can present diverse information such as text, images, and video in combination. <span class="ans">&#8212; <b>true</b>: a strength of websites.</span></li>'
    '<li class="reveal rv">B &#183; TV is a medium that allows two-way interaction with users. <span class="ans">&#8212; <b>false</b>: TV is one-way, from sender to receiver.</span></li>'
    '<li class="reveal rv tf-t">C &#183; SNS is a medium highly effective at spreading information rapidly. <span class="ans">&#8212; <b>true</b>.</span></li>'
    '<li class="reveal rv">D &#183; A website normally can be viewed even without an Internet connection. <span class="ans">&#8212; <b>false</b>: a website normally requires an Internet connection.</span></li>'
    '</ul>',
    sub("Tap each one to check.", "margin-top:.7rem;color:var(--soft)"),
    ar("المثال المحلول: أ صح — دي نقطة قوة للموقع. ب غلط — التلفزيون اتجاه واحد. جـ صح. د غلط — الموقع محتاج إنترنت.")))

A(s("",
    eyebrow("Exam warning"),
    h2("Which one is NOT right?", "max-width:24ch"),
    sub("Choose the one that is <b>NOT</b> an appropriate characteristic of websites:", "max-width:58ch;margin-top:.6rem"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>A &#183; Information can be updated at any time.</li>'
    '<li class="reveal rv tf-t">B &#183; Information automatically reaches users without them actively accessing it. <span class="ans">&#8212; <b>this one</b>: users must come to the site; that is a constraint.</span></li>'
    '<li>C &#183; Text, images, and video can be combined and presented.</li>'
    '<li>D &#183; Two-way interaction is possible through forms and comments.</li>'
    '</ul>',
    sub("Other traps: radio does <b>not</b> carry video; a newspaper does <b>not</b> spread news fastest (SNS does); and no medium is best for everything.",
        "max-width:60ch;margin-top:.8rem;color:var(--soft)"),
    ar("خلّي بالك: المعلومات مش بتوصل للمستخدم لوحدها — هو اللي لازم يفتح الموقع. والراديو مفيهوش فيديو، والجرنال مش أسرع وسيلة نشر (السوشيال هي الأسرع).")))

# ---------------- part 3: choosing media according to purpose ----------------

A(s("",
    eyebrow("Part 3 &#183; Choosing media according to purpose"),
    h2("Match the medium to the purpose and the audience", "max-width:28ch"),
    '<table class="rise">'
    '<tr><th>Purpose</th><th>Examples of suitable media</th><th>Reason</th></tr>'
    '<tr><td><b>Inform many people at once</b></td><td>TV, SNS ads</td><td>Wide reach</td></tr>'
    '<tr><td><b>Provide detailed information</b></td><td>Website</td><td>No limit on how much it holds; viewed at any time</td></tr>'
    '<tr><td><b>Deliver directly to specific people</b></td><td>Email, direct messages</td><td>Delivered one person at a time</td></tr>'
    '<tr><td><b>Spread by word of mouth</b></td><td>SNS</td><td>Users share and spread it themselves</td></tr>'
    '</table>',
    sub("The Arabic book adds a third thing to weigh: the <b>resources</b> you have &#8212; time, money, people.", "max-width:60ch;margin-top:.8rem;color:var(--soft)"),
    ar("اختار الوسيلة حسب الغرض والجمهور (والموارد المتاحة). عدد كبير في نفس الوقت ← تلفزيون أو إعلانات سوشيال. تفاصيل ← موقع. أشخاص محددين ← إيميل ورسائل مباشرة. تناقل ← سوشيال.")))

A(s("",
    eyebrow("3 &#183; Play"),
    h2("Pick the medium"),
    pick(),
    ar("اقرا الموقف، واختار الوسيلة الأنسب. لو اخترت غلط، فكّر: انتشار واسع، ولا تفاصيل، ولا تناقل، ولا شخص واحد؟")))

A(s("",
    eyebrow("3 &#183; In practice"),
    h2("Media are often combined"),
    fig(COMBINE),
    sub("e.g., a TV commercial directs viewers to a website, and the website encourages them to spread the information through SNS. Each medium does what it does best.",
        "max-width:60ch;margin-top:.3rem"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="reveal rv tf-t">Why not use only the TV advert? <span class="ans">&#8212; it reaches many people, but it is short and one-way: no room for <b>details</b> and no way to <b>share</b>.</span></li>'
    '</ul>',
    ar("في الواقع، غالبًا بيستخدموا كذا وسيلة مع بعض: إعلان التلفزيون بيوجّه الناس للموقع، والموقع بيشجّعهم ينشروا على السوشيال.")))

A(s("",
    eyebrow("3 &#183; Worked example"),
    h2("Match each purpose with a medium"),
    '<table class="rise">'
    '<tr><th>Purpose</th><th>Medium</th></tr>'
    '<tr><td>a &#183; Make detailed information viewable at any time</td><td class="reveal"><span>B &#183; Website</span></td></tr>'
    '<tr><td>b &#183; Have users spread information by word of mouth</td><td class="reveal"><span>C &#183; SNS</span></td></tr>'
    '<tr><td>c &#183; Inform many people at once with video</td><td class="reveal"><span>A &#183; TV</span></td></tr>'
    '</table>',
    sub("Choices: <b>A</b> TV &#183; <b>B</b> Website &#183; <b>C</b> SNS.", "max-width:58ch;margin-top:.8rem;color:var(--soft)"),
    ar("المثال المحلول: تفاصيل في أي وقت ← موقع. تناقل ← سوشيال. عدد كبير بالفيديو ← تلفزيون.")))

A(s("",
    eyebrow("3 &#183; Your turn"),
    h2("A new product: which medium?"),
    '<table class="rise">'
    '<tr><th>Situation</th><th>Medium</th></tr>'
    '<tr><td>a &#183; Make the detailed specifications and usage of a new product available at any time</td><td class="reveal"><span>B &#183; Website</span></td></tr>'
    '<tr><td>b &#183; Have users spread information about it by word of mouth</td><td class="reveal"><span>C &#183; SNS</span></td></tr>'
    '<tr><td>c &#183; Deliver video of it to many people at once</td><td class="reveal"><span>A &#183; TV</span></td></tr>'
    '<tr><td>d &#183; Send campaign information directly to existing customers</td><td class="reveal"><span>D &#183; Email</span></td></tr>'
    '</table>',
    sub("Choices: <b>A</b> TV &#183; <b>B</b> Website &#183; <b>C</b> SNS &#183; <b>D</b> Email. Ask first: wide reach, full detail, spreading, or a direct message?", "max-width:60ch;margin-top:.8rem;color:var(--soft)"),
    ar("لكل موقف اسأل الأول: الهدف انتشار واسع، ولا تفاصيل كاملة، ولا نشر، ولا رسالة مباشرة؟")))

A(s("",
    eyebrow("Exam-style question &#183; 6 marks"),
    h2("Why use three media, not one?", "max-width:24ch"),
    '<div class="rise vs">'
    '<div class="pane a"><h3>Explain&#8230;</h3><ul>'
    '<li>why an organization might use a <b>website</b>, <b>TV</b> and <b>SNS</b> together, rather than only one, to promote a new service</li>'
    '<li>refer to: reach, depth, and spreading by word of mouth</li>'
    '</ul></div>'
    '<div class="pane b"><h3>A plan for your answer</h3><ul>'
    '<li>TV: <b>reach</b> &#8212; many people at once, with video</li>'
    '<li>Website: <b>depth</b> &#8212; all the details, at any time</li>'
    '<li>SNS: <b>word of mouth</b> &#8212; users share it themselves</li>'
    '<li>Together: each does what it does best</li>'
    '</ul></div>'
    '</div>',
    ar("سؤال على نمط الامتحان: اشرح ليه مؤسسة ممكن تستخدم موقع وتلفزيون وسوشيال مع بعض بدل وسيلة واحدة، عشان تروّج لخدمة جديدة. راجع: الانتشار، والعمق، والتناقل.")))

A(s("",
    eyebrow("Think as an engineer &#183; investigate &amp; decide"),
    h2("A library&#8217;s new reading program", "max-width:26ch"),
    sub("A public library in your city wants to tell people about a new free reading program. You advise on the media.",
        "max-width:58ch;margin-top:.6rem"),
    '<ul class="rise check" style="margin-top:.8rem">'
    '<li><b>1 &#183; Collect data.</b> Ask ten classmates or family members where they actually notice local announcements: a printed poster, Facebook, WhatsApp, or local radio? Make a table; find the most common.</li>'
    '<li><b>2 &#183; Analyze the audience.</b> A family with no home Internet, a student, the librarian: one benefit and one drawback of a website as the main channel, for each.</li>'
    '<li><b>3 &#183; Decide.</b> One medium only, or combine media by purpose? Recommend a plan, with two reasons. In pairs, agree on the best single medium for families who may not be online.</li>'
    '</ul>',
    ar("فكّر كمهندس: مكتبة عامة عايزة تعلن عن برنامج قراءة مجاني. 1 اجمع بيانات من 10 أشخاص. 2 حلّل الجمهور. 3 قرّر: وسيلة واحدة ولا تجمع بين الوسائط؟ وابدأ بالجمهور الأصعب توصله.")))

A(s("",
    eyebrow("In a new context"),
    h2("A hospital&#8217;s new opening hours", "max-width:26ch"),
    sub("A hospital wants to tell patients about new opening hours, and let them ask questions.", "max-width:56ch;margin-top:.7rem"),
    '<table class="rise">'
    '<tr><th>Need</th><th>One medium</th><th>Why it fits</th></tr>'
    '<tr><td>Reach many people quickly</td><td class="reveal"><span>SNS (or TV, local radio)</span></td><td class="reveal"><span>wide reach, fast</span></td></tr>'
    '<tr><td>Let patients ask questions</td><td class="reveal"><span>a website form, or SNS</span></td><td class="reveal"><span>two-way</span></td></tr>'
    '</table>',
    ar("طبّق: مستشفى عايز يبلّغ المرضى بالمواعيد الجديدة ويخليهم يسألوا. وسيلة للوصول لناس كتير بسرعة، ووسيلة فيها تفاعل في اتجاهين، وليه كل واحدة مناسبة.")))

A(s("",
    eyebrow("Reflect &amp; challenge"),
    h2("Your turn to think", "max-width:24ch"),
    '<ul class="rise check" style="margin-top:.8rem">'
    '<li><b>Reflect:</b> which medium do you personally trust most for important news, and why?</li>'
    '<li><b>Challenge:</b> plan the media mix for a school event on a budget that rules out TV. Then name one audience your mix might still miss, and why.</li>'
    '</ul>',
    sub("Stuck? Without TV: posters and a class message for the school, a page with the details, SNS to share. Who still misses it? Maybe grandparents with no phone.",
        "max-width:60ch;margin-top:.9rem;color:var(--soft)"),
    ar("فكّر: أنهي وسيلة بتثق فيها أكتر في الأخبار المهمة وليه؟ وتحدّي: خطّط لإعلان عن حفلة في المدرسة من غير تلفزيون، وقول مين ممكن ما يوصلوش الخبر.")))

A(s("",
    eyebrow("Key takeaway &middot; lesson 4-1"),
    h2("Purpose first, then the medium", "max-width:24ch"),
    '<p class="rise sub" style="max-width:60ch;margin-bottom:.6rem"><b>Hands up again:</b> tomorrow is a holiday &#8212; which medium now? (A direct message reaches exactly the parents who need it; a post on the school page adds the details.)</p>'
    '<div class="rise statement">No medium is best for everything &#8212; <em>match the medium to the purpose and audience</em>, and <em>combine media</em> so each does what it does best.</div>',
    ar("افتكر: مفيش وسيلة هي الأحسن في كل حاجة — اختار حسب الغرض والجمهور، واجمع بين الوسائط بحيث كل واحدة تعمل اللي هي شاطرة فيه.")))

# ---------------- part 4: Qureo 37, switch statements ----------------

A(s("dark",
    '<div class="rise part">4</div>',
    h2("On the platform: switch statements"),
    sub("Qureo chapter 37: when one value can be many things, switch picks the right block. You will trace it, then type it yourself.", "max-width:56ch"),
    ar("الجزء الرابع على المنصة: الفصل 37 — switch. لما قيمة واحدة ممكن تبقى حاجات كتير، switch بيختار الجزء الصح. هنتتبّعه خطوة خطوة، وبعدين تكتبه بنفسك.")))

A(s("",
    eyebrow("4 &#183; The problem"),
    h2("So many else ifs", "max-width:24ch"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(11px,1.3vw,17px)">' + hl('let light = "yellow";\n\nif (light === "red") {\n  console.log("Stop");\n} else if (light === "yellow") {\n  console.log("Get ready");\n} else if (light === "green") {\n  console.log("Go");\n} else {\n  console.log("Broken light!");\n}') + '</div>'
    + '</div><div>'
    '<ul class="check" style="margin-top:.4rem">'
    '<li>It works &#8212; you know it from Qureo&#8217;s conditions chapters.</li>'
    '<li>But <span class="codeline">light ===</span> is written again and again.</li>'
    '<li>Every line asks the <b>same question</b> about the <b>same value</b>: &#8220;is light this?&#8221;</li>'
    '<li class="reveal rv tf-t">What does this code print? <span class="ans">&#8212; <b>Get ready</b>.</span></li>'
    '</ul></div></div>',
    ar("الكود ده شغّال، بس بنكتب <span class='mono' dir='ltr'>light ===</span> تاني وتالت. كل سطر بيسأل نفس السؤال عن نفس القيمة. فيه طريقة أنضف: switch.")))

A(s("",
    eyebrow("4 &#183; switch"),
    h2("One value, many cases"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(11px,1.25vw,16px)">' + hl('let light = "yellow";\n\nswitch (light) {\n  case "red":\n    console.log("Stop");\n    break;\n  case "yellow":\n    console.log("Get ready");\n    break;\n  case "green":\n    console.log("Go");\n    break;\n  default:\n    console.log("Broken light!");\n}') + '</div>'
    + '</div><div>'
    '<table><tr><th>Word</th><th>It means</th></tr>'
    '<tr><td><b class="mono">switch (light)</b></td><td>the value to look at</td></tr>'
    '<tr><td><b class="mono">case "red":</b></td><td>one possible value; if it matches, the lines under it run</td></tr>'
    '<tr><td><b class="mono">break;</b></td><td>stop here and leave the switch</td></tr>'
    '<tr><td><b class="mono">default:</b></td><td>runs when no case matches</td></tr>'
    '</table></div></div>',
    ar("switch بياخد قيمة واحدة، ويقارنها بكل case. اللي يطابق، السطور اللي تحته تشتغل لحد break. ولو مفيش ولا case طابقت، default هي اللي تشتغل.")))

A(s("",
    eyebrow("4 &#183; How switch chooses"),
    h2("Like a sorting machine"),
    fig(SWITCHD),
    sub("switch compares the value with each case, from the top. The first case that matches runs; <b>break</b> ends the switch; <b>default</b> catches everything else.",
        "max-width:60ch;margin-top:.3rem"),
    ar("زي ماكينة فرز: القيمة بتنزل وتتقارن بكل case من فوق لتحت. أول واحدة تطابق هي اللي تشتغل، و break بيخرّجنا، و default لأي حاجة تانية.")))

A(s("",
    eyebrow("4 &#183; Step by step"),
    h2("Trace the switch"),
    tracer('let light = "yellow";\nswitch (light) {\n  case "red":\n    console.log("Stop");\n    break;\n  case "yellow":\n    console.log("Get ready");\n    break;\n  case "green":\n    console.log("Go");\n    break;\n  default:\n    console.log("Broken light!");\n}',
           ["light"],
           [{"ln": 0, "set": {"light": '"yellow"'}, "en": 'light is set to "yellow".', "ar": 'المتغير light بقى فيه "yellow".'},
            {"ln": 1, "en": 'switch looks at the value of light: "yellow". It checks the cases from the top.', "ar": 'switch بيبص على قيمة light، وبيقارن بالـ case من فوق لتحت.'},
            {"ln": 2, "en": 'Is "yellow" the same as "red"? No: this case is skipped.', "ar": 'هل "yellow" هي "red"؟ لأ: نعدّي الـ case دي.'},
            {"ln": 5, "en": 'Is "yellow" the same as "yellow"? Yes, a match! The lines under it run.', "ar": 'هل "yellow" هي "yellow"؟ أيوه! السطور اللي تحتها هتشتغل.'},
            {"ln": 6, "out": "Get ready", "en": "console.log prints Get ready.", "ar": "console.log بيطبع Get ready."},
            {"ln": 7, "en": "break: leave the switch now. The other cases are not even checked.", "ar": "break: اخرج من الـ switch دلوقتي. الباقي مش هيتشاف أصلًا."},
            {"ln": 13, "en": "Done. One line was printed.", "ar": "خلصنا. اتطبع سطر واحد بس."}]),
    ar("دوس Next step وتابع: السطر المنوّر هو اللي بيشتغل دلوقتي.")))

A(s("",
    eyebrow("4 &#183; default"),
    h2("When nothing matches"),
    codebox('let light = "blue";\n\nswitch (light) {\n  case "red":\n    console.log("Stop");\n    break;\n  case "green":\n    console.log("Go");\n    break;\n  default:\n    console.log("Broken light!");\n}', "font-size:clamp(11px,1.3vw,17px)"),
    '<ul class="rise check" style="margin-top:.4rem">'
    '<li class="reveal rv tf-t">What does it print? <span class="ans">&#8212; <b>Broken light!</b>: "blue" matches no case, so default runs.</span></li>'
    '<li class="reveal rv tf-t">Is <span class="codeline">default</span> like <span class="codeline">else</span>? <span class="ans">&#8212; <b>yes</b>: it is what happens when nothing else matched.</span></li>'
    '</ul>',
    ar("لو القيمة مطابقتش ولا case، default هي اللي تشتغل — زي else بالظبط.")))

A(s("",
    eyebrow("4 &#183; Watch out"),
    h2("Forgot the break?"),
    tracer('let button = 1;\nswitch (button) {\n  case 1:\n    console.log("Juice");\n  case 2:\n    console.log("Water");\n    break;\n  default:\n    console.log("No such button");\n}',
           ["button"],
           [{"ln": 0, "set": {"button": "1"}, "en": "A drinks machine: button 1 is pressed.", "ar": "ماكينة مشروبات: اتداس على زرار 1."},
            {"ln": 1, "en": "switch looks at button: 1.", "ar": "switch بيبص على قيمة button: 1."},
            {"ln": 2, "en": "case 1 matches!", "ar": "case 1 طابقت!"},
            {"ln": 3, "out": "Juice", "en": "It prints Juice.", "ar": "بيطبع Juice."},
            {"ln": 4, "en": "No break above! So it does not stop: it carries on into the next lines, without checking case 2.", "ar": "مفيش break فوق! فمش هيقف: هيكمّل في السطور اللي بعدها من غير ما يبص على case 2."},
            {"ln": 5, "out": "Water", "en": "Water is printed too. A mistake: you pressed 1 and got two drinks.", "ar": "واتطبع Water كمان. غلطة: دوست 1 وخدت مشروبين."},
            {"ln": 6, "en": "Only now does break stop it.", "ar": "دلوقتي بس break وقّفه."},
            {"ln": 9, "en": "The lesson: end every case with break.", "ar": "الدرس: اقفل كل case بـ break."}]),
    ar("خلّي بالك: لو نسيت break، الكود بيكمّل في الـ case اللي بعدها. عشان كده كل case بتخلص بـ break.")))

A(s("",
    eyebrow("4 &#183; Which to use?"),
    h2("if &#8230; else if, or switch?"),
    '<div class="rise vs">'
    '<div class="pane a"><h3>switch</h3><ul>'
    '<li>one value, compared with <b>exact</b> values</li>'
    '<li>e.g. a colour, a menu button, a day number</li>'
    '<li>neat when there are many choices</li>'
    '</ul></div>'
    '<div class="pane b"><h3>if &#8230; else if</h3><ul>'
    '<li>any condition: <span class="codeline">score &gt;= 50</span>, <span class="codeline">age &lt; 12</span></li>'
    '<li>ranges and more than one value</li>'
    '<li>you already know it</li>'
    '</ul></div>'
    '</div>',
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="reveal rv tf-t">A grade from a score (90 and above: A&#8230;) &#8212; switch or if? <span class="ans">&#8212; <b>if &#8230; else if</b>: it is a range, not an exact value.</span></li>'
    '<li class="reveal rv tf-t">A menu with buttons 1, 2, 3, 4 &#8212; switch or if? <span class="ans">&#8212; <b>switch</b> fits well: one value, exact choices.</span></li>'
    '</ul>',
    ar("switch: قيمة واحدة بتتقارن بقيم محددة بالظبط. if: أي شرط، زي <span class='mono' dir='ltr'>score &gt;= 50</span>. الدرجة من المجموع ← if. قايمة زراير 1 و 2 و 3 ← switch.")))

A(s("",
    eyebrow("4 &#183; Try it"),
    h2("A drinks machine"),
    jsrun('let button = 2;\n\nswitch (button) {\n  case 1:\n    console.log("Juice");\n    break;\n  case 2:\n    console.log("Water");\n    break;\n  default:\n    console.log("No such button");\n}', 12),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Press Run. Then change <span class="codeline">button</span> to 1, then to 7.</li>'
    '<li>Add <span class="codeline">case 3:</span> that prints <span class="codeline">"Tea"</span> &#8212; with its break.</li>'
    '<li>Delete one <span class="codeline">break;</span> and run it again. What happens?</li>'
    '</ul>',
    ar("دوس Run. غيّر قيمة button لـ 1 وبعدين 7. زوّد case 3 بتطبع Tea ومعاها break. وبعدين امسح break واحدة وشوف إيه اللي بيحصل.")))

A(s("",
    eyebrow("4 &#183; Your turn"),
    h2("Predict, then check"),
    codebox('let day = 6;\n\nswitch (day) {\n  case 5:\n    console.log("Friday: no school");\n    break;\n  case 6:\n    console.log("Saturday: Arabic");\n    break;\n  default:\n    console.log("A normal day");\n}', "font-size:clamp(11px,1.25vw,16px)"),
    '<ul class="rise check" style="margin-top:.4rem">'
    '<li class="reveal rv tf-t">What prints? <span class="ans">&#8212; <b>Saturday: Arabic</b>.</span></li>'
    '<li class="reveal rv tf-t">And if <span class="codeline">day = 2</span>? <span class="ans">&#8212; <b>A normal day</b>: default.</span></li>'
    '<li class="reveal rv tf-t">And if the first <span class="codeline">break;</span> is deleted and <span class="codeline">day = 5</span>? <span class="ans">&#8212; two lines: <b>Friday: no school</b>, then <b>Saturday: Arabic</b>.</span></li>'
    '</ul>',
    ar("توقّع الأول، وبعدين دوس وشوف.")))

# ---------------- part 5: Qureo 38, modulo ----------------

A(s("dark",
    '<div class="rise part">5</div>',
    h2("On the platform: modulo, %"),
    sub("Qureo chapter 38: the % operator gives what is left over after dividing. It finds even and odd numbers, every third one, and more.", "max-width:56ch"),
    ar("الجزء الخامس على المنصة: الفصل 38 — باقي القسمة %. العلامة % بتدّيك اللي فاضل بعد القسمة. وبيها نعرف الزوجي والفردي، وكل تالت واحد، وحاجات تانية.")))

A(s("",
    eyebrow("5 &#183; Share the candies"),
    h2("What is left over?"),
    candy(17, 5),
    ar("وزّع الحلويات على العيال بالعدل: كل لفّة كل طفل ياخد واحدة. اللي يفضل في الآخر (الدهبي) هو باقي القسمة. غيّر الأرقام بـ − و + وشوف.")))

A(s("",
    eyebrow("5 &#183; The % operator"),
    h2("% gives the remainder"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(12px,1.4vw,18px)">' + hl('console.log(17 % 5);\nconsole.log(10 % 3);\nconsole.log(8 % 2);\nconsole.log(7 % 2);\nconsole.log(3 % 5);') + '</div>'
    + '</div><div>'
    '<table><tr><th>Code</th><th>Prints</th></tr>'
    '<tr><td class="mono">17 % 5</td><td class="reveal"><span>2 &#8212; 5 goes 3 times (15), 2 left</span></td></tr>'
    '<tr><td class="mono">10 % 3</td><td class="reveal"><span>1 &#8212; 3 goes 3 times (9), 1 left</span></td></tr>'
    '<tr><td class="mono">8 % 2</td><td class="reveal"><span>0 &#8212; nothing left</span></td></tr>'
    '<tr><td class="mono">7 % 2</td><td class="reveal"><span>1</span></td></tr>'
    '<tr><td class="mono">3 % 5</td><td class="reveal"><span>3 &#8212; 5 does not fit, all 3 left</span></td></tr>'
    '</table></div></div>',
    sub("% is <b>not</b> percent here. In JavaScript, <span class=\"codeline\">a % b</span> means: divide a by b, and give me the remainder.", "max-width:60ch;margin-top:.7rem"),
    ar("العلامة % هنا مش نسبة مئوية. <span class='mono' dir='ltr'>a % b</span> معناها: اقسم a على b، وادّيني الباقي. مثال: <span class='mono' dir='ltr'>17 % 5 = 2</span>.")))

A(s("",
    eyebrow("5 &#183; Even or odd?"),
    h2("n % 2 tells you"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(12px,1.4vw,18px)">' + hl('let n = 7;\n\nif (n % 2 === 0) {\n  console.log(n + " is even");\n} else {\n  console.log(n + " is odd");\n}') + '</div>'
    + '</div><div>'
    '<table><tr><th><span class="mono">n % 2</span></th><th>So n is&#8230;</th></tr>'
    '<tr><td class="mono">0</td><td><b>even</b>: shares into 2 with nothing left &#8212; 2, 4, 6, 8&#8230;</td></tr>'
    '<tr><td class="mono">1</td><td><b>odd</b>: one is left over &#8212; 1, 3, 5, 7&#8230;</td></tr></table>'
    '<ul class="check" style="margin-top:.6rem">'
    '<li class="reveal rv tf-t">What does the code print? <span class="ans">&#8212; <b>7 is odd</b>: 7 % 2 is 1.</span></li>'
    '</ul></div></div>',
    ar("لو <span class='mono' dir='ltr'>n % 2 === 0</span> يبقى الرقم زوجي (بيتقسم على 2 من غير باقي). لو الباقي 1 يبقى فردي.")))

A(s("",
    eyebrow("5 &#183; Step by step"),
    h2("Even or odd, for a whole list"),
    tracer('let numbers = [4, 7, 10, 13];\nfor (let n of numbers) {\n  if (n % 2 === 0) {\n    console.log(n + " is even");\n  } else {\n    console.log(n + " is odd");\n  }\n}',
           ["n", "n % 2"],
           [{"ln": 0, "en": "A list of four numbers.", "ar": "قايمة فيها أربع أرقام."},
            {"ln": 1, "set": {"n": "4"}, "en": "The loop takes the first number: n is 4.", "ar": "اللوب بياخد أول رقم: n = 4."},
            {"ln": 2, "set": {"n % 2": "0"}, "en": "4 % 2 is 0: nothing left over. 0 === 0 is true.", "ar": "4 % 2 = 0: مفيش باقي. والشرط صح."},
            {"ln": 3, "out": "4 is even", "en": "It prints 4 is even.", "ar": "بيطبع 4 is even."},
            {"ln": 1, "set": {"n": "7"}, "en": "The next number: n is 7.", "ar": "الرقم اللي بعده: n = 7."},
            {"ln": 2, "set": {"n % 2": "1"}, "en": "7 % 2 is 1: one is left over. 1 === 0 is false, so the else block runs.", "ar": "7 % 2 = 1: فاضل واحد. والشرط غلط، فالـ else هي اللي تشتغل."},
            {"ln": 5, "out": "7 is odd", "en": "It prints 7 is odd.", "ar": "بيطبع 7 is odd."},
            {"ln": 1, "set": {"n": "10"}, "en": "n is 10.", "ar": "n = 10."},
            {"ln": 2, "set": {"n % 2": "0"}, "en": "10 % 2 is 0: even.", "ar": "10 % 2 = 0: زوجي."},
            {"ln": 3, "out": "10 is even", "en": "It prints 10 is even.", "ar": "بيطبع 10 is even."},
            {"ln": 1, "set": {"n": "13"}, "en": "n is 13, the last one.", "ar": "n = 13، آخر رقم."},
            {"ln": 2, "set": {"n % 2": "1"}, "en": "13 % 2 is 1: odd.", "ar": "13 % 2 = 1: فردي."},
            {"ln": 5, "out": "13 is odd", "en": "It prints 13 is odd.", "ar": "بيطبع 13 is odd."},
            {"ln": 8, "en": "No numbers left: the loop ends.", "ar": "الأرقام خلصت: اللوب خلص."}]),
    ar("دوس Next step: كل لفّة، n بياخد رقم من القايمة، و <span class='mono' dir='ltr'>n % 2</span> بيقول زوجي ولا فردي.")))

A(s("",
    eyebrow("5 &#183; More uses"),
    h2("Every third one, and the last digit"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(11px,1.3vw,17px)">' + hl('let students = [1, 2, 3, 4, 5, 6, 7, 8, 9];\n\nfor (let s of students) {\n  if (s % 3 === 0) {\n    console.log(s + " gets a card");\n  }\n}') + '</div>'
    + '<ul class="check" style="margin-top:.4rem">'
    '<li class="reveal rv tf-t">Which students get a card? <span class="ans">&#8212; <b>3, 6 and 9</b>: their % 3 is 0.</span></li>'
    '</ul></div><div>'
    '<table><tr><th>Idea</th><th>Code</th></tr>'
    '<tr><td>every 3rd one</td><td class="mono">s % 3 === 0</td></tr>'
    '<tr><td>even</td><td class="mono">n % 2 === 0</td></tr>'
    '<tr><td>odd</td><td class="mono">n % 2 === 1</td></tr>'
    '<tr><td>the last digit</td><td class="mono">n % 10</td></tr></table>'
    '<ul class="check" style="margin-top:.6rem">'
    '<li class="reveal rv tf-t"><span class="codeline">2026 % 10</span> is&#8230; <span class="ans">&#8212; <b>6</b>, the last digit.</span></li>'
    '</ul></div></div>',
    ar("<span class='mono' dir='ltr'>s % 3 === 0</span> يعني s بيتقسم على 3 من غير باقي، يعني كل تالت واحد. و <span class='mono' dir='ltr'>n % 10</span> بيدّيك آخر رقم.")))

A(s("",
    eyebrow("5 &#183; Try it"),
    h2("Your own % machine"),
    jsrun('console.log(17 % 5);\n\nlet n = 9;\nif (n % 2 === 0) {\n  console.log(n + " is even");\n} else {\n  console.log(n + " is odd");\n}', 10),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Press Run. Change <span class="codeline">n</span> to your age.</li>'
    '<li>Add <span class="codeline">console.log(2026 % 10);</span> &#8212; predict first.</li>'
    '<li>Write a loop over <span class="codeline">[1, 2, 3, 4, 5, 6]</span> that prints only the even ones.</li>'
    '</ul>',
    ar("دوس Run. حط سنّك بدل 9. زوّد <span class='mono' dir='ltr'>console.log(2026 % 10)</span> وتوقّع قبلها. واكتب لوب بيطبع الزوجي بس من 1 لـ 6.")))

A(s("",
    eyebrow("5 &#183; Your turn"),
    h2("Predict, then check"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="reveal rv tf-t"><span class="codeline">console.log(20 % 6);</span> <span class="ans">&#8212; <b>2</b>: 6 goes 3 times (18), 2 left.</span></li>'
    '<li class="reveal rv tf-t"><span class="codeline">console.log(15 % 5);</span> <span class="ans">&#8212; <b>0</b>: 15 shares exactly.</span></li>'
    '<li class="reveal rv tf-t"><span class="codeline">console.log(4 % 9);</span> <span class="ans">&#8212; <b>4</b>: 9 does not fit into 4.</span></li>'
    '<li class="reveal rv tf-t">Is 35 even or odd? Which code tells you? <span class="ans">&#8212; <b>odd</b>: <span class="codeline">35 % 2</span> is 1.</span></li>'
    '<li class="reveal rv tf-t">23 sweets, 4 children: how many each, and how many left? <span class="ans">&#8212; <b>5 each, 3 left</b>: 23 % 4 is 3.</span></li>'
    '</ul>',
    ar("توقّع الأول، وبعدين دوس وشوف.")))

# ---------------- part 6: Qureo 39, comprehension check ----------------

A(s("dark",
    '<div class="rise part">6</div>',
    h2("Comprehension check: chapters 37 and 38"),
    sub("Qureo chapter 39 reviews switch and modulo. Put them together: a class duty rota.", "max-width:56ch"),
    ar("الجزء السادس: الفصل 39 — مراجعة الفصلين 37 و 38. هنجمع switch و % ونعمل جدول مهام للفصل.")))

A(s("",
    eyebrow("6 &#183; Mini project"),
    h2("Who cleans the board today?"),
    jsrun('let day = 4;\nlet turn = day % 3;\n\nswitch (turn) {\n  case 0:\n    console.log("Day " + day + ": Omar cleans the board");\n    break;\n  case 1:\n    console.log("Day " + day + ": Mona cleans the board");\n    break;\n  case 2:\n    console.log("Day " + day + ": Ali cleans the board");\n    break;\n}', 14),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Run it. Whose turn is day 4? Try days 5, 6 and 7 &#8212; what repeats, and why?</li>'
    '<li>Put the switch inside <span class="codeline">for (let day of [1, 2, 3, 4, 5, 6])</span> to print a whole week.</li>'
    '<li>Add a fourth student: change <span class="codeline">% 3</span> to <span class="codeline">% 4</span> and add <span class="codeline">case 3</span>.</li>'
    '</ul>',
    ar("مشروع صغير: <span class='mono' dir='ltr'>day % 3</span> بيدّينا 0 أو 1 أو 2، و switch بيختار مين عليه الدور. جرّب أيام تانية، وحطّه في لوب، وزوّد طالب رابع.")))

A(s("",
    eyebrow("6 &#183; Review &#183; your turn"),
    h2("switch and %, quick-fire"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="reveal rv tf-t">The word that ends a case and leaves the switch&#8230; <span class="ans">&#8212; <b>break</b>.</span></li>'
    '<li class="reveal rv tf-t">The part that runs when no case matches&#8230; <span class="ans">&#8212; <b>default</b>.</span></li>'
    '<li class="reveal rv tf-t">Without break, after its own lines a matching case&#8230; <span class="ans">&#8212; <b>carries on</b> into the next case&#8217;s lines.</span></li>'
    '<li class="reveal rv tf-t"><span class="codeline">11 % 4</span> is&#8230; <span class="ans">&#8212; <b>3</b>.</span></li>'
    '<li class="reveal rv tf-t">The condition for &#8220;n is even&#8221;&#8230; <span class="ans">&#8212; <b class="mono">n % 2 === 0</b>.</span></li>'
    '<li class="reveal rv tf-t">In the rota, day 9 is whose turn? <span class="ans">&#8212; <b>Omar</b>: 9 % 3 is 0.</span></li>'
    '</ul>',
    ar("مراجعة سريعة: فكّر في كل سطر الأول، وبعدين دوس عليه.")))

A(s("dark",
    eyebrow("Remember these"),
    h2("What we learned"),
    '<ul class="rise check">'
    '<li><b>TV</b> reaches many at once; <b>radio</b> is sound only; a <b>newspaper</b> needs no Internet; all three are <b>one-way</b>.</li>'
    '<li>A <b>website</b>: diverse, updatable, global, two-way, just a browser &#8212; but needs the Internet, users must come to it, and speed differs.</li>'
    '<li><b>SNS</b> spreads fastest, two-way. Choose by <b>purpose and audience</b>, and <b>combine</b> media.</li>'
    '<li><b>switch</b> compares one value with each <b>case</b>; <b>break</b> leaves; <b>default</b> catches the rest.</li>'
    '<li><b>a % b</b> is the remainder: <span class="codeline">n % 2 === 0</span> means even.</li>'
    '</ul>',
    ar("التلفزيون والراديو والجرنال اتجاه واحد • الموقع: نقاط قوة وقيود • السوشيال الأسرع • اختار حسب الغرض والجمهور واجمع بين الوسائط • switch و case و break و default • و % باقي القسمة.")))

# QR -- must stay last
A(s("dark",
    eyebrow("Before you go"),
    h2("Exam &#8212; Lecture 12"),
    '<div class="rise qrwrap qrgate" id="qrgate" role="button" tabindex="0" '
    'aria-label="Reveal the exam code">'
    '<div class="qrhide"><b>Exam code hidden</b>'
    '<span>The code appears when your teacher reveals it &#8212; press <kbd>E</kbd></span>'
    '<span class="ar">الكود بيظهر لما المدرّس يعرضه &#8212; اضغط E</span></div>'
    '<img id="qr" alt="QR code linking to the Lecture 12 quiz" width="250" height="250">'
    '<div class="txt"><p class="sub">It covers lesson 4-1 and Qureo chapters 37 to 39. '
    'At the end it shows you, section by section, which parts to read again.</p>'
    '<p class="sub mono" style="margin-top:.7rem;font-size:clamp(12px,1.3vw,17px)">'
    '<a id="quizLink" href="../quiz/"></a></p></div>'
    '</div>',
    ar("امتحان على الدرس 4-1 والفصول من 37 لـ 39 على المنصة. في الآخر هيوضحلك انت ضعيف في أنهي جزء بالظبط.")))
