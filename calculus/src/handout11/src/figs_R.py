import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

# Figure for the Mixed Review (Question 3 of Section II). Name prefix q14_.
PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevR_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


# ---------- FRQ 3: f(x) = 3x/(x^2 + 2)^2, right-endpoint rectangles of width 1 from x = 1 ----------
def q14_frq2():
    f = lambda x: 3 * x / (x**2 + 2) ** 2
    fig, ax = plt.subplots(figsize=(3.0, 2.4))
    axes(ax, (-0.25, 7.6), (-0.03, 0.42), xticks=[1, 2, 3, 4, 5, 6, 7], yticks=[0.1, 0.2, 0.3])
    ax.set_yticklabels(["0.1", "0.2", "0.3"])
    riemann(ax, f, [1, 2, 3, 4, 5, 6, 7], kind="right")
    curve(ax, f, 1, 7.4, c=BLUE)
    closedpt(ax, 1, f(1), BLUE)
    # labels for the first three rectangles: a_2 inside its rectangle, a_3 and a_4 on leader lines
    ax.text(1.5, 0.08, "$a_2$", fontsize=10, ha="center", va="center", color=GREEN, zorder=8)
    ax.annotate("$a_3$", xy=(2.5, f(3) / 2), xytext=(2.9, 0.20), fontsize=10, color=GREEN, ha="center", va="center",
                arrowprops=dict(arrowstyle="-", color=GREEN, lw=0.8), zorder=8, bbox=WB)
    ax.annotate("$a_4$", xy=(3.5, f(4) / 2), xytext=(3.9, 0.15), fontsize=10, color=GREEN, ha="center", va="center",
                arrowprops=dict(arrowstyle="-", color=GREEN, lw=0.8), zorder=8, bbox=WB)
    ax.text(2.05, 0.30, r"$y = f(x)$", fontsize=10, color=BLUE, ha="left", va="center", bbox=WB, zorder=8)
    done(fig, "q14_frq2")


for fn in (q14_frq2,):
    fn()
