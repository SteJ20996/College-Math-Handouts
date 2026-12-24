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


# ---------- Lesson 5, first section: the vector <3, 4> drawn at two places ----------
def vectors():
    fig, ax = plt.subplots(figsize=(3.2, 2.3))
    axes(ax, (-0.6, 8.0), (-1.6, 4.9), xticks=[1, 2, 3, 4, 5, 6, 7], yticks=[1, 2, 3, 4])
    ax.set_aspect("equal")
    ax.set_xticklabels(["1", "2", "3", "", "5", "6", "7"])
    ax.plot([0, 3], [0, 0], color=GREEN, lw=1.5, ls="--", zorder=4)
    ax.plot([3, 3], [0, 4], color=GREEN, lw=1.5, ls="--", zorder=4)
    vec(ax, (0, 0), (3, 4), c=BLUE, lw=2.0)
    ax.text(2.3, 0.12, "3", color=GREEN, fontsize=11, ha="center", va="bottom", bbox=WB, zorder=7)
    ax.text(3.12, 1.6, "4", color=GREEN, fontsize=11, ha="left", va="center", zorder=7)
    ax.text(1.55, 2.75, r"$\langle 3, 4\rangle$", color=BLUE, fontsize=11, ha="right", va="center", bbox=WB, zorder=7)
    # the same vector from (4, -1)
    vec(ax, (4, -1), (3, 4), c=BLUE, lw=2.0)
    closedpt(ax, 4, -1, GRAY)
    ax.text(4.1, -1.25, "$(4, {-1})$", fontsize=10.5, ha="left", va="top", bbox=WB, zorder=7)
    ax.text(5.85, 0.75, r"$\langle 3, 4\rangle$", color=BLUE, fontsize=11, ha="left", va="center", bbox=WB, zorder=7)
    done(fig, "p05_vectors")


# ---------- Example 5.2: r(t) = <2t - 1, t^2> with position vectors ----------
def position():
    fig, ax = plt.subplots(figsize=(3.0, 2.5))
    axes(ax, (-4.2, 4.2), (-0.6, 4.9), xticks=[-3, 1, 2, 3], yticks=[1, 2, 3, 4])
    ax.set_aspect("equal")
    X = lambda t: 2 * t - 1
    Y = lambda t: t**2
    param(ax, X, Y, -1.3, 2.1, arrows=[-0.5, 1.6])
    pts = [(-1, "left"), (0, "below"), (1, "right"), (2, "right")]
    for t0, where in pts:
        p = (X(t0), Y(t0))
        if t0 != 0:
            vec(ax, (0, 0), p, c=GRAY, lw=1.3, ms=11)
        closedpt(ax, *p)
    ax.text(-3.0, 1.35, "$t = -1$", fontsize=10.5, ha="center", va="bottom", bbox=WB, zorder=7)
    ax.text(-1.0, -0.2, "$t = 0$", fontsize=10.5, ha="center", va="top", bbox=WB, zorder=7)
    ax.text(1.2, 0.85, "$t = 1$", fontsize=10.5, ha="left", va="center", bbox=WB, zorder=7)
    ax.text(2.7, 4.25, "$t = 2$", fontsize=10.5, ha="right", va="center", bbox=WB, zorder=7)
    ax.text(1.25, 2.55, r"$\mathbf{r}(2)$", fontsize=11, color="#555555", ha="center", va="center", bbox=WB, zorder=7)
    done(fig, "p05_position")


