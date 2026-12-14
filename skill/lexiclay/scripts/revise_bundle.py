"""One revision input file per section: the text, what ClayValuator says about it, the register targets and exemplars.

    python scripts/revise_bundle.py <paper_dir> <report.json> --out <dir> [--max-kb 88] [--profile claypool]

<report.json> is the output of `python -m clayvaluator score <paper_dir>/main.tex --json <report.json>`.
For every file that main.tex inputs, and for the abstract, the script writes <out>/<name>.md with:

  1. the LaTeX source of the section;
  2. the report extract for that section (scores, register row, advice for the lagging author, rule findings,
     low passages with their pulls, lexical items);
  3. the rules for a lagging author and for the register (module 11, Sections 5.6, 5.7, 6 and 7; module 06, Sections 2.7 and 9);
  4. exemplars for that section type: passages in both voices first, then the newest advisor and student paragraphs.

A reviser reads one such file in place of four modules and three exemplar files. Nothing here calls a model.
"""
import argparse
import json
import re
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
NAMES = {"tokey": "student", "claypool": "advisor"}
REG = [("word_len_mean", "word length (letters)"), ("flesch", "Flesch reading ease"),
       ("nominalization_rate", "nominalizations per 1k words"), ("pos_num", "numbers per 100 words"),
       ("tag_vbd_share", "past-tense share of verbs"), ("passive_share", "passive share"),
       ("sent_len_mean", "sentence length (words)"), ("we_rate", "we per 1k words")]
EXEMPLAR_OF = {"abstract": "abstract", "introduction": "introduction", "related_work": "related_work",
               "methodology": "methodology", "results": "results", "discussion": "discussion",
               "limitations": "limitations", "conclusion": "conclusion", "future_work": "conclusion"}
HEAD_MAP = [("introduc", "introduction"), ("related", "related_work"), ("background", "related_work"),
            ("limitation", "limitations"), ("discussion", "discussion"), ("conclu", "conclusion"),
            ("future", "conclusion"), ("result", "results"), ("analysis", "results"), ("evaluation", "results"),
            ("method", "methodology"), ("design", "methodology"), ("study", "methodology"), ("system", "methodology")]


def md_section(text, heading_re, level):
    """The body of the Markdown section whose heading matches heading_re, up to the next heading of the same or a higher level."""
    m = re.search(rf"^{'#' * level} +{heading_re}.*$", text, re.M)
    if not m:
        return ""
    rest = text[m.end():]
    n = re.search(rf"^#{{1,{level}}} ", rest, re.M)
    return (m.group(0) + rest[: n.start() if n else len(rest)]).strip()


def register_rows(mod06, sec_type):
    """Section 2.7 of module 06, cut down to the row of this section type and the whole-paper row."""
    s27 = md_section(mod06, r"2\.7 ", 3)
    if not s27:
        return ""
    label = {"related_work": "Related work"}.get(sec_type, sec_type.capitalize())
    out, title = [], None
    for line in s27.splitlines():
        if line.startswith("**") and line.rstrip().endswith("**"):
            title = line.strip("* ")
        elif line.startswith("|") and title and (line.startswith(f"| {label} |") or line.startswith("| Whole paper |")):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) >= 3:
                out.append(f"| {title} | {cells[0]} | {cells[1]} | {cells[2]} |")
    notes = s27[s27.find("How to read it:"):] if "How to read it:" in s27 else ""
    return ("| Feature | Scope | Student median [5-95%] | Advisor median [5-95%] |\n|---|---|---|---|\n" + "\n".join(out)
            + "\n\n" + notes)


def year_of(block_head):
    m = re.search(r"[-_ ]((?:19|20)\d\d)[-_ )]", block_head)
    return int(m.group(1)) if m else 0


def newest_blocks(path, cap):
    """Paper blocks ('### title (doc_id)') of an exemplar file, newest paper first, up to cap characters."""
    if not path.exists():
        return ""
    t = path.read_text(encoding="utf-8", errors="replace")
    parts = re.split(r"(?m)^(?=### )", t)
    head, blocks = parts[0], parts[1:]
    blocks.sort(key=lambda b: -year_of(b.split("\n", 1)[0]))
    out, n = [], 0
    for b in blocks:
        if n + len(b) > cap:
            b = b[: max(0, cap - n)]
            b = b[: b.rfind("\n")] if "\n" in b else ""
        if len(b) < 400:
            break
        out.append(b.rstrip() + "\n")
        n += len(b)
        if n >= cap:
            break
    return "".join(out)


