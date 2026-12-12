"""Verify the merged question bank against work/final.json."""
import json
import pathlib
import re
import sys

import pymupdf

ROOT = pathlib.Path(__file__).resolve().parent.parent
PDF = ROOT / "build" / "BSc_CSIT_III_Semester_Question_Bank.pdf"
D = json.load(open(ROOT / "work" / "final.json"))

DOCS = {
    "dsa": ("Data Structure and Algorithm", "CSC211"),
    "csc207": ("Numerical Method", "CSC212"),
    "csc208": ("Computer Architecture", "CSC213"),
    "csc209": ("Computer Graphics", "CSC214"),
    "stat-ii": ("Statistics II", "STA215"),
}
ORDER = ["dsa", "csc207", "csc208", "csc209", "stat-ii"]

doc = pymupdf.open(PDF)
pages = [p.get_text() for p in doc]
norm = [re.sub(r"\s+", " ", t) for t in pages]
full = " ".join(norm)


def compact(x):
    return "".join(ch for ch in x.lower() if ch.isalnum())


fullc = compact(" ".join(pages))

problems = []


def check(ok, msg):
    if not ok:
        problems.append(msg)


# ---------------------------------------------------------------- front matter
check(len(doc) >= 5, "document too short")
check("Question Bank" in pages[0] and "TRIBHUVAN UNIVERSITY" in pages[0], "cover title missing")
for s, (t, c) in DOCS.items():
    check("%s (%s)" % (t, c) in pages[0], "cover misses %s (%s)" % (t, c))
check("Compiled by Diwash Acharya" in pages[0], "cover author missing")
check("github.com/76acharyadiwash-gh" in pages[0], "cover link missing")
check(not re.search(r"Page \d+ of", pages[0]), "cover has a footer")
check("About This Question Bank" in pages[1], "disclaimer page missing")
check(not re.search(r"Page \d+ of", pages[1]), "disclaimer has a footer")

# toc
toc_text = pages[2]
check("Table of Contents" in toc_text, "TOC missing")
check("Part 1: Question Pattern Guide" not in pages[3], "TOC spills onto a second page")
toc_nums = {}
lines = [re.sub(r"\s+", " ", x).strip() for x in toc_text.split("\n")]
labels = {}
for s_, (t, c) in DOCS.items():
    labels["s-" + s_] = "%s (%s)" % (t, c)
    for un, name, hrs in D[s_]["meta"]["units"]:
        labels["u-%s-%d" % (s_, un)] = "Unit %d: %s (%d Hrs.)" % (un, name, hrs)
for key, label in labels.items():
    for idx, line in enumerate(lines):
        if label in line:
            for j in range(idx, min(idx + 3, len(lines))):
                if re.fullmatch(r"\d+", lines[j]):
                    toc_nums[key] = int(lines[j])
                    break
            break
for key, label in labels.items():
    check(key in toc_nums, "TOC entry missing: %s" % label)

# ---------------------------------------------------------------- footers
# Cover and disclaimer are unnumbered; the disclaimer is printed page 1, so
# PDF page n (n >= 2) carries printed number n - 1, i.e. index i in pages.
printed = {}
for i, t in enumerate(pages):
    m = re.search(r"Page (\d+) of (\d+)", t)
    if i in (0, 1):
        continue
    check(bool(m), "page %d has no footer" % (i + 1))
    if m:
        check(int(m.group(1)) == i, "page %d footer says %s" % (i + 1, m.group(1)))
        check(int(m.group(2)) == len(doc) - 1, "page %d total says %s" % (i + 1, m.group(2)))
        printed[i + 1] = int(m.group(1))

# footers name the right subject
bounds = doc.get_toc()
sub_pages = {}
for lvl, title, page in bounds:
    if lvl == 1 and title != "Table of Contents":
        for s, (t, c) in DOCS.items():
            if title == "%s (%s)" % (t, c):
                sub_pages[s] = page
starts = sorted(sub_pages.items(), key=lambda kv: kv[1])
for k, (s, start) in enumerate(starts):
    end = starts[k + 1][1] if k + 1 < len(starts) else len(doc) + 1
    t, c = DOCS[s]
    for i in range(start, end):
        check("%s (%s) — B.Sc. CSIT III Semester, TU" % (t, c) in pages[i - 1],
              "wrong footer on page %d (%s)" % (i, s))

