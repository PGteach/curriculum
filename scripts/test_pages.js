#!/usr/bin/env node
/**
 * Behavioural tests for every lecture.
 *
 *     node scripts/test_pages.js        # all lectures and revisions
 *     node scripts/test_pages.js 2      # just lecture 2
 *
 * check_lecture.py reads the pages. This one RUNS them: it stubs enough of a
 * browser to execute each page's real <script>, drives a whole quiz attempt,
 * and asserts what the student sees and what gets submitted.
 *
 * That distinction matters. The bug that made the quiz completely dead — a
 * stray "[cite: 3]" inside a string literal — and the one where the correct
 * answer sat in slot 2 of nine questions were both invisible to a reader and
 * obvious to a runner.
 *
 * No dependencies. Exits non-zero if anything fails.
 */

const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..");
const SITE_BASE = "https://pgteach.github.io/curriculum";

/* ------------------------------------------------------------------ */
/* a very small DOM                                                    */
/* ------------------------------------------------------------------ */

class El {
  constructor(tag) {
    this.tag = tag;
    this.children = [];
    this._text = "";
    this._html = "";
    this.value = "";
    this.className = "";
    this.style = {};
    this.disabled = false;
    this.onclick = null;
    this.type = "";
    this.src = "";
    this.alt = "";
    const set = new Set();
    this.classList = {
      add: (c) => set.add(c),
      remove: (c) => set.delete(c),
      contains: (c) => set.has(c),
      toggle: (c, on) => (on ? set.add(c) : set.delete(c)),
    };
  }
  set textContent(v) { this._text = String(v); this.children = []; }
  get textContent() {
    return this._text || this.children.map((c) => c.textContent).join("");
  }
  set innerHTML(v) { this._html = v; this.children = []; this._text = ""; }
  get innerHTML() { return this._html; }
  setAttribute(k, v) { this[k] = v; }
  get firstElementChild() { return this.children[0] || null; }
  get firstChild() { return this.children[0] || null; }
  appendChild(c) {
    /* A real appendChild MOVES the node: it detaches from the old parent
       first. Without that, fitbox()'s `while (s.firstChild)` never ends. */
    if (c && c._parent) {
      const at = c._parent.children.indexOf(c);
      if (at !== -1) c._parent.children.splice(at, 1);
    }
    this.children.push(c);
    if (c) c._parent = this;
    return c;
  }
  querySelector() { return new El("stub"); }
  querySelectorAll() { return []; }
  /* Enough to let a page that wires element-level listeners run. The stub
     never dispatches, so this records intent rather than behaviour — the
     photo lightbox is exercised in a real browser instead, because the
     thing worth proving about it (that the arrow keys stop moving slides
     while it is open) needs real event dispatch. */
  addEventListener(type, fn) { (this._on || (this._on = {}))[type] = fn; }
  removeEventListener(type) { if (this._on) delete this._on[type]; }
  getBoundingClientRect() { return { width: 0, height: 0, top: 0, left: 0 }; }
  focus() {}
  blur() {}
}

function makeCanvas(calls) {
  const cv = { width: 0, height: 0 };
  cv.getContext = () => ({
    scale() {}, fillRect() {}, drawImage() {}, beginPath() {}, fill() {},
    fillText(t) { calls.push(String(t)); },
    measureText: (t) => ({ width: String(t).length * 7.5 }),
    set font(v) {}, set fillStyle(v) {}, set textBaseline(v) {},
  });
  cv.toDataURL = () => "data:image/png;base64,VEVTVA==";
  return cv;
}

