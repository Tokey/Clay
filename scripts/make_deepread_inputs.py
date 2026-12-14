"""Input bundles for the deep read of every author paper (one representative document per work).

    python -I scripts/make_deepread_inputs.py "H:/Project Clay/Clay"

For every work of the authors (groups tokey_first, tokey_coauthor, claypool_first, claypool_lab) it picks one
document: the one already dissected in analysis/anatomy/ if there is one (mode "voice": only the voice pass is
still to do), else the edited publication (conference or journal before a tech report or thesis, newest first;
mode "full"). The text comes from analysis/papers_txt/<doc_id>.txt, or is rebuilt from corpus/parsed/<doc_id>.pkl
in the same layout when that file is missing. Bundles are capped at 90 KB.

Writes analysis/module_inputs/deepread/<doc_id>.txt and analysis/module_inputs/deepread/manifest.json.
"""
import collections
import csv
import json
import pickle
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
CAP = 90 * 1024
GROUPS = ("tokey_first", "tokey_coauthor", "claypool_first", "claypool_lab")
TYPE_RANK = {"Conference": 0, "Journal": 1, "Paper": 2, "TR": 3, "Book": 4}


def text_from_pickle(r):
    p = pickle.loads((ROOT / "corpus" / "parsed" / f"{r['doc_id']}.pkl").read_bytes())
    out = [f"# {p.get('title') or r['title']}",
           f"doc_id: {r['doc_id']} | group: {r['group']} | year: {r['year']} | venue: {r['venue']} | type: {r['section_type']}", ""]
    last, n = None, 0
    for para in p["paragraphs"]:
        h = (para.get("number") or "", para.get("heading") or "", para.get("sec_type") or "")
        if h != last:
            out += ["", f"## {h[0]} {h[1]}  [{h[2]}]"]
            last = h
        n += 1
        txt = para.get("prepared") or para.get("raw") or " ".join(s.get("text", "") for s in para.get("sents", []))
        out.append(f"[P{n}] {txt}")
    caps = p.get("captions") or []
    if caps:
        out += ["", "## CAPTIONS (as extracted)"] + [f"- {c if isinstance(c, str) else c.get('text', '')}" for c in caps]
    return "\n".join(out) + "\n"


def main():
    rows = [r for r in csv.DictReader(open(ROOT / "corpus" / "corpus_index.csv", encoding="utf-8"))
            if r["usable"] == "True" and r["group"] in GROUPS]
    txt_dir, ana_dir = ROOT / "analysis" / "papers_txt", ROOT / "analysis" / "anatomy"
    out_dir = ROOT / "analysis" / "module_inputs" / "deepread"
    out_dir.mkdir(parents=True, exist_ok=True)
    have_ana = {p.stem for p in ana_dir.glob("*.md")}
    by_work = collections.defaultdict(list)
    for r in rows:
        by_work[(r["group"], r["work_id"])].append(r)
    manifest = []
    for (group, work), docs in sorted(by_work.items()):
        done = [d for d in docs if d["doc_id"] in have_ana]
        if done:
            pick, mode = done[0], "voice"
        else:
            docs = sorted(docs, key=lambda d: (TYPE_RANK.get(d["section_type"], 5),
                                               -(int(d["year"]) if d["year"].isdigit() else 0)))
            with_txt = [d for d in docs if (txt_dir / f"{d['doc_id']}.txt").exists()]
            pick, mode = (with_txt or docs)[0], "full"
        src = txt_dir / f"{pick['doc_id']}.txt"
        text = src.read_text(encoding="utf-8") if src.exists() else text_from_pickle(pick)
        data = text.encode("utf-8")
        if len(data) > CAP:
            text = data[:CAP].decode("utf-8", errors="ignore") + "\n[... bundle cut at 90 KB ...]\n"
        (out_dir / f"{pick['doc_id']}.txt").write_text(text, encoding="utf-8")
        manifest.append(dict(doc_id=pick["doc_id"], work_id=work, group=group, year=pick["year"], venue=pick["venue"],
                             type=pick["section_type"], title=pick["title"], mode=mode, kb=round(len(text.encode("utf-8")) / 1024, 1),
                             rebuilt=not src.exists()))
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    c = collections.Counter((m["group"], m["mode"]) for m in manifest)
    print(len(manifest), "works:", dict(c), "| rebuilt from pickles:", sum(m["rebuilt"] for m in manifest))


if __name__ == "__main__":
    main()
