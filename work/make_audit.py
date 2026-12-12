"""Generate work/AUDIT.md from work/final.json."""
import json
import re

D = json.load(open("final.json"))


def attempt(inst, default=8):
    m = re.search(r"any\s+(two|three|four|five|six|seven|eight|nine|ten|\d+)", inst or "", re.I)
    if not m:
        return default
    words = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
             "seven": 7, "eight": 8, "nine": 9, "ten": 10}
    x = m.group(1).lower()
    return words.get(x, int(x) if x.isdigit() else default)


NOTES = {
    "dsa": [
        ("Marks/pattern anomalies",
         ["2075 Group B instruction reads “Attempts any eight questions (2 x 10 = 20)”; the printed "
          "arithmetic is a source typo (8 × 5 = 40 is intended).",
          "Model Set II Group A says “Attempt any three questions” (3 × 10), so its answerable total is "
          "70, not the printed 60. This is a model paper, kept as printed.",
          "2074 prints 10 short questions (13 in total) but still asks for any eight."]),
        ("Diagram-based questions",
         ["Model Set I Q5 (stack status during infix-to-prefix conversion), Q8 (recursive tree for "
          "Fibonacci), Q9 (draw the AVL tree), Q11 (trace insertion sort).",
          "2083 Q11 (MST of a supplied graph, figure), 2082 Q2 (MST of a supplied weighted graph, figure), "
          "2082 Q3 (trace queue output), Q4 (trace binary search), Q6 (trace merge sort).",
          "2081 Q2 (construct an AVL tree), Q7 (draw an MST).",
          "2080 Q7 (trace selection sort).",
          "2079 Q2 (illustrate recursion using the stack), Q8 (MST of a supplied graph, figure).",
          "2074 Q1 (illustrate BST insertion), Q3 (Huffman tree construction)."]),
        ("Data defects",
         ["Three figures are supplied by the source (2083 Q11, 2082 Q2, 2079 Q8) and will be embedded.",
          "2081 Q5 uses “$” inside the infix expression; it is treated as a literal character and shown "
          "in monospace."]),
    ],
    "csc207": [
        ("Marks/pattern anomalies",
         ["No pattern anomaly: all ten papers follow 2 × 10 + 8 × 5 = 60."]),
        ("Diagram/table-based questions",
         ["30 source tables are preserved as real tables (data for interpolation, spline, regression, "
          "and linear-system questions).",
          "2080 Q7 carries a matrix figure for Cholesky factorisation and will be embedded.",
          "Table construction is explicitly required by Model Set I Q4, 2080 Q5 and 2077 Q5 "
          "(forward/backward difference tables), and by 2083 Q5 / 2082 Q5 (cubic spline tables)."]),
        ("Data defects",
         ["Spelling is preserved as printed: “Simson” (Model Set I Q5, 2077 Q9), “Eular” "
          "(Model Set II Q3), “Poison” (Model Set II Q11, 2075 Q12), “Rhapson” (2080 Q1), "
          "“Langrange” (Model Set II Q2), “Siedal” (2079 Q10).",
          "Superscripts lost by the source are restored only as notation, not reworded: “x 4” → x⁴, "
          "“x 2” → x², “e -x” → e⁻ˣ, and similar.",
          "2077 and Model Set I repeat several questions verbatim. They are different papers and both are "
          "kept; only duplicated lines inside one paper are removed."]),
    ],
    "csc208": [
        ("Marks/pattern anomalies",
         ["2075 Paper 2 prints “Attempt any ten questions (10 x 6 = 60)” and 11 short questions. "
          "With Group A (2 × 10) that makes 80 answerable marks, although the header still says "
          "60 + 20 + 20. The paper is kept as printed with 6-mark short questions and flagged.",
          "2075 Paper 2 has 14 printed questions; the Model Set has 11 (3 long + 8 short); all other "
          "papers have 12."]),
        ("Diagram-based questions",
         ["2083 Q2 (Booth flowchart and hardware), Q9 (microprogram sequencer), Q10 (DMA controller).",
          "2082 Q3 (interrupt-cycle flowchart), Q9 (DMA and cycle stealing), Q10 (microprogram sequencer).",
          "2081 Q3 (signed addition/subtraction flowchart), Q4 (parity generator circuit), Q6 (fetch-phase "
          "microoperations), Q7 (common bus system), Q9 (programmed I/O flowchart), Q10 (direct cache mapping).",
          "2080 Q3 (DMA controller), Q6 (microprogram sequencer).",
          "2079 Q5 (DMA), Q8 (binary adder-subtractor), Q12 (three-dimensional hypercube).",
          "2078 Q3 (non-restoring division), Q4 (bus interconnection), Q12 (hypercube).",
          "2077 Q1 (space-time pipeline diagram), Q2 (Booth hardware), Q4 (instruction-cycle state diagram).",
          "2075 Paper 2 Q1 (non-restoring division flowchart); 2075 Q2 (Flynn diagrams), Q9 (associative memory).",
          "Model Set Q3 (basic-computer flowchart), Q8 (4-bit adder-subtractor circuit)."]),
        ("Data defects",
         ["“Acess” in 2079 Q5 is preserved (Direct Memory Access).",
          "No supplied figures in the source; these questions ask the student to draw the diagram."]),
    ],
    "csc209": [
        ("Marks/pattern anomalies",
         ["No pattern anomaly: all nine papers follow 2 × 10 + 8 × 5 = 60."]),
        ("Diagram-based questions",
         ["2082 Q1 (Bresenham line trace), Q2 (polygon/edge table for a cube), Q6 (coordinate-system "
          "transformation example).",
          "2081 Q1 (Bresenham trace), Q2 (Sutherland-Hodgman example), Q4 (vector-scan diagram), "
          "Q7 (Bezier curve construction), Q9 (OpenGL drawing commands).",
          "2080 Q1 (DDA trace), Q2 (parallel vs perspective diagram), Q7 (reflection graph).",
          "2079 Q1 (mid-point circle trace), Q4 (reflection graph).",
          "2077 Q1 (DDA illustration), Q10 (OpenGL line procedure).",
          "2075 Q5 (Bresenham trace); 2075 Q4 (OpenGL pixel/polygon commands).",
          "Model Set I Q1 (Bresenham derivation/trace)."]),
        ("Data defects",
         ["Spelling preserved: “bersenham” (Model Set I Q1) and “Bradenham” (2077 Q1); the other eight "
          "occurrences are spelled Bresenham.",
          "2078 Q1 contains an inline LaTeX matrix, which will be typeset as a matrix rather than raw text."]),
    ],
    "stat-ii": [
        ("Marks/pattern anomalies",
         ["2080 prints only 11 questions (3 long + 8 short); this is complete for that paper, not a "
          "missing question."]),
        ("Table-based questions",
         ["49 source tables are preserved as real tables. Almost every numerical question in this subject "
          "depends on one (ANOVA, regression, t-test, chi-square, Latin square, missing-value problems).",
          "No diagram-only questions; the tables are data, not figures."]),
        ("Data defects",
         ["Spelling/grammar is preserved as printed, e.g. “Z-test at t –test” (2082 Q3), “vitual” and "
          "“Differntitate” (2078 Q3), “revels” (Model Set II Q1), “vales” (Model Set II Q2).",
          "Unicode subscripts in 2083 Q1 (x₁, x₂) are typeset as subscripts.",
          "Combined “short notes” questions that span three units are split equally across all three "
          "(5/3 marks each), even where the paper says “any two”."]),
    ],
}

