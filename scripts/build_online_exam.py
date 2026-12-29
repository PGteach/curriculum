#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build a chapter's ONLINE exam.

    python scripts/build_online_exam.py               # Chapter 4; keep the exam code and the key pair
    python scripts/build_online_exam.py 5             # Chapter 5, once it is in EXAMS (release_answers.py)
    python scripts/build_online_exam.py --new-code    # a new exam code (and salt)
    python scripts/build_online_exam.py --new-keys    # a new key pair: NEVER after students have sat it,
                                                      # or their answers can no longer be opened

Reads the printed exam's questions, lecture15/_teacher/chapter4-exam.json
(built by scripts/tools/chapter4_exam_data.py; both gitignored), every time,
and writes:

    exam/chapter4/index.html                     PUBLIC. The questions, encrypted;
                                                 the teacher's PUBLIC key; no answers.
    lecture15/_teacher/chapter4-exam-online.json     the exam code and its salt
    lecture15/_teacher/chapter4-exam-private.json    the key pair (the private key!)
    lecture15/_teacher/chapter4-exam-marker.html     the teacher's marking page: the
                                                 private key and the answer key
    lecture15/_teacher/chapter4-exam-online.html     the teacher's page: code, steps, limits
    lecture15/_teacher/ExamKeys.gs               the answer key for the sheet mode (off)

The repository is public: raw.githubusercontent.com serves every committed
file, scripts/ included. So nothing committed may hold a question in the
clear, any answer, the code or the private key. This builder and its two
templates hold none of them; it refuses to write a page in which any question,
any correct option or the private key appears outside the encrypted blob.

The questions: AES-GCM-256, key = PBKDF2-HMAC-SHA256(exam code, random salt,
400 000 rounds). The code is 8 characters with no look-alikes (no I, L, O, 0,
1); the teacher shows it when the exam starts.

The results (RESULTS_MODE = "auto", the default): at hand-in the page seals
the student's record for the teacher only -- a fresh AES-GCM key encrypts it,
the teacher's RSA-OAEP-2048 (SHA-256) public key wraps that key -- and stores
it by itself in the teacher's Google Sheet, through the same script the
quizzes use. The student sends nothing. If the connection fails it retries,
then offers the sealed text as a .pgexam file, and retries whenever the page
is opened again. The marking page loads every hand-in from the sheet, opens
it with the private key, marks the multiple choice, and saves the written
marks back to the sheet. Reading needs sheet_token(), made from the vault
key; the script holds only its hash.

RESULTS_MODE = "file" posts nothing: the file is all there is.

RESULTS_MODE = "sheet" switches the page back to posting to the Apps Script
(scripts/apps-script.gs marks the MCQ against ExamKeys.gs, which the teacher
pastes into the script project). Kept for later; off.
"""
import base64, hashlib, hmac, html, io, json, re, secrets, sys
from pathlib import Path
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT = Path(__file__).resolve().parent.parent
EXAM_ID = "chapter4"
FILE_PREFIX = "Chapter4-Exam"
RESULTS_MODE = "auto"                   # "auto" (sealed, into the sheet), "file", or "sheet" (marked by the script)
T = ROOT / "lecture15/_teacher"
SRC = T / "chapter4-exam.json"
STATE = T / "chapter4-exam-online.json"
PRIVATE = T / "chapter4-exam-private.json"
MARKER = T / "chapter4-exam-marker.html"
TEACHER = T / "chapter4-exam-online.html"
KEYS = T / "ExamKeys.gs"
OUT = ROOT / "exam/chapter4/index.html"
TEMPLATE = ROOT / "scripts/online_exam_template.html"
MARKER_TEMPLATE = ROOT / "scripts/online_exam_marker_template.html"
SITE = "https://pgteach.github.io/curriculum"
ACCENT = "#1B6B5A"                      # lecture 15's, which closes Unit 4
ALPHABET = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"
ITER = 400000
MAX_EXITS = 3                           # exits before the exam hands itself in
LETTERS = "ABCD"
ORDINAL_AR = ["", "الأول", "الثاني", "الثالث", "الرابع", "الخامس", "السادس", "السابع", "الثامن", "التاسع", "العاشر"]
CHAPTER = 4
sys.path.insert(0, str(Path(__file__).resolve().parent))
import vault  # noqa: E402
from release_answers import EXAMS  # noqa: E402


def choose(ch):
    """point every path at chapter `ch`'s exam"""
    global CHAPTER, EXAM_ID, FILE_PREFIX, T, SRC, STATE, PRIVATE, MARKER, TEACHER, OUT, ACCENT
    if ch not in EXAMS:
        raise SystemExit("chapter %d is not in EXAMS (scripts/release_answers.py)" % ch)
    CHAPTER, EXAM_ID, FILE_PREFIX = ch, "chapter%d" % ch, "Chapter%d-Exam" % ch
    T = (ROOT / EXAMS[ch][0]).parent
    SRC, STATE, PRIVATE = (T / (EXAM_ID + "-exam%s.json" % x) for x in ("", "-online", "-private"))
    MARKER, TEACHER = (T / (EXAM_ID + "-exam-%s.html" % x) for x in ("marker", "online"))
    OUT = ROOT / "exam" / EXAM_ID / "index.html"
    deck = (T.parent / "slides/index.html").read_text(encoding="utf-8")
    ACCENT = re.search(r'const\s+LECTURE_ACCENT\s*=\s*"([^"]+)"', deck).group(1)


