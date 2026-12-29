/**
 * PGteach — quiz results collector.
 *
 * Deploy: Extensions > Apps Script, paste this in, Deploy > New deployment >
 * Web app, "Execute as: Me", "Who has access: Anyone", then copy the /exec URL
 * into RESULTS_URL in each lectureN/quiz/index.html.
 *
 * IMPORTANT: after editing this file you must create a NEW deployment (or
 * "Manage deployments" > edit > Version: New version). Saving alone does not
 * update the live /exec URL.
 *
 * After pasting a new version, run reformatAllTabs() once from the editor to
 * apply the column widths and formatting to tabs that already exist.
 *
 * ONLINE EXAMS (see "Online exams" below) are marked here, against EXAM_KEYS.
 * EXAM_KEYS is defined ONLY in a second file of this project, ExamKeys, which
 * the teacher pastes in from lecture15/_teacher/ExamKeys.gs. It must never be
 * committed or published: the repository is public. This file holds no answers.
 */

var SHEET_ID = "1Y3jeo_5e2Q5r7fYEuTr79Pr8dPEtjmp8pVeqTJabXss";

/**
 * true  -> one tab per lecture ("Lecture 1", "Lecture 2", …), created on demand
 * false -> everything in a single "All results" tab, with a Lecture column
 *
 * USING APPSHEET? Set this to false. AppSheet binds one table to one
 * worksheet and does not discover new tabs by itself, so a tab per lecture
 * means adding a new AppSheet table every single lecture. With one tab you
 * add the table once and filter on the Lecture column. Run mergeTabsIntoOne()
 * after flipping this, to bring the existing per-lecture rows across.
 */
var ONE_TAB_PER_LECTURE = true;

/**
 * Online exams: the students' answers arrive sealed, in the Date column of the
 * exam's own tab, and only the teacher's marking page can open them. That page
 * reads them and saves its marks through this script, with a secret token of
 * which this is the SHA-256. The hash is safe to publish; the token is not.
 */
var EXAM_TOKEN_SHA256 = "c0cd55270d9e3fdf9cb0688fee1814ef351a84791ca951cdf8d4475438dc6897";

/**
 * How much of each mistake goes into the Mistakes cell.
 *
 *   "full"   question, what they chose, the right answer, the English
 *            explanation they were shown, and the Arabic one if the question
 *            has it
 *   "answers" question, what they chose, the right answer — the old behaviour
 *
 * "full" is the useful one when you are reading a single student's row: it
 * shows what they were told, not just what they got wrong. The cost is row
 * height, because a student with eight mistakes then carries forty-odd lines
 * in one cell. Note also that the explanation is the same for every student
 * who missed that question, so at class scale it repeats a lot.
 *
 * If the rows get too tall to scan, set this to "answers". Nothing else has
 * to change — the quiz sends the same payload either way.
 */
var MISTAKE_DETAIL = "full";

/**
 * The table, in order. Headers, widths, wrapping, alignment and the phone
 * text format are all derived from this, so adding a column is a one-line
 * change and nothing else needs updating.
 *   wrap:  true to wrap long text, false to clip it to the column
 *   align: left | center | right
 *   text:  true to force text format (stops Sheets eating leading zeros)
 */
var COLUMNS = [
  { header: "Submitted at",      width: 150, align: "left"   },
  { header: "Lecture",           width:  95, align: "left"   },
  { header: "Name",              width: 200, align: "left"   },
  { header: "Phone",             width: 130, align: "left",   text: true },
  { header: "Date",              width: 100, align: "center" },
  { header: "Score",             width:  65, align: "center" },
  { header: "Out of",            width:  65, align: "center" },
  { header: "Weak sections",     width: 210, align: "left",   wrap: true },
  { header: "Section breakdown", width: 300, align: "left",   wrap: true },
  { header: "Mistakes",          width: 460, align: "left",   wrap: true },
  { header: "Screenshot",        width: 120, align: "center" },
  { header: "Submission id",     width: 150, align: "left",   text: true },
  /* Appended rather than slotted in after Name on purpose: inserting a
     column mid-table would leave every existing row's data one place to
     the left of its header. Drag it where you want it in Sheets — that
     moves the data with it — and reorder COLUMNS to match. */
  { header: "Class",             width: 150, align: "left" },
  /* How the attempt was taken: one sitting, or left the page and how often.
     A browser cannot stop a student switching away, so this records it
     instead — read it next to the score, not as proof of anything. */
  { header: "How it was taken",   width: 260, align: "left", wrap: true }
];

var HEADERS   = COLUMNS.map(function (c) { return c.header; });
var PHONE_COL = HEADERS.indexOf("Phone") + 1;         // 1-based
var SHOT_COL  = HEADERS.indexOf("Screenshot") + 1;
var ID_COL    = HEADERS.indexOf("Submission id") + 1;

var INK  = "#16233F";   // header background
var LINE = "#D8DDE4";   // grid lines

/* Drive folder the result cards are filed under. Left private on purpose:
   the cards carry student names and phone numbers, so they stay visible
   only to whoever owns this script. Do not add setSharing here. */
