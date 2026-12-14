# ClayMark

ClayMark marks the places in a paper's PDF where the text departs from the two authors, and attaches a suggested rewrite to each mark. It is the third module of Clay: LexiClay writes the paper, ClayValuator scores it, and ClayMark shows the writer where to look on the page.

## What it marks

| Kind | When a mark is placed | Source |
|---|---|---|
| sentence | Taking the sentence out raises its passage's score for an author by more than 0.40 logit, and the passage scores under 0.95 for that author. At most 30% of the sentences are marked, the strongest first; a mark under -0.80 logit is shown as strong. | occlusion with the full model (`clayvaluator.attribute`) |
| word | Up to three words of a marked sentence that the n-gram classifiers count against the author. | the same run |
| rule | A rule of the skill is broken (errors and warnings of `skill/lexiclay/rules/rules.yaml`). | `clayvaluator.rules` |
| paragraph | Half or more of a paragraph's sentences (at least two) are marked: rewrite the paragraph as a whole. | the sentence marks |
| section | The section scores under 0.90 for an author. | the score report |
| figure, table | Measured facts: the smallest text against the caption size, the caption's length and final period, and the share of the figure that is a raster image. | `claymark.figures` |

Text that lies inside a figure or table region, and table rows read out as sentences (more than 40% of the tokens hold digits), get no mark. A table region reaches down to the table's last horizontal rule, so a booktabs table set in the body font is not taken for prose.

## Use

```
cd marker
python -m claymark mark paper.pdf --out marks/ [--model dev] [--exclude DOC_ID ...]
python -m claymark render paper.pdf marks/
```

`mark` scores the PDF and writes, in the output folder:

- `marks.json`: every mark with its page, rectangles and reason;
- `marks.md`: the marks as text, without coordinates, for whoever writes the suggestions;
- `figures/*.png`: a crop of each figure and table;
- `suggestions.json`: an empty template with one entry per mark;
- `<name>.marked.pdf`: the PDF with the marks and a report, without rewrites.

Then a person, or an agent that follows `skill/lexiclay/modules/12-mark-pdf.md`, fills `suggestions.json`. `render` reads the marks and the suggestions and writes `<name>.claymark.pdf`, with each suggestion as a note on its mark and report pages that list all of them.

`--exclude` takes a corpus document out of the score's reference set, which is needed when the paper being marked is itself in the corpus.

## suggestions.json

```json
{
  "marks":    {"S1": {"suggestion": "the rewritten sentence", "note": "what changed and why"}},
  "sections": {"discussion": {"suggestion": "", "note": "what to change in the section"}},
  "general":  [{"rule": "VOICE-REG-001", "severity": "warning", "message": "...", "suggestion": "..."}]
}
```

A rewrite keeps every fact, number and citation of the marked text. Figure and table marks take a note only when module 04 or the mark finds a problem.

## Privacy

An unpublished paper stays on the machine. Run ClayMark locally and keep its output out of any repository (module 12 of the skill).

## Tests

```
python tests/test_selection.py   # the selection rules: table rows, floats, sentence choice and cap, paragraphs, figure checks
python tests/test_claymark.py    # a PDF built in memory: locating sentences, figure and ruled-table regions, annotation
```

Neither test needs a model or a real paper.

## Limits

- ClayMark reads the PDF's text layer; it does not read scanned pages.
- A sentence mark says that the sentence pulls its 500-word passage away from an author. It does not say that the sentence is wrong.
- The figure checks are measurements. A person still checks each figure against module 04 of the skill.
- A table without rules, set in the body font, can still end early at its first row that looks like prose.
