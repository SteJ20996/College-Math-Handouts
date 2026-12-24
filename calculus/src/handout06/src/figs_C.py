"""Figures for Lessons 7, 8, 9 (group C).  The piecewise functions drawn in the
figures are defined at the top so the check scripts can import them."""
import sys
import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
import numpy as np


# Lesson 7, Example 7.4 (a): jump at x = 1
def f74(x):
    x = np.asarray(x, float)
    return np.where(x < 1, x + 1, 3.0)


# Lesson 7, Example 7.5 / Practice 7: semicircle below the axis on [-4, 0],
# segment (0,0)-(2,2), segment (2,2)-(5,-1)
def g75(x):
    x = np.asarray(x, float)
    semi = -np.sqrt(np.clip(4 - (x + 2) ** 2, 0, None))
    return np.where(x <= 0, semi, np.where(x <= 2, x, 4 - x))


# Lesson 9, Example 9.6 / Check 9.4 / Practice 9: graph of f' through
# (0,2), (2,2), (4,-2), (6,0)
FP_X = [0, 2, 4, 6]
FP_Y = [2, 2, -2, 0]


def fp96(x):
    return np.interp(x, FP_X, FP_Y)


if __name__ == '__main__':
    from figlib import *
    from matplotlib.patches import Rectangle

    def bigticks(ax, size=12):
        # figures shrink when placed on the page; larger tick numbers stay readable
        ax.tick_params(labelsize=size)

    # ---------------- Lesson 7: splitting an interval ----------------
    fig, ax = plt.subplots(figsize=(3.45, 1.95))
    f = lambda x: 1.6 + 0.6 * np.sin(1.1 * x) + 0.08 * x
    axes(ax, (-0.3, 6.6), (-0.2, 3.0), xticks=[1, 3.5, 5.6], yticks=[], grid=False)
    ax.set_xticklabels(['$a$', '$b$', '$c$'], fontsize=13)
    xs = np.linspace(1, 3.5, 300)
    ax.fill_between(xs, f(xs), 0, color=LIGHTBLUE, alpha=0.8, lw=0, zorder=1)
    xs = np.linspace(3.5, 5.6, 300)
    ax.fill_between(xs, f(xs), 0, color=LIGHTGREEN, alpha=0.8, lw=0, zorder=1)
    ax.plot([3.5, 3.5], [0, f(3.5)], color=GRAY, lw=1, ls='--', zorder=2)
    curve(ax, f, 0.2, 6.3)
    ax.text(2.25, 0.75, '$A$', ha='center', fontsize=14)
    ax.text(4.55, 0.75, '$B$', ha='center', fontsize=14)
    ax.text(6.25, f(6.3) + 0.25, '$y=f(x)$', ha='center', fontsize=11, color=BLUE)
    save(fig, 'n07_split')

    # ---------------- Lesson 7: jump and absolute value ----------------
    fig, axs = plt.subplots(1, 2, figsize=(5.8, 2.6))
    ax = axs[0]
    boxaxes(ax, (-1.6, 4.6), (-0.3, 3.9), xticks=[-1, 0, 1, 2, 3, 4], yticks=[1, 2, 3], ylabel='y')
    bigticks(ax)
    xs = np.linspace(-1, 1, 200)
    ax.fill_between(xs, xs + 1, 0, color=LIGHTBLUE, alpha=0.8, lw=0, zorder=1)
    ax.add_patch(Rectangle((1, 0), 3, 3, fc=LIGHTBLUE, alpha=0.8, lw=0, zorder=1))
    ax.plot([-1, 1], [0, 2], color=BLUE, lw=2.2, zorder=3)
    ax.plot([1, 4], [3, 3], color=BLUE, lw=2.2, zorder=3)
    openpt(ax, 1, 2)
    closedpt(ax, 1, 3)
    closedpt(ax, -1, 0)
    closedpt(ax, 4, 3)
    ax.text(0.45, 0.45, '2', ha='center', fontsize=13)
    ax.text(2.5, 1.4, '9', ha='center', fontsize=13)
    ax.text(2.5, 3.3, '$y=f(x)$', ha='center', fontsize=12, color=BLUE)
    ax.set_title('(a)  jump at $x=1$', fontsize=12)
    ax = axs[1]
    boxaxes(ax, (-0.6, 5.6), (-0.3, 3.9), xticks=[0, 1, 2, 3, 4, 5], yticks=[1, 2, 3], ylabel='y')
    bigticks(ax)
    h = lambda x: np.abs(x - 2)
    shade(ax, h, 0, 5)
    curve(ax, h, 0, 5)
    for p in [(0, 2), (2, 0), (5, 3)]:
        closedpt(ax, *p)
    ax.text(1.0, 0.3, '2', ha='center', fontsize=13)
    ax.text(3.8, 1.0, '4.5', ha='center', fontsize=13)
    ax.text(2.4, 2.7, '$y=|x-2|$', ha='center', fontsize=12, color=BLUE)
    ax.set_title('(b)  absolute value', fontsize=12)
    fig.tight_layout(w_pad=2.0)
    save(fig, 'n07_pieces')

    # ---------------- Lesson 7: graph for Example 7.5 ----------------
    fig, ax = plt.subplots(figsize=(3.3, 2.175))
    boxaxes(ax, (-4.6, 5.6), (-2.6, 2.8), xticks=range(-4, 6), yticks=[-2, -1, 1, 2], ylabel='y')
    bigticks(ax)
    # label every other negative tick so the numbers do not run together
    ax.set_xticklabels(['' if v in (-3, -1) else ('$-$' if v < 0 else '') + str(abs(v)) for v in range(-4, 6)])
    ax.set_aspect('equal')
    shade(ax, g75, -4, 5, n=1200)
    curve(ax, g75, -4, 5, n=2000)
    for p in [(-4, 0), (0, 0), (2, 2), (5, -1)]:
        closedpt(ax, *p)
    ax.text(3.9, 1.65, '$y=f(x)$', ha='center', fontsize=11, color=BLUE)
    save(fig, 'n07_graph')

    # ---------------- Lesson 8: family of antiderivatives ----------------
    fig, ax = plt.subplots(figsize=(3.0, 2.6))
    boxaxes(ax, (-2.3, 3.2), (-2.6, 6.2), xticks=[-2, -1, 0, 1, 2], yticks=[-2, 0, 2, 4, 6])
    bigticks(ax)
    for C, col in zip([-2, -1, 0, 1, 2], [GRAY, GREEN, BLUE, ORANGE, RED]):
        curve(ax, lambda x, C=C: x ** 2 + C, -2.1, 1.95, c=col, lw=1.8)
        y1 = 1 + C
        ax.plot([0.55, 1.45], [y1 - 0.9, y1 + 0.9], color='k', lw=1.0, ls='--', zorder=4)
        ax.plot([1], [y1], 'o', ms=4.5, color='k', zorder=6)
        ax.text(2.2, 1.95 ** 2 + C, f'$C={C}$', fontsize=11, color=col, va='center',
                bbox=dict(fc='white', ec='none', pad=0.3), zorder=7)
    save(fig, 'n08_family')

    # ---------------- Lesson 9: area under y = x^2 ----------------
    fig, ax = plt.subplots(figsize=(2.3, 2.4))
    axes(ax, (-0.4, 2.6), (-0.4, 4.9), xticks=[1, 2], yticks=[1, 2, 3, 4], grid=True)
    bigticks(ax)
    shade(ax, lambda x: x ** 2, 0, 2)
    curve(ax, lambda x: x ** 2, -0.3, 2.15)
    closedpt(ax, 2, 4)
    ax.text(1.5, 0.75, r'$\frac{8}{3}$', ha='center', fontsize=18)
    ax.text(0.75, 3.3, '$y=x^2$', ha='center', fontsize=13, color=BLUE)
    save(fig, 'n09_area')

    # ---------------- Lesson 9: |x^2 - 1| on [0, 2] ----------------
    fig, ax = plt.subplots(figsize=(2.5, 2.4))
    axes(ax, (-0.4, 2.6), (-1.4, 3.6), xticks=[1, 2], yticks=[-1, 1, 2, 3], grid=True)
    bigticks(ax)
    h = lambda x: np.abs(x ** 2 - 1)
    shade(ax, h, 0, 2)
    curve(ax, lambda x: x ** 2 - 1, 0, 1, c=GRAY, lw=1.4, ls='--')
    curve(ax, h, 0, 2.05)
    closedpt(ax, 2, 3)
    closedpt(ax, 0, 1)
    ax.text(0.4, 0.3, r'$\frac{2}{3}$', ha='center', fontsize=16)
    ax.text(1.7, 0.6, r'$\frac{4}{3}$', ha='center', fontsize=16)
    ax.text(0.9, 2.45, '$y=|x^2-1|$', ha='center', fontsize=13, color=BLUE)
    ax.text(1.6, -1.12, '$y=x^2-1$', ha='center', va='center', fontsize=12, color=GRAY,
            bbox=dict(fc='white', ec='none', pad=0.2))
    save(fig, 'n09_abs')

    # ---------------- Lesson 9: graph of f' for Example 9.6 ----------------
    fig, ax = plt.subplots(figsize=(3.3, 2.175))
    boxaxes(ax, (-0.5, 6.6), (-2.7, 2.9), xticks=range(0, 7), yticks=[-2, -1, 1, 2], ylabel='y')
    bigticks(ax)
    shade(ax, fp96, 0, 6)
    curve(ax, fp96, 0, 6)
    ax.plot([4, 4], [0, -2], color=GRAY, lw=1, ls='--', zorder=2)
    for p in zip(FP_X, FP_Y):
        closedpt(ax, *p)
    ax.text(1.0, 2.35, "$y=f'(x)$", ha='center', fontsize=11, color=BLUE)
    ax.text(1.0, 0.9, '4', ha='center', fontsize=12)
    ax.text(2.35, 0.45, '1', ha='center', fontsize=12)
    ax.text(3.62, -0.5, '1', ha='center', fontsize=12)
    ax.text(4.65, -0.6, '2', ha='center', fontsize=12)
    save(fig, 'n09_fprime')
    print('figures done')
