"""Extract, clean and label every paper in the corpus.

Usage: python build_corpus.py <project_root>

Reads:
  corpus/claypool/manifest.json      (from download_claypool.py)
  corpus/tokey/<venue>/*.pdf         (the user's papers)
  corpus/impostors/**/*.pdf          (papers by other authors, optional)
  $CLAY_LIT_DIR/*/*.pdf              (optional: a folder of related-work PDFs by other authors, one subfolder per paper)
Writes:
  corpus/text/<doc_id>.json          structured clean text per paper
  corpus/corpus_index.csv            one row per paper with group, work and metadata
  corpus/vocab.json                  corpus vocabulary used for de-hyphenation

Groups:
  tokey_first      first-author papers of the user (their own voice)
  tokey_coauthor   the user's papers where someone else is first author
  claypool_first   Claypool is first author
  claypool_lab     Claypool co-author, a student first (lab voice, edited by Claypool)
  impostor         papers by other authors (topic-matched controls)
"""
import collections
import concurrent.futures as cf
import csv
import hashlib
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
sys.path.insert(0, str(ROOT / "evaluator"))
from clayvaluator.ingest import Dehyphenator, extract_pdf  # noqa: E402

LIT_DIR = Path(os.environ.get("CLAY_LIT_DIR", "corpus/related_literature"))
USER = "Samin Shahriar Tokey"

# The user's own folder: which papers they first-authored (from their README and the PDFs).
TOKEY_FOLDER_FIRST = {
    "Effects of Network Latency on the Peekers Advantage in First-person Shooter Games.pdf": True,
    "Effects of Adaptive Time Delay on First Person Shooter Games.pdf": True,
    "Last Stand - A First Person Shooter Game for User Studies on the Effects of Network Delay on Players.pdf": True,
    "Demonstration of Network Latency and the Peeker's Advantage in First-person Shooter Games.pdf": True,
    "Adaptive Time Delay for Improving Player Experience and Fairness in First-Person Shooter Games with Network Latency.pdf": True,
    "Impact of Frametime Spikes on Performance and Quality of Experience in Platformer Games.pdf": True,
    "Impact of Graphical Fidelity and Frame-Time Stutter in aFirst-Person Shooter Game.pdf": True,
    "Improving Player Experience and Fairness Using adaptive Time-Delay on First-Person Shooters.pdf": True,
    "Pushing the Limits - Frame Rate Benefits to Players for up to 500 Hz in First Person Shooter Games.pdf": True,
    "Lead Rush - A First-Person Shooter for User Studies and  Understanding Effects of Frame Time Spikes.pdf": True,
    "Timing Matters - The Impact of Event-Specific Frametime Spikes in First-Person Shooter Games.pdf": True,
    "Exploring player agency in educational video games.pdf": False,
    "Exploring Content Integration in Educational Video Games.pdf": False,
    "Grayscale Portrait Colorization using CNNs and Pretrained VGG-Face Descriptor.pdf": False,
    "Grayscale Portrait Colorization using Optimization and MTCNN Face Detector.pdf": False,
    "Attune for You - Exploring Solarpunk Through Decolonial Design.pdf": False,
}

SKIP_NAME = re.compile(r"slides|poster|survey|consent|questionnaire|talk|presentation|handout|flyer|screenshot|"
                       r"appendix|supplement|errata|cover", re.I)
PRIORITY = ["paper-final", "camera", "final", "paper", "paper-preprint", "paper-fixed", "claypool-final",
            "demo-paper", "draft"]


def index_path(pdf):
    """The PDF path as stored in corpus_index.csv: relative to the project root (forward slashes) when the file
    is inside it, so that the index does not depend on where the project folder is."""
    try:
        return Path(pdf).resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        return str(pdf)


def split_authors(s):
    s = re.sub(r"\s+", " ", s).strip().rstrip(".")
    s = s.replace(", and ", ", ").replace(" and ", ", ")
    return [a.strip() for a in s.split(",") if a.strip()]


def norm_title(t):
    return re.sub(r"[^a-z0-9 ]", "", re.sub(r"\s+", " ", t.lower())).strip()


def pick_main_pdf(folder, pdfs):
    cands = [p for p in pdfs if p.get("status") in ("ok", "cached") and not SKIP_NAME.search(p["file"])]
    if not cands:
        return None
    def rank(p):
        stem = Path(p["file"]).stem.lower()
        pr = PRIORITY.index(stem) if stem in PRIORITY else len(PRIORITY)
        return (pr, -p.get("bytes", 0))
    cands.sort(key=rank)
    return folder / cands[0]["file"]


