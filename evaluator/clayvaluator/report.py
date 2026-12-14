"""Render a score report (score.Evaluator.score output) as terminal text, Markdown or HTML."""
from __future__ import annotations

import html
import math

PROFILE_LABEL = {"blend": "Blend (0.6 student + 0.4 advisor)", "tokey": "Student (first-author papers)",
                 "claypool": "Advisor + lab (Claypool)", "claypool_first": "Advisor first-author only"}


def _pct(x):
    return "n/a" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{100 * x:.1f}%"


def _bar(x, width=20):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "?" * width
    n = int(round(width * max(0.0, min(1.0, x))))
    return "#" * n + "." * (width - n)


def to_terminal(rep: dict, n_actions: int = 14) -> str:
    L = [f"ClayValuator  {rep['source']}  ({rep['n_words']} words, model {rep['model']})", ""]
    for p in ("blend", "tokey", "claypool", "claypool_first"):
        s = rep["scores"].get(p)
        if not s:
            continue
        lo, hi = s["interval"]
        pc = f"{s['percentile']:.0f}th pct of genuine" if s.get("percentile") is not None else ""
        L.append(f"  {PROFILE_LABEL[p]:<36} [{_bar(s['score'])}] {_pct(s['score']):>6}  (90% {_pct(lo)}-{_pct(hi)})  {pc}")
    t = rep["target"]
    L.append("")
    L.append("  target " + ("MET" if t["met"] else "not met") + ": " +
             ", ".join(f"{k}={'yes' if v else 'NO'}" for k, v in t.items() if k != "met"))
    if rep.get("inconclusive"):
        L.append("  note: under 1,500 words, scores are indicative only")
    cg = rep["copy_guard"]
    L.append(f"  copy guard: {cg.get('status')} (max containment {cg.get('max_containment')}, "
             f"{len(cg.get('dropped', []))} sentences ignored)")
    if rep.get("sections"):
        L.append("")
        L.append("  sections: " + "  ".join(f"{k} {_pct(v['blend'])}" for k, v in rep["sections"].items()))
    L.append("")
    L.append(f"  top actions ({len(rep['actions'])} total):")
    for i, a in enumerate(rep["actions"][:n_actions], 1):
        head = f"{a.get('rule', a['kind'])}" + (f" x{a['count']}" if a.get("count", 1) > 1 else "")
        L.append(f"  {i:>2}. [{head}] {a['what']}")
        if a.get("how"):
            L.append(f"      -> {a['how']}")
        L.append(f"      at: {a['where'][:160]}")
    return "\n".join(L)


