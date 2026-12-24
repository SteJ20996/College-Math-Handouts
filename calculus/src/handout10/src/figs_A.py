import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevA_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


# ---------- Example 1.1: x = t^2 - 2t, y = t + 1, -1 <= t <= 3, plotted from a table ----------
def table_path():
    X = lambda t: t**2 - 2 * t
    Y = lambda t: t + 1
    fig, ax = plt.subplots(figsize=(2.6, 2.45))
    boxaxes(ax, (-2.6, 5.0), (-0.5, 4.7), xticks=[-2, -1, 0, 1, 2, 3, 4], yticks=[0, 1, 2, 3, 4])
    param(ax, X, Y, -1, 3, arrows=[-0.5, 0.55, 1.45, 2.5])
    for t0 in (-1, 0, 1, 2, 3):
        closedpt(ax, X(t0), Y(t0))
    labs = {-1: (3.2, 0.12, "left", "bottom"), 0: (0.18, 1.22, "left", "bottom"), 1: (-1.12, 2.22, "right", "bottom"),
            2: (0.22, 2.82, "left", "top"), 3: (3.1, 3.75, "left", "top")}
    for t0, (lx, ly, ha, va) in labs.items():
        ax.text(lx, ly, f"$t = {t0}$", fontsize=10.5, ha=ha, va=va, bbox=WB, zorder=7)
    done(fig, "p01_table")


# ---------- Example 1.3: x = t^2, y = t^4 gives only the right half of y = x^2 ----------
def halfpar():
    fig, ax = plt.subplots(figsize=(2.5, 2.3))
    boxaxes(ax, (-2.2, 2.6), (-0.3, 4.5), xticks=[-2, -1, 0, 1, 2], yticks=[0, 1, 2, 3, 4])
    xs = np.linspace(-2.0, 0, 200)
    ax.plot(xs, xs**2, color=GRAY, lw=1.4, ls="--", zorder=2)
    X = lambda t: t**2
    Y = lambda t: t**4
    param(ax, X, Y, 0, np.sqrt(2.0), arrows=[0.95, 1.27])
    closedpt(ax, 0, 0)
    ax.text(-1.45, 3.45, "not on\nthe path", fontsize=10, color=GRAY, ha="left", va="center", bbox=WB, zorder=7)
    ax.text(1.5, 0.95, "$x = t^2$\n$y = t^4$", fontsize=10.5, color=BLUE, ha="left", va="center", bbox=WB, zorder=7)
    done(fig, "p01_halfpar")


# ---------- Example 1.4(c): ellipse x = 4 cos t, y = 2 sin t ----------
def ellipse():
    X = lambda t: 4 * np.cos(t)
    Y = lambda t: 2 * np.sin(t)
    fig, ax = plt.subplots(figsize=(2.7, 1.8))
    boxaxes(ax, (-5.0, 6.0), (-2.7, 3.1), xticks=[-4, -2, 0, 2, 4], yticks=[-2, 0, 2])
    ax.set_aspect("equal")
    param(ax, X, Y, 0, 2 * np.pi, arrows=[0.8, 2.35, 3.95, 5.5])
    closedpt(ax, 4, 0, RED)
    closedpt(ax, 0, 2)
    ax.text(4.25, 0.55, "$t = 0$", fontsize=10.5, color=RED, ha="left", va="bottom", bbox=WB, zorder=7)
    ax.text(0.35, 2.3, r"$t = \dfrac{\pi}{2}$", fontsize=10.5, ha="left", va="bottom", bbox=WB, zorder=7)
    done(fig, "p01_ellipse")


# ---------- Example 1.5: the unit circle, counterclockwise and clockwise ----------
def circles():
    fig, axs = plt.subplots(1, 2, figsize=(4.4, 2.15))
    data = [(lambda t: np.cos(t), lambda t: np.sin(t), "(a)", 1),
            (lambda t: np.cos(t), lambda t: -np.sin(t), "(b)", -1)]
    for ax, (X, Y, title, s) in zip(axs, data):
        boxaxes(ax, (-1.45, 1.9), (-1.85, 1.85), xticks=[-1, 0, 1], yticks=[-1, 0, 1])
        ax.set_aspect("equal")
        param(ax, X, Y, 0, 2 * np.pi, arrows=[0.75, 2.4, 3.9, 5.5])
        closedpt(ax, 1, 0, RED)
        closedpt(ax, 0, s)
        ax.text(1.12, 0.12, "$t = 0$", fontsize=10.5, color=RED, ha="left", va="bottom", bbox=WB, zorder=7)
        ax.text(0.15, s * 1.1, r"$t = \dfrac{\pi}{2}$", fontsize=10.5, ha="left", va="bottom" if s > 0 else "top",
                bbox=WB, zorder=7)
        ax.text(-1.38, 1.78, title, fontsize=10.5, ha="left", va="top", bbox=WB, zorder=7)
    fig.subplots_adjust(wspace=0.55)
    done(fig, "p01_circles")


