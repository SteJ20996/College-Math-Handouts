import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *
import math

PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevE_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


# ---------- Lesson 9 main figure: partial sums of the alternating harmonic series ----------
def zigzag():
    fig, ax = plt.subplots(figsize=(3.3, 2.35))
    terms = [(-1) ** (n + 1) / n for n in range(1, 11)]
    S = psums(terms)
    ns = list(range(1, 11))
    boxaxes(ax, (0.3, 10.9), (0.3, 1.1), xticks=ns, yticks=[0.5, 1.0], xlabel="n", ylabel="$S_n$")
    ax.set_yticklabels(["0.5", "1"])
    ax.plot(ns, S, "-", color=LIGHTBLUE, lw=1.0, zorder=3)
    seqdots(ax, ns, S, c=BLUE, ms=5.5)
    limline(ax, math.log(2), 0.3, 10.9)
    ax.text(10.75, 0.93, r"$\ln 2 \approx 0.693$", fontsize=10.5, ha="right", va="center", bbox=WB, zorder=7)
    ax.annotate("", xy=(10.0, math.log(2) + 0.012), xytext=(9.4, 0.9),
                arrowprops=dict(arrowstyle="->", color="k", lw=0.8), zorder=6)
    ax.text(1.25, 1.0, "$S_1 = 1$", fontsize=10, ha="left", va="center", bbox=WB, zorder=7)
    ax.text(2.3, 0.47, r"$S_2 = \dfrac{1}{2}$", fontsize=10, ha="left", va="center", bbox=WB, zorder=7)
    done(fig, "q09_zigzag")


# ---------- Lesson 9: b_n = (ln n)/n rises from n = 2 to n = 3, then falls ----------
def lnn():
    fig, ax = plt.subplots(figsize=(2.9, 2.0))
    ns = list(range(2, 16))
    vals = [math.log(n) / n for n in ns]
    boxaxes(ax, (0.6, 15.6), (0.0, 0.47), xticks=[2, 3, 5, 10, 15], yticks=[0.1, 0.2, 0.3], xlabel="n", ylabel="$b_n$")
    ax.set_yticklabels(["0.1", "0.2", "0.3"])
    seqdots(ax, ns, vals, c=BLUE, ms=5.5)
    seqdots(ax, [2], [vals[0]], c=ORANGE, ms=5.5, zorder=6)
    ax.text(3.6, 0.415, "largest at $n = 3$", fontsize=10, ha="left", va="center", bbox=WB, zorder=7)
    ax.annotate("", xy=(3.08, vals[1] + 0.012), xytext=(3.75, 0.40),
                arrowprops=dict(arrowstyle="->", color="k", lw=0.8), zorder=6)
    ax.text(1.3, 0.25, "$b_2$", fontsize=10, ha="center", va="center", color=ORANGE, bbox=WB, zorder=7)
    ax.text(9.5, 0.33, "decreasing for $n \\geq 3$", fontsize=10, ha="left", va="center", bbox=WB, zorder=7)
    done(fig, "q09_lnn")


# ---------- Lesson 10: ratios a_(n+1)/a_n for two series ----------
def ratios():
    fig, ax = plt.subplots(figsize=(3.2, 2.3))
    ns = list(range(1, 13))
    r1 = [(n + 1) / (3 * n) for n in ns]          # a_n = n/3^n
    r2 = [1.5 * n / (n + 1) for n in ns]          # a_n = 3^n/(n 2^n)
    boxaxes(ax, (0.3, 12.8), (0.0, 1.95), xticks=[1, 2, 4, 6, 8, 10, 12], yticks=[0.5, 1.0, 1.5],
            xlabel="n", ylabel="")
    ax.set_yticklabels(["0.5", "1", "1.5"])
    ax.plot([0.3, 12.8], [1, 1], "-", color="k", lw=1.0, zorder=2)
    limline(ax, 1 / 3, 0.3, 12.8)
    limline(ax, 1.5, 0.3, 12.8)
    seqdots(ax, ns, r1, c=BLUE, ms=5.5)
    seqdots(ax, ns, r2, c=RED, ms=5.5)
    ax.text(12.7, 0.56, r"$\dfrac{n}{3^n}$: ratios $\to \dfrac{1}{3}$", fontsize=10, ha="right", va="bottom",
            color=BLUE, bbox=WB, zorder=7)
    ax.text(12.7, 1.55, r"$\dfrac{3^n}{n \cdot 2^n}$: ratios $\to \dfrac{3}{2}$", fontsize=10, ha="right", va="bottom",
            color=RED, bbox=WB, zorder=7)
    ax.text(12.7, 1.04, "ratio $= 1$", fontsize=10, ha="right", va="bottom", bbox=WB, zorder=7)
    done(fig, "q10_ratios")


# ---------- Lesson 10: (n/(n+1))^n approaches 1/e ----------
def nn():
    fig, ax = plt.subplots(figsize=(2.6, 1.65))
    ns = list(range(1, 16))
    vals = [(n / (n + 1)) ** n for n in ns]
    boxaxes(ax, (0.3, 15.7), (0.0, 0.63), xticks=[1, 5, 10, 15], yticks=[0.2, 0.4], xlabel="n", ylabel="")
    ax.set_yticklabels(["0.2", "0.4"])
    limline(ax, 1 / math.e, 0.3, 15.7)
    seqdots(ax, ns, vals, c=BLUE, ms=5.5)
    ax.text(15.5, 0.27, r"$\dfrac{1}{e} \approx 0.368$", fontsize=10.5, ha="right", va="center", bbox=WB, zorder=7)
    ax.text(9.5, 0.52, r"$\left(\dfrac{n}{n+1}\right)^n$", fontsize=10.5, ha="center", va="center", color=BLUE,
            bbox=WB, zorder=7)
    done(fig, "q10_nn")


if __name__ == "__main__":
    zigzag(); lnn(); ratios(); nn()
    print("ok")
