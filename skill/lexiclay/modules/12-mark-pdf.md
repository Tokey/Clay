# 12 Mark a PDF (ClayMark)

Use this module when the user gives a paper as a PDF and asks where it departs from the two authors, or asks for a marked
copy with suggested rewrites. The work has three steps: a program marks the PDF, you write the suggestions, and a program
writes the final PDF. Only the middle step needs a language model.

Contents: 1 Run the marker; 2 What a mark is; 3 Write the suggestions; 4 Figures and tables; 5 Render; 6 Limits.

## 1. Run the marker

From the `marker` folder of the Clay repository (next to `evaluator`), with the repository's Python environment:

```
python -m claymark mark <paper.pdf> --out <work_dir> [--model dev] [--exclude DOC_ID ...]
```

It takes about half a minute and writes to `<work_dir>`:

| File | Holds |
|---|---|
| `<name>.marked.pdf` | The PDF with the marks and report pages, without rewrites. Usable as is. |
| `marks.md` | The marks as text, by section: identifier, kind, author, page, original text and reason. Read this one. |
| `marks.json` | The same with page coordinates, for the renderer. Do not read it unless a detail is missing. |
| `suggestions.json` | The form to fill in (Section 3) |
| `text/<section>.txt` | The parsed text of each section, for a whole-section rewrite |
| `figures/F<n>.png`, `T<n>.png` | A crop of each figure and table with its caption |
| `report.json` | The full ClayValuator report, if a detail is needed |

Use `--exclude` only for a paper that is itself in the corpus (otherwise the copy guard removes its sentences).
Score a paper under review with the `dev` model. Never tune a text against the `sealed` model.

## 2. What a mark is

| Kind | Identifier | On the page | Means |
|---|---|---|---|
| sentence | `S<n>` | highlight (yellow advisor, blue student, orange both) | Taking the sentence out would raise the passage's score for that author |
| word | `S<n>w` | squiggly underline | The n-gram classifiers count this word against the author in this sentence |
| rule | `R<n>` | red (error) or orange (warning) underline | A rule of `rules/rules.yaml` is broken; `hint` holds the rule's advice |
| paragraph | `P<n>` | line in the left margin | Half or more of the paragraph's sentences are marked |
| section | `X-<type>` | note icon at the section's start | The section scores under 0.90 for an author |
| figure, table | `F<n>`, `T<n>` | dashed box | Measured facts (caption length, smallest label, raster share); always review |

Each mark carries `text` (the original), `reason`, `who` (advisor, student or both), `page`, `sec_type` and `heading`.
A page shown as `?` means the program could not place the mark on a page; it still appears in the report pages.
In `text`, a citation appears as `CITE`.
A sentence mark also carries `effect` (logit; more negative is worse). The marks point at wording and habits. They are
not a judgment of the content, and a marked sentence can be correct and necessary: then reword it, do not drop it.

## 3. Write the suggestions

Read `marks.md` once. It opens with the scores, the register rows outside the authors' range and the word habits
outside their ranges: these hold for every suggestion. Work section by section, in page order. For each section read
the first passage of `exemplars/both_<section>.md` (about 60 lines; passages that score high for both authors). For an
abstract, read the first three blocks of `exemplars/abstract.md`. Open `06-voice.md` Section 2.7 only when a register
row is unclear.

Fill `suggestions.json`:

```json
{"marks": {"S12": {"suggestion": "<replacement text>", "note": "<one clause: what changed>"}},
 "sections": {"introduction": {"suggestion": "<the rewritten section, paragraphs separated by a blank line>", "note": ""}},
 "general": ["<advice for the whole paper, one sentence each>"]}
```

Rules for a suggestion:

1. Replace at the smallest level that removes the mark. A word mark alone: suggest the word. A sentence mark: rewrite the
   sentence. A paragraph mark (`P<n>`): write the whole paragraph under `P<n>` and leave the entries of the sentences
   listed "inside P<n>" empty. A section mark with a score under 0.80 for an author: rewrite the section under
   `sections`, from `text/<section>.txt`.
2. Keep every fact, unit, citation and reference. Keep `CITE` where the original has it. Add no claim. Keep each hedge
   at its strength. Keep every number too, with one exception: when the report says the text holds too many numbers, a
   value may leave the sentence if a table or figure of the paper holds it and the sentence points to that table or figure.
3. Write in the register both authors share (module 06 Section 2.7): their ordinary academic vocabulary, full sentences,
   few numbers in the running text when a table or figure holds them. Do not simplify and do not decorate.
4. Follow the hard rules of `SKILL.md` and `10-avoid-tells.md`. Never copy a run of 7 or more words from an exemplar.
5. For a rule mark, apply the rule's `hint`. If the rule does not fit the case (a quoted title, a proper name, text
   that came out of a table or a figure), say so in `note` and leave `suggestion` empty.
6. Leave `suggestion` empty when you cannot improve the text. An empty entry is omitted from the PDF.

Use `summary.actions` and `summary.register` for the `general` list: at most six sentences, the largest effects first.

To check a rewrite before rendering, put the rewritten section in a `.txt` file and score it:
`python -m clayvaluator score <file> --model dev` (from the `evaluator` folder). A single section is a short text, so a
change under 0.02 means nothing.

## 4. Figures and tables

Open the crop of every plot in `figures/` and compare it with `04-figures-tables.md` (chart choice, axes and units,
labels, error bars, colors, legend, caption). A screenshot, a diagram or a table whose mark says "No measured problem"
may be answered from its caption and `facts` without opening the crop. Use the mark's `facts` for sizes:
`label_min_size` under 6 pt cannot be read in print. Per figure or table, `suggestion` holds what to change, most
important first, followed by the rewritten caption when the caption is weak; `note` holds the reason. Write
"no change" in `note` and leave `suggestion` empty when the figure already follows the module.

## 5. Render

From the `marker` folder again:

```
python -m claymark render <paper.pdf> <work_dir>
```

It writes `<work_dir>/<name>.claymark.pdf`: the original pages with every mark, each mark's note holding its reason and
its suggestion, then report pages that list the scores, the whole-paper advice, the section rewrites, every mark in page
order with its suggestion, and the figures and tables. Give the user this file, and say how many marks were placed and
the three scores.

## 6. Limits

- The marker reads born-digital PDFs. A scanned PDF has no text layer and cannot be marked.
- A sentence the program cannot find on a page (a formula in the middle, text inside a float) is listed in the report
  pages without a highlight. The count is in `summary.not_located`.
- The scores are estimates of similarity to the two authors' writing, measured on about 500-word passages. A short PDF
  (under about 1,500 words) gives wide intervals.
- An unpublished paper stays on the user's machine: do not copy the PDF, the marks or the suggestions anywhere else.