def to_markdown(rep: dict) -> str:
    L = [f"# Style report: {rep['source']}", "",
         f"{rep['n_words']} words, {rep['n_paragraphs']} paragraphs; model `{rep['model']}`; rules `{rep.get('rules_file')}`", "",
         "## Scores", "", "| Profile | Score | 90% interval | Percentile among genuine papers |", "|---|---|---|---|"]
    for p in ("blend", "tokey", "claypool", "claypool_first"):
        s = rep["scores"].get(p)
        if s:
            L.append(f"| {PROFILE_LABEL[p]} | {_pct(s['score'])} | {_pct(s['interval'][0])} - {_pct(s['interval'][1])} | "
                     f"{'' if s.get('percentile') is None else str(s['percentile']) + 'th'} |")
    t = rep["target"]
    L += ["", f"**Target {'met' if t['met'] else 'not met'}**: " +
          ", ".join(f"{k} = {'yes' if v else '**no**'}" for k, v in t.items() if k != "met"), ""]
    cg = rep["copy_guard"]
    L += [f"Copy guard: **{cg.get('status')}** (max containment {cg.get('max_containment')}; "
          f"{len(cg.get('dropped', []))} sentences ignored for scoring)."]
    if cg.get("dropped"):
        L.append("")
        for d in cg["dropped"][:10]:
            L.append(f"- P{d['para']} S{d['sent']} ({int(100 * d['cover'])}% copied): {d['text'][:140]}")
    if rep.get("sections"):
        L += ["", "## Sections", "", "| Section | Words | Blend | Student | Advisor |", "|---|---|---|---|---|"]
        for k, v in rep["sections"].items():
            L.append(f"| {k} | {v['n_words']} | {_pct(v['blend'])} | {_pct(v['tokey'])} | {_pct(v['claypool'])} |")
    if rep.get("register"):
        from .score import Evaluator
        feats = Evaluator.REGISTER_FEATS
        L += ["", "## Register", "",
              "Value, then a flag when it is outside an author's 5-95% band: `-` below, `+` above; S = student, A = advisor. "
              "Flags on both authors mean the prose is outside the authors' register.", "",
              "| Scope | Words | " + " | ".join(n for _, n in feats) + " |", "|---|---|" + "---|" * len(feats)]
        for r in rep["register"]:
            cells = []
            for f, _ in feats:
                v = r["features"].get(f)
                cells.append("" if not v else f"{v['value']:.2f}" + (f" **{v['flag']}**" if v["flag"] else ""))
            L.append(f"| {r['scope']} | {r['n_words']} | " + " | ".join(cells) + " |")
    if rep.get("habits"):
        from .habits import to_markdown as habits_md
        L += ["", "## Word habits outside the authors' ranges", "",
              "Uses per 1,000 words against the 10th, 50th and 90th percentile of each author's papers. 'high' and 'low' "
              "are outside both authors; 'for advisor' or 'for student' is outside that author only.", "", habits_md(rep["habits"])]
    L += ["", "## What to change, in priority order", ""]
    for i, a in enumerate(rep["actions"], 1):
        head = a.get("rule", a["kind"])
        L.append(f"{i}. **[{head}{' x' + str(a['count']) if a.get('count', 1) > 1 else ''}]** {a['what']}")
        if a.get("how"):
            L.append(f"   - Fix: {a['how']}")
        if a.get("why"):
            L.append(f"   - Why: {a['why']}")
        L.append(f"   - Where: {a['where']}")
    L += ["", "## Passages (500-word chunks)", "", "| # | Sections | Blend | Student | Advisor | Starts with |", "|---|---|---|---|---|---|"]
    for r in rep["chunks"]:
        L.append(f"| {r['chunk']} | {' / '.join(r['sections'][:2])} | {_pct(r['blend'])} | {_pct(r['tokey'])} | "
                 f"{_pct(r['claypool'])} | {html.escape(r['first'][:60])} |")
    if rep.get("advice_doc"):
        L += ["", "## Statistical profile (largest deviations)", ""]
        for a in rep["advice_doc"]:
            L.append(f"- {a['detail']}{'  (the two authors differ here)' if a['conflict'] else ''}  \n  -> {a['message']}")
    lx = rep.get("lexical") or {}
    if lx.get("overused") or lx.get("missing"):
        L += ["", "## Vocabulary", ""]
        for o in lx.get("overused", []):
            L.append(f"- overused: '{o['term']}' {o['rate']}/1k (authors {o['rate_author']}/1k)")
        if lx.get("missing"):
            L.append("- absent author words: " + ", ".join(f"'{m['term']}'" for m in lx["missing"]))
    return "\n".join(L) + "\n"


CSS = """
body{font-family:Georgia,serif;max-width:1100px;margin:2em auto;color:#222;line-height:1.5}
h1,h2{font-family:Helvetica,Arial,sans-serif}
table{border-collapse:collapse;margin:.5em 0}td,th{border-bottom:1px solid #ccc;padding:3px 10px;text-align:left}
.bar{display:inline-block;height:10px;background:#3a7;vertical-align:middle}
.barbg{display:inline-block;width:160px;height:10px;background:#eee;vertical-align:middle}
.para{padding:6px 10px;margin:6px 0;border-left:6px solid #ddd}
.h{font-family:Helvetica,Arial,sans-serif;font-weight:bold;margin-top:1.2em}
.f-error{background:#f8c4c4;border-bottom:2px solid #c00;cursor:help}
.f-warning{background:#fbe6b0;border-bottom:2px solid #c90;cursor:help}
.f-info{background:#dde8f8;border-bottom:1px dotted #369;cursor:help}
.act{margin:4px 0}.small{font-size:85%;color:#555}
.src{font-family:monospace;font-size:80%;color:#888}
"""


def _tint(x):
    if x is None:
        return "#ddd"
    # red (0) -> amber (0.5) -> green (1)
    r = int(220 - 150 * x)
    g = int(80 + 120 * x)
    return f"rgb({r},{g},90)"


