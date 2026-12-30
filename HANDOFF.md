# Handoff — state of this repo

Last updated: 2026-09-26. Written so a new session (or another machine) can pick
this up with no prior context. Read this first, then [README.md](README.md) for
how the pages actually work.

## What this repo is

Interactive lecture slides + self-check quizzes for PGteach, served from GitHub
Pages at `https://pgteach.github.io/curriculum/lectureN/{slides,quiz}`.
No build step — every page is one self-contained `index.html`.

Repo: `https://github.com/PGteach/curriculum` · Pages: `main` branch, `/` root.

## Current structure

```
lecture1/slides/index.html    12 slides
lecture1/quiz/index.html      10 questions, 4 sections
lecture1/handout/index.html   7-page A4 booklet, printed from the browser

lecture2/slides/index.html    34 slides, 14 photos in slides/media/
lecture2/quiz/index.html      20 questions, 5 sections, cumulative over L1+L2
lecture2/handout/index.html   10-page booklet: the lesson + 4 class exercises
lecture2/homework/index.html  6-page take-home sheet, 9 exercises
lecture2/_teacher/            answer key + exercise source (Jekyll ignores _*)
scripts/build_lecture2.py     builds those three from _teacher/exercises.json

lecture3/slides/index.html    46 slides, 9 diagrams, photos; exam code covered
lecture3/quiz/index.html      36 questions, 4 options each, cumulative L1-L3
lecture3/handout/index.html   12-page booklet: lessons 1-2 AND 1-3 + 4 class exercises
lecture3/homework/index.html  take-home sheet, 20 exercises in 3 labelled parts
lecture3/_teacher/            15-page answer key + exercises.json (unpublished)
scripts/build_lecture3.py         booklet, homework, answer key
scripts/build_lecture3_slides.py  the deck, from scripts/lecture3_slides_base.html
scripts/build_lecture3_quiz.py    the quiz (then run protect_answers.py 3)

lecture4/slides/index.html    27 slides, lesson 1-4 Ethical Issues with AI; 2 videos, photos, tap-to-reveal
lecture4/quiz/index.html      24 questions, 4 options each: 18 on lesson 1-4, 6 Unit 1 review
lecture4/handout/index.html   10-page booklet, same sections in the same order as the deck
lecture4/homework/index.html  12-page take-home sheet, 20 exercises; Part 4 is a Unit 1 review
lecture4/_teacher/            answer key + CHAPTER 1 EXAM paper + its marking scheme (unpublished)
scripts/build_lecture4.py         booklet, homework, answer key, chapter exam, exam key
scripts/build_lecture4_slides.py  the deck, from scripts/lecture4_slides_base.html
scripts/build_lecture4_quiz.py    the quiz (then run protect_answers.py 4)

lecture5/ ... lecture15/          the same four pages and _teacher/, built from scripts/tools/lectureN/
                              (lectures 12-15: 42-51 slides, 32-35 questions, the largest so far)
revision/chapter1/ ... chapter4/  chapter revisions -- not lectures, see below
revision/all/                 one revision for the whole term (chapters 1-4)
exam/chapter4/                the Chapter 4 exam online (questions encrypted, answers stored in the sheet, sealed)
_config.yml                   excludes scripts/ from the published site -- see below

dashboard/index.html          teacher dashboard (generated) with exam-code switch
scripts/build_dashboard.py    regenerates it from the lecture folders

templates/slides-template.html
templates/quiz-template.html
templates/handout-template.html
scripts/new_lecture.py        scaffolds slides/quiz/handout from templates/
scripts/check_lecture.py      pre-publish gate; run it before every commit
scripts/test_pages.js         behavioural harness over every lecture, runs in CI
scripts/protect_answers.py    turns quiz a: indices into fingerprints
scripts/apps-script.gs        the Google Apps Script that records results
README.md · HANDOFF.md · .gitignore
```

`homework/` is an **optional** fourth page. `check_lecture.py` validates it
with the handout's rules when the folder exists and says nothing when it does
not, so lecture 1 is unaffected. `new_lecture.py` does not scaffold one yet.

## What was done, in order

1. **Restructured** from a flat `slides/` + `quiz/` at the repo root into
   `lecture1/slides` + `lecture1/quiz`. Deleted `web-files.zip`, the two
   one-line `README.md` stubs, and the unused `slides/quiz_qr.png`.
2. **Fixed a quiz that could not run at all.** The file carried 11
   `[cite: 3]` paste artifacts, 9 of them inside JavaScript string literals
   (`why:"…"[cite: 3]`), which is a `SyntaxError` — the whole `<script>`
   failed to parse. Verified broken with `node --check` before, and clean
   after.
3. **Added a single `LECTURE CONFIG` block** to the top of each page's
   `<script>` (number, title, topic). The QR code, both Pages URLs, the page
   titles and the payload's `lecture` field all derive from it. Slide count,
   nav dots, progress bar, `n / total` and question totals are computed at
   runtime, so no counts are ever edited by hand.
4. **Templates + `scripts/new_lecture.py`** so a new lecture is one command.
5. **Fixed the mobile nav bar.** `.dot` set `width:7px` but `#nav button` set
   `padding:.45em .9em` and won on specificity, so the dots rendered as wide
   pills; 12 of them did not fit a phone, the teacher name wrapped onto four
   lines, and the `← → or swipe` hint sat on top of the Arabic line. Dots are
   now real circles, and below 620px the dots and hint are hidden (the
   `n / total` counter does the same job) with extra bottom padding so text
   clears the bar.
6. **Made the quiz un-copyable.** Both the options and the question order are
   shuffled — see below.
7. **Rewrote the Apps Script** to record `lecture` and `wrongQuestions`, use
   one tab per lecture, and stop Sheets from eating phone numbers.
8. **Automatic result screenshots.** The result screen is redrawn onto a
   `<canvas>` when the student finishes and sent as base64 PNG in the payload;
   the Apps Script files it in Drive and links it from the sheet. The student
   does nothing. Plain 2D canvas calls only — no library, nothing newer than
   `fillRect`, so old phone browsers cope. Measured at 1800x1972 px / 253 KB
   for a typical 8/10 attempt with two mistakes.

9. **Printable handout** (`lectureN/handout/index.html`). The student booklet
   used to be a Word-made PDF whose QR pointed at
   `eissa2002.github.io/quiz` — a different account entirely, and a **404**.
   The booklet is now an HTML page laid out in A4, printed from the browser,
   with the QR generated from the lecture number and the footer page numbers
   counted at runtime. Nothing on paper can go stale again.

10. **Accent colour per lecture.** `LECTURE_ACCENT` in the deck and the
    handout overrides `--teal` and a tinted `--teal-pale` at runtime, so each
    lecture reads as its own without touching structure or typography.
    `new_lecture.py` cycles a six-colour palette by lecture number, or takes
    `--accent`. The quiz is deliberately excluded — its green and red carry
    meaning.
11. **The browser stopped printing its own header and footer** on the handout.
    Chrome was stamping the date, the page title and the `file:///…` path onto
    every page. Those are only ever drawn inside the `@page` margin, so the
    margin is now `0` and each sheet pads itself instead — same layout, no
    furniture, and no reliance on the user unticking anything.

## Lecture 2 — what is different about it

Written outside the repo and wired in afterwards, so it needed the things the
templates give you for free. Worth knowing before touching it:

- **The deck is not scaffolded from the template.** It was merged: the deck's
  own CSS and 31 slides were kept, and the template's `LECTURE CONFIG`,
  fixed nav chrome and phone media query were merged in. A change meant for
  every lecture still has to be applied here by hand.
