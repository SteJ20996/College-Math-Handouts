"""All figures for Statistics Handout 6 (Random Variables). Run: python3 figures.py"""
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
def tree(name, levels, leaf_text, w=6.4, h=3.0, leaf_fs=8.2, branch_fs=8.6, hl=(), node_labels=True,
         leaf_head=None, col_x=None, leaf_x=None):
    """levels[k](path) -> list of (label, prob_text) for the branches leaving the node at `path`.
    leaf_text(path) -> text at the end of the branch. hl: set of leaf paths to color."""
    fig, ax = blank(w, h, xlim=(0, 1), ylim=(0, 1))
    paths = [()]
    for k in range(len(levels)):
        paths = [p + (lab,) for p in paths for lab, _ in levels[k](p)]
    nleaf = len(paths)
    ys = {p: 1 - (i + 0.5) / nleaf for i, p in enumerate(paths)}
    depth = len(levels)
    xs = col_x or [0.04 + 0.62 * k / depth for k in range(depth + 1)]

    def ypos(p):
        return np.mean([ys[q] for q in paths if q[:len(p)] == p])

    def on(q):
        return any(r[:len(q)] == q for r in hl)

    nodes = sorted({q[:k] for q in paths for k in range(1, depth + 1)}, key=len)
    ext = {(): (xs[0] - 0.008, xs[0] + 0.008)}
    fig.canvas.draw()
    rend = fig.canvas.get_renderer()
    inv = ax.transData.inverted()
    for q in nodes:
        x1, y1 = xs[len(q)], ypos(q)
        t = ax.text(x1, y1, q[-1], ha="center", va="center", fontsize=8.6, fontweight="bold",
                    color=ORANGE if on(q) else "#1a1a1a",
                    bbox=dict(fc=PEACH if on(q) else LIGHT, ec="none", pad=1.6))
        bb = t.get_window_extent(rend).transformed(inv)
        ext[q] = (bb.x0 - 0.012, bb.x1 + 0.012)
    for q in nodes:
        p = q[:-1]
        pr = dict(levels[len(p)](p))[q[-1]]
        x0, y0 = ext[p][1], ypos(p)
        x1, y1 = ext[q][0], ypos(q)
        ax.plot([x0, x1], [y0, y1], color=ORANGE if on(q) else NAVY, lw=1.6 if on(q) else 1.0, zorder=1)
        xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
        # put the label beside the branch (perpendicular offset in points), on the outer side
        (dx0, dy0), (dx1, dy1) = ax.transData.transform([(x0, y0), (x1, y1)])
        vx, vy = dx1 - dx0, dy1 - dy0
        nx, ny = -vy, vx
        if (ny < 0) != (y1 < y0):
            nx, ny = -nx, -ny
        nn = (nx ** 2 + ny ** 2) ** 0.5
        offp = 10 if nleaf <= 4 else 9
        ax.annotate(pr, (xm, ym), xytext=(offp * nx / nn, offp * ny / nn), textcoords="offset points",
                    ha="center", va="center", fontsize=branch_fs, color=BLUE, zorder=2)
    ax.plot([xs[0]], [ypos(())], "o", color=NAVY, ms=4)
    lx = leaf_x or (xs[-1] + 0.12)
    for p in paths:
        hit = p in hl
        ax.text(lx, ys[p], leaf_text(p), ha="left", va="center", fontsize=leaf_fs,
                color=RED if hit else "#222222", fontweight="bold" if hit else "normal")
    if leaf_head:
        ax.text(lx, 1.0, leaf_head, ha="left", va="bottom", fontsize=8.2, color=GRAY, style="italic")
    return save(fig, name)


def two_stage(name, first, second, leaf, hl=(), w=6.4, h=2.6, **kw):
    """first: [(label, prob)], second: {label: [(label2, prob)]}, leaf(path)->text"""
    return tree(name, [lambda p: first, lambda p: second[p[0]]], leaf, w=w, h=h, hl=hl, **kw)


def tree_coins():
    half = lambda p: [("H", r"$\frac{1}{2}$"), ("T", r"$\frac{1}{2}$")]
    hl = {p for p in [("H", "H", "T"), ("H", "T", "H"), ("T", "H", "H")]}
    return tree("tree_coins", [half, half, half], lambda p: "".join(p) + "    X = " + str(p.count("H")),
                w=5.0, h=3.6, hl=hl, col_x=[0.04, 0.22, 0.42, 0.62], leaf_x=0.84, leaf_head="Outcome",
                branch_fs=10.5)




# ------------------------------------------------------------------ new for Handout 6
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


