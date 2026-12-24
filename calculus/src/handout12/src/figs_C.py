import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *
import math

# Figures for Lessons 5 and 6 (error bounds: how many terms; power series). Names t05_*, t06_*.
PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevC_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


def lab(ax, x, y, s, c="k", fs=11, ha="center", va="center", bb=True):
    ax.text(x, y, s, fontsize=fs, color=c, ha=ha, va=va, zorder=8, bbox=WB if bb else None)


# ---------- Lesson 5: partial sums of the series for e^(-1/2) zigzag around the true value ----------
def zigzag():
    terms = [(-0.5) ** k / math.factorial(k) for k in range(8)]
    S = np.cumsum(terms)            # S[0] = 1 term, S[1] = 2 terms, ...
    ks = np.arange(1, 9)            # number of terms used
    true = math.exp(-0.5)
    fig, ax = plt.subplots(figsize=(3.2, 2.35))
    ax.set_xlim(0.3, 8.7); ax.set_ylim(0.42, 1.07)
    ax.spines["right"].set_visible(False); ax.spines["top"].set_visible(False)
    ax.grid(True, color="#dddddd", linewidth=0.6, zorder=0)
    ax.set_xticks(list(range(1, 9))); ax.set_yticks([0.5, 0.6, 0.7, 0.8, 0.9, 1.0])
    ax.set_xlabel("number of terms", fontsize=11, labelpad=2)
    ax.axhline(true, color=RED, lw=1.3, ls="--", zorder=2)
    lab(ax, 8.6, true + 0.055, r"$e^{-\frac{1}{2}}\approx 0.6065$", c=RED, fs=11, ha="right")
    ax.plot(ks, S, color=BLUE, lw=0.8, zorder=3)
    ax.plot(ks, S, "o", color=BLUE, ms=5, zorder=5)
    lab(ax, 1.35, 1.0, r"$1$", c=BLUE, fs=10.5, ha="left")
    lab(ax, 2.35, 0.47, r"$\frac{1}{2}$", c=BLUE, fs=11, ha="left")
    lab(ax, 3.3, 0.665, r"$\frac{5}{8}$", c=BLUE, fs=11, ha="left")
    lab(ax, 4.15, 0.545, r"$\frac{29}{48}$", c=BLUE, fs=11, ha="left")
    lab(ax, 6.0, 0.84, "above, below, above, ...", c=BLUE, fs=10.5)
    done(fig, "t05_zigzag")


# ---------- Lesson 5: the bound x^4/24 for cos x - (1 - x^2/2) under the line 0.01 ----------
def coswindow():
    fig, ax = plt.subplots(figsize=(3.2, 2.3))
    axes(ax, (0, 1.12), (0, 0.047), xticks=(0.2, 0.4, 0.6, 0.8, 1.0), yticks=(0.01, 0.02, 0.03, 0.04),
         xlabel="x", ylabel="")
    xs = np.linspace(0, 1.08, 400)
    ax.plot(xs, xs ** 4 / 24, color=ORANGE, lw=2.2, zorder=4)
    ax.plot(xs, np.cos(xs) - (1 - xs ** 2 / 2), color=BLUE, lw=1.3, ls="--", zorder=4)
    ax.axhline(0.01, color=GREEN, lw=1.2, zorder=3)
    xc = 0.24 ** 0.25
    ax.plot([xc, xc], [0, 0.01], color=GRAY, lw=0.9, ls=":", zorder=3)
    ax.plot([0, xc], [0.0007, 0.0007], color=GREEN, lw=4.5, solid_capstyle="butt", zorder=6)
    openpt(ax, xc, 0.0007, c=GREEN)
    lab(ax, 0.27, 0.0135, r"error goal $0.01$", c=GREEN, fs=10.5)
    lab(ax, 0.73, 0.036, r"bound $\dfrac{x^4}{24}$", c=ORANGE, fs=11, ha="right")
    ax.plot([0.07, 0.17], [0.0405, 0.0405], color=BLUE, lw=1.3, ls="--")
    lab(ax, 0.19, 0.0405, "true error", c=BLUE, fs=10.5, ha="left", bb=False)
    lab(ax, xc + 0.02, 0.0045, r"$x\approx 0.6999$", c=GRAY, fs=10, ha="left")
    done(fig, "t05_window")


