#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Check a lecture before you publish it.

    python scripts/check_lecture.py          # every lecture and revision
    python scripts/check_lecture.py 2        # just lecture 2
    python scripts/check_lecture.py r1       # just the Chapter 1 revision

Catches the mistakes that are easy to make and hard to see: template text left
in place, a QR pointing at the wrong lecture, an answer index off the end of
its options, a section with no questions, a page that will not build on GitHub
Pages. Exits non-zero if anything is wrong, so it can gate a commit.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from protect_answers import fingerprint          # noqa: E402
import units                                     # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SITE_BASE = "https://pgteach.github.io/curriculum"
PAGES = ("slides", "quiz", "handout")
OPTIONAL_PAGES = ("homework",)

TOKEN_RE = re.compile(r"__[A-Z][A-Z_]*__")
LIQUID_RE = re.compile(r"\{[%{]")
HEX_RE = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")

# Text that ships in the templates and must be replaced before publishing.
PLACEHOLDERS = [
    "Section name", "The question this slide answers", "First idea",
    "Second idea", "Point one", "Point two", "Row label",
    "A second slide", "Replace this line with", "First section",
    "Second section", "First question for this lecture",
    "Second question?", "Third question", "Fourth question",
    "A wrong answer", "The right answer", "Another wrong answer",
    "Explain in one sentence why that is the answer",
    "First Section", "Second Section", "Third Section",
    "Explain the first idea here", "Its definition", "First term",
    "Second term", "A term worth its own block", "My answer",
    "First question?", "Second question?", "Three or four one-line takeaways",
    "الشرح بالعربي", "سطر المقدمة بالعربي",
]


class Report:
    def __init__(self) -> None:
        self.problems: list[str] = []
        self.warnings: list[str] = []
        self.checks = 0

    def ok(self) -> None:
        self.checks += 1

    def fail(self, msg: str) -> None:
        self.checks += 1
        self.problems.append(msg)

    def warn(self, msg: str) -> None:
        self.checks += 1
        self.warnings.append(msg)

    def want(self, cond: bool, msg: str) -> None:
        self.ok() if cond else self.fail(msg)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def js_of(html: str) -> str:
    blocks = re.findall(r"<script>(.*?)</script>", html, re.DOTALL)
    return blocks[0] if len(blocks) == 1 else ""


def const_of(js: str, name: str) -> str | None:
    m = re.search(r'const\s+%s\s*=\s*"([^"]*)"\s*;' % name, js)
    if m:
        return m.group(1)
    m = re.search(r"const\s+%s\s*=\s*(\d+)\s*;" % name, js)
    return m.group(1) if m else None


def node_available() -> bool:
    try:
        subprocess.run(["node", "--version"], capture_output=True, check=True)
        return True
    except Exception:
        return False


def node_check(js: str, label: str, rep: Report) -> None:
    """Parse the page's script the way a browser would."""
    if not node_available():
        rep.warn("%s: node not installed, JavaScript not syntax-checked" % label)
        return
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False,
                                     encoding="utf-8") as fh:
        fh.write(js)
        tmp = fh.name
    try:
        out = subprocess.run(["node", "--check", tmp], capture_output=True, text=True,
                         encoding="utf-8")
        if out.returncode != 0:
            first = (out.stderr or "").strip().split("\n")
            detail = next((l for l in first if "Error" in l), first[0] if first else "")
            rep.fail("%s: JavaScript does not parse — %s" % (label, detail.strip()))
        else:
            rep.ok()
    finally:
        Path(tmp).unlink(missing_ok=True)


