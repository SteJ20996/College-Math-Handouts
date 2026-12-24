"""Figures for Lessons 3 and 4 (writer B). Every slope field is drawn with slopefield()
from the functions in FIELDS below. The check scripts import FIELDS, GRIDS and WRONG
from this file, so the pictures and the checks use the same F."""
import sys
import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

def frange(a, b, h):
    n = int(round((b - a) / h))
    return [round(a + i * h, 10) for i in range(n + 1)]

I2 = frange(-2, 2, 1)          # -2..2 integers
H2 = frange(-2, 2, 0.5)        # -2..2 step 0.5

# name -> F(x, y)
FIELDS = {
    'p03_ex2': lambda x, y: x + y,
    'p03_ex3a': lambda x, y: x,
    'p03_ex3b': lambda x, y: y,
    'p03_ex4': lambda x, y: x - y,
    'p03_ex5': lambda x, y: -x / y,
    'p03_ex6': lambda x, y: 2 * x - y,
    'p03_c4_1': lambda x, y: x + 1,
    'p03_c4_2': lambda x, y: y - 1,
    'p03_c4_3': lambda x, y: x * y,
    'p03_pa': lambda x, y: x + 2 * y,
    'p03_pb': lambda x, y: 2 - y,
    'p03_pc': lambda x, y: y * (x - y),
    'p03_pd': lambda x, y: -2 * x / y,
    'p04_ex1': lambda x, y: 1 - y,
    'p04_ex2': lambda x, y: x * y,
    'p04_c1_I': lambda x, y: x + y,
    'p04_c1_II': lambda x, y: y - 1,
    'p04_c1_III': lambda x, y: x - y,
    'p04_c1_IV': lambda x, y: 1 - x,
    'p04_ex3': lambda x, y: x - y,
    'p04_c2': lambda x, y: x + y,
    'p04_ex4': lambda x, y: y * (2 - y),
    'p04_c3': lambda x, y: (y - 1) * (y - 3),
    'p04_ex6': lambda x, y: x + y - 1,
    'p04_c4': lambda x, y: x ** 2 - y,
    'p04_pP': lambda x, y: x + 1,
    'p04_pQ': lambda x, y: y ** 2,
    'p04_pR': lambda x, y: x / y,
    'p04_pS': lambda x, y: y - x,
    'p04_pT': lambda x, y: x * (3 - y),
}

GRIDS = {
    'p03_ex2': (I2, I2), 'p03_ex3a': (I2, I2), 'p03_ex3b': (I2, I2), 'p03_ex4': (I2, I2),
    'p03_ex5': (I2, I2), 'p03_ex6': ([-1, 0, 1], [-1, 0, 1]),
    'p03_c4_1': ([-1, 0, 1], [-1, 0, 1]), 'p03_c4_2': ([-1, 0, 1], [0, 1, 2]),
    'p03_c4_3': ([-1, 0, 1, 2], [-1, 0, 1]),
    'p03_pa': ([-1, 0, 1], [-1, 0, 1]), 'p03_pb': ([0, 1, 2], [0, 1, 2, 3]),
    'p03_pc': ([0, 1, 2, 3], [-1, 0, 1]), 'p03_pd': ([-1, 0, 1], [1, 2, 3]),
    'p04_ex1': (I2, frange(-1, 3, 1)), 'p04_ex2': (I2, I2),
    'p04_c1_I': (I2, I2), 'p04_c1_II': (I2, I2), 'p04_c1_III': (I2, I2), 'p04_c1_IV': (I2, I2),
    'p04_ex3': (H2, H2), 'p04_c2': (H2, H2),
    'p04_ex4': (frange(0, 4, 0.5), frange(-1, 3, 0.5)),
    'p04_c3': (frange(0, 4, 0.5), frange(0, 4, 0.5)),
    'p04_ex6': (I2, I2), 'p04_c4': (I2, I2),
    'p04_pP': (I2, I2), 'p04_pQ': (I2, I2), 'p04_pR': (I2, I2),
    'p04_pS': (H2, H2), 'p04_pT': (H2, frange(0, 5, 0.5)),
}

# deliberately wrong segments: name -> {(x, y): slope drawn}
WRONG = {
    'p04_ex6': {(1, 2): -2.0},
    'p04_c4': {(-1, 0): -1.0},
}

