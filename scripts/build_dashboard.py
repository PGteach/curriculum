#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the teacher dashboard at dashboard/index.html.

    python scripts/build_dashboard.py

Everything on the page is read out of the lecture folders themselves --
titles, accent colours, slide counts, question counts, exercise counts,
which materials exist -- so the dashboard cannot drift from what is
actually published. Re-run it after adding or changing a lecture.

THE PAGE has four tabs. Exams (first): every chapter exam with its paper,
marking scheme and online exam, then every lecture's own exam. Lectures and
Revisions: one row each, with every page, the teacher's files and the
students' switch. Settings: the GitHub sign-in and the password.

The exam-code switch is on the Exams tab. The dashboard and the decks are
served from the same origin, so a flag written to localStorage here is read
by the deck; the teacher flips it in their own browser and the code appears
on their slides. Every other browser, including every student's, keeps the
default and the code stays covered.

THE PASSWORD
The published file is the page encrypted with the vault key (see
scripts/vault.py) inside a small lock screen; dashboard/lock.json holds
that key wrapped by the password. So neither the site nor the public repo
shows what is on it without the password, and the password can be changed
from the page itself (it rewrites lock.json) or with
`python scripts/vault.py password`. Building also restores any missing
_teacher/ file from dashboard/vault/ first, so on a fresh clone no exam or
answer key drops off the page, and seals any changed one into it. Without
scripts/.dashboard-key it asks for the dashboard password once.

WHAT STUDENTS SEE
Once open, the page reads scripts/answers-released.json from GitHub and
shows a switch for each lecture's model answers and each chapter exam. A
switch commits the change straight to GitHub -- the public copy added or
removed, and the list updated -- using a GitHub key the teacher pastes in
once per device, kept in that browser only. That is what lets it work from
a phone. The site updates about a minute later. The same page opens the
answer keys, model answers and exams from _teacher/ for printing.
The lecture pages themselves are not locked: anyone with a page's address
can still open it.
"""

from __future__ import annotations

import base64
import io
import json
import os
import re
import sys
from html import escape as esc
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://pgteach.github.io/curriculum"
OUT = ROOT / "dashboard" / "index.html"
FLAG = "pgteach.examCode"          # shared with the decks
sys.path.insert(0, str(Path(__file__).resolve().parent))
from release_answers import EXAMS, model_paths  # noqa: E402
import vault  # noqa: E402
import exam_outbox  # noqa: E402  -- sends exam answers left on a device, from every page

# the quizzes' and online exams' results sheet (its id is in apps-script.gs)
_sid = re.search(r'var SHEET_ID = "([^"]+)"', (ROOT / "scripts" / "apps-script.gs").read_text(encoding="utf-8"))
SHEET_URL = "https://docs.google.com/spreadsheets/d/%s/edit" % _sid.group(1) if _sid else ""
import units  # noqa: E402  -- lectureN/ and revision/chapterN/



def read(p: Path) -> str:
    return p.read_text(encoding="utf-8") if p.is_file() else ""


def const(js: str, name: str):
    m = re.search(r'const\s+%s\s*=\s*"([^"]*)"\s*;' % name, js)
    if m:
        return m.group(1)
    m = re.search(r"const\s+%s\s*=\s*(\d+)\s*;" % name, js)
    return m.group(1) if m else None


def scan(u) -> dict | None:
    num = u.num
    folder = u.dir
    if not folder.is_dir():
        return None
    slides = read(folder / "slides" / "index.html")
    quiz = read(folder / "quiz" / "index.html")
    if not slides:
        return None

    info = {
        "num": num,
        "rel": u.rel,
        "label": u.label,
        "revision": u.revision,
        "title": const(slides, "LECTURE_TITLE") or "Lecture %d" % num,
        "topic": const(slides, "LECTURE_TOPIC") or "",
        "accent": const(slides, "LECTURE_ACCENT") or "#0E7C7B",
        "slides": len(re.findall(r'<section class="slide', slides)),
        "diagrams": len(re.findall(r"<svg", slides)),
        "photos": len(list((folder / "slides" / "media").glob("*.jpg")))
                  + len(list((folder / "slides" / "media").glob("*.png")))
                  + len(list((folder / "slides" / "media").glob("*.jpeg")))
                  + len(list((folder / "slides" / "media").glob("*.JPG"))),
        "pages": {},
    }

    m = re.search(r"const QUESTIONS = (\[.*?\n\];)", quiz, re.DOTALL)
    info["questions"] = len(re.findall(r"\{\s*s:", m.group(1))) if m else 0
    bands = re.findall(r"d:(\d)", m.group(1)) if m else []
    info["bands"] = {b: bands.count(b) for b in sorted(set(bands))} if bands else {}

    for name in ("slides", "quiz", "handout", "homework"):
        p = folder / name / "index.html"
        if p.is_file():
            html = read(p)
            info["pages"][name] = {
                "url": "%s/%s/%s/" % (SITE, u.rel, name),
                "sheets": len(re.findall(r'<section class="sheet', html)),
                "exercises": len(re.findall(r'class="ex"', html)),
            }

    ex = folder / "_teacher" / "exercises.json"
    if ex.is_file():
        data = json.loads(read(ex))
        items = [e for part in data["SHEET"]["parts"] for e in part["exercises"]]
        info["exercises"] = len(items)
        info["answers"] = len(data.get("ANSWERS", {}))
        info["teacher_key"] = (folder / "_teacher" / "answer-key.html").is_file()
    # the students' model answers: published only once released (see
    # scripts/release_answers.py), otherwise held back in _teacher/
    # releasing model answers to students is per lecture number, so a
    # revision's are only opened and printed from here, never released
    info["model_file"] = (folder / "_teacher" / "model-answers.html").is_file()
    info["model"] = info["model_file"] and not u.revision
    pub = folder / "answers" / "index.html"
    if pub.is_file():
        info["pages"]["answers"] = {
            "url": "%s/lecture%d/answers/" % (SITE, num),
            "sheets": len(re.findall(r'<section class="sheet', read(pub))),
            "exercises": 0,
        }
    return info


def link(url: str, text: str, detail: str = "") -> str:
    return ('<a class="btn" href="%s" target="_blank" rel="noopener"%s>%s</a>'
            % (url, ' title="%s"' % detail if detail else "", text))


def opener(path: str, text: str, main: bool = False) -> str:
    """a teacher file, opened from the vault in a new tab"""
    return ('<button class="btn open%s" type="button" data-open="%s">%s</button>'
            % (" main" if main else "", path, text))


def switch(i: int, what: str) -> str:
    """the students' switch for ITEMS[i]; the page's script fills in the state"""
    return ('<div class="see"><button class="sw" type="button" role="switch" aria-checked="false" '
            'data-item="%d" disabled><span class="knob"></span><span class="swt">%s: checking&hellip;</span></button>'
            '<p class="msg" role="status"></p></div>' % (i, what))


def row(L: dict, item: int | None) -> str:
    """one lecture or revision: its pages, the teacher's files, the switch"""
    pages = L["pages"]
    links = []
    for name, text in (("slides", "Slides"), ("handout", "Booklet"), ("homework", "Homework"), ("quiz", "Exam")):
        p = pages.get(name)
        if not p:
            continue
        if name == "slides":
            detail = "%d slides" % L["slides"]
        elif name == "quiz":
            detail = "%d questions" % L["questions"]
        else:
            detail = "%d printed pages" % p["sheets"]
            if p["exercises"]:
                detail += ", %d exercises" % p["exercises"]
        links.append(link(p["url"], text, detail))
    yours = []
    if L.get("teacher_key"):
        yours.append(opener("%s/_teacher/answer-key.html" % L["rel"], "Answer key"))
    if L.get("model_file"):
        yours.append(opener("%s/_teacher/model-answers.html" % L["rel"], "Model answers"))
    return ('<li class="row" style="--accent:%s"><div class="who"><h3>%s</h3><p>%s</p></div>'
            '<div class="btns">%s</div>%s%s</li>'
            % (L["accent"], esc(L["label"]), esc(L["title"]), "".join(links),
               '<div class="btns yours"><span class="lab">For you only</span>%s</div>' % "".join(yours) if yours else "",
               switch(item, "Answers") if item is not None else ""))