def quiz_data(js: str, rep: Report) -> dict | None:
    """Pull SECTIONS and QUESTIONS out by evaluating just those two literals."""
    secs = re.search(r"const SECTIONS = (\[.*?\n\];)", js, re.DOTALL)
    ques = re.search(r"const QUESTIONS = (\[.*?\n\];)", js, re.DOTALL)
    if not secs or not ques:
        rep.fail("quiz: could not find the SECTIONS / QUESTIONS arrays")
        return None
    if not node_available():
        rep.warn("quiz: node not installed, questions not validated")
        return None

    prog = ("const SECTIONS = %s\nconst QUESTIONS = %s\n"
            "console.log(JSON.stringify({SECTIONS, QUESTIONS}));"
            % (secs.group(1), ques.group(1)))
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False,
                                     encoding="utf-8") as fh:
        fh.write(prog)
        tmp = fh.name
    try:
        out = subprocess.run(["node", tmp], capture_output=True, text=True,
                         encoding="utf-8")
        if out.returncode != 0:
            rep.fail("quiz: SECTIONS/QUESTIONS do not evaluate — %s"
                     % (out.stderr or "").strip().split("\n")[0])
            return None
        return json.loads(out.stdout)
    finally:
        Path(tmp).unlink(missing_ok=True)


def check_common(name: str, html: str, u, rep: Report,
                 titles: dict, accents: dict) -> None:
    label = name

    left = sorted(set(TOKEN_RE.findall(html)))
    rep.want(not left, "%s: template placeholder(s) never filled in: %s"
                       % (label, ", ".join(left)))

    liquid = LIQUID_RE.search(html)
    rep.want(not liquid,
             "%s: contains a Liquid delimiter — this fails the GitHub Pages "
             "build and takes the whole site down with it" % label)

    js = js_of(html)
    rep.want(bool(js), "%s: expected exactly one <script> block" % label)
    if not js:
        return
    node_check(js, label, rep)

    got_num = const_of(js, "LECTURE_NUM")
    rep.want(got_num == str(u.num),
             "%s: LECTURE_NUM is %s but the folder is %s"
             % (label, got_num, u.rel))
    # a revision builds its links, QR and recorded label from these two
    if u.revision:
        rep.want(const_of(js, "PAGE_PATH") == u.rel,
                 "%s: PAGE_PATH is %r but the folder is %s" % (label, const_of(js, "PAGE_PATH"), u.rel))
        rep.want(const_of(js, "PAGE_LABEL") == u.label,
                 "%s: PAGE_LABEL is %r, not %r" % (label, const_of(js, "PAGE_LABEL"), u.label))

    title = const_of(js, "LECTURE_TITLE")
    rep.want(bool(title and title.strip()), "%s: LECTURE_TITLE is empty" % label)
    if title:
        titles[label] = title

    rep.want("SITE_BASE" in js and SITE_BASE in js,
             "%s: SITE_BASE is missing or not %s" % (label, SITE_BASE))

    if name in ("slides", "handout"):
        accent = const_of(js, "LECTURE_ACCENT")
        rep.want(bool(accent and HEX_RE.match(accent)),
                 "%s: LECTURE_ACCENT is not a hex colour (got %r)" % (label, accent))
        if accent:
            accents[label] = accent
        # only meaningful where a QR is actually printed
        if 'id="qr"' in html:
            rep.want("encodeURIComponent(LECTURE.quizUrl)" in js,
                     "%s: the QR is not built from this lecture's quiz URL" % label)
        else:
            rep.ok()

    visible = re.sub(r"<!--.*?-->", "", html, flags=re.DOTALL)
    visible = re.sub(r"/\*.*?\*/", "", visible, flags=re.DOTALL)
    hits = [p for p in PLACEHOLDERS if p in visible]
    if hits:
        rep.fail("%s: template text still in the page: %s"
                 % (label, ", ".join(sorted(set(hits))[:6])))
    else:
        rep.ok()


