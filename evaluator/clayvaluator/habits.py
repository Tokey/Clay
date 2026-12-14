"""Small word habits: how often a text uses a connective, a pronoun or a mark, against each author's range.

The stylometric components say that a passage is unlike an author; this table says which small habits
differ, in units a writer can act on (uses per 1,000 words, per section type). The reference is the
10th, 50th and 90th percentile across each author's documents: the student's first-author papers, and
the advisor's and lab's papers from RECENT_YEAR on (where the style changed over time, later papers win).

python -m clayvaluator habits --root R      build evaluator/models/habits.json from corpus/parsed
"""
from __future__ import annotations

import csv
import json
import pickle
import re
from pathlib import Path

import numpy as np

RECENT_YEAR = 2018
MIN_WORDS = 150
# (key, pattern, what it is, what to do when the text has too many, what to do when it has too few)
HABITS = [
    ("so_join", r", so\b", "', so' joining two clauses", "use 'thus' or 'since', or split the sentence", ""),
    ("it", r"\b[Ii]t\b", "'it'", "name the thing instead of 'it'", ""),
    ("each", r"\b[Ee]ach\b", "'each'", "say it once per paragraph; use 'all', 'every' or a plural", ""),
    ("which", r"\bwhich\b", "'which' clauses", "use 'that', a participle, or a second sentence", ""),
    ("that", r"\bthat\b", "'that'", "drop 'that' clauses where a noun phrase works", ""),
    ("we", r"\b[Ww]e\b", "'we'", "", "say what 'we' did: 'we conducted', 'we analyze', 'we find'"),
    ("our", r"\b[Oo]ur\b", "'our'", "", "'our study', 'our results', 'our game'"),
    ("eg", r"\be\.g\.", "'e.g.,'", "", "give an example in parentheses: '(e.g., ...)'"),
    ("ie", r"\bi\.e\.", "'i.e.,'", "", "restate a term in parentheses: '(i.e., ...)'"),
    ("paren", r"\((?!\d+\))", "parentheses", "", "put asides, units and examples in parentheses"),
    ("since", r"\b[Ss]ince\b", "'since' (reason)", "", "give a reason with 'since'"),
    ("because", r"\b[Bb]ecause\b", "'because'", "", ""),
    ("thus", r"\b([Tt]hus|[Hh]ence|[Tt]herefore)\b", "'thus', 'hence', 'therefore'", "", "mark a consequence with 'thus'"),
    ("however", r"\bHowever\b", "sentence-initial 'However'", "", "open a contrast with 'However,'"),
    ("while", r"\b[Ww]hile\b", "'while'", "", ""),
    ("show", r"\b(shows?|showed|shown)\b", "'show'", "vary the verb as the authors do: 'depicts', 'presents', 'indicates'", ""),
    ("depict", r"\bdepict(s|ed)?\b", "'depict'", "", "the advisor writes 'Figure N depicts ...'"),
    ("not_aux", r"\b(does|do|did) not\b", "'does not', 'do not', 'did not'", "state it positively or use one negative verb", ""),
    ("about", r"\b[Aa]bout\b", "'about' (approximately)", "give the value, or 'approximately' or 'nearly' once", ""),
    ("equals", r"=", "'=' in the running text", "move test statistics to a table; keep one per result", ""),
    ("colon", r":(?!\d)", "colons", "", "introduce a list or an explanation with a colon"),
    ("semicolon", r";", "semicolons", "", ""),
    ("there_is", r"\b[Tt]here (is|are|was|were)\b", "'there is', 'there are'", "", ""),
    ("this_bare", r"\bThis (is|was|shows|suggests|means|indicates|makes)\b", "'This' without a noun", "add the noun: 'This result ...'", ""),
    ("can", r"\bcan\b", "'can'", "", ""),
    ("may", r"\b(may|might|could)\b", "'may', 'might', 'could'", "", "hedge a claim that the data does not settle"),
    ("suggest", r"\b(suggests?|indicates?|appears?)\b", "'suggest', 'indicate', 'appear'", "", ""),
    ("also", r"\b[Aa]lso\b", "'also'", "", ""),
    ("such_as", r"\bsuch as\b", "'such as'", "", ""),
    ("respectively", r"\brespectively\b", "'respectively'", "", ""),
    ("in_order_to", r"\b[Ii]n order to\b", "'in order to'", "", ""),
    ("number", r"(?<![\w.])\d+(?:[.,]\d+)*(?![\w])", "numbers in the running text", "leave values that a table or figure holds out of the text", ""),
    ("percent", r"\d ?%", "percentages", "", ""),
    ("passive_was", r"\b(was|were|is|are|been|be) \w+ed\b", "'was/were ...ed' passives", "", ""),
    ("and_start", r"(?<=[.!?] )(And|But|So)\b", "sentences that open with 'And', 'But', 'So'", "open with the subject", ""),
]
_RX = [(k, re.compile(p), what, hi, lo) for k, p, what, hi, lo in HABITS]


