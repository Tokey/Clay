"""Turn PDFs, LaTeX, Markdown or plain text into a structured document.

A document is a dict:
    {title, abstract, sections: [{heading, number, level, paragraphs: [str]}],
     captions: [str], acknowledgments: str, source, kind}

PDF extraction uses PyMuPDF text blocks with font information: running heads,
footers, footnotes, table and figure internals, equations and front matter are
dropped; captions are kept separately; text after the reference list is cut.
LaTeX extraction keeps a map from every paragraph back to its source line so
diagnostics can point at the .tex file.
"""
from __future__ import annotations

import collections
import re
import statistics
import unicodedata
from pathlib import Path

LIGATURES = {"\ufb00": "ff", "\ufb01": "fi", "\ufb02": "fl", "\ufb03": "ffi", "\ufb04": "ffl",
             "\ufb05": "st", "\ufb06": "st", "\u00ad": ""}

CAPTION_RE = re.compile(r"^\s*(Figure|Fig\.|FIGURE|Table|TABLE)\s*([0-9]+|[IVXL]+)\s*[:.\-—–]?\s*", re.S)
BODY_START_RE = re.compile(r"^\s*(Figures?|Fig\.|Tables?)\s*([0-9]+|[IVXL]+)(\s*\([a-z]\))?,?\s+[a-z]")


def _is_caption(t: str) -> bool:
    """'Figure 3: Title' and 'Fig. 3. Title' are captions; 'Figure 3 shows the ...' opens a body paragraph."""
    return bool(CAPTION_RE.match(t)) and not BODY_START_RE.match(t)


REF_HEAD_RE = re.compile(r"^\s*((\d+|[IVX]+)\.?\s*)?(references|bibliography|works cited|literature cited)\s*$", re.I)
ACK_HEAD_RE = re.compile(r"^\s*((\d+|[IVX]+)\.?\s*)?(acknowledge?ments?)\s*$", re.I)
ABS_HEAD_RE = re.compile(r"^\s*abstract\s*[—–\-:.]?\s*", re.I)
APPENDIX_RE = re.compile(r"^\s*((appendix|appendices)\b|[A-Z]\s+(appendix|supplementa))", re.I)
FRONT_JUNK_RE = re.compile(
    r"(permission to make digital|this work is licensed under|acm reference format|ccs concepts|"
    r"^keywords|^index terms|copyright|©|publication rights licensed|isbn|https?://doi\.org|"
    r"acm,\s*new york|request permissions|creative commons|author'?s address|manuscript submitted|"
    r"proc\. acm|this is the author|personal use of this material)", re.I)
HEADING_NUM_RE = re.compile(
    r"^\s*(?P<num>(\d+(\.\d+){0,3})|([IVX]+)|([A-H]))[.)]?\s+(?P<title>[A-Z][^\n]{1,90})$")
UPPER_HEADING_RE = re.compile(r"^[A-Z][A-Z0-9 ,&:\-/']{3,60}$")


_MATH_ALNUM_RE = re.compile("[\U0001d400-\U0001d7ff]")


def normalize_chars(s: str) -> str:
    for k, v in LIGATURES.items():
        s = s.replace(k, v)
    s = unicodedata.normalize("NFC", s)
    if _MATH_ALNUM_RE.search(s):  # PDF math italics (U+1D400 block) become plain letters
        s = _MATH_ALNUM_RE.sub(lambda m: unicodedata.normalize("NFKC", m.group(0)), s)
    s = s.replace("\u2010", "-").replace("\u2011", "-").replace("\u00a0", " ")
    s = s.replace("\u2009", " ").replace("\u202f", " ").replace("\u200b", "")
    return s


