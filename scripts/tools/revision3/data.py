# -*- coding: utf-8 -*-
"""Chapter 3 (Unit 3) revision: what each lesson must leave behind.

One record per lesson, read by the deck (slides.py), the booklet
(booklet.py) and the flashcards. The "remember" line is the book's own Key
takeaway; the terms are the book's Key Terms and Point definitions, with
what the Arabic book adds; the traps are statements the book, the quizzes or
the ministry's assessment book mark false (or true); the exam question is
the lesson's own exam-style question, with the marking points written when
that lecture was made (lectures 9-11). Book only: nothing from the Qureo
platform, as in the Chapter 3 exam.
"""

LESSONS = [
    {
        "id": "3-1", "lecture": 9,
        "title": "The Overall Structure of Web Applications",
        "remember": "Frontend shows and collects, backend decides and processes, database stores and retrieves — three tiers cooperating make a web application work.",
        "remember_ar": "الواجهة الأمامية بتعرض وتجمع، والخلفية بتقرر وتعالج، وقاعدة البيانات بتخزّن وترجّع — التلات طبقات مع بعض بيشغّلوا تطبيق الويب.",
        "svg": "TIERS",
        "terms": [
            ("Web application", "an application used through a web browser, with no dedicated software to install (the Arabic book: some can also be installed)", "تطبيق الويب: بيشتغل من المتصفح من غير برنامج نثبّته"),
            ("Frontend", "the screen users see directly; it runs on the browser and accepts user input", "الواجهة الأمامية: الشاشة اللي المستخدم بيشوفها وبيكتب فيها"),
            ("Backend", "the server-side processing users do not see; it processes data and makes decisions", "الواجهة الخلفية: المعالجة على الخادم اللي المستخدم مش شايفها"),
            ("Database", "a system that organizes, stores and manages data, retrieving it when needed", "قاعدة البيانات: بتنظّم وتخزّن وتدير البيانات"),
            ("Three-tier architecture", "frontend, backend and database cooperating; the Arabic book: a simplified teaching model — real applications can differ", "البنية الثلاثية: التلات طبقات بيتعاونوا (نموذج مبسّط)"),
            ("Request flow", "frontend → backend → database, then the data comes back the same way; the backend, not the frontend, asks the database", "مسار الطلب: الخلفية هي اللي بتكلّم قاعدة البيانات، مش الأمامية"),
        ],
        "traps": [
            ("The backend is the part that runs on the browser.", False, "It runs on the server; the frontend runs on the browser."),
            ("A web application operates with the frontend alone.", False, "Frontend, backend and database cooperate."),
            ("In a product search, the frontend searches the database directly.", False, "The backend sends the request to the database."),
            ("A database is a system that organizes, stores and manages data.", True, "The book's definition."),
        ],
        "exam": {"from": (9, "12"), "q": "Explain how the three tiers of a web application cooperate when a user posts a photo on a social media app. Refer to: the role of the frontend, backend, and database.", "marks": 6, "src": "p.58 — Exam-style question [6]"},
    },
    {
        "id": "3-2", "lecture": 10,
        "title": "Web Application Communication Methods",
        "remember": "Client requests, server responds — over HTTP/HTTPS, with a method (GET/POST), a status code, and often an API returning JSON.",
        "remember_ar": "العميل بيطلب والخادم بيرد — عن طريق HTTP أو HTTPS، بطريقة (GET أو POST)، وكود حالة، وغالبًا API بيرجّع بيانات JSON.",
        "svg": "CLIENTSERVER",
        "terms": [
            ("Client", "the side that requests data or processing from the server: web browsers and smartphone apps", "العميل: اللي بيطلب، زي المتصفح والتطبيق"),
            ("Server", "the side that receives requests, processes them and returns responses", "الخادم: بيستقبل الطلب ويعالجه ويرد"),
            ("HTTP", "the protocol for exchanging data between clients and servers", "HTTP: بروتوكول تبادل البيانات بين العميل والخادم"),
            ("HTTPS", "HTTP with TLS encryption, so the content is not easily read; the Arabic book: it also protects integrity and authenticates the server", "HTTPS: HTTP مع تشفير TLS"),
            ("HTTP method", "says what is wanted: GET retrieves data, POST sends data", "طريقة HTTP: GET بيجيب، POST بيبعت"),
            ("Status code", "the result of the request: 200 success, 404 not found, 500 server error (a 500 alone does not say the detailed cause)", "كود الحالة: 200 نجاح، 404 مش موجود، 500 خطأ في الخادم"),
            ("API", "a system for exchanging data between different pieces of software", "واجهة برمجة التطبيقات: تبادل البيانات بين برامج مختلفة"),
            ("JSON", "a data format easy for humans to read and for computers to process: keys and values", "JSON: صيغة بيانات سهلة، مفاتيح وقيم"),
        ],
        "traps": [
            ("The GET method is for sending data to the server.", False, "GET retrieves; POST sends."),
            ("Status code 404 indicates that the page is not found.", True, "404: the URL does not exist."),
            ("Status code 500 means the request was processed successfully.", False, "500 is a server error; 200 is success."),
            ("A login form can safely send passwords over plain HTTP.", False, "HTTPS encrypts them, so they are not easily read."),
        ],
        "exam": {"from": (10, "12"), "q": "Explain what happens, step by step, when a browser requests a web page and the server responds. Refer to: client, request, HTTP method, response, status code.", "marks": 6, "src": "p.65 — Exam-style question [6]"},
    },
    {
        "id": "3-3", "lecture": 11,
        "title": "Fundamentals of Frontend Technology",
        "remember": "HTML structures, CSS styles, JavaScript behaves — and semantic HTML, responsive design, and frameworks make a modern frontend meaningful, adaptable, and efficient.",
        "remember_ar": "HTML للبنية، و CSS للشكل، و JavaScript للسلوك — والـ HTML الدلالي والتصميم المتجاوب والأطر بيخلّوا الواجهة الحديثة واضحة ومرنة وأسرع في التطوير.",
        "svg": "LAYERS",
        "terms": [
            ("HTML", "defines the structure (skeleton): headings, paragraphs, images, links", "HTML: البنية — العناوين والفقرات والصور واللينكات"),
            ("CSS", "specifies the appearance: colours, layout, size, fonts", "CSS: الشكل — الألوان والتخطيط والخطوط"),
            ("JavaScript", "adds behaviour and interactivity, e.g. updating only part of the screen", "JavaScript: السلوك والتفاعل"),
            ("Semantic HTML", "tags that say what each part means: header, nav, main, footer", "HTML الدلالي: tags بتقول كل جزء معناه إيه"),
            ("Accessibility", "screen readers understand the page's structure, so it reaches users with visual impairments", "إمكانية الوصول: قارئ الشاشة يفهم الصفحة"),
            ("SEO", "search engines understand the content more easily; the Arabic book: it helps, but does not guarantee a higher ranking", "تحسين محركات البحث: بيساعد، بس مش بيضمن الترتيب"),
            ("Responsive design", "the layout adjusts automatically to the screen size: one page for PC, tablet and phone; mobile-first designs for small screens first", "التصميم المتجاوب: صفحة واحدة لكل الشاشات"),
            ("Framework", "ready-made functions and parts for efficient development: React (the Arabic book: a library), Vue, Next.js (built on React)", "الإطار: أجزاء جاهزة تسرّع التطوير"),
        ],
        "traps": [
            ("CSS is a technology that adds behaviour to a web page.", False, "CSS is appearance; behaviour is JavaScript."),
            ("Using semantic HTML guarantees a page the top place in search results.", False, "It helps search engines understand the page; no guarantee."),
            ("Responsive design means building a separate website for each device.", False, "One page whose layout adapts to every screen."),
            ("With a framework, developers need not write all the code from scratch.", True, "Ready-made functions and parts."),
        ],
        "exam": {"from": (11, "14"), "q": "Explain how HTML, CSS, and JavaScript each contribute to a library page that lists books, is styled, and filters the results as the user types. Refer to: structure, appearance, behavior.", "marks": 6, "src": "p.71 — Exam-style question [6]"},
    },
]

