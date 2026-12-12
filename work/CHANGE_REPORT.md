# Third Semester Question Bank — Change Report

## What was produced

- `3rd_sem_question_bank_final.pdf` — one merged 88-page (printed) question bank for the five third-semester subjects, with cover, disclaimer page, one-page clickable contents, bookmarks and continuous page numbers.
- `3rd_sem/` — the five subject PDFs, each with its own Part 1 (question pattern guide) and Part 2 (unit-wise past questions).
- `README.md` — updated with the third-semester files, rebuild commands and disclaimer.
- `work/AUDIT.md` and `work/mapping.csv` — the source audit and per-question unit map.

Cover, disclaimer, contents and footer behave like the first- and second-semester PDFs: cover and disclaimer are unnumbered (the disclaimer is printed page 1), the contents page is printed page 2, and content runs from printed page 3. There is no rule above or below the footer.

## Source and audit

All syllabus outlines and questions come from `third.md`. Nothing was invented.

| Subject | Code | Papers | Question entries | Printed marks | Cross-unit |
| --- | --- | --- | --- | --- | --- |
| Data Structure and Algorithm | CSC211 | 11 | 133 | 830 | 22 |
| Numerical Method | CSC212 | 10 | 120 | 750 | 3 |
| Computer Architecture | CSC213 | 10 | 121 | 766 | 9 |
| Computer Graphics | CSC214 | 9 | 108 | 675 | 24 |
| Statistics II | STA215 | 10 | 119 | 745 | 7 |
| **Total** | | **50** | **601** | **3,766** | **65** |

- 2076 is missing for every subject; 2074 is also missing for Numerical Method, Computer Architecture, Computer Graphics and Statistics II. The source pages return 404, so these are reported as gaps, not reconstructed.
- Model sets are included as papers, labelled without a year, and excluded from the three-latest-year trend.
- Known paper anomalies are kept and flagged rather than silently corrected: DSA Model Set II asks for any three of four Group A questions (70 answerable marks), DSA 2075 prints `(2 x 10 = 20)` in Group B, and Computer Architecture 2075 Paper 2 uses 6-mark short questions (80 answerable marks).

## Rendering decisions

- XeTeX with Tectonic, Gelasio body text and STIX Two Math, plain academic layout, real tables and the four supplied figures.
- Tags are bold `(Year, marks)` labels on a yellow highlight. `soul` is used instead of `colorbox` so long tags wrap instead of running into the margin.
- Unit order follows the official syllabus; each unit starts a new page; numbering restarts at 1 in each unit; papers are oldest first.
- Exact duplicate lines from one scrape were removed; genuine repeats across years were kept. Questions spanning units are printed in full in each unit with the marks divided equally (for example a 5-mark question shared by two units is tagged 2.5 marks each).
- Source, credit and note lines were stripped; HamroCSIT is not mentioned anywhere in the PDFs.
- Broken notation from the source was restored without rewriting wording, for example `x 4` to x⁴, `0 ∫ 1` to a definite integral, and the Statistics subscripts.

## Verification

`python3 work/verify.py` passes on the merged PDF:

- 89 PDF pages, 88 printed pages; every footer reads `Page N of 88`.
- 672 highlighted tags, equal to the number of question–unit placements in `work/final.json`.
- 0 questions missing, 0 questions duplicated; every question appears once per mapped unit.
- All 39 units start their own page, restart at item 1, and their contents page numbers match the actual pages.
- 55 bookmarks: contents, five subjects, ten parts and 39 units.
- Contents fits on exactly one page.
- No source/credit lines, no `Part 3`, no stale page references, no HamroCSIT, no unexpected URLs.
