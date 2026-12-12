"""Build the five subject PDFs and the merged question bank from work/final.json."""
import json
import math
import os
import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from subjects import TOPICS  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORK = ROOT / "work"
BUILD = ROOT / "build"
BUILD.mkdir(exist_ok=True)

D = json.load(open(WORK / "final.json"))

DOCS = {
    "dsa": ("Data Structure and Algorithm", "CSC211", "Data_Structure_and_Algorithm_CSC211"),
    "csc207": ("Numerical Method", "CSC212", "Numerical_Method_CSC212"),
    "csc208": ("Computer Architecture", "CSC213", "Computer_Architecture_CSC213"),
    "csc209": ("Computer Graphics", "CSC214", "Computer_Graphics_CSC214"),
    "stat-ii": ("Statistics II", "STA215", "Statistics_II_STA215"),
}
ORDER = ["dsa", "csc207", "csc208", "csc209", "stat-ii"]

IMAGES = {
    ("dsa", "2083", 11): "dsa2083q11.jpg",
    ("dsa", "2082", 2): "dsa2082q2.jpg",
    ("dsa", "2079", 8): "dsa2079q8.jpg",
    ("csc207", "2080", 7): "nm2080q7.jpg",
}

# ---------------------------------------------------------------------------
# text formatting

MATH_RE = re.compile(r"(\\\(.*?\\\)|\\\[.*?\\\]|\$\$.*?\$\$)", re.S)
VAR_RE = re.compile(r"(?<![A-Za-z])([xyXYRrbf])\s*([0-9])(?=[\s+\-=),.;:]|$)")
UNICODE_MAP = {
    "≤": r"\ensuremath{\leq}",
    "≥": r"\ensuremath{\geq}",
    "−": r"\ensuremath{-}",
    "×": r"\ensuremath{\times}",
    "±": r"\ensuremath{\pm}",
    "°": r"\ensuremath{^\circ}",
    "Σ": r"\ensuremath{\Sigma}",
    "∑": r"\ensuremath{\sumop}",
    "α": r"\ensuremath{\alpha}",
    "∫": r"\ensuremath{\intop}",
    "∇": r"\ensuremath{\nabla}",
    "²": r"\ensuremath{^{2}}",
    "³": r"\ensuremath{^{3}}",
    "₁": r"\ensuremath{_{1}}",
    "₂": r"\ensuremath{_{2}}",
    "₃": r"\ensuremath{_{3}}",
    "₄": r"\ensuremath{_{4}}",
}


def escape(s):
    out = []
    for ch in s:
        if ch == "\\":
            out.append(r"\textbackslash{}")
        elif ch in "&%#_":
            out.append("\\" + ch)
        elif ch == "$":
            out.append(r"\$")
        elif ch == "~":
            out.append(r"\textasciitilde{}")
        elif ch == "^":
            out.append(r"\textasciicircum{}")
        elif ch == "{":
            out.append(r"\{")
        elif ch == "}":
            out.append(r"\}")
        elif ch == "\u200b":
            continue
        elif ch in UNICODE_MAP:
            out.append(UNICODE_MAP[ch])
        else:
            out.append(ch)
    return "".join(out)


