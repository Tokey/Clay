"""Interpretable style features for any unit of text (sentence list + raw text).

parse_document(doc)      -> ParsedDoc: paragraphs with section type and sentence records
unit_features(units)     -> dict of ~150 named features (rates per 1,000 words unless noted)
make_chunks(parsed, n)   -> consecutive-sentence chunks of about n words, with locations

All features are deliberately interpretable, because the diagnostics turn a
deviation in any of them into advice ("your semicolon rate is 4x the authors'").
"""
from __future__ import annotations

import collections
import math
import re
import statistics

from . import lexicons as L
from .ingest import body_paragraphs
from .nlp import parse_paragraphs

WORD_RE = re.compile(r"[A-Za-z]+(?:[-'][A-Za-z]+)*")
FW_SET = set(L.FUNCTION_WORDS)
HEDGE_SET = set(L.HEDGES)
BOOST_SET = set(L.BOOSTERS)
ATT_SET = set(L.ATTITUDE)
REPORT_SET = set(L.REPORTING_VERBS)
MODALS = {"can", "could", "may", "might", "must", "shall", "should", "will", "would"}
SMALL_NUM_WORDS = {"one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven",
                   "twelve", "zero"}
NOMINAL_RE = re.compile(r"^[a-z]{4,}(tion|tions|ment|ments|ness|ity|ities|ance|ances|ence|ences|sion|sions)$")
LLM_RES = [(re.compile(rx, re.I), cat) for rx, (cat, _) in L.LLM_TELL_CANDIDATES.items()]
SECTION_RES = [(t, re.compile(rx, re.I)) for t, rx in L.SECTION_TYPES]


# --------------------------------------------------------------------------- sections
def canon_section(heading: str, parent: str | None = None) -> str:
    h = re.sub(r"^\W+", "", heading.strip().lower())
    for t, rx in SECTION_RES:
        if rx.search(h):
            if parent and parent not in ("other", "front") and t in ("methodology", "results") and \
                    parent in ("methodology", "results", "discussion", "related_work", "introduction"):
                return parent  # a subsection inherits its parent's type ("3.2 Game" under Methodology)
            return t
    return parent or "other"


def parse_document(doc: dict) -> dict:
    pairs = body_paragraphs(doc)
    paras = [p for _, p in pairs]
    parsed = parse_paragraphs(paras)
    # section types: track top-level type through numbered/levelled headings
    sec_types = {}
    top = None
    for s in doc["sections"]:
        lvl = s.get("level", 1) or 1
        num = s.get("number", "")
        is_top = lvl <= 1 or (num and "." not in num and not re.fullmatch(r"[A-H]", num))
        if is_top:
            top = canon_section(s["heading"])
            sec_types[id(s)] = top
        else:
            sec_types[id(s)] = canon_section(s["heading"], top)
    loc = []
    for s in doc["sections"]:
        h = s["heading"]
        if h == "Front" and s.get("level", 0) == 0 and doc.get("kind") == "pdf":
            continue
        for i, _ in enumerate(s["paragraphs"]):
            lines = s.get("lines") or []
            loc.append(dict(heading=h, number=s.get("number", ""), sec_type=sec_types.get(id(s), "other"),
                            para_in_sec=i, src=(lines[i] if i < len(lines) else None)))
    if len(loc) < len(parsed):  # abstract inserted by body_paragraphs
        loc.insert(0, dict(heading="Abstract", number="", sec_type="abstract", para_in_sec=0, src=None))
    for p, l in zip(parsed, loc):
        p.update(l)
    return dict(title=doc.get("title", ""), source=doc.get("source", ""), kind=doc.get("kind", ""),
                paragraphs=parsed, captions=doc.get("captions", []),
                headings=[(s.get("number", ""), s["heading"], s.get("level", 1)) for s in doc["sections"]])


# --------------------------------------------------------------------------- raw-text counters
def _rate(n, words):
    return 1000.0 * n / words if words else 0.0


