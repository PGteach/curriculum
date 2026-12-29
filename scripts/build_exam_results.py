#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""The students' answers to an online exam, marked, on this computer.

    python scripts/build_exam_results.py            # Chapter 4
    python scripts/build_exam_results.py 5 --push   # and send marks.json to the sheet
    python scripts/build_dashboard.py               # shows its button (on this computer only)

Brings the hand-ins in from the teacher's Google Sheet, where the exam page
stores them, into the gitignored "data sources/chapterN answers/":
    *.pgexam     the sealed answers, as the students handed them in
    marks.json   the written marks: {submission id: {"q25": [mark, "why"], ...}}
    paper.json   answers the teacher accepted on paper afterwards: {id: {"q30": "text"}};
                 shown only where the exam itself was left blank, and labelled
and writes lecture*/_teacher/chapterN-results.html (gitignored, and so is its
vault copy). --push sends the marks to the sheet, where the marking page shows
them, for every student with no marks there yet, and stores there any answers
file of this folder that the sheet does not have.
The page edits marks and notes, and exports to Excel or PDF. The edits are
saved in marks.json when the page is open from scripts/serve_dashboard.py.
This script must never hold a name, an answer or a mark.
"""
import base64, hashlib, json, sys, urllib.error, urllib.parse, urllib.request
from datetime import datetime
from html import escape as esc
from pathlib import Path
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from release_answers import EXAMS  # noqa: E402
import build_online_exam as online  # noqa: E402

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter,"Segoe UI",system-ui,sans-serif;background:#FBFAF7;color:#16233F;line-height:1.55;padding:28px 18px 60px}
main{max-width:860px;margin:0 auto}
h1{font-size:26px;font-weight:600}
h2{font-size:18px;font-weight:600;margin:28px 0 8px}
.soft{color:#5B6678;font-size:14px}
table{border-collapse:collapse;width:100%;margin:18px 0 26px;background:#fff;border:1px solid #DFE3E8;font-size:15px;font-variant-numeric:tabular-nums}
th,td{text-align:left;padding:10px 14px;border-bottom:1px solid #DFE3E8}
th{font-size:13.5px;color:#5B6678;font-weight:600}
details{background:#fff;border:1px solid #DFE3E8;border-radius:12px;margin-bottom:14px;padding:0 18px}
summary{cursor:pointer;font-size:17px;font-weight:600;padding:15px 0}
summary span{font-weight:500;color:#5B6678;margin-inline-start:10px}
summary:focus-visible{outline:3px solid #31405F;outline-offset:2px}
.body{padding-bottom:20px}
.q{border-top:1px solid #DFE3E8;padding:12px 0}
.q p{max-width:74ch}
.q b{font-weight:600}
.head{display:flex;justify-content:space-between;gap:14px}
.mk{white-space:nowrap;font-weight:600}
.ok{color:#2F7D5B}.no{color:#9C3B2E}
.ans{white-space:pre-wrap;overflow-wrap:anywhere;background:#F1F3F7;border-radius:8px;padding:10px 14px;margin:8px 0}
.why{font-family:"IBM Plex Sans Arabic","Segoe UI",sans-serif;color:#31405F;font-size:14.5px;margin-inline:auto 0}
.bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:18px 0 0}
button{font:inherit;font-size:14.5px;font-weight:600;min-height:40px;padding:8px 14px;border:1px solid #C9D0DA;border-radius:8px;background:#fff;color:#16233F;cursor:pointer}
button:hover{background:#F1F3F7;border-color:#31405F}
button:focus-visible,input:focus-visible,textarea:focus-visible{outline:3px solid #31405F;outline-offset:2px}
button.main{background:#16233F;border-color:#16233F;color:#fff}
#say{font-size:14px;color:#31405F}#say.bad{color:#9C3B2E}
.ed{display:none}
body.edit .ed{display:block}body.edit .view{display:none}
.mk .ed input{color-scheme:light;font:inherit;width:5em;padding:6px 8px;border:1px solid #8892A3;border-radius:6px;background:#fff;color:#16233F}
textarea.ed{color-scheme:light;font:14.5px/1.6 "IBM Plex Sans Arabic","Segoe UI",sans-serif;width:100%;min-height:62px;padding:8px 12px;border:1px solid #8892A3;border-radius:8px;background:#fff;color:#16233F}
@media print{.noprint{display:none!important}body.one .all,body.one details:not(.pick){display:none}body{background:#fff;padding:0}.q{break-inside:avoid}details{border:0;padding:0}}
"""

