import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevA_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


# ---------- Lesson 1: a_n = n/(n + 1) as dots, creeping up to y = 1 ----------
def dots():
    fig, ax = plt.subplots(figsize=(3.0, 1.95))
    axes(ax, (-0.3, 11.2), (-0.08, 1.22), xticks=range(1, 11), yticks=[0.5, 1], xlabel="n", ylabel="")
    ax.set_yticklabels(["$\\dfrac{1}{2}$", "$1$"])
    xs = np.linspace(0.6, 10.6, 300)
    ax.plot(xs, xs / (xs + 1), color="#b8c4d0", lw=1.3, zorder=2)
    limline(ax, 1.0, 0, 10.8)
    ns = np.arange(1, 11)
    seqdots(ax, ns, ns / (ns + 1))
    ax.text(10.8, 1.04, "$y = 1$", fontsize=10.5, ha="right", va="bottom", bbox=WB, zorder=7)
    ax.text(3.5, 0.45, "$a_n = \\dfrac{n}{n + 1}$", fontsize=11, color=BLUE, ha="left", va="center", bbox=WB, zorder=7)
    ax.text(0.55, 1.12, "$a_n$", fontsize=12, ha="center", va="bottom")
    done(fig, "q01_dots")


# ---------- Lesson 1: an alternating sequence b_n = 2(-1)^(n+1)/n ----------
def alt():
    fig, ax = plt.subplots(figsize=(3.0, 2.3))
    axes(ax, (-0.3, 11.2), (-1.35, 2.35), xticks=range(1, 11), yticks=[-1, 1, 2], xlabel="n", ylabel="")
    ax.set_xticklabels([])
    for k in range(1, 11):  # odd n: dot above the axis, so label below; even n: label above
        ax.text(k, -0.12 if k % 2 else 0.12, str(k), fontsize=10.5, ha="center", va="top" if k % 2 else "bottom")
    ns = np.arange(1, 11)
    vals = 2 * (-1.0) ** (ns + 1) / ns
    for n, v in zip(ns, vals):
        ax.plot([n, n], [0, v], color="#b8c4d0", lw=1.0, zorder=2)
    seqdots(ax, ns, vals)
    ax.text(1.35, 2.0, "$b_1 = 2$", fontsize=10.5, ha="left", va="center", bbox=WB, zorder=7)
    ax.text(2.35, -1.05, "$b_2 = -1$", fontsize=10.5, ha="left", va="center", bbox=WB, zorder=7)
    ax.text(0.55, 2.3, "$b_n$", fontsize=12, ha="center", va="bottom")
    done(fig, "q01_alt")


# ---------- Lesson 2: squeeze, a_n = (-1)^n / n between -1/n and 1/n ----------
def squeeze():
    fig, ax = plt.subplots(figsize=(3.0, 2.3))
    axes(ax, (-0.3, 12.3), (-1.2, 1.2), xticks=range(1, 13), yticks=[-1, -0.5, 0.5, 1], xlabel="n", ylabel="")
    ax.set_yticklabels(["$-1$", "$-\\dfrac{1}{2}$", "$\\dfrac{1}{2}$", "$1$"])
    ax.set_xticklabels([str(k) if k % 2 == 0 else "" for k in range(1, 13)])
    # the dots crowd the n-axis, so the tick numbers go along the bottom edge
    ax.set_ylim(-1.3, 1.2)
    ax.spines["bottom"].set_position(("data", -1.3))
    ax.axhline(0, color="k", lw=1.0, zorder=1)
    xs = np.linspace(0.85, 12, 300)
    ax.plot(xs, 1 / xs, color=GREEN, lw=1.3, zorder=2)
    ax.plot(xs, -1 / xs, color=GREEN, lw=1.3, zorder=2)
    ns = np.arange(1, 13)
    seqdots(ax, ns, (-1.0) ** ns / ns, ms=5.5)
    ax.text(3.3, 0.55, "$y = \\dfrac{1}{x}$", fontsize=10.5, color=GREEN, ha="left", va="bottom", bbox=WB, zorder=7)
    ax.text(3.3, -0.55, "$y = -\\dfrac{1}{x}$", fontsize=10.5, color=GREEN, ha="left", va="top", bbox=WB, zorder=7)
    done(fig, "q02_squeeze")


# ---------- Lesson 2: the bouncing sequence (-1)^n n/(n + 1) ----------
def bounce():
    fig, ax = plt.subplots(figsize=(3.0, 2.3))
    axes(ax, (-0.3, 12.3), (-1.42, 1.42), xticks=range(1, 13), yticks=[-1, 1], xlabel="n", ylabel="")
    ax.set_xticklabels([str(k) if k % 2 == 0 else "" for k in range(1, 13)])
    limline(ax, 1.0, 0, 12.2)
    limline(ax, -1.0, 0, 12.2)
    ns = np.arange(1, 13)
    vals = (-1.0) ** ns * ns / (ns + 1)
    ev = ns % 2 == 0
    seqdots(ax, ns[ev], vals[ev], c=BLUE, ms=5.5)
    seqdots(ax, ns[~ev], vals[~ev], c=RED, ms=5.5)
    ax.text(6.5, 1.1, "even $n$: near $1$", fontsize=10, color=BLUE, ha="center", va="bottom", bbox=WB, zorder=7)
    ax.text(6.5, -1.1, "odd $n$: near $-1$", fontsize=10, color=RED, ha="center", va="top", bbox=WB, zorder=7)
    done(fig, "q02_bounce")


if __name__ == "__main__":
    dots(); alt(); squeeze(); bounce()
    print("ok")
