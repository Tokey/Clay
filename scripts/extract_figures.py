"""Crop every figure and table from selected papers and measure how it was drawn.

Usage: python extract_figures.py <project_root>

For each caption ("Figure N" / "Fig. N" / "Table N") it locates the figure region
(the column above a figure caption, below a table caption), renders it to PNG, and
records: caption text, page, width class (column / full), whether the region is a
raster image (screenshot/photo) or vector graphics, the vector colors and line
widths, the fonts and font sizes of text inside the figure (these identify the
plotting tool: DejaVu Sans = matplotlib, Helvetica/Arial = gnuplot/R/Excel,
Calibri = Excel, CMR = pgfplots/LaTeX), and the label words inside the figure.

Writes analysis/figures/<doc_id>/<kind><N>_p<page>.png and analysis/figures/figures.jsonl
"""
import collections
import csv
import json
import re
import sys
from pathlib import Path

import pymupdf

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
CAP_RE = re.compile(r"^\s*(Figure|Fig\.|FIGURE|Table|TABLE)\s*([0-9]+|[IVXL]+)\s*[:.\-—–]", re.S)
GAMES_RE = re.compile(r"game|latency|lag|frame|player|qoe|cloud|stream|esport|delay|aim|mouse|fps|shoot|target|"
                      r"reaction|input|perception|quality of experience", re.I)


def select_docs():
    rows = [r for r in csv.DictReader(open(ROOT / "corpus" / "corpus_index.csv", encoding="utf-8")) if r["usable"] == "True"]
    sel = []
    for r in rows:
        y = int(r["year"]) if r["year"].isdigit() else 0
        if r["group"] == "tokey_first":
            sel.append(r)
        elif r["group"] in ("claypool_first", "claypool_lab") and y >= 2005 and GAMES_RE.search(r["title"]):
            sel.append(r)
    # one copy per work for the user's papers that exist twice (user folder preferred)
    by_work = collections.defaultdict(list)
    for r in sel:
        by_work[r["work_id"]].append(r)
    out = []
    for w, rs in by_work.items():
        user = [r for r in rs if r["source"] == "user_folder"]
        if user:
            out += user
            # keep a substantially different version too (e.g. the TOMM journal extension)
            out += [r for r in rs if r["source"] != "user_folder" and r["section_type"] == "Journal"]
        else:
            out += rs
    return out


def color_hex(c):
    if not c:
        return None
    return "#%02x%02x%02x" % tuple(int(round(max(0, min(1, v)) * 255)) for v in c[:3])


def region_for(caption, blocks, page, kind):
    W, H = page.rect.width, page.rect.height
    x0, y0, x1, y1 = caption["bbox"]
    full = (x1 - x0) > 0.55 * W or (x0 < 0.3 * W and x1 > 0.7 * W)
    mid = W / 2
    if full:
        cx0, cx1 = 0.05 * W, 0.95 * W
    elif (x0 + x1) / 2 < mid:
        cx0, cx1 = 0.04 * W, mid
    else:
        cx0, cx1 = mid, 0.96 * W

    def is_body(b):
        txt = b["text"]
        words = len(re.findall(r"[A-Za-z]{2,}", txt))
        bx0, by0, bx1, by1 = b["bbox"]
        overlap = min(bx1, cx1) - max(bx0, cx0)
        return words >= 18 and overlap > 0.5 * (bx1 - bx0) and not CAP_RE.match(txt) and b["size"] >= caption["size"] - 0.3

    def in_column(b):
        bx0, by0, bx1, by1 = b["bbox"]
        return min(bx1, cx1) - max(bx0, cx0) > 0.3 * (bx1 - bx0)

    other_caps = [b for b in blocks if CAP_RE.match(b["text"]) and b is not caption and in_column(b)]
    if kind == "Table":
        below = [b for b in blocks if b["bbox"][1] > y1 + 2 and is_body(b)]
        below += [b for b in other_caps if b["bbox"][1] > y1 + 2]
        top = y1 + 1
        bottom = min([b["bbox"][1] for b in below], default=0.94 * H) - 1
    else:
        above = [b for b in blocks if b["bbox"][3] < y0 - 2 and is_body(b)]
        above += [b for b in other_caps if b["bbox"][3] < y0 - 2]
        top = max([b["bbox"][3] for b in above] + [0.075 * H]) + 1
        bottom = y0 - 1
    if bottom - top < 25:
        return None, full
    return pymupdf.Rect(cx0, top, cx1, bottom), full