- **It arrived with two regressions that this repo had already fixed** — a
  checked-in `quiz_qr.png` (the stale-QR problem that 404'd the old booklet)
  and the `.dot` vs `#nav button` specificity bug from item 5, which with 31
  dots is worse than the 12 that prompted the fix. Both are corrected; do not
  reintroduce them by copying the original file back.
- **Photos are local.** `slides/media/` holds all 14, because hot-linking
  meant no photos on a slow school connection. `media/SOURCES.md` records
  where each came from. The `localise-photos.sh` that shipped with the deck
  calls `python3`, which is not installed on the teaching machine.
- **The printed material is generated, not hand-written.**
  `scripts/build_lecture2.py` holds the lesson prose and reads the exercises
  from `lecture2/_teacher/exercises.json`. Edit those and re-run it; do not
  edit the three HTML files directly, they are overwritten.
- **The class/homework split is one line** in that script: `IN_CLASS` and
  `HOMEWORK`. Class work is deliberately short — the session is 90-120
  minutes and most of it is teaching.
- **Page breaks are verified, not guessed.** One `section.sheet` must print
  as exactly one A4 page. Render each sheet on its own and count the PDF's
  pages after changing any exercise; several tighter packings were tried and
  overflowed.
- **Answers are in `_teacher/`,** which Jekyll does not serve, so the key is
  versioned without being published next to the homework it answers. Adding
  `.nojekyll` — discussed under Open decisions — would publish it. Move it
  out of the repo first if that ever happens.

## Photos open full size (the lightbox)

Any `figure.shot` inside a `.shots` grid is clickable; the overlay is `#zoom`,
fixed to `<body>` so the slide's auto-fit transform does not scale it.

The one thing to know before touching the deck's navigation: **the arrow-key
and swipe handlers must keep their `zoomOpen()` guard.** Both they and the
lightbox listen on `window`, where `stopPropagation` does not stop a sibling
listener — so without the guard, Right with a photo open moves the photo and
the slide underneath it. That reads as the deck randomly skipping, and nobody
reports it, they just stop clicking photos.

`check_lecture.py` fails if a guard goes missing. Getting that check right
took two tries: the first version searched the raw script from
`addEventListener('keydown'` to the next `go(i+1)`, which ran straight past
the end of the lightbox's own keydown handler and found *its* `zoomOpen()` —
so it passed with the guard deleted. It now splits the script into whole
handler bodies first. Deleting each of the three guards on purpose is what
found that, and all three are now caught by name.

`scripts/probe_lightbox.js` is the behavioural half, run by hand in a browser
(its header says how). It is not in CI because it needs a real one.

## The print button that silently did nothing

Reported from the answer key specifically: clicking "Print this sheet" did
nothing, no error visible anywhere. Root cause was one line -- the button
bound its click handler on the LAST line of its setup IIFE, after five other
`getElementById()` calls nothing checked the result of. The answer key has
no QR panel (a teacher does not need one to scan), so
`getElementById('quizUrl').textContent = ...` threw on null three lines
before the print binding, and the whole script just stopped there.

Same shared script, so the same bug was latent on every page built from
`templates/handout-template.html` -- it only ever surfaced on the one page
missing an element the others all have. Fixed structurally, not just for
this page: the print button now binds first, unconditionally
(`if(printBtn) printBtn.onclick = ...`), and every other lookup that is not
guaranteed present -- `quizUrl`, `qr` -- is wrapped in its own `if(...)` and
skips its block rather than assuming the element exists. Patched in five
files: the template and the four pages already built from it.

Fixing this exposed a second, unrelated bug while verifying the first: the
"about 5 minutes" -> "about 10 minutes" change in `templates/handout-template.html`
was never followed by an update to the six literal `.replace()` calls in
`scripts/build_lecture2.py`'s `qr_panel()` that patch that template into the
exam-specific panel. One of those six calls -- the heading -- had gone
stale, and `str.replace()` on a miss just returns the input unchanged: no
error, so the built handout and homework silently kept a leftover comment
and the wrong heading text. Only found because regenerating them to verify
the print-button fix produced output that no longer matched what was
already committed. `qr_panel()` now runs its replacements through `lit()`,
which raises if a target does not match exactly once -- sabotage-tested by
drifting the template text on purpose; the build now fails loudly instead
of shipping quietly wrong output.

`check_lecture.py` gained `check_print_button()`: the print binding must be
`if(printBtn)`-guarded, and must sit before any `quizUrl`/`qr` lookup, each
itself behind its own named guard. It runs on handout, homework, and now
every `_teacher/*.html` page too (added to the checker's own loop), so a
future teacher-only page gets this for free. Proved by reproducing the
original bug byte-for-byte and confirming it is caught by name, then two
more sabotages -- the binding moved after the lookups, and a lookup left
unguarded -- each caught individually. One early version of this check used
a general "is this getElementById call guarded" heuristic; it failed
against its own intended target the first time it ran, which is why the
final version checks the two specific optional lookups by name instead of
trying to infer guardedness generally.

## The anti-cheating change (item 6)

The original questions had the correct answer at index `1` in **9 of 10
questions** — a student could score 9/10 by always tapping the second option.

Both are now shuffled with Fisher-Yates:

- **options** — reshuffled on every render, so the answer moves slot every time
- **question order** — reshuffled once per attempt (`newAttempt()`), so two
  students sitting together are not on the same question at the same moment

`q.a` stays the source of truth. `state.order` maps a displayed button position
back to its index in `q.o`, and `state.qOrder` maps a step number to an index in
`QUESTIONS`; `currentQ()` resolves the latter. Anything that compares positions
must go through those maps — that was the one trap when writing this.

## Google Sheet / Apps Script — ACTION STILL NEEDED

The live endpoint is `AKfycbxfgPaAaOTuOhyyaRI4fWLclsYF1VsDXpkDQoURb_yUIsG35Lmf2wgg0IJ7Zff_BnHn`
and it works, but when last checked **it was still running the old 8-column
script**. The repo's script is now at `DESIGN_VERSION = 6` and its last column
is **How it was taken** (the quiz's new `integrity` field — see *Attempt
integrity* below). Nobody in these sessions can deploy it; that needs the
teacher's Google account. If the sheet's header row does not end with *How it
was taken*, the live copy is behind. Nothing breaks meanwhile — the script
reads fields by name, so scores still land; only the newer columns are lost.

To finish: paste [scripts/apps-script.gs](scripts/apps-script.gs) into the Sheet's
Apps Script editor, then **Deploy > Manage deployments > edit > Version: New
version**. Saving alone does not update the live URL. Then run
`reformatAllTabs()` once and `testSubmission()` to confirm the whole path.

What that script changes:

- adds a **Lecture** column and a **Mistakes** column (`wrongQuestions`
  flattened into readable text) — both were being silently discarded
- **one tab per lecture**, created on demand and kept in numeric order. Set
  `ONE_TAB_PER_LECTURE = false` for a single "All results" tab instead —
  **do this if AppSheet is in the picture.** AppSheet binds one table to one
  worksheet and does not discover new tabs by itself, so a tab per lecture
  means adding a new AppSheet table every lecture. `mergeTabsIntoOne()` moves
  existing per-lecture rows into the single tab
- `formatTab_()` sets every column's width, alignment and wrapping from the
  `COLUMNS` table, plus a dark header row, frozen panes, borders and zebra
  striping. `reformatAllTabs()` applies it to tabs that already exist — run it
  once after pasting a new version
- forces the Phone column to text format. Sheets was reading `01129907116` as
  a number and dropping the leading zero (visible in the old `Sheet1`:
  `12436494`). Already-stored numbers cannot be recovered
- `migrateOldRows()` copies the 4 existing `Sheet1` rows into the Lecture 1 tab,
  marking Mistakes as `(not recorded)`. Run it once by hand, check, then delete
  `Sheet1` yourself
- **a `DESIGN_VERSION` stamp.** Every tab records the version it was last
  formatted at, and the next submission reformats any tab that is behind. So
  the look is a rule the script enforces, not something anyone styles by hand,
  and existing tabs catch up on their own — bump `DESIGN_VERSION` after
  changing `COLUMNS` or `formatTab_()` and that is the whole job. The check is
  one property read per submission, wrapped in try/catch: formatting is
  cosmetic and must never cost a submission
- **an optional hand-styled `Template` tab**, off unless you create it. If it exists, every new lecture
  tab is a copy of it, so colours, widths, conditional formatting and notes set
  by hand in Sheets carry over without touching code. `createTemplateTab()`
  makes one; delete it and the script falls back to `formatTab_()`.
  `reformatAllTabs()` pushes the Template's look onto tabs that already exist
  (formats yes; banding and conditional-format rules only travel with a fresh
  copy). Two sources of truth is the trade — `getSheet_` re-stamps the header
  row if the Template has drifted from `COLUMNS`
- saves the result screenshot to Drive and links it from the Screenshot column.
  **This adds a Drive scope, so the first run will ask for authorisation again**
  — approve it, or every row lands with `(image failed: …)` while the rest of
  the row still saves correctly. Run `testSubmission()` from the editor once to
  confirm the whole path, including Drive; it sends a real 2x2 PNG

Because the quiz posts with `mode:"no-cors"`, **the browser cannot read the
response** — if the script throws, the student still sees "sent to your
teacher". Verify in the sheet, or in the Apps Script editor's Executions tab.

## Open decisions

- **Old QR codes are dead, on two different domains.** `/curriculum/slides`
  and `/curriculum/quiz` return 404 after the restructure. Separately, the
  printed booklet's QR pointed at `https://eissa2002.github.io/quiz`, which
  also returns 404 (that account's root still answers 200, so a redirect stub
  could be added *there* — it is a different repo, not this one). Redirect
  stubs were offered for both and are not done; the new handout avoids the
  problem for anything printed from now on.
- ~~The handout's Arabic needs a read-through.~~ **Resolved.** The first
  PDF's Arabic could not be extracted (no usable ToUnicode map — it came out
  as detached, reordered glyphs). A second PDF was supplied whose fonts embed
  correctly, and its Arabic is now in the handout verbatim, including the
  per-stage, per-term and per-habit lines. Also restored: the "quickest way to
  keep them apart" paragraph, which the first HTML pass had dropped.
- **No landing page.** `/curriculum/` currently renders `README.md` via Jekyll.
  `/curriculum/dashboard/` now does what a landing page would; making it the
  root was offered and not yet decided.
- Slide 12 says "10 questions" as static text; it is not derived from the
  quiz's `QUESTIONS.length` (different page). Templates say just
  "Test yourself".
- **Jekyll is a liability here.** Any Markdown file containing Liquid
  delimiters fails the build, and a failed build blocks the deploy of the
  slides and quiz too — a docs typo can take the teaching pages offline.
  Adding `.nojekyll` makes the build serve files verbatim and immune to
  this, but it also removes the auto-generated landing page at
  `/curriculum/`, so it needs a real root `index.html` alongside it.
  Offered, not yet decided. **Warning:** `.nojekyll` would also start serving
  `lecture2/_teacher/` and `lecture3/_teacher/` — the answer keys — publicly.
  Move those out of the repo (or to a private one) before ever adding it.

## Adding a lecture

```bash
python scripts/new_lecture.py 2 "Variables & Data Types"
```

Then write the slides (`<section class="slide">` blocks, QR slide stays last)
and the questions (`SECTIONS` / `QUESTIONS` at the top of the quiz `<script>`).
Answer positions do not matter any more — they get shuffled.

For anything bigger than lecture 1, copy lecture 3's generators instead and
keep content in them and in `_teacher/exercises.json`. Before publishing, all
of these, not only the first:

1. `python scripts/check_lecture.py` and `node scripts/test_pages.js`
2. `python scripts/protect_answers.py N` after any question edit
3. render every printed `.sheet` on its own; each must be exactly one A4 page
4. look at the rendered pages — the gates measure structure, not teaching;
   lecture 3's first build passed them all while it was thin and picture-less
5. read every exercise against its answer; check questions for duplicate
   *facts*, not duplicate wording
6. `python scripts/build_dashboard.py`

## Lecture 3 — what to know before touching it

Covers **two** textbook lessons, 1-2 How AI Works (pp. 13-19) and 1-3 AI in
Daily Life and Industry (pp. 20-25): one alone was about 70% of lecture 2's
material. Title "How does it learn?", accent `#1D6FA5`.

**Every lecture 3 file is generated — edit the generator, never the HTML.**

| Output | Generator |
|---|---|
| slides | `build_lecture3_slides.py` (slide list inside; shell in `lecture3_slides_base.html`) |
| quiz | `build_lecture3_quiz.py`, then `protect_answers.py 3` |
| handout, homework, answer key | `build_lecture3.py` + `lecture3/_teacher/exercises.json` |

All three rebuild byte-identical from the repo. The slide builder must start
from the base file, never from the published deck — its injections (lightbox,
exam-code gate) are guarded by their CSS, so rebuilding on a built deck skips
markup it needs.

**The Arabic is written, not sourced.** The Arabic textbook yields no
extractable Arabic (the ToUnicode problem lecture 1 had) and no OCR is
installed, so all lecture 3 Arabic is written in the Egyptian teaching
register. It needs a teacher's read-through.

**The quiz**: 36 questions, weighted to the exam — 3 from lecture 1, 9 from
lecture 2, 24 from lecture 3. Four options each, every wrong option from the
same material (the first draft had absurd distractors that made it easy
whatever the labels said). Four **minimal pairs** differ by one word that
flips the answer. Questions carry `d:` 1-3; `bandedOrder()` goes easy → hard,
shuffling inside each band.

**The exam code is covered on the deck** until the teacher presses **E**,
clicks the panel, or turns it on from the dashboard. A speed bump only — the
quiz address is guessable. The QR is still built from `LECTURE.quizUrl` on
load (the harness checks it); only the view is gated. The printed booklet and
homework carry **no QR or quiz address**: the exam is taken in the lesson.
`check_lecture.py` now treats a QR on the handout as optional.

**Class work 1-4, homework 1-20 in three parts** (lesson 1-2, lesson 1-3,
optional thinking/research), numbered by printed position; the answer key
uses the same numbers. A **four-tasks interlude** (classification, detection,
recognition, generation — not in the book, labelled as such) sits in both the
deck and the booklet.

**Printed documents are one `.sheet` per A4 page, always.** The answer key was
one long `.sheet`; Chrome paginated it, other PDF paths did not, and it would
not print. `KEY_PAGES` in `build_lecture3.py` now lists what goes on each of
its 15 pages. Add an exercise → add it to a page there and re-run the page gate.

Bugs caught here, all fixed: `short` exercises printed no question (no branch
in `exercise()`); five answers attached to the wrong question; two exercises
that were the same task; the template's demo pages leaking in (QR sheet found
from the wrong `<section>`). None of those are visible to the checker.

