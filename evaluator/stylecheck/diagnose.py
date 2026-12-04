"""Turn feature deviations into prioritized, concrete advice.

For a document (or a section) we compare each interpretable feature with the authors'
distributions (robust z = (x - median) / MAD-scale), weight the student's profile above
Claypool's (0.6 / 0.4, the user's stated priority) and emit advice for the largest
deviations, phrased as what to change and why.
"""
from __future__ import annotations

import math

# feature -> (readable name, unit, advice if too high, advice if too low)
FEATURE_ADVICE = {
    "sent_len_mean": ("average sentence length", "words",
                      "Split long sentences: end at ', and', ', which', ', while', or before a second clause.",
                      "Join short, choppy sentences; the authors write medium-length sentences."),
    "sent_len_sd": ("variation in sentence length", "words",
                    "Even out sentence lengths: avoid mixing very long and very short sentences.",
                    "Vary sentence length a little more (some 10-word sentences among 20-word ones)."),
    "share_long_sents": ("share of sentences over 35 words", "",
                         "Break up sentences longer than 35 words.", ""),
    "share_short_sents": ("share of sentences under 10 words", "",
                          "Merge fragments and very short sentences into their neighbours.",
                          "Use an occasional short sentence for a key point."),
    "word_len_mean": ("average word length", "letters",
                      "Prefer plain, short words (use, show, help) over long Latinate ones (utilize, demonstrate, facilitate).",
                      "Use the field's technical terms where they apply."),
    "long_word_share": ("share of long words (7+ letters)", "",
                        "Replace long abstract words with plain ones.", ""),
    "nominalization_rate": ("nominalizations (-tion, -ment, -ity) per 1k words", "",
                            "Turn nominalizations back into verbs ('the evaluation of X' -> 'we evaluated X').", ""),
    "passive_share": ("share of passive sentences", "",
                      "Use more active voice with 'we' or the study as subject.",
                      "The authors use the passive for procedure and setup ('Participants were...'); use it there."),
    "we_rate": ("'we' per 1k words", "",
                "Use 'we' a little less; the authors also use 'this paper' and passive descriptions of procedure.",
                "Use 'we' for what the authors did ('We conducted a user study...')."),
    "our_rate": ("'our/us' per 1k words", "", "Use 'our' less often.", "Use 'our' for the study/game ('our user study')."),
    "you_rate": ("second person ('you') per 1k words", "",
                 "Remove 'you/your'; the authors never address the reader.", ""),
    "hedge_rate": ("hedges (may, might, could, suggest) per 1k words", "",
                   "Cut hedges; state results plainly and put caveats in Limitations.",
                   "Add light hedging to interpretations ('suggests', 'may')."),
    "booster_rate": ("boosters (clearly, demonstrate, always) per 1k words", "",
                     "Remove boosters (clearly, obviously, demonstrate); let the numbers speak.", ""),
    "attitude_rate": ("attitude words (interesting, remarkable) per 1k words", "",
                      "Remove evaluative adjectives (interesting, remarkable, important).", ""),
    "raw_comma": ("commas per 1k words", "", "Use fewer commas: split sentences or drop parenthetical clauses.",
                  "Use commas after introductory phrases ('For example,', 'However,')."),
    "raw_semicolon": ("semicolons per 1k words", "", "Replace semicolons with periods.", ""),
    "raw_colon": ("colons per 1k words", "", "Use fewer colons; write the list or explanation as a sentence.", ""),
    "raw_paren": ("parentheses per 1k words", "", "Use fewer parentheticals; move asides into their own sentence.",
                  "Use parentheses for acronyms, units and short asides ('(FPS)', '(i.e., ...)')."),
    "raw_emdash": ("em dashes per 1k words", "",
                   "Remove em dashes. Use commas or parentheses; the student uses a spaced en dash ' – ' rarely.", ""),
    "raw_endash_spaced": ("spaced en dashes per 1k words", "", "Use fewer dashes as punctuation.", ""),
    "raw_question": ("questions per 1k words", "", "Remove rhetorical questions (research questions labelled RQ are fine).", ""),
    "raw_exclaim": ("exclamation marks per 1k words", "", "Remove exclamation marks.", ""),
    "raw_contraction": ("contractions per 1k words", "", "Expand contractions (don't -> do not).", ""),
    "raw_llm_tells": ("non-author vocabulary/structures per 1k words", "",
                      "Replace the flagged words and structures (see rule findings): the authors never write them.", ""),
    "raw_eg": ("'e.g.' per 1k words", "", "Use 'e.g.' less; also 'for example' and 'such as'.",
               "Use '(e.g., ...)' for examples, with a comma after 'e.g.'."),
    "raw_ie": ("'i.e.' per 1k words", "", "", ""),
    "raw_et_al": ("'et al.' per 1k words", "", "", "Name prior work as 'Lastname et al. [N]' in Related Work."),
    "raw_figure_full": ("'Figure N' references per 1k words", "", "",
                        "Refer to every figure in the text ('Figure 3 shows ...'), using 'Figure', not 'Fig.'."),
    "raw_fig_abbrev": ("'Fig.' abbreviations per 1k words", "", "Write 'Figure N', not 'Fig. N', in running text.", ""),
    "raw_section_ref": ("'Section N' references per 1k words", "", "", "Use 'Section N' cross-references (roadmap, forward pointers)."),
    "raw_this_paper": ("'this paper/work' per 1k words", "", "", "Use 'This paper ...' to state aims and contributions."),
    "raw_for_example": ("'for example' per 1k words", "", "", ""),
    "raw_in_order_to": ("'in order to' per 1k words", "", "Write 'to' instead of 'in order to'.", ""),
    "raw_due_to": ("'due to' per 1k words", "", "", ""),
    "raw_there_is": ("'there is/are' per 1k words", "", "Rewrite 'There are X that ...' as 'X ...'.", ""),
    "raw_percent_word": ("'percent' spelled out per 1k words", "", "Use the % sign with numbers ('25%').", ""),
    "raw_curly_quotes": ("quotation marks", "", "", ""),
    "trans_addition_rate": ("additive transitions (also, furthermore, moreover) per 1k words", "",
                            "Cut 'Furthermore/Moreover/Additionally'; the authors use 'Also,' or just start the sentence.", ""),
    "trans_contrast_rate": ("contrast transitions (however, while, but) per 1k words", "", "Use fewer contrasts.",
                            "Use 'However,' and 'While ...,' to mark contrasts with prior work or between conditions."),
    "trans_consequence_rate": ("consequence transitions (thus, therefore) per 1k words", "", "Use fewer 'thus/therefore'.", ""),
    "trans_summary_rate": ("summary transitions (overall, in summary) per 1k words", "", "Use fewer summary markers.",
                           "Open a summary paragraph with 'Overall,' or 'In summary,'."),
    "open_det_the": ("sentences starting with 'The'", "", "", "Start more sentences with the subject ('The game ...', 'The results ...')."),
    "open_pron_we": ("sentences starting with 'We'", "", "Start fewer sentences with 'We'.", "Start some sentences with 'We'."),
    "open_transition": ("sentences starting with a transition word", "",
                        "Start fewer sentences with transition words.", ""),
    "open_participle": ("sentences starting with a participle (Using/Based on ...)", "",
                        "Do not open sentences with '-ing/-ed' participle phrases; start with the subject.", ""),
    "open_word_comma": ("sentences starting with 'Word,'", "", "Fewer sentence-initial 'However,/Thus,/Overall,'.", ""),
    "para_len_mean": ("average paragraph length", "words", "Split long paragraphs: one idea per paragraph.",
                      "Merge one- or two-sentence paragraphs into fuller ones."),
    "one_sent_para_share": ("one-sentence paragraphs", "", "Avoid one-sentence paragraphs (except the roadmap).", ""),
    "pos_adj": ("adjectives per 100 tokens", "", "Cut adjectives; prefer numbers and nouns.", ""),
    "pos_adv": ("adverbs per 100 tokens", "", "Cut adverbs (significantly, highly, notably, effectively).", ""),
    "pos_noun": ("nouns per 100 tokens", "", "", ""),
    "pos_pron": ("pronouns per 100 tokens", "", "", ""),
    "pos_num": ("numbers per 100 tokens", "", "", "Give concrete numbers (ms, f/s, participants, %)."),
    "cite_rate": ("citations per 1k words", "", "", "Support claims about prior work with citations [N]."),
    "mattr": ("vocabulary variety (MATTR)", "", "Reuse the same term for the same thing; do not cycle synonyms.", ""),
    "flesch": ("readability (Flesch)", "", "", "Simplify: shorter sentences and plainer words."),
    "tag_vbd_share": ("past-tense share of verbs", "", "Use present tense for what the paper shows and for figures.",
                      "Use past tense for what was done and found in the study."),
    "modal_rate": ("modal verbs per 1k words", "", "Use fewer modals (could, may, might, would).", ""),
}


