import pathlib, re, json
from bs4 import BeautifulSoup, NavigableString, Tag

RAW = pathlib.Path(__file__).parent / "raw"
OUT = pathlib.Path(__file__).parent / "papers.json"

SUBJECTS = {
    "dsa": "Data Structure and Algorithm",
    "csc207": "Numerical Method",
    "csc208": "Computer Architecture",
    "csc209": "Computer Graphics",
    "stat-ii": "Statistics II",
}

ORDER = {
    "dsa": ["model-set-i", "2083", "2082", "2081", "2080", "2079", "2078", "2077", "2075", "2074", "dsa-model-question-ii"],
    "csc207": ["model-set-i", "model-set-ii", "2083", "2082", "2081", "2080", "2079", "2078", "2077", "2075"],
    "csc208": ["2083", "2082", "2081", "2080", "2079", "2078", "2077", "2075-1", "2075", "ca-model-question"],
    "csc209": ["model-set-i", "2083", "2082", "2081", "2080", "2079", "2078", "2077", "2075"],
    "stat-ii": ["model-set-i", "model-set-ii", "2083", "2082", "2081", "2080", "2079", "2078", "2077", "2075"],
}

def clean(t):
    t = t.replace("\xa0", " ")
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r" *\n *", "\n", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()

def table_data(tbl):
    rows = []
    for tr in tbl.find_all("tr"):
        cells = []
        for cell in tr.find_all(["td", "th"]):
            cells.append(clean(cell.get_text(" ", strip=True)))
        if cells:
            rows.append(cells)
    return rows

def blocks_of(rich):
    """Return ordered blocks: p, table, image, list, code."""
    out = []
    def walk(node):
        for ch in node.children:
            if not isinstance(ch, Tag):
                continue
            name = ch.name
            if name == "p":
                txt = clean(ch.get_text(" ", strip=True))
                if txt:
                    out.append({"type": "p", "text": txt})
                for im in ch.find_all("img"):
                    out.append({"type": "img", "src": im.get("src", "")})
            elif name == "table":
                out.append({"type": "table", "rows": table_data(ch)})
            elif name in ("ul", "ol"):
                items = [clean(li.get_text(" ", strip=True)) for li in ch.find_all("li", recursive=False)]
                out.append({"type": "list", "ordered": name == "ol", "items": items})
            elif name in ("pre",):
                out.append({"type": "code", "text": ch.get_text()})
            elif name == "img":
                out.append({"type": "img", "src": ch.get("src", "")})
            elif name in ("div", "section", "article", "blockquote", "mjx-container"):
                walk(ch)
            else:
                txt = clean(ch.get_text(" ", strip=True))
                if txt:
                    out.append({"type": "p", "text": txt})
    walk(rich)
    # merge consecutive text blocks? keep separate for line structure
    return out

papers = {}
for subj, slugs in ORDER.items():
    papers[subj] = []
    for slug in slugs:
        p = RAW / f"{subj}__{slug}.html"
        s = BeautifulSoup(p.read_text(), "lxml")
        art = s.find("article")
        header = art.find("header").get_text(" ", strip=True)
        meta = art.select_one("div.flex.text-sm.leading-normal")
        meta_txt = clean(meta.get_text(" ", strip=True)) if meta else ""
        # each section container is a direct child of div.px-6 with class py-4
        content = art.select_one("div.px-6")
        sections = [d for d in content.find_all("div", class_="py-4", recursive=False)]
        qs = []
        sec_no = 0
        for sec in sections:
            ps = [c for c in sec.children if isinstance(c, Tag) and c.name == "p"]
            heading = ""
            instruction = ""
            for pp in ps:
                t = clean(pp.get_text(" ", strip=True))
                if "text-center" in (pp.get("class") or []):
                    heading = t
                else:
                    if not instruction:
                        instruction = t
                    else:
                        heading = heading or t
            numbox = sec.find("div", class_="-mx-3")
            if numbox:
                for qd in numbox.find_all("div", class_="relative", recursive=False):
                    num_el = qd.select_one("div.bg-primary")
                    if not num_el:
                        continue
                    try:
                        num = int(clean(num_el.get_text()))
                    except Exception:
                        continue
                    rich = qd.select_one("div.rich-bare")
                    blocks = blocks_of(rich) if rich else []
                    qs.append({
                        "number": num,
                        "section": heading,
                        "instruction": instruction,
                        "blocks": blocks,
                    })
            sec_no += 1
        papers[subj].append({
            "slug": slug,
            "header": header,
            "meta": meta_txt,
            "questions": qs,
        })

OUT.write_text(json.dumps(papers, ensure_ascii=False, indent=1))
for subj, ps in papers.items():
    print("=" * 70)
    print(subj)
    for p in ps:
        nums = [q["number"] for q in p["questions"]]
        secs = []
        for q in p["questions"]:
            if q["section"] not in secs:
                secs.append(q["section"])
        print(f"  {p['slug']:16} q={len(nums):2} nums={nums} sections={secs}")