def check_lightbox(html: str, js: str, rep: Report) -> None:
    """Photos open full size on click — and must not steal the deck's keys.

    The lightbox and the slide navigation both listen on `window`, where
    stopPropagation does not stop a sibling listener. So the nav handlers
    carry an explicit `zoomOpen()` guard, and without it pressing Right
    while a photo is open advances the photo AND the slide underneath it —
    which looks like the deck randomly skipping, and is the kind of thing
    nobody reports, they just stop using the feature.

    Only checked on decks that actually have photos.
    """
    if 'class="shot"' not in html:
        return
    rep.want('id="zoom"' in html,
             "slides: there are photos but no #zoom overlay, so clicking one "
             "does nothing")
    rep.want("function zoomOpen()" in js,
             "slides: the lightbox has no zoomOpen(), so the nav handlers "
             "cannot tell whether a photo is open")

    # Cut the script into whole handler bodies, then look at the three that
    # drive the slides. Searching the raw script instead does not work: a
    # search from the lightbox's own keydown runs straight past the end of
    # it to the next go(i+1) and finds the lightbox's zoomOpen(), so the
    # check passes with the guard deleted. That is exactly what happened,
    # and deleting the guard on purpose is what showed it.
    handlers = re.findall(
        r"addEventListener\('(keydown|touchstart|touchend)',"
        r"(.*?)\n\}(?:\s*,\s*\{[^}]*\})?\);", js, re.DOTALL)

    # each nav handler, named by the thing only it does
    for marker, name in [("go(i+1)", "keyboard"),
                         ("x0 = e.changedTouches", "touchstart"),
                         ("go(dx", "touchend")]:
        bodies = [b for _, b in handlers if marker in b]
        if not bodies:
            rep.warn("slides: could not find the %s nav handler to check its "
                     "lightbox guard" % name)
            continue
        rep.want(all("zoomOpen()" in b for b in bodies),
                 "slides: the %s navigation has no zoomOpen() guard, so "
                 "using it while a photo is open moves the slide behind it"
                 % name)


def check_slides(html: str, rep: Report) -> None:
    body = re.sub(r"<!--.*?-->", "", html, flags=re.DOTALL)
    n = len(re.findall(r'<section class="slide', body))
    rep.want(n >= 2, "slides: only %d slide(s) — did you add any content?" % n)
    rep.want('id="qr"' in html, "slides: the QR slide is missing")
    rep.want('href="../quiz/"' in html, "slides: no relative link to the quiz")

    last = body.rfind('<section class="slide')
    rep.want(last != -1 and 'id="qr"' in body[last:],
             "slides: the QR slide is not the last slide")

    rep.want(len(re.findall(r'class="[^"]*\bar\b', body)) >= 1,
             "slides: no Arabic lines at all — is that intended?")


ARABIC = re.compile(r"[؀-ۿ]")
GLOSS_MAX = 6


def check_gloss(q: dict, opts: list, ans: int | None,
                where: str, rep: Report) -> None:
    """The word glosses shown before the student answers.

    q.v is help with English, and it appears while the options are still
    live — so it has two hard constraints.

    Every term must be a term the student can see on screen. A gloss for a
    word that is not in the question or an option is either dead weight or,
    worse, a hint about wording the student was never shown. Reasoning
    belongs in q.ar, which only renders after an answer is locked in.

    And if a whole option is translated, every option has to be. Translating
    the right answer while a distractor stays in English makes the right
    answer the only one the student can read, and they will pick what they
    understand. Translating the distractors alone is fine — that removes
    guess-by-unfamiliarity without pointing anywhere.
    """
    if "v" not in q:
        return
    v = q["v"]
    if not isinstance(v, list) or not v:
        rep.fail("%s: v is not a non-empty list of [english, arabic] pairs"
                 % where)
        return

    rep.want(len(v) <= GLOSS_MAX,
             "%s glosses %d words. More than %d and the block pushes the "
             "options off a phone screen — cut it to the words that really "
             "block an answer." % (where, len(v), GLOSS_MAX))

    haystack = (str(q.get("q", "")) + " " + " ".join(str(o) for o in opts)).lower()
    seen = set()
    for pair in v:
        if not (isinstance(pair, list) and len(pair) == 2
                and all(isinstance(x, str) and x.strip() for x in pair)):
            rep.fail("%s: %r is not an [english, arabic] pair of two "
                     "non-empty strings" % (where, pair))
            continue
        en, ar = pair[0].strip(), pair[1].strip()

        rep.want(en.lower() in haystack,
                 "%s glosses %r, which does not appear in the question or any "
                 "option. Either the wording was edited after the gloss was "
                 "written, or the gloss is explaining something the student "
                 "cannot see." % (where, en))
        rep.want(bool(ARABIC.search(ar)),
                 "%s: the gloss for %r has no Arabic in it — the pair is "
                 "[english, arabic] in that order." % (where, en))
        rep.want(en.lower() not in seen,
                 "%s glosses %r twice" % (where, en))
        seen.add(en.lower())

    if ans is None or not (0 <= ans < len(opts)):
        return
    lowered = [str(o).strip().lower() for o in opts]
    if lowered[ans] in seen:
        bare = [opts[i] for i, o in enumerate(lowered) if o not in seen]
        rep.want(not bare,
                 "%s translates the correct option in full but leaves %s in "
                 "English. The right answer becomes the only readable one, so "
                 "gloss every option or none of them."
                 % (where, ", ".join(repr(str(b)) for b in bare)))