JS = r"""
(function(){
"use strict";
var D = __DATA__, U = location.origin + "/marks/chapter" + D.ch;
function $(id){ return document.getElementById(id); }
function all(q, el){ return Array.prototype.slice.call((el || document).querySelectorAll(q)); }
function say(t, bad){ $("say").textContent = t; $("say").classList.toggle("bad", !!bad); }
function save(blob, name){
  var a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = name;
  document.body.appendChild(a); a.click(); setTimeout(function(){ URL.revokeObjectURL(a.href); a.remove(); }, 2000);
}
__LIB__
var cells = all(".mk[data-q]").map(function(m){ return { el: m, id: m.dataset.id, q: m.dataset.q, max: +m.dataset.max,
  input: m.querySelector("input"), n: m.querySelector(".n"), note: m.closest(".q").querySelector("textarea"), why: m.closest(".q").querySelector(".why") }; });
function show(c){ c.n.textContent = c.input.value === "" ? "\u2013" : String(+c.input.value); c.why.textContent = c.note.value; }
function sums(){
  D.students.forEach(function(s){
    var mine = cells.filter(function(c){ return c.id === s.id; }), done = mine.filter(function(c){ return c.input.value !== ""; });
    s.w = done.reduce(function(a, c){ return a + +c.input.value; }, 0); s.full = done.length === mine.length;
    var t = s.full ? (s.mcq + s.w) + " / " + (D.nMcq + D.max) : "not finished";
    var row = document.querySelector('[data-row="' + s.id + '"]');
    row.querySelector(".w").textContent = s.full ? s.w + " / " + D.max : done.length + " of " + mine.length + " marked";
    row.querySelector(".t").textContent = t; document.querySelector('[data-card="' + s.id + '"] .t').textContent = t;
  });
}
var waiting = 0;
function keep(c){
  var v = c.input.value === "" ? null : +c.input.value;
  if((v === null && c.input.validity.badInput) || (v !== null && (v < 0 || v > c.max))){ say("The mark for " + c.q.toUpperCase() + " must be 0 to " + c.max + ".", true); return; }
  show(c); sums(); waiting++; say("Saving\u2026");
  fetch(U, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ id: c.id, q: c.q, mark: v, note: c.note.value }) })
    .then(function(r){ return r.json().then(function(j){ if(!r.ok) throw new Error(j.error); }); })
    .then(function(){ waiting--; if(!waiting) say("Saved."); }, function(e){ waiting--;
      say("Not saved: " + e.message + ". Start scripts/serve_dashboard.py and open the page again. Your change is still here, and Export has it.", true); });
}
cells.forEach(function(c){
  [c.input, c.note].forEach(function(f){ f.addEventListener("change", function(){ keep(c); }); });
});
$("bEdit").addEventListener("click", function(){
  var on = document.body.classList.toggle("edit");
  this.textContent = on ? "Done editing" : "Edit marks and notes";
  if(on){ all("details").forEach(function(d){ d.open = true; }); say("Change a mark or a note. It saves by itself."); }
});
$("bXlsx").addEventListener("click", function(){
  var R = [["Name", "Class", "MCQ (" + D.nMcq + ")", "Written (" + D.max + ")", "Total (" + (D.nMcq + D.max) + ")"]];
  D.qs.forEach(function(q){ R[0].push(q.toUpperCase() + " mark", q.toUpperCase() + " note", q.toUpperCase() + " answer"); });
  R[0].push("How it was taken");
  D.students.forEach(function(s){
    var r = [s.name, s.cls, s.mcq, s.full ? s.w : "", s.full ? s.mcq + s.w : ""];
    D.qs.forEach(function(q, i){
      var c = cells.filter(function(x){ return x.id === s.id && x.q === q; })[0];
      r.push(c.input.value === "" ? "" : +c.input.value, c.note.value, s.answers[i]);
    });
    r.push(s.how); R.push(r);
  });
  xlsx(R, "Chapter" + D.ch + "-Exam - results.xlsx");
});
all("[data-pdf]").forEach(function(b){ b.addEventListener("click", function(){
  var d = b.closest("details"), was = document.body.classList.contains("edit");
  document.body.classList.remove("edit"); document.body.classList.add("one"); d.classList.add("pick");
  window.print();
  document.body.classList.remove("one"); d.classList.remove("pick"); document.body.classList.toggle("edit", was);
}); });
/* the marks as they are now: the page itself may have been built before the last edit */
fetch(U, { cache: "no-store" }).then(function(r){ if(!r.ok) throw 0; return r.json(); }).then(function(m){
  cells.forEach(function(c){
    var x = (m[c.id] || {})[c.q]; c.input.value = x ? x[0] : ""; c.note.value = x ? x[1] : ""; show(c);
  });
  sums();
}).catch(function(){ sums(); say("Opened without scripts/serve_dashboard.py: changes will not be saved.", true); });
})();
"""


