# Audit Report — B.Sc. CSIT Third Semester Question Bank

Source: `third.md` (syllabus + past papers), cross-checked against the saved paper pages in `work/raw/` and the structured parse in `work/papers.json`. The complete per-question unit map is `work/mapping.csv` (subject, paper, question, unit(s), marks, text).

## Global findings

- **Papers parsed:** 50 papers across five subjects; every printed question is present and numbered contiguously.
- **Duplicates:** no exact duplicate questions remain inside any paper after removing repeated scrape lines; identical questions that legitimately appear in different years are kept.
- **Paper pattern:** every paper prints Full Marks **60 + 20 + 20**, Pass Marks **24 + 8 + 8**, Time **3 hours**. Internally each paper prints 3 long questions (attempt any 2 × 10) and 8–11 short questions (attempt any 8 × 5; CA 2075 Paper 2 is 10 × 6). The *printed* question marks therefore usually total 75 (70/80 in three papers) while the *answerable* total is 60 (80 for CA 2075 Paper 2). Marks are recorded per printed question, not normalised.
- **Missing years at source:** 2076 is absent for all five subjects; 2074 is absent for Numerical Method, Computer Architecture, Computer Graphics and Statistics II. Direct requests for those paper pages return HTTP 404, so they are reported as data gaps, not invented.
- **Unit-hour sums:** DSA 47, Numerical 46, Architecture 45, Graphics 45, Statistics 47. A 3-credit TU course nominally has 45 hours, so four syllabi overrun by 1–2 hours. Hours are reported as printed and are not normalised.
- **Empty units:** none. Every syllabus unit receives at least one question in every subject.
- **Figures/tables:** four supplied question figures (DSA 2083 Q11, DSA 2082 Q2, DSA 2079 Q8, Numerical 2080 Q7; no watermark found by OCR) and 79 source tables (Statistics 49, Numerical 30) will be embedded as figures and real tables.

## Data Structure and Algorithm (CSC211)

Syllabus units: 8; printed hours 47; papers parsed 11; question entries 133; printed question marks 830.

### Paper inventory

| Paper | Q printed | Group A printed / attempt | Group B printed / attempt | Marks per short Q | Printed Q marks | Answerable marks |
|---|---:|---:|---:|---:|---:|---:|
| Model Set I | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2083 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2082 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2081 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2080 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2079 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2078 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2077 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2075 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2074 | 13 | 3 / 2 | 10 / 8 | 5 | 80 | 60 |
| Model Set II | 12 | 3 / 3 | 9 / 8 | 5 | 75 | 70 |

### Unit coverage

| Unit | Hours | Question entries | Papers covered | Assigned marks | Share |
|---|---:|---:|---:|---:|---:|
| 1. Introduction | 4 | 16 | 11/11 | 67.5 | 8.1% |
| 2. Stack | 4 | 20 | 11/11 | 94.2 | 11.3% |
| 3. Queue | 4 | 18 | 11/11 | 96.7 | 11.6% |
| 4. Recursion | 4 | 14 | 11/11 | 65.0 | 7.8% |
| 5. Lists | 8 | 21 | 11/11 | 116.7 | 14.1% |
| 6. Sorting | 8 | 19 | 11/11 | 102.5 | 12.3% |
| 7. Searching and Hashing | 7 | 16 | 11/11 | 87.5 | 10.5% |
| 8. Trees and Graphs | 8 | 33 | 11/11 | 200.0 | 24.1% |

Cross-unit questions: **22**. Each is printed in full under every mapped unit with the marks divided equally (a 5-mark question spanning two units appears as 2.5 marks in each; three units as 1.67 each).

### Marks/pattern anomalies

- 2075 Group B instruction reads “Attempts any eight questions (2 x 10 = 20)”; the printed arithmetic is a source typo (8 × 5 = 40 is intended).
- Model Set II Group A says “Attempt any three questions” (3 × 10), so its answerable total is 70, not the printed 60. This is a model paper, kept as printed.
- 2074 prints 10 short questions (13 in total) but still asks for any eight.

### Diagram-based questions

- Model Set I Q5 (stack status during infix-to-prefix conversion), Q8 (recursive tree for Fibonacci), Q9 (draw the AVL tree), Q11 (trace insertion sort).
- 2083 Q11 (MST of a supplied graph, figure), 2082 Q2 (MST of a supplied weighted graph, figure), 2082 Q3 (trace queue output), Q4 (trace binary search), Q6 (trace merge sort).
- 2081 Q2 (construct an AVL tree), Q7 (draw an MST).
- 2080 Q7 (trace selection sort).
- 2079 Q2 (illustrate recursion using the stack), Q8 (MST of a supplied graph, figure).
- 2074 Q1 (illustrate BST insertion), Q3 (Huffman tree construction).

