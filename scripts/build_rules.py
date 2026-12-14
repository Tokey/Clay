"""Build the skill's machine-readable rules (skill/lexiclay/rules/rules.yaml) and validate them.

    python -I scripts/build_rules.py "H:/Project Clay/Clay"

Sources
  analysis/llm_tells_validated.csv   candidate LLM tells measured in the authors' papers, impostors and LLM texts:
                                     ban (authors ~never use it), avoid / limit (authors use it rarely), allow (keep)
  CONVENTIONS below                  the authors' measured conventions (units, references, statistics, punctuation)
  STRUCTURE below                    built-in structure checks (roadmap, abstract length, sections, figure references)

Validation (written to validation/results/rules_validation.csv and printed)
  For every rule: share of genuine author papers (one per work) with at least one finding, findings per 1k
  words in genuine papers, and the same for LLM texts. A rule with severity "error" that fires on more than
  15% of genuine papers is demoted to "warning" (and reported), because an error must be something the
  authors do not do.
"""
import csv
import collections
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
sys.path.insert(0, str(ROOT / "evaluator"))

OUT = ROOT / "skill" / "lexiclay" / "rules" / "rules.yaml"

# --------------------------------------------------------------------------- authors' conventions (measured)
# rates per 1k words in the authors' papers (15 student, 111 advisor/lab papers since 2012), see the README
CONVENTIONS = [
    # punctuation and typography
    dict(id="VOICE-PUNCT-001", level="MUST", severity="error", type="existence", scope="sentence", pattern="\u2014",
         message="Em dash.", suggestion="Use a comma, parentheses or a new sentence.",
         why="Students 0.3, advisor 0.25 per 1k words, almost all from publisher typesetting; LLM drafts use several per page."),
    dict(id="VOICE-PUNCT-002", level="MUST", severity="error", type="existence", scope="sentence", pattern=r"!",
         message="Exclamation mark.", suggestion="End with a period.", why="Never used in the authors' papers."),
    dict(id="VOICE-PUNCT-003", level="MUST", severity="error", type="existence", scope="sentence", flags="i",
         pattern=r"\b(don't|doesn't|didn't|can't|won't|isn't|aren't|wasn't|weren't|it's|that's|there's|we're|they're|let's|haven't|hasn't|wouldn't|couldn't|shouldn't)\b",
         message="Contraction '{match}'.", suggestion="Write it out (do not, cannot, it is).", why="The authors never use contractions."),
    dict(id="VOICE-PUNCT-004", exempt_roadmap=True, level="SHOULD", severity="warning", type="occurrence", scope="paragraph", pattern=r";", max=1,
         message="More than one semicolon in a paragraph.", suggestion="Split into sentences.",
         why="About 1.3 semicolons per 1k words in the authors' papers, mostly in lists of conditions."),
    dict(id="VOICE-PUNCT-005", level="SHOULD", severity="warning", type="existence", scope="sentence",
         pattern=r"\*\*[^*]+\*\*|__[^_]+__",
         message="Bold text in running prose.", suggestion="Remove the emphasis.", why="The authors do not bold words in prose."),
    dict(id="VOICE-PUNCT-006", level="SHOULD", severity="warning", type="existence", scope="sentence",
         pattern=r"^(?:[A-Z][\w ]{2,40}):\s+[A-Z]",
         message="Sentence opens with a label and a colon ('Key result: ...').",
         suggestion="Write the sentence without the label.", why="An LLM layout habit; the authors write full sentences."),
    dict(id="VOICE-PUNCT-007", level="MUST", severity="error", type="existence", scope="sentence", pattern=r"\?(?![^(]*\))",
         sections=["abstract", "introduction", "related_work", "methodology", "results", "discussion", "limitations", "conclusion", "future_work"],
         message="Question in running text.", suggestion="State it ('This paper studies whether ...'). Research questions are fine when labelled RQ1, RQ2.",
         why="The authors do not ask the reader questions."),
    # person and address
    dict(id="VOICE-PERS-001", level="MUST", severity="error", type="existence", scope="sentence", flags="i",
         pattern=r"\b(you|your|yours|yourself)\b",
         message="Second person ('{match}').", suggestion="Use a third-person subject: players or participants in a user study; users, the system or the network in a systems or measurement paper.",
         why="The authors never address the reader."),
    dict(id="VOICE-PERS-002", level="SHOULD", severity="warning", type="structure", check="first_person_balance", max_per_1k=7.0,
         message="'we/our/us' at {rate} per 1k words.",
         suggestion="Use the study, the system, the game or the participants as the subject; keep 'we' for what the authors did and decided.",
         why="The authors use we/our/us about 4-5 times per 1k words in total; LLM drafts use 10 or more."),
    # units and numbers
    dict(id="NUM-UNIT-001", level="MUST", severity="error", type="existence", scope="sentence", flags="i",
         pattern=r"\b\d+(\.\d+)?\s?(fps|FPS|Hz frame rate)\b",
         message="Frame rate written '{match}'.", suggestion="Write 'f/s' after the number (60 f/s, 500 f/s).",
         why="Both authors write f/s for frame rate (student 1.0, advisor 0.5 per 1k); 'FPS' means first-person shooter."),
    dict(id="NUM-UNIT-002", level="SHOULD", severity="warning", type="existence", scope="sentence",
         pattern=r"\b\d+(\.\d+)?\s?(msec|millisec|ms\.)\b",
         message="Unit written '{match}'.", suggestion="Write 'ms' after a number ('25 ms').", why="The student writes ms after numbers."),
    dict(id="NUM-UNIT-003", level="SHOULD", severity="warning", type="existence", scope="sentence", flags="i",
         pattern=r"\b\d+(\.\d+)?\s?percent\b",
         message="'{match}'.", suggestion="Use the % sign: '25%'.", why="The authors write 25% (1.2-1.9 per 1k), almost never 'percent'."),
    dict(id="NUM-STAT-001", level="SHOULD", severity="warning", type="existence", scope="sentence",
         pattern=r"\bp\s?[<=>]\s?\.\d",
         message="p-value without the leading zero ('{match}').", suggestion="Write p < 0.05, p = 0.03.",
         why="The student writes p < 0.05 (0.18 per 1k) and almost never p < .05."),
    dict(id="NUM-STAT-002", level="SHOULD", severity="warning", type="existence", scope="sentence", flags="i",
         pattern=r"\b(highly|very|extremely|strongly) significant\b",
         message="'{match}'.", suggestion="Report the test and p-value; say 'significant' at most.",
         why="The authors do not grade significance with adverbs."),
    # references to figures, tables, sections
    dict(id="FIG-REF-001", level="SHOULD", severity="warning", type="existence", scope="sentence", pattern=r"\bFigs?\.\s?\d",
         message="'{match}' in running text.", suggestion="Write 'Figure N'.", why="Both authors write 'Figure 3' in text."),
    dict(id="FIG-REF-002", level="SHOULD", severity="warning", type="existence", scope="sentence", flags="i",
         pattern=r"\b(as (can be )?(seen|shown|illustrated|depicted) in|as evident (from|in))\s+(Figure|Table)",
         message="'{match}'.", suggestion="Make the figure the subject: 'Figure 3 shows ...', or put '(see Figure 3)' after the claim.",
         why="The authors write 'Figure N shows/depicts ...'."),
    dict(id="FIG-REF-003", level="SHOULD", severity="warning", type="structure", check="figure_refs",
         message="Figures never referenced in the text: {missing}.", suggestion="Refer to every figure in the text before it appears.",
         why="Every figure in the authors' papers is referenced in the text."),
    # LLM sentence shapes
    dict(id="TELL-SHAPE-001", level="MUST", severity="error", type="existence", scope="sentence", flags="i",
         pattern=r"\b(this|these|our|the) (results?|findings?|work|study|paper) (highlights?|underscores?|showcases?|emphasizes?|reveals?|sheds? light)\b",
         message="'{match}'.", suggestion="Say what the result means for players or developers, with the number.",
         why="An LLM summary move; the authors state the result and its meaning plainly."),
    dict(id="TELL-SHAPE-002", level="MUST", severity="error", type="existence", scope="sentence", flags="i",
         pattern=r"\b(not just|not merely|not simply)\b[^.]{1,80}\b(but|it is)\b",
         message="'not just X but Y' construction.", suggestion="Make one plain claim.",
         why="A contrast frame LLM drafts overuse; not found in the authors' papers."),
    dict(id="TELL-SHAPE-003", level="SHOULD", severity="warning", type="existence", scope="sentence", flags="i",
         pattern=r"\b(in other words|that is to say|put simply|simply put|to put it simply)\b",
         message="'{match}'.", suggestion="Say it once, plainly.", why="Restating frames are rare in the authors' papers."),
    dict(id="TELL-SHAPE-004", level="MUST", severity="error", type="existence", scope="sentence", flags="i",
         pattern=r"\b(whether (it is|it's) [^,]{1,30}, [^,]{1,30},? or)\b",
         message="'whether it is X, Y or Z' list.", suggestion="Name the case that matters.", why="LLM tricolon habit."),
    dict(id="TELL-SHAPE-005", level="SHOULD", severity="warning", type="existence", scope="sentence", flags="i",
         pattern=r"^(Importantly|Crucially|Notably|Interestingly|Significantly|Remarkably|Ultimately|Essentially|Overall, these)\b",
         message="Sentence opens with '{match}'.", suggestion="Drop the opener and state the point.",
         why="Evaluative sentence openers are LLM tells; the authors open with the subject or 'However,'."),
    dict(id="TELL-SHAPE-006", level="SHOULD", severity="warning", type="existence", scope="sentence", flags="i",
         pattern=r"\b(a|an) (critical|crucial|key|vital|essential|important|significant) (role|factor|aspect|component|consideration)\b",
         message="'{match}'.", suggestion="Say what it does ('affects', 'matters for') and by how much.",
         why="Filler noun phrase; the authors name the effect."),
    dict(id="TELL-SHAPE-007", level="SHOULD", severity="warning", type="existence", scope="sentence", flags="i",
         pattern=r"\b(to the best of our knowledge|first-of-its-kind|first of its kind|fill(s|ing)? (this|the|a) (critical )?gap)\b",
         message="'{match}'.", suggestion="State what was not measured before: 'No published study has measured ...'.",
         why="The authors state the gap concretely."),
    dict(id="TELL-SHAPE-008", level="SHOULD", severity="warning", type="existence", scope="sentence", flags="i",
         pattern=r"\b(offers?|provides?) (valuable|important|actionable|practical|key|new) (insights?|guidance|implications)\b",
         message="'{match}'.", suggestion="Name the guidance: 'Game developers should keep stutters under 20 ms.'",
         why="The authors give the concrete takeaway instead."),
    # recency rules: forms the newest papers retired (the later papers win)
    dict(id="VOICE-FUT-001", level="SHOULD", severity="warning", type="existence", scope="sentence", flags="i",
         pattern=r"\b(our )?future work (is|will be) to\b",
         message="'{match}' (the lab's form up to 2024).",
         suggestion="Write 'Future work could ...' (module 06, Section 8.5), or 'Our ongoing work involves ...' when the venue wants a plan.",
         why="'Our future work is to' appears in lab papers from 2020 to 2024 (15% of the advisor's papers) and in none of the student's; no 2025-2026 paper uses it, and those write 'Future work could ...'."),
    dict(id="NUM-YVAL-001", level="SHOULD", severity="warning", type="existence", scope="sentence", sections=["results"],
         pattern=r"\bfrom (?:about )?[\d.]+\s?%?\S*\s(?:at|for|with) [\d.]+\s?\S*\sto (?:about )?[\d.]+\s?%?\S*\s(?:at|for|with) [\d.]+",
         message="Both y-values printed in results prose ('{match}').",
         suggestion="Name the x-axis breakpoints and read the trend in words; keep the y-values in the figure or table (module 03, Section 5.2).",
         why="The student's 2025-2026 results prose names the condition levels and leaves y-values to figures and tables; 'from 48% at 0 ms to 44% at 675 ms' is the 2024 form."),
]