var IMAGE_FOLDER = "PGteach quiz results";

/**
 * Bump this whenever COLUMNS or formatTab_() changes. Every tab records the
 * version it was last formatted at, and the next submission reformats any tab
 * that is behind. That is what keeps the design a rule rather than a chore:
 * nothing in the sheet is ever styled by hand, and existing tabs catch up on
 * their own without anyone running anything.
 */
var DESIGN_VERSION = 6;

/**
 * OPTIONAL, and off unless you create it. If a tab with this name exists, new
 * lecture tabs are copies of it, so anything you set up there by hand carries
 * over. Leave it alone — which is the default — and formatTab_() below is the
 * single source of the design. createTemplateTab() makes one if you ever want
 * to hand-style instead.
 */
var TEMPLATE_TAB = "Template";


function doPost(e) {
  try {
    var d = JSON.parse(e.postData.contents);
    if (d.kind === "exam") return examPost_(d);   // an online exam, not a quiz
    if (d.kind === "exam-marks") return json_(sealedMarks_(d));   // the marking page's marks
    var book = SpreadsheetApp.openById(SHEET_ID);
    var lecture = String(d.lecture || "Unknown lecture").trim();
    var sheet = getSheet_(book, lecture);

    // The page retries a submission it could not confirm, and fires a beacon
    // if it is closing mid-flight, so the same id can arrive more than once.
    // One student must still be one row.
    var seen = findById_(sheet, d.id);
    if (seen) {
      // If this copy carries the screenshot and the stored row does not
      // (a beacon strips it to fit), fill it in rather than losing it.
      if (d.image) {
        var have = String(sheet.getRange(seen, SHOT_COL).getValue() || "");
        if (!have || have.charAt(0) === "(") {
          try {
            sheet.getRange(seen, SHOT_COL)
                 .setValue(saveImage_(d.image, lecture, d.name));
          } catch (e) { /* the row is what matters */ }
        }
      }
      return json_({ ok: true, duplicate: true, tab: sheet.getName(), row: seen });
    }

    // The row matters more than the picture, so a Drive failure must not
    // cost us the submission.
    var shot = "";
    try {
      shot = saveImage_(d.image, lecture, d.name);
    } catch (imgErr) {
      shot = "(image failed: " + String(imgErr) + ")";
    }

    sheet.appendRow([
      new Date(),
      lecture,
      d.name || "",
      "",                       // phone is written below, as text
      d.date || "",
      d.score,
      d.total,
      d.weak || "",
      d.sections || "",
      formatMistakes_(d.wrongQuestions),
      shot,
      String(d.id || ""),
      d["class"] || "",
      d.integrity || ""
    ]);

    var row = sheet.getLastRow();

    // Written separately with the cell forced to text first. Through
    // appendRow, Sheets reads "01129907116" as a number and drops the zero.
    sheet.getRange(row, PHONE_COL)
         .setNumberFormat("@")
         .setValue(String(d.phone || ""));

    /* Inherit the formatting of the row above, so rows past the formatted
       margin still come out styled without another full pass. */
    if (row > 2) {
      sheet.getRange(row - 1, 1, 1, COLUMNS.length)
           .copyTo(sheet.getRange(row, 1, 1, COLUMNS.length), {formatOnly: true});
    }
    sheet.getRange(row, 1, 1, COLUMNS.length).setVerticalAlignment("top");

    return json_({ ok: true, tab: sheet.getName(), row: row, image: shot });

  } catch (err) {
    // Note: the quiz sends with mode:"no-cors", so the browser cannot read
    // this. Check the sheet, or Executions in the Apps Script editor.
    return json_({ ok: false, error: String(err) });
  }
}

function doGet(e) {
  var p = (e && e.parameter) || {};
  if (p.exam) return json_(sealedList_(p));       // the marking page asks for an exam's answers
  return ContentService.createTextOutput("Quiz results endpoint is running.");
}


/* ------------------------------------------------------------------ */
/* Online exams, sealed: list them, and keep the marks                 */
/* ------------------------------------------------------------------ */

function examTokenOk_(token) {
  var hex = Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, String(token || ""))
    .map(function (b) { return ("0" + (b & 255).toString(16)).slice(-2); }).join("");
  return hex === EXAM_TOKEN_SHA256;
}

function examTab_(title) {
  return SpreadsheetApp.openById(SHEET_ID).getSheetByName(ONE_TAB_PER_LECTURE ? String(title) : "All results");
}

/** {exam: "Chapter 4 Exam", token} -> every sealed hand-in, with its saved marks */
function sealedList_(p) {
  if (!examTokenOk_(p.token)) return { ok: false, error: "not allowed" };
  var sheet = examTab_(p.exam), out = [];
  if (sheet && sheet.getLastRow() > 1) {
    var rows = sheet.getRange(1, 1, sheet.getLastRow(), sheet.getLastColumn()).getValues(), h = rows[0];
    var lec = h.indexOf("Lecture"), text = h.indexOf("Date"), id = h.indexOf("Submission id"), mk = h.indexOf("Section breakdown");
    rows.slice(1).forEach(function (r) {
      if (String(r[lec]) !== String(p.exam) || String(r[text]).indexOf('{"pgexam"') !== 0) return;
      var m = {};
      try { m = JSON.parse(r[mk] || "{}"); } catch (e) { /* not marks */ }
      out.push({ id: String(r[id]), sealed: String(r[text]), marks: m });
    });
  }
  return { ok: true, v: 1, rows: out };
}