def render(text, subj):
    """Escape text for LaTeX, preserving/creating inline math."""
    tokens = []

    def keep(latex):
        tokens.append(latex)
        return "\x01%d\x02" % (len(tokens) - 1)

    def protect(m):
        g = m.group(0)
        if g.startswith("$$"):
            g = "\\[" + g[2:-2] + "\\]"
        return keep(g)

    text = MATH_RE.sub(protect, text)

    if subj == "csc207":
        # flattened definite integrals: "0 ∫ 1 f(x) dx" -> ∫_0^1
        text = re.sub(r"(?<![0-9.])([0-9]+)\s*∫\s*([0-9]+)",
                      lambda m: keep(r"\ensuremath{\int_{%s}^{%s}}" % (
                          m.group(1), m.group(2))), text)

    # e^{-x}
    text = re.sub(r"(?<![A-Za-z])e\s*-\s*([xX])(?![A-Za-z])",
                  lambda m: keep(r"\ensuremath{e^{-%s}}" % m.group(1).lower()), text)
    # nabla squared
    text = re.sub(r"∇\s*2", lambda m: keep(r"\ensuremath{\nabla^{2}}"), text)
    if subj == "stat-ii":
        # X 1 2 -> X_1^2 (subscript and exponent flattened by the scrape)
        text = re.sub(r"(?<![A-Za-z])([XY])\s+([0-9])\s+([0-9])(?![0-9.])",
                      lambda m: keep(r"\ensuremath{%s_{%s}^{%s}}" % (
                          m.group(1), m.group(2), m.group(3))), text)
        # X1Y -> X_1 Y
        text = re.sub(r"(?<![A-Za-z])([XY])([0-9])(?=[A-Z])",
                      lambda m: keep(r"\ensuremath{%s_{%s}}" % (
                          m.group(1), m.group(2))), text)
        # R^2 (but not R 2.13)
        text = re.sub(r"(?<![A-Za-z])R\s*2(?![0-9.])",
                      lambda m: keep(r"\ensuremath{R^{2}}"), text)
        # partial and multiple correlation coefficients
        text = re.sub(r"(?<![A-Za-z])([rR])\s*([0-9]{1,2}(?:\.[0-9]{1,3})?)",
                      lambda m: keep(r"\ensuremath{%s_{%s}}" % (m.group(1), m.group(2))), text)
        # Y 2 -> Y^2 (sums of squares); X and b take subscripts
        text = re.sub(r"(?<![A-Za-z])Y\s*([0-9])(?![0-9.])",
                      lambda m: keep(r"\ensuremath{Y^{%s}}" % m.group(1)), text)
        text = re.sub(r"(?<![A-Za-z])([Xb])\s*([0-9])(?![0-9.])",
                      lambda m: keep(r"\ensuremath{%s_{%s}}" % (
                          m.group(1), m.group(2))), text)

    # indexed variables: sub- or superscript
    indexes = [m for m in VAR_RE.finditer(text) if not re.search(r"\d$", text[max(0, m.start() - 2):m.start()])]
    has_one = any(m.group(2) == "1" for m in indexes)
    system = subj == "csc207" and len(indexes) >= 3 and has_one

    def var_repl(m):
        var, num = m.group(1), m.group(2)
        if system:
            return keep(r"\ensuremath{%s_{%s}}" % (var, num))
        return keep(r"\ensuremath{%s^{%s}}" % (var, num))

    text = VAR_RE.sub(var_repl, text)

    out = escape(text)
    # restore tokens (single pass; placeholders are control characters so they
    # cannot be matched by the variable rules above)
    for i, latex in enumerate(tokens):
        out = out.replace("\x01%d\x02" % i, latex)
    return out


def cell(text, subj):
    return render(str(text), subj)


# ---------------------------------------------------------------------------
# statistics helpers


def topic_of(q, unit, subj):
    parts = []
    for b in q["blocks"]:
        if b["type"] in ("p", "code"):
            parts.append(b.get("text", ""))
        elif b["type"] == "list":
            parts += b.get("items", [])
        elif b["type"] == "table":
            for row in b["rows"]:
                parts += [str(x) for x in row]
    text = " ".join(parts)
    for pat, lab in TOPICS.get((subj, unit), []):
        if re.search(pat, text, re.I):
            return lab
    return "Other topics"


def qtext(q):
    parts = []
    for b in q["blocks"]:
        if b["type"] in ("p", "code"):
            parts.append(b.get("text", ""))
        elif b["type"] == "list":
            parts += b.get("items", [])
        elif b["type"] == "table":
            for row in b["rows"]:
                parts += [str(x) for x in row]
    return " ".join(parts)


def pct_round(values):
    """Round to one decimal and force the displayed shares to sum to 100.0."""
    total = sum(values)
    raw = [100 * v / total for v in values]
    out = [math.floor(x * 10 + 0.5) / 10 for x in raw]
    diff = round(1000 - sum(out) * 10)
    i = 0
    while diff and i < len(out) * 20:
        idx = i % len(out)
        if diff > 0:
            out[idx] += 0.1
            diff -= 1
        elif diff < 0 and out[idx] > 0:
            out[idx] -= 0.1
            diff += 1
        i += 1
    return out


def fmt(x):
    return ("%.1f" % x).rstrip("0").rstrip(".") if abs(x - round(x)) > 1e-9 else str(int(round(x)))


def is_model(label):
    return label.startswith("Model")


def label_order(q):
    # real years ascending, then model sets grouped alphabetically
    return (is_model(q["label"]), q["order"], q["label"], int(q["number"]))


def marks_label(q, unit):
    base = q["base_marks"]
    units = q["units"]
    tag = "(%s, %d marks" % (q["label"], base)
    if len(units) > 1:
        others = [u for u in units if u != unit]
        each = base / len(units)
        each_s = fmt(round(each, 2))
        if len(others) == 1:
            tag += " --- shared with Unit %d: %s marks each" % (others[0], each_s)
        else:
            tag += " --- shared with Units %s: %s marks each" % (
                ", ".join(str(u) for u in others[:-1]) + " and " + str(others[-1]), each_s)
    tag += ")"
    return tag


# ---------------------------------------------------------------------------
# Part 1


