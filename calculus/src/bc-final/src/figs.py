import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *
# Figures for the BC final exam. Both show this exam's own curves and numbers, so they are drawn here.
PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)
DARK = "#5b8fd1"

def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prev_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)

def lab(ax, x, y, s, c="k", fs=11, ha="center", va="center", bb=True):
    ax.text(x, y, s, fontsize=fs, color=c, ha=ha, va=va, zorder=8, bbox=WB if bb else None)

# FRQ 1: r = 2 + sin(2 theta) and the circle r = 2; region R in the first quadrant
def frq1():
    f = lambda t: 2 + np.sin(2 * t)
    c = lambda t: 2 + 0 * t
    fig, ax = plt.subplots(figsize=(2.95, 2.95))
    polaraxes(ax, 3, rings=[1, 2, 3], rays=12, ringlabels=False)
    for r0, dx in ((1, 0.0), (2, 0.17), (3, 0.0)):
        ax.text(r0 + dx, -0.09, f"{r0}", fontsize=10, ha="center", va="top", color="#444444", zorder=8, bbox=WB)
    ax.set_xlim(-3.3, 3.3); ax.set_ylim(-3.3, 3.3)
    polarshade(ax, f, 0, np.pi / 2, fin=c, c=DARK, alpha=0.75)
    polarcurve(ax, c, 0, 2 * np.pi, c=RED, lw=1.8)
    polarcurve(ax, f, 0, 2 * np.pi, lw=2.2)
    lab(ax, 1.62, 1.62, "$R$", fs=13, bb=False)
    lab(ax, -2.55, 2.75, r"$r = 2 + \sin(2\theta)$", c=BLUE, fs=11)
    lab(ax, -2.2, -2.75, r"$r = 2$", c=RED, fs=11)
    ax.text(3.27, 0.08, r"$\theta = 0$", fontsize=10, ha="right", va="bottom", zorder=8)
    done(fig, "q1_polar")

# FRQ 2: graph of f on [-4, 5]: segments (-4,-1)-(-1,2)-(1,0), lower semicircle center (3,0) radius 2
def frq2():
    fig, ax = plt.subplots(figsize=(4.4, 2.75))
    axes(ax, (-4.6, 5.6), (-2.6, 2.7), xticks=range(-4, 6), yticks=range(-2, 3), xlabel="x", ylabel="y")
    ax.set_xticklabels([])
    for k in range(-4, 6):
        if k == 0: continue
        up = k not in (-2, -1)
        ax.text(k - (0.22 if k == -3 else 0), 0.12 if up else -0.12, f"${k}$", fontsize=10.5, ha="center", va="bottom" if up else "top", zorder=8)
    ax.set_yticklabels([f"${k}$" if k != 0 else "" for k in range(-2, 3)])
    ax.plot([-4, -1, 1], [-1, 2, 0], color=BLUE, lw=2.4, zorder=4)
    xs = np.linspace(1, 5, 400)
    ax.plot(xs, -np.sqrt(np.maximum(0, 4 - (xs - 3) ** 2)), color=BLUE, lw=2.4, zorder=4)
    closedpt(ax, -4, -1); closedpt(ax, 5, 0)
    lab(ax, -2.7, 2.05, "Graph of $f$", c=BLUE, fs=11)
    done(fig, "q2_graph")

if __name__ == "__main__":
    frq1(); frq2()
