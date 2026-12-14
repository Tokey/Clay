"""Exemplars in the overlap of the two voices: authentic passages that BOTH profiles score highly.

    python -I scripts/make_dual_exemplars.py . [--min 0.93] [--per 6] [--since 2018]

A paper written in the student's voice alone can score low on the advisor profile (the student's own papers range
from about 0.66 to 0.97 there). The passages picked here are ~500-word chunks from the student's first-author papers
and from recent advisor and lab papers for which the held-out score of the dev model is high on both profiles.
They show what text accepted as both voices looks like, section by section.

Reads  validation/results/chunk_scores_dev.csv (held-out chunk scores of the dev model; never the sealed model)
       corpus/parsed/<doc_id>.pkl
Writes skill/lexiclay/exemplars/both_<section>.md  and  analysis/features/dual_exemplars.csv
"""
import argparse
import collections
import csv
import pickle
import sys
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("root", nargs="?", default=".")
ap.add_argument("--min", type=float, default=0.93, help="lowest score allowed on either profile")
ap.add_argument("--per", type=int, default=6, help="passages per section type and author group")
ap.add_argument("--since", type=int, default=2018, help="earliest year for advisor and lab papers (later papers take priority)")
ap.add_argument("--max-per-doc", type=int, default=2)
a = ap.parse_args()
ROOT = Path(a.root)
sys.path.insert(0, str(ROOT / "evaluator"))
from clayvaluator.features import make_chunks  # noqa: E402

SECTIONS = ["abstract", "introduction", "related_work", "methodology", "results", "discussion", "limitations", "conclusion"]
idx = {r["doc_id"]: r for r in csv.DictReader(open(ROOT / "corpus" / "corpus_index.csv", encoding="utf-8"))}
rows = list(csv.DictReader(open(ROOT / "validation" / "results" / "chunk_scores_dev.csv", encoding="utf-8")))


def year(doc_id):
    y = idx.get(doc_id, {}).get("year", "")
    return int(y) if y.isdigit() else 0


cands = collections.defaultdict(list)   # (section, who) -> [(low, year, row)]
for r in rows:
    g = r["group"]
    if g not in ("tokey_first", "claypool_first", "claypool_lab"):
        continue
    try:
        s, c = float(r["tokey_stacked"]), float(r["claypool_stacked"])
    except ValueError:
        continue
    if g != "tokey_first" and year(r["doc_id"]) < a.since:
        continue
    if "Thesis" in r["doc_id"]:
        continue
    secs = [x for x in r["sec_types"].replace("|", ";").split(";") if x]
    if not secs:
        continue
    low = min(s, c)
    if low < a.min:
        continue
    who = "student" if g == "tokey_first" else "advisor"
    for sec in set(secs):
        if sec in SECTIONS:
            share = secs.count(sec) / len(secs)
            cands[(sec, who)].append((low, year(r["doc_id"]), len(secs) == 1, r, s, c))

_cache = {}


def chunk_text(doc_id, k):
    if doc_id not in _cache:
        pk = ROOT / "corpus" / "parsed" / f"{doc_id}.pkl"
        _cache[doc_id] = make_chunks(pickle.loads(pk.read_bytes()), 500) if pk.exists() else []
    ch = _cache[doc_id]
    return ch[k] if k < len(ch) else None


out_rows = []
for sec in SECTIONS:
    parts = [f"# Exemplars in both voices: {sec.replace('_', ' ')}\n",
             "Authentic passages (about 500 words each) that the dev model scores at "
             f"{a.min:.2f} or higher on BOTH the student profile and the advisor profile, held out from training.\n"
             "Use them when a draft scores well for one author and low for the other (module 11, section 5.6): they show\n"
             "text that reads as both. Never copy sentences (the copy guard removes 7-word overlaps).\n"]
    n_sec = 0
    for who in ("student", "advisor"):
        lst = cands.get((sec, who), [])
        # single-section passages first, then the newest papers, then the higher of the two scores
        lst.sort(key=lambda t: (-int(t[2]), -t[1], -t[0]))
        per_doc = collections.Counter()
        seen_work = collections.Counter()
        picked = []
        for low, y, single, r, s, c in lst:
            w = r["work_id"]
            if per_doc[r["doc_id"]] >= a.max_per_doc or seen_work[w] >= a.max_per_doc:
                continue
            ch = chunk_text(r["doc_id"], int(r["chunk"]))
            if ch is None:
                continue
            per_doc[r["doc_id"]] += 1
            seen_work[w] += 1
            picked.append((r, s, c, y, ch))
            if len(picked) >= a.per:
                break
        if not picked:
            continue
        parts.append(f"\n## From the {'student' + chr(39) + 's first-author papers' if who == 'student' else 'advisor' + chr(39) + 's and the lab' + chr(39) + 's papers (' + str(a.since) + ' and later)'}\n")
        for r, s, c, y, ch in picked:
            title = idx.get(r["doc_id"], {}).get("title", r["doc_id"])
            heads = []
            for loc in ch["locs"]:
                if loc[3] and (not heads or heads[-1] != loc[3]):
                    heads.append(loc[3])
            parts.append(f"\n### {title} ({r['doc_id']}, {y})\n")
            parts.append(f"Sections: {' / '.join(heads[:4])}. Scores: student {s:.2f}, advisor {c:.2f}.\n")
            for para in ch["paragraphs"]:
                txt = " ".join(x["text"] for x in para).strip()
                if txt:
                    parts.append("\n" + txt + "\n")
            out_rows.append(dict(section=sec, who=who, doc_id=r["doc_id"], chunk=r["chunk"], year=y,
                                 student=round(s, 3), advisor=round(c, 3), n_words=ch["n_words"]))
            n_sec += 1
    if n_sec:
        f = ROOT / "skill" / "lexiclay" / "exemplars" / f"both_{sec}.md"
        f.write_text("".join(parts), encoding="utf-8", newline="\n")
        print(f"{sec:13s} {n_sec:2d} passages  {f.stat().st_size / 1024:.0f} KB")
    else:
        print(f"{sec:13s}  none above {a.min}")

fo = ROOT / "analysis" / "features" / "dual_exemplars.csv"
with open(fo, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["section", "who", "doc_id", "chunk", "year", "student", "advisor", "n_words"])
    w.writeheader()
    w.writerows(out_rows)
print("wrote", fo, len(out_rows), "rows")