STRUCTURE = [
    dict(id="STRUCT-001", level="SHOULD", severity="warning", type="structure", check="roadmap", min_doc_words=3000,
         message="The Introduction has no roadmap paragraph ('The rest of this paper is organized as follows: Section 2 ...').",
         suggestion="End the Introduction with one roadmap paragraph that names each section.",
         why="Both authors end the Introduction of a full paper with the roadmap. Demos, short papers, theses and non-games papers often have none, so the check skips documents under 3,000 words and is a warning."),
    dict(id="STRUCT-002", level="MUST", severity="error", type="structure", check="abstract_length", min=110, max=200, max_paragraphs=1,
         message="Abstract is {n} words in {paras} paragraph(s).", suggestion="One paragraph, about 150 words (student range 112-169).",
         why="Student abstracts: one paragraph, 147 words on average."),
    dict(id="STRUCT-003", level="SHOULD", severity="warning", type="structure", check="sections_present", min_doc_words=3000,
         required=["introduction", "related_work", "methodology", "results", "conclusion"],
         message="Missing sections: {missing}.", suggestion="Use the authors' section sequence (see 05-structure).",
         why="The authors' full user-study papers have Introduction, Related Work, a methods section, Results and Conclusion. Systems, survey and report papers name sections by topic, so this is a warning and skips documents under 3,000 words."),
    dict(id="STRUCT-004", level="SHOULD", severity="warning", type="structure", check="heading_case", case="title",
         message="Headings not in title case: {headings}.", suggestion="Capitalize the main words of every heading.",
         why="Both authors use title case for section headings."),
    dict(id="STRUCT-005", exempt_roadmap=True, level="SHOULD", severity="warning", type="metric", metric="sentence_words", max=48, scope="sentence",
         message="Long sentence ({match}).", suggestion="Split it; the authors' sentences average about 20 words.",
         why="Sentences over 48 words are rare in the authors' papers."),
    dict(id="STRUCT-006", level="SHOULD", severity="warning", type="metric", metric="paragraph_words", max=260, scope="paragraph",
         message="Long paragraph ({match}).", suggestion="Split it at the next idea.",
         why="The authors' paragraphs rarely exceed 250 words."),
    dict(id="STRUCT-007", exempt_roadmap=True, level="SHOULD", severity="info", type="metric", metric="paragraph_sentences", min=2, scope="paragraph",
         sections=["introduction", "related_work", "methodology", "results", "discussion", "conclusion"],
         message="One-sentence paragraph.", suggestion="Merge it with its neighbour unless it is the roadmap or a list lead-in.",
         why="One-sentence paragraphs are uncommon outside the roadmap."),
]