# ---------- Lesson 6: the radius and the interval of convergence on a number line ----------
def radius():
    fig, ax = plt.subplots(figsize=(4.3, 1.5))
    ax.axis("off")
    a, R = 0.0, 2.0
    ax.set_xlim(-3.6, 3.6); ax.set_ylim(-1.0, 1.0)
    ax.plot([-3.45, 3.45], [0, 0], color="k", lw=1.0)
    ax.plot(3.45, 0, ">k", ms=5)
    ax.plot([a - R, a + R], [0, 0], color=BLUE, lw=5, solid_capstyle="butt", zorder=3)
    for e in (a - R, a + R):
        ax.plot([e], [0], "o", ms=8, mfc="white", mec=GRAY, mew=1.6, zorder=5)
        ax.text(e, 0.28, "?", fontsize=13, color=GRAY, ha="center", va="bottom")
    ax.plot([a], [0], "o", ms=5, color="k", zorder=6)
    ax.text(a, -0.25, r"$a$", fontsize=12, ha="center", va="top")
    ax.text(a - R, -0.25, r"$a-R$", fontsize=12, ha="center", va="top")
    ax.text(a + R, -0.25, r"$a+R$", fontsize=12, ha="center", va="top")
    ax.text(a, 0.3, "converges", fontsize=11, color=BLUE, ha="center", va="bottom")
    ax.text(-2.85, 0.3, "diverges", fontsize=11, color=RED, ha="center", va="bottom")
    ax.text(2.85, 0.3, "diverges", fontsize=11, color=RED, ha="center", va="bottom")
    # radius bracket below
    yb = -0.78
    ax.plot([a, a, a + R, a + R], [-0.62, yb, yb, -0.62], color=GREEN, lw=1.1)
    ax.text(a + R / 2, yb - 0.04, r"$R$", fontsize=12, color=GREEN, ha="center", va="top",
            bbox=dict(fc="white", ec="none", pad=0.5))
    ax.plot([a - R, a - R, a, a], [-0.62, yb, yb, -0.62], color=GREEN, lw=1.1)
    ax.text(a - R / 2, yb - 0.04, r"$R$", fontsize=12, color=GREEN, ha="center", va="top",
            bbox=dict(fc="white", ec="none", pad=0.5))
    done(fig, "t06_radius")


# ---------- Lesson 6: the three cases ----------
def cases():
    fig, axs = plt.subplots(3, 1, figsize=(2.75, 2.45))
    titles = [r"$R=0$: only $x=a$", r"$R$ a positive number", r"$R=\infty$: every $x$"]
    for i, ax in enumerate(axs):
        ax.axis("off")
        ax.set_xlim(-3.3, 3.3); ax.set_ylim(-0.75, 1.05)
        ax.plot([-3.1, 3.1], [0, 0], color="k", lw=0.9)
        ax.plot(3.1, 0, ">k", ms=4)
        if i == 0:
            ax.plot([0], [0], "o", ms=6.5, color=BLUE, zorder=5)
        elif i == 1:
            ax.plot([-1.6, 1.6], [0, 0], color=BLUE, lw=4.5, solid_capstyle="butt", zorder=3)
            for e in (-1.6, 1.6):
                ax.plot([e], [0], "o", ms=6.5, mfc="white", mec=GRAY, mew=1.4, zorder=5)
                ax.text(e, 0.12, "?", fontsize=11, color=GRAY, ha="center", va="bottom")
            ax.plot([0], [0], "|", ms=8, color="k", zorder=6)
        else:
            ax.plot([-3.1, 3.0], [0, 0], color=BLUE, lw=4.5, solid_capstyle="butt", zorder=3)
            ax.plot([0], [0], "|", ms=8, color="k", zorder=6)
        ax.text(-3.2, 0.78, titles[i], fontsize=10.5, ha="left", va="center")
        ax.text(0, -0.2, r"$a$", fontsize=11, ha="center", va="top")
    fig.subplots_adjust(hspace=0.15, left=0.02, right=0.98, top=0.98, bottom=0.02)
    done(fig, "t06_cases")


if __name__ == "__main__":
    zigzag()
    coswindow()
    radius()
    cases()