def to_html(rep: dict) -> str:
    E = html.escape
    out = [f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>Style report</title><style>{CSS}</style></head><body>",
           f"<h1>Style report</h1><p class='small'>{E(rep['source'])} &middot; {rep['n_words']} words &middot; model {E(rep['model'])}</p>",
           "<h2>Scores</h2><table><tr><th>Profile</th><th>Score</th><th></th><th>90% interval</th><th>Genuine percentile</th></tr>"]
    for p in ("blend", "tokey", "claypool", "claypool_first"):
        s = rep["scores"].get(p)
        if not s:
            continue
        w = int(160 * max(0, min(1, s["score"])))
        out.append(f"<tr><td>{E(PROFILE_LABEL[p])}</td><td><b>{_pct(s['score'])}</b></td>"
                   f"<td><span class='barbg'><span class='bar' style='width:{w}px'></span></span></td>"
                   f"<td>{_pct(s['interval'][0])} - {_pct(s['interval'][1])}</td>"
                   f"<td>{'' if s.get('percentile') is None else str(s['percentile']) + 'th'}</td></tr>")
    out.append("</table>")
    t = rep["target"]
    out.append(f"<p><b>Target {'met' if t['met'] else 'not met'}</b>: " +
               ", ".join(f"{E(k)} = {'yes' if v else '<b>no</b>'}" for k, v in t.items() if k != "met") + "</p>")
    cg = rep["copy_guard"]
    out.append(f"<p>Copy guard: <b>{E(str(cg.get('status')))}</b> (max containment {cg.get('max_containment')}, "
               f"{len(cg.get('dropped', []))} sentences ignored)</p>")
    if rep.get("sections"):
        out.append("<h2>Sections</h2><table><tr><th>Section</th><th>Words</th><th>Blend</th><th>Student</th><th>Advisor</th></tr>")
        for k, v in rep["sections"].items():
            out.append(f"<tr><td>{E(k)}</td><td>{v['n_words']}</td><td style='color:{_tint(v['blend'])}'><b>{_pct(v['blend'])}</b></td>"
                       f"<td>{_pct(v['tokey'])}</td><td>{_pct(v['claypool'])}</td></tr>")
        out.append("</table>")
    out.append("<h2>What to change</h2><ol>")
    for a in rep["actions"]:
        out.append(f"<li class='act'><b>[{E(a.get('rule', a['kind']))}{' x' + str(a['count']) if a.get('count', 1) > 1 else ''}]</b> "
                   f"{E(a['what'])}" + (f"<br><span class='small'>Fix: {E(a['how'])}</span>" if a.get("how") else "") +
                   f"<br><span class='small'>Where: {E(a['where'])}</span></li>")
    out.append("</ol>")
    # text with highlights
    if rep.get("paragraphs"):
        by_sent = {}
        for f in rep["findings"]:
            if f["para"] >= 0:
                by_sent.setdefault((f["para"], f["sent"]), []).append(f)
        para_score = {}
        for r in rep["chunks"]:
            for pi in r["paras"]:
                para_score.setdefault(pi, []).append(r["blend"])
        out.append("<h2>Text</h2><p class='small'>Left bar: score of the passage (red low, green high). "
                   "Highlights: rule findings (hover for the message).</p>")
        last_h = None
        for p in rep["paragraphs"]:
            if p["heading"] != last_h:
                out.append(f"<div class='h'>{E(p['heading'])} <span class='small'>[{E(p['sec_type'])}]</span></div>")
                last_h = p["heading"]
            sc = para_score.get(p["i"])
            col = _tint(sum(sc) / len(sc)) if sc else "#ddd"
            src = p.get("src")
            src_s = f"<span class='src'>{E(str(src[0]))}:{src[1]}</span> " if src and isinstance(src, (list, tuple)) else ""
            parts = []
            para_level = by_sent.get((p["i"], -1), [])
            for si, s in enumerate(p["sents"]):
                fs = by_sent.get((p["i"], si), [])
                if fs:
                    sev = min(fs, key=lambda f: {"error": 0, "warning": 1, "info": 2}.get(f["severity"], 3))["severity"]
                    tip = " | ".join(f"{f['rule_id']}: {f['message']}" + (f" ({f['suggestion']})" if f['suggestion'] else "") for f in fs)
                    parts.append(f"<span class='f-{sev}' title='{E(tip)}'>{E(s)}</span>")
                else:
                    parts.append(E(s))
            note = ""
            if para_level:
                note = "<div class='small'>" + "<br>".join(E(f"{f['rule_id']}: {f['message']}") for f in para_level) + "</div>"
            out.append(f"<div class='para' style='border-left-color:{col}'>{src_s}{' '.join(parts)}{note}</div>")
    out.append("</body></html>")
    return "\n".join(out)
