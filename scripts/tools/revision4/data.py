# -*- coding: utf-8 -*-
"""Chapter 4 (Unit 4) revision: what each lesson must leave behind.

One record per lesson, read by the deck (slides.py), the booklet
(booklet.py) and the flashcards. The "remember" line is the book's own Key
takeaway; the terms are the book's Key Terms and Point definitions; the
traps are statements the book, the quizzes or the ministry's assessment
book mark false (or true); the exam question is the lesson's own
exam-style question. For 4-1 to 4-3 its marking points were written when
that lecture was made (lectures 12-14). Lesson 4-4 was written straight
from the book (pp. 95-101) and the Arabic book: its teaching lecture was
not finished when this revision was made, so its points are written here.
"""

LESSONS = [
    {
        "id": "4-1", "lecture": 12,
        "title": "Types and Characteristics of Media",
        "remember": "No medium is best for everything — match the medium to the purpose and audience, and combine media so each does what it does best.",
        "remember_ar": "مفيش وسيلة هي الأحسن في كل حاجة — اختار الوسيلة حسب الغرض والجمهور، واجمع بين الوسائط بحيث كل واحدة تعمل اللي هي شاطرة فيه.",
        "svg": "MEDIA",
        "terms": [
            ("One-way", "information goes from the sender to the receiver only: TV, radio, a newspaper", "اتجاه واحد: من المرسِل للمستقبِل بس"),
            ("Two-way", "users can respond and share: SNS, or a website through forms and comments", "اتجاهين: المستخدمين يقدروا يردّوا ويشاركوا"),
            ("TV", "video and audio to many people at the same time; usually one-way", "التلفزيون: صورة وصوت لناس كتير في نفس الوقت"),
            ("Radio", "audio only; heard almost anywhere, even while doing other tasks", "الراديو: صوت بس، وتسمعه وانت بتعمل حاجة تانية"),
            ("Newspaper", "printed text and images; read with no Internet connection", "الجرنال: نص وصور مطبوعة من غير إنترنت"),
            ("SNS", "users post and share; spreads information the fastest; two-way", "السوشيال: الناس بتنشر وتشارك، وأسرع انتشار"),
            ("Website strengths", "diverse, updatable at any time, global, two-way through forms, needs just a browser", "نقاط قوة الموقع: متنوع، يتحدّث، عالمي، تفاعلي، متصفح بس"),
            ("Website constraints", "needs the Internet, users must come to it, and its speed differs by device and network", "قيود الموقع: محتاج إنترنت، والمستخدم لازم يفتحه، والسرعة بتختلف"),
        ],
        "traps": [
            ("Information on a website automatically reaches users without them accessing it.", False, "Users must come to the site: that is a constraint."),
            ("Radio conveys information through video and audio.", False, "Radio is audio only."),
            ("SNS is highly effective at spreading information rapidly.", True, "Users post and share it themselves."),
            ("One medium is enough for every purpose and audience.", False, "Choose by purpose and audience, and combine media."),
        ],
        "exam": {"from": (12, "14"), "q": "Explain why an organization might use a website, TV, and SNS together rather than only one, to promote a new service. Refer to: reach, depth, and spreading by word of mouth.", "marks": 6, "src": "p.78 — Exam-style question [6]"},
    },
    {
        "id": "4-2", "lecture": 13,
        "title": "Information Design and User Experience for Websites",
        "remember": "Persona (who) → wireframe (where) → CRAP (make it clear) → UCD (decide for the user). Design from the user inward.",
        "remember_ar": "شخصية المستخدم (مين) ← المخطط الهيكلي (فين) ← CRAP (اجعله واضح) ← التصميم المتمحور حول المستخدم (قرّر لصالحه). صمّم من المستخدم للداخل.",
        "svg": "WIREFRAME",
        "terms": [
            ("Persona", "a typical user pictured as a concrete person — age, occupation, purpose, challenges — built on data where possible", "شخصية المستخدم: مستخدم نموذجي كأنه شخص حقيقي"),
            ("Wireframe", "a rough layout blueprint, with no colour or decoration, that fixes the placement and priority of information", "المخطط الهيكلي: مكان وأولوية المعلومات من غير ألوان"),
            ("Contrast", "makes the priority clear: the most important elements stand out at once", "التباين: يبرز الأهم"),
            ("Repetition", "repeats one style across the pages, so the design is consistent", "التكرار: نفس الشكل في كل الصفحات"),
            ("Alignment", "lines elements up on a common edge, giving order (right to left for Arabic)", "المحاذاة: على خط واحد، ومن اليمين في العربي"),
            ("Proximity", "puts related information close together, so it reads as one group", "التقارب: المرتبط جنب بعض"),
            ("User-centered design (UCD)", "designs from the user's perspective, not the creator's convenience; tests with users and improves", "التصميم المتمحور حول المستخدم: من منظور المستخدم"),
            ("Usability / accessibility", "how easily users do their task / usable by people with different abilities, including disabilities", "قابلية الاستخدام / إمكانية الوصول"),
        ],
        "traps": [
            ("A wireframe is a final design that includes colour and decoration.", False, "It fixes placement and priority, with no colour."),
            ("Encryption is one of the four principles of design.", False, "CRAP: contrast, repetition, alignment, proximity."),
            ("A persona should include the performance of the website's server.", False, "A persona is about the user."),
            ("User-centered design begins from what the user needs.", True, "Not the convenience of the creator."),
        ],
        "exam": {"from": (13, "14"), "q": "Explain why a designer creates a persona and a wireframe before choosing colors and fonts. Refer to: the user's needs and reaching agreement with stakeholders.", "marks": 6, "src": "p.85 — Exam-style question [6]"},
    },
    {
        "id": "4-3", "lecture": 14,
        "title": "Methods for Evaluating Websites",
        "remember": "Quantitative (PV, bounce rate, CVR) shows how much; qualitative (usability tests, interviews, heuristic checks) shows why. Combine both to evaluate a site clearly.",
        "remember_ar": "الكمّي (PV ومعدل الارتداد و CVR) بيوضّح قد إيه، والنوعي (اختبارات قابلية الاستخدام والمقابلات والتقييم الإرشادي) بيوضّح ليه. اجمع بينهم.",
        "svg": "QUALQUANT",
        "terms": [
            ("Qualitative evaluation", "explores the why, from users' voices and behaviour: usability testing, interviews", "التقييم النوعي: ليه، من كلام وسلوك المستخدمين"),
            ("Quantitative evaluation", "measures how much, with numbers: web analytics, A/B testing", "التقييم الكمّي: قد إيه، بالأرقام"),
            ("Usability testing", "watching real users do real tasks, to find the points that are hard to use", "اختبار قابلية الاستخدام: نراقب الاستخدام الفعلي"),
            ("Web analytics", "analysing how a site is accessed, with numbers", "تحليلات الويب: أرقام عن استخدام الموقع"),
            ("PV", "page views: every view is counted, repeats too — it is not the number of people", "مشاهدات الصفحة: كل مشاهدة، ومش عدد الناس"),
            ("Bounce rate", "the share of visits that ended after viewing only the first page (each tool defines it its own way)", "معدل الارتداد: اللي مشيوا بعد أول صفحة"),
            ("Conversion rate (CVR)", "the share of visits that achieved a target action, such as a purchase or a registration", "معدل التحويل: اللي حققوا الهدف"),
            ("Heuristic evaluation", "experts check the UI against rules of thumb: consistency, error prevention, visibility of system status", "التقييم الإرشادي: خبراء بقواعد عملية"),
        ],
        "traps": [
            ("Qualitative evaluation uses numerical data to evaluate a site.", False, "Numbers are quantitative evaluation."),
            ("PV is the number of different people who saw a page.", False, "It counts every view, repeats too."),
            ("Heuristic evaluation is done by experts using rules of thumb.", True, "It is a form of qualitative evaluation."),
            ("The bounce rate shows the share of visits that achieved a target action.", False, "That is the conversion rate."),
        ],
        "exam": {"from": (14, "14"), "q": "Explain why a website team should use both qualitative and quantitative evaluation rather than only one. Refer to: what numbers show and what users' voices show.", "marks": 6, "src": "p.91 — Exam-style question [6]"},
    },
    {
        "id": "4-4", "lecture": 15,
        "title": "The Iterative Improvement Process for Websites",
        "remember": "Improve in loops: PDCA (Plan, Do, Check, Act) for continuous improvement, design thinking (Empathize, Define, Ideate, Prototype, Test) from the user's side, and A/B testing to settle one change with data.",
        "remember_ar": "حسّن في حلقات: دورة PDCA (خطّط، نفّذ، تحقّق، تصرّف) للتحسين المستمر، والتفكير التصميمي (التعاطف، التعريف، توليد الأفكار، النموذج الأولي، الاختبار) من جانب المستخدم، واختبار A/B يحسم تغيير واحد بالبيانات.",
        "svg": "PDCA",
        "terms": [
            ("PDCA cycle", "Plan → Do → Check → Act, repeated, so a site improves continuously", "دورة PDCA: خطّط ← نفّذ ← تحقّق ← تصرّف، وتتكرر"),
            ("Plan", "set a goal and plan the improvement, e.g. reduce the bounce rate by 10%", "خطّط: حدّد الهدف والخطة"),
            ("Do", "carry out the change as planned", "نفّذ: اعمل التغيير زي الخطة"),
            ("Check", "measure the results and evaluate how far the goal was reached", "تحقّق: قيس النتيجة وقارنها بالهدف"),
            ("Act", "based on the results, keep what worked or change the plan, and decide the next step", "تصرّف: اعتمد اللي نجح أو غيّر الخطة"),
            ("Design thinking", "finding problems and solutions from the user's perspective, in five steps you can move back and forth in", "التفكير التصميمي: من منظور المستخدم، في خمس خطوات"),
            ("The five steps", "Empathize, Define, Ideate, Prototype, Test", "التعاطف، التعريف، توليد الأفكار، النموذج الأولي، الاختبار"),
            ("A/B testing", "two versions shown to real users and compared on a metric decided in advance; change only one element, and decide only after enough data", "اختبار A/B: نسختين ومقياس واحد، وعنصر واحد يتغيّر"),
        ],
        "traps": [
            ("The PDCA cycle is complete after one execution.", False, "It is meaningful when it is repeated."),
            ("Design thinking solves problems from the developer's perspective.", False, "From the user's perspective."),
            ("In A/B testing, it is important to change only one element at a time.", True, "Otherwise you cannot tell which change made the difference."),
            ("Design thinking always moves one way, from Empathize straight to Test.", False, "Test results can send you back to Empathize or Define."),
        ],
        "exam": {"from": None, "q": "Explain why a website team improves in repeated PDCA cycles instead of trying to build a perfect site in one go. Refer to: measuring results and acting on them.", "marks": 6, "src": "p.99 — Exam-style question [6]"},
    },
]

