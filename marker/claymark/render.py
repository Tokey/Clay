"""Write the marked PDF: annotations on the original pages, then report pages with the suggestions."""
from __future__ import annotations

import html
import io
from pathlib import Path

COL = dict(advisor=(1.0, 0.84, 0.25), student=(0.50, 0.76, 1.0), both=(1.0, 0.60, 0.33), error=(0.85, 0.10, 0.10),
           warning=(0.95, 0.50, 0.10), word=(0.72, 0.15, 0.72), section=(0.25, 0.30, 0.85), figure=(0.05, 0.55, 0.45))
HEX = {k: "#%02x%02x%02x" % tuple(int(v * 255) for v in c) for k, c in COL.items()}
REG = dict(word_len_mean="word length (letters)", flesch="reading ease (Flesch)", nominalization_rate="nominalizations per 1,000 words",
           pos_num="numbers per 100 words", passive_share="passive share of sentences", sent_len_mean="sentence length (words)",
           we_rate="'we' per 1,000 words", tag_vbd_share="past-tense share of verbs", para_len_mean="paragraph length (words)")
KIND = dict(sentence="Sentence", word="Word", rule="Rule", paragraph="Paragraph", section="Section", figure="Figure", table="Table")


def _note(m, s):
    t = f"[{m['id']}] {m['reason']}"
    if m.get("hint"):
        t += f"\nRule advice: {m['hint']}"
    if s and s.get("suggestion"):
        t += f"\n\nSuggested: {s['suggestion']}"
        if s.get("note"):
            t += f"\nWhy: {s['note']}"
    return t


def _color(m):
    if m["kind"] in ("sentence", "paragraph"):
        return COL[m.get("who", "both")] if m.get("who") in COL else COL["both"]
    if m["kind"] == "rule":
        return COL.get(m.get("severity", "warning"), COL["warning"])
    return COL["word"] if m["kind"] == "word" else COL["section"] if m["kind"] == "section" else COL["figure"]


def annotate(doc, data, suggestions=None):
    import pymupdf
    sug = (suggestions or {}).get("marks", {})
    secs = (suggestions or {}).get("sections", {})
    used = {}
    for m in data["marks"]:
        s = secs.get(m.get("sec_type")) if m["kind"] == "section" else sug.get(m["id"])
        text, color, labelled = _note(m, s), _color(m), False
        for p, rects in sorted(m.get("rects", {}).items(), key=lambda kv: int(kv[0])):
            page = doc[int(p)]
            rs = [pymupdf.Rect(r) for r in rects if r[2] - r[0] > 0.5 and r[3] - r[1] > 0.5]
            if not rs:
                continue
            kind = m["kind"]
            if kind == "sentence":
                a = page.add_highlight_annot([r.quad for r in rs])
            elif kind == "word":
                a = page.add_squiggly_annot([r.quad for r in rs])
            elif kind == "rule":
                a = page.add_underline_annot([r.quad for r in rs])
            elif kind == "paragraph":
                x = max(rs[0].x0 - 7, 3)
                a = page.add_line_annot(pymupdf.Point(x, rs[0].y0), pymupdf.Point(x, rs[0].y1))
                a.set_border(width=2.2)
            elif kind == "section":
                a = page.add_text_annot(pymupdf.Point(max(rs[0].x0 - 16, 2), rs[0].y0 - 3), text, icon="Comment")
            else:
                a = page.add_rect_annot(rs[0])
                a.set_border(width=1.2, dashes=[3, 2])
            a.set_colors(stroke=color)
            a.set_info(title=f"ClayMark {m['id']}", content=text)
            a.update()
            if not labelled and kind != "word":  # the id in the right margin ties the mark to the report pages
                y = rs[0].y0
                taken = used.setdefault(int(p), [])
                while any(abs(y - t) < 6.5 for t in taken):
                    y += 6.5
                taken.append(y)
                w = page.rect.width
                lab = page.add_freetext_annot(pymupdf.Rect(w - 44, y, w - 4, y + 8), m["id"], fontsize=6,
                                              text_color=tuple(v * 0.7 for v in color), fill_color=None)
                lab.set_info(title=f"ClayMark {m['id']}")  # content would replace the visible label
                lab.update()
                labelled = True


def _e(s):
    return html.escape(str(s or ""))


def _chip(key, label):
    return f'<span style="background-color:{HEX[key]}">&nbsp;{_e(label)}&nbsp;</span>'