L = []
L.append("# Audit Report — B.Sc. CSIT Third Semester Question Bank")
L.append("")
L.append("Source: `third.md` (syllabus + past papers), cross-checked against the saved paper pages "
         "in `work/raw/` and the structured parse in `work/papers.json`. The complete per-question "
         "unit map is `work/mapping.csv` (subject, paper, question, unit(s), marks, text).")
L.append("")
L.append("## Global findings")
L.append("")
L.append("- **Papers parsed:** 50 papers across five subjects; every printed question is present and "
         "numbered contiguously.")
L.append("- **Duplicates:** no exact duplicate questions remain inside any paper after removing repeated "
         "scrape lines; identical questions that legitimately appear in different years are kept.")
L.append("- **Paper pattern:** every paper prints Full Marks **60 + 20 + 20**, Pass Marks **24 + 8 + 8**, "
         "Time **3 hours**. Internally each paper prints 3 long questions (attempt any 2 × 10) and 8–11 "
         "short questions (attempt any 8 × 5; CA 2075 Paper 2 is 10 × 6). The *printed* question marks "
         "therefore usually total 75 (70/80 in three papers) while the *answerable* total is 60 (80 for "
         "CA 2075 Paper 2). Marks are recorded per printed question, not normalised.")
L.append("- **Missing years at source:** 2076 is absent for all five subjects; 2074 is absent for "
         "Numerical Method, Computer Architecture, Computer Graphics and Statistics II. Direct requests "
         "for those paper pages return HTTP 404, so they are reported as data gaps, not invented.")