## Lecture 4, and the Chapter 1 exam

Lecture 4 is lesson 1-4, Ethical Issues with AI (pp. 26-32), accent `#A63D5B`,
and it closes Unit 1. **Curriculum only** -- the teacher's instruction: no
foundations or extras. Two ideas the English book gives one line each get a
slide, because the ministry's assessment book asks about them directly:
responsibility against accountability, and the proxy variable.

**The Arabic follows the Arabic textbook, said in Egyptian Arabic.** The
Arabic book's lesson 1-4 is pp. 24-30 (PDF pages 25-31) of
`data sources/Programming-ArtificialIntelligence-Ar-EB-part1_copy.pdf`. Every
Arabic line that has a counterpart in the book -- definitions, the main
question, the causes of bias, the four principles, Think it through, Think as
an engineer, Apply it, Remember, the homework's own book questions -- carries
the book's content in the book's order, in the Egyptian register the other
lectures use (the teacher's instruction), keeping the book's terms verbatim:
التحيز الخوارزمي, السمة المحمية, متغير بديل, and the principles' names. Lines with no
counterpart in the book are the teacher's own commentary. The Arabic book *is*
readable: render a page with PyMuPDF (`page.get_pixmap(dpi=120)`) and read
the image; `get_text()` comes out in visual order with broken lam-alef, so use
it only to find pages. In the booklet the Arabic sits under full English and
pages 1 and 7 had 3px and 12px to spare, so a few booklet lines carry the
book's first clause only; the deck carries them whole.

**The booklet follows the deck section by section, in the same order** --
also the teacher's instruction. `booklet()` in `build_lecture4.py` carries the
slide numbers each page covers in its comments; keep them in step. Only the
title, the part dividers and the exam QR have no page.

**One deliberate exception: slide 10.** Its proxy-variable example is the real
Amazon CV case (the word "women's" standing in for gender, Reuters 2018),
added after the booklet had been printed and handed out, at the teacher's
request -- so the booklet keeps the book's general wording there. Do not
"fix" the mismatch by editing the printed booklet.

**Deck changes after printing (2026-09-28), all slide-only.** At the teacher's
request: the four part-divider slides (a title and nothing else) and the photo
slide "Two places these questions are not theory" (our own connection, not the
book's) were removed; photos now sit on the slides they explain (Explore:
face recognition; Privacy: a public-domain street CCTV camera and a data
centre, with the book's two issues as captions). Two videos were added, each
with a watch-for question: *Gender Shades* (MIT Media Lab) straight after the
students predict face-recognition bias, and Code.org's *AI: Training Data &
Bias* after the causes. They load only when clicked (a poster until then, so a
slow connection does not stall the deck), stop when the slide changes, and do
not steal the space key; ids and channels are in `media/SOURCES.md`. **Nobody
has watched them from this repo -- preview before class.** "Which principle is
it?" and the exam-warning statements are tap-to-reveal, and a hands-up question
("would you let an AI decide who gets the job?") opens and closes the lesson.
Behaviour checked in Chrome: 11 assertions, all passing. Each reveal has its
own animation: the hidden answer breathes under its blur, then pops in when
tapped, and the true/false cross stamps in. Print shows every answer plainly.

**The four principles come first (2026-09-30), slide-only.** A "Today's map"
slide right after the guiding question pairs each part with its principle
(bias → fairness, privacy → privacy protection, XAI → transparency,
responsibility → accountability). The parts are numbered one issue each:
Part 3 is XAI, Part 4 is responsibility, and Part 5 is "Back to the four
principles". Each part's eyebrow names its principle. The deck has 28 slides, but the
booklet has no map sheet, so the booklet and deck differ by that one slide.

**Side drawings (2026-09-30), slide-only.** On a screen at least 1000px wide,
the 12 slides whose content sat in the left half get an animated explainer on
the right, from `VIZ` in the builder. Each drawing is keyed to a heading, and
`with_viz` asserts that each key matches only one slide. The drawings: the
face scan (group B gets more crosses), the data → AI → decision flow, the four
issue tiles, bias in → bias out, the CV with gender removed but "women's"
still marking it down, the black box that opens into the factors (XAI), a
one-minute think-pair-share ring on the three dark question slides, and the
principle chips and 4/4 ring at the close. Each drawing plays when its slide
opens and replays when tapped. Under 1000px the drawings are hidden. The final
frame of every animation is the element's resting style, so with reduced
motion and in print each drawing shows complete. The two videos also grow on
wide screens, up to what still fits the height.

**The Chapter 1 exam is printed, not online** -- the teacher's choice, because
essay answers cannot be marked automatically. `lecture4/_teacher/chapter1-exam.html`
is the paper (6 pages) and `chapter1-exam-key.html` the marking scheme (5 pages);
content in `chapter1-exam.json`. Shape copied from the ministry's weekly
assessments: four-option MCQ plus essay. 20 MCQ in three labelled levels
(Remember 7, Understand 7, Apply and analyse 6), then 6 essays rising 2-3-3-3-3-6
marks; 40 marks, 60 minutes, every lesson 1-1 to 1-4 at every level. The last
essay is the book's own [6] exam-style question from lesson 1-3.

**Every item is sourced -- the teacher's rule.** Each question is either one of
the textbook's own (Try, Worked Example, Exercise, exam-style) or an item from
the ministry's assessment book in `data sources/`, translated into the book's
English, and its `src` names which, down to the model and question number.
`check_exam()` refuses any item whose `src` does not begin `Book p.` or
`Ministry assessments`, and requires exactly five MCQ per lesson. The first
draft had five scenarios written for it; all five were replaced. A paper
cannot shuffle, so each MCQ's correct letter is set by hand in `pos`;
`check_exam()` fails the build unless the letters are exactly five each, no
letter runs three times in a row, both sections go easy to hard, and every
essay has one marking point per mark. Writing space is roughly three to four
lines per mark -- the first render gave a 3-mark answer four lines and left
the pages half blank, which no gate caught.

## Lectures 6 and 7 -- lessons 2-2 and 2-3, Unit 2 complete

- **Lecture 6** is 2-2, Network Security Design (English book pp. 41-47,
  Arabic book pp. 38-43). Accent `#B5531C`, title "What if one wall falls?".
  It has 23 slides and no video: none from a source I could confirm.
- **Lecture 7** is 2-3, Incident Response and Risk Management (pp. 48-54,
  Arabic pp. 44-49). Accent `#4F55B8`, title "When something goes wrong".
  It has 27 slides and Code.org's *The Internet: Cybersecurity & Crime*
  (AuYNXgO_f3Y; preview it). It closes with Unit 2's three lessons.

Each has a 20-question quiz, a 9-sheet booklet, 16 homework exercises, an
answer key and student model answers. Every item names its book page or
ministry item.

**Both are derived from lecture 5, not written by hand.**
`scripts/tools/derive_slides.py N` builds `build_lectureN_slides.py` from
lecture 5's builder. It keeps the helpers, lightbox, gate, video, reveal
and drawing code, and swaps in `scripts/tools/lectureN/{content,slides}.py`
plus the drawing CSS. `scripts/tools/derive_print.py
scripts/tools/lectureN/spec.py` does the same for `build_lectureN.py`.
`scripts/tools/lectureN/exercises.py` writes `exercises.json`, including
`ANSWERS` and `MODEL`. To change a lecture, edit its sources in
`scripts/tools/lectureN/` and re-derive. Re-deriving 6 reproduces the
committed builders byte for byte. `new_shell.py` makes a new lecture's
folders, slide base and quiz page. `sheet_gate.py` (one A4 page per
sheet), `mm.py` (sheet heights in mm; about 271mm is the printed limit)
and `shots.py` (deck contact sheets) are the checks used. They live here
because the session scratchpad was wiped once, taking them with it.

**What the Arabic book and the ministry add, and the decks teach:**
- **2-2:** a firewall can also sit between parts of a network or on a host;
  a VPN uses tunnelling; zero trust checks identity, permissions and context;
  the perimeter is a term asked for by name.
- **2-3:** the incident is defined by confidentiality, integrity and
  availability; stage 6 is also called *lessons learned and improvement*
  (the deck has a slide on the two names); stages overlap or repeat in
  practice; high impact with low likelihood counts as medium.

The 2-3 risk-ranking exercise uses the English book's numbers (3x3, 1x3,
3x2, 1x1). The Arabic book's version is qualitative, with a tie.

**A drawing must not give away a reveal.** The first drawing on the
risk-ranking slide showed a -> c -> b -> d next to the hidden answers. It is
now a worked example on a risk that is not in the table.

**Long definitions use `.statement.def`**, a smaller statement. The full
statement font pushed the VPN slide off the top.

## Lecture 9 -- lesson 3-1 and Qureo chapter 31, Unit 3 begins

- **Lecture 9** is 3-1, The Overall Structure of Web Applications (English
  book pp. 56-61), plus Qureo chapter 31, Functions (4). Accent `#7D5A1E`,
  title "What happens when you click?". 31 slides, a 23-question quiz in six
  sections, an 11-page booklet, 16 homework exercises, an answer key and
  model answers. Every item names its book page, ministry item or Qureo
  chapter.
- **Why a book lesson and a Qureo chapter together:** the ministry's plan for
  2026/27 gives each week four periods of the book and two of the Japanese
  platform (Qureo). The plan pairs 3-1 with Qureo 45-46; the class is behind
  on Qureo, so lecture 9 takes the next chapter after lecture 8 (28-30): 31.
- **Lecture 8 is the odd one out:** a JavaScript review of Qureo 28-30, made
  with `new_lecture.py`, not this pipeline, and with no `_teacher/`.
- **Sources, in Google Drive** (the teacher's folder, owner
  eissaislam50@gmail.com): `Programming-ArtificialIntelligence-En-EB-part1_copy.pdf`
  (Units 1-4), `...-En-EB-part2_copy.pdf` (Units 5-7),
  `...-Ar-EB-part1_copy.pdf`, `...-Ar-EB-Assessments-1_copy.pdf` (the
  ministry's assessment book; its Arabic extracts reversed, right to left,
  so reverse each line to read it), and the "Ministry course track" folder:
  photos of the ministry's week-by-week plan.
- **What the Arabic book and the ministry add to 3-1:** the three tiers are a
  simplified teaching model and real applications can differ; some web
  applications can also be installed; the backend, not the frontend, sends
  the request to the database (assessment form A).
- **Built with the lecture 5 pipeline**, from `scripts/tools/lecture9/`.
  Two optional hooks were added for it; lectures 6 and 7 re-derive
  unchanged:
  - `derive_slides.py N ... doc.txt script.js` -- a lecture's own script,
    added to the page's script before the deck starts. Lecture 9's is the
    step-by-step players: the request flow (`flow()`) and the code tracer
    (`tracer()`), both written as data in `content.py`. A separate
    `<script>` in the slide body does NOT work: `check_lecture.py` and
    `test_pages.js` read the page's first script as its config.
  - `PATCHES` in `spec.py`, applied by `derive_print.py` -- lecture 9's lets
    an exercise carry `code`, printed as a box on the sheet, in the key and
    in the model answers.
- **The quiz takes `c:` for code**, shown as a box under the question, as on
  lecture 8 (`add_code_box` in `build_lecture9_quiz.py`). Question texts must
  be unique: the harness tells questions apart by their text.

## Lecture 10 -- lesson 3-2 and Qureo chapters 32-33

- **Lecture 10** is 3-2, Web Application Communication Methods (English
  book pp. 62-67), plus Qureo chapters 32 (Flowchart) and 33 (the
  comprehension check on 31-32) -- two chapters, at the teacher's request.
  Accent `#5E6B1F`, title "How do they talk?". 33 slides, 24 questions, a
  10-page booklet, 16 homework exercises, key and model answers.
- **What the Arabic book and the ministry add to 3-2:** HTTPS also protects
  integrity and authenticates the server; a 500 alone does not say the
  detailed cause; a "Read the data (JSON)" activity (name a key and its
  value). The assessment book's 3-2 section is periods 1-3 and forms A-C.
- **Qureo 32's own lesson text is locked on the platform** (only its
  description and lesson titles are readable), so the flowchart part teaches
  the standard symbols -- oval, rectangle, diamond, parallelogram -- and how
  a diamond becomes `if ... else`. Check it against the platform once the
  account reaches chapter 32.