def robust_z(x, st):
    if st is None or x is None or (isinstance(x, float) and math.isnan(x)):
        return None
    scale = st.get("mad") or st.get("sd") or 1e-9
    if scale < 1e-9:
        scale = max(st.get("sd", 0), abs(st.get("median", 0)) * 0.1, 1e-3)
    return (x - st["median"]) / scale


def stat_advice(feats: dict, profile_stats: dict, level="doc", sec_type=None, top=15,
                weights=(("tokey", 0.6), ("claypool", 0.4)), min_abs_z=1.5):
    items = []
    for f, (name, unit, hi_msg, lo_msg) in FEATURE_ADVICE.items():
        x = feats.get(f)
        if x is None or (isinstance(x, float) and math.isnan(x)):
            continue
        zs, refs = {}, {}
        for prof, _ in weights:
            ps = profile_stats.get(prof, {})
            st = (ps.get("section", {}).get(sec_type, {}).get(f) if sec_type else None) or ps.get(level, {}).get(f)
            z = robust_z(x, st)
            if z is not None:
                zs[prof] = max(-8.0, min(8.0, z))
                refs[prof] = st
        if not zs:
            continue
        wz = sum(w * zs.get(p, 0) for p, w in weights) / sum(w for p, w in weights if p in zs)
        if abs(wz) < min_abs_z:
            continue
        msg = hi_msg if wz > 0 else lo_msg
        if not msg:
            continue
        t = refs.get("tokey") or refs.get("claypool")
        rng = f"{t['p10']:.2f}-{t['p90']:.2f}" if t else "?"
        detail = f"{name}: {x:.2f}{(' ' + unit) if unit else ''}; " + ", ".join(
            f"{p} median {refs[p]['median']:.2f} (z={zs[p]:+.1f})" for p in zs) + f"; typical range {rng}"
        conflict = len(zs) == 2 and (zs["tokey"] * zs["claypool"] < 0) and min(abs(zs["tokey"]), abs(zs["claypool"])) > 1
        items.append(dict(feature=f, name=name, value=x, z=wz, z_by_profile=zs, message=msg, detail=detail,
                          direction="high" if wz > 0 else "low", conflict=conflict, section=sec_type or "document"))
    items.sort(key=lambda d: -abs(d["z"]))
    return items[:top]


