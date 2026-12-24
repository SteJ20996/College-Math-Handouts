import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevC_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


# ---------- Lesson 5: the region under y = 1/x^2 for x >= 1 (area 1) ----------
def p05_area():
    fig, ax = plt.subplots(figsize=(2.75, 2.05))
    axes(ax, (-0.3, 8.6), (-0.12, 1.35), xticks=[1, 2, 3, 4, 5, 6, 7, 8], yticks=[0.5, 1])
    ax.set_yticklabels([r"$\dfrac{1}{2}$", "1"])
    f = lambda x: 1 / x**2
    shade(ax, f, 1, 8.6)
    curve(ax, f, 0.87, 8.6)
    ax.plot([1, 1], [0, 1], color=BLUE, lw=1.2, ls="--", zorder=4)
    ax.text(2.1, 0.62, r"$y = \dfrac{1}{x^2}$", fontsize=11, color=BLUE, ha="left", va="bottom", bbox=WB, zorder=7)
    ax.annotate("", xy=(8.4, 0.12), xytext=(6.2, 0.12),
                arrowprops=dict(arrowstyle="->", color="k", lw=1.2), zorder=7)
    ax.text(7.3, 0.18, "goes on forever", fontsize=10, ha="center", va="bottom", bbox=WB, zorder=7)
    done(fig, "p05_area")


# ---------- Example 5.2: 1/x versus 1/x^2 ----------
def p05_compare():
    fig, ax = plt.subplots(figsize=(2.65, 2.0))
    axes(ax, (-0.3, 6.6), (-0.12, 1.4), xticks=[1, 2, 3, 4, 5, 6], yticks=[0.5, 1])
    ax.set_yticklabels([r"$\dfrac{1}{2}$", "1"])
    f1 = lambda x: 1 / x
    f2 = lambda x: 1 / x**2
    shade(ax, f1, 1, 6.6, pos=LIGHTRED, alpha=0.55)
    shade(ax, f2, 1, 6.6, pos=LIGHTBLUE, alpha=0.9)
    curve(ax, f1, 0.75, 6.6, c=RED)
    curve(ax, f2, 0.87, 6.6, c=BLUE)
    ax.text(2.05, 0.62, r"$y = \dfrac{1}{x}$", fontsize=11, color=RED, ha="left", va="bottom", bbox=WB, zorder=7)
    ax.annotate(r"$y = \dfrac{1}{x^2}$", xy=(0.93, 1 / 0.93**2), xytext=(1.75, 1.18), fontsize=11, color=BLUE,
                ha="left", va="center", bbox=WB, zorder=7,
                arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.9))
    done(fig, "p05_compare")


# ---------- Example 5.6: y = 1/(1 + x^2) on the whole line (area pi) ----------
def p05_arctan():
    fig, ax = plt.subplots(figsize=(4.0, 1.9))
    axes(ax, (-6.3, 6.6), (-0.12, 1.35), xticks=[-6, -4, -2, 2, 4, 6], yticks=[0.5, 1])
    ax.set_yticklabels([r"$\dfrac{1}{2}$", "1"])
    f = lambda x: 1 / (1 + x**2)
    shade(ax, f, -6.3, 6.6)
    curve(ax, f, -6.3, 6.6)
    ax.text(1.5, 0.62, r"$y = \dfrac{1}{1 + x^2}$", fontsize=11, color=BLUE, ha="left", va="bottom", bbox=WB, zorder=7)
    done(fig, "p05_arctan")


# ---------- Example 6.1: y = 1/sqrt(x) on (0, 1] (area 2) ----------
def p06_sqrt():
    fig, ax = plt.subplots(figsize=(2.2, 2.35))
    axes(ax, (-0.25, 1.75), (-0.3, 6.3), xticks=[1], yticks=[1, 2, 3, 4, 5, 6])
    f = lambda x: 1 / np.sqrt(x)
    a0 = 1 / 6.3**2
    shade(ax, f, a0, 1, n=2000)
    curve(ax, f, a0, 1.7, n=2000)
    ax.plot([1, 1], [0, 1], color=BLUE, lw=1.2, ls="--", zorder=4)
    ax.text(0.5, 3.4, r"$y = \dfrac{1}{\sqrt{x}}$", fontsize=11, color=BLUE, ha="left", va="bottom", bbox=WB, zorder=7)
    done(fig, "p06_sqrt")