- **A third player, `chart()`**, lights the shapes of a flowchart; each
  shape is a `<g data-id>`. `flow()` now takes its boxes as an argument
  (client and server here). The flowcharts are literal SVG in `content.py`
  (the booklet reads them with `slide_svg()`, and `exercises.py` reads them
  for the flowchart exercises); a print exercise may carry `svg` as well as
  `code` (lecture 10's `PATCHES`).
- **Arabic lines and comparisons.** In a right-to-left line, `12 > 10`
  shows mirrored, as `12 < 10`. The players (lectures 9 and 10) wrap every
  run of code in a left-to-right isolate (U+2066 ... U+2069) before showing
  it; lecture 8's quiz has the isolates written into its Arabic
  explanations. Any new Arabic text holding `<`, `>` or `=` needs the same:
  an isolate, or `<span dir="ltr">` in HTML.

## Lecture 11 -- lesson 3-3 and Qureo chapters 34-36, Unit 3 complete

- **Lecture 11** is 3-3, Fundamentals of Frontend Technology (English book
  pp. 68-74), plus Qureo 34 HTML (2), 35 CSS (2) and 36 (review of 34-35).
  Made longer at the teacher's request ("it ends fast"): 44 slides, a
  31-question quiz, a 15-page booklet, **six** class exercises (the
  `IN_CLASS` patch in its spec) and 18 homework exercises. Accent `#7A3B69`,
  title "What is a web page made of?". It closes Unit 3.
- **What the Arabic book and the ministry add to 3-3:** a page need not use
  all three technologies; semantic HTML helps search engines but does not
  guarantee a higher ranking, and accessibility needs other practices too;
  React is a JavaScript library, Next.js a framework built on React.
- **Live demos** (`tools/lecture11/script.js`): the same page as HTML only,
  then with CSS, then with JavaScript (the counter counts only then); one
  layout at phone, tablet and PC width; and an editor whose preview is an
  `<iframe sandbox="">`, so nothing a student types can run a script. Keys
  and swipes inside a demo are stopped there, or typing a space would turn
  the slide.
- **Qureo 34-36's own text is locked on the platform**, and the earlier
  scrape (chapters 1-19) was in a scratchpad that has since been cleared.
  The deck teaches what the lesson titles name, in Qureo's CSS words
  (selector, property, value). Check against the platform when the account
  reaches chapter 34.
- **Arabic lines that show a tag** use `<span class='mono' dir='ltr'>&lt;tag&gt;</span>`:
  a bare `<header>` inside the text would be parsed as an element.

## Lecture 12 -- lesson 4-1 and Qureo chapters 37-39, Unit 4 begins

- **Lecture 12** is 4-1, Types and Characteristics of Media (English book
  pp. 75-80), plus Qureo 37 Switch Statements, 38 Modulo and 39 (review of
  37-38). The biggest lecture so far: 51 slides, a 33-question quiz in six
  sections, an 18-page booklet, six class exercises and 18 homework
  exercises, key and model answers. Accent `#245C7A`, title "Which medium
  fits the message?". It opens Unit 4 (Web and Media Design); it is the
  first lecture after the two chapter revisions, which do not take a
  lecture number.
- **What the Arabic book and the ministry add to 4-1:** TV is "usually"
  one-way; radio can be heard while moving or doing other tasks, depending
  on coverage; a website is reached wherever there is a suitable network,
  and some web apps can be installed; most (not all) of its functions need a
  network, and users usually have to open it unless the service sends
  notifications; the choice of medium also depends on the resources you
  have. The assessment book's 4-1 section is periods 1-2 and forms A-C; its
  MCQs and essays are in homework exercises 10-16 and in the quiz.
- **Demos** (`tools/lecture12/script.js`): the media explorer (what each
  medium carries, which way, whether it needs the Internet), "Pick the
  medium" (eight situations; a second-best answer such as SNS ads for a TV
  advert counts as fine), share the candies (the remainder, drawn), the code
  tracer of lectures 9-10 (three programs), and a **live JavaScript box**.
- **The live JavaScript box runs the student's code in a Web Worker** made
  from a Blob: no page, no storage, and `worker.terminate()` after two
  seconds, so `for (;;) {}` prints "Stopped: it ran too long" instead of
  freezing the projector. `console.log` is passed in as a parameter of
  `new Function`, so a syntax error comes back as a line in the console,
  not an exception. Checked in Chrome over http and from a file:// path.
- **Qureo 37-39's own text is locked on the platform**, like 34-36. The
  deck teaches switch (case, break, default, and what happens without
  break) and % (the remainder, even and odd, every third one, the last
  digit) with only the JavaScript the class has: let, arrays, for ... of,
  if ... else, ===. Check against the platform when the account reaches
  chapter 37; Qureo 46-47 come back to remainder and switch.
- **Print:** an answer that is a program (it has an indented line) keeps its
  indentation, in a code font, in the key and the model answers
  (`anscode()`, a patch in its spec). Arabic notes that hold code wrap it in
  U+2066 ... U+2069, as lectures 8-10; Arabic slide lines use
  `<span class='mono' dir='ltr'>`, which no longer breaks across two lines.

## Lecture 13 -- lesson 4-2 and Qureo chapters 40-42

- **Lecture 13** is 4-2, Information Design and User Experience for Websites
  (English book pp. 81-87), plus Qureo 40 const / Inequality, 41 While
  Statements and 42 (review of 40-41). As big as lecture 12: 51 slides, a
  35-question quiz in six sections, a 17-page booklet, six class exercises
  and 18 homework exercises, key and model answers. Accent `#8E2470`, title
  "Who is this page for?". Seven parts: persona, wireframe, the four
  principles of design (CRAP), user-centered design; then const and the
  comparison signs, while, and the review.
- **What the Arabic book and the ministry add to 4-2:** a persona is built,
  as far as possible, on research or data; age or occupation go in only when
  they matter; it helps the team discuss needs instead of assumptions, but
  it is not a required step in every project. A wireframe usually uses few
  visual details. Contrast must keep text readable and not rely on colour
  alone; alignment follows the language direction -- Arabic text starts on
  the right; the four visual principles do not replace usability or
  accessibility standards. UCD tests with users and improves again and
  again. The assessment book's 4-2 section is periods 1-3 and forms A-C; its
  MCQs and essays are in homework exercises 9-16 and in the quiz.