def tell_rules():
    """Rules from the validated tell table: ban -> error, avoid -> warning, limit -> per-1k cap."""
    out = []
    rows = list(csv.DictReader(open(ROOT / "analysis" / "llm_tells_validated.csv", encoding="utf-8")))
    n = collections.Counter()
    for r in rows:
        v = r["verdict"]
        if v == "allow":
            continue
        cat = r["category"]
        n[cat] += 1
        rid = f"TELL-{cat[:4].upper()}-{n[cat]:03d}"
        t, c, i = float(r["tokey_per_1k"]), float(r["claypool_per_1k"]), float(r["impostor_per_1k"])
        why = f"Student {t:.2f}, advisor {c:.2f}, other researchers {i:.2f} per 1k words."
        sugg = r["suggestion"]
        if v == "ban":
            out.append(dict(id=rid, level="MUST", severity="error", type="existence", scope="sentence", flags="i",
                            pattern=r["pattern"], message="'{match}' (not in the authors' vocabulary).",
                            suggestion=f"Use: {sugg}." if not sugg.startswith("(") else sugg, why=why))
        elif v == "avoid":
            out.append(dict(id=rid, level="SHOULD", severity="warning", type="existence", scope="sentence", flags="i",
                            pattern=r["pattern"], message="'{match}' (rare in the authors' papers).",
                            suggestion=f"Prefer: {sugg}." if not sugg.startswith("(") else sugg, why=why))
        else:  # limit: a per-1k cap at about three times the authors' rate
            cap = round(max(3 * max(t, c), 0.25), 2)
            out.append(dict(id=rid, level="SHOULD", severity="warning", type="occurrence", scope="document", flags="i",
                            pattern=r["pattern"], max_per_1k=cap,
                            message=f"Pattern /{r['pattern']}/ at {{rate}} per 1k words ({{n}} times); cap {cap}.",
                            suggestion=f"Use it less; prefer: {sugg}." if not sugg.startswith("(") else sugg, why=why))
    return out


