# -*- coding: utf-8 -*-
import io, json
E = []
def X(**k): E.append(k)
def m(q, en, ar): return {"q": q, "a": en, "ar": ar}

T4 = "A: TV, B: Website, C: SNS, D: Email"
LIGHT = ('let light = "green";\n\nswitch (light) {\n  case "red":\n    console.log("Stop");\n    break;\n'
         '  case "yellow":\n    console.log("Get ready");\n    break;\n  case "green":\n    console.log("Go");\n'
         '    break;\n  default:\n    console.log("Broken light!");\n}')
ROTA = ('let day = 7;\nlet turn = day % 3;\n\nswitch (turn) {\n  case 0:\n    console.log("Omar");\n    break;\n'
        '  case 1:\n    console.log("Mona");\n    break;\n  case 2:\n    console.log("Ali");\n    break;\n}')
MENU = ('let choice = 1;\n\nswitch (choice) {\n  case 1:\n    console.log("Koshary");\n  case 2:\n'
        '    console.log("Falafel");\n    break;\n  default:\n    console.log("Not on the menu");\n}')
TIMES = ('let numbers = [3, 6, 8, 9, 10];\n\nfor (let n of numbers) {\n  switch (n % 3) {\n    case 0:\n'
         '      console.log(n + ": in the 3 times table");\n      break;\n    default:\n      console.log(n + ": not in it");\n  }\n}')

# ---------------- class work ----------------
X(n=1, type="truefalse", prompt="Write ✓ if the statement is true, ✗ if it is false.",
  promptAr="حط ✓ لو الجملة صح، و ✗ لو غلط.",
  statements=["A website can present diverse information such as text, images, and video in combination.",
              "TV is a medium that allows two-way interaction with users.",
              "SNS is a medium highly effective at spreading information rapidly.",
              "A website normally can be viewed even without an Internet connection."],
  src="p.77 — Worked Example (1) A-D")
X(n=2, type="match", prompt="Match each purpose with the most suitable medium.",
  promptAr="اربط كل غرض بالوسيلة الأنسب.",
  left=["Make detailed information viewable at any time", "Have users spread information by word of mouth",
        "Inform many people at once with video"],
  right=["TV", "Website", "SNS"],
  src="p.77 — Worked Example (2)")
X(n=3, type="category", prompt="Write the most suitable medium for each situation — " + T4 + ".",
  promptAr="اكتب الوسيلة الأنسب لكل موقف.",
  items=["Make the detailed specifications and usage of a new product available at any time.",
         "Have users spread information about a new product by word of mouth.",
         "Deliver video of a new product to many people at once.",
         "Send campaign information directly to existing customers."],
  src="p.78 — Try 2(2)")
X(n=4, type="short", prompt="Read the code, then answer.", promptAr="اقرا الكود وبعدين جاوب.",
  code=LIGHT,
  questions=[{"q": "What does the code print?", "lines": 1},
             {"q": "What would it print if light were \"blue\"? Why?", "lines": 1},
             {"q": "Which word makes the program leave the switch?", "lines": 1},
             {"q": "If the break under console.log(\"Stop\") were deleted and light were \"red\", what would it print?", "lines": 2}],
  src="Qureo chapter 37 — Switch Statements")
X(n=5, type="short", prompt="Work out the remainder.", promptAr="احسب باقي القسمة.",
  code="console.log(17 % 5);\nconsole.log(12 % 4);\nconsole.log(9 % 2);\nconsole.log(2 % 7);",
  questions=[{"q": "What does each line of the code print?", "lines": 1},
             {"q": "26 sweets are shared between 6 children. How many does each get, how many are left over, and which % gives the left over?", "lines": 2},
             {"q": "Write the condition that is true when the number n is even.", "lines": 1}],
  src="Qureo chapter 38 — Modulo")