def vocab_pass(pdf):
    import pymupdf
    c = collections.Counter()
    try:
        doc = pymupdf.open(str(pdf))
        for page in doc:
            for line in page.get_text().splitlines():
                toks = re.findall(r"[A-Za-z]+(?:-[A-Za-z]+)*-?", line)
                if toks and toks[-1].endswith("-"):
                    toks = toks[:-1]  # a word broken at the line end says nothing
                for t in toks:
                    c[t.lower()] += 1
    except Exception:  # noqa: BLE001
        pass
    return c


def extract_one(args):
    doc_id, pdf, vocab_path = args
    vocab = collections.Counter(json.loads(Path(vocab_path).read_text(encoding="utf-8")))
    try:
        d = extract_pdf(pdf, Dehyphenator(vocab))
        d["error"] = ""
    except Exception as e:  # noqa: BLE001
        d = dict(title="", abstract="", sections=[], captions=[], acknowledgments="", source=str(pdf),
                 kind="pdf", error=repr(e))
    d["doc_id"] = doc_id
    return d


def shingles(text, n=7):
    w = re.findall(r"[a-z]+", text.lower())
    return {hash(" ".join(w[i:i + n])) for i in range(0, max(len(w) - n, 0), 2)}


def main():
    out_text = ROOT / "corpus" / "text"
    out_text.mkdir(parents=True, exist_ok=True)
    docs = []  # metadata rows

    # ---- Claypool site
    manifest = json.loads((ROOT / "corpus" / "claypool" / "manifest.json").read_text(encoding="utf-8"))
    seen_hash = {}
    for r in manifest:
        if not r.get("pdfs") or not r.get("folder"):
            continue
        if r["section"] == "Poster":
            continue
        folder = ROOT / "corpus" / "claypool" / r["folder"]
        pdf = pick_main_pdf(folder, r["pdfs"])
        if not pdf or not pdf.exists():
            continue
        h = hashlib.sha1(pdf.read_bytes()).hexdigest()
        if h in seen_hash:
            continue
        seen_hash[h] = r["title"]
        authors = split_authors(r["authors"])
        first = authors[0] if authors else ""
        if first == USER:
            group = "tokey_first"
        elif first == "Mark Claypool":
            group = "claypool_first"
        else:
            group = "claypool_lab"
        slug = Path(r["folder"]).name
        docs.append(dict(doc_id=f"C-{r['section'][:4]}-{slug}"[:90], group=group, source="claypool_site",
                         title=r["title"], authors="; ".join(authors), first_author=first,
                         n_authors=len(authors), claypool_pos=(authors.index("Mark Claypool") + 1
                                                               if "Mark Claypool" in authors else 0),
                         year=r["year"], venue=r["venue"], section_type=r["section"], pdf=str(pdf)))

    # ---- the user's folder
    for pdf in sorted((ROOT / "corpus" / "tokey").glob("*/*.pdf")):
        first = TOKEY_FOLDER_FIRST.get(pdf.name)
        if first is None:
            print("WARN unknown authorship, treating as co-author:", pdf.name)
            first = False
        venue = pdf.parent.name
        year = re.search(r"(19|20)\d\d", venue)
        title = pdf.stem
        h = hashlib.sha1(pdf.read_bytes()).hexdigest()
        # if the identical file came from Claypool's site, keep the user's copy and drop the other
        docs = [d for d in docs if not (Path(d["pdf"]).exists()
                                        and hashlib.sha1(Path(d["pdf"]).read_bytes()).hexdigest() == h)]
        docs.append(dict(doc_id=f"T-{re.sub(r'[^A-Za-z0-9]+', '-', venue)}-{re.sub(r'[^A-Za-z0-9]+', '-', title)[:50]}",
                         group="tokey_first" if first else "tokey_coauthor", source="user_folder",
                         title=title, authors=(USER if first else ""), first_author=(USER if first else ""),
                         n_authors=0, claypool_pos=0, year=year.group(0) if year else ("2024" if "Thesis" in venue else ""),
                         venue=venue, section_type=("Thesis" if "Thesis" in venue else "Paper"), pdf=str(pdf)))

    # ---- impostors: related-work PDFs by other authors (+ anything placed in corpus/impostors)
    imp = []
    if LIT_DIR.exists():
        for sub in sorted(LIT_DIR.iterdir()):
            if sub.is_dir():
                for pdf in sorted(sub.glob("*.pdf"))[:1]:
                    imp.append((sub.name, pdf, "related_literature"))
    for pdf in sorted((ROOT / "corpus" / "impostors").glob("**/*.pdf")):
        imp.append((pdf.parent.name + "-" + pdf.stem, pdf, pdf.parent.parent.name if pdf.parent.parent.name != "impostors" else pdf.parent.name))
    for name, pdf, src in imp:
        meta = {}
        mj = pdf.with_suffix(".json")
        if mj.exists():
            meta = json.loads(mj.read_text(encoding="utf-8"))
        year = meta.get("year") or (re.search(r"(19|20)\d\d", name).group(0) if re.search(r"(19|20)\d\d", name) else "")
        docs.append(dict(doc_id=f"I-{re.sub(r'[^A-Za-z0-9]+', '-', name)[:70]}", group="impostor", source=src,
                         title=meta.get("title", name), authors="; ".join(meta.get("authors", [])),
                         first_author=(meta.get("authors") or [""])[0], n_authors=len(meta.get("authors", [])),
                         claypool_pos=0, year=str(year), venue=meta.get("venue", src),
                         section_type="Paper", pdf=str(pdf)))

    # unique ids
    seen = collections.Counter()
    for d in docs:
        seen[d["doc_id"]] += 1
        if seen[d["doc_id"]] > 1:
            d["doc_id"] += f"-{seen[d['doc_id']]}"
    print(f"{len(docs)} documents to extract:", collections.Counter(d["group"] for d in docs))

    # ---- pass 1: vocabulary for de-hyphenation
    vocab = collections.Counter()
    with cf.ProcessPoolExecutor(max_workers=8) as ex:
        for c in ex.map(vocab_pass, [d["pdf"] for d in docs], chunksize=4):
            vocab.update(c)
    vocab_path = ROOT / "corpus" / "vocab.json"
    vocab_path.write_text(json.dumps({k: v for k, v in vocab.items() if v >= 2}), encoding="utf-8")
    print("vocab size", len(vocab))

    # ---- pass 2: structured extraction
    results = {}
    with cf.ProcessPoolExecutor(max_workers=8) as ex:
        for d in ex.map(extract_one, [(d["doc_id"], d["pdf"], str(vocab_path)) for d in docs], chunksize=2):
            results[d["doc_id"]] = d
    for d in docs:
        x = results[d["doc_id"]]
        paras = [p for s in x["sections"] for p in s["paragraphs"]]
        d["n_words"] = sum(len(p.split()) for p in paras)
        d["n_paragraphs"] = len(paras)
        d["n_sections"] = len(x["sections"])
        d["has_abstract"] = bool(x.get("abstract"))
        d["extract_error"] = x.get("error", "")
        d["usable"] = d["n_words"] >= 800 and not d["extract_error"]
        x.update({k: d[k] for k in ("group", "title", "authors", "first_author", "year", "venue", "section_type",
                                    "source")})
        x["title_extracted"] = x.get("title", "")
        (out_text / f"{d['doc_id']}.json").write_text(json.dumps(x, ensure_ascii=False, indent=1), encoding="utf-8")

    # ---- work grouping: versions of the same paper (TR / conference / journal / thesis) share a work id
    usable = [d for d in docs if d["usable"]]
    sh = {}
    for d in usable:
        x = results[d["doc_id"]]
        sh[d["doc_id"]] = shingles(" ".join(p for s in x["sections"] for p in s["paragraphs"]))
    parent = {d["doc_id"]: d["doc_id"] for d in docs}

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    ids = [d["doc_id"] for d in usable]
    links = []
    for i in range(len(ids)):
        a = sh[ids[i]]
        if not a:
            continue
        for j in range(i + 1, len(ids)):
            b = sh[ids[j]]
            if not b:
                continue
            inter = len(a & b)
            if not inter:
                continue
            containment = inter / min(len(a), len(b))
            if containment >= 0.12:
                parent[find(ids[i])] = find(ids[j])
                links.append((ids[i], ids[j], round(containment, 3)))
    for d in docs:
        d["work_id"] = find(d["doc_id"])
    with open(ROOT / "corpus" / "work_links.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["doc_a", "doc_b", "containment"])
        w.writerows(links)

    cols = ["doc_id", "group", "work_id", "usable", "year", "title", "authors", "first_author", "n_authors",
            "claypool_pos", "venue", "section_type", "source", "n_words", "n_paragraphs", "n_sections",
            "has_abstract", "extract_error", "pdf"]
    with open(ROOT / "corpus" / "corpus_index.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for d in sorted(docs, key=lambda d: (d["group"], d["year"], d["doc_id"])):
            w.writerow(dict(d, pdf=index_path(d["pdf"])))
    print("usable by group:", collections.Counter(d["group"] for d in docs if d["usable"]))
    print("words by group:", {g: sum(d["n_words"] for d in docs if d["usable"] and d["group"] == g)
                              for g in sorted({d["group"] for d in docs})})
    print("work links:", len(links), "| distinct works among usable:", len({d["work_id"] for d in usable}))


if __name__ == "__main__":
    main()
