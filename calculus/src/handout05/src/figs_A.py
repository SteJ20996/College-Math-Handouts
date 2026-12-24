import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

PREVIEW = len(sys.argv) > 1


def done(fig, name):
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prev_' + name + ".png", dpi=110, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


# M01 MVT picture: f(x) = 0.6 + sqrt(x) on [a, b] = [0.5, 4.5]; secant slope = f'(2), so c = 2
def m01_mvt():
    f = lambda x: 0.6 + np.sqrt(x)
    a, b, c = 0.5, 4.5, 2.0
    m = (f(b) - f(a)) / (b - a)
    assert abs(m - 1 / (2 * np.sqrt(c))) < 1e-12
    fig, ax = plt.subplots(figsize=(2.9, 2.2))
    axes(ax, (-0.25, 5.4), (-0.25, 3.4), xticks=[a, c, b], yticks=[], grid=False)
    ax.set_xticklabels(["$a$", "$c$", "$b$"], fontsize=12)
    curve(ax, f, 0, 5.2)
    ax.plot([a, b], [f(a), f(b)], color=RED, lw=1.6, ls="--", zorder=4)
    xs = np.linspace(0.3, 4.0, 10)
    ax.plot(xs, f(c) + m * (xs - c), color=GREEN, lw=1.6, zorder=4)
    for xx in (a, c, b):
        ax.plot([xx, xx], [0, f(xx)], color=GRAY, lw=0.8, ls=":", zorder=2)
    closedpt(ax, a, f(a), RED); closedpt(ax, b, f(b), RED); closedpt(ax, c, f(c), GREEN)
    ax.text(a + 0.12, f(a) - 0.3, "$A$", color=RED, fontsize=11, ha="left")
    ax.text(b + 0.1, f(b) - 0.38, "$B$", color=RED, fontsize=11, ha="left")
    ax.text(3.0, 1.55, "secant line", color=RED, fontsize=10, ha="left", va="center")
    ax.text(0.15, 2.75, "tangent line\nat $x=c$", color=GREEN, fontsize=10, ha="left", va="center")
    ax.text(4.3, 3.2, "$y=f(x)$", color=BLUE, fontsize=11, ha="center")
    done(fig, "m01_mvt")


# M01 two failures: corner of |x| on [-1, 2]; jump with f(0) = f(1) = 0
def m01_fail():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(5.8, 2.3))
    axes(ax1, (-2.1, 2.6), (-0.4, 2.7), xticks=[-1, 1, 2], yticks=[1, 2])
    curve(ax1, np.abs, -1, 2)
    ax1.plot([-1, 2], [1, 2], color=RED, lw=1.5, ls="--", zorder=4)
    closedpt(ax1, -1, 1); closedpt(ax1, 2, 2)
    ax1.text(0.15, 2.3, "secant slope $\\frac{1}{3}$", color=RED, fontsize=10, ha="left")
    ax1.text(-2.05, 0.3, "slope $-1$", color=BLUE, fontsize=10, ha="left")
    ax1.text(1.2, 0.55, "slope $1$", color=BLUE, fontsize=10, ha="left")
    ax1.text(0.5, -0.2, "(a) $y=|x|$ on $[-1,2]$", transform=ax1.transAxes, fontsize=11, ha="center", va="top")

    axes(ax2, (-0.35, 1.6), (-0.4, 1.45), xticks=[1], yticks=[1])
    curve(ax2, lambda x: x, 0, 0.985)
    closedpt(ax2, 0, 0); openpt(ax2, 1, 1); closedpt(ax2, 1, 0)
    ax2.text(0.62, 0.95, "slope $1$", color=BLUE, fontsize=10, ha="right")
    ax2.text(1.1, 0.14, "$(1, 0)$", fontsize=10, ha="left", va="bottom")
    ax2.text(1.1, 1.0, "$(1, 1)$", fontsize=10, ha="left", va="center")
    ax2.text(0.5, -0.2, "(b) a jump at $x=1$", transform=ax2.transAxes, fontsize=11, ha="center", va="top")
    fig.tight_layout(w_pad=2.0)
    done(fig, "m01_fail")


def hermite(pts):
    """pts: list of (x, y, slope); returns a vectorized C1 piecewise cubic."""
    def f(x):
        x = np.asarray(x, dtype=float)
        out = np.zeros_like(x)
        for (x0, y0, m0), (x1, y1, m1) in zip(pts[:-1], pts[1:]):
            h = x1 - x0
            sel = (x >= x0) & (x <= x1)
            s = (x[sel] - x0) / h
            h00 = 2 * s**3 - 3 * s**2 + 1
            h10 = s**3 - 2 * s**2 + s
            h01 = -2 * s**3 + 3 * s**2
            h11 = s**3 - s**2
            out[sel] = h00 * y0 + h10 * h * m0 + h01 * y1 + h11 * h * m1
        return out
    return f


EXT_PTS = [(0, 2, 2.5), (2, 4, 0.0), (4, 1, 0.0), (7, 6, 3.0)]


