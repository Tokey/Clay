"""Compact, mechanical digests of the corpus and the anatomies, used as module-writer inputs and as skill content.

    python -I scripts/build_digests.py "H:/Project Clay"

Writes
  analysis/digests/moves_<author>.md            per paper and section: purpose + "[P#] move label | template"
  analysis/digests/structure_stats.md           section order, paragraphs/words per section, figures per paper (corpus)
  analysis/digests/figures_summary.md           chart types per author and section, caption conventions
  skill/clay-paper-writer/exemplars/<sec>.md     authentic paragraphs of the student's papers in order, with move labels
  skill/clay-paper-writer/exemplars/advisor_<sec>.md   the same for the advisor/lab papers
  skill/clay-paper-writer/modules/07-phrasebank.md      verbatim phrasing by move and author + slot templates
"""
import collections
import csv
import json
import pickle
import re
import statistics
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
AN = ROOT / "analysis" / "anatomy"
DG = ROOT / "analysis" / "digests"
SK = ROOT / "skill" / "clay-paper-writer"
CFIRST = re.compile(r"2009_perspective|2010_precision|2014_cloud|2015_twitch|2020_delay-motion|2018_bbr-prime|2013_dragonfly|2016_delay-action-ism")
SEC_ORDER = ["abstract", "introduction", "related_work", "methodology", "results", "discussion", "limitations",
             "future_work", "conclusion"]


def author_of(doc_id):
    if doc_id.startswith("T-") or "fps-500-tomm" in doc_id:
        return "tokey"
    return "claypool"


def split_sections(text):
    parts, cur = {}, None
    for line in text.split("\n"):
        m = re.match(r"^## (\d)\.", line)
        if m:
            cur = int(m.group(1))
            parts[cur] = []
            continue
        if cur:
            parts[cur].append(line)
    return {k: "\n".join(v).strip() for k, v in parts.items()}


def read_paper_txt(doc_id):
    p = ROOT / "analysis" / "papers_txt" / f"{doc_id}.txt"
    if not p.exists():
        return {}, {}
    paras, heads = {}, {}
    head, st = "", ""
    for line in p.read_text(encoding="utf-8").split("\n"):
        if line.startswith("## CAPTIONS") or line.startswith("## FIGURE"):
            break
        m = re.match(r"^##\s+(.*?)\s+\[(\w+)\]\s*$", line)
        if m:
            head, st = m.group(1).strip(), m.group(2)
            continue
        m = re.match(r"^\[P(\d+)\]\s+(.*)$", line)
        if m:
            paras[int(m.group(1))] = m.group(2)
            heads[int(m.group(1))] = (head, st)
    return paras, heads


def moves(sec2):
    """[(heading_line, [(pnum, label, template)])]"""
    out, cur = [], None
    for line in sec2.split("\n"):
        if line.startswith("### "):
            cur = (line[4:].strip(), [])
            out.append(cur)
            continue
        m = re.match(r"^\s*[-*]?\s*\[P(\d+)\]\s*(.*)$", line)
        if m and cur is not None:
            rest = m.group(2)
            tmpl = ""
            if "| template:" in rest:
                rest, tmpl = rest.split("| template:", 1)
            label = rest.split(":", 1)[0].strip(" *")
            cur[1].append((int(m.group(1)), label[:120], tmpl.strip().strip('"')[:400]))
    return out