/** {exam, token, id, marks: {q25: [2, "why"]}, score, total}: score is "" until all are marked */
function sealedMarks_(d) {
  if (!examTokenOk_(d.token)) return { ok: false, error: "not allowed" };
  var sheet = examTab_(d.exam), row = sheet ? findById_(sheet, d.id) : 0;
  if (!row) return { ok: false, error: "no such hand-in" };
  sheet.getRange(row, HEADERS.indexOf("Section breakdown") + 1).setValue(JSON.stringify(d.marks || {}));
  sheet.getRange(row, HEADERS.indexOf("Score") + 1).setValue(d.score === undefined ? "" : d.score);
  sheet.getRange(row, HEADERS.indexOf("Out of") + 1).setValue(d.total || "");
  return { ok: true, row: row };
}


/* ------------------------------------------------------------------ */
/* Sheet plumbing                                                      */
/* ------------------------------------------------------------------ */

/** Returns the target tab, creating and formatting it the first time. */
function getSheet_(book, lecture) {
  var name = ONE_TAB_PER_LECTURE ? lecture : "All results";
  var sheet = book.getSheetByName(name);

  if (!sheet) {
    var tpl = book.getSheetByName(TEMPLATE_TAB);
    if (tpl) {
      // Duplicate the hand-styled tab, so its formatting comes along.
      sheet = tpl.copyTo(book).setName(name);
      sheet.showSheet();                       // a copy of a hidden tab is hidden
      if (sheet.getMaxRows() > 1) {            // keep the header, drop any sample rows
        sheet.getRange(2, 1, sheet.getMaxRows() - 1, sheet.getMaxColumns())
             .clearContent();
      }
      if (!isResultsTab_(sheet)) {             // template drifted from COLUMNS
        sheet.getRange(1, 1, 1, HEADERS.length).setValues([HEADERS]);
      }
    } else {
      sheet = book.insertSheet(name);
      sheet.appendRow(HEADERS);
      formatTab_(sheet);
    }
    sortTabs_(book);
  }

  if (sheet.getLastRow() === 0) {
    sheet.appendRow(HEADERS);
    formatTab_(sheet);
    stampDesign_(sheet);
  }

  ensureDesign_(sheet);
  return sheet;
}

/**
 * Reformats a tab if it has not been formatted at the current DESIGN_VERSION.
 * One tiny property read per submission; the reformat itself happens once per
 * tab per version bump. This is what makes the look self-healing.
 */
function ensureDesign_(sheet) {
  try {
    var props = PropertiesService.getScriptProperties();
    var key = "design:" + sheet.getSheetId();
    if (props.getProperty(key) === String(DESIGN_VERSION)) return;
    formatTab_(sheet);
    props.setProperty(key, String(DESIGN_VERSION));
  } catch (e) {
    // Formatting is cosmetic; never let it cost us a submission.
  }
}

function stampDesign_(sheet) {
  try {
    PropertiesService.getScriptProperties()
      .setProperty("design:" + sheet.getSheetId(), String(DESIGN_VERSION));
  } catch (e) {}
}

/**
 * Creates the hand-styled Template tab, formatted from COLUMNS as a starting
 * point. Restyle it however you like afterwards — new lecture tabs copy it.
 */
function createTemplateTab() {
  var book = SpreadsheetApp.openById(SHEET_ID);
  if (book.getSheetByName(TEMPLATE_TAB)) {
    Logger.log("'" + TEMPLATE_TAB + "' already exists. Style it by hand; new " +
               "lecture tabs will copy it as it stands.");
    return;
  }
  var tpl = book.insertSheet(TEMPLATE_TAB);
  tpl.appendRow(HEADERS);
  formatTab_(tpl);
  tpl.hideSheet();
  Logger.log("Created '" + TEMPLATE_TAB + "' (hidden). Unhide it, style it by " +
             "hand, and every new lecture tab will look like it. Run " +
             "reformatAllTabs() to push the same look onto the tabs you " +
             "already have.");
}

/**
 * Copies the Template's look onto an existing tab. Widths, frozen panes, row
 * height and cell formats transfer; banding and conditional-formatting rules
 * do not — those only come across when a tab is created as a copy.
 */