def sheet_token():
    """what the marking page shows the Apps Script to read the answers; the
    script knows only the hash. Made from the vault key, so it is the same on
    every machine and for every exam, and is stored nowhere in the clear."""
    token = hmac.new(vault.key(), b"pgteach exam answers", hashlib.sha256).hexdigest()
    gs = (ROOT / "scripts/apps-script.gs").read_text(encoding="utf-8")
    assert hashlib.sha256(token.encode()).hexdigest() in gs, "EXAM_TOKEN_SHA256 in apps-script.gs is not this vault's"
    return token


def placed(item):
    """Options are stored correct-first; the paper puts the correct one at
    `pos`. The page uses the paper's order (each student then gets their own
    shuffle), so the stored order says nothing either."""
    o = list(item["o"])
    right = o.pop(0)
    o.insert(LETTERS.index(item["pos"]), right)
    return o


def results_url():
    page = (ROOT / "lecture14/quiz/index.html").read_text(encoding="utf-8")
    m = re.search(r'const RESULTS_URL = "([^"]+)"', page)
    assert m, "RESULTS_URL not found in the lecture 14 quiz"
    return m.group(1)


def code_state(new):
    if STATE.exists() and not new:
        return json.loads(STATE.read_text(encoding="utf-8"))
    st = {"code": "".join(secrets.choice(ALPHABET) for _ in range(8)),
          "salt": base64.b64encode(secrets.token_bytes(16)).decode()}
    STATE.write_text(json.dumps(st, indent=1) + "\n", encoding="utf-8")
    return st


def key_pair(new):
    if PRIVATE.exists() and not new:
        return json.loads(PRIVATE.read_text(encoding="utf-8"))
    k = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    kp = {"alg": "RSA-OAEP-2048/SHA-256",
          "pkcs8": base64.b64encode(k.private_bytes(serialization.Encoding.DER, serialization.PrivateFormat.PKCS8,
                                                    serialization.NoEncryption())).decode(),
          "spki": base64.b64encode(k.public_key().public_bytes(serialization.Encoding.DER,
                                                               serialization.PublicFormat.SubjectPublicKeyInfo)).decode()}
    PRIVATE.write_text(json.dumps(kp, indent=1) + "\n", encoding="utf-8")
    return kp


def fill(text, pairs):
    for a, b in pairs:
        assert a in text, a
        text = text.replace(a, b)
    return text


