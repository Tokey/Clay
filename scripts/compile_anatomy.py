"""Compile the per-paper anatomies (analysis/anatomy/*.md) into per-section, per-author files.

    python -I scripts/compile_anatomy.py "H:/Project Clay/Clay"

Outputs
  analysis/anatomy/by_section/s<N>_<author>.md   section N (1-7) of every anatomy, author = tokey | claypool
  analysis/anatomy/phrases.json                    every verbatim quote: doc, author, category, text, para
  analysis/anatomy/figures_table.csv               one row per figure/table line of section 4
  analysis/anatomy/rules_raw.md                    section 7 (12 rules per paper), grouped by author
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
AN = ROOT / "analysis" / "anatomy"
CFIRST = re.compile(r"2009_perspective|2010_precision|2014_cloud|2015_twitch|2020_delay-motion|2018_bbr-prime|2013_dragonfly|2016_delay-action-ism")
SEC_NAMES = {1: "study type and thinking process", 2: "section-by-section move map", 3: "signature phrasing",
             4: "figures and tables", 5: "numbers, units and statistics", 6: "notable absences", 7: "imitator rules"}
CATS = [("section_openers", r"section opener"), ("paragraph_openers", r"paragraph opener"), ("transitions", r"transition"),
        ("figures_tables", r"figure|table"), ("statistics", r"statistic"), ("results_numbers", r"result|number"),
        ("game_system", r"game|system"), ("procedure", r"procedure|participant|hardware"), ("citing", r"cit|prior work"),
        ("hedging", r"hedg|limiting"), ("limitations", r"limitation"), ("future_work", r"future"),
        ("conclusion", r"conclu|closer"), ("abstract", r"abstract")]
QUOTE = re.compile(r"[\"\u201c]([^\"\u201d]{8,420})[\"\u201d]\s*(\[[^\]]{1,24}\])?")


def author_of(doc_id):
    if doc_id.startswith("T-") or "fps-500-tomm" in doc_id:
        return "tokey", "tokey_first"
    return "claypool", "claypool_first" if CFIRST.search(doc_id) else "claypool_lab"


def split_sections(text):
    parts = {}
    cur = None
    for line in text.split("\n"):
        m = re.match(r"^## (\d)\.", line)
        if m:
            cur = int(m.group(1))
            parts[cur] = []
            continue
        if cur:
            parts[cur].append(line)
    return {k: "\n".join(v).strip() for k, v in parts.items()}


def cat_of(label):
    l = label.lower()
    for key, rx in CATS:
        if re.search(rx, l):
            return key
    return "other"


def main():
    out_dir = AN / "by_section"
    out_dir.mkdir(exist_ok=True)
    comp = {}
    phrases, figs, rules = [], [], {"tokey": [], "claypool": []}
    for f in sorted(AN.glob("*.md")):
        doc = f.stem
        author, group = author_of(doc)
        text = f.read_text(encoding="utf-8")
        title = (re.match(r"# Anatomy: (.+)", text) or [None, doc])[1]
        secs = split_sections(text)
        for n, body in secs.items():
            comp.setdefault((n, author), []).append(f"\n### {doc} ({group})\n{title}\n\n{body}\n")
        # phrases (section 3): bold category labels as headers or inline
        cat = "other"
        for line in secs.get(3, "").split("\n"):
            first_q = min([i for i in (line.find('"'), line.find("“")) if i >= 0], default=len(line))
            prefix = line[:first_q]
            label = None
            m = re.match(r"^\s*(?:[-*]\s*)?\*\*([^*]{3,80})\*\*", prefix) or re.match(r"^\s*#{3,4}\s+(.+)$", prefix)
            if m:
                label = m.group(1)
            else:
                bare = re.sub(r"^\s*[-*]\s*", "", prefix).replace("*", "").strip()
                if bare.endswith(":") and 3 <= len(bare) <= 80:
                    label = bare[:-1]
            if label and not re.match(r"^\s*(footnote|pdf artifacts)", label, re.I):
                cat = cat_of(label)
            for q in QUOTE.finditer(line):
                t = q.group(1).strip()
                if len(t.split()) < 4:
                    continue
                phrases.append(dict(doc=doc, author=author, group=group, category=cat, text=t,
                                    para=(q.group(2) or "").strip("[]")))
        # figures (section 4): "Fig N | ..." lines
        for line in secs.get(4, "").split("\n"):
            line = line.strip().lstrip("-* ").strip()
            if not re.match(r"^(\*\*)?(Fig|Figure|Table|Tab)\.?\s*\w+", line, re.I) or "|" not in line:
                continue
            cells = [c.strip(" *") for c in line.split("|")]
            figs.append(dict(doc=doc, author=author, group=group, item=cells[0],
                             section=cells[1] if len(cells) > 1 else "", chart=cells[2] if len(cells) > 2 else "",
                             encoding=cells[3] if len(cells) > 3 else "", caption=cells[4] if len(cells) > 4 else "",
                             reference=cells[5] if len(cells) > 5 else "", placement=cells[6] if len(cells) > 6 else ""))
        rules[author].append(f"\n### {doc} ({group})\n{secs.get(7, '')}\n")
    sizes = {}
    for (n, author), chunks in sorted(comp.items()):
        p = out_dir / f"s{n}_{author}.md"
        p.write_text(f"# Anatomy section {n} ({SEC_NAMES[n]}), {author} papers\n" + "".join(chunks), encoding="utf-8")
        sizes[p.name] = p.stat().st_size
    (AN / "phrases.json").write_text(json.dumps(phrases, indent=0, ensure_ascii=False), encoding="utf-8")
    with open(AN / "figures_table.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(figs[0].keys()))
        w.writeheader()
        w.writerows(figs)
    (AN / "rules_raw.md").write_text("# Imitator rules from every anatomy (section 7)\n\n## Student papers\n" +
                                     "".join(rules["tokey"]) + "\n## Advisor and lab papers\n" + "".join(rules["claypool"]),
                                     encoding="utf-8")
    import collections
    print("sizes (KB):", {k: round(v / 1024) for k, v in sizes.items()})
    print(len(phrases), "quotes;", collections.Counter((p["author"], p["category"]) for p in phrases).most_common(40))
    print(len(figs), "figure/table rows;", collections.Counter(p["author"] for p in figs))


if __name__ == "__main__":
    main()
