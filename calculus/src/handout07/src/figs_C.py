import sys
import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

# Slope functions (the same ones are used in check/v_C.py)
def F_xy(x, y):        # Lesson 5: dy/dx = x + y
    return x + y

def F_ymx(x, y):       # Lesson 5: dy/dx = y - x
    return y - x

def F_y3mx(x, y):      # Lesson 5: dy/dx = y(3 - x)
    return y * (3 - x)

def F_2xy(x, y):       # Lesson 6: dy/dx = 2xy
    return 2 * x * y

def F_xovery(x, y):    # Lesson 6: dy/dx = x / y
    return x / y


def p05_tangent():
    fig, ax = plt.subplots(figsize=(2.6, 2.7))
    axes(ax, (-1.2, 1.5), (-0.6, 4.4), xticks=[1], yticks=[2, 3, 4])
    solcurve(ax, F_xy, 0.0, 1.0, -1.2, 1.25, c=BLUE, ylim=(-0.6, 4.4))
    curve(ax, lambda x: 1 + x, -1.2, 1.5, c=RED, lw=1.8, ls="--")
    # gap at x = 1
    yc = 2 * np.e - 2
    ax.plot([1, 1], [2, yc], color=GRAY, lw=1.2, ls=":", zorder=2)
    ax.plot([1], [2], "o", ms=5, color=RED, zorder=6)
    ax.plot([1], [yc], "o", ms=5, color=BLUE, zorder=6)
    ax.text(0.08, 3.95, "solution\ncurve", color=BLUE, fontsize=10, ha="left", va="center")
    ax.text(1.42, 1.55, "tangent\nline", color=RED, fontsize=10, ha="right", va="top")
    ax.text(0.12, 0.72, "$(0,1)$", fontsize=10, ha="left", va="top")
    save(fig, "p05_tangent")


def p05_extrema():
    fig, ax = plt.subplots(figsize=(3.0, 2.5))
    boxaxes(ax, (-0.4, 6.4), (-2.9, 2.9), xticks=range(0, 7), yticks=range(-2, 3))
    ax.set_aspect("equal")
    for lab in ax.get_xticklabels() + ax.get_yticklabels():
        lab.set_fontsize(11.5)
    slopefield(ax, F_y3mx, [0, 1, 2, 3, 4, 5, 6], [-2, -1, 1, 2], L=0.5)
    solcurve(ax, F_y3mx, 3.0, 2.0, -0.4, 6.4, c=BLUE, ylim=(-2.9, 2.9))
    solcurve(ax, F_y3mx, 3.0, -2.0, -0.4, 6.4, c=RED, ylim=(-2.9, 2.9))
    ax.text(3.0, 2.25, "max at $(3,2)$", color=BLUE, fontsize=11, ha="center", va="bottom")
    ax.text(3.0, -2.25, "min at $(3,{-}2)$", color=RED, fontsize=11, ha="center", va="top")
    save(fig, "p05_extrema")


def p05_regions():
    fig, ax = plt.subplots(figsize=(2.8, 2.8))
    boxaxes(ax, (-3.4, 3.4), (-3.4, 3.4), xticks=range(-3, 4), yticks=range(-3, 4))
    ax.set_aspect("equal")
    for lab in ax.get_xticklabels() + ax.get_yticklabels():
        lab.set_fontsize(12)
    xs = np.linspace(-3.4, 3.4, 200)
    ax.fill_between(xs, xs + 1, 3.4, color=LIGHTGREEN, alpha=0.55, lw=0, zorder=0.5)
    ax.plot(xs, xs, color=GRAY, lw=1.3, ls="--", zorder=2)
    ax.plot(xs, xs + 1, color=GREEN, lw=1.8, zorder=3)
    slopefield(ax, F_ymx, range(-3, 4), range(-3, 4), L=0.5)
    solcurve(ax, F_ymx, 0.0, 2.0, -3.4, 3.4, c=BLUE, lw=2.0, ylim=(-3.4, 3.4))
    solcurve(ax, F_ymx, 0.0, -0.5, -3.4, 3.4, c=ORANGE, lw=2.0, ylim=(-3.4, 3.4))
    ax.text(-2.0, 2.5, "concave up", fontsize=11.5, color=GREEN, ha="center", va="center",
            bbox=dict(fc="white", ec="none", pad=1.0), zorder=7)
    save(fig, "p05_regions")


def p06_family():
    fig, ax = plt.subplots(figsize=(2.6, 2.8))
    boxaxes(ax, (-1.6, 1.6), (-4.6, 4.6), xticks=[-1.5, -1, -0.5, 0, 0.5, 1, 1.5], yticks=range(-4, 5, 2))
    ax.set_xticklabels(["", "$-1$", "", "$0$", "", "$1$", ""], fontsize=10)
    for A in (-2, -1, -0.5, 0.5, 1, 2):
        solcurve(ax, F_2xy, 0.0, A, -1.6, 1.6, c=BLUE, lw=1.8, ylim=(-4.6, 4.6))
    ax.plot([-1.6, 1.6], [0, 0], color=RED, lw=2.6, zorder=5)
    ax.plot([0], [0], "o", ms=7, color=RED, zorder=6)
    ax.text(1.0, 0.2, "$A=0$", fontsize=10, color=RED, va="bottom", ha="center")
    save(fig, "p06_family")


def p06_hyperbolas():
    fig, ax = plt.subplots(figsize=(2.8, 2.8))
    boxaxes(ax, (-3.4, 3.4), (-3.4, 3.4), xticks=range(-3, 4), yticks=range(-3, 4))
    ax.set_aspect("equal")
    slopefield(ax, F_xovery, range(-3, 4), [-3, -2, -1, 1, 2, 3], L=0.5, c="#8a99a8", lw=1.2)
    X, Y = np.meshgrid(np.linspace(-3.4, 3.4, 600), np.linspace(-3.4, 3.4, 600))
    Z = Y ** 2 - X ** 2
    ax.contour(X, Y, Z, levels=[1, 4], colors=[BLUE], linewidths=2.0, linestyles="solid", zorder=5)
    ax.contour(X, Y, Z, levels=[-4, -1], colors=[ORANGE], linewidths=2.0, linestyles="solid", zorder=5)
    save(fig, "p06_hyperbolas")


if __name__ == "__main__":
    for f in (p05_tangent, p05_extrema, p05_regions, p06_family, p06_hyperbolas):
        f()
    print("figures done")