- **Demos** (`tools/lecture13/script.js`): "Fix the page" (a messy shop
  page; each of C, R, A, P switches on one fix -- proximity off lays the
  books out in far-apart rows with `display: contents`), the same clinic page
  as a wireframe and then as the final design, "Which principle is it?"
  (lecture 12's pick game with eight design changes), "Compare two numbers"
  (a and b, six signs, true or false live), the code tracer and the live
  JavaScript box.
- **The live box now also stops after 200 printed lines**, not only after
  two seconds: a `while` loop that prints forever (the deck's "A loop that
  never ends") would otherwise flood the page with messages before the
  timer fires. The worker throws after line 200 and says why.
- **Qureo 40-42's own text is locked on the platform**, like 34-39. Qureo's
  "Inequality" is taught both ways it can be meant: the comparison signs
  `< > <= >=` and the inequality operator `!==`. Check against the platform
  when the account reaches chapter 40.
- **Ligatures:** in the body font, `=>` prints as an arrow. Text that names
  that sign (homework exercise 21, the booklet) avoids writing it; code
  boxes and slide code have ligatures off.
- **Revealed answers to open questions are ticked**, not crossed: `li.rv`
  shows a cross when revealed unless it also has `tf-t`. Lecture 13 adds
  `tf-t` to every open question (the `QA` class in its slides); lecture 12
  was fixed the same way, keeping the cross only on its two false
  statements. Lectures 9-11 still cross a few open questions (2, 4 and 3).

## Lecture 14 -- lesson 4-3 and Qureo chapters 43-45

- **Lecture 14** is 4-3, Methods for Evaluating Websites (English book pp.
  88-94), plus Qureo 43 CSS (3), 44 Website creation and 45 (review of
  43-44). 48 slides, a 33-question quiz in six sections, an 18-page booklet,
  six class exercises and 18 homework exercises, key and model answers.
  Accent `#2A4D8F`, title "Is the website working?".
- **What the Arabic book and the ministry add to 4-3:** qualitative methods
  use observation, interviews and descriptive evidence to understand the
  experience and its possible causes, and one study may combine both kinds;
  metric names and calculations differ between analytics tools; PV counts
  repeat views and is not the number of people; each tool defines the bounce
  rate its own way and it does not explain a cause on its own; a CVR must say
  what it divides by (users or visits); the three heuristics are examples of
  a longer list. The assessment book's 4-3 section is periods 1-3 and forms
  A-C; its MCQs and essays are in homework exercises 9-16 and in the quiz.
- **Sources this time came from the transcript, not Drive:** the Google
  Drive connector was not available, and the session's saved book texts had
  been cleared; the earlier Drive reads were still in the session transcript
  (`~/.claude/projects/.../<session>.jsonl`) and were pulled out of it. The
  Arabic book and the assessment book come out reversed, line by line, as
  before.
- **Demos** (`tools/lecture14/script.js`): two pick games (qualitative or
  quantitative; which heuristic) -- lecture 12's game, its question and hint
  now read from data- attributes; "Read the numbers" (ten visits to a
  bookshop; PV 22, bounce rate 40%, CVR 20%, and "Another day" makes a random
  day to work out first); "Spot the problem" (a booking form with one fault
  per heuristic, before and after the fixes; Book and Delete really respond);
  the box model (padding, border, margin, and the CSS beside it); and lecture
  11's live HTML editor.
- **The base page already has a `.stats` class** (a flex row): the numbers
  demo is `.stx` for that reason. Check a new demo's class names against
  `lectureN_slides_base.html`.
- **The live editor's preview gets `<base href="about:srcdoc">`.** Without
  it the srcdoc frame takes the deck's address, so clicking `<a
  href="#books">` in the preview loads the whole deck inside the frame. With
  it the link scrolls inside the preview. Lecture 11's editor does not have
  the fix yet; its examples have no links, but a student who types one sees
  the deck appear in the preview.
- **Qureo 43-45's own text is locked on the platform.** The deck builds on
  lecture 11's CSS with margin and the box model, class and id selectors,
  width and `margin: auto`, then a one-page site: header, nav, main, sections,
  footer, links to `#ids`, a list for the menu, and alt text (tied back to
  accessibility in 4-2). Check against the platform when the account reaches
  chapter 43.

## Lecture 15 -- lesson 4-4 and Qureo chapters 46-48, Unit 4 complete

- **Lecture 15** is 4-4, The Iterative Improvement Process for Websites
  (English book pp. 95-101), plus Qureo 46 Functions / for of / Remainder,
  47 switch statement (2) / Negation and 48 (review of 46-47). 42 slides, a
  32-question quiz in six sections, a 16-page booklet, six class exercises
  and 18 homework exercises (one of them a whole-Unit-4 task), key and model
  answers. Accent `#1B6B5A`, title "What makes a website better?". It closes
  Unit 4; the Chapter 4 exam lives in its `_teacher/`.
- **What the Arabic book adds to 4-4:** Check compares with the starting
  point and the goal; Act keeps or widens what worked, or changes the plan;
  a change may be small or large; design thinking is a flexible model you
  move back and forth in, and Empathize uses observation, questions and
  research; an A/B test fixes its metric and analysis plan beforehand,
  splits users or visits as randomly as possible, and a bundle of changes
  measures the bundle, not each element. **The assessment book does cover
  4-4** (pp. 81-86 of the full PDF: periods 1-3, forms A-C). A cut-short
  Drive read first made it look as if it stopped at 4-3; its MCQs and essays
  are now in homework exercises 9-14 and 18, and in the Chapter 4 exam.
- **Demos** (`tools/lecture15/script.js`): "Run the PDCA loop" (a club's
  event page at 12 sign-ups in 100 visits, goal 20; each round plan one
  change, do it, check the number, keep or undo it -- one change makes it
  worse on purpose); "Run an A/B test" (true rates 10% and 13%; with 20
  visitors each the winner flips, with 1,000 it settles); two pick games
  (which PDCA step; which design-thinking step); the code tracer; the live
  JavaScript box.
- **Qureo 46-48's own text is locked on the platform.** The deck brings back
  functions with return (lecture 9), for ... of and % (lecture 12) and
  switch (lecture 12), and adds cases that share one block and the negation
  operator `!`. Check against the platform when the account reaches 46.
- **Book text this time** came out of the session transcript again (the
  Drive connector was not available): the English and Arabic books' 4-4.

## Chapter revisions -- revision/chapter1 ... revision/chapter4

- **Revisions are not lectures.** They first went in as lectures 12 and 13;
  the teacher asked for them to stand apart, so they live at
  `revision/chapterN/` (slides, quiz, handout, homework, `_teacher/`) and do
  not take a lecture number. The next lecture is lecture 12.
- **How a page knows it is a revision.** Its LECTURE CONFIG keeps
  `LECTURE_NUM = N` (the chapter) and adds `PAGE_PATH = "revision/chapterN"`
  and `PAGE_LABEL = "Chapter N Revision"`; its quiz link, QR code and the
  label its results are recorded under come from those, not from
  `/lectureN` and "Lecture N". Results land on a "Chapter N Revision" tab
  of the sheet.
- **Every tool walks both kinds of folder** through `scripts/units.py`:
  `check_lecture.py`, `protect_answers.py` and `test_pages.js` take `12`
  for a lecture or `r1` for a revision; `build_dashboard.py` shows the
  revisions in their own "Chapter revisions" section (their model answers
  open and print from there, but are never "released": that switch is per
  lecture number); `vault.py` seals `revision/chapterN/_teacher/` into
  `dashboard/vault/revision/chapterN/`.
- **Building one.** Sources are `scripts/tools/revisionN/`.
  `python scripts/tools/derive_revision.py N` derives
  `build_revisionN_slides.py` and `build_revisionN.py` from lecture 5's
  builders, like a lecture's, then moves every path and label to the
  revision (`revisionize()` adds `PAGE_PATH`/`PAGE_LABEL` to each page).
  Then `python scripts/tools/revisionN/exercises.py`,
  `build_revisionN_quiz.py`, `protect_answers.py rN`, and the two builders.
  A new chapter's shell: `derive_revision.py N "Title" "#accent"`.
- **Chapter 1** is Unit 1, lessons 1-1 to 1-4, "Ready for Chapter 1?",
  accent `#8A2B2B`. **Chapter 2** is Unit 2, lessons 2-1 to 2-3, "Ready for
  Chapter 2?", `#36454F`. **Chapter 3** is Unit 3, lessons 3-1 to 3-3,
  "Ready for Chapter 3?", `#6B4E16` (25 slides, 30 questions). **Chapter 4**
  is Unit 4, lessons 4-1 to 4-4, "Ready for Chapter 4?", `#4A3F8F` (31
  slides, 32 questions).
- **Chapters 3 and 4 are book only, like their exams.** Their quizzes keep
  only the book sections of lectures 9-11 and 12-14 (an assert refuses a
  Qureo question). Lesson 4-4's quiz questions and exercises were written
  from the book, because lecture 15 was being built at the same time; they
  could be switched to lecture 15's own. Marking points and quick-fire
  answers tick when revealed; only false traps cross. The printed booklet
  has no `--wrong` colour variable, so revision diagrams use a literal red.
- **`sheet_gate.py` writes `gate.html`/`gate.pdf` into the folder it is
  given**: runs in parallel need separate folders.
- **Chapters 1-4 Revision** is at `revision/all/`, a revision numbered 0
  (`units.py`: CLI `ra`, tag `RA`, `PAGE_PATH` `revision/all`,
  `LECTURE_NUM = 0`), "Ready for the term exam?", accent `#2E5E4E`. Book
  only: 47 slides (per chapter a divider, the lessons' takeaways, one
  diagram, 10 flashcards, 5 traps, "also on the exam", the chapter's 6-mark
  question with its points), a 40-question quiz (10 a chapter), a 28-page
  booklet, 16 homework exercises.
- **"Also on the exam" (added 2026-12-30).** The teacher asked whether the
  term revision covers the whole curriculum. A lesson-by-lesson check against
  the textbook (pp.4-101) and the assessment book found it fully covered only
  about 44% of what the assessment book asks (Ch1 37%, Ch2 40%, Ch3 49%,
  Ch4 51%; the chapter revisions cover about 90%). The gaps are now
  `tools/revisionall/checklist.py`: 97 questions, 5-12 a lesson, each with
  the Arabic way it is asked, the answer and its page ("assessment book"
  where only that book has it). `data.py` attaches them as `L["more"]`; the
  deck shows one slide a lesson after the traps (2-1 and 2-3 have two), answers
  blurred until tapped; the booklet adds "Also on the exam" pages after each
  chapter, rows shared evenly, `MORE_PER_PAGE = 9` (10 overflowed Chapter
  3 once it had 20 items). All fit: 28 sheets one A4 each; every new slide fits 1280x720 with all
  answers shown. The 1-1 takeaway's four stages are the book's own key
  takeaway wording (p.5 lists five stages), so it stays; the five stages are
  the first "also on the exam" item. Built by
  `scripts/tools/derive_revision_all.py` (stand-in lecture number 977), then
  `tools/revisionall/exercises.py`, `build_revisionall_quiz.py`,
  `protect_answers.py ra` and the two builders. It only picks from the four
  chapter revisions, so rebuild those first. `test_pages.js`, `vault.py`
  and the dashboard all know about it.
- **The chapter revisions show the same items (added 2026-12-30)**, so each
  is complete for its own chapter. `tools/revisionK/data.py` loads
  `tools/revisionall/checklist.py` (one list, never two copies) and attaches
  `L["more"]`; the deck adds "Also on the exam" after each lesson's traps
  (halved past seven, so 2-1 and 2-3 have two slides) and "Four steps for every
  lesson"; the booklet adds one page a lesson after the exam question
  (`MORE_PER_PAGE = 10`, so 2-1 has two). Sheets: Ch1 20, Ch2 17, Ch3 16,
  Ch4 20, all one A4 each; new slides fit 1280x720 with at least 78 px to
  spare. Chapters 1 and 2 now also tick revealed marking points and
  quick-fire answers (`QA`), as 3 and 4 already did. The four things the
  check found in no revision at all (the p.52 ransomware case, Diffie-Hellman
  key agreement p.34, the p.82 persona example, the p.59 fault diagnosis)
  became four more items the same day (2-1, 2-3, 3-1, 4-2): 97 in all.
- **Nothing in them is new.** `tools/revisionN/data.py` holds, per lesson,
  the book's key takeaway, its key terms (English and Arabic), four exam
  traps and the lesson's exam-style question; `POINTS` at its foot are that
  question's marking points, copied from the teaching lecture's answer key.
  The deck, the booklet and the flashcards all read this one file.
- **The quizzes** take their questions from the quiz builders of lectures
  3-4 and 5-7, unchanged, regrouped by lesson (8 a lesson for Chapter 1, 10
  for Chapter 2), with a fixed easy/medium/hard mix. Lecture 2's quiz is not
  used: its answers are only fingerprints, and lecture 3 already covers 1-1.
- **The exercises** (`tools/revisionN/exercises.py`) are picked, with their
  answers and model answers, from the teaching lectures' `exercises.json`
  -- so those `_teacher/` files must be present (`python scripts/vault.py
  open`) to rebuild. Types `sort` and `order` (lectures 2-3) are avoided:
  lecture 5's print code does not render them.
- **The diagrams** are the teaching lectures' own, copied into
  `content.py` as literals (the booklet reads them with `slide_svg()`);
  lesson 1-1's timeline is new, because lecture 2's deck was hand-made.
- **Flashcards** (`tools/revision1/script.js`, the same file in 2): term on
  the front, the meaning in English and Arabic on the back; "Not yet" sends
  a card to the back of the pile.
- **The booklet is three pages a lesson** -- takeaway, picture and traps;
  the key terms; the exam question with room to plan and its points. Two
  pages a lesson overflowed A4.

## The Chapter 2 exam

The Chapter 2 exam is printed, not online, like Chapter 1. The paper is
`lecture7/_teacher/chapter2-exam.html` (7 pages) and the marking scheme is
`chapter2-exam-key.html` (5 pages). It covers Unit 2, lessons 2-1 to 2-3,
in 70 minutes for 48 marks:
- **Section A:** 24 MCQ, 8 per lesson, easy to hard. Six of each letter,
  and no letter three times running.
- **Section B:** 6 written answers, 2 per lesson, worth 2, 3, 3, 4, 6 and 6
  marks. Each answer's mark points add up to its marks.

Every item is from the book or the ministry's assessment book and names
its source; `check()` refuses one that does not.

To rebuild: `python scripts/tools/chapter2_exam_data.py` (the questions, to
`chapter2-exam.json`), then `python scripts/build_chapter2_exam.py`. The
builder imports the Chapter 1 exam's own functions from `build_lecture4.py`,
so the two papers look alike.

Watch for one thing: a correct option that is much longer than the others
gives itself away. Two of the ministry's correct options were shortened to
match their distractors.

## The Chapter 3 exam

Printed, like Chapters 1 and 2. The paper is
`lecture11/_teacher/chapter3-exam.html` (7 pages) and the marking scheme
`chapter3-exam-key.html` (5 pages); lecture 11 closes Unit 3. It covers
Unit 3, Web Applications, lessons 3-1 to 3-3, in 70 minutes for 48 marks,
in the Chapter 2 exam's shape: 24 MCQ (8 per lesson, six of each letter,
easy to hard) and 6 written answers (2, 3, 3, 4, 6, 6 marks).

