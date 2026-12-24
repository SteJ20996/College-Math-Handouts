import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevF_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


# ---------- Example 11.1: y = x^2 on [0, 2] with a broken line of 4 pieces ----------
def pieces():
    fig, ax = plt.subplots(figsize=(2.35, 2.2))
    axes(ax, (-0.25, 2.75), (-0.4, 4.6), xticks=[0.5, 1, 1.5, 2], yticks=[1, 2, 3, 4])
    ax.set_xticklabels([r"$\frac{1}{2}$", "1", r"$\frac{3}{2}$", "2"])
    f = lambda x: x**2
    curve(ax, f, 0, 2.08, lw=3.4, c="#7fa6d6")
    xs = np.linspace(0, 2, 5)
    ax.plot(xs, f(xs), color=ORANGE, lw=1.6, zorder=4)
    for x0 in xs:
        closedpt(ax, x0, f(x0), ORANGE)
    # legs of the last piece
    ax.plot([1.5, 2], [2.25, 2.25], color=GREEN, lw=1.5, ls="--", zorder=4)
    ax.plot([2, 2], [2.25, 4], color=GREEN, lw=1.5, ls="--", zorder=4)
    ax.text(1.75, 2.12, r"$\Delta x$", fontsize=11, color=GREEN, ha="center", va="top", bbox=WB, zorder=7)
    ax.text(2.07, 3.1, r"$\Delta y$", fontsize=11, color=GREEN, ha="left", va="center", zorder=7)
    ax.text(0.95, 3.2, "$y = x^2$", fontsize=11, color=BLUE, ha="center", va="bottom", bbox=WB, zorder=7)
    done(fig, "p11_pieces")


# ---------- Example 11.2(b): arc of the circle of radius 2 from x = 0 to x = 1 ----------
def circle():
    fig, ax = plt.subplots(figsize=(2.0, 2.0))
    axes(ax, (-0.35, 2.6), (-0.35, 2.6), xticks=[1, 2], yticks=[1, 2])
    ax.set_yticklabels(["1", ""])
    ax.text(-0.3, 2.0, "2", fontsize=10.5, ha="right", va="center")
    th = np.linspace(0, np.pi / 2, 300)
    ax.plot(2 * np.cos(th), 2 * np.sin(th), color=GRAY, lw=1.2, ls="--", zorder=2)
    th2 = np.linspace(np.pi / 3, np.pi / 2, 200)
    ax.plot(2 * np.cos(th2), 2 * np.sin(th2), color=BLUE, lw=3.0, zorder=4)
    ax.plot([0, 1], [0, np.sqrt(3)], color=ORANGE, lw=1.2, zorder=3)
    ax.plot([1, 1], [0, np.sqrt(3)], color=GRAY, lw=0.9, ls=":", zorder=3)
    closedpt(ax, 0, 2); closedpt(ax, 1, np.sqrt(3))
    a = np.linspace(np.pi / 3, np.pi / 2, 50)
    ax.plot(0.55 * np.cos(a), 0.55 * np.sin(a), color=ORANGE, lw=1.2, zorder=3)
    ax.text(0.2, 0.86, r"$\frac{\pi}{6}$", fontsize=12, color=ORANGE, ha="center", va="center", zorder=7)
    ax.text(1.08, 1.86, r"$(1, \sqrt{3})$", fontsize=10.5, ha="left", va="bottom", bbox=WB, zorder=7)
    ax.text(1.2, 0.42, r"$r = 2$", fontsize=10.5, color=GRAY, ha="left", va="center", bbox=WB, zorder=7)
    done(fig, "p11_circle")


# ---------- Example 11.6(b): y = sin x on [0, pi] and its chord ----------
def sine():
    fig, ax = plt.subplots(figsize=(3.0, 1.9))
    axes(ax, (-0.3, 3.75), (-0.3, 1.45), xticks=[np.pi / 2, np.pi], yticks=[1])
    ax.set_xticklabels([r"$\frac{\pi}{2}$", r"$\pi$"])
    curve(ax, np.sin, 0, np.pi, lw=2.6)
    ax.plot([0, np.pi], [0, 0], color=ORANGE, lw=2.6, zorder=4)
    closedpt(ax, 0, 0); closedpt(ax, np.pi, 0)
    ax.text(np.pi / 2, 1.07, r"$s \approx 3.820$", fontsize=11, color=BLUE, ha="center", va="bottom", zorder=7)
    ax.text(np.pi / 2, 0.42, r"straight: $\pi$", fontsize=10.5, color=ORANGE, ha="center", va="center", zorder=7)
    done(fig, "p11_sine")