# --------------------------------------------------------------------------- hyphenation
class Dehyphenator:
    """Join words split across lines. Keeps the hyphen when the hyphenated form is a real compound."""

    def __init__(self, vocab: collections.Counter | None = None):
        self.vocab = vocab or collections.Counter()

    def join(self, left: str, right: str) -> str:
        m1 = re.search(r"([A-Za-z]+)-$", left)
        m2 = re.match(r"([A-Za-z]+)", right)
        if not (m1 and m2):
            return left + right
        a, b = m1.group(1), m2.group(1)
        joined = (a + b).lower()
        hyph = (a + "-" + b).lower()
        if b[:1].isupper():
            return left + right  # e.g. "Counter-\nStrike" keeps the hyphen
        if self.vocab.get(hyph, 0) > self.vocab.get(joined, 0):
            return left + right
        if self.vocab.get(joined, 0) > 0:
            return left[:-1] + right
        # Unknown either way: a syllable break is far more common than a compound at a line end.
        if len(a) <= 2 or len(b) <= 2:
            return left[:-1] + right
        return left[:-1] + right

    def text(self, lines: list[str]) -> str:
        out = ""
        for ln in lines:
            ln = ln.strip()
            if not ln:
                continue
            if not out:
                out = ln
            elif out.endswith("-") and not out.endswith(" -") and not out.endswith("--"):
                out = self.join(out, ln)
            else:
                out = out + " " + ln
        return re.sub(r"\s+", " ", out).strip()


def build_vocab(texts) -> collections.Counter:
    c = collections.Counter()
    for t in texts:
        for w in re.findall(r"[A-Za-z]+(?:-[A-Za-z]+)*", t):
            c[w.lower()] += 1
    return c


# --------------------------------------------------------------------------- PDF
SECTION_WORDS = re.compile(
    r"^(abstract|acknowledge?ments?|references|bibliography|appendi(x|ces)|introduction|related work|background|"
    r"conclusions?( and future work)?|summary|discussion|limitations?|future work|methodology|methods?|results|"
    r"analysis|evaluation|experiments?|user study|study design|implementation|design)\b", re.I)
JUNK_SECTION_RE = re.compile(r"^(ccs concepts|keywords|index terms|additional key words|acm reference format|"
                             r"general terms|categories and subject descriptors)", re.I)
NUM_ONLY_RE = re.compile(r"^\s*(\d+(\.\d+){0,3}|[IVX]+\.?|[A-H]\.)\s*$")


def _line_info(line):
    spans = line.get("spans", [])
    txt = normalize_chars("".join(s.get("text", "") for s in spans))
    chars = bold = 0
    size_acc = 0.0
    for s in spans:
        n = len(s.get("text", "").strip())
        if not n:
            continue
        chars += n
        size_acc += s.get("size", 0) * n
        font = s.get("font", "").lower()
        if s.get("flags", 0) & 16 or "bold" in font or re.search(r"(ob|bx|-b|\.b|black|semibold|medi)$", font):
            bold += n
    return dict(text=txt, bold=(bold / chars if chars else 0.0), size=(size_acc / chars if chars else 0.0),
                chars=chars)


def _alpha_ratio(s: str) -> float:
    ns = re.sub(r"\s", "", s)
    if not ns:
        return 0.0
    return sum(ch.isalpha() for ch in ns) / len(ns)


def _looks_like_math(s: str) -> bool:
    sym = sum(ch in "=+−×÷∑∫√≤≥≈∝∞∂∆∇σμλθβγαπ^_{}|<>" for ch in s)
    words = re.findall(r"[A-Za-z]{3,}", s)
    return (sym >= 3 and len(words) < 6) or (sym / max(len(s), 1) > 0.08)


def _is_heading_text(t: str) -> bool:
    t = t.strip()
    if not t or len(t) > 95 or CAPTION_RE.match(t) or re.match(r"^\([a-z]\)", t):
        return False
    if t.endswith((",", ";")) or re.search(r"[.!?]$", t) and not NUM_ONLY_RE.match(t):
        return False
    return _alpha_ratio(t) > 0.55 or bool(NUM_ONLY_RE.match(t))


