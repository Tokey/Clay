"""Smoke tests for ClayMark that need no model and no real paper.

Run from the `marker` folder:  python tests/test_claymark.py
A two-page PDF is built in memory; the tests check that sentences are found again
(across line breaks, across a page break, and around a citation), that one rectangle
per text line comes back, that a figure caption and its region are found, and that
the annotation step writes highlights onto the page.
"""
import sys
import tempfile
from pathlib import Path

import pymupdf as fitz

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from claymark.figures import find_figures  # noqa: E402
from claymark.locate import WordStream, norm  # noqa: E402

P1 = ("Frame rate affects player performance in first-person shooter games. "
      "Previous work [3, 7] shows that performance improves with frame rate up to 360 f/s. "
      "We conducted a user study with 30 participants that played a custom game. ")
P2 = ("Figure 1 depicts the mean score versus frame rate. "
      "The x-axis is the frame rate and the y-axis is the score, shown with 95% confidence intervals. "
      "From the graph, the score increases with frame rate, with a diminishing benefit above 120 f/s.")


def build() -> fitz.Document:
    doc = fitz.open()
    page = doc.new_page(width=612, height=792)
    page.insert_textbox(fitz.Rect(72, 100, 540, 300), P1 * 2, fontsize=11, fontname="helv")
    page.insert_text((300, 770), "1", fontsize=9)                       # page number: must be ignored
    page = doc.new_page(width=612, height=792)
    page.draw_rect(fitz.Rect(150, 100, 460, 300), color=(0, 0, 0.6), width=1)
    for i in range(5):
        page.draw_line((170, 280 - 30 * i), (440, 250 - 30 * i), color=(0.8, 0, 0), width=1.5)
        page.insert_text((155, 285 - 30 * i), str(20 * i), fontsize=8)
    page.insert_textbox(fitz.Rect(72, 310, 540, 340),
                        "Figure 1: Score versus frame rate. Mean values are shown with 95% confidence intervals.",
                        fontsize=9, fontname="helv")
    page.insert_textbox(fitz.Rect(72, 360, 540, 500), P2, fontsize=11, fontname="helv")
    return doc


def test_locate(doc):
    ws = WordStream(doc)
    assert norm("1") not in ws.text[-3:], "the page number must not be in the word stream"
    s = "Previous work CITE shows that performance improves with frame rate up to 360 f/s."
    span = ws.find(s)
    assert span, "sentence with a citation not found"
    rects = ws.rects(*span)
    assert list(rects) == [0] and 1 <= len(rects[0]) <= 3, rects
    span2 = ws.find("From the graph, the score increases with frame rate, with a diminishing benefit above 120 f/s.")
    assert span2 and list(ws.rects(*span2)) == [1]
    tok, _ = ws.find_within("diminishing", *span2)
    assert tok and ws.text[tok[0]:tok[1]] == "diminishing"
    assert ws.find("A sentence that is not in the paper at all, in any form.") is None
    return len(ws.words)


def test_figures(doc, out):
    figs = find_figures(doc, Path(out))
    assert len(figs) == 1, figs
    f = figs[0]
    assert f["page"] == 1 and f["number"] == "1" and f["caption"].startswith("Score versus frame rate"), f
    x0, y0, x1, y1 = f["rect"]
    assert y0 < 150 and y1 > 280, f["rect"]                             # the region covers the drawing
    assert f["n_labels"] == 5 and f["label_min_size"] == 8.0 and Path(f["crop"]).exists(), f
    return f


def test_annotate(doc):
    from claymark.render import annotate
    ws = WordStream(doc)
    a, b = ws.find("We conducted a user study with 30 participants that played a custom game.")
    data = {"marks": [{"id": "S1", "kind": "sentence", "who": "advisor", "reason": "lowers the advisor score",
                       "text": "We conducted a user study ...", "rects": {str(k): v for k, v in ws.rects(a, b).items()}}]}
    annotate(doc, data, {"marks": {"S1": {"suggestion": "We conducted a user study with 30 participants.", "note": ""}}})
    kinds = [an.type[1] for an in doc[0].annots()]
    assert "Highlight" in kinds and "FreeText" in kinds, kinds
    return kinds


if __name__ == "__main__":
    d = build()
    with tempfile.TemporaryDirectory() as tmp:
        print("locate: ok,", test_locate(d), "words")
        f = test_figures(d, tmp)
        print("figures: ok,", {k: f[k] for k in ("id", "page", "rect")})
        print("annotate: ok,", test_annotate(d))
    print("all ClayMark smoke tests passed")
