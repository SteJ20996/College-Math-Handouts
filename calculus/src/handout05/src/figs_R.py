import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

# ---- Hermite spline for the graph of y = f'(x) used by MC 9-11 ----
NODES = [(-3, 3, -3.0), (-2, 0, -2.5), (-1, -2, 0.0), (1, 0, 0.0), (2, -1.5, 0.0), (3, 0, 2.0), (4, 2, 2.0)]

def fp(xs):
    xs = np.atleast_1d(np.asarray(xs, dtype=float))
    out = np.empty_like(xs)
    for k, xv in enumerate(xs):
        for (x0, y0, m0), (x1, y1, m1) in zip(NODES[:-1], NODES[1:]):
            if x0 <= xv <= x1:
                h = x1 - x0; s = (xv - x0) / h
                h00 = 2*s**3 - 3*s**2 + 1; h10 = s**3 - 2*s**2 + s
                h01 = -2*s**3 + 3*s**2; h11 = s**3 - s**2
                out[k] = h00*y0 + h10*h*m0 + h01*y1 + h11*h*m1
                break
    return out

if __name__ == '__main__':
    fig, ax = plt.subplots(figsize=(5.4, 3.3))
    boxaxes(ax, (-3.4, 4.4), (-2.6, 3.4), xticks=range(-3, 5), yticks=range(-2, 4), xlabel='x', ylabel='y')
    curve(ax, fp, -3, 4, c=BLUE)
    closedpt(ax, -3, 3); closedpt(ax, 4, 2)
    for xv in (-2, -1, 1, 2, 3):
        ax.plot([xv], fp([xv]), 'o', ms=4.5, color=BLUE, zorder=6)
    ax.text(2.55, 2.55, r"$y = f\,'(x)$", fontsize=13, color=BLUE, zorder=7,
            bbox=dict(facecolor='white', edgecolor='none', pad=1.0))
    save(fig, 'm13_fprime')

    # ---- FRQ 1: piecewise linear graph of f' on [-4, 4] ----
    fig, ax = plt.subplots(figsize=(5.6, 3.1))
    boxaxes(ax, (-4.5, 4.5), (-2.6, 2.8), xticks=range(-4, 5), yticks=range(-2, 3), xlabel='x', ylabel='y')
    X = [-4, -2, 1, 4]; Y = [-2, 2, -1, 2]
    ax.plot(X, Y, color=BLUE, lw=2.2, zorder=3)
    closedpt(ax, -4, -2); closedpt(ax, 4, 2)
    for xv, yv in [(-2, 2), (1, -1)]:
        ax.plot([xv], [yv], 'o', ms=4.5, color=BLUE, zorder=6)
    ax.text(-1.75, -2.2, r"$y = f\,'(x)$", fontsize=13, color=BLUE, zorder=7,
            bbox=dict(facecolor='white', edgecolor='none', pad=1.0))
    save(fig, 'm13_frq1')