# ---------- Example 5.5: ellipse r(t) = <2 cos t, sin t>, r(pi/4) and r'(pi/4) ----------
def tangent():
    fig, ax = plt.subplots(figsize=(3.2, 2.2))
    axes(ax, (-2.5, 2.7), (-1.35, 1.75), xticks=[-1, 1], yticks=[])
    ax.text(-0.1, 1.05, "1", fontsize=10.5, ha="right", va="bottom")
    ax.text(-0.1, -1.05, "\u22121", fontsize=10.5, ha="right", va="top")
    for xx, ha in ((2.12, "left"), (-2.12, "right")):
        ax.text(xx, -0.08, f"{xx:+.0f}".replace("+", "").replace("-", "\u2212"), fontsize=10.5, ha=ha, va="top")
    ax.set_aspect("equal")
    param(ax, lambda t: 2 * np.cos(t), lambda t: np.sin(t), 0, 2 * np.pi, arrows=[2.2, 4.3, 5.9])
    P = (np.sqrt(2), np.sqrt(2) / 2)
    V = (-np.sqrt(2), np.sqrt(2) / 2)
    s = np.linspace(-1.15, 1.0, 2)
    ax.plot(P[0] + s * V[0], P[1] + s * V[1], color=ORANGE, lw=1.2, ls="--", zorder=2)
    vec(ax, (0, 0), P, c=GREEN, lw=1.6)
    vec(ax, P, V, c=RED, lw=2.0)
    closedpt(ax, *P)
    ax.text(0.62, 0.36, r"$\mathbf{r}(\frac{\pi}{4})$", color=GREEN, fontsize=11, ha="right", va="bottom", bbox=WB, zorder=7)
    ax.text(-0.2, 1.5, r"$\mathbf{r}'(\frac{\pi}{4})$", color=RED, fontsize=11, ha="right", va="center", bbox=WB, zorder=7)
    ax.text(1.55, 0.88, r"$(\sqrt{2}, \frac{\sqrt{2}}{2})$", fontsize=10.5, ha="left", va="bottom", bbox=WB, zorder=7)
    done(fig, "p05_tangent")


# ---------- Example 6.3(c): r(t) = <t^3 - 3t + 1, t^2>, net change r(2) - r(0) ----------
def netchange():
    fig, ax = plt.subplots(figsize=(2.6, 2.6))
    axes(ax, (-2.6, 3.8), (-0.6, 4.7), xticks=[-1, 2, 3], yticks=[1, 3, 4])
    ax.set_aspect("equal")
    X = lambda t: t**3 - 3 * t + 1
    Y = lambda t: t**2
    param(ax, X, Y, 0, 2, arrows=[0.6, 1.35, 1.8])
    vec(ax, (1, 0), (2, 4), c=RED, lw=1.8)
    closedpt(ax, 1, 0); closedpt(ax, 3, 4); closedpt(ax, -1, 1)
    ax.text(1.0, -0.18, r"$\mathbf{r}(0)$", fontsize=10.5, ha="center", va="top", bbox=WB, zorder=7)
    ax.text(2.85, 4.45, r"$\mathbf{r}(2)$", fontsize=10.5, ha="right", va="center", bbox=WB, zorder=7)
    ax.text(-1.15, 1.0, "$t = 1$", fontsize=10.5, ha="right", va="center", bbox=WB, zorder=7)
    ax.text(2.35, 1.55, r"$\langle 2, 4\rangle$", color=RED, fontsize=11, ha="left", va="center", bbox=WB, zorder=7)
    done(fig, "p06_netchange")


# ---------- Example 6.4(a): r(t) = <3 cos t, 2 sin t> + C, the choice C = <1, -1> ----------
def family():
    fig, ax = plt.subplots(figsize=(3.3, 2.5))
    axes(ax, (-3.6, 4.9), (-3.5, 2.6), xticks=[-1, 1, 2], yticks=[])
    ax.set_aspect("equal")
    X = lambda t: 3 * np.cos(t)
    Y = lambda t: 2 * np.sin(t)
    param(ax, X, Y, 0, 2 * np.pi, c="#9db7d8", lw=1.6, ls="--", arrows=[])
    param(ax, lambda t: X(t) + 1, lambda t: Y(t) - 1, 0, 2 * np.pi, c=BLUE, lw=2.4, arrows=[1.2, 3.6, 5.4])
    vec(ax, (3, 0), (1, -1), c=RED, lw=1.6, ms=11)
    closedpt(ax, 3, 0, "#9db7d8"); closedpt(ax, 4, -1, BLUE)
    closedpt(ax, 1, -1, GRAY)
    ax.text(4.1, -1.15, "$(4, {-1})$", fontsize=10.5, ha="left", va="top", bbox=WB, zorder=7)
    ax.text(1.15, -1.15, "center", fontsize=10, color="#555555", ha="left", va="top", bbox=WB, zorder=7)
    done(fig, "p06_family")


if __name__ == "__main__":
    vectors(); position(); tangent(); netchange(); family()