def _merge_line_blocks(blocks: list[dict]) -> list[dict]:
    """Rebuild paragraphs when a PDF gives every text line as its own block (line-numbered review
    manuscripts do). A line joins the paragraph above it when it has the same size and weight, follows
    closely, is not indented, and the line above runs to the right margin."""
    text = [b for b in blocks if len(b["raw"]) > 40]
    if len(text) < 20 or sum(len(b["lines"]) == 1 for b in text) < 0.5 * len(text):
        return blocks
    left, right = {}, {}
    for pno in {b["page"] for b in text}:
        on = [b for b in text if b["page"] == pno and len(b["lines"]) == 1]
        if on:
            left[pno] = collections.Counter(round(b["x0"]) for b in on).most_common(1)[0][0]
            right[pno] = max(b["x1"] for b in on)
    out = []
    for b in blocks:
        p = out[-1] if out else None
        if (p is not None and p.get("_ml") and len(b["lines"]) == 1 and p["page"] == b["page"] and b["page"] in left
                and not re.fullmatch(r"\s*\d{1,3}\s*", b["raw"])):
            a, z = p["lines"][-1], b["lines"][0]
            height = max(b["y1"] - b["y0"], 1.0)
            if (abs(a["size"] - z["size"]) < 0.6 and (a["bold"] >= 0.85) == (z["bold"] >= 0.85)
                    and -0.5 * height < b["y0"] - p["y1"] < 0.75 * height and b["x0"] <= left[b["page"]] + 3
                    and p["_x1"] >= right[b["page"]] - 14):
                p["lines"] = p["lines"] + b["lines"]
                p["raw"] += "\n" + b["raw"]
                p["y1"], p["_x1"] = b["y1"], b["x1"]
                continue
        nb = dict(b)
        nb["_ml"] = len(b["lines"]) == 1 and len(b["raw"]) > 40
        nb["_x1"] = b["x1"]
        out.append(nb)
    return out


