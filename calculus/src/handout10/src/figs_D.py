import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *
from scipy.integrate import quad

PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevD_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


# ---------- Example 7.1: x = 2t, y = 4t - t^2, velocity vectors at t = 1, 2, 3, acceleration at t = 1 ----------
def ball():
    fig, ax = plt.subplots(figsize=(3.3, 2.55))
    axes(ax, (-0.5, 9.2), (-0.5, 5.9), xticks=[2, 4, 6, 8], yticks=[1, 2, 3, 4, 5])
    ax.set_aspect("equal")
    X = lambda t: 2 * t
    Y = lambda t: 4 * t - t**2
    param(ax, X, Y, 0, 4, arrows=[0.5, 3.6])
    for t0 in (1, 2, 3):
        closedpt(ax, X(t0), Y(t0))
    vec(ax, (2, 3), (2, 2))
    vec(ax, (4, 4), (2, 0))
    vec(ax, (6, 3), (2, -2))
    vec(ax, (2, 3), (0, -2), c=GREEN)
    ax.text(4.05, 5.05, r"$\mathbf{v}(1)$", color=RED, fontsize=11, ha="left", va="center", bbox=WB, zorder=8)
    ax.text(6.2, 4.45, r"$\mathbf{v}(2)$", color=RED, fontsize=11, ha="left", va="center", bbox=WB, zorder=8)
    ax.text(8.2, 1.35, r"$\mathbf{v}(3)$", color=RED, fontsize=11, ha="left", va="center", bbox=WB, zorder=8)
    ax.text(2.2, 1.35, r"$\mathbf{a}(1)$", color=GREEN, fontsize=11, ha="left", va="center", bbox=WB, zorder=8)
    done(fig, "p07_ball")


# ---------- Example 7.3: v = <(t-1)(t-3), (t-1)(t-2)>, path from the origin ----------
def direction():
    X = lambda t: t**3 / 3 - 2 * t**2 + 3 * t
    Y = lambda t: t**3 / 3 - 1.5 * t**2 + 2 * t
    fig, ax = plt.subplots(figsize=(2.05, 3.0))
    ax.set_xlim(-0.75, 1.75)
    ax.set_ylim(-0.25, 3.75)
    ax.set_aspect("equal")
    ax.set_xticks([0, 1])
    ax.set_yticks([0, 1, 2, 3])
    ax.grid(True, color="#dddddd", linewidth=0.6, zorder=0)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xlabel("x", fontsize=12, style="italic", labelpad=1)
    ax.set_ylabel("y", fontsize=12, style="italic", rotation=0, labelpad=8)
    param(ax, X, Y, 0, 3.6, arrows=[0.55, 1.5, 2.55, 3.4])
    for t0, lab, off, ha in ((0, "$t = 0$", (0.1, -0.05), "left"), (1, "$t = 1$", (0.08, 0.05), "left"),
                             (2, "$t = 2$", (-0.2, 0.32), "left"), (3, "$t = 3$", (0.1, 0.0), "left")):
        closedpt(ax, X(t0), Y(t0), c=BLUE if t0 != 1 else ORANGE)
        ax.text(X(t0) + off[0], Y(t0) + off[1], lab, fontsize=10.5, ha=ha, va="center", bbox=WB, zorder=8)
    vec(ax, (X(2), Y(2)), (-1, 0))
    vec(ax, (X(3), Y(3)), (0, 2))
    ax.text(X(2) - 1.25, Y(2) + 0.2, r"$\mathbf{v}(2)$", color=RED, fontsize=10.5, ha="left", va="bottom", bbox=WB, zorder=8)
    ax.text(-0.08, 3.25, r"$\mathbf{v}(3)$", color=RED, fontsize=10.5, ha="right", va="center", bbox=WB, zorder=8)
    ax.text(1.5, 0.95, "rest", color=ORANGE, fontsize=10.5, ha="center", va="bottom", zorder=8)
    done(fig, "p07_dir")


# ---------- Example 7.6: circle of radius 3, v and a at t = pi/3 ----------
def circ():
    fig, ax = plt.subplots(figsize=(2.6, 2.6))
    axes(ax, (-3.9, 3.9), (-3.9, 4.6), xticks=[-3, 3], yticks=[-3, 3], ticklabels=False)
    ax.set_aspect("equal")
    ax.text(3.15, -0.3, "3", fontsize=10.5, ha="left", va="top", zorder=8)
    ax.text(-3.15, -0.3, "$-3$", fontsize=10.5, ha="right", va="top", zorder=8)
    ax.text(0.2, -3.25, "$-3$", fontsize=10.5, ha="left", va="top", zorder=8)
    param(ax, lambda t: 3 * np.cos(t), lambda t: 3 * np.sin(t), 0, 2 * np.pi, arrows=[np.pi * 0.85, np.pi * 1.6])
    t0 = np.pi / 3
    P = (3 * np.cos(t0), 3 * np.sin(t0))
    closedpt(ax, *P)
    vec(ax, P, (-3 * np.sin(t0), 3 * np.cos(t0)))
    vec(ax, P, (-3 * np.cos(t0), -3 * np.sin(t0)), c=GREEN)
    ax.text(-1.25, 4.3, r"$\mathbf{v}$", color=RED, fontsize=12, ha="center", va="center", bbox=WB, zorder=8)
    ax.text(1.15, 0.95, r"$\mathbf{a}$", color=GREEN, fontsize=12, ha="center", va="center", bbox=WB, zorder=8)
    ax.text(P[0] + 0.25, P[1] + 0.1, r"$t = \frac{\pi}{3}$", fontsize=10.5, ha="left", va="bottom", bbox=WB, zorder=8)
    done(fig, "p07_circle")