def main():
    args = sys.argv[1:]
    choose(next((int(a) for a in args if a.isdigit()), CHAPTER))
    exam = json.loads(SRC.read_text(encoding="utf-8"))
    mcq, essay = exam["mcq"], exam["essay"]
    assert len(mcq) == 24 and len(essay) == 6, (len(mcq), len(essay))
    total = len(mcq) + sum(e["marks"] for e in essay)
    st, kp = code_state("--new-code" in args), key_pair("--new-keys" in args)

    # what the page may know: the questions and options, nothing more
    secret = {
        "mcq": [{"id": "q%d" % (i + 1), "q": q["q"], "o": placed(q)} for i, q in enumerate(mcq)],
        "written": [{"id": "q%d" % (len(mcq) + i + 1), "q": e["q"], "marks": e["marks"]} for i, e in enumerate(essay)],
    }
    salt = base64.b64decode(st["salt"])
    key = hashlib.pbkdf2_hmac("sha256", st["code"].encode(), salt, ITER, 32)
    iv = secrets.token_bytes(12)
    ct = AESGCM(key).encrypt(iv, json.dumps(secret, ensure_ascii=False).encode("utf-8"), None)
    meta = {"id": EXAM_ID, "title": exam["title"], "minutes": exam["minutes"], "maxExits": MAX_EXITS,
            "mode": RESULTS_MODE, "filePrefix": FILE_PREFIX, "pub": kp["spki"],
            "iter": ITER, "salt": st["salt"], "iv": base64.b64encode(iv).decode(), "ct": base64.b64encode(ct).decode()}

    page = fill(TEMPLATE.read_text(encoding="utf-8"), [
        ("__META__", json.dumps(meta)), ("__URL__", results_url()), ("__TITLE__", html.escape(exam["title"])),
        ("__UNIT__", html.escape(exam["unit"])), ("__LESSONS__", html.escape(exam["lessons"])),
        ("__MINUTES__", str(exam["minutes"])), ("__TOTAL__", str(total)), ("__MAXEXITS__", str(MAX_EXITS)),
        ("__NMCQ__", str(len(mcq))), ("__NWRITTEN__", str(total - len(mcq))), ("__ACCENT__", ACCENT)])
    assert "{{" not in page and "{%" not in page, "Liquid would read this page"

    # the leak check: outside the encrypted blob, no question, no answer, no code, no private key
    bare = page.replace(meta["ct"], "")
    for q in mcq:
        assert q["q"] not in bare, "question in the clear: " + q["q"][:50]
        assert q["o"][0] not in bare or len(q["o"][0]) < 4, "correct option in the clear: " + q["o"][0]
    for e in essay:
        assert e["q"] not in bare, "written question in the clear: " + e["q"][:50]
    for k in ("\"pos\"", "\"a\":", "\"k\":", "answer\":", "correct\":"):
        assert k not in bare, "answer-shaped data in the page: " + k
    assert kp["pkcs8"][:60] not in page and kp["pkcs8"][-60:] not in page, "the private key is in the page"
    assert st["code"] not in page, "the exam code is in the page"
    assert sheet_token() not in page, "the sheet token is in the page"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    io.open(OUT, "w", encoding="utf-8", newline="\n").write(page)

    # the marking page: the private key and the answer key -- gitignored only
    data = {"id": EXAM_ID, "title": exam["title"], "minutes": exam["minutes"], "maxExits": MAX_EXITS,
            "filePrefix": FILE_PREFIX, "priv": kp["pkcs8"], "sync": {"url": results_url(), "token": sheet_token()},
            "mcq": [{"id": "q%d" % (i + 1), "q": q["q"], "a": q["o"][0]} for i, q in enumerate(mcq)],
            "written": [{"id": "q%d" % (len(mcq) + i + 1), "q": e["q"], "marks": e["marks"], "lesson": e["lesson"],
                         "points": e["points"]} for i, e in enumerate(essay)]}
    marker = fill(MARKER_TEMPLATE.read_text(encoding="utf-8"), [
        ("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/")),
        ("__TITLE__", html.escape(exam["title"])), ("__TITLE_AR__", "امتحان الفصل " + ORDINAL_AR[CHAPTER]),
        ("__UNIT__", html.escape(exam["unit"])), ("__LESSONS__", html.escape(exam["lessons"])),
        ("__TOTAL__", str(total)), ("__ACCENT__", ACCENT)])
    io.open(MARKER, "w", encoding="utf-8", newline="\n").write(marker)

    # the sheet mode's key (off by default), for the Apps Script project only
    keys = {"title": exam["title"],
            "mcq": {"q%d" % (i + 1): q["o"][0] for i, q in enumerate(mcq)},
            "written": [{"id": "q%d" % (len(mcq) + i + 1), "marks": e["marks"], "lesson": e["lesson"]} for i, e in enumerate(essay)]}
    io.open(KEYS, "w", encoding="utf-8", newline="\n").write(
        "/**\n * PGteach -- the answer key for the online %s, for the SHEET mode only\n"
        " * (RESULTS_MODE = \"sheet\" in scripts/build_online_exam.py; the default,\n"
        " * \"auto\", does not need this).\n *\n"
        " * Paste this as a SECOND file, named ExamKeys, in the same Apps Script\n"
        " * project as the results script. Never commit it, never put it on a web\n"
        " * page: the repository is public.\n */\n"
        "var EXAM_KEYS = (typeof EXAM_KEYS === \"object\" && EXAM_KEYS) ? EXAM_KEYS : {};\n"
        "EXAM_KEYS[%s] = %s;\n" % (exam["title"], json.dumps(EXAM_ID), json.dumps(keys, ensure_ascii=False, indent=2)))

    teacher_page(exam, st["code"], total)
    print("written %s (%d bytes, %s mode), the marker, the teacher page and the keys; code %s-%s%s%s"
          % (OUT.relative_to(ROOT).as_posix(), len(page), RESULTS_MODE, st["code"][:4], st["code"][4:],
             " (NEW CODE)" if "--new-code" in args else "", " (NEW KEYS)" if "--new-keys" in args else ""))