def extract_pdf(path: str | Path, dehyph: Dehyphenator | None = None) -> dict:
    import pymupdf  # local import: heavy

    dehyph = dehyph or Dehyphenator()
    doc = pymupdf.open(str(path))
    blocks = []
    size_hist = collections.Counter()
    for pno, page in enumerate(doc):
        h = page.rect.height or 792
        d = page.get_text("dict")
        for b in d.get("blocks", []):
            if b.get("type", 0) != 0:
                continue
            lines = [_line_info(l) for l in b.get("lines", [])]
            lines = [l for l in lines if l["text"].strip()]
            if not lines:
                continue
            raw = "\n".join(l["text"] for l in lines)
            for l in lines:
                size_hist[round(l["size"], 1)] += l["chars"]
            x0, y0, x1, y1 = b["bbox"]
            blocks.append(dict(page=pno, x0=x0, x1=x1, y0=y0, y1=y1, h=h, lines=lines, raw=raw))
    blocks = _merge_line_blocks(blocks)
    if not blocks:
        return dict(title="", abstract="", sections=[], captions=[], acknowledgments="", source=str(path), kind="pdf",
                    n_pages=doc.page_count, scanned=True)
    body_size = size_hist.most_common(1)[0][0]

    norm = lambda s: re.sub(r"\d+", "#", s.lower())[:80]  # noqa: E731
    rep = collections.Counter(norm(b["raw"]) for b in blocks if len(b["raw"]) < 160)

    items = []  # (kind, text)
    for b in blocks:
        margin = (b["y1"] < b["h"] * 0.075) or (b["y0"] > b["h"] * 0.93)
        if (margin and len(b["raw"]) < 200) or (rep[norm(b["raw"])] >= 3 and len(b["raw"]) < 160) \
                or re.fullmatch(r"\s*\d{1,3}\s*", b["raw"]):
            continue
        one = re.sub(r"\s+", " ", b["raw"]).strip()
        if _is_caption(one):
            items.append(("caption", dehyph.text([l["text"] for l in b["lines"]])))
            continue
        # split the block into runs of heading lines and body lines
        segs = []
        for l in b["lines"]:
            t = l["text"].strip()
            caps_numbered = bool(re.match(r"^([IVX]{1,5}\.|[1-9]\d?(\.[1-9]\d?){0,2})\s+[A-Z][A-Z0-9 ,&:\-/']{3,60}$", t))
            is_head = caps_numbered or (l["bold"] >= 0.85 and _is_heading_text(t)) or \
                      (len(b["lines"]) <= 2 and (HEADING_NUM_RE.match(t) or UPPER_HEADING_RE.match(t)
                                                 or REF_HEAD_RE.match(t) or ACK_HEAD_RE.match(t))
                       and _is_heading_text(t) and len(t.split()) <= 12)
            kind = "heading" if is_head else "body"
            if segs and segs[-1][0] == kind:
                segs[-1][1].append(l)
            else:
                segs.append((kind, [l]))
        # a long run of bold lines is bold body text (e.g. IEEE abstracts), not a heading
        segs = [("body", ls) if k == "heading" and (len(ls) > 3 or sum(len(l["text"]) for l in ls) > 120
                                                    or ABS_HEAD_RE.match(ls[0]["text"]) and len(ls) > 1)
                else (k, ls) for k, ls in segs]
        fused = []
        for k, ls in segs:
            if fused and fused[-1][0] == k:
                fused[-1] = (k, fused[-1][1] + ls)
            else:
                fused.append((k, ls))
        for kind, ls in fused:
            texts = [l["text"] for l in ls]
            if kind == "heading":
                ht = re.sub(r"\s+", " ", " ".join(t.strip() for t in texts)).strip()
                items.append(("heading", ht))
                continue
            text = dehyph.text(texts)
            if ABS_HEAD_RE.match(text) and len(text) > 60:
                items.append(("heading", "Abstract"))
                items.append(("para", ABS_HEAD_RE.sub("", text, count=1)))
                continue
            size = sum(l["size"] * l["chars"] for l in ls) / max(sum(l["chars"] for l in ls), 1)
            words = re.findall(r"[A-Za-z]{2,}", text)
            nlines = max(len(ls), 1)
            if _alpha_ratio(text) < 0.55 or _looks_like_math(text):
                continue
            if size and size < body_size - 1.2:
                items.append(("small", text))
                continue
            if len(words) / nlines < 2.2 and nlines >= 3:
                continue
            if len(words) < 3:
                continue
            items.append(("para", text))

    # numbering scheme: if the paper numbers its sections, unnumbered bold lines are figure/table text
    heads = [t for k, t in items if k == "heading"]
    numbered = [t for t in heads if HEADING_NUM_RE.match(t) or re.match(r"^\d+(\.\d+){0,3}\s+\S", t)]
    strict = len(numbered) >= 3

    def classify_heading(t):
        if REF_HEAD_RE.match(t):
            return "refs"
        if ACK_HEAD_RE.match(t):
            return "ack"
        if JUNK_SECTION_RE.match(t):
            return "junk"
        if re.match(r"^\s*abstract\s*$", t, re.I):
            return "abstract"
        hm = re.match(r"^\s*(?P<num>\d+(\.\d+){0,3}\.?|[IVX]+\.?|[A-H]\.)\s+(?P<title>.+)$", t)
        if hm:
            title = hm.group("title").strip()
            num = hm.group("num").rstrip(".")
            valid_num = bool(re.fullmatch(r"[1-9]\d?(\.[1-9]\d?){0,3}|[IVX]{1,5}|[A-H]", num))
            if not valid_num or _alpha_ratio(title) < 0.7 or re.search(r"\d\.\d", title) or \
                    not re.match(r"[A-Z(]", title):
                return "fake"
            if APPENDIX_RE.match(title):
                return "appendix"
            return "section"
        if APPENDIX_RE.match(t):
            return "appendix"
        if strict and not SECTION_WORDS.match(t):
            return "fake"
        return "section"

    title = ""
    first_para = next((i for i, (k, t) in enumerate(items) if k in ("para", "heading")), 0)
    if items:
        title = items[first_para][1]
    start = None
    for i, (k, t) in enumerate(items):
        if k == "heading" and classify_heading(t) == "abstract":
            start = i
            break
    implicit_abstract = ""
    if start is None:
        # ACM single-column (acmsmall): the abstract is the first long paragraph before the CCS block / section 1
        first_sec = next((i for i, (k, t) in enumerate(items) if k == "heading" and classify_heading(t) == "section"),
                         len(items))
        abs_idx = None
        for i, (k, t) in enumerate(items[:first_sec]):
            if k == "para" and len(t.split()) > 50 and not FRONT_JUNK_RE.search(t[:150]):
                implicit_abstract, abs_idx = t, i
                break
        if abs_idx is not None:
            start = abs_idx + 1
        else:
            start = next((i for i, (k, t) in enumerate(items) if k == "para" and len(t.split()) > 50
                          and not FRONT_JUNK_RE.search(t[:150])), 0)

    sections, captions, ack_text = [], [], []
    cur = dict(heading="Abstract", number="", level=1, paragraphs=[implicit_abstract]) if implicit_abstract else \
        dict(heading="Front", number="", level=0, paragraphs=[])
    mode = "body"
    for k, t in items[start:]:
        if k == "caption":
            captions.append(t)
            continue
        if k == "small":
            continue
        if k == "heading":
            c = classify_heading(t)
            if c == "fake":
                continue
            if c in ("refs", "appendix"):
                break
            if cur["paragraphs"]:
                sections.append(cur)
            if c == "ack":
                mode = "ack"
                cur = dict(heading="Acknowledgments", number="", level=1, paragraphs=[])
                continue
            if c == "junk":
                mode = "junk"
                cur = dict(heading=t, number="", level=1, paragraphs=[])
                continue
            mode = "body"
            hm = re.match(r"^\s*(?P<num>\d+(\.\d+){0,3}\.?|[IVX]+\.?|[A-H]\.)\s+(?P<title>.+)$", t)
            num, htitle = (hm.group("num").rstrip("."), hm.group("title")) if hm else ("", t)
            if num and num[0].isdigit():
                level = num.count(".") + 1
            elif re.fullmatch(r"[A-H]", num):
                level = 2
            else:
                level = 1
            cur = dict(heading=htitle.strip(), number=num, level=level, paragraphs=[])
            continue
        if FRONT_JUNK_RE.search(t[:200]) or JUNK_SECTION_RE.match(t):
            continue
        if mode == "junk":
            continue
        if mode == "ack":
            ack_text.append(t)
            continue
        cur["paragraphs"].append(t)
    if cur["paragraphs"] and mode == "body":
        sections.append(cur)
    sections = [s for s in sections if s["heading"] != "Acknowledgments" and not JUNK_SECTION_RE.match(s["heading"])]

    for s in sections:
        merged = []
        for p in s["paragraphs"]:
            if merged and (not re.search(r"[.!?:]\)?[\"'”’]?$", merged[-1])) and re.match(r"^[a-z(]", p):
                merged[-1] = dehyph.join(merged[-1], p) if merged[-1].endswith("-") else merged[-1] + " " + p
            else:
                merged.append(p)
        s["paragraphs"] = merged
    sections = [s for s in sections if s["paragraphs"]]
    abstract = " ".join(" ".join(s["paragraphs"]) for s in sections if s["heading"].lower().startswith("abstract"))
    return dict(title=title, abstract=abstract, sections=sections, captions=captions,
                acknowledgments=" ".join(ack_text), source=str(path), kind="pdf",
                n_pages=doc.page_count, scanned=False, body_font=body_size)