function applyTemplateFormat_(tpl, sheet) {
  var n = HEADERS.length;
  var rows = Math.max(sheet.getMaxRows(), 2);

  for (var c = 1; c <= n; c++) sheet.setColumnWidth(c, tpl.getColumnWidth(c));
  sheet.setFrozenRows(tpl.getFrozenRows());
  sheet.setFrozenColumns(tpl.getFrozenColumns());
  sheet.setRowHeight(1, tpl.getRowHeight(1));

  tpl.getRange(1, 1, 1, n).copyTo(sheet.getRange(1, 1, 1, n), {formatOnly: true});
  // a one-row source tiles down the destination
  tpl.getRange(2, 1, 1, n).copyTo(sheet.getRange(2, 1, rows - 1, n),
                                  {formatOnly: true});
}

/**
 * The whole visual treatment for a results tab. Safe to run repeatedly, and
 * safe on a tab that already holds data — it only touches formatting.
 */
function formatTab_(sheet, cols) {
  // cols: the table to format to -- the quiz table unless an exam tab passes its own
  cols = cols || COLUMNS;
  var headers = cols.map(function (c) { return c.header; });
  var nCols = cols.length;
  /* Format the rows in use plus a margin, not all 1000. At 13 columns that
     is ~2.6k cells instead of ~13k, and this runs inside a submission when
     DESIGN_VERSION changes — a student should not wait for a thousand empty
     rows to be styled. reformatAllTabs() re-extends the margin whenever it
     runs, and doPost styles each new row as it arrives. */
  var maxRows = Math.min(sheet.getMaxRows(),
                         Math.max(sheet.getLastRow(), 1) + 200);

  // Make the sheet exactly as wide as the table. Growing matters as much as
  // trimming: adding a column to COLUMNS would otherwise make setValues()
  // write past the end of an existing tab and throw.
  if (sheet.getMaxColumns() < nCols) {
    sheet.insertColumnsAfter(sheet.getMaxColumns(), nCols - sheet.getMaxColumns());
  } else if (sheet.getMaxColumns() > nCols) {
    // AppSheet reads the header row, and trailing blank headers stop it cold.
    sheet.deleteColumns(nCols + 1, sheet.getMaxColumns() - nCols);
  }

  // Header
  var head = sheet.getRange(1, 1, 1, nCols);
  head.setValues([headers])
      .setFontWeight("bold")
      .setFontColor("#ffffff")
      .setBackground(INK)
      .setVerticalAlignment("middle")
      .setHorizontalAlignment("left")
      .setWrap(false);
  sheet.setRowHeight(1, 34);
  sheet.setFrozenRows(1);
  sheet.setFrozenColumns(3);        // keep time, lecture and name in view

  // Per-column width, alignment, wrapping, number format
  cols.forEach(function (c, i) {
    var col = i + 1;
    sheet.setColumnWidth(col, c.width);

    var body = sheet.getRange(2, col, Math.max(maxRows - 1, 1), 1);
    body.setHorizontalAlignment(c.align)
        .setVerticalAlignment("top")
        .setWrap(!!c.wrap);
    if (c.text) body.setNumberFormat("@");
  });

  // Grid + zebra striping over the used range only
  var lastRow = Math.max(sheet.getLastRow(), 1);
  var used = sheet.getRange(1, 1, lastRow, nCols);
  used.setBorder(true, true, true, true, true, true, LINE,
                 SpreadsheetApp.BorderStyle.SOLID);
  used.setFontFamily("Inter").setFontSize(10);

  // applyRowBanding throws if a banding already covers the range
  sheet.getBandings().forEach(function (b) { b.remove(); });
  if (lastRow > 1) {
    used.applyRowBanding(SpreadsheetApp.BandingTheme.LIGHT_GREY, true, false);
    // banding repaints the header, so restore it
    head.setFontWeight("bold").setFontColor("#ffffff").setBackground(INK);
  }
}

/** Row number holding this submission id, or 0 if it has not arrived yet. */
function findById_(sheet, id) {
  if (!id) return 0;
  var last = sheet.getLastRow();
  if (last < 2 || ID_COL > sheet.getLastColumn()) return 0;
  var vals = sheet.getRange(2, ID_COL, last - 1, 1).getValues();
  for (var i = 0; i < vals.length; i++) {
    if (String(vals[i][0]) === String(id)) return i + 2;
  }
  return 0;
}

/** Keeps lecture tabs in numeric order: Lecture 1, Lecture 2, Lecture 10. */
function sortTabs_(book) {
  var tabs = book.getSheets().slice().sort(function (a, b) {
    return lectureNum_(a.getName()) - lectureNum_(b.getName());
  });
  for (var i = 0; i < tabs.length; i++) {
    book.setActiveSheet(tabs[i]);
    book.moveActiveSheet(i + 1);
  }
}

function lectureNum_(name) {
  var m = String(name).match(/(\d+)/);
  if (m && /Exam$/.test(String(name))) return 10000 + parseInt(m[1], 10);  // exam tabs after the rest
  return m ? parseInt(m[1], 10) : 9999;   // non-lecture tabs sink to the end
}


/* ------------------------------------------------------------------ */
/* Result screenshots                                                  */
/* ------------------------------------------------------------------ */

/**
 * Decodes the base64 PNG the quiz sends and files it in Drive.
 * Returns the file URL, or a short note when there is no image.
 */
