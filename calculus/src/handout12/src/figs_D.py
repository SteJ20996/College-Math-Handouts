import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

# Figures for Lessons 7 and 8 (radius and interval of convergence). Names t07_*, t08_*.
PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevD_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


def lab(ax, x, y, s, c="k", fs=11, ha="center", va="center", bb=True):
    ax.text(x, y, s, fontsize=fs, color=c, ha=ha, va=va, zorder=8, bbox=WB if bb else None)


# ---------- Lesson 7: L = |x - 3|/2 as a function of x (Example 7.3(a)) ----------
def vshape():
    fig, ax = plt.subplots(figsize=(3.3, 2.6))
    axes(ax, (-1.6, 8.3), (-0.85, 2.6), xticks=(1, 3, 5, 7), yticks=(1, 2), xlabel="x", ylabel="L")
    # converging part of the x-axis and diverging parts
    ax.plot([1, 5], [0, 0], color=GREEN, lw=5, solid_capstyle="butt", zorder=2, alpha=0.8)
    ax.plot([-1.5, 1], [0, 0], color=RED, lw=5, solid_capstyle="butt", zorder=2, alpha=0.45)
    ax.plot([5, 8.0], [0, 0], color=RED, lw=5, solid_capstyle="butt", zorder=2, alpha=0.45)
    limline(ax, 1, 0.05, 8.0)
    curve(ax, lambda x: np.abs(x - 3) / 2, -1.5, 8.0, c=BLUE, lw=2.2)
    for e in (1, 5):
        ax.plot([e, e], [0, 1], ":", color=GRAY, lw=1.1, zorder=2)
        ax.plot([e], [1], "o", ms=5.5, color="k", zorder=6)
    lab(ax, 3.0, 2.15, r"$L = \dfrac{|x-3|}{2}$", c=BLUE, fs=11.5)
    lab(ax, 3.0, -0.6, "converges", c=GREEN, fs=10.5, bb=False)
    lab(ax, 7.2, -0.6, "diverges", c=RED, fs=10.5, bb=False)
    lab(ax, -0.3, -0.6, "diverges", c=RED, fs=10.5, bb=True)
    lab(ax, 7.55, 1.2, r"$L = 1$", c=GRAY, fs=10.5)
    done(fig, "t07_vshape")


# ---------- Lesson 8: the four possible shapes of an interval ----------
def shapes():
    rows = [
        # (left, right, center, left included?, right included?, label)
        (-4, 4, 0, True, False, r"$[-4,\, 4)$", "Example 8.1"),
        (-2, 4, 1, True, True, r"$[-2,\, 4]$", "Example 8.2"),
        (-4, 0, -2, False, True, r"$(-4,\, 0]$", "Example 8.3"),
        (-1, 11, 5, False, False, r"$(-1,\, 11)$", "Example 8.4"),
    ]
    fig, ax = plt.subplots(figsize=(3.4, 3.0))
    ax.axis("off")
    ax.set_xlim(-0.12, 1.12)
    ax.set_ylim(-0.4, 4.25)
    for i, (l, r, c, li, ri, s, ex) in enumerate(rows):
        y = 3.55 - 1.08 * i
        # each line has its own scale: map [l - pad, r + pad] onto [0, 1]
        pad = 0.22 * (r - l)
        X = lambda v: (v - (l - pad)) / ((r + pad) - (l - pad))
        ax.plot([X(l - pad), X(r + pad)], [y, y], color="k", lw=1.0, zorder=1)
        ax.plot(X(r + pad), y, ">k", ms=4.5, zorder=1)
        ax.plot([X(l), X(r)], [y, y], color=BLUE, lw=4, solid_capstyle="butt", zorder=2)
        ax.plot([X(c), X(c)], [y - 0.09, y + 0.09], color="k", lw=1.2, zorder=3)
        for v, inc in ((l, li), (r, ri)):
            if inc:
                closedpt(ax, X(v), y, BLUE)
            else:
                openpt(ax, X(v), y, BLUE)
            ax.text(X(v), y - 0.2, f"{v:g}".replace("-", "\u2212"), fontsize=10.5, ha="center", va="top")
        ax.text(X(c), y - 0.2, f"{c:g}".replace("-", "\u2212"), fontsize=10, ha="center", va="top", color=GRAY)
        ax.text(0.5, y + 0.2, s, fontsize=11.5, ha="center", va="bottom", color=BLUE)
        ax.text(1.12, y + 0.2, ex, fontsize=9.5, ha="right", va="bottom", color=GRAY)
    done(fig, "t08_shapes")


if __name__ == "__main__":
    vshape()
    shapes()
