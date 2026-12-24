import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevB_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


def branch(ax, f, a, b, ylo, yhi, **kw):
    xs = np.linspace(a, b, 800)
    ys = f(xs)
    ys = np.where((ys < ylo - 1) | (ys > yhi + 1), np.nan, ys)
    ax.plot(xs, ys, color=BLUE, lw=2.2, zorder=3, **kw)


# ---------- Example 3.6(b): y = (x + 5)/((x - 1)(x + 2)), area on [2, 4] is ln 6 ----------
def area():
    fig, ax = plt.subplots(figsize=(2.6, 2.4))
    lo, hi = -4.0, 4.3
    axes(ax, (-4.6, 5.3), (lo, hi), xticks=[-4, -2, 2, 4], yticks=[2, 4])
    f = lambda x: (x + 5) / ((x - 1) * (x + 2))
    shade(ax, f, 2, 4)
    ax.plot([1, 1], [lo, hi], color=GRAY, lw=1.2, ls="--", zorder=2)
    # x = -2: leave a gap so the dashed line does not run through the tick label "-2"
    ax.plot([-2, -2], [lo, -0.95], color=GRAY, lw=1.2, ls="--", zorder=2)
    ax.plot([-2, -2], [0.05, hi], color=GRAY, lw=1.2, ls="--", zorder=2)
    e = 1e-3
    branch(ax, f, -4.6, -2 - e, lo, hi)
    branch(ax, f, -2 + e, 1 - e, lo, hi)
    branch(ax, f, 1 + e, 5.3, lo, hi)
    ax.text(1.2, -3.6, "$x = 1$", fontsize=10.5, color=GRAY, ha="left", va="center", bbox=WB, zorder=7)
    ax.text(-2.2, -3.6, "$x = -2$", fontsize=10.5, color=GRAY, ha="right", va="center", bbox=WB, zorder=7)
    ax.annotate(r"area $\ln 6$", xy=(3.0, 0.35), xytext=(4.0, 1.75), fontsize=10.5, ha="center", va="center",
                arrowprops=dict(arrowstyle="->", color="k", lw=0.9), bbox=WB, zorder=7)
    ax.text(1.9, 3.3, r"$y = \dfrac{x+5}{x^2+x-2}$", fontsize=12, color=BLUE, ha="left", va="center", bbox=WB, zorder=7)
    done(fig, "p03_area")


# ---------- Example 4.1: y = (x^2 + 1)/(x^2 - 1) and the quotient line y = 1 ----------
def divide():
    fig, ax = plt.subplots(figsize=(2.6, 2.4))
    lo, hi = -3.6, 4.6
    axes(ax, (-4.3, 4.6), (lo, hi), xticks=[-4, -2, 2, 4], yticks=[1, 2, 4])
    f = lambda x: (x**2 + 1) / (x**2 - 1)
    between(ax, f, lambda x: 1 + 0 * x, 1.35, 4.6, alpha=0.55)
    between(ax, f, lambda x: 1 + 0 * x, -4.3, -1.35, alpha=0.55)
    for xa in (-1, 1):
        ax.plot([xa, xa], [lo, hi], color=GRAY, lw=1.2, ls="--", zorder=2)
    # leave a gap so the dashed line y = 1 does not run through the tick label "1"
    ax.plot([-4.3, -0.72], [1, 1], color=ORANGE, lw=1.6, ls="--", zorder=2)
    ax.plot([0, 4.6], [1, 1], color=ORANGE, lw=1.6, ls="--", zorder=2)
    e = 1e-3
    branch(ax, f, -4.3, -1 - e, lo, hi)
    branch(ax, f, -1 + e, 1 - e, lo, hi)
    branch(ax, f, 1 + e, 4.6, lo, hi)
    for t in ax.get_yticklabels():
        t.set_bbox(dict(fc="white", ec="none", pad=0.6))
    ax.text(4.5, 0.55, "$y = 1$", fontsize=10.5, color=ORANGE, ha="right", va="center", bbox=WB, zorder=7)
    ax.text(1.55, 3.85, r"$y = \dfrac{x^2+1}{x^2-1}$", fontsize=12, color=BLUE, ha="left", va="center", bbox=WB, zorder=7)
    done(fig, "p04_divide")


area()
divide()