# --------------------------------------------------------------------------- LaTeX
LATEX_DROP_ENVS = ("figure", "figure*", "table", "table*", "equation", "equation*", "align", "align*",
                   "tabular", "thebibliography", "verbatim", "lstlisting", "tikzpicture", "comment",
                   "CCSXML", "teaserfigure", "displaymath", "eqnarray", "gather", "multline")


_MATH_SYMBOLS = {"times": "×", "approx": "≈", "pm": "±", "leq": "≤", "le": "≤", "geq": "≥", "ge": "≥", "neq": "≠",
                 "sim": "∼", "cdot": "·", "mu": "µ", "alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ",
                 "Delta": "Δ", "theta": "θ", "lambda": "λ", "eta": "η", "chi": "χ", "sigma": "σ", "tau": "τ",
                 "rho": "ρ", "pi": "π", "epsilon": "ε", "omega": "ω", "infty": "∞", "rightarrow": "→", "to": "→",
                 "percent": "%", "ldots": "...", "dots": "...", "ast": "*", "lt": "<", "gt": ">"}
_REF_WORDS = (("fig", "Figure"), ("tab", "Table"), ("tbl", "Table"), ("sec", "Section"), ("eq", "Equation"),
              ("alg", "Algorithm"), ("app", "Appendix"))


