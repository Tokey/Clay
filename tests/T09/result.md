# T09: LaTeX template and anonymity (inline test, no agent)

Run on 2026-12-13 against `skill/lexiclay/templates/chiplay/`.

| Check | Result |
|---|---|
| Template builds with Tectonic (`build_pdf.py main.tex`) | pass: 1-page anonymous review PDF in 12 s (packages cached) |
| Planted author "Zelda Quixworth" and institution "Plantedname University" in `\author`/`\institution` | pass: neither appears in the PDF text; acmart prints "Anonymous" |
| `check_paper.py --authors "Zelda Quixworth"` with the name in the source | pass: error in `main.tex` (author block) and in the section text |
| First-person self-citation ("As we showed in our prior work \cite{...}") | pass: anonymity warning, "cite own work in the third person" |

Note: check_paper reports the name in the `\author` block as an error even though acmart's anonymous mode hides it in the PDF.
This is kept on purpose: the Overleaf source zip can reach reviewers or co-authors, so the review copy's source should not hold names.
