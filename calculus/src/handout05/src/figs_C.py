"""Figures for Lessons 7, 8, 9 (group C).  Node data for the spline graphs is
kept at the top so the check scripts can import it without drawing anything."""
import sys
import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
import numpy as np

# ---------- piecewise cubic Hermite curves (graphs of f' or f'' given as pictures) ----------
def hermite(nodes):
    """nodes: list of (x, y, slope). Returns (F, dF) callables on the node range."""
    X = np.array([n[0] for n in nodes], float)
    Y = np.array([n[1] for n in nodes], float)
    M = np.array([n[2] for n in nodes], float)

    def _seg(x):
        x = np.asarray(x, float)
        i = np.clip(np.searchsorted(X, x, side='right') - 1, 0, len(X) - 2)
        h = X[i + 1] - X[i]
        s = (x - X[i]) / h
        return i, h, s

    def F(x):
        i, h, s = _seg(x)
        h00 = 2 * s**3 - 3 * s**2 + 1; h10 = s**3 - 2 * s**2 + s
        h01 = -2 * s**3 + 3 * s**2; h11 = s**3 - s**2
        return h00 * Y[i] + h10 * h * M[i] + h01 * Y[i + 1] + h11 * h * M[i + 1]

    def dF(x):
        i, h, s = _seg(x)
        d00 = (6 * s**2 - 6 * s) / h; d10 = 3 * s**2 - 4 * s + 1
        d01 = (-6 * s**2 + 6 * s) / h; d11 = 3 * s**2 - 2 * s
        return d00 * Y[i] + d10 * M[i] + d01 * Y[i + 1] + d11 * M[i + 1]
    return F, dF

# Example 9.1 / 9.2: graph of f' on [-3, 4]
FP1 = [(-3, -2, 2), (-2, 0, 2), (0, 2, 0), (1, 0, 0), (2, 1.5, 0), (3, 0, -2.5), (4, -2, -1.5)]
# Check 9.1: graph of f' on [-4, 4]
FP2 = [(-4, 2, -2), (-3, 0, -2), (-1, -2, 0), (1, 0, 1.5), (3, 2, 0), (4, 1.5, -0.8)]
# Example 9.3: graph of f'' on [-2, 5]
FPP = [(-2, 2, -2.5), (-1, 0, -2), (0.5, -1.5, 0), (2, 0, 1.8), (3, 1.5, 0), (4, 0, 0), (5, 1, 1.2)]
# Practice 9: graph of f' on [-4, 5]
PFP = [(-4, -1.5, 1.2), (-3, 0, 2), (-2, 2, 0), (0, 0, 0), (2, 1.5, 0), (3, 0, -2), (4, -1, 0), (5, -0.5, 0.6)]

