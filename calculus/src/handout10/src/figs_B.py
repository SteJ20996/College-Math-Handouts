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


# ---------- Example 3.4: x = t^2 + 1, y = t^3 - 3t, -2 <= t <= 2 ----------
def concave():
    fig, ax = plt.subplots(figsize=(2.6, 2.45))
    axes(ax, (-0.4, 7.3), (-2.95, 3.0), xticks=[2, 3, 4, 5], yticks=[-2, -1, 1, 2])
    ax.set_xticklabels(["2", "3", "", "5"])
    X = lambda t: t**2 + 1
    Y = lambda t: t**3 - 3 * t
    # t < 0 part (concave down) in orange, t > 0 part (concave up) in blue
    param(ax, X, Y, -2, 0, c=ORANGE, arrows=[-1.55, -0.45])
    param(ax, X, Y, 0, 2, c=BLUE, arrows=[0.45, 1.55])
    for tt, ha, va, px, py in ((-2, "left", "center", 5.3, -2.05), (-1, "center", "bottom", 2.0, 2.18),
                               (0, "left", "center", 1.2, 0.32), (1, "center", "top", 2.0, -2.18),
                               (2, "left", "center", 5.3, 2.05)):
        closedpt(ax, X(tt), Y(tt), GRAY)
        ax.text(px, py, f"$t = {tt}$", fontsize=10, ha=ha, va=va, bbox=WB, zorder=7)
    # each label sits beside the end of its own branch: blue (t > 0) ends at (5, 2), orange (t < 0) starts at (5, -2)
    ax.text(5.3, 1.05, "concave\nup", fontsize=10, color=BLUE, ha="left", va="center", bbox=WB, zorder=7)
    ax.text(5.3, -1.05, "concave\ndown", fontsize=10, color=ORANGE, ha="left", va="center", bbox=WB, zorder=7)
    done(fig, "p03_concave")


# ---------- Example 3.5: x = t^2 - 2t, y = t^3 + t, tangent at t = -1, point (3, -2) ----------
def tangent():
    fig, ax = plt.subplots(figsize=(2.3, 2.45))
    axes(ax, (-0.6, 7.6), (-8.4, 1.4), xticks=[2, 4, 6], yticks=[-6, -4, -2])
    X = lambda t: t**2 - 2 * t
    Y = lambda t: t**3 + t
    param(ax, X, Y, -1.8, -0.2, arrows=[-1.5, -0.45])
    for lab in ax.get_xticklabels():
        lab.set_va("bottom")
    ax.tick_params(axis="x", pad=-4, direction="inout")
    ax.xaxis.set_tick_params(labelbottom=True)
    xs = np.linspace(0.2, 7.2, 50)
    ax.plot(xs, -2 - (xs - 3), color=RED, lw=1.4, ls="--", zorder=4)
    closedpt(ax, 3, -2, BLUE)
    ax.text(3.35, -1.75, "$(3, {-2})$", fontsize=10.5, ha="left", va="bottom", bbox=WB, zorder=7)
    ax.text(5.6, -3.9, "tangent", fontsize=10, color=RED, ha="left", va="bottom", bbox=WB, zorder=7)
    ax.text(2.75, -2.45, "$t = -1$", fontsize=10, ha="right", va="top", bbox=WB, zorder=7)
    done(fig, "p03_tangent")


# ---------- Lesson 4: one short piece of a parametric curve ----------
def pieces():
    fig, ax = plt.subplots(figsize=(2.3, 2.0))
    ax.set_xlim(-0.2, 3.4); ax.set_ylim(-0.25, 2.6); ax.axis("off")
    X = lambda t: 0.3 + 0.8 * t + 0.22 * t**2
    Y = lambda t: 0.3 + 1.7 * np.sin(0.75 * t)
    param(ax, X, Y, 0, 2.5, c="#7fa6d6", lw=3.0, arrows=[0.5])
    t0, t1 = 0.95, 1.6
    P = (X(t0), Y(t0)); Q = (X(t1), Y(t1))
    ax.plot([P[0], Q[0]], [P[1], Q[1]], color=ORANGE, lw=2.0, zorder=5)
    ax.plot([P[0], Q[0]], [P[1], P[1]], color=GREEN, lw=1.4, ls="--", zorder=4)
    ax.plot([Q[0], Q[0]], [P[1], Q[1]], color=GREEN, lw=1.4, ls="--", zorder=4)
    closedpt(ax, *P, ORANGE); closedpt(ax, *Q, ORANGE)
    ax.text((P[0] + Q[0]) / 2, P[1] - 0.1, r"$\Delta x$", fontsize=11, color=GREEN, ha="center", va="top", zorder=7)
    ax.text(Q[0] + 0.08, (P[1] + Q[1]) / 2, r"$\Delta y$", fontsize=11, color=GREEN, ha="left", va="center", zorder=7)
    ax.text(P[0] - 0.08, P[1] + 0.02, "$t$", fontsize=11, ha="right", va="bottom", zorder=7)
    ax.text(Q[0] - 0.08, Q[1] + 0.1, r"$t + \Delta t$", fontsize=11, ha="right", va="bottom", bbox=WB, zorder=7)
    done(fig, "p04_pieces")


# ---------- Example 4.4: the astroid x = cos^3 t, y = sin^3 t ----------
def astroid():
    fig, ax = plt.subplots(figsize=(2.15, 2.15))
    axes(ax, (-1.35, 1.45), (-1.35, 1.45), xticks=[-1, 1], yticks=[-1, 1])
    X = lambda t: np.cos(t)**3
    Y = lambda t: np.sin(t)**3
    param(ax, X, Y, 0, 2 * np.pi, c="#9dbde3", lw=1.6)
    param(ax, X, Y, 0, np.pi / 2, c=BLUE, lw=2.8, arrows=[np.pi / 4])
    closedpt(ax, 1, 0); closedpt(ax, 0, 1)
    ax.text(1.0, 0.13, "$t = 0$", fontsize=10, ha="left", va="bottom", bbox=WB, zorder=7)
    ax.text(0.12, 1.02, r"$t = \dfrac{\pi}{2}$", fontsize=10, ha="left", va="center", bbox=WB, zorder=7)
    done(fig, "p04_astroid")


# ---------- Going further: one arch of the cycloid ----------
def cycloid():
    fig, ax = plt.subplots(figsize=(2.6, 1.45))
    axes(ax, (-0.4, 7.0), (-0.3, 2.6), xticks=[np.pi, 2 * np.pi], yticks=[1, 2])
    ax.set_xticklabels([r"$\pi$", r"$2\pi$"])
    ax.set_aspect("equal")
    X = lambda t: t - np.sin(t)
    Y = lambda t: 1 - np.cos(t)
    param(ax, X, Y, 0, 2 * np.pi, arrows=[1.3, 5.0])
    tw = 2.2
    th = np.linspace(0, 2 * np.pi, 200)
    ax.plot(tw + np.cos(th), 1 + np.sin(th), color=GRAY, lw=1.0, ls="--", zorder=2)
    ax.plot([tw, X(tw)], [1, Y(tw)], color=GRAY, lw=1.0, zorder=2)
    closedpt(ax, X(tw), Y(tw), ORANGE)
    done(fig, "p04_cycloid")


if __name__ == "__main__":
    concave(); tangent(); pieces(); astroid(); cycloid()
    print("ok")
