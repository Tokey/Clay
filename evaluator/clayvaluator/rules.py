"""Rule engine: applies the skill's machine-readable rules (rules.yaml) to a parsed document.

Rule schema (YAML list; one mapping per rule):
  id:        VOICE-LEX-012            (module prefix; matches the rule ID in the skill)
  level:     MUST | SHOULD | MAY
  severity:  error | warning | info
  type:      existence | substitution | occurrence | metric | structure
  scope:     sentence | paragraph | section | document
  sections:  [introduction, results, ...]   optional filter by canonical section type
  pattern:   regex (existence/occurrence)        flags: "i" for case-insensitive
  patterns:  {regex: replacement}  (substitution)
  max / min: counts per scope (occurrence)
  metric:    sentence_words | paragraph_words | paragraph_sentences   with  max / min
  check:     name of a built-in structure check (structure)
  min_doc_words: skip the rule for documents shorter than this (e.g. demos and short papers)
  message, suggestion, why, author (tokey | claypool | both)
"""
from __future__ import annotations

import re
from dataclasses import asdict, dataclass, field
from pathlib import Path

SEV_ORDER = {"error": 0, "warning": 1, "info": 2}


@dataclass
class Finding:
    rule_id: str
    severity: str
    level: str
    message: str
    suggestion: str = ""
    why: str = ""
    author: str = "both"
    section: str = ""
    sec_type: str = ""
    para: int = -1
    sent: int = -1
    match: str = ""
    snippet: str = ""
    src: str = ""
    extra: dict = field(default_factory=dict)

    def to_dict(self):
        return asdict(self)


def load_rules(path: str | Path) -> list[dict]:
    p = Path(path)
    if not p.exists():
        return []
    if p.suffix in (".yaml", ".yml"):
        import yaml
        rules = yaml.safe_load(p.read_text(encoding="utf-8")) or []
    else:
        import json
        rules = json.loads(p.read_text(encoding="utf-8"))
    out = []
    for r in rules:
        if not r.get("enabled", True):
            continue
        fl = re.I if "i" in str(r.get("flags", "")) else 0
        if r.get("pattern"):
            r["_rx"] = re.compile(r["pattern"], fl)
        if r.get("patterns"):
            r["_subs"] = [(re.compile(k, fl), v) for k, v in r["patterns"].items()]
        out.append(r)
    return out


def _src(p):
    s = p.get("src")
    if s and isinstance(s, (list, tuple)) and len(s) == 2:
        return f"{s[0]}:{s[1]}"
    return ""


def _mk(rule, p, pi, si=-1, match="", snippet="", **extra):
    msg = rule.get("message", "")
    if match and "{match}" in msg:
        msg = msg.replace("{match}", match)
    sugg = rule.get("suggestion", "")
    return Finding(rule_id=rule["id"], severity=rule.get("severity", "warning"), level=rule.get("level", "SHOULD"),
                   message=msg, suggestion=sugg, why=rule.get("why", ""), author=rule.get("author", "both"),
                   section=p.get("heading", ""), sec_type=p.get("sec_type", ""), para=pi, sent=si, match=match,
                   snippet=snippet[:240], src=_src(p), extra=extra)


ROADMAP_RE = re.compile(r"\b(rest|remainder) of (this|the) (paper|article|thesis|work|report)\b|"
                        r"\b(paper|article|work|thesis) is (organi[sz]ed|structured) as follows\b", re.I)


def _is_roadmap(text: str) -> bool:
    """The roadmap is one long sentence joined by semicolons in both authors' papers; rules marked
    exempt_roadmap (sentence length, semicolons, one-sentence paragraph) do not apply to it."""
    return bool(ROADMAP_RE.search(text))