QUICK = [
    ("Which medium can be read with no Internet connection?", "A newspaper."),
    ("Reach many people at once, with video: which medium?", "TV (or SNS ads)."),
    ("A product's photo, name and price grouped together: which principle?", "Proximity."),
    ("What comes first: the wireframe or the colours?", "The wireframe."),
    ("200 visits, 80 of them left after the first page: the bounce rate?", "40%."),
    ("Which kind of evaluation tells you why users leave?", "Qualitative: watch or ask them."),
    ("Which PDCA step measures the result of a change?", "Check."),
    ("In an A/B test, how many elements do you change at a time?", "One."),
]

EXAM_TIPS = [
    ("Know the definition word for word", "MCQ options swap two terms from the same lesson: the bounce rate for the conversion rate, contrast for proximity, Check for Act.", "احفظ التعريف بالنص — الاختيارات بتبدّل مصطلحين من نفس الدرس."),
    ("One mark, one point", "A [6]-mark answer needs about six separate points. Use every word the question tells you to refer to, and explain it.", "سؤال الـ 6 درجات محتاج حوالي 6 نقط منفصلة."),
    ("Purpose first", "Read what the user or the organization needs, then choose the medium, the principle or the method.", "اقرا الهدف الأول، وبعدين اختار الوسيلة أو المبدأ أو الطريقة."),
    ("Watch the order", "Persona → wireframe → CRAP; Plan → Do → Check → Act; Empathize → Define → Ideate → Prototype → Test.", "خلّي بالك من الترتيب."),
]