# --------------------------------------------------------------------------- register (document level)
# feature -> (readable name, fallback lo, fallback hi, advice when too low, advice when too high).
# Only the over-simplified side is checked (an empty advice string switches a side off): the ornate side
# is covered by the TELL rules, and these six directions are the ones a "plain words" draft overshoots.
REGISTER = {
    "word_len_mean": ("Average word length (letters)", 4.81, 5.54,
                      "The words are shorter than in any paper by the authors: the text is over-simplified. Keep the field's "
                      "terms and the authors' ordinary academic words (performance, significantly, participants, evaluation).",
                      ""),
    "long_word_share": ("Share of words with 7 or more letters", 0.25, 0.36,
                        "Too few long words: write in the authors' academic register, not in simplified English.",
                        ""),
    "flesch": ("Flesch reading ease", 25.1, 48.4,
               "",
               "The prose is simpler than any paper by the authors (their median is about 39). Use fuller sentences "
               "and their academic vocabulary; do not shorten every word and clause."),
    "nominalization_rate": ("Nominalizations per 1k words", 26.8, 83.6,
                            "Too few nominalizations (the authors' median is about 49 per 1k words: performance, evaluation, "
                            "improvement, degradation). Do not turn every noun phrase into a verb clause.",
                            ""),
    "pos_num": ("Numbers per 100 words", 1.27, 5.02,
                "",
                "Too many numbers in the running text (the authors' median is about 3 per 100 words). In results prose, "
                "name the x-axis breakpoints (the condition levels) and read the trend in words; leave the y-values to the "
                "figures and tables and print one rounded value only for a threshold or a ratio (module 03, Section 5.2)."),
    "pos_adj": ("Adjectives per 100 words", 6.25, 11.89,
                "Too few adjectives (the authors' median is about 8 per 100 words: higher, lower, significant, average, "
                "different). Describe conditions and effects as they do.",
                ""),
}


