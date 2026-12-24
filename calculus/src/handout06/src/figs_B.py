"""Figures for Lessons 4, 5, 6 (group B).  The functions drawn are defined at the
top so the check scripts can import them without drawing anything."""
import numpy as np


def pwlin(pts):
    """Piecewise-linear function through the corner points pts = [(x, y), ...]."""
    X = np.array([p[0] for p in pts], float)
    Y = np.array([p[1] for p in pts], float)
    return lambda x: np.interp(x, X, Y)


def semi(cx, r, sign):
    """Upper (sign=+1) or lower (sign=-1) semicircle with center (cx, 0) and radius r."""
    return lambda x: sign * np.sqrt(np.clip(r**2 - (np.asarray(x, float) - cx)**2, 0, None))


def joined(pieces):
    """pieces: list of (a, b, func). Returns one function on the union."""
    def F(x):
        x = np.asarray(x, float)
        out = np.full(x.shape, np.nan)
        for a, b, f in pieces:
            m = (x >= a - 1e-12) & (x <= b + 1e-12)
            out[m] = f(x[m])
        return out
    return F


# Lesson 5: Example 5.2 / 5.4 graph of f on [0, 6]
F5_PTS = [(0, 2), (2, 2), (3, 0), (5, -2), (6, -2)]
F5 = pwlin(F5_PTS)
# Lesson 5: Practice graph of f on [0, 7]
P5_PTS = [(0, 0), (2, 4), (4, 4), (6, 0), (7, -2)]
P5 = pwlin(P5_PTS)
# Lesson 6: main graph (Examples) on [-4, 6]: lower semicircle, then two segments
F6 = joined([(-4, 0, semi(-2, 2, -1)), (0, 6, pwlin([(0, 0), (2, 4), (6, -4)]))])
# Lesson 6: Check graph on [-3, 5]: segment, upper semicircle, segment
C6 = joined([(-3, -1, pwlin([(-3, -2), (-1, 0)])), (-1, 3, semi(1, 2, 1)), (3, 5, pwlin([(3, 0), (5, -2)]))])
# Lesson 6: Practice graph on [-4, 5]: upper semicircle, then two segments
P6 = joined([(-4, 0, semi(-2, 2, 1)), (0, 5, pwlin([(0, 0), (2, -2), (5, 1)]))])


