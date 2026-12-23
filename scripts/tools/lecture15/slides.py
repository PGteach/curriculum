SLIDES = []
A = SLIDES.append

# a revealed answer to an open question is stamped with a tick, as a true
# statement is; plain "reveal rv" (a cross) is kept for false statements
QA = "reveal rv tf-t"

EVEN = ('function isEven(n) {\n  return n % 2 === 0;\n}\n\nlet numbers = [3, 8, 5];\nfor (let n of numbers) {\n'
        '  if (isEven(n)) {\n    console.log(n + " is even");\n  } else {\n    console.log(n + " is odd");\n  }\n}')
TOTAL = ('function total(prices) {\n  let sum = 0;\n  for (let p of prices) {\n    sum = sum + p;\n  }\n  return sum;\n}\n\n'
         'console.log(total([10, 25, 5]));')
WEEK = ('let day = "Sat";\n\nswitch (day) {\n  case "Fri":\n  case "Sat":\n    console.log("Weekend: rest");\n    break;\n'
        '  case "Sun":\n  case "Mon":\n  case "Tue":\n  case "Wed":\n  case "Thu":\n    console.log("School day");\n    break;\n'
        '  default:\n    console.log("Not a day");\n}')
NOT = ('let loggedIn = false;\n\nif (!loggedIn) {\n  console.log("Please log in");\n}\n\nconsole.log(!true);\n'
       'console.log(!(5 > 3));')
REVIEW = ('function isWeekend(day) {\n  switch (day) {\n    case "Fri":\n    case "Sat":\n      return true;\n    default:\n'
          '      return false;\n  }\n}\n\nlet days = ["Thu", "Fri", "Sat", "Sun"];\nfor (let d of days) {\n  if (!isWeekend(d)) {\n'
          '    console.log(d + ": school");\n  } else {\n    console.log(d + ": rest");\n  }\n}')

# 1 title
A(s("dark",
    '<div class="rise eyebrow" id="lectureBadge">Programming &amp; Artificial Intelligence</div>',
    h2("What makes a website better?", "font-size:clamp(34px,6vw,86px);max-width:18ch"),
    sub("A website is never finished. Today: how teams improve it in loops &#8212; the PDCA cycle, design thinking and A/B testing &#8212; and Unit 4 closes. On the platform: functions, switch and the <b>!</b> sign, together.",
        "max-width:58ch;margin-top:1rem"),
    ar("الموقع عمره ما بيخلص. النهارده: إزاي الفرق بتحسّنه في دورات — دورة PDCA والتفكير التصميمي واختبار A/B — والوحدة الرابعة بتخلص. وعلى المنصة: الدوال و switch وعلامة النفي ! مع بعض.")))

# 2 recap
A(s("",
    eyebrow("Before we start &#183; Lesson 4-3 and Qureo 43-45"),
    h2("Last time: is the website working?", "max-width:30ch"),
    '<table class="rise">'
    '<tr><th>Word</th><th>Meaning</th></tr>'
    '<tr><td><b>Qualitative / quantitative</b></td><td>why, from users&#8217; voices / how much, from numbers</td></tr>'
    '<tr><td><b>PV, bounce rate, CVR</b></td><td>views / visits that left after page 1 / visits that reached the goal</td></tr>'
    '<tr><td><b>Heuristic evaluation</b></td><td>experts check the UI by rules of thumb</td></tr>'
    '<tr><td><b>margin, .class, &lt;nav&gt;</b></td><td>space outside / many elements / the menu</td></tr>'
    '</table>',
    sub("We found what works and what does not. Today: use that evidence to plan a change, test it, and improve again.", "max-width:60ch;margin-top:.9rem"),
    ar("في الدرس 4-3 استخدمنا الأدلة عشان نعرف إيه اللي شغّال وإيه محتاج تحسين. في الدرس ده هنستخدم الأدلة دي نخطط لتغيير، ونجرّبه، ونكرر التحسين.")))

# 3 Unit 4
A(s("",
    eyebrow("Unit 4 &#183; Web and Media Design"),
    h2("The last lesson of Unit 4", "max-width:24ch"),
    '<div class="rise timeline">'
    '<div class="tl"><h3>4-1 &#183; Types and characteristics of media</h3><p>Done: choose the medium</p></div>'
    '<div class="tl"><h3>4-2 &#183; Information design and user experience</h3><p>Done: design for the user</p></div>'
    '<div class="tl"><h3>4-3 &#183; Methods for evaluating websites</h3><p>Done: numbers and voices</p></div>'
    '<div class="tl"><h3>4-4 &#183; The iterative improvement process</h3><p>Today: improve in loops</p></div>'
    '</div>',
    ar("الدرس الأخير في الوحدة الرابعة: 4-4 عملية التحسين التكراري للمواقع.")))

# 4 hook
A(s("",
    eyebrow("A website is never finished"),
    h2("The first version is only a guess", "max-width:24ch"),
    sub("A team learns what truly works only after real people use the site. So good teams improve in <b>loops</b>: they plan a change, make it, measure the result, and act on what they learn &#8212; the <b>PDCA cycle</b>. They design from the user&#8217;s side (<b>design thinking</b>) and test real choices with data (<b>A/B testing</b>). Small, repeated improvements beat waiting for one perfect launch.",
        "max-width:60ch;margin-top:1rem"),
    '<div class="rise" style="margin-top:1rem;padding:clamp(12px,1.5vw,22px);background:var(--gold-pale);border-radius:12px;max-width:62ch">'
    '<p style="font-size:clamp(14px,1.6vw,21px)"><b>Hands up:</b> the club&#8217;s event page gets few sign-ups. Do you redesign <b>everything at once</b>, or change <b>one thing</b>, measure, and go again? Why?</p></div>',
    ar("المواقع غالبًا بتحتاج مراجعة وتحسين بعد الاستخدام الفعلي. ملاحظات المستخدمين وبيانات الاستخدام بتساعدنا نعرف إيه اللي شغّال وإيه محتاج تحسين، وكتير من المنتجات الرقمية بتستفيد من التحسين التكراري بدل ما تفترض إن أول نسخة هي النهائية.")))