def coins3():
    fig, ax = plt.subplots(figsize=(3.4, 2.3))
    phist(ax, [0, 1, 2, 3], [1 / 8, 3 / 8, 3 / 8, 1 / 8], labels=False)
    for x, t in zip([0, 1, 2, 3], ["1/8", "3/8", "3/8", "1/8"]):
        ax.text(x, [1, 3, 3, 1][x] / 8 + 0.01, t, ha="center", va="bottom", fontsize=8.5)
    ax.set_yticks([0, 0.125, 0.25, 0.375])
    ax.set_yticklabels(["0", "0.125", "0.25", "0.375"])
    ax.set_xlabel("X = number of heads")
    fig.tight_layout()
    return save(fig, "coins3")


CARS_X = [0, 1, 2, 3, 4]
CARS_P = [0.08, 0.32, 0.38, 0.15, 0.07]


def cars():
    fig, ax = plt.subplots(figsize=(3.5, 2.3))
    phist(ax, CARS_X, CARS_P, hl=lambda x: x >= 2, fmt="{:.2f}")
    ax.set_xlabel("X = number of cars")
    fig.tight_layout()
    return save(fig, "cars")


def cars_mean():
    fig, ax = plt.subplots(figsize=(4.6, 2.5))
    phist(ax, CARS_X, CARS_P, fmt="{:.2f}")
    ax.set_ylim(-0.07, 0.46)
    ax.axhline(0, color="#333333", lw=0.8)
    ax.plot([1.81], [-0.005], marker="^", markersize=13, color=RED, clip_on=False)
    ax.annotate(r"balance point $\mu_X = 1.81$", xy=(1.81, -0.03), xytext=(2.55, -0.055), fontsize=8.5,
                color=RED, va="center", arrowprops=dict(arrowstyle="-", color=RED, lw=0.8))
    ax.spines["bottom"].set_visible(False)
    ax.tick_params(axis="x", length=0)
    ax.set_yticks([0, 0.1, 0.2, 0.3, 0.4])
    ax.set_xlabel("X = number of cars")
    fig.tight_layout()
    return save(fig, "cars_mean")


def spread2():
    fig, axs = plt.subplots(1, 2, figsize=(6.2, 2.2), sharey=True)
    phist(axs[0], [1, 2, 3, 4, 5], [0, 0.2, 0.6, 0.2, 0], fmt="{:.1f}")
    phist(axs[1], [1, 2, 3, 4, 5], [0.3, 0.1, 0.2, 0.1, 0.3], fmt="{:.1f}", color=GREEN)
    axs[1].set_ylim(0, 0.72)
    axs[0].set_title(r"Distribution A: $\mu = 3$, $\sigma \approx 0.63$")
    axs[1].set_title(r"Distribution B: $\mu = 3$, $\sigma \approx 1.61$")
    for a in axs:
        a.set_xlabel("Value")
    axs[1].set_ylabel("")
    for a in axs:
        for t in a.texts:
            if t.get_text() == "0.0":
                t.set_visible(False)
    fig.tight_layout()
    return save(fig, "spread2")


def uniform():
    fig, ax = plt.subplots(figsize=(4.4, 2.0))
    ax.fill_between([0, 5], 0, 0.2, color=LIGHT, ec=NAVY, lw=1.0)
    ax.fill_between([1.5, 4], 0, 0.2, color=SHADE, ec=NAVY, lw=1.0)
    ax.text(2.75, 0.1, "area = 2.5 \u00d7 0.2\n= 0.5", ha="center", va="center", fontsize=8.5)
    ax.set_xlim(-0.5, 5.5)
    ax.set_ylim(0, 0.3)
    ax.set_xticks([0, 1, 1.5, 2, 3, 4, 5])
    ax.set_xticklabels(["0", "1", "1.5", "2", "3", "4", "5"])
    ax.set_yticks([0, 0.2])
    ax.set_ylabel("Height")
    ax.set_xlabel("X = random number")
    fig.tight_layout()
    return save(fig, "uniform")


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


def tours():
    xs = [2, 3, 4, 5, 6]
    ps = [0.10, 0.20, 0.35, 0.25, 0.10]
    fig, axs = plt.subplots(1, 2, figsize=(6.4, 2.3), sharey=True)
    phist(axs[0], xs, ps, fmt="{:.2f}")
    axs[0].set_xlabel("X = number of passengers")
    phist(axs[1], [40 * x - 90 for x in xs], ps, fmt="{:.2f}", color=GREEN, width=32)
    axs[1].set_xlabel("V = 40X \u2212 90 = profit (dollars)")
    axs[1].set_ylabel("")
    axs[0].set_title(r"$\mu_X = 4.05$, $\sigma_X \approx 1.12$")
    axs[1].set_title(r"$\mu_V = 72$, $\sigma_V \approx 44.68$")
    fig.tight_layout()
    return save(fig, "tours")