def register_rule():
    """Limits = the 2.5th-97.5th percentile of the authors' own papers (one per work, 1,500 words or more),
    read from analysis/features/doc_features.csv; the constants above are used when that file is absent."""
    import statistics
    limits = {f: dict(name=v[0], lo=v[1], hi=v[2], low=v[3], high=v[4]) for f, v in REGISTER.items()}
    fp = ROOT / "analysis" / "features" / "doc_features.csv"
    n = 0
    if fp.exists():
        best = {}
        for r in csv.DictReader(open(fp, encoding="utf-8")):
            if r["group"] not in ("tokey_first", "claypool_first", "claypool_lab"):
                continue
            w = float(r.get("n_words") or 0)
            if w >= 1500 and w > best.get(r["work_id"], (0, None))[0]:
                best[r["work_id"]] = (w, r)
        rows = [r for _, r in best.values()]
        n = len(rows)
        for f in REGISTER:
            vals = sorted(float(r[f]) for r in rows if r.get(f) not in (None, "", "nan"))
            if len(vals) >= 40:
                q = statistics.quantiles(vals, n=40, method="inclusive")  # 2.5% steps
                limits[f]["lo"], limits[f]["hi"] = round(q[0], 2), round(q[-1], 2)
    return dict(id="VOICE-REG-001", level="SHOULD", severity="warning", type="structure", check="register",
                min_doc_words=1500, limits=limits,
                message="Register outside the authors' range.",
                suggestion="Match the authors' register: neither simplified nor ornate.",
                why=f"Each limit is the 2.5th or 97.5th percentile of the authors' own papers ({n or 147} works). Drafts written "
                    f"to 'plain words' rules overshoot: 93% of the LLM imitation drafts break at least one of the six limits, "
                    f"against 13% of the authors' papers.")


def dump_yaml(rules):
    import yaml
    head = ("# Machine-readable rules of the lexiclay skill. Generated by scripts/build_rules.py; edit that script.\n"
            "# Schema: evaluator/clayvaluator/rules.py. IDs match the modules (VOICE = 06-voice, TELL = 10-avoid-tells,\n"
            "# NUM = 03-analysis-stats, FIG = 04-figures-tables, STRUCT = 05-structure).\n")
    return head + yaml.safe_dump(rules, sort_keys=False, allow_unicode=True, width=140)