def teacher_page(exam, code, total):
    url = SITE + "/exam/" + EXAM_ID + "/"
    v = {"title": html.escape(exam["title"]), "unit": html.escape(exam["unit"]), "lessons": html.escape(exam["lessons"]),
         "minutes": exam["minutes"], "total": total, "url": url, "shown": code[:4] + "-" + code[4:],
         "maxexits": MAX_EXITS, "prefix": FILE_PREFIX}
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
<p>%(unit)s &middot; %(lessons)s &middot; %(minutes)s minutes &middot; %(total)s marks (24 multiple choice + 24 written)</p>
<p>The exam page for students: <a href="%(url)s">%(url)s</a></p>
<p>Each student's answers are stored in your Google Sheet by themselves the moment they finish, encrypted so that
only your marking page can open them. The students send nothing.</p>

<h2>One time only: connect the marking page to your sheet</h2>
<p>Answers are stored even before this. It lets the marking page load them and save your marks, for this exam and
every later one. If the marking page already says &ldquo;Up to date&rdquo; or &ldquo;Connected&rdquo;, it is done.</p>
<ol>
<li>Open the results sheet, then <b>Extensions &rarr; Apps Script</b>.</li>
<li>Open <a href="https://raw.githubusercontent.com/PGteach/curriculum/main/scripts/apps-script.gs">the script</a>, copy all of it, and paste it over everything in the main code file. Save.</li>
<li><b>Deploy &rarr; Manage deployments &rarr; Edit</b> (the pencil) <b>&rarr; Version: New version &rarr; Deploy</b>.
Do not make a new deployment: the address would change.</li>
</ol>
<p class="ar">مرة واحدة بس: افتح الشيت، Extensions ثم Apps Script، الصق السكريبت الجديد مكان القديم واحفظ، وبعدين Deploy ثم Manage deployments ثم القلم ثم New version ثم Deploy. متعملش deployment جديد عشان العنوان ميتغيرش.</p>

<h2>The exam code &mdash; show it only when the exam starts</h2>
<div class="code">%(shown)s</div>
<p class="ar">كود الامتحان &mdash; اعرضه بس لما الامتحان يبدأ.</p>
<p>Until a student types this code, the page cannot show a single question: they are stored encrypted.
If the code leaks before the exam, run <code>python scripts/build_online_exam.py --new-code</code>, publish the
page again, and open this file again for the new code.</p>