# ---------- Lesson 6: y = x^(-1/2), 1/x, x^(-2) near 0 and far out ----------
def p06_ptest():
    fig, ax = plt.subplots(figsize=(2.85, 2.4))
    axes(ax, (-0.25, 4.6), (-0.25, 4.3), xticks=[1, 2, 3, 4], yticks=[1, 2, 3, 4])
    fs = [(lambda x: x**-0.5, GREEN, r"$y = \dfrac{1}{\sqrt{x}}$"),
          (lambda x: 1 / x, RED, r"$y = \dfrac{1}{x}$"),
          (lambda x: x**-2.0, BLUE, r"$y = \dfrac{1}{x^2}$")]
    # labels in the empty upper right corner, each with a short line in its curve's colour (no leader lines)
    ys = [3.75, 2.85, 1.95]
    for (f, c, lab), ty in zip(fs, ys):
        lo = {GREEN: 1 / 4.3**2, RED: 1 / 4.3, BLUE: 1 / np.sqrt(4.3)}[c]
        curve(ax, f, lo, 4.6, c=c, n=2000)
        ax.plot([2.25, 2.75], [ty, ty], color=c, lw=1.8, zorder=7)
        ax.text(2.9, ty, lab, fontsize=11, color=c, ha="left", va="center", zorder=7)
    ax.plot([1, 1], [0, 1], color=GRAY, lw=1.0, ls=":", zorder=2)
    closedpt(ax, 1, 1, c="k")
    done(fig, "p06_ptest")


# ---------- Example 6.4: y = 1/x^2 on [-1, 1], asymptote at 0 inside ----------
def p06_trap():
    fig, ax = plt.subplots(figsize=(2.35, 2.2))
    # ticks 6 and 8 left out: their labels would touch the steep branches near the y-axis
    axes(ax, (-1.45, 1.6), (-0.4, 9.3), xticks=[-1, 1], yticks=[2, 4])
    f = lambda x: 1 / x**2
    lo = 1 / np.sqrt(9.3)
    shade(ax, f, -1, -lo, n=2000)
    shade(ax, f, lo, 1, n=2000)
    curve(ax, f, -1.45, -lo, n=2000)
    curve(ax, f, lo, 1.6, n=2000)
    for s in (-1, 1):
        ax.plot([s, s], [0, 1], color=BLUE, lw=1.2, ls="--", zorder=4)
    ax.text(0.75, 3.3, r"$y = \dfrac{1}{x^2}$", fontsize=11, color=BLUE, ha="left", va="bottom", bbox=WB, zorder=7)
    done(fig, "p06_trap")


# ---------- Example 6.5: y = 1/(x - 1)^(2/3) on [0, 3], asymptote x = 1 ----------
def p06_cusp():
    fig, ax = plt.subplots(figsize=(2.55, 2.2))
    axes(ax, (-0.3, 3.6), (-0.4, 6.3), xticks=[1, 2, 3], yticks=[1, 2, 3, 4, 5, 6])
    f = lambda x: 1 / np.cbrt(x - 1)**2
    d = 1 / 6.3**1.5
    shade(ax, f, 0, 1 - d, n=3000)
    shade(ax, f, 1 + d, 3, n=3000)
    curve(ax, f, 0, 1 - d, n=3000)
    curve(ax, f, 1 + d, 3.5, n=3000)
    ax.plot([1, 1], [0, 6.3], color=GRAY, lw=1.1, ls="--", zorder=2)
    ax.plot([3, 3], [0, f(3)], color=BLUE, lw=1.2, ls="--", zorder=4)
    ax.text(1.35, 5.3, "$x = 1$", fontsize=10.5, ha="left", va="center", bbox=WB, zorder=7)
    ax.text(1.75, 1.75, r"$y = \dfrac{1}{(x - 1)^{\frac{2}{3}}}$", fontsize=11, color=BLUE, ha="left", va="bottom",
            bbox=WB, zorder=7)
    done(fig, "p06_cusp")


if __name__ == "__main__":
    for g in (p05_area, p05_compare, p05_arctan, p06_sqrt, p06_ptest, p06_trap, p06_cusp):
        g()
    print("ok")
