# ------------------------------------------------------------------ booklet
MORE_PER_PAGE = 9        # "also on the exam" rows that fit one A4 sheet (sheet_gate.py checks it; 10 overflowed Chapter 3)


def booklet(head, tail):
    """The whole-term revision booklet: three pages a chapter, in the deck's
    order -- the lessons' key takeaways and the chapter's picture; the key
    terms with their meanings; the exam traps, the exam question, room to
    plan it, and its marking points. All of it is read from the same
    tools/revisionall/data.py the deck uses, so the two cannot drift. Then
    the class work."""
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "revalldata", str(ROOT / "scripts" / "tools" / "revisionall" / "data.py"))
    D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)

    p = []
    p.append(page(
        masthead('Revision Booklet')
        + '<h2>How to use this booklet</h2>'
        '<p>Each chapter has three pages, then &#8220;Also on the exam&#8221;. Read the takeaways and explain the picture; cover the meaning of each key term '
        'and say it before you look; decide each trap true or false before you read the answer; plan the exam '
        'question before you read its points; then answer every &#8220;Also on the exam&#8221; question with the answers covered. '
        'Then try the homework: one chapter at a time.</p>'
        '<p class="ar">تلات صفحات لكل فصل، وبعدها صفحات «كمان في الامتحان». اقرا الأفكار الأساسية واشرح الرسمة، وغطّي عمود المعاني وقول التعريف قبل ما تبص، '
        'وقرّر صح ولا غلط قبل ما تقرا الإجابة، وخطّط سؤال الامتحان قبل ما تقرا النقط، وبعدين جاوب أسئلة «كمان في الامتحان» والإجابات متغطية.</p>'
        '<h2>The term at a glance</h2>'
        '<table><tr><th style="width:24%">Chapter</th><th>Lessons</th></tr>'
        + ''.join('<tr><td class="k">%d &middot; %s</td><td>%s</td></tr>'
                  % (C["ch"], C["unit"], "<br>".join("%s %s" % (L["id"], L["title"]) for L in C["lessons"]))
                  for C in D.CHAPTERS)
        + '</table>'))
    for C in D.CHAPTERS:
        k = C["ch"]
        # 1 · the chapter on one page, and its picture
        p.append(page(
            '<h2>Chapter %d &middot; %s</h2>' % (k, C["unit"])
            + '<table><tr><th style="width:10%">Lesson</th><th>Remember</th></tr>'
            + ''.join('<tr><td class="k">%s</td><td>%s<div class="ar tdar">%s</div></td></tr>'
                      % (L["id"], L["remember"], L["remember_ar"]) for L in C["lessons"])
            + '</table>'
            + '<h2>In one picture &middot; %s</h2>' % C["svg_head"]
            + dg(slide_svg(C["svg"]))))
        # 2 · the key terms, with their meanings in English and Arabic
        p.append(page(
            '<h2>Chapter %d &middot; Key terms</h2>' % k
            + '<p>Cover the right-hand column and say each meaning before you look.</p>'
            + '<table><tr><th style="width:9%">Lesson</th><th style="width:25%">Key term</th><th>Meaning</th></tr>'
            + ''.join('<tr><td>%s</td><td class="k">%s</td><td>%s<div class="ar tdar">%s</div></td></tr>' % (l, t, d, a)
                      for l, t, d, a in C["terms"])
            + '</table>'))
        # 3 · the exam traps, the exam question, a place to plan, the points
        ex = C["exam"]
        p.append(page(
            '<h2>Chapter %d &middot; Exam traps</h2>' % k
            + '<table><tr><th style="width:8%">Lesson</th><th>Statement</th><th style="width:9%">T / F</th><th style="width:30%">Why</th></tr>'
            + ''.join('<tr><td>%s</td><td>%s</td><td><b>%s</b></td><td>%s</td></tr>' % (lid, st, "True" if ok else "False", why)
                      for lid, st, ok, why in C["traps"])
            + '</table>'
            + '<h2>Exam-style question &middot; %s &middot; %d marks</h2>' % (ex["lesson"], ex["marks"])
            + '<p><b>%s</b></p><p class="src">%s</p>' % (ex["q"], ex["src"])
            + rules(4)
            + '<h2>The marking points</h2>'
            + '<ol class="qs">' + ''.join('<li>%s</li>' % x for x in C["points"]) + '</ol>'))
        # 4 · also on the exam: what the cards and traps leave out, lesson by
        # lesson (checklist.py), MORE_PER_PAGE rows to a sheet
        rows = [(L["id"],) + tuple(it) for L in C["lessons"] for it in L["more"]]
        n = -(-len(rows) // MORE_PER_PAGE)               # sheets needed, then rows shared out evenly
        per = -(-len(rows) // n)
        sheets = [rows[i:i + per] for i in range(0, len(rows), per)]
        for j, part in enumerate(sheets):
            p.append(page(
                '<h2>Chapter %d &middot; Also on the exam%s</h2>'
                % (k, " (%d of %d)" % (j + 1, len(sheets)) if len(sheets) > 1 else "")
                + ('<p>Cover the answer column and answer each question before you look. '
                   '<span class="ar">غطّي عمود الإجابات وجاوب كل سؤال قبل ما تبص.</span></p>' if j == 0 else '')
                + '<table class="more"><tr><th style="width:7%">Lesson</th><th style="width:33%">Question</th><th>Answer</th></tr>'
                + ''.join('<tr><td>%s</td><td class="k">%s<div class="ar tdar">%s</div></td><td>%s <span class="srcinline">(%s)</span></td></tr>'
                          % (lid, q, qa, a, src) for lid, q, qa, a, src in part)
                + '</table>'))
    p.append(page('<h2>Class work</h2><p class="ar">شغل الحصة — نحل دول سوا.</p>'
                  + exercise(1, 1) + exercise(2, 2)))
    p.append(page('<h2>Class work</h2><p class="ar">كمّل مع زميلك.</p>'
                  + exercise(3, 3) + exercise(4, 4)))
    return head + ''.join(p) + lastpage('booklet') + tail