def raw_text_counts(text: str) -> dict:
    """Typography and formatting counts measured on the original text (citations included)."""
    t = text
    c = {}
    c["comma"] = t.count(",")
    c["semicolon"] = t.count(";")
    c["colon"] = len(re.findall(r":(?!\d)", t))
    c["paren"] = t.count("(")
    c["bracket_cite"] = len(re.findall(r"\[[^\]]{1,240}\]", t))
    c["emdash"] = t.count("—") + len(re.findall(r"(?<=\w)\s?---\s?(?=\w)", t))
    c["endash_spaced"] = len(re.findall(r"\s–\s", t)) + len(re.findall(r"\s--\s", t))
    c["endash_range"] = len(re.findall(r"\d\s?–\s?\d", t))
    c["hyphen_range"] = len(re.findall(r"\d-\d", t))
    c["spaced_hyphen_dash"] = len(re.findall(r"\w\s-\s\w", t))
    c["hyphenated_words"] = len(re.findall(r"[A-Za-z]+-[A-Za-z]+", t))
    c["question"] = t.count("?")
    c["exclaim"] = t.count("!")
    c["quote_dbl"] = len(re.findall(r"[\"“”]", t)) // 2
    c["quote_sgl"] = len(re.findall(r"(?<![A-Za-z])[‘'][^'’]{2,60}[’'](?![A-Za-z])", t))
    c["slash"] = len(re.findall(r"[A-Za-z]/[A-Za-z]", t))
    c["ellipsis"] = t.count("...") + t.count("…")
    c["possessive"] = len(re.findall(r"[A-Za-z][’']s\b", t))
    c["contraction"] = len(re.findall(r"\b(\w+n[’']t|it[’']s|that[’']s|we[’'](re|ve|ll|d)|"
                                      r"they[’'](re|ve|ll)|there[’']s|let[’']s)\b", t, re.I))
    c["percent_sign"] = t.count("%")
    c["percent_word"] = len(re.findall(r"\bpercent\b", t, re.I))
    c["ampersand"] = t.count("&")
    c["eg"] = len(re.findall(r"\be\.g\.", t))
    c["eg_comma"] = len(re.findall(r"\be\.g\.,", t))
    c["ie"] = len(re.findall(r"\bi\.e\.", t))
    c["ie_comma"] = len(re.findall(r"\bi\.e\.,", t))
    c["etc"] = len(re.findall(r"\betc\.", t))
    c["et_al"] = len(re.findall(r"\bet al\.?", t))
    c["vs"] = len(re.findall(r"\bvs\.?\s", t))
    c["versus"] = len(re.findall(r"\bversus\b", t, re.I))
    c["via"] = len(re.findall(r"\bvia\b", t))
    c["fig_abbrev"] = len(re.findall(r"\bFigs?\.\s?\d", t))
    c["figure_full"] = len(re.findall(r"\bFigures?\s?~?\d", t))
    c["table_ref"] = len(re.findall(r"\bTables?\s?~?\d", t))
    c["section_ref"] = len(re.findall(r"\bSections?\s?~?\d", t))
    c["section_ref_lower"] = len(re.findall(r"(?<![.!?]\s)\bsections?\s\d", t))
    c["oxford_yes"] = len(re.findall(r"\w+, \w+(?: \w+)?, (and|or) \w", t))
    c["oxford_no"] = len(re.findall(r"\w+, \w+(?: \w+)? (and|or) \w+(?![^.]*,)", t)) // 3
    c["number_digit"] = len(re.findall(r"(?<![\w.])\d+(?:\.\d+)?(?![\w.])", t))
    c["decimal"] = len(re.findall(r"\b\d+\.\d+\b", t))
    c["small_num_word"] = len(re.findall(r"\b(one|two|three|four|five|six|seven|eight|nine)\b", t, re.I))
    c["small_num_digit"] = len(re.findall(r"(?<![\w.$])[2-9](?![\w.%])(?!\s?(ms|s|Hz|f/s|fps|%))", t))
    c["unit_spaced"] = len(re.findall(r"\d\s(ms|s|Hz|fps|f/s|GB|MB|Mb/s|Mbps|kb/s|px|cm|mm|°)\b", t))
    c["unit_attached"] = len(re.findall(r"\d(ms|Hz|fps|GB|MB|Mbps|px)\b", t))
    c["ms_abbrev"] = len(re.findall(r"\d\s?ms\b", t))
    c["milliseconds_word"] = len(re.findall(r"\bmilliseconds?\b", t, re.I))
    c["fps_lower"] = len(re.findall(r"\bfps\b", t))
    c["fps_slash"] = len(re.findall(r"\bf/s\b", t))
    c["FPS_upper"] = len(re.findall(r"\bFPS\b", t))
    c["hz"] = len(re.findall(r"\bHz\b", t))
    c["acronym_def"] = len(re.findall(r"\([A-Z][A-Za-z]{1,6}s?\)", t))
    c["acronym"] = len(re.findall(r"\b[A-Z]{2,}s?\b", t))
    c["emoji"] = len(re.findall(L.EMOJI_RE, t))
    c["bold_inline"] = len(re.findall(r"\*\*[^*]+\*\*|\\textbf\{", t))
    c["curly_quotes"] = len(re.findall(r"[“”‘’]", t))
    c["llm_tells"] = sum(len(rx.findall(t)) for rx, _ in LLM_RES)
    for cat in ("lexical", "phrase", "structure", "transition"):
        c[f"llm_{cat}"] = sum(len(rx.findall(t)) for rx, ct in LLM_RES if ct == cat)
    c["roadmap"] = len(re.findall(r"(rest|remainder) of (this|the) (paper|article|thesis|work) (is|are) (organized|structured)",
                                  t, re.I))
    c["contrib"] = len(re.findall(r"\bcontributions? of this (paper|work)\b|\bthis paper makes\b", t, re.I))
    c["rq"] = len(re.findall(r"\bRQ\s?\d", t))
    c["this_paper"] = len(re.findall(r"\bthis (paper|work|study|article|thesis)\b", t, re.I))
    c["we_present"] = len(re.findall(r"\b(this paper|we) (presents?|describes?|examines?|investigates?|explores?)\b", t, re.I))
    c["in_summary"] = len(re.findall(r"\b(in summary|to summarize|in short|overall),", t, re.I))
    c["not_only"] = len(re.findall(r"\bnot only\b", t, re.I))
    c["such_as"] = len(re.findall(r"\bsuch as\b", t, re.I))
    c["for_example"] = len(re.findall(r"\bfor example\b", t, re.I))
    c["for_instance"] = len(re.findall(r"\bfor instance\b", t, re.I))
    c["in_order_to"] = len(re.findall(r"\bin order to\b", t, re.I))
    c["due_to"] = len(re.findall(r"\bdue to\b", t, re.I))
    c["based_on"] = len(re.findall(r"\bbased on\b", t, re.I))
    c["there_is"] = len(re.findall(r"\bthere (is|are|was|were)\b", t, re.I))
    c["it_is_adj"] = len(re.findall(r"\bit is (\w+ ){0,2}(that|to)\b", t, re.I))
    c["participants"] = len(re.findall(r"\bparticipants?\b", t, re.I))
    c["players"] = len(re.findall(r"\bplayers?\b", t, re.I))
    c["users"] = len(re.findall(r"\busers?\b", t, re.I))
    return c


