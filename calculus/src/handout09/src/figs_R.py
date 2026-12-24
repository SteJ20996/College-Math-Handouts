# Figures for the mixed review (p13_*) of Handout 9. English only.
import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *
import os

PNG = ROOT + '/preview/pngR_calc9/'; os.makedirs(PNG, exist_ok=True)
os.makedirs(PNG, exist_ok=True)
WB = dict(fc="white", ec="none", pad=0.6, alpha=0.9)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    fig.savefig(PNG + name + '.png', dpi=130, bbox_inches='tight', pad_inches=0.05)
    save(fig, name)


# ---------- review FRQ 4: region R under f(x) = 4/(x(x + 2)) on [1, 3] ----------
F4 = lambda x: 4 / (x * (x + 2))


def p13_frq4():
    # Small canvas: printed at about 2 in wide, so the text stays near 10 pt on the page.
    fig, ax = plt.subplots(figsize=(2.3, 1.75))
    axes(ax, (-0.3, 5.6), (-0.25, 2.3), xticks=[1, 2, 3, 4, 5], yticks=[1, 2])
    shade(ax, F4, 1, 3)
    curve(ax, F4, 0.62, 5.4, lw=2.0)
    for xv in (1, 3):
        ax.plot([xv, xv], [0, F4(xv)], color='k', lw=1.0, zorder=3)
    ax.plot([1, 3], [F4(1), F4(3)], 'o', ms=5, color='k', zorder=5)
    ax.text(1.2, F4(1) + 0.02, r'$\left(1, \dfrac{4}{3}\right)$', fontsize=11, ha='left', va='bottom')
    ax.text(3.0, F4(3) + 0.16, r'$\left(3, \dfrac{4}{15}\right)$', fontsize=11, ha='left', va='bottom')
    ax.text(1.75, 0.27, r'$R$', fontsize=12, ha='center', va='center', weight='bold')
    ax.text(0.95, 2.08, r'$y = f(x)$', fontsize=10.5, color=BLUE, ha='left', va='center', bbox=WB)
    done(fig, 'p13_frq4')


# ---------- review FRQ 2 answer: Euler path below the exact solution ----------
def p13_frq2ans():
    exact = lambda x: 1 + 2 * np.exp(x + x ** 2 / 2)
    fig, ax = plt.subplots(figsize=(2.6, 2.4))
    axes(ax, (-0.12, 1.25), (-0.4, 11.2), xticks=[0.5, 1], yticks=[2, 4, 6, 8, 10])
    curve(ax, exact, 0, 1.12)
    ex, ey = [0, 0.5, 1], [3, 4, 6.25]
    ax.plot(ex, ey, color=RED, lw=1.8, zorder=4)
    for px, py in zip(ex, ey):
        ax.plot([px], [py], 'o', ms=5.5, color=RED, zorder=5)
    closedpt(ax, 1, exact(1), c=BLUE)
    ax.text(0.9, exact(1), r'$f(1) \approx 9.96$', fontsize=10.5, ha='right', va='center', color=BLUE, bbox=WB)
    ax.text(1.03, 6.25, r'$6.25$', fontsize=10.5, ha='left', va='center', color=RED, bbox=WB)
    ax.text(0.53, 3.55, r'$(0.5, 4)$', fontsize=10.5, ha='left', va='top', color=RED, bbox=WB)
    ax.text(0.05, 2.6, r'$(0, 3)$', fontsize=10.5, ha='left', va='top', color='k', bbox=WB)
    ax.text(0.86, 4.45, 'Euler', fontsize=10.5, ha='left', va='top', color=RED, bbox=WB)
    ax.text(0.52, 7.4, 'exact\nsolution', fontsize=10.5, ha='center', va='center', color=BLUE, bbox=WB)
    done(fig, 'p13_frq2ans')


for fn in (p13_frq4, p13_frq2ans):
    fn()
print('done')