def rates(text: str) -> dict:
    n = max(len(re.findall(r"[A-Za-z][A-Za-z'’-]*", text)), 1)
    out = {k: (len(rx.findall(text)), 1000.0 * len(rx.findall(text)) / n) for k, rx, *_ in _RX}
    out["_n"] = n
    return out


def _texts(parsed: dict) -> dict:
    by = {}
    for p in parsed["paragraphs"]:
        t = " ".join(s["text"] for s in p["sents"])
        by.setdefault(p.get("sec_type", "other"), []).append(t)
        by.setdefault("document", []).append(t)
    return {k: " ".join(v) for k, v in by.items()}


def build(root: Path) -> dict:
    rows = [r for r in csv.DictReader(open(root / "corpus" / "corpus_index.csv", encoding="utf-8")) if r["usable"] == "True"]
    acc = {}
    n_docs = {"student": 0, "advisor": 0}
    for r in rows:
        year = int(r["year"]) if r["year"].isdigit() else 0
        who = "student" if r["group"] == "tokey_first" else \
            "advisor" if r["group"] in ("claypool_first", "claypool_lab") and year >= RECENT_YEAR else None
        pk = root / "corpus" / "parsed" / f"{r['doc_id']}.pkl"
        if who is None or not pk.exists():
            continue
        n_docs[who] += 1
        for scope, text in _texts(pickle.loads(pk.read_bytes())).items():
            rt = rates(text)
            if rt["_n"] < MIN_WORDS:
                continue
            for k, *_ in _RX:
                acc.setdefault(who, {}).setdefault(scope, {}).setdefault(k, []).append(rt[k][1])
    ref = {who: {scope: {k: [round(float(x), 3) for x in np.percentile(v, [10, 50, 90])] + [len(v)]
                         for k, v in d.items()} for scope, d in scopes.items()} for who, scopes in acc.items()}
    return dict(recent_year=RECENT_YEAR, n_docs=n_docs, per="1,000 words; [p10, p50, p90, n documents]", ref=ref)


def table(parsed: dict, ref: dict, min_gap: float = 2.0) -> list[dict]:
    """Habits of the text outside both authors' ranges (flag 'high' or 'low'), or outside one author's
    range only ('high for advisor', ...). A flag needs a difference of at least `min_gap` occurrences
    from the nearer limit, so a short section is not flagged for one word."""
    out = []
    for scope, text in _texts(parsed).items():
        rt = rates(text)
        if rt["_n"] < 120:
            continue
        for k, _, what, hi, lo in _RX:
            s = ref["ref"].get("student", {}).get(scope, {}).get(k)
            a = ref["ref"].get("advisor", {}).get(scope, {}).get(k)
            if not s or not a or min(s[3], a[3]) < 4:
                continue
            count, rate = rt[k]
            per = rt["_n"] / 1000.0
            flag = ""
            if rate > max(s[2], a[2]) and count - max(s[2], a[2]) * per >= min_gap:
                flag = "high"
            elif rate < min(s[0], a[0]) and min(s[0], a[0]) * per - count >= min_gap:
                flag = "low"
            elif rate > a[2] and count - a[2] * per >= min_gap:
                flag = "high for advisor"
            elif rate < a[0] and a[0] * per - count >= min_gap:
                flag = "low for advisor"
            elif rate > s[2] and count - s[2] * per >= min_gap:
                flag = "high for student"
            elif rate < s[0] and s[0] * per - count >= min_gap:
                flag = "low for student"
            if flag:
                out.append(dict(scope=scope, habit=k, what=what, count=count, rate=round(rate, 2), n_words=rt["_n"],
                                student=s[:3], advisor=a[:3], flag=flag, advice=hi if flag.startswith("high") else lo))
    order = {"high": 0, "low": 0, "high for advisor": 1, "low for advisor": 1, "high for student": 2, "low for student": 2}
    out.sort(key=lambda r: (r["scope"] != "document", r["scope"], order[r["flag"]], r["habit"]))
    return out


def to_markdown(rows: list[dict], scope: str | None = None) -> str:
    rows = [r for r in rows if scope is None or r["scope"] == scope]
    if not rows:
        return ""
    L = ["| Scope | Habit | Here (per 1,000 words) | Student p10-p50-p90 | Advisor p10-p50-p90 | Flag | Do |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| {r['scope'].replace('_', ' ')} | {r['what']} | {r['rate']:.1f} ({r['count']} uses) | "
                 f"{r['student'][0]:.1f}-{r['student'][1]:.1f}-{r['student'][2]:.1f} | "
                 f"{r['advisor'][0]:.1f}-{r['advisor'][1]:.1f}-{r['advisor'][2]:.1f} | {r['flag']} | {r['advice']} |")
    return "\n".join(L)


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    a = ap.parse_args()
    root = Path(a.root)
    ref = build(root)
    out = root / "evaluator" / "models" / "habits.json"
    out.write_text(json.dumps(ref), encoding="utf-8")
    print("wrote", out, ref["n_docs"], {w: len(s) for w, s in ref["ref"].items()})