# --------------------------------------------------------------------------- features of a unit
def unit_features(sents: list[dict], raw_text: str, paragraphs: list[list[dict]] | None = None) -> dict:
    words = [w for s in sents for w in s["words"]]
    lemmas = [w for s in sents for w in s["lemmas"]]
    nw = max(len(words), 1)
    f = {}
    lens = [s["n"] for s in sents if s["n"] > 0]
    f["n_words"] = len(words)
    f["n_sents"] = len(lens)
    if lens:
        f["sent_len_mean"] = statistics.fmean(lens)
        f["sent_len_median"] = statistics.median(lens)
        f["sent_len_sd"] = statistics.pstdev(lens) if len(lens) > 1 else 0.0
        f["sent_len_cv"] = f["sent_len_sd"] / f["sent_len_mean"] if f["sent_len_mean"] else 0.0
        sl = sorted(lens)
        f["sent_len_p10"] = sl[int(0.1 * (len(sl) - 1))]
        f["sent_len_p90"] = sl[int(0.9 * (len(sl) - 1))]
        f["share_long_sents"] = sum(l > 35 for l in lens) / len(lens)
        f["share_short_sents"] = sum(l < 10 for l in lens) / len(lens)
    else:
        for k in ("sent_len_mean", "sent_len_median", "sent_len_sd", "sent_len_cv", "sent_len_p10", "sent_len_p90",
                  "share_long_sents", "share_short_sents"):
            f[k] = 0.0
    alpha = [w for w in words if w.isalpha()]
    f["word_len_mean"] = statistics.fmean(len(w) for w in alpha) if alpha else 0.0
    f["long_word_share"] = sum(len(w) >= 7 for w in alpha) / max(len(alpha), 1)
    # moving-average type/token ratio (window 100)
    if len(alpha) >= 100:
        ttrs = [len(set(alpha[i:i + 100])) / 100 for i in range(0, len(alpha) - 99, 25)]
        f["mattr"] = statistics.fmean(ttrs)
    else:
        f["mattr"] = len(set(alpha)) / max(len(alpha), 1)
    f["function_word_share"] = sum(w in FW_SET for w in words) / nw
    f["nominalization_rate"] = _rate(sum(bool(NOMINAL_RE.match(w)) for w in alpha), nw)
    # POS rates per 100 tokens
    pos = " ".join(s["pos"] for s in sents).split()
    npos = max(len([p for p in pos if p not in ("PUNCT", "SPACE")]), 1)
    pc = collections.Counter(pos)
    for p in ("NOUN", "VERB", "ADJ", "ADV", "PRON", "ADP", "DET", "AUX", "CCONJ", "SCONJ", "NUM", "PROPN", "PART"):
        f[f"pos_{p.lower()}"] = 100.0 * pc[p] / npos
    tags = collections.Counter(" ".join(s["tag"] for s in sents).split())
    f["tag_vbd_share"] = tags["VBD"] / max(sum(tags[t] for t in ("VBD", "VBP", "VBZ", "VB", "VBG", "VBN")), 1)
    f["tag_vbz_vbp_share"] = (tags["VBZ"] + tags["VBP"]) / max(sum(tags[t] for t in ("VBD", "VBP", "VBZ", "VB", "VBG", "VBN")), 1)
    f["tag_md_rate"] = _rate(tags["MD"], nw)
    f["tag_vbg_rate"] = _rate(tags["VBG"], nw)
    f["tag_jjr_jjs_rate"] = _rate(tags["JJR"] + tags["JJS"] + tags["RBR"] + tags["RBS"], nw)
    ns = max(len(sents), 1)
    f["passive_share"] = sum(s["passive"] for s in sents) / ns
    f["subord_per_sent"] = sum(s["n_subord"] for s in sents) / ns
    f["relcl_per_sent"] = sum(s["n_relcl"] for s in sents) / ns
    f["advcl_per_sent"] = sum(s["n_advcl"] for s in sents) / ns
    f["conj_per_sent"] = sum(s["n_conj"] for s in sents) / ns
    nps = [n for s in sents for n in s["np_lens"]]
    f["np_len_mean"] = statistics.fmean(nps) if nps else 0.0
    f["cite_rate"] = _rate(sum(s["n_cite"] for s in sents), nw)
    wc = collections.Counter(words)
    f["we_rate"] = _rate(wc["we"], nw)
    f["our_rate"] = _rate(wc["our"] + wc["us"], nw)
    f["i_rate"] = _rate(wc["i"] + wc["my"] + wc["me"], nw)
    f["you_rate"] = _rate(wc["you"] + wc["your"], nw)
    f["they_rate"] = _rate(wc["they"] + wc["their"] + wc["them"], nw)
    f["it_rate"] = _rate(wc["it"] + wc["its"], nw)
    f["this_rate"] = _rate(wc["this"] + wc["these"], nw)
    f["modal_rate"] = _rate(sum(wc[m] for m in MODALS), nw)
    f["negation_rate"] = _rate(wc["not"] + wc["no"] + wc["never"] + wc["nor"], nw)
    f["hedge_rate"] = _rate(sum(wc[h] for h in HEDGE_SET), nw)
    f["booster_rate"] = _rate(sum(wc[b] for b in BOOST_SET), nw)
    f["attitude_rate"] = _rate(sum(wc[a] for a in ATT_SET), nw)
    f["reporting_verb_rate"] = _rate(sum(wc[r] for r in REPORT_SET), nw)
    low = " " + " ".join(words) + " "
    f["hedge_phrase_rate"] = _rate(sum(low.count(" " + p + " ") for p in L.HEDGE_PHRASES), nw)
    f["booster_phrase_rate"] = _rate(sum(low.count(" " + p + " ") for p in L.BOOSTER_PHRASES), nw)
    trans = collections.Counter()
    for w in words:
        if w in L.TRANSITIONS:
            trans[L.TRANSITIONS[w]] += 1
    rawlow = raw_text.lower()
    for p, cat in L.TRANSITION_PHRASES.items():
        trans[cat] += rawlow.count(p)
    for cat in ("contrast", "addition", "consequence", "comparison", "summary", "sequence", "elaboration", "example"):
        f[f"trans_{cat}_rate"] = _rate(trans[cat], nw)
    for key in ("however", "thus", "also", "therefore", "overall", "while", "whereas", "although", "since", "so",
                "but", "and", "which", "that", "the", "a", "of", "to", "in", "for", "with", "as", "by", "on",
                "from", "at", "be", "is", "are", "was", "were", "has", "have", "had", "can", "may", "would",
                "could", "should", "will", "such", "each", "both", "all", "more", "most", "only", "not", "than",
                "then", "there", "these", "those", "very", "much", "many", "some", "any", "other", "over",
                "under", "between", "about", "into", "up", "out", "one", "same", "different"):
        f[f"w_{key}"] = _rate(wc[key], nw)
    # sentence openers
    ops = collections.Counter()
    for s in sents:
        fw = s["first2"].split(" ")[0] if s["first2"] else ""
        ops[L.OPENER_CLASSES.get(fw, "other")] += 1
        if s["first_tag"] in ("VBG", "VBN"):
            ops["participle"] += 1
        if re.match(r"^\w+,", s["text"]):
            ops["word_comma"] += 1
    for k in ("det_the", "det_this", "pron_our", "pron_we", "prep", "sub", "transition", "expletive", "pron_it",
              "noun_subject", "participle", "word_comma", "other"):
        f[f"open_{k}"] = ops[k] / ns
    # raw typography
    rc = raw_text_counts(raw_text)
    for k, v in rc.items():
        f[f"raw_{k}"] = _rate(v, nw)
    f["eg_comma_share"] = rc["eg_comma"] / rc["eg"] if rc["eg"] else math.nan
    f["ie_comma_share"] = rc["ie_comma"] / rc["ie"] if rc["ie"] else math.nan
    f["oxford_share"] = rc["oxford_yes"] / (rc["oxford_yes"] + rc["oxford_no"]) if (rc["oxford_yes"] + rc["oxford_no"]) else math.nan
    f["percent_sign_share"] = rc["percent_sign"] / (rc["percent_sign"] + rc["percent_word"]) if (rc["percent_sign"] + rc["percent_word"]) else math.nan
    f["fig_abbrev_share"] = rc["fig_abbrev"] / (rc["fig_abbrev"] + rc["figure_full"]) if (rc["fig_abbrev"] + rc["figure_full"]) else math.nan
    f["unit_spaced_share"] = rc["unit_spaced"] / (rc["unit_spaced"] + rc["unit_attached"]) if (rc["unit_spaced"] + rc["unit_attached"]) else math.nan
    f["small_num_word_share"] = rc["small_num_word"] / (rc["small_num_word"] + rc["small_num_digit"]) if (rc["small_num_word"] + rc["small_num_digit"]) else math.nan
    # paragraphs
    if paragraphs:
        plens = [sum(s["n"] for s in p) for p in paragraphs if p]
        psents = [len(p) for p in paragraphs if p]
        if plens:
            f["para_len_mean"] = statistics.fmean(plens)
            f["para_len_sd"] = statistics.pstdev(plens) if len(plens) > 1 else 0.0
            f["para_sents_mean"] = statistics.fmean(psents)
            f["one_sent_para_share"] = sum(n == 1 for n in psents) / len(psents)
            firsts = [p[0]["n"] for p in paragraphs if p]
            f["para_first_sent_len"] = statistics.fmean(firsts)
    # readability (syllables via a vowel-group heuristic; textstat when available)
    syl = sum(_syllables(w) for w in alpha)
    f["syllables_per_word"] = syl / max(len(alpha), 1)
    f["flesch"] = 206.835 - 1.015 * (f["sent_len_mean"] or 0) - 84.6 * f["syllables_per_word"]
    f["fk_grade"] = 0.39 * (f["sent_len_mean"] or 0) + 11.8 * f["syllables_per_word"] - 15.59
    return f