def num(x):
    return "%g" % x


def open_file(path, key):
    text = path.read_bytes().decode("utf-8")
    o = json.loads(text)
    b = base64.b64decode
    aes = key.decrypt(b(o["k"]), padding.OAEP(padding.MGF1(hashes.SHA256()), hashes.SHA256(), None))
    rec = json.loads(AESGCM(aes).decrypt(b(o["iv"]), b(o["ct"]), None))
    rec["text"] = text
    rec["receipt"] = hashlib.sha256(text.encode("utf-8")).hexdigest()[:8].upper()
    return rec


def ask(query=None, body=None):
    """GET (reads only) or POST the results script; its JSON, or None if it is the older script"""
    url = online.results_url() + ("?" + urllib.parse.urlencode(query) if query else "")
    data = json.dumps(body, ensure_ascii=False).encode("utf-8") if body else None
    with urllib.request.urlopen(urllib.request.Request(url, data, {"Content-Type": "text/plain;charset=utf-8"}), timeout=45) as r:
        text = r.read().decode("utf-8")
    try:
        return json.loads(text)
    except ValueError:
        return None


def from_sheet(title, box, prefix):
    """save the hand-ins this folder does not have; the sheet's rows, or None if it cannot be read"""
    try:
        got = ask({"exam": title, "token": online.sheet_token()})
    except (urllib.error.URLError, TimeoutError) as e:
        print("the sheet could not be reached (%s): using the files here" % e)
        return None
    if not got:
        print("the sheet still runs the older script: using the files here")
        return None
    if not got.get("ok"):
        raise SystemExit("the sheet refused: %s" % got.get("error"))
    box.mkdir(parents=True, exist_ok=True)
    have = {f.read_bytes() for f in box.glob("*.pgexam")}
    new = [r["sealed"] for r in got["rows"] if r["sealed"].encode("utf-8") not in have]
    for text in new:
        receipt = hashlib.sha256(text.encode("utf-8")).hexdigest()[:8].upper()
        (box / ("%s - %s.pgexam" % (prefix, receipt))).write_bytes(text.encode("utf-8"))
    print("%d hand-in(s) in the sheet, %d new here" % (len(got["rows"]), len(new)))
    return got["rows"]


