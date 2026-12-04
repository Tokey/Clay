"""Download topic-matched papers by OTHER authors from arXiv, to act as impostors / controls.

Usage: python -I download_impostors.py <out_dir> [max_total]

Queries the arXiv API with generic topic queries close to Claypool's and the user's
research (games, latency, frame rate, QoE, streaming, congestion control, HCI user
studies), keeps at most one paper per first author, skips anything with Claypool or
Tokey as an author, and saves <id>.pdf + <id>.json (title, authors, year, categories).
Respects arXiv's rate limit (one API call every 3 s; PDFs at most one every 2 s).
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

UA = "Mozilla/5.0 (compatible; stylometry-research-corpus)"
NS = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
QUERIES = [
    ('abs:"cloud gaming"', 25),
    ('abs:"first-person shooter" OR abs:"first person shooter"', 25),
    ('abs:"frame rate" AND abs:game', 25),
    ('abs:latency AND abs:game AND abs:player', 25),
    ('abs:"quality of experience" AND abs:"user study"', 20),
    ('abs:esports', 15),
    ('abs:"just noticeable difference" AND (abs:latency OR abs:display OR abs:"frame rate")', 15),
    ('abs:"congestion control" AND abs:TCP', 20),
    ('abs:"video streaming" AND abs:QoE', 20),
    ('abs:"virtual reality" AND abs:latency AND abs:"user study"', 15),
    ('cat:cs.HC AND abs:game AND abs:"user study"', 25),
    ('abs:"input latency" OR abs:"input lag" OR abs:"end-to-end latency"', 15),
    ('abs:"measurement study" AND (abs:wireless OR abs:WiFi OR abs:cellular)', 15),
    ('abs:"active queue management"', 10),
    ('abs:"player performance"', 15),
    ('abs:stutter OR abs:"frame time" OR abs:"frame pacing"', 15),
    ('abs:"pointing" AND abs:latency AND (abs:mouse OR abs:"Fitts")', 10),
    ('abs:"game streaming" OR abs:"online games" AND abs:network', 15),
    ('abs:"psychophysics" AND (abs:display OR abs:motion OR abs:temporal)', 10),
    ('abs:"display" AND abs:"refresh rate"', 10),
]


def get(url, binary=False, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=90) as r:
                data = r.read()
            return data if binary else data.decode("utf-8", "replace")
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(5 * (i + 1))
    raise last


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    max_total = int(sys.argv[2]) if len(sys.argv) > 2 else 260
    have = {p.stem for p in out.glob("*.pdf")}
    first_authors = set()
    for j in out.glob("*.json"):
        try:
            first_authors.add(json.loads(j.read_text(encoding="utf-8"))["authors"][0].lower())
        except Exception:  # noqa: BLE001
            pass
    total = len(have)
    for q, n in QUERIES:
        if total >= max_total:
            break
        url = ("https://export.arxiv.org/api/query?" +
               urllib.parse.urlencode({"search_query": q, "start": 0, "max_results": n * 2,
                                       "sortBy": "relevance"}))
        try:
            feed = ET.fromstring(get(url))
        except Exception as e:  # noqa: BLE001
            print("query failed", q, e, flush=True)
            time.sleep(3)
            continue
        time.sleep(3)
        got = 0
        for entry in feed.findall("a:entry", NS):
            if got >= n or total >= max_total:
                break
            aid = entry.find("a:id", NS).text.rsplit("/", 1)[-1]
            aid_clean = re.sub(r"v\d+$", "", aid).replace("/", "_")
            authors = [a.find("a:name", NS).text.strip() for a in entry.findall("a:author", NS)]
            if not authors or any(re.search(r"claypool|tokey", a, re.I) for a in authors):
                continue
            if authors[0].lower() in first_authors or aid_clean in have:
                continue
            title = re.sub(r"\s+", " ", entry.find("a:title", NS).text).strip()
            year = entry.find("a:published", NS).text[:4]
            cats = [c.get("term") for c in entry.findall("a:category", NS)]
            pdf_url = f"https://export.arxiv.org/pdf/{re.sub(r'v\d+$', '', aid)}"
            try:
                data = get(pdf_url, binary=True)
            except Exception as e:  # noqa: BLE001
                print("pdf failed", aid, e, flush=True)
                time.sleep(2)
                continue
            time.sleep(2)
            if not data.startswith(b"%PDF"):
                continue
            (out / f"{aid_clean}.pdf").write_bytes(data)
            (out / f"{aid_clean}.json").write_text(json.dumps(dict(
                arxiv_id=aid, title=title, authors=authors, year=year, categories=cats, query=q,
                venue="arXiv " + (cats[0] if cats else "")), indent=1), encoding="utf-8")
            first_authors.add(authors[0].lower())
            have.add(aid_clean)
            got += 1
            total += 1
            print(f"[{total}] {year} {aid_clean} {title[:80]}", flush=True)
    print("DONE", total, flush=True)


if __name__ == "__main__":
    main()
