"""clayplot: plotting helpers that reproduce the look of the student's and the advisor's figures.

Run nothing here directly; import it from an analysis script:

    import sys; sys.path.insert(0, "<skill>/scripts")
    import clayplot as cp
    cp.use_style("student")          # or "advisor" for Claypool's gnuplot-like look
    fig, ax = cp.new()
    cp.line_ci(ax, df, x="spike_ms", y="qoe", color=cp.QOE)      # mean + 95% CI, ticks at the levels
    cp.labels(ax, "Spike Magnitude (ms)", "QoE", ylim=(1, 5))
    cp.save(fig, "figures/qoe_vs_spike")                          # writes .pdf and .png

Conventions encoded here (measured from the corpus contact sheets, see modules/04-figures-tables.md):
  student  matplotlib defaults (DejaVu Sans), full box frame, no grid; one series per panel in pure
           blue (performance) or green (QoE), black for derived measures; circle markers; capped 95% CI
           error bars; x ticks only at the tested levels; fixed y ranges (0-100 for %, 1-5 for QoE);
           multi-series: black o, firebrick s, blue D, green ^ with a framed legend inside the axes;
           small multiples with tinted panel backgrounds per task category; dashed threshold lines with
           rotated labels; grouped bars (navy / green) with hatching for the second condition.
  advisor  gnuplot look: Helvetica/Arial, thin lines with point markers, several series per plot,
           unframed legend top-left, axis labels with units spelled out ("Delay (milliseconds)"),
           salmon bars (#FF6666) for Likert distributions.
"""
from __future__ import annotations

import math
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

PERF = "blue"          # student: performance measures (success rate, score, accuracy)
QOE = "green"          # student: QoE / visual smoothness / experience ratings
DERIVED = "black"      # student: derived curves (fraction acceptable, thresholds)
SERIES = [("black", "o"), ("firebrick", "s"), ("blue", "D"), ("green", "^"), ("darkorange", "v"), ("purple", "P")]
BARS = ["#2f3e7a", "#5cb85c", "#9aa6c9", "#a8dca8"]     # student grouped bars: navy, green (+ light variants)
PANEL_TINTS = {"interaction": "#e6f2e6", "basic": "#e4edf8", "complex": "#efe6f8", "neutral": "#f2f2f2"}
GNUPLOT = ["#9400D3", "#009E73", "#56B4E9", "#E69F00", "#0072B2", "#E51E10", "black", "#F0E442"]
GNU_MARKERS = ["+", "x", "*", "s", "o", "^", "D", "v"]
SALMON = "#FF6666"

STUDENT_RC = {
    "font.family": "DejaVu Sans", "font.size": 12, "axes.labelsize": 13, "xtick.labelsize": 11, "ytick.labelsize": 11,
    "legend.fontsize": 11, "axes.titlesize": 11,
    "axes.spines.top": True, "axes.spines.right": True, "axes.grid": False, "axes.linewidth": 0.8,
    "lines.linewidth": 1.5, "lines.markersize": 5, "errorbar.capsize": 3,
    "legend.frameon": True, "legend.framealpha": 1.0, "legend.edgecolor": "0.8", "legend.fancybox": True,
    "figure.figsize": (6.4, 4.0), "figure.dpi": 110, "savefig.dpi": 300, "savefig.bbox": "tight",
    "pdf.fonttype": 42, "ps.fonttype": 42,
}
ADVISOR_RC = {
    "font.family": "sans-serif", "font.sans-serif": ["Helvetica", "Arial", "Liberation Sans", "DejaVu Sans"],
    "font.size": 11, "axes.labelsize": 12, "xtick.labelsize": 11, "ytick.labelsize": 11, "legend.fontsize": 8,
    "legend.handlelength": 2.5, "legend.labelspacing": 0.2, "legend.borderaxespad": 0.3,
    "axes.spines.top": True, "axes.spines.right": True, "axes.grid": False, "axes.linewidth": 0.8,
    "xtick.direction": "in", "ytick.direction": "in", "xtick.top": True, "ytick.right": True,
    "lines.linewidth": 1.0, "lines.markersize": 4, "errorbar.capsize": 2,
    "legend.frameon": False, "legend.loc": "upper right",
    "figure.figsize": (5.0, 3.5), "figure.dpi": 110, "savefig.dpi": 300, "savefig.bbox": "tight",
    "pdf.fonttype": 42, "ps.fonttype": 42,
}

_STYLE = {"name": "student"}