# M02 extrema on [0, 7]: f(0)=2, rel max (2,4), abs+rel min (4,1), abs max at endpoint (7,6)
def m02_extrema():
    f = hermite(EXT_PTS)
    fig, ax = plt.subplots(figsize=(3.1, 2.35))
    axes(ax, (-0.4, 8.6), (-0.3, 7.2), xticks=range(1, 8), yticks=range(1, 7))
    curve(ax, f, 0, 7)
    for (px, py, _) in EXT_PTS:
        closedpt(ax, px, py)
    ax.text(0.15, 2.0, "$(0, 2)$", fontsize=10, ha="left", va="top")
    ax.text(2.0, 4.35, "$(2, 4)$", fontsize=10, ha="center", va="bottom")
    ax.text(4.0, 0.6, "$(4, 1)$", fontsize=10, ha="center", va="top")
    ax.text(6.75, 6.25, "$(7, 6)$", fontsize=10, ha="right", va="bottom")
    ax.text(2.9, 5.7, "$y=f(x)$", color=BLUE, fontsize=11, ha="left")
    done(fig, "m02_extrema")


# M02 Extreme Value Theorem fails: (a) x^2 on (0, 2); (b) jump on [0, 2]
def m02_evt():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(5.8, 2.3))
    axes(ax1, (-0.5, 2.7), (-0.6, 4.8), xticks=[1, 2], yticks=[1, 2, 3, 4])
    curve(ax1, lambda x: x**2, 0.04, 1.96)
    openpt(ax1, 0, 0); openpt(ax1, 2, 4)
    ax1.text(2.12, 3.85, "$(2, 4)$", fontsize=10, ha="left", va="center")
    ax1.text(0.5, -0.2, "(a) $y=x^2$ on $(0,2)$", transform=ax1.transAxes, fontsize=11, ha="center", va="top")

    axes(ax2, (-0.4, 2.6), (-1.5, 1.6), xticks=[1, 2], yticks=[-1, 1])
    curve(ax2, lambda x: x, 0, 0.975)
    curve(ax2, lambda x: x - 2, 1, 2)
    closedpt(ax2, 0, 0); openpt(ax2, 1, 1); closedpt(ax2, 1, -1); closedpt(ax2, 2, 0)
    ax2.text(1.12, 1.05, "$(1, 1)$", fontsize=10, ha="left", va="center")
    ax2.text(0.9, -1.15, "$(1, -1)$", fontsize=10, ha="right", va="center")
    ax2.text(0.5, -0.2, "(b) a jump on $[0,2]$", transform=ax2.transAxes, fontsize=11, ha="center", va="top")
    fig.tight_layout(w_pad=2.0)
    done(fig, "m02_evt")


FP = lambda x: -(x + 2) * (x - 1) ** 2 * (x - 4) / 16


# M03 graph of f'(x) = -(x+2)(x-1)^2(x-4)/16 on [-2.5, 4.5]
def m03_fprime():
    fig, ax = plt.subplots(figsize=(3.1, 2.25))
    axes(ax, (-2.9, 5.0), (-2.7, 1.6), xticks=[-2, -1, 1, 2, 3, 4], yticks=[-2, -1, 1])
    ax.set_xticklabels([])
    ax.set_yticklabels(["−2", "−1", ""])
    ax.text(0.12, 1.0, "1", fontsize=10, ha="left", va="center")
    for v in (-1, 1, 2, 3):
        ax.text(v, -0.2, str(v).replace("-", "−"), fontsize=10, ha="center", va="top")
    ax.text(-2.12, 0.1, "−2", fontsize=10, ha="right", va="bottom")
    ax.text(4.12, 0.1, "4", fontsize=10, ha="left", va="bottom")
    curve(ax, FP, -2.5, 4.5)
    for z in (-2, 1, 4):
        closedpt(ax, z, 0)
    ax.text(2.4, -1.3, "$y=f'(x)$", color=BLUE, fontsize=11, ha="center")
    done(fig, "m03_fprime")


GP = [(-4, 2), (-3, 0), (-1, -2), (1, 0), (2, 1), (3, 1), (4, -1)]


# M03 graph of g' (piecewise linear) on [-4, 4]
def m03_gprime():
    fig, ax = plt.subplots(figsize=(3.2, 2.2))
    axes(ax, (-4.5, 4.9), (-2.6, 2.6), xticks=[-4, -3, -2, -1, 1, 2, 3, 4], yticks=[-2, -1, 1, 2])
    ax.set_xticklabels([]); ax.set_yticklabels(["", "", "1", "2"])
    ax.text(0.12, -2, "−2", fontsize=10, ha="left", va="center")
    ax.text(4, 0.12, "4", fontsize=10, ha="center", va="bottom")
    for v in (-4, -1, 2, 3):
        ax.text(v, -0.15, str(v).replace("-", "−"), fontsize=10, ha="center", va="top")
    ax.text(-2.9, 0.12, "−3", fontsize=10, ha="left", va="bottom")
    ax.text(1.08, -0.15, "1", fontsize=10, ha="left", va="top")
    xs, ys = zip(*GP)
    ax.plot(xs, ys, color=BLUE, lw=2.2, zorder=3)
    closedpt(ax, -4, 2); closedpt(ax, 4, -1)
    ax.text(-1.8, 1.3, "$y=g'(x)$", color=BLUE, fontsize=11, ha="center")
    done(fig, "m03_gprime")


if __name__ == "__main__":
    m01_mvt(); m01_fail(); m02_extrema(); m02_evt(); m03_fprime(); m03_gprime()