function saveImage_(b64, lecture, name) {
  if (!b64) return "(no image)";

  var bytes = Utilities.base64Decode(b64);
  var safe = String(name || "student").replace(/[\/:*?"<>|\\]/g, " ").trim().slice(0, 60);
  var stamp = Utilities.formatDate(new Date(), Session.getScriptTimeZone(), "yyyy-MM-dd HH-mm-ss");
  var file = folder_(lecture).createFile(
    Utilities.newBlob(bytes, "image/png", lecture + " - " + safe + " - " + stamp + ".png"));

  return file.getUrl();
}

/** The per-lecture subfolder, creating both levels the first time. */
function folder_(lecture) {
  var root = pickOrCreate_(DriveApp.getRootFolder(), IMAGE_FOLDER);
  return pickOrCreate_(root, lecture);
}

function pickOrCreate_(parent, name) {
  var hits = parent.getFoldersByName(name);
  return hits.hasNext() ? hits.next() : parent.createFolder(name);
}

/**
 * wrongQuestions is an array of objects; flatten it into one readable cell.
 *
 * The quiz has always sent the explanation the student was shown -- `why`
 * in English, and `ar` in Arabic where the question has one -- and this
 * function used to drop both. It kept the cell short, but it meant that
 * looking at a mistake in the sheet told you what the student picked and
 * not what they were then told, which is the half that says whether the
 * lesson landed.
 *
 * Both are optional on purpose. Most lecture 1 questions have no `ar`, and
 * a submission that sat in the browser's retry queue from before the field
 * existed has neither -- so each line is printed only if it arrived.
 */
function formatMistakes_(list) {
  if (!list || !list.length) return "none";
  return list.map(function (w, i) {
    var out = (i + 1) + ". " + w.question +
              "\n   chose: " + w.selected +
              "\n   correct: " + w.correct;
    if (MISTAKE_DETAIL === "full") {
      if (w.why) out += "\n   why: " + w.why;
      if (w.ar)  out += "\n   بالعربي: " + w.ar;
    }
    return out;
  }).join("\n\n");
}

function json_(obj) {
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}


/* ------------------------------------------------------------------ */
/* Online exams                                                        */
/* ------------------------------------------------------------------ */

/**
 * An online chapter exam (exam/chapterN/ on the site) posts
 *   { kind: "exam", exam: "chapter4", id, name, class, mcq: {q1: "<option text>", ...},
 *     written: {q25: "<typed answer>", ...}, auto, exits, secondsAway, integrity, ... }
 *
 * The page holds no answers. The multiple-choice answers are marked HERE,
 * against EXAM_KEYS[exam].mcq -- defined only in the ExamKeys file of this
 * project, pasted by the teacher, never committed. The written answers land
 * as typed, one column each, for the teacher to mark by hand; the Total
 * fills in when the teacher enters the written mark.
 *
 * The reply says "saved" and nothing more: no mark, no key, ever.
 * A submission with no key pasted yet is still saved, marked "(no key)", so
 * nothing is lost; markAgain() re-marks those rows once the key is in.
 */
function examColumns_(key) {
  var cols = [
    { header: "Submitted at",       width: 150, align: "left" },
    { header: "Exam",               width: 120, align: "left" },
    { header: "Name",               width: 200, align: "left" },
    { header: "Class",              width: 130, align: "left" },
    { header: "MCQ mark",           width:  80, align: "center" },
    { header: "MCQ out of",         width:  80, align: "center" },
    { header: "MCQ wrong or blank", width: 220, align: "left", wrap: true }
  ];
  var written = (key && key.written) || [];
  if (!written.length) for (var i = 25; i <= 30; i++) written.push({ id: "q" + i, marks: "" });
  written.forEach(function (w) {
    cols.push({ header: w.id.toUpperCase() + (w.marks ? " (" + w.marks + " marks)" : ""), width: 320, align: "left", wrap: true });
  });
  return cols.concat([
    { header: "Written mark",       width:  90, align: "center" },
    { header: "Total",              width:  70, align: "center" },
    { header: "How it was taken",   width: 320, align: "left", wrap: true },
    { header: "Duplicate?",         width: 140, align: "left", wrap: true },
    { header: "Submission id",      width: 150, align: "left", text: true },
    { header: "MCQ answers given",  width: 320, align: "left" }
  ]);
}

/** Marks the multiple-choice part. Pure: no sheet, so it can be tested anywhere. */
function markExam_(key, d) {
  var given = (d && d.mcq) || {}, got = 0, wrong = [], blank = [];
  Object.keys(key.mcq).forEach(function (id) {
    var a = String(given[id] == null ? "" : given[id]).trim();
    if (!a) blank.push(id.toUpperCase());
    else if (a === String(key.mcq[id]).trim()) got++;
    else wrong.push(id.toUpperCase());
  });
  var note = [];
  if (wrong.length) note.push("wrong: " + wrong.join(", "));
  if (blank.length) note.push("blank: " + blank.join(", "));
  return { mark: got, outOf: Object.keys(key.mcq).length, wrong: wrong, blank: blank,
           note: note.length ? note.join("; ") : "all right" };
}

function examKey_(id) {
  return (typeof EXAM_KEYS === "object" && EXAM_KEYS && EXAM_KEYS[id]) ? EXAM_KEYS[id] : null;
}

function colLetter_(n) {
  var s = "";
  while (n > 0) { var m = (n - 1) % 26; s = String.fromCharCode(65 + m) + s; n = Math.floor((n - 1) / 26); }
  return s;
}

function examPost_(d) {
  var key = examKey_(d.exam);
  var book = SpreadsheetApp.openById(SHEET_ID);
  var title = String((key && key.title) || d.lecture || "Exam").trim();
  var cols = examColumns_(key);
  var headers = cols.map(function (c) { return c.header; });
  var sheet = book.getSheetByName(title);
  if (!sheet) {
    sheet = book.insertSheet(title);
    sheet.appendRow(headers);
    formatTab_(sheet, cols);
    sortTabs_(book);
  }
  var idCol = headers.indexOf("Submission id") + 1;

  // the page retries, and fires a beacon when closing: one student, one row
  var last = sheet.getLastRow();
  if (d.id && last > 1) {
    var ids = sheet.getRange(2, idCol, last - 1, 1).getValues();
    for (var i = 0; i < ids.length; i++) {
      if (String(ids[i][0]) === String(d.id)) return json_({ ok: true, duplicate: true, tab: sheet.getName(), row: i + 2 });
    }
  }

  // the same name already handed in: flag it, never drop it
  var dup = "";
  var norm = function (s) { return String(s || "").toLowerCase().replace(/\s+/g, " ").trim(); };
  if (last > 1) {
    var names = sheet.getRange(2, headers.indexOf("Name") + 1, last - 1, 1).getValues();
    for (var j = 0; j < names.length; j++) {
      if (norm(names[j][0]) && norm(names[j][0]) === norm(d.name)) { dup = "same name as row " + (j + 2); break; }
    }
  }

  var m = key ? markExam_(key, d) : null;
  var written = (key && key.written) ? key.written.map(function (w) { return w.id; })
                                     : Object.keys(d.written || {}).sort();
  var given = Object.keys(d.mcq || {}).map(function (id) { return id.toUpperCase() + ": " + (d.mcq[id] || "-"); }).join(" | ");
  var row = [new Date(), title, d.name || "", d["class"] || "",
             m ? m.mark : "(no key)", m ? m.outOf : "", m ? m.note : "paste ExamKeys, then run markAgain()"];
  written.forEach(function (id) { row.push(String((d.written || {})[id] || "")); });
  while (row.length < headers.indexOf("Written mark")) row.push("");
  row.push("", "", d.integrity || "", dup, String(d.id || ""), given);
  sheet.appendRow(row);

  var r = sheet.getLastRow();
  var mcqCol = colLetter_(headers.indexOf("MCQ mark") + 1), wCol = colLetter_(headers.indexOf("Written mark") + 1);
  sheet.getRange(r, headers.indexOf("Total") + 1)
       .setFormula("=IF(" + wCol + r + "=\"\",\"\"," + mcqCol + r + "+" + wCol + r + ")");
  if (r > 2) {
    sheet.getRange(r - 1, 1, 1, cols.length).copyTo(sheet.getRange(r, 1, 1, cols.length), { formatOnly: true });
  }
  sheet.getRange(r, 1, 1, cols.length).setVerticalAlignment("top");
  return json_({ ok: true, tab: sheet.getName(), row: r });     // never the mark
}

/** Run by hand: re-marks rows saved before ExamKeys was pasted ("(no key)"). */
function markAgain() {
  var book = SpreadsheetApp.openById(SHEET_ID);
  if (typeof EXAM_KEYS !== "object" || !EXAM_KEYS) { Logger.log("Paste the ExamKeys file first."); return; }
  Object.keys(EXAM_KEYS).forEach(function (id) {
    var key = EXAM_KEYS[id], sheet = book.getSheetByName(key.title);
    if (!sheet || sheet.getLastRow() < 2) return;
    var headers = sheet.getRange(1, 1, 1, sheet.getLastColumn()).getValues()[0];
    var mk = headers.indexOf("MCQ mark"), gv = headers.indexOf("MCQ answers given");
    var data = sheet.getRange(2, 1, sheet.getLastRow() - 1, headers.length).getValues();
    var fixed = 0;
    data.forEach(function (row, i) {
      if (row[mk] !== "(no key)") return;
      var mcq = {};
      String(row[gv] || "").split(" | ").forEach(function (part) {
        var k = part.indexOf(": ");
        if (k > 0) { var v = part.slice(k + 2); mcq[part.slice(0, k).toLowerCase()] = v === "-" ? "" : v; }
      });
      var m = markExam_(key, { mcq: mcq });
      sheet.getRange(i + 2, mk + 1, 1, 3).setValues([[m.mark, m.outOf, m.note]]);
      fixed++;
    });
    Logger.log(key.title + ": re-marked " + fixed + " row(s).");
  });
}

/** Run by hand after pasting ExamKeys: one TEST row in the exam tab. Delete it after. */
function testExamSubmission() {
  var key = examKey_("chapter4");
  if (!key) { Logger.log("EXAM_KEYS.chapter4 is missing: paste the ExamKeys file first."); return; }
  var mcq = {}, n = 0;
  Object.keys(key.mcq).forEach(function (id) {
    n++;
    mcq[id] = n === 1 ? "a wrong answer" : (n === 2 ? "" : key.mcq[id]);   // one wrong, one blank
  });
  var written = {};
  key.written.forEach(function (w) { written[w.id] = "Test answer for " + w.id.toUpperCase() + "."; });
  var out = doPost({ postData: { contents: JSON.stringify({
    kind: "exam", exam: "chapter4", lecture: key.title, id: "test-" + Date.now(),
    name: "TEST ROW — delete me", "class": "Test", mcq: mcq, written: written,
    integrity: "handed in by the student · time used 12:34 · exits 1 (left the page at 3:10) · away 7 s · reloads 0 · paste attempts 0 · full screen: yes"
  })}});
  Logger.log(out.getContent());
  Logger.log("Expected in the sheet: MCQ mark " + (Object.keys(key.mcq).length - 2) + " of " +
             Object.keys(key.mcq).length + ", 'wrong: Q1; blank: Q2'.");
}


/* ------------------------------------------------------------------ */
/* Run these by hand from the editor, not from the web app.           */
/* ------------------------------------------------------------------ */

/**
 * True only if row 1 is exactly this table's header row.
 *
 * Checking just A1 is not enough: the legacy "Sheet1" also begins with
 * "Submitted at" but has only the old 8 columns, and formatting it would
 * stamp the 11 new headers over data that does not match them.
 */
function isResultsTab_(sheet) {
  var have = sheet.getLastColumn();
  if (have < 3) return false;
  // Compare only the columns that exist, so a tab written before a column was
  // added still counts as ours — formatTab_ will widen it. The legacy Sheet1
  // still fails, because its second column is Name where ours is Lecture.
  var n = Math.min(have, HEADERS.length);
  var row = sheet.getRange(1, 1, 1, n).getValues()[0];
  for (var i = 0; i < n; i++) {
    if (String(row[i]).trim() !== HEADERS[i]) return false;
  }
  return true;
}

/** Re-applies widths, wrapping, borders and striping to every results tab. */
function reformatAllTabs() {
  var book = SpreadsheetApp.openById(SHEET_ID);
  var tpl = book.getSheetByName(TEMPLATE_TAB);
  var done = [], skipped = [];
  book.getSheets().forEach(function (sheet) {
    if (sheet.getName() === TEMPLATE_TAB) return;
    if (!isResultsTab_(sheet)) { skipped.push(sheet.getName()); return; }
    if (tpl) applyTemplateFormat_(tpl, sheet);
    else formatTab_(sheet);
    stampDesign_(sheet);
    done.push(sheet.getName());
  });
  if (tpl) Logger.log("Used the '" + TEMPLATE_TAB + "' tab as the source of the look.");
  Logger.log("Reformatted: " + (done.join(", ") || "nothing"));
  if (skipped.length) {
    Logger.log("Left alone (header row does not match this table): " +
               skipped.join(", ") + ". For the old 8-column Sheet1, run " +
               "migrateOldRows() instead.");
  }
}

/**
 * One-off repair: phones that were stored as numbers before the text format
 * was in place lost their leading zero, so "01129907116" reads "1129907116".
 * Only touches cells that are numeric and match an Egyptian mobile with the
 * zero missing (10 digits, starting 10/11/12/15). Everything else is listed
 * and left alone for you to look at. Run it, read the log, check the sheet.
 */
function repairPhones() {
  var book = SpreadsheetApp.openById(SHEET_ID);
  var fixed = [], odd = [];

  book.getSheets().forEach(function (sheet) {
    if (!isResultsTab_(sheet)) return;
    var last = sheet.getLastRow();
    if (last < 2) return;

    var range = sheet.getRange(2, PHONE_COL, last - 1, 1);
    var vals = range.getValues();
    range.setNumberFormat("@");

    for (var i = 0; i < vals.length; i++) {
      var v = vals[i][0];
      if (v === "" || v === null) continue;
      var digits = String(v).replace(/\D/g, "");
      if (typeof v === "number" && /^1[0125]\d{8}$/.test(digits)) {
        vals[i][0] = "0" + digits;
        fixed.push(sheet.getName() + " row " + (i + 2) + ": " + digits +
                   " -> 0" + digits);
      } else {
        vals[i][0] = String(v);
        if (digits.length !== 11 || digits.charAt(0) !== "0") {
          odd.push(sheet.getName() + " row " + (i + 2) + ": " + digits +
                   " (left as is)");
        }
      }
    }
    range.setValues(vals);
  });

  Logger.log("Repaired " + fixed.length + " phone number(s).");
  fixed.forEach(function (l) { Logger.log("  " + l); });
  if (odd.length) {
    Logger.log("Not an Egyptian mobile with a missing zero, so untouched:");
    odd.forEach(function (l) { Logger.log("  " + l); });
  }
}

/** Check the script can reach the spreadsheet. */
function testSheetAccess() {
  var book = SpreadsheetApp.openById(SHEET_ID);
  Logger.log("Spreadsheet: " + book.getName());
  Logger.log("Tabs: " + book.getSheets().map(function (s) { return s.getName(); }).join(", "));
}

/** Write one fake submission, so you can see the columns fill up. */
function testSubmission() {
  var out = doPost({ postData: { contents: JSON.stringify({
    lecture: "Lecture 1",
    name: "TEST ROW — delete me",
    phone: "01129907116",
    date: "2026-09-01",
    score: 8,
    total: 10,
    weak: "How computers work",
    sections: "How computers work: 1/2 | Programming & AI terms: 3/3",
    wrongQuestions: [{
      question: "What is the first stage in how a computer handles any task?",
      selected: "Processing",
      correct: "Input",
      why: "Everything starts with input."
    }, {
      /* second mistake carries an Arabic explanation, and a third has
         neither -- so one test row exercises all three shapes the
         Mistakes cell has to render */
      question: "Which one describes AR rather than VR?",
      selected: "Immerses the user in a virtual space generated by a computer",
      correct: "Overlays digital information on real-world images",
      why: "AR adds a digital layer on top of the real world.",
      ar: "AR بيضيف طبقة رقمية فوق الواقع. VR بيستبدل الواقع كله."
    }, {
      question: "A question queued before the explanation field existed",
      selected: "A wrong answer",
      correct: "The right answer"
    }],
    // a real 2x2 PNG, so the Drive path is exercised too
    image: "iVBORw0KGgoAAAANSUhEUgAAAAIAAAACCAIAAAD91JpzAAAAEElEQVR4nGPgq6kGIgYIBQAa5gQVqws3cwAAAABJRU5ErkJggg==",
    id: "test-" + Date.now(),
    "class": "Sunday 5pm"
  })}});
  Logger.log(out.getContent());
}

/**
 * One-off: copies the old 8-column rows from "Sheet1" into the Lecture 1 tab.
 * Those rows predate the Lecture, Mistakes and Screenshot columns, so those
 * are filled in as "(not recorded)". Phone digits already lost their leading
 * zero when Sheets stored them as numbers and cannot be recovered.
 * Run once, check the result, then delete Sheet1 yourself.
 */
function migrateOldRows() {
  var book = SpreadsheetApp.openById(SHEET_ID);
  var old = book.getSheetByName("Sheet1");
  if (!old) { Logger.log("No Sheet1 to migrate."); return; }

  var rows = old.getDataRange().getValues();
  if (rows.length < 2) { Logger.log("Sheet1 has no data rows."); return; }

  var target = getSheet_(book, "Lecture 1");
  var moved = 0;

  for (var i = 1; i < rows.length; i++) {
    var r = rows[i];
    if (!r[1] && !r[2]) continue;              // skip blank rows
    target.appendRow([
      r[0],                 // Submitted at
      "Lecture 1",
      r[1],                 // Name
      String(r[2] || ""),   // Phone
      r[3],                 // Date
      r[4],                 // Score
      r[5],                 // Out of
      r[6],                 // Weak sections
      r[7],                 // Section breakdown
      "(not recorded)",     // Mistakes — column did not exist yet
      "(not recorded)",     // Screenshot — ditto
      "",                   // Submission id — ditto
      "",                   // Class — ditto
      "(not recorded)"      // How it was taken — ditto
    ]);
    moved++;
  }
  formatTab_(target);
  Logger.log("Migrated " + moved + " row(s) into " + target.getName());
}

/**
 * One-off, for switching to ONE_TAB_PER_LECTURE = false (the AppSheet-friendly
 * layout): copies every "Lecture N" tab into a single "All results" tab.
 * The originals are left untouched — check the merge, then delete them.
 */
function mergeTabsIntoOne() {
  var book = SpreadsheetApp.openById(SHEET_ID);
  var target = book.getSheetByName("All results");
  if (!target) {
    target = book.insertSheet("All results");
    target.appendRow(HEADERS);
    formatTab_(target);
  }

  var moved = 0;
  book.getSheets().forEach(function (sheet) {
    var name = sheet.getName();
    if (name === "All results") return;
    if (!/^Lecture\s+\d+$/.test(name)) return;
    if (sheet.getRange(1, 1).getValue() !== HEADERS[0]) return;

    var rows = sheet.getDataRange().getValues().slice(1);
    rows.forEach(function (r) {
      if (!r[2] && !r[3]) return;              // no name and no phone: blank
      target.appendRow(r);
      moved++;
    });
  });

  formatTab_(target);
  Logger.log("Merged " + moved + " row(s) into 'All results'. The per-lecture " +
             "tabs were left in place — delete them once you have checked the " +
             "result, and set ONE_TAB_PER_LECTURE = false.");
}