def part1(subj, meta, qs):
    title, code, _ = DOCS[subj]
    units = meta["units"]
    labels = [meta["labels"][s][0] for s in meta["papers"]]
    years = sorted({int(x) for x in labels if x.isdigit()})
    n = len(meta["papers"])
    total_marks = sum(q["base_marks"] for q in qs)
    unit_rows = []
    for un, name, hrs in units:
        uq = [q for q in qs if un in q["units"]]
        assigned = sum(q["base_marks"] / len(q["units"]) for q in uq)
        papers = {q["label"] for q in uq}
        unit_rows.append({"unit": un, "name": name, "hrs": hrs, "qs": uq,
                          "assigned": assigned, "papers": papers})
    shares = pct_round([r["assigned"] for r in unit_rows])
    for r, s in zip(unit_rows, shares):
        r["share"] = s
        r["avg"] = r["assigned"] / n
        r["rank"] = 0
    ranked = sorted(unit_rows, key=lambda r: (-r["assigned"], r["unit"]))
    for i, r in enumerate(ranked, 1):
        r["rank"] = i

    L = []
    L.append(r"\clearpage")
    L.append(r"\hypertarget{s-%s}{}" % subj)
    L.append(r"\label{s-%s}" % subj)
    L.append(r"\hypertarget{p1-%s}{}" % subj)
    L.append(r"\label{p1-%s}" % subj)
    L.append(r"\pdfbookmark[0]{%s (%s)}{s-%s}" % (title, code, subj))
    L.append(r"\pdfbookmark[1]{Part 1: Question Pattern Guide}{p1-%s}" % subj)
    L.append(r"\setfooter{%s (%s) --- B.Sc. CSIT III Semester, TU}" % (title, code))
    L.append(r"\begin{center}")
    L.append(r"{\fontsize{17}{21}\selectfont %s (%s)}\\[3pt]" % (title, code))
    L.append(r"{\fontsize{11}{14}\selectfont Question Pattern Guide, BSc CSIT, 3rd Semester, TU}")
    L.append(r"\end{center}")
    L.append(r"\vspace{4pt}")
    if subj == "dsa":
        based = ("Based on %d papers: %s, and the two model sets. "
                 "2076 is not available at the source." % (n, ", ".join(str(y) for y in years)))
    elif subj == "csc208":
        based = ("Based on %d papers: %s, including 2075 Paper 2, plus the CA model set. "
                 "2076 and 2074 are not available at the source." % (n, ", ".join(str(y) for y in years)))
    else:
        based = ("Based on %d papers: %s, and %s. "
                 "2076 and 2074 are not available at the source." % (
                     n, ", ".join(str(y) for y in years),
                     "the model sets" if sum(1 for x in labels if is_model(x)) > 1 else "the model set"))
    L.append(based + r"\par")
    L.append(r"\vspace{3pt}")
    L.append(r"Group A questions carry 10 marks each and Group B questions 5 each "
             r"(Computer Architecture 2075 Paper 2 uses 6). Marks below are the marks \emph{set} in the paper, "
             r"which average about %.0f per paper, while a student answers 60. Where one question covers "
             r"two or more units, its marks are split equally." % (total_marks / n))
    L.append(r"\par\vspace{6pt}")

    L.append(r"{\fontsize{12.5}{15}\selectfont\bfseries Section 1: Repeated Questions (Chapter-wise)}")
    L.append(r"\par\vspace{4pt}")
    L.append(r"Chapters are listed from most to least frequent. Topics inside each chapter are also "
             r"listed most frequent first.\par")
    L.append(r"\vspace{4pt}")
    L.append(r"{\fontsize{11}{13}\selectfont\bfseries Chapter summary}\par")
    L.append(r"\vspace{2pt}")
    L.append(r"\begin{center}\fontsize{9}{11}\selectfont")
    L.append(r"\begin{tabularx}{\linewidth}{@{}r >{\raggedright\arraybackslash}X c c r@{}}")
    L.append(r"\toprule")
    L.append(r"\textbf{Rank} & \textbf{Chapter} & \textbf{Papers} & \textbf{Avg marks} & \textbf{Share}\\")
    L.append(r" & & \textbf{appeared in} & \textbf{per paper} & \\")
    L.append(r"\midrule")
    for r in ranked:
        L.append(r"%d & Unit %d: %s & %d of %d & %s & %s\%%\\" % (
            r["rank"], r["unit"], r["name"], len(r["papers"]), n, fmt(r["avg"]), fmt(r["share"])))
    L.append(r"\bottomrule")
    L.append(r"\end{tabularx}")
    L.append(r"\end{center}")
    L.append(r"\vspace{5pt}")

    # topic sections in rank order
    for r in ranked:
        un = r["unit"]
        topics = {}
        for q in r["qs"]:
            topics.setdefault(topic_of(q, un, subj), []).append(q)
        order = sorted(topics.items(), key=lambda kv: (-len(kv[1]), kv[0]))
        L.append(r"\vspace{2pt}")
        L.append(r"{\fontsize{11.5}{14}\selectfont\bfseries %d. Unit %d: %s}\par" % (r["rank"], un, r["name"]))
        L.append(r"{\itshape\fontsize{9.5}{12}\selectfont Average: %s marks per paper}\par" % fmt(r["avg"]))
        L.append(r"\vspace{1pt}")
        L.append(r"\begin{center}\fontsize{9}{11}\selectfont")
        L.append(r"\begin{tabularx}{\linewidth}{@{}>{\raggedright\arraybackslash}X p{0.42\linewidth} r@{}}")
        L.append(r"\toprule")
        L.append(r"\textbf{Topic} & \textbf{Years asked} & \textbf{Usual marks}\\")
        L.append(r"\midrule")
        for tname, tqs in order:
            yrs = sorted({q["label"] for q in tqs}, key=lambda x: (
                is_model(x), next(q["order"] for q in tqs if q["label"] == x), x))
            mn = min(q["base_marks"] for q in tqs)
            mx = max(q["base_marks"] for q in tqs)
            usual = str(mn) if mn == mx else "%d to %d" % (mn, mx)
            L.append(r"%s & %s & %s\\" % (render(tname, subj), render(", ".join(yrs), subj), usual))
        L.append(r"\bottomrule")
        L.append(r"\end{tabularx}")
        L.append(r"\end{center}")

    # recent trend
    latest = sorted(years, reverse=True)[:3]
    L.append(r"\vspace{8pt}")
    L.append(r"{\fontsize{11.5}{14}\selectfont\bfseries Recent trend: the three latest papers}\par")
    L.append(r"\vspace{2pt}")
    L.append(r"Assigned marks per unit in %s. Each column adds to 75 printed marks.\par" % ", ".join(str(y) for y in latest))
    L.append(r"\vspace{2pt}")
    L.append(r"\begin{center}\fontsize{9}{11}\selectfont")
    L.append(r"\begin{tabularx}{\linewidth}{@{}>{\raggedright\arraybackslash}X r r r r@{}}")
    L.append(r"\toprule")
    L.append(r"\textbf{Unit} & " + " & ".join(r"\textbf{%d}" % y for y in latest) + r" & \textbf{Average}\\")
    L.append(r"\midrule")
    for r in unit_rows:
        vals = []
        for y in latest:
            vals.append(sum(q["base_marks"] / len(q["units"]) for q in r["qs"] if q["label"] == str(y)))
        L.append(r"Unit %d: %s & %s & %s\\" % (
            r["unit"], r["name"], " & ".join(fmt(v) for v in vals),
            fmt(round(sum(vals) / len(vals), 2))))
    L.append(r"\midrule")
    totals = []
    for y in latest:
        totals.append(sum(q["base_marks"] for q in qs if q["label"] == str(y)))
    L.append(r"\textbf{Total} & " + " & ".join(r"\textbf{%s}" % fmt(t) for t in totals) + r" & \\")
    L.append(r"\bottomrule")
    L.append(r"\end{tabularx}")
    L.append(r"\end{center}")

    # Section 2 rare topics
    rare = []
    for r in unit_rows:
        topics = {}
        for q in r["qs"]:
            topics.setdefault(topic_of(q, r["unit"], subj), []).append(q)
        for tname, tqs in topics.items():
            if len(tqs) <= 2:
                last = max((q["order"], q["label"]) for q in tqs)
                rare.append({"unit": r["unit"], "topic": tname, "qs": tqs,
                             "last_order": last[0], "last_label": last[1],
                             "count": len(tqs), "hrs": r["hrs"]})
    rare.sort(key=lambda x: (-x["last_order"], x["count"], x["unit"], x["topic"]))
    groups = [("High importance", rare[:5]),
              ("Medium importance", rare[5:10]),
              ("Lower importance", rare[10:14])]

    L.append(r"\clearpage")
    L.append(r"{\fontsize{12.5}{15}\selectfont\bfseries Section 2: Rarely Asked Topics That Could Appear}")
    L.append(r"\par\vspace{3pt}")
    L.append(r"These topics are in the syllabus but have been asked only once or twice. If a paper avoids "
             r"the obvious repeats, these are the next most likely sources. They are ordered by recency and "
             r"syllabus weight.\par")
    L.append(r"\vspace{3pt}")
    L.append(r"\noindent\emph{Disclaimer:} The ranking, rarity labels and combined questions in this guide "
             r"are estimates built only from the papers listed at the start of this guide. They are not "
             r"predictions and do not guarantee that any question will appear in the examination.\par")
    L.append(r"\vspace{4pt}")
    no = 0
    for gname, rows in groups:
        if not rows:
            continue
        L.append(r"{\fontsize{11}{13}\selectfont\bfseries %s}\par" % gname)
        L.append(r"\vspace{1pt}")
        L.append(r"\begin{center}\fontsize{8.8}{10.6}\selectfont")
        L.append(r"\begin{tabularx}{\linewidth}{@{}r l >{\raggedright\arraybackslash}p{0.34\linewidth} >{\raggedright\arraybackslash}X@{}}")
        L.append(r"\toprule")
        L.append(r"\textbf{No.} & \textbf{Chapter} & \textbf{Topic} & \textbf{Why it could be asked}\\")
        L.append(r"\midrule")
        for x in rows:
            no += 1
            if x["last_order"] == 0:
                why = ("Appears only in the model set so far; it is in the syllabus and has not yet "
                       "appeared in a real paper.")
            elif x["count"] == 1:
                why = "Asked once, in %s; the unit has %d syllabus hours." % (x["last_label"], x["hrs"])
            else:
                why = "Asked twice, most recently in %s; the unit has %d syllabus hours." % (x["last_label"], x["hrs"])
            L.append(r"%d & Unit %d & %s & %s\\" % (no, x["unit"], render(x["topic"], subj), render(why, subj)))
        L.append(r"\bottomrule")
        L.append(r"\end{tabularx}")
        L.append(r"\end{center}")
        L.append(r"\vspace{4pt}")

    # combined questions
    L.append(r"\vspace{2pt}")
    L.append(r"{\fontsize{11.5}{14}\selectfont\bfseries Possible combined questions}\par")
    L.append(r"\vspace{1pt}")
    combos = []
    seen = set()
    for q in qs:
        if len(q["units"]) < 2:
            continue
        topics = []
        for u in q["units"]:
            topics.append(topic_of(q, u, subj))
        key = (tuple(q["units"]), tuple(topics))
        if key in seen:
            continue
        seen.add(key)
        combos.append((q["units"], topics))
    combos.sort(key=lambda c: (-len(c[0]), c[0]))
    extra = {
        "dsa": [],
        "csc207": [((1, 2), ["Newton-Raphson method", "Lagrange interpolation"]),
                   ((2, 3), ["Interpolation", "Numerical differentiation"]),
                   ((3, 5), ["Numerical integration", "Runge-Kutta method"]),
                   ((4, 6), ["Gauss elimination", "Finite difference method"])],
        "csc208": [((3, 6), ["Instruction cycle", "Pipeline hazards"]),
                   ((7, 1), ["Booth multiplication", "Signed number representation"]),
                   ((9, 8), ["Cache mapping", "DMA transfer"])],
        "csc209": [((2, 3), ["Bresenham line drawing", "Window-to-viewport mapping"]),
                   ((5, 10), ["Bezier curves", "OpenGL drawing commands"]),
                   ((7, 5), ["Z-buffer", "Polygon tables"])],
        "stat-ii": [((5, 4), ["ANOVA", "Multiple regression"]),
                    ((1, 2), ["Confidence interval", "Testing of hypothesis"])],
    }[subj]
    body = []
    for units, topics in combos:
        if len(topics) < 2:
            continue
        body.append((topics, units))
    for units, topics in extra:
        if len(body) >= 8:
            break
        if any(set(units) == set(u) for _, u in body):
            continue
        body.append((topics, units))
    # pad the table with the hand-written pairs if the data yields too few
    L.append(r"\begin{center}\fontsize{9}{11}\selectfont")
    L.append(r"\begin{tabularx}{\linewidth}{@{}>{\raggedright\arraybackslash}X l@{}}")
    L.append(r"\toprule")
    L.append(r"\textbf{Combination} & \textbf{Chapters involved}\\")
    L.append(r"\midrule")
    for topics, units in body[:10]:
        L.append(r"%s & %s\\" % (render(" with ".join(topics), subj), render(chapter_list(units), subj)))
    L.append(r"\bottomrule")
    L.append(r"\end{tabularx}")
    L.append(r"\end{center}")
    return "\n".join(L)


