#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Send online-exam answers left on a student's device from ANY page of the site.

    python scripts/exam_outbox.py        # add or refresh it on every student page
                                         # (build_dashboard.py runs this too)

When a student hands in an online exam, the exam page keeps the sealed answers
in the browser (localStorage "pgteach:exam:<id>:file") and posts them to the
results sheet. The Chapter 4 exam of Monday 28 Dec 2026 ran on the page that
only downloaded a file, so those answers never reached the sheet. Today's exam
page sends them, but only when the student opens the exam link again.

localStorage belongs to the whole site (pgteach.github.io), so this small
script, added before </body> of every lecture and revision page, finds any
such file not yet confirmed ("pgteach:exam:<id>:sent" = its receipt) and posts
it exactly as the exam page does. The answers stay sealed: this script cannot
read them, and the sheet drops a second copy of the same submission id.

The tag is <script data-pg-outbox>, not a bare <script>: check_lecture.py and
test_pages.js read a page's one bare <script> block, and must not see this one.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
START, END = "<!--pg-outbox-->", "<!--/pg-outbox-->"
PAGES = ("lecture*/*/index.html", "revision/*/*/index.html")


def results_url() -> str:
    page = (ROOT / "exam" / "chapter4" / "index.html").read_text(encoding="utf-8")
    m = re.search(r'var RESULTS_URL = "(https://script\.google\.com/[^"]+/exec)"', page)
    assert m, "RESULTS_URL not found in exam/chapter4/index.html"
    return m.group(1)


JS = r"""<script data-pg-outbox>
/* Online-exam answers sealed on this device but not sent yet go to the teacher
   from any page of the site. This page cannot read them. scripts/exam_outbox.py */
(function(){
  var URL_ = "__URL__";
  function get(k){ try { return JSON.parse(localStorage.getItem(k) || "null"); } catch(e){ return null; } }
  function send(exam){
    var f = get("pgteach:exam:" + exam + ":file"), sentKey = "pgteach:exam:" + exam + ":sent";
    if(!f || !f.text || !f.receipt || localStorage.getItem(sentKey) === f.receipt) return;
    var lock = get("pgteach:exam:" + exam + ":done") || {};
    var id = f.id || lock.id;
    if(!id) return;
    var p = { kind: "sealed", exam: exam, lecture: f.title || exam.replace(/^chapter(\d+)$/, "Chapter $1 Exam"),
              id: id, name: f.who || lock.name || "", "class": f.cls || String(f.name || "").replace(/\.pgexam$/, "").split(" - ").pop(),
              date: f.text, score: "", total: "", integrity: f.integrity || "" };
    fetch(URL_, { method: "POST", headers: { "Content-Type": "text/plain;charset=utf-8" }, body: JSON.stringify(p) })
      .then(function(r){ return r.text(); })
      .then(function(t){ var r = JSON.parse(t); if(r && r.ok === true) localStorage.setItem(sentKey, f.receipt); })
      .catch(function(){});
  }
  function go(){
    try {
      if(typeof fetch !== "function" || !window.localStorage) return;
      var seen = {};
      for(var i = 0; i < localStorage.length; i++){
        var m = /^pgteach:exam:([a-z0-9-]+):file$/.exec(localStorage.key(i) || "");
        if(m && !seen[m[1]]){ seen[m[1]] = 1; send(m[1]); }
      }
    } catch(e){}
  }
  try {
    if(document.readyState === "complete") setTimeout(go, 1500);
    else window.addEventListener("load", function(){ setTimeout(go, 1500); });
    window.addEventListener("online", go);
  } catch(e){}
})();
</script>"""


def block() -> str:
    return START + JS.replace("__URL__", results_url()) + END


def inject(html: str, b: str) -> str:
    html = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", html, flags=re.DOTALL)
    i = html.rfind("</body>")
    return html + b + "\n" if i < 0 else html[:i] + b + "\n" + html[i:]


def pages():
    return sorted(p for g in PAGES for p in ROOT.glob(g))


def inject_all() -> int:
    b, changed = block(), 0
    for p in pages():
        old = p.read_text(encoding="utf-8")
        new = inject(old, b)
        if new != old:
            p.write_text(new, encoding="utf-8", newline="\n")
            changed += 1
    return changed


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    n = inject_all()
    print("exam outbox: %d of %d student page(s) updated" % (n, len(pages())))
