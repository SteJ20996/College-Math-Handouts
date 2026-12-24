import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

PREVIEW = len(sys.argv) > 1


def done(fig, name):
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prev_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


# p07_branches: y = +-sqrt(x^2 + 9); the lower branch passes through (0, -3) (Example 7.2)
def p07_branches():
    fig, ax = plt.subplots(figsize=(3.3, 3.5))
    axes(ax, (-5, 5), (-6.5, 6.5), xticks=(-4, -2, 2, 4), yticks=(-6, 6))
    up = lambda x: np.sqrt(x ** 2 + 9)
    curve(ax, up, -4.8, 4.8, c=GRAY, lw=1.6, ls="--")
    curve(ax, lambda x: -up(x), -4.8, 4.8, c=BLUE, lw=2.4)
    closedpt(ax, 0, -3, BLUE)
    openpt(ax, 0, 3, GRAY)
    ax.text(-0.35, -2.35, "$(0,-3)$", fontsize=10, color=BLUE, ha="right", va="bottom")
    ax.text(-0.35, 2.35, "$(0,3)$", fontsize=10, color=GRAY, ha="right", va="top")
    ax.text(4.9, 3.3, "$y=\\sqrt{x^2+9}$", fontsize=10, color=GRAY, ha="right", va="top")
    ax.text(4.9, -2.7, "$y=-\\sqrt{x^2+9}$", fontsize=10, color=BLUE, ha="right", va="bottom")
    done(fig, "p07_branches")


# p07_asym: y = 1/(1 - x), particular solution of y' = y^2, y(0) = 1, on x < 1 (Example 7.4)
def p07_asym():
    fig, ax = plt.subplots(figsize=(3.3, 3.4))
    axes(ax, (-3, 4), (-5, 6), xticks=(-2, -1, 2), yticks=(-4, -2, 2, 4))
    f = lambda x: 1 / (1 - x)
    curve(ax, f, -2.9, 1 - 1 / 5.8, c=BLUE, lw=2.4)
    curve(ax, f, 1 + 1 / 4.8, 3.9, c=GRAY, lw=1.6, ls="--")
    ax.axvline(1, color=RED, lw=1.2, ls=(0, (4, 3)), zorder=2)
    closedpt(ax, 0, 1, BLUE)
    ax.text(0.18, 0.75, "$(0,1)$", fontsize=10, color=BLUE, ha="left", va="top")
    ax.text(1.15, 5.3, "$x=1$", fontsize=10, color=RED, ha="left", va="center")
    ax.text(-2.8, 3.2, "$y=\\dfrac{1}{1-x}$", fontsize=10, color=BLUE, ha="left", va="center")
    ax.text(3.9, -2.2, "not part of\nthis solution", fontsize=9, color=GRAY, ha="right", va="top")
    done(fig, "p07_asym")


# p08_growdecay: y = 2e^{0.5t} (k > 0) and y = 6e^{-0.5t} (k < 0)
def p08_growdecay():
    fig, ax = plt.subplots(figsize=(3.4, 2.9))
    axes(ax, (-0.3, 5.5), (0, 10.5), xticks=(1, 2, 3, 4, 5), yticks=(2, 4, 6, 8, 10), xlabel="t")
    curve(ax, lambda t: 2 * np.exp(0.5 * t), 0, 3.2, c=BLUE)
    curve(ax, lambda t: 6 * np.exp(-0.5 * t), 0, 5.4, c=RED)
    closedpt(ax, 0, 2, BLUE); closedpt(ax, 0, 6, RED)
    ax.text(2.2, 8.6, "growth\n$k>0$", fontsize=10, color=BLUE, ha="right", va="center")
    ax.text(3.0, 2.3, "decay, $k<0$", fontsize=10, color=RED, ha="left", va="bottom")
    done(fig, "p08_growdecay")


# p08_halflife: y = 80 (1/2)^{t/3}: 80, 40, 20, 10 at t = 0, 3, 6, 9
def p08_halflife():
    fig, ax = plt.subplots(figsize=(3.4, 2.8))
    axes(ax, (-0.4, 12.5), (0, 92), xticks=(3, 6, 9, 12), yticks=(10, 20, 40, 80), xlabel="t")
    f = lambda t: 80 * 0.5 ** (t / 3)
    curve(ax, f, 0, 12.3, c=RED)
    for tt in (3, 6, 9):
        v = f(tt)
        ax.plot([tt, tt], [0, v], color=GRAY, lw=1, ls=":", zorder=2)
        ax.plot([0, tt], [v, v], color=GRAY, lw=1, ls=":", zorder=2)
        closedpt(ax, tt, v, RED)
    closedpt(ax, 0, 80, RED)
    ax.text(3.4, 43, "half", fontsize=9.5, color=GRAY, ha="left", va="bottom")
    ax.text(6.4, 23, "a quarter", fontsize=9.5, color=GRAY, ha="left", va="bottom")
    ax.text(9.4, 13, "an eighth", fontsize=9.5, color=GRAY, ha="left", va="bottom")
    done(fig, "p08_halflife")


if __name__ == "__main__":
    p07_branches(); p07_asym(); p08_growdecay(); p08_halflife()