# 5 question
A(s("dark",
    eyebrow("Today&#8217;s question"),
    h2("Why is improving a website a repeated loop rather than a one-time job, and how do teams decide what to change?",
       "max-width:30ch"),
    ar("السؤال الرئيسي: ليه تحسين الموقع عملية متكررة مش مهمة بتتعمل مرة واحدة، وإزاي الفرق بتقرر تغيّر إيه؟")))

# 6 map
A(s("",
    eyebrow("Today&#8217;s map &#183; a long one"),
    h2("Four parts from the book, three on the platform", "max-width:26ch"),
    '<div class="rise kit">'
    '<div class="card"><div class="ico">&#128260;</div><div class="role">Part 1</div><h3>PDCA</h3><p>Plan, Do, Check, Act</p></div>'
    '<div class="card"><div class="ico">&#129309;</div><div class="role">Part 2</div><h3>Design thinking</h3><p>Five steps, from the user</p></div>'
    '<div class="card"><div class="ico">&#127922;</div><div class="role">Part 3</div><h3>A/B testing</h3><p>One change, real data</p></div>'
    '<div class="card"><div class="ico">&#127942;</div><div class="role">Part 4</div><h3>Unit 4</h3><p>The whole picture</p></div>'
    '</div>'
    '<div class="rise kit" style="margin-top:.7rem">'
    '<div class="card"><div class="ico">&#129518;</div><div class="role">Qureo 46</div><h3>Functions, for of, %</h3><p>Together</p></div>'
    '<div class="card"><div class="ico">&#128678;</div><div class="role">Qureo 47</div><h3>switch (2), !</h3><p>Shared cases, not</p></div>'
    '<div class="card"><div class="ico">&#128295;</div><div class="role">Qureo 48</div><h3>Review</h3><p>School or rest?</p></div>'
    '</div>',
    ar("خريطة المحاضرة: 1 دورة PDCA. 2 التفكير التصميمي. 3 اختبار A/B. 4 صورة الوحدة كلها. وعلى المنصة: الفصل 46 الدوال و for of و %، والفصل 47 switch والنفي !، والفصل 48 مراجعة.")))