### Data defects

- Three figures are supplied by the source (2083 Q11, 2082 Q2, 2079 Q8) and will be embedded.
- 2081 Q5 uses “$” inside the infix expression; it is treated as a literal character and shown in monospace.

## Numerical Method (CSC212)

Syllabus units: 6; printed hours 46; papers parsed 10; question entries 120; printed question marks 750.

### Paper inventory

| Paper | Q printed | Group A printed / attempt | Group B printed / attempt | Marks per short Q | Printed Q marks | Answerable marks |
|---|---:|---:|---:|---:|---:|---:|
| Model Set I | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| Model Set II | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2083 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2082 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2081 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2080 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2079 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2078 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2077 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2075 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |

### Unit coverage

| Unit | Hours | Question entries | Papers covered | Assigned marks | Share |
|---|---:|---:|---:|---:|---:|
| 1. Solution of Nonlinear Equations | 8 | 20 | 10/10 | 145.0 | 19.3% |
| 2. Interpolation and Regression | 8 | 32 | 10/10 | 185.0 | 24.7% |
| 3. Numerical Differentiation and Integration | 8 | 19 | 10/10 | 100.0 | 13.3% |
| 4. Solving System of Linear Equations | 8 | 21 | 10/10 | 155.0 | 20.7% |
| 5. Solution of Ordinary Differential Equations | 8 | 20 | 10/10 | 112.5 | 15.0% |
| 6. Solution of Partial Differential Equations | 6 | 11 | 10/10 | 52.5 | 7.0% |

Cross-unit questions: **3**. Each is printed in full under every mapped unit with the marks divided equally (a 5-mark question spanning two units appears as 2.5 marks in each; three units as 1.67 each).

### Marks/pattern anomalies

- No pattern anomaly: all ten papers follow 2 × 10 + 8 × 5 = 60.

### Diagram/table-based questions

- 30 source tables are preserved as real tables (data for interpolation, spline, regression, and linear-system questions).
- 2080 Q7 carries a matrix figure for Cholesky factorisation and will be embedded.
- Table construction is explicitly required by Model Set I Q4, 2080 Q5 and 2077 Q5 (forward/backward difference tables), and by 2083 Q5 / 2082 Q5 (cubic spline tables).

### Data defects

- Spelling is preserved as printed: “Simson” (Model Set I Q5, 2077 Q9), “Eular” (Model Set II Q3), “Poison” (Model Set II Q11, 2075 Q12), “Rhapson” (2080 Q1), “Langrange” (Model Set II Q2), “Siedal” (2079 Q10).
- Superscripts lost by the source are restored only as notation, not reworded: “x 4” → x⁴, “x 2” → x², “e -x” → e⁻ˣ, and similar.
- 2077 and Model Set I repeat several questions verbatim. They are different papers and both are kept; only duplicated lines inside one paper are removed.

## Computer Architecture (CSC213)

Syllabus units: 9; printed hours 45; papers parsed 10; question entries 121; printed question marks 766.

### Paper inventory

| Paper | Q printed | Group A printed / attempt | Group B printed / attempt | Marks per short Q | Printed Q marks | Answerable marks |
|---|---:|---:|---:|---:|---:|---:|
| 2083 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2082 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2081 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2080 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2079 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2078 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2077 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2075 (Paper 2) | 14 | 3 / 2 | 11 / 10 | 6 | 96 | 80 |
| 2075 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| Model Set | 11 | 3 / 2 | 8 / 8 | 5 | 70 | 60 |

### Unit coverage

| Unit | Hours | Question entries | Papers covered | Assigned marks | Share |
|---|---:|---:|---:|---:|---:|
| 1. Data Representation | 4 | 8 | 6/10 | 41.0 | 5.4% |
| 2. Register Transfer and Microoperations | 5 | 9 | 8/10 | 46.0 | 6.0% |
| 3. Basic Computer Organization and Design | 8 | 18 | 10/10 | 102.2 | 13.3% |
| 4. Microprogrammed Control | 4 | 15 | 10/10 | 72.7 | 9.5% |
| 5. Central Processing Unit | 4 | 19 | 10/10 | 102.0 | 13.3% |
| 6. Pipelining | 6 | 18 | 9/10 | 111.7 | 14.6% |
| 7. Computer Arithmetic | 6 | 14 | 10/10 | 111.0 | 14.5% |
| 8. Input Output Organization | 4 | 19 | 10/10 | 108.5 | 14.2% |
| 9. Memory Organization | 4 | 11 | 10/10 | 71.0 | 9.3% |