def main():
    DG.mkdir(parents=True, exist_ok=True)
    (SK / "exemplars").mkdir(parents=True, exist_ok=True)
    (SK / "modules").mkdir(parents=True, exist_ok=True)
    anat = {f.stem: split_sections(f.read_text(encoding="utf-8")) for f in sorted(AN.glob("*.md"))}
    titles = {f.stem: (re.match(r"# Anatomy: (.+)", f.read_text(encoding="utf-8")) or [None, f.stem])[1]
              for f in sorted(AN.glob("*.md"))}

    # 1. move digests + exemplars
    mv_out = {"tokey": [], "claypool": []}
    ex = collections.defaultdict(lambda: collections.defaultdict(list))  # author -> sec_type -> blocks
    templates = collections.defaultdict(lambda: collections.defaultdict(list))  # author -> sec_type -> templates
    for doc, secs in anat.items():
        a = author_of(doc)
        paras, heads = read_paper_txt(doc)
        mv = moves(secs.get(2, ""))
        lines = [f"\n## {doc}\n{titles[doc]}"]
        label_of = {}
        for h, items in mv:
            lines.append(f"### {h}")
            for pn, label, tmpl in items:
                lines.append(f"[P{pn}] {label}" + (f" | {tmpl}" if tmpl else ""))
                label_of[pn] = label
                st = heads.get(pn, ("", "other"))[1]
                if tmpl:
                    templates[a][st].append((doc, pn, label, tmpl))
        mv_out[a].append("\n".join(lines))
        by_sec = collections.defaultdict(list)
        for pn in sorted(paras):
            head, st = heads[pn]
            by_sec[st].append((pn, head, paras[pn]))
        for st, items in by_sec.items():
            block = [f"\n### {titles[doc]}  ({doc})"]
            last_h = None
            for pn, head, text in items:
                if head != last_h:
                    block.append(f"\n**{head}**")
                    last_h = head
                lab = label_of.get(pn)
                block.append(f"[P{pn}]{' <' + lab + '>' if lab else ''} {text}")
            ex[a][st].append("\n".join(block))
    for a, chunks in mv_out.items():
        (DG / f"moves_{a}.md").write_text(f"# Move maps ({a} papers): section purpose and per-paragraph move | template\n" +
                                          "\n".join(chunks), encoding="utf-8")
    for a in ex:
        for st, blocks in ex[a].items():
            if st in ("other", "front"):
                continue
            name = f"{st}.md" if a == "tokey" else f"advisor_{st}.md"
            who = "the student's first-author papers" if a == "tokey" else "Claypool's first-author and lab papers"
            hdr = (f"# Exemplars: {st.replace('_', ' ')} ({who})\n\n"
                   "Authentic paragraphs, in order, each tagged with its move label from the anatomy (<label>).\n"
                   "Use them to seed drafting: read 2-3 that match the study type, then write new text with the same moves,\n"
                   "sentence shapes and level of detail. Never copy sentences (the evaluator's copy guard removes 7-word overlaps).\n")
            (SK / "exemplars" / name).write_text(hdr + "\n".join(blocks) + "\n", encoding="utf-8")

    # 2. structure statistics from the parsed corpus
    rows = [r for r in csv.DictReader(open(ROOT / "corpus" / "corpus_index.csv", encoding="utf-8")) if r["usable"] == "True"]
    groups = {"tokey_first": "student", "claypool_first": "advisor", "claypool_lab": "lab"}
    seen_work = set()
    per = collections.defaultdict(lambda: collections.defaultdict(list))
    orders = collections.defaultdict(collections.Counter)
    figs = collections.defaultdict(list)
    for r in sorted(rows, key=lambda r: -int(r["n_words"] or 0)):
        g = groups.get(r["group"])
        y = int(r["year"]) if r["year"].isdigit() else 0
        if not g or (g != "student" and y < 2010) or r["work_id"] in seen_work:
            continue
        seen_work.add(r["work_id"])
        pk = ROOT / "corpus" / "parsed" / f"{r['doc_id']}.pkl"
        if not pk.exists():
            continue
        parsed = pickle.loads(pk.read_bytes())
        ps = parsed["paragraphs"]
        per[g]["total_words"].append(sum(s["n"] for p in ps for s in p["sents"]))
        seq = []
        for p in ps:
            st = p.get("sec_type", "other")
            if not seq or seq[-1] != st:
                seq.append(st)
        orders[g][" > ".join(s for s in seq if s in SEC_ORDER)] += 1
        for st in SEC_ORDER:
            sp = [p for p in ps if p.get("sec_type") == st]
            per[g][f"{st}:present"].append(1 if sp else 0)
            if sp:
                per[g][f"{st}:paragraphs"].append(len(sp))
                per[g][f"{st}:words"].append(sum(s["n"] for p in sp for s in p["sents"]))
                per[g][f"{st}:sent_per_para"].append(statistics.mean(len(p["sents"]) for p in sp))
        caps = parsed.get("captions", [])
        figs[g].append((sum(1 for c in caps if re.match(r"^\s*(Fig|Figure)", c)),
                        sum(1 for c in caps if re.match(r"^\s*(Table|TABLE)", c))))
        per[g]["n_subsections"].append(sum(1 for n, h, l in parsed["headings"] if n and "." in n))

    def q(v, x):
        v = sorted(v)
        return v[min(len(v) - 1, int(x * (len(v) - 1) + 0.5))] if v else float("nan")

    L = ["# Corpus structure statistics (one document per work; student = all first-author papers, advisor/lab = 2010+)", "",
         "Values: median [10th-90th percentile] across papers. 'present' = share of papers with that section type.", ""]
    for g in ("student", "advisor", "lab"):
        n = len(per[g]["total_words"])
        L.append(f"## {g} (n = {n} papers)")
        L.append(f"- total body words: {q(per[g]['total_words'], .5):.0f} [{q(per[g]['total_words'], .1):.0f}-{q(per[g]['total_words'], .9):.0f}]")
        fl = [f for f, t in figs[g]]
        tl = [t for f, t in figs[g]]
        L.append(f"- figures per paper: {q(fl, .5)} [{q(fl, .1)}-{q(fl, .9)}]; tables per paper: {q(tl, .5)} [{q(tl, .1)}-{q(tl, .9)}]")
        L.append(f"- numbered subsections: {q(per[g]['n_subsections'], .5)} [{q(per[g]['n_subsections'], .1)}-{q(per[g]['n_subsections'], .9)}]")
        L.append("")
        L.append("| section | present | paragraphs | words | sentences/paragraph |")
        L.append("|---|---|---|---|---|")
        for st in SEC_ORDER:
            pres = per[g][f"{st}:present"]
            if not pres:
                continue
            pa, wo, sp = per[g][f"{st}:paragraphs"], per[g][f"{st}:words"], per[g][f"{st}:sent_per_para"]
            L.append(f"| {st} | {sum(pres) / len(pres):.2f} | " +
                     (f"{q(pa, .5)} [{q(pa, .1)}-{q(pa, .9)}] | {q(wo, .5):.0f} [{q(wo, .1):.0f}-{q(wo, .9):.0f}] | {q(sp, .5):.1f} [{q(sp, .1):.1f}-{q(sp, .9):.1f}] |" if pa else "- | - | - |"))
        L.append("")
        L.append("Most common section orders:")
        for o, c in orders[g].most_common(6):
            L.append(f"- ({c}) {o}")
        L.append("")
    (DG / "structure_stats.md").write_text("\n".join(L), encoding="utf-8")

    # 3. figures summary from the anatomy figure lines
    ft = list(csv.DictReader(open(AN / "figures_table.csv", encoding="utf-8")))
    kinds = [("table", r"^tab|table"), ("screenshot", r"screenshot|screen shot|photo|picture|image of"),
             ("diagram", r"diagram|flow|schematic|architecture|timeline|illustrat|sequence|testbed|map|layout"),
             ("box", r"box"), ("cdf", r"cdf|cumulative"), ("histogram", r"histogram"), ("scatter", r"scatter"),
             ("bar", r"bar"), ("line", r"line|point|marker|curve|trend"), ("heatmap", r"heat")]

    def kind(r):
        s = (r["item"] + " " + r["chart"]).lower()
        if s.startswith("tab"):
            return "table"
        for k, rx in kinds[1:]:
            if re.search(rx, r["chart"].lower()):
                return k
        return "other"

    def sec(r):
        s = r["section"].lower()
        for st, rx in [("introduction", r"§\s?1\b|intro"), ("related_work", r"§\s?2\b|related"), ("methodology", r"§\s?3|method|setup|study|game|system|design"),
                       ("results", r"§\s?4|§\s?5|result|analysis|evaluation"), ("discussion", r"discuss"), ("appendix", r"append")]:
            if re.search(rx, s):
                return st
        return "other"

    L = ["# Figures and tables in the 27 deep-read papers (from the anatomies)", ""]
    for a in ("tokey", "claypool"):
        rs = [r for r in ft if r["author"] == a]
        papers = len({r["doc"] for r in rs})
        L.append(f"## {'student' if a == 'tokey' else 'advisor + lab'}: {len(rs)} figures/tables in {papers} papers")
        c = collections.Counter(kind(r) for r in rs)
        L.append("- by kind: " + ", ".join(f"{k} {v}" for k, v in c.most_common()))
        cs = collections.Counter((sec(r), kind(r)) for r in rs)
        for st in ("introduction", "methodology", "results", "discussion", "appendix", "other"):
            items = [(k, v) for (s, k), v in cs.items() if s == st]
            if items:
                L.append(f"- in {st}: " + ", ".join(f"{k} {v}" for k, v in sorted(items, key=lambda kv: -kv[1])))
        ci = sum(1 for r in rs if re.search(r"95\s?%|confidence", r["encoding"] + r["caption"], re.I))
        eb = sum(1 for r in rs if re.search(r"error bar|whisker|CI", r["encoding"], re.I))
        L.append(f"- mentions of 95% CI in encoding/caption: {ci}; error bars: {eb}")
        L.append("- examples of caption descriptions (verbatim from the anatomies):")
        for r in rs[:: max(1, len(rs) // 14)][:14]:
            L.append(f"  - {r['item']} | {r['chart'][:80]} | {r['caption'][:150]}")
        L.append("")
    (DG / "figures_summary.md").write_text("\n".join(L), encoding="utf-8")

    # 4. phrasebank module
    ph = json.loads((AN / "phrases.json").read_text(encoding="utf-8"))
    CAT_TITLE = {"section_openers": "Section openers", "paragraph_openers": "Paragraph openers", "transitions": "Transitions",
                 "figures_tables": "Introducing and reading figures and tables", "results_numbers": "Reporting results and numbers",
                 "statistics": "Statistical reporting", "game_system": "Describing the game or system",
                 "procedure": "Procedure, participants and hardware", "citing": "Citing prior work",
                 "hedging": "Hedging and scoping claims", "limitations": "Limitations", "future_work": "Future work",
                 "conclusion": "Conclusion closers", "abstract": "Abstract sentences", "other": "Other"}
    order = list(CAT_TITLE)
    L = ["# Module 07: Phrasebank", "",
         "Verbatim sentences from the deep-read papers (each <= 25 words), grouped by rhetorical move, then by author.",
         "Student = the PhD student's first-author papers (priority); Advisor/lab = Claypool first-author and lab papers.",
         "After the quotes, slot templates per section (from the move maps).", "",
         "How to use: pick the move you are writing, read 5-10 quotes from the student list (then the advisor list),",
         "and write a NEW sentence with the same shape, length and register. Do not paste quotes: any shared run of 7+",
         "words is removed by the evaluator's copy guard and counts against the paper. Typos marked [sic] in the",
         "originals are not style: do not reproduce them.", "", "## Contents", ""]
    for c in order:
        L.append(f"- {CAT_TITLE[c]}")
    L.append("- Slot templates by section")
    for c in order:
        items = [p for p in ph if p["category"] == c]
        if not items:
            continue
        L += ["", f"## {CAT_TITLE[c]}", ""]
        for a, who in (("tokey", "Student"), ("claypool", "Advisor/lab")):
            sub = [p for p in items if p["author"] == a]
            if not sub:
                continue
            L.append(f"### {who} ({len(sub)})")
            seen = set()
            for p in sub:
                k = p["text"].lower()[:60]
                if k in seen:
                    continue
                seen.add(k)
                L.append(f"- \"{p['text']}\" ({p['doc'][:34]}{', P' + p['para'].lstrip('P') if p['para'] else ''})")
            L.append("")
    L += ["", "## Slot templates by section", "",
          "Each line: move label | template. {slots} are to be filled with the new study's content."]
    for a, who in (("tokey", "Student"), ("claypool", "Advisor/lab")):
        L += ["", f"### {who}"]
        for st in SEC_ORDER:
            ts = templates[a].get(st, [])
            if not ts:
                continue
            L.append(f"\n#### {st} ({len(ts)})")
            for doc, pn, label, tmpl in ts:
                L.append(f"- {label} | {tmpl}  ({doc[:28]} P{pn})")
    (SK / "modules" / "07-phrasebank.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    sizes = {p.name: round(p.stat().st_size / 1024) for p in list(DG.glob("*.md")) + list((SK / "exemplars").glob("*.md"))}
    print("digests/exemplars (KB):", sizes)
    print("phrasebank lines:", len(L))


if __name__ == "__main__":
    main()
