# -*- coding: utf-8 -*-
"""Write Lecture 12's quiz questions into lecture12/quiz/index.html.

    python scripts/build_lecture12_quiz.py && python scripts/protect_answers.py 12

The second command is required: this writes plaintext a: indices, and
protect_answers turns them into fingerprints before publishing.

Lecture 12's paper: lesson 4-1, Types and Characteristics of Media (English
textbook pp. 75-80; the Arabic textbook's lesson 4-1), with the ministry's
assessment book for the lesson, and Qureo chapters 37 Switch Statements, 38
Modulo and 39 (the comprehension check on 37-38). Curriculum only. A longer
paper than usual, for a longer lecture.

Every question has four options, every wrong option taken from the same
lesson. d: 1 easy, 2 medium, 3 hard -- the page runs easy to hard. A code
question carries its code in `c`, shown as a code box under the question
(added to the page by add_code_box below, as on lectures 8 to 11).
"""
import io, re

SECTIONS = [
    "Comparing media",
    "Strengths and constraints of websites",
    "Choosing media by purpose",
    "switch statements",
    "Modulo: the % operator",
    "Review: switch and % together",
]

LIGHT = ('let light = "green";\n\nswitch (light) {\n  case "red":\n    console.log("Stop");\n    break;\n'
         '  case "yellow":\n    console.log("Get ready");\n    break;\n  case "green":\n    console.log("Go");\n'
         '    break;\n  default:\n    console.log("Broken light!");\n}')
BLUE = ('let light = "blue";\n\nswitch (light) {\n  case "red":\n    console.log("Stop");\n    break;\n'
        '  case "green":\n    console.log("Go");\n    break;\n  default:\n    console.log("Broken light!");\n}')
NOBREAK = ('let button = 1;\n\nswitch (button) {\n  case 1:\n    console.log("Juice");\n  case 2:\n'
           '    console.log("Water");\n    break;\n  default:\n    console.log("No such button");\n}')
CARDS = ('let students = [1, 2, 3, 4, 5, 6, 7, 8, 9];\n\nfor (let s of students) {\n  if (s % 3 === 0) {\n'
         '    console.log(s + " gets a card");\n  }\n}')
ROTA = ('let day = 8;\nlet turn = day % 3;\n\nswitch (turn) {\n  case 0:\n    console.log("Omar");\n    break;\n'
        '  case 1:\n    console.log("Mona");\n    break;\n  case 2:\n    console.log("Ali");\n    break;\n}')
PARITY = ('let n = 9;\n\nswitch (n % 2) {\n  case 0:\n    console.log("even");\n    break;\n'
          '  default:\n    console.log("odd");\n}')

