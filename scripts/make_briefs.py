"""Briefs for generating LLM negative texts (topic- and content-matched to genuine works).

    python -I scripts/make_briefs.py "H:/Project Clay/Clay"

For each selected genuine work writes validation/briefs/<key>.md with the title, venue/year, abstract,
section headings and figure/table captions (study notes, not text to copy), and
validation/briefs/<key>_samples.md with three paragraphs by the same author group taken from a
DIFFERENT work (introduction, method, results), used only for the "imitation" condition.
Also writes validation/briefs/plan.json assigning each brief to a set (dev/sealed), a condition
(generic/imitation) and a model.
"""
import csv
import json
import pickle
import random
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
OUT = ROOT / "validation" / "briefs"
GAMES = re.compile(r"game|player|latency|lag|frame|fps|shoot|esport|stream|cloud|qoe|network|mouse|aim", re.I)


def pick_docs():
    rows = [r for r in csv.DictReader(open(ROOT / "corpus" / "corpus_index.csv", encoding="utf-8")) if r["usable"] == "True"]
    by_work = {}
    for r in rows:
        if r["group"] not in ("tokey_first", "claypool_first", "claypool_lab"):
            continue
        y = int(r["year"]) if r["year"].isdigit() else 0
        if r["group"] != "tokey_first" and (y < 2012 or not GAMES.search(r["title"] or "")):
            continue
        cur = by_work.get(r["work_id"])
        # prefer the student's own copy for their works, else the longest version
        score = (r["doc_id"].startswith("T-"), int(r["n_words"] or 0))
        if cur is None or score > cur[0]:
            by_work[r["work_id"]] = (score, r)
    return [v[1] for v in by_work.values()]


def load(doc_id):
    return pickle.loads((ROOT / "corpus" / "parsed" / f"{doc_id}.pkl").read_bytes())


def para_text(p):
    return " ".join(s["text"] for s in p["sents"]).replace(" CITE", " [1]")


def brief(r):
    parsed = load(r["doc_id"])
    abstract = " ".join(para_text(p) for p in parsed["paragraphs"] if p.get("sec_type") == "abstract")
    if len(abstract.split()) < 60:  # no detected abstract: use the conclusion's first paragraph as the summary
        concl = [para_text(p) for p in parsed["paragraphs"] if p.get("sec_type") == "conclusion"]
        intro = [para_text(p) for p in parsed["paragraphs"] if p.get("sec_type") == "introduction"]
        abstract = " ".join((concl[:1] or intro[-1:]))
    heads = [f"{n} {h}".strip() for n, h, lvl in parsed["headings"] if h not in ("Front", "Abstract")]
    caps = [c for c in parsed.get("captions", []) if len(c) > 10 and len(c) < 260 and
            re.match(r"^\s*(Fig(ure)?\.?|Table|TABLE)\s*[0-9IVX]+", c) and not re.search(r"(depicts|shows the)", c[:40])][:14]
    words = sum(s["n"] for p in parsed["paragraphs"] for s in p["sents"])
    lines = [f"# Study notes: {r['title']}", "", f"Venue/year: {r['venue']} {r['year']}", f"Original length: about {words} words",
             "", "## Abstract (summary of the study; do not copy its sentences)", abstract or "(none)", "",
             "## Section headings of the original", *[f"- {h}" for h in heads[:30]], "",
             "## Figure and table captions of the original (what was measured and shown)", *[f"- {c}" for c in caps]]
    return "\n".join(lines)


def samples(r, pool):
    others = [o for o in pool if o["work_id"] != r["work_id"] and
              (o["group"] == "tokey_first") == (r["group"] == "tokey_first")]
    rnd = random.Random(r["doc_id"])
    rnd.shuffle(others)
    want = ["introduction", "methodology", "results"]
    got = []
    for o in others:
        parsed = load(o["doc_id"])
        for st in want[len(got):]:
            ps = [p for p in parsed["paragraphs"] if p.get("sec_type") == st and 70 <= sum(s["n"] for s in p["sents"]) <= 180]
            if ps:
                got.append((st, para_text(ps[min(1, len(ps) - 1)])))
            break
        if len(got) == 3:
            break
    return "\n\n".join(f"### Sample {i + 1} ({st})\n{t}" for i, (st, t) in enumerate(got))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    docs = pick_docs()
    tokey = sorted([r for r in docs if r["group"] == "tokey_first"], key=lambda r: r["work_id"])
    clay = sorted([r for r in docs if r["group"] != "tokey_first"], key=lambda r: r["doc_id"])
    rnd = random.Random(11)
    rnd.shuffle(clay)
    clay = clay[:20]
    plan = []
    models = ["opus", "sonnet", "haiku"]
    for i, r in enumerate(tokey + clay):
        key = re.sub(r"[^A-Za-z0-9]+", "-", r["doc_id"])[:60].strip("-")
        (OUT / f"{key}.md").write_text(brief(r), encoding="utf-8")
        (OUT / f"{key}_samples.md").write_text(samples(r, tokey + clay), encoding="utf-8")
        author = "tokey" if r["group"] == "tokey_first" else "claypool"
        # generic: every work, dev; a second generic version (other model) for the sealed set on a subset
        plan.append(dict(key=key, work_id=r["work_id"], author=author, set="dev", condition="generic", model=models[i % 3]))
        if i % 2 == 0:
            plan.append(dict(key=key, work_id=r["work_id"], author=author, set="dev" if i % 4 == 0 else "sealed",
                             condition="imitation", model=models[(i + 1) % 3]))
        if i % 3 == 1:
            plan.append(dict(key=key, work_id=r["work_id"], author=author, set="sealed", condition="generic",
                             model=models[(i + 2) % 3]))
    (OUT / "plan.json").write_text(json.dumps(plan, indent=1), encoding="utf-8")
    import collections
    print(len(tokey), "student works,", len(clay), "advisor/lab works;", len(plan), "generation jobs")
    print(collections.Counter((p["set"], p["condition"]) for p in plan))
    print(collections.Counter(p["model"] for p in plan))


if __name__ == "__main__":
    main()
