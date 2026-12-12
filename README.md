# B.Sc. CSIT Study Materials (TU)

A collection of study materials for B.Sc. CSIT (Tribhuvan University) students. This repository contains compiled question banks from past TU exam papers to help with exam preparation, revision, and practice.

## Contents

| File | Semester | Description |
| --- | --- | --- |
| `1st_sem_question_bank_final.pdf` | I | First semester question bank |
| `2nd_sem_questions_final_1.pdf` | II | Second semester question bank |
| `3rd_sem_question_bank_final.pdf` | III | Third semester question bank (all five subjects, with cover, clickable contents and bookmarks) |
| `3rd_sem/Data_Structure_and_Algorithm_CSC211.pdf` | III | Data Structure and Algorithm (CSC211) |
| `3rd_sem/Numerical_Method_CSC212.pdf` | III | Numerical Method (CSC212) |
| `3rd_sem/Computer_Architecture_CSC213.pdf` | III | Computer Architecture (CSC213) |
| `3rd_sem/Computer_Graphics_CSC214.pdf` | III | Computer Graphics (CSC214) |
| `3rd_sem/Statistics_II_STA215.pdf` | III | Statistics II (STA215) |

Each third semester subject has two parts:

1. **Question Pattern Guide** – chapter summary, ranked chapters with marks share, topic tables, the three most recent papers, rarely asked topics and possible combined questions. All figures here are estimates from past papers, not predictions.
2. **Chapter-wise Past Questions** – every question placed under its official syllabus unit, oldest paper first, each tagged with its year and marks. Questions that span two units appear in both, with the marks split equally.

The questions and syllabus were taken from `third.md`. Papers that could not be found (2076 for all subjects, and 2074 for four of the subjects) are reported as gaps rather than reconstructed. See `work/AUDIT.md` for the full source audit and `work/mapping.csv` for the per-question unit map.

## How to Use

- Open the relevant question bank PDF.
- Use the table of contents or the PDF bookmarks to jump to a subject, part or unit.
- Review recurring topics, then practise the unit-wise past questions.
- Cross-check with the official TU syllabus, textbooks, class notes and original past papers.

## Rebuilding

The PDFs are generated with Tectonic (XeTeX) from the data in `work/`:

```sh
cd work
python3 -c "import build; [build.subject_doc(s) for s in build.ORDER]; build.merged_doc()"
cd ../build
tectonic BSc_CSIT_III_Semester_Question_Bank.tex
```

`python3 work/verify.py` checks the merged PDF against `work/final.json` (tags, page numbers, unit starts, question counts, forbidden text).

## Disclaimer

These materials are provided for educational reference and revision purposes only.

- **Unofficial:** Student-compiled resources, not affiliated with, endorsed by, or approved by Tribhuvan University or any official authority.
- **Possible errors:** May contain typing mistakes, formatting issues, missing or duplicated questions, incorrect unit placement, inaccurate marks or year labels, or incomplete content.
- **Not a prediction:** Question trends and patterns are based on past papers only and do not guarantee future exam questions.
- **Verify officially:** Always refer to the latest official TU syllabus, notices, textbooks and past papers.
- **No warranty:** Provided "as is", without warranty. The author and contributors are not responsible for any loss or consequences resulting from use.

## Reporting Issues

Found a mistake or a missing question? Please open an Issue with the file name, subject, page or unit, and the correction details.