def calibrated_advice(feats: dict, calib: dict, sec_type: str | None = None, top: int = 15,
                      threshold: float | None = None) -> list[dict]:
    """Advice from the calibrated 5-95% bands (see calibrate.py).

    Only features whose weighted severity reaches the calibrated threshold T are reported, so a
    genuine paper by the authors gets about two items or fewer. Rate features need at least two
    occurrences before they are reported as too high.
    """
    from .calibrate import WEIGHTS, severity, weighted
    T = threshold if threshold is not None else calib.get("T", 4.0)
    nw = float(feats.get("n_words") or 0)
    if sec_type and nw < calib.get("min_section_words", 300):
        return []
    items = []
    for f, (name, unit, hi_msg, lo_msg) in FEATURE_ADVICE.items():
        x = feats.get(f)
        if x is None or (isinstance(x, float) and math.isnan(x)):
            continue
        sev, bands = {}, {}
        for prof, _ in WEIGHTS:
            pb = calib["bands"].get(prof, {})
            b = pb.get("section", {}).get(sec_type, {}).get(f) if sec_type else pb.get("doc", {}).get(f)
            if b:
                sev[prof] = severity(x, b, f, nw)
                bands[prof] = b
        s = weighted(sev)
        if abs(s) < T:
            continue
        msg = hi_msg if s > 0 else lo_msg
        if not msg:
            continue
        t = bands.get("tokey") or bands.get("claypool")
        detail = (f"{name}: {x:.2f}{(' ' + unit) if unit else ''}; " +
                  ", ".join(f"{p} typical {bands[p]['p05']:.2f}-{bands[p]['p95']:.2f} (median {bands[p]['p50']:.2f})"
                            for p in bands))
        conflict = len(sev) == 2 and sev["tokey"] * sev["claypool"] < 0
        items.append(dict(feature=f, name=name, value=x, z=round(s, 2), z_by_profile={k: round(v, 2) for k, v in sev.items()},
                          message=msg, detail=detail, direction="high" if s > 0 else "low", conflict=conflict,
                          section=sec_type or "document", band=t))
    items.sort(key=lambda d: -abs(d["z"]))
    return items[:top]