X(n=6, type="short", prompt="Read the code, then answer.", promptAr="اقرا الكود وبعدين جاوب.",
  code=ROTA,
  questions=[{"q": "What is the value of turn when day is 7? What does the code print?", "lines": 1},
             {"q": "Whose turn is it on day 9? On day 11?", "lines": 1},
             {"q": "Why does the same name come back every 3 days?", "lines": 2}],
  src="Qureo chapter 39 — review of chapters 37-38")

# ---------------- homework ----------------
X(n=7, type="short", prompt="Answer the following questions.", promptAr="جاوب على الأسئلة دي.",
  questions=[{"q": "Name two strengths of websites.", "lines": 2},
             {"q": "Name two constraints of websites.", "lines": 2}],
  src="p.78 — Try 1")
X(n=8, type="fill", prompt="Fill in ( a ) to ( c ).", promptAr="املا الفراغات من ( أ ) لـ ( جـ ).",
  passage="Each medium for conveying information has different characteristics. A website has the strengths of being able to present diverse information such as text, images, and video, and being updatable at any time. On the other hand, it has the constraints that it cannot be viewed without an ( a ) connection, and that information does not reach users unless they actively ( b ) it. In actual information dissemination, ( c ) media are often combined, such as directing viewers from a TV commercial to a website.",
  src="p.80 — Exercise 2")
X(n=9, type="short", prompt="Choose the correct option.", promptAr="اختار الإجابة الصح.",
  questions=[{"q": "Choose the one that is NOT an appropriate characteristic of websites. A: Information can be updated at any time. B: Information automatically reaches users without them actively accessing it. C: Text, images, and video can be combined and presented. D: Two-way interaction is possible through forms and comments.", "lines": 1},
             {"q": "Choose the one that most appropriately describes the characteristics of media. A: Radio is a medium that conveys information through video and audio. B: Newspapers are media highly effective at spreading information rapidly. C: SNS is a medium that allows users to post and share information. D: TV is a medium that allows two-way interaction with users.", "lines": 1},
             {"q": "Choose the one that most appropriately describes the choice of media. A: Information dissemination should always use only one medium. B: Regardless of purpose or target audience, a website is sufficient. C: It is important to choose the most suitable medium according to the purpose and target audience. D: With SNS, TV and websites are not needed.", "lines": 1}],
  src="p.78 Try 2(1); p.80 Exercise 3(1)-(2)")
X(n=10, type="short", prompt="Choose the correct option.", promptAr="اختار الإجابة الصح.",
  questions=[{"q": "Which medium carries sound only, is usually one-way, and can be listened to while on the move? A: TV B: Radio C: Newspaper D: Website", "lines": 1},
             {"q": "Which is one of the constraints of websites? A: Their information cannot be updated at any time B: They cannot offer two-way interaction C: Most of their functions need a network connection D: They can show text only, with no multimedia", "lines": 1},
             {"q": "What does \"two-way\" communication mean in digital media? A: From sender to receiver only, with no reply B: Users can respond and share, through forms and comments C: Reading printed content with no Internet D: Listening to a broadcast while doing other tasks", "lines": 1},
             {"q": "Which medium remains physically, as a printed medium, and can be read without the Internet? A: TV B: SNS C: Newspaper D: Website", "lines": 1}],
  src="Ministry assessments, periods 1-2 — MCQ")
X(n=11, type="short", prompt="Choose the correct option.", promptAr="اختار الإجابة الصح.",
  questions=[{"q": "What makes SNS different from traditional media such as TV and radio? A: It is limited to one way, from sender to receiver B: It spreads information quickly and lets users post, share and interact C: It is printed and needs no electricity D: It carries sound only", "lines": 1},
             {"q": "When choosing a medium, the choice mainly depends on: A: The purpose, the target audience and the resources available B: Always preferring paper media C: Avoiding the Internet completely D: One medium for every kind of audience", "lines": 1},
             {"q": "The most suitable medium for a large amount of detailed information, organised in pages and sections: A: Radio B: Printed newspaper C: Website D: Direct text messages", "lines": 1},
             {"q": "Which statement expresses the main idea of choosing media? A: One medium is ideal for every purpose B: No single medium is best for everything; choose by purpose and audience and combine media C: Always use TV alone to avoid Internet costs D: SNS can replace every other medium", "lines": 1}],
  src="Ministry assessments, period 2 and forms A-B — MCQ")