/** Builds a fresh fake browser and runs `js` inside it. */
function runPage(js, opts) {
  const nodes = new Map();
  const byId = (id) => {
    if (!nodes.has(id)) nodes.set(id, new El("div"));
    return nodes.get(id);
  };
  const slides = [];
  for (let k = 0; k < (opts.slideCount || 0); k++) slides.push(new El("section"));

  const cssVars = {};
  const canvasText = [];
  const sends = [];                 /* every request, in order */
  const beacons = [];
  const handlers = {};              /* so a test can fire "pagehide" */
  const store = Object.assign({}, opts.storage || {});

  const document = {
    getElementById: byId,
    createElement: (t) => (t === "canvas" ? makeCanvas(canvasText) : new El(t)),
    createTextNode: (t) => { const e = new El("#text"); e.textContent = t; return e; },
    querySelectorAll: (sel) => {
      if (sel === ".slide") return slides;
      if (sel === ".opt") return byId("options").children;
      return [];
    },
    body: { style: {} },
    documentElement: { style: { setProperty: (k, v) => { cssVars[k] = v; } } },
    fonts: { ready: Promise.resolve() },
    images: [],
  };

  /* Default: the endpoint accepts everything and replies like Apps Script.
     A test can pass its own to make attempts fail. */
  const reply = opts.reply || (() => ({ ok: true, tab: "T", row: 2 }));

  const sandbox = {
    document,
    addEventListener: (type, fn) => { (handlers[type] = handlers[type] || []).push(fn); },
    location: { hash: "" },
    fetch: (url, o) => {
      const body = JSON.parse(o.body);
      sends.push({ url, opts: o, payload: body });
      const r = reply(sends.length, body);
      if (r === null) return Promise.reject(new Error("network down"));
      return Promise.resolve({
        ok: true,
        text: () => Promise.resolve(JSON.stringify(r)),
      });
    },
    localStorage: {
      getItem: (k) => (k in store ? store[k] : null),
      setItem: (k, v) => { store[k] = String(v); },
      removeItem: (k) => { delete store[k]; },
    },
    navigator: {
      sendBeacon: (url, blob) => { beacons.push({ url, body: blob && blob._text }); return true; },
    },
    Blob: function (parts) { this._text = (parts || []).join(""); },
    /* abort never matters here: the stubbed fetch settles immediately */
    AbortController: function () { this.signal = {}; this.abort = function () {}; },
    /* collapse the retry back-off so a retry test does not take 20 seconds */
    getComputedStyle: () => ({ paddingTop: "0", paddingBottom: "0" }),
    setTimeout: (fn, ms) => setTimeout(fn, ms >= 1000 ? 1 : ms),
    clearTimeout, console, Math, Date, JSON, Promise, Image: function () {},
  };
  sandbox.window = sandbox;
  sandbox.globalThis = sandbox;

  const names = Object.keys(sandbox);
  const expose = ";return {" + (opts.expose || []).map((n) => n + ":typeof " + n +
                 '!=="undefined"?' + n + ":undefined").join(",") + "};";
  const fn = new Function(...names, js + expose);
  const exported = fn(...names.map((n) => sandbox[n]));

  return {
    byId, slides, cssVars, canvasText, exported,
    sends, beacons, handlers, store,
    get sent() { return sends.length ? sends[sends.length - 1] : null; },
    fire: (type) => (handlers[type] || []).forEach((fn) => fn()),
  };
}

/* ------------------------------------------------------------------ */
/* helpers                                                             */
/* ------------------------------------------------------------------ */

const fails = [];
let checks = 0;
function check(cond, msg) {
  checks++;
  if (!cond) fails.push(msg);
}

function scriptOf(file) {
  const html = fs.readFileSync(file, "utf8");
  const m = html.match(/<script>([\s\S]*?)<\/script>/);
  if (!m) throw new Error("no <script> in " + file);
  return { html, js: m[1] };
}