_SYL_RE = re.compile(r"[aeiouy]+")


def _syllables(w: str) -> int:
    w = w.lower()
    n = len(_SYL_RE.findall(w))
    if w.endswith("e") and not w.endswith(("le", "ee")) and n > 1:
        n -= 1
    return max(n, 1)


# --------------------------------------------------------------------------- units
def doc_features(parsed: dict, sec_types: set | None = None) -> dict:
    paras = [p for p in parsed["paragraphs"] if not sec_types or p.get("sec_type") in sec_types]
    sents = [s for p in paras for s in p["sents"]]
    raw = "\n\n".join(p["raw"] for p in paras)
    return unit_features(sents, raw, [p["sents"] for p in paras])


def make_chunks(parsed: dict, size: int = 500, min_size: int = 250) -> list[dict]:
    """Consecutive sentences grouped into ~size-word chunks; a chunk never mixes the abstract with the body."""
    chunks, cur, cur_n, cur_raw, cur_paras = [], [], 0, [], []
    locs = []

    def flush():
        nonlocal cur, cur_n, cur_raw, cur_paras, locs
        if cur and cur_n >= min_size:
            chunks.append(dict(sents=cur, raw=" ".join(cur_raw), n_words=cur_n, locs=locs,
                               sec_types=sorted({l[2] for l in locs}), paragraphs=cur_paras))
        elif cur and chunks:  # too small: append to the previous chunk
            chunks[-1]["sents"] += cur
            chunks[-1]["raw"] += " " + " ".join(cur_raw)
            chunks[-1]["n_words"] += cur_n
            chunks[-1]["locs"] += locs
            chunks[-1]["paragraphs"] += cur_paras
        cur, cur_n, cur_raw, cur_paras, locs = [], 0, [], [], []

    prev_abs = None
    for pi, p in enumerate(parsed["paragraphs"]):
        is_abs = p.get("sec_type") == "abstract"
        if prev_abs is not None and is_abs != prev_abs:
            flush()
        prev_abs = is_abs
        para_sents = []
        for si, s in enumerate(p["sents"]):
            cur.append(s)
            para_sents.append(s)
            cur_n += s["n"]
            locs.append((pi, si, p.get("sec_type", "other"), p.get("heading", "")))
            if cur_n >= size:
                cur_raw.append(" ".join(x["text"] for x in para_sents))
                cur_paras.append(para_sents)
                para_sents = []
                flush()
        if para_sents:
            cur_raw.append(" ".join(x["text"] for x in para_sents))
            cur_paras.append(para_sents)
    flush()
    return chunks