if __name__ == '__main__':
    from figlib import *

    def framed(ax, xlim, ylim, xticks, yticks, xlabels=None):
        boxaxes(ax, xlim, ylim, xticks=xticks, yticks=yticks, xlabel='x', ylabel='')
        if xlabels is not None:
            ax.set_xticklabels(xlabels)
        ax.set_axisbelow(True)
        if xlim[0] < 0 < xlim[1]:
            ax.axvline(0, color='k', lw=0.9, zorder=2)
        for lab in ax.get_xticklabels() + ax.get_yticklabels():
            lab.set_fontsize(10)

    def title(ax, s, y=1.04):
        ax.text(0.6, y, s, transform=ax.transAxes, ha='center', va='bottom', fontsize=10.5)

    # ---------------- Lesson 7 ----------------
    fig, axs = plt.subplots(1, 2, figsize=(3.3, 1.7))
    ax = axs[0]
    axes(ax, (-0.3, 2.4), (-0.4, 3.6), xticks=[1], yticks=[], grid=False)
    ax.set_xticklabels(['$c$'])
    curve(ax, lambda x: (x - 1)**2 + 1, -0.2, 2.2)
    ax.plot([0.35, 1.65], [1, 1], '--', color=RED, lw=1.3, zorder=4)
    closedpt(ax, 1, 1)
    ax.text(1.0, 0.25, 'min', ha='center', fontsize=10, color=GRAY)
    ax.set_xticklabels(['$c$'], fontsize=14)
    title(ax, "$f''(c)>0$", y=1.1)
    ax = axs[1]
    axes(ax, (-0.3, 2.4), (-0.4, 3.6), xticks=[1], yticks=[], grid=False)
    ax.set_xticklabels(['$c$'])
    curve(ax, lambda x: -(x - 1)**2 + 2.6, -0.2, 2.2)
    ax.plot([0.35, 1.65], [2.6, 2.6], '--', color=RED, lw=1.3, zorder=4)
    closedpt(ax, 1, 2.6)
    ax.text(1.0, 3.0, 'max', ha='center', fontsize=10, color=GRAY)
    ax.set_xticklabels(['$c$'], fontsize=14)
    title(ax, "$f''(c)<0$", y=1.1)
    fig.subplots_adjust(wspace=0.35)
    save(fig, 'm07_cupcap')

    fig, axs = plt.subplots(1, 3, figsize=(5.0, 1.65))
    for ax, (g, lab) in zip(axs, [(lambda x: x**3, '$y=x^3$: neither'), (lambda x: x**4, '$y=x^4$: local min'),
                                  (lambda x: -x**4, '$y=-x^4$: local max')]):
        axes(ax, (-1.4, 1.4), (-1.6, 1.6), xticks=[-1, 1], yticks=[-1, 1], grid=True, ticklabels=False, ylabel='')
        curve(ax, g, -1.25, 1.25)
        closedpt(ax, 0, 0, c=RED)
        title(ax, lab, y=1.22)
    fig.subplots_adjust(wspace=0.45)
    save(fig, 'm07_fail')

    # ---------------- Lesson 8 ----------------
    fig, axs = plt.subplots(1, 4, figsize=(5.6, 1.6))
    shapes = [(lambda x: x**2, 0.15, 1, "$f'>0,\\ f''>0$", 'rising,\nbends up'),
              (lambda x: np.sqrt(x), 0.0, 1, "$f'>0,\\ f''<0$", 'rising,\nbends down'),
              (lambda x: (1 - x)**2, 0, 0.85, "$f'<0,\\ f''>0$", 'falling,\nbends up'),
              (lambda x: 1 - x**2, 0, 1, "$f'<0,\\ f''<0$", 'falling,\nbends down')]
    for ax, (g, a, b, t1, t2) in zip(axs, shapes):
        ax.set_xlim(-0.1, 1.1); ax.set_ylim(-0.15, 1.15)
        ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values(): s.set_color('#bbbbbb')
        curve(ax, g, a, b)
        ax.text(0.5, 1.06, t1, transform=ax.transAxes, ha='center', va='bottom', fontsize=10)
        ax.text(0.5, -0.08, t2, transform=ax.transAxes, ha='center', va='top', fontsize=10, color=GRAY)
    fig.subplots_adjust(wspace=0.18)
    save(fig, 'm08_shapes')

    # Example 8.1  f = x^3 - 3x + 2
    fig, ax = plt.subplots(figsize=(3.1, 3.0))
    axes(ax, (-3.0, 2.6), (-1.5, 5.6), xticks=[-2, -1, 1, 2], yticks=[2, 4])
    ax.set_xticklabels(['', '−1', '', ''], fontsize=10)
    curve(ax, lambda x: x**3 - 3 * x + 2, -2.45, 2.2)
    for (px, py) in [(-2, 0), (-1, 4), (0, 2), (1, 0)]:
        closedpt(ax, px, py)
    ax.text(-1.0, 4.35, '$(-1,4)$ max', ha='center', fontsize=10)
    ax.text(0.2, 2.2, '$(0,2)$ infl.', ha='left', fontsize=10)
    ax.text(1.0, -0.75, '$(1,0)$ min', ha='center', fontsize=10)
    ax.text(-2.15, 0.35, '$(-2,0)$', ha='right', fontsize=10)
    save(fig, 'm08_poly')

    # Example 8.2  f = x^2/(x^2 - 4)
    fig, ax = plt.subplots(figsize=(3.3, 2.45))
    axes(ax, (-6.2, 6.2), (-5, 5.5), xticks=[-4, 4], yticks=[-4, -2, 2, 4])
    r = lambda x: x**2 / (x**2 - 4)
    for (a, b) in [(-6.0, -2.18), (-1.82, 1.82), (2.18, 6.0)]:
        curve(ax, r, a, b, n=800)
    for xa in (-2, 2):
        ax.plot([xa, xa], [-5, 5.5], '--', color=GRAY, lw=1.1, zorder=2)
    ax.plot([-6.2, 6.2], [1, 1], '--', color=GRAY, lw=1.1, zorder=2)
    closedpt(ax, 0, 0)
    ax.text(5.9, 0.35, '$y=1$', ha='right', fontsize=10, color=GRAY)
    ax.text(2.15, -4.6, '$x=2$', ha='left', fontsize=10, color=GRAY)
    ax.text(-2.15, -4.6, '$x=-2$', ha='right', fontsize=10, color=GRAY)
    save(fig, 'm08_rational')

    # Example 8.3  f = x e^{-x}
    fig, ax = plt.subplots(figsize=(3.6, 2.4))
    axes(ax, (-0.9, 6.3), (-2.3, 1.05), xticks=[1, 2, 3, 4, 5], yticks=[-2, -1])
    ax.set_yticklabels(['\u22122', ''], fontsize=10)
    curve(ax, lambda x: x * np.exp(-x), -0.83, 6.1)
    closedpt(ax, 1, np.exp(-1)); closedpt(ax, 2, 2 * np.exp(-2)); closedpt(ax, 0, 0)
    ax.text(1.0, 0.55, 'max\n$(1,\\,0.37)$', ha='center', va='bottom', fontsize=10)
    ax.text(2.3, 0.36, 'inflection\n$(2,\\,0.27)$', ha='left', va='bottom', fontsize=10)
    ax.text(3.4, -0.6, '$y\\to 0$ as $x\\to\\infty$', ha='left', fontsize=10, color=GRAY, bbox=dict(fc='white', ec='none', pad=1))
    save(fig, 'm08_xex')

    # Example 8.4  f = (5/27)x^4 - (20/27)x^3 + 3
    fig, ax = plt.subplots(figsize=(3.5, 2.9))
    axes(ax, (-1.6, 4.4), (-2.9, 5.8), xticks=[-1, 1, 2, 3, 4], yticks=[-2, 1, 3, 5])
    ax.set_xticklabels(['−1', '1', '', '', '4'], fontsize=10)
    ax.set_yticklabels(['−2', '1', '', '5'], fontsize=10)
    curve(ax, lambda x: 5 / 27 * x**4 - 20 / 27 * x**3 + 3, -1.3, 4.1)
    closedpt(ax, 0, 3); closedpt(ax, 2, 1 / 27); closedpt(ax, 3, -2)
    ax.text(0.25, 3.35, '$(0,3)$ flat, infl.', ha='left', fontsize=10)
    ax.text(2.2, 0.45, 'infl.', ha='left', fontsize=10)
    ax.text(3.0, -2.65, '$(3,-2)$ min', ha='center', fontsize=10)
    save(fig, 'm08_signs')

    # Example 8.5: f on top, f' below
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(3.1, 4.3), sharex=False)
    f = lambda x: x**3 / 3 - x**2 - 3 * x + 2
    fp = lambda x: (x + 1) * (x - 3)
    framed(a1, (-2.6, 5.3), (-11.5, 6.8), [-2, -1, 0, 1, 2, 3, 4, 5], [-6, -3, 0, 3])
    curve(a1, f, -2.5, 5.1)
    for px in (-1, 1, 3):
        closedpt(a1, px, f(px))
    a1.text(-1.0, 4.6, 'max', ha='center', fontsize=10)
    a1.text(1.35, -0.3, 'infl.', ha='left', va='top', fontsize=10)
    a1.text(3.0, -10.3, 'min', ha='center', fontsize=10)
    a1.text(1.9, 3.6, '$y=f(x)$', ha='center', fontsize=10.5, color=BLUE)
    framed(a2, (-2.6, 5.3), (-6.6, 7.5), [-2, -1, 0, 1, 2, 3, 4, 5], [-4, 0, 4])
    curve(a2, fp, -2.5, 5.1, c=RED)
    for px in (-1, 1, 3):
        closedpt(a2, px, fp(px), c=RED)
    a2.text(1.2, -5.7, '$(1,-4)$', ha='left', fontsize=10)
    a2.text(1.7, 5.3, "$y=f'(x)$", ha='center', fontsize=10.5, color=RED)
    for px in (-1, 1, 3):
        a1.axvline(px, color=GRAY, lw=0.8, ls=':', zorder=1)
        a2.axvline(px, color=GRAY, lw=0.8, ls=':', zorder=1)
    fig.subplots_adjust(hspace=0.35)
    save(fig, 'm08_ffp')

    # Check 8.4: graph of g = x^4/8 - x^2 + 1
    fig, ax = plt.subplots(figsize=(2.9, 2.5))
    g = lambda x: x**4 / 8 - x**2 + 1
    framed(ax, (-3.3, 3.3), (-1.6, 2.7), [-3, -2, -1, 0, 1, 2, 3], [-1, 0, 1, 2])
    curve(ax, g, -3.05, 3.05)
    for px in (-2, 0, 2):
        closedpt(ax, px, g(px))
    for px in (-2 / np.sqrt(3), 2 / np.sqrt(3)):
        closedpt(ax, px, g(px), c=RED)
    ax.text(1.6, 2.2, '$y=g(x)$', ha='center', fontsize=10.5, color=BLUE)
    save(fig, 'm08_g')

    # answer figure: g'(x) = x^3/2 - 2x
    fig, ax = plt.subplots(figsize=(2.4, 2.0))
    gp = lambda x: x**3 / 2 - 2 * x
    axes(ax, (-3.1, 3.1), (-4.2, 4.2), xticks=[-2, 2], yticks=[-2, 2])
    ax.set_xticklabels(['', ''])
    ax.text(-2.2, 0.45, '−2', ha='right', fontsize=10)
    ax.text(2.2, -0.95, '2', ha='left', fontsize=10)
    curve(ax, gp, -2.75, 2.75, c=RED)
    for px in (-2, 0, 2):
        closedpt(ax, px, 0, c=RED)
    ax.text(1.95, -3.6, "$y=g'(x)$", ha='center', fontsize=10, color=RED)
    save(fig, 'm08_ans_gp')

    # answer figure for Practice 8 item 8 (cubic from sign info)
    fig, ax = plt.subplots(figsize=(2.45, 2.1))
    h = lambda x: 3 / 8 * (x**3 / 3 - x**2 - 3 * x) + 27 / 8
    axes(ax, (-2.6, 5.0), (-1.6, 5.4), xticks=[-1, 1, 3], yticks=[])
    ax.set_xticklabels(['', '', ''])
    curve(ax, h, -2.4, 4.8)
    for (px, py) in [(-1, 4), (1, 2), (3, 0)]:
        closedpt(ax, px, py)
    ax.text(-1, 4.4, '$(-1,4)$', ha='center', fontsize=10)
    ax.text(1.25, 2.3, '$(1,2)$ infl.', ha='left', fontsize=10)
    ax.text(3, -1.0, '$(3,0)$ min', ha='center', fontsize=10)
    save(fig, 'm08_ans_p8')

    # ---------------- Lesson 9 ----------------
    def fpgraph(name, nodes, xlim, ylim, xticks, yticks, lab, labpos, size=(3.2, 2.4), dots=None, c=RED):
        F, _ = hermite(nodes)
        fig, ax = plt.subplots(figsize=size)
        framed(ax, xlim, ylim, xticks, yticks)
        curve(ax, F, nodes[0][0], nodes[-1][0], c=c, n=900)
        for (px, py, _) in nodes:
            if dots is None or px in dots:
                closedpt(ax, px, py, c=c)
        ax.text(labpos[0], labpos[1], lab, ha='center', fontsize=10.5, color=c,
                bbox=dict(fc='white', ec='none', pad=1))
        save(fig, name)

    fpgraph('m09_fp1', FP1, (-3.4, 4.5), (-2.4, 2.6), [-3, -2, -1, 0, 1, 2, 3, 4], [-2, -1, 1, 2],
            "$y=f'(x)$", (3.6, 1.6))
    fpgraph('m09_fp2', FP2, (-4.4, 4.5), (-2.5, 2.6), [-4, -3, -2, -1, 0, 1, 2, 3, 4], [-2, -1, 1, 2],
            "$y=f'(x)$", (-1.6, 1.6))
    fpgraph('m09_fpp', FPP, (-2.4, 5.5), (-2.0, 2.4), [-2, -1, 0, 1, 2, 3, 4, 5], [-1, 1, 2],
            "$y=f''(x)$", (1.3, 1.5), c=GREEN, size=(3.7, 2.4))
    fpgraph('m09_pfp', PFP, (-4.4, 5.5), (-2.0, 2.5), [-4, -3, -2, -1, 0, 1, 2, 3, 4, 5], [-1, 1, 2],
            "$y=f'(x)$", (4.0, 1.5), size=(3.3, 2.3))

    def match(name, fns, labels, xlim, ylims, xticks, size=(5.0, 1.45)):
        fig, axs = plt.subplots(1, 3, figsize=size)
        for ax, g, lab, yl in zip(axs, fns, labels, ylims):
            framed(ax, xlim, yl, xticks, [], [('\u2212' + str(-v) if v < 0 else str(v)) if v % 2 == 0 else '' for v in xticks])
            curve(ax, g, xlim[0] * 0.95, xlim[1] * 0.95)
            ax.text(0.5, 1.04, lab, transform=ax.transAxes, ha='center', va='bottom', fontsize=11, weight='bold')
        fig.subplots_adjust(wspace=0.35)
        fig.patch.set_alpha(0)
        for ax in axs:
            ax.set_facecolor('none')
        save(fig, name)

    match('m09_match', [lambda x: 3 * x**2 - 3, lambda x: 6 * x, lambda x: x**3 - 3 * x],
          ['Graph A', 'Graph B', 'Graph C'], (-2.3, 2.3), [(-4.5, 10), (-13, 13), (-3.2, 3.2)], [-2, -1, 0, 1, 2])
    match('m09_matchc', [lambda x: x**3 - 4 * x, lambda x: 3 * x**2 - 4, lambda x: x**4 / 4 - 2 * x**2],
          ['Graph I', 'Graph II', 'Graph III'], (-3.1, 3.1), [(-8, 8), (-6, 18), (-5, 4)], [-2, 0, 2], size=(4.2, 1.4))
    fig, axs = plt.subplots(1, 3, figsize=(5.6, 1.9))
    for ax, g, lab in zip(axs, [np.cos, lambda x: -np.sin(x), np.sin], ['Graph P', 'Graph Q', 'Graph R']):
        framed(ax, (0, 6.6), (-1.4, 1.4), [0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi], [-1, 1],
               ['$0$', '', '$\\pi$', '', '$2\\pi$'])
        curve(ax, g, 0, 2 * np.pi)
        ax.text(0.5, 1.04, lab, transform=ax.transAxes, ha='center', va='bottom', fontsize=11, weight='bold')
    fig.subplots_adjust(wspace=0.35)
    save(fig, 'm09_pmatch')
    print('done')
