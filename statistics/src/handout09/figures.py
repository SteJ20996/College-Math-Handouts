"""All figures for Statistics Handout 9 (Inference for Means). Run: python3 figures.py"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import norm, t as tdist
from collections import Counter
from lib import FIGDIR
import data9 as D

BLUE = "#2E6DA4"
NAVY = "#1F3A5F"
ORANGE = "#D9822B"
GREEN = "#4E9A6A"
GRAY = "#777777"
RED = "#B4572B"
SHADE = "#9CC3E6"
SHADE2 = "#F3C89F"
DPI = 220

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.titleweight": "bold", "axes.titlesize": 9.5,
                     "mathtext.fontset": "dejavusans", "axes.unicode_minus": True})


def save(fig, name):
    p = os.path.join(FIGDIR, name + ".png")
    fig.savefig(p, dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return p


def mstr(v):
    return str(v).replace("-", "\u2212")


def clean(ax, ticks, fmt, fs=7.6):
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xticks(ticks)
    ax.set_xticklabels([("0" if abs(t) < 1e-12 else mstr(fmt.format(t))) for t in ticks], fontsize=fs)


def tcurve(ax, df, color=NAVY, lo=-4.2, hi=4.2, lw=1.3, ls="-", label=None):
    x = np.linspace(lo, hi, 700)
    ax.plot(x, tdist.pdf(x, df), color=color, lw=lw, ls=ls, label=label)


def tfill(ax, df, lo, hi, color=SHADE2):
    x = np.linspace(max(lo, -6), min(hi, 6), 400)
    ax.fill_between(x, 0, tdist.pdf(x, df), color=color, lw=0)


def dotplot(ax, data, step, color=BLUE, ms=5.2, y0=0.0, gap=1.0):
    """Stacked dotplot. Values are rounded to the nearest multiple of step for stacking."""
    keys = [round(round(v / step) * step, 6) for v in data]
    c = Counter()
    for v in keys:
        c[v] += 1
        ax.plot(v, y0 + (c[v] - 0.5) * gap, "o", color=color, ms=ms, mec="white", mew=0.4)
    return max(c.values())


def dot_axes(ax, top, ticks, fmt="{:g}", xlabel=None, fs=7.6):
    ax.set_ylim(0, top)
    clean(ax, ticks, fmt, fs)
    if xlabel:
        ax.set_xlabel(xlabel, fontsize=8.5)


# ------------------------------------------------------------------ Part 1
def tdists():
    fig, ax = plt.subplots(figsize=(5.8, 2.2))
    x = np.linspace(-4.2, 4.2, 700)
    ax.plot(x, norm.pdf(x), color=GRAY, lw=1.2, ls="--", label="standard normal")
    tcurve(ax, 20, GREEN, label="t, df = 20")
    tcurve(ax, 5, BLUE, label="t, df = 5")
    tcurve(ax, 2, ORANGE, label="t, df = 2")
    ax.set_ylim(0, 0.45)
    ax.set_xlim(-4.2, 4.2)
    clean(ax, [-4, -3, -2, -1, 0, 1, 2, 3, 4], "{:d}")
    ax.legend(fontsize=7.6, frameon=False, loc="upper right")
    ax.annotate("heavier tails\n(more area far out)", xy=(-3.0, tdist.pdf(-3.0, 2)), xytext=(-3.3, 0.2),
                fontsize=7.6, ha="center", arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.7))
    ax.set_xlabel("$t$")
    fig.tight_layout()
    return save(fig, "tdists")


def tstar():
    df, ts = 14, tdist.ppf(0.975, 14)
    fig, ax = plt.subplots(figsize=(3.2, 1.95))
    tcurve(ax, df, lo=-4.3, hi=4.3)
    tfill(ax, df, -ts, ts, SHADE)
    top = tdist.pdf(0, df)
    ax.text(0, top * 0.38, "0.95", ha="center", fontsize=8.5)
    ax.text(-3.3, top * 0.25, "0.025", ha="center", fontsize=7.8)
    ax.text(3.3, top * 0.25, "0.025", ha="center", fontsize=7.8)
    ax.set_ylim(0, top * 1.12)
    ax.set_xlim(-4.3, 4.3)
    clean(ax, [-ts, 0, ts], "{:.3f}")
    ax.set_title("95% confidence, df = 14", fontsize=8.6)
    ax.set_xlabel("$t$", fontsize=8.5)
    fig.tight_layout()
    return save(fig, "tstar")


# ------------------------------------------------------------------ Part 2
def normcheck():
    fig, axs = plt.subplots(1, 3, figsize=(6.6, 1.75))
    sets = [(D.NC_A, "(a)  $n$ = 12, roughly symmetric", [44, 47, 50, 53, 56]),
            (D.NC_B, "(b)  $n$ = 12, skewed, outlier", [0, 5, 10, 15, 20, 25]),
            (D.NC_C, "(c)  $n$ = 45, skewed right", [0, 5, 10, 15, 20])]
    for ax, (d, ttl, ticks) in zip(axs, sets):
        m = dotplot(ax, d, 1, ms=3.4 if len(d) > 20 else 4.6, gap=1.0)
        dot_axes(ax, m + 1.2, ticks)
        ax.set_title(ttl, fontsize=7.9)
        ax.set_xlim(ticks[0] - (ticks[1] - ticks[0]) * 0.4, ticks[-1] + (ticks[1] - ticks[0]) * 0.4)
    fig.tight_layout(w_pad=1.2)
    return save(fig, "normcheck")


def sleep():
    fig, ax = plt.subplots(figsize=(3.1, 1.35))
    m = dotplot(ax, D.SLEEP, 0.5, ms=5.6)
    dot_axes(ax, m + 1.2, [5, 5.5, 6, 6.5, 7, 7.5, 8, 8.5], "{:g}", "Hours of sleep")
    ax.set_xlim(4.7, 8.8)
    fig.tight_layout()
    return save(fig, "sleep")


# ------------------------------------------------------------------ Part 3
def me_n():
    fig, ax = plt.subplots(figsize=(5.6, 1.6))
    rows = [(9, 2.306, "$n$ = 9"), (36, 2.030, "$n$ = 36"), (144, 1.977, "$n$ = 144")]
    for i, (n, ts, lab) in enumerate(rows):
        me = ts * 10 / np.sqrt(n)
        y = 3 - i
        ax.plot([50 - me, 50 + me], [y, y], color=BLUE, lw=3, solid_capstyle="butt")
        ax.plot(50, y, "o", color=NAVY, ms=4.5)
        ax.text(37.6, y, lab, va="center", fontsize=8)
        ax.text(50 + me + 0.3, y, "ME = " + {9: "7.687", 36: "3.383", 144: "1.648"}[n], va="center", fontsize=7.8, color=GRAY)
    ax.set_ylim(0.4, 3.6)
    ax.set_xlim(37.4, 62)
    clean(ax, [42, 44, 46, 48, 50, 52, 54, 56, 58], "{:d}")
    ax.set_xlabel("95% intervals when $\\bar{x}$ = 50 and $s$ = 10", fontsize=8.3)
    fig.tight_layout()
    return save(fig, "me_n")


# ------------------------------------------------------------------ Part 4
def tshade(name, df, tval, tail, lab, lab_xy, w=3.2, h=1.85, ticks=None, title=None):
    fig, ax = plt.subplots(figsize=(w, h))
    tcurve(ax, df, lo=-4.3, hi=4.3)
    if tail == "left":
        tfill(ax, df, -9, tval)
    elif tail == "right":
        tfill(ax, df, tval, 9)
    else:
        tfill(ax, df, -9, -abs(tval))
        tfill(ax, df, abs(tval), 9)
    top = tdist.pdf(0, df)
    ax.annotate(lab, xy=(lab_xy[0], top * lab_xy[1]), xytext=(lab_xy[2], top * lab_xy[3]), fontsize=7.8,
                ha="center", arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.7))
    ax.set_ylim(0, top * 1.15)
    ax.set_xlim(-4.3, 4.3)
    if ticks is None:
        ticks = sorted(set([0, tval] + ([-tval] if tail == "two" else [])))
    clean(ax, ticks, "{:.2f}")
    ax.set_xlabel("$t$", fontsize=8.5)
    if title:
        ax.set_title(title, fontsize=8.3)
    fig.tight_layout()
    return save(fig, name)


def coffee():
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(3.2, 2.25), gridspec_kw={"height_ratios": [1.25, 1]})
    m = dotplot(a1, D.COFFEE, 1, ms=5.2)
    dot_axes(a1, m + 1.4, [245, 246, 247, 248, 249, 250, 251, 252], "{:d}")
    a1.set_xlim(244, 253)
    a1.axvline(250, color=RED, lw=0.9, ls="--")
    a1.text(250.15, m + 0.55, "$\\mu_0$ = 250", fontsize=7.5, color=RED)
    a1.set_title("Amount in 8 cups (mL)", fontsize=8.3)
    lo, hi = 246.45, 250.55
    a2.plot([lo, hi], [1, 1], color=BLUE, lw=3, solid_capstyle="butt")
    a2.plot(248.5, 1, "o", color=NAVY, ms=4.5)
    a2.axvline(250, color=RED, lw=0.9, ls="--")
    a2.text((lo + hi) / 2, 1.35, "95% interval: 246.45 to 250.55", ha="center", fontsize=7.5, color=BLUE)
    a2.set_ylim(0.5, 1.8)
    a2.set_xlim(244, 253)
    clean(a2, [245, 246, 247, 248, 249, 250, 251, 252], "{:d}")
    fig.tight_layout(h_pad=0.6)
    return save(fig, "coffee")


# ------------------------------------------------------------------ Part 5
def caffeine():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(5.6, 1.95), gridspec_kw={"width_ratios": [1, 1.25]})
    for p, c in zip(D.PLACEBO, D.CAFFEINE):
        a1.plot([0, 1], [p, c], color=BLUE if c < p else ORANGE, lw=1, marker="o", ms=3.6)
    a1.set_xticks([0, 1])
    a1.set_xticklabels(["placebo", "caffeine"], fontsize=9)
    a1.set_xlim(-0.35, 1.35)
    a1.set_ylabel("Reaction time (ms)", fontsize=9)
    a1.tick_params(axis="y", labelsize=8.5)
    a1.set_title("(a) Each line is one person", fontsize=9.2)
    d = [p - c for p, c in zip(D.PLACEBO, D.CAFFEINE)]
    m = dotplot(a2, d, 1, ms=5.4)
    dot_axes(a2, m + 1.6, [-2, 0, 2, 4, 6, 8, 10, 12, 14], "{:d}", "Difference, placebo \u2212 caffeine (ms)", fs=8.5)
    a2.set_xlim(-3, 15.5)
    a2.axvline(0, color=GRAY, lw=0.8, ls=":")
    a2.set_title("(b) The 10 differences", fontsize=9.2)
    fig.tight_layout(w_pad=2)
    return save(fig, "caffeine")


def books():
    d = [round(a - b, 2) for a, b in zip(D.STORE, D.ONLINE)]
    fig, ax = plt.subplots(figsize=(3.1, 1.3))
    m = dotplot(ax, d, 1, ms=5.4)
    dot_axes(ax, m + 1.3, [0, 2, 4, 6, 8, 10, 12, 14, 16], "{:d}", "Store \u2212 online price (dollars)")
    ax.set_xlim(-0.5, 17)
    fig.tight_layout()
    return save(fig, "books")


# ------------------------------------------------------------------ Part 6
def interval_rows(ax, rows, ref=None, ticks=None, fmt="{:g}", labx=None):
    for i, (lo, hi, mid, lab) in enumerate(rows):
        y = len(rows) - i
        ax.plot([lo, hi], [y, y], color=BLUE, lw=3, solid_capstyle="butt")
        ax.plot(mid, y, "o", color=NAVY, ms=4.5)
        if lab:
            ax.text(labx if labx is not None else hi + 0.2, y, lab, va="center", fontsize=8)
    if ref is not None:
        ax.axvline(ref[0], color=RED, lw=0.9, ls="--")
        ax.text(ref[0], len(rows) + 0.6, ref[1], ha="center", fontsize=7.8, color=RED)
    ax.set_ylim(0.4, len(rows) + 0.95)
    clean(ax, ticks, fmt)


def diff_cases():
    fig, ax = plt.subplots(figsize=(6.2, 1.75))
    rows = [(-1.8, 6.4, 2.3, "A: contains 0"), (0.21, 3.19, 1.7, "B: all positive"),
            (-7.5, -1.1, -4.3, "C: all negative")]
    interval_rows(ax, rows, ref=(0, "0 (no difference)"), ticks=[-8, -6, -4, -2, 0, 2, 4, 6, 8], labx=7.2)
    ax.set_xlim(-9, 12.5)
    ax.set_xlabel("$\\mu_1 - \\mu_2$", fontsize=8.5)
    fig.tight_layout()
    return save(fig, "diff_cases")


# ------------------------------------------------------------------ Part 7
def batteries():
    fig, ax = plt.subplots(figsize=(3.3, 1.75))
    dotplot(ax, D.BRAND_B, 0.5, color=ORANGE, ms=5, y0=0.2)
    dotplot(ax, D.BRAND_A, 0.5, color=BLUE, ms=5, y0=3.0)
    ax.text(33.6, 0.7, "Brand B", fontsize=7.8, color=ORANGE)
    ax.text(33.6, 3.5, "Brand A", fontsize=7.8, color=BLUE)
    ax.axhline(2.6, color=GRAY, lw=0.5)
    dot_axes(ax, 5.2, [36, 38, 40, 42, 44], "{:d}", "Battery life (hours)")
    ax.set_xlim(33.4, 44.6)
    fig.tight_layout()
    return save(fig, "batteries")


# ------------------------------------------------------------------ Part 8
def pairing():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 1.95))
    dotplot(a1, D.CAFFEINE, 5, color=ORANGE, ms=4.6, y0=0.2)
    dotplot(a1, D.PLACEBO, 5, color=BLUE, ms=4.6, y0=3.3)
    a1.axhline(2.9, color=GRAY, lw=0.5)
    a1.text(209, 0.7, "caffeine", fontsize=7.6, color=ORANGE)
    a1.text(209, 3.8, "placebo", fontsize=7.6, color=BLUE)
    dot_axes(a1, 6.0, [230, 240, 250, 260, 270], "{:d}", "Reaction time (ms)")
    a1.set_xlim(208, 274)
    a1.set_title("(a) Two-sample view: big overlap", fontsize=8.3)
    d = [p - c for p, c in zip(D.PLACEBO, D.CAFFEINE)]
    m = dotplot(a2, d, 1, ms=4.8)
    dot_axes(a2, m + 1.4, [-20, -10, 0, 10, 20, 30], "{:d}", "Placebo \u2212 caffeine (ms)")
    a2.set_xlim(-24, 34)
    a2.axvline(0, color=GRAY, lw=0.8, ls=":")
    a2.set_title("(b) Paired view: almost all above 0", fontsize=8.3)
    fig.tight_layout(w_pad=2)
    return save(fig, "pairing")


# ------------------------------------------------------------------ Part 9
def power():
    s = 1.0
    crit = 1.645 * s
    fig, ax = plt.subplots(figsize=(6.0, 2.1))
    x = np.linspace(-3.6, 6.4, 700)
    ax.plot(x, norm.pdf(x, 0, s), color=NAVY, lw=1.3)
    ax.plot(x, norm.pdf(x, 2.5, s), color=GREEN, lw=1.3)
    xx = np.linspace(crit, 6.4, 300)
    ax.fill_between(xx, 0, norm.pdf(xx, 2.5, s), color="#BFE3CC", lw=0)
    xx = np.linspace(-3.6, crit, 300)
    ax.fill_between(xx, 0, norm.pdf(xx, 2.5, s), color="#F6DCC7", lw=0, alpha=0.9)
    xx = np.linspace(crit, 6.4, 300)
    ax.fill_between(xx, 0, norm.pdf(xx, 0, s), color=BLUE, lw=0, alpha=0.75)
    ax.axvline(crit, color=RED, lw=1, ls="--")
    top = norm.pdf(0)
    ax.text(crit + 0.08, top * 1.12, "reject $H_0$ to the right of this line", fontsize=7.8, color=RED)
    ax.text(0, top * 1.03, "if $H_0$ is true ($\\mu = \\mu_0$)", ha="center", fontsize=7.8, color=NAVY)
    ax.text(3.3, top * 0.93, "if the true mean is $\\mu_a$", ha="left", fontsize=7.8, color=GREEN)
    ax.annotate("power", xy=(2.9, top * 0.45), xytext=(4.6, top * 0.62), fontsize=8, ha="center",
                arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.7))
    ax.annotate("$\\alpha$", xy=(1.95, top * 0.04), xytext=(2.9, top * 0.15), fontsize=8.5, ha="center",
                arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.7))
    ax.annotate("P(Type II error)", xy=(1.1, top * 0.3), xytext=(-1.9, top * 0.62), fontsize=8, ha="center",
                arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.7))
    ax.set_ylim(0, top * 1.28)
    ax.set_xlim(-3.6, 6.4)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xticks([0, 2.5])
    ax.set_xticklabels(["$\\mu_0$", "$\\mu_a$"], fontsize=8.5)
    ax.set_xlabel("$\\bar{x}$", fontsize=8.5)
    fig.tight_layout()
    return save(fig, "power")


# ------------------------------------------------------------------ answers
def wait_ans():
    fig, ax = plt.subplots(figsize=(3.2, 1.3))
    m = dotplot(ax, D.WAIT, 0.5, ms=5.2)
    dot_axes(ax, m + 1.3, [3, 4, 5, 6, 7, 8, 9], "{:d}", "Wait time (minutes)")
    ax.set_xlim(2.8, 8.8)
    fig.tight_layout()
    return save(fig, "wait_ans")


def phone_ans():
    fig, ax = plt.subplots(figsize=(3.2, 1.3))
    m = dotplot(ax, D.PHONE, 0.25, ms=5.2)
    dot_axes(ax, m + 1.3, [6, 7, 8, 9, 10, 11, 12], "{:d}", "Battery life (hours)")
    ax.set_xlim(5.6, 12.2)
    fig.tight_layout()
    return save(fig, "phone_ans")


def main():
    tdists()
    tstar()
    normcheck()
    sleep()
    me_n()
    tshade("chips", 35, -2.18, "left", "P-value \u2248 0.018", (-2.55, 0.06, -3.0, 0.55),
           ticks=[-2.18, 0], title="$t$ distribution, df = 35")
    tshade("coffee_p", 7, -1.73, "two", "each tail \u2248 0.063", (-2.2, 0.12, -3.0, 0.6),
           title="$t$ distribution, df = 7")
    coffee()
    caffeine()
    books()
    diff_cases()
    tshade("fert", 37.66, 2.11, "right", "P-value \u2248 0.021", (2.45, 0.06, 3.0, 0.55),
           ticks=[0, 2.11], title="$t$ distribution, df = 37.66")
    batteries()
    pairing()
    power()
    wait_ans()
    phone_ans()


if __name__ == "__main__":
    main()
    print("figures done")