L.append("- **Unit-hour sums:** DSA 47, Numerical 46, Architecture 45, Graphics 45, Statistics 47. "
         "A 3-credit TU course nominally has 45 hours, so four syllabi overrun by 1–2 hours. Hours are "
         "reported as printed and are not normalised.")
L.append("- **Empty units:** none. Every syllabus unit receives at least one question in every subject.")
L.append("- **Figures/tables:** four supplied question figures (DSA 2083 Q11, DSA 2082 Q2, DSA 2079 Q8, "
         "Numerical 2080 Q7; no watermark found by OCR) and 79 source tables (Statistics 49, Numerical 30) "
         "will be embedded as figures and real tables.")
L.append("")

for subj, data in D.items():
    m = data["meta"]
    qs = data["questions"]
    units = m["units"]
    total_marks = sum(q["base_marks"] for q in qs)
    L.append(f"## {m['title']} ({m['code']})")
    L.append("")
    L.append(f"Syllabus units: {len(units)}; printed hours {sum(u[2] for u in units)}; papers parsed "
             f"{len(m['papers'])}; question entries {len(qs)}; printed question marks {total_marks:g}.")
    L.append("")
    L.append("### Paper inventory")
    L.append("")
    L.append("| Paper | Q printed | Group A printed / attempt | Group B printed / attempt | "
             "Marks per short Q | Printed Q marks | Answerable marks |")
    L.append("|---|---:|---:|---:|---:|---:|---:|")
    for slug in dict.fromkeys(q["paper"] for q in qs):
        pq = [q for q in qs if q["paper"] == slug]
        a = [q for q in pq if q["base_marks"] == 10]
        b = [q for q in pq if q["base_marks"] != 10]
        at_a = attempt(a[0]["instruction"], 2) if a else 0
        at_b = attempt(b[0]["instruction"], 8) if b else 0
        bm = b[0]["base_marks"] if b else 0
        L.append(f"| {pq[0]['label']} | {len(pq)} | {len(a)} / {at_a} | {len(b)} / {at_b} | {bm} | "
                 f"{sum(q['base_marks'] for q in pq)} | {at_a * 10 + at_b * bm} |")
    L.append("")
    L.append("### Unit coverage")
    L.append("")
    L.append("| Unit | Hours | Question entries | Papers covered | Assigned marks | Share |")
    L.append("|---|---:|---:|---:|---:|---:|")
    for u in units:
        un = u[0]
        uq = [q for q in qs if un in q["units"]]
        mk = sum(q["marks_each"] for q in uq)
        L.append(f"| {un}. {u[1]} | {u[2]} | {len(uq)} | {len({q['label'] for q in uq})}/"
                 f"{len(m['papers'])} | {mk:.1f} | {100 * mk / total_marks:.1f}% |")
    cross = [q for q in qs if len(q["units"]) > 1]
    L.append("")
    L.append(f"Cross-unit questions: **{len(cross)}**. Each is printed in full under every mapped unit "
             "with the marks divided equally (a 5-mark question spanning two units appears as 2.5 marks "
             "in each; three units as 1.67 each).")
    L.append("")
    for title, bullets in NOTES[subj]:
        L.append(f"### {title}")
        L.append("")
        for b in bullets:
            L.append(f"- {b}")
        L.append("")

L.append("## Assumptions and build decisions")
L.append("")
for b in [
    "Model papers are included and labelled “Model Set I/II” or “Model Set” (no calendar year). They are "
    "excluded from the “latest three papers” trend, which uses 2083, 2082 and 2081.",
    "Architecture 2075 Paper 2 keeps its printed 6-mark short questions; it is labelled “2075 (Paper 2)”.",
    "Question tags show the printed marks for that question (10 or 5/6), not the answerable paper total.",
    "Cross-unit questions are printed in full in each unit; the mark is divided equally and a shared-with "
    "note gives the split. This follows the reference PDF rather than duplicating a different excerpt.",
    "Exact wording is preserved, including source typos; only mathematical notation, code indentation, "
    "tables and figures are formatted. Source/credit/Note lines are removed.",
    "Missing years are not replaced with guesses; the audit and README state the gaps.",
    "Part 1 statistics use the parsed papers as the denominator. “Avg marks/paper” is assigned marks "
    "divided by the number of papers for that subject; shares sum to 100% after rounding.",
    "The merged PDF has an unnumbered cover, a one-page clickable TOC with bookmarks, and continuous "
    "numbering that excludes the cover, matching the 1st/2nd-semester references.",
]:
    L.append(f"- {b}")
L.append("")

open("AUDIT.md", "w").write("\n".join(L))
print("wrote AUDIT.md", len(L), "lines")