# the exam questions' marking points: 4-1 to 4-3 copied from each lecture's
# answer key (lectureN/_teacher/exercises.json, exercise 14), so this file
# stands alone; 4-4 written from the book, pp. 95-99, and the Arabic book
POINTS = {
 "4-1": [
  "TV: wide reach, many people at once",
  "with video and sound",
  "Website: depth, detailed information",
  "viewable at any time",
  "SNS: spreading by word of mouth, users share it",
  "Together each does what it does best / one medium alone is not enough"
 ],
 "4-2": [
  "A persona pictures a typical user as a concrete person",
  "so the team knows what this user needs / the design does not drift",
  "A wireframe fixes placement and priority of information",
  "without colour or decoration",
  "Colours first: the discussion drifts to personal preference",
  "Structure first: stakeholders agree more easily"
 ],
 "4-3": [
  "Numbers (quantitative) show how much / what is happening",
  "e.g. PV, bounce rate, CVR; objective, many users",
  "But numbers do not explain why",
  "Users’ voices (qualitative) show why, e.g. usability tests, interviews",
  "A few users are not everyone / qualitative alone is not enough",
  "Together: more accurate evaluation and a clear path to improvement"
 ],
 "4-4": [
  "A first version is only a best guess: what works is learned after real people use it",
  "Plan: set a measurable goal (e.g. reduce the bounce rate by 10%) and plan one change",
  "Do: make the change as planned",
  "Check: measure the result and compare it with the goal",
  "Act: keep what worked, or change the plan and decide the next step",
  "Repeating the loop improves the site gradually; small measured changes, not one perfect launch"
 ]
}


# "also on the exam": what the takeaways, cards and traps leave out, lesson
# by lesson -- the same checked items the term revision shows, kept in one
# place (scripts/tools/revisionall/checklist.py; from a check against the
# textbook and the assessment book, 2026-12-30)
import importlib.util as _ilu, os as _os
_cspec = _ilu.spec_from_file_location(
    "revmore4", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "revisionall", "checklist.py"))
_cm = _ilu.module_from_spec(_cspec); _cspec.loader.exec_module(_cm)
for _L in LESSONS:
    _L["more"] = list(_cm.MORE[_L["id"]])
    assert _L["more"], _L["id"]