def report_html(data, suggestions=None) -> str:
    S, marks = data["summary"], data["marks"]
    sug = (suggestions or {}).get("marks", {})
    secs = (suggestions or {}).get("sections", {})
    sc, tg = S["scores"], S["targets"]
    ok = lambda v, t: "meets" if v >= t else "under"  # noqa: E731
    H = ["<h1>ClayMark report</h1>",
         f"<p>{_e(Path(S['source']).name)} | {S['n_pages']} pages, {S['n_words']} words scored | ClayValuator model: {_e(S['model'])} | "
         f"copy guard: {_e(S['copy_guard'])}</p>",
         "<h2>Scores</h2>",
         f"<p>Student voice: <b>{sc['tokey']:.3f}</b> ({ok(sc['tokey'], tg['student'])} the target of {tg['student']:.2f})<br/>"
         f"Advisor voice: <b>{sc['claypool']:.3f}</b> ({ok(sc['claypool'], tg['advisor'])} the target of {tg['advisor']:.2f})<br/>"
         f"Blend (0.6 student + 0.4 advisor): <b>{sc['blend']:.3f}</b> ({ok(sc['blend'], tg['blend'])} the target of {tg['blend']:.2f})</p>"]
    if S.get("sections"):
        H.append("<p>" + "<br/>".join(f"{_e(k.replace('_', ' '))}: student {v['student']:.2f}, advisor {v['advisor']:.2f}"
                                       for k, v in S["sections"].items()) + "</p>")
    c = S["counts"]
    H += ["<h2>How to read the marks</h2>",
          f"<p>{_chip('advisor', 'highlight')} a sentence that reads unlike the advisor. {_chip('student', 'highlight')} unlike the student. "
          f"{_chip('both', 'highlight')} unlike both.<br/>"
          f"<span style=\"color:{HEX['word']}\">Squiggly underline</span>: a word the classifiers count against the author. "
          f"<span style=\"color:{HEX['error']}\">Red</span> or <span style=\"color:{HEX['warning']}\">orange underline</span>: a broken rule "
          f"(error or warning). A line in the left margin: rewrite the whole paragraph. "
          f"<span style=\"color:{HEX['section']}\">Note icon</span>: a section under its target. "
          f"<span style=\"color:{HEX['figure']}\">Dashed box</span>: a figure or table.<br/>"
          "Every mark has an identifier in the right margin (S = sentence, R = rule, P = paragraph, X = section, F = figure, "
          "T = table) that matches an entry below. Each mark also opens as a note in a PDF reader.</p>",
          f"<p>Marks: {c.get('sentence', 0)} sentences (of {S['n_sentences']}), {c.get('word', 0)} words, {c.get('rule', 0)} rule findings, "
          f"{c.get('paragraph', 0)} paragraphs, {c.get('section', 0)} sections, {c.get('figure', 0)} figures, {c.get('table', 0)} tables."
          + (f" {S['not_located']} findings could not be placed on a page and appear only in this list." if S.get("not_located") else "")
          + "</p>"]
    flags = [(REG.get(k, k), v) for k, v in S.get("register", {}).items() if v.get("flag")]
    if flags or S.get("general") or S.get("habits"):
        H.append("<h2>Whole paper</h2>")
        if flags:
            H.append("<p><b>Register outside the authors' range</b> (S student, A advisor; - below, + above):<br/>"
                     + "<br/>".join(f"{_e(k)}: {v['value']:.2f} ({_e(v['flag'])})" for k, v in flags) + "</p>")
        if S.get("habits"):
            H.append("<p><b>Word habits outside the authors' ranges</b> (uses per 1,000 words; 10th to 90th percentile of each author):<br/>"
                     + "<br/>".join(f"{_e(h['what'])}: {h['rate']:.1f} here ({h['count']} uses); student {h['student'][0]:.1f}-{h['student'][2]:.1f}, "
                                    f"advisor {h['advisor'][0]:.1f}-{h['advisor'][2]:.1f}; {_e(h['flag'])}. <i>{_e(h['advice'])}</i>"
                                    for h in S["habits"]) + "</p>")
        for g in S.get("general", [])[:20]:
            H.append(f"<p><b>{_e(g['rule'])}</b> ({_e(g['severity'])}): {_e(g['message'])} <i>{_e(g['suggestion'])}</i></p>")
        for g in (suggestions or {}).get("general", []):
            H.append(f"<p><b>Suggested:</b> {_e(g)}</p>")
    if S.get("actions"):
        H.append("<h2>What to change first</h2>")
        for i, a in enumerate(S["actions"], 1):
            H.append(f"<p>{i}. {_e(a['what'])} <i>{_e(a['where'])}</i> {_e(a['how'])}</p>")
    sm = [m for m in marks if m["kind"] == "section"]
    if sm:
        H.append("<h2>Sections</h2>")
        for m in sm:
            s = secs.get(m["sec_type"], {})
            H.append(f"<p><b>{_e(m['id'])}</b> (page {m['page'] + 1 if m.get('page') is not None else '?'}): {_e(m['reason'])}</p>")
            if s.get("suggestion"):
                H.append("<p><b>Suggested text:</b></p>" + "".join(f"<p class=\"sug\">{_e(par)}</p>" for par in s["suggestion"].split("\n\n")))
            if s.get("note"):
                H.append(f"<p><i>{_e(s['note'])}</i></p>")
    body = [m for m in marks if m["kind"] in ("sentence", "rule", "paragraph")]
    if body:
        H.append("<h2>Marks in page order</h2>")
        order = {"paragraph": 0, "sentence": 1, "rule": 2}
        top = lambda m: min((r[1] for r in m["rects"].get(str(m["page"]), [[0, 0]])), default=0)  # noqa: E731
        for m in sorted(body, key=lambda m: (m["page"] if m.get("page") is not None else 9999, top(m), order[m["kind"]])):
            s = sug.get(m["id"], {})
            who = f", {_e(m['who'])}" if m.get("who") and m["kind"] != "rule" else ""
            H.append(f"<p><b>{_e(m['id'])}</b> | {KIND[m['kind']]}{who} | page {m['page'] + 1 if m.get('page') is not None else 'not placed'}"
                     f"{' | ' + _e(m.get('heading', '')) if m.get('heading') else ''}<br/>"
                     f"<i>{_e(m['text'][:900])}{'...' if len(m['text']) > 900 else ''}</i><br/>{_e(m['reason'])}"
                     + (f"<br/>Rule advice: {_e(m['hint'])}" if m.get("hint") else "")
                     + (f"<br/><b>Suggested:</b> <span class=\"sug\">{_e(s['suggestion'])}</span>" if s.get("suggestion") else "")
                     + (f"<br/><i>{_e(s['note'])}</i>" if s.get("note") else "") + "</p>")
    fm = [m for m in marks if m["kind"] in ("figure", "table")]
    if fm:
        H.append("<h2>Figures and tables</h2>")
        for m in fm:
            s = sug.get(m["id"], {})
            H.append(f"<p><b>{_e(m['id'])}</b> | page {m['page'] + 1}<br/><i>{_e(m['text'][:500])}</i><br/>{_e(m['reason'])}"
                     + (f"<br/><b>Suggested:</b> <span class=\"sug\">{_e(s['suggestion'])}</span>" if s.get("suggestion") else "")
                     + (f"<br/><i>{_e(s['note'])}</i>" if s.get("note") else "") + "</p>")
    return "\n".join(H)


CSS = ("body{font-family:sans-serif;font-size:9pt;line-height:1.3} h1{font-size:16pt;margin-bottom:4pt} "
       "h2{font-size:12pt;margin-top:12pt;margin-bottom:3pt;color:#1f3a5f} p{margin-top:0;margin-bottom:6pt} "
       ".sug{color:#0b5d3b}")


def build_pdf(src, data, suggestions, out_pdf):
    import pymupdf
    doc = pymupdf.open(str(src))
    annotate(doc, data, suggestions)
    story = pymupdf.Story(html=report_html(data, suggestions), user_css=CSS)
    box = pymupdf.Rect(doc[0].rect)
    where = box + (54, 54, -54, -54)
    buf = io.BytesIO()
    writer = pymupdf.DocumentWriter(buf)
    more = 1
    while more:
        dev = writer.begin_page(box)
        more, _ = story.place(where)
        story.draw(dev)
        writer.end_page()
    writer.close()
    doc.insert_pdf(pymupdf.open("pdf", buf.getvalue()))
    doc.save(str(out_pdf), garbage=3, deflate=True)
    doc.close()
    return out_pdf