def use_style(name: str = "student"):
    """'student' (default; the paper's first author) or 'advisor' (Claypool's gnuplot look)."""
    mpl.rcParams.update(mpl.rcParamsDefault)
    mpl.rcParams.update(STUDENT_RC if name == "student" else ADVISOR_RC)
    _STYLE["name"] = name


def new(nrows=1, ncols=1, w=None, h=None, sharex=False, sharey=False):
    size = mpl.rcParams["figure.figsize"]
    fig, ax = plt.subplots(nrows, ncols, figsize=(w or size[0] * (1 if ncols == 1 else 0.62 * ncols),
                                                   h or size[1] * (1 if nrows == 1 else 0.7 * nrows)),
                           sharex=sharex, sharey=sharey, squeeze=True)
    return fig, ax


def ci95(values) -> tuple[float, float, int]:
    """Mean and half-width of the t-based 95% confidence interval: (mean, half_width, n)."""
    v = np.asarray([x for x in values if x is not None and not (isinstance(x, float) and math.isnan(x))], dtype=float)
    n = len(v)
    if n == 0:
        return math.nan, math.nan, 0
    if n == 1:
        return float(v[0]), 0.0, 1
    from scipy import stats
    return float(v.mean()), float(stats.t.ppf(0.975, n - 1) * v.std(ddof=1) / math.sqrt(n)), n


def summarize(df, x, y, by=None, unit=None):
    """Per level of x (and series `by`): mean, 95% CI half-width, n. If `unit` (e.g. 'participant') is given,
    values are first averaged per unit so the CI is across participants, as the authors do."""
    import pandas as pd
    keys = [k for k in (by, x) if k]
    d = df
    if unit:
        d = df.groupby(keys + [unit], as_index=False)[y].mean()
    rows = []
    for key, g in d.groupby(keys):
        key = key if isinstance(key, tuple) else (key,)
        m, h, n = ci95(g[y].tolist())
        rows.append(dict(zip(keys, key), mean=m, ci=h, n=n))
    return pd.DataFrame(rows)


def line_ci(ax, df, x, y, by=None, unit="participant", color=None, label=None, order=None, marker=None,
            linestyle="-", xticks_at_levels=True):
    """Mean with capped 95% CI error bars, one line per series (`by`). df is long format (one row per trial)."""
    s = summarize(df, x, y, by, unit if unit in df.columns else None)
    series = [None] if not by else (order or sorted(s[by].unique()))
    for i, sv in enumerate(series):
        d = s if sv is None else s[s[by] == sv]
        d = d.sort_values(x)
        if _STYLE["name"] == "student":
            c, mk = (color, marker or "o") if (sv is None and color) else SERIES[i % len(SERIES)]
            if sv is None and not color:
                c, mk = PERF, marker or "o"
        else:
            c, mk = GNUPLOT[i % len(GNUPLOT)], marker or GNU_MARKERS[i % len(GNU_MARKERS)]
        ax.errorbar(d[x], d["mean"], yerr=d["ci"], color=c, marker=mk, linestyle=linestyle,
                    label=(label if sv is None else str(sv)))
    if xticks_at_levels:
        ax.set_xticks(sorted(df[x].unique()))
    if by:
        ax.legend(loc="best" if _STYLE["name"] == "student" else "upper left")
    return s


def labels(ax, xlabel, ylabel, ylim=None, xlim=None, title=None):
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if ylim:
        ax.set_ylim(*ylim)
        if tuple(ylim) == (1, 5):            # QoE / Likert scales: integer ticks only
            ax.set_yticks([1, 2, 3, 4, 5])
        elif tuple(ylim) == (0, 100):        # percentages: steps of 20
            ax.set_yticks(range(0, 101, 20))
    if xlim:
        ax.set_xlim(*xlim)
    if title:  # only for small-multiple panels; full figures carry their title in the caption
        ax.set_title(title)


def small_multiples(df, panel, x, y, panel_order, ncols=4, tint_of=None, color=PERF, xlabel="", ylabel="",
                    ylim=None, unit="participant", panel_w=2.4, panel_h=2.1):
    """Grid of panels, one per task/condition, shared axes, optional tinted backgrounds by category."""
    nrows = math.ceil(len(panel_order) / ncols)
    fig, axes = plt.subplots(nrows, ncols, figsize=(panel_w * ncols, panel_h * nrows), sharex=True, sharey=True)
    axes = np.atleast_1d(axes).ravel()
    for i, p in enumerate(panel_order):
        ax = axes[i]
        line_ci(ax, df[df[panel] == p], x, y, unit=unit, color=color)
        ax.set_title(str(p), fontsize=9)
        if tint_of:
            ax.set_facecolor(PANEL_TINTS.get(tint_of(p), PANEL_TINTS["neutral"]))
        if ylim:
            labels(ax, "", "", ylim=ylim)
        if i % ncols == 0:
            ax.set_ylabel(ylabel, fontsize=9)
        if i >= len(panel_order) - ncols:
            ax.set_xlabel(xlabel, fontsize=9)
        ax.tick_params(labelsize=8)
    for j in range(len(panel_order), len(axes)):
        axes[j].axis("off")
    fig.tight_layout()
    return fig, axes


