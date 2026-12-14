"""Score any paper against the student's and the advisor's styles and say where to change what.

    python -m clayvaluator score PAPER [--md out.md] [--html out.html] [--json out.json]
                              [--model dev|sealed|""] [--rules rules.yaml] [--exclude DOC_ID ...]

PAPER: .tex (main file; \\input followed; findings carry file:line), .pdf, .md or .txt.

What it reports (R1 decisions D3, D12, D13):
  * per profile (tokey = the student, claypool = advisor + lab, claypool_first) a calibrated
    P(author | text) = mean chunk probability, a 90% bootstrap interval over chunks, and the
    percentile of that score among the authors' own held-out papers (out-of-fold);
  * the blend 0.6 x tokey + 0.4 x claypool (the student's style weighted slightly higher);
  * section scores; the lowest-scoring chunks with the features that pull them down;
  * rule findings (rules.yaml), statistical advice per document and per section, lexical advice;
  * the copy guard: sentences copied from the corpus are removed before scoring and reported.
Target (the project goal): blend >= 0.95, each author >= 0.90, blend inside the genuine band
(>= 25th percentile of genuine held-out papers), copy guard "ok", under the sealed model.
"""
from __future__ import annotations

import argparse
import sys
import csv
import json
import math
from pathlib import Path

import numpy as np

from .data import PROFILE_GROUPS, chunk_record
from .diagnose import FEATURE_ADVICE, PARAGRAPH_FEATS, calibrated_advice, stat_advice
from .features import doc_features, make_chunks, parse_document
from .ingest import load_document
from .rules import SEV_ORDER, apply_rules, load_rules

WEIGHTS = (("tokey", 0.6), ("claypool", 0.4))
TARGETS = {"tokey": 0.90, "claypool": 0.90}  # each author's target (the blend target is 0.95)
NAMES = {"tokey": "student", "claypool": "advisor"}
DEFAULT_RULES = ("skill/lexiclay/rules/rules.yaml",)


def _root_default():
    return Path(__file__).resolve().parents[2]


class NothingToScore(ValueError):
    """The text has no sentence left to score: it is empty, or the copy guard removed all of it as copied."""


