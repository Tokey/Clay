"""Unit tests for the rules that decide what ClayMark marks. No model, no PDF.

Run from the `marker` folder:  python tests/test_selection.py
They check the table-row filter, the float filter, the choice of sentences (effect threshold,
score gate, short sentences, the cap on the share of marked sentences, strongest first),
the paragraph rule, the figure checks and the text file written for the suggestions.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from claymark.mark import DEFAULTS, figure_notes, in_float, marks_markdown, pick_sentences, rewrite_paragraph, tabular  # noqa: E402


def sent(text, d_cp, d_tok, n=None):
    return dict(text=text, n=n if n is not None else len(text.split()), d={"claypool": d_cp, "tokey": d_tok})


def chunk(sents, p_cp=0.80, p_tok=0.80):
    return dict(sents=sents, prob={"claypool": p_cp, "tokey": p_tok})


def test_tabular():
    assert tabular("Latency 0-200 ms, 5 values Rate 30-240 f/s, 4 values Rounds 1-10, 10 values")
    assert not tabular("Players hit fewer targets when the latency rises above 100 ms.")
    assert not tabular("1 2 3 4 5")  # too short to be a table row


def test_in_float():
    floats = [(2, (50, 100, 300, 400))]
    assert in_float({2: [(60, 150, 200, 160)]}, floats)
    assert not in_float({3: [(60, 150, 200, 160)]}, floats)  # same place, other page
    assert not in_float({2: [(60, 450, 200, 460)]}, floats)  # below the float
    assert not in_float({}, floats)


def test_pick_sentences():
    cfg = dict(DEFAULTS)
    a = sent("This sentence pulls the passage away from the advisor.", -0.90, 0.10)
    b = sent("This sentence pulls the passage away from both authors.", -0.50, -0.60)
    c = sent("This one is slightly off but not past the threshold.", -0.20, -0.30)
    short = sent("Too short.", -2.0, -2.0)
    gated = sent("This sentence is in a passage that already scores high.", -1.5, -1.5)
    chunks = [chunk([a, b, c, short]), chunk([gated], p_cp=0.97, p_tok=0.98)]
    cand, keep, n_sent = pick_sentences(chunks, cfg)
    assert n_sent == 4  # the short sentence does not count
    picked = {id(x[2]): x[3] for x in cand}
    assert set(picked) == {id(a), id(b)}  # c is under the threshold, short is too short, gated is in a high passage
    assert picked[id(a)] == ["claypool"] and picked[id(b)] == ["claypool", "tokey"]
    assert keep == {id(a)}  # max_share 0.30 of 4 sentences keeps 1: the strongest (-0.90)
    cand, keep, _ = pick_sentences(chunks, {**cfg, "max_share": 1.0})
    assert keep == {id(a), id(b)}


def test_pick_keeps_at_least_one():
    cfg = dict(DEFAULTS)
    a = sent("A single long sentence that reads unlike the student in a short text.", 0.0, -1.2)
    _, keep, n_sent = pick_sentences([chunk([a])], cfg)
    assert n_sent == 1 and keep == {id(a)}


def test_rewrite_paragraph():
    assert not rewrite_paragraph(1, 1)  # one-sentence paragraphs keep their sentence mark
    assert rewrite_paragraph(2, 2)
    assert not rewrite_paragraph(2, 1)
    assert rewrite_paragraph(5, 3)
    assert not rewrite_paragraph(5, 2)
    assert rewrite_paragraph(4, 2)


def test_figure_notes():
    cfg = dict(DEFAULTS)
    good = dict(kind="figure", label_min_size=7.0, caption_size=8.0, caption_words=20,
                caption="Score versus frame rate. Mean score with 95% confidence intervals.", raster_share=0.0)
    assert figure_notes(good, cfg) == []
    bad = dict(good, label_min_size=4.5, caption_words=3, caption="Score versus frame rate", raster_share=0.9)
    notes = figure_notes(bad, cfg)
    assert len(notes) == 4
    assert any("enlarge the labels" in n for n in notes) and any("raster" in n for n in notes)
    table = dict(bad, kind="table")  # label size and raster checks are for figures only
    assert len(figure_notes(table, cfg)) == 2


def test_marks_markdown():
    data = dict(summary=dict(scores={"tokey": 0.91, "claypool": 0.88, "blend": 0.90}, targets={"student": 0.9, "advisor": 0.9, "blend": 0.95},
                             register={}, habits=[], actions=[], general=[], counts={}, not_located=0, n_sentences=10),
                marks=[dict(id="S1", kind="sentence", who="advisor", text="We used a new method.", sec_type="methodology",
                            page=3, reason="Reads unlike the advisor.", rects={})])
    md = marks_markdown(data)
    assert "S1" in md and "We used a new method." in md and "Reads unlike the advisor." in md


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t()
        print("ok", t.__name__)
    print(f"{len(tests)} tests passed")