def validate(rules):
    import pickle
    from clayvaluator.rules import apply_rules, load_rules
    from clayvaluator.features import parse_document
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_suffix(".tmp.yaml")
    tmp.write_text(dump_yaml(rules), encoding="utf-8")
    R = load_rules(tmp)
    tmp.unlink()
    docs = []
    seen = set()
    idx = {r["doc_id"]: r for r in csv.DictReader(open(ROOT / "corpus" / "corpus_index.csv", encoding="utf-8"))} \
        if (ROOT / "corpus" / "corpus_index.csv").exists() else {}
    for pk in sorted((ROOT / "corpus" / "parsed").glob("*.pkl")):
        b = pk.stem
        if b.startswith("T-"):
            g = "student"
        elif b.startswith("C-"):
            m = re.search(r"(20\d\d)", b)
            if not m or int(m.group(1)) < 2012:
                continue
            g = "advisor"
        else:
            continue
        docs.append((g, pk))
    for d in ("validation/generated/dev", "validation/generated/sealed"):
        for pk in sorted((ROOT / d).glob("*/*.pkl")):
            docs.append(("llm", pk))
    stats = collections.defaultdict(lambda: collections.Counter())
    words = collections.Counter()
    ndocs = collections.Counter()
    for g, pk in docs:
        raw = pickle.loads(pk.read_bytes())
        if not raw.get("paragraphs") or "sents" not in raw["paragraphs"][0]:
            continue  # a few corpus files failed to parse into paragraphs
        parsed = raw
        w = sum(s["n"] for p in parsed["paragraphs"] for s in p["sents"])
        if w < 1000:
            continue
        ndocs[g] += 1
        words[g] += w
        fs = apply_rules(parsed, R)
        per = collections.Counter(f.rule_id for f in fs)
        for rid, k in per.items():
            stats[rid][g + "_docs"] += 1
            stats[rid][g + "_n"] += k
    rows = []
    for r in rules:
        s = stats.get(r["id"], collections.Counter())
        row = dict(id=r["id"], severity=r["severity"])
        for g in ("student", "advisor", "llm"):
            row[f"{g}_doc_share"] = round(s[g + "_docs"] / max(ndocs[g], 1), 3)
            row[f"{g}_per_1k"] = round(1000 * s[g + "_n"] / max(words[g], 1), 3)
        rows.append(row)
    return rows, ndocs


def main():
    rules = CONVENTIONS + STRUCTURE + [register_rule()] + tell_rules()
    rows, ndocs = validate(rules)
    demoted = []
    by_id = {r["id"]: r for r in rules}
    for row in rows:
        r = by_id[row["id"]]
        gshare = 0.6 * row["student_doc_share"] + 0.4 * row["advisor_doc_share"]
        if r["severity"] == "error" and r["type"] != "structure" and gshare > 0.15:
            r["severity"] = "warning"
            r["level"] = "SHOULD"
            demoted.append(row["id"])
        row["final_severity"] = r["severity"]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(dump_yaml(rules), encoding="utf-8")
    vp = ROOT / "validation" / "results" / "rules_validation.csv"
    with open(vp, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rules)} rules -> {OUT}")
    print("documents:", dict(ndocs))
    print("demoted to warning (fire on >15% of genuine papers):", demoted)
    print("%-16s %-8s %8s %8s %8s   %8s %8s %8s" % ("rule", "sev", "stu_doc", "adv_doc", "llm_doc", "stu/1k", "adv/1k", "llm/1k"))
    for row in sorted(rows, key=lambda r: -(r["llm_per_1k"] - 0.6 * r["student_per_1k"] - 0.4 * r["advisor_per_1k"])):
        if row["llm_doc_share"] or row["student_doc_share"] or row["advisor_doc_share"]:
            print("%-16s %-8s %8.2f %8.2f %8.2f   %8.3f %8.3f %8.3f" % (row["id"], row["final_severity"], row["student_doc_share"],
                  row["advisor_doc_share"], row["llm_doc_share"], row["student_per_1k"], row["advisor_per_1k"], row["llm_per_1k"]))


if __name__ == "__main__":
    main()