def coinsum():
    fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.0), sharey=True,
                            gridspec_kw={"width_ratios": [2, 2, 3]})
    phist(axs[0], [0, 1], [0.5, 0.5], fmt="{:.2f}", width=0.6)
    phist(axs[1], [0, 1], [0.5, 0.5], fmt="{:.2f}", width=0.6)
    phist(axs[2], [0, 1, 2], [0.25, 0.5, 0.25], fmt="{:.2f}", color=GREEN, width=0.6)
    axs[0].set_title(r"$X$: dime, $\sigma^2 = 0.25$")
    axs[1].set_title(r"$Y$: nickel, $\sigma^2 = 0.25$")
    axs[2].set_title(r"$X + Y$: $\sigma^2 = 0.5$")
    for a in axs:
        a.set_ylim(0, 0.62)
        a.set_xlim(a.get_xlim()[0] - 0.3, a.get_xlim()[1] + 0.3)
    axs[0].set_xlabel("heads on dime")
    axs[1].set_xlabel("heads on nickel")
    axs[2].set_xlabel("total heads")
    axs[1].set_ylabel("")
    axs[2].set_ylabel("")
    fig.tight_layout()
    return save(fig, "coinsum")


def bins():
    fig, ax = blank(7.0, 1.35, xlim=(-0.01, 1.01))
    items = [("B  Binary", "Each trial is a\nsuccess or a\nfailure"),
             ("I  Independent", "One trial does\nnot change the\nchance of another"),
             ("N  Number", "The number of\ntrials n is fixed\nin advance"),
             ("S  Same p", "Every trial has\nthe same success\nprobability p")]
    xs = [0.12, 0.373, 0.627, 0.88]
    for (t, d), x in zip(items, xs):
        bx(ax, x, 0.5, "", w=0.23, h=0.92)
        ax.text(x, 0.83, t, ha="center", va="center", fontsize=9.5, fontweight="bold", color=NAVY)
        ax.text(x, 0.38, d, ha="center", va="center", fontsize=8, linespacing=1.25)
    return save(fig, "bins")


def arrange():
    from itertools import combinations
    combos = list(combinations(range(5), 2))
    fig, ax = blank(6.6, 1.9, xlim=(0, 1), ylim=(0, 1))
    for i, c in enumerate(combos):
        col, row = i % 5, i // 5
        x0 = 0.02 + col * 0.198
        y0 = 0.58 - row * 0.5
        for j in range(5):
            s = j in c
            ax.add_patch(Rectangle((x0 + j * 0.034, y0), 0.03, 0.3, fc=ORANGE if s else LIGHT, ec=NAVY, lw=0.7))
            ax.text(x0 + j * 0.034 + 0.015, y0 + 0.15, "C" if s else "W", ha="center", va="center", fontsize=7.5,
                    color="white" if s else NAVY, fontweight="bold")
        ax.text(x0 + 0.085, y0 - 0.07, f"({i + 1})", ha="center", va="center", fontsize=7.5, color=GRAY)
    return save(fig, "arrange")


def binshapes():
    fig, axs = plt.subplots(1, 3, figsize=(6.6, 2.1), sharey=True)
    k = np.arange(11)
    for a, p, c in zip(axs, [0.2, 0.5, 0.8], [BLUE, GREEN, ORANGE]):
        phist(a, k, binom.pmf(k, 10, p), labels=False, color=c)
        a.set_title(f"n = 10, p = {p}")
        a.set_xlabel("x")
        a.set_ylim(0, 0.34)
        a.set_xticks([0, 2, 4, 6, 8, 10])
    axs[0].text(5.2, 0.27, "skewed right", fontsize=8)
    axs[1].text(5, 0.30, "symmetric", fontsize=8, ha="center")
    axs[2].text(4.8, 0.27, "skewed left", fontsize=8, ha="right")
    for a in axs[1:]:
        a.set_ylabel("")
    fig.tight_layout()
    return save(fig, "binshapes")


def ex81():
    k = np.arange(0, 16)
    fig, ax = plt.subplots(figsize=(3.5, 2.2))
    phist(ax, k, binom.pmf(k, 20, 0.25), hl=lambda x: 4 <= x <= 7, labels=False)
    ax.set_xlabel("X = number correct (out of 20)", fontsize=8.5)
    ax.set_xticks([0, 2, 4, 6, 8, 10, 12, 14])
    ax.tick_params(labelsize=7.5)
    ax.text(8.6, 0.19, "orange bars:\n4 \u2264 X \u2264 7", color=RED, fontsize=8)
    ax.set_ylim(0, 0.24)
    fig.tight_layout()
    return save(fig, "ex81")


