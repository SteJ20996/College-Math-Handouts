import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *
from matplotlib.patches import Rectangle

PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevD_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


# ---------- Lesson 7: grouping the terms of the harmonic series ----------
def groups():
    fig, ax = plt.subplots(figsize=(5.6, 2.5))
    boxaxes(ax, (0.3, 16.9), (0, 1.08), xticks=[1, 2, 3, 4, 5, 8, 9, 16], yticks=[0.25, 0.5, 1],
            xlabel="n", ylabel="")
    ax.set_yticklabels([r"$\dfrac{1}{4}$", r"$\dfrac{1}{2}$", "1"])
    cols = {1: GRAY, 2: GRAY, 3: BLUE, 4: BLUE}
    for n in range(1, 17):
        if n <= 2:
            c, fc = GRAY, "#d5d8dc"
        elif n <= 4:
            c, fc = BLUE, LIGHTBLUE
        elif n <= 8:
            c, fc = GREEN, LIGHTGREEN
        else:
            c, fc = ORANGE, "#f8d9a8"
        ax.add_patch(Rectangle((n - 0.4, 0), 0.8, 1 / n, fc=fc, ec=c, lw=1.0, zorder=3))
    # the smallest term of each group, drawn as a dashed level across the group
    for a, b, h, c in ((3, 4, 1 / 4, BLUE), (5, 8, 1 / 8, GREEN), (9, 16, 1 / 16, ORANGE)):
        ax.plot([a - 0.45, b + 0.45], [h, h], "--", color="k", lw=1.1, zorder=4)
    ax.text(3.9, 0.43, "$\\dfrac{1}{3} + \\dfrac{1}{4} > \\dfrac{1}{2}$", fontsize=11, ha="center", va="bottom",
            color=BLUE, bbox=WB, zorder=7)
    ax.text(7.15, 0.22, "$\\dfrac{1}{5} + \\dots + \\dfrac{1}{8} > \\dfrac{1}{2}$", fontsize=11, ha="center",
            va="bottom", color=GREEN, bbox=WB, zorder=7)
    ax.text(12.5, 0.17, "$\\dfrac{1}{9} + \\dots + \\dfrac{1}{16} > \\dfrac{1}{2}$", fontsize=11, ha="center",
            va="bottom", color=ORANGE, bbox=WB, zorder=7)
    ax.text(15.2, 0.98, "height of bar $n$ is $\\dfrac{1}{n}$", fontsize=10.5, ha="right", va="top", bbox=WB, zorder=7)
    done(fig, "q07_groups")


# ---------- Lesson 7: partial sums of sum 1/n and of sum 1/n^2 ----------
def psum_compare():
    N = 30
    ns = np.arange(1, N + 1)
    h = psums([1 / n for n in ns])
    s2 = psums([1 / n**2 for n in ns])
    fig, ax = plt.subplots(figsize=(2.9, 2.45))
    boxaxes(ax, (0, N + 1.5), (0, 4.6), xticks=[1, 10, 20, 30], yticks=[1, 2, 3, 4], xlabel="n", ylabel="")
    xx = np.linspace(1, N, 300)
    ax.plot(xx, np.log(xx) + 0.5772, ":", color=RED, lw=1.3, zorder=2)
    seqdots(ax, ns, h, c=RED, ms=3.6)
    seqdots(ax, ns, s2, c=BLUE, ms=3.6)
    limline(ax, np.pi**2 / 6, 0, N + 1.5)
    ax.text(N + 1.3, np.pi**2 / 6 + 0.12, "$\\dfrac{\\pi^2}{6}$", fontsize=11, ha="right", va="bottom", bbox=WB, zorder=7)
    ax.text(2.0, 3.9, "$p = 1$", fontsize=11, color=RED, ha="left", va="center", bbox=WB, zorder=7)
    ax.text(16, 0.85, "$p = 2$", fontsize=11, color=BLUE, ha="center", va="center", bbox=WB, zorder=7)
    done(fig, "q07_psums")


# ---------- Lesson 8: terms and partial sums, 1/(n^2 + 5) below 1/n^2 ----------
def dct():
    N = 12
    ns = np.arange(1, N + 1)
    a = [1 / (n**2 + 5) for n in ns]
    b = [1 / n**2 for n in ns]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.2, 2.5), gridspec_kw=dict(wspace=0.38))
    boxaxes(ax1, (0.2, N + 0.8), (0, 1.12), xticks=[1, 4, 8, 12], yticks=[0.5, 1], xlabel="n", ylabel="")
    ax1.set_yticklabels([r"$\frac{1}{2}$", "1"])
    seqdots(ax1, ns, b, c=RED, ms=5)
    seqdots(ax1, ns, a, c=BLUE, ms=5)
    ax1.text(1.5, 0.98, "$b_n = \\dfrac{1}{n^2}$", fontsize=11, color=RED, ha="left", va="center", bbox=WB, zorder=7)
    ax1.text(2.6, 0.52, "$a_n = \\dfrac{1}{n^2 + 5}$", fontsize=11, color=BLUE, ha="left", va="center", bbox=WB,
             zorder=7)
    ax1.set_title("terms", fontsize=11)
    sa, sb = psums(a), psums(b)
    boxaxes(ax2, (0.2, N + 0.8), (0, 1.95), xticks=[1, 4, 8, 12], yticks=[0.5, 1, 1.5], xlabel="n", ylabel="")
    limline(ax2, np.pi**2 / 6, 0.2, N + 0.8)
    seqdots(ax2, ns, sb, c=RED, ms=5)
    seqdots(ax2, ns, sa, c=BLUE, ms=5)
    ax2.text(N + 0.7, np.pi**2 / 6 + 0.06, "$\\dfrac{\\pi^2}{6}$", fontsize=11, ha="right", va="bottom", bbox=WB,
             zorder=7)
    ax2.text(4.0, 1.18, "$S_n$ for $\\Sigma\\, b_n$", fontsize=10.5, color=RED, ha="left", va="center", bbox=WB,
             zorder=7)
    ax2.text(4.0, 0.16, "$S_n$ for $\\Sigma\\, a_n$", fontsize=10.5, color=BLUE, ha="left", va="center", bbox=WB,
             zorder=7)
    ax2.set_title("partial sums", fontsize=11)
    done(fig, "q08_dct")


# ---------- Lesson 8: the ratio a_n / b_n for (2n^2 + 3)/sqrt(n^5 + 1) over 1/sqrt(n) ----------
def ratio():
    N = 20
    ns = np.arange(1, N + 1)
    q = [(2 * n**2 + 3) * np.sqrt(n) / np.sqrt(n**5 + 1) for n in ns]
    fig, ax = plt.subplots(figsize=(2.7, 2.3))
    boxaxes(ax, (0, N + 1), (0, 4.0), xticks=[1, 5, 10, 15, 20], yticks=[1, 2, 3], xlabel="n", ylabel="")
    limline(ax, 2, 0, N + 1)
    seqdots(ax, ns, q, c=BLUE, ms=4.5)
    ax.text(N + 0.8, 1.78, "$L = 2$", fontsize=10.5, ha="right", va="top", bbox=WB, zorder=7)
    ax.text(5.5, 3.3, "$\\dfrac{a_n}{b_n}$", fontsize=11, color=BLUE, ha="left", va="center", bbox=WB, zorder=7)
    done(fig, "q08_ratio")


if __name__ == "__main__":
    groups()
    psum_compare()
    dct()
    ratio()