# 7 explore
A(s("",
    eyebrow("Explore &#183; in pairs"),
    h2("Before you read on", "max-width:20ch"),
    sub("Think of an app you use that changed after an update. With your partner:", "max-width:56ch;margin-top:1rem"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>what <b>one thing</b> changed?</li>'
    '<li>was it <b>better</b> for you? How would the company <b>know</b>?</li>'
    '<li>did they change <b>everything</b>, or a little at a time?</li>'
    '</ul>',
    sub("Keep your answers. Each part of today names what the company did.", "margin-top:.8rem;color:var(--soft)"),
    ar("فكّر في تطبيق بتستخدمه اتغيّر بعد تحديث. مع زميلك: إيه الحاجة اللي اتغيّرت؟ بقت أحسن ليك؟ الشركة تعرف إزاي؟ وغيّروا كل حاجة ولا حاجة صغيرة كل مرة؟")))

# ---------------- part 1: PDCA ----------------

A(s("",
    eyebrow("Part 1 &#183; The PDCA cycle"),
    h2("Plan, Do, Check, Act &#8212; and again"),
    fig(PDCA),
    sub("<b>PDCA cycle</b>: a method that keeps improvement moving by <b>repeating</b> four steps. It is used widely &#8212; in business and quality management, not just websites. Its point is not to finish in one round, but to improve gradually through repetition.",
        "max-width:62ch;margin-top:.3rem"),
    ar("دورة PDCA: طريقة بتدفع التحسين لقدّام باستمرار عن طريق تكرار أربع خطوات: خطّط، نفّذ، تحقّق، تصرّف. وبتتستخدم في مجالات كتير زي تحسين الأعمال وإدارة الجودة، مش المواقع بس.")))

A(s("",
    eyebrow("1 &#183; The book&#8217;s table"),
    h2("Each step, on a real website"),
    '<table class="rise">'
    '<tr><th>Step</th><th>Description</th><th>On a website</th></tr>'
    '<tr><td><b>Plan</b></td><td>set goals and make a plan</td><td>goal: &#8220;reduce the bounce rate by 10%&#8221;; plan a new home page</td></tr>'
    '<tr><td><b>Do</b></td><td>carry out the plan</td><td>change the home page design</td></tr>'
    '<tr><td><b>Check</b></td><td>measure the results; how far was the goal reached?</td><td>measure the bounce rate after the change: was it 10% lower?</td></tr>'
    '<tr><td><b>Act</b></td><td>from the evaluation, decide the next step</td><td>enough effect: continue; if not, try the headings or pictures next</td></tr>'
    '</table>',
    sub("The Arabic book&#8217;s example: raise the sign-up form&#8217;s completion from 40% to 50%; Check compares it with the <b>starting point</b> and the goal; Act <b>keeps or widens</b> what worked, or <b>changes the plan</b>.", "max-width:62ch;margin-top:.8rem;color:var(--soft)"),
    ar("الكتاب العربي: حدّد هدف واضح، زي رفع نسبة إكمال نموذج التسجيل من 40% لـ 50%. تحقّق: قارن النتيجة بنقطة البداية والهدف. تصرّف: لو التغيير حقق الهدف نثبّته أو نوسّعه، ولو لأ نراجع السبب والخطة.")))

A(s("",
    eyebrow("1 &#183; Try it"),
    h2("Run the PDCA loop"),
    pdca(),
    ar("صفحة فعالية النادي: 12 تسجيل من كل 100 زيارة، والهدف 20. كل جولة: اختار تغيير واحد (خطّط)، اعمله (نفّذ)، قيس (تحقّق)، وقرّر تثبّته ولا تلغيه (تصرّف).")))

A(s("",
    eyebrow("1 &#183; Play"),
    h2("Which PDCA step?"),
    pick(PD_ROUNDS, PD_CHOICES, ("Which PDCA step is it? Press one.", "أنهي خطوة في PDCA؟ دوس على واحدة."),
         ("Not this one. Ask: is it a goal, the change itself, a measurement, or a decision about what next?",
          "مش دي. اسأل: ده هدف، ولا التغيير نفسه، ولا قياس، ولا قرار عن اللي جاي؟"), "Action"),
    ar("لكل خطوة، أنهي جزء من PDCA: خطّط، ولا نفّذ، ولا تحقّق، ولا تصرّف؟")))

A(s("",
    eyebrow("1 &#183; Pause &amp; think"),
    h2("Which step tells you it worked?", "max-width:24ch"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">Which PDCA step tells you whether your change actually worked? <span class="ans">&#8212; <b>Check</b>: you measure the result and compare it with the goal.</span></li>'
    '<li class="' + QA + '">After Act, what comes next? <span class="ans">&#8212; <b>Plan</b> again: the cycle repeats.</span></li>'
    '<li class="reveal rv">The PDCA cycle is complete after one round. <span class="ans">&#8212; <b>false</b>: it is meaningful when repeated.</span></li>'
    '<li class="' + QA + '">Why change one thing at a time? <span class="ans">&#8212; so that, at Check, you know <b>which</b> change made the difference.</span></li>'
    '</ul>',
    ar("أنهي خطوة بتقولك التغيير نجح؟ تحقّق. وبعد تصرّف؟ نرجع نخطط تاني. والدورة مش بتخلص بعد مرة واحدة — معناها في التكرار.")))

# ---------------- part 2: design thinking ----------------

A(s("",
    eyebrow("Part 2 &#183; Design thinking"),
    h2("Find the problem from the user&#8217;s side"),
    fig(DTHINK),
    sub("<b>Design thinking</b>: a way of thinking that finds problems and creates solutions <b>from the user&#8217;s perspective</b>, in five steps. Based on the test, you may go back to Empathize or Define: improvement goes back and forth, not one way.",
        "max-width:62ch;margin-top:.3rem"),
    ar("التفكير التصميمي: طريقة مرنة عشان نفهم المشكلة من منظور المستخدم ونجرّب حلول ونحسّنها. الدرس بيستخدم نموذج شائع من خمس خطوات، وممكن نرجع بينهم بدل ما نمشي في خط واحد.")))

A(s("",
    eyebrow("2 &#183; The five steps"),
    h2("Empathize, Define, Ideate, Prototype, Test", "max-width:28ch"),
    '<table class="rise">'
    '<tr><th>Step</th><th>What you do</th><th>The club&#8217;s page</th></tr>'
    '<tr><td><b>1 Empathize</b></td><td>put yourself in the user&#8217;s place; understand their challenges and needs</td><td class="reveal"><span>watch five students try to sign up on their phones</span></td></tr>'
    '<tr><td><b>2 Define</b></td><td>from what you learned, state the problem to solve</td><td class="reveal"><span>&#8220;students on phones cannot find Sign up&#8221;</span></td></tr>'
    '<tr><td><b>3 Ideate</b></td><td>generate many ideas to solve it</td><td class="reveal"><span>twenty ideas in ten minutes</span></td></tr>'
    '<tr><td><b>4 Prototype</b></td><td>quickly make a prototype from the ideas</td><td class="reveal"><span>a paper sketch with a big button at the top</span></td></tr>'
    '<tr><td><b>5 Test</b></td><td>let users try it; collect their feedback</td><td class="reveal"><span>five students try the sketch; four find it at once</span></td></tr>'
    '</table>',
    sub("The Arabic book: Empathize uses observation, questions and suitable research.", "max-width:60ch;margin-top:.7rem;color:var(--soft)"),
    ar("التعاطف: افهم تجربة المستخدم واحتياجاته بالملاحظة والأسئلة. التعريف: وضّح المشكلة. توليد الأفكار: أفكار كتير. النموذج الأولي: حاجة سريعة تتجرّب. الاختبار: المستخدمين يجربوا ونجمع ملاحظاتهم.")))

A(s("",
    eyebrow("2 &#183; Play"),
    h2("Which design-thinking step?"),
    pick(DT_ROUNDS, DT_CHOICES, ("Which step is it? Press one.", "أنهي خطوة؟ دوس على واحدة."),
         ("Not this one. Ask: understanding users, naming the problem, many ideas, a quick draft, or users trying it?",
          "مش دي. اسأل: فهم المستخدم، ولا تسمية المشكلة، ولا أفكار كتير، ولا مسودة سريعة، ولا المستخدم بيجرّب؟"), "Action"),
    ar("لكل خطوة، أنهي مرحلة من التفكير التصميمي؟")))

A(s("",
    eyebrow("2 &#183; Worked example"),
    h2("True or false?"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="reveal rv tf-t">A &#183; The PDCA cycle is a method that repeats the four steps Plan &#8594; Do &#8594; Check &#8594; Act. <span class="ans">&#8212; <b>true</b>.</span></li>'
    '<li class="reveal rv">B &#183; Design thinking is a way of thinking that solves problems from the developer&#8217;s perspective. <span class="ans">&#8212; <b>false</b>: from the user&#8217;s perspective.</span></li>'
    '<li class="reveal rv tf-t">C &#183; In A/B testing, it is important to change only one element at a time. <span class="ans">&#8212; <b>true</b> (Part 3).</span></li>'
    '<li class="reveal rv">D &#183; The PDCA cycle is a method that is complete after one execution. <span class="ans">&#8212; <b>false</b>: it is meaningful when repeated.</span></li>'
    '</ul>',
    '<table class="rise" style="margin-top:.6rem">'
    '<tr><th>Description</th><th>Step</th></tr>'
    '<tr><td>Understand the user&#8217;s challenges and needs</td><td class="reveal"><span>A &#183; Empathize</span></td></tr>'
    '<tr><td>Clarify the problem to be solved</td><td class="reveal"><span>B &#183; Define</span></td></tr>'
    '<tr><td>Generate many ideas</td><td class="reveal"><span>C &#183; Ideate</span></td></tr>'
    '<tr><td>Quickly create a prototype</td><td class="reveal"><span>D &#183; Prototype</span></td></tr>'
    '<tr><td>Have users try the prototype</td><td class="reveal"><span>E &#183; Test</span></td></tr>'
    '</table>',
    ar("المثال المحلول: أ صح. ب غلط — من منظور المستخدم. جـ صح. د غلط — الدورة معناها في التكرار. وبعدين طابق كل وصف بخطوته.")))

# ---------------- part 3: A/B testing ----------------

A(s("",
    eyebrow("Part 3 &#183; A/B testing"),
    h2("Two versions, real users, the data decides", "max-width:28ch"),
    fig(ABRB),
    sub("<b>A/B testing</b>: prepare two patterns, A and B, show each to real users, and examine the data to see which is more effective. <i>e.g., a red Buy button (A) against a blue one (B): which gets clicked more?</i>",
        "max-width:62ch;margin-top:.3rem"),
    ar("اختبار A/B: تجربة بتقارن نسختين A و B بمقياس محدد من الأول، والزوار بيتوزّعوا عليهم بشكل عشوائي قدر الإمكان. مثال: زرار شراء أحمر قصاد زرار أزرق، أنهي بيتضغط أكتر؟")))

A(s("",
    eyebrow("3 &#183; Two key points"),
    h2("One change, enough data", "max-width:24ch"),
    '<table class="rise">'
    '<tr><th>Key point</th><th>Why</th></tr>'
    '<tr><td><b>1 &#183; Change only one element at a time</b></td><td>if several things change, you cannot tell which change made the difference</td></tr>'
    '<tr><td><b>2 &#183; Decide only after enough data</b></td><td>with a few visitors, chance can pick the &#8220;winner&#8221;</td></tr>'
    '</table>',
    sub("The Arabic book adds: decide the <b>metric</b> and how you will analyse it <b>before</b> the test; split the users or visits between A and B <b>as randomly as possible</b>; and if you test a bundle of changes, you learn the effect of the bundle, not of each element.",
        "max-width:62ch;margin-top:.8rem;color:var(--soft)"),
    ar("نقطتين: غيّر عنصر واحد بس كل مرة — لو غيّرت كذا حاجة مش هتعرف أنهي اللي أثّر. ومتقررش غير بعد بيانات كفاية. والكتاب العربي: حدّد المقياس وخطة التحليل قبل الاختبار، ووزّع الزوار عشوائيًا قدر الإمكان.")))

A(s("",
    eyebrow("3 &#183; Try it"),
    h2("Run an A/B test"),
    abtest(),
    ar("دوس «20 زائر» كذا مرة: الفايز بيتغيّر. وبعدين جرّب 1,000: B بتكسب تقريبًا كل مرة. عشان كده: متقررش غير بعد بيانات كفاية.")))

A(s("",
    eyebrow("3 &#183; Try"),
    h2("Choose the right one"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">Which is &#8220;Check&#8221; in the PDCA cycle: set the goal of reducing the bounce rate by 10%; change the home page design; measure the bounce rate after the change; consider another improvement? <span class="ans">&#8212; <b>measure the bounce rate after the change</b>.</span></li>'
    '<li class="' + QA + '">Which is NOT a proper way to run an A/B test: prepare two patterns and compare them; change several elements at the same time; decide only after enough data; show each pattern to real users? <span class="ans">&#8212; <b>change several elements at the same time</b>.</span></li>'
    '<li class="' + QA + '">The five design-thinking steps, in order&#8230; <span class="ans">&#8212; <b>Empathize, Define, Ideate, Prototype, Test</b>.</span></li>'
    '</ul>',
    ar("تدرّب: «تحقّق» = قيس بعد التغيير. الغلط في اختبار A/B = تغيّر كذا عنصر مع بعض. وخطوات التفكير التصميمي بالترتيب.")))

A(s("",
    eyebrow("Exam warning"),
    h2("Which one is NOT right?", "max-width:24ch"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">Design thinking is: analysing usage with numbers; finding problems and solutions from the user&#8217;s perspective; experts checking the UI by rules; drawing a layout blueprint? <span class="ans">&#8212; <b>from the user&#8217;s perspective</b>.</span></li>'
    '<li class="' + QA + '">The idea of website improvement: a perfect first site needs no improvement; improving the look is enough; improve gradually by repeating evaluation and improvement; use only A/B testing? <span class="ans">&#8212; <b>improve gradually by repeating</b>.</span></li>'
    '</ul>',
    sub("Other traps: Check is <b>measuring</b>, not changing; design thinking is <b>not</b> one-way; A/B testing is <b>not</b> about changing everything; heuristic evaluation and wireframes are 4-3 and 4-2, not design thinking.",
        "max-width:60ch;margin-top:.8rem;color:var(--soft)"),
    ar("خلّي بالك: التفكير التصميمي من منظور المستخدم. والتحسين بيتعمل تدريجيًا بتكرار التقييم والتحسين، مش مرة واحدة، ومش باختبار A/B لوحده.")))

# ---------------- part 4: loops, and unit 4 ----------------

A(s("",
    eyebrow("Exam-style question &#183; 6 marks"),
    h2("Why loops, not one perfect launch?", "max-width:24ch"),
    '<div class="rise vs">'
    '<div class="pane a"><h3>Explain&#8230;</h3><ul>'
    '<li>why a website team improves in repeated <b>PDCA cycles</b> instead of trying to build a perfect site in one go</li>'
    '<li>refer to: measuring results and acting on them</li>'
    '</ul></div>'
    '<div class="pane b"><h3>A plan for your answer</h3><ul>'
    '<li>the first version is only a guess: you learn from real use</li>'
    '<li>Plan a goal, Do one change</li>'
    '<li>Check: <b>measure</b> the result against the goal</li>'
    '<li>Act: keep what worked, change the rest &#8594; round again</li>'
    '</ul></div>'
    '</div>',
    ar("سؤال على نمط الامتحان: اشرح ليه فريق الموقع بيحسّن في دورات PDCA متكررة بدل ما يحاول يبني موقع مثالي مرة واحدة. راجع: قياس النتائج والتصرف بناءً عليها.")))

A(s("",
    eyebrow("Think as an engineer &#183; investigate &amp; decide"),
    h2("The club&#8217;s event page", "max-width:26ch"),
    sub("Your school club runs a web page for its yearly event, but few students sign up through it. You lead one round of improvement with the PDCA cycle.",
        "max-width:58ch;margin-top:.6rem"),
    '<ul class="rise check" style="margin-top:.8rem">'
    '<li><b>1 &#183; Check first.</b> Measure a starting number, e.g. how many of ten classmates find the Sign up link within five seconds.</li>'
    '<li><b>2 &#183; Plan one change.</b> From the users you watched, name the biggest obstacle for one group (e.g. a student on a small phone screen). Plan one change; write the goal as a number (&#8220;8 of 10 in five seconds&#8221;).</li>'
    '<li><b>3 &#183; Do, Check, Act &#8212; decide.</b> Make it, measure again, decide the next step. Pick one element for an A/B test, and say why only that one. In pairs, agree on the change to try first.</li>'
    '</ul>',
    ar("فكّر كمهندس: صفحة فعالية النادي عليها تسجيل قليل. 1 قيس نقطة بداية. 2 خطّط لتغيير واحد بهدف رقمي. 3 نفّذ وتحقّق وتصرّف، واختار عنصر واحد لاختبار A/B.")))

A(s("",
    eyebrow("In a new context"),
    h2("A Buy button nobody clicks", "max-width:26ch"),
    sub("An online shop finds that its Buy button is rarely clicked.", "max-width:56ch;margin-top:.7rem"),
    '<table class="rise">'
    '<tr><th>Describe&#8230;</th><th>One answer</th></tr>'
    '<tr><td><b>one A/B test</b> (one element)</td><td class="reveal"><span>A: the grey button; B: the same button in a bright colour; visits split at random</span></td></tr>'
    '<tr><td><b>one PDCA loop</b></td><td class="reveal"><span>Plan the goal (clicks up from 2% to 4%), Do the test, Check the clicks, Act: keep the winner, then plan the next change</span></td></tr>'
    '<tr><td><b>the number</b> that says it worked</td><td class="reveal"><span>the click rate on Buy (or the conversion rate)</span></td></tr>'
    '</table>',
    ar("طبّق: متجر أونلاين زرار الشراء فيه بيتضغط قليل. صف اختبار A/B بفرق واحد واضح، ودورة PDCA واحدة، والرقم اللي يقولك إنه نجح.")))

A(s("",
    eyebrow("Reflect &amp; challenge"),
    h2("Your turn to think", "max-width:24ch"),
    '<ul class="rise check" style="margin-top:.8rem">'
    '<li><b>Reflect:</b> think of a website you use often. Which one small change would help most, and how would you measure whether it worked?</li>'
    '<li><b>Challenge:</b> you may run only one A/B test this month on the event page. Choose the single element to test, predict which option will win and why, and say what number would prove you right or wrong.</li>'
    '</ul>',
    ar("فكّر: أنهي تغيير صغير في موقع بتستخدمه هيفرق أكتر، وهتقيس نجاحه إزاي؟ وتحدّي: اختبار A/B واحد بس الشهر ده — اختار العنصر، وتوقّع مين هيكسب، وأنهي رقم يثبت كلامك.")))

A(s("",
    eyebrow("Unit 4 &#183; the whole picture"),
    h2("Choose, design, evaluate, improve"),
    fig(UNIT4),
    sub("Each lesson of Unit 4 is one step of making a website for people: choose the right medium (4-1), design it for the user (4-2), evaluate it with numbers and voices (4-3), and improve it in loops (4-4) &#8212; which sends you back to design.",
        "max-width:62ch;margin-top:.3rem"),
    ar("الوحدة الرابعة في صورة واحدة: نختار الوسيلة (4-1)، ونصمّم للمستخدم (4-2)، ونقيّم بالأرقام والآراء (4-3)، ونحسّن في دورات (4-4) — وده بيرجّعنا للتصميم تاني.")))

A(s("",
    eyebrow("Key takeaway &middot; lesson 4-4"),
    h2("Improve in loops", "max-width:24ch"),
    '<p class="rise sub" style="max-width:60ch;margin-bottom:.6rem"><b>Hands up again:</b> everything at once, or one thing at a time? Now say why, with the words PDCA, Check and A/B.</p>'
    '<div class="rise statement"><em>PDCA</em> (Plan, Do, Check, Act) for continuous improvement, <em>design thinking</em> from the user&#8217;s side, and <em>A/B testing</em> to settle one change with data.</div>',
    ar("افتكر: حسّن في دورات — PDCA للتحسين المستمر، والتفكير التصميمي من جانب المستخدم، واختبار A/B لحسم تغيير واحد بالبيانات.")))

# ---------------- part 5: Qureo 46 ----------------

A(s("dark",
    '<div class="rise part">5</div>',
    h2("On the platform: functions, for of, %"),
    sub("Qureo chapter 46: three tools you know, working together &#8212; a function that answers a question, a loop over a list, and the remainder.", "max-width:56ch"),
    ar("الجزء الخامس على المنصة: الفصل 46 — تلات أدوات انت عارفها بتشتغل مع بعض: دالة بتجاوب سؤال، ولوب على قايمة، وباقي القسمة.")))

A(s("",
    eyebrow("5 &#183; A function that answers"),
    h2("return true or false"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(12px,1.4vw,18px)">' + hl('function isEven(n) {\n  return n % 2 === 0;\n}\n\nconsole.log(isEven(8));\nconsole.log(isEven(7));') + '</div>'
    + '</div><div>'
    '<table><tr><th>Part</th><th>It means</th></tr>'
    '<tr><td><b class="mono">function isEven(n)</b></td><td>a machine called isEven; n is what you give it</td></tr>'
    '<tr><td><b class="mono">n % 2 === 0</b></td><td>true when n shares into 2 with nothing left</td></tr>'
    '<tr><td><b class="mono">return</b></td><td>gives the answer back to whoever called it</td></tr>'
    '</table>'
    '<ul class="check" style="margin-top:.6rem">'
    '<li class="' + QA + '">What does it print? <span class="ans">&#8212; <b>true</b>, then <b>false</b>.</span></li>'
    '</ul></div></div>',
    ar("دالة isEven بتاخد رقم وبترجّع true لو زوجي و false لو فردي. return بترجّع الإجابة للمكان اللي نادى الدالة.")))

A(s("",
    eyebrow("5 &#183; Step by step"),
    h2("The function, inside a loop"),
    tracer(EVEN, ["n", "isEven(n)"],
           [{"ln": 4, "en": "A list of three numbers.", "ar": "قايمة فيها تلات أرقام."},
            {"ln": 5, "set": {"n": "3"}, "en": "The loop takes the first number: n is 3.", "ar": "اللوب بياخد أول رقم: n = 3."},
            {"ln": 6, "en": "The if calls isEven(3).", "ar": "الـ if بتنادي isEven(3)."},
            {"ln": 1, "set": {"isEven(n)": "false"}, "en": "Inside the function: 3 % 2 is 1, and 1 === 0 is false. It returns false.", "ar": "جوه الدالة: 3 % 2 = 1، و 1 === 0 غلط. بترجّع false."},
            {"ln": 9, "out": "3 is odd", "en": "false, so the else runs: 3 is odd.", "ar": "false، فالـ else بتشتغل: 3 is odd."},
            {"ln": 5, "set": {"n": "8"}, "en": "Next: n is 8.", "ar": "اللي بعده: n = 8."},
            {"ln": 1, "set": {"isEven(n)": "true"}, "en": "8 % 2 is 0: it returns true.", "ar": "8 % 2 = 0: بترجّع true."},
            {"ln": 7, "out": "8 is even", "en": "It prints 8 is even.", "ar": "بيطبع 8 is even."},
            {"ln": 5, "set": {"n": "5"}, "en": "Last: n is 5.", "ar": "آخر واحد: n = 5."},
            {"ln": 1, "set": {"isEven(n)": "false"}, "en": "5 % 2 is 1: false.", "ar": "5 % 2 = 1: false."},
            {"ln": 9, "out": "5 is odd", "en": "It prints 5 is odd.", "ar": "بيطبع 5 is odd."},
            {"ln": 11, "en": "No numbers left: the loop ends.", "ar": "الأرقام خلصت: اللوب خلص."}]),
    ar("دوس Next step: كل لفّة، اللوب بينادي الدالة، والدالة بترجّع true أو false، والـ if بتختار.")))

A(s("",
    eyebrow("5 &#183; Try it"),
    h2("A function that adds up a list"),
    jsrun(TOTAL, 10),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Press Run. Then add a price to the list.</li>'
    '<li>Write <span class="codeline">countEven(numbers)</span>: loop with for &#8230; of, and count the numbers where <span class="codeline">n % 2 === 0</span>.</li>'
    '<li>Print <span class="codeline">countEven([2, 7, 10, 13, 4])</span>. Predict first.</li>'
    '</ul>',
    ar("دوس Run: الدالة بتلف على الأسعار وتجمعهم وترجّع المجموع. اكتب دالة countEven بتعدّ الأرقام الزوجية، وجرّبها على [2, 7, 10, 13, 4].")))

A(s("",
    eyebrow("5 &#183; Your turn"),
    h2("Predict, then check"),
    codebox('function lastDigit(n) {\n  return n % 10;\n}\n\nlet years = [2024, 2026, 1999];\nfor (let y of years) {\n  console.log(lastDigit(y));\n}', "font-size:clamp(11px,1.3vw,17px)"),
    '<ul class="rise check" style="margin-top:.4rem">'
    '<li class="' + QA + '">What does it print? <span class="ans">&#8212; <b>4</b>, <b>6</b>, <b>9</b>: n % 10 is the last digit.</span></li>'
    '<li class="' + QA + '">What does <span class="codeline">lastDigit(15) === 5</span> give? <span class="ans">&#8212; <b>true</b>.</span></li>'
    '<li class="' + QA + '">What would print if <span class="codeline">return</span> were deleted? <span class="ans">&#8212; <b>undefined</b> three times: the function gives nothing back.</span></li>'
    '</ul>',
    ar("توقّع الأول، وبعدين دوس وشوف. من غير return الدالة مش بترجّع حاجة، فبيطبع undefined.")))

# ---------------- part 6: Qureo 47 ----------------

A(s("dark",
    '<div class="rise part">6</div>',
    h2("On the platform: switch (2), and the ! sign"),
    sub("Qureo chapter 47: several cases that share one block, and negation &#8212; turning true into false.", "max-width:56ch"),
    ar("الجزء السادس على المنصة: الفصل 47 — كذا case بيشتركوا في نفس الجزء، والنفي: نقلب true لـ false.")))

A(s("",
    eyebrow("6 &#183; switch (2)"),
    h2("Cases that share one block", "max-width:24ch"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(10px,1.15vw,15px)">' + hl(WEEK) + '</div>'
    + '</div><div>'
    '<ul class="check" style="margin-top:.4rem">'
    '<li>Write the cases one under the other, with nothing between them: they all run the <b>same</b> lines.</li>'
    '<li>&#8220;Fri&#8221; has no lines of its own, so it carries on into &#8220;Sat&#8221;&#8217;s lines &#8212; on purpose, this time.</li>'
    '<li class="' + QA + '">What does it print for "Sat"? For "Mon"? For "Holiday"? <span class="ans">&#8212; <b>Weekend: rest</b>; <b>School day</b>; <b>Not a day</b>.</span></li>'
    '</ul></div></div>',
    ar("لو كتبت كذا case تحت بعض من غير سطور بينهم، كلهم بيشغّلوا نفس السطور. Fri مفيش تحتها حاجة، فبتكمّل في سطور Sat — المرة دي عن قصد.")))

A(s("",
    eyebrow("6 &#183; Try it"),
    h2("Weekend or school day?"),
    jsrun(WEEK, 18),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Press Run. Change <span class="codeline">day</span> to "Fri", then "Tue", then "Holiday".</li>'
    '<li>Delete the first <span class="codeline">break;</span> and run "Sat" again. What prints, and why?</li>'
    '</ul>',
    ar("دوس Run وغيّر اليوم. وبعدين امسح أول break وجرّب Sat تاني: هيكمّل في سطور School day.")))

A(s("",
    eyebrow("6 &#183; Negation"),
    h2("The ! sign means &#8220;not&#8221;", "max-width:24ch"),
    '<div class="rise twocol"><div>'
    + '<div class="code" style="font-size:clamp(12px,1.35vw,17px)">' + hl(NOT) + '</div>'
    + '</div><div>'
    '<table><tr><th>Code</th><th>Gives</th></tr>'
    '<tr><td class="mono">!true</td><td class="reveal"><span>false</span></td></tr>'
    '<tr><td class="mono">!false</td><td class="reveal"><span>true</span></td></tr>'
    '<tr><td class="mono">!(5 &gt; 3)</td><td class="reveal"><span>false: 5 &gt; 3 is true</span></td></tr>'
    '<tr><td class="mono">!isEven(7)</td><td class="reveal"><span>true: 7 is not even</span></td></tr>'
    '</table>'
    '<ul class="check" style="margin-top:.6rem">'
    '<li class="' + QA + '">What does the code print? <span class="ans">&#8212; <b>Please log in</b>, <b>false</b>, <b>false</b>.</span></li>'
    '</ul></div></div>',
    ar("علامة ! معناها «مش»: بتقلب true لـ false و false لـ true. <span class='mono' dir='ltr'>if (!loggedIn)</span> يعني «لو مش داخل».")))

A(s("",
    eyebrow("6 &#183; Your turn"),
    h2("Predict, then check"),
    '<table class="rise">'
    '<tr><th>Code</th><th>Gives</th></tr>'
    '<tr><td class="mono">!(3 === 3)</td><td class="reveal"><span>false</span></td></tr>'
    '<tr><td class="mono">!(10 &lt; 2)</td><td class="reveal"><span>true</span></td></tr>'
    '<tr><td class="mono">!isEven(4)</td><td class="reveal"><span>false</span></td></tr>'
    '<tr><td class="mono">7 !== 7</td><td class="reveal"><span>false: the same as !(7 === 7)</span></td></tr>'
    '<tr><td>switch with <span class="mono">case "Fri": case "Sat":</span> and day "Fri"</td><td class="reveal"><span>the Fri/Sat block runs</span></td></tr>'
    '</table>',
    ar("توقّع الأول: true ولا false؟ وبعدين دوس. <span class='mono' dir='ltr'>!==</span> معناها نفس «مش ===».")))

# ---------------- part 7: Qureo 48 ----------------

A(s("dark",
    '<div class="rise part">7</div>',
    h2("Comprehension check: chapters 46 and 47"),
    sub("Qureo chapter 48 reviews them together: a function with a switch inside, a loop, and !.", "max-width:56ch"),
    ar("الجزء السابع: الفصل 48 — مراجعة الفصلين 46 و 47 مع بعض: دالة جواها switch، ولوب، و !.")))

A(s("",
    eyebrow("7 &#183; Mini project"),
    h2("School day, or rest?"),
    jsrun(REVIEW, 18),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li>Run it. Why is there no <span class="codeline">break</span> after <span class="codeline">return true;</span>?</li>'
    '<li>Add "Mon" and "Fri" to the list. Predict first.</li>'
    '<li>Rewrite the if without <span class="codeline">!</span>: swap the two blocks.</li>'
    '</ul>',
    ar("مشروع صغير: دالة isWeekend جواها switch بترجّع true أو false، ولوب على الأيام، و ! بتقلب النتيجة. مفيش break بعد return لأن return بتخرج من الدالة على طول.")))

A(s("",
    eyebrow("7 &#183; Review &#183; your turn"),
    h2("Functions, switch and !, quick-fire"),
    '<ul class="rise check" style="margin-top:.6rem">'
    '<li class="' + QA + '">The word that gives a function&#8217;s answer back&#8230; <span class="ans">&#8212; <b>return</b>.</span></li>'
    '<li class="' + QA + '"><span class="codeline">isEven(9)</span> gives&#8230; <span class="ans">&#8212; <b>false</b>.</span></li>'
    '<li class="' + QA + '"><span class="codeline">!isEven(9)</span> gives&#8230; <span class="ans">&#8212; <b>true</b>.</span></li>'
    '<li class="' + QA + '">Two cases written one under the other, with nothing between&#8230; <span class="ans">&#8212; they run the <b>same</b> block.</span></li>'
    '<li class="' + QA + '">In the mini project, &#8220;Sun&#8221; prints&#8230; <span class="ans">&#8212; <b>Sun: school</b>.</span></li>'
    '<li class="' + QA + '">Why no break after return? <span class="ans">&#8212; return already <b>leaves</b> the function.</span></li>'
    '</ul>',
    ar("مراجعة سريعة: فكّر في كل سطر الأول، وبعدين دوس عليه.")))

A(s("dark",
    eyebrow("Remember these"),
    h2("What we learned"),
    '<ul class="rise check">'
    '<li><b>PDCA</b>: Plan (goal, plan), Do (change), Check (measure against the goal), Act (keep it or change the plan) &#8212; repeated.</li>'
    '<li><b>Design thinking</b>: Empathize, Define, Ideate, Prototype, Test &#8212; from the user&#8217;s side, back and forth.</li>'
    '<li><b>A/B testing</b>: two versions to real users; change <b>one</b> element; decide after <b>enough data</b>.</li>'
    '<li>Unit 4: choose the medium, design for the user, evaluate, <b>improve in loops</b>.</li>'
    '<li>A function can <b>return</b> true or false; cases can share a block; <b>!</b> means not.</li>'
    '</ul>',
    ar("PDCA بتتكرر • التفكير التصميمي خمس خطوات من جانب المستخدم • اختبار A/B: عنصر واحد وبيانات كفاية • الدالة بترجّع إجابة • case كذا واحدة لنفس الجزء • ! يعني مش.")))

# QR -- must stay last
A(s("dark",
    eyebrow("Before you go"),
    h2("Exam &#8212; Lecture 15"),
    '<div class="rise qrwrap qrgate" id="qrgate" role="button" tabindex="0" '
    'aria-label="Reveal the exam code">'
    '<div class="qrhide"><b>Exam code hidden</b>'
    '<span>The code appears when your teacher reveals it &#8212; press <kbd>E</kbd></span>'
    '<span class="ar">الكود بيظهر لما المدرّس يعرضه &#8212; اضغط E</span></div>'
    '<img id="qr" alt="QR code linking to the Lecture 15 quiz" width="250" height="250">'
    '<div class="txt"><p class="sub">It covers lesson 4-4 and Qureo chapters 46 to 48. '
    'At the end it shows you, section by section, which parts to read again.</p>'
    '<p class="sub mono" style="margin-top:.7rem;font-size:clamp(12px,1.3vw,17px)">'
    '<a id="quizLink" href="../quiz/"></a></p></div>'
    '</div>',
    ar("امتحان على الدرس 4-4 والفصول من 46 لـ 48 على المنصة. في الآخر هيوضحلك انت ضعيف في أنهي جزء بالظبط.")))
