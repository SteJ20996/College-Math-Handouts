import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *
from math import factorial

# Figures for Lessons 1 and 2 (Maclaurin polynomials; Taylor polynomials centered at x = a).
# Names t01_*, t02_*.
PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevA_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


def lab(ax, x, y, s, c="k", fs=11, ha="center", va="center", bb=True):
    ax.text(x, y, s, fontsize=fs, color=c, ha=ha, va=va, zorder=8, bbox=WB if bb else None)


def xticks_on_top(ax, xs):
    """Draw the x tick numbers as white-backed text above the curves (default tick labels hidden)."""
    ax.set_xticklabels([])
    for v in xs:
        ax.annotate("\u2212" + str(-v) if v < 0 else str(v), xy=(v, 0), xytext=(0, -4), textcoords="offset points",
                    ha="center", va="top", fontsize=10.5, zorder=9,
                    bbox=dict(fc="white", ec="none", pad=0.5))


def clipped(ax, f, a, b, lo, hi, c, lw=1.6, ls="-", n=1200):
    xs = np.linspace(a, b, n)
    ys = f(xs)
    ys = np.where((ys < lo) | (ys > hi), np.nan, ys)
    ax.plot(xs, ys, color=c, lw=lw, ls=ls, zorder=4)


# ---------- Lesson 1: e^x with P_1, P_2, P_3 ----------
def expfig():
    P = lambda n: (lambda x: sum(x ** k / factorial(k) for k in range(n + 1)))
    fig, ax = plt.subplots(figsize=(3.6, 2.9))
    axes(ax, (-2.2, 2.35), (-1.2, 7.6), xticks=(-2, -1, 1, 2), yticks=(2, 4, 6), xlabel="x", ylabel="y")
    clipped(ax, P(1), -2.2, 2.2, -1.2, 7.6, GREEN, lw=1.6, ls="--")
    clipped(ax, P(2), -2.2, 2.2, -1.2, 7.6, ORANGE, lw=1.6, ls="-.")
    clipped(ax, P(3), -2.2, 2.2, -1.2, 7.6, RED, lw=1.6)
    clipped(ax, np.exp, -2.2, 2.03, -1.2, 7.6, BLUE, lw=2.6)
    lab(ax, 1.55, 6.9, r"$y = e^x$", c=BLUE, ha="right")
    lab(ax, 2.27, 7.25, r"$P_3$", c=RED, ha="left")
    lab(ax, 2.27, 5.6, r"$P_2$", c=ORANGE, ha="left")
    lab(ax, 2.27, 3.2, r"$P_1$", c=GREEN, ha="left")
    # white-backed x tick labels drawn above the curves (P_1 and P_3 pass under -1 and -2)
    xticks_on_top(ax, (-2, -1, 1, 2))
    done(fig, "t01_exp")


# ---------- Lesson 1: sin x with P_1, P_3, P_5 ----------
def sinfig():
    def P(n):
        return lambda x: sum((-1) ** j * x ** (2 * j + 1) / factorial(2 * j + 1) for j in range((n - 1) // 2 + 1))
    fig, ax = plt.subplots(figsize=(4.4, 2.6))
    axes(ax, (-4.3, 4.55), (-2.15, 2.15), xticks=(-4, -2, -1, 1, 2, 4), yticks=(-2, -1, 1, 2), xlabel="x",
         ylabel="y")
    clipped(ax, P(1), -4.3, 4.3, -2.1, 2.1, GREEN, lw=1.6, ls="--")
    clipped(ax, P(3), -4.3, 4.3, -2.1, 2.1, ORANGE, lw=1.6, ls="-.")
    clipped(ax, P(5), -4.3, 4.3, -2.1, 2.1, RED, lw=1.6)
    clipped(ax, np.sin, -4.3, 4.3, -2.1, 2.1, BLUE, lw=2.6)
    lab(ax, -4.25, 1.85, r"$y = \sin x$", c=BLUE, ha="left")
    lab(ax, 2.17, 1.72, r"$P_1$", c=GREEN, ha="left")
    lab(ax, 2.95, -1.75, r"$P_3$", c=ORANGE, ha="right")
    lab(ax, 3.68, 1.62, r"$P_5$", c=RED, ha="right")
    xticks_on_top(ax, (-4, -2, -1, 1, 2, 4))
    done(fig, "t01_sin")


# ---------- Lesson 2: ln x with P_1, P_2, P_3 centered at 1 ----------
def lnfig():
    def P(n):
        return lambda x: sum((-1) ** (k + 1) * (x - 1) ** k / k for k in range(1, n + 1))
    fig, ax = plt.subplots(figsize=(3.6, 2.8))
    axes(ax, (0, 3.25), (-2.4, 1.6), xticks=(1, 2, 3), yticks=(-2, -1, 1), xlabel="x", ylabel="y")
    clipped(ax, P(1), 0.05, 3.0, -2.35, 1.55, GREEN, lw=1.6, ls="--")
    clipped(ax, P(2), 0.05, 3.0, -2.35, 1.55, ORANGE, lw=1.6, ls="-.")
    clipped(ax, P(3), 0.05, 3.0, -2.35, 1.55, RED, lw=1.6)
    clipped(ax, np.log, 0.1, 3.0, -2.35, 1.55, BLUE, lw=2.6)
    ax.plot([1], [0], "o", color="k", ms=4.5, zorder=6)
    lab(ax, 2.55, 0.55, r"$y = \ln x$", c=BLUE, ha="left")
    lab(ax, 1.85, 1.15, r"$P_1$", c=GREEN, ha="right")
    lab(ax, 3.02, -0.62, r"$P_2$", c=ORANGE, ha="left")
    lab(ax, 2.62, 1.3, r"$P_3$", c=RED, ha="left")
    lab(ax, 1.1, -0.3, "center", fs=10, ha="left")
    done(fig, "t02_ln")


if __name__ == "__main__":
    expfig()
    sinfig()
    lnfig()