def chunk_features(chunk: dict) -> dict:
    return unit_features(chunk["sents"], chunk["raw"], chunk["paragraphs"])


_TYPO = str.maketrans({"\u2019": "'", "\u2018": "'", "`": "'", "\u2032": "'", "\u201c": '"', "\u201d": '"',
                       "\u201e": '"', "\u2212": "-", "\u2013": "-", "\u2010": "-", "\u2011": "-"})


def norm_typo(s: str) -> str:
    """One spelling for marks that depend on the file format, not on the writer: a PDF has curly quotes,
    en dashes and minus signs where a LaTeX or Markdown source has straight quotes and hyphens. Every
    replacement is one character for one character, so offsets in the text stay valid."""
    return s.translate(_TYPO)


def text_for_vectors(sents: list[dict]) -> tuple[str, str]:
    """(word string, POS string) used by the n-gram vectorizers; numbers become '#'."""
    words = " ".join(re.sub(r"\d", "#", norm_typo(w)) for s in sents for w in s["words"])
    pos = " | ".join(s["pos"].replace("PUNCT", "P") for s in sents)
    return words, pos


def char_text(sents: list[dict]) -> str:
    """Sentence text with digits masked, citations as CITE, for character n-grams."""
    return " ".join(re.sub(r"\d", "#", norm_typo(s["text"])) for s in sents)


_DVMA_KEEP: set | None = None
_ALPHA_RE = re.compile(r"[A-Za-z]+")


def dvma_keep(k: int = 300) -> set:
    """General-English frequent words kept by text distortion (wordfreq top-k, saved in resources/)."""
    global _DVMA_KEEP
    if _DVMA_KEEP is None:
        from pathlib import Path
        p = Path(__file__).parent / "resources" / f"dvma_keep_{k}.txt"
        words = p.read_text(encoding="utf-8").split() if p.exists() else list(L.FUNCTION_WORDS)
        _DVMA_KEEP = {w.lower() for w in words} | {"cite"}
    return _DVMA_KEEP


def dvma_text(sents: list[dict]) -> str:
    """Text distortion, multiple asterisks (Stamatatos 2017): every word outside the k most frequent
    general-English words becomes one '*' per letter, digits become '#'. Keeps punctuation, word
    lengths and function-word patterns; removes topic vocabulary ('latency', 'frame', 'player')."""
    keep = dvma_keep()

    def rep(m):
        w = m.group(0)
        return w if w.lower() in keep else "*" * len(w)

    return " ".join(re.sub(r"\d", "#", _ALPHA_RE.sub(rep, norm_typo(s["text"]))) for s in sents)
