import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

# piecewise-linear f for Multiple Choice Questions 7 to 9
MX = [0, 1, 2, 4, 5, 6, 8]
MY = [0, 2, 2, -2, -2, 0, 2]

def mc_graph():
    fig, ax = plt.subplots(figsize=(5.4, 2.9))
    boxaxes(ax, (-0.4, 8.5), (-2.7, 2.8), xticks=range(0, 9), yticks=range(-2, 3), xlabel='x', ylabel='y')
    ax.tick_params(labelsize=12.5)
    ax.xaxis.label.set_fontsize(14); ax.yaxis.label.set_fontsize(14)
    ax.plot(MX, MY, color=BLUE, lw=2.2, zorder=3)
    closedpt(ax, 0, 0); closedpt(ax, 8, 2)
    for xv, yv in zip(MX[1:-1], MY[1:-1]):
        ax.plot([xv], [yv], 'o', ms=4.5, color=BLUE, zorder=6)
    ax.text(6.55, -1.55, r"$y = f(x)$", fontsize=14, color=BLUE, zorder=7,
            bbox=dict(facecolor='white', edgecolor='none', pad=1.0))
    save(fig, 'n13_mcgraph')
    return fig

def frq2_graph():
    fig, ax = plt.subplots(figsize=(5.6, 3.4))
    boxaxes(ax, (-4.6, 4.6), (-2.7, 2.7), xticks=range(-4, 5), yticks=range(-2, 3), xlabel='x', ylabel='y')
    ax.tick_params(labelsize=13)
    ax.xaxis.label.set_fontsize(14); ax.yaxis.label.set_fontsize(14)
    ax.set_aspect('equal')
    xs = np.linspace(-4, 0, 400)
    ax.plot(xs, -np.sqrt(np.maximum(0, 4 - (xs + 2) ** 2)), color=BLUE, lw=2.2, zorder=3)
    ax.plot([0, 2, 4], [0, 2, -2], color=BLUE, lw=2.2, zorder=3)
    closedpt(ax, -4, 0); closedpt(ax, 4, -2)
    for xv, yv in [(0, 0), (2, 2), (-2, -2), (3, 0)]:
        ax.plot([xv], [yv], 'o', ms=4.5, color=BLUE, zorder=6)
    ax.text(-0.45, 1.75, r"$y = f(x)$", fontsize=14, color=BLUE, zorder=7, ha='right',
            bbox=dict(facecolor='white', edgecolor='none', pad=1.0))
    save(fig, 'n13_frq2')

if __name__ == '__main__':
    mc_graph(); frq2_graph()
    # PNG previews
    import subprocess