def first_blocks(path, cap):
    if not path.exists():
        return ""
    t = path.read_text(encoding="utf-8", errors="replace")
    if len(t) <= cap:
        return t
    cut = t[:cap]
    return cut[: cut.rfind("\n### ")] if "\n### " in cut[2000:] else cut[: cut.rfind("\n")]


def attr_block(attr, sec_type, lag, share=0.3, top=5):
    """Sentence map of one section: each sentence with its effect on the passage score of the lagging author."""
    col = attr["profiles"].index(lag) + 1
    rows = [s for c in attr["chunks"] for s in c["sents"] if s["sec_type"] == sec_type]
    if not rows:
        return ""
    val = lambda s: s["d"][lag] if s.get("d") else s["lin"][lag]  # noqa: E731
    order = sorted((val(s), k) for k, s in enumerate(rows) if s["n"] >= 4)
    flag = {k for v, k in order[: max(1, int(len(order) * share))] if v < 0}
    L = [f"\nSentence map for the {NAMES[lag]} (effect of each sentence on its passage's score, logit; negative pulls away). "
         f"`>>` marks the {int(share * 100)}% that pull furthest: rewrite these first. Under each: the words the n-gram "
         "classifiers count against the author there (wording and punctuation habits, not content).\n\n```\n"]
    for k, s in enumerate(rows):
        L.append(f"{'>>' if k in flag else '  '} [{val(s):+.2f}] {s['text']}\n")
        if k in flag:
            ws = [w for w in sorted(s["words"], key=lambda w: w[col])[:top] if w[col] < -0.004 and not w[0].startswith("CITE")]
            if ws:
                L.append("        away: " + "; ".join(w[0] for w in ws) + "\n")
    L.append("```\n")
    return "".join(L)