**The school book and the ministry's assessment book only** -- the
teacher's rule for this exam; nothing from the Qureo platform. Every item
names its book page or its assessment-book period and form. The two
6-mark questions are the book's own exam-style questions for 3-1 (posting
a photo on a social app) and 3-3 (the library page).

To rebuild: `python scripts/tools/chapter3_exam_data.py`, then
`python scripts/build_chapter3_exam.py` (derived from the Chapter 2
builder). It is listed in `EXAMS` in `release_answers.py`, so the
dashboard shows it with the other chapter exams and can publish the paper
(never the marking scheme) once it has been sat.

## The Chapter 4 exam

Printed, like Chapters 1 to 3. The paper is
`lecture15/_teacher/chapter4-exam.html` (7 pages) and the marking scheme
`chapter4-exam-key.html` (6 pages); lecture 15 closes Unit 4. It covers
Unit 4, Web and Media Design, lessons 4-1 to 4-4, in 70 minutes for 48
marks. Section A has 24 MCQ: 6 per lesson, two at each level, six of each
letter, easy to hard. Section B has 6 written answers worth 2, 3, 3, 4, 6
and 6, placed so every lesson carries 6 written marks: 4-1 gets 2 + 4, 4-2
gets 3 + 3, and 4-3 and 4-4 each get the book's own 6-mark exam-style
question (pp. 91 and 99). Each lesson is worth 12 marks. **The school book
and the ministry's assessment book only**, nothing from Qureo; every item
names its source. 4-4's items are the book's own questions, each also in
the assessment book's lesson 4-4, and cite both. To rebuild: `python
scripts/tools/chapter4_exam_data.py`, then `python
scripts/build_chapter4_exam.py` (derived from the Chapter 3 builder;
`check()` is adapted to four lessons). It is listed in `EXAMS` in
`release_answers.py`. **`chapter4_exam_data.py` holds the questions and
answers, so it is gitignored** -- see "The repository is public".

## The online Chapter 4 exam

`exam/chapter4/` is the Chapter 4 exam online: the printed exam's 24 MCQ and
6 written answers, 70 minutes, 48 marks. **The student sends nothing** (the
teacher's rule, 2026-12-29: "homa yb3to" is wrong): at hand-in the page seals
the answers and stores them by itself in the results Google Sheet, and the
marking page loads everyone from there. `python scripts/build_online_exam.py 5`
builds the next chapter's the same way, once it is in `EXAMS`.

The repo is **public**, so the page holds the questions only encrypted
(AES-GCM-256, key from PBKDF2-SHA256 of an 8-character exam code, 400k
rounds, random salt), the teacher's public key, and no answers of any kind.
`python scripts/build_online_exam.py` rebuilds everything from the gitignored
`lecture15/_teacher/chapter4-exam.json` on every run, keeping the code and the
key pair unless `--new-code` / `--new-keys` is passed. **Never `--new-keys`
after the exam has been sat**: files sealed before it could not be opened. It
writes the public page and, all gitignored in `lecture15/_teacher/`:
`chapter4-exam-online.json` (the code), `chapter4-exam-private.json` (the
RSA-OAEP-2048 key pair), `chapter4-exam-marker.html` (the marking page, with
the private key and the answer key), `chapter4-exam-online.html` (the teacher
page: code, flow, limits) and `ExamKeys.gs` (sheet mode only). It refuses to
write a page holding the private key, the code, or any question or correct
option outside the ciphertext; `scripts/tools/chapter4_exam_data.py` is
gitignored for the same reason. The dashboard's Chapter exams panel opens the
teacher page and the marking page from the vault, and links the exam page.

At hand-in (the button, time-out, or `MAX_EXITS = 3` exits) the page seals the
record (a fresh AES-GCM key, wrapped with the RSA-OAEP public key) and posts it
to `RESULTS_URL` in the quizzes' own record, tab "Chapter 4 Exam", with the
sealed text in the **Date** column (any version of the script stores it, and
that column does not wrap). It shows "Sent" with an 8-hex receipt once the
script confirms. Without a connection it retries, then offers the `.pgexam`
file; it sends again on the `online` event and whenever the page is reopened
on that device. That last part also sends the answers of students who finished
while the page still only made files (before 2026-12-29).

**One-time setup, needs the teacher's Google account:** paste the current
`scripts/apps-script.gs` and deploy a **new version of the same deployment**.
Storing works without it; *reading* does not. It adds `doGet?exam=..&token=..`
(lists the sealed hand-ins) and `kind: "exam-marks"` (saves the marks, in Score,
Out of and Section breakdown). The token is an HMAC of the vault key
(`sheet_token()`); the script holds only its SHA-256. The marking page reads
with GET first, because the older script would file an unknown POST as a quiz.

The marking page loads every hand-in by itself, marks the MCQ, shows each wrong
answer, takes the written marks and saves them to the sheet, so they follow the
teacher across devices. Files can still be dropped on it. Same-name and
same-submission-id entries are flagged; Export to Excel, CSV and Print as before.

`python scripts/build_exam_results.py [5] [--push]` is the local copy: it pulls
the hand-ins into `data sources/chapterN answers/`, takes `marks.json` there,
writes `_teacher/chapterN-results.html`, and with `--push` sends those marks
(and any file the sheet lacks) to the sheet. The page edits marks and notes and
exports to Excel or PDF; edits land in `marks.json` when the dashboard is opened
with `python scripts/serve_dashboard.py` (this computer only). 
`python scripts/export_results.py [5]` saves the lot to `data sources/chapterN
results/`: the Excel, and a page and a PDF per student. **Students' names, answers and
marks never go to git, not even encrypted**: that page's vault copy is
gitignored and its dashboard button shows only on 127.0.0.1.

Anti-cheat on the page: the code only at the start; each student's own order
of questions and options, stable over reloads; a 70-minute clock that
survives a reload; full screen where the device allows; a veil whenever the
page is hidden, unfocused or out of full screen, exits counted with seconds
away, three hand the exam in; copy, cut, paste, right-click, selection, drag,
print and shortcuts off (paste attempts counted); a name watermark; one
attempt per device. A reload is recorded as a reload, not an exit.

Limits: a student who closes the page offline has no result until they reopen
it on that device; second phones, books, neighbours and photos of the screen cannot
be stopped by any page; iPhones have no full-screen mode; another browser
starts a fresh attempt (flagged by name); the sealing code is public, so a
skilled student could forge a file -- say with a cleaner exit record -- though
never the answers; the receipt identifies each file.

The sheet route stays, off: `RESULTS_MODE = "sheet"`, then `apps-script.gs`
plus `ExamKeys.gs` pasted into the Apps Script project and a new deployment.
Older tests: the scratchpad's `exam_file_test.py` (Playwright, file flow and
marker), `exam_test.py` (anti-cheat), `gs_test.js` (the sheet route, node).

**Answers left on a phone are sent from every page (2026-12-30).** The class
sat the exam on Monday 28 Dec, on the page that only made files, so none of it
reached the sheet. localStorage belongs to the whole site, so
`scripts/exam_outbox.py` adds a small `<script data-pg-outbox>` before
`</body>` of every lecture and revision page (83 pages). It posts any sealed
`pgteach:exam:<id>:file` not yet confirmed, exactly as the exam page does,
and records the receipt in `:sent`, so a student's answers arrive the first
time they open *any* page of the site on that phone and browser.
`build_dashboard.py` runs it, so rebuilt pages get it back, and
`check_lecture.py` fails a page without it. The tag carries an attribute on
purpose: the gates read a page's one bare `<script>`. Tested in Chromium with
the sheet stubbed (sends once, then never again; no page errors).

**The dashboard shows who has handed in.** The Exams tab starts with a
**Results sheet** button (the sheet id comes from `apps-script.gs`). The
online exam's box lists every hand-in live from the sheet: it makes the sheet
token from the vault key the unlocked page holds, opens each sealed answer
with the exam's private key (read from the vault), and shows name, class,
time and "marked", with Refresh and Open the sheet. The Apps Script reading
route was deployed by the teacher on 2026-12-30.

**After a `git pull`, if the build says "sealed N changed teacher file(s)"
when you changed none, stop:** the `_teacher/` copies on this machine are
older than the ones another session committed, and sealing would put the old
ones back in the vault. `git checkout -- dashboard/vault/`, then write the
vault's copies over the local ones (decrypt with `vault.decrypt`, as `seal`
does), then build again. It happened on 2026-12-30 with the marking page.

## Model answers for students (lectures 2-7)

**Published once released.** `lectureN/answers/` is a public copy, made only
for lectures listed in `scripts/answers-released.json` (2-5 so far), by
`python scripts/release_answers.py`. Add a lecture once its homework is in,
then re-run that and `build_dashboard.py`. The dashboard links released
sets and marks the rest "not released yet".

**The dashboard is locked and is the control panel.** The repo is public, so
`lecture*/_teacher/` is **gitignored**: what git holds is
`dashboard/vault/lectureN/<file>.enc`, each file AES-GCM-encrypted under one
random key (`scripts/vault.py`). `dashboard/index.html` is encrypted under the
same key behind a lock screen. `dashboard/lock.json` holds that key wrapped by
the password (PBKDF2), so changing the password only rewrites lock.json: from
the dashboard's Password panel, or `python scripts/vault.py password`. This
machine keeps the key in `scripts/.dashboard-key` (gitignored, never commit);
if it is lost, the next build asks for the password and recovers it.

- `build_dashboard.py` seals any changed `_teacher/` file into the vault, so
  the usual build order still ends with it; commit `dashboard/` afterwards.
- On a fresh clone, `python scripts/vault.py open` restores `_teacher/` and
  the gitignored answer scripts (exam data, `exercises.py`, quiz builders).
- Once open, the page reads `answers-released.json` and shows a switch per
  lecture's model answers and per chapter exam paper (`EXAMS` in
  `release_answers.py`, list key `"exams"`). With the teacher's fine-grained
  GitHub key (Contents read/write on this repo only, pasted into the page
  once per device, kept in that browser) a switch decrypts the file from the
  vault and commits the public copy and the list straight to `main`, so it
  works from a phone. It also opens any teacher file for printing.
- **`git pull` before building anything locally**: the dashboard commits to
  `main` (releases, the password), and `release_answers.py` would otherwise
  put back what it took down.
- The plaintext `_teacher` files that were in git history before the vault
  were removed by the history rewrite of 2026-12-23 (see "The repository is
  public").

Each lecture has `_teacher/model-answers.html`. These are for the students,
not the teacher: full sentences with an Egyptian-Arabic line saying why, and
no marking points. The open tasks are labelled "One possible answer". They
sit in `_teacher/`, so they have no URL before the homework is in. The
teacher prints them and hands them out afterwards.

The text is the `MODEL` block in each `exercises.json`. Lectures 2-4 build
with `python scripts/build_model_answers.py [N]`. That script imports the
lecture's own builder for its template, masthead and numbering, so an
exercise is numbered exactly as on the student's sheet: lecture 2 by
exercise number, lectures 3-4 by position. Lecture 5 builds its own model
answers in `build_lecture5.py`. The `PAGES` lists were packed from measured
heights and checked one sheet at a time.

`build_lecture3.py` now guards its main. It used to build everything when
imported.

## Lecture 5 -- lesson 2-1, and Unit 2 begins

Lecture 5 is lesson 2-1, Cryptographic Technologies and Authentication
(English book pp. 33-40, Arabic book pp. 31-37), accent `#2D7A4B`, title
"Is this connection safe?". It opens Unit 2, Cybersecurity. Generators:
`build_lecture5_slides.py` (from `lecture5_slides_base.html`),
`build_lecture5_quiz.py` followed by `protect_answers.py 5`, and
`build_lecture5.py` for the booklet, homework and answer key. The helpers,
lightbox, exam-code gate, video and reveal code and side drawings are
lecture 4's, unchanged.