# ---------- Example 2.3: x = t^2 - 1, y = t^3 - t crosses itself at the origin ----------
def cross():
    X = lambda t: t**2 - 1
    Y = lambda t: t**3 - t
    fig, ax = plt.subplots(figsize=(2.3, 1.8))
    boxaxes(ax, (-1.3, 2.45), (-1.5, 1.5), xticks=[-1, 0, 1], yticks=[-1, 0, 1])
    ax.set_aspect("equal")
    xs = np.linspace(-1.05, 1.25, 50)
    ax.plot(xs, xs, color=RED, lw=1.3, ls="--", zorder=2)
    ax.plot(xs, -xs, color=GREEN, lw=1.3, ls="--", zorder=2)
    param(ax, X, Y, -1.4, 1.4, arrows=[-1.22, -0.5, 0.5, 1.22])
    closedpt(ax, 0, 0, "k")
    ax.text(1.33, 1.25, "slope 1\n$(t = 1)$", fontsize=10, color=RED, ha="left", va="center", bbox=WB, zorder=7)
    ax.text(1.33, -1.25, "slope $-1$\n$(t = -1)$", fontsize=10, color=GREEN, ha="left", va="center", bbox=WB, zorder=7)
    done(fig, "p02_cross")


# ---------- Example 2.4: x = t^2, y = t^3 - 3t, horizontal and vertical tangents ----------
def tangents():
    X = lambda t: t**2
    Y = lambda t: t**3 - 3 * t
    fig, ax = plt.subplots(figsize=(2.5, 2.1))
    boxaxes(ax, (-1.4, 4.7), (-3.2, 3.3), xticks=[0, 1, 2, 3, 4], yticks=[-2, 0, 2])
    param(ax, X, Y, -2.05, 2.05, arrows=[-1.6, -0.5, 0.55, 1.6])
    ax.plot([0.35, 1.65], [2, 2], color=RED, lw=1.5, zorder=4)
    ax.plot([0.35, 1.65], [-2, -2], color=RED, lw=1.5, zorder=4)
    ax.plot([0, 0], [-0.75, 0.75], color=GREEN, lw=1.8, zorder=4)
    closedpt(ax, 1, 2, RED); closedpt(ax, 1, -2, RED); closedpt(ax, 0, 0, GREEN)
    ax.text(1.0, 2.35, "$t = -1$", fontsize=10.5, color=RED, ha="center", va="bottom", bbox=WB, zorder=7)
    ax.text(1.0, -2.35, "$t = 1$", fontsize=10.5, color=RED, ha="center", va="top", bbox=WB, zorder=7)
    ax.text(-0.12, 1.15, "$t = 0$", fontsize=10.5, color=GREEN, ha="right", va="center", bbox=WB, zorder=7)
    done(fig, "p02_tangents")


# ---------- Example 2.5: ellipse x = 3 cos t, y = 2 sin t, the four tangent points ----------
def ell_tan():
    X = lambda t: 3 * np.cos(t)
    Y = lambda t: 2 * np.sin(t)
    fig, ax = plt.subplots(figsize=(2.55, 2.0))
    boxaxes(ax, (-4.0, 4.0), (-2.7, 2.7), xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[-2, -1, 0, 1, 2])
    ax.set_aspect("equal")
    param(ax, X, Y, 0, 2 * np.pi, arrows=[0.8, 2.35, 3.95, 5.5])
    for (px, py) in ((0, 2), (0, -2)):
        ax.plot([px - 1.0, px + 1.0], [py, py], color=RED, lw=1.5, zorder=4)
        closedpt(ax, px, py, RED)
    for (px, py) in ((3, 0), (-3, 0)):
        ax.plot([px, px], [py - 0.8, py + 0.8], color=GREEN, lw=1.8, zorder=4)
        closedpt(ax, px, py, GREEN)
    done(fig, "p02_ellipse")


if __name__ == "__main__":
    table_path(); halfpar(); ellipse(); circles()
    cross(); tangents(); ell_tan()