def push(rows, recs, marks, exam):
    stored = {r["id"]: r for r in rows}
    total = len(exam["mcq"]) + sum(e["marks"] for e in exam["essay"])
    for r in recs:
        if r["id"] not in stored:
            ask(body={"kind": "sealed", "lecture": exam["title"], "id": r["id"], "name": r["name"], "class": r["class"],
                      "date": r["text"], "score": "", "total": "", "integrity": r["integrity"]})
            print("stored a hand-in in the sheet: receipt %s" % r["receipt"])
        mine = marks.get(r["id"])
        if mine and not stored.get(r["id"], {}).get("marks"):
            got = sum(str(r["mcq"].get("q%d" % i) or "").strip() == q["o"][0] for i, q in enumerate(exam["mcq"], 1))
            done = len(mine) == len(exam["essay"])
            reply = ask(body={"kind": "exam-marks", "exam": exam["title"], "token": online.sheet_token(), "id": r["id"], "marks": mine,
                              "score": got + sum(m[0] for m in mine.values()) if done else "", "total": total})
            if not (reply and reply.get("ok")):
                raise SystemExit("marks not saved: %s" % reply)
            print("marks sent: receipt %s" % r["receipt"])


def main(ch=4, send=False):
    teacher = (ROOT / EXAMS[ch][0]).parent
    box = ROOT / "data sources" / ("chapter%d answers" % ch)
    load = lambda name: json.loads((teacher / ("chapter%d-exam%s.json" % (ch, name))).read_text(encoding="utf-8"))
    exam = load("")
    key = serialization.load_der_private_key(base64.b64decode(load("-private")["pkcs8"]), None)
    marks_file = box / "marks.json"
    marks = json.loads(marks_file.read_text(encoding="utf-8")) if marks_file.is_file() else {}
    paper_file = box / "paper.json"
    paper = json.loads(paper_file.read_text(encoding="utf-8")) if paper_file.is_file() else {}
    n_mcq = len(exam["mcq"])
    w_max = sum(e["marks"] for e in exam["essay"])

    rows_there = from_sheet(exam["title"], box, "Chapter%d-Exam" % ch)
    recs, seen = [], set()
    for f in sorted(box.glob("*.pgexam")):
        try:
            r = open_file(f, key)
        except Exception as e:
            raise SystemExit("cannot open %s: %s" % (f.name, type(e).__name__))
        if r["receipt"] not in seen:
            seen.add(r["receipt"])
            for q, text in paper.get(r["id"], {}).items():
                assert not str(r["written"].get(q) or "").strip(), "%s was answered in the exam" % q
                r["written"][q] = "[On paper, after the exam]\n" + text
            recs.append(r)
    if not recs:
        raise SystemExit("no .pgexam files in %s" % box)
    ids = [r["id"] for r in recs]
    if len(ids) != len(set(ids)):
        raise SystemExit("two different files carry the same submission id: check them on the marking page")

    if send:
        if rows_there is None:
            raise SystemExit("nothing sent: the sheet is not connected")
        push(rows_there, recs, marks, exam)

    rows, cards, sheet = [], [], []
    for r in sorted(recs, key=lambda r: r["name"].lower()):
        mine, got, items = marks.get(r["id"], {}), 0, []
        for i, q in enumerate(exam["mcq"], 1):
            a = str(r["mcq"].get("q%d" % i) or "").strip()
            ok = a == q["o"][0]                    # options are written correct-first
            got += ok
            items.append('<div class="q"><div class="head"><p><b>%d.</b> %s</p><span class="mk %s">%s</span></div><p>Answer: %s</p>%s</div>'
                         % (i, esc(q["q"]), "ok" if ok else "no", "Right" if ok else "Wrong" if a else "Blank",
                            esc(a) or "(blank)", "" if ok else '<p class="ok">Correct: %s</p>' % esc(q["o"][0])))
        wsum, done, essays = 0, 0, []
        for i, e in enumerate(exam["essay"], n_mcq + 1):
            m = mine.get("q%d" % i)
            if m:
                assert 0 <= m[0] <= e["marks"], "q%d: mark out of range" % i
                wsum += m[0]
                done += 1
            essays.append('<div class="q"><div class="head"><p><b>%d.</b> %s</p>'
                          '<span class="mk" data-id="%s" data-q="q%d" data-max="%d">'
                          '<span class="view"><span class="n">%s</span> / %d</span>'
                          '<label class="ed"><input type="number" min="0" max="%d" step="0.5" value="%s" aria-label="Mark for question %d"> / %d</label></span></div>'
                          '<div class="ans" dir="auto">%s</div>%s</div>'
                          % (i, esc(e["q"]), r["id"], i, e["marks"], num(m[0]) if m else "–", e["marks"],
                             e["marks"], num(m[0]) if m else "", i, e["marks"],
                             esc(str(r["written"].get("q%d" % i) or "").strip()) or "(no answer)",
                             '<p class="why view" dir="auto">%s</p><textarea class="ed" dir="auto" aria-label="Note on question %d" placeholder="Note">%s</textarea>'
                             % (esc(m[1]) if m else "", i, esc(m[1]) if m else "")))
        full = done == len(exam["essay"])
        written = num(wsum) if full else "%d of %d marked" % (done, len(essays))
        total = "%s / %d" % (num(got + wsum), n_mcq + w_max) if full else "not finished"
        when = datetime.fromisoformat(r["submittedAt"].replace("Z", "+00:00")).astimezone()
        sheet.append({"id": r["id"], "name": r["name"], "cls": r["class"], "mcq": got, "how": r["integrity"],
                      "answers": [str(r["written"].get("q%d" % i) or "").strip() for i in range(n_mcq + 1, n_mcq + 1 + len(essays))]})
        rows.append('<tr data-row="%s"><td>%s</td><td>%s</td><td>%d / %d</td><td class="w">%s</td><td><b class="t">%s</b></td></tr>'
                    % (r["id"], esc(r["name"]), esc(r["class"]), got, n_mcq, written + (" / %d" % w_max if full else ""), total))
        cards.append('<details%s data-card="%s"><summary>%s<span class="t">%s</span></summary><div class="body">'
                     '<div class="bar noprint" style="margin:0 0 12px"><button type="button" data-pdf>Print or save as PDF</button></div><p class="soft">%s &middot; %s &middot; receipt %s<br>%s</p>'
                     '<h2>Written answers</h2>%s<h2>Multiple choice, %d / %d</h2>%s</div></details>'
                     % (" open" if len(recs) == 1 else "", r["id"], esc(r["name"]), total, esc(r["class"]), when.strftime("%d %b %Y, %H:%M"),
                        r["receipt"], esc(r["integrity"]), "".join(essays), got, n_mcq, "".join(items)))

    lib = online.MARKER_TEMPLATE.read_text(encoding="utf-8")
    lib = lib[lib.index("/* XLSX (build"):lib.index("/* XLSX END */")]
    data = {"ch": ch, "nMcq": n_mcq, "max": w_max, "qs": ["q%d" % i for i in range(n_mcq + 1, n_mcq + 1 + len(exam["essay"]))], "students": sheet}
    script = JS.replace("__LIB__", lib).replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("<", "\\u003c"))
    out = teacher / ("chapter%d-results.html" % ch)
    out.write_text('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
                   '<meta name="robots" content="noindex, nofollow"><title>%s results</title><style>%s</style></head><body><main>'
                   '<h1>%s results</h1><p class="soft all">For the teacher only. The written marks are proposed from the marking scheme; the final mark is yours.</p>'
                   '<div class="bar noprint"><button type="button" class="main" id="bEdit">Edit marks and notes</button>'
                   '<button type="button" id="bXlsx">Export to Excel</button><span id="say" role="status"></span></div>'
                   '<table class="all"><thead><tr><th>Student</th><th>Class</th><th>Multiple choice</th><th>Written</th><th>Total</th></tr></thead><tbody>%s</tbody></table>%s'
                   '</main><script>%s</script></body></html>\n' % (esc(exam["title"]), CSS, esc(exam["title"]), "".join(rows), "".join(cards), script),
                   encoding="utf-8", newline="\n")
    print("%s  (%d student(s))" % (out.relative_to(ROOT).as_posix(), len(recs)))


if __name__ == "__main__":
    main(next((int(a) for a in sys.argv[1:] if a.isdigit()), 4), "--push" in sys.argv)