Cross-unit questions: **9**. Each is printed in full under every mapped unit with the marks divided equally (a 5-mark question spanning two units appears as 2.5 marks in each; three units as 1.67 each).

### Marks/pattern anomalies

- 2075 Paper 2 prints “Attempt any ten questions (10 x 6 = 60)” and 11 short questions. With Group A (2 × 10) that makes 80 answerable marks, although the header still says 60 + 20 + 20. The paper is kept as printed with 6-mark short questions and flagged.
- 2075 Paper 2 has 14 printed questions; the Model Set has 11 (3 long + 8 short); all other papers have 12.

### Diagram-based questions

- 2083 Q2 (Booth flowchart and hardware), Q9 (microprogram sequencer), Q10 (DMA controller).
- 2082 Q3 (interrupt-cycle flowchart), Q9 (DMA and cycle stealing), Q10 (microprogram sequencer).
- 2081 Q3 (signed addition/subtraction flowchart), Q4 (parity generator circuit), Q6 (fetch-phase microoperations), Q7 (common bus system), Q9 (programmed I/O flowchart), Q10 (direct cache mapping).
- 2080 Q3 (DMA controller), Q6 (microprogram sequencer).
- 2079 Q5 (DMA), Q8 (binary adder-subtractor), Q12 (three-dimensional hypercube).
- 2078 Q3 (non-restoring division), Q4 (bus interconnection), Q12 (hypercube).
- 2077 Q1 (space-time pipeline diagram), Q2 (Booth hardware), Q4 (instruction-cycle state diagram).
- 2075 Paper 2 Q1 (non-restoring division flowchart); 2075 Q2 (Flynn diagrams), Q9 (associative memory).
- Model Set Q3 (basic-computer flowchart), Q8 (4-bit adder-subtractor circuit).

### Data defects

- “Acess” in 2079 Q5 is preserved (Direct Memory Access).
- No supplied figures in the source; these questions ask the student to draw the diagram.

## Computer Graphics (CSC214)

Syllabus units: 10; printed hours 45; papers parsed 9; question entries 108; printed question marks 675.

### Paper inventory

| Paper | Q printed | Group A printed / attempt | Group B printed / attempt | Marks per short Q | Printed Q marks | Answerable marks |
|---|---:|---:|---:|---:|---:|---:|
| Model Set I | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2083 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2082 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2081 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2080 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2079 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2078 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2077 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2075 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |

### Unit coverage

| Unit | Hours | Question entries | Papers covered | Assigned marks | Share |
|---|---:|---:|---:|---:|---:|
| 1. Introduction of Computer Graphics | 3 | 12 | 9/9 | 55.0 | 8.1% |
| 2. Scan Conversion Algorithm | 6 | 16 | 9/9 | 110.0 | 16.3% |
| 3. Two-Dimensional Geometric Transformations | 5 | 22 | 9/9 | 125.0 | 18.5% |
| 4. Three-Dimensional Geometric Transformation | 5 | 9 | 8/9 | 47.5 | 7.0% |
| 5. 3D Objects Representation | 7 | 20 | 8/9 | 90.0 | 13.3% |
| 6. Solid Modeling | 4 | 8 | 7/9 | 40.0 | 5.9% |
| 7. Visible Surface Detections | 5 | 14 | 8/9 | 72.5 | 10.7% |
| 8. Illumination Models and Surface Rendering Technique | 5 | 16 | 9/9 | 67.5 | 10.0% |
| 9. Introduction to Virtual Reality | 2 | 9 | 9/9 | 40.0 | 5.9% |
| 10. Introduction to OpenGL | 3 | 8 | 7/9 | 27.5 | 4.1% |

Cross-unit questions: **24**. Each is printed in full under every mapped unit with the marks divided equally (a 5-mark question spanning two units appears as 2.5 marks in each; three units as 1.67 each).

### Marks/pattern anomalies

- No pattern anomaly: all nine papers follow 2 × 10 + 8 × 5 = 60.

### Diagram-based questions