QUICK = [
    ("Which tier stores user information and order history?", "The database."),
    ("Login authentication happens in which tier?", "The backend."),
    ("Which HTTP method sends a login form?", "POST."),
    ("A browser gets status code 404. What does it mean?", "Page not found: the URL does not exist."),
    ("What does HTTPS add to HTTP?", "TLS encryption, so the content is not easily read."),
    ("Which data format do APIs often use?", "JSON: keys and values."),
    ("The semantic tag for a page&#8217;s menu?", "&lt;nav&gt;."),
    ("One page whose layout fits a phone, a tablet and a PC is called&#8230;", "Responsive design."),
]

EXAM_TIPS = [
    ("Know the definition word for word", "MCQ options often swap two terms from the same lesson: frontend and backend, GET and POST, HTML and CSS.", "احفظ التعريف بالنص — الاختيارات بتبدّل مصطلحين."),
    ("One mark, one point", "A [6]-mark answer needs about six separate points. Use each term the question asks for, and explain it.", "سؤال الـ 6 درجات محتاج حوالي 6 نقط منفصلة."),
    ("Tell the request in order", "User → frontend → backend → database, and back; client → request with a method → server → response with a status code.", "احكي مسار الطلب بالترتيب، رايح وراجع."),
    ("Name the role, then an example", "For HTML, CSS and JavaScript: say what each one does (structure, appearance, behaviour), then show it on the page in the question.", "قول دور كل تقنية، وبعدين مثال من الصفحة اللي في السؤال."),
]


# the exam questions' marking points, copied from each lecture's answer key
# (lectureN/_teacher/exercises.json), so this file stands alone
POINTS = {
 "3-1": [
  "The frontend collects the photo and caption on the post screen",
  "The frontend sends them to the backend",
  "The backend processes the request and decides the audience",
  "The backend sends the data to the database",
  "The database stores the post data",
  "The result returns to the frontend, which displays the post"
 ],
 "3-2": [
  "The browser is the client and sends a request",
  "The request carries an HTTP method, e.g. GET to retrieve",
  "The server receives and processes the request",
  "The server returns a response",
  "The response carries a status code",
  "200 success / 404 not found / 500 server error, and the browser shows the page"
 ],
 "3-3": [
  "HTML: the structure",
  "e.g. the list of books and the search box",
  "CSS: the appearance",
  "e.g. colours, fonts, layout of the list",
  "JavaScript: the behaviour",
  "e.g. filtering the list as the user types"
 ]
}


# "also on the exam": what the takeaways, cards and traps leave out, lesson
# by lesson -- the same checked items the term revision shows, kept in one
# place (scripts/tools/revisionall/checklist.py; from a check against the
# textbook and the assessment book, 2026-12-30)
import importlib.util as _ilu, os as _os
_cspec = _ilu.spec_from_file_location(
    "revmore3", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "revisionall", "checklist.py"))
_cm = _ilu.module_from_spec(_cspec); _cspec.loader.exec_module(_cm)
for _L in LESSONS:
    _L["more"] = list(_cm.MORE[_L["id"]])
    assert _L["more"], _L["id"]
