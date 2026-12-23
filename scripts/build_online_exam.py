#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the ONLINE Chapter 4 exam.

    python scripts/build_online_exam.py              # keep the exam code
    python scripts/build_online_exam.py --new-code   # make a new code (and salt)

Reads the printed exam's questions, lecture15/_teacher/chapter4-exam.json
(built by scripts/tools/chapter4_exam_data.py; both gitignored), and writes:

    exam/chapter4/index.html                  PUBLIC. The questions, encrypted;
                                              no answers of any kind.
    lecture15/_teacher/chapter4-exam-online.json    the exam code and salt
    lecture15/_teacher/ExamKeys.gs            the answer key, for the teacher to
                                              paste into the Apps Script project
    lecture15/_teacher/chapter4-exam-online.html    the teacher's page: the code,
                                              the setup steps, the limits

The repository is public: raw.githubusercontent.com serves every committed
file, scripts/ included. So nothing committed may hold a question in the
clear or any answer. This builder holds neither -- it reads them from the
gitignored JSON -- and refuses to write a page in which any question or any
correct option appears outside the encrypted blob.

Encryption: AES-GCM-256, key = PBKDF2-HMAC-SHA256(exam code, random salt,
400 000 iterations). The code is 8 characters from an alphabet with no
look-alikes (no I, L, O, 0, 1): 31^8, about 8.5 x 10^11 codes, each costing
400 000 hash rounds to try. The teacher shows it when the exam starts.

