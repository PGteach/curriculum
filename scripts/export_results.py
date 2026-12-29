#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Save an online exam's results as files on this computer.

    python scripts/export_results.py        # Chapter 4
    python scripts/export_results.py 5

Writes, to the gitignored "data sources/chapterN results/":
    ChapterN-Exam - results.xlsx     every student: marks, notes, answers
    All students.html                the results page, as it is now
    pages/<name> - <class>.html      one student's marked exam
    pdf/<name> - <class>.pdf         the same, to print or send
Uses the marks as they are now in marks.json. Run it again after changing a
mark: the files are written over. Needs playwright and Microsoft Edge.
"""
import re, sys, threading
from http.server import ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_exam_results as results  # noqa: E402
import serve_dashboard as serve  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
# a saved page is only for reading: nothing on it to press, no script
STILL = """() => { document.querySelectorAll("script,.noprint,.ed").forEach(e => e.remove());
  return "<!DOCTYPE html>\\n" + document.documentElement.outerHTML; }"""


def main(ch):
    results.main(ch)
    page_url = serve.EXAMS[ch][0].replace("-exam.html", "-results.html")
    out = ROOT / "data sources" / ("chapter%d results" % ch)
    for d in (out / "pages", out / "pdf"):
        d.mkdir(parents=True, exist_ok=True)
    server = ThreadingHTTPServer(("127.0.0.1", 0), serve.Handler)      # its own port, so an open dashboard is left alone
    host = "127.0.0.1:%d" % server.server_port
    serve.HOSTS.add(host)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge")
        page = browser.new_page(accept_downloads=True)

        def fresh():
            with page.expect_response(lambda r: "/marks/chapter" in r.url) as got:
                page.goto("http://%s/%s" % (host, page_url))
            assert got.value.ok, "the marks could not be read"
            page.wait_for_function("document.querySelector('[data-row] .t').textContent !== ''")

        fresh()
        with page.expect_download() as d:
            page.click("#bXlsx")
        d.value.save_as(out / d.value.suggested_filename)
        (out / "All students.html").write_text(page.evaluate(STILL), encoding="utf-8", newline="\n")
        fresh()
        used = set()
        for sid in page.eval_on_selector_all("[data-card]", "es => es.map(e => e.dataset.card)"):
            fresh()
            name = page.evaluate("""id => { const c = document.querySelector(`[data-card="${id}"]`);
              document.querySelectorAll("[data-card], .all").forEach(e => { if (e !== c) e.remove(); });
              c.open = true; document.title += " - " + c.querySelector("summary").firstChild.textContent;
              return c.querySelector("summary").firstChild.textContent; }""", sid)
            cls = page.inner_text(".body > p.soft").split("·")[0]
            stem = re.sub(r"\s+", " ", re.sub(r'[\\/:*?"<>|\x00-\x1f]+', " ", "%s - %s" % (name.strip(), cls.strip()))).strip(" .")
            if stem.lower() in used:
                stem += " - " + sid[-4:]
            used.add(stem.lower())
            still = page.evaluate(STILL)
            (out / "pages" / (stem + ".html")).write_text(still, encoding="utf-8", newline="\n")
            page.pdf(path=out / "pdf" / (stem + ".pdf"), format="A4", print_background=True,
                     margin={"top": "14mm", "bottom": "14mm", "left": "13mm", "right": "13mm"})
            print("saved  " + stem)
        browser.close()
    server.shutdown()
    print(out)


if __name__ == "__main__":
    try:
        main(int(sys.argv[1]) if len(sys.argv) > 1 else 4)
    except PermissionError as e:
        raise SystemExit("close %s first (it is open in another program), then run this again" % e.filename)