function countSlides(html) {
  return (html.replace(/<!--[\s\S]*?-->/g, "").match(/<section class="slide/g) || []).length;
}

/* ------------------------------------------------------------------ */
/* slides                                                              */
/* ------------------------------------------------------------------ */

function testSlides(u, file) {
  const tag = u.tag + " slides";
  const { html, js } = scriptOf(file);
  const total = countSlides(html);
  check(total >= 2, tag + ": only " + total + " slide(s)");

  const p = runPage(js, { slideCount: total, expose: ["fit", "FIT_FLOOR"] });

  const want = SITE_BASE + "/" + u.rel + "/quiz";
  const qr = p.byId("qr");
  check(qr.src.includes("create-qr-code"), tag + ": no QR generated");
  const data = decodeURIComponent((qr.src.split("data=")[1] || ""));
  check(data === want, tag + ": QR points at " + JSON.stringify(data) +
                       ", expected " + want);

  check(/^#[0-9a-fA-F]{3,6}$/.test(p.cssVars["--teal"] || ""),
        tag + ": accent not applied (--teal = " + p.cssVars["--teal"] + ")");
  check(/^rgb\(/.test(p.cssVars["--teal-pale"] || ""),
        tag + ": accent tint not applied");

  check(p.byId("dots").children.length === total,
        tag + ": " + p.byId("dots").children.length + " dots for " + total + " slides");
  check(p.byId("counter").textContent === " · 1 / " + total,
        tag + ": counter starts at " + JSON.stringify(p.byId("counter").textContent));

  p.byId("dots").children[total - 1].onclick();
  check(p.byId("counter").textContent === " · " + total + " / " + total,
        tag + ": jumping to the last slide did not update the counter");
  check(p.byId("bar").style.width === "100%",
        tag + ": progress bar at the end is " + p.byId("bar").style.width);
  p.byId("next").onclick();
  check(p.byId("counter").textContent === " · " + total + " / " + total,
        tag + ": did not clamp at the last slide");

  /* --- the auto-fit maths, on synthetic heights ---
     A dense slide used to run off the bottom of the screen and nobody
     scrolls a projector, so the last lines were simply lost. fit() scales
     the content down to the space available, with a floor below which type
     stops being readable from the back of a room. */
  const fit = p.exported.fit, FLOOR = p.exported.FIT_FLOOR;
  check(typeof fit === "function", tag + ": fit() is missing");
  if (typeof fit !== "function") return;
  check(typeof FLOOR === "number" && FLOOR > 0.5 && FLOOR < 1,
        tag + ": FIT_FLOOR is " + FLOOR + ", which is not a sane floor");

  const fake = (avail, nat) => {
    const s = new El("section");
    s.clientHeight = avail;
    const inner = new El("div");
    inner.scrollHeight = nat;
    inner.classList.add("fitbox");
    s.appendChild(inner);
    return { s, inner, k: fit(s) };
  };

  let r = fake(600, 500);                       /* already fits */
  check(r.k === 1 && !r.inner.style.transform,
        tag + ": scaled a slide that already fitted (k=" + r.k + ")");

  r = fake(600, 720);                           /* 20% too tall */
  check(Math.abs(r.k - 600 / 720) < 0.001,
        tag + ": a 20%-too-tall slide scaled to " + r.k + ", expected " +
        (600 / 720).toFixed(3));
  check(/scale\(/.test(r.inner.style.transform || ""),
        tag + ": no transform applied to an overflowing slide");
  check(Math.round(parseFloat(r.inner.style.height)) === Math.round(720 * r.k),
        tag + ": height was not pinned to the scaled size, so the slide " +
        "would still scroll");

  r = fake(600, 1400);                          /* far too tall */
  check(r.k === FLOOR,
        tag + ": a very dense slide scaled to " + r.k +
        " instead of stopping at the " + FLOOR + " floor");
}

/* ------------------------------------------------------------------ */
/* quiz                                                                */
/* ------------------------------------------------------------------ */

function testQuiz(u, file) {
  const tag = u.tag + " quiz";
  const { html, js } = scriptOf(file);
  const p = runPage(js, {
    expose: ["QUESTIONS", "SECTIONS", "state", "LECTURE", "RESULTS_URL",
             "currentQ", "render", "ansOf"],
  });
  const Q = p.exported.QUESTIONS, S = p.exported.SECTIONS, st = p.exported.state;
  check(Array.isArray(Q) && Q.length > 0, tag + ": no questions");
  if (!Q || !Q.length) return;

  // intake
  const start = (name, phone, date, klass) => {
    p.byId("sName").value = name;
    p.byId("sClass").value = klass === undefined ? "Sunday 5pm" : klass;
    p.byId("sPhone").value = phone;
    p.byId("sDate").value = date;
    p.byId("intakeErr")._text = "";
    p.byId("quiz").className = "hide";
    p.byId("start").onclick();
    return { err: p.byId("intakeErr").textContent,
             started: p.byId("quiz").className === "" };
  };
  /* The page prefills the LOCAL date, which is what a student sitting in
     Cairo means by "today". toISOString() is UTC, so comparing against it
     failed this test for the ~3 hours a night between local midnight and
     UTC midnight — and would have failed CI, not the page. */
  const d = new Date();
  const localToday = d.getFullYear() + "-" +
                     String(d.getMonth() + 1).padStart(2, "0") + "-" +
                     String(d.getDate()).padStart(2, "0");
  check(p.byId("sDate").value === localToday,
        tag + ": date prefilled with " + p.byId("sDate").value +
        ", expected today (" + localToday + ")");

  /* The byline's estimate is derived, so check the number a student actually
     reads -- 45s a question, rounded up to the nearest 5 minutes. */
  const wantMins = Math.max(5, Math.ceil(Q.length * 45 / 60 / 5) * 5);
  const byline = p.byId("byline").textContent;
  check(byline.includes(Q.length + " questions"),
        tag + ": byline does not state the question count — " + byline);
  check(byline.includes("about " + wantMins + " minutes"),
        tag + ": byline reads " + JSON.stringify(byline) +
        ", expected about " + wantMins + " minutes for " + Q.length + " questions");
  check(!start("Ali", "01001234567", "2026-09-02").started,
        tag + ": a one-word name was accepted as a full name");
  check(!start("Ali Hassan", "123", "2026-09-02").started,
        tag + ": a 3-digit phone was accepted");
  check(!start("Ali Hassan", "01001234567", "").started,
        tag + ": a missing date was accepted");
  check(!start("Ali Hassan", "01001234567", "2026-09-02", "").started,
        tag + ": a missing class was accepted");
  /* the phone is optional now: a student who skips it must not be blocked */
  check(start("Ali Hassan Mohamed", "", "2026-09-02").started,
        tag + ": an empty phone was rejected, but it is optional");
  check(!start("Ali Hassan Mohamed", "123", "2026-09-02").started,
        tag + ": a 3-digit phone was accepted");
  check(start("Ali Hassan Mohamed", "01001234567", "2026-09-02").started,
        tag + ": a valid intake did not start the quiz");

  // one full attempt, deliberately wrong on the 1st and the 6th (or last)
  const wrongAt = new Set([0, Math.min(5, Q.length - 1)]);
  const shown = [], picked = {};

  for (let n = 0; n < Q.length; n++) {
    const q = p.exported.currentQ();
    shown.push(q);
    // ansOf resolves either a plain index or a fingerprint
    const right = q.o[p.exported.ansOf(q)];
    const opts = p.byId("options").children;

    check(opts.length === q.o.length,
          tag + " q" + (n + 1) + ": " + opts.length + " options, expected " + q.o.length);
    check(JSON.stringify(opts.map((o) => o.textContent).sort()) ===
          JSON.stringify(q.o.slice().sort()),
          tag + " q" + (n + 1) + ": shuffled options do not match the source");
    check(p.byId("count").textContent === "Question " + (n + 1) + " of " + Q.length,
          tag + " q" + (n + 1) + ": counter reads " + p.byId("count").textContent);
    check(p.byId("tag").textContent === S[q.s],
          tag + " q" + (n + 1) + ": wrong section label");

    /* The word help has to be on screen BEFORE the student picks, or it is
       not help. Checked here, while the options are still live. */
    const gl = p.byId("gloss");
    const glText = gl.textContent;
    if (q.v && q.v.length) {
      check(!/\bhide\b/.test(gl.className),
            tag + " q" + (n + 1) + ": the question has word help but #gloss is hidden");
      q.v.forEach(([en, ar]) => {
        check(glText.includes(en),
              tag + " q" + (n + 1) + ": gloss is missing the term " + JSON.stringify(en));
        check(glText.includes(ar),
              tag + " q" + (n + 1) + ": gloss is missing the Arabic for " + JSON.stringify(en));
      });
    } else {
      check(/\bhide\b/.test(gl.className) && glText === "",
            tag + " q" + (n + 1) + ": #gloss left over from the previous question");
    }
    /* q.ar reasons towards the answer, so it must NOT be in the pre-answer
       block — that would be an answer key printed above the options. */
    if (q.ar) {
      check(!glText.includes(q.ar),
            tag + " q" + (n + 1) + ": q.ar leaked into the pre-answer gloss");
    }

    // find the button by text, never by position — the options are shuffled
    const target = wrongAt.has(n)
      ? opts.find((o) => o.textContent !== right)
      : opts.find((o) => o.textContent === right);
    picked[n] = target.textContent;
    target.onclick();

    check(opts.find((o) => o.textContent === right).classList.contains("correct"),
          tag + " q" + (n + 1) + ": correct option not highlighted");
    if (wrongAt.has(n)) {
      check(target.classList.contains("chosen-wrong"),
            tag + " q" + (n + 1) + ": wrong pick not marked");
    }
    check(opts.every((o) => o.disabled),
          tag + " q" + (n + 1) + ": options not locked after answering");
    check(p.byId("verdict").textContent.includes(q.why),
          tag + " q" + (n + 1) + ": explanation not shown");

    p.byId("next").onclick();
  }

  check(new Set(shown.map((q) => q.q)).size === Q.length,
        tag + ": a question was asked twice or skipped");

  const expScore = Q.length - wrongAt.size;
  check(p.byId("finalScore").textContent === expScore + "/" + Q.length,
        tag + ": score shows " + p.byId("finalScore").textContent);
  check(p.byId("breakdown").children.length === S.length,
        tag + ": " + p.byId("breakdown").children.length + " breakdown rows for " +
        S.length + " sections");
  check(p.byId("wrongList").children.length === wrongAt.size,
        tag + ": " + p.byId("wrongList").children.length + " review cards, expected " +
        wrongAt.size);

  return { tag, p, Q, S, st, shown, picked, expScore, wrongAt };
}

async function checkSubmission(ctx, u) {
  if (!ctx) return;
  const { tag, p, Q, S, shown, picked, expScore, wrongAt } = ctx;
  await new Promise((r) => setImmediate(r));   // sendResult awaits the card

  const sent = p.sent;
  check(sent !== null, tag + ": nothing was submitted");
  if (!sent) return;

  const d = sent.payload;
  check(sent.opts.method === "POST", tag + ": method is " + sent.opts.method);
  check(/^https:\/\/script\.google\.com\/macros\/s\//.test(sent.url),
        tag + ": endpoint is " + sent.url);

  const want = ["lecture", "name", "class", "phone", "date", "score", "total",
                "weak", "sections", "wrongQuestions", "integrity", "image", "id"];
  want.forEach((k) => check(k in d, tag + ": payload is missing " + k));
  Object.keys(d).forEach((k) =>
    check(want.includes(k), tag + ": payload has an unexpected key " + k));

  check(d.lecture === u.label, tag + ": payload.lecture is " + d.lecture);
  check(d.name === "Ali Hassan Mohamed", tag + ": payload.name is " + d.name);
  check(d.phone === "01001234567", tag + ": payload.phone is " + d.phone);
  check(d["class"] === "Sunday 5pm", tag + ": payload.class is " + d["class"]);
  check(d.score === expScore, tag + ": payload.score is " + d.score);
  check(d.total === Q.length, tag + ": payload.total is " + d.total);
  check(Array.isArray(d.wrongQuestions) && d.wrongQuestions.length === wrongAt.size,
        tag + ": wrongQuestions has " + (d.wrongQuestions || []).length + " entries");
  check((d.wrongQuestions || []).every((w) => w.selected !== w.correct),
        tag + ": a mistake was recorded with selected === correct");
  check(d.wrongQuestions[0] && d.wrongQuestions[0].question === shown[0].q &&
        d.wrongQuestions[0].selected === picked[0],
        tag + ": the first mistake does not match what was clicked");
  check(d.sections.split(" | ").length === S.length,
        tag + ": sections summary is " + d.sections);
  check(typeof d.image === "string" && d.image.length > 0,
        tag + ": no result screenshot in the payload");
  check(typeof d.id === "string" && d.id.length > 4,
        tag + ": no submission id, so a retry would make a second row");

  // the card must actually have been drawn
  check(p.canvasText.includes("PGteach"), tag + ": result card has no header");
  check(p.canvasText.includes("Ali Hassan Mohamed"), tag + ": result card has no name");
  check(p.canvasText.some((t) => t === expScore + " / " + Q.length),
        tag + ": result card has no score");

}

function testShuffle(u, file) {
  const tag = u.tag + " quiz";
  const { js } = scriptOf(file);
  const p = runPage(js, {
    expose: ["QUESTIONS", "currentQ", "render", "state", "ansOf"] });
  const Q = p.exported.QUESTIONS;
  p.byId("sName").value = "Ali Hassan Mohamed";
  p.byId("sClass").value = "Sunday 5pm";
  p.byId("sPhone").value = "01001234567";
  p.byId("sDate").value = "2026-09-02";
  p.byId("start").onclick();

  const q = p.exported.currentQ();
  if (q.o.length > 1) {
    const slots = new Set();
    for (let t = 0; t < 400; t++) {
      p.exported.render();
      slots.add(p.byId("options").children.findIndex(
        (o) => o.textContent === q.o[p.exported.ansOf(q)]));
    }
    check(slots.size === q.o.length,
          tag + ": the correct answer only ever appeared in slot(s) [" +
          [...slots].sort().join(",") + "] of " + q.o.length);
  }

  const firsts = new Set();
  for (let t = 0; t < 200; t++) {
    p.byId("restart").onclick();
    firsts.add(p.exported.currentQ().q);
  }
  check(firsts.size > 1,
        tag + ": every attempt opened with the same question, so two students " +
        "side by side would see the same screen");
}

/* ------------------------------------------------------------------ */
/* delivery: confirmed sends, retries, the queue, the closing beacon    */
/* ------------------------------------------------------------------ */

/** Runs a full attempt and returns the page handle, for delivery tests. */
async function attempt(file, opts) {
  const { js } = scriptOf(file);
  const p = runPage(js, Object.assign({
    expose: ["QUESTIONS", "currentQ", "ansOf", "state"] }, opts));
  const Q = p.exported.QUESTIONS;

  p.byId("sName").value = "Ali Hassan Mohamed";
  p.byId("sClass").value = "Sunday 5pm";
  p.byId("sPhone").value = "01001234567";
  p.byId("sDate").value = "2026-09-02";
  p.byId("start").onclick();

  for (let n = 0; n < Q.length; n++) {
    const q = p.exported.currentQ();
    const right = q.o[p.exported.ansOf(q)];
    p.byId("options").children.find((o) => o.textContent === right).onclick();
    p.byId("next").onclick();
  }
  /* let the retry chain settle; the back-off is collapsed to ~1ms */
  await new Promise((r) => setTimeout(r, 120));
  return p;
}

async function testDelivery(u, file) {
  const tag = u.tag + " delivery";
  const QKEY = "pgteach:unsent";

  /* 1. the happy path confirms, and clears the queue */
  let p = await attempt(file, {});
  check(p.sends.length === 1, tag + ": " + p.sends.length + " request(s) for a clean send");
  check(/^Saved\./.test(p.byId("sendState").textContent),
        tag + ": status after success reads " +
        JSON.stringify(p.byId("sendState").textContent));
  check(!p.store[QKEY] || JSON.parse(p.store[QKEY]).length === 0,
        tag + ": a confirmed submission was left in the queue");

  /* 2. a duplicate reply is reported as such, not as a fresh save */
  p = await attempt(file, { reply: () => ({ ok: true, duplicate: true, row: 5 }) });
  check(/already had/.test(p.byId("sendState").textContent),
        tag + ": a duplicate reply reads " +
        JSON.stringify(p.byId("sendState").textContent));

  /* 3. THE case the old code got wrong: the endpoint answers, but with an
        error. A dropped connection is obvious; a script that ran and failed
        looks exactly like success unless the reply is actually read. */
  p = await attempt(file, { reply: () => ({ ok: false, error: "Drive denied" }) });
  check(/^Not saved/.test(p.byId("sendState").textContent),
        tag + ": the endpoint replied ok:false and the page still said " +
        JSON.stringify(p.byId("sendState").textContent));
  check(JSON.parse(p.store[QKEY] || "[]").length === 1,
        tag + ": an error reply did not leave the payload queued for retry");

  /* 3b. and it recovers if a later attempt succeeds */
  p = await attempt(file, {
    reply: (n) => (n < 3 ? { ok: false, error: "busy" } : { ok: true, row: 4 }) });
  check(/^Saved\./.test(p.byId("sendState").textContent),
        tag + ": did not recover after two error replies");

  /* 4. two dropped connections then a success */
  p = await attempt(file, { reply: (n) => (n < 3 ? null : { ok: true, row: 9 }) });
  check(p.sends.length === 3, tag + ": " + p.sends.length + " attempts, expected 3");
  check(/^Saved\./.test(p.byId("sendState").textContent),
        tag + ": did not recover after two failures — " +
        JSON.stringify(p.byId("sendState").textContent));
  const ids = new Set(p.sends.map((x) => x.payload.id));
  check(ids.size === 1, tag + ": retries used " + ids.size +
        " different ids, so the sheet would get duplicate rows");

  /* 5. an endpoint that is down: honest message, and the payload is kept */
  p = await attempt(file, { reply: () => null });
  check(p.sends.length === 3, tag + ": " + p.sends.length + " attempts before giving up");
  check(/^Not saved/.test(p.byId("sendState").textContent),
        tag + ": claimed success while failing — " +
        JSON.stringify(p.byId("sendState").textContent));
  const queued = JSON.parse(p.store[QKEY] || "[]");
  check(queued.length === 1, tag + ": " + queued.length + " item(s) kept for a later retry");
  check(queued[0] && queued[0].image === "",
        tag + ": the queued copy still carries the 340KB screenshot");

  /* 6. the page closes mid-flight: a beacon carries a slim copy */
  p.fire("pagehide");
  check(p.beacons.length === 1, tag + ": no beacon when the page closed unsent");
  if (p.beacons.length) {
    const b = JSON.parse(p.beacons[0].body);
    check(b.image === "", tag + ": the beacon body includes the screenshot, " +
          "which is past the 64KB beacon limit");
    check(b.id === p.sends[0].payload.id,
          tag + ": the beacon used a different id from the request");
  }

  /* 7. nothing is beaconed once a send is confirmed */
  p = await attempt(file, {});
  p.fire("pagehide");
  check(p.beacons.length === 0,
        tag + ": beaconed a submission that was already confirmed");

  /* 8. something left over from a previous visit goes out on load */
  const old = { id: "s-old-1", lecture: u.label, name: "Older Attempt",
                phone: "01000000000", date: "2026-09-01", score: 1, total: 1,
                weak: "none", sections: "x: 1/1", wrongQuestions: [], image: "" };
  const { js } = scriptOf(file);
  const q = runPage(js, { storage: { [QKEY]: JSON.stringify([old]) } });
  await new Promise((r) => setTimeout(r, 60));
  check(q.sends.length === 1 && q.sends[0].payload.id === "s-old-1",
        tag + ": a queued submission from an earlier visit was not retried on load");
  check(JSON.parse(q.store[QKEY] || "[]").length === 0,
        tag + ": the queue was not cleared after a successful retry");
}

/* ------------------------------------------------------------------ */

async function main() {
  const only = process.argv[2];
  /* lectureN/ and revision/chapterN/ -- the same pages; a revision builds
     its quiz link and recorded label from PAGE_PATH and PAGE_LABEL (see
     scripts/units.py) */
  const lec = fs.readdirSync(ROOT)
    .filter((d) => /^lecture\d+$/.test(d) && fs.statSync(path.join(ROOT, d)).isDirectory())
    .map((d) => parseInt(d.replace("lecture", ""), 10)).sort((a, b) => a - b)
    .map((n) => ({ num: n, rel: "lecture" + n, label: "Lecture " + n, tag: "L" + n, arg: String(n) }));
  const revDir = path.join(ROOT, "revision");
  const rev = (fs.existsSync(revDir) ? fs.readdirSync(revDir) : [])
    .filter((d) => /^chapter\d+$/.test(d) && fs.statSync(path.join(revDir, d)).isDirectory())
    .map((d) => parseInt(d.replace("chapter", ""), 10)).sort((a, b) => a - b)
    .map((n) => ({ num: n, rel: "revision/chapter" + n, label: "Chapter " + n + " Revision", tag: "R" + n, arg: "r" + n }));
  /* the whole-term revision: a revision numbered 0, at revision/all/ */
  if (fs.existsSync(path.join(revDir, "all", "slides", "index.html")))
    rev.push({ num: 0, rel: "revision/all", label: "Chapters 1-4 Revision", tag: "RA", arg: "ra" });
  const lectures = lec.concat(rev).filter((u) => !only || u.arg === String(only).toLowerCase());

  if (!lectures.length) {
    console.error("No lecture folders found" + (only ? " for " + only : ""));
    process.exit(1);
  }

  for (const u of lectures) {
    const dir = path.join(ROOT, u.rel);
    const slides = path.join(dir, "slides", "index.html");
    const quiz = path.join(dir, "quiz", "index.html");
    if (fs.existsSync(slides)) testSlides(u, slides);
    if (fs.existsSync(quiz)) {
      const ctx = testQuiz(u, quiz);
      await checkSubmission(ctx, u);
      testShuffle(u, quiz);
      await testDelivery(u, quiz);
    }
    console.log("  " + u.rel + " exercised");
  }

  console.log("");
  if (fails.length) {
    console.log("FAILED — " + fails.length + " of " + checks + " checks");
    fails.forEach((f) => console.log("  x " + f));
    process.exit(1);
  }
  const nrev = lectures.filter((u) => u.rel.startsWith("revision/")).length;
  console.log("All " + checks + " behavioural checks passed across " +
              (lectures.length - nrev) + " lecture(s)" +
              (nrev ? " and " + nrev + " revision(s)." : "."));
}

main().catch((e) => {
  console.error("harness error: " + (e && e.stack || e));
  process.exit(1);
});