def apply_rules(parsed: dict, rules: list[dict]) -> list[Finding]:
    found: list[Finding] = []
    paras = parsed["paragraphs"]
    n_words = sum(len(p["raw"].split()) for p in paras)
    for r in rules:
        typ = r.get("type")
        if r.get("min_doc_words") and n_words < r["min_doc_words"]:
            continue
        secs = set(r.get("sections") or [])
        scope = r.get("scope", "sentence")
        if typ == "structure":
            fn = STRUCTURE_CHECKS.get(r.get("check", ""))
            if fn:
                found.extend(fn(parsed, r))
            continue
        skip_roadmap = bool(r.get("exempt_roadmap"))
        for pi, p in enumerate(paras):
            if secs and p.get("sec_type") not in secs:
                continue
            if skip_roadmap and scope == "paragraph" and _is_roadmap(p["raw"]):
                continue
            if typ in ("existence", "substitution"):
                for si, s in enumerate(p["sents"]):
                    text = s["text"]
                    if typ == "existence" and "_rx" in r:
                        for m in r["_rx"].finditer(text):
                            found.append(_mk(r, p, pi, si, m.group(0), text))
                    elif typ == "substitution":
                        for rx, rep in r["_subs"]:
                            for m in rx.finditer(text):
                                f = _mk(r, p, pi, si, m.group(0), text)
                                f.suggestion = f"'{m.group(0)}' -> '{rep}'"
                                found.append(f)
            elif typ == "occurrence" and "_rx" in r:
                if scope == "paragraph":
                    n = len(r["_rx"].findall(p["raw"]))
                    if "max" in r and n > r["max"]:
                        found.append(_mk(r, p, pi, -1, r["_rx"].pattern, p["raw"], count=n))
                elif scope == "sentence":
                    for si, s in enumerate(p["sents"]):
                        if skip_roadmap and _is_roadmap(s["text"]):
                            continue
                        n = len(r["_rx"].findall(s["text"]))
                        if "max" in r and n > r["max"]:
                            found.append(_mk(r, p, pi, si, r["_rx"].pattern, s["text"], count=n))
            elif typ == "metric":
                met = r.get("metric")
                if met == "sentence_words":
                    for si, s in enumerate(p["sents"]):
                        if skip_roadmap and _is_roadmap(s["text"]):
                            continue
                        if ("max" in r and s["n"] > r["max"]) or ("min" in r and 0 < s["n"] < r["min"]):
                            f = _mk(r, p, pi, si, f"{s['n']} words", s["text"], value=s["n"])
                            found.append(f)
                elif met == "paragraph_words":
                    n = sum(s["n"] for s in p["sents"])
                    if ("max" in r and n > r["max"]) or ("min" in r and 0 < n < r["min"]):
                        found.append(_mk(r, p, pi, -1, f"{n} words", p["raw"], value=n))
                elif met == "paragraph_sentences":
                    if skip_roadmap and _is_roadmap(p["raw"]):
                        continue
                    n = len(p["sents"])
                    if ("max" in r and n > r["max"]) or ("min" in r and 0 < n < r["min"]):
                        found.append(_mk(r, p, pi, -1, f"{n} sentences", p["raw"], value=n))
    # document-scope occurrence rules (per 1,000 words caps)
    total_words = sum(s["n"] for p in paras for s in p["sents"]) or 1
    for r in rules:
        if r.get("type") == "occurrence" and r.get("scope") == "document" and "_rx" in r:
            text = "\n".join(p["raw"] for p in paras)
            n = len(r["_rx"].findall(text))
            rate = 1000 * n / total_words
            if ("max_per_1k" in r and rate > r["max_per_1k"]) or ("min_per_1k" in r and rate < r["min_per_1k"]):
                found.append(Finding(rule_id=r["id"], severity=r.get("severity", "warning"), level=r.get("level", "SHOULD"),
                                     message=r.get("message", "").replace("{rate}", f"{rate:.2f}").replace("{n}", str(n)),
                                     suggestion=r.get("suggestion", ""), why=r.get("why", ""), author=r.get("author", "both"),
                                     extra=dict(count=n, per_1k=round(rate, 2))))
    found.sort(key=lambda f: (SEV_ORDER.get(f.severity, 3), f.para, f.sent))
    return found


# --------------------------------------------------------------------------- structure checks
def _doc_finding(rule, msg=None, **extra):
    return Finding(rule_id=rule["id"], severity=rule.get("severity", "warning"), level=rule.get("level", "SHOULD"),
                   message=msg or rule.get("message", ""), suggestion=rule.get("suggestion", ""),
                   why=rule.get("why", ""), author=rule.get("author", "both"), extra=extra)


def check_roadmap(parsed, rule):
    intro = [p for p in parsed["paragraphs"] if p.get("sec_type") == "introduction"]
    if not intro:
        return []
    last = intro[-1]["raw"]
    if re.search(r"(rest|remainder) of (this|the) (paper|article|thesis)", last, re.I):
        return []
    anywhere = any(re.search(r"(rest|remainder) of (this|the) (paper|article|thesis)", p["raw"], re.I) for p in intro)
    if anywhere:
        f = _doc_finding(rule, "The roadmap paragraph exists but is not the last paragraph of the Introduction.")
        f.severity = "info"
        return [f]
    return [_doc_finding(rule)]


def check_sections_present(parsed, rule):
    have = {p.get("sec_type") for p in parsed["paragraphs"]}
    need = rule.get("required", ["introduction", "related_work", "methodology", "results", "conclusion"])
    missing = [s for s in need if s not in have]
    if missing:
        return [_doc_finding(rule, rule.get("message", "Missing sections: {missing}").replace("{missing}", ", ".join(missing)),
                             missing=missing)]
    return []