def _math_text(m) -> str:
    """Inline math as a PDF shows it ('p < .001', 'F(1, 36) = 20.9'); only long formulas become MATH."""
    t = m.group(1)
    if t.strip() in ("-", "+", "\\pm"):
        return " " + {"-": "\u2212", "+": "+", "\\pm": "±"}[t.strip()]
    if re.search(r"\\(sum|int|prod|begin|left|right|sqrt|lim|binom|over)\b", t) or len(t) > 60:
        return " MATH "
    t = re.sub(r"\\[,;:!]|\\ ", " ", t).replace("\\%", "%").replace("~", " ")
    t = re.sub(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}", r"\1/\2", t)
    for _ in range(2):
        t = re.sub(r"\\(text|mathrm|mathit|mathbf|textit|textbf|operatorname|mathcal|hat|bar|tilde|vec)\{([^{}]*)\}", r"\2", t)
    t = re.sub(r"\\([A-Za-z]+)", lambda k: _MATH_SYMBOLS.get(k.group(1), ""), t)
    t = re.sub(r"[\^_]\{([^{}]*)\}", r"\1", t)
    t = re.sub(r"[\^_{}]", "", t)
    return re.sub(r"\s+", " ", t).strip()


def _ref_text(m) -> str:
    """A cross-reference as a PDF shows it: a number, with the word for \\autoref / \\cref."""
    cmd, label = m.group(1), m.group(2).lower()
    if cmd in ("autoref", "cref", "Cref"):
        return next((w for k, w in _REF_WORDS if label.startswith(k)), "Section") + " 1"
    return "(1)" if cmd == "eqref" else "1"


def _strip_latex_inline(s: str) -> str:
    s = re.sub(r"(?<!\\)%.*", "", s)
    s = re.sub(r"\\nocite\*?\{[^}]*\}", "", s)
    s = re.sub(r"\\(cite|citep|citet|citeauthor|citeyear)\*?(\[[^\]]*\])*\{([^}]*)\}",
               lambda m: "[" + ", ".join(str(i + 1) for i in range(len(m.group(3).split(",")))) + "]", s)
    s = re.sub(r"\\(ref|autoref|cref|Cref|eqref|pageref)\{([^}]*)\}", _ref_text, s)
    s = re.sub(r"\\(label|vspace|hspace|setlength|addtolength|index)\*?\{[^}]*\}(\{[^}]*\})?", "", s)
    s = re.sub(r"\\url\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\href\{[^}]*\}\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\footnote\{([^{}]*(\{[^{}]*\}[^{}]*)*)\}", "", s)
    s = re.sub(r"(?<![\\$])\$([^$]+)\$", _math_text, s)
    s = re.sub(r"\\\((.*?)\\\)", _math_text, s)
    s = re.sub(r"\\[,;:!]", " ", s)
    for _ in range(3):
        s = re.sub(r"\\(textbf|textit|emph|textsc|texttt|textrm|textsf|underline|mbox|text|uppercase|lowercase|"
                   r"textnormal|bm|mathrm|mathit|small|footnotesize|textsuperscript|textsubscript)\*?\{([^{}]*)\}", r"\2", s)
    s = s.replace("~", " ").replace("\\&", "&").replace("\\%", "%").replace("\\_", "_").replace("\\#", "#").replace("\\$", "$")
    s = s.replace("``", "\u201c").replace("''", "\u201d").replace("---", "\u2014").replace("--", "\u2013")
    s = re.sub(r"\\(ldots|dots)\b", "...", s)
    s = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", "", s)
    s = s.replace("{", "").replace("}", "")
    return re.sub(r"[ \t]+", " ", s)