<h2>On the day</h2>
<ol>
<li>Students open the exam page on a phone or a computer and write their name and class.</li>
<li>When everyone is ready, show the code. The %(minutes)s-minute clock starts for each student when they press
&ldquo;start the exam&rdquo;, and it does not stop if they close or reload the page.</li>
<li>Each student gets the questions in their own order, with the options shuffled.</li>
<li><b>At the end the answers store themselves.</b> The student's screen says &ldquo;Sent. Your teacher has your
answers&rdquo; with a short <b>receipt</b>. Ask them to stay on the page until they see it.</li>
<li>If the connection fails, the page keeps trying, saves the answers on the device, and gives the student a file.
Opening the exam page again on that device sends them.</li>
</ol>
<p class="ar">يوم الامتحان: الطلاب يفتحوا صفحة الامتحان ويكتبوا الاسم والفصل. لما الكل يجهز، اعرض الكود. في الآخر الإجابات
بتتخزن عندك لوحدها، والطالب بيشوف Sent ورقم إيصال. <b>خليهم يستنوا لحد ما الكلمة دي تظهر.</b></p>

<h2>Marking</h2>
<ol>
<li>On the dashboard, press <b>Students' answers</b>. Everyone who has handed in is there, with the multiple choice
already marked and each written answer beside a mark box. The marking scheme is on the same page.</li>
<li>Type the written marks. They are saved to your sheet, so they are there on any device.</li>
<li><b>Export to Excel</b> (a real .xlsx, with the Arabic intact) or <b>Print</b>.</li>
</ol>
<p>The marker flags a second file from the same name or with the same submission id, lists files it cannot open,
and shows how each exam was taken: exits, seconds away, reloads, paste attempts, time used, and whether it
handed itself in.</p>

<h2>What the page does against cheating</h2>
<ul>
<li>No questions before the code. No answers in the page at all: the multiple choice is marked only on your computer.</li>
<li>Full screen where the device allows it. Leaving the page, switching app or tab, or leaving full screen hides
the exam and is counted, with seconds away. After %(maxexits)s exits the exam hands itself in, and the marker says
<b>AUTO hand-in</b>.</li>
<li>Copy, cut, paste, right-click, text selection outside the answer boxes, dragging, printing and the usual
shortcuts are switched off; paste attempts are counted. The student's name is printed faintly across the questions.</li>
<li>One attempt per device. The answer files are encrypted for you alone: a student cannot read another student's
file, and an edited file fails to open in the marker.</li>
</ul>

<h2>What no web page can stop &mdash; plainly</h2>
<div class="note"><ul>
<li>A student who closes the page before &ldquo;Sent&rdquo; with no connection: their answers wait on their device until
they open the exam page there again.</li>
<li>A second phone, a book, or a person beside the student. Only the room can stop those.</li>
<li>A photo of the screen (the watermark only says whose screen it is). iPhones have no full-screen mode for web
pages, so on an iPhone only leaving the page is counted.</li>
<li>Another browser or a private window on the same device starts a fresh attempt; the marker flags two files with
the same name.</li>
<li>The page that seals the files is public, so a student who knows how could make a file of their own &mdash; with
a better-looking exit record, say. They still cannot know the answers, and every file shows its receipt: ask a
student to read theirs from their screen if a file looks odd.</li>
<li>Once a student has the code, the questions are in their browser. The answers never are.</li>
<li>Do not run <code>--new-keys</code> after the exam has been sat: the files sealed before it could no longer be opened.</li>
</ul></div>
<p class="ar">اللي مفيش صفحة ويب تقدر تمنعه: طالب قفل الصفحة والنت مقطوع: إجاباته بتستنى على جهازه لحد ما يفتح الصفحة تاني.
موبايل تاني، أو كتاب، أو حد جنب الطالب — دول بيمنعهم الفصل نفسه. والتصوير (العلامة المائية بس بتقول ده امتحان مين).
والآيفون مفيهوش ملء الشاشة للصفحات. ومتصفح تاني على نفس الجهاز بيبدأ محاولة جديدة، وصفحة التصحيح بتعلّم على
الاسم المكرر. والملف المتعدّل مش بيتفتح.</p>

</body></html>
""" % v
    io.open(TEACHER, "w", encoding="utf-8", newline="\n").write(body)


if __name__ == "__main__":
    main()