# solution curves drawn: name -> list of starting points (x0, y0)
CURVES = {
    'p03_ex3a': [(0, -2), (0, -1), (0, 0)],
    'p03_ex3b': [(0, 1), (1, 1), (0, -1)],
    'p04_ex3': [(0, 1), (0, -1), (0, -2)],
    'p04_ex4': [(0, 1), (0, 3), (0, -0.5)],
    'p04_a_c2': [(0, 0), (0, 1), (0, -1)],
    'p04_a_c3': [(0, 2), (0, 0), (0, 3.5)],
    'p04_a_pS': [(0, 2), (0, 1), (0, 0)],
    'p04_a_pT': [(0, 1), (0, 4)],
}


def drawn(name):
    """The function actually used for the picture (with any deliberately wrong segment)."""
    F = FIELDS[name]
    W = WRONG.get(name, {})
    def G(x, y):
        for (a, b), m in W.items():
            if abs(x - a) < 1e-9 and abs(y - b) < 1e-9:
                return m
        return F(x, y)
    return G


def setup(ax, xs, ys, fs=10, pad=0.6, xt=None, yt=None):
    xlim = (min(xs) - pad, max(xs) + pad)
    ylim = (min(ys) - pad, max(ys) + pad)
    if xt is None:
        xt = [v for v in xs if float(v).is_integer()]
    if yt is None:
        yt = [v for v in ys if float(v).is_integer()]
    boxaxes(ax, xlim, ylim, xt, yt)
    for ln in list(ax.lines):      # drop the black axis lines of boxaxes; light ones are drawn below
        ln.remove()
    lab = lambda v: str(int(v)).replace('-', '\u2212')
    ax.set_xticklabels([lab(v) for v in xt])
    ax.set_yticklabels([lab(v) for v in yt])
    for lab in ax.get_xticklabels() + ax.get_yticklabels():
        lab.set_fontsize(fs)
    ax.xaxis.label.set_size(fs + 2)
    ax.yaxis.label.set_size(fs + 2)
    # light axis lines, so that dark segments lying on an axis stay visible
    if ylim[0] < 0 < ylim[1]:
        ax.axhline(0, color='#a9b4bf', lw=0.9, zorder=2)
    if xlim[0] < 0 < xlim[1]:
        ax.axvline(0, color='#a9b4bf', lw=0.9, zorder=2)
    ax.set_aspect('equal')


def dots(ax, xs, ys, ms=3.5):
    X = [a for a in xs for b in ys]
    Y = [b for a in xs for b in ys]
    ax.plot(X, Y, 'o', ms=ms, color='k', zorder=6)


def single(name, size=(2.9, 2.9), fs=10, key=None, L=0.55, pad=0.6, dot=False, curves=None,
           extra=None, empty=False, lw=1.4, cxmin=None):
    key = key or name
    xs, ys = GRIDS[key]
    fig, ax = plt.subplots(figsize=size)
    setup(ax, xs, ys, fs=fs, pad=pad)
    if extra:
        extra(ax)
    if empty:
        dots(ax, xs, ys)
    else:
        slopefield(ax, drawn(key), xs, ys, L=L, dot=dot, lw=lw)
        if dot:
            dots(ax, xs, ys, ms=2.5)
    for (x0, y0) in (curves or []):
        lo = min(xs) - pad if cxmin is None else cxmin
        solcurve(ax, FIELDS[key], x0, y0, lo, max(xs) + pad, ylim=ax.get_ylim(), lw=2.0)
    save(fig, name)


def panels(name, keys, titles, size, fs=10, empty=False, dot=False, L=0.55, pad=0.6, width_ratios=None,
           nrows=1, title_fs=11, sparse_x=False):
    ncols = len(keys) // nrows
    fig, axs = plt.subplots(nrows, ncols, figsize=size,
                            gridspec_kw={'width_ratios': width_ratios} if width_ratios else None)
    axs = np.array(axs).reshape(-1)
    for ax, k, t in zip(axs, keys, titles):
        xs, ys = GRIDS[k]
        setup(ax, xs, ys, fs=fs, pad=pad)
        ax.set_title(t, fontsize=title_fs, pad=6)
    if sparse_x:   # label only every other x tick (small panels), keep all grid lines
        for ax in axs:
            labs = [t.get_text() for t in ax.get_xticklabels()]
            ax.set_xticklabels([t if i % 2 == 0 else '' for i, t in enumerate(labs)])
    fig.tight_layout()
    for ax, k in zip(axs, keys):
        xs, ys = GRIDS[k]
        if empty:
            dots(ax, xs, ys)
        else:
            slopefield(ax, drawn(k), xs, ys, L=L, dot=dot)
            if dot:
                dots(ax, xs, ys, ms=2.5)
    save(fig, name)