def extract_latex(path: str | Path) -> dict:
    src = Path(path).read_text(encoding="utf-8", errors="replace")
    lines = src.splitlines()
    # expand \\input / \\include of sibling files (three levels)
    base = Path(path).parent
    out_lines, line_src = [], []

    def expand(lns, name, depth):
        for i, ln in enumerate(lns, 1):
            m = re.match(r"\s*\\(input|include)\{([^}]+)\}", ln)
            if m and depth < 3:
                f = base / (m.group(2) if m.group(2).endswith(".tex") else m.group(2) + ".tex")
                if f.exists():
                    expand(f.read_text(encoding="utf-8", errors="replace").splitlines(), str(f.name), depth + 1)
                    continue
            out_lines.append(ln)
            line_src.append((name, i))

    expand(lines, Path(path).name, 0)
    title = ""
    m = re.search(r"\\title(\[[^\]]*\])?\{(.+?)\}\s*$", "\n".join(out_lines), re.M | re.S)
    if m:
        title = _strip_latex_inline(m.group(2)).strip()
    sections, captions = [], []
    cur = dict(heading="Front", number="", level=0, paragraphs=[], lines=[])
    abstract = ""
    in_doc = not any("\\begin{document}" in l for l in out_lines)
    env_stack = []
    para, para_line = [], None
    in_abs = False
    abs_parts = []

    def flush():
        nonlocal para, para_line
        if para:
            text = re.sub(r"\s+", " ", _strip_latex_inline(" ".join(para))).strip()
            if len(re.findall(r"[A-Za-z]{2,}", text)) >= 3:
                if in_abs:
                    abs_parts.append(text)
                else:
                    cur["paragraphs"].append(text)
                    cur["lines"].append(para_line)
        para, para_line = [], None

    for ln, (fname, lno) in zip(out_lines, line_src):
        s = ln.strip()
        if "\\begin{document}" in s:
            in_doc = True
            continue
        if not in_doc:
            continue
        if "\\end{document}" in s:
            break
        if re.match(r"\\(bibliography|printbibliography|appendix)\b", s):
            break
        mb = re.match(r"\\begin\{([^}]+)\}", s)
        if mb:
            env = mb.group(1)
            if env == "abstract":
                flush()
                in_abs = True
                continue
            if env in LATEX_DROP_ENVS:
                flush()
                env_stack.append(env)
        if env_stack:
            mc = re.search(r"\\caption\{(.+)\}", s)
            if mc:
                captions.append(_strip_latex_inline(mc.group(1)).strip())
            me = re.search(r"\\end\{([^}]+)\}", s)
            if me and me.group(1) == env_stack[-1]:
                env_stack.pop()
            continue
        if re.match(r"\\end\{abstract\}", s):
            flush()
            in_abs = False
            abstract = " ".join(abs_parts)
            continue
        ms = re.match(r"\\(section|subsection|subsubsection|paragraph)\*?\{(.+?)\}", s)
        if ms:
            flush()
            if cur["paragraphs"] or cur["heading"] != "Front":
                sections.append(cur)
            lvl = {"section": 1, "subsection": 2, "subsubsection": 3, "paragraph": 4}[ms.group(1)]
            cur = dict(heading=_strip_latex_inline(ms.group(2)).strip(), number="", level=lvl,
                       paragraphs=[], lines=[], src_line=(fname, lno))
            rest = s[ms.end():].strip()
            if rest:
                para, para_line = [rest], (fname, lno)
            continue
        if not s or s.startswith("%"):
            if not s:
                flush()
            continue
        if re.match(r"\\(maketitle|keywords|ccsdesc|author|affiliation|email|institution|city|country|"
                    r"renewcommand|newcommand|usepackage|documentclass|acmConference|setcopyright|"
                    r"acmYear|acmDOI|acmISBN|acmBooktitle|acmPrice|bibliographystyle|title|shorttitle|"
                    r"settopmatter|received|begin\{CCSXML|end\{CCSXML|item\b)", s):
            if s.startswith("\\item"):
                flush()
                para, para_line = [s[5:]], (fname, lno)
            continue
        if para_line is None:
            para_line = (fname, lno)
        para.append(ln)
    flush()
    if cur["paragraphs"]:
        sections.append(cur)
    numbering = [0, 0, 0, 0]
    for s in sections:
        lvl = s["level"]
        if lvl >= 1:
            numbering[lvl - 1] += 1
            for k in range(lvl, 4):
                numbering[k] = 0
            s["number"] = ".".join(str(n) for n in numbering[:lvl])
    return dict(title=title, abstract=abstract, sections=sections, captions=captions,
                acknowledgments="", source=str(path), kind="tex")


