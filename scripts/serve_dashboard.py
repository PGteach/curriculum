#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Open the dashboard on this computer, and keep the marks edited there.

    python scripts/serve_dashboard.py          # http://127.0.0.1:8765/dashboard/

Serves the repository to this computer only, and gives the results page
(scripts/build_exam_results.py) a place to save: /marks/chapterN reads and
changes "data sources/chapterN answers/marks.json" (gitignored).
"""
import json, os, re, sys, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from release_answers import EXAMS  # noqa: E402

PORT = 8765
HOSTS = {"127.0.0.1:%d" % PORT, "localhost:%d" % PORT}
LOCK = threading.Lock()


def marks_path(ch):
    return ROOT / "data sources" / ("chapter%d answers" % ch) / "marks.json"


def load(ch):
    p = marks_path(ch)
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {}


def change(ch, d):
    """one student's one question: {id, q, mark, note}; mark null clears it"""
    exam = json.loads((ROOT / EXAMS[ch][0].replace("-exam.html", "-exam.json")).read_text(encoding="utf-8"))
    top = {"q%d" % i: e["marks"] for i, e in enumerate(exam["essay"], len(exam["mcq"]) + 1)}
    sid, q, mark, note = d.get("id"), d.get("q"), d.get("mark"), d.get("note", "")
    if not re.fullmatch(r"[A-Za-z0-9_-]{4,64}", str(sid)) or q not in top or not isinstance(note, str) or len(note) > 2000:
        raise ValueError("not a mark")
    if mark is not None and (isinstance(mark, bool) or not isinstance(mark, (int, float)) or not 0 <= mark <= top[q]):
        raise ValueError("the mark must be 0 to %d" % top[q])
    with LOCK:
        marks = load(ch)
        mine = marks.setdefault(sid, {})
        if mark is None:
            mine.pop(q, None)
        else:
            mine[q] = [mark, note.strip()]
        tmp = marks_path(ch).with_suffix(".tmp")
        tmp.write_text(json.dumps(marks, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        os.replace(tmp, marks_path(ch))          # whole or not at all


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(ROOT), **k)

    def log_message(self, *a):
        pass

    def reply(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def chapter(self):
        m = re.fullmatch(r"/marks/chapter(\d+)", self.path.split("?")[0])
        return int(m.group(1)) if m and int(m.group(1)) in EXAMS else None

    def do_GET(self):
        if self.headers.get("Host") not in HOSTS:      # another site's name pointed at this computer
            return self.reply(403, {"error": "this computer only"})
        ch = self.chapter()
        return self.reply(200, load(ch)) if ch else super().do_GET()

    def do_POST(self):
        origin = (self.headers.get("Origin") or "").replace("http://", "", 1)
        if self.headers.get("Host") not in HOSTS or origin not in HOSTS:
            return self.reply(403, {"error": "this computer only"})
        ch, size = self.chapter(), int(self.headers.get("Content-Length") or 0)
        if not ch or not 0 < size < 20000:
            return self.reply(404, {"error": "not here"})
        try:
            change(ch, json.loads(self.rfile.read(size)))
        except (ValueError, AttributeError) as e:
            return self.reply(400, {"error": str(e)})
        self.reply(200, {"ok": True})


if __name__ == "__main__":
    print("http://127.0.0.1:%d/dashboard/   (Ctrl+C to stop)" % PORT, flush=True)
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
