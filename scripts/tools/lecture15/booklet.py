# ------------------------------------------------------------------ booklet
def booklet(head, tail):
    """The booklet follows the deck slide by slide, in the same order, so what
    a student revises from is what they were taught from. The slide numbers
    in the comments are the deck's; keep them in step when either changes.
    The demos print as tables and as the code students ran. The title and
    the exam QR have no page."""
    PDCA, DTHINK, ABRB, UNIT4 = slide_svg("PDCA"), slide_svg("DTHINK"), slide_svg("ABRB"), slide_svg("UNIT4")

    def code(t):
        return '<div class="code">' + esc(t) + '</div>'

    p = []
    # slides 2-7: recap, unit 4, the hook, the guiding question, the map, explore
    p.append(page(
        masthead('Student Booklet')
        + '<h2>Before we start &middot; lesson 4-3 and Qureo 43-45</h2>'
        '<table><tr><th style="width:30%">Word</th><th>Meaning</th></tr>'
        '<tr><td class="k">Qualitative / quantitative</td><td>why, from users&#8217; voices / how much, from numbers</td></tr>'
        '<tr><td class="k">PV, bounce rate, CVR</td><td>views / visits that left after page 1 / visits that reached the goal</td></tr>'
        '<tr><td class="k">Heuristic evaluation</td><td>experts check the UI by rules of thumb</td></tr>'
        '<tr><td class="k">margin, .class, &lt;nav&gt;</td><td>space outside / many elements / the menu</td></tr></table>'
        '<p><b>Unit 4 &middot; Web and Media Design.</b> 4-1 media, 4-2 design for the user, 4-3 evaluation (done) &middot; '
        '<b>4-4 The iterative improvement process for websites (today)</b> &mdash; the last lesson of the unit.</p>'
        '<h2>The first version is only a guess</h2>'
        '<p>A website is never truly finished. The first version is only a best guess, and a team learns what truly works only '
        'after real people use it. That is why good teams improve in loops: they plan a change, make it, measure the result, '
        'and act on what they learn &mdash; the PDCA cycle. They also design from the user&#8217;s side (design thinking) and test '
        'real choices with data (A/B testing). Small, repeated improvements are better than waiting for one perfect launch.</p>'
        '<div class="summary"><p><b>Today&#8217;s question.</b> Why is improving a website a repeated loop rather than a one-time '
        'job, and how do teams decide what to change?</p>'
        '<p class="ar">ليه تحسين الموقع عملية متكررة مش مهمة بتتعمل مرة واحدة، وإزاي الفرق بتقرر تغيّر إيه؟</p></div>'))
    # slides 8-9 and 12: the PDCA cycle, the book's table, pause and think
    p.append(page(
        '<h2>Part 1 &middot; The PDCA cycle</h2>'
        + dg(PDCA)
        + term('PDCA cycle', 'A method that continuously advances improvement by repeating four steps &mdash; Plan, Do, Check, '
               'Act. Used widely, in business improvement and quality management, not just websites.',
               'طريقة بتدفع التحسين باستمرار بتكرار أربع خطوات: خطّط، نفّذ، تحقّق، تصرّف.')
        + '<table><tr><th style="width:11%">Step</th><th style="width:36%">Description</th><th>Example in website improvement</th></tr>'
        '<tr><td class="k">Plan</td><td>Set goals and create a plan for improvement</td><td>Set the goal &#8220;reduce the bounce rate by 10%&#8221; and plan a redesign of the home page</td></tr>'
        '<tr><td class="k">Do</td><td>Execute according to the plan</td><td>Change the design of the home page</td></tr>'
        '<tr><td class="k">Check</td><td>Measure results and evaluate how far the goal was reached</td><td>Measure the bounce rate after the change: was the 10% reduction reached?</td></tr>'
        '<tr><td class="k">Act</td><td>Based on the evaluation, consider the next measures</td><td>If the effect is enough, continue; if not, try the headings or image placement next</td></tr></table>'
        '<p>The important point: not to aim for completion in one round, but to improve gradually through repetition. The '
        'Arabic book: Check compares the result with the starting point and the goal; Act keeps or widens what worked, or '
        'changes the plan; a change may be small or large, depending on the goal and the evidence.</p>'
        '<div class="summary hw"><p><b>Pause &amp; think.</b> Which step tells you whether your change worked? Check &mdash; you '
        'measure the result. Why change one thing at a time? So that at Check you know which change made the difference.</p></div>'))
    # slides 10-11: run the PDCA loop, which PDCA step
    p.append(page(
        '<h2>Run the PDCA loop &middot; the club&#8217;s event page</h2>'
        '<p>12 sign-ups in every 100 visits; goal: 20. One change per round.</p>'
        '<table><tr><th style="width:12%">Round</th><th>Plan: one change</th><th style="width:14%">Check</th><th style="width:28%">Act</th></tr>'
        '<tr><td>1</td><td>A big moving photo banner</td><td>10</td><td>undo it: it made things worse</td></tr>'
        '<tr><td>2</td><td>A shorter form: 3 boxes, not 8</td><td>18</td><td>keep it; not at 20 yet</td></tr>'
        '<tr><td>3</td><td>A big Sign up button at the top</td><td>22</td><td>keep it: goal reached &mdash; set a new goal</td></tr></table>'
        '<h2>Which PDCA step?</h2>'
        '<table><tr><th>Action</th><th style="width:16%">Step</th></tr>'
        '<tr><td>Set the goal &#8220;reduce the bounce rate by 10%&#8221; and plan a new home page</td><td>Plan</td></tr>'
        '<tr><td>Change the design of the home page, as planned</td><td>Do</td></tr>'
        '<tr><td>Measure the bounce rate after the change and compare it with the goal</td><td>Check</td></tr>'
        '<tr><td>It worked only a little, so plan to move the headings and pictures next</td><td>Act</td></tr>'
        '<tr><td>Count how many of ten classmates find Sign up in five seconds, after the change</td><td>Check</td></tr>'
        '<tr><td>The new button raised sign-ups from 40% to 50%: keep it on every page</td><td>Act</td></tr>'
        '<tr><td>Decide the goal &#8220;8 of 10 students find Sign up in five seconds&#8221;</td><td>Plan</td></tr>'
        '<tr><td>Upload the new, shorter form to the site</td><td>Do</td></tr></table>'))
    # slides 13-16: design thinking, the five steps, which step, worked example
    p.append(page(
        '<h2>Part 2 &middot; Design thinking</h2>'
        + dg(DTHINK)
        + term('design thinking', 'A way of thinking that leads to discovering problems and generating solutions from the '
               'perspective of the user, in five steps. Based on the test, you may go back to Empathize or Define.',
               'طريقة مرنة لفهم المشكلة من منظور المستخدم وتجربة حلول؛ وممكن نرجع بين الخطوات.')
        + '<table><tr><th style="width:18%">Step</th><th style="width:44%">Description</th><th>The club&#8217;s page</th></tr>'
        '<tr><td class="k">1 Empathize</td><td>Put yourself in the user&#8217;s position; understand their challenges and needs (observation, questions, research)</td><td>watch five students try to sign up on their phones</td></tr>'
        '<tr><td class="k">2 Define</td><td>From what you learned, clarify the problem to be solved</td><td>&#8220;students on phones cannot find Sign up&#8221;</td></tr>'
        '<tr><td class="k">3 Ideate</td><td>Generate many ideas to solve the problem</td><td>twenty ideas in ten minutes</td></tr>'
        '<tr><td class="k">4 Prototype</td><td>Quickly create a prototype from the ideas</td><td>a paper sketch with a big button at the top</td></tr>'
        '<tr><td class="k">5 Test</td><td>Have users try it; collect their feedback</td><td>five students try the sketch</td></tr></table>'
        '<table><tr><th>Worked example &middot; statement</th><th style="width:30%">Answer</th></tr>'
        '<tr><td>The PDCA cycle repeats Plan &rarr; Do &rarr; Check &rarr; Act.</td><td>True</td></tr>'
        '<tr><td>Design thinking solves problems from the developer&#8217;s perspective.</td><td><b>False</b> &mdash; the user&#8217;s</td></tr>'
        '<tr><td>In A/B testing, change only one element at a time.</td><td>True</td></tr>'
        '<tr><td>The PDCA cycle is complete after one execution.</td><td><b>False</b> &mdash; it is repeated</td></tr></table>'))
    # slides 17-21: A/B testing, two key points, run an A/B test, try, exam warning
    p.append(page(
        '<h2>Part 3 &middot; A/B testing</h2>'
        + dg(ABRB)
        + term('A/B testing', 'Two patterns, A and B, are prepared, each is shown to real users, and the data decides which is '
               'more effective. e.g., a red Buy button (A) against a blue one (B).',
               'مقارنة نسختين A و B بمقياس محدد من الأول، والزوار بيتوزّعوا عشوائيًا قدر الإمكان.')
        + '<table><tr><th style="width:42%">Key point</th><th>Why</th></tr>'
        '<tr><td class="k">Change only one element at a time</td><td>if several change, you cannot tell which change produced the effect</td></tr>'
        '<tr><td class="k">Decide only after enough data</td><td>with a few visitors, chance can pick the &#8220;winner&#8221;</td></tr></table>'
        '<p>The Arabic book adds: decide the metric and the analysis plan before the test; split users or visits between A and '
        'B as randomly as possible; a bundle of changes measures the bundle, not each element.</p>'
        '<table><tr><th>Run an A/B test (true rates: A 10%, B 13%)</th><th style="width:30%">What you see</th></tr>'
        '<tr><td>20 visitors each, several runs</td><td>the winner changes from run to run</td></tr>'
        '<tr><td>1,000 visitors each</td><td>B wins almost every time</td></tr></table>'
        '<table><tr><th>Looks right, but is wrong</th><th style="width:40%">Why</th></tr>'
        '<tr><td>Change several elements at once in an A/B test.</td><td>You cannot tell which one worked.</td></tr>'
        '<tr><td>A perfect first website needs no improvement.</td><td>Improve gradually by repeating.</td></tr>'
        '<tr><td>All improvements should be done with A/B testing alone.</td><td>PDCA and design thinking matter too.</td></tr></table>'))
    # slides 22-25: exam-style, engineer, new context, reflect
    p.append(page(
        '<div class="summary"><p><b>Exam-style question &middot; 6 marks.</b> Explain why a website team improves in repeated PDCA '
        'cycles instead of trying to build a perfect site in one go. Refer to: measuring results and acting on them.</p>'
        '<p class="ar">خطة الإجابة: أول نسخة تخمين؛ خطّط هدف، نفّذ تغيير، قيس النتيجة بالهدف، تصرّف: ثبّت اللي نجح أو غيّر الخطة، وكرّر.</p></div>'
        '<h2>Think as an engineer &middot; the club&#8217;s event page</h2>'
        '<div class="summary hw"><p>1 &middot; Check first: measure a starting number (how many of ten classmates find Sign up in '
        'five seconds). 2 &middot; Plan one change for one group (e.g. small phones), with a goal as a number (&#8220;8 of 10&#8221;). '
        '3 &middot; Do, Check, Act &mdash; and choose one element for an A/B test, saying why only that one.</p>'
        '<p class="ar">تلميح: ابدأ من رقمك المقاس، واختار عائق واحد، وخطّط لإصلاح واحد، وكرّر — متغيّرش كل حاجة مرة واحدة.</p></div>'
        '<h2>In a new context &middot; a Buy button nobody clicks</h2>'
        '<table><tr><th style="width:28%">Describe&#8230;</th><th>One answer</th></tr>'
        '<tr><td class="k">one A/B test</td><td>A: the grey button; B: the same button in a bright colour; visits split at random</td></tr>'
        '<tr><td class="k">one PDCA loop</td><td>Plan the goal (clicks from 2% to 4%), Do the test, Check the clicks, Act: keep the winner, plan the next change</td></tr>'
        '<tr><td class="k">the number</td><td>the click rate on Buy (or the conversion rate)</td></tr></table>'
        '<h2>Reflect &amp; challenge</h2>'
        '<div class="summary hw"><p>Which one small change would help most on a website you use, and how would you measure it? '
        'With only one A/B test this month on the event page: which element, which option will win and why, and what number '
        'would prove you right or wrong?</p></div>'))
    # slides 26-27: unit 4, key takeaway
    p.append(page(
        '<h2>Unit 4 &middot; the whole picture</h2>'
        + dg(UNIT4)
        + '<p>Each lesson of Unit 4 is one step of making a website for people: choose the right medium (4-1), design it for the '
        'user (4-2), evaluate it with numbers and voices (4-3), and improve it in loops (4-4) &mdash; which sends you back to design.</p>'
        '<table><tr><th style="width:12%">Lesson</th><th>Remember</th></tr>'
        '<tr><td class="k">4-1</td><td>No medium is best for everything: match the medium to the purpose and audience, and combine media.</td></tr>'
        '<tr><td class="k">4-2</td><td>Persona (who) &rarr; wireframe (where) &rarr; CRAP (make it clear) &rarr; UCD (decide for the user).</td></tr>'
        '<tr><td class="k">4-3</td><td>Quantitative (PV, bounce rate, CVR) shows how much; qualitative shows why. Combine both.</td></tr>'
        '<tr><td class="k">4-4</td><td>Improve in loops: PDCA, design thinking from the user&#8217;s side, A/B testing for one change.</td></tr></table>'
        '<h2>Key takeaway &middot; lesson 4-4</h2><div class="summary">'
        '<p>Improve in loops: PDCA (Plan, Do, Check, Act) for continuous improvement, design thinking (Empathize, Define, Ideate, '
        'Prototype, Test) from the user&#8217;s side, and A/B testing to settle one change with data.</p>'
        '<p class="ar">حسّن في دورات: PDCA، والتفكير التصميمي من جانب المستخدم، واختبار A/B لحسم تغيير واحد بالبيانات.</p></div>'))
    # slides 28-32: Qureo 46
    p.append(page(
        '<h2>Part 5 &middot; On the platform: functions, for of, % (Qureo chapter 46)</h2>'
        '<div class="fcrow"><div>'
        + code('function isEven(n) {\n  return n % 2 === 0;\n}\n\nlet numbers = [3, 8, 5];\nfor (let n of numbers) {\n  if (isEven(n)) {\n    console.log(n + " is even");\n  } else {\n    console.log(n + " is odd");\n  }\n}')
        + '</div><div><table><tr><th>n</th><th>isEven(n)</th><th>Prints</th></tr>'
        '<tr><td>3</td><td>false</td><td>3 is odd</td></tr><tr><td>8</td><td>true</td><td>8 is even</td></tr>'
        '<tr><td>5</td><td>false</td><td>5 is odd</td></tr></table>'
        '<p><b>return</b> gives the function&#8217;s answer back to the place that called it.</p></div></div>'
        '<div class="fcrow"><div>'
        + code('function total(prices) {\n  let sum = 0;\n  for (let p of prices) {\n    sum = sum + p;\n  }\n  return sum;\n}\n\nconsole.log(total([10, 25, 5]));')
        + '<p>Prints <b>40</b>.</p></div><div>'
        + code('function lastDigit(n) {\n  return n % 10;\n}\n\nlet years = [2024, 2026, 1999];\nfor (let y of years) {\n  console.log(lastDigit(y));\n}')
        + '<p>Prints <b>4</b>, <b>6</b>, <b>9</b>. Without return: undefined, three times.</p></div></div>'))
    # slides 33-37: Qureo 47
    p.append(page(
        '<h2>Part 6 &middot; On the platform: switch (2), and the ! sign (Qureo chapter 47)</h2>'
        '<div class="fcrow"><div>'
        + code('let day = "Sat";\n\nswitch (day) {\n  case "Fri":\n  case "Sat":\n    console.log("Weekend: rest");\n    break;\n  case "Sun":\n  case "Mon":\n  case "Tue":\n  case "Wed":\n  case "Thu":\n    console.log("School day");\n    break;\n  default:\n    console.log("Not a day");\n}')
        + '</div><div><p>Cases written one under the other, with nothing between them, run the <b>same</b> block. &#8220;Fri&#8221; '
        'has no lines of its own, so it carries on into &#8220;Sat&#8221;&#8217;s lines &mdash; on purpose.</p>'
        '<table><tr><th>day</th><th>Prints</th></tr><tr><td>"Sat", "Fri"</td><td>Weekend: rest</td></tr>'
        '<tr><td>"Mon"</td><td>School day</td></tr><tr><td>"Holiday"</td><td>Not a day</td></tr></table></div></div>'
        '<div class="fcrow"><div>'
        + code('let loggedIn = false;\n\nif (!loggedIn) {\n  console.log("Please log in");\n}\n\nconsole.log(!true);\nconsole.log(!(5 > 3));')
        + '<p>Prints <b>Please log in</b>, <b>false</b>, <b>false</b>.</p></div><div>'
        '<table><tr><th>Code</th><th>Gives</th></tr>'
        '<tr><td class="k">!true</td><td>false</td></tr><tr><td class="k">!false</td><td>true</td></tr>'
        '<tr><td class="k">!(3 === 3)</td><td>false</td></tr><tr><td class="k">!(10 &lt; 2)</td><td>true</td></tr>'
        '<tr><td class="k">!isEven(4)</td><td>false</td></tr><tr><td class="k">7 !== 7</td><td>false</td></tr></table></div></div>'))
    # slides 38-41: Qureo 48, quick-fire, what we learned
    p.append(page(
        '<h2>Part 7 &middot; Review of chapters 46-47 (Qureo chapter 48)</h2>'
        '<div class="fcrow"><div>'
        + code('function isWeekend(day) {\n  switch (day) {\n    case "Fri":\n    case "Sat":\n      return true;\n    default:\n      return false;\n  }\n}\n\nlet days = ["Thu", "Fri", "Sat", "Sun"];\nfor (let d of days) {\n  if (!isWeekend(d)) {\n    console.log(d + ": school");\n  } else {\n    console.log(d + ": rest");\n  }\n}')
        + '</div><div><p>Prints <b>Thu: school</b>, <b>Fri: rest</b>, <b>Sat: rest</b>, <b>Sun: school</b>. No break after '
        'return: return already leaves the function.</p>'
        '<table><tr><th>Quick-fire</th><th style="width:34%">Answer</th></tr>'
        '<tr><td>Gives a function&#8217;s answer back</td><td>return</td></tr>'
        '<tr><td>isEven(9) / !isEven(9)</td><td>false / true</td></tr>'
        '<tr><td>Two cases, one under the other</td><td>the same block</td></tr></table></div></div>'
        '<h2>What we learned</h2><div class="summary">'
        '<p>PDCA: Plan (goal, plan), Do (change), Check (measure against the goal), Act (keep it or change the plan) &mdash; '
        'repeated. Design thinking: Empathize, Define, Ideate, Prototype, Test &mdash; from the user&#8217;s side, back and forth. '
        'A/B testing: two versions to real users; change one element; decide after enough data.</p>'
        '<p>A function can return true or false; switch cases can share a block; ! means not.</p></div>'))
    p.append(page('<h2>Class work</h2><p class="ar">شغل الحصة — نحل دول سوا.</p>'
                  + exercise(1, 1) + exercise(2, 2)))
    p.append(page('<h2>Class work</h2><p class="ar">كمّل مع زميلك.</p>'
                  + exercise(3, 3)))
    p.append(page('<h2>Class work &middot; on the platform</h2><p class="ar">اقرا الكود وجاوب.</p>'
                  + exercise(4, 4)))
    p.append(page('<h2>Class work &middot; on the platform</h2><p class="ar">اقرا الكود وجاوب.</p>'
                  + exercise(5, 5)))
    p.append(page('<h2>Class work &middot; on the platform</h2><p class="ar">اقرا الكود وجاوب.</p>'
                  + exercise(6, 6)))
    return head + ''.join(p) + lastpage('booklet') + tail