# --------------------------------------------------------------------------- plain text / markdown
def extract_text(path_or_text: str | Path, is_text: bool = False) -> dict:
    raw = path_or_text if is_text else Path(path_or_text).read_text(encoding="utf-8", errors="replace")
    raw = normalize_chars(raw)
    sections = []
    cur = dict(heading="Front", number="", level=0, paragraphs=[], lines=[])
    title, abstract = "", ""
    blocks = re.split(r"\n\s*\n", raw)
    line_no = 1
    for blk in blocks:
        start_line = line_no
        line_no += blk.count("\n") + 2
        b = blk.strip()
        if not b:
            continue
        # Markdown clean-up: tables, code, list markers, emphasis, links, keyword lines
        lines_ = b.split("\n")
        if all(l.strip().startswith("|") for l in lines_) or b.startswith("```") or b.startswith("<!--"):
            continue
        b = "\n".join(re.sub(r"^\s*(?:[-*+]|\d+[.)])\s+(?=\S)", "", l) if not l.lstrip().startswith("#") else l
                      for l in lines_)
        b = re.sub(r"\*\*(.+?)\*\*|__(.+?)__", lambda m: m.group(1) or m.group(2), b)
        b = re.sub(r"(?<![\w*])\*(?!\s)([^*\n]+?)(?<!\s)\*(?![\w*])", r"\1", b)
        b = re.sub(r"\[([^\]]+)\]\((?:https?://|#)[^)]+\)", r"\1", b)
        b = b.replace("`", "")
        if re.match(r"^(keywords|index terms|ccs concepts)\b", b, re.I):
            continue
        mh = re.match(r"^(#{1,4})\s+(.+)$", b)
        if mh and "\n" not in b:
            if mh.group(1) == "#" and not title:
                title = mh.group(2).strip()
                continue
            if cur["paragraphs"] or cur["heading"] != "Front":
                sections.append(cur)
            cur = dict(heading=mh.group(2).strip(), number="", level=len(mh.group(1)) - 1 or 1,
                       paragraphs=[], lines=[])
            continue
        hm = HEADING_NUM_RE.match(b)
        if hm and "\n" not in b and len(b) < 90 and not b.endswith("."):
            if cur["paragraphs"] or cur["heading"] != "Front":
                sections.append(cur)
            cur = dict(heading=hm.group("title"), number=hm.group("num"),
                       level=hm.group("num").count(".") + 1, paragraphs=[], lines=[])
            continue
        text = re.sub(r"\s+", " ", b)
        if re.match(r"^abstract\b", cur["heading"], re.I):
            abstract = (abstract + " " + text).strip()
        cur["paragraphs"].append(text)
        cur["lines"].append(("input", start_line))
    if cur["paragraphs"]:
        sections.append(cur)
    return dict(title=title, abstract=abstract, sections=sections, captions=[], acknowledgments="",
                source="<text>" if is_text else str(path_or_text), kind="text")


def load_document(path: str | Path, dehyph: Dehyphenator | None = None) -> dict:
    p = Path(path)
    suf = p.suffix.lower()
    if suf == ".pdf":
        return extract_pdf(p, dehyph)
    if suf == ".tex":
        return extract_latex(p)
    return extract_text(p)


def body_paragraphs(doc: dict, include_abstract: bool = True) -> list[tuple[str, str]]:
    """(section heading, paragraph) pairs for the running text, abstract first."""
    out = []
    for s in doc["sections"]:
        h = s["heading"]
        if not include_abstract and h.lower().startswith("abstract"):
            continue
        if h == "Front" and s.get("level", 0) == 0 and doc.get("kind") == "pdf":
            continue
        for p in s["paragraphs"]:
            out.append((h, p))
    if include_abstract and doc.get("abstract") and not any(h.lower().startswith("abstract") for h, _ in out):
        out.insert(0, ("Abstract", doc["abstract"]))
    return out


def plain_text(doc: dict) -> str:
    return "\n\n".join(p for _, p in body_paragraphs(doc))