def ruler():
    ms = [-3, -1, -0.5, 0, 0.5, 1, 3]
    labs = ['$m=-3$', '$m=-1$', r'$m=-\dfrac{1}{2}$', '$m=0$', r'$m=\dfrac{1}{2}$', '$m=1$', '$m=3$']
    fig, ax = plt.subplots(figsize=(6.0, 1.35))
    ax.set_xlim(-0.6, 6.6)
    ax.set_ylim(-1.05, 0.55)
    ax.set_aspect('equal')
    ax.axis('off')
    fig.canvas.draw()
    seg = 0.8
    for i, m in enumerate(ms):
        d = np.array([1.0, m]) / np.hypot(1.0, m)
        A = np.array([i, 0]) - d * seg / 2
        B = np.array([i, 0]) + d * seg / 2
        ax.plot([A[0], B[0]], [A[1], B[1]], color="#34495e", lw=2.0, solid_capstyle="round")
        ax.plot([i], [0], 'o', ms=3, color='k')
        ax.text(i, -0.78, labs[i], ha='center', va='baseline', fontsize=11)
    save(fig, 'p03_ruler')


def main():
    ruler()
    # Example 3.2: x + y
    single('p03_ex2', size=(2.9, 2.9), fs=10.5)
    # Example 3.3: two panels with solution curves
    fig, axs = plt.subplots(1, 2, figsize=(6.0, 3.1))
    for ax, k, t in zip(axs, ['p03_ex3a', 'p03_ex3b'], [r'(a) $\dfrac{dy}{dx}=x$', r'(b) $\dfrac{dy}{dx}=y$']):
        xs, ys = GRIDS[k]
        setup(ax, xs, ys, pad=0.5, fs=10.5)
        ax.set_title(t, fontsize=11.5, pad=6)
    fig.tight_layout()
    for ax, k in zip(axs, ['p03_ex3a', 'p03_ex3b']):
        xs, ys = GRIDS[k]
        slopefield(ax, FIELDS[k], xs, ys)
        for (x0, y0) in CURVES[k]:
            solcurve(ax, FIELDS[k], x0, y0, -2.5, 2.5, ylim=ax.get_ylim(), lw=2.0)
    save(fig, 'p03_ex3')
    # Example 3.4: x - y with the lines y = x and y = x - 1
    def lines(ax):
        t = np.linspace(-3, 3, 10)
        ax.plot(t, t, '--', color=RED, lw=1.6, zorder=2)
        ax.plot(t, t - 1, '--', color=GREEN, lw=1.6, zorder=2)
    single('p03_ex4', extra=lines)
    # Example 3.5: -x/y with circles of radius 1 and 2
    def circles(ax):
        th = np.linspace(0, 2 * np.pi, 400)
        for r in (1, 2):
            ax.plot(r * np.cos(th), r * np.sin(th), color=BLUE, lw=1.5, zorder=3, alpha=0.8)
    single('p03_ex5', extra=circles)
    # Example 3.6: nine points, given and completed
    fig, axs = plt.subplots(1, 2, figsize=(4.6, 2.5))
    for ax, t in zip(axs, ['The nine points', 'The completed field']):
        setup(ax, [-1, 0, 1], [-1, 0, 1], pad=0.6, fs=12)
        ax.set_title(t, fontsize=12, pad=6)
    fig.tight_layout()
    dots(axs[0], [-1, 0, 1], [-1, 0, 1])
    slopefield(axs[1], FIELDS['p03_ex6'], [-1, 0, 1], [-1, 0, 1], L=0.6)
    dots(axs[1], [-1, 0, 1], [-1, 0, 1], ms=2.5)
    save(fig, 'p03_ex6')
    # Check 3.4: three empty grids
    panels('p03_c4', ['p03_c4_1', 'p03_c4_2', 'p03_c4_3'], ['(1)', '(2)', '(3)'], size=(6.4, 2.4),
           empty=True, width_ratios=[3.2, 3.2, 4.2], fs=10.5)
    # Practice 3 grids A, B and C, D (empty)
    panels('p03_pab', ['p03_pa', 'p03_pb'], ['Grid A', 'Grid B'], size=(4.2, 2.9), empty=True,
           width_ratios=[1, 1], fs=14, title_fs=14)
    panels('p03_pcd', ['p03_pc', 'p03_pd'], ['Grid C', 'Grid D'], size=(4.6, 2.5), empty=True,
           width_ratios=[4.2, 3.2], fs=12, title_fs=12.5)
    # Answer figures, Lesson 3
    for k in ['p03_c4_1', 'p03_c4_2', 'p03_c4_3', 'p03_pa', 'p03_pb', 'p03_pc', 'p03_pd']:
        xs, ys = GRIDS[k]
        w = 0.62 * (len(xs) + 1.2)
        h = 0.62 * (len(ys) + 1.2)
        single(k.replace('p03_', 'p03_a_'), key=k, size=(w, h), dot=True, L=0.6, fs=max(10, 10 * w / 2.75))

    # ---------------- Lesson 4 ----------------
    single('p04_ex1', size=(2.7, 2.9), fs=11.5)
    single('p04_ex2', size=(2.6, 2.6), fs=12.5)
    panels('p04_c1', ['p04_c1_I', 'p04_c1_II', 'p04_c1_III', 'p04_c1_IV'], ['I', 'II', 'III', 'IV'],
           size=(4.4, 4.6), nrows=2, fs=12, pad=0.5, title_fs=12.5, sparse_x=True)
    single('p04_ex3', size=(2.7, 2.7), pad=0.35, L=0.6, curves=CURVES['p04_ex3'], lw=1.2, fs=13)
    single('p04_c2', size=(2.7, 2.7), pad=0.35, L=0.6, lw=1.2, fs=12.5)
    def eq4(ax):
        for c in (0, 2):
            ax.axhline(c, color=GREEN, ls='--', lw=1.8, zorder=2)
    single('p04_ex4', size=(3.0, 3.0), pad=0.35, L=0.6, curves=CURVES['p04_ex4'], extra=eq4, lw=1.2, cxmin=0, fs=12)
    single('p04_c3', size=(3.0, 3.0), pad=0.35, L=0.6, lw=1.2, fs=11)
    single('p04_ex6', size=(2.9, 2.9), fs=11.5)
    single('p04_c4', size=(2.9, 2.9), fs=11.5)
    panels('p04_ppqr', ['p04_pP', 'p04_pQ', 'p04_pR'], ['Field P', 'Field Q', 'Field R'], size=(6.4, 2.45))
    single('p04_pS', size=(2.5, 2.5), pad=0.35, L=0.6, lw=1.2, fs=14)
    single('p04_pT', size=(2.2, 2.55), pad=0.35, L=0.6, lw=1.2, fs=14)
    # Answer figures, Lesson 4
    single('p04_a_c2', key='p04_c2', size=(2.7, 2.7), pad=0.35, L=0.6, lw=1.1, curves=CURVES['p04_a_c2'])
    def eq3(ax):
        for c in (1, 3):
            ax.axhline(c, color=GREEN, ls='--', lw=1.6, zorder=2)
    single('p04_a_c3', key='p04_c3', size=(2.7, 2.7), pad=0.35, L=0.6, lw=1.1, curves=CURVES['p04_a_c3'],
           extra=eq3, cxmin=0)
    single('p04_a_pS', key='p04_pS', size=(2.7, 2.7), pad=0.35, L=0.6, lw=1.1, curves=CURVES['p04_a_pS'])
    def eqT(ax):
        ax.axhline(3, color=GREEN, ls='--', lw=1.6, zorder=2)
    single('p04_a_pT', key='p04_pT', size=(2.7, 3.1), pad=0.35, L=0.6, lw=1.1, curves=CURVES['p04_a_pT'],
           extra=eqT)


if __name__ == '__main__':
    main()
