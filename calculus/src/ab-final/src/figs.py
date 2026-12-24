import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *
import numpy as np

def frq3():
    fig, ax = plt.subplots(figsize=(3.4, 2.5))
    axes(ax, (-4.6, 4.7), (-2.7, 2.8), xticks=range(-4, 5), yticks=[-2, -1, 1, 2])
    curve(ax, lambda x: np.sqrt(np.maximum(4 - (x + 2) ** 2, 0)), -4, -2, n=800)
    ax.plot([-2, 2, 4], [2, -2, 2], color=BLUE, lw=2.2, zorder=3)
    for p in [(-4, 0), (-2, 2), (2, -2), (4, 2)]:
        ax.plot([p[0]], [p[1]], "o", ms=5, color=BLUE, zorder=5)
    ax.set_xticklabels([]); ax.set_yticklabels([])
    fs = 10.5
    for x in (-4, -3, -2, -1):
        ax.text(x, -0.18, "$%d$" % x, fontsize=fs, ha="center", va="top", zorder=8)
    for x in (1, 2):
        ax.text(x, 0.16, "$%d$" % x, fontsize=fs, ha="center", va="bottom", zorder=8)
    ax.text(3, 0.16, "$3$", fontsize=fs, ha="right", va="bottom", zorder=8)
    ax.text(4, -0.18, "$4$", fontsize=fs, ha="center", va="top", zorder=8)
    for y in (-2, -1, 1, 2):
        ax.text(-0.12, y, "$%d$" % y, fontsize=fs, ha="right", va="center", zorder=8)
    ax.text(0.3, 1.95, r"$y = f(x)$", fontsize=fs, color=BLUE, ha="left", va="bottom")
    save(fig, "frq3")

def frq4(name, field):
    fig, ax = plt.subplots(figsize=(2.3, 3.2))
    axes(ax, (-1.7, 1.75), (-0.4, 4.75), xticks=[-1, 0, 1], yticks=[1, 2, 3, 4])
    ax.set_xticklabels([]); ax.set_yticklabels([])
    for x in (-1, 1):
        ax.text(x, -0.12, "$%d$" % x, fontsize=10.5, ha="center", va="top")
    for y in (1, 2, 3, 4):
        ax.text(-0.22, y + 0.22, "$%d$" % y, fontsize=10.5, ha="right", va="center")
    ax.set_aspect("equal")
    xs, ys = [-1, 0, 1], [2, 3, 4]
    if field:
        slopefield(ax, lambda x, y: 2 * x * (3 - y), xs, ys, L=0.42)
    else:
        for x in xs:
            for y in ys:
                ax.plot([x], [y], "o", ms=3.2, color="k", zorder=5)
    save(fig, name)

frq3(); frq4("frq4", False); frq4("frq4ans", True)
print("done")