class Evaluator:
    def __init__(self, root: Path | None = None, model: str = "auto", rules: str | None = None):
        import joblib
        self.root = Path(root) if root else _root_default()
        mdir = self.root / "evaluator" / "models"
        if model == "auto":
            model = "dev" if (mdir / "clayvaluator_dev.joblib").exists() else ""
        self.tag = model
        sfx = f"_{model}" if model else ""
        self.M = joblib.load(mdir / f"clayvaluator{sfx}.joblib")
        self.stats = json.loads((mdir / "profile_stats.json").read_text(encoding="utf-8"))
        cp_ = mdir / "advice_calib.json"
        self.calib = json.loads(cp_.read_text(encoding="utf-8")) if cp_.exists() else None
        lp = mdir / "lexical.json"
        self.lex = json.loads(lp.read_text(encoding="utf-8")) if lp.exists() else None
        hp = mdir / "habits.json"
        self.habits = json.loads(hp.read_text(encoding="utf-8")) if hp.exists() else None
        self.genuine = self._genuine_scores(self.root / "validation" / "results" / f"doc_scores{sfx}.csv")
        cp = mdir / "copyguard.npz"
        if cp.exists():
            from .copyguard import CopyIndex
            self.copy = CopyIndex.load(cp)
        else:
            self.copy = None
        rp = None
        for cand in ([rules] if rules else []) + [str(self.root / r) for r in DEFAULT_RULES]:
            if cand and Path(cand).exists():
                rp = cand
                break
        self.rules_path = rp
        self.rules = load_rules(rp) if rp else []

    @staticmethod
    def _genuine_scores(path: Path) -> dict:
        out = {}
        if not path.exists():
            return out
        rows = list(csv.DictReader(open(path, encoding="utf-8")))
        for p, gs in list(PROFILE_GROUPS.items()) + [("blend", {"tokey_first"})]:
            # one score per family: the mean over its documents (versions of one paper count once)
            fam = {}
            for r in rows:
                if r["group"] in gs and p in r:
                    fam.setdefault(r.get("family") or r["work_id"], []).append(float(r[p]))
            out[p] = sorted(float(np.mean(v)) for v in fam.values())
        return out

    def percentile(self, profile: str, x: float):
        g = self.genuine.get(profile)
        if not g:
            return None
        return round(100.0 * sum(v <= x for v in g) / len(g), 1)

    # ------------------------------------------------------------------ scoring
    def _score_chunks(self, chunks):
        recs = [chunk_record(ch, dict(doc_id="query", group="query", work_id="query", year=2026, source=""), i)
                for i, ch in enumerate(chunks)]
        fz = self.M["featurizer"]
        for key in getattr(fz, "emb_keys", []):
            from .embed import embed_chunks
            E = embed_chunks(chunks, key)
            for r, e in zip(recs, E):
                r[f"emb_{key}"] = e
        mats = fz.transform(recs)
        out = {}
        for p, pm in self.M["profiles"].items():
            comps = pm.components(mats)
            prob = self.M["stackers"][p].predict(comps)
            out[p] = dict(prob=prob, comps={k: np.asarray(v) for k, v in comps.items()}, z=pm.feature_z(mats))
        return recs, out

    @staticmethod
    def _chunks(parsed, size=500, min_size=250):
        ch = make_chunks(parsed, size, min_size)
        if not ch:
            ch = make_chunks(parsed, size, 40)
        return ch

    @staticmethod
    def _boot(prob, n=2000, seed=3):
        if len(prob) == 0:
            return (math.nan, math.nan)
        if len(prob) == 1:
            return (float(prob[0]), float(prob[0]))
        rng = np.random.default_rng(seed)
        means = rng.choice(prob, size=(n, len(prob)), replace=True).mean(axis=1)
        return (float(np.percentile(means, 5)), float(np.percentile(means, 95)))

    def score(self, path: str | Path, exclude: set | None = None, with_text: bool = True) -> dict:
        doc = load_document(path)
        parsed = parse_document(doc)
        return self.score_parsed(parsed, source=str(path), exclude=exclude, with_text=with_text)

    def score_parsed(self, parsed: dict, source: str = "", exclude: set | None = None, with_text: bool = True) -> dict:
        n_words = sum(s["n"] for p in parsed["paragraphs"] for s in p["sents"])
        rep = {"source": source, "model": self.tag or "default", "n_words": n_words,
               "n_paragraphs": len(parsed["paragraphs"]), "rules_file": self.rules_path}
        # copy guard
        if self.copy is not None:
            from .copyguard import guard
            scored, cg = guard(parsed, self.copy, exclude=exclude)
        else:
            scored, cg = parsed, {"status": "not available", "max_containment": None, "dropped": []}
        rep["copy_guard"] = cg
        # document
        chunks = self._chunks(scored)
        if not chunks:
            n_drop = len(cg.get("dropped") or [])
            raise NothingToScore(
                f"nothing to score in {source or 'the text'}: "
                + (f"the copy guard removed all {n_drop} sentences as copied from the corpus (max containment "
                   f"{cg.get('max_containment')}). Score your own text; for a paper that is in the corpus, pass "
                   f"--exclude DOC_ID." if n_drop else "the text has no sentences."))
        recs, res = self._score_chunks(chunks)
        prof = {}
        for p in res:
            prob = res[p]["prob"]
            m = float(np.mean(prob))
            prof[p] = dict(score=m, interval=self._boot(prob), percentile=self.percentile(p, m))
        blend_chunks = sum(w * res[p]["prob"] for p, w in WEIGHTS)
        bm = float(np.mean(blend_chunks))
        prof["blend"] = dict(score=bm, interval=self._boot(blend_chunks), percentile=self.percentile("blend", bm))
        rep["scores"] = prof
        rep["inconclusive"] = n_words < 1500
        rep["target"] = self.target(prof, cg)
        # chunk table
        ch_rows = []
        for i, ch in enumerate(chunks):
            secs = []
            for (pi, si, st, h) in ch["locs"]:
                if not secs or secs[-1] != h:
                    secs.append(h)
            first = ch["sents"][0]["text"][:90] if ch["sents"] else ""
            row = dict(chunk=i, n_words=ch["n_words"], sections=secs, sec_types=ch["sec_types"], first=first,
                       blend=float(blend_chunks[i]), paras=sorted({l[0] for l in ch["locs"]}),
                       **{p: float(res[p]["prob"][i]) for p in res})
            row["components"] = {p: {c: round(float(v[i]), 3) for c, v in res[p]["comps"].items()} for p in ("tokey", "claypool")}
            abs_only = set(ch["sec_types"]) == {"abstract"}
            row["pulls"] = self._chunk_pulls(res, i, abstract=abs_only)
            row["pulls_by_profile"] = {p: self._chunk_pulls(res, i, profile=p, abstract=abs_only) for p in ("tokey", "claypool")}
            ch_rows.append(row)
        rep["chunks"] = ch_rows
        # sections
        rep["sections"] = self._section_scores(scored)
        # rules on the original text (locations refer to what the user wrote)
        findings = apply_rules(parsed, self.rules) if self.rules else []
        rep["findings"] = [f.to_dict() for f in findings]
        # statistical advice: document and sections
        df = doc_features(parsed)
        # a text that is one section (a single file of a paper, an abstract) is compared with that section's
        # bands, not with the whole-paper bands
        by_type = {}
        for p in parsed["paragraphs"]:
            st = p.get("sec_type") or "other"
            by_type[st] = by_type.get(st, 0) + sum(x["n"] for x in p["sents"])
        top_type = max(by_type, key=by_type.get) if by_type else ""
        only = top_type if (top_type not in ("", "other") and n_words < 3000
                            and by_type[top_type] >= 0.8 * max(n_words, 1)) else None
        rep["single_section"] = only
        if self.calib:
            rep["advice_doc"] = calibrated_advice(df, self.calib, sec_type=only, top=18)
        else:
            rep["advice_doc"] = stat_advice(df, self.stats, level="doc", top=18)
        sec_adv = {}
        for st in ("abstract", "introduction", "related_work", "methodology", "results", "discussion", "conclusion"):
            ps = [p for p in parsed["paragraphs"] if p.get("sec_type") == st]
            if sum(s["n"] for p in ps for s in p["sents"]) < 150:
                continue
            sf = doc_features(parsed, {st})
            if self.calib:
                a = calibrated_advice(sf, self.calib, sec_type=st, top=6)
            else:
                a = stat_advice(sf, self.stats, level="doc", sec_type=st, top=6, min_abs_z=2.0)
            if a:
                sec_adv[st] = a
        rep["advice_sections"] = sec_adv
        # advice for a lagging author: the document, and each section where that author is under target
        prof_adv = []
        if self.calib:
            from .diagnose import profile_advice
            for p, t in TARGETS.items():
                if prof[p]["score"] >= t:
                    continue
                prof_adv += profile_advice(df, self.calib, p, sec_type=only, top=6)
                for st, d in ({} if only else rep["sections"]).items():
                    if d.get(p, 1.0) < t:
                        sf = doc_features(parsed, {st})
                        prof_adv += profile_advice(sf, self.calib, p, sec_type=st, top=3)
        rep["advice_profile"] = sorted(prof_adv, key=lambda a: -abs(a["z"]))
        rep["register"] = self._register(parsed, df, only)
        rep["doc_features"] = {k: (round(v, 4) if isinstance(v, float) else v) for k, v in df.items()}
        # lexical advice
        if self.lex:
            from .lexical import advise
            words = " ".join(r["words"] for r in recs)
            rep["lexical"] = advise(words, self.lex)
        if self.habits:
            from .habits import table as habit_table
            rep["habits"] = habit_table(scored, self.habits)
        rep["actions"] = self.actions(rep)
        if with_text:
            rep["paragraphs"] = [dict(i=i, heading=p.get("heading", ""), sec_type=p.get("sec_type", ""),
                                      src=p.get("src"), sents=[s["text"] for s in p["sents"]])
                                 for i, p in enumerate(parsed["paragraphs"])]
        return rep

    def _chunk_pulls(self, res, i, top=5, profile=None, abstract=False):
        """Features that pull a chunk away from the authors. profile=None: the blend-weighted z (0.6 / 0.4).
        profile='claypool' (or 'tokey'): that profile's z alone, skipping features where the other profile's
        z points the other way (fixing them would cost the other author's score)."""
        names = self.M["featurizer"].names
        zt = np.clip(res["tokey"]["z"][i], -8, 8)
        zc = np.clip(res["claypool"]["z"][i], -8, 8)
        if profile is None:
            wz, zo = 0.6 * zt + 0.4 * zc, None
        else:
            wz, zo = (zc, zt) if profile == "claypool" else (zt, zc)
        order = np.argsort(-np.abs(wz))
        out = []
        for j in order:
            f = names[j]
            if f not in FEATURE_ADVICE or abs(wz[j]) < 3:
                continue
            if abstract and f in PARAGRAPH_FEATS:   # an abstract is one paragraph by convention
                continue
            if zo is not None and zo[j] * wz[j] < 0 and abs(zo[j]) >= 1.5:
                continue
            name, unit, hi, lo = FEATURE_ADVICE[f]
            msg = hi if wz[j] > 0 else lo
            if not msg:
                continue
            out.append(dict(feature=f, name=name, z=round(float(wz[j]), 2), advice=msg))
            if len(out) >= top:
                break
        return out

    REGISTER_FEATS = (("word_len_mean", "Word length"), ("flesch", "Flesch"), ("nominalization_rate", "Nominalizations/1k"),
                      ("pos_num", "Numbers/100"), ("tag_vbd_share", "Past-tense share"), ("passive_share", "Passive share"),
                      ("sent_len_mean", "Sentence length"), ("we_rate", "we/1k"))

    def _register(self, parsed, df, only=None):
        """Register table: per document and per section, the features that say whether the prose sits in the
        authors' register, each with a flag when it is outside an author's 5-95% band ('-' below, '+' above;
        S = student, A = advisor). A row with flags on both authors is a register error."""
        if not self.calib:
            return []
        rows = []

        def row(scope, feats, sec_type):
            nw = feats.get("n_words") or 0
            r = dict(scope=scope, n_words=int(nw), features={})
            for f, _ in self.REGISTER_FEATS:
                x = feats.get(f)
                if x is None or (isinstance(x, float) and math.isnan(x)):
                    continue
                flag = ""
                for p, tag in (("tokey", "S"), ("claypool", "A")):
                    pb = self.calib["bands"].get(p, {})
                    b = pb.get("section", {}).get(sec_type, {}).get(f) if sec_type else pb.get("doc", {}).get(f)
                    if b and x < b["p05"]:
                        flag += "-" + tag
                    elif b and x > b["p95"]:
                        flag += "+" + tag
                r["features"][f] = dict(value=round(float(x), 3), flag=flag)
            rows.append(r)

        row("document", df, only)
        for st in (() if only else ("abstract", "introduction", "related_work", "methodology", "results", "discussion",
                                    "limitations", "conclusion")):
            ps = [p for p in parsed["paragraphs"] if p.get("sec_type") == st]
            if sum(s["n"] for p in ps for s in p["sents"]) < 150:
                continue
            row(st, doc_features(parsed, {st}), st)
        return rows

    def _section_scores(self, parsed):
        out = {}
        for st in ("abstract", "introduction", "related_work", "methodology", "results", "discussion",
                   "limitations", "future_work", "conclusion"):
            ps = [p for p in parsed["paragraphs"] if p.get("sec_type") == st]
            n = sum(s["n"] for p in ps for s in p["sents"])
            if n < 150:
                continue
            sub = dict(parsed, paragraphs=ps)
            ch = make_chunks(sub, 500, 120) or make_chunks(sub, 500, 40)
            if not ch:
                continue
            _, res = self._score_chunks(ch)
            d = {p: float(np.mean(res[p]["prob"])) for p in res}
            d["blend"] = sum(w * d[p] for p, w in WEIGHTS)
            d["n_words"] = n
            out[st] = d
        return out

    def target(self, prof, cg):
        b = prof["blend"]
        ok = dict(blend_ge_95=b["score"] >= 0.95,
                  tokey_ge_90=prof["tokey"]["score"] >= 0.90,
                  claypool_ge_90=prof["claypool"]["score"] >= 0.90,
                  inside_genuine_band=(b["percentile"] is None or b["percentile"] >= 25),
                  copy_guard_ok=cg.get("status") in ("ok", "not available"))
        ok["met"] = all(ok.values())
        return ok

    # ------------------------------------------------------------------ prioritized actions
    def actions(self, rep, max_items=40):
        acts = []
        cg = rep["copy_guard"]
        if cg.get("status") not in ("ok", "not available"):
            acts.append(dict(priority=0, kind="copy", where="document",
                             what=f"Copy guard: {cg['status']} (max containment {cg['max_containment']} vs "
                                  f"{cg.get('top_docs', [['?']])[0][0]}). Rewrite the copied sentences in new words; "
                                  f"{len(cg['dropped'])} sentence(s) were ignored for scoring."))
        f_by_rule = {}
        for f in rep["findings"]:
            f_by_rule.setdefault(f["rule_id"], []).append(f)
        for rid, fs in sorted(f_by_rule.items(), key=lambda kv: (SEV_ORDER.get(kv[1][0]["severity"], 3), -len(kv[1]))):
            sev = fs[0]["severity"]
            pr = {"error": 1, "warning": 4, "info": 7}.get(sev, 7)
            locs = []
            for f in fs[:6]:
                loc = f["src"] or (f"{f['section']} P{f['para']}" + (f" S{f['sent']}" if f['sent'] >= 0 else "") if f["para"] >= 0 else "document")
                locs.append(loc + (f" '{f['match'][:40]}'" if f["match"] else ""))
            acts.append(dict(priority=pr, kind="rule", rule=rid, level=fs[0]["level"], count=len(fs),
                             where="; ".join(locs) + (" ..." if len(fs) > 6 else ""),
                             what=fs[0]["message"], how=fs[0]["suggestion"], why=fs[0]["why"]))
        # low passages: below 0.80 blend, or either author under its target (a passage at student 0.99 and
        # advisor 0.56 has blend 0.82 and used to go unreported)
        def lag(r):
            return max([TARGETS[p] - r[p] for p in TARGETS] + [0.8 - r["blend"], 0.0])
        low = [r for r in sorted(rep["chunks"], key=lambda r: -lag(r)) if lag(r) > 0][:6]
        for r in low:
            worst = max(TARGETS, key=lambda p: TARGETS[p] - r[p])
            focus = worst if r[worst] < TARGETS[worst] else None
            pulls = (r.get("pulls_by_profile", {}).get(focus) if focus else None) or r["pulls"]
            tips = "; ".join(f"{p['name']} (z={p['z']:+.1f}): {p['advice']}" for p in pulls[:3]) or \
                   (f"no single feature stands out: compare word choice and sentence shapes with the "
                    f"{'advisor ' if focus == 'claypool' else ''}exemplars of the same section")
            what = f"Low-scoring passage: blend {r['blend']:.2f} (tokey {r['tokey']:.2f}, claypool {r['claypool']:.2f})."
            if focus:
                what += f" The {NAMES[focus]} score is under its target of {TARGETS[focus]:.2f}; the advice below is for that profile."
            acts.append(dict(priority=2, kind="chunk", profile=focus,
                             where=f"{' / '.join(r['sections'][:3])} (paragraphs {r['paras'][0]}-{r['paras'][-1]}), "
                                   f"starts '{r['first'][:60]}'",
                             what=what, how=tips))
        for a in rep.get("advice_profile", [])[:8]:
            acts.append(dict(priority=3, kind=f"stat-{NAMES[a['profile']]}", where=a["section"] if a["section"] != "document"
                             else "whole document", what=a["detail"], how=a["message"]))
        for a in rep["advice_doc"][:10]:
            acts.append(dict(priority=3 if abs(a["z"]) >= 3 else 5, kind="stat", where="whole document",
                             what=a["detail"], how=a["message"], conflict=a["conflict"]))
        for st, al in rep["advice_sections"].items():
            for a in al[:3]:
                acts.append(dict(priority=4 if abs(a["z"]) >= 3 else 6, kind="stat", where=f"section: {st}",
                                 what=a["detail"], how=a["message"]))
        lx = rep.get("lexical") or {}
        for o in lx.get("overused", [])[:8]:
            acts.append(dict(priority=5, kind="lexical", where="whole document",
                             what=f"'{o['term']}' at {o['rate']}/1k words; the authors {o['rate_author']}/1k, other texts {o['rate_neg']}/1k.",
                             how="Replace or cut it; use the authors' plain wording."))
        if lx.get("missing"):
            terms = ", ".join(f"'{m['term']}'" for m in lx["missing"][:10])
            acts.append(dict(priority=8, kind="lexical", where="whole document",
                             what=f"Common author words/phrases absent here: {terms}.",
                             how="Use them where they fit naturally (do not force them)."))
        acts.sort(key=lambda a: a["priority"])
        return acts[:max_items]


def main(argv=None):
    ap = argparse.ArgumentParser(prog="clayvaluator score")
    ap.add_argument("paper")
    ap.add_argument("--root", default=None)
    ap.add_argument("--model", default="auto")
    ap.add_argument("--rules", default=None)
    ap.add_argument("--md", default=None)
    ap.add_argument("--html", default=None)
    ap.add_argument("--json", default=None)
    ap.add_argument("--exclude", nargs="*", default=[])
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args(argv)
    ev = Evaluator(a.root, a.model, a.rules)
    try:
        rep = ev.score(a.paper, exclude=set(a.exclude) or None)
    except NothingToScore as e:
        print(f"clayvaluator score: {e}", file=sys.stderr)
        raise SystemExit(2)
    from .report import to_html, to_markdown, to_terminal
    if a.json:
        Path(a.json).write_text(json.dumps(rep, indent=1, default=float), encoding="utf-8")
    if a.md:
        Path(a.md).write_text(to_markdown(rep), encoding="utf-8")
    if a.html:
        Path(a.html).write_text(to_html(rep), encoding="utf-8")
    if not a.quiet:
        print(to_terminal(rep))
    return rep


if __name__ == "__main__":
    main()