def grouped_bars(ax, categories, series: dict, errors: dict | None = None, hatches=(None, "////"), colors=None, width=0.38):
    """Bars per category for 2-4 series (e.g. 'No FT Spikes' vs 'With FT Spikes'), with optional CI error bars."""
    names = list(series)
    xs = np.arange(len(categories))
    colors = colors or BARS
    for i, nme in enumerate(names):
        off = (i - (len(names) - 1) / 2) * width
        ax.bar(xs + off, series[nme], width, color=colors[i % len(colors)], edgecolor="black", linewidth=0.6,
               hatch=hatches[i % len(hatches)] if hatches else None, label=nme,
               yerr=(errors or {}).get(nme), capsize=3, error_kw=dict(elinewidth=1))
    ax.set_xticks(xs)
    ax.set_xticklabels(categories)
    ax.legend()


def threshold_line(ax, x, text, color="red", rotation=90, y=0.5):
    """Dashed vertical threshold with a rotated label (the student's acceptability figures)."""
    ax.axvline(x, color=color, linestyle="--", linewidth=1)
    ax.text(x, y, text, color=color, rotation=rotation, va="center", ha="right", transform=ax.get_xaxis_transform())


def likert_bars(ax, counts: dict, low_label="very poor", high_label="excellent", xlabel=""):
    """Advisor look: percent of responses per Likert level, salmon bars, end labels inside the plot."""
    levels = sorted(counts)
    tot = sum(counts.values()) or 1
    ax.bar(levels, [100 * counts[k] / tot for k in levels], color=SALMON, width=0.6)
    ax.set_ylim(0, 100)
    ax.set_ylabel("Percent")
    ax.set_xticks(levels)
    ax.text(0.03, 0.93, low_label, transform=ax.transAxes)
    ax.text(0.97, 0.93, high_label, transform=ax.transAxes, ha="right")
    if xlabel:
        ax.set_xlabel(xlabel)


def cdf(ax, samples: dict, xlabel, ylabel="Cumulative Distribution"):
    """Empirical CDFs, one line per series (both authors use CDFs to compare distributions)."""
    for i, (nme, v) in enumerate(samples.items()):
        v = np.sort(np.asarray(v, dtype=float))
        y = np.arange(1, len(v) + 1) / len(v)
        c = SERIES[i % len(SERIES)][0] if _STYLE["name"] == "student" else GNUPLOT[i % len(GNUPLOT)]
        ax.step(v, y, where="post", color=c, label=nme)
    ax.set_ylim(0, 1)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if len(samples) > 1:
        ax.legend()


def r2_text(r2: float) -> str:
    """R^2 at two decimals, or three when two would print a non-exact fit as 1.00 (module 03, Section 3.5)."""
    return f"{r2:.3f}" if round(r2, 2) >= 1.0 and r2 < 1.0 else f"{r2:.2f}"


def fit_line(ax, x, y, color="black", label_fmt="R$^2$ = {r2s}", deg=1):
    """Least-squares fit over the plotted means (the authors report R^2 and the slope as a take-away).
    label_fmt gets {r2} (the number, for a custom format such as {r2:.3f}) and {r2s} (r2_text(r2): two decimals, or three when
    two would print 1.00), so the figure and the text print the same digits."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    coef = np.polyfit(x, y, deg)
    xs = np.linspace(x.min(), x.max(), 100)
    yhat = np.polyval(coef, x)
    r2 = 1 - ((y - yhat) ** 2).sum() / max(((y - y.mean()) ** 2).sum(), 1e-12)
    ax.plot(xs, np.polyval(coef, xs), color=color, linestyle="--", linewidth=1, label=label_fmt.format(r2=r2, r2s=r2_text(r2)))
    return coef, r2


def save(fig, path_no_ext, formats=("pdf", "png")):
    p = Path(path_no_ext)
    p.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    for f in formats:
        fig.savefig(p.with_suffix("." + f))
    plt.close(fig)
    return [str(p.with_suffix("." + f)) for f in formats]
