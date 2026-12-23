# -*- coding: utf-8 -*-
"""Make the whole-term revision's shell and builders -- derive_revision.py's
twin for revision/all/ (Chapters 1-4 Revision), a revision numbered 0.

    python scripts/tools/derive_revision_all.py "Title" "#accent"   # once: the shell
    python scripts/tools/derive_revision_all.py                     # the builders

The sources are scripts/tools/revisionall/ (content.py, slides.py, css.txt,
doc.txt, script.js, spec.py, booklet.py). Like a chapter revision, the
builders are derived with derive_slides.py and derive_print.py under a
stand-in lecture number (977), then every path and label is moved:

    scripts/build_revisionall_slides.py   -> revision/all/slides/
    scripts/build_revisionall.py          -> revision/all/handout/, homework/, _teacher/
    scripts/revisionall_slides_base.html     the deck's shell

Each page's LECTURE CONFIG has LECTURE_NUM = 0, PAGE_PATH = "revision/all"
and PAGE_LABEL = "Chapters 1-4 Revision" (see scripts/units.py). Kept apart
from derive_revision.py so the four chapter revisions derive exactly as
before. Run from the repo root.
"""
import io, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)

LABEL = "Chapters 1-4 Revision"
T = 977                                            # the stand-in lecture number: any number that no
                                                   # source contains (900 is a diagram width)

REVISIONIZE = r'''
def revisionize(html, k=0):
    """The whole-term revision builds its links and label from PAGE_PATH and
    PAGE_LABEL, not from a lecture number (see scripts/units.py)."""
    num = re.search(r"const LECTURE_NUM\s*=\s*0;", html)
    assert num, "no LECTURE_NUM = 0 in the page"
    if "const PAGE_PATH" not in html:
        html = (html[:num.end()]
                + '\nconst PAGE_PATH     = "revision/all";   /* a revision, not a lecture */'
                + '\nconst PAGE_LABEL    = "Chapters 1-4 Revision";'
                + html[num.end():])
    html = html.replace('"Lecture " + LECTURE_NUM', "PAGE_LABEL")
    html = html.replace('"/lecture" + LECTURE_NUM + "/', '"/" + PAGE_PATH + "/')
    assert '"Lecture " + LECTURE_NUM' not in html and '"/lecture" + LECTURE_NUM' not in html
    return html
'''
exec(REVISIONIZE)


def shell(title, accent):
    for d in ("slides", "quiz", "handout", "homework", "_teacher"):
        os.makedirs("revision/all/%s" % d, exist_ok=True)
    L5T = "Is this connection safe?"
    b = io.open("scripts/lecture5_slides_base.html", encoding="utf-8").read()
    for a, c in [("<title>Lecture 5 — %s · PGteach</title>" % L5T, "<title>%s — %s · PGteach</title>" % (LABEL, title)),
                 ("const LECTURE_NUM   = 5;", "const LECTURE_NUM   = 0;"),
                 ('const LECTURE_TITLE = "%s";' % L5T, 'const LECTURE_TITLE = "%s";' % title),
                 ('const LECTURE_ACCENT = "#2D7A4B";', 'const LECTURE_ACCENT = "%s";' % accent)]:
        assert b.count(a) == 1, a; b = b.replace(a, c)
    io.open("scripts/revisionall_slides_base.html", "w", encoding="utf-8", newline="\n").write(revisionize(b))
    q = io.open("lecture5/quiz/index.html", encoding="utf-8").read()
    for a, c in [("<title>Lecture 5 Quiz — %s · PGteach</title>" % L5T, "<title>%s Quiz — %s · PGteach</title>" % (LABEL, title)),
                 ("const LECTURE_NUM   = 5;", "const LECTURE_NUM   = 0;"),
                 ('const LECTURE_TITLE = "%s";' % L5T, 'const LECTURE_TITLE = "%s";' % title)]:
        assert q.count(a) == 1, a; q = q.replace(a, c)
    io.open("revision/all/quiz/index.html", "w", encoding="utf-8", newline="\n").write(revisionize(q))
    print("shell for the %s" % LABEL)


def builders():
    src = "scripts/tools/revisionall"
    # the deck
    subprocess.run([sys.executable, "scripts/tools/derive_slides.py", str(T)]
                   + ["%s/%s" % (src, f) for f in ("content.py", "slides.py", "css.txt", "doc.txt", "script.js")], check=True)
    s = io.open("scripts/build_lecture%d_slides.py" % T, encoding="utf-8").read()
    os.remove("scripts/build_lecture%d_slides.py" % T)
    s = (s.replace('DST = "lecture%d/slides/index.html"' % T, 'DST = "revision/all/slides/index.html"')
          .replace("scripts/lecture%d_slides_base.html" % T, "scripts/revisionall_slides_base.html")
          .replace("/* lecture %d's drawings */" % T, "/* the %s's drawings */" % LABEL))
    assert str(T) not in s, [l for l in s.split("\n") if str(T) in l]
    io.open("scripts/build_revisionall_slides.py", "w", encoding="utf-8", newline="\n").write(s)
    # the printed pages: the spec says N = 977 only while deriving
    spec = io.open("%s/spec.py" % src, encoding="utf-8").read()
    tmp = "%s/_spec_tmp.py" % src
    io.open(tmp, "w", encoding="utf-8", newline="\n").write(re.sub(r"(?m)^N = \d+$", "N = %d" % T, spec))
    try:
        subprocess.run([sys.executable, "scripts/tools/derive_print.py", tmp], check=True)
    finally:
        os.remove(tmp)
    s = io.open("scripts/build_lecture%d.py" % T, encoding="utf-8").read()
    os.remove("scripts/build_lecture%d.py" % T)
    for a, b in [('T = ROOT / "lecture%d" / "_teacher"' % T, 'T = ROOT / "revision" / "all" / "_teacher"'),
                 ("build_lecture%d_slides.py" % T, "build_revisionall_slides.py"),
                 ('.replace("__LECTURE_NUM__", "%d")' % T, '.replace("__LECTURE_NUM__", "0")'),
                 ("' &middot; Lecture %d</div>" % T, "' &middot; %s</div>" % LABEL),
                 ('L%d = "Lecture %d %%s — " + TITLE' % (T, T), 'LREV = "%s %%s — " + TITLE' % LABEL),
                 ("L%d %%" % T, "LREV %"),
                 ("lecture%d/" % T, "revision/all/")]:
        assert a in s, a
        s = s.replace(a, b)
    hook = '          .replace("__ACCENT__", ACCENT))\n'
    assert s.count(hook) == 1
    s = s.replace(hook, hook + "    t = revisionize(t)\n", 1)
    s = s.replace("\n\ndef shell():", "\n" + REVISIONIZE + "\n\ndef shell():", 1)
    assert str(T) not in s, [l for l in s.split("\n") if str(T) in l]
    io.open("scripts/build_revisionall.py", "w", encoding="utf-8", newline="\n").write(s)
    print("written build_revisionall_slides.py and build_revisionall.py")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        shell(sys.argv[1], sys.argv[2])
    else:
        builders()
