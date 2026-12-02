# -*- coding: utf-8 -*-
"""Write lecture11/_teacher/chapter3-exam.json: the Chapter 3 exam.

    python scripts/tools/chapter3_exam_data.py && python scripts/build_chapter3_exam.py

Unit 3, Web Applications, lessons 3-1 to 3-3 -- the school book and the
ministry's assessment book only; nothing from the Qureo platform. Every item
is from the textbook's own questions or the ministry's assessment book for
the first term, and says which in `src`. Ministry items are translated into
the textbook's English. Nothing is invented. Options are written
correct-first; `pos` is the letter it is printed at.
"""
import io, json

LEVELS = [
    {"name": "Level 1 · Remember", "nameAr": "المستوى الأول — التذكر"},
    {"name": "Level 2 · Understand", "nameAr": "المستوى التاني — الفهم"},
    {"name": "Level 3 · Apply and analyse", "nameAr": "المستوى التالت — التطبيق والتحليل"},
]

def q(level, lesson, text, opts, src):
    return {"level": level, "lesson": lesson, "q": text, "o": opts, "src": src}

MCQ = [
    # ================= level 0 · recall =================
    q(0, "3-1", "What is the term for an application used through a web browser, without installing dedicated software?",
      ["A web application", "A database", "A framework", "An API"],
      "Book p.56 — Point 1(1); p.58 Try 1(1)"),
    q(0, "3-1", "A web application is usually built from:",
      ["Three tiers", "Two tiers", "One single tier", "Many unconnected programs"],
      "Ministry assessments, lesson 3-1, period 1, MCQ 1; Book p.56 Point 2(1)"),
    q(0, "3-1", "Which tier displays the screens and collects the user's data and actions?",
      ["The frontend", "The backend", "The database", "The processing server"],
      "Ministry assessments, lesson 3-1, period 1, MCQ 2; Book p.56 Point 2(1)"),
    q(0, "3-2", "In web applications, the client is:",
      ["The program or device that sends requests", "The server that processes the requests",
       "The database that stores the data", "The rules used for communication"],
      "Ministry assessments, lesson 3-2, period 1, MCQ 1; Book p.63 Point 1(1)"),
    q(0, "3-2", "Which status code means that the request was processed successfully?",
      ["200", "404", "500", "302"],
      "Ministry assessments, lesson 3-2, weekly model B, MCQ 1; Book p.64 Point 3(2)"),
    q(0, "3-2", "Which text format represents structured data with objects and arrays, and is easy for people and computers to read?",
      ["JSON", "HTML", "CSS", "SQL"],
      "Ministry assessments, lesson 3-2, weekly model C, MCQ 3; Book p.64 Point 4(3)"),
    q(0, "3-3", "Which technology is used to build the basic structure (skeleton) of a web page?",
      ["HTML", "CSS", "JavaScript", "SQL"],
      "Ministry assessments, lesson 3-3, weekly model B, MCQ 1; Book p.69 Point 1(1)"),
    q(0, "3-3", "All of these are semantic HTML elements EXCEPT:",
      ["<E-mail>", "<header>", "<main>", "<footer>"],
      "Ministry assessments, lesson 3-3, period 1, MCQ 2; Book p.70 Point 2(1)"),
    q(0, "3-3", "The <nav> element in HTML is used for:",
      ["Navigating between the parts of the site", "Showing the main content",
       "Showing the main title", "Showing the footer"],
      "Ministry assessments, lesson 3-3, weekly model B, MCQ 2; Book p.70 Point 2(1)"),

    # ================= level 1 · understand =================
    q(1, "3-1", "In a social network, storing post data, follow relationships and messages is the function of:",
      ["The database", "The frontend", "The backend", "The communication network"],
      "Ministry assessments, lesson 3-1, period 1 home tasks, MCQ 2; Book p.57 Point 4"),
    q(1, "3-1", "On a video-sharing site, which tier aggregates view counts and selects recommended videos?",
      ["The backend", "The frontend", "The database", "The search screen"],
      "Ministry assessments, lesson 3-1, period 1 home tasks, MCQ 1; Book p.57 Point 4"),
    q(1, "3-1", "When a user searches for a product in an online shop, which tier sends the request to the database?",
      ["The backend", "The frontend", "The database itself", "The browser"],
      "Ministry assessments, lesson 3-1, weekly model A, MCQ 2; Book p.57 Point 3 ③"),
    q(1, "3-2", "What is the main difference between HTTP and HTTPS?",
      ["HTTPS adds TLS encryption to HTTP", "HTTP is always faster than HTTPS",
       "HTTPS does not support POST", "HTTP sends its data as JSON"],
      "Ministry assessments, lesson 3-2, period 2, MCQ 1; Book p.63 Point 2(2)"),
    q(1, "3-2", "Which is usually used to request a web page or search results from the server?",
      ["GET", "POST", "API", "JSON"],
      "Ministry assessments, lesson 3-2, weekly model C, MCQ 2; Book p.64 Point 3(1)"),
    q(1, "3-2", "Which most appropriately describes an API?",
      ["A system for exchanging data between pieces of software", "A technology for adjusting how web pages look",
       "A technology for encrypting data and sending it", "An HTTP method for retrieving data from a server"],
      "Book p.66 — Try 2(2); Ministry assessments, lesson 3-2, period 2 home tasks, MCQ 1"),
    q(1, "3-3", "Responsive design means:",
      ["Adjusting the layout automatically to different screen sizes", "Making the page work only on computers",
       "Using JavaScript to add interactivity", "Making the server respond faster"],
      "Ministry assessments, lesson 3-3, weekly model A, MCQ 3; Book p.70 Point 3(1)"),
    q(1, "3-3", "The Next.js framework is built on:",
      ["React", "Vue", "CSS", "HTML"],
      "Ministry assessments, lesson 3-3, period 2 home tasks, MCQ 2; Book p.70 Point 4(3)"),
    q(1, "3-3", "In responsive design, the \"mobile-first\" approach means designing the page first for:",
      ["Small screens such as phones", "Computer screens", "The server", "Search engines"],
      "Ministry assessments, lesson 3-3, weekly model C, MCQ 3; Book p.70 Point 3(3)"),

    # ================= level 2 · apply and analyse =================
    q(2, "3-1", "On an e-commerce site, which of these belongs to the frontend?",
      ["The cart screen", "Stock checking processing", "Payment processing", "Storage of customer information"],
      "Book p.59 — Try 2(2)"),
    q(2, "3-1", "Which most appropriately describes the three-tier architecture of a web application?",
      ["In response to user actions, the three tiers cooperate to process them",
       "The frontend has the role of storing and managing the data",
       "The backend is the part users work with directly in the browser",
       "The database has the role of displaying the screens to users"],
      "Book p.61 — Exercise 3(2); Ministry assessments, lesson 3-1, weekly models A-C, MCQ 4"),
    q(2, "3-2", "Which combination of status code and meaning is NOT appropriate?",
      ["500 — The request was processed successfully", "200 — The request was processed successfully",
       "404 — Page not found", "500 — A problem occurred on the server side"],
      "Book p.65 — Try 2(1)"),
    q(2, "3-2", "Which operation uses the POST method?",
      ["Submitting the contents of a contact form", "Displaying a web page",
       "Displaying search results", "Loading a list of products"],
      "Book p.67 — Exercise 3(1); Ministry assessments, lesson 3-2, weekly model B, MCQ 2"),
    q(2, "3-3", "Which is NOT an appropriate benefit of using semantic HTML?",
      ["The display speed of the page necessarily becomes faster",
       "Screen readers can correctly understand the page's structure",
       "Search engines can more easily understand the content",
       "Information is easier to convey to users with visual impairments"],
      "Book p.72 — Try 2(1)"),
    q(2, "3-3", "Validating the contents entered into a form is done with which technology?",
      ["JavaScript", "HTML", "CSS", "SQL"],
      "Book p.74 — Exercise 3(1) f"),
]