def exam_row(ch: int, src: str, item: int) -> str:
    """one chapter exam: paper, marking scheme, switch, and its online exam"""
    after = re.match(r"lecture(\d+)/", src).group(1)
    online = ""
    # an online exam (exam/chapterN/) has a teacher page with its code and
    # steps, and a marking page that opens the students' answer files, both
    # sealed in the vault like the rest of _teacher/
    setup = src.replace("-exam.html", "-exam-online.html")
    if (ROOT / setup).is_file() and (ROOT / "exam" / ("chapter%d" % ch) / "index.html").is_file():
        online = ('<div class="online"><h4>Online exam</h4>'
                  '<p>Answers are stored by themselves when a student finishes. Open them here to see and mark '
                  'everyone.</p>'
                  '<p class="ar" lang="ar" dir="rtl">إجابات كل طالب بتتخزن لوحدها أول ما يخلص. افتحها من هنا تشوف الكل وتصحح.</p>'
                  '<div class="btns">%s%s%s%s</div></div>'
                  % (opener(src.replace("-exam.html", "-exam-marker.html"), "Students&rsquo; answers", True),
                     # this computer's marked copy (scripts/build_exam_results.py). It never
                     # goes to git, so the button shows only on the teacher's own computer
                     opener(src.replace("-exam.html", "-results.html"), "Marked copy on this computer")
                     .replace("<button ", "<button data-here hidden ")
                     if (ROOT / src.replace("-exam.html", "-results.html")).is_file() else "",
                     opener(setup, "Exam code and steps"),
                     link("%s/exam/chapter%d/" % (SITE, ch), "Student page")))
        # who has handed in, read live from the sheet and opened with the
        # exam's private key (both through the vault key this page holds)
        title = json.loads(read(ROOT / src.replace(".html", ".json")) or "{}").get("title") or "Chapter %d Exam" % ch
        online = online[:-len("</div>")] + (
            '<div class="inbox" data-exam="%s" data-priv="%s"><p class="cnt" role="status">Checking the sheet&hellip;</p>'
            '<ol></ol><div class="btns"><button class="btn" type="button" data-refresh>Refresh</button>%s</div></div></div>'
            % (esc(title), src.replace("-exam.html", "-exam-private.json"),
               link(SHEET_URL, "Open the sheet") if SHEET_URL else ""))
    return ('<li class="row"><div class="who"><h3>Chapter %d exam</h3><p>After Lecture %s</p></div>'
            '<div class="btns">%s%s</div>%s%s</li>'
            % (ch, after, opener(src, "Exam paper"), opener(src.replace("-exam.html", "-exam-key.html"), "Marking scheme"),
               switch(item, "Paper"), online))


def quiz_link(L: dict) -> str:
    return ('<li><a class="qz" href="%s" target="_blank" rel="noopener"><b>%s</b><span>%d questions</span></a></li>'
            % (L["pages"]["quiz"]["url"], esc(L["label"]), L["questions"]))


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Curriculum dashboard &middot; PGteach</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Inter:wght@400;500;600&family=IBM+Plex+Sans+Arabic:wght@400;500&display=swap" rel="stylesheet">
<style>
:root{
  --ink:#16233F; --ink-2:#31405F; --soft:#5B6678;
  --paper:#FBFAF7; --line:#DFE3E8; --white:#fff;
  --ok:#2F7D5B; --off:#9C3B2E;
}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:"Inter",system-ui,sans-serif;background:var(--paper);color:var(--ink);line-height:1.55}
.ar{font-family:"IBM Plex Sans Arabic","Inter",sans-serif;direction:rtl;unicode-bidi:isolate}
.wrap{max-width:1040px;margin:0 auto;padding:clamp(22px,4vw,54px) clamp(16px,4vw,36px) 72px}

