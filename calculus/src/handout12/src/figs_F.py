import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

# Figures for Lessons 11 and 12 (new series from known ones; AP Taylor questions).
# Names t11_*, t12_*.
PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevF_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


def lab(ax, x, y, s, c="k", fs=11, ha="center", va="center", bb=True):
    ax.text(x, y, s, fontsize=fs, color=c, ha=ha, va=va, zorder=8, bbox=WB if bb else None)


# ---------- Lesson 11: e^(-x^2) and its Taylor polynomials of degree 2, 4, 6 ----------
def gauss():
    f = lambda x: np.exp(-x ** 2)
    P2 = lambda x: 1 - x ** 2
    P4 = lambda x: 1 - x ** 2 + x ** 4 / 2
    P6 = lambda x: 1 - x ** 2 + x ** 4 / 2 - x ** 6 / 6
    fig, ax = plt.subplots(figsize=(3.1, 2.5))
    axes(ax, (-2.3, 2.3), (-0.75, 1.65), xticks=(-2, -1, 1, 2), yticks=(-0.5, 0.5, 1, 1.5), xlabel="x", ylabel="y")
    xs = np.linspace(0, 0.5, 100)
    ax.fill_between(xs, f(xs), 0, color=LIGHTBLUE, alpha=0.8, lw=0, zorder=1)
    for P, c in ((P2, GREEN), (P4, ORANGE), (P6, RED)):
        x = np.linspace(-2.3, 2.3, 800)
        y = P(x)
        y[(y > 1.7) | (y < -0.8)] = np.nan
        ax.plot(x, y, color=c, lw=1.5, zorder=3)
    curve(ax, f, -2.3, 2.3, c=BLUE, lw=2.8)
    ax.set_xticklabels(["$-2$", "", "", "$2$"])
    ax.set_yticklabels(["$-0.5$", "$0.5$", "", "$1.5$"])
    lab(ax, -0.3, 1.14, "$1$", fs=10.5)
    ax.text(-0.95, -0.06, "$-1$", fontsize=10.5, ha="left", va="top", zorder=8)
    ax.text(0.9, -0.06, "$1$", fontsize=10.5, ha="right", va="top", zorder=8)
    lab(ax, 1.55, 0.36, r"$y = e^{-x^2}$", c=BLUE, fs=11, ha="left")
    lab(ax, 0.84, -0.42, r"$P_2$", c=GREEN, fs=11)
    lab(ax, 1.86, 1.38, r"$P_4$", c=ORANGE, fs=11)
    lab(ax, -1.88, -0.54, r"$P_6$", c=RED, fs=11)
    done(fig, "t11_gauss")


# ---------- Lesson 12: solution of dy/dx = x + y^2, y(0) = 1, and its P_3 ----------
def desol():
    from scipy.integrate import solve_ivp
    F = lambda t, y: [t + y[0] ** 2]
    xs_r = np.linspace(0, 0.66, 300)
    xs_l = np.linspace(0, -0.8, 300)
    sr = solve_ivp(F, (0, 0.66), [1.0], t_eval=xs_r, rtol=1e-10, atol=1e-12)
    sl = solve_ivp(F, (0, -0.8), [1.0], t_eval=xs_l, rtol=1e-10, atol=1e-12)
    P3 = lambda x: 1 + x + 1.5 * x ** 2 + 4 / 3 * x ** 3
    fig, ax = plt.subplots(figsize=(2.85, 2.45))
    axes(ax, (-0.85, 0.75), (0, 3.4), xticks=(-0.5, 0.5), yticks=(2, 3), xlabel="x", ylabel="y")
    x = np.linspace(-0.85, 0.75, 600)
    y = P3(x); y[y > 3.45] = np.nan
    ax.plot(x, y, color=ORANGE, lw=1.6, ls="--", zorder=4)
    t = np.concatenate([sl.t[::-1], sr.t]); yy = np.concatenate([sl.y[0][::-1], sr.y[0]])
    yy[yy > 3.45] = np.nan
    ax.plot(t, yy, color=BLUE, lw=2.6, zorder=3)
    closedpt(ax, 0, 1, c="k")
    lab(ax, -0.42, 1.3, r"$y = f(x)$", c=BLUE, fs=11)
    lab(ax, 0.67, 1.55, r"$P_3$", c=ORANGE, fs=11)
    lab(ax, 0.06, 0.78, r"$(0, 1)$", fs=10.5, ha="left")
    done(fig, "t12_desol")


if __name__ == "__main__":
    gauss()
    desol()
