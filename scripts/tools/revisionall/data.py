# -*- coding: utf-8 -*-
"""The whole-term revision (chapters 1-4): what each chapter must leave behind.

Nothing here is new. Every record is picked from the four chapter
revisions' own data (scripts/tools/revisionK/data.py), which in turn copy
the book's key takeaways and key terms, the exam traps, and each lesson's
exam-style question with the marking points from the lecture's answer key.
This file only chooses: for each chapter, the terms worth a flashcard, five
traps, one exam question (the one its picture explains) and its marking
points. The deck (slides.py), the booklet and the flashcards all read it.
"""
import importlib.util as _ilu, os as _os

_HERE = _os.path.dirname(_os.path.abspath(__file__))


def _chapter(k):
    spec = _ilu.spec_from_file_location("rev%d" % k, _os.path.join(_HERE, "..", "revision%d" % k, "data.py"))
    m = _ilu.module_from_spec(spec); spec.loader.exec_module(m)
    return m


R = {k: _chapter(k) for k in (1, 2, 3, 4)}

# per chapter: the unit (as the chapter revisions name it), the terms for
# the flashcards (by their name in the chapter's data), the exam question's
# lesson, and the chapter's picture (a diagram copied into content.py with
# a chapter prefix, so two charts' arrow markers cannot collide)
PLAN = [
    {"ch": 1, "unit": "Information Technology and Society", "unit_ar": "الوحدة الأولى: تكنولوجيا المعلومات والمجتمع",
     "cards": ["Moore's Law", "Cloud computing", "AI (Artificial Intelligence)", "Machine learning", "Deep learning",
               "Generative AI", "Black-box problem", "Hallucination", "Algorithmic bias", "Explainable AI (XAI)"],
     "exam": "1-2", "svg": "C1_NESTED", "svg_head": "AI, machine learning, deep learning, generative AI"},
    {"ch": 2, "unit": "Cybersecurity", "unit_ar": "الوحدة التانية: الأمن السيبراني",
     "cards": ["Common-key cryptography", "Public-key cryptography", "HTTPS", "Digital signature",
               "Multi-factor authentication", "Firewall", "VPN", "DMZ", "Defense in depth", "Risk"],
     "exam": "2-1", "svg": "C2_HANDSHAKE", "svg_head": "The three stages of HTTPS"},
    {"ch": 3, "unit": "Web Applications", "unit_ar": "الوحدة التالتة: تطبيقات الويب",
     "cards": ["Frontend", "Backend", "Database", "Client", "Server", "HTTP method", "Status code", "API",
               "Semantic HTML", "Responsive design"],
     "exam": "3-1", "svg": "C3_TIERS", "svg_head": "Three tiers, three jobs"},
    {"ch": 4, "unit": "Web and Media Design", "unit_ar": "الوحدة الرابعة: تصميم الويب والوسائط",
     "cards": ["Two-way", "Persona", "Wireframe", "Proximity", "User-centered design (UCD)", "Bounce rate",
               "Conversion rate (CVR)", "Heuristic evaluation", "PDCA cycle", "A/B testing"],
     "exam": "4-4", "svg": "C4_PDCA", "svg_head": "Plan, Do, Check, Act &#8212; again"},
]


def _traps(lessons, want=5):
    """One trap from each lesson first, then a second from the first
    lessons, until there are five: every lesson is represented."""
    out, rnd = [], 0
    while len(out) < want:
        for L in lessons:
            if rnd < len(L["traps"]) and len(out) < want:
                out.append((L["id"],) + tuple(L["traps"][rnd]))
        rnd += 1
    # a set of traps that are all false teaches "always say false": swap the
    # last one for the first true statement the chapter has
    if not any(t[2] for t in out):
        true = next((L["id"],) + tuple(t) for L in lessons for t in L["traps"] if t[1])
        out[-1] = true
    return out


CHAPTERS = []
for P in PLAN:
    d = R[P["ch"]]
    terms = {t[0]: (L["id"],) + tuple(t) for L in d.LESSONS for t in L["terms"]}
    missing = [c for c in P["cards"] if c not in terms]
    assert not missing, (P["ch"], missing)
    exam_lesson = next(L for L in d.LESSONS if L["id"] == P["exam"])
    CHAPTERS.append(dict(
        P,
        lessons=[{"id": L["id"], "title": L["title"], "remember": L["remember"], "remember_ar": L["remember_ar"]}
                 for L in d.LESSONS],
        terms=[terms[c] for c in P["cards"]],          # (lesson, term, meaning, arabic)
        traps=_traps(d.LESSONS),                        # (lesson, statement, true?, why)
        exam=dict(exam_lesson["exam"], lesson=P["exam"]),
        points=list(d.POINTS[P["exam"]]),
    ))

# "also on the exam": what the takeaways, cards and traps leave out, per
# lesson (checklist.py; from a check against the textbook and the
# assessment book, 2026-12-30)
_cspec = _ilu.spec_from_file_location("revallmore", _os.path.join(_HERE, "checklist.py"))
_cm = _ilu.module_from_spec(_cspec); _cspec.loader.exec_module(_cm)
for C in CHAPTERS:
    for L in C["lessons"]:
        L["more"] = list(_cm.MORE[L["id"]])
        assert L["more"], L["id"]
assert sorted(_cm.MORE) == sorted(L["id"] for C in CHAPTERS for L in C["lessons"])

for C in CHAPTERS:
    oks = [t[2] for t in C["traps"]]
    assert True in oks and oks.count(False) >= 2, (C["ch"], oks)

# mixed quick-fire: two from each chapter's own list
QUICK = [q for k in (1, 2, 3, 4) for q in R[k].QUICK[:2]]

# exam habits: the chapter revisions' own, one of each kind
EXAM_TIPS = [
    R[1].EXAM_TIPS[0],                      # know the definition word for word
    R[1].EXAM_TIPS[1],                      # one mark, one point
    R[1].EXAM_TIPS[2],                      # give an example
    R[4].EXAM_TIPS[3],                      # watch the order
]