# ---------- Example 8.3: x = t^2, y = t^3 on [0, 2] and the displacement vector ----------
def disp():
    fig, ax = plt.subplots(figsize=(1.75, 3.0))
    axes(ax, (-0.5, 5.2), (-0.6, 9.2), xticks=[2, 4], yticks=[2, 4, 6, 8])
    param(ax, lambda t: t**2, lambda t: t**3, 0, 2, arrows=[1.0, 1.65])
    vec(ax, (0, 0), (4, 8))
    closedpt(ax, 0, 0); closedpt(ax, 4, 8)
    ax.text(4.0, 8.4, "$(4, 8)$", fontsize=10.5, ha="center", va="bottom", zorder=8)
    ax.text(3.15, 2.2, "path", color=BLUE, fontsize=10.5, ha="center", va="center", bbox=WB, zorder=8)
    done(fig, "p08_disp")


# ---------- Example 8.5(a): out and back along a segment ----------
def back():
    fig, ax = plt.subplots(figsize=(2.1, 2.5))
    axes(ax, (-0.5, 1.75), (-0.4, 2.6), xticks=[1], yticks=[1, 2])
    ax.set_aspect("equal")
    ax.plot([0, 1], [0, 2], color=BLUE, lw=2.2, zorder=3)
    n = np.array([2, -1]) / np.sqrt(5)
    d = 0.16
    # out (t from 0 to pi/2), drawn right of the segment
    ax.annotate("", xy=(0.82 + d * n[0], 1.64 + d * n[1]), xytext=(0.18 + d * n[0], 0.36 + d * n[1]),
                arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=1.4), zorder=5)
    ax.annotate("", xy=(0.18 - d * n[0], 0.36 - d * n[1]), xytext=(0.82 - d * n[0], 1.64 - d * n[1]),
                arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.4), zorder=5)
    closedpt(ax, 0, 0); closedpt(ax, 1, 2)
    ax.text(0.75, 0.75, "out", color=ORANGE, fontsize=10.5, ha="left", va="center", zorder=8)
    ax.text(-0.08, 1.5, "back", color=GREEN, fontsize=10.5, ha="right", va="center", zorder=8)
    ax.text(1.08, 2.0, r"$t = \frac{\pi}{2}$", fontsize=10.5, ha="left", va="center", zorder=8)
    ax.text(0.12, -0.2, r"$t = 0, \pi$", fontsize=10.5, ha="left", va="center", zorder=8)
    done(fig, "p08_back")


# ---------- Example 8.7: x' = e^(t/2) - 2, y' = sin(t^2), start (1, 2) ----------
def ap():
    ts = np.linspace(0, 3, 601)
    xs = np.array([1 + quad(lambda u: np.exp(u / 2) - 2, 0, t)[0] for t in ts])
    ys = np.array([2 + quad(lambda u: np.sin(u * u), 0, t)[0] for t in ts])
    fig, ax = plt.subplots(figsize=(2.6, 1.95))
    ax.set_xlim(-0.05, 2.35)
    ax.set_ylim(1.6, 3.15)
    ax.set_aspect("equal")
    ax.set_xticks([0, 1, 2])
    ax.set_yticks([2, 3])
    ax.grid(True, color="#dddddd", linewidth=0.6, zorder=0)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    ax.set_xlabel("x", fontsize=12, style="italic", labelpad=1)
    ax.set_ylabel("y", fontsize=12, style="italic", rotation=0, labelpad=8)
    ax.plot(xs, ys, color=BLUE, lw=2.2, zorder=3)
    for ta in (0.6, 2.2, 2.75):
        i = int(round(ta / 3 * 600))
        ax.annotate("", xy=(xs[i + 1], ys[i + 1]), xytext=(xs[i - 1], ys[i - 1]),
                    arrowprops=dict(arrowstyle="-|>,head_length=0.7,head_width=0.35", color=BLUE, lw=0, mutation_scale=13), zorder=4)
    i1 = int(np.argmin(xs))
    closedpt(ax, xs[0], ys[0]); closedpt(ax, xs[-1], ys[-1]); closedpt(ax, xs[i1], ys[i1], c=RED)
    ax.plot([xs[i1], xs[i1]], [1.6, ys[i1]], color=RED, lw=0.9, ls="--", zorder=2)
    ax.text(xs[0] + 0.05, ys[0] - 0.08, "$t = 0$", fontsize=10.5, ha="left", va="top", bbox=WB, zorder=8)
    ax.text(xs[-1], ys[-1] + 0.1, "$t = 3$", fontsize=10.5, ha="center", va="bottom", bbox=WB, zorder=8)
    ax.text(xs[i1] + 0.06, 1.72, r"$t \approx 1.386$", fontsize=10.5, ha="left", va="center", bbox=WB, zorder=8)
    done(fig, "p08_ap")


ball(); direction(); circ(); disp(); back(); ap()