X(n=12, type="short", prompt="Answer the following questions.", promptAr="جاوب على الأسئلة دي.",
  questions=[{"q": "Compare TV and radio: the information each conveys, and the way each communicates.", "lines": 3},
             {"q": "How is a newspaper different from a website in the media it can carry, its connection, and updating?", "lines": 3}],
  src="Ministry assessments, periods 1-2 — performance tasks")
X(n=13, type="short", prompt="Answer the following questions.", promptAr="جاوب على الأسئلة دي.",
  questions=[{"q": "Name a medium suitable for spreading information widely and quickly, and give the reason for choosing it.", "lines": 2},
             {"q": "Explain the meaning of \"one-way\" and \"two-way\" communication, with an example of each.", "lines": 3}],
  src="Ministry assessments, period 2 — performance tasks; form C — essay 4")
X(n=14, type="extended", prompt="Explain why an organization might use a website, TV, and SNS together rather than only one, to promote a new service. Refer to: reach, depth, and spreading by word of mouth.",
  promptAr="اشرح ليه مؤسسة ممكن تستخدم موقع وتلفزيون وسوشيال مع بعض بدل وسيلة واحدة، عشان تروّج لخدمة جديدة. راجع: الانتشار، والعمق، والتناقل الشفهي.",
  marks=6, lines=8, src="p.78 — Exam-style question [6]")
X(n=15, type="extended", prompt="Explain the five strengths of websites, and name one constraint that a newspaper does not have.",
  promptAr="اشرح نقاط القوة الخمسة للمواقع، واذكر قيد واحد مش موجود في الجرنال.",
  marks=4, lines=6, src="Ministry assessments, form A — essay 2; p.76-77 Point 2")
X(n=16, type="extended", prompt="A service organization wants to use a website as its main channel, but many of the families it serves have no home Internet. Name two constraints of this plan, and suggest other media that could reach those families.",
  promptAr="مؤسسة خدمية عايزة تستخدم موقع كقناة رئيسية، بس عائلات كتير معندهاش إنترنت في البيت. اذكر قيدين للخطة دي، واقترح وسائل تانية توصل للعائلات دي.",
  marks=4, lines=6, src="Ministry assessments, period 2 — home tasks; form B — essay 4")
X(n=17, type="extended", prompt="Think as an engineer. A public library wants to tell people about a new free reading program. Say where people in your survey notice local announcements, note one benefit and one drawback of a website as the main channel for a family with no home Internet, a student, and the librarian, then recommend a media plan (which media, in what roles) with two reasons.",
  promptAr="فكّر كمهندس: مكتبة عامة عايزة تعلن عن برنامج قراءة مجاني. قول الناس بتلاحظ الإعلانات فين، ولكل جمهور فايدة وعيب للموقع كقناة رئيسية، واقترح خطة إعلامية بسببين.",
  marks=4, lines=8, src="p.78-79 — Think as an Engineer")
X(n=18, type="extended", prompt="A hospital wants to inform patients about new opening hours and let them ask questions. Name one medium for reaching many people quickly and one that allows two-way interaction, and say why each one fits.",
  promptAr="مستشفى عايز يبلّغ المرضى بالمواعيد الجديدة ويخليهم يسألوا. اذكر وسيلة توصل لناس كتير بسرعة، ووسيلة فيها تفاعل في اتجاهين، وليه كل واحدة مناسبة.",
  marks=4, lines=5, src="p.79 — In a New Context")
X(n=19, type="short", prompt="Reflect and challenge.", promptAr="فكّر وتحدّى نفسك.",
  questions=[{"q": "Reflect: which medium do you personally trust most for important news, and why?", "lines": 2},
             {"q": "Challenge: plan the media mix for announcing a school event on a budget that rules out TV. Then name one audience your mix might still miss, and why.", "lines": 4}],
  src="p.80 — Reflect & Challenge")
