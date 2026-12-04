"""Download every PDF that Mark Claypool hosts for the papers on his publications page.

Usage:  python -I download_claypool.py <Paper.html> <out_dir>

For each entry on the page it records authors, title, venue and year, follows
the links that point at his own server (paper landing directories, technical
reports, direct PDFs), and saves each PDF into its own folder:

    <out_dir>/<Section>/<year>_<slug>/<file>.pdf
    <out_dir>/<Section>/<year>_<slug>/meta.json
    <out_dir>/manifest.csv

Only files hosted on wpi.edu are fetched (what he uploaded); publisher links
(ACM DL, IEEE, DOI) are recorded in meta.json but not downloaded.
"""
import concurrent.futures as cf
import csv
import html
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

UA = "Mozilla/5.0 (compatible; research-corpus-download)"
SECTIONS = ["Journal", "Conference", "Book", "Demo", "Poster", "TR"]


def fetch(url, binary=False, tries=3):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
                ctype = r.headers.get("Content-Type", "")
                final = r.geturl()
            return (data if binary else data.decode("latin-1")), ctype, final
        except urllib.error.HTTPError as e:
            last = e
            if e.code in (403, 404, 410):
                break
        except Exception as e:  # noqa: BLE001
            last = e
        time.sleep(1.5 * (i + 1))
    raise last


