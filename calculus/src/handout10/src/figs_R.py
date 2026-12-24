# Figures for the mixed review (p13_*) and the quick reference (p14_*) of Handout 10. English only.
import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *
import os

PNG = ROOT + '/preview/pngR_calc10/'; os.makedirs(PNG, exist_ok=True)
os.makedirs(PNG, exist_ok=True)
WB = dict(fc="white", ec="none", pad=0.6, alpha=0.9)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    fig.savefig(PNG + name + '.png', dpi=130, bbox_inches='tight', pad_inches=0.05)
    save(fig, name)


# ---------- review FRQ 3: inside the cardioid r = 2 + 2 cos(theta), outside the circle r = 3 ----------
CARD = lambda th: 2 + 2 * np.cos(th)
CIRC = lambda th: 3 + 0 * th


def p13_frq3():
    fig, ax = plt.subplots(figsize=(2.6, 2.6))
    polaraxes(ax, 4, rings=[1, 2, 3, 4], rays=12, pad=1.08, ringlabels=False)
    for r0 in (1, 2):
        ax.text(r0, -0.1, f"{r0}", fontsize=10, ha="center", va="top", color="#444444", zorder=2)
    for r0 in (3, 4):
        ax.text(r0 + 0.2, -0.1, f"{r0}", fontsize=10, ha="left", va="top", color="#444444", zorder=7,
                bbox=dict(fc="white", ec="none", pad=0.3, alpha=0.8) if r0 == 3 else None)
    a = np.pi / 3
    polarshade(ax, CARD, -a, a, fin=CIRC)
    polarcurve(ax, CIRC, 0, 2 * np.pi, c=GREEN, lw=1.8)
    polarcurve(ax, CARD, 0, 2 * np.pi, c=BLUE, lw=2.2)
    for s in (1, -1):
        px, py = 3 * np.cos(a), s * 3 * np.sin(a)
        ax.plot([px], [py], 'o', ms=5, color='k', zorder=6)
    ax.text(3.42, 0.75, r'$R$', fontsize=12, weight='bold', ha='center', va='center', zorder=7)
    ax.plot([0, 4.3 * np.cos(a)], [0, 4.3 * np.sin(a)], color=GRAY, lw=1.0, ls='--', zorder=2)
    ax.text(2.3, 3.75, r'$\theta = \dfrac{\pi}{3}$', fontsize=10.5, ha='left', va='center', bbox=WB, zorder=7)
    ax.text(-3.3, 3.0, r'$r = 3$', fontsize=10.5, color=GREEN, ha='center', va='center', bbox=WB, zorder=7)
    ax.text(-2.2, -3.8, r'$r = 2 + 2\cos\theta$', fontsize=10.5, color=BLUE, ha='center', va='center', bbox=WB, zorder=7)
    done(fig, 'p13_frq3')


# ---------- review FRQ 2 answer: x = t^2 - 2t, y = t^3 - 3t^2 with its tangent points ----------
def p13_frq2ans():
    X = lambda t: t ** 2 - 2 * t
    Y = lambda t: t ** 3 - 3 * t ** 2
    fig, ax = plt.subplots(figsize=(3.0, 3.0))
    axes(ax, (-3.2, 5.6), (-7.2, 5.0), xticks=[-2, 4], yticks=[2, 4, -6])
    param(ax, X, Y, -1.25, 3.35, arrows=[-0.5, 1.5, 2.45], lw=2.0)
    # horizontal tangents at t = 0, 2; vertical tangent at t = 1
    for (px, py) in ((0, 0), (0, -4)):
        ax.plot([px - 0.9, px + 0.9], [py, py], color=RED, lw=1.3, zorder=4)
        closedpt(ax, px, py, c=RED)
    ax.plot([-1, -1], [-2 - 1.3, -2 + 1.3], color=GREEN, lw=1.3, zorder=4)
    closedpt(ax, -1, -2, c=GREEN)
    # tangent line at t = 3: y = 9/4 (x - 3)
    xs = np.array([2.1, 4.2])
    ax.plot(xs, 9 / 4 * (xs - 3), color=ORANGE, lw=1.3, ls='--', zorder=4)
    closedpt(ax, 3, 0, c=ORANGE)
    ax.text(-0.25, 0.55, r'$(0,\,0)$', fontsize=10.5, ha='right', va='bottom', bbox=WB, zorder=7)
    ax.text(0.3, -4.6, r'$(0,\,{-4})$', fontsize=10.5, ha='left', va='top', bbox=WB, zorder=7)
    ax.text(-1.4, -2, r'$({-1},\,{-2})$', fontsize=10.5, ha='right', va='center', bbox=WB, zorder=7)
    ax.text(3.35, -0.5, r'$t = 3$', fontsize=10.5, color=ORANGE, ha='left', va='top', bbox=WB, zorder=7)
    done(fig, 'p13_frq2ans')


for fn in (p13_frq3, p13_frq2ans):
    fn()