def check_quiz(html: str, rep: Report) -> None:
    js = js_of(html)
    rep.want("function glossary(q)" in js,
             "quiz: glossary() is missing, so q.v word help will never render")
    rep.want('id="gloss"' in html,
             "quiz: the #gloss slot is missing from the page body")
    rep.want('glossary(q);' in js,
             "quiz: render() never calls glossary(), so the word help would "
             "only appear on the first question or not at all")
    rep.want("minutesEstimate()" in js,
             "quiz: the byline's time estimate is not derived from "
             "QUESTIONS.length. A written-down estimate goes stale the moment "
             "a question is added — the last one still claimed 5 minutes for a "
             "20-question quiz.")
    stale = re.search(r"about \d+ minutes", html)
    rep.want(stale is None,
             "quiz: %r is written into the page. Let minutesEstimate() produce "
             "it." % (stale.group(0) if stale else ""))
    rep.want("lecture: LECTURE.label" in js,
             "quiz: the submission payload is missing the lecture field")
    rep.want("image: image" in js,
             "quiz: the submission payload is missing the result screenshot")
    rep.want('id="sClass"' in html,
             "quiz: the intake form is missing the class field")
    rep.want("class:  state.klass" in js,
             "quiz: the submission payload is missing the class")
    rep.want('href="../slides/"' in html, "quiz: no relative link back to the slides")

    url = re.search(r'const RESULTS_URL = "([^"]*)"', js)
    if url and not url.group(1):
        rep.warn("quiz: RESULTS_URL is empty — results will not be recorded")
    else:
        rep.want(bool(url and url.group(1).startswith("https://script.google.com/")),
                 "quiz: RESULTS_URL is not an Apps Script /exec URL")

    data = quiz_data(js, rep)
    if not data:
        return
    secs, qs = data["SECTIONS"], data["QUESTIONS"]

    m = re.search(r"const ANSWER_SALT\s*=\s*(\d+)\s*;", js)
    salt = int(m.group(1)) if m else None
    if any("k" in q for q in qs):
        rep.want(salt is not None,
                 "quiz: answers are fingerprinted but ANSWER_SALT is missing")
    salt = salt if salt is not None else 0

    rep.want(len(secs) >= 1, "quiz: SECTIONS is empty")
    rep.want(len(qs) >= 1, "quiz: QUESTIONS is empty")
    rep.want(len(secs) == len(set(secs)), "quiz: two sections share a name")

    used = set()
    for i, q in enumerate(qs, 1):
        where = "quiz: question %d" % i
        opts = q.get("o") or []
        rep.want(bool(str(q.get("q", "")).strip()), "%s has no text" % where)
        rep.want(len(opts) >= 2, "%s has %d option(s), needs at least 2"
                                 % (where, len(opts)))
        rep.want(len(opts) == len(set(opts)), "%s repeats an option" % where)
        rep.want(all(str(o).strip() for o in opts), "%s has a blank option" % where)

        ans: int | None = None
        if "k" in q:
            # fingerprinted by protect_answers.py: exactly one option must match
            hits = [o for o in opts if fingerprint(str(o), salt) == q["k"]]
            if len(hits) == 1:
                ans = opts.index(hits[0])
            rep.want(len(hits) == 1,
                     "%s: %d option(s) match the stored answer fingerprint. An "
                     "option's text was almost certainly edited without "
                     "re-running scripts/protect_answers.py, which would make "
                     "every answer count as wrong." % (where, len(hits)))
        else:
            a = q.get("a")
            if isinstance(a, int) and 0 <= a < len(opts):
                ans = a
            rep.want(isinstance(a, int) and 0 <= a < len(opts),
                     "%s: answer index %r is outside its %d options"
                     % (where, a, len(opts)))

        s = q.get("s")
        rep.want(isinstance(s, int) and 0 <= s < len(secs),
                 "%s: section index %r has no matching entry in SECTIONS"
                 % (where, s))
        if isinstance(s, int):
            used.add(s)

        rep.want(bool(str(q.get("why", "")).strip()),
                 "%s has no explanation, so the review list will be blank" % where)

        check_gloss(q, opts, ans, where, rep)

    empty = [secs[k] for k in range(len(secs)) if k not in used]
    rep.want(not empty,
             "quiz: section(s) with no questions, so the results bar divides by "
             "zero: %s" % ", ".join(empty))