# ---------- Lesson 12 opening: y = x^(2/3) from (0, 0) to (8, 4), vertical tangent at origin ----------
def vert():
    fig, ax = plt.subplots(figsize=(2.5, 1.85))
    axes(ax, (-0.8, 9.3), (-0.6, 4.9), xticks=[2, 4, 6, 8], yticks=[1, 2, 3, 4])
    f = lambda x: np.abs(x) ** (2 / 3)
    curve(ax, f, 0, 8, lw=2.4)
    ax.annotate("", xy=(0.12, 0.25), xytext=(0.9, 2.05), arrowprops=dict(arrowstyle="->", color=RED, lw=1.2), zorder=7)
    closedpt(ax, 0, 0); closedpt(ax, 8, 4)
    ax.text(7.7, 4.25, "$(8, 4)$", fontsize=10.5, ha="right", va="bottom", zorder=7)
    ax.text(3.6, 1.55, r"$x = y^{\frac{3}{2}}$", fontsize=11, color=BLUE, ha="left", va="top", bbox=WB, zorder=7)
    ax.text(0.35, 2.1, "vertical\ntangent", fontsize=10, color=RED, ha="left", va="bottom", bbox=WB, zorder=7)
    done(fig, "p12_vert")


# ---------- Lesson 12: tiny right triangle ds, dx, dy ----------
def dstri():
    fig, ax = plt.subplots(figsize=(1.9, 1.8))
    ax.set_xlim(-0.3, 3.2); ax.set_ylim(-0.6, 2.9); ax.set_aspect("equal"); ax.axis("off")
    xs = np.linspace(-0.2, 2.9, 200)
    g = lambda x: 0.18 * x**2 + 0.35 * x
    ax.plot(xs, g(xs), color=BLUE, lw=2.0, zorder=3)
    p, q = (0.4, g(0.4)), (2.4, g(2.4))
    ax.plot([p[0], q[0]], [p[1], q[1]], color=ORANGE, lw=1.8, zorder=4)
    ax.plot([p[0], q[0]], [p[1], p[1]], color=GREEN, lw=1.5, ls="--", zorder=4)
    ax.plot([q[0], q[0]], [p[1], q[1]], color=GREEN, lw=1.5, ls="--", zorder=4)
    ax.text((p[0] + q[0]) / 2, p[1] - 0.12, r"$dx$", fontsize=11, color=GREEN, ha="center", va="top")
    ax.text(q[0] + 0.1, (p[1] + q[1]) / 2, r"$dy$", fontsize=11, color=GREEN, ha="left", va="center")
    ax.text((p[0] + q[0]) / 2 - 0.15, (p[1] + q[1]) / 2 + 0.12, r"$ds$", fontsize=11, color=ORANGE, ha="right", va="bottom")
    done(fig, "p12_ds")


# ---------- Example 12.6: region between y = sqrt(x) and y = x/2 ----------
def region():
    fig, ax = plt.subplots(figsize=(3.0, 1.9))
    axes(ax, (-0.4, 5.0), (-0.4, 2.7), xticks=[1, 2, 3, 4], yticks=[1, 2])
    top = lambda x: np.sqrt(np.clip(x, 0, None))
    bot = lambda x: x / 2
    between(ax, top, bot, 0, 4)
    curve(ax, top, 0, 4.7, lw=2.4)
    ax.plot([0, 4.7], [0, 2.35], color=ORANGE, lw=2.0, zorder=3)
    closedpt(ax, 0, 0, GRAY); closedpt(ax, 4, 2, GRAY)
    ax.text(1.75, 1.0, "$R$", fontsize=12, ha="center", va="center", zorder=7)
    ax.text(1.2, 1.25, r"$y = \sqrt{x}$", fontsize=11, color=BLUE, ha="right", va="bottom", bbox=WB, zorder=7)
    ax.text(3.2, 1.25, r"$y = \frac{x}{2}$", fontsize=11, color=ORANGE, ha="left", va="top", bbox=WB, zorder=7)
    done(fig, "p12_region")


if __name__ == "__main__":
    pieces(); circle(); sine(); vert(); dstri(); region()
    print("ok")