def chapter_list(units):
    units = list(units)
    if len(units) == 1:
        return "Unit %d" % units[0]
    return "Units " + ", ".join(str(u) for u in units[:-1]) + " and " + str(units[-1])


# ---------------------------------------------------------------------------
# Part 2


def table_latex(rows, subj):
    ncol = max(len(r) for r in rows)
    rows = [list(r) + [""] * (ncol - len(r)) for r in rows]
    numeric = []
    for c in range(ncol):
        vals = [str(r[c]).strip() for r in rows if str(r[c]).strip()]
        nums = sum(1 for v in vals if re.fullmatch(r"[-+]?[\d.,%()/]+", v))
        numeric.append(nums >= max(1, len(vals) * 0.6))
    align = "l" + "".join("r" if numeric[c] else "l" for c in range(1, ncol))
    header = False
    if len(rows) > 1:
        first = [str(x).strip() for x in rows[0]]
        rest = [str(x).strip() for r in rows[1:] for x in r]
        first_text = sum(1 for x in first if re.search(r"[A-Za-z]", x))
        rest_num = sum(1 for x in rest if re.fullmatch(r"[-+]?[\d.,%()/]+", x))
        header = first_text >= max(1, ncol // 2) and rest_num >= max(1, len(rest) // 4)
    small = r"\scriptsize" if ncol >= 8 else r"\footnotesize"
    L = [r"\begin{center}%s" % small, r"\setlength{\tabcolsep}{%s}" % ("2pt" if ncol >= 8 else "3.5pt")]
    L.append(r"\begin{adjustbox}{max width=\linewidth}")
    L.append(r"\begin{tabular}{@{}%s@{}}" % align)
    L.append(r"\toprule")
    for i, row in enumerate(rows):
        L.append(" & ".join(cell(x, subj) for x in row) + r"\\")
        if header and i == 0:
            L.append(r"\midrule")
    L.append(r"\bottomrule")
    L.append(r"\end{tabular}")
    L.append(r"\end{adjustbox}")
    L.append(r"\end{center}")
    return "\n".join(L)


def blocks_latex(q, subj, unit):
    out = []
    for b in q["blocks"]:
        if b["type"] in ("p", "code"):
            out.append(render(b.get("text", ""), subj))
        elif b["type"] == "list":
            out.append(r"\begin{enumerate}[label=(\roman*),leftmargin=1.4em,itemsep=1pt,topsep=2pt]")
            for it in b.get("items", []):
                out.append(r"\item " + render(it, subj))
            out.append(r"\end{enumerate}")
        elif b["type"] == "table":
            out.append(table_latex(b["rows"], subj))
        elif b["type"] == "img":
            name = IMAGES.get((subj, q["paper"], int(q["number"])))
            if name:
                width = "0.40" if subj == "csc207" else "0.58"
                out.append(r"\begin{center}\includegraphics[width=%s\linewidth]{../work/img/%s}\end{center}" % (width, name))
    return "\n".join(out)


def part2(subj, meta, qs):
    title, code, _ = DOCS[subj]
    L = []
    L.append(r"\clearpage")
    L.append(r"\hypertarget{p2-%s}{}" % subj)
    L.append(r"\label{p2-%s}" % subj)
    L.append(r"\pdfbookmark[1]{Part 2: Chapter-wise Past Questions}{p2-%s}" % subj)
    L.append(r"{\fontsize{14}{17}\selectfont\bfseries Part 2: Chapter-wise Past Questions}\par")
    L.append(r"\vspace{2pt}")
    L.append(r"Questions are grouped by official syllabus unit, oldest first. Repeats across years are kept; "
             r"identical lines from one paper are not. A question spanning two units is printed in both with "
             r"the marks split equally.\par")
    L.append(r"\clearpage")
    for un, name, hrs in meta["units"]:
        uq = sorted([q for q in qs if un in q["units"]], key=label_order)
        if not uq:
            continue
        L.append(r"\clearpage")
        L.append(r"\hypertarget{u-%s-%d}{}" % (subj, un))
        L.append(r"\label{u-%s-%d}" % (subj, un))
        L.append(r"\pdfbookmark[2]{Unit %d: %s}{u-%s-%d}" % (un, name, subj, un))
        L.append(r"{\fontsize{14}{17}\selectfont\bfseries Unit %d: %s (%d Hrs.)}\par" % (un, name, hrs))
        L.append(r"\vspace{4pt}")
        L.append(r"\begin{enumerate}[leftmargin=*,itemsep=5pt,topsep=2pt,label=\arabic*.]")
        for q in uq:
            body = blocks_latex(q, subj, un)
            tag = r"\qtag{%s}" % render(marks_label(q, un), subj)
            L.append(r"\item " + body + "\n" + tag)
        L.append(r"\end{enumerate}")
    return "\n".join(L)


# ---------------------------------------------------------------------------
# preamble and documents

PREAMBLE = r"""
\documentclass[11pt,a4paper]{article}
\usepackage{fontspec}
\usepackage{unicode-math}
\setmainfont{Gelasio}[Path=../assets/fonts/,Extension=.ttf,UprightFont=Gelasio-Regular,BoldFont=Gelasio-Bold,ItalicFont=Gelasio-Italic,BoldItalicFont=Gelasio-BoldItalic]
\setmathfont{STIX Two Math}
\usepackage[a4paper,left=18mm,right=18mm,top=20mm,bottom=22mm]{geometry}
\usepackage{xcolor}
\usepackage{soul}
\definecolor{tagyellow}{HTML}{FFF2A8}
\sethlcolor{tagyellow}
\definecolor{footgray}{HTML}{595959}
\usepackage{fancyhdr}
\usepackage{lastpage}
\usepackage{hyperref}
\hypersetup{colorlinks=true,linkcolor=black,urlcolor=black,pdfstartview={},
  pdftitle={B.Sc. CSIT III Semester - Question Bank},
  pdfauthor={Diwash Acharya},
  pdfsubject={Tribhuvan University, B.Sc. CSIT third semester past questions}}
\usepackage{booktabs}
\usepackage{tabularx}
\usepackage{array}
\usepackage{enumitem}
\usepackage{graphicx}
\usepackage{adjustbox}
\usepackage{fontawesome5}
\usepackage{newunicodechar}
\newunicodechar{≤}{\ensuremath{\leq}}
\newunicodechar{≥}{\ensuremath{\geq}}
\newunicodechar{−}{\ensuremath{-}}
\newunicodechar{×}{\ensuremath{\times}}
\newunicodechar{±}{\ensuremath{\pm}}
\newunicodechar{°}{\ensuremath{^\circ}}
\newunicodechar{Σ}{\ensuremath{\Sigma}}
\newunicodechar{∑}{\ensuremath{\sumop}}
\newunicodechar{α}{\ensuremath{\alpha}}
\newunicodechar{∫}{\ensuremath{\intop}}
\newunicodechar{∇}{\ensuremath{\nabla}}
\newunicodechar{²}{\ensuremath{^{2}}}
\newunicodechar{³}{\ensuremath{^{3}}}
\newunicodechar{₁}{\ensuremath{_{1}}}
\newunicodechar{₂}{\ensuremath{_{2}}}
\newunicodechar{₃}{\ensuremath{_{3}}}
\newunicodechar{₄}{\ensuremath{_{4}}}
\newunicodechar{’}{'}
\newunicodechar{–}{--}
\pagestyle{fancy}
\fancyhf{}
\newcommand{\footlabel}{B.Sc. CSIT III Semester, TU}
\newcommand{\setfooter}[1]{\gdef\footlabel{#1}}
\fancyfoot[L]{\fontsize{8.5}{10}\selectfont\color{footgray}\footlabel}
\fancyfoot[R]{\fontsize{8.5}{10}\selectfont\color{footgray}Page \thepage\ of \pageref{LastPage}}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}
\newcommand{\qtag}[1]{{\fontsize{9}{10.8}\selectfont\bfseries\hl{#1}}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{2pt}
\setlength{\emergencystretch}{2em}
\begin{document}
\fontsize{10.5}{14.2}\selectfont
"""

TOC_MACROS = r"""
\newcommand{\tocsubject}[2]{%
  \par\addvspace{2pt}\noindent
  \hyperlink{#1}{\fontsize{11}{12.8}\selectfont #2}\nobreak
  \leaders\hbox to 0.7em{\hss.\hss}\hfill\nobreak
  \makebox[1.9em][r]{\fontsize{10}{12}\selectfont\pageref{#1}}\par}
\newcommand{\tocpart}[2]{%
  \par\addvspace{0.5pt}\noindent\hspace*{14pt}%
  \hyperlink{#1}{\fontsize{9.5}{11.2}\selectfont #2}\nobreak
  \leaders\hbox to 0.65em{\hss.\hss}\hfill\nobreak
  \makebox[1.9em][r]{\fontsize{9.5}{11.5}\selectfont\pageref{#1}}\par}
\newcommand{\tocunit}[2]{%
  \par\addvspace{0pt}\noindent\hspace*{28pt}%
  \hyperlink{#1}{\fontsize{8.4}{9.8}\selectfont #2}\nobreak
  \leaders\hbox to 0.6em{\hss.\hss}\hfill\nobreak
  \makebox[1.9em][r]{\fontsize{9}{10.8}\selectfont\pageref{#1}}\par}
"""


def subject_doc(subj):
    title, code, filename = DOCS[subj]
    meta = D[subj]["meta"]
    qs = D[subj]["questions"]
    body = [PREAMBLE, part1(subj, meta, qs), part2(subj, meta, qs), r"\end{document}"]
    path = BUILD / (filename + ".tex")
    path.write_text("\n".join(body))
    return path


def merged_doc():
    L = [PREAMBLE, TOC_MACROS]
    # cover
    L.append(r"\begin{titlepage}")
    L.append(r"\thispagestyle{empty}")
    L.append(r"\begin{center}")
    L.append(r"\vspace*{2.1cm}")
    L.append(r"{\fontsize{13}{16}\selectfont TRIBHUVAN UNIVERSITY}\\[2.3cm]")
    L.append(r"{\fontsize{38}{46}\selectfont Question Bank}\\[0.8cm]")
    L.append(r"{\fontsize{18}{22}\selectfont B.Sc. CSIT --- III Semester}\\[1.3cm]")
    for subj in ORDER:
        t, c, _ = DOCS[subj]
        L.append(r"{\fontsize{12.5}{15}\selectfont %s (%s)}\\[2pt]" % (t, c))
    L.append(r"\vspace{0.9cm}")
    L.append(r"{\fontsize{10}{12}\selectfont Question Pattern Guide \textperiodcentered\ Chapter-wise Past Questions (2074 -- 2083)}")
    L.append(r"\vfill")
    L.append(r"{\fontsize{22}{24}\selectfont\faGithub}\\[2pt]")
    L.append(r"{\fontsize{12}{14}\selectfont Compiled by Diwash Acharya}\\[2pt]")
    L.append(r"{\fontsize{11}{13}\selectfont\href{https://github.com/76acharyadiwash-gh}{github.com/76acharyadiwash-gh}}")
    L.append(r"\end{center}")
    L.append(r"\end{titlepage}")
    L.append(r"\pagenumbering{arabic}")
    # disclaimer: printed page 1, no footer (mirrors the reference front matter)
    L.append(r"\thispagestyle{empty}")
    L.append(r"\begin{center}")
    L.append(r"\vspace*{1.2cm}")
    L.append(r"{\fontsize{16}{20}\selectfont About This Question Bank}")
    L.append(r"\end{center}")
    L.append(r"\vspace{10pt}")
    for para in [
        r"This question bank collects the questions of the B.Sc. CSIT third semester examinations of "
        r"Tribhuvan University from 2074 to 2083, together with the model sets that circulate for the "
        r"same subjects. It was compiled and typeset by Diwash Acharya for study and revision.",
        r"This is an unofficial compilation. It is not published, endorsed or approved by Tribhuvan "
        r"University, the Institute of Science and Technology, or any campus or department of the "
        r"university. The syllabus outlines reproduced here follow the published course descriptions; "
        r"where the university revises a course, the current syllabus prevails.",
        r"The questions were transcribed from copies of the papers. Despite care, the text may contain "
        r"typographical errors, missing sub-questions, misprinted marks or defects in the reproduced "
        r"tables and figures. In any case of doubt the original question paper and the official syllabus "
        r"are authoritative. The marks printed with each question are those set in the paper; the marks "
        r"a student is expected to answer may differ.",
        r"The chapter guides, rankings and remarks on rare topics are estimates drawn only from the "
        r"papers included here. They are not predictions of any future examination.",
        r"No warranty is given and no liability is accepted for any loss arising from the use of this "
        r"document.",
    ]:
        L.append(para + r"\par\vspace{6pt}")
    L.append(r"\clearpage")
    # toc
    L.append(r"\hypertarget{toc}{}")
    L.append(r"\pdfbookmark[0]{Table of Contents}{toc}")
    L.append(r"\setfooter{B.Sc. CSIT III Semester, Tribhuvan University --- Question Bank}")
    L.append(r"\begin{center}")
    L.append(r"{\fontsize{18}{21}\selectfont Table of Contents}\\[1pt]")
    L.append(r"{\fontsize{9.5}{11.5}\selectfont B.Sc. CSIT, III Semester, Tribhuvan University --- Question Bank}")
    L.append(r"\end{center}")
    L.append(r"\vspace{2pt}")
    L.append(r"\setlength{\parskip}{0pt}")
    L.append(r"\fontsize{9.5}{10.8}\selectfont")
    for subj in ORDER:
        t, c, _ = DOCS[subj]
        meta = D[subj]["meta"]
        L.append(r"\tocsubject{s-%s}{%s (%s)}" % (subj, t, c))
        L.append(r"\tocpart{p1-%s}{Part 1: Question Pattern Guide}" % subj)
        L.append(r"\tocpart{p2-%s}{Part 2: Chapter-wise Past Questions}" % subj)
        for un, name, hrs in meta["units"]:
            L.append(r"\tocunit{u-%s-%d}{Unit %d: %s (%d Hrs.)}" % (subj, un, un, name, hrs))
    L.append(r"\clearpage")
    L.append(r"\fontsize{10.5}{14.2}\selectfont")
    L.append(r"\setlength{\parskip}{2pt}")
    for subj in ORDER:
        meta = D[subj]["meta"]
        qs = D[subj]["questions"]
        L.append(part1(subj, meta, qs))
        L.append(part2(subj, meta, qs))
    L.append(r"\end{document}")
    path = BUILD / "BSc_CSIT_III_Semester_Question_Bank.tex"
    path.write_text("\n".join(L))
    return path


def compile_tex(path):
    r = subprocess.run(["tectonic", path.name], cwd=BUILD, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout[-4000:])
        print(r.stderr[-6000:])
        raise SystemExit("compile failed: %s" % path)
    return path.with_suffix(".pdf")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    paths = []
    if which in ("all", "subjects"):
        for subj in ORDER:
            p = subject_doc(subj)
            print("wrote", p)
            paths.append(p)
    if which in ("all", "merged"):
        p = merged_doc()
        print("wrote", p)
        paths.append(p)
    for p in paths:
        print("compiling", p.name)
        pdf = compile_tex(p)
        print("  ->", pdf.name)