def normapprox():
    n, p = 500, 0.6
    k = np.arange(255, 346)
    mu, sd = n * p, sqrt(n * p * (1 - p))
    fig, ax = plt.subplots(figsize=(5.4, 2.4))
    ax.bar(k, binom.pmf(k, n, p), width=1.0, color=LIGHT, edgecolor=BLUE, lw=0.5, label="binomial, n = 500, p = 0.6")
    x = np.linspace(255, 345, 400)
    ax.plot(x, norm.pdf(x, mu, sd), color=RED, lw=1.4, label=r"normal, $\mu = 300$, $\sigma \approx 10.95$")
    ax.set_xlabel("X = number who say yes")
    ax.set_ylabel("Probability")
    ax.legend(frameon=False, fontsize=7.8, loc="upper right")
    ax.set_ylim(0, 0.05)
    fig.tight_layout()
    return save(fig, "normapprox")


def geomhist(name, p, kmax, hl=None, mean=None, xlabel="X = trial number of the first success", w=5.4,
             note=None):
    k = np.arange(1, kmax + 1)
    fig, ax = plt.subplots(figsize=(w, 2.3))
    phist(ax, k, (1 - p) ** (k - 1) * p, hl=hl, labels=False)
    ax.set_xlabel(xlabel)
    if mean:
        ax.axvline(mean, color=RED, lw=1.1, ls="--")
        ax.text(mean + 0.3, p * 0.95, rf"$\mu_X = {mean:g}$", color=RED, fontsize=8.5)
    if note:
        ax.text(*note, color=RED, fontsize=8.5)
    ax.set_xticks(k[::2] if kmax > 12 else k)
    fig.tight_layout()
    return save(fig, name)


def which_model():
    fig, ax = blank(6.6, 3.0)
    bx(ax, 0.5, 0.87, "Is each trial a success or failure, with trials independent\n"
                      "and the same success probability p on every trial?", w=0.74, h=0.2, fs=8.6)
    bx(ax, 0.3, 0.53, "Is the number of trials n\nfixed in advance?", w=0.34, h=0.17, fs=8.6)
    bx(ax, 0.82, 0.53, "Not binomial or\ngeometric. Use other\nprobability rules.", w=0.3, h=0.22, fs=8.4,
       fc=PEACH, ec=RED)
    bx(ax, 0.18, 0.14, "Binomial\nX = number of successes\nin n trials", w=0.32, h=0.22, fs=8.2, fc=LGREEN, ec=GREEN)
    bx(ax, 0.58, 0.14, "Geometric\nX = trial number of the\nfirst success", w=0.32, h=0.22, fs=8.2, fc=LGREEN, ec=GREEN)
    arr = dict(arrowstyle="-|>", color=NAVY, lw=1.0, mutation_scale=9)
    ax.annotate("", xy=(0.3, 0.62), xytext=(0.38, 0.77), arrowprops=arr)
    ax.annotate("", xy=(0.82, 0.645), xytext=(0.66, 0.77), arrowprops=arr)
    ax.text(0.27, 0.69, "yes", fontsize=8.5, color=GREEN, fontweight="bold")
    ax.text(0.76, 0.71, "no", fontsize=8.5, color=RED, fontweight="bold")
    ax.annotate("", xy=(0.18, 0.255), xytext=(0.24, 0.44), arrowprops=arr)
    ax.annotate("", xy=(0.46, 0.255), xytext=(0.36, 0.44), arrowprops=arr)
    ax.text(0.12, 0.34, "yes", fontsize=8.5, color=GREEN, fontweight="bold")
    ax.text(0.48, 0.30, "no: count trials until\nthe first success", fontsize=8, color=NAVY, va="center")
    return save(fig, "which_model")


def temps():
    import numpy as np
    fig, ax = plt.subplots(figsize=(3.6, 1.9))
    xs = np.linspace(9.5, 30.5, 300)
    ax.plot(xs, np.exp(-0.5 * ((xs - 20) / 3) ** 2), color=NAVY, lw=1.4)
    ax.axvline(20, color=ORANGE, ls="--", lw=1)
    ax.set_xlim(9.5, 30.5)
    ax.set_ylim(0, 1.12)
    ax.set_yticks([])
    for sp in ("left", "right"):
        ax.spines[sp].set_visible(False)
    cs = [11, 14, 17, 20, 23, 26, 29]
    ax.set_xticks(cs)
    ax.set_xticklabels([str(c) for c in cs], fontsize=7.5)
    ax.set_xlabel("C (\u00b0C)", fontsize=8)
    top = ax.twiny()
    top.set_xlim(ax.get_xlim())
    top.set_xticks(cs)
    top.set_xticklabels([f"{32 + 1.8 * c:g}" for c in cs], fontsize=7.5)
    top.set_xlabel("F (\u00b0F)", fontsize=8)
    for sp in ("left", "right"):
        top.spines[sp].set_visible(False)
    fig.tight_layout()
    return save(fig, "temps")


