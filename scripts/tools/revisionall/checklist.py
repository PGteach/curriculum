# -*- coding: utf-8 -*-
"""Also on the exam: what the term revision's takeaways, flashcards and traps
leave out, lesson by lesson.

Added 2026-12-30 after a line-by-line check of the term revision against the
ministry's English textbook (lessons 1-1 to 4-4) and its Arabic assessment
book: before this, the revision fully covered only about 44% of what the
assessment book asks. Each item is a question the exam asks (English, then
the Arabic way it is asked) and its answer, taken from the textbook page in
`src`. "assessment book" marks the few answers only that book gives.

data.py attaches MORE[lesson] to each lesson; the deck and the booklet show
them after the chapter's exam traps. The four chapter revisions read this
same file (scripts/tools/revisionK/data.py), so each one shows its own
lessons' items after each lesson's traps: one list, never two copies.
"""

MORE = {
    # ------------------------------------------------------------ Chapter 1
    "1-1": [
        ("The five stages of IT, in order?", "مراحل تطور تكنولوجيا المعلومات الخمسة بالترتيب؟",
         "1940s-60s computers (ENIAC, vacuum tubes; military and science) &#8594; 1970s-80s personal computers &#8594; "
         "1990s the Internet and the Web (email) &#8594; 2000s smartphones (mobile Internet) &#8594; 2010s cloud computing (big data and AI).", "p.5"),
        ("Is Moore&#8217;s Law a law of physics?", "هل قانون مور قانون فيزيائي؟",
         "No: an empirical observation. Shrinking transistors now meets physical limits &#8212; quantum tunneling (electrons slip "
         "through barriers) and leakage current. Answers: parallel processing on many cores, and quantum computers.", "pp.5-6"),
        ("The five social changes?", "التغيرات الاجتماعية الخمسة؟",
         "SNS (connect, post, share); e-commerce (buying and selling online, e.g. Amazon, eBay); remote work (from home over "
         "the Internet); online learning; cashless payment (e-money, QR codes, cards, mobile apps).", "p.6"),
        ("The three emerging technologies?", "التقنيات الناشئة التلاتة؟",
         "Autonomous driving, AR/VR, and quantum computing.", "p.7"),
        ("What is edge computing, and why does a self-driving car need it?", "يعني إيه الحوسبة الطرفية، وليه العربية الذاتية محتاجاها؟",
         "Processing camera and sensor data on the device itself instead of sending it to the cloud: a delay of even 0.1 seconds "
         "can cause an accident.", "p.7"),
        ("Quantum computing: bit or qubit?", "الحوسبة الكمية: البت والكيوبت؟",
         "It uses the principles of quantum mechanics. A classical bit holds one state; a qubit uses superposition "
         "(0 and 1 at once).", "p.7"),
    ],
    "1-2": [
        ("What is a neural network?", "يعني إيه الشبكة العصبية؟",
         "A model inspired by the nerve cells (neurons) of the human brain: by connecting many components it learns from "
         "data and makes complex judgments. It is the core of deep learning.", "p.14"),
        ("Layers and hidden layers?", "الطبقات والطبقات المخفية؟",
         "Units are arranged in layers whose connection weights change during training; hidden layers sit between the "
         "input layer and the output layer.", "assessment book"),
        ("Is today&#8217;s AI general?", "هل الذكاء الاصطناعي النهارده عام؟",
         "No: today&#8217;s AI is narrow &#8212; expert at one task only.", "p.13"),
        ("Generative AI: its benefit and its risk?", "ميزة الذكاء الاصطناعي التوليدي وخطره؟",
         "Benefit: speed. Risk: hallucination &#8212; plausible but wrong text. So never hand its output in as it is: check "
         "it against reliable sources.", "pp.16-17"),
        ("A farmer&#8217;s crop-photo AI: what does it learn from, and why can it be wrong?", "ذكاء اصطناعي لصور المحاصيل: بيتعلم من إيه، وليه ممكن يغلط؟",
         "From labelled photos of healthy and diseased crops; it can misjudge cases it rarely saw in its data.", "pp.14, 17"),
    ],
    "1-3": [
        ("Recommendation system?", "نظام التوصية؟",
         "Predicts what you like from your past behaviour data (YouTube, Amazon, Spotify).", "p.20"),
        ("Voice assistant?", "المساعد الصوتي؟",
         "Recognises your voice, understands the command and carries it out (Siri, Google Assistant).", "p.20"),
        ("Machine translation, and face recognition?", "الترجمة الآلية، والتعرف على الوجه؟",
         "Machine translation translates text automatically (Google Translate, DeepL). Face recognition detects and "
         "identifies faces in photos (unlocking a smartphone).", "p.20"),
        ("AI in four industries?", "الذكاء الاصطناعي في أربع صناعات؟",
         "Healthcare: image diagnosis (X-ray, CT), drug discovery. Agriculture: harvest timing, pests and diseases. "
         "Manufacturing: quality inspection, predictive maintenance. Logistics: delivery routes.", "p.21"),
        ("What is AI good at (three)?", "الذكاء الاصطناعي شاطر في إيه (تلاتة)؟",
         "Finding and classifying patterns in complex data; recognising and generating images, audio and text; "
         "probabilistic prediction from data.", "p.21"),
        ("What needs caution (seven)?", "إيه اللي محتاج حذر (سبعة)؟",
         "Ethical judgments (may discriminate); personal information and privacy; final decisions (who is responsible); "
         "biased training data; hallucination; copyright when copyrighted works are training data; the black box.", "p.21"),
    ],
    "1-4": [
        ("Two examples of algorithmic bias?", "مثالين على التحيز الخوارزمي؟",
         "A hiring AI that rates one gender unfairly; a face-recognition AI that misidentifies some ethnic groups more often.", "p.27"),
        ("Bias from the design, not the data?", "تحيز من التصميم مش من البيانات؟",
         "A poor choice of variables, a proxy variable that indirectly stands in for a protected attribute, or the model design.", "p.27"),
        ("What is training data?", "يعني إيه بيانات التدريب؟",
         "The examples an AI learns its patterns from before it is used; their quality directly shapes its output.", "assessment book"),
        ("Two privacy issues?", "مشكلتين في الخصوصية؟",
         "Surveillance through face recognition (cameras in public places identify and track people); mass collection and "
         "analysis of online behaviour data.", "p.28"),
        ("Why is a black box a problem?", "ليه الصندوق الأسود مشكلة؟",
         "When you cannot see how the AI decided, you cannot verify whether the result is right; explainable AI (XAI) "
         "tries to show the reasons.", "p.28"),
        ("Responsibility or accountability?", "المسؤولية ولا المساءلة؟",
         "Responsibility: who is to blame when an AI judges wrongly &#8212; developer, user or operator; not settled yet. "
         "Accountability: being answerable for, and able to explain, the AI&#8217;s decisions.", "p.28"),
        ("What do the four principles mean?", "معنى المبادئ الأربعة؟",
         "Fairness: no unjust discrimination against any person or group. Transparency: show how decisions are made. "
         "Privacy protection: handle personal data properly. Accountability: answer for the decisions.", "p.28"),
    ],
    # ------------------------------------------------------------ Chapter 2
    "2-1": [
        ("What is the HTTPS set-up procedure called?", "اسم خطوات إنشاء اتصال HTTPS؟",
         "The TLS handshake.", "p.34"),
        ("Which three threats does HTTPS stop?", "HTTPS بيمنع أنهي تلات تهديدات؟",
         "Eavesdropping (encryption), tampering (it detects changes) and impersonation (it verifies the partner).", "p.34"),
        ("What does the browser check on a certificate?", "المتصفح بيتأكد من إيه في الشهادة؟",
         "That it is valid, that it chains up to a trusted certificate authority, and that its domain name matches the site.", "assessment book"),
        ("What is a session key?", "يعني إيه مفتاح الجلسة؟",
         "The common key made for one connection; after the handshake the data flows with fast common-key encryption.", "assessment book"),
        ("Non-repudiation?", "عدم الإنكار؟",
         "The sender cannot later deny having sent the data. A digital signature gives it: the private key signs, the "
         "public key verifies.", "pp.34, 36"),
        ("The three factors, with examples?", "عوامل المصادقة التلاتة بأمثلة؟",
         "Knowledge (password, PIN); possession (one-time password, SMS code, smart card, phone notification); "
         "biometric (fingerprint, face).", "p.35"),
        ("Why does a second factor help?", "ليه العامل التاني مفيد؟",
         "With one factor, breaking it gives access. With two, a leaked password alone is useless: the other factor "
         "(e.g. the phone) still blocks the login.", "p.35"),
        ("2FA or MFA?", "المصادقة الثنائية ولا متعددة العوامل؟",
         "2FA: exactly two factors from two different categories. MFA: two or more. Two passwords are one factor "
         "(two-step), not MFA.", "assessment book; p.37"),
        ("Real examples of MFA?", "أمثلة حقيقية؟",
         "Online banking: password + one-time password. Social media: password + SMS. Company laptop: smart card "
         "(possession) + fingerprint (biometric).", "p.35"),
        ("Online shopping: how do the technologies combine?", "الشراء أونلاين: التقنيات بتشتغل مع بعض إزاي؟",
         "HTTPS hides the content; the certificate proves the real shop; MFA stops unauthorized logins; a digital "
         "signature detects tampering. Four threats handled together, not by one technology.", "pp.35-36"),
        ("Are TLS and 2FA absolute protection?", "هل TLS والمصادقة الثنائية حماية مطلقة؟",
         "No. They lower the risk; they do not make protection absolute or the content trustworthy.", "assessment book"),
        ("Is that how today&#8217;s TLS shares the common key?", "هل ده نفس اللي TLS الحالي بيعمله عشان يتبادل المفتاح المشترك؟",
         "No. Encrypting the common key with the server&#8217;s public key is one way to share it; current versions of TLS "
         "use Diffie-Hellman key agreement instead.", "p.34"),
    ],
    "2-2": [
        ("A firewall rule, as an example?", "مثال على قاعدة جدار ناري؟",
         "Allow access to the web server, but deny direct outside access to the database server.", "p.42"),
        ("Why use a VPN on public Wi-Fi?", "ليه VPN على واي فاي عام؟",
         "The traffic is encrypted inside a tunnel, so the risk of eavesdropping drops even on public Wi-Fi.", "p.42"),
        ("Why a DMZ?", "ليه DMZ؟",
         "Servers that face the outside (web, mail) sit apart from the internal network, so even if one is attacked, "
         "the internal network is protected.", "p.42"),
        ("The four layers of defense in depth?", "طبقات الدفاع في العمق الأربعة؟",
         "1 Network entry: firewall. 2 Communication path: VPN. 3 Server placement: DMZ. 4 Endpoints: antivirus and "
         "operating-system updates.", "p.43"),
        ("Traditional (perimeter) security, and why it is not enough?", "الأمن التقليدي (المحيط)، وليه مبقاش كفاية؟",
         "It guards a boundary: inside is safe, outside is dangerous. Cloud services and remote work blurred that "
         "boundary, so guarding it alone is not enough.", "p.43"),
        ("Zero trust?", "انعدام الثقة (Zero trust)؟",
         "Trust no communication, even from inside the organization: check identity and access permissions every time.", "p.43"),
        ("Why layers at all?", "ليه طبقات أصلاً؟",
         "If one layer is broken, the next still protects: no single measure is enough.", "p.43"),
    ],
    "2-3": [
        ("What counts as a security incident?", "إيه اللي يعتبر حادثة أمنية؟",
         "An event that harms confidentiality, integrity or availability, or breaks a security policy &#8212; actual "
         "damage from a security problem.", "p.49; assessment book"),
        ("The three incident types?", "أنواع الحوادث التلاتة؟",
         "Information leak (data gets out); data tampering (changed without permission); service outage (an attacked "
         "server stops the service).", "p.49"),
        ("Preparation and detection mean?", "معنى الاستعداد والاكتشاف؟",
         "Preparation: set up response procedures and teams in advance. Detection: discover and confirm that an "
         "incident has happened.", "p.49"),
        ("Recovery and the last stage mean?", "معنى التعافي والمرحلة الأخيرة؟",
         "Recovery: return systems to normal, e.g. from a clean backup. Prevention of recurrence (lessons learned and "
         "improvement): analyse the cause so it does not happen again.", "p.49"),
        ("Why remove the cause before recovering &#8212; and is the order rigid?", "ليه نشيل السبب قبل التعافي، وهل الترتيب ثابت؟",
         "Recover without removing the cause and the same incident happens again. In practice stages can overlap, and a "
         "team may step back.", "p.50; assessment book"),
        ("Impact and likelihood?", "التأثير والاحتمال؟",
         "Impact: how much damage if the risk happens. Likelihood: how probable it is. Risk size = impact &#215; likelihood.", "p.50"),
        ("Which risks first?", "نبدأ بأنهي مخاطر؟",
         "High impact and high likelihood first, because not every risk can be handled at once. A large impact with a low "
         "likelihood is a medium risk.", "p.50; assessment book"),
        ("Case: ransomware has just been found &#8212; files encrypted, staff locked out. What comes next, in order?",
         "حالة: لسه مكتشفين فيروس فدية شفّر الملفات وقفل الدخول. إيه الخطوات الجاية بالترتيب؟",
         "Preparation and detection are done. Containment: limit the damage (e.g. disconnect the infected computers) so it "
         "cannot spread. Eradication: remove the ransomware. Recovery: restore clean files from backup. Prevention of "
         "recurrence: find how it got in and stop it happening again. Not &#8220;restore from backup at once&#8221;: "
         "recover before removing the cause and it happens again.", "pp.49-50, 52"),
    ],
    # ------------------------------------------------------------ Chapter 3
    "3-1": [
        ("What is a web application? Examples?", "يعني إيه تطبيق ويب؟ أمثلة؟",
         "One you use through a browser, with no software to install: YouTube, Amazon, Gmail, Google Maps.", "p.56"),
        ("Video sharing: what does each tier do?", "موقع فيديو: كل طبقة بتعمل إيه؟",
         "Frontend: playback and search screens. Backend: picks recommended videos, counts views. Database: videos, "
         "users, viewing history.", "p.57"),
        ("SNS: what does each tier do?", "التواصل الاجتماعي: كل طبقة بتعمل إيه؟",
         "Frontend: timeline and post screens. Backend: decides who sees a post, push notifications. Database: posts, "
         "follow relationships, messages.", "p.57"),
        ("Online shop: what does each tier do?", "متجر أونلاين: كل طبقة بتعمل إيه؟",
         "Frontend: product list, cart, orders. Backend: checks stock, runs payment. Database: products, order history, "
         "customers.", "p.57"),
        ("A product search, in six steps?", "البحث عن منتج في ست خطوات؟",
         "Frontend takes the keywords &#8594; sends them to the backend &#8594; backend searches the database &#8594; "
         "database returns the matches &#8594; backend organizes and returns them &#8594; frontend shows them.", "p.57"),
        ("What changes from one service to the next?", "إيه اللي بيتغير من خدمة للتانية؟",
         "Only each tier&#8217;s jobs: every service uses the same three tiers, cooperating.", "pp.57, 60"),
        ("Case: a clinic&#8217;s booking page opens, but no free slots appear. Which tier works, which has failed?",
         "حالة: صفحة الحجز بتفتح بس مفيش مواعيد فاضية بتظهر. أنهي طبقة شغالة وأنهي باظت؟",
         "The frontend works: the page opens and shows. The fault is behind it: the backend, which checks which slots are "
         "free, or the database it reads them from. Frontend shows and collects; backend decides and processes; database "
         "stores and retrieves.", "p.59"),
    ],
    "3-2": [
        ("What is HTTP?", "يعني إيه HTTP؟",
         "The protocol for exchanging data between clients (browsers, apps) and servers.", "p.63"),
        ("Why do login pages use HTTPS?", "ليه صفحات الدخول بتستخدم HTTPS؟",
         "It adds TLS encryption, so third parties cannot read the password. Its URLs begin with https://.", "pp.63, 66"),
        ("GET and POST, with examples?", "GET و POST بأمثلة؟",
         "GET retrieves: show a page, get search results. POST sends: login details, a form&#8217;s contents.", "p.64"),
        ("What does an API do in a web app?", "الـ API بيعمل إيه في تطبيق الويب؟",
         "The frontend asks the backend for data through an API (e.g. a weather API returns the forecast).", "pp.64, 66"),
        ("What is JSON?", "يعني إيه JSON؟",
         "JavaScript Object Notation: a text format easy for people to read and computers to process, made of keys and "
         "values (objects and arrays).", "p.64; assessment book"),
        ("Request and response, step by step?", "الطلب والاستجابة خطوة بخطوة؟",
         "The client sends a request with an HTTP method; the server processes it and returns a response with a status "
         "code (200 success, 404 not found, 500 server error).", "p.67"),
    ],
    "3-3": [
        ("What do CSS and JavaScript each do?", "CSS و JavaScript كل واحد بيعمل إيه؟",
         "CSS: colours, layout, size, fonts. JavaScript: responds when buttons are pressed, updates part of the screen, "
         "checks what was typed in a form.", "pp.69, 74"),
        ("What does each semantic tag mark?", "كل وسم دلالي بيحدد إيه؟",
         "&lt;header&gt; the top, &lt;nav&gt; navigation, &lt;main&gt; the body, &lt;footer&gt; the bottom.", "p.70"),
        ("Two benefits of semantic HTML?", "فايدتين للـ HTML الدلالي؟",
         "Accessibility (screen readers understand the structure) and SEO (search engines understand the content). "
         "It does not make the page faster.", "pp.70, 72"),
        ("Mobile-first, and why?", "تصميم الموبايل أولاً، وليه؟",
         "Design for small screens first, because most visits now come from smartphones.", "p.70"),
        ("What is a framework?", "يعني إيه إطار عمل (Framework)؟",
         "Ready-made common functions and parts, so developers do not write all the code from scratch.", "p.70"),
        ("React, Vue, Next.js?", "React و Vue و Next.js؟",
         "React (by Meta): updates only part of the screen efficiently; suits large apps. Vue: simple; build step by "
         "step from small features. Next.js: built on React, shows pages faster.", "p.70"),
        ("HTML, CSS or JavaScript?", "HTML ولا CSS ولا JavaScript؟",
         "Headings, paragraphs, images, links &#8594; HTML. Text colour, size, background &#8594; CSS. Updating part "
         "of the screen, checking a form &#8594; JavaScript.", "p.74"),
    ],
    # ------------------------------------------------------------ Chapter 4
    "4-1": [
        ("Radio?", "الراديو؟",
         "Audio only: heard almost anywhere, even while doing other things; one-way.", "p.76"),
        ("One-way or two-way?", "اتجاه واحد ولا اتجاهين؟",
         "One-way: from sender to receiver only (TV, radio, newspaper). Two-way: users respond and share (SNS). A website "
         "is basically one-way, two-way through forms and comments.", "p.76"),
        ("Five strengths of a website?", "خمس مميزات للموقع؟",
         "Text, images and video combined; updated any time; reached from almost anywhere; two-way through forms and "
         "comments; needs only a browser, no app.", "pp.76-77"),
        ("Three constraints of a website?", "تلات قيود للموقع؟",
         "It needs an Internet connection; it reaches only users who actively visit; its speed depends on the user&#8217;s "
         "device and network.", "p.77"),
        ("Which medium for which purpose?", "أنهي وسيلة لأنهي هدف؟",
         "Many people at once: TV. Detailed information: a website. Fast spreading: SNS. Specific people directly: email "
         "or direct messages.", "p.77"),
        ("How do media work together?", "الوسائل بتشتغل مع بعض إزاي؟",
         "e.g. a TV advert sends viewers to a website, and the website encourages sharing on SNS.", "p.77"),
        ("An audience with no home Internet?", "جمهور معندوش إنترنت في البيت؟",
         "A website alone misses them (it needs a connection and must be looked for): use print, radio or TV, which "
         "reach them.", "pp.78-79"),
    ],
    "4-2": [
        ("Why make a persona?", "ليه نعمل شخصية افتراضية (Persona)؟",
         "The team designs for one specific user&#8217;s needs instead of personal assumptions, so the design does not drift.", "p.82"),
        ("Why the wireframe before colours?", "ليه الـ wireframe قبل الألوان؟",
         "Colours first turn the discussion into taste; fixing the placement and priority of information first helps "
         "everyone agree.", "p.82"),
        ("The four CRAP principles?", "مبادئ CRAP الأربعة؟",
         "Contrast: make the most important stand out (big bold heading, accent buy button). Repetition: the same styles "
         "throughout, consistent. Alignment: line things up for order. Proximity: group related items (photo, name, price).", "p.83"),
        ("Contrast: one rule to keep?", "التباين: قاعدة مهمة؟",
         "Keep text readable, and do not rely on colour alone.", "assessment book"),
        ("Alignment on an Arabic page?", "المحاذاة في صفحة عربي؟",
         "Right to left, with consistent rules and a grid.", "assessment book"),
        ("Usability and accessibility?", "سهولة الاستخدام وإمكانية الوصول؟",
         "Usability: how easily users can use the site. Accessibility: usable by a wide range of people. Improving both "
         "is a goal of user-centered design.", "pp.84, 86"),
        ("Give an example of a persona.", "اكتب مثال على شخصية المستخدم (Persona).",
         "e.g. a person in their 30s, an office worker, who wants to compare products on a smartphone during the commute "
         "and get information in a short time &#8212; age, occupation, purpose and challenge.", "p.82"),
    ],
    "4-3": [
        ("Usability testing and interviews?", "اختبار سهولة الاستخدام والمقابلات؟",
         "Usability testing watches real use to find hard-to-use points; interviews hear users&#8217; needs and "
         "complaints. Both are qualitative.", "p.89"),
        ("Web analytics?", "تحليلات الويب؟",
         "Analysing how a site is used with numbers (page views, time, bounce rate, CVR): the main quantitative method, "
         "with A/B testing.", "p.89"),
        ("What is PV?", "يعني إيه PV؟",
         "Page views: the total number of times pages were viewed &#8212; repeat views count, so it is not the number of people.", "p.90"),
        ("What do bounce rate and CVR tell you?", "معدل الارتداد ومعدل التحويل بيقولوا إيه؟",
         "Bounce rate: whether the content met visitors&#8217; expectations. CVR: the site&#8217;s contribution to results "
         "(purchases, sign-ups).", "p.90"),
        ("High PV but low CVR?", "PV عالي و CVR واطي؟",
         "People arrive but do not act. Numbers show where to look, not why: ask users.", "p.92"),
        ("The three heuristics?", "القواعد الإرشادية التلاتة؟",
         "Consistency: design and controls the same everywhere. Error prevention: mistakes are hard to make. Visibility "
         "of system status: e.g. a loading indicator, input error messages.", "p.90"),
    ],
    "4-4": [
        ("Design thinking and its five steps?", "التفكير التصميمي وخطواته الخمسة؟",
         "Solving problems from the user&#8217;s perspective: Empathize (understand needs), Define (clarify the problem), "
         "Ideate (many ideas), Prototype (a quick, testable draft), Test (users try it, give feedback).", "pp.97, 100"),
        ("Do the five steps run one way?", "الخطوات بتمشي في اتجاه واحد؟",
         "No: test results can send you back to Empathize or Define.", "p.97"),
        ("Why change only one element in an A/B test?", "ليه نغير عنصر واحد بس في اختبار A/B؟",
         "If several change at once, you cannot tell which change made the difference.", "p.98"),
        ("How is an A/B test set up?", "اختبار A/B بيتعمل إزاي؟",
         "Visits are split at random between A and B; the metric is chosen in advance; decide only after enough data "
         "(e.g. a red against a blue buy button).", "pp.97-98; assessment book"),
        ("Where else is PDCA used?", "PDCA بيتستخدم فين كمان؟",
         "In business improvement and quality management, not just websites.", "p.96"),
        ("PDCA for another goal, e.g. more completed forms?", "PDCA لهدف تاني، زي إكمال الاستمارات؟",
         "Plan: set a measurable goal and one change. Do: make it. Check: measure the completion rate. Act: keep it if "
         "it worked, otherwise try another change &#8212; and repeat.", "p.96; assessment book"),
    ],
}
