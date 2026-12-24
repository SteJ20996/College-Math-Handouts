import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *
from math import factorial

# Figures for Lessons 3 and 4 (the Lagrange error bound; Taylor and Maclaurin series).
# Names t03_*, t04_*.
PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)
PURPLE = "#7d3c98"


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevB_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


def lab(ax, x, y, s, c="k", fs=11, ha="center", va="center", bb=True):
    ax.text(x, y, s, fontsize=fs, color=c, ha=ha, va=va, zorder=8, bbox=WB if bb else None)


# ---------- Lesson 3: e^x and P_2 with the gap R_2(1) marked ----------
def gap():
    P2 = lambda x: 1 + x + x ** 2 / 2
    fig, ax = plt.subplots(figsize=(3.3, 2.7))
    axes(ax, (-1.15, 1.45), (0, 3.6), xticks=(-1, 1), yticks=(1, 2, 3), xlabel="x", ylabel="y")
    curve(ax, P2, -1.15, 1.45, c=BLUE, lw=1.8)
    curve(ax, np.exp, -1.15, 1.25, c="k", lw=2.6)
    x0 = 1.0
    ax.plot([x0, x0], [0, P2(x0)], color=GRAY, lw=0.8, ls=":", zorder=2)
    ax.plot([x0], [P2(x0)], "o", color=BLUE, ms=4.5, zorder=6)
    ax.plot([x0], [np.e], "o", color="k", ms=4.5, zorder=6)
    # bracket for the gap, to the right of x = 1
    xb = 1.09
    ax.plot([xb - 0.03, xb, xb, xb - 0.03], [P2(x0), P2(x0), np.e, np.e], color=RED, lw=1.2, zorder=6)
    lab(ax, xb + 0.04, (P2(x0) + np.e) / 2 - 0.55, r"$R_2(1)$", c=RED, fs=11, ha="left")
    ax.annotate("", xy=(xb + 0.01, (P2(x0) + np.e) / 2), xytext=(xb + 0.12, (P2(x0) + np.e) / 2 - 0.42),
                arrowprops=dict(arrowstyle="-", color=RED, lw=0.9), zorder=6)
    lab(ax, 0.30, 2.75, r"$y = e^x$", c="k", fs=11)
    lab(ax, -0.72, 1.55, r"$y = P_2(x)$", c=BLUE, fs=11)
    done(fig, "t03_gap")


# ---------- Lesson 3: the error e^x - P_2(x) under the Lagrange bound x^3/3 on [0, 0.5] ----------
def errbound():
    P2 = lambda x: 1 + x + x ** 2 / 2
    err = lambda x: np.exp(x) - P2(x)
    bnd = lambda x: 2 * x ** 3 / 6
    fig, ax = plt.subplots(figsize=(3.3, 2.7))
    boxaxes(ax, (0, 0.54), (0, 0.046), xticks=(0.1, 0.2, 0.3, 0.4, 0.5), yticks=(0.01, 0.02, 0.03, 0.04),
            xlabel="x", ylabel="")
    ax.set_yticklabels(["0.01", "0.02", "0.03", "0.04"])
    ax.set_xticklabels(["0.1", "0.2", "0.3", "0.4", "0.5"])
    curve(ax, bnd, 0, 0.53, c=RED, lw=1.8, ls="--")
    curve(ax, err, 0, 0.53, c=BLUE, lw=2.4)
    ax.plot([0, 0.5], [1 / 24, 1 / 24], color=GRAY, lw=0.8, ls=":", zorder=2)
    ax.plot([0.5, 0.5], [0, 1 / 24], color=GRAY, lw=0.8, ls=":", zorder=2)
    ax.plot([0.5], [1 / 24], "o", color=RED, ms=4.5, zorder=6)
    lab(ax, 0.16, 0.0335, r"bound $\frac{2}{3!}\,x^3$", c=RED, fs=11)
    lab(ax, 0.16, 0.0225, r"error $e^x - P_2(x)$", c=BLUE, fs=11)
    lab(ax, 0.40, 1 / 24, r"$\frac{1}{24}$", c=RED, fs=11)
    done(fig, "t03_errbound")


# ---------- Lesson 4: cos x and its Maclaurin polynomials P_2, P_4, ..., P_10 ----------
def cosps():
    def P(n):
        def f(x):
            s = np.zeros_like(x)
            for k in range(0, n + 1, 2):
                s = s + (-1) ** (k // 2) * x ** k / factorial(k)
            return s
        return f
    fig, ax = plt.subplots(figsize=(6.2, 2.75))
    boxaxes(ax, (-7.3, 7.3), (-2.3, 2.3), xticks=(-6, -4, -2, 0, 2, 4, 6), yticks=(-2, -1, 0, 1, 2), xlabel="x", ylabel="y")
    cols = {2: RED, 4: ORANGE, 6: GREEN, 8: PURPLE, 10: BLUE}
    for n, c in cols.items():
        xs = np.linspace(-7.3, 7.3, 2000)
        ys = P(n)(xs)
        ys[np.abs(ys) > 2.6] = np.nan
        ax.plot(xs, ys, color=c, lw=1.6, zorder=3)
    curve(ax, np.cos, -7.3, 7.3, c="k", lw=2.6, n=1200)
    # label each polynomial on the right side, where it leaves the window
    from scipy.optimize import brentq
    for n, c in cols.items():
        f = P(n)
        sgn = 1 if (n // 2) % 2 == 0 else -1
        xe = brentq(lambda t: f(np.array([t]))[0] - sgn * 2.3, 1.5, 7.3)
        yl = sgn * 1.92
        dx = 0.22
        lab(ax, xe + dx, yl, r"$P_{%d}$" % n, c=c, fs=11, ha="left")
    lab(ax, -6.3, 1.45, r"$y = \cos x$", c="k", fs=11)
    done(fig, "t04_cos")


if __name__ == "__main__":
    gap()
    errbound()
    cosps()