# (section, difficulty, question, code, options, answer index, why, src, glosses)
Q = [
    # ================= band 1 =================
    (0, 1, "Which medium conveys information through audio only?", "",
     ["Radio", "TV", "Newspaper", "Website"], 0,
     "Radio appeals only to hearing. TV is video and audio; a newspaper is text and images.",
     "p.76 — Point 1(1), the table; Ministry assessments, period 1 — MCQ 1", []),
    (0, 1, "Which medium remains physically as a printed medium and can be read without the Internet?", "",
     ["Newspaper", "TV", "SNS", "Website"], 0,
     "A newspaper is printed on paper, so it needs no connection.",
     "p.76 — Point 1(1); Ministry assessments, form C — MCQ 1", []),
    (0, 1, "What does \"one-way\" mean for a medium?", "",
     ["From the sender to the receiver only", "Users can respond and share",
      "It works without electricity", "It reaches only one person"], 0,
     "One-way: nobody can answer back. Two-way: users can respond and share.",
     "p.76 — Key terms", [["one-way", "اتجاه واحد"]]),
    (1, 1, "Which is a strength of websites?", "",
     ["Information can be updated at any time", "It never needs an Internet connection",
      "Information reaches users without them opening it", "It can show text only"], 0,
     "Updatable at any time is one of the five strengths. The others here are constraints, or untrue.",
     "p.76 — Point 2(1); Ministry assessments, form A — MCQ 2", [["strength", "نقطة قوة"]]),
    (2, 1, "Which medium is most suitable for spreading information by word of mouth?", "",
     ["SNS", "Newspaper", "Radio", "An email to one person"], 0,
     "On SNS, users share and spread information themselves.",
     "p.77 — Point 3(1); Ministry assessments, form C — MCQ 2", [["word of mouth", "التناقل الشفهي"]]),
    (3, 1, "In a switch statement, which part runs when no case matches?", "",
     ["default", "break", "case", "console.log"], 0,
     "default catches everything else, like else.",
     "Qureo chapter 37 — Switch Statements", []),
    (3, 1, "In a switch statement, what does break do?", "",
     ["It leaves the switch", "It starts the switch again", "It jumps to default", "It prints the value"], 0,
     "break ends the case and leaves the switch, so the other cases do not run.",
     "Qureo chapter 37 — Switch Statements", []),
    (4, 1, "What does the % operator give?", "",
     ["The remainder after dividing", "A percentage", "The answer of the division", "The bigger of the two numbers"], 0,
     "a % b divides a by b and gives what is left over. It is not percent.",
     "Qureo chapter 38 — Modulo", [["remainder", "باقي القسمة"]]),
    (4, 1, "17 candies are shared between 5 children. What does 17 % 5 give?", "console.log(17 % 5);",
     ["2", "3", "85", "12"], 0,
     "Each child gets 3 (15 candies); 2 are left over.",
     "Qureo chapter 38 — Modulo", []),

    # ================= band 2 =================
    (0, 2, "Which medium reaches many people simultaneously and appeals to sight and hearing?", "",
     ["TV", "Radio", "Newspaper", "Email"], 0,
     "TV: video and audio, to many people at once. Radio is hearing only.",
     "p.76 — Point 1(1); Ministry assessments, form A — MCQ 1", [["simultaneously", "في نفس الوقت"]]),
    (0, 2, "What makes SNS different from traditional media such as TV and radio?", "",
     ["Users can post, share and interact, and information spreads fast", "It is one-way only",
      "It is printed on paper", "It carries sound only"], 0,
     "SNS is two-way and spreads information fastest of all.",
     "p.76 — Point 1(1); Ministry assessments, period 2 — MCQ", []),
    (0, 2, "In the book, a website is described as:", "",
     ["Basically one-way, but two-way through forms and comments", "Always two-way",
      "One-way, with no way to reply", "Neither one-way nor two-way"], 0,
     "Mostly the site speaks to you; forms and comments let you answer.",
     "p.76 — Point 1(1); Ministry assessments, form C — MCQ 3", []),
    (1, 2, "Which is NOT an appropriate characteristic of websites?", "",
     ["Information automatically reaches users without them accessing it",
      "Information can be updated at any time",
      "Text, images, and video can be combined and presented",
      "Two-way interaction is possible through forms and comments"], 0,
     "Users must come to the site: information does not reach them on its own. That is a constraint.",
     "p.78 — Try 2(1)", []),
    (1, 2, "Which is one of the constraints of websites?", "",
     ["Display and loading speed may differ with the device and network",
      "They cannot be updated once published", "They cannot show video",
      "They need a dedicated app to be installed"], 0,
     "Speed differs with the device and network. The others are untrue: websites are updatable, show video and need only a browser.",
     "p.77 — Point 2(2)", [["constraints", "القيود"]]),
    (1, 2, "Why might a family with no home Internet miss a library's new web page?", "",
     ["A website normally needs an Internet connection", "A website is always one-way",
      "A website cannot show images", "A website is printed on paper"], 0,
     "The first constraint: most of a website's functions need a network.",
     "p.77 — Point 2(2); Ministry assessments, period 2 — home tasks", []),
    (2, 2, "Which medium is most suitable for detailed information that can be viewed at any time?", "",
     ["Website", "TV", "Radio", "SNS ads"], 0,
     "A website has no limit on how much it holds, and it is there whenever you look.",
     "p.77 — Worked Example (2) a; Ministry assessments, form A — MCQ 3", []),
    (2, 2, "Which medium delivers campaign information directly to existing customers?", "",
     ["Email", "TV", "Newspaper", "Radio"], 0,
     "Email and direct messages reach specific people, one at a time.",
     "p.78 — Try 2(2) d; Ministry assessments, period 1 — home tasks MCQ", []),
    (2, 2, "When choosing a medium, the choice depends on:", "",
     ["The purpose, the target audience and the resources", "Always the cheapest medium",
      "Always the newest medium", "The medium the sender likes most"], 0,
     "Purpose and audience (the Arabic book adds: and the resources you have).",
     "p.77 — Point 3(1); Ministry assessments, period 2 — MCQ", []),
    (3, 2, "What does this switch print?", LIGHT,
     ["Go", "Stop", "Get ready", "Broken light!"], 0,
     "light is \"green\", so case \"green\" runs, then break.",
     "Qureo chapter 37 — Switch Statements", []),
    (3, 2, "What does this switch print, for a colour with no case of its own?", BLUE,
     ["Broken light!", "Nothing", "Stop", "Go"], 0,
     "\"blue\" matches no case, so default runs.",
     "Qureo chapter 37 — Switch Statements", []),
    (4, 2, "Which condition is true when the number n is even?", "",
     ["n % 2 === 0", "n % 2 === 1", "n / 2 === 1", "n % 0 === 2"], 0,
     "Even numbers share into 2 with nothing left over.",
     "Qureo chapter 38 — Modulo", []),
    (4, 2, "What does 3 % 5 give?", "console.log(3 % 5);",
     ["3", "0", "5", "2"], 0,
     "5 does not fit into 3, so all 3 are left over.",
     "Qureo chapter 38 — Modulo", []),
    (5, 2, "What does this code print?", PARITY,
     ["odd", "even", "9", "Nothing"], 0,
     "9 % 2 is 1; no case 1, so default runs.",
     "Qureo chapter 39 — review of chapters 37-38", []),
    (5, 2, "In a duty rota, day % 3 picks whose turn it is. Why does the same name come back every 3 days?", "",
     ["day % 3 can only be 0, 1 or 2", "switch repeats itself", "break restarts the week", "default runs every 3 days"], 0,
     "The remainder after dividing by 3 cycles 0, 1, 2, 0, 1, 2...",
     "Qureo chapter 39 — review of chapters 37-38", []),

    # ================= band 3 =================
    (0, 3, "Which statement about media is correct?", "",
     ["SNS allows users to post and share information", "Radio conveys information through video and audio",
      "Newspapers are the fastest way to spread information", "TV allows two-way interaction with users"], 0,
     "Radio is audio only; SNS, not newspapers, spreads fastest; TV is one-way.",
     "p.80 — Exercise 3(1)", []),
    (1, 3, "What does the Arabic book say about websites and the network?", "",
     ["Most functions need a network, but some sites can offer limited content offline",
      "Every function needs the Internet, without any exception",
      "Websites never need a network once they are published",
      "Only the images on a website need a network"], 0,
     "The book is careful: most, not all. Some sites and web apps work offline in a limited way.",
     "Arabic book 4-1, Point 2(2); Ministry assessments, form A — MCQ 2", []),
    (2, 3, "Why might an organization use TV, a website and SNS together for a new service?", "",
     ["Each does what it does best: reach, detail, and word of mouth", "Using one medium is not allowed",
      "TV cannot show video", "SNS only works after a TV advert"], 0,
     "TV for wide reach, the website for depth, SNS for spreading. Together they cover more.",
     "p.78 — Exam-style question; p.77 Point 3(2)", []),
    (2, 3, "Which statement expresses the main idea of choosing media?", "",
     ["No single medium is best for everything: choose by purpose and audience, and combine",
      "One medium is ideal for every purpose", "Always use TV alone",
      "SNS can replace every other medium"], 0,
     "The key takeaway of lesson 4-1.",
     "p.80 — Key takeaway; Ministry assessments, form B — MCQ 4", []),
    (3, 3, "What does this print, with no break after case 1?", NOBREAK,
     ["Juice, then Water", "Juice only", "Water only", "No such button"], 0,
     "Without break, a matching case carries on into the next case's lines.",
     "Qureo chapter 37 — Switch Statements", []),
    (3, 3, "When does a switch fit better than if ... else if?", "",
     ["When one value is compared with exact values", "When checking a range, such as score >= 50",
      "When comparing two different variables", "Never: they cannot do the same job"], 0,
     "switch: one value, exact choices. Ranges need if ... else if.",
     "Qureo chapter 37 — Switch Statements", []),
    (4, 3, "Which students get a card?", CARDS,
     ["3, 6 and 9", "1, 4 and 7", "3 only", "All of them"], 0,
     "s % 3 === 0 is true for 3, 6 and 9: every third one.",
     "Qureo chapter 38 — Modulo", []),
    (4, 3, "What does 1234 % 10 give?", "console.log(1234 % 10);",
     ["4", "123", "1", "0"], 0,
     "n % 10 is the last digit: 1234 is 123 tens and 4 left over.",
     "Qureo chapter 38 — Modulo", []),
    (5, 3, "Whose turn is it on day 8?", ROTA,
     ["Ali", "Omar", "Mona", "Nobody"], 0,
     "8 % 3 is 2, so case 2 runs: Ali.",
     "Qureo chapter 39 — review of chapters 37-38", []),
]


