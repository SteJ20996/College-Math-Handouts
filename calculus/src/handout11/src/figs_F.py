import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

# Figures for Lessons 11 and 12 (absolute and conditional convergence; the alternating series error bound).
# Names q11_*, q12_*.
PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevF_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


def lab(ax, x, y, s, c="k", fs=11, ha="center", va="center", bb=True):
    ax.text(x, y, s, fontsize=fs, color=c, ha=ha, va=va, zorder=8, bbox=WB if bb else None)


# ---------- Lesson 11: partial sums with and without the signs ----------
def twosums():
    N = 20
    ns = np.arange(1, N + 1)
    alt = psums([(-1) ** (n + 1) / n for n in ns])
    har = psums([1 / n for n in ns])
    fig, ax = plt.subplots(figsize=(3.5, 2.75))
    axes(ax, (0, 22.5), (0, 4.1), xticks=(5, 10, 15, 20), yticks=(1, 2, 3, 4), xlabel="n", ylabel="")
    limline(ax, np.log(2), 0, 21)
    lab(ax, 21.3, np.log(2), r"$\ln 2$", fs=10.5, ha="left")
    # harmonic partial sums: dots only
    seqdots(ax, ns, har, c=RED, ms=4.6)
    # alternating harmonic partial sums: dots joined by thin lines to guide the eye
    ax.plot(ns, alt, color=BLUE, lw=0.7, zorder=4)
    seqdots(ax, ns, alt, c=BLUE, ms=4.6)
    lab(ax, 11.8, 3.5, r"$S_n$ of $\sum\,\dfrac{1}{n}$", c=RED, fs=11.5, ha="right")
    lab(ax, 13.0, 1.75, r"$S_n$ of $\sum\,\dfrac{(-1)^{n+1}}{n}$", c=BLUE, fs=11.5, ha="center")
    done(fig, "q11_twosums")


# ---------- Lesson 12: the error bound on a number line (alternating harmonic, S_4 and S_5) ----------
def numberline():
    S4, S5, S = 7 / 12, 7 / 12 + 1 / 5, np.log(2)
    fig, ax = plt.subplots(figsize=(4.8, 1.65))
    ax.axis("off")
    ax.set_xlim(0.50, 0.87); ax.set_ylim(-1.12, 0.95)
    ax.plot([0.51, 0.855], [0, 0], color="k", lw=1.0)
    ax.plot(0.855, 0, ">k", ms=5)
    for v, s, c in ((S4, r"$S_4 = \dfrac{7}{12}$", BLUE), (S5, r"$S_5 = \dfrac{47}{60}$", BLUE), (S, r"$S = \ln 2$", RED)):
        ax.plot([v], [0], "o", color=c, ms=6, zorder=5)
        ax.text(v, -0.17, s, fontsize=11, color=c, ha="center", va="top", zorder=8)
    # bracket above: the whole step b_5 = 1/5
    y1 = 0.28
    ax.plot([S4, S4, S5, S5], [0.12, y1, y1, 0.12], color=GREEN, lw=1.2)
    ax.text((S4 + S5) / 2, y1 + 0.08, r"first unused term $b_5 = \dfrac{1}{5}$", fontsize=10.5, color=GREEN,
            ha="center", va="bottom")
    # bracket below: the error |S - S_4|
    y2 = -0.98
    ax.plot([S4, S4, S, S], [-0.84, y2, y2, -0.84], color=ORANGE, lw=1.2)
    ax.text(S + 0.008, y2, r"error $|S - S_4|$", fontsize=10.5, color=ORANGE, ha="left", va="center")
    done(fig, "q12_bound")


if __name__ == "__main__":
    twosums()
    numberline()