**The two books differ on the handshake, and the deck carries both.** The
English book's stage 2 has the browser send a common key locked with the
server's public key. The Arabic book has the two sides derive *session
keys* in the handshake, and the ministry's assessment book asks about session
keys, the certificate checks (validity, chain of trust, matching the site's
name), 2FA against MFA, and "TLS and 2FA do not make protection absolute or
content trustworthy". So the slides teach the English stages, with the book's
own note that current TLS uses Diffie-Hellman key agreement, name the common
key for one connection a session key, and give each ministry point its own
line. 2FA vs MFA has a slide of its own.

**Content:**
- **Deck:** 30 slides. One video: Code.org, *The Internet: Encryption &
  Public Keys* (ZghMPWGXexs, 6:40, confirmed by search; nobody has watched it
  from this repo -- preview it). 11 side drawings.
- **Quiz:** 20 questions, all on 2-1, each from the book or the ministry.
- **Booklet:** 10 sheets, in the deck's order.
- **Homework:** 16 exercises on 10 sheets, in three parts plus an optional
  challenge.
- **Answer key:** 7 sheets.
- **Model answers:** 7 sheets, for the students: full sentences with an Arabic
  line each, numbered as their sheets (`MODEL` in exercises.json,
  `lecture5/_teacher/model-answers.html`). In `_teacher/` so it has no URL
  before the homework is in; the teacher prints it afterwards.

Every exercise names its page or its ministry item.

**SVG fills in the diagrams use `#fff`, never `var(--white)`**: the booklet
template does not define `--white`, so the same diagram printed with black
boxes.

**The drawing caption is `p.vcap`, not `.vcap`.** The video poster's caption
is also `.vcap`. The bare selector made the video title ink-on-dark, which
was invisible on lecture 4's two videos. That is fixed in both decks.

## Unit 1 coverage against the ministry's assessments

Every concept the ministry's assessment book asks about for Unit 1 (56, lessons
1-1 to 1-4) was checked against the decks and booklets. Two were missing and are
now taught: **hidden layers** (not in the English book, but examined -- lecture 3's
neural-network slide) and **copyright of training data** (on the book's list of
cautions, dropped from lecture 3). Six were taught but never practised --
superposition, the car's sensors, hidden layers, voice assistants, agriculture,
copyright -- and are Part 4 of lecture 4's homework, one ministry MCQ and one
ministry short answer each. The answer key's order is checked against the
homework by `check_key_order()`: it once numbered 1, 8, 2 after a regroup.

## scripts/ is not published -- it was serving the quiz answers

Until 2026-09-26 `/curriculum/scripts/build_lecture3_quiz.py` returned 200,
and that file holds every lecture 3 question with its answer and explanation
in plain text (it must: fingerprinting happens after). The page's answer
fingerprinting protected nothing. `_config.yml` now excludes `scripts/`;
verified 404 live, with the site otherwise unchanged. Anything secret must
live in a `_teacher/` folder or in `scripts/`, never anywhere else, and never
add `.nojekyll`.

## The repository is public -- scripts/ is NOT secret on GitHub

