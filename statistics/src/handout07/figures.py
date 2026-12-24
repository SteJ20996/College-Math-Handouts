"""All figures for Statistics Handout 7 (Sampling Distributions). Run: python3 figures.py"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle
from lib import FIGDIR


BLUE = "#2E6DA4"
NAVY = "#1F3A5F"
ORANGE = "#D9822B"
GREEN = "#4E9A6A"
LIGHT = "#E8F0F8"
PEACH = "#FBEFE7"
LGREEN = "#E9F5EE"
GRAY = "#777777"
LGRAY = "#D5D5D5"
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


def blank(w, h, xlim=(0, 1), ylim=(0, 1)):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("auto")
    ax.axis("off")
    return fig, ax


def bx(ax, x, y, text, w=0.2, h=0.2, fc=LIGHT, ec=NAVY, fs=8.5, bold=False):
    p = FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.01,rounding_size=0.025",
                       fc=fc, ec=ec, lw=1.0)
    ax.add_patch(p)
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color="#1a1a1a",
            fontweight="bold" if bold else "normal", linespacing=1.2)
    return (x, y, w, h)


# ------------------------------------------------------------------ trees
from scipy.stats import binom, norm
from math import sqrt


def phist(ax, xs, ps, hl=None, color=BLUE, hcolor=ORANGE, labels=True, fmt="{:.3g}", width=0.8, fs=7.8,
          ylabel="Probability"):
    """Probability histogram: bars of width `width` centered on each value."""
    xs = list(xs)
    cols = [hcolor if (hl is not None and hl(x)) else color for x in xs]
    ax.bar(xs, ps, width=width, color=cols, edgecolor="white", lw=0.8)
    if labels:
        for x, p in zip(xs, ps):
            ax.text(x, p + max(ps) * 0.025, fmt.format(p), ha="center", va="bottom", fontsize=fs)
    ax.set_xticks(xs)
    ax.set_ylabel(ylabel)
    ax.set_ylim(0, max(ps) * 1.18)



def normal_shade(name, mu, sd, lo, hi, xlabel, marks, lab=None, lab_xy=None, w=4.4, h=2.1, zline=None):
    fig, ax = plt.subplots(figsize=(w, h))
    x = np.linspace(mu - 3.6 * sd, mu + 3.6 * sd, 500)
    y = norm.pdf(x, mu, sd)
    ax.plot(x, y, color=NAVY, lw=1.3)
    xs = x[(x >= lo) & (x <= hi)]
    ax.fill_between(xs, 0, norm.pdf(xs, mu, sd), color=SHADE)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_ylim(0, max(y) * 1.15)
    ax.set_xticks([m for m, _ in marks])
    ax.set_xticklabels([t for _, t in marks])
    ax.set_xlabel(xlabel)
    if lab:
        ax.annotate(lab, xy=lab_xy[0], xytext=lab_xy[1], fontsize=8.5, ha="center",
                    arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.8))
    if zline is not None:
        ax.axvline(zline, color=RED, lw=1, ls="--")
    fig.tight_layout()
    return save(fig, name)



import data7 as D


def mstr(v):
    return str(v).replace("-", "\u2212")


def dotplot(ax, values, step, hl=None, color=BLUE, hcolor=ORANGE, ms=3.6, ystep=1.0):
    vals = np.round(np.asarray(values) / step).astype(int)
    uniq, cnt = np.unique(vals, return_counts=True)
    for u, c in zip(uniq, cnt):
        x = u * step
        col = hcolor if (hl is not None and hl(x)) else color
        ax.plot([x] * c, np.arange(1, c + 1) * ystep, "o", ms=ms, color=col, mec="white", mew=0.3)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_ylim(0, (cnt.max() + 1.2) * ystep)


# ------------------------------------------------------------------ Part 1
def popsample():
    fig, ax = blank(6.6, 2.45, xlim=(0, 1.03), ylim=(0, 1.12))
    bx(ax, 0.16, 0.5, "POPULATION\n(everyone we want\nto know about)\n\nparameter\n$p$,  $\\mu$,  $\\sigma$",
       w=0.27, h=0.84, fc=LIGHT, fs=8.6)
    for i, (y, t) in enumerate([(0.83, "Sample 1"), (0.5, "Sample 2"), (0.17, "Sample 3")]):
        bx(ax, 0.55, y, t, w=0.17, h=0.2, fc=LGREEN, ec=GREEN, fs=8.5)
        ax.annotate("", xy=(0.46, y), xytext=(0.3, 0.5), arrowprops=dict(arrowstyle="->", color=GRAY, lw=1))
        st = ["$\\hat{p}$ = 0.42,  $\\bar{x}$ = 27.1", "$\\hat{p}$ = 0.36,  $\\bar{x}$ = 25.8",
              "$\\hat{p}$ = 0.45,  $\\bar{x}$ = 28.4"][i]
        bx(ax, 0.86, y, st, w=0.27, h=0.2, fc=PEACH, ec=RED, fs=8.5)
        ax.annotate("", xy=(0.72, y), xytext=(0.64, y), arrowprops=dict(arrowstyle="->", color=GRAY, lw=1))
    ax.text(0.55, 1.0, "random samples", ha="center", fontsize=8, color=GREEN)
    ax.text(0.86, 1.0, "statistics (they change\nfrom sample to sample)", ha="center", va="bottom", fontsize=8,
            color=RED)
    return save(fig, "popsample")


# ------------------------------------------------------------------ Part 2
BOOK_MEANS = [3, 4, 5, 6, 5, 6, 7, 7, 8, 9]


def books_dot():
    fig, ax = plt.subplots(figsize=(3.4, 1.7))
    dotplot(ax, BOOK_MEANS, 1, ms=8)
    ax.axvline(6, color=RED, lw=1, ls="--")
    ax.text(6.12, 2.7, r"$\mu$ = 6", color=RED, fontsize=8.5)
    ax.set_xticks(range(2, 11))
    ax.set_xlim(1.5, 10.5)
    ax.set_ylim(0, 3.4)
    ax.set_xlabel(r"Sample mean $\bar{x}$ (books)")
    fig.tight_layout()
    return save(fig, "books_dot")


def three_dists():
    fig, axs = plt.subplots(1, 3, figsize=(6.6, 3.1))
    bins = np.arange(0, 130, 6)
    axs[0].hist(D.POP3, bins=bins, color=BLUE, ec="white", lw=0.5)
    axs[0].set_title("(a) Population: 2,000 students")
    axs[0].set_xlabel("Minutes of homework")
    axs[1].hist(D.SAMP3, bins=bins, color=GREEN, ec="white", lw=0.5)
    axs[1].set_title("(b) Data in one sample of 20")
    axs[1].set_xlabel("Minutes of homework")
    axs[1].set_yticks([0, 2, 4, 6])
    axs[2].hist(D.MEANS3, bins=np.arange(0, 130, 2), color=RED, ec="white", lw=0.4)
    axs[2].set_title(r"(c) 500 values of $\bar{x}$ ($n$ = 20)")
    axs[2].set_xlabel(r"Sample mean $\bar{x}$ (minutes)")
    for a in axs:
        a.set_xlim(0, 125)
        a.set_xticks([0, 30, 60, 90, 120])
        a.set_ylabel("Count")
        a.title.set_fontsize(8.6)
    fig.tight_layout()
    return save(fig, "three_dists")


def sim22():
    fig, ax = plt.subplots(figsize=(3.7, 2.35))
    dotplot(ax, D.SIM22, 0.02, hl=lambda x: x >= 0.44 - 1e-9, ms=3.0)
    ax.set_xticks(np.arange(0.10, 0.51, 0.10))
    ax.set_xticklabels([f"{v:.1f}" for v in np.arange(0.10, 0.51, 0.10)])
    ax.set_xlim(0.09, 0.51)
    ax.set_xlabel(r"Sample proportion $\hat{p}$ ($n$ = 50)")
    ax.annotate("orange dots:\n$\\hat{p}$ \u2265 0.44\n(5 of 200)", xy=(0.448, 2.3), xytext=(0.45, 13),
                fontsize=8.6, ha="center", color=RED, arrowprops=dict(arrowstyle="->", color=RED, lw=0.8))
    fig.tight_layout()
    return save(fig, "sim22")


# ------------------------------------------------------------------ Part 3
def bullseye():
    fig, axs = plt.subplots(1, 4, figsize=(6.6, 1.95))
    r = np.random.default_rng(11)
    cases = [("Low bias,\nlow variability", 0, 0, 0.08), ("Low bias,\nhigh variability", 0, 0, 0.3),
             ("High bias,\nlow variability", 0.45, 0.35, 0.08), ("High bias,\nhigh variability", 0.4, -0.35, 0.3)]
    for ax, (t, cx, cy, sd) in zip(axs, cases):
        for rad, c in [(1, "#F6F6F6"), (0.7, LIGHT), (0.4, "#CFE0F0"), (0.12, RED)]:
            ax.add_patch(Circle((0, 0), rad, fc=c, ec=GRAY, lw=0.6))
        pts = r.normal(0, sd, (14, 2)) + [cx, cy]
        ax.plot(pts[:, 0], pts[:, 1], "o", ms=3.3, color=NAVY)
        ax.set_xlim(-1.08, 1.08)
        ax.set_ylim(-1.08, 1.08)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(t, fontsize=8.4, fontweight="bold")
    fig.tight_layout()
    return save(fig, "bullseye")


def ranges():
    fig, ax = plt.subplots(figsize=(3.3, 2.1))
    phist(ax, [2, 4, 6, 8], [0.4, 0.3, 0.2, 0.1], fmt="{:.1f}", width=1.2)
    ax.axvline(8, color=RED, lw=1, ls="--", zorder=0)
    ax.text(8.0, 0.535, "population range = 8", color=RED, fontsize=8, ha="center", va="bottom")
    ax.plot([4], [0.0], marker="^", ms=9, color=GREEN, clip_on=False)
    ax.annotate("mean of the sample\nranges = 4", xy=(4.15, 0.02), xytext=(4.9, 0.42), color=GREEN, fontsize=8,
                ha="left", arrowprops=dict(arrowstyle="->", color=GREEN, lw=0.8))
    ax.set_xlim(0.8, 9.6)
    ax.set_ylim(0, 0.53)
    ax.set_yticks([0, 0.1, 0.2, 0.3, 0.4])
    ax.set_xlabel("Sample range (books)")
    fig.tight_layout()
    return save(fig, "ranges")


def sim32():
    fig, axs = plt.subplots(2, 1, figsize=(3.7, 2.9), sharex=True)
    bins = np.arange(0.06, 0.78, 0.04)
    axs[0].hist(D.SIM32_25, bins=bins, color=BLUE, ec="white", lw=0.5)
    axs[1].hist(D.SIM32_100, bins=bins, color=GREEN, ec="white", lw=0.5)
    axs[0].set_title(r"$n$ = 25", fontsize=8.8, loc="left")
    axs[1].set_title(r"$n$ = 100", fontsize=8.8, loc="left")
    for a in axs:
        a.axvline(0.40, color=RED, lw=1, ls="--")
        a.set_ylabel("Count")
        a.set_ylim(0, 62)
    axs[0].text(0.41, 52, "$p$ = 0.40", color=RED, fontsize=8)
    axs[1].set_xticks(np.arange(0.1, 0.75, 0.1))
    axs[1].set_xticklabels([f"{v:.1f}" for v in np.arange(0.1, 0.75, 0.1)])
    axs[1].set_xlim(0.1, 0.74)
    axs[1].set_xlabel(r"Sample proportion $\hat{p}$")
    fig.tight_layout()
    return save(fig, "sim32")


def estimators():
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 1.75), sharex=True, sharey=True)
    bins = np.arange(3, 26, 1)
    for ax, v, name, col in ((axs[0], D.EST_MEAN, "Sample mean", BLUE), (axs[1], D.EST_SHORT, "Shortcut", GREEN)):
        ax.hist(v, bins=bins, color=col, ec="white", lw=0.4)
        ax.axvline(9, color=RED, lw=1.1, ls="--")
        ax.set_title(name, fontsize=8.8)
        ax.set_xticks([3, 6, 9, 12, 15, 18, 21, 24])
        ax.set_xlim(2, 25)
        ax.set_ylim(0, 235)
        ax.set_xlabel("Estimate (minutes)", fontsize=8)
        ax.text(8.6, 228, r"$\mu$ = 9", color=RED, fontsize=8, va="top", ha="right")
        ax.text(24.8, 165, f"mean of the\n1,000 values:\n{v.mean():.2f}", fontsize=8, va="center", ha="right")
    axs[0].set_ylabel("Count", fontsize=8)
    fig.tight_layout()
    return save(fig, "estimators")


# ------------------------------------------------------------------ Part 4
def phat_bars(ax, n, p, color=BLUE, lo=0, hi=None):
    k = np.arange(0, n + 1)
    pr = binom.pmf(k, n, p)
    keep = (k / n >= lo) & (k / n <= (hi if hi is not None else 1))
    ax.bar(k[keep] / n, pr[keep], width=0.8 / n, color=color, ec="white", lw=0.3)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)


def phat_shapes():
    fig, axs = plt.subplots(1, 2, figsize=(6.2, 2.0))
    phat_bars(axs[0], 20, 0.1, hi=0.45)
    phat_bars(axs[1], 200, 0.1, color=GREEN, lo=0.02, hi=0.2)
    axs[0].set_title(r"$n$ = 20:  $np$ = 2, skewed right", fontsize=8.8)
    axs[1].set_title(r"$n$ = 200:  $np$ = 20, approximately normal", fontsize=8.8)
    axs[0].set_xticks([0, 0.1, 0.2, 0.3, 0.4])
    axs[1].set_xticks([0.04, 0.07, 0.10, 0.13, 0.16])
    for a in axs:
        a.set_xlabel(r"Sample proportion $\hat{p}$  ($p$ = 0.10)")
    fig.tight_layout()
    return save(fig, "phat_shapes")


def chips42():
    fig, ax = plt.subplots(figsize=(3.4, 2.0))
    phat_bars(ax, 100, 0.04, hi=0.13)
    ax.set_xticks([0, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12])
    ax.set_xticklabels(["0", "0.02", "0.04", "0.06", "0.08", "0.10", "0.12"], fontsize=7.5)
    ax.set_xlabel(r"$\hat{p}$ ($n$ = 100, $p$ = 0.04)")
    fig.tight_layout()
    return save(fig, "chips42")


# ------------------------------------------------------------------ Part 6 and 7
def xbar_normal():
    fig, ax = plt.subplots(figsize=(5.2, 2.3))
    x = np.linspace(57, 72, 600)
    for sd, c, lab in [(2.5, BLUE, "population (one woman): SD 2.5"), (1.25, GREEN, r"$\bar{x}$, $n$ = 4: SD 1.25"),
                       (0.5, RED, r"$\bar{x}$, $n$ = 25: SD 0.5")]:
        ax.plot(x, norm.pdf(x, 64.5, sd), color=c, lw=1.4, label=lab)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xticks(range(58, 72, 2))
    ax.set_xlabel("Height (inches)")
    ax.legend(fontsize=7.8, frameon=False, loc="upper left")
    ax.set_ylim(0, 0.95)
    fig.tight_layout()
    return save(fig, "xbar_normal")


def heights61():
    fig, axs = plt.subplots(1, 2, figsize=(4.7, 1.85))
    for ax, sd, t in [(axs[0], 2.5, "(a) One woman: SD 2.5"),
                      (axs[1], 2.5 / sqrt(10), r"(b) Mean of 10: SD $\approx$ 0.79")]:
        x = np.linspace(57, 72, 600)
        ax.plot(x, norm.pdf(x, 64.5, sd), color=NAVY, lw=1.3)
        xs = x[x >= 66]
        ax.fill_between(xs, 0, norm.pdf(xs, 64.5, sd), color=SHADE)
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.set_xticks([58, 62, 66, 70])
        ax.set_xticklabels(["58", "62", "66", "70"], fontsize=8)
        ax.set_title(t, fontsize=8.8)
        ax.set_xlabel("Height (inches)")
    axs[0].text(68.6, 0.06, "0.2743", fontsize=8.3)
    axs[1].annotate("0.0287", xy=(66.25, 0.02), xytext=(68.3, 0.2), fontsize=8.3,
                    arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.8))
    fig.tight_layout()
    return save(fig, "heights61")


def clt():
    fig, axs = plt.subplots(1, 5, figsize=(6.8, 2.9))
    x = np.linspace(0, 20, 400)
    axs[0].fill_between(x, 0, 0.25 * np.exp(-x / 4), color=SHADE, ec=NAVY, lw=1)
    axs[0].set_title("Population\n(strongly skewed)", fontsize=8.2)
    axs[0].set_xlim(0, 18)
    for ax, n in zip(axs[1:], (2, 5, 10, 30)):
        a = D.CLT[n]
        hi = 4 + 4.2 * 4 / sqrt(n)
        lo = max(0, 4 - 3.6 * 4 / sqrt(n))
        ax.hist(a, bins=np.linspace(lo if n > 2 else 0, hi, 26), density=True, color=BLUE, ec="white", lw=0.3)
        xx = np.linspace(lo, hi, 300)
        if n >= 10:
            ax.plot(xx, norm.pdf(xx, 4, 4 / sqrt(n)), color=RED, lw=1.1)
        ax.set_title(f"$\\bar{{x}}$,  $n$ = {n}", fontsize=8.4)
        ax.set_xlim(lo if n > 2 else 0, hi)
    for ax in axs:
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.tick_params(labelsize=7.4)
    fig.tight_layout(w_pad=0.6)
    return save(fig, "clt")


def ans_cards():
    fig, ax = plt.subplots(figsize=(3.0, 1.5))
    dotplot(ax, [2, 3, 4, 4, 5, 6], 1, ms=8)
    ax.axvline(4, color=RED, lw=1, ls="--")
    ax.text(4.1, 2.5, r"$\mu$ = 4", color=RED, fontsize=8.5)
    ax.set_xticks(range(1, 8))
    ax.set_xlim(0.5, 7.5)
    ax.set_ylim(0, 3.2)
    ax.set_xlabel(r"Sample mean $\bar{x}$")
    fig.tight_layout()
    return save(fig, "ans_cards")


def nshade(name, mu, sd, lo, hi, xlabel, ticks, fmt, lab, lab_xy, w=3.3, h=1.85, fs=7.6):
    marks = [(t, mstr(fmt.format(t))) for t in ticks]
    fig, ax = plt.subplots(figsize=(w, h))
    x = np.linspace(mu - 3.7 * sd, mu + 3.7 * sd, 500)
    y = norm.pdf(x, mu, sd)
    ax.plot(x, y, color=NAVY, lw=1.3)
    xs = x[(x >= lo) & (x <= hi)]
    ax.fill_between(xs, 0, norm.pdf(xs, mu, sd), color=SHADE)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_ylim(0, max(y) * 1.15)
    ax.set_xlim(x[0], x[-1])
    ax.set_xticks([m for m, _ in marks])
    ax.set_xticklabels([t for _, t in marks], fontsize=fs)
    ax.set_xlabel(xlabel)
    ax.annotate(lab, xy=(lab_xy[0], max(y) * lab_xy[1]), xytext=(lab_xy[2], max(y) * lab_xy[3]), fontsize=8.2,
                ha="center", arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.8))
    fig.tight_layout()
    return save(fig, name)


def diff_props():
    sa, sb = sqrt(.52 * .48 / 300), sqrt(.44 * .56 / 250)
    sd = sqrt(sa ** 2 + sb ** 2)
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 1.25), sharey=True)
    x = np.linspace(.32, .64, 500)
    axs[0].plot(x, norm.pdf(x, .52, sa), color=BLUE, lw=1.4)
    axs[0].plot(x, norm.pdf(x, .44, sb), color=GREEN, lw=1.4)
    axs[0].text(.555, 11.0, r"$\hat{p}_A$: SD 0.029", color=BLUE, fontsize=7.8)
    axs[0].text(.325, 11.0, r"$\hat{p}_B$: SD 0.031", color=GREEN, fontsize=7.8)
    axs[0].set_xticks([.36, .40, .44, .48, .52, .56, .60])
    axs[0].set_title("(a) Each sample proportion", fontsize=8.6)
    x2 = np.linspace(-.08, .24, 500)
    axs[1].plot(x2, norm.pdf(x2, .08, sd), color=RED, lw=1.4)
    axs[1].text(.14, 6.0, r"$\hat{p}_A - \hat{p}_B$" + "\nSD 0.043", color=RED, fontsize=7.8)
    axs[1].set_xticks([-.04, 0, .04, .08, .12, .16, .20])
    axs[1].set_title("(b) The difference", fontsize=8.6)
    for ax in axs:
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.tick_params(labelsize=7.6)
        ax.set_xticklabels([mstr("{:.2f}".format(t)) for t in ax.get_xticks()])
    fig.tight_layout()
    return save(fig, "diff_props")


def main():
    popsample()
    books_dot()
    three_dists()
    sim22()
    bullseye()
    ranges()
    sim32()
    estimators()
    phat_shapes()
    chips42()
    sd = sqrt(.35 * .65 / 200)
    nshade("ex51", .35, sd, -1, .30, r"$\hat{p}$", [.25, .30, .35, .40, .45], "{:.2f}",
           "area \u2248 0.069", (.29, .08, .262, .55))
    sd = sqrt(.6 * .4 / 500)
    nshade("ex52", .6, sd, -1, .55, r"$\hat{p}$", [.54, .56, .58, .60, .62, .64, .66], "{:.2f}",
           "area \u2248 0.011", (.548, .02, .556, .45))
    xbar_normal()
    heights61()
    sd = .15 / sqrt(5)
    nshade("ex62", 12.1, sd, -1, 12.0, r"$\bar{x}$ (ounces)", [11.9, 12.0, 12.1, 12.2, 12.3], "{:.1f}",
           "area \u2248 0.068", (11.97, .1, 11.93, .55))
    clt()
    sd = 4 / sqrt(50)
    nshade("ex71", 4, sd, 5, 99, r"$\bar{x}$ (minutes)", [2.5, 3, 3.5, 4, 4.5, 5, 5.5], "{:g}",
           "area \u2248 0.038", (5.15, .07, 5.45, .5))
    sd = 600 / sqrt(40)
    nshade("ex72", 3300, sd, 3500, 1e9, r"$\bar{x}$ (pounds)", [3100, 3200, 3300, 3400, 3500], "{:d}",
           "area \u2248 0.017", (3530, .05, 3560, .5))
    diff_props()
    sd = sqrt(.52 * .48 / 300 + .44 * .56 / 250)
    nshade("ex81", .08, sd, -1, 0, r"$\hat{p}_A - \hat{p}_B$", [-.05, 0, .05, .10, .15, .20], "{:.2f}",
           "area \u2248 0.030", (-0.012, .08, -0.05, .55))
    sd = sqrt(400 / 25 + 625 / 30)
    nshade("ex91", 10, sd, -99, 0, r"$\bar{x}_A - \bar{x}_B$ (grams)", [-10, -5, 0, 5, 10, 15, 20, 25, 30], "{:d}",
           "area \u2248 0.050", (-2.5, .08, -9, .55))
    ans_cards()


if __name__ == "__main__":
    main()
    print("figures done")
