"""Find a sentence of the parsed paper on the pages of its PDF.

The PDF words are joined into one string of lower-case letters and digits (no spaces, hyphens or
punctuation), so a word split at a line end ("method-" + "ology") and the same word in the parsed
sentence ("methodology") give the same characters. A sentence is searched in that string and the match
is mapped back to word boxes, one rectangle per text line.
"""
from __future__ import annotations

import re
import unicodedata
from collections import defaultdict

LIG = {"ﬀ": "ff", "ﬁ": "fi", "ﬂ": "fl", "ﬃ": "ffi", "ﬄ": "ffl", "­": ""}
CITE_SPLIT = re.compile(r"\bCITE\b|\[\d+(?:\s*[,–-]\s*\d+)*\]")


def norm(s: str) -> str:
    for k, v in LIG.items():
        s = s.replace(k, v)
    return re.sub(r"[^0-9a-z]", "", unicodedata.normalize("NFKC", s).lower())


class WordStream:
    def __init__(self, pdf):
        self.words, self.start, self.owner, parts = [], [], [], []
        n = 0
        for pno, page in enumerate(pdf):
            height = page.rect.height
            blocks = defaultdict(list)
            for w in page.get_text("words"):
                blocks[w[5]].append(w)
            for bno in sorted(blocks):
                bw = blocks[bno]
                text = " ".join(w[4] for w in bw)
                y0, y1 = min(w[1] for w in bw), max(w[3] for w in bw)
                # the parser drops the same blocks: line numbers, running heads and page numbers
                if re.fullmatch(r"\s*\d{1,3}\s*", text) or ((y1 < height * 0.075 or y0 > height * 0.93) and len(text) < 200):
                    continue
                for w in bw:
                    k = norm(w[4])
                    if not k:
                        continue
                    self.owner.extend([len(self.words)] * len(k))
                    self.start.append(n)
                    self.words.append((pno, w[0], w[1], w[2], w[3], (pno, w[5], w[6])))
                    parts.append(k)
                    n += len(k)
        self.text = "".join(parts)
        self.cursor = 0

    def _seg(self, sg, start, limit=None):
        end = len(self.text) if limit is None else min(limit, len(self.text))
        i = self.text.find(sg, start, end)
        if i >= 0:
            return i, i + len(sg)
        if len(sg) >= 60:  # the text between the two ends differs (a formula, a footnote mark): use the ends
            i = self.text.find(sg[:28], start, end)
            if i >= 0:
                j = self.text.find(sg[-28:], i + 28, i + int(len(sg) * 1.6) + 300)
                if j >= 0:
                    return i, j + 28
        return None

    def find(self, text: str, advance: bool = True):
        """Character span of a sentence (citations skipped); None when it cannot be found."""
        segs = [x for x in (norm(p) for p in CITE_SPLIT.split(text)) if len(x) >= 4]
        if not segs:
            return None
        first = self._seg(segs[0], max(self.cursor - 400, 0)) or self._seg(segs[0], 0)
        if first is None:
            return None
        a, b = first
        for sg in segs[1:]:
            nxt = self._seg(sg, b, b + 600 + len(sg))
            if nxt is not None:
                b = nxt[1]
        if advance:
            self.cursor = a
        return a, b

    def word_span(self, a: int, b: int):
        return self.owner[a], self.owner[max(b - 1, a)]

    def find_within(self, token: str, a: int, b: int):
        """Span of one token inside the character span [a, b); returns (span, next search position)."""
        k = norm(token)
        if not k:
            return None, a
        i = self.text.find(k, a, b)
        if i < 0:
            return None, a
        return (i, i + len(k)), i + len(k)

    def rects(self, a: int, b: int) -> dict:
        """{page: [(x0, y0, x1, y1), ...]}: one rectangle per text line for the characters [a, b)."""
        wa, wb = self.word_span(a, b)
        lines = {}
        for i in range(wa, wb + 1):
            p, x0, y0, x1, y1, key = self.words[i]
            r = lines.get(key)
            lines[key] = (p, x0, y0, x1, y1) if r is None else (p, min(r[1], x0), min(r[2], y0), max(r[3], x1), max(r[4], y1))
        out = defaultdict(list)
        for p, x0, y0, x1, y1 in lines.values():
            out[p].append((round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1)))
        return dict(out)