- 2082 Q1 (Bresenham line trace), Q2 (polygon/edge table for a cube), Q6 (coordinate-system transformation example).
- 2081 Q1 (Bresenham trace), Q2 (Sutherland-Hodgman example), Q4 (vector-scan diagram), Q7 (Bezier curve construction), Q9 (OpenGL drawing commands).
- 2080 Q1 (DDA trace), Q2 (parallel vs perspective diagram), Q7 (reflection graph).
- 2079 Q1 (mid-point circle trace), Q4 (reflection graph).
- 2077 Q1 (DDA illustration), Q10 (OpenGL line procedure).
- 2075 Q5 (Bresenham trace); 2075 Q4 (OpenGL pixel/polygon commands).
- Model Set I Q1 (Bresenham derivation/trace).

### Data defects

- Spelling preserved: “bersenham” (Model Set I Q1) and “Bradenham” (2077 Q1); the other eight occurrences are spelled Bresenham.
- 2078 Q1 contains an inline LaTeX matrix, which will be typeset as a matrix rather than raw text.

## Statistics II (STA215)

Syllabus units: 6; printed hours 47; papers parsed 10; question entries 119; printed question marks 745.

### Paper inventory

| Paper | Q printed | Group A printed / attempt | Group B printed / attempt | Marks per short Q | Printed Q marks | Answerable marks |
|---|---:|---:|---:|---:|---:|---:|
| Model Set I | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| Model Set II | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2083 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2082 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2081 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2080 | 11 | 3 / 2 | 8 / 8 | 5 | 70 | 60 |
| 2079 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2078 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2077 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |
| 2075 | 12 | 3 / 2 | 9 / 8 | 5 | 75 | 60 |

### Unit coverage

| Unit | Hours | Question entries | Papers covered | Assigned marks | Share |
|---|---:|---:|---:|---:|---:|
| 1. Sampling Distribution and Estimation | 6 | 24 | 10/10 | 122.5 | 16.4% |
| 2. Testing of Hypothesis | 8 | 21 | 10/10 | 130.0 | 17.4% |
| 3. Non Parametric Test | 8 | 26 | 10/10 | 131.7 | 17.7% |
| 4. Multiple Correlation and Regression | 6 | 21 | 10/10 | 146.7 | 19.7% |
| 5. Design of Experiment | 10 | 19 | 10/10 | 137.5 | 18.5% |
| 6. Stochastic Process | 9 | 16 | 10/10 | 76.7 | 10.3% |

Cross-unit questions: **7**. Each is printed in full under every mapped unit with the marks divided equally (a 5-mark question spanning two units appears as 2.5 marks in each; three units as 1.67 each).

### Marks/pattern anomalies

- 2080 prints only 11 questions (3 long + 8 short); this is complete for that paper, not a missing question.

### Table-based questions

- 49 source tables are preserved as real tables. Almost every numerical question in this subject depends on one (ANOVA, regression, t-test, chi-square, Latin square, missing-value problems).
- No diagram-only questions; the tables are data, not figures.

### Data defects

- Spelling/grammar is preserved as printed, e.g. “Z-test at t –test” (2082 Q3), “vitual” and “Differntitate” (2078 Q3), “revels” (Model Set II Q1), “vales” (Model Set II Q2).
- Unicode subscripts in 2083 Q1 (x₁, x₂) are typeset as subscripts.
- Combined “short notes” questions that span three units are split equally across all three (5/3 marks each), even where the paper says “any two”.

## Assumptions and build decisions

- Model papers are included and labelled “Model Set I/II” or “Model Set” (no calendar year). They are excluded from the “latest three papers” trend, which uses 2083, 2082 and 2081.
- Architecture 2075 Paper 2 keeps its printed 6-mark short questions; it is labelled “2075 (Paper 2)”.
- Question tags show the printed marks for that question (10 or 5/6), not the answerable paper total.
- Cross-unit questions are printed in full in each unit; the mark is divided equally and a shared-with note gives the split. This follows the reference PDF rather than duplicating a different excerpt.
- Exact wording is preserved, including source typos; only mathematical notation, code indentation, tables and figures are formatted. Source/credit/Note lines are removed.
- Missing years are not replaced with guesses; the audit and README state the gaps.
- Part 1 statistics use the parsed papers as the denominator. “Avg marks/paper” is assigned marks divided by the number of papers for that subject; shares sum to 100% after rounding.
- The merged PDF has an unnumbered cover, a one-page clickable TOC with bookmarks, and continuous numbering that excludes the cover, matching the 1st/2nd-semester references.
