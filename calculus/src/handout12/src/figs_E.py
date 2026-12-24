import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *
from math import factorial

# Figures for Lessons 9 and 10 (representing functions as power series;
# differentiating and integrating power series). Names t09_*, t10_*.
PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevE_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


def lab(ax, x, y, s, c="k", fs=11, ha="center", va="center", bb=True):
    ax.text(x, y, s, fontsize=fs, color=c, ha=ha, va=va, zorder=8, bbox=WB if bb else None)


def clipped(ax, xs, ys, lo, hi, **kw):
    ys = np.array(ys, dtype=float)
    ys[(ys < lo - 0.5) | (ys > hi + 0.5)] = np.nan
    ax.plot(xs, ys, **kw)


# ---------- Lesson 9: 1/(1 - x) and the partial sums of sum x^n ----------
def geom():
    lo, hi = -2.2, 6.2
    fig, ax = plt.subplots(figsize=(3.55, 3.0))
    axes(ax, (-1.62, 1.62), (lo, hi), xticks=(-1, 1), yticks=(-2, 2, 4, 6), xlabel="x", ylabel="y")
    ax.axvspan(-1, 1, color=LIGHTGREEN, alpha=0.35, lw=0, zorder=0)
    ax.axvline(1, color=GRAY, lw=0.9, ls="--", zorder=1)
    xs = np.linspace(-1.6, 1.6, 1200)
    for deg, c in ((2, ORANGE), (5, GREEN), (10, RED)):
        ys = sum(xs ** k for k in range(deg + 1))
        clipped(ax, xs, ys, lo, hi, color=c, lw=1.4, zorder=4)
    xa = np.linspace(-1.6, 0.985, 800)
    clipped(ax, xa, 1 / (1 - xa), lo, hi, color=BLUE, lw=2.6, zorder=5)
    xb = np.linspace(1.03, 1.6, 300)
    clipped(ax, xb, 1 / (1 - xb), lo, hi, color=BLUE, lw=2.6, zorder=5)
    lab(ax, 0.60, 5.3, r"$y=\frac{1}{1-x}$", c=BLUE, fs=11.5, ha="right")
    lab(ax, -1.55, 3.55, r"$S_{10}$", c=RED, fs=11, ha="left")
    lab(ax, -1.55, -1.45, r"$S_5$", c=GREEN, fs=11, ha="left")
    lab(ax, 1.40, 2.95, r"$S_2$", c=ORANGE, fs=11, ha="center")
    lab(ax, 0.0, -1.35, "converges", c=GREEN, fs=10.5)
    done(fig, "t09_geom")


# ---------- Lesson 9: 1/x centered at 1 and partial sums of sum (-1)^n (x - 1)^n ----------
def center1():
    lo, hi = -0.3, 4.3
    fig, ax = plt.subplots(figsize=(3.4, 2.75))
    axes(ax, (-0.05, 2.75), (lo, hi), xticks=(1, 2), yticks=(1, 2, 3, 4), xlabel="x", ylabel="y")
    ax.axvspan(0, 2, color=LIGHTGREEN, alpha=0.35, lw=0, zorder=0)
    xs = np.linspace(0.02, 2.7, 1200)
    for deg, c in ((2, ORANGE), (7, RED)):
        ys = sum((-1) ** k * (xs - 1) ** k for k in range(deg + 1))
        ys[ys < -0.02] = np.nan  # stop at the x-axis so the tick label "2" stays clear
        clipped(ax, xs, ys, lo, hi, color=c, lw=1.4, zorder=4)
    xa = np.linspace(0.23, 2.7, 800)
    ax.plot(xa, 1 / xa, color=BLUE, lw=2.6, zorder=5)
    closedpt(ax, 1, 1, c="k")
    lab(ax, 0.44, 3.65, r"$y=\frac{1}{x}$", c=BLUE, fs=11.5, ha="left")
    lab(ax, 2.45, 2.1, r"$S_2$", c=ORANGE, fs=11)
    lab(ax, 2.13, 0.2, r"$S_7$", c=RED, fs=11, ha="left")
    lab(ax, 1.0, 0.55, "center", c="k", fs=10.5)
    done(fig, "t09_center1")


# ---------- Lesson 10: ln(1 + x) and the partial sums of its series ----------
def lnfig():
    lo, hi = -2.6, 1.6
    fig, ax = plt.subplots(figsize=(3.55, 2.85))
    axes(ax, (-1.12, 1.62), (lo, hi), xticks=(-1, 1), yticks=(-2, -1, 1), xlabel="x", ylabel="y")
    ax.axvspan(-1, 1, color=LIGHTGREEN, alpha=0.35, lw=0, zorder=0)
    xs = np.linspace(-1.1, 1.6, 1200)
    for deg, c in ((2, ORANGE), (5, GREEN), (10, RED)):
        ys = sum((-1) ** (k + 1) * xs ** k / k for k in range(1, deg + 1))
        clipped(ax, xs, ys, lo, hi, color=c, lw=1.4, zorder=4)
    xa = np.linspace(-0.93, 1.6, 800)
    ax.plot(xa, np.log(1 + xa), color=BLUE, lw=2.6, zorder=5)
    ax.axvline(-1, color=GRAY, lw=0.9, ls="--", zorder=1)
    lab(ax, -0.14, 0.62, r"$y=\ln(1+x)$", c=BLUE, fs=11, ha="right")
    lab(ax, 1.64, 0.36, r"$S_2$", c=ORANGE, fs=11, ha="left")
    lab(ax, 1.37, 1.35, r"$S_5$", c=GREEN, fs=11, ha="right")
    lab(ax, 1.30, -1.85, r"$S_{10}$", c=RED, fs=11, ha="right")
    done(fig, "t10_ln")


# ---------- Lesson 10: arctan x and the partial sums of its series ----------
def atanfig():
    lo, hi = -1.9, 1.9
    fig, ax = plt.subplots(figsize=(3.4, 2.7))
    axes(ax, (-1.75, 1.75), (lo, hi), xticks=(-1, 1), yticks=(-1, 1), xlabel="x", ylabel="y")
    ax.axvspan(-1, 1, color=LIGHTGREEN, alpha=0.35, lw=0, zorder=0)
    xs = np.linspace(-1.75, 1.75, 1200)
    for deg, c in ((3, ORANGE), (11, RED)):
        ys = sum((-1) ** k * xs ** (2 * k + 1) / (2 * k + 1) for k in range((deg - 1) // 2 + 1))
        clipped(ax, xs, ys, lo, hi, color=c, lw=1.4, zorder=4)
    ax.plot(xs, np.arctan(xs), color=BLUE, lw=2.6, zorder=5)
    lab(ax, -0.12, 1.45, r"$y=\arctan x$", c=BLUE, fs=11, ha="right")
    lab(ax, -1.62, 0.22, r"$S_3$", c=ORANGE, fs=11, ha="left", va="bottom")
    lab(ax, 1.46, -1.33, r"$S_{11}$", c=RED, fs=11, ha="left")
    done(fig, "t10_atan")


if __name__ == "__main__":
    geom()
    center1()
    lnfig()
    atanfig()