def main():
    ap = argparse.ArgumentParser(prog="revise_bundle")
    ap.add_argument("paper_dir")
    ap.add_argument("report")
    ap.add_argument("--out", required=True)
    ap.add_argument("--max-kb", type=float, default=88)
    ap.add_argument("--profile", default="", help="lagging profile (tokey or claypool); default: the one under its target")
    ap.add_argument("--attr", default="", help="JSON from `python -m clayvaluator attribute --json`: adds a sentence map")
    a = ap.parse_args()
    paper = Path(a.paper_dir)
    rep = json.loads(Path(a.report).read_text(encoding="utf-8"))
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    main_tex = (paper / "main.tex").read_text(encoding="utf-8", errors="replace")
    body = re.sub(r"(?<!\\)%.*", "", main_tex)

    scores = {p: rep["scores"][p]["score"] for p in ("tokey", "claypool")}
    lag = a.profile or min(scores, key=lambda p: scores[p])
    other = "tokey" if lag == "claypool" else "claypool"

    mod06 = (SKILL / "modules" / "06-voice.md").read_text(encoding="utf-8")
    mod11 = (SKILL / "modules" / "11-revise.md").read_text(encoding="utf-8")
    rules = "\n\n".join(x for x in (md_section(mod11, r"5\.6 ", 3), md_section(mod11, r"5\.7 ", 3),
                                    md_section(mod11, r"6\. ", 2), md_section(mod11, r"7\. ", 2)) if x)
    table9 = md_section(mod06, r"9\. ", 2)

    units = []   # (name, file or None, source text)
    m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", main_tex, re.S)
    if m:
        units.append(("00-abstract", None, m.group(1).strip()))
    for name in re.findall(r"\\input\{([^}]+)\}", body):
        f = paper / (name if name.endswith(".tex") else name + ".tex")
        if f.exists():
            units.append((f.stem, f, f.read_text(encoding="utf-8", errors="replace")))

    attr = json.loads(Path(a.attr).read_text(encoding="utf-8")) if a.attr else None
    paras = rep.get("paragraphs", [])
    written = []
    for name, f, src in units:
        if f is None:
            sec_type, mine = "abstract", [p for p in paras if p.get("sec_type") == "abstract"]
        else:
            mine = [p for p in paras if p.get("src") and str(p["src"]).split(":")[0].replace("\\", "/").endswith(f.name)]
            types = [p.get("sec_type") for p in mine if p.get("sec_type") not in (None, "other")]
            sec_type = max(set(types), key=types.count) if types else ""
            if not sec_type:
                h = re.search(r"\\section\*?\{([^}]*)\}", src)
                low = (h.group(1) if h else name).lower()
                sec_type = next((t for k, t in HEAD_MAP if k in low), "other")
        idxs = {p["i"] for p in mine}
        L = [f"# Revision input: {name} ({sec_type.replace('_', ' ')})\n"]
        L.append(f"Paper scores on the `{rep.get('model', '?')}` model: student {scores['tokey']:.3f}, advisor {scores['claypool']:.3f}, "
                 f"blend {rep['scores']['blend']['score']:.3f}. Lagging author: **{NAMES[lag]}** (target 0.90 for each author, 0.95 for the blend).\n")
        srow = rep.get("sections", {}).get(sec_type)
        if srow:
            L.append(f"This section ({srow.get('n_words', '?')} words): student {srow['tokey']:.3f}, advisor {srow['claypool']:.3f}, "
                     f"blend {srow['blend']:.3f}.\n")
        L.append("\n## 1. The section as it stands\n\n```latex\n" + src.strip() + "\n```\n")

        for sub in re.findall(r"\\input\{([^}]+)\}", re.sub(r"(?<!\\)%.*", "", src)) if f is not None else []:
            sf = paper / (sub if sub.endswith(".tex") else sub + ".tex")
            if sf.exists():
                L.append(f"\nFile it inputs, `{sub}` (values here need not be repeated in the prose):\n\n```latex\n"
                         + sf.read_text(encoding="utf-8", errors="replace").strip() + "\n```\n")
        L.append("\n## 2. What ClayValuator reports for this section\n")
        reg = next((r for r in rep.get("register", []) if r["scope"] == sec_type), None)
        doc = next((r for r in rep.get("register", []) if r["scope"] == "document"), None)
        if reg:
            L.append("\nRegister (a flag marks a value outside an author's 5-95% band: `-` below, `+` above; S student, A advisor):\n\n"
                     "| Feature | This section | Whole paper |\n|---|---|---|\n")
            for k, lab in REG:
                v, d = reg["features"].get(k), (doc or {"features": {}})["features"].get(k)
                if v:
                    L.append(f"| {lab} | {v['value']:.2f} {('**' + v['flag'] + '**') if v['flag'] else ''} | "
                             f"{d['value']:.2f} {('**' + d['flag'] + '**') if d and d['flag'] else ''} |\n" if d else
                             f"| {lab} | {v['value']:.2f} {v['flag']} | |\n")
        adv = [x for x in rep.get("advice_profile", []) if x.get("section") in (sec_type, "document")]
        if adv:
            L.append(f"\nAdvice for the {NAMES[lag]} profile (each item is safe for the other author):\n\n")
            for x in adv:
                L.append(f"- [{x['section']}] {x['detail']}. {x['message']}\n")
        fnd = [x for x in rep.get("findings", []) if (x.get("para", -1) in idxs) or
               (f is not None and x.get("src") and f.name in str(x["src"]))]
        if fnd:
            L.append("\nRule findings in this file:\n\n")
            for x in fnd[:40]:
                L.append(f"- {x['rule_id']} ({x['severity']}) {x['message']} -> {x['suggestion']}"
                         f"{' | at ' + str(x['src']) if x.get('src') else ''}{' | ' + chr(39) + x['snippet'][:90] + chr(39) if x.get('snippet') else ''}\n")
        chs = [c for c in rep.get("chunks", []) if idxs & set(c.get("paras", []))]
        if chs:
            L.append("\nPassages (about 500 words each) that overlap this section:\n\n")
            for c in chs:
                L.append(f"- starts '{c['first'][:70]}': student {c['tokey']:.2f}, advisor {c['claypool']:.2f}, blend {c['blend']:.2f}\n")
                for pull in (c.get("pulls_by_profile", {}).get(lag) or [])[:5]:
                    if isinstance(pull, dict):
                        L.append(f"    - {pull.get('name', pull.get('feature'))}: z = {pull.get('z', 0):+.1f}. {pull.get('message', '')}\n")
                    else:
                        L.append(f"    - {pull}\n")
        hab = [h for h in rep.get("habits", []) if h["scope"] in (sec_type, "document")]
        if hab:
            L.append("\nWord habits outside the authors' ranges (uses per 1,000 words; p10-p50-p90 across each author's papers). "
                     "Fix the rows for this section first; the document rows hold for the whole paper:\n\n"
                     "| Scope | Habit | Here | Student | Advisor | Flag | Do |\n|---|---|---|---|---|---|---|\n")
            for h in sorted(hab, key=lambda h: h["scope"] == "document"):
                L.append(f"| {h['scope'].replace('_', ' ')} | {h['what']} | {h['rate']:.1f} ({h['count']} uses) | "
                         f"{h['student'][0]:.1f}-{h['student'][1]:.1f}-{h['student'][2]:.1f} | "
                         f"{h['advisor'][0]:.1f}-{h['advisor'][1]:.1f}-{h['advisor'][2]:.1f} | {h['flag']} | {h['advice']} |\n")
        if attr:
            L.append(attr_block(attr, sec_type, lag))
        lex = rep.get("lexical", {})
        if lex.get("overused") or lex.get("missing"):
            L.append("\nWords (whole paper):\n\n")
            if lex.get("overused"):
                L.append("- Overused against the authors: " + "; ".join(
                    f"'{x['term']}' {x['rate']}/1k (authors {x['rate_author']:.2f})" for x in lex["overused"][:12]) + "\n")
            if lex.get("missing"):
                L.append("- Common author words and phrases absent here (use only where they fit): " + ", ".join(
                    f"'{x['term']}'" for x in lex["missing"][:14]) + "\n")

        L.append("\n## 3. Rules for this revision (from modules 11 and 06)\n\n" + rules + "\n")
        rr = register_rows(mod06, sec_type)
        if rr:
            L.append("\n### Register bands for this section (module 06, Section 2.7)\n\n" + rr + "\n")
        if table9:
            L.append("\n" + table9 + "\n")

        fixed = sum(len(x) for x in L)
        room = int(a.max_kb * 1024) - fixed - 600
        ex = EXEMPLAR_OF.get(sec_type, "")
        exdir = SKILL / "exemplars"
        L.append("\n## 4. Exemplars (read for sentence shapes, register and moves; never copy a sentence)\n")
        if ex and room > 4000:
            both = first_blocks(exdir / f"both_{ex}.md", int(room * 0.50))
            if both:
                L.append("\n### 4.1 Passages that score high on both profiles\n\n" + re.sub(r"(?m)^# .*\n", "", both, count=1) + "\n")
            room2 = room - len(both)
            adv_ex = newest_blocks(exdir / f"advisor_{ex}.md", int(room2 * 0.62)) if room2 > 3000 else ""
            if adv_ex:
                L.append(f"\n### 4.2 Advisor and lab paragraphs, newest papers first\n\n" + adv_ex + "\n")
            room3 = room2 - len(adv_ex)
            stu = newest_blocks(exdir / f"{ex}.md", room3) if room3 > 3000 else ""
            if stu:
                L.append(f"\n### 4.3 Student paragraphs, newest papers first\n\n" + stu + "\n")
        text = "".join(L)
        fo = out / f"{name}.md"
        fo.write_text(text, encoding="utf-8", newline="\n")
        written.append((fo.name, sec_type, round(len(text.encode('utf-8')) / 1024, 1)))
    for w in written:
        print(f"{w[0]:28s} {w[1]:13s} {w[2]:6.1f} KB")
    print("lagging author:", NAMES[lag], "| wrote", len(written), "files to", out)


if __name__ == "__main__":
    sys.exit(main())
