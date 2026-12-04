"""spaCy parsing with academic-text normalization.

Citations become the single token CITE (their count is kept), abbreviations whose
period would break sentence splitting (et al., Fig., vs., Eq., Sec., approx.) are
protected, URLs become URL. Each paragraph is parsed into compact sentence records
that the feature extractor and the diagnostics share.
"""
from __future__ import annotations

import re

_NLP = None

CITE_NUM_RE = re.compile(r"\s?\[\s*\d+[a-z]?(?:\s*[,–\-]\s*\d+[a-z]?)*\s*\]")
CITE_AY_RE = re.compile(r"\s?\[(?=[^\[\]]{0,240}(?:19|20)\d\d)[A-Z][^\[\]]{0,240}\]")
CITE_TEX_RE = re.compile(r"\[CIT\]")
URL_RE = re.compile(r"https?://\S+|www\.\S+")
PROTECT = [
    (re.compile(r"\bet al\."), "et al"),
    (re.compile(r"\b(Figs?|Eqs?|Secs?|Tab|Ref|Refs|No|Nos|approx|resp|cf|ca|vs|Vol|pp|Ch)\.(?=\s|\d|$)"), r"\1"),
    (re.compile(r"\b([A-Z])\.\s(?=[A-Z][a-z])"), r"\1 "),  # initials "M. Claypool"
]


def get_nlp():
    global _NLP
    if _NLP is None:
        import spacy
        _NLP = spacy.load("en_core_web_sm", disable=["ner"])
        _NLP.max_length = 5_000_000
    return _NLP


def prepare(text: str) -> tuple[str, int]:
    """Return (text for spaCy, number of citations removed)."""
    n_cite = len(CITE_NUM_RE.findall(text)) + len(CITE_AY_RE.findall(text)) + len(CITE_TEX_RE.findall(text))
    t = CITE_TEX_RE.sub(" CITE", text)
    t = CITE_AY_RE.sub(" CITE", t)
    t = CITE_NUM_RE.sub(" CITE", t)
    t = URL_RE.sub("URL", t)
    for rx, rep in PROTECT:
        t = rx.sub(rep, t)
    t = re.sub(r"\s+", " ", t).strip()
    return t, n_cite


PASSIVE_DEPS = {"nsubjpass", "auxpass", "csubjpass"}
SUBORD_DEPS = {"advcl", "ccomp", "xcomp", "acl", "relcl", "csubj", "csubjpass"}


def sentence_record(sent) -> dict:
    toks = [t for t in sent if not t.is_space]
    words = [t for t in toks if (t.is_alpha or t.like_num or t.text == "CITE")]
    deps = [t.dep_ for t in toks]
    rec = dict(
        text=sent.text.strip(),
        n=len([w for w in words if w.text != "CITE"]),
        words=[w.lower_ for w in words if w.text != "CITE"],
        lemmas=[w.lemma_.lower() for w in words if w.text != "CITE"],
        pos=" ".join(t.pos_ for t in toks),
        tag=" ".join(t.tag_ for t in toks),
        passive=any(d in PASSIVE_DEPS for d in deps),
        n_subord=sum(d in SUBORD_DEPS for d in deps),
        n_relcl=deps.count("relcl"),
        n_advcl=deps.count("advcl"),
        n_conj=deps.count("conj"),
        n_cc=deps.count("cc"),
        n_cite=sum(1 for t in toks if t.text == "CITE"),
        root_lemma=next((t.lemma_.lower() for t in toks if t.dep_ == "ROOT"), ""),
        subj=next((t.lower_ for t in toks if t.dep_ in ("nsubj", "nsubjpass")), ""),
        first=(toks[0].text if toks else ""),
        first2=" ".join(t.lower_ for t in toks[:2]),
        first_pos=(toks[0].pos_ if toks else ""),
        first_tag=(toks[0].tag_ if toks else ""),
    )
    try:
        nps = [len(nc) for nc in sent.noun_chunks]
    except Exception:  # noqa: BLE001
        nps = []
    rec["np_lens"] = nps
    return rec


def parse_paragraphs(paragraphs: list[str], batch_size: int = 64) -> list[dict]:
    """Parse paragraphs; returns [{raw, prepared, n_cite, sents:[sentence_record]}]."""
    nlp = get_nlp()
    prepped = [prepare(p) for p in paragraphs]
    out = []
    for (pt, nc), raw, doc in zip(prepped, paragraphs, nlp.pipe([p for p, _ in prepped], batch_size=batch_size)):
        sents = [sentence_record(s) for s in doc.sents if any(t.is_alpha for t in s)]
        # merge fragments created by stray splits (e.g. a sentence that is only "CITE." or a number)
        merged = []
        for s in sents:
            if merged and (s["n"] < 3 and not re.search(r"[A-Za-z]{3,}", s["text"]) or
                           re.match(r"^[a-z]", s["text"]) and len(merged[-1]["text"]) > 0 and
                           not merged[-1]["text"].endswith((".", "?", "!", ":"))):
                prev = merged[-1]
                for k in ("words", "lemmas", "np_lens"):
                    prev[k] = prev[k] + s[k]
                for k in ("n", "n_subord", "n_relcl", "n_advcl", "n_conj", "n_cc", "n_cite"):
                    prev[k] += s[k]
                prev["pos"] += " " + s["pos"]
                prev["tag"] += " " + s["tag"]
                prev["passive"] = prev["passive"] or s["passive"]
                prev["text"] = prev["text"] + " " + s["text"]
            else:
                merged.append(s)
        out.append(dict(raw=raw, prepared=pt, n_cite=nc, sents=merged))
    return out
