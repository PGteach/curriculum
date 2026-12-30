SLIDES = []
A = SLIDES.append

# a revealed answer to an open question, or a marking point, is stamped with
# a tick (tf-t); a bare "reveal rv" (a cross) is kept for false statements
QA = "reveal rv tf-t"

CS = D.CHAPTERS
SVG = globals()
NUM_AR = {1: "الأول", 2: "التاني", 3: "التالت", 4: "الرابع"}

# 1 title
A(s("dark",
    '<div class="rise eyebrow" id="lectureBadge">Programming &amp; Artificial Intelligence</div>',
    h2("Ready for the term exam?", "font-size:clamp(34px,6vw,86px);max-width:18ch"),
    sub("One revision of the whole term: four chapters, fourteen lessons. For each chapter: the big ideas on one page, its picture, the key terms on flashcards, the exam traps, everything else the exam asks lesson by lesson, and its most likely 6-mark question with the marking points.",
        "max-width:60ch;margin-top:1rem"),
    ar("مراجعة الترم كله: أربع فصول، وأربعتاشر درس. لكل فصل: الأفكار الأساسية في صفحة واحدة، والرسمة، والمصطلحات على كروت، وفخاخ الامتحان، وكل الأسئلة التانية اللي بتيجي في الامتحان درس درس، وسؤال 6 درجات بنقط التصحيح.")))

# 2 how to revise
A(s("",
    eyebrow("How to revise today"),
    h2("Four steps for every chapter", "max-width:24ch"),
    '<div class="rise kit">'
    '<div class="card"><div class="ico">&#127183;</div><div class="role">Step 1</div><h3>Flashcards</h3><p>Say the meaning out loud, then flip. Be honest: &#8220;Not yet&#8221; brings it back.</p></div>'
    '<div class="card"><div class="ico">&#9888;</div><div class="role">Step 2</div><h3>Exam traps</h3><p>True or false? Decide before you tap.</p></div>'
    '<div class="card"><div class="ico">&#10067;</div><div class="role">Step 3</div><h3>Also on the exam</h3><p>Lesson by lesson: answer in your head, then tap to check.</p></div>'
    '<div class="card"><div class="ico">&#128221;</div><div class="role">Step 4</div><h3>Exam question</h3><p>Plan your answer, then reveal the marking points one by one.</p></div>'
    '</div>',
    ar("لكل فصل: كروت المصطلحات — قول المعنى بصوتك وبعدين اقلب. وبعدين فخاخ الامتحان: صح ولا غلط. وبعدين باقي أسئلة الامتحان درس درس: جاوب في دماغك وبعدين اكشف. وفي الآخر سؤال امتحان: خطّط إجابتك وبعدين اكشف نقط التصحيح.")))

# 3 the term at a glance
A(s("",
    eyebrow("The term at a glance"),
    h2("Four chapters, fourteen lessons", "max-width:26ch"),
    '<div class="rise kit">'
    + "".join('<div class="card"><div class="role">Chapter %d</div><h3>%s</h3><p>%s</p></div>'
              % (C["ch"], C["unit"], " &#183; ".join(L["id"] for L in C["lessons"])) for C in CS)
    + '</div>',
    ar(" • ".join(C["unit_ar"] for C in CS))))