def js_str(t):
    return '"' + t.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


CODE_CSS = ('  .qcode{background:#16233F;color:#E6EDF3;font-family:"JetBrains Mono",ui-monospace,monospace;'
            'font-size:15px;line-height:1.6;border-radius:10px;padding:12px 14px;margin:-6px 0 18px;'
            'white-space:pre;overflow-x:auto;text-align:left;direction:ltr;font-variant-ligatures:none}\n'
            '  .review-card .qcode{font-size:13px;margin:4px 0 8px}')


def add_code_box(page):
    """Show q.c, when a question has one, as a code box under the question
    and in the review of wrong answers. textContent, never innerHTML."""
    if 'id="qcode"' in page:
        return page
    for a, b in [
        ('<div class="q" id="question"></div>',
         '<div class="q" id="question"></div>\n    <pre class="qcode" id="qcode" hidden></pre>'),
        ('  $("question").textContent = q.q;\n',
         '  $("question").textContent = q.q;\n  $("qcode").textContent = q.c || "";\n  $("qcode").hidden = !q.c;\n'),
        ("      question: q.q,\n", '      question: q.q,\n      code: q.c || "",\n'),
        ('      card.appendChild(el("h4", "", item.question));\n',
         '      card.appendChild(el("h4", "", item.question));\n'
         '      if(item.code) card.appendChild(el("pre", "qcode", item.code));\n'),
        ("  .q{font-size:19px;font-weight:600;line-height:1.4;margin-bottom:18px}",
         "  .q{font-size:19px;font-weight:600;line-height:1.4;margin-bottom:18px}\n" + CODE_CSS),
    ]:
        assert page.count(a) == 1, a
        page = page.replace(a, b, 1)
    return page