X(n=20, type="short", prompt="Write the JavaScript.", promptAr="اكتب الـ JavaScript.",
  questions=[{"q": "A variable size holds \"S\", \"M\" or \"L\". Write a switch that prints \"Small\", \"Medium\" or \"Large\", and \"Unknown size\" for anything else.", "lines": 12}],
  src="Qureo chapter 37 — Switch Statements")
X(n=21, type="short", prompt="Find the mistake.", promptAr="طلّع الغلطة.",
  code=MENU,
  questions=[{"q": "What does the code print?", "lines": 1},
             {"q": "What is the mistake, and how do you fix it?", "lines": 2},
             {"q": "After the fix, what would it print if choice were 3?", "lines": 1}],
  src="Qureo chapter 37 — Switch Statements")
X(n=22, type="short", prompt="Use the % operator.", promptAr="استخدم العلامة %.",
  code="console.log(25 % 7);\nconsole.log(30 % 10);\nconsole.log(5 % 8);",
  questions=[{"q": "What does each line of the code print?", "lines": 1},
             {"q": "What does 1234 % 10 give? What is n % 10 useful for?", "lines": 1},
             {"q": "Write a for ... of loop over [1, 2, 3, 4, 5, 6, 7, 8] that prints only the odd numbers.", "lines": 6}],
  src="Qureo chapter 38 — Modulo")
X(n=23, type="short", prompt="Read the code, then answer.", promptAr="اقرا الكود وبعدين جاوب.",
  code=TIMES,
  questions=[{"q": "Write every line the code prints.", "lines": 5},
             {"q": "Why does default run for 8 and for 10?", "lines": 2}],
  src="Qureo chapter 39 — review of chapters 37-38")
X(n=24, type="short", prompt="Challenge: rock, paper, scissors.", promptAr="تحدي: حجرة ورقة مقص.",
  questions=[{"q": "For each round in [1, 2, 3, 4, 5, 6], print \"Rock\" when round % 3 is 1, \"Paper\" when it is 2, and \"Scissors\" when it is 0. Use a for ... of loop and a switch. Then write what it prints.", "lines": 16}],
  src="Qureo chapters 37-39")