for C in CS:
    k = C["ch"]
    # the chapter's divider: its lessons
    A(s("dark",
        '<div class="rise part">%d</div>' % k,
        h2("Chapter %d &#183; %s" % (k, C["unit"]), "max-width:26ch"),
        '<ul class="rise check" style="margin-top:.8rem">'
        + "".join('<li><b>%s</b> &#183; %s</li>' % (L["id"], L["title"]) for L in C["lessons"])
        + '</ul>',
        ar("%s — %d دروس." % (C["unit_ar"], len(C["lessons"])))))
    # the chapter on one page: each lesson's key takeaway
    A(s("",
        eyebrow("Chapter %d &#183; on one page" % k),
        h2("What each lesson leaves behind", "max-width:28ch"),
        '<table class="rise"><tr><th style="width:9%">Lesson</th><th>Remember</th></tr>'
        + "".join('<tr><td><b>%s</b></td><td>%s</td></tr>' % (L["id"], L["remember"]) for L in C["lessons"])
        + '</table>',
        ar(" ".join(L["remember_ar"] for L in C["lessons"]))))
    # the chapter's picture
    A(s("",
        eyebrow("Chapter %d &#183; in one picture" % k),
        h2(C["svg_head"]),
        fig(SVG[C["svg"]]),
        ar("نفس الرسمة اللي اتشرح بيها الدرس %s. اشرح كل جزء فيها بكلامك — وهي اللي هتجاوب بيها سؤال الامتحان الجاي." % C["exam"]["lesson"])))
    # flashcards
    A(s("",
        eyebrow("Chapter %d &#183; key terms &#183; %d cards" % (k, len(C["terms"]))),
        h2("Say it, then flip", "max-width:22ch"),
        cards([t[1:] for t in C["terms"]]),
        ar("قول التعريف بصوت عالي الأول، وبعدين اقلب الكارت. لو عرفته دوس I knew it، ولو لأ دوس Not yet وهيرجعلك تاني.")))
    # exam traps
    A(s("",
        eyebrow("Chapter %d &#183; exam traps" % k),
        h2("True or false?"),
        '<ul class="rise check" style="margin-top:.6rem">'
        + "".join('<li class="reveal rv%s"><b>%s</b> &#183; %s <span class="ans">&#8212; <b>%s</b>: %s</span></li>'
                  % (" tf-t" if ok else "", lid, st, "true" if ok else "false", why) for lid, st, ok, why in C["traps"])
        + '</ul>',
        sub("Decide first, then tap.", "margin-top:.7rem;color:var(--soft)"),
        ar("قرّر الأول صح ولا غلط، وبعدين دوس. الجمل دي من الكتاب وكتاب التقييمات.")))
    # also on the exam: what the cards and traps leave out, lesson by lesson
    # (checklist.py), one slide a lesson, two when it has more than seven
    for L in C["lessons"]:
        items = L["more"]
        parts = [items] if len(items) <= 7 else [items[:-(-len(items) // 2)], items[-(-len(items) // 2):]]
        for j, part in enumerate(parts):
            A(s("",
                eyebrow("Chapter %d &#183; %s &#183; also on the exam%s"
                        % (k, L["id"], " &#183; %d of %d" % (j + 1, len(parts)) if len(parts) > 1 else "")),
                h2(L["title"], "font-size:clamp(22px,3.1vw,42px);max-width:34ch"),
                '<ul class="rise check more">'
                + "".join('<li class="%s"><b>%s</b><span class="qar" lang="ar" dir="rtl">%s</span> '
                          '<span class="ans">&#8212; %s <i class="src">(%s)</i></span></li>' % (QA, q, qa, a, src)
                          for q, qa, a, src in part)
                + '</ul>',
                ar("أسئلة بييجي زيها في الامتحان، من الكتاب وكتاب التقييمات. فكّر في الإجابة الأول، وبعدين دوس تكشفها.")))
    # the chapter's exam question, with its marking points
    ex = C["exam"]
    A(s("",
        eyebrow("Chapter %d &#183; exam-style question &#183; %s &#183; %d marks" % (k, ex["lesson"], ex["marks"])),
        h2("Plan it, then check the points", "max-width:24ch"),
        sub(ex["q"], "max-width:62ch;margin-top:.4rem"),
        '<ul class="rise check plan" style="margin-top:.7rem">'
        + "".join('<li class="%s">Point %d <span class="ans">&#8212; %s</span></li>' % (QA, j + 1, p)
                  for j, p in enumerate(C["points"]))
        + '</ul>',
        sub("Source: %s." % ex["src"], "margin-top:.6rem;color:var(--soft)"),
        ar("اكتب خطة إجابتك في كشكولك الأول، وبعدين اكشف نقط التصحيح واحدة واحدة وقارن.")))

# mixed quick-fire
A(s("",
    eyebrow("All four chapters &#183; quick-fire"),
    h2("Mixed questions"),
    '<ul class="rise check" style="margin-top:.6rem">'
    + "".join('<li class="%s">%s <span class="ans">&#8212; %s</span></li>' % (QA, q, a) for q, a in D.QUICK)
    + '</ul>',
    ar("أسئلة من الفصول الأربعة متلخبطة — زي الامتحان. فكّر وبعدين دوس.")))

# exam habits
A(s("",
    eyebrow("Before the exam"),
    h2("Four habits that score marks", "max-width:24ch"),
    '<table class="rise"><tr><th>Habit</th><th>Why</th></tr>'
    + "".join('<tr><td><b>%s</b></td><td>%s</td></tr>' % (t, w) for t, w, _ in D.EXAM_TIPS)
    + '</table>',
    ar(" ".join(a for _, _, a in D.EXAM_TIPS))))

# checklist
A(s("dark",
    eyebrow("Can you&#8230;?"),
    h2("Your checklist"),
    '<ul class="rise check">'
    + "".join('<li><b>Chapter %d</b> &#8212; define %s.</li>' % (C["ch"], ", ".join(t[1] for t in C["terms"][:5])) for C in CS)
    + '<li>Plan each chapter&#8217;s exam question in about six points.</li>'
    + '</ul>',
    ar("لو تقدر تعمل كل ده، انت جاهز. ولو لأ، ارجع لكروت الفصل ده، أو لمراجعة الفصل نفسه.")))

# QR -- must stay last
A(s("dark",
    eyebrow("Before you go"),
    h2("Exam &#8212; Chapters 1-4 Revision"),
    '<div class="rise qrwrap qrgate" id="qrgate" role="button" tabindex="0" '
    'aria-label="Reveal the exam code">'
    '<div class="qrhide"><b>Exam code hidden</b>'
    '<span>The code appears when your teacher reveals it &#8212; press <kbd>E</kbd></span>'
    '<span class="ar">الكود بيظهر لما المدرّس يعرضه &#8212; اضغط E</span></div>'
    '<img id="qr" alt="QR code linking to the Chapters 1-4 Revision quiz" width="250" height="250">'
    '<div class="txt"><p class="sub">A mixed revision exam on all four chapters, ten questions a chapter, drawn from the four chapter revisions. '
    'At the end it shows you, chapter by chapter, which parts to read again.</p>'
    '<p class="sub mono" style="margin-top:.7rem;font-size:clamp(12px,1.3vw,17px)">'
    '<a id="quizLink" href="../quiz/"></a></p></div>'
    '</div>',
    ar("امتحان مراجعة على الفصول الأربعة. في الآخر هيوضحلك انت ضعيف في أنهي فصل بالظبط.")))
