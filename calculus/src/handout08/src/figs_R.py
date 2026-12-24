# Figures for the toolkit (p00_*) and the mixed review (p13_*). English only.
import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

PNG = ROOT + '/preview/pngR/'; os.makedirs(PNG, exist_ok=True)
import os; os.makedirs(PNG, exist_ok=True)

def both(fig, name):
    fig.savefig(PNG + name + '.png', dpi=110, bbox_inches='tight', pad_inches=0.05)
    save(fig, name)

# ---------- toolkit: slice, size of one piece, add ----------
def p00_slices():
    top = lambda x: 3.2 + 0.5 * np.sin(1.4 * x)
    bot = lambda x: 0.6 + 0.12 * (x - 1.5) ** 2
    a, b = 0.4, 3.6
    fig, ax = plt.subplots(figsize=(3.6, 2.9))
    axes(ax, (-0.2, 4.4), (-0.3, 4.4), xticks=[a, b], yticks=[], grid=False)
    ax.set_xticklabels(['$a$', '$b$'])
    between(ax, top, bot, a, b)
    xs = np.linspace(a, b, 9)
    for xx in xs[1:-1]:
        ax.plot([xx, xx], [bot(xx), top(xx)], color=BLUE, lw=0.6, alpha=0.6, zorder=2)
    curve(ax, top, 0.1, 4.0)
    curve(ax, bot, 0.1, 4.0, c=RED)
    for xx in (a, b):
        ax.plot([xx, xx], [0, bot(xx)], color=GRAY, lw=0.9, ls='--', zorder=2)
    x0, w = 2.35, 0.22
    strip_x(ax, x0, top, bot, w)
    bracket(ax, (x0 + 0.42, bot(x0)), (x0 + 0.42, top(x0)), 'top $-$ bottom', side=-1, off=0.0, fs=10)
    ax.text(x0, bot(x0) - 0.18, r'$dx$', fontsize=11, ha='center', va='top')
    ax.text(3.98, top(3.98) + 0.12, r'$y = f(x)$', fontsize=10, color=BLUE, ha='left', va='bottom')
    ax.text(3.98, bot(3.98) - 0.05, r'$y = g(x)$', fontsize=10, color=RED, ha='left', va='top')
    both(fig, 'p00_slices')


# ---------- toolkit: equilateral and isosceles right triangles ----------
def p00_tri():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(3.0, 1.45))
    for a in (a1, a2):
        a.set_aspect('equal'); a.axis('off')
    h = np.sqrt(3) / 2
    a1.add_patch(Polygon([(0, 0), (1, 0), (0.5, h)], closed=True, fc=LIGHTBLUE, ec=BLUE, lw=1.6))
    a1.plot([0.5, 0.5], [0, h], color='k', lw=1.0, ls='--')
    a1.plot([0.5, 0.56, 0.56], [0.06, 0.06, 0], color='k', lw=0.8)
    a1.text(0.5, -0.06, r'$s$', fontsize=11, ha='center', va='top')
    a1.text(0.14, 0.6, r'$s$', fontsize=11, ha='right', va='center')
    a1.text(0.86, 0.6, r'$s$', fontsize=11, ha='left', va='center')
    a1.text(0.56, 0.4, r'$h$', fontsize=11, ha='left', va='center', bbox=dict(fc='white', ec='none', pad=0.4, alpha=0.9))
    a1.set_xlim(-0.15, 1.2); a1.set_ylim(-0.2, 1.0)
    a2.add_patch(Polygon([(0, 0), (0.95, 0), (0, 0.95)], closed=True, fc=LIGHTGREEN, ec=GREEN, lw=1.6))
    a2.plot([0, 0.08, 0.08], [0.08, 0.08, 0], color='k', lw=0.8)
    a2.text(0.475, -0.06, r'$s$', fontsize=11, ha='center', va='top')
    a2.text(-0.05, 0.475, r'$s$', fontsize=11, ha='right', va='center')
    a2.set_xlim(-0.25, 1.1); a2.set_ylim(-0.2, 1.0)
    a1.set_title('equilateral', fontsize=9)
    a2.set_title('isosceles right', fontsize=9)
    fig.subplots_adjust(wspace=0.15)
    both(fig, 'p00_tri')

# ---------- review MC 7: y = sqrt(x), y = x - 2, x-axis ----------
def p13_mc7():
    fig, ax = plt.subplots(figsize=(3.3, 2.6))
    axes(ax, (-0.5, 5.3), (-2.4, 3.0), xticks=[1, 2, 3, 4], yticks=[-2, -1, 1, 2])
    sq = lambda x: np.sqrt(np.maximum(x, 0))
    xs = np.linspace(0, 4, 400)
    lowb = np.maximum(xs - 2, 0)
    ax.fill_between(xs, sq(xs), lowb, color=LIGHTBLUE, alpha=0.8, lw=0, zorder=1)
    curve(ax, sq, 0, 5.1)
    curve(ax, lambda x: x - 2, -0.2, 4.9, c=RED)
    closedpt(ax, 4, 2, c='k')
    ax.text(4.1, 1.75, '(4, 2)', fontsize=10, ha='left', va='top')
    ax.text(1.1, 1.45, r'$y = \sqrt{x}$', fontsize=10, color=BLUE, ha='right', va='bottom')
    ax.text(4.5, 2.3, r'$y = x - 2$', fontsize=10, color=RED, ha='center', va='bottom',
            bbox=dict(fc='white', ec='none', pad=0.5))
    both(fig, 'p13_mc7')