A = {
 "1": ["✓ — a strength of websites", "✗ — TV is one-way, from sender to receiver",
       "✓ — a correct description of SNS", "✗ — a website normally requires an Internet connection"],
 "2": ["a — Website", "b — SNS", "c — TV"],
 "3": ["1 B — Website", "2 C — SNS", "3 A — TV", "4 D — Email"],
 "4": ["1. Go", "2. Broken light! — \"blue\" matches no case, so default runs", "3. break",
       "4. Stop, then Get ready — without break it carries on into the next case"],
 "5": ["1. 2, 0, 1, 2", "2. 4 each, 2 left over: 26 % 6 is 2", "3. n % 2 === 0"],
 "6": ["1. turn is 1 (7 % 3); it prints Mona", "2. Day 9: Omar (9 % 3 is 0). Day 11: Ali (11 % 3 is 2)",
       "3. day % 3 can only be 0, 1 or 2, so after every 3 days the remainder — and the name — comes back"],
 "7": ["1. Any two: text, images and video combined; updatable at any time; reached from almost anywhere; two-way through forms and comments; just a browser, no app to install",
       "2. Any two: needs an Internet connection; users must actively access it; speed differs with the device and network"],
 "8": {"a": "Internet", "b": "access", "c": "multiple"},
 "9": ["(1) B — information does not reach users unless they access it", "(2) C", "(3) C"],
 "10": ["(1) B — Radio", "(2) C", "(3) B", "(4) C — Newspaper"],
 "11": ["(1) B", "(2) A", "(3) C — Website", "(4) B"],
 "12": ["1. TV conveys video and audio; radio conveys audio only. Both are one-way, from sender to receiver. TV reaches many people at once through sight and hearing; radio can be heard almost anywhere, even while doing other tasks.",
        "2. A newspaper carries text and images on paper; a website combines text, images, video and audio. A newspaper needs no Internet; a website normally needs one. A newspaper cannot change once printed; a website can be updated at any time, and allows two-way interaction through forms and comments."],
 "13": ["1. SNS (or TV / SNS ads): it reaches many people quickly, and users share it themselves.",
        "2. One-way: from the sender to the receiver only, e.g. TV, radio, a newspaper. Two-way: users can respond and share, e.g. SNS, or a website with forms and comments."],
 "14": {"marks": 6,
        "model": "Each medium has its own strength, so using them together covers more than any one alone. TV gives reach: an advert shows the new service to many people at once, with video and sound. But an advert is short and one-way, so it directs viewers to the website, which gives depth: all the details, viewable at any time, and a form for questions. The website then encourages people to share the service on SNS, where users spread it to their friends by word of mouth, quickly and two-way. So each medium does what it does best.",
        "points": ["TV: wide reach, many people at once (1)", "with video and sound (1)", "Website: depth, detailed information (1)",
                   "viewable at any time (1)", "SNS: spreading by word of mouth, users share it (1)", "Together each does what it does best / one medium alone is not enough (1)"]},
 "15": {"marks": 4,
        "model": "A website can combine diverse information (text, images, video); it can be updated at any time; it can be reached from almost anywhere with a network; it allows two-way interaction through forms and comments; and it needs only a browser, with no app to install. A constraint a newspaper does not have: a website normally needs an Internet connection (or: users must actively open it; its speed depends on the device and network).",
        "points": ["Diverse information combined; updatable at any time (1)", "Reached from almost anywhere; two-way through forms and comments (1)",
                   "Just a browser, no app to install (1)", "One constraint a newspaper does not have, e.g. needs the Internet (1)"]},
 "16": {"marks": 4,
        "model": "First, a website normally needs an Internet connection, so families with no home Internet cannot open it. Second, information does not reach people unless they actively visit the site, so even families who could get online may never see it. To reach them, the organization could use local radio, printed posters or leaflets, or a newspaper; and direct messages such as SMS or WhatsApp to the families it already knows.",
        "points": ["Constraint 1: needs an Internet connection (1)", "Constraint 2: users must actively access it (1)",
                   "An alternative, e.g. local radio, printed posters, a newspaper (1)", "Another alternative, e.g. direct messages / SMS (1)"]},
 "17": {"marks": 4, "open": True,
        "points": ["Survey result recorded, the most common channel named (1)",
                   "For each audience, one benefit and one drawback of a website (1)",
                   "A media plan: which media, in what roles, e.g. posters and radio for reach, a website for details (1)",
                   "Two reasons, from the survey and the audiences (1)"]},
 "18": {"marks": 4,
        "points": ["A medium for reaching many people quickly, e.g. SNS, TV or local radio (1)", "Why: wide reach, fast (1)",
                   "A two-way medium, e.g. a website form or SNS (1)", "Why: patients can respond and ask questions (1)"]},
 "19": {"marks": 4, "open": True,
        "points": ["Reflect: names a medium, with a reason (2)",
                   "Challenge: a mix without TV, with roles, and one audience it might miss, with a reason (2)"]},
 "20": ["let size = \"M\";\n\nswitch (size) {\n  case \"S\":\n    console.log(\"Small\");\n    break;\n  case \"M\":\n    console.log(\"Medium\");\n    break;\n  case \"L\":\n    console.log(\"Large\");\n    break;\n  default:\n    console.log(\"Unknown size\");\n}"],
 "21": ["1. Koshary, then Falafel", "2. There is no break after console.log(\"Koshary\"), so it carries on into case 2. Fix: add break; under it.",
        "3. Not on the menu"],
 "22": ["1. 4, 0, 5", "2. 4 — n % 10 gives the last digit",
        "3. let numbers = [1, 2, 3, 4, 5, 6, 7, 8];\nfor (let n of numbers) {\n  if (n % 2 === 1) {\n    console.log(n);\n  }\n}"],
 "23": ["1. 3: in the 3 times table\n6: in the 3 times table\n8: not in it\n9: in the 3 times table\n10: not in it",
        "2. 8 % 3 is 2 and 10 % 3 is 1; neither is 0, so no case matches and default runs"],
 "24": ["let rounds = [1, 2, 3, 4, 5, 6];\nfor (let round of rounds) {\n  switch (round % 3) {\n    case 1:\n      console.log(\"Rock\");\n      break;\n    case 2:\n      console.log(\"Paper\");\n      break;\n    case 0:\n      console.log(\"Scissors\");\n      break;\n  }\n}\nIt prints: Rock, Paper, Scissors, Rock, Paper, Scissors"],
}