header.top{margin-bottom:14px}
header.top h1{font-family:"Fraunces",Georgia,serif;font-size:30px;font-weight:600}

::selection{background:#D5DDEC}
:focus-visible{outline:3px solid var(--ink-2);outline-offset:2px}
input{caret-color:var(--ink)}
.tabs{position:sticky;top:0;z-index:2;display:flex;gap:4px;background:var(--paper);border-bottom:1px solid var(--line);margin-bottom:28px}
.tabs button{font:inherit;font-size:15px;font-weight:600;color:var(--soft);background:none;border:0;border-bottom:3px solid transparent;
  padding:13px 16px 11px;cursor:pointer;margin-bottom:-1px}
.tabs button:hover{color:var(--ink)}
.tabs button[aria-selected=true]{color:var(--ink);border-bottom-color:var(--ink)}
.tabs button:focus-visible{outline-offset:-3px}
section[role=tabpanel][hidden]{display:none}

h2{font-size:20px;font-weight:600;margin:44px 0 4px;text-wrap:balance}
section[role=tabpanel]>h2:first-child{margin-top:0}
.lead{font-size:14px;color:var(--soft);max-width:68ch;margin-bottom:14px}
p.ar{font-size:14px;color:var(--soft);max-width:68ch;margin-inline-start:auto;text-align:right}

.rows{list-style:none;background:var(--white);border:1px solid var(--line);border-radius:12px}
.row{display:grid;gap:10px 20px;padding:16px 18px;align-items:center}
.row+.row{border-top:1px solid var(--line)}
.who h3{font-size:16px;font-weight:600;color:var(--accent,var(--ink))}
.who p{font-size:13.5px;color:var(--soft)}
.btns{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.lab{font-size:13px;color:var(--soft);margin-right:2px}
.btn{font:inherit;font-size:14px;font-weight:600;line-height:1.3;display:inline-flex;align-items:center;min-height:40px;
  padding:8px 14px;border:1px solid #C9D0DA;border-radius:8px;background:var(--white);color:var(--ink);text-decoration:none;cursor:pointer;
  transition:background-color .15s,border-color .15s}
.btn:hover{border-color:var(--ink-2);background:#F1F3F7}
.btn:active{background:#E4E8EF}
.btn.main{background:var(--ink);border-color:var(--ink);color:#fff}
.btn.main:hover{background:var(--ink-2)}
.btn[hidden]{display:none}
.btn:disabled{opacity:.55;cursor:default}

.sw{font:inherit;font-size:13.5px;font-weight:500;color:var(--ink-2);background:none;border:0;border-radius:6px;padding:8px 4px 8px 0;min-height:40px;
  display:inline-flex;align-items:center;gap:10px;cursor:pointer;text-align:left}
.sw:disabled{cursor:default;opacity:.7}
.knob{flex:none;width:38px;height:22px;border-radius:11px;background:#8892A3;position:relative;transition:background-color .18s}
.knob::after{content:"";position:absolute;left:3px;top:3px;width:16px;height:16px;border-radius:50%;background:#fff;transition:transform .18s cubic-bezier(.2,.8,.2,1)}
.sw[aria-checked=true] .knob{background:var(--ok)}
.sw[aria-checked=true] .knob::after{transform:translateX(16px)}
.msg{font-size:13px;color:var(--ink-2)}
.msg:empty{display:none}
.msg.bad{color:var(--off)}

.online{background:#F1F3F7;border-radius:8px;padding:14px 16px}
.online h4{font-size:14.5px;font-weight:600}
.online p{font-size:13.5px;color:var(--ink-2);max-width:68ch}
.online .btns{margin-top:12px}
.inbox{margin-top:14px;background:var(--white);border:1px solid var(--line);border-radius:8px;padding:12px 14px}
.online .inbox .cnt{font-weight:600;color:var(--ink)}
.inbox ol{margin:8px 0 0 22px;font-size:13.5px;color:var(--ink-2);max-height:340px;overflow:auto}
.inbox li{padding:3px 0}
.inbox li span{color:var(--soft)}
.inbox .mk{color:var(--ok);font-weight:600}
.inbox .btns{margin-top:10px}
.sheet{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;margin:0 0 22px}
.sheet p{font-size:13.5px;color:var(--soft);max-width:60ch}

.quizzes{list-style:none;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,250px),1fr));gap:8px;margin-top:16px}
.qz{display:flex;justify-content:space-between;align-items:center;gap:10px;min-height:44px;padding:8px 14px;font-size:14px;
  background:var(--white);border:1px solid var(--line);border-radius:8px;color:var(--ink);text-decoration:none;transition:background-color .15s,border-color .15s}
.qz b{font-weight:600}
.qz span{font-size:13px;color:var(--soft);font-variant-numeric:tabular-nums;white-space:nowrap}
.qz:hover{border-color:var(--ink-2);background:#F1F3F7}

.set{max-width:640px;margin-bottom:40px}
.set ol{margin:10px 0 10px 20px;font-size:14px;color:var(--ink-2)}
.set li{margin:3px 0}
.set a{color:var(--ink);text-underline-offset:3px}
.set label{display:block;font-size:13.5px;font-weight:600;margin-top:12px}
.set input{font:inherit;display:block;width:100%;margin-top:4px;padding:10px 12px;border:1px solid #C9D0DA;border-radius:8px;background:var(--white);color:var(--ink)}
.set input::placeholder{color:var(--soft)}
.set .btns{margin:14px 0 8px}

@media(min-width:820px){
  .row{grid-template-columns:minmax(210px,1fr) minmax(0,auto) 270px}
  .row .btns{grid-column:2}
  .row .who{grid-row:1/span 2;align-self:start;padding-top:7px}
  .row .see{grid-column:3;grid-row:1/span 2;align-self:start}
  .row .btns{width:400px}
  .online{grid-column:1/-1}
  .online .btns{width:auto}
}
@media(max-width:480px){
  header.top h1{font-size:26px}
  .tabs button{flex:1;padding-inline:4px;font-size:14px}
  .row{padding-inline:14px}
  .row .btns{gap:6px}
  .row .btn{padding-inline:9px}
  .yours .lab{flex-basis:100%}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}

</style>
</head>
<body>
<div class="wrap">

<header class="top"><h1>Curriculum dashboard</h1></header>

<nav class="tabs" role="tablist" aria-label="Dashboard">
  <button type="button" role="tab" id="t-exams" aria-controls="exams" aria-selected="true">Exams</button>
  <button type="button" role="tab" id="t-lectures" aria-controls="lectures" aria-selected="false" tabindex="-1">Lectures</button>
  <button type="button" role="tab" id="t-revisions" aria-controls="revisions" aria-selected="false" tabindex="-1">Revisions</button>
  <button type="button" role="tab" id="t-settings" aria-controls="settings" aria-selected="false" tabindex="-1">Settings</button>
</nav>

<section role="tabpanel" id="exams" aria-labelledby="t-exams">
__SHEET__
  <h2>Chapter exams</h2>
  <p class="lead">Newest first. Show a paper to students only after they have sat it; the marking scheme always stays with you.</p>
  <ul class="rows">
__EXAMS__
  </ul>

  <h2>Lecture and revision exams</h2>
  <p class="lead">The code on the slides stays covered until you show it, in this browser only. On the slide you can also press <b>E</b>.</p>
  <button class="sw" id="toggle" type="button" role="switch" aria-checked="false"><span class="knob"></span><span id="stateText">Exam code on my slides: covered</span></button>
  <ul class="quizzes">
__QUIZZES__
  </ul>
</section>

<section role="tabpanel" id="lectures" aria-labelledby="t-lectures" hidden>
  <h2>Lectures</h2>
  <p class="lead">Newest first. Turn on a lecture's model answers once its homework is in.</p>
  <ul class="rows">
__LECTURES__
  </ul>
</section>

<section role="tabpanel" id="revisions" aria-labelledby="t-revisions" hidden>
  <h2>Revisions</h2>
  <p class="lead">One for each chapter, and one for the whole term.</p>
  <ul class="rows">
__REVISIONS__
  </ul>
</section>

<section role="tabpanel" id="settings" aria-labelledby="t-settings" hidden>
  <h2 id="ghsum">Sign in to GitHub</h2>
  <div class="set">
    <p class="lead">Needed once per device, to change what students see. The key stays in this browser only.</p>
    <ol>
      <li>Open <a href="https://github.com/settings/personal-access-tokens/new" target="_blank" rel="noopener">a new GitHub key</a>.</li>
      <li>Repository access: <b>Only select repositories</b>, then <b>curriculum</b>.</li>
      <li>Permissions: <b>Contents</b>, <b>Read and write</b>.</li>
      <li>Generate it, copy it, and paste it here.</li>
    </ol>
    <label for="tok">GitHub key</label>
    <input type="password" id="tok" placeholder="github_pat_…" autocomplete="off">
    <div class="btns"><button class="btn main" id="tokSave" type="button">Save key</button>
    <button class="btn" id="tokForget" type="button">Sign out of GitHub</button></div>
    <p class="msg" id="tokMsg" role="status"></p>
  </div>

  <h2>Dashboard password</h2>
  <div class="set">
    <p class="lead">Changing it needs the GitHub sign-in above. A device that remembers you stays open until you lock it there.</p>
    <label for="pwOld">Current password</label>
    <input type="password" id="pwOld" autocomplete="current-password">
    <label for="pwNew">New password, 8 characters or more</label>
    <input type="password" id="pwNew" autocomplete="new-password">
    <label for="pwNew2">New password again</label>
    <input type="password" id="pwNew2" autocomplete="new-password">
    <div class="btns"><button class="btn main" id="pwSave" type="button">Change password</button>
    <button class="btn" id="lockMe" type="button">Lock this device</button></div>
    <p class="msg" id="pwMsg" role="status"></p>
  </div>
</section>

</div>

<script>
/* The decks read this same key, and they are served from this origin, so the
   switch here reaches them. Wrapped because storage throws in a private
   window and the page must still work. */
const FLAG = "__FLAG__";
const btn = document.getElementById('toggle');
const stateText = document.getElementById('stateText');

function shown(){
  try { return localStorage.getItem(FLAG) === 'shown'; } catch(e){ return false; }
}
function paint(){
  const on = shown();
  btn.setAttribute('aria-checked', on);
  stateText.textContent = 'Exam code on my slides: ' + (on ? 'showing' : 'covered');
}
btn.onclick = function(){
  try { localStorage.setItem(FLAG, shown() ? 'hidden' : 'shown'); }
  catch(e){ stateText.textContent = 'This browser will not store the setting'; return; }
  paint();
};
paint();

/* tabs: the open one is kept in the address, so a reload stays on it */
const tabs = Array.from(document.querySelectorAll('[role=tab]'));
function go(id){
  if (!tabs.some(t => t.getAttribute('aria-controls') === id)) id = 'exams';
  tabs.forEach(function(t){
    const on = t.getAttribute('aria-controls') === id;
    t.setAttribute('aria-selected', on);
    t.tabIndex = on ? 0 : -1;
    document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
  });
  try { history.replaceState(null, '', '#' + id); } catch(e){}
}
tabs.forEach(function(t, i){
  t.onclick = function(){ go(t.getAttribute('aria-controls')); window.scrollTo(0, 0); };
  t.onkeydown = function(ev){
    const d = ev.key === 'ArrowRight' ? 1 : ev.key === 'ArrowLeft' ? -1 : 0;
    if (!d) return;
    const n = tabs[(i + d + tabs.length) % tabs.length];
    n.focus(); n.click();
  };
});
go(location.hash.slice(1));

/* ---- what students can see ----
   The list and the public copies live in the repo. Reading works without
   signing in (the repo is public); changing needs the teacher's GitHub key,
   kept in this browser's storage only. */
const API = "https://api.github.com/repos/__REPO__/";
const LIST = "scripts/answers-released.json";
const ITEMS = __ITEMS__;
const TOK = "pgteach.ghToken";
let pub = null, listSha = null;

function token(){ try { return localStorage.getItem(TOK) || ""; } catch(e){ return ""; } }
function gh(path, opt){
  opt = opt || {};
  const h = Object.assign({"Accept": "application/vnd.github+json"}, opt.headers || {});
  if (token()) h["Authorization"] = "Bearer " + token();
  return fetch(API + path, Object.assign({}, opt, {headers: h, cache: "no-store"}));
}
async function getFile(path){
  const r = await gh("contents/" + path + "?ref=main");
  if (r.status === 404) return null;
  if (!r.ok) throw new Error("GitHub said " + r.status);
  return r.json();
}
function u8b64(u8){
  let s = "";
  for (let i = 0; i < u8.length; i += 32768) s += String.fromCharCode.apply(null, u8.subarray(i, i + 32768));
  return btoa(s);
}
const b64 = s => u8b64(new TextEncoder().encode(s));
const b64u8 = s => Uint8Array.from(atob(s.split("\\n").join("")), c => c.charCodeAt(0));
/* lecture7/_teacher/x.html is kept encrypted at dashboard/vault/lecture7/x.html.enc,
   revision/chapter1/_teacher/x.html at dashboard/vault/revision/chapter1/x.html.enc */
function vaultOf(p){ const i = p.indexOf("/_teacher/"); return "dashboard/vault/" + p.slice(0, i) + "/" + p.slice(i + 10) + ".enc"; }
async function vaultOpen(u8){
  const key = await crypto.subtle.importKey("raw", window.DASH_KEY, "AES-GCM", false, ["decrypt"]);
  return new Uint8Array(await crypto.subtle.decrypt({name:"AES-GCM", iv:u8.subarray(0, 12)}, key, u8.subarray(12)));
}
const unb64 = s => new TextDecoder().decode(Uint8Array.from(atob(s.replace(/\\n/g, "")), c => c.charCodeAt(0)));

async function put(path, content, sha, message){
  const r = await gh("contents/" + path, {method: "PUT", body: JSON.stringify(
    Object.assign({message: message, content: content, branch: "main"}, sha ? {sha: sha} : {}))});
  if (!r.ok) throw new Error(r.status === 403 || r.status === 401 ? "your GitHub key cannot write here" : "GitHub said " + r.status);
  return r.json();
}
async function remove(path, sha, message){
  const r = await gh("contents/" + path, {method: "DELETE", body: JSON.stringify({message: message, sha: sha, branch: "main"})});
  if (!r.ok) throw new Error(r.status === 403 || r.status === 401 ? "your GitHub key cannot write here" : "GitHub said " + r.status);
}

function isOn(it){ return (pub[it.kind] || []).indexOf(it.n) >= 0; }

const WHAT = {exams: "Paper", released: "Answers"};
const switches = Array.from(document.querySelectorAll(".sw[data-item]"));
function say(sw, text, bad){
  const m = sw.parentNode.querySelector(".msg");
  m.textContent = text; m.classList.toggle("bad", !!bad);
}

function render(){
  switches.forEach(function(sw){
    const it = ITEMS[+sw.dataset.item], on = isOn(it);
    sw.disabled = false;
    sw.setAttribute("aria-checked", on);
    sw.querySelector(".swt").textContent = WHAT[it.kind] + (on ? " open to students" : " hidden from students");
  });
}
switches.forEach(function(sw){
  sw.onclick = function(){
    if (token()) { flip(ITEMS[+sw.dataset.item], sw); return; }
    go("settings"); window.scrollTo(0, 0);
    tokMsg.textContent = "Sign in here first, then you can change what students see.";
    document.getElementById("tok").focus();
  };
});

async function load(){
  try {
    const f = await getFile(LIST);
    listSha = f.sha;
    pub = JSON.parse(unb64(f.content));
    render();
  } catch(e) {
    switches.forEach(function(sw){
      sw.querySelector(".swt").textContent = WHAT[ITEMS[+sw.dataset.item].kind] + ": not known";
      say(sw, "Could not reach GitHub (" + e.message + "). Check the connection and reload.", true);
    });
  }
}

async function flip(it, sw){
  const on = !isOn(it);
  sw.disabled = true;
  say(sw, on ? "Publishing…" : "Taking it down…");
  try {
    const msg = (on ? "Release " : "Withdraw ") + it.label + " (from the dashboard)";
    const dst = await getFile(it.dst);
    if (on) {
      const src = await getFile(vaultOf(it.src));
      if (!src) throw new Error(it.src + " is not in the repo");
      await put(it.dst, u8b64(await vaultOpen(b64u8(src.content))), dst && dst.sha, msg);
    } else if (dst) {
      await remove(it.dst, dst.sha, msg);
    }
    const f = await getFile(LIST);           // fresh, in case another device changed it
    const s = JSON.parse(unb64(f.content));
    const list = (s[it.kind] || []).filter(x => x !== it.n);
    if (on) list.push(it.n);
    s[it.kind] = list.sort((a, b) => a - b);
    const r = await put(LIST, b64(JSON.stringify(s, null, 2) + "\\n"), f.sha, msg);
    listSha = r.content.sha; pub = s;
    render();
    say(sw, "Done. On the site in about a minute.");
  } catch(e) {
    sw.disabled = false;
    say(sw, "Not changed: " + e.message, true);
  }
}

const tokMsg = document.getElementById("tokMsg");
function signedIn(){
  document.getElementById("ghsum").textContent = token() ? "Signed in to GitHub on this device" : "Sign in to GitHub";
}
document.getElementById("tokSave").onclick = async function(){
  const t = document.getElementById("tok").value.trim();
  if (!t) return;
  tokMsg.textContent = "Checking…";
  try {
    const r = await fetch(API.slice(0, -1), {headers: {"Authorization": "Bearer " + t, "Accept": "application/vnd.github+json"}, cache: "no-store"});
    const j = await r.json();
    if (!r.ok || !j.permissions || !j.permissions.push) throw new Error("this key cannot change the curriculum repo — check Contents is Read and write");
    try { localStorage.setItem(TOK, t); } catch(e){ throw new Error("this browser will not store it"); }
    document.getElementById("tok").value = "";
    tokMsg.textContent = "Saved. You can change what students see now.";
    signedIn(); load();
  } catch(e) { tokMsg.textContent = "Not saved: " + e.message; }
};
document.getElementById("tokForget").onclick = function(){
  try { localStorage.removeItem(TOK); } catch(e){}
  tokMsg.textContent = "Signed out on this device.";
  signedIn(); if (pub) render();
};
signedIn();
load();

/* the password only wraps the vault key (dashboard/lock.json), so changing
   it rewrites that one file; the key and every encrypted file stay as they are */
document.getElementById("pwSave").onclick = async function(){
  const msg = document.getElementById("pwMsg");
  const old = document.getElementById("pwOld").value, a = document.getElementById("pwNew").value,
        b = document.getElementById("pwNew2").value;
  if (!token()) { msg.textContent = "Sign in to GitHub above first."; return; }
  if (a.length < 8) { msg.textContent = "The new password needs 8 characters or more."; return; }
  if (a !== b) { msg.textContent = "The two new passwords do not match."; return; }
  msg.textContent = "Changing…";
  try {
    const f = await getFile("dashboard/lock.json");
    const lock = JSON.parse(unb64(f.content));
    const enc = new TextEncoder();
    async function kek(pw, salt, rounds){
      const base = await crypto.subtle.importKey("raw", enc.encode(pw), "PBKDF2", false, ["deriveBits"]);
      const bits = await crypto.subtle.deriveBits({name:"PBKDF2", hash:"SHA-256", salt: salt, iterations: rounds}, base, 256);
      return crypto.subtle.importKey("raw", bits, "AES-GCM", false, ["encrypt", "decrypt"]);
    }
    let k;
    try {
      k = new Uint8Array(await crypto.subtle.decrypt({name:"AES-GCM", iv: b64u8(lock.iv)},
            await kek(old, b64u8(lock.salt), lock.rounds), b64u8(lock.key)));
    } catch(e) { throw new Error("the current password is wrong"); }
    const salt = crypto.getRandomValues(new Uint8Array(16)), iv = crypto.getRandomValues(new Uint8Array(12));
    const wrapped = new Uint8Array(await crypto.subtle.encrypt({name:"AES-GCM", iv: iv}, await kek(a, salt, lock.rounds), k));
    const next = {v: 1, rounds: lock.rounds, salt: u8b64(salt), iv: u8b64(iv), key: u8b64(wrapped)};
    await put("dashboard/lock.json", b64(JSON.stringify(next, null, 2) + "\\n"), f.sha, "Change the dashboard password (from the dashboard)");
    ["pwOld", "pwNew", "pwNew2"].forEach(id => document.getElementById(id).value = "");
    msg.textContent = "Changed. The new password works in about a minute.";
  } catch(e) { msg.textContent = "Not changed: " + e.message; }
};
document.getElementById("lockMe").onclick = function(){
  try { localStorage.removeItem("pgteach.dashKey2"); } catch(e){}
  location.reload();
};

const HERE = location.hostname === "127.0.0.1" || location.hostname === "localhost";
if (HERE) document.querySelectorAll("[data-here]").forEach(b => { b.hidden = false; });

/* teacher files: read from the repo and opened in a new tab, to print.
   The tab is opened first, inside the tap, or phones block it. */
document.addEventListener("click", async function(ev){
  const b = ev.target.closest("button.open");
  if (!b) return;
  const w = window.open("", "_blank");
  if (!w) { alert("Allow pop-ups for this page to open teacher files."); return; }
  w.document.write("<p style='font-family:sans-serif;padding:20px'>Opening…</p>");
  try {
    /* on the teacher's own computer, the files as they are here, pushed or not */
    const r = HERE ? await fetch("/" + vaultOf(b.dataset.open), {cache: "no-store"})
      : await gh("contents/" + vaultOf(b.dataset.open) + "?ref=main", {headers: {"Accept": "application/vnd.github.raw+json"}});
    if (!r.ok) throw new Error((HERE ? "this computer said " : "GitHub said ") + r.status);
    const html = new TextDecoder().decode(await vaultOpen(new Uint8Array(await r.arrayBuffer())));
    w.document.open(); w.document.write(html); w.document.close();
  } catch(e) {
    w.document.body.textContent = "Could not open it: " + e.message;
  }
});

/* ---- online exams: who has handed in, live from the results sheet ----
   The sheet gives the sealed hand-ins only for a token made from the vault
   key (build_online_exam.py's sheet_token(); the script knows its hash). The
   exam's private key, in the vault, opens each one for its name and class. */
const RESULTS = "__RESULTS__";
async function sheetToken(){
  const k = await crypto.subtle.importKey("raw", window.DASH_KEY, {name: "HMAC", hash: "SHA-256"}, false, ["sign"]);
  const s = new Uint8Array(await crypto.subtle.sign("HMAC", k, new TextEncoder().encode("pgteach exam answers")));
  return Array.from(s, b => b.toString(16).padStart(2, "0")).join("");
}
async function vaultFile(p){
  const r = HERE ? await fetch("/" + vaultOf(p), {cache: "no-store"})
    : await gh("contents/" + vaultOf(p) + "?ref=main", {headers: {"Accept": "application/vnd.github.raw+json"}});
  if (!r.ok) throw new Error((HERE ? "this computer said " : "GitHub said ") + r.status);
  return vaultOpen(new Uint8Array(await r.arrayBuffer()));
}
async function openHandIn(pk, sealed){
  const e = JSON.parse(sealed);
  const raw = await crypto.subtle.decrypt({name: "RSA-OAEP"}, pk, b64u8(e.k));
  const k = await crypto.subtle.importKey("raw", raw, "AES-GCM", false, ["decrypt"]);
  return JSON.parse(new TextDecoder().decode(await crypto.subtle.decrypt({name: "AES-GCM", iv: b64u8(e.iv)}, k, b64u8(e.ct))));
}
async function inbox(box){
  const cnt = box.querySelector(".cnt"), ol = box.querySelector("ol");
  cnt.textContent = "Checking the sheet…";
  try {
    const r = await fetch(RESULTS + "?exam=" + encodeURIComponent(box.dataset.exam) + "&token=" + await sheetToken() + "&t=" + Date.now(), {cache: "no-store"});
    const d = await r.json();
    if (!d.ok) throw new Error(d.error === "not allowed" ? "the sheet's script is not the current version" : (d.error || "the sheet said no"));
    const priv = JSON.parse(new TextDecoder().decode(await vaultFile(box.dataset.priv)));
    const pk = await crypto.subtle.importKey("pkcs8", b64u8(priv.pkcs8), {name: "RSA-OAEP", hash: "SHA-256"}, false, ["decrypt"]);
    const people = [];
    for (const row of d.rows) {
      try {
        const rec = await openHandIn(pk, row.sealed);
        people.push({name: rec.name || "(no name)", cls: rec["class"] || "", at: rec.submittedAt || "",
                     marked: row.marks && Object.keys(row.marks).length > 0});
      } catch(err) { people.push({name: "(one hand-in could not be opened)", cls: "", at: "", marked: false}); }
    }
    people.sort((a, b) => String(b.at).localeCompare(String(a.at)));
    ol.textContent = "";
    people.forEach(function(p){
      const li = document.createElement("li");
      li.appendChild(document.createTextNode(p.name));
      const s = document.createElement("span");
      s.textContent = (p.cls ? " · " + p.cls : "") + (p.at ? " · " + new Date(p.at).toLocaleString() : "");
      li.appendChild(s);
      if (p.marked) { const m = document.createElement("span"); m.className = "mk"; m.textContent = " · marked"; li.appendChild(m); }
      ol.appendChild(li);
    });
    const n = people.length;
    cnt.textContent = n ? n + (n === 1 ? " student has" : " students have") + " handed in (checked " + new Date().toLocaleTimeString() + ")"
                        : "No hand-ins in the sheet yet (checked " + new Date().toLocaleTimeString() + ")";
  } catch(e) {
    cnt.textContent = "Could not read the sheet: " + e.message;
  }
}
document.querySelectorAll(".inbox").forEach(function(box){
  inbox(box);
  box.querySelector("[data-refresh]").onclick = function(){ inbox(box); };
});
</script>
</body>
</html>
"""


LOCK = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Curriculum dashboard &middot; PGteach</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:system-ui,sans-serif;background:#FBFAF7;color:#16233F;min-height:100vh;
  display:flex;align-items:center;justify-content:center;padding:16px}
form{background:#fff;border:1px solid #DFE3E8;border-radius:12px;padding:24px;width:100%;max-width:360px}
h1{font-size:20px;margin-bottom:4px}
p{font-size:13.5px;color:#6B7688;margin-bottom:14px}
input[type=password]{font:inherit;width:100%;padding:10px 12px;border:1px solid #DFE3E8;border-radius:8px}
label{display:flex;gap:8px;align-items:center;font-size:13px;color:#31405F;margin:12px 0}
button{font:inherit;font-weight:600;width:100%;padding:10px;border:0;border-radius:8px;background:#16233F;color:#fff;cursor:pointer}
#err{color:#9C3B2E;font-size:13px;min-height:18px;margin-top:10px}
</style>
</head>
<body>
<form id="f">
  <h1>Curriculum dashboard</h1>
  <p>For the teacher only. Enter the password.</p>
  <input type="password" id="pw" autocomplete="current-password" aria-label="Password" autofocus>
  <label><input type="checkbox" id="keep"> Remember on this device</label>
  <button type="submit">Open</button>
  <div id="err" role="alert"></div>
</form>
<script>
/* The dashboard is encrypted below with the vault key (scripts/vault.py).
   lock.json, next to this page, holds that key wrapped by the password, and
   is read fresh each time so a changed password works at once. "Remember"
   keeps the key in this browser only: tick it on your own devices, never on
   a school computer. */
const DATA = "__DATA__", KEEP = "pgteach.dashKey2";
const bytes = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));
function toB64(u8){
  let s = "";
  for (let i = 0; i < u8.length; i += 32768) s += String.fromCharCode.apply(null, u8.subarray(i, i + 32768));
  return btoa(s);
}
async function aesOpen(raw, blob){
  const key = await crypto.subtle.importKey("raw", raw, "AES-GCM", false, ["decrypt"]);
  return new Uint8Array(await crypto.subtle.decrypt({name:"AES-GCM", iv:blob.subarray(0, 12)}, key, blob.subarray(12)));
}
async function keyFromPassword(pw){
  const lock = await (await fetch("lock.json?t=" + Date.now(), {cache:"no-store"})).json();
  const base = await crypto.subtle.importKey("raw", new TextEncoder().encode(pw), "PBKDF2", false, ["deriveBits"]);
  const k = new Uint8Array(await crypto.subtle.deriveBits({name:"PBKDF2", hash:"SHA-256", salt:bytes(lock.salt), iterations:lock.rounds}, base, 256));
  const iv = bytes(lock.iv), wrapped = bytes(lock.key), blob = new Uint8Array(12 + wrapped.length);
  blob.set(iv); blob.set(wrapped, 12);
  return aesOpen(k, blob);
}
async function unlock(raw){
  const html = new TextDecoder().decode(await aesOpen(raw, bytes(DATA)));
  window.DASH_KEY = raw;           // the page uses it to open the teacher files
  /* swap the whole page for the dashboard; document.write left the lock on
     screen in some phone browsers. Moved scripts do not run, so remake them. */
  const doc = new DOMParser().parseFromString(html, "text/html");
  document.replaceChild(document.adoptNode(doc.documentElement), document.documentElement);
  document.querySelectorAll("script").forEach(function(old){
    const s = document.createElement("script");
    s.textContent = old.textContent;
    old.replaceWith(s);
  });
}
(async function(){
  let saved = null;
  try { saved = localStorage.getItem(KEEP); } catch(e){}
  if (saved) { try { await unlock(bytes(saved)); return; } catch(e){ try { localStorage.removeItem(KEEP); } catch(_){} } }
})();
document.getElementById("f").onsubmit = async function(ev){
  ev.preventDefault();
  const err = document.getElementById("err");
  err.textContent = "Checking…";
  let raw;
  try { raw = await keyFromPassword(document.getElementById("pw").value); }
  catch(e) { err.textContent = "Wrong password."; return; }
  if (document.getElementById("keep").checked) {
    try { localStorage.setItem(KEEP, toB64(raw)); } catch(e){}
  }
  try { await unlock(raw); } catch(e) { err.textContent = "Could not open the dashboard: " + e.message; }
};
</script>
</body>
</html>
"""


def lock(html: str) -> str:
    k = vault.key()
    sealed = vault.seal(k)
    if sealed:
        print("sealed %d changed teacher file(s) into dashboard/vault/" % sealed)
    return LOCK.replace("__DATA__", base64.b64encode(vault.encrypt(k, html.encode("utf-8"))).decode("ascii"))


def main() -> None:
    # on a fresh clone the exams and keys exist only in the vault: bring them
    # back first, or they would silently drop off the page
    restored = vault.unseal(vault.key())
    if restored:
        print("restored %d teacher file(s) from dashboard/vault/" % restored)
    sent = exam_outbox.inject_all()
    if sent:
        print("exam outbox added to %d student page(s)" % sent)
    lectures = [L for L in (scan(u) for u in units.lectures()) if L]
    revisions = [L for L in (scan(u) for u in units.revisions()) if L]
    if not lectures:
        raise SystemExit("no lectures found")
    items = [{"kind": "released", "n": L["num"], "label": "Lecture %d model answers" % L["num"],
              "src": model_paths(L["num"])[0], "dst": model_paths(L["num"])[1]}
             for L in lectures if L.get("model")]
    items += [{"kind": "exams", "n": ch, "label": "Chapter %d exam paper" % ch, "src": src, "dst": dst}
              for ch, (src, dst) in sorted(EXAMS.items()) if (ROOT / src).is_file()]
    at = {(it["kind"], it["n"]): i for i, it in enumerate(items)}
    missing = [ch for ch in EXAMS if ("exams", ch) not in at]
    if missing:
        raise SystemExit("no exam paper for chapter %s, here or in dashboard/vault/" % ", ".join(map(str, sorted(missing))))
    newest = lectures[::-1]
    html = (PAGE.replace("__EXAMS__", "\n".join(exam_row(ch, EXAMS[ch][0], at["exams", ch]) for ch in sorted(EXAMS, reverse=True)))
                .replace("__QUIZZES__", "\n".join(quiz_link(L) for L in newest + revisions if "quiz" in L["pages"]))
                .replace("__LECTURES__", "\n".join(row(L, at.get(("released", L["num"]))) for L in newest))
                .replace("__REVISIONS__", "\n".join(row(L, None) for L in revisions))
                .replace("__SHEET__", ('  <div class="sheet">%s<div><p>Every quiz and online exam result lands in this Google Sheet.</p>'
                                       '<p class="ar" lang="ar" dir="rtl">كل نتايج الكويزات والامتحانات الأونلاين بتنزل في الشيت ده.</p></div></div>'
                                       % link(SHEET_URL, "Results sheet").replace('class="btn"', 'class="btn main"'))
                                      if SHEET_URL else "")
                .replace("__RESULTS__", exam_outbox.results_url())
                .replace("__ITEMS__", json.dumps(items))
                .replace("__REPO__", "PGteach/curriculum")
                .replace("__FLAG__", FLAG))
    html = lock(html)
    if re.search(r"\{[%{]", html):
        raise SystemExit("a Liquid delimiter would break the Pages build")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with io.open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(html)
    print("%s  (%d lecture(s))" % (OUT.relative_to(ROOT).as_posix(), len(lectures)))
    for L in lectures + revisions:
        print("  %-19s %-28s %2d slides  %2d questions  %s"
              % (L["label"], L["title"][:28], L["slides"], L["questions"],
                 ", ".join(sorted(L["pages"]))))


if __name__ == "__main__":
    main()