def ans_13():
    fig, ax = plt.subplots(figsize=(3.6, 2.1))
    xs = list(range(2, 9))
    cnt = [1, 2, 3, 4, 3, 2, 1]
    phist(ax, xs, [c / 16 for c in cnt], labels=False)
    for x, c in zip(xs, cnt):
        ax.text(x, c / 16 + 0.006, f"{c}/16", ha="center", va="bottom", fontsize=7.5)
    ax.set_xlabel("X = sum of two 4-sided dice")
    ax.set_ylim(0, 0.32)
    fig.tight_layout()
    return save(fig, "ans_13")


def tri(name, shade=None, w=3.2, h=1.9, labels=True):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.plot([0, 1, 2], [0, 1, 0], color=NAVY, lw=1.3)
    ax.plot([0, 2], [0, 0], color=NAVY, lw=0.8)
    if shade == "left":
        ax.fill_between([0, 0.5], [0, 0], [0, 0.5], color=SHADE)
        ax.text(0.33, 0.12, "0.125", fontsize=8, ha="center")
    if shade == "right":
        ax.fill_between([1, 2], [0, 0], [1, 0], color=SHADE2)
        ax.text(1.35, 0.3, "0.5", fontsize=8, ha="center")
    ax.set_xlim(-0.2, 2.2)
    ax.set_ylim(0, 1.25)
    ax.set_xticks([0, 0.5, 1, 1.5, 2])
    ax.set_yticks([0, 1])
    ax.set_yticklabels(["0", "h"] if not shade else ["0", "1"])
    ax.set_xlabel("x")
    ax.set_ylabel("Height")
    fig.tight_layout()
    return save(fig, name)


def tree_marbles():
    return two_stage("ans_15", [("R", r"$\frac{3}{5}$"), ("B", r"$\frac{2}{5}$")],
                     {"R": [("R", r"$\frac{2}{4}$"), ("B", r"$\frac{2}{4}$")],
                      "B": [("R", r"$\frac{3}{4}$"), ("B", r"$\frac{1}{4}$")]},
                     lambda p: {("R", "R"): "0.3    X = 2", ("R", "B"): "0.3    X = 1",
                                ("B", "R"): "0.3    X = 1", ("B", "B"): "0.1    X = 0"}[p],
                     w=4.4, h=2.4, col_x=[0.04, 0.3, 0.6], leaf_x=0.84, branch_fs=11, leaf_fs=9)


def main():
    tree_coins()
    coins3()
    cars()
    cars_mean()
    spread2()
    uniform()
    normal_shade("normal42", 64.5, 2.5, 68, 80, "X = height (inches)",
                 [(x, str(x)) for x in range(58, 73, 2)],
                 lab="P(X > 68)", lab_xy=((68.8, 0.012), (70.5, 0.08)))
    tours()
    coinsum()
    normal_shade("chips", 340, sqrt(29), 350, 400, "T = total weight (grams)",
                 [(x, str(x)) for x in range(325, 360, 5)],
                 lab="P(T > 350)", lab_xy=((351.5, 0.006), (354, 0.04)))
    normal_shade("race", -1.5, 2.5, -20, 0, "D = A \u2212 B (seconds)",
                 [(x, str(x).replace("-", "\u2212")) for x in range(-8, 7, 2)], lab="P(D < 0): Ana wins", lab_xy=((-2.5, 0.06), (3.6, 0.15)))
    bins()
    arrange()
    binshapes()
    ex81()
    normapprox()
    geomhist("geom_die", 1 / 6, 20, mean=6, xlabel="X = roll on which the first 6 appears", w=5.4)
    geomhist("geom_ex102", 0.4, 12, hl=lambda x: x > 4, xlabel="X = shot on which she makes her first 3-pointer",
             w=5.0, note=(6.2, 0.12, "orange bars: X > 4"))
    which_model()
    temps()
    ans_13()
    tri("tri")
    tri("ans_44", shade="left")
    tree_marbles()


if __name__ == "__main__":
    main()
    print("figures done")