MODEL = {
 "1": [m("A. Website", "✓ True — a strength of websites.", "صح."),
       m("B. TV", "✗ False — TV is one-way, from sender to receiver.", "غلط: التلفزيون اتجاه واحد."),
       m("C. SNS", "✓ True.", "صح."), m("D. Website offline", "✗ False — a website normally requires an Internet connection.", "غلط: الموقع محتاج إنترنت.")],
 "2": [m("a. Detailed, any time", "Website.", "موقع."), m("b. Word of mouth", "SNS.", "سوشيال."), m("c. Many people, video", "TV.", "تلفزيون.")],
 "3": [m("1. Specifications", "B — Website.", "تفاصيل ← موقع."), m("2. Word of mouth", "C — SNS.", ""),
       m("3. Video to many", "A — TV.", ""), m("4. Existing customers", "D — Email.", "أشخاص محددين ← إيميل.")],
 "4": [m("1.", "Go.", ""), m("2.", "Broken light! — \"blue\" matches no case, so default runs.", "‏default زي else."),
       m("3.", "break.", ""), m("4.", "Stop, then Get ready — without break it carries on into the next case.", "من غير break بيكمّل.")],
 "5": [m("1.", "2, 0, 1, 2.", "⁦" + "2 % 7 = 2" + "⁩" + ": السبعة أكبر من الاتنين، فالاتنين كلهم باقي."), m("2.", "4 each, 2 left over: 26 % 6 is 2.", ""),
       m("3.", "n % 2 === 0", "الباقي صفر يبقى زوجي.")],
 "6": [m("1.", "turn is 1 (7 % 3), so it prints Mona.", ""), m("2.", "Day 9: Omar (9 % 3 is 0). Day 11: Ali (11 % 3 is 2).", ""),
       m("3.", "day % 3 can only be 0, 1 or 2, so every 3 days the remainder, and the name, comes back.", "الباقي بيلفّ: 0 و 1 و 2.")],
 "7": [m("1. Strengths", A["7"][0][3:], "متنوع، يتحدّث، عالمي، اتجاهين، متصفح بس."),
       m("2. Constraints", A["7"][1][3:], "محتاج إنترنت، المستخدم لازم يدوّر عليه، السرعة بتختلف.")],
 "8": [m("( a )", "Internet", ""), m("( b )", "access", ""), m("( c )", "multiple", "عدة وسائط.")],
 "9": [m("(1)", "B — information does not reach users unless they actively access it.", "دي قيد مش خاصية."),
       m("(2)", "C — SNS lets users post and share.", ""), m("(3)", "C — choose by purpose and target audience.", "")],
 "10": [m("(1)", "B — Radio.", ""), m("(2)", "C — most functions need a network connection.", ""),
        m("(3)", "B — users can respond and share.", ""), m("(4)", "C — Newspaper.", "")],
 "11": [m("(1)", "B — it spreads quickly and users post, share and interact.", ""), m("(2)", "A — purpose, audience and resources.", ""),
        m("(3)", "C — Website.", ""), m("(4)", "B — no single medium is best; choose and combine.", "")],
 "12": [m("1. TV and radio", A["12"][0][3:], "التلفزيون صورة وصوت، والراديو صوت بس، والاتنين اتجاه واحد."),
        m("2. Newspaper and website", A["12"][1][3:], "الجرنال ورق من غير إنترنت ومبيتغيرش؛ الموقع بيتحدّث وفيه تفاعل.")],
 "13": [m("1. Wide and fast", A["13"][0][3:], ""), m("2. One-way and two-way", A["13"][1][3:], "اتجاه واحد: محدش يرد. اتجاهين: الناس ترد وتشارك.")],
 "14": [m(None, A["14"]["model"], "التلفزيون للانتشار، والموقع للتفاصيل، والسوشيال للتناقل.")],
 "15": [m(None, A["15"]["model"], "خمس نقاط قوة وقيد واحد.")],
 "16": [m(None, A["16"]["model"], "محتاج إنترنت، ولازم الناس تدوّر عليه؛ البدائل: راديو، ملصقات، رسائل.")],
 "17": [m(None, "One possible answer. In my survey of ten people, most noticed announcements on WhatsApp, then printed posters. A website as the main channel: for a family with no home Internet, it gives all the details but they cannot open it; for a student, it is easy to find on a phone but they must think of looking; for the librarian, it is easy to update but someone must keep it current. My plan: posters in the library and the local radio for reach, a WhatsApp message for families who already borrow books, and a web page with the full details and a sign-up form. Two reasons: the survey shows WhatsApp and posters reach most people, and radio and posters reach families who are not online.",
          "خطة بتجمع وسائط حسب الغرض، بسببين من الاستطلاع.")],
 "18": [m(None, "To reach many people quickly: SNS (or local radio or TV), because it has a wide reach and news spreads fast. For questions: a form on the hospital's website (or SNS), because it is two-way — patients can write back and get an answer.",
          "سوشيال للوصول السريع، ونموذج على الموقع للأسئلة.")],
 "19": [m("Reflect", "One possible answer. TV news, because it shows what happened with video, and many people check it at the same time.", "أي وسيلة بسبب مقنع."),
        m("Challenge", "One possible answer. Posters at school and a message in each class's group to reach students and parents, a page on the school website with the details, and SNS so families share it. It might miss grandparents who have no phone or Internet — the posters and the students themselves must tell them.", "أي خطة من غير تلفزيون.")],
 "20": [m(None, A["20"][0], "كل case معاها break، و default للباقي.")],
 "21": [m("1.", "Koshary, then Falafel.", ""), m("2.", A["21"][1][3:], "ناقصة break."), m("3.", "Not on the menu.", "")],
 "22": [m("1.", "4, 0, 5.", ""), m("2.", "4 — n % 10 gives the last digit.", "آخر رقم."),
        m("3.", "let numbers = [1, 2, 3, 4, 5, 6, 7, 8];\nfor (let n of numbers) {\n  if (n % 2 === 1) {\n    console.log(n);\n  }\n}", "⁦" + "n % 2 === 1" + "⁩" + " يعني فردي.")],
 "23": [m("1.", A["23"][0][3:], ""), m("2.", A["23"][1][3:], "الباقي مش صفر، فـ default.")],
 "24": [m(None, A["24"][0], "⁦" + "round % 3" + "⁩" + " بيلفّ: 1 و 2 و 0.")],
}
DATA = {"SHEET": {"lecture": 12, "title": "Which medium fits the message?", "parts": [{"exercises": E}]}, "ANSWERS": A, "MODEL": MODEL}
assert [x["n"] for x in E] == list(range(1, 25)) and set(A) == set(MODEL) == {str(x["n"]) for x in E}
io.open("lecture12/_teacher/exercises.json", "w", encoding="utf-8", newline="\n").write(json.dumps(DATA, ensure_ascii=False, indent=1) + "\n")
print("exercises:", len(E))