if __name__ == "__main__":
    from collections import Counter
    for s, d, q, c, o, a, why, src, v in Q:
        assert 0 <= s < len(SECTIONS), q
        assert d in (1, 2, 3), q
        assert 0 <= a < len(o), q
        assert len(o) == 4, "four options: " + q
        assert len(o) == len(set(o)), "repeated option: " + q
        assert why.strip() and src.strip(), q
        hay = (q + " " + " ".join(o)).lower()
        for en, ar in v:
            assert en.lower() in hay, "gloss not on screen: %r in %r" % (en, q)
    assert len({x[2] for x in Q}) == len(Q), "duplicate question text (the page tells questions apart by it)"
    print("sections:", dict(sorted(Counter(x[0] for x in Q).items())))
    print("difficulty:", dict(sorted(Counter(x[1] for x in Q).items())))

    secs = "[\n" + ",\n".join("  " + js_str(x) for x in SECTIONS) + "\n];"
    rows = []
    for s, d, q, c, o, a, why, src, v in Q:
        gl = (",v:[%s]" % ",".join("[%s,%s]" % (js_str(en), js_str(ar)) for en, ar in v)) if v else ""
        code = (",c:%s" % js_str(c)) if c else ""
        rows.append("  {s:%d,d:%d,q:%s%s,o:[%s],a:%d,why:%s,src:%s%s}"
                    % (s, d, js_str(q), code, ",".join(js_str(x) for x in o), a,
                       js_str(why), js_str(src), gl))
    qs = "[\n" + ",\n".join(rows) + "\n];"

    p = "lecture12/quiz/index.html"
    page = io.open(p, encoding="utf-8").read()
    page = add_code_box(page)
    page = re.sub(r"const SECTIONS = \[.*?\n\];", lambda m: "const SECTIONS = " + secs,
                  page, count=1, flags=re.DOTALL)
    page = re.sub(r"const QUESTIONS = \[.*?\n\];", lambda m: "const QUESTIONS = " + qs,
                  page, count=1, flags=re.DOTALL)
    io.open(p, "w", encoding="utf-8", newline="\n").write(page)
    print("written: %d questions" % len(Q))