def check_print_button(html: str, js: str, rep: Report) -> None:
    """Printing must not be able to silently die.

    This caught a real bug: the print button used to bind on the LAST line
    of its setup script, after several getElementById() calls nothing
    checked the result of. lecture2/_teacher/answer-key.html has no QR
    panel -- a teacher does not need one -- so
    `getElementById('quizUrl').textContent = ...` threw on null, the script
    stopped three lines before ever reaching the print binding, and
    clicking the button did nothing. No error visible to whoever clicked
    it; it just failed to work.

    Two things are checked, both by position in the script text rather
    than by trying to infer whether arbitrary code is "guarded enough" --
    that is a judgement call worth making by eye, not worth a clever
    regex, and a first attempt at one here was wrong against its own
    target the moment it was run:

      1. The print button is looked up and bound only under `if(printBtn)`
         -- so a missing button (there should never be one, but this is
         what "unconditional" would actually mean going wrong) cannot
         throw either.
      2. That binding's line comes before the two lookups that are
         genuinely optional on some pages -- `quizUrl` and `qr`, absent
         from the teacher's answer key on purpose -- and each of those, if
         present at all, is itself behind an `if(...)` guard naming it.

    Applies to any page carrying id="printBtn" -- handout and homework via
    check_handout(), and any _teacher/*.html page via check_lecture() below.
    """
    if 'id="printBtn"' not in html:
        return

    bound = re.search(r"if\s*\(\s*printBtn\s*\)\s*printBtn\.onclick\s*=", js)
    rep.want(bool(bound),
             "print button: expected `if(printBtn) printBtn.onclick = ...` -- "
             "an unconditional binding can be skipped by anything that "
             "throws before it runs")
    if not bound:
        return

    for name in ("quizUrl", "qr"):
        lookup = re.search(r"getElementById\('%s'\)" % name, js)
        if not lookup:
            continue                          # fine: this page has neither
        rep.want(lookup.start() > bound.start(),
                 "print button: getElementById('%s') runs before the print "
                 "button is bound -- move the binding earlier, or a page "
                 "missing #%s breaks printing again" % (name, name))
        guarded = re.search(r"if\s*\(\s*\w*%s\w*\s*\)" % re.escape(name), js)
        rep.want(bool(guarded),
                 "print button: getElementById('%s') is not behind an "
                 "if(...) guard naming it, so a page without #%s throws "
                 "instead of just skipping that block" % (name, name))