def clean(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def norm_url(u):
    u = u.strip()
    u = re.sub(r"^http://(www\.)?cs\.wpi\.edu", "https://web.cs.wpi.edu", u)
    u = re.sub(r"^http://web\.cs\.wpi\.edu", "https://web.cs.wpi.edu", u)
    u = re.sub(r"^https://www\.cs\.wpi\.edu", "https://web.cs.wpi.edu", u)
    u = re.sub(r"^http://ftp\.cs\.wpi\.edu", "https://ftp.cs.wpi.edu", u)
    return u


def is_wpi(u):
    return "wpi.edu" in urllib.parse.urlparse(u).netloc


def slugify(s, n=60):
    s = re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-").lower()
    return s[:n].strip("-") or "untitled"


def parse_entries(page):
    out = []
    starts = [(m.start(), m.group(1)) for m in re.finditer(r'<a name="([^"]+)"></a>', page)]
    starts = [(p, n) for p, n in starts if n in SECTIONS]
    for idx, (pos, name) in enumerate(starts):
        end = starts[idx + 1][0] if idx + 1 < len(starts) else len(page)
        block = page[pos:end]
        items = re.split(r"<li>", block, flags=re.I)[1:]
        for k, it in enumerate(items):
            it = re.split(r"</ul>", it, flags=re.I)[0]
            hrefs = [norm_url(h) for h in re.findall(r'href\s*=\s*"([^"]+)"', it, flags=re.I)]
            hrefs = [h for h in hrefs if not h.startswith("Paper.html")]
            text = clean(it)
            m_title = re.search(r"<a[^>]*>(.*?)</a>", it, flags=re.I | re.S)
            title = clean(m_title.group(1)) if m_title else text[:120]
            authors = clean(it[: m_title.start()]) if m_title else ""
            authors = authors.rstrip(". ")
            venue = ""
            m_v = re.search(r"<i>(.*?)</i>", it, flags=re.I | re.S)
            if m_v:
                venue = clean(m_v.group(1))
            years = re.findall(r"\b(19[89]\d|20[0-3]\d)\b", text.split("Online at")[0])
            year = years[-1] if years else ""
            out.append(dict(section=name, index=k + 1, title=title, authors=authors,
                            venue=venue, year=year, text=text, hrefs=list(dict.fromkeys(hrefs))))
    return out


def handle(entry, out_dir):
    hrefs = entry["hrefs"]
    pdf_urls, landing, external, notes = [], [], [], []
    for h in hrefs:
        if not is_wpi(h):
            external.append(h)
            continue
        last = urllib.parse.urlparse(h).path.rstrip("/").split("/")[-1]
        if h.lower().endswith(".pdf"):
            pdf_urls.append(h)
        elif "/papers/" in h and (h.endswith("/") or h.lower().endswith((".html", ".htm"))):
            landing.append(h)
        elif "/papers/" in h and not re.search(r"\.[A-Za-z0-9]{1,4}$", last):
            landing.append(h + "/")  # directory link written without the trailing slash
        else:
            notes.append("non-pdf wpi link: " + h)
    for lp in dict.fromkeys(landing):
        try:
            page, ctype, final = fetch(lp)
            for rel in re.findall(r'href\s*=\s*"([^"]+)"', page, flags=re.I):
                u = norm_url(urllib.parse.urljoin(final, rel.strip()))
                if u.lower().endswith(".pdf") and is_wpi(u):
                    pdf_urls.append(u)
        except Exception as e:  # noqa: BLE001
            notes.append(f"landing failed {lp}: {e}")
            if lp.endswith("/"):
                pdf_urls.append(lp + "paper.pdf")
    pdf_urls = list(dict.fromkeys(pdf_urls))
    if landing:
        slug = slugify(urllib.parse.urlparse(landing[0]).path.rstrip("/").split("/")[-1])
    elif pdf_urls:
        slug = slugify(Path(urllib.parse.urlparse(pdf_urls[0]).path).stem) + "-" + slugify(entry["title"], 40)
    else:
        slug = slugify(entry["title"], 50)
    folder = out_dir / entry["section"] / f"{entry['year'] or 'nd'}_{slug}"
    files = []
    if pdf_urls:
        folder.mkdir(parents=True, exist_ok=True)
    for u in pdf_urls:
        name = Path(urllib.parse.urlparse(u).path).name or "paper.pdf"
        dest = folder / name
        if dest.exists() and dest.stat().st_size > 1000:
            files.append({"url": u, "file": name, "bytes": dest.stat().st_size, "status": "cached"})
            continue
        try:
            data, ctype, final = fetch(u, binary=True)
            if not data[:5] == b"%PDF-":
                files.append({"url": u, "file": name, "status": f"not a pdf ({ctype})"})
                continue
            dest.write_bytes(data)
            files.append({"url": u, "file": name, "bytes": len(data), "status": "ok"})
        except Exception as e:  # noqa: BLE001
            files.append({"url": u, "file": name, "status": f"error: {e}"})
        time.sleep(0.3)
    entry = dict(entry, folder=str(folder.relative_to(out_dir)) if pdf_urls else "",
                 pdfs=files, landing=landing, external=external, notes=notes)
    if pdf_urls:
        (folder / "meta.json").write_text(json.dumps(entry, indent=2), encoding="utf-8")
    return entry


def main():
    page = Path(sys.argv[1]).read_text(encoding="latin-1")
    out_dir = Path(sys.argv[2])
    out_dir.mkdir(parents=True, exist_ok=True)
    entries = parse_entries(page)
    print(f"parsed {len(entries)} entries", flush=True)
    results = []
    todo = entries
    if "--only-missing" in sys.argv and (out_dir / "manifest.json").exists():
        prev = json.loads((out_dir / "manifest.json").read_text(encoding="utf-8"))
        have = {(r["section"], r["index"]): r for r in prev
                if any(p["status"] in ("ok", "cached") for p in r.get("pdfs", []))}
        results = list(have.values())
        todo = [e for e in entries if (e["section"], e["index"]) not in have]
        print(f"only-missing: re-trying {len(todo)} entries", flush=True)
    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(handle, e, out_dir): e for e in todo}
        for n, f in enumerate(cf.as_completed(futs), 1):
            try:
                r = f.result()
            except Exception as e:  # noqa: BLE001
                r = dict(futs[f], pdfs=[], notes=[f"fatal: {e}"], folder="")
            results.append(r)
            ok = sum(1 for p in r.get("pdfs", []) if p["status"] in ("ok", "cached"))
            print(f"[{n}/{len(todo)}] {r['section']:<10} {r['year']} ok={ok} {r['title'][:70]}", flush=True)
    results.sort(key=lambda r: (SECTIONS.index(r["section"]), r["index"]))
    with open(out_dir / "manifest.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["section", "index", "year", "title", "authors", "venue", "folder",
                    "pdf_files", "pdf_status", "landing", "external_links", "notes"])
        for r in results:
            w.writerow([r["section"], r["index"], r["year"], r["title"], r["authors"], r["venue"],
                        r.get("folder", ""),
                        ";".join(p["file"] for p in r.get("pdfs", [])),
                        ";".join(p["status"] for p in r.get("pdfs", [])),
                        ";".join(r.get("landing", [])), ";".join(r.get("external", [])),
                        " | ".join(r.get("notes", []))])
    (out_dir / "manifest.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    n_pdf = sum(1 for r in results for p in r.get("pdfs", []) if p["status"] in ("ok", "cached"))
    n_none = sum(1 for r in results if not r.get("pdfs"))
    print(f"DONE entries={len(results)} pdfs={n_pdf} entries_without_pdf={n_none}", flush=True)


if __name__ == "__main__":
    main()
