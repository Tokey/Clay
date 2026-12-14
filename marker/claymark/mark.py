"""Read a PDF, find where it departs from the two authors, and list the places as marks.

A mark is a place on a page with a reason:
  sentence   the sentence pulls its passage away from an author (occlusion with the full ClayValuator model)
  word       a word inside such a sentence that the n-gram classifiers count against the author
  rule       a rule of the skill is broken (rules.yaml)
  paragraph  half or more of a paragraph's sentences are marked: rewrite it as a whole
  section    the section scores under the target for an author
  figure     a figure or table, with measured facts about its caption and labels
Document-level findings (register, scores, actions) go to the summary, not to a place.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

NAME = {"claypool": "advisor", "tokey": "student"}
DEFAULTS = dict(sentence_logit=-0.40, strong_logit=-0.80, gate=0.95, max_share=0.30, word=-0.006, words_per_sentence=3,
                label_min_pt=6.0, caption_min_words=6)


def tabular(text: str) -> bool:
    """A 'sentence' of eight or more tokens, more than 40% of them with digits, is a table row, not prose."""
    toks = text.split()
    return len(toks) >= 8 and sum(any(ch.isdigit() for ch in t) for t in toks) / len(toks) > 0.4


def in_float(rects: dict, floats: list) -> bool:
    """True when the first line of the text lies inside a figure or table region: the parser read it out of a
    float, so it is not prose and gets no mark. rects = {page: [(x0, y0, x1, y1), ...]}; floats = [(page, rect)]."""
    for pg, rs in rects.items():
        for r in rs[:1]:
            cx, cy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
            if any(fp == pg and fr[0] <= cx <= fr[2] and fr[1] <= cy <= fr[3] for fp, fr in floats):
                return True
    return False


def pick_sentences(chunks: list, cfg: dict):
    """The sentences to mark. A sentence of five or more words is a candidate for an author when taking it out
    raises its passage's logit by more than cfg['sentence_logit'] (its effect d is below that value) and the
    passage scores under cfg['gate'] for that author. At most cfg['max_share'] of the sentences are kept, the
    strongest first. Returns (candidates, ids of the kept sentences, number of sentences of five or more words);
    a candidate is (strongest effect, chunk, sentence, authors)."""
    cand = []
    for c in chunks:
        for s in c["sents"]:
            if not s.get("d") or s["n"] < 5:
                continue
            hit = [p for p in ("claypool", "tokey") if s["d"][p] < cfg["sentence_logit"] and c["prob"][p] < cfg["gate"]]
            if hit:
                cand.append((min(s["d"][p] for p in hit), c, s, hit))
    n_sent = sum(1 for c in chunks for s in c["sents"] if s["n"] >= 5)
    keep = {id(x[2]) for x in sorted(cand, key=lambda x: x[0])[: max(1, int(n_sent * cfg["max_share"]))]}
    return cand, keep, n_sent


def rewrite_paragraph(n_sents: int, n_marked: int) -> bool:
    """A paragraph of two or more sentences is marked as a whole when half or more of them (at least two) are marked."""
    return n_sents >= 2 and n_marked >= max(2, (n_sents + 1) // 2)


def figure_notes(f: dict, cfg: dict) -> list:
    """Measured problems of one figure or table (see figures.find_figures for the fields)."""
    notes = []
    if f["label_min_size"] is not None and f["kind"] == "figure" and f["label_min_size"] < cfg["label_min_pt"]:
        notes.append(f"the smallest text in the figure is {f['label_min_size']} pt (the caption is "
                     f"{f['caption_size']} pt): enlarge the labels")
    if f["caption_words"] < cfg["caption_min_words"]:
        notes.append(f"the caption has {f['caption_words']} words: say what the figure shows and how to read it")
    if f["caption"] and not f["caption"].rstrip().endswith("."):
        notes.append("the caption does not end with a period")
    if f["kind"] == "figure" and f["raster_share"] > 0.5:
        notes.append("the figure is a raster image: export plots as vector graphics (screenshots are fine)")
    return notes


def _root(root):
    root = Path(root).resolve() if root else Path(__file__).resolve().parents[2]
    if str(root / "evaluator") not in sys.path:
        sys.path.insert(0, str(root / "evaluator"))
    return root


def analyse(pdf_path, root=None, model="auto", exclude=None, out_dir=None, cfg=None):
    import pymupdf
    root = _root(root)
    from clayvaluator.attribute import attribute
    from clayvaluator.features import parse_document
    from clayvaluator.ingest import load_document
    from clayvaluator.score import TARGETS, Evaluator

    from .figures import find_figures
    from .locate import WordStream

    cfg = {**DEFAULTS, **(cfg or {})}
    ev = Evaluator(root, model)
    parsed = parse_document(load_document(pdf_path))
    rep = ev.score_parsed(parsed, source=str(pdf_path), exclude=exclude)
    attr = attribute(ev, parsed, source=str(pdf_path), exclude=exclude)
    pdf = pymupdf.open(str(pdf_path))
    ws = WordStream(pdf)
    marks, lost = [], 0
    paras = parsed["paragraphs"]
    figs = find_figures(pdf, Path(out_dir) / "figures" if out_dir else None)
    floats = [(f["page"], f["rect"]) for f in figs]
    # the copy guard can drop sentences, so paragraph numbers are taken from the text, not from the chunk
    index = {}
    for pi, p in enumerate(paras):
        for si, sx in enumerate(p["sents"]):
            index.setdefault(sx["text"], []).append((pi, si))

    # ---- sentences and words
    cand, keep, n_sent = pick_sentences(attr["chunks"], cfg)
    spans, loc = {}, {}
    for c in attr["chunks"]:  # locate every sentence in order, so the cursor follows the text
        for s in c["sents"]:
            spans[id(s)] = ws.find(s["text"])
            hit = index.get(s["text"])
            loc[id(s)] = hit.pop(0) if hit else (s["para"], s["sent"])
    per_para = {}
    for _, c, s, hit in cand:
        if id(s) not in keep:
            continue
        span = spans.get(id(s))
        if tabular(s["text"]) or (span and in_float(ws.rects(*span), floats)):
            continue
        if span is None:
            lost += 1
        s_para, s_sent = loc[id(s)]
        who = "both" if len(hit) == 2 else NAME[hit[0]]
        cols = {p: attr["profiles"].index(p) + 1 for p in hit}
        worst = sorted(s["words"], key=lambda w: min(w[i] for i in cols.values()))
        words = [(w[0], round(min(w[i] for i in cols.values()), 3)) for w in worst[: cfg["words_per_sentence"]]
                 if min(w[i] for i in cols.values()) < cfg["word"] and w[0] not in ("CITE", "CITE.", "CITE,")]
        strong = min(s["d"][p] for p in hit) < cfg["strong_logit"]
        names = " and the ".join(NAME[p] for p in hit)
        eff = ", ".join("%s %+.2f" % (NAME[p], s["d"][p]) for p in hit)
        prob = ", ".join("%s %.2f" % (NAME[p], c["prob"][p]) for p in hit)
        reason = (f"Reads unlike the {names}: taking this sentence out would raise the passage score "
                  f"({eff} logit; the passage scores {prob}).")
        if words:
            reason += " Wording counted against the author: " + ", ".join(w for w, _ in words) + "."
        m = dict(id=f"S{len([x for x in marks if x['kind'] == 'sentence']) + 1}", kind="sentence", who=who, strong=strong,
                 text=s["text"], para=s_para, sent=s_sent, sec_type=s["sec_type"], heading=s["heading"],
                 effect={NAME[p]: round(s["d"][p], 2) for p in hit}, reason=reason,
                 rects=ws.rects(*span) if span else {})
        marks.append(m)
        per_para.setdefault(s_para, []).append(m)
        if span:
            pos = span[0]
            for tok, _ in [(w[0], 0) for w in s["words"]]:
                sp, nxt = ws.find_within(tok, pos, span[1])
                if sp is None:
                    continue
                pos = nxt
                hitw = next((w for w in words if w[0] == tok), None)
                if hitw:
                    words.remove(hitw)
                    marks.append(dict(id=f"{m['id']}w", kind="word", who=who, text=tok, para=s_para, parent=m["id"],
                                      reason=f"'{tok.strip('.,;:()')}' is counted against the author here ({hitw[1]:+.3f}).",
                                      rects=ws.rects(*sp)))

    # ---- paragraphs
    for pi, ms in sorted(per_para.items()):
        n = len(paras[pi]["sents"]) if pi < len(paras) else 0
        if rewrite_paragraph(n, len(ms)):
            rects = {}
            for m in ms:
                for p, rs in m["rects"].items():
                    rects.setdefault(p, []).extend(rs)
            marks.append(dict(id=f"P{pi}", kind="paragraph", who="both" if len({m['who'] for m in ms}) > 1 else ms[0]["who"],
                              para=pi, sec_type=paras[pi].get("sec_type", ""), heading=paras[pi].get("heading", ""),
                              text=" ".join(x["text"] for x in paras[pi]["sents"]), children=[m["id"] for m in ms],
                              reason=f"{len(ms)} of the {n} sentences in this paragraph are marked: rewrite the paragraph as a whole.",
                              rects={p: [[min(r[0] for r in rs), min(r[1] for r in rs), max(r[2] for r in rs),
                                          max(r[3] for r in rs)]] for p, rs in rects.items()}))

    # ---- rules
    general = []
    for i, f in enumerate(rep.get("findings", [])):
        if f.get("severity") not in ("error", "warning"):
            continue
        pi, si = f.get("para", -1), f.get("sent", -1)
        why = f"{f['rule_id']}: {f['message']}"
        if pi is None or pi < 0 or pi >= len(paras):
            general.append(dict(rule=f["rule_id"], severity=f["severity"], message=f["message"], suggestion=f.get("suggestion", "")))
            continue
        sents = paras[pi]["sents"]
        target = sents[si]["text"] if 0 <= si < len(sents) else (sents[0]["text"] if sents else "")
        span = ws.find(target, advance=False) if target else None
        rects = {}
        if tabular(target) or (span and in_float(ws.rects(*span), floats)):
            continue
        if span:
            piece = f.get("match") or ""
            sp, _ = ws.find_within(piece, span[0], span[1]) if piece and len(piece) < 80 else (None, 0)
            rects = ws.rects(*(sp or span))
        else:
            lost += 1
        marks.append(dict(id=f"R{len([x for x in marks if x['kind'] == 'rule']) + 1}", kind="rule", severity=f["severity"],
                          rule=f["rule_id"], who=f.get("author", "both"), para=pi, sent=si, sec_type=f.get("sec_type", ""),
                          heading=f.get("section", ""), reason=why,
                          text=target if si >= 0 else " ".join(x["text"] for x in sents),
                          hint=f.get("suggestion", ""), whole_paragraph=si < 0, rects=rects))

    # ---- sections
    first_para = {}
    for pi, p in enumerate(paras):
        first_para.setdefault(p.get("sec_type", "other"), pi)
    for sec, row in rep.get("sections", {}).items():
        low = [p for p in ("claypool", "tokey") if row.get(p, 1) < TARGETS[p]]
        if not low or sec not in first_para:
            continue
        p0 = paras[first_para[sec]]
        span = ws.find(p0["sents"][0]["text"], advance=False) if p0["sents"] else None
        rects = {}
        if span:
            r = ws.rects(span[0], min(span[0] + 12, span[1]))
            rects = {p: rs[:1] for p, rs in r.items()}
        adv = [a["message"] for a in rep.get("advice_profile", []) if a.get("section") == sec][:4]
        marks.append(dict(id=f"X-{sec}", kind="section", who="both" if len(low) == 2 else NAME[low[0]], sec_type=sec,
                          heading=p0.get("heading", ""), para=first_para[sec], text=p0.get("heading", sec),
                          scores={NAME[p]: round(row[p], 3) for p in ("tokey", "claypool")}, n_words=row.get("n_words"),
                          reason=(f"Section '{sec.replace('_', ' ')}' scores student {row['tokey']:.2f}, advisor {row['claypool']:.2f} "
                                  f"(target {TARGETS['tokey']:.2f} each)." + (" " + " ".join(adv) if adv else "")),
                          rects=rects))

    # ---- figures and tables
    for f in figs:
        notes = figure_notes(f, cfg)
        marks.append(dict(id=f["id"], kind=f["kind"], who="both", text=f["caption"], page=f["page"],
                          reason=("Measured: " + "; ".join(notes) + "." if notes else
                                  f"No measured problem. Check the {f['kind']} against the {f['kind']} rules of the skill (module 04)."),
                          facts={k: f[k] for k in ("caption_words", "caption_size", "label_min_size", "n_labels", "raster_share")},
                          crop=f.get("crop"), rects={f["page"]: [f["rect"]]}, caption_rect=f["caption_rect"], needs_review=True))

    scores = {k: round(v["score"], 3) for k, v in rep["scores"].items()}
    reg = next((r for r in rep.get("register", []) if r["scope"] == "document"), None)
    summary = dict(source=str(pdf_path), model=rep["model"], n_words=rep["n_words"], n_pages=pdf.page_count, scores=scores,
                   targets={"student": TARGETS["tokey"], "advisor": TARGETS["claypool"], "blend": 0.95},
                   copy_guard=rep.get("copy_guard", {}).get("status", "ok"),
                   sections={k: {NAME[p]: round(v[p], 3) for p in ("tokey", "claypool")} for k, v in rep.get("sections", {}).items()},
                   register={k: v for k, v in (reg or {}).get("features", {}).items()},
                   actions=[dict(kind=a.get("kind"), where=a.get("where", ""), what=a.get("what", ""), how=a.get("how", ""))
                            for a in rep.get("actions", [])[:14]],
                   habits=[h for h in rep.get("habits", []) if h["scope"] == "document"],
                   general=general, counts={k: sum(1 for m in marks if m["kind"] == k) for k in
                                            ("sentence", "word", "rule", "paragraph", "section", "figure", "table")},
                   not_located=lost, n_sentences=n_sent)
    for m in marks:
        m["rects"] = {str(k): v for k, v in m["rects"].items()}
        if "page" not in m:
            m["page"] = min((int(k) for k in m["rects"]), default=None)
    pdf.close()
    return dict(summary=summary, marks=marks), rep


def marks_markdown(data: dict) -> str:
    """The marks as a short text file for the person or agent who writes the suggestions (no coordinates)."""
    S, marks = data["summary"], data["marks"]
    sc = S["scores"]
    L = ["# Marks to answer", "",
         f"Scores: student {sc['tokey']:.3f}, advisor {sc['claypool']:.3f}, blend {sc['blend']:.3f} "
         f"(targets {S['targets']['student']:.2f}, {S['targets']['advisor']:.2f}, {S['targets']['blend']:.2f}).", "",
         "Register outside the authors' range: " + ("; ".join(f"{k} {v['value']:.2f} ({v['flag']})" for k, v in S.get("register", {}).items()
                                                        if v.get("flag")) or "none") + ".", ""]
    if S.get("habits"):
        L += ["## Word habits outside the authors' ranges (uses per 1,000 words; student and advisor p10-p90)", ""]
        L += [f"- {h['what']}: {h['rate']:.1f} here ({h['count']} uses); student {h['student'][0]:.1f}-{h['student'][2]:.1f}, "
              f"advisor {h['advisor'][0]:.1f}-{h['advisor'][2]:.1f}; {h['flag']}. {h['advice']}".rstrip() for h in S["habits"]] + [""]
    if S.get("actions"):
        L += ["## What the evaluator says to change first", ""] + [f"- {a['what']} {a['how']}".strip() for a in S["actions"][:8]] + [""]
    order = {"section": 0, "paragraph": 1, "sentence": 2, "rule": 3}
    body = [m for m in marks if m["kind"] in order]
    secs = []
    for m in body:
        if m.get("sec_type") not in secs:
            secs.append(m.get("sec_type"))
    kids = {c for m in body if m["kind"] == "paragraph" for c in m.get("children", [])}
    for sec in secs:
        L += [f"## {str(sec).replace('_', ' ')}", ""]
        for m in sorted((m for m in body if m.get("sec_type") == sec),
                        key=lambda m: (m.get("para", 0), order[m["kind"]], m.get("sent", 0) or 0)):
            if m["kind"] == "section":
                L += [f"**{m['id']}** (section, {m['who']}): {m['reason']}", ""]
                continue
            tag = " (inside " + next(p["id"] for p in body if p["kind"] == "paragraph" and m["id"] in p.get("children", [])) + ")" \
                if m["id"] in kids else ""
            L += [f"**{m['id']}** ({m['kind']}, {m.get('who', '')}, page {m['page'] + 1 if m.get('page') is not None else '?'}){tag}",
                  f"> {m['text']}", m["reason"] + (f" Rule advice: {m['hint']}" if m.get("hint") else ""), ""]
    figs = [m for m in marks if m["kind"] in ("figure", "table")]
    if figs:
        L += ["## Figures and tables", ""]
        for m in figs:
            L += [f"**{m['id']}** (page {m['page'] + 1}; crop: {m.get('crop', 'none')})", f"> {m['text']}",
                  f"{m['reason']} Facts: {m['facts']}", ""]
    return "\n".join(L)


def run(pdf_path, out_dir, root=None, model="auto", exclude=None, cfg=None):
    from .render import build_pdf
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    data, rep = analyse(pdf_path, root, model, exclude, out, cfg)
    (out / "marks.json").write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")
    (out / "report.json").write_text(json.dumps(rep, default=str), encoding="utf-8")
    todo = {"marks": {m["id"]: {"suggestion": "", "note": ""} for m in data["marks"]
                      if m["kind"] in ("sentence", "paragraph", "rule", "figure", "table")},
            "sections": {m["sec_type"]: {"suggestion": "", "note": ""} for m in data["marks"] if m["kind"] == "section"},
            "general": []}
    if not (out / "suggestions.json").exists():
        (out / "suggestions.json").write_text(json.dumps(todo, indent=1, ensure_ascii=False), encoding="utf-8")
    (out / "marks.md").write_text(marks_markdown(data), encoding="utf-8")
    (out / "text").mkdir(exist_ok=True)
    by_sec = {}
    for p in rep.get("paragraphs", []):
        by_sec.setdefault(p.get("sec_type") or "other", []).append(" ".join(p["sents"]))
    for sec, ps in by_sec.items():  # the parsed text of each section, for a whole-section rewrite
        (out / "text" / f"{sec}.txt").write_text("\n\n".join(ps), encoding="utf-8")
    pdf_out = out / (Path(pdf_path).stem + ".marked.pdf")
    build_pdf(pdf_path, data, None, pdf_out)
    return data, pdf_out