def check_handout(html: str, rep: Report) -> None:
    n = len(re.findall(r'<section class="sheet"', re.sub(r"<!--.*?-->", "", html,
                                                         flags=re.DOTALL)))
    rep.want(n >= 2, "handout: only %d printed page(s)" % n)
    rep.want('class="pageno"' in html, "handout: page-number slots are missing")
    rep.want("@page{size:A4; margin:0}" in html.replace(" ", " "),
             "handout: @page margin is not 0, so the browser will print its own "
             "header and footer over your sheet")
    # A handout may deliberately omit the QR: a teacher who wants the quiz
    # taken in the lesson, not at home before it, hands the code out in class.
    # What still matters is that a QR which IS there cannot go stale.
    if 'id="qr"' in html:
        rep.want("encodeURIComponent(LECTURE.quizUrl)" in js_of(html),
                 "handout: the QR is not built from this lecture's quiz URL")
    else:
        rep.ok()
    check_print_button(html, js_of(html), rep)


def check_lecture(u) -> Report:
    rep = Report()
    folder = u.dir
    titles: dict = {}
    accents: dict = {}

    for name in PAGES + OPTIONAL_PAGES:
        path = folder / name / "index.html"
        if not path.is_file():
            if name not in OPTIONAL_PAGES:
                rep.fail("%s: missing (%s)" % (name, path.relative_to(ROOT)))
            continue
        html = read(path)
        check_common(name, html, u, rep, titles, accents)
        # every student page sends online-exam answers left on the device
        # (scripts/exam_outbox.py; build_dashboard.py adds it to rebuilt pages)
        rep.want("<script data-pg-outbox>" in html,
                 "%s: no exam outbox -- run scripts/build_dashboard.py (or scripts/exam_outbox.py)" % name)
        if name == "slides":
            check_slides(html, rep)
            check_lightbox(html, js_of(html), rep)
        elif name == "quiz":
            check_quiz(html, rep)
        else:
            check_handout(html, rep)
            if name == "homework":
                rep.want("class=\"ex\"" in html,
                         "homework: no exercises on the page")

    teacher_dir = folder / "_teacher"
    if teacher_dir.is_dir():
        for path in sorted(teacher_dir.glob("*.html")):
            check_print_button(read(path), js_of(read(path)), rep)

    if len(set(accents.values())) > 1:
        rep.fail("the slides and the handout use different accent colours: %s"
                 % ", ".join("%s=%s" % kv for kv in sorted(accents.items())))
    else:
        rep.ok()

    # A deck may reasonably carry a shortened form of the booklet's title;
    # only flag titles that are genuinely about different things.
    def norm(t):
        return re.sub(r"[^a-z0-9 ]", "", t.lower()).strip()

    vals = [norm(t) for t in titles.values()]
    unrelated = any(a not in b and b not in a
                    for a in vals for b in vals)
    if unrelated:
        rep.warn("the pages carry unrelated titles: %s"
                 % "; ".join("%s=%r" % kv for kv in sorted(titles.items())))
    else:
        rep.ok()

    return rep


def main() -> None:
    args = sys.argv[1:]
    if args and not units.find(args[0]):
        sys.exit(__doc__)

    todo = [units.find(args[0])] if args else units.all_units()
    if not todo:
        sys.exit("No lecture folders found in %s" % ROOT)

    bad = 0
    for u in todo:
        rep = check_lecture(u)
        head = u.label
        if rep.problems:
            bad += 1
            print("%s — %d problem(s), %d check(s) run"
                  % (head, len(rep.problems), rep.checks))
            for p in rep.problems:
                print("  FAIL  %s" % p)
        else:
            print("%s — all %d checks passed" % (head, rep.checks))
        for w in rep.warnings:
            print("  warn  %s" % w)
        print()

    if bad:
        sys.exit("%d lecture(s) need fixing before publishing." % bad)
    print("Ready to publish.")


if __name__ == "__main__":
    main()