Found 2026-12-23: `gh repo view PGteach/curriculum` says PUBLIC, and
`raw.githubusercontent.com/PGteach/curriculum/main/scripts/...` serves every
committed file. Excluding `scripts/` from Pages hides it from the *site*,
not from GitHub. So these were readable by anyone who finds the repo:
`scripts/tools/chapter2_exam_data.py` and `chapter3_exam_data.py` (the
printed exams' questions and answer letters), every
`scripts/tools/lectureN/exercises.py` (homework answers and model answers),
and every `build_lectureN_quiz.py` / `build_revisionN_quiz.py` (quiz answers
in plain text, before fingerprinting). Only `_teacher/` folders are really
private: they are gitignored and reach the dashboard encrypted.

**Fixed 2026-12-23 (the teacher chose "all answer files, and erase them from
history"):**

- **Gitignored now** (`.gitignore`, `SOURCE_GLOBS` in `scripts/vault.py`):
  `scripts/tools/chapter*_exam_data.py`, `scripts/tools/*/exercises.py` and
  `scripts/build_*_quiz.py`. They stay on this machine as before, and every
  build seals them encrypted at `dashboard/vault/src/<their path>.enc`.
  `python scripts/vault.py open` on a fresh clone writes them back next to
  the `_teacher/` files. Nothing on CI needs them: CI checks the built pages.
- **History rewritten** with git-filter-repo: every commit lost those
  scripts and every plaintext `lecture*/_teacher/` and `revision/*/_teacher/`
  path (lectures 2-7 had committed answer keys, model answers and the
  Chapter 1-2 and Unit 1 exams before the vault existed). Kept: the vault's
  `.enc` files, the released `answers/` and `chapterN-exam/` pages, and
  the published quiz pages. Then `main` was force-pushed. **Every old clone
  is stale: re-clone, don't pull.** The pre-rewrite repository is kept as a
  mirror in `pgteach/backup-before-purge/` on the teacher's PC (outside the
  repo, never push it).
- **What the rewrite cannot undo:** anyone who cloned or downloaded the repo
  before 2026-12-23 still has the old files, and GitHub can keep serving old
  commits by their SHA from its cache until GitHub Support purges them
  ("remove cached views" request). The old quiz pages' history also has
  answers from before fingerprinting. So treat the Chapter 2 and 3 exams as
  possibly seen. The Chapter 4 exam was never committed in the clear.

The rule stays: **a file that holds an exam question or answer is gitignored,
never committed** -- add new kinds of answer file to both `.gitignore` and
`SOURCE_GLOBS`.

## The dashboard

`/curriculum/dashboard/` lists every lecture and its parts, generated by
`build_dashboard.py` from the lecture folders — re-run it after any lecture
change. It has four tabs (the open one is kept in the address, `#exams`):
**Exams** opens first, with every chapter exam (paper, marking scheme, the
students' switch, and the online exam's marking page, code and student page),
then every lecture's and revision's own exam and the exam-code switch;
**Lectures** and **Revisions** have one row each, newest lecture first;
**Settings** holds the GitHub sign-in and the password. The students' switches
sit on the row they belong to, and lead to Settings when not signed in.

The build first restores any `_teacher/` file missing on this machine from the
vault, and stops if a chapter exam is in neither place: before, a build on a
fresh clone left the exams off the page without a word. With no
`scripts/.dashboard-key` it asks for the dashboard password.

The exam-code switch writes
`localStorage["pgteach.examCode"]`, which the decks read because they share
the origin. It affects the teacher's browser only.

## Attempt integrity

No web page can block screenshots, screen recording, or leaving the tab —
those are operating-system actions, and nothing here claims otherwise. The
quiz instead **records** the shape of each attempt (time taken, times the page
lost focus, seconds away) and sends it as `integrity`, the sheet's **How it
was taken** column. A veil covers the questions while the page is away, and
students are told before starting. In the template and all three lectures.

The harness runs page scripts against a minimal DOM: calls such as
`getAttribute` or `document.addEventListener` must be feature-checked
(`typeof ... === "function"`) or CI fails.

## Why "trying again" appeared on a submission that had landed

A row was in the sheet, complete with its screenshot, while the student's
page still read "the connection is slow — trying again". Nothing was broken:
the page had simply stopped waiting before the server stopped working.

Measured against the live endpoint, using an id already in the sheet so no
row is written and no image uploaded — the cheapest path there is:

```
{"ok":true,"duplicate":true,"tab":"Lecture 2","row":2}   2.0-2.7s
```

A real submission adds a ~340KB base64 screenshot decoded and written to
Drive, and the first one after a deploy also runs the whole sheet reformat
inside `doPost` because `DESIGN_VERSION` changed. The client gave up at 12s
while the server carried on and finished the write.

Two changes. `TRY_LIMIT` is 30s, chosen from that measurement rather than
guessed. And `formatTab_` now styles the rows in use plus a 200-row margin
instead of all 1000 — about 2.6k cells instead of 13k — with each new row
inheriting the formatting of the row above, so the margin never runs out.

The dedupe is what made this safe to leave alone in the meantime: every
retry carried the same id, so the worst case was a student reading a
pessimistic message, never a duplicate row.

## Explanatory text does not belong inside an SVG

Measured at 1280x720: the smallest text inside lecture 2's diagrams rendered
at **8.7px** while ordinary HTML on the same slide was 25px. Two shrinks
stack — the figure is capped at `max-height:34vh`, and auto-fit then scales
the slide to about 0.78 — so a sentence set at 12.5 SVG units ends up
unreadable from the back of a room.

The rule now: **a diagram may carry labels, never the sentence that explains
it.** Sentences live in HTML where `clamp()` keeps them readable; labels left
inside an SVG get a floor of 15 units. On the Moore's Law slide that took the
explanation from 8.7px to 15.5px and the diagram's own numbers to 12.5px.

That is also why `.fig figcaption` is the wrong home for anything load-bearing:
its own `clamp()` tops out at 15px, which auto-fit then shrinks again.

## A slide at the 0.72 floor wants splitting

Improving slides 20 and 21 pushed both to the auto-fit floor, and 21 still
overflowed by 62px. That is the floor doing its job: it is a signal, not a
budget. Slide 21 was split into "So what do we do instead?" (the two answers)
and "Quantum computing" (the definition and the qubit diagram), and the
redundant caption came off slide 20. Lecture 2 is 32 slides now, nothing
overflows, and nothing sits at the floor.

## Slides fit themselves

`fit()` in each deck measures the active slide and scales its content to the
space available, with `FIT_FLOOR = 0.72` as the limit. The script wraps a
slide's children in a `.fitbox` at runtime, so no slide markup changed and
every future lecture gets it from the template. `transform` does not affect
layout, so the box's height is pinned to the scaled height — that is what
stops the slide scrolling, and it is easy to leave out.

Measured, not guessed: seven slides in lecture 2 overflowed by 32–90px at
1280x720; after this they overflow by 0, at scales between 0.761 and 0.898.
Lecture 1 is byte- and pixel-identical, because nothing in it needed scaling.

Shrinking the figures was tried first and rejected on the numbers: at
`max-height:24vh` the slides still overflowed by 27–59px, and one of the seven
has no figure at all. The content volume was the problem.

Two traps found while building it. `.rise` entrance delays use
`:nth-child(n)`, which still works after wrapping because the children keep
their order inside the fitbox. And in the harness, a stubbed `appendChild`
that does not detach the node from its old parent turns
`while (s.firstChild)` into an infinite loop.

A slide that hits the floor is a slide to split. There is no check for that
yet — the overflow sweep was run by hand with headless Chrome.

## Delivery is confirmed, and retries are deduplicated

The old `mode:"no-cors"` made the reply unreadable, so "sent" was a guess.
Apps Script does send `Access-Control-Allow-Origin: *` — tested, on both the
302 and the redirected response — so the reply can be read, and that is what
makes a retry a decision rather than a hope.

Page side: `deliver()` tries at 0s / 5s / 15s, tells the student the truth
between attempts, keeps unsent payloads in `localStorage` (stripped of the
~340KB screenshot), retries them on the next page load, and fires a
`sendBeacon` on `pagehide` if one is still in flight. The beacon and the queue
both drop the image because a beacon is capped near 64KB and the payload is
340KB.

Script side: a `Submission id` column, and `findById_()` refuses to append a
row for an id already present. A duplicate that carries the screenshot when
the stored row has none fills it in instead of being discarded.

Two traps worth remembering. `formatTab_` now has to *grow* a tab, not only
trim it — adding a column would otherwise make `setValues()` write past the
end of an existing sheet and throw. And `isResultsTab_` compares only the
columns that exist, so a tab written before a column was added still counts as
ours; the legacy `Sheet1` still fails it, because its second column is Name
where ours is Lecture.

The test that matters most here is the one that was missing at first: an
endpoint that *answers* with `ok:false`. A dropped connection is obvious, but
a script that ran and failed looks exactly like success unless the reply is
actually read — which is precisely the bug this replaced.

## The quiz English was simplified, and it was wrong

Lecture 2's quiz reads hard — *chronological*, *empirical observation*,
*approximately*, *escapes unintentionally*, *overlays*, *appropriate
description*, *dramatically*, *computations*. I rewrote all of it into easier
English, then checked the Ministry textbook on Drive
(`Programming-ArtificialIntelligence-En-EB-part1_copy.pdf`, Lesson 1-1) and
found every one of those words in it — several inside the book's own Worked
Examples, with the option strings matching the quiz **verbatim**. The quiz
even records `src: "p.9 — Worked Example (1), answer B"` on each question.

So the simplification was reverted. A student who only ever meets "order,
earliest first" is ambushed by "chronological order" in the exam. The quiz's
job is to rehearse the exam's language, not to be comfortable.

What replaced it, in two steps. The first was an `ar:` field glossing the
hard words in Arabic under the explanation, after the student answers. That
was still wrong, and the teacher said so immediately: *"م4 مفروض يترجم قبل ما
يجاوب"* — shouldn't it translate before he answers? He was right. A word the
student cannot read stops them answering at all, so a translation that waits
for the explanation arrives after the mark is already lost. He also pointed
out that a word like `emerging` had no gloss at all.

So the help split in two, by timing:

| field | carries | renders |
| --- | --- | --- |
| `v:` | the hard **words**, as `[["english","العربي"], ...]` | above the options, **before** answering |
| `ar:` | the **reasoning** in Arabic | with the explanation, after answering |

Ten of lecture 2's twenty questions carry a `v:`, and three of lecture 1's
ten — most of them a single term. The first pass glossed far more (19 and 9)
and the teacher cut it back: *"مترجمش كلمات سهلة أو اللي ممكن تتجاب بالsense
لكن الكلمات التقيلة ترجمها"*. He is right, and not only about noise. It took three passes to land, because
"is this word hard" keeps answering yes — `staff`, `vehicle`, `goods and
services` all survived a cut on that question and had to be removed after he
pointed at `staff` on a live question. The test that actually works is
different: **cover the word with your thumb — can you still answer? Then cut
it.** Ask what the rest of the sentence already gives you, not how hard the
word looks on its own — a list
that is mostly easy words pushes the options down a phone screen and teaches
the eye to skip the block, so it costs you the words that mattered. What
survives is formal English carrying no marks (*chronological*,
*Commercialization*, *purchasing*, *appropriate*, *dramatically*, *roughly*,
*onward*, *computations*), false friends (*notes and coins* is not ملاحظات,
*works out* is not يتمرن), and technical phrases the sentence does not
explain (*integrated circuit*, *emerging technology*). What went: everyday
words, Arabic loanwords they already say, and their own syllabus terms in
English — glossing *Input*, *Compiling* or *debug* undoes the lesson.

The reasoning was stripped back out of the five `ar:` fields, because
`v:` renders while the options are still live — leaving "the right order is
computer, then internet" in there would have printed an answer key above the
answers.

`check_lecture.py` enforces the three rules that keep the two apart: every
glossed term must appear in the question or an option; translating the correct
option in full obliges you to translate every option (or the right answer is
the only readable one); and at most six terms, or the block pushes the options
off a phone screen. `test_pages.js` drives a full attempt and asserts the
gloss is on screen *before* the pick, that it clears between questions, and
that `ar:` never leaks into it.

The general rule this settles: **check the source material before deciding
the wording is too hard.** Lecture 1, which is not textbook-derived, was
already at a plain level — but it still got glosses, because plain English is
not the same as English an Arabic-speaking student reads without friction.

## Editing a question after it is fingerprinted

`protect_answers.py --unlock` turns each `k: "..."` back into `a: N` by
finding which option still matches, so questions can be edited and then
re-fingerprinted. It has to run **before** the edit: once an option's text has
changed, nothing matches and the index is unrecoverable. In that case it names
the question and refuses rather than guessing.

This gap was found the hard way. Simplifying lecture 2's English changed the
text of three correct options, and the tool could not re-derive their indices
— they had to be recovered by resolving the fingerprints in the committed
version from git. `--unlock` exists so that is never necessary again.

## Answers are fingerprinted, not hidden

`QUESTIONS` used to carry `a: 1`, so View Source handed a student every
answer — an easier route than the `_teacher/` folder ever was.
`scripts/protect_answers.py` rewrites each `a: N` as `k: "<cyrb53>"`, and
`ansOf(q)` in the page finds which option matches. It still accepts a plain
`a:` so an unconverted lecture keeps working.

Be clear about the ceiling: the fingerprint function ships in the page, so
`QUESTIONS.map(q => q.o[ansOf(q)])` in the console returns everything. This
moves the answers from *readable* to *computable*, which for a foundations
class that has not learned programming is a real barrier and for anyone else
is none. There is no way to hide them properly in a client-side quiz — that
needs server-side grading, which would cost the instant per-question
feedback, and that feedback is the most valuable thing the quiz does.

The dangerous failure mode is an option's text being edited without
re-running the script: nothing matches, `ansOf` returns -1, and every answer
counts as wrong, silently. Both checks fail on it and both run in CI. Tested
by adding a single trailing space to a correct option — invisible to the eye,
caught by both.

## Two tests, and the difference between them

```bash
python scripts/check_lecture.py     # reads the pages
node    scripts/test_pages.js       # runs them
```

Both run in CI on every push (`.github/workflows/check-lectures.yml`).

The second one matters more than it looks. It stubs enough of a browser to
execute each page's real `<script>`, drives a whole quiz attempt, and asserts
what the student sees and what gets submitted — the shuffled options located
by text rather than position, the payload key by key, the result card's
contents, and that the correct answer reaches every slot over 400 renders.
The two worst bugs in this repo's history — a stray `[cite: 3]` inside a
string literal that made the quiz completely dead, and the correct answer
sitting in slot 2 of nine questions — were both invisible to a reader and
obvious to a runner. 330 checks across two lectures at the time of writing.

An earlier version of this harness lived in a scratch directory and was lost
when it was cleaned up. That is why it is in the repo now.

## How this was verified

There is no test framework in the repo; verification was done by extracting
each page's `<script>` and running it against a stubbed DOM under Node. If you
change page logic, do the same rather than trusting a visual check — the
`[cite:]` bug and the always-slot-2 bug were both invisible on screen.

What was asserted: intake rejections (one-word name, short/long phone, missing
date), date autofill, every question rendered with its options intact, section
tags, counters, answer highlighting, locked options after answering, score,
section breakdown rows, review cards, retake reset, and the exact POST payload
key-by-key. The canvas is stubbed so the card code really runs, and every text
run it draws is asserted (header, name, score, each section, the mistakes, the
footer).

The card was also rendered for real, by extracting its code into a standalone
page with fake state and screenshotting it with headless Chrome:

```bash
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless --disable-gpu   --window-size=920,1500 --virtual-time-budget=12000   --screenshot=card.png "file:///path/to/card-test.html"
```

Worth repeating after any change to the drawing code — the stub proves the calls
happen, not that the layout looks right. Plus: the correct answer reaches every slot over 400 renders, every
question is asked exactly once per attempt, and 200 attempts open with all
questions represented.

Quick sanity check without the harness:

```bash
python - <<'PY'
import io, re
for p in ["lecture1/quiz/index.html", "lecture1/slides/index.html"]:
    s = io.open(p, encoding="utf-8").read()
    print(p, "| [cite:", s.count("[cite:"), "| sections", s.count('<section class="slide'))
PY
node --check <(sed -n '/<script>/,/<\/script>/p' lecture1/quiz/index.html | sed '1d;$d')
```

## Gotchas

- Keep files LF. Both `new_lecture.py` and the page writers use `newline="\n"`.
- `templates/` holds its own copy of the shared CSS and quiz engine. A change
  meant for *every* lecture must go into the template **and** the existing
  `lectureN/` files — templates are only read when scaffolding.
- Placeholders are split by escaping context: `__TITLE_HTML__` is
  HTML-escaped, `__TITLE_JS__` is escaped for a JS string. Do not merge them,
  or a title containing `&` or `"` breaks one of the two.
- **Pages builds with Jekyll**, which runs Liquid over every `.md` and
  `.html` file *before* Markdown. Liquid's two delimiters — a doubled
  curly brace, and a curly brace followed by a percent sign — therefore
  break the build even inside backticks or a fenced code block. There is
  no way to show them literally in this file, which is exactly what broke
  commits `a63ed4e` and `2209593`: first by writing the warning, then by
  trying to escape it with a raw block whose closing tag ended the block
  early. Describe them in words instead.
- **A failed Jekyll build skips the deploy entirely**, so the whole site
  keeps serving the previous commit — the slides and quiz included. The
  Pages API reports this as `building`, never as an error, so check the
  workflow instead. Before every push:

  ```bash
  grep -rnE '\{[%{]' --include='*.md' --include='*.html' .   # must print nothing
  ```

  ```bash
  gh run list --repo PGteach/curriculum --limit 1   # must say success
  ```
- Do not add paths starting with `_`; Jekyll ignores them.
- The git identity on the original machine was `eissa2002`, but the repo
  belongs to `PGteach`; pushing needs `gh auth login` as PGteach. Commits here
  are authored as `PGteach <323123806+PGteach@users.noreply.github.com>`.