# Six of each letter, never three of one in a row, and no pattern across
# lessons a guesser could ride.
POS = "CADBDBCADACBBDACDABCADBC"
assert len(POS) == len(MCQ)
for item, p in zip(MCQ, POS):
    item["pos"] = p

ESSAY = [
    {"marks": 2, "lesson": "3-3", "lines": 7,
     "q": "Give two examples of semantic HTML elements, and write the function of each.",
     "model": "<header> is used for the top of the page, and <nav> for navigating between the parts of the site. (Also accepted: <main> for the main content, <footer> for the bottom of the page.)",
     "points": ["One semantic element with its correct function (1)",
                "A second semantic element with its correct function (1)"],
     "src": "Ministry assessments, lesson 3-3, period 2, essay 1; Book p.70 Point 2(1)"},
    {"marks": 3, "lesson": "3-2", "lines": 10,
     "q": "Why should a login page use HTTPS rather than plain HTTP?",
     "model": "With plain HTTP the login data, including the password, travels without encryption, so a third party on the network could read it. HTTPS adds TLS encryption to HTTP, so the content is encrypted and the risk of its being read by third parties is reduced. That is why the login page must use HTTPS.",
     "points": ["Plain HTTP sends the data, such as the password, without encryption (1)",
                "HTTPS adds TLS encryption to HTTP (1)",
                "So third parties cannot easily read the password / the risk of interception is reduced (1)"],
     "src": "Ministry assessments, lesson 3-2, weekly model A, essay 2; Book p.63 Point 2(2) and Pause & Think"},
    {"marks": 3, "lesson": "3-1", "lines": 10,
     "q": "Explain how the three tiers work together to provide a video-sharing service, giving an example of the work of each tier.",
     "model": "The frontend displays the video playback and search screens and receives what the user does. The backend selects the recommended videos and aggregates the view counts. The database stores the video data, the user information and the viewing history. The frontend sends the user's action to the backend, the backend uses the data in the database, and the result comes back to the screen.",
     "points": ["Frontend: e.g. shows the playback and search screens, receives the user's actions (1)",
                "Backend: e.g. selects recommended videos, aggregates view counts (1)",
                "Database: e.g. stores the videos, user information and viewing history (1)"],
     "src": "Ministry assessments, lesson 3-1, period 2 home tasks, essay 2; Book p.57 Point 4"},
    {"marks": 4, "lesson": "3-2", "lines": 12,
     "q": "Explain the difference between a GET request and a POST request, with an example of each.",
     "model": "A GET request retrieves data from the server: for example, displaying a web page or retrieving search results. A POST request sends data to the server: for example, sending login information or submitting the contents of a form.",
     "points": ["GET retrieves data from the server (1)",
                "An example of GET, e.g. displaying a web page or search results (1)",
                "POST sends data to the server (1)",
                "An example of POST, e.g. submitting a login or a form (1)"],
     "src": "Ministry assessments, lesson 3-2, period 1 home tasks, essay 2; Book p.64 Point 3(1)"},
    {"marks": 6, "lesson": "3-3", "lines": 16,
     "q": "Explain how HTML, CSS, and JavaScript each contribute to a library page that lists books, is styled, and filters the results as the user types. Refer to: structure, appearance, behavior.",
     "model": "HTML gives the page its structure: the heading, the search box and the list of books, each with its title and author. CSS gives it its appearance: the colours, fonts and the layout of the list, so it is easy to read. JavaScript gives it its behavior: as the user types in the search box, it checks each book and hides the ones that do not match, updating the list without reloading the page. Each technology has its own role, and together they make the page.",
     "points": ["HTML: the structure (1)",
                "e.g. the list of books and the search box (1)",
                "CSS: the appearance (1)",
                "e.g. colours, fonts, the layout of the list (1)",
                "JavaScript: the behavior (1)",
                "e.g. filtering the list as the user types, without reloading (1)"],
     "src": "Book p.71 — Exam-style question [6]; Ministry assessments, lesson 3-3, weekly model B, essay 1"},
    {"marks": 6, "lesson": "3-1", "lines": 16,
     "q": "Explain how the three tiers of a web application cooperate when a user posts a photo on a social media app. Refer to: the role of the frontend, backend, and database.",
     "model": "The frontend is the screen of the app: it receives the photo and the caption the user enters, and sends them to the backend when the user presses Post. The backend is the processing on the server that the user does not see: it handles the post, decides the audience for it, and controls the notifications. It records the post in the database, which stores the post data, the follow relationships and the messages. The backend then returns the result to the frontend, which displays the new post on the timeline. No tier can do this alone: the post works because the three cooperate, each in its own role.",
     "points": ["Frontend: receives the photo and caption the user enters (1)",
                "The frontend sends them to the backend (1)",
                "Backend: processes the post, e.g. decides its audience, controls notifications (1)",
                "Database: stores the post data (and follow relationships) (1)",
                "The result returns through the backend to the frontend, which displays the post (1)",
                "The three tiers cooperate, each with its own role (1)"],
     "src": "Book p.58 — Exam-style question [6]; Ministry assessments, lesson 3-1, weekly model B, essay 3"},
]

EXAM = {
    "title": "Chapter 3 Exam",
    "unit": "Web Applications",
    "lessons": "Lessons 3-1 to 3-3",
    "minutes": 70,
    "note": "Every item comes from the textbook's own questions (Point, Try, Worked Example, Exercise, exam-style) or the ministry's assessment book for the first term, translated into the textbook's English, and says which in `src`. Nothing from the Qureo platform. Options are written correct-first; `pos` is the printed letter.",
    "levels": LEVELS,
    "mcq": MCQ,
    "essay": ESSAY,
}
io.open("lecture11/_teacher/chapter3-exam.json", "w", encoding="utf-8", newline="\n").write(
    json.dumps(EXAM, ensure_ascii=False, indent=1) + "\n")
print("chapter 3 exam: %d MCQ, %d essays" % (len(MCQ), len(ESSAY)))