# ---------------------------------------------------------------- unit starts
# Unit bookmark -> printed page; each unit must open its own page.
unit_pages = {}
current = None
for lvl, title, page in bounds:
    if lvl == 1:
        current = None
        for s_, (t_, c_) in DOCS.items():
            if title == "%s (%s)" % (t_, c_):
                current = s_
                break
    elif lvl == 3 and current:
        m = re.match(r"Unit (\d+): ", title)
        if m:
            unit_pages[(current, int(m.group(1)))] = page

for s, (t, c) in DOCS.items():
    for un, name, hrs in D[s]["meta"]["units"]:
        page = unit_pages.get((s, un))
        check(page is not None, "unit bookmark missing: %s Unit %d" % (s, un))
        if page is None:
            continue
        body = pages[page - 1]
        first = [x for x in body.split("\n") if x.strip()][0]
        check(first.startswith("Unit %d:" % un),
              "unit %d of %s does not start its page (%r)" % (un, s, first))
        check(toc_nums.get("u-%s-%d" % (s, un)) == page - 1,
              "TOC page for %s Unit %d is %s, actual %d" % (
                  s, un, toc_nums.get("u-%s-%d" % (s, un)), page - 1))
        nums = [int(x) for x in re.findall(r"(?m)^(\d+)\.\s", body)]
        check(bool(nums) and nums[0] == 1,
              "numbering in %s Unit %d starts at %s" % (s, un, nums[:1]))
    check(toc_nums.get("s-" + s) == sub_pages.get(s, -99) - 1,
          "TOC page for subject %s is %s, actual %s" % (
              s, toc_nums.get("s-" + s), sub_pages.get(s, -99) - 1))

# ---------------------------------------------------------------- question presence
def snippet(q):
    """A long alphanumeric run that survives line breaks and hyphenation."""
    cand = []
    for b in q["blocks"]:
        if b["type"] == "p":
            cand.append(b["text"])
        elif b["type"] == "list":
            cand += b["items"]
    best = ""
    for c in cand:
        c = re.sub(r"\\\(.*?\\\)", " ", c, flags=re.S)
        c = re.sub(r"\\\[.*?\\\]", " ", c, flags=re.S)
        for part in re.split(r"[^A-Za-z0-9]+", c):
            if len(part) > len(best):
                best = part
    return compact(best)[:70] if len(best) >= 25 else None

missing = 0
dups = 0
for s in ORDER:
    for q in D[s]["questions"]:
        sn = snippet(q)
        if not sn:
            continue
        n = fullc.count(sn)
        want = len(q["units"])
        if n < want:
            missing += 1
            if missing <= 8:
                problems.append("question not found %dx (%d): %s Q%s %r" % (
                    want, n, s, q["number"], sn))
        elif n > want:
            dups += 1
            if dups <= 8:
                problems.append("question found %dx, expected %d: %s Q%s %r" % (
                    want, n, s, q["number"], sn))

# ---------------------------------------------------------------- tags
tag_re = re.compile(r"\d+ marks?(?: each)?\)")
tags = tag_re.findall(full)
expected = sum(len(q["units"]) for s in ORDER for q in D[s]["questions"])
check(len(tags) == expected, "tag count %d, expected %d" % (len(tags), expected))

# ---------------------------------------------------------------- forbidden text
for bad in ["HamroCSIT", "hamrocsit", "Part 3", "Sraut", "sraut"]:
    check(bad not in full, "forbidden text present: %s" % bad)
check(not re.search(r"(?i)\b(source|credit)\s*:", full), "source/credit line present")
check(not re.search(r"https?://(?!github\.com/76acharyadiwash-gh)", full), "unexpected URL present")

# ---------------------------------------------------------------- report
print("pages:", len(doc), "| printed pages:", len(doc) - 1)
print("tags:", len(tags), "expected:", expected)
print("bookmarks:", len(bounds))
print("questions missing:", missing, "| duplicated:", dups)
if problems:
    print("\nPROBLEMS (%d):" % len(problems))
    seen = set()
    for p in problems:
        if p in seen:
            continue
        seen.add(p)
        print(" -", p)
    sys.exit(1)
print("\nAll checks passed.")