if __name__ == '__main__':
    import sys
    import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
    from figlib import *

    def frame(ax, xlim, ylim, xt, yt, ylabel='y', tick=10):
        boxaxes(ax, xlim, ylim, xticks=xt, yticks=yt, xlabel='x', ylabel=ylabel)
        ax.set_axisbelow(True)
        # figures shrink when placed: larger tick numbers keep them readable (about 10pt on the page)
        ax.tick_params(axis='both', labelsize=tick)
        if tick > 10:
            ax.xaxis.label.set_fontsize(tick)
            ax.yaxis.label.set_fontsize(tick)

    # ---------------- Lesson 4 ----------------
    # right Riemann sum for x^2 on [1, 3], n = 4
    fig, ax = plt.subplots(figsize=(3.1, 2.2))
    f = lambda x: x**2
    shade(ax, f, 1, 3, alpha=0.35)
    riemann(ax, f, [1, 1.5, 2, 2.5, 3], kind='right')
    curve(ax, f, 0, 3.25)
    frame(ax, (0, 3.5), (0, 10.5), [0, 1, 1.5, 2, 2.5, 3], [0, 2, 4, 6, 8, 10], tick=13)
    ax.set_xticklabels(['0', '1', '1.5', '2', '2.5', '3'])
    for i, xv in enumerate([1, 1.5, 2, 2.5, 3]):
        ax.text(xv, -2.0, f'$x_{i}$', ha='center', va='top', fontsize=13, color=GREEN)
    ax.text(1.2, 8.6, '$y = x^2$', fontsize=14, color=BLUE)
    ax.set_xlabel('')
    ax.text(3.55, 0, 'x', fontsize=13, style='italic', va='center')
    save(fig, 'n04_rsum')

    # signed area of y = 2x - 2 on [0, 3]
    fig, ax = plt.subplots(figsize=(2.6, 2.4))
    f = lambda x: 2 * x - 2
    shade(ax, f, 0, 3)
    curve(ax, f, -0.3, 3.3)
    frame(ax, (-0.6, 3.6), (-2.6, 4.8), [0, 1, 2, 3], [-2, 2, 4], tick=13)
    ax.text(2.4, 0.9, 'area 4', fontsize=13, ha='center')
    ax.annotate('area 1', xy=(0.3, -0.55), xytext=(1.45, -1.6), fontsize=13, ha='left', va='center',
                arrowprops=dict(arrowstyle='->', color='k', lw=0.8))
    ax.text(2.05, 4.05, '$y = 2x - 2$', fontsize=14, color=BLUE, ha='right')
    closedpt(ax, 1, 0)
    save(fig, 'n04_signed')

    # rectangle plus quarter circle: 2 + sqrt(4 - x^2) on [0, 2]
    fig, ax = plt.subplots(figsize=(2.4, 2.6))
    f = lambda x: 2 + np.sqrt(np.clip(4 - x**2, 0, None))
    ax.add_patch(Rectangle((0, 0), 2, 2, fc=LIGHTBLUE, ec='none', alpha=0.75, zorder=1))
    xs = np.linspace(0, 2, 300)
    ax.fill_between(xs, 2, f(xs), color=LIGHTGREEN, alpha=0.9, lw=0, zorder=1)
    ax.plot([0, 2], [2, 2], color=GRAY, lw=1, ls='--', zorder=2)
    curve(ax, f, 0, 2)
    ax.plot([2, 2], [0, 2], color=BLUE, lw=2.2, zorder=3)
    frame(ax, (-0.3, 3.0), (0, 4.7), [0, 1, 2], [0, 1, 2, 3, 4], tick=11.5)
    ax.set_aspect('equal')
    ax.text(1.0, 1.0, 'rectangle\narea 4', ha='center', va='center', fontsize=11)
    ax.text(0.8, 2.5, 'quarter\ncircle', ha='center', va='center', fontsize=11)
    ax.text(0.2, 4.3, r'$y = 2 + \sqrt{4 - x^2}$', fontsize=12.5, color=BLUE, ha='left')
    closedpt(ax, 0, 4); closedpt(ax, 2, 2)
    save(fig, 'n04_quarter')

    # ---------------- Lesson 5 ----------------
    fig, ax = plt.subplots(figsize=(3.2, 2.4))
    shade(ax, F5, 0, 6)
    curve(ax, F5, 0, 6)
    frame(ax, (-0.4, 6.6), (-2.8, 3.0), range(0, 7), [-2, -1, 1, 2], ylabel='y', tick=12)
    for p in F5_PTS:
        closedpt(ax, *p)
    ax.text(1.0, 1.0, '4', ha='center', fontsize=12)
    ax.text(2.33, 0.55, '1', ha='center', fontsize=12)
    ax.text(4.25, -0.65, '2', ha='center', fontsize=12)
    ax.text(5.5, -1.0, '2', ha='center', fontsize=12)
    ax.text(4.3, 1.6, '$y = f(t)$', fontsize=13, color=BLUE)
    ax.set_xlabel('t', fontsize=12.5, style='italic', labelpad=1)
    save(fig, 'n05_acc')

    # the thin strip behind FTC part 1
    fig, ax = plt.subplots(figsize=(2.7, 2.0))
    f = lambda x: 1.2 + 0.5 * np.sin(1.3 * x) + 0.15 * x
    xs = np.linspace(0.5, 2.85, 300)
    ax.fill_between(xs, 0, f(xs), color=LIGHTBLUE, alpha=0.75, lw=0)
    xs = np.linspace(2.85, 3.65, 100)
    ax.fill_between(xs, 0, f(xs), color=ORANGE, alpha=0.45, lw=0)
    curve(ax, f, 0.2, 4.2)
    ax.set_xlim(0, 4.5); ax.set_ylim(0, 2.4)
    ax.spines['right'].set_visible(False); ax.spines['top'].set_visible(False)
    ax.set_xticks([0.5, 2.85, 3.65]); ax.set_xticklabels(['$a$', '$x$', '$x+h$'])
    ax.set_yticks([])
    for lab in ax.get_xticklabels():
        lab.set_fontsize(11)
    ax.text(1.75, 0.55, '$g(x)$', ha='center', fontsize=12)
    ax.annotate('height $\\approx f(x)$', xy=(3.25, 1.0), xytext=(3.45, 2.15), fontsize=10,
                arrowprops=dict(arrowstyle='->', color='k', lw=0.8), ha='center')
    ax.text(4.25, 0.15, 't', fontsize=12, style='italic')
    save(fig, 'n05_strip')

    # practice graph
    fig, ax = plt.subplots(figsize=(3.1, 2.3))
    curve(ax, P5, 0, 7)
    frame(ax, (-0.4, 7.6), (-2.6, 5.0), range(0, 8), [-2, -1, 1, 2, 3, 4], ylabel='y', tick=12)
    for p in P5_PTS:
        closedpt(ax, *p)
    ax.text(5.2, 3.2, '$y = f(t)$', fontsize=13, color=BLUE)
    ax.set_xlabel('t', fontsize=12.5, style='italic', labelpad=1)
    save(fig, 'n05_prac')

    # ---------------- Lesson 6 ----------------
    def l6graph(name, F, xlim, ylim, xt, yt, pts, lab, labpos, shadeit=False, areas=(), size=(3.4, 2.8), evenlabels=False, tick=12, show=None):
        fig, ax = plt.subplots(figsize=size)
        lo, hi = xt[0], xt[-1]
        if shadeit:
            shade(ax, F, lo, hi, n=2000)
        curve(ax, F, lo, hi, n=2000)
        frame(ax, (lo - 0.5, hi + 0.5), ylim, xt, yt, ylabel='y', tick=tick)
        ax.set_aspect('equal')
        if evenlabels:
            ax.set_xticklabels([(('%d' % v).replace('-', '\u2212') if v % 2 == 0 else '') for v in xt], fontsize=tick)
        if show is not None:
            # skip some negative tick numbers so the wide minus signs do not run together
            ax.set_xticklabels([(('%d' % v).replace('-', '\u2212') if v in show else '') for v in xt], fontsize=tick)
        for p in pts:
            closedpt(ax, *p)
        ax.text(*labpos, lab, fontsize=13, color=BLUE, ha='center',
                bbox=dict(fc='white', ec='none', pad=1))
        for (xa, ya, s) in areas:
            ax.text(xa, ya, s, fontsize=(13.5 if '$' in s else 12), ha='center', va='center')
        ax.set_xlabel('t', fontsize=tick, style='italic', labelpad=1)
        save(fig, name)

    l6graph('n06_main', F6, None, (-4.6, 4.6), list(range(-4, 7)), [-4, -3, -2, -1, 1, 2, 3, 4],
            [(-4, 0), (-2, -2), (0, 0), (2, 4), (4, 0), (6, -4)], '$y = f(t)$', (-2.0, 1.6),
            shadeit=True, areas=[(-2, -0.9, r'$2\pi$'), (1.25, 0.9, '4'), (3.0, 0.9, '4'), (5.35, -0.75, '4')], evenlabels=True)
    l6graph('n06_chk', C6, None, (-2.6, 2.8), list(range(-3, 6)), [-2, -1, 1, 2],
            [(-3, -2), (-1, 0), (1, 2), (3, 0), (5, -2)], '$y = f(t)$', (-2.1, 1.5), show=(-3, -1, 0, 1, 2, 3, 4, 5))
    l6graph('n06_prac', P6, None, (-2.6, 2.8), list(range(-4, 6)), [-2, -1, 1, 2],
            [(-4, 0), (-2, 2), (0, 0), (2, -2), (4, 0), (5, 1)], '$y = f(t)$', (2.2, 1.5), show=(-4, -2, 0, 1, 2, 3, 4, 5))
