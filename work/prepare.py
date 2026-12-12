import json, re, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from subjects import SUBJECTS

RAW = pathlib.Path(__file__).parent / "papers.json"
OUT = pathlib.Path(__file__).parent / "final.json"

raw = json.loads(RAW.read_text())

def base_marks(subj, slug, section):
    sec = section.lower()
    if "short" in sec:
        return 6 if (subj == "csc208" and slug == "2075-1") else 5
    if "long" in sec or re.search(r"group\s*a|section\s*a", sec):
        return 10
    if subj == "csc208" and slug == "2075-1":
        return 6
    return 5

out = {}
problems = []
for subj, meta in SUBJECTS.items():
    papers = {p["slug"]: p for p in raw[subj]}
    recs = []
    for slug in meta["papers"]:
        p = papers[slug]
        mapping = meta["map"][slug]
        if len(mapping) != len(p["questions"]):
            problems.append(f"{subj}/{slug}: map has {len(mapping)}, paper has {len(p['questions'])}")
            continue
        label, order = meta["labels"][slug]
        for q, units in zip(p["questions"], mapping):
            units = [int(u) for u in units]
            marks = base_marks(subj, slug, q["section"])
            recs.append({
                "paper": slug,
                "label": label,
                "order": order,
                "number": q["number"],
                "section": q["section"],
                "instruction": q["instruction"],
                "units": units,
                "base_marks": marks,
                "marks_each": marks / len(units),
                "blocks": q["blocks"],
            })
    out[subj] = {"meta": {k: v for k, v in meta.items() if k != "map"}, "questions": recs}
    print(f"{subj}: {len(recs)} question entries from {len(meta['papers'])} papers")

if problems:
    print("PROBLEMS:")
    for x in problems: print("  ", x)
    sys.exit(1)
OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1))
print("wrote", OUT)