def check_abstract_length(parsed, rule):
    ab = [p for p in parsed["paragraphs"] if p.get("sec_type") == "abstract"]
    if not ab:
        return []
    n = sum(s["n"] for p in ab for s in p["sents"])
    lo, hi = rule.get("min", 0), rule.get("max", 10 ** 6)
    if n < lo or n > hi or len(ab) > rule.get("max_paragraphs", 1):
        return [_doc_finding(rule, rule.get("message", "").replace("{n}", str(n)).replace("{paras}", str(len(ab))),
                             words=n, paragraphs=len(ab))]
    return []


def check_figure_refs(parsed, rule):
    text = "\n".join(p["raw"] for p in parsed["paragraphs"])
    refs = set(re.findall(r"\bFigures?\s?~?(\d+)", text)) | set(re.findall(r"\bFigs?\.\s?(\d+)", text))
    caps = []
    for c in parsed.get("captions", []):
        m = re.match(r"^\s*(Figure|Fig\.)\s*(\d+)", c)
        if m:
            caps.append(m.group(2))
    missing = [c for c in caps if c not in refs]
    if missing:
        return [_doc_finding(rule, rule.get("message", "").replace("{missing}", ", ".join(missing)), missing=missing)]
    return []


def check_heading_case(parsed, rule):
    bad = []
    small = {"a", "an", "the", "and", "or", "of", "in", "on", "for", "to", "with", "versus", "vs", "at", "by", "from"}
    want = rule.get("case", "title")
    for num, h, lvl in parsed.get("headings", []):
        words = [w for w in re.findall(r"[A-Za-z][A-Za-z'\-]*", h)]
        if len(words) < 2 or h.isupper():
            continue
        if want == "title":
            lows = [w for w in words[1:] if w[0].islower() and w.lower() not in small]
            if lows:
                bad.append(h)
        else:
            caps = [w for w in words[1:] if w[0].isupper() and not w.isupper()]
            if caps:
                bad.append(h)
    if bad:
        return [_doc_finding(rule, rule.get("message", "").replace("{headings}", "; ".join(bad[:6])), headings=bad)]
    return []


def check_section_paragraph_count(parsed, rule):
    out = []
    by = {}
    for p in parsed["paragraphs"]:
        by.setdefault(p.get("sec_type"), []).append(p)
    for st, lim in (rule.get("limits") or {}).items():
        n = len(by.get(st, []))
        if n and (n < lim[0] or n > lim[1]):
            out.append(_doc_finding(rule, rule.get("message", "").replace("{section}", st).replace("{n}", str(n))
                                    .replace("{lo}", str(lim[0])).replace("{hi}", str(lim[1])), section=st, n=n))
    return out


def check_first_person_balance(parsed, rule):
    words = [w for p in parsed["paragraphs"] for s in p["sents"] for w in s["words"]]
    n = len(words) or 1
    we = sum(w in ("we", "our", "us") for w in words) * 1000 / n
    if "max_per_1k" in rule and we > rule["max_per_1k"]:
        return [_doc_finding(rule, rule.get("message", "").replace("{rate}", f"{we:.1f}"), per_1k=round(we, 2))]
    if "min_per_1k" in rule and we < rule["min_per_1k"]:
        return [_doc_finding(rule, rule.get("message", "").replace("{rate}", f"{we:.1f}"), per_1k=round(we, 2))]
    return []


def check_register(parsed, rule):
    """Document register against the authors' own range: word length, long words, reading ease, nominalizations,
    numbers and adjectives. rule["limits"] = {feature: {lo, hi, name, low, high}}: a value under lo gets the
    "low" advice, over hi the "high" advice. Drafts written to "plain words" rules overshoot: shorter words,
    fewer nominalizations and far more numbers in the running text than any paper by the authors."""
    from .features import doc_features
    df = doc_features(parsed)
    out = []
    for f, lim in (rule.get("limits") or {}).items():
        x = df.get(f)
        if x is None or x != x:
            continue
        side = "low" if x < lim["lo"] else "high" if x > lim["hi"] else None
        if not side or not lim.get(side):
            continue
        fd = _doc_finding(rule, f"{lim.get('name', f)}: {x:.2f}; the authors' papers lie between {lim['lo']:.2f} and {lim['hi']:.2f}.",
                          feature=f, value=round(float(x), 3), lo=lim["lo"], hi=lim["hi"])
        fd.suggestion = lim[side]
        out.append(fd)
    return out


STRUCTURE_CHECKS = {
    "register": check_register,
    "roadmap": check_roadmap,
    "sections_present": check_sections_present,
    "abstract_length": check_abstract_length,
    "figure_refs": check_figure_refs,
    "heading_case": check_heading_case,
    "section_paragraph_count": check_section_paragraph_count,
    "first_person_balance": check_first_person_balance,
}