Marking: the page sends each multiple-choice answer as the chosen option's
text, keyed q1..q24 (the printed paper's numbers), and the written answers
as typed, q25..q30. scripts/apps-script.gs marks the MCQ against EXAM_KEYS,
which only ExamKeys.gs defines, pasted by the teacher into the script
project. The page is told "saved", never the mark.
"""
import base64, hashlib, html, io, json, re, secrets, sys
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT = Path(__file__).resolve().parent.parent
EXAM_ID = "chapter4"
SRC = ROOT / "lecture15/_teacher/chapter4-exam.json"
STATE = ROOT / "lecture15/_teacher/chapter4-exam-online.json"
KEYS = ROOT / "lecture15/_teacher/ExamKeys.gs"
TEACHER = ROOT / "lecture15/_teacher/chapter4-exam-online.html"
OUT = ROOT / "exam/chapter4/index.html"
TEMPLATE = ROOT / "scripts/online_exam_template.html"
SITE = "https://pgteach.github.io/curriculum"
ACCENT = "#1B6B5A"                      # lecture 15's, which closes Unit 4
ALPHABET = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"
ITER = 400000
MAX_EXITS = 3                           # exits before the exam hands itself in
LETTERS = "ABCD"


def placed(item):
    """Options are stored correct-first; the paper puts the correct one at
    `pos`. The online page uses the paper's order (each student then gets
    their own shuffle), so the stored order says nothing either."""
    o = list(item["o"])
    right = o.pop(0)
    o.insert(LETTERS.index(item["pos"]), right)
    return o


def results_url():
    page = (ROOT / "lecture14/quiz/index.html").read_text(encoding="utf-8")
    m = re.search(r'const RESULTS_URL = "([^"]+)"', page)
    assert m, "RESULTS_URL not found in the lecture 14 quiz"
    return m.group(1)


def state(new):
    if STATE.exists() and not new:
        return json.loads(STATE.read_text(encoding="utf-8"))
    st = {"code": "".join(secrets.choice(ALPHABET) for _ in range(8)),
          "salt": base64.b64encode(secrets.token_bytes(16)).decode()}
    STATE.write_text(json.dumps(st, indent=1) + "\n", encoding="utf-8")
    return st


def main():
    new = "--new-code" in sys.argv[1:]
    exam = json.loads(SRC.read_text(encoding="utf-8"))
    mcq, essay = exam["mcq"], exam["essay"]
    assert len(mcq) == 24 and len(essay) == 6, (len(mcq), len(essay))
    total = len(mcq) + sum(e["marks"] for e in essay)

    # what the page may know: the questions and options, nothing more
    secret = {
        "mcq": [{"id": "q%d" % (i + 1), "q": q["q"], "o": placed(q)} for i, q in enumerate(mcq)],
        "written": [{"id": "q%d" % (len(mcq) + i + 1), "q": e["q"], "marks": e["marks"]} for i, e in enumerate(essay)],
    }
    st = state(new)
    salt = base64.b64decode(st["salt"])
    key = hashlib.pbkdf2_hmac("sha256", st["code"].encode(), salt, ITER, 32)
    iv = secrets.token_bytes(12)
    ct = AESGCM(key).encrypt(iv, json.dumps(secret, ensure_ascii=False).encode("utf-8"), None)
    meta = {"id": EXAM_ID, "title": exam["title"], "minutes": exam["minutes"], "maxExits": MAX_EXITS,
            "iter": ITER, "salt": st["salt"], "iv": base64.b64encode(iv).decode(), "ct": base64.b64encode(ct).decode()}

    page = TEMPLATE.read_text(encoding="utf-8")
    for a, b in [("__META__", json.dumps(meta)), ("__URL__", results_url()), ("__TITLE__", html.escape(exam["title"])),
                 ("__UNIT__", html.escape(exam["unit"])), ("__LESSONS__", html.escape(exam["lessons"])),
                 ("__MINUTES__", str(exam["minutes"])), ("__TOTAL__", str(total)), ("__MAXEXITS__", str(MAX_EXITS)),
                 ("__NMCQ__", str(len(mcq))), ("__NWRITTEN__", str(total - len(mcq))), ("__ACCENT__", ACCENT)]:
        assert a in page, a
        page = page.replace(a, b)
    assert "__" not in re.sub(r"[A-Za-z0-9+/=]{40,}", "", page).replace("__proto__", ""), "placeholder left"
    assert "{{" not in page and "{%" not in page, "Liquid would read this page"

    # the leak check: outside the encrypted blob, no question and no answer
    bare = page.replace(meta["ct"], "")
    for q in mcq:
        assert q["q"] not in bare, "question in the clear: " + q["q"][:50]
        assert q["o"][0] not in bare or len(q["o"][0]) < 4, "correct option in the clear: " + q["o"][0]
    for e in essay:
        assert e["q"] not in bare, "written question in the clear: " + e["q"][:50]
    for k in ("\"pos\"", "\"a\":", "\"k\":", "answer\":", "correct\":"):
        assert k not in bare, "answer-shaped data in the page: " + k
    OUT.parent.mkdir(parents=True, exist_ok=True)
    io.open(OUT, "w", encoding="utf-8", newline="\n").write(page)

    # the answer key, for the Apps Script project only
    keys = {"title": exam["title"],
            "mcq": {"q%d" % (i + 1): q["o"][0] for i, q in enumerate(mcq)},
            "written": [{"id": "q%d" % (len(mcq) + i + 1), "marks": e["marks"], "lesson": e["lesson"]} for i, e in enumerate(essay)]}
    io.open(KEYS, "w", encoding="utf-8", newline="\n").write(
        "/**\n * PGteach -- the answer key for the online %s.\n *\n"
        " * Paste this as a SECOND file, named ExamKeys, in the same Apps Script\n"
        " * project as the results script (File > + > Script). Never commit it,\n"
        " * never put it on a web page: the repository is public. The results\n"
        " * script marks the multiple-choice answers against it and never sends\n"
        " * it, or a mark, back to the page.\n */\n"
        "var EXAM_KEYS = (typeof EXAM_KEYS === \"object\" && EXAM_KEYS) ? EXAM_KEYS : {};\n"
        "EXAM_KEYS[%s] = %s;\n" % (exam["title"], json.dumps(EXAM_ID), json.dumps(keys, ensure_ascii=False, indent=2)))

    teacher_page(exam, st["code"], total)
    print("written %s (%d bytes), the key file and the teacher page; code %s-%s%s"
          % (OUT.relative_to(ROOT).as_posix(), len(page), st["code"][:4], st["code"][4:], " (NEW)" if new else ""))


def teacher_page(exam, code, total):
    url = SITE + "/exam/" + EXAM_ID + "/"
    shown = code[:4] + "-" + code[4:]
    body = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s online -- teacher</title>
<style>
body{font-family:Inter,"Segoe UI",Arial,sans-serif;color:#16233F;max-width:820px;margin:0 auto;padding:28px 18px 60px;line-height:1.55}
h1{font-family:Georgia,serif;font-size:28px;margin-bottom:4px} h2{font-family:Georgia,serif;font-size:21px;margin:26px 0 8px}
.code{font-family:"Courier New",monospace;font-size:54px;font-weight:700;letter-spacing:8px;background:#16233F;color:#fff;
      border-radius:14px;padding:18px 24px;text-align:center;margin:12px 0}
.ar{direction:rtl;text-align:right;color:#5B6472;font-family:"IBM Plex Sans Arabic",Arial,sans-serif}
li{margin:0 0 8px} .note{background:#FBF3E4;border-left:4px solid #C9963B;padding:10px 14px;border-radius:8px}
code{background:#EEF1F4;padding:1px 5px;border-radius:4px}
</style></head><body>
<h1>%(title)s &mdash; online</h1>
<p>%(unit)s &middot; %(lessons)s &middot; %(minutes)s minutes &middot; %(total)s marks (24 MCQ + 24 written)</p>
<p>The exam page: <a href="%(url)s">%(url)s</a></p>
<h2>The exam code &mdash; show it only when the exam starts</h2>
<div class="code">%(shown)s</div>
<p class="ar">كود الامتحان &mdash; اعرضه بس لما الامتحان يبدأ.</p>
<p>Until a student types this code, the page cannot show a single question: they are stored encrypted. To
change the code (say it leaked), run <code>python scripts/build_online_exam.py --new-code</code>, publish the
page, and open this file again for the new one.</p>

<h2>Once, before the exam (about 5 minutes)</h2>
<ol>
<li>Open the results sheet &gt; Extensions &gt; Apps Script.</li>
<li>Replace the main script with the new <code>scripts/apps-script.gs</code> from the repository (it adds the
exam handler; every quiz keeps working as before).</li>
<li>Add a second file: <b>File &gt; + &gt; Script</b>, name it <code>ExamKeys</code>, and paste the whole of
<code>lecture15/_teacher/ExamKeys.gs</code> into it. This is the answer key: it stays inside your script
project and is never put in the repository or on a page.</li>
<li><b>Deploy &gt; Manage deployments &gt; edit (pencil) &gt; Version: New version &gt; Deploy.</b> Saving alone
does not update the live link.</li>
<li>In the editor, choose <code>testExamSubmission</code> and press Run. A tab <b>%(title)s</b> appears with one
TEST row, marked; check it, then delete that row.</li>
</ol>
<p class="ar">مرة واحدة قبل الامتحان: افتح الشيت &gt; Extensions &gt; Apps Script. حط الكود الجديد بتاع
apps-script.gs مكان القديم، وزوّد ملف تاني اسمه ExamKeys والصق فيه ExamKeys.gs. وبعدين Deploy &gt; Manage
deployments &gt; تعديل &gt; New version &gt; Deploy. وشغّل testExamSubmission وامسح صف التجربة.</p>

<h2>On the day</h2>
<ol>
<li>Students open the exam page on their phone or a computer and write their name and class.</li>
<li>When everyone is ready, show the code. The %(minutes)s-minute clock starts for each student when they
press &ldquo;start the exam&rdquo;; it does not stop if they close or reload the page.</li>
<li>Each student gets the questions in their own order, with the options shuffled.</li>
<li>Answers land in the <b>%(title)s</b> tab: the MCQ mark out of 24, which questions were wrong or blank
(q1-q24 are the printed paper's numbers), the six written answers as typed (q25-q30), an empty
<b>Written mark</b> column for you, a <b>Total</b> that fills in when you enter it, and <b>How it was taken</b>.</li>
<li>Mark the written answers with the printed marking scheme, <code>chapter4-exam-key.html</code>.</li>
</ol>

<h2>What the page does against cheating</h2>
<ul>
<li>No questions before the code; no answers in the page at all &mdash; the MCQ are marked inside your script.</li>
<li>Full screen where the device allows it. Leaving the page, switching app or tab, or leaving full screen
hides the exam and is counted, with seconds away. After %(maxexits)s exits the exam hands itself in, and
the row says <b>AUTO-SUBMITTED</b>.</li>
<li>Copy, cut, paste, right-click, text selection outside the answer boxes, dragging, printing and the usual
shortcuts are switched off; paste attempts are counted. The student's name is printed faintly across the
questions, so a photo of the screen says whose it is.</li>
<li>One attempt per device: after handing in, the page refuses to open the exam again. A second
submission under the same name is flagged in the <b>Duplicate?</b> column.</li>
</ul>

<h2>What no web page can stop &mdash; plainly</h2>
<div class="note"><ul>
<li>A second phone, a book, or a person sitting next to the student. Only the room can stop those.</li>
<li>A photo or screenshot of the screen (the watermark only says whose it is). iPhones also have no
full-screen mode for web pages, so on an iPhone only leaving the page is counted.</li>
<li>Another browser or a private window on the same device starts a fresh attempt; the sheet's
Duplicate? column shows it, by name.</li>
<li>A student who knows how can still post a fake row to the results script. Each real row carries the
student's own submission id, times and exit record; check odd rows.</li>
<li>The questions, once a student has the code, are in their browser. The answers never are.</li>
</ul></div>
<p class="ar">اللي مفيش صفحة ويب تقدر تمنعه: موبايل تاني، أو كتاب، أو حد قاعد جنب الطالب — دول بيمنعهم
الفصل نفسه. والتصوير (العلامة المائية بس بتقول ده امتحان مين). والآيفون مفيهوش ملء الشاشة للصفحات، فبيتحسب
الخروج من الصفحة بس. ومتصفح تاني على نفس الجهاز بيبدأ محاولة جديدة، والشيت بيعلّم عليها بالاسم.</p>
</body></html>
""" % {"title": html.escape(exam["title"]), "unit": html.escape(exam["unit"]), "lessons": html.escape(exam["lessons"]),
       "minutes": exam["minutes"], "total": total, "url": url, "shown": shown, "maxexits": MAX_EXITS}
    io.open(TEACHER, "w", encoding="utf-8", newline="\n").write(body)


if __name__ == "__main__":
    main()
