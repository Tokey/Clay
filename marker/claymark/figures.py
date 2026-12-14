"""Figures and tables of a PDF: caption, region on the page, a PNG crop and a few measured facts.

The region logic follows scripts/extract_figures.py: a figure lies above its caption and a table below
it, bounded by the nearest body text or other caption in the same column.
"""
from __future__ import annotations

import re
from pathlib import Path

import pymupdf

CAP_RE = re.compile(r"^\s*(Figure|Fig\.|FIGURE|Table|TABLE)\s*([0-9]+|[IVXL]+)\s*[:.]", re.S)


def _blocks(page):
    out = []
    for b in page.get_text("dict").get("blocks", []):
        if b.get("type", 0) != 0:
            continue
        spans = [s for ln in b.get("lines", []) for s in ln.get("spans", []) if s.get("text", "").strip()]
        txt = " ".join("".join(s["text"] for s in ln.get("spans", [])) for ln in b.get("lines", []))
        if txt.strip() and spans:
            out.append(dict(bbox=b["bbox"], text=re.sub(r"\s+", " ", txt).strip(), size=max(s["size"] for s in spans),
                            spans=spans))
    return out


def _caption_blocks(blocks):
    """A caption can be split into one block per line: join the lines that follow the first one."""
    caps, used = [], set()
    for i, b in enumerate(blocks):
        if i in used or not CAP_RE.match(b["text"]):
            continue
        x0, y0, x1, y1 = b["bbox"]
        text, spans = b["text"], list(b["spans"])
        for j in range(i + 1, len(blocks)):
            c = blocks[j]
            cx0, cy0, cx1, cy1 = c["bbox"]
            if (abs(c["size"] - b["size"]) < 0.6 and -2 < cy0 - y1 < 0.8 * (y1 - y0) / max(text.count("\n") + 1, 1) + 6
                    and cx0 >= x0 - 30 and not CAP_RE.match(c["text"]) and not re.search(r"[.!?]$", text)):
                text += " " + c["text"]
                spans += c["spans"]
                x0, y0, x1, y1 = min(x0, cx0), y0, max(x1, cx1), cy1
                used.add(j)
            else:
                break
        caps.append(dict(bbox=(x0, y0, x1, y1), text=text, size=b["size"], spans=spans, index=i))
    return caps


def _region(cap, blocks, caps, page, kind):
    W, H = page.rect.width, page.rect.height
    x0, y0, x1, y1 = cap["bbox"]
    full = (x1 - x0) > 0.55 * W or (x0 < 0.3 * W and x1 > 0.7 * W)
    cx0, cx1 = (0.05 * W, 0.95 * W) if full else (0.04 * W, W / 2) if (x0 + x1) / 2 < W / 2 else (W / 2, 0.96 * W)

    def in_col(b):
        bx0, _, bx1, _ = b["bbox"]
        return min(bx1, cx1) - max(bx0, cx0) > 0.3 * (bx1 - bx0)

    def body(b):
        return (len(re.findall(r"[A-Za-z]{2,}", b["text"])) >= 12 and in_col(b) and not CAP_RE.match(b["text"])
                and b["size"] >= cap["size"] - 0.3 and (b["bbox"][2] - b["bbox"][0]) > 0.6 * (cx1 - cx0))

    others = [c for c in caps if c is not cap and in_col(c)]
    if kind == "Table":
        below = [b["bbox"][1] for b in blocks if b["bbox"][1] > y1 + 2 and body(b)] + \
                [c["bbox"][1] for c in others if c["bbox"][1] > y1 + 2]
        top, bottom = y1 + 1, min(below, default=0.94 * H) - 1
    else:
        above = [b["bbox"][3] for b in blocks if b["bbox"][3] < y0 - 2 and body(b)] + \
                [c["bbox"][3] for c in others if c["bbox"][3] < y0 - 2]
        top, bottom = max(above + [0.075 * H]) + 1, y0 - 1
    if bottom - top < 25:
        return None
    return pymupdf.Rect(cx0, top, cx1, bottom)


def find_figures(pdf, out_dir: Path | None = None, dpi: int = 110) -> list[dict]:
    figs, seen = [], set()
    for pno, page in enumerate(pdf):
        blocks = _blocks(page)
        caps = _caption_blocks(blocks)
        images = page.get_image_info()
        for cap in caps:
            m = CAP_RE.match(cap["text"])
            kind = "Table" if m.group(1).lower().startswith("tab") else "Figure"
            key = (kind, m.group(2))
            if key in seen:
                continue
            rect = _region(cap, blocks, caps, page, kind)
            if rect is None:
                continue
            seen.add(key)
            inside = [b for b in blocks if (pymupdf.Rect(b["bbox"]) & rect).get_area() > 0.6 * pymupdf.Rect(b["bbox"]).get_area()
                      and not CAP_RE.match(b["text"])]
            sizes = [s["size"] for b in inside for s in b["spans"]]
            raster = sum((pymupdf.Rect(im["bbox"]) & rect).get_area() for im in images
                         if (pymupdf.Rect(im["bbox"]) & rect).is_valid) / max(rect.get_area(), 1)
            caption = CAP_RE.sub("", cap["text"], count=1).strip()
            f = dict(id=("T" if kind == "Table" else "F") + m.group(2), kind=kind.lower(), number=m.group(2), page=pno,
                     rect=[round(v, 1) for v in rect], caption_rect=[round(v, 1) for v in cap["bbox"]],
                     caption=caption, caption_words=len(caption.split()), caption_size=round(cap["size"], 1),
                     label_min_size=round(min(sizes), 1) if sizes else None, n_labels=len(inside),
                     raster_share=round(min(raster, 1.0), 2))
            if out_dir is not None:
                out_dir.mkdir(parents=True, exist_ok=True)
                png = out_dir / f"{f['id']}.png"
                page.get_pixmap(clip=rect | pymupdf.Rect(cap["bbox"]), dpi=dpi).save(png)
                f["crop"] = str(png)
            figs.append(f)
    return figs