# ---------- review FRQ 1: regions R and S ----------
F1 = lambda x: 3 * np.cos(x / 2)
A1 = 1.8297129568944728

def p13_frq1():
    fig, ax = plt.subplots(figsize=(3.6, 3.1))
    axes(ax, (-0.35, 3.7), (-0.4, 3.75), xticks=[1, 2, np.pi], yticks=[1, 2, 3])
    ax.set_xticklabels(['1', '2', r'$\pi$'])
    between(ax, F1, lambda x: x, 0, A1)
    between(ax, lambda x: x, F1, A1, np.pi, c=LIGHTGREEN)
    curve(ax, F1, 0, 3.45)
    curve(ax, lambda x: x, 0, 3.45, c=RED)
    ax.plot([np.pi, np.pi], [0, np.pi], color='k', lw=1.1, ls='--', zorder=2)
    closedpt(ax, A1, A1, c='k')
    ax.text(0.55, 2.0, r'$R$', fontsize=13, ha='center', va='center', weight='bold')
    ax.text(2.6, 1.55, r'$S$', fontsize=13, ha='center', va='center', weight='bold')
    ax.text(0.45, 3.05, r'$y = f(x)$', fontsize=10, color=BLUE, ha='left', va='bottom')
    ax.text(2.45, 3.0, r'$y = g(x)$', fontsize=10, color=RED, ha='right', va='bottom',
            bbox=dict(fc='white', ec='none', pad=0.5))
    both(fig, 'p13_frq1')

def p13_frq1ans():
    fig, ax = plt.subplots(figsize=(3.4, 3.2))
    axes(ax, (-0.35, 2.6), (-0.4, 4.6), xticks=[1, 2], yticks=[1, 2, 3, 4])
    between(ax, F1, lambda x: x, 0, A1)
    curve(ax, F1, 0, 2.4)
    curve(ax, lambda x: x, 0, 2.4, c=RED)
    ax.plot([0, 2.5], [4, 4], color='k', lw=1.2, ls='--', zorder=2)
    ax.text(2.5, 4.08, r'$y = 4$', fontsize=10, ha='right', va='bottom')
    closedpt(ax, A1, A1, c='k')
    x0 = 0.9
    strip_x(ax, x0, F1, lambda x: x, 0.1)
    xl, xr = x0 - 0.3, x0 + 0.3
    ax.plot([xl, x0], [x0, x0], color=GRAY, lw=0.9, ls=':', zorder=6)
    ax.plot([x0, xr], [F1(x0), F1(x0)], color=GRAY, lw=0.9, ls=':', zorder=6)
    bracket(ax, (xl, x0), (xl, 4), r'$R$', side=1, off=0.17, fs=11)
    bracket(ax, (xr, F1(x0)), (xr, 4), r'$r$', side=-1, off=0.15, fs=11)
    ax.text(2.25, 1.7, r'$y = x$', fontsize=10, color=RED, ha='left', va='center')
    ax.text(1.55, 2.62, r'$y = 3\cos\frac{x}{2}$', fontsize=10, color=BLUE, ha='left', va='bottom',
            bbox=dict(fc='white', ec='none', pad=0.5))
    both(fig, 'p13_frq1ans')

# ---------- review FRQ 4: graph of f (semicircle and two segments) ----------
def p13_frq4():
    # Slightly smaller canvas than before (same shape), so the text prints at about 10 pt at the page width.
    fig, ax = plt.subplots(figsize=(2.55, 2.02))
    axes(ax, (-2.75, 6.75), (-2.45, 4.75), xticks=[-2, -1, 1, 2, 3, 4, 5, 6], yticks=[-2, -1, 1, 2, 3, 4])
    curve(ax, lambda x: -np.sqrt(np.maximum(4 - x * x, 0)), -2, 2, n=800)
    ax.plot([2, 4, 6], [0, 4, 0], color=BLUE, lw=2.2, zorder=3)
    for p in [(-2, 0), (2, 0), (4, 4), (6, 0)]:
        ax.plot([p[0]], [p[1]], "o", ms=5.5, color=BLUE, zorder=5)
    # Tick numbers placed where the graph does not cross them: -2 to 2 above the axis (the semicircle
    # is below; 2 sits just left of the rising segment), 3 to 6 below the axis (the triangle is above),
    # and the y-tick numbers at the left edge of the grid.
    ax.set_xticklabels([]); ax.set_yticklabels([])
    fs = 11
    for x in (-1, 1):
        ax.text(x, 0.16, "$%d$" % x, fontsize=fs, ha="center", va="bottom", zorder=8)
    ax.text(-2.07, 0.16, "$-2$", fontsize=fs, ha="right", va="bottom", zorder=8)
    ax.text(1.93, 0.16, "$2$", fontsize=fs, ha="right", va="bottom", zorder=8)
    for x in (3, 4, 5, 6):
        ax.text(x, -0.22, "$%d$" % x, fontsize=fs, ha="center", va="top", zorder=8)
    for y in (-2, -1, 1, 2, 3, 4):
        ax.text(-2.85, y, "$%d$" % y, fontsize=fs, ha="right", va="center", zorder=8, clip_on=False)
    ax.text(4.75, 3.3, r'$y = f(x)$', fontsize=fs, color=BLUE, ha='left', va='bottom')
    both(fig, 'p13_frq4')

for fn in (p00_slices, p00_tri, p13_mc7, p13_frq1, p13_frq1ans, p13_frq4):
    fn()
print('done')