def main():
    out_dir = ROOT / "analysis" / "figures"
    out_dir.mkdir(parents=True, exist_ok=True)
    docs = select_docs()
    print("documents:", len(docs), collections.Counter(d["group"] for d in docs))
    out = open(out_dir / "figures.jsonl", "w", encoding="utf-8")
    n_fig = 0
    for d in docs:
        try:
            src = Path(d["pdf"])   # the index stores paths relative to the project root
            pdf = pymupdf.open(src if src.is_absolute() else ROOT / src)
        except Exception as e:  # noqa: BLE001
            print("open failed", d["doc_id"], e)
            continue
        ddir = out_dir / d["doc_id"]
        ddir.mkdir(exist_ok=True)
        seen = set()
        for pno, page in enumerate(pdf):
            dd = page.get_text("dict")
            blocks = []
            for b in dd.get("blocks", []):
                if b.get("type", 0) != 0:
                    continue
                spans = [s for l in b.get("lines", []) for s in l.get("spans", [])]
                txt = " ".join("".join(s["text"] for s in l.get("spans", [])) for l in b.get("lines", []))
                if not txt.strip():
                    continue
                size = max((s["size"] for s in spans), default=0)
                blocks.append(dict(bbox=b["bbox"], text=re.sub(r"\s+", " ", txt).strip(), size=size, spans=spans))
            try:
                drawings = page.get_drawings()
            except Exception:  # noqa: BLE001
                drawings = []
            images = page.get_image_info()
            for b in blocks:
                m = CAP_RE.match(b["text"])
                if not m:
                    continue
                kind = "Table" if m.group(1).lower().startswith("tab") else "Figure"
                num = m.group(2)
                key = (kind, num)
                if key in seen:
                    continue  # the first match is the caption; later ones are in-text references
                rect, full = region_for(b, blocks, page, kind)
                if rect is None:
                    continue
                seen.add(key)
                # vector drawing stats inside the region
                cols, fills, widths, n_paths, dashed = collections.Counter(), collections.Counter(), [], 0, 0
                for dr in drawings:
                    r = dr.get("rect")
                    if r is None or not rect.intersects(r):
                        continue
                    n_paths += 1
                    c = color_hex(dr.get("color"))
                    f = color_hex(dr.get("fill"))
                    if c:
                        cols[c] += 1
                    if f:
                        fills[f] += 1
                    if dr.get("width"):
                        widths.append(round(dr["width"], 2))
                    if dr.get("dashes") and dr["dashes"] not in ("[] 0", "[] 0.0"):
                        dashed += 1
                raster_area = 0.0
                for im in images:
                    ib = pymupdf.Rect(im["bbox"])
                    inter = ib & rect
                    if inter.is_valid and not inter.is_empty:
                        raster_area += inter.width * inter.height
                raster_share = raster_area / max(rect.width * rect.height, 1)
                fonts, sizes, label_words = collections.Counter(), collections.Counter(), []
                for bb in blocks:
                    if rect.contains(pymupdf.Rect(bb["bbox"])) or (rect & pymupdf.Rect(bb["bbox"])).get_area() > 0.6 * pymupdf.Rect(bb["bbox"]).get_area():
                        if CAP_RE.match(bb["text"]):
                            continue
                        for s in bb["spans"]:
                            fonts[s["font"]] += len(s["text"])
                            sizes[round(s["size"], 1)] += len(s["text"])
                        label_words.append(bb["text"])
                png = ddir / f"{kind.lower()}{num}_p{pno + 1}.png"
                try:
                    pix = page.get_pixmap(clip=rect, dpi=110)
                    pix.save(str(png))
                except Exception as e:  # noqa: BLE001
                    print("render failed", d["doc_id"], kind, num, e)
                    continue
                rec = dict(doc_id=d["doc_id"], group=d["group"], year=d["year"], source=d["source"], kind=kind,
                           num=num, page=pno + 1, full_width=full, caption=b["text"][:600],
                           caption_words=len(b["text"].split()), png=str(png.relative_to(ROOT)),
                           region=[round(v, 1) for v in rect], raster_share=round(raster_share, 3),
                           n_paths=n_paths, stroke_colors=cols.most_common(10), fill_colors=fills.most_common(10),
                           line_widths=collections.Counter(widths).most_common(6), dashed_paths=dashed,
                           fonts=fonts.most_common(4), font_sizes=sizes.most_common(4),
                           labels=" | ".join(label_words)[:600])
                out.write(json.dumps(rec) + "\n")
                n_fig += 1
    out.close()
    print("figures/tables extracted:", n_fig)


if __name__ == "__main__":
    main()
