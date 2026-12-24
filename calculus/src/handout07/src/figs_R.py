import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

# The SAME right-hand sides are imported by the check scripts.
def F4(x, y):          # Multiple Choice 4: dy/dx = y - x
    return y - x

def F5(x, y):          # Multiple Choice 5: dy/dx = y(2 - y)/2
    return y * (2 - y) / 2

def F1(x, y):          # Free Response 1: dy/dx = 2(x - 1) sqrt(y)
    return 2 * (x - 1) * np.sqrt(y)

FRQ1_X = [0, 1, 2, 3]
FRQ1_Y = [0, 1, 4]


def frame(ax, xlim, ylim, xticks, yticks, fs=14):
    """boxaxes without the zero lines, so flat segments on y = 0 stay visible; big tick numbers
    because these figures are printed small."""
    boxaxes(ax, xlim, ylim, xticks=xticks, yticks=yticks)
    for ln in list(ax.lines):
        ln.remove()
    ax.tick_params(labelsize=fs)
    ax.xaxis.label.set_fontsize(fs + 2); ax.yaxis.label.set_fontsize(fs + 2)


def mc4():
    fig, ax = plt.subplots(figsize=(3.3, 3.3))
    frame(ax, (-2.6, 2.6), (-2.6, 2.6), range(-2, 3), range(-2, 3), fs=15)
    ax.set_aspect('equal')
    slopefield(ax, F4, range(-2, 3), range(-2, 3), L=0.6)
    save(fig, 'p10_mc4')


def mc5():
    fig, ax = plt.subplots(figsize=(4.0, 3.3))
    frame(ax, (-2.45, 3.45), (-1.45, 3.45), range(-2, 4), range(-1, 4), fs=15)
    ax.set_aspect('equal')
    xs = np.arange(-2, 3.01, 0.5)
    ys = np.arange(-1, 3.01, 0.5)
    slopefield(ax, F5, xs, ys, L=0.62)
    save(fig, 'p10_mc5')


def frq1(answer=False):
    fig, ax = plt.subplots(figsize=(3.0, 3.6))
    frame(ax, (-0.6, 3.6), (-0.6, 4.6), range(0, 4), FRQ1_Y, fs=13 if answer else 14)
    ax.set_aspect('equal')
    if answer:
        slopefield(ax, F1, FRQ1_X, FRQ1_Y, L=0.55, c=BLUE, lw=1.8)
        for x0 in FRQ1_X:
            for y0 in FRQ1_Y:
                ax.plot([x0], [y0], 'o', ms=3, color='k', zorder=6)
        save(fig, 'p10_frq1ans')
    else:
        for x0 in FRQ1_X:
            for y0 in FRQ1_Y:
                ax.plot([x0], [y0], 'o', ms=3.5, color='k', zorder=6)
        save(fig, 'p10_frq1grid')


if __name__ == '__main__':
    mc4(); mc5(); frq1(False); frq1(True)
