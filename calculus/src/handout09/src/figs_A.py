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


# ---------- Example 1.6: region under y = x e^(-x) on [0, 2], area 1 - 3/e^2 ----------
def area1():
    f = lambda x: x * np.exp(-x)
    fig, ax = plt.subplots(figsize=(3.0, 2.2))
    axes(ax, (-0.3, 4.6), (-0.06, 0.48), xticks=[1, 2, 3, 4], yticks=[0.1, 0.2, 0.3, 0.4])
    ax.set_yticklabels(["0.1", "0.2", "0.3", "0.4"])
    shade(ax, f, 0, 2)
    curve(ax, f, 0, 4.4)
    ax.plot([2, 2], [0, f(2)], color=BLUE, lw=1.2, zorder=3)
    ax.text(1.05, 0.11, r"$1 - \dfrac{3}{e^2}$", fontsize=11, ha="center", va="center", bbox=WB, zorder=7)
    ax.text(2.75, 0.30, r"$y = x e^{-x}$", fontsize=11, color=BLUE, ha="left", va="bottom", bbox=WB, zorder=7)
    done(fig, "p01_area")


# ---------- Example 2.3: region under y = x^2 sin x on [0, pi], area pi^2 - 4 ----------
def area2():
    f = lambda x: x**2 * np.sin(x)
    fig, ax = plt.subplots(figsize=(3.0, 2.3))
    axes(ax, (-0.3, 3.75), (-0.5, 4.9), xticks=[1, 2], yticks=[1, 2, 3, 4])
    shade(ax, f, 0, np.pi)
    curve(ax, f, 0, np.pi)
    ax.text(np.pi, -0.15, r"$\pi$", fontsize=11.5, ha="center", va="top")
    ax.text(1.95, 1.25, r"$\pi^2 - 4$", fontsize=11, ha="center", va="center", bbox=WB, zorder=7)
    ax.text(0.15, 3.85, r"$y = x^2 \sin x$", fontsize=11, color=BLUE, ha="left", va="bottom", bbox=WB, zorder=7)
    done(fig, "p02_area")


area1(); area2()
